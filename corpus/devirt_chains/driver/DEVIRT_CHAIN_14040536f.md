# Devirtualized pseudocode — chain driver_14040536f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040536f` |
| seed | `0xf75d21ede4d8d3e5` |
| insns_emulated | `3800` |
| expected_insns | `1034` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5a36d1844fd17a4a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1062 |
| raw mem_writes | 6732 |
| stmts after lifting | 2722 |
| constant-only writes before fold | 1454 |
| constant-only writes after fold  | 1454 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 926 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x454547b71d6ea
   rcx = 0x1244
   rdx = 0x14032ea20
   r12 = 0x600000000400
   r13 = 0x14032ea20
   rsp = 0x7fff001feeb8
   rip = 0x5a36d1844fd17a4c
```

## CSE common sub-expressions

```
    t1 = (v3275 + v4158)
    t2 = (v4763 + v4761)
    t3 = (v4801 - v4786)
    t4 = (v3262 + v4124)
    t5 = (v4849 - v4834)
    t6 = (v4880 & v4891)
    t7 = (v4891 >> 0x26)
    t8 = (v5000 & v4996)
    t9 = (v4998 >> 0x20)
   t10 = (v5067 & v4996)
   t11 = (v5130 >> 0x21)
   t12 = zext<?>(v5147)
   t13 = (v5069 & v4996)
   t14 = (v5171 << 0x21)
   t15 = (v5156 - v5186)
   t16 = (v5188 + v5179)
   t17 = (v5914 ^ v5910)
   t18 = (v5916 * v5910)
   t19 = (v5927 >> 0x3c)
   t20 = (v5936 >> 0x20)
   t21 = (v5938 >> (zext<64>(extract<7:0>(v5929)) & 0x3f))
   t22 = (v5945 ^ v5923)
   t23 = (v5962 * v5910)
   t24 = (v5975 ^ v5973)
   t25 = (v5979 * v5973)
   t26 = (v5990 >> 0x3c)
   t27 = (v5999 >> 0x20)
   t28 = (v6001 >> (zext<64>(extract<7:0>(v5992)) & 0x3f))
   t29 = (v6008 ^ v5986)
   t30 = (v6015 * v5973)
   t31 = (v5969 ^ v6022)
   t32 = (v6033 ^ v6026)
   t33 = (v6044 ^ v6042)
   t34 = (v6046 * v6042)
   t35 = (v6057 >> 0x3c)
   t36 = (v6066 >> 0x20)
   t37 = (v6068 >> (zext<64>(extract<7:0>(v6059)) & 0x3f))
   t38 = (v6075 ^ v6053)
   t39 = (v6082 * v6042)
   t40 = (v6089 ^ v6022)
   t41 = (v6100 ^ v6093)
   t42 = (v6102 | v6035)
   t43 = concat(0xf258ec, ((v6177 == 1) ? 0x1 : 0x0))
   t44 = (v5977 ^ v6181)
   t45 = (v6185 * v6181)
   t46 = (v6196 >> 0x3c)
   t47 = (v6205 >> 0x20)
   t48 = (v6207 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
   t49 = (v6214 ^ v6192)
   t50 = (v6228 * v6181)
   t51 = (v6235 ^ v6022)
   t52 = concat(0x0, ((v6261 == 1) ? 0x1 : 0x0))
   t53 = (v6269 ^ v6267)
   t54 = (v6271 * v6267)
   t55 = (v6282 >> 0x3c)
   t56 = (v6291 >> 0x20)
   t57 = (v6293 >> (zext<64>(extract<7:0>(v6284)) & 0x3f))
   t58 = (v6300 ^ v6278)
   t59 = (v6316 * v6267)
   t60 = (v6323 ^ v6022)
   t61 = (v6345 - v5435)
   t62 = (v6379 + v6371)
   t63 = (v6449 - v6451)
   t64 = (v6453 + v6442)
   t65 = (v6469 + v6461)
   t66 = (v6492 * v6451)
   t67 = (v6496 - v6479)
   t68 = (v6494 + v6512)
   t69 = -(v6512)
   t70 = (v6576 & v6572)
   t71 = (v6578 + v6578)
   t72 = (v6572 + v6574)
   t73 = (v6593 - v6585)
   t74 = (v6611 & v6613)
   t75 = (v6601 & v6613)
   t76 = (v6603 & v6613)
   t77 = (v6636 >> 0x23)
   t78 = (v6645 >> 0x22)
   t79 = zext<?>(v6654)
   t80 = concat(0x0, (((~(v6671) & ~(v6675)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6679)
   t82 = zext<?>(v6712)
   t83 = concat(extract<63:8>(v6655), 0x74)
   t84 = zext<?>(v6731)
   t85 = zext<?>(v6740)
   t86 = (v6741 << 0x23)
   t87 = (v6749 | v6629)
   t88 = (v6772 - v6756)
   t89 = concat(extract<63:8>(v6680), 0x1)
   t90 = concat(extract<63:8>(v6680), 0x0)
   t91 = (v6949 + v6953)
   t92 = (v6963 - v6953)
   t93 = concat(extract<63:8>(v6564), 0x1)
   t94 = (v7170 - v7230)
   t95 = (v7232 + v7161)
   t96 = (v7248 + v7240)
   t97 = (v7262 * v7230)
   t98 = (v7264 - v7258)
   t99 = (v7230 + v7282)
  t100 = -(v7282)
  t101 = zext<?>(v7331)
  t102 = (v7395 + v7397)
  t103 = (v7407 - v7409)
  t104 = (v7172 + v7409)
  t105 = (v7447 + v7439)
  t106 = -(v7515)
  t107 = (v7533 * v7515)
  t108 = (v7624 - v7617)
  t109 = (v7634 + v7626)
  t110 = (v7743 + v7735)
  t111 = (v8053 * v8233)
  t112 = (v8239 >> 0x20)
  t113 = (v8248 >> 0x3c)
  t114 = (v8241 >> (zext<64>(extract<7:0>(v8250)) & 0x3f))
  t115 = (v8257 ^ v8235)
  t116 = (v8275 * v8233)
  t117 = (v8282 ^ v8229)
  t118 = (v8293 - v8231)
  t119 = (v8303 * v8286)
  t120 = (v8309 ^ v8305)
  t121 = (v8360 * v8286)
  t122 = (v8366 ^ v8362)
  t123 = (v8375 * v8286)
  t124 = (v8381 ^ v8377)
  t125 = (v8401 * v8286)
  t126 = (v8407 ^ v8403)
  t127 = (v8427 * v8286)
  t128 = (v8433 ^ v8429)
  t129 = (v8453 * v8286)
  t130 = (v8459 ^ v8229)
  t131 = (v8461 ^ v8455)
  t132 = (v8475 * v8286)
  t133 = (v8481 ^ v8477)
  t134 = (v8501 * v8286)
  t135 = (v8507 ^ v8503)
  t136 = (v8516 * v8286)
  t137 = (v8522 ^ v8518)
  t138 = (v8542 * v8286)
  t139 = (v8548 - v8544)
  t140 = (v8569 - v8544)
  t141 = (v8590 - v8544)
  t142 = (v8611 - v8544)
  t143 = (v8632 - v8544)
  t144 = (v8653 * v8286)
  t145 = (v8659 - v8655)
  t146 = (v8680 - v8655)
  t147 = (v8701 & v8468)
  t148 = (v8468 >> 0x33)
  t149 = (v8295 >> (zext<64>(extract<7:0>(v8783)) & 0x3f))
  t150 = (v8785 << 0x5)
  t151 = (v8792 + v8739)
  t152 = (0xffffffffffffffe0 + v8801)
  t153 = (v8805 - v8739)
  t154 = (v8807 >>a (zext<64>(extract<7:0>(v8815)) & 0x3f))
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<63:56>(v3130)
  t240 = extract<55:48>(v3130)
  t241 = extract<47:40>(v3130)
  t242 = extract<39:32>(v3130)
  t243 = extract<31:24>(v3130)
  t244 = extract<23:16>(v3130)
  t245 = extract<15:8>(v3130)
  t246 = extract<63:56>(v3143)
  t247 = extract<55:48>(v3143)
  t248 = extract<47:40>(v3143)
  t249 = extract<39:32>(v3143)
  t250 = extract<31:24>(v3143)
  t251 = extract<23:16>(v3143)
  t252 = extract<15:8>(v3143)
  t253 = extract<63:56>(v3158)
  t254 = extract<55:48>(v3158)
  t255 = extract<47:40>(v3158)
  t256 = extract<39:32>(v3158)
  t257 = extract<31:24>(v3158)
  t258 = extract<23:16>(v3158)
  t259 = extract<15:8>(v3158)
  t260 = extract<63:56>(v3171)
  t261 = extract<55:48>(v3171)
  t262 = extract<47:40>(v3171)
  t263 = extract<39:32>(v3171)
  t264 = extract<31:24>(v3171)
  t265 = extract<23:16>(v3171)
  t266 = extract<15:8>(v3171)
  t267 = extract<63:56>(v3197)
  t268 = extract<55:48>(v3197)
  t269 = extract<47:40>(v3197)
  t270 = extract<39:32>(v3197)
  t271 = extract<31:24>(v3197)
  t272 = extract<23:16>(v3197)
  t273 = extract<15:8>(v3197)
  t274 = extract<63:56>(v3210)
  t275 = extract<55:48>(v3210)
  t276 = extract<47:40>(v3210)
  t277 = extract<39:32>(v3210)
  t278 = extract<31:24>(v3210)
  t279 = extract<23:16>(v3210)
  t280 = extract<15:8>(v3210)
  t281 = extract<63:56>(v3223)
  t282 = extract<55:48>(v3223)
  t283 = extract<47:40>(v3223)
  t284 = extract<39:32>(v3223)
  t285 = extract<31:24>(v3223)
  t286 = extract<23:16>(v3223)
  t287 = extract<15:8>(v3223)
  t288 = extract<63:56>(v3236)
  t289 = extract<55:48>(v3236)
  t290 = extract<47:40>(v3236)
  t291 = extract<39:32>(v3236)
  t292 = extract<31:24>(v3236)
  t293 = extract<23:16>(v3236)
  t294 = extract<15:8>(v3236)
  t295 = extract<63:56>(v3249)
  t296 = extract<55:48>(v3249)
  t297 = extract<47:40>(v3249)
  t298 = extract<39:32>(v3249)
  t299 = extract<31:24>(v3249)
  t300 = extract<23:16>(v3249)
  t301 = extract<15:8>(v3249)
  t302 = extract<63:56>(v3262)
  t303 = extract<55:48>(v3262)
  t304 = extract<47:40>(v3262)
  t305 = extract<39:32>(v3262)
  t306 = extract<31:24>(v3262)
  t307 = extract<23:16>(v3262)
  t308 = extract<15:8>(v3262)
  t309 = extract<63:56>(v3275)
  t310 = extract<55:48>(v3275)
  t311 = extract<47:40>(v3275)
  t312 = extract<39:32>(v3275)
  t313 = extract<31:24>(v3275)
  t314 = extract<23:16>(v3275)
  t315 = extract<15:8>(v3275)
  t316 = extract<63:56>((v3262 + v4124))
  t317 = extract<55:48>((v3262 + v4124))
  t318 = extract<47:40>((v3262 + v4124))
  t319 = extract<39:32>((v3262 + v4124))
  t320 = extract<31:24>((v3262 + v4124))
  t321 = extract<23:16>((v3262 + v4124))
  t322 = extract<15:8>((v3262 + v4124))
  t323 = extract<63:56>((v3275 + v4158))
  t324 = extract<55:48>((v3275 + v4158))
  t325 = extract<47:40>((v3275 + v4158))
  t326 = extract<39:32>((v3275 + v4158))
  t327 = extract<31:24>((v3275 + v4158))
  t328 = extract<23:16>((v3275 + v4158))
  t329 = extract<15:8>((v3275 + v4158))
  t330 = extract<63:56>(v4765)
  t331 = extract<55:48>(v4765)
  t332 = extract<47:40>(v4765)
  t333 = extract<39:32>(v4765)
  t334 = extract<31:24>(v4765)
  t335 = extract<23:16>(v4765)
  t336 = extract<15:8>(v4765)
  t337 = extract<63:56>(v4786)
  t338 = extract<55:48>(v4786)
  t339 = extract<47:40>(v4786)
  t340 = extract<39:32>(v4786)
  t341 = extract<31:24>(v4786)
  t342 = extract<23:16>(v4786)
  t343 = extract<15:8>(v4786)
  t344 = extract<63:56>(v4813)
  t345 = extract<55:48>(v4813)
  t346 = extract<47:40>(v4813)
  t347 = extract<39:32>(v4813)
  t348 = extract<31:24>(v4813)
  t349 = extract<23:16>(v4813)
  t350 = extract<15:8>(v4813)
  t351 = extract<63:56>(v4834)
  t352 = extract<55:48>(v4834)
  t353 = extract<47:40>(v4834)
  t354 = extract<39:32>(v4834)
  t355 = extract<31:24>(v4834)
  t356 = extract<23:16>(v4834)
  t357 = extract<15:8>(v4834)
  t358 = extract<63:56>(v4861)
  t359 = extract<55:48>(v4861)
  t360 = extract<47:40>(v4861)
  t361 = extract<39:32>(v4861)
  t362 = extract<31:24>(v4861)
  t363 = extract<23:16>(v4861)
  t364 = extract<15:8>(v4861)
  t365 = (v5123 - v5002)
  t366 = (extract<31:0>(v5132) + zext<?>(v5141))
  t367 = (v6239 - v6246)
  t368 = extract<63:56>(v6327)
  t369 = extract<55:48>(v6327)
  t370 = extract<47:40>(v6327)
  t371 = extract<39:32>(v6327)
  t372 = extract<31:24>(v6327)
  t373 = extract<23:16>(v6327)
  t374 = extract<15:8>(v6327)
  t375 = (extract<31:0>(v6647) & 0x11743f2e)
  t376 = (v6629 - v6622)
  t377 = (extract<31:0>(v6677) | v6654)
  t378 = (v6622 - v6615)
  t379 = (extract<31:0>(v6638) + zext<?>(v6689))
  t380 = (v6712 - v6679)
  t381 = (v6731 + 0x8ba1f97)
  t382 = extract<63:56>(v6564)
  t383 = extract<55:48>(v6564)
  t384 = extract<47:40>(v6564)
  t385 = extract<39:32>(v6564)
  t386 = extract<31:24>(v6564)
  t387 = extract<23:16>(v6564)
  t388 = extract<15:8>(v6564)
  t389 = extract<63:56>(v6847)
  t390 = extract<55:48>(v6847)
  t391 = extract<47:40>(v6847)
  t392 = extract<39:32>(v6847)
  t393 = extract<31:24>(v6847)
  t394 = extract<23:16>(v6847)
  t395 = extract<15:8>(v6847)
  t396 = extract<63:56>(v6999)
  t397 = extract<55:48>(v6999)
  t398 = extract<47:40>(v6999)
  t399 = extract<39:32>(v6999)
  t400 = extract<31:24>(v6999)
  t401 = extract<23:16>(v6999)
  t402 = extract<15:8>(v6999)
  t403 = extract<63:56>(v7128)
  t404 = extract<55:48>(v7128)
  t405 = extract<47:40>(v7128)
  t406 = extract<39:32>(v7128)
  t407 = extract<31:24>(v7128)
  t408 = extract<23:16>(v7128)
  t409 = extract<15:8>(v7128)
  t410 = extract<63:56>(v7310)
  t411 = extract<55:48>(v7310)
  t412 = extract<47:40>(v7310)
  t413 = extract<39:32>(v7310)
  t414 = extract<31:24>(v7310)
  t415 = extract<23:16>(v7310)
  t416 = extract<15:8>(v7310)
  t417 = (extract<31:0>(v7329) * 0x5ec3065b)
  t418 = extract<63:56>(v7461)
  t419 = extract<55:48>(v7461)
  t420 = extract<47:40>(v7461)
  t421 = extract<39:32>(v7461)
  t422 = extract<31:24>(v7461)
  t423 = extract<23:16>(v7461)
  t424 = extract<15:8>(v7461)
  t425 = extract<63:56>(v7496)
  t426 = extract<55:48>(v7496)
  t427 = extract<47:40>(v7496)
  t428 = extract<39:32>(v7496)
  t429 = extract<31:24>(v7496)
  t430 = extract<23:16>(v7496)
  t431 = extract<15:8>(v7496)
  t432 = extract<63:56>(v7559)
  t433 = extract<55:48>(v7559)
  t434 = extract<47:40>(v7559)
  t435 = extract<39:32>(v7559)
  t436 = extract<31:24>(v7559)
  t437 = extract<23:16>(v7559)
  t438 = extract<15:8>(v7559)
  t439 = extract<63:56>(v7594)
  t440 = extract<55:48>(v7594)
  t441 = extract<47:40>(v7594)
  t442 = extract<39:32>(v7594)
  t443 = extract<31:24>(v7594)
  t444 = extract<23:16>(v7594)
  t445 = extract<15:8>(v7594)
  t446 = extract<63:56>(v8083)
  t447 = extract<55:48>(v8083)
  t448 = extract<47:40>(v8083)
  t449 = extract<39:32>(v8083)
  t450 = extract<31:24>(v8083)
  t451 = extract<23:16>(v8083)
  t452 = extract<15:8>(v8083)
  t453 = extract<63:56>(v8059)
  t454 = extract<55:48>(v8059)
  t455 = extract<47:40>(v8059)
  t456 = extract<39:32>(v8059)
  t457 = extract<31:24>(v8059)
  t458 = extract<23:16>(v8059)
  t459 = extract<15:8>(v8059)
  t460 = extract<63:56>(v8081)
  t461 = extract<55:48>(v8081)
  t462 = extract<47:40>(v8081)
  t463 = extract<39:32>(v8081)
  t464 = extract<31:24>(v8081)
  t465 = extract<23:16>(v8081)
  t466 = extract<15:8>(v8081)
  t467 = extract<63:56>(v8067)
  t468 = extract<55:48>(v8067)
  t469 = extract<47:40>(v8067)
  t470 = extract<39:32>(v8067)
  t471 = extract<31:24>(v8067)
  t472 = extract<23:16>(v8067)
  t473 = extract<15:8>(v8067)
  t474 = extract<63:56>(v8099)
  t475 = extract<55:48>(v8099)
  t476 = extract<47:40>(v8099)
  t477 = extract<39:32>(v8099)
  t478 = extract<31:24>(v8099)
  t479 = extract<23:16>(v8099)
  t480 = extract<15:8>(v8099)
  t481 = extract<63:56>(v8089)
  t482 = extract<55:48>(v8089)
  t483 = extract<47:40>(v8089)
  t484 = extract<39:32>(v8089)
  t485 = extract<31:24>(v8089)
  t486 = extract<23:16>(v8089)
  t487 = extract<15:8>(v8089)
  t488 = extract<63:56>(v8097)
  t489 = extract<55:48>(v8097)
  t490 = extract<47:40>(v8097)
  t491 = extract<39:32>(v8097)
  t492 = extract<31:24>(v8097)
  t493 = extract<23:16>(v8097)
  t494 = extract<15:8>(v8097)
  t495 = extract<63:56>(v8311)
  t496 = extract<55:48>(v8311)
  t497 = extract<47:40>(v8311)
  t498 = extract<39:32>(v8311)
  t499 = extract<31:24>(v8311)
  t500 = extract<23:16>(v8311)
  t501 = extract<15:8>(v8311)
  t502 = (v8295 - v8311)
  t503 = extract<63:56>(v8077)
  t504 = extract<55:48>(v8077)
  t505 = extract<47:40>(v8077)
  t506 = extract<39:32>(v8077)
  t507 = extract<31:24>(v8077)
  t508 = extract<23:16>(v8077)
  t509 = extract<15:8>(v8077)
  t510 = extract<63:56>(v8286)
  t511 = extract<55:48>(v8286)
  t512 = extract<47:40>(v8286)
  t513 = extract<39:32>(v8286)
  t514 = extract<31:24>(v8286)
  t515 = extract<23:16>(v8286)
  t516 = extract<15:8>(v8286)
  t517 = extract<63:56>(v8383)
  t518 = extract<55:48>(v8383)
  t519 = extract<47:40>(v8383)
  t520 = extract<39:32>(v8383)
  t521 = extract<31:24>(v8383)
  t522 = extract<23:16>(v8383)
  t523 = extract<15:8>(v8383)
  t524 = extract<63:56>(v8409)
  t525 = extract<55:48>(v8409)
  t526 = extract<47:40>(v8409)
  t527 = extract<39:32>(v8409)
  t528 = extract<31:24>(v8409)
  t529 = extract<23:16>(v8409)
  t530 = extract<15:8>(v8409)
  t531 = extract<63:56>(v8435)
  t532 = extract<55:48>(v8435)
  t533 = extract<47:40>(v8435)
  t534 = extract<39:32>(v8435)
  t535 = extract<31:24>(v8435)
  t536 = extract<23:16>(v8435)
  t537 = extract<15:8>(v8435)
  t538 = extract<63:56>(v8483)
  t539 = extract<55:48>(v8483)
  t540 = extract<47:40>(v8483)
  t541 = extract<39:32>(v8483)
  t542 = extract<31:24>(v8483)
  t543 = extract<23:16>(v8483)
  t544 = extract<15:8>(v8483)
  t545 = extract<63:56>(v8524)
  t546 = extract<55:48>(v8524)
  t547 = extract<47:40>(v8524)
  t548 = extract<39:32>(v8524)
  t549 = extract<31:24>(v8524)
  t550 = extract<23:16>(v8524)
  t551 = extract<15:8>(v8524)
  t552 = extract<63:56>(v8550)
  t553 = extract<55:48>(v8550)
  t554 = extract<47:40>(v8550)
  t555 = extract<39:32>(v8550)
  t556 = extract<31:24>(v8550)
  t557 = extract<23:16>(v8550)
  t558 = extract<15:8>(v8550)
  t559 = extract<63:56>(v8571)
  t560 = extract<55:48>(v8571)
  t561 = extract<47:40>(v8571)
  t562 = extract<39:32>(v8571)
  t563 = extract<31:24>(v8571)
  t564 = extract<23:16>(v8571)
  t565 = extract<15:8>(v8571)
  t566 = extract<63:56>(v8592)
  t567 = extract<55:48>(v8592)
  t568 = extract<47:40>(v8592)
  t569 = extract<39:32>(v8592)
  t570 = extract<31:24>(v8592)
  t571 = extract<23:16>(v8592)
  t572 = extract<15:8>(v8592)
  t573 = extract<63:56>(v8613)
  t574 = extract<55:48>(v8613)
  t575 = extract<47:40>(v8613)
  t576 = extract<39:32>(v8613)
  t577 = extract<31:24>(v8613)
  t578 = extract<23:16>(v8613)
  t579 = extract<15:8>(v8613)
  t580 = extract<63:56>(v8634)
  t581 = extract<55:48>(v8634)
  t582 = extract<47:40>(v8634)
  t583 = extract<39:32>(v8634)
  t584 = extract<31:24>(v8634)
  t585 = extract<23:16>(v8634)
  t586 = extract<15:8>(v8634)
  t587 = extract<63:56>(v8661)
  t588 = extract<55:48>(v8661)
  t589 = extract<47:40>(v8661)
  t590 = extract<39:32>(v8661)
  t591 = extract<31:24>(v8661)
  t592 = extract<23:16>(v8661)
  t593 = extract<15:8>(v8661)
  t594 = extract<63:56>(v8682)
  t595 = extract<55:48>(v8682)
  t596 = extract<47:40>(v8682)
  t597 = extract<39:32>(v8682)
  t598 = extract<31:24>(v8682)
  t599 = extract<23:16>(v8682)
  t600 = extract<15:8>(v8682)
  t601 = extract<63:56>(v8703)
  t602 = extract<55:48>(v8703)
  t603 = extract<47:40>(v8703)
  t604 = extract<39:32>(v8703)
  t605 = extract<31:24>(v8703)
  t606 = extract<23:16>(v8703)
  t607 = extract<15:8>(v8703)
  t608 = extract<63:56>(v8721)
  t609 = extract<55:48>(v8721)
  t610 = extract<47:40>(v8721)
  t611 = extract<39:32>(v8721)
  t612 = extract<31:24>(v8721)
  t613 = extract<23:16>(v8721)
  t614 = extract<15:8>(v8721)
  t615 = extract<63:56>(v8229)
  t616 = extract<55:48>(v8229)
  t617 = extract<47:40>(v8229)
  t618 = extract<39:32>(v8229)
  t619 = extract<31:24>(v8229)
  t620 = extract<23:16>(v8229)
  t621 = extract<15:8>(v8229)
  t622 = extract<63:56>(v8368)
  t623 = extract<55:48>(v8368)
  t624 = extract<47:40>(v8368)
  t625 = extract<39:32>(v8368)
  t626 = extract<31:24>(v8368)
  t627 = extract<23:16>(v8368)
  t628 = extract<15:8>(v8368)
  t629 = (v8103 - v8368)
  t630 = (v8817 - v8435)
  t631 = extract<63:56>(v8833)
  t632 = extract<55:48>(v8833)
  t633 = extract<47:40>(v8833)
  t634 = extract<39:32>(v8833)
  t635 = extract<31:24>(v8833)
  t636 = extract<23:16>(v8833)
  t637 = extract<15:8>(v8833)
  t638 = extract<7:0>(v8833)
  t639 = (0x2 * extract<7:0>(v8833))
  t640 = (0x3 * extract<7:0>(v8833))
  t641 = (0x4 * extract<7:0>(v8833))
  t642 = (0x5 * extract<7:0>(v8833))
  t643 = (0x6 * extract<7:0>(v8833))
  t644 = (0x7 * extract<7:0>(v8833))
  t645 = (0x8 * extract<7:0>(v8833))
  t646 = (0x9 * extract<7:0>(v8833))
  t647 = (0xa * extract<7:0>(v8833))
  t648 = (0xb * extract<7:0>(v8833))
  t649 = (0xc * extract<7:0>(v8833))
  t650 = (0xd * extract<7:0>(v8833))
  t651 = (0xe * extract<7:0>(v8833))
  t652 = (0xf * extract<7:0>(v8833))
  t653 = (0x10 * extract<7:0>(v8833))
  t654 = (0x11 * extract<7:0>(v8833))
  t655 = (0x12 * extract<7:0>(v8833))
  t656 = (0x13 * extract<7:0>(v8833))
  t657 = (0x14 * extract<7:0>(v8833))
  t658 = (0x15 * extract<7:0>(v8833))
  t659 = (0x16 * extract<7:0>(v8833))
  t660 = (0x17 * extract<7:0>(v8833))
  t661 = (0x18 * extract<7:0>(v8833))
  t662 = (0x19 * extract<7:0>(v8833))
  t663 = (0x1a * extract<7:0>(v8833))
  t664 = (0x1b * extract<7:0>(v8833))
  t665 = (0x1c * extract<7:0>(v8833))
  t666 = (0x1d * extract<7:0>(v8833))
  t667 = (0x1e * extract<7:0>(v8833))
  t668 = (0x1f * extract<7:0>(v8833))
  t669 = (0x20 * extract<7:0>(v8833))
  t670 = (0x21 * extract<7:0>(v8833))
  t671 = (0x22 * extract<7:0>(v8833))
  t672 = (0x23 * extract<7:0>(v8833))
  t673 = (0x24 * extract<7:0>(v8833))
  t674 = (0x25 * extract<7:0>(v8833))
  t675 = (0x26 * extract<7:0>(v8833))
  t676 = (0x27 * extract<7:0>(v8833))
  t677 = (0x28 * extract<7:0>(v8833))
  t678 = (0x29 * extract<7:0>(v8833))
  t679 = (0x2a * extract<7:0>(v8833))
  t680 = (0x2b * extract<7:0>(v8833))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14011b591: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14271a020: mov rbp, rsp
    rbp = v2770;

    // 0x14271a02a: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14271a032: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14271a05d: mov rdx, rax
    rdx = v2827;

    // 0x14271a064: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14271a081: mov rsi, r15
    rsi = v2792;

    // 0x14271a097: imul rdi, rdx
    rdi = v2886;

    // 0x14271a0c4: mov r9, r8
    r9 = v2931;

    // 0x14271a0eb: mov rdx, r9
    rdx = v2933;

    // 0x14271a0f2: add rcx, rdi
    rcx = v2894;

    // 0x14271a108: mov r9, rdi
    r9 = v3012;

    // 0x14271a145: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14271a151: add rdi, r8
    rdi = v3062;

    // 0x14271a163: mov rdx, r9
    rdx = v3014;

    // 0x14271a16a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14271a173: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14271a184: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14271a193: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14271a1a2: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14271a1b1: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14271a1bd: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14271a1cc: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14271a1db: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14271a1ea: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14271a1f9: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14271a202: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14271a220: mov rdi, r9
    rdi = v3156;

    // 0x14271a22c: mov r8, rcx
    r8 = v3329;

    // 0x14271a23c: mov rdi, r9
    rdi = v3156;

    // 0x14271a245: mov r14, r9
    r14 = v3156;

    // 0x14271a291: mov rcx, r11
    rcx = v2864;

    // 0x14271a294: mov r9, r15
    r9 = v2792;

    // 0x14271a29a: mov rdi, rcx
    rdi = v3489;

    // 0x14271a2b5: imul r8, rdi
    r8 = v3509;

    // 0x14271a2d0: mov r8, rcx
    r8 = v3489;

    // 0x14271a2e3: imul r10, rdi
    r10 = v3580;

    // 0x14271a2fa: mov r8, rcx
    r8 = v3489;

    // 0x14271a30d: imul r10, rdi
    r10 = v3629;

    // 0x14271a324: mov r8, rcx
    r8 = v3489;

    // 0x14271a337: imul r10, rdi
    r10 = v3678;

    // 0x14271a355: mov r8, rcx
    r8 = v3489;

    // 0x14271a368: imul r11, rdi
    r11 = v3738;

    // 0x14271a37f: mov rsi, r13
    rsi = v2794;

    // 0x14271a386: mov r11, rcx
    r11 = v3489;

    // 0x14271a399: imul r13, rdi
    r13 = v3800;

    // 0x14271a3b0: mov r13, rcx
    r13 = v3489;

    // 0x14271a3c3: imul rax, rdi
    rax = v3849;

    // 0x14271a3ea: imul rax, rdi
    rax = v3896;

    // 0x14271a3f8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3156;

    // 0x14271a3fc: mov rdi, rsi
    rdi = v3910;

    // 0x14271a406: mov rcx, rdi
    rcx = v3921;

    // 0x14271a40d: mov r10, rdi
    r10 = v3921;

    // 0x14271a435: mov rdi, rsi
    rdi = v3910;

    // 0x14271a43f: mov rcx, rdi
    rcx = v3999;

    // 0x14271a446: mov rdx, rdi
    rdx = v3999;

    // 0x14271a464: mov rdi, rsi
    rdi = v3910;

    // 0x14271a46e: mov rcx, rdi
    rcx = v4057;

    // 0x14271a475: mov r13, rdi
    r13 = v4057;

    // 0x14271a4ed: mov rcx, rsi
    rcx = v4215;

    // 0x14271a4f4: mov r13, rsi
    r13 = v4215;

    // 0x14271a51f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3540;

    // 0x14271a588: mov r14, qword ptr [rbp - 0x98]
    r14 = v3184;

    // 0x14271a58f: mov rax, r14
    rax = v4358;

    // 0x14271a592: xor rax, rdx
    rax = v4356;

    // 0x14271a599: mov rcx, rax
    rcx = v4369;

    // 0x14271a5a0: mov r9, rax
    r9 = v4369;

    // 0x14271a5b7: mov rdi, r14
    rdi = v4358;

    // 0x14271a5ba: xor rdi, rax
    rdi = v4405;

    // 0x14271a5c1: mov rcx, rdi
    rcx = v4416;

    // 0x14271a5c8: mov rbx, rdi
    rbx = v4416;

    // 0x14271a5ea: mov rdx, r14
    rdx = v4358;

    // 0x14271a5ed: xor rdx, rax
    rdx = v4467;

    // 0x14271a5f4: mov rcx, rdx
    rcx = v4478;

    // 0x14271a5fb: mov rdi, rdx
    rdi = v4478;

    // 0x14271a637: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2794;

    // 0x14271a63d: mov r13, qword ptr [rbp - 0x10]
    r13 = v2827;

    // 0x14271a644: mov r15, rax
    r15 = v4571;

    // 0x14271a647: mov rax, rcx
    rax = v4509;

    // 0x14271a65a: mov rdi, r14
    rdi = v4358;

    // 0x14271a65d: xor rdi, rdx
    rdi = v4591;

    // 0x14271a664: mov rcx, rdi
    rcx = v4602;

    // 0x14271a66b: mov rbx, rdi
    rbx = v4602;

    // 0x14271a67c: mov rdx, r13
    rdx = v4569;

    // 0x14271a6b7: mov rax, rcx
    rax = v4684;

    // 0x14271a6ba: or rax, r15
    rax = v4578;

    // 0x14271a6c1: mov r12, r15
    r12 = v4578;

    // 0x14271a6cb: mov rdi, rax
    rdi = v4708;

    // 0x14271a6ce: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4338;

    // 0x14271a6d5: or rdi, rbx
    rdi = v4739;

    // 0x14271a6e9: mov rax, qword ptr [rbp - 0x38]
    rax = t1;

    // 0x14271a6ed: add rax, rcx
    rax = t2;

    // 0x14271a6f4: mov rdx, rdi
    rdx = v4743;

    // 0x14271a6f7: imul rdx, rax
    rdx = v4765;

    // 0x14271a702: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4158;

    // 0x14271a706: sub rcx, rdx
    rcx = t3;

    // 0x14271a713: add rcx, qword ptr [rax + r8]
    rcx = v4803;

    // 0x14271a71b: mov rax, rdi
    rax = v4743;

    // 0x14271a71e: imul rax, qword ptr [rbp - 0x18]
    rax = t4;

    // 0x14271a72a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4124;

    // 0x14271a72e: sub rcx, rax
    rcx = t5;

    // 0x14271a73b: add rcx, qword ptr [rax + r11]
    rcx = v4851;

    // 0x14271a74d: mov rdx, r14
    rdx = v4358;

    // 0x14271a753: mov r11, qword ptr [rbp - 0x20]
    r11 = v3197;

    // 0x14271a757: and rax, r11
    rax = t6;

    // 0x14271a75a: mov rcx, r14
    rcx = v4358;

    // 0x14271a765: shr r11, 0x26
    r11 = t7;

    // 0x14271a76d: mov r15, r14
    r15 = v4358;

    // 0x14271a770: add r11, rcx
    r11 = v4909;

    // 0x14271a780: mov r14, rsi
    r14 = v4565;

    // 0x14271a79e: add r13, rsi
    r13 = v4958;

    // 0x14271a7b2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3158;

    // 0x14271a7b9: mov r8, rdi
    r8 = v4998;

    // 0x14271a7bc: and r8, rcx
    r8 = t8;

    // 0x14271a7c2: mov rsi, r11
    rsi = v4926;

    // 0x14271a7cd: add r11, rax
    r11 = v5009;

    // 0x14271a7d5: mov rdx, rdi
    rdx = v4998;

    // 0x14271a7da: add rax, rax
    rax = v5050;

    // 0x14271a7dd: lea r13, [r11 + rdi]
    r13 = v4998;

    // 0x14271a7e1: mov rdx, r13
    rdx = v5065;

    // 0x14271a7e4: sub r13, rax
    r13 = v5065;

    // 0x14271a7ea: mov rax, r11
    rax = v5030;

    // 0x14271a7f3: mov rsi, rdi
    rsi = v4998;

    // 0x14271a7f6: shr rdi, 0x20
    rdi = t9;

    // 0x14271a801: and rdx, rcx
    rdx = t10;

    // 0x14271a804: mov rdi, rsi
    rdi = v5100;

    // 0x14271a807: shr rdi, 0x21
    rdi = t11;

    // 0x14271a80e: adc eax, edi
    rax = t12;

    // 0x14271a810: and r13, rcx
    r13 = t13;

    // 0x14271a816: sbb eax, r11d
    rax = t12;

    // 0x14271a819: shl rax, 0x21
    rax = t14;

    // 0x14271a821: sub r13, rcx
    r13 = t15;

    // 0x14271a824: add r13, rax
    r13 = t16;

    // 0x14271a827: mov r11, r13
    r11 = v5196;

    // 0x14271a834: mov r8, qword ptr [rbp - 0x58]
    r8 = v3156;

    // 0x14271a838: mov rdx, r8
    rdx = v5208;

    // 0x14271a842: mov rcx, rdx
    rcx = v5219;

    // 0x14271a849: mov rsi, rdx
    rsi = v5219;

    // 0x14271a874: mov rsi, r15
    rsi = v4924;

    // 0x14271a877: xor rsi, rax
    rsi = v5276;

    // 0x14271a87e: mov rcx, rsi
    rcx = v5287;

    // 0x14271a885: mov rdi, rsi
    rdi = v5287;

    // 0x14271a899: mov rcx, rdi
    rcx = v5327;

    // 0x14271a8b1: sub rax, rdx
    rax = v5351;

    // 0x14271a8b4: imul rax, r12
    rax = v5353;

    // 0x14271a8b8: add rax, rdx
    rax = v5361;

    // 0x14271a8d5: mov rdi, r8
    rdi = v5208;

    // 0x14271a8df: mov rcx, rdi
    rcx = v5402;

    // 0x14271a8e6: mov rdx, rdi
    rdx = v5402;

    // 0x14271a8f5: add r13, rax
    r13 = v5365;

    // 0x14271a909: mov rdi, r8
    rdi = v5208;

    // 0x14271a913: mov rcx, rdi
    rcx = v5465;

    // 0x14271a91a: mov rax, rdi
    rax = v5465;

    // 0x14271a921: shr rax, cl
    rax = v5480;

    // 0x14271a938: mov r10, r8
    r10 = v5208;

    // 0x14271a942: mov rcx, r8
    rcx = v5523;

    // 0x14271a949: mov rsi, r8
    rsi = v5523;

    // 0x14271a960: mov r9, rcx
    r9 = v5554;

    // 0x14271a97e: mov rdi, r10
    rdi = v5514;

    // 0x14271a981: mov rbx, r10
    rbx = v5514;

    // 0x14271a98b: mov rcx, rdi
    rcx = v5605;

    // 0x14271a992: mov r8, rdi
    r8 = v5605;

    // 0x14271a9a9: mov rsi, rcx
    rsi = v5636;

    // 0x14271a9ca: mov r8, rcx
    r8 = v5676;

    // 0x14271a9d4: mov r10, qword ptr [rbp - 0x48]
    r10 = v3014;

    // 0x14271a9e3: mov rdx, r14
    rdx = v4943;

    // 0x14271a9f9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2933;

    // 0x14271aa1c: mov rcx, rsi
    rcx = v5643;

    // 0x14271aa2a: mov r8, rdx
    r8 = v5810;

    // 0x14271aa37: mov rsi, rbx
    rsi = v5596;

    // 0x14271aa41: mov rcx, rsi
    rcx = v5825;

    // 0x14271aa48: mov r11, rsi
    r11 = v5825;

    // 0x14271aa55: mov rdi, r8
    rdi = v5854;

    // 0x14271aa69: mov rax, r11
    rax = v5874;

    // 0x14271aa6f: sub rax, r15
    rax = v5894;

    // 0x14271aa7c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3236;

    // 0x14271aa83: mov rbx, rsi
    rbx = v5912;

    // 0x14271aa86: xor rbx, r8
    rbx = t17;

    // 0x14271aa89: imul rbx, r8
    rbx = t18;

    // 0x14271aa8d: mov rcx, rbx
    rcx = v5923;

    // 0x14271aa90: shr rcx, 0x3c
    rcx = t19;

    // 0x14271aa94: mov rdx, rbx
    rdx = v5923;

    // 0x14271aa97: shr rdx, 0x20
    rdx = t20;

    // 0x14271aa9b: shr rdx, cl
    rdx = t21;

    // 0x14271aaab: xor rdx, rbx
    rdx = t22;

    // 0x14271aaae: imul rdx, r8
    rdx = t23;

    // 0x14271aabc: mov rbx, rsi
    rbx = v5912;

    // 0x14271aabf: mov rax, rsi
    rax = v5912;

    // 0x14271aac2: xor rbx, r8
    rbx = t24;

    // 0x14271aac5: imul rbx, r8
    rbx = t25;

    // 0x14271aac9: mov rcx, rbx
    rcx = v5986;

    // 0x14271aacc: shr rcx, 0x3c
    rcx = t26;

    // 0x14271aad0: mov rsi, rbx
    rsi = v5986;

    // 0x14271aad3: shr rsi, 0x20
    rsi = t27;

    // 0x14271aad7: shr rsi, cl
    rsi = t28;

    // 0x14271aada: xor rsi, rbx
    rsi = t29;

    // 0x14271aadd: imul rsi, r8
    rsi = t30;

    // 0x14271aae1: xor rdx, rsi
    rdx = t31;

    // 0x14271aaee: xor r12, rdx
    r12 = t32;

    // 0x14271aafb: mov rbx, rax
    rbx = v5977;

    // 0x14271aafe: xor rbx, rdx
    rbx = t33;

    // 0x14271ab01: imul rbx, rdx
    rbx = t34;

    // 0x14271ab05: mov rcx, rbx
    rcx = v6053;

    // 0x14271ab08: shr rcx, 0x3c
    rcx = t35;

    // 0x14271ab0c: mov r14, rbx
    r14 = v6053;

    // 0x14271ab0f: shr r14, 0x20
    r14 = t36;

    // 0x14271ab13: shr r14, cl
    r14 = t37;

    // 0x14271ab16: xor r14, rbx
    r14 = t38;

    // 0x14271ab19: imul r14, rdx
    r14 = t39;

    // 0x14271ab1d: xor r14, rsi
    r14 = t40;

    // 0x14271ab2a: xor rcx, r14
    rcx = t41;

    // 0x14271ab35: mov r14, qword ptr [rbp - 0x60]
    r14 = v2794;

    // 0x14271ab43: add rdi, r13
    rdi = v5435;

    // 0x14271ab5e: or rcx, r12
    rcx = t42;

    // 0x14271ab61: sete bl
    rbx = t43;

    // 0x14271ab6e: mov rdx, rax
    rdx = v5977;

    // 0x14271ab71: xor rax, r11
    rax = t44;

    // 0x14271ab74: imul rax, r11
    rax = t45;

    // 0x14271ab78: mov rcx, rax
    rcx = v6192;

    // 0x14271ab7b: shr rcx, 0x3c
    rcx = t46;

    // 0x14271ab7f: mov r12, rax
    r12 = v6192;

    // 0x14271ab82: shr r12, 0x20
    r12 = t47;

    // 0x14271ab86: shr r12, cl
    r12 = t48;

    // 0x14271ab8c: xor r12, rax
    r12 = t49;

    // 0x14271ab8f: imul r12, r11
    r12 = t50;

    // 0x14271ab93: xor r12, rsi
    r12 = t51;

    // 0x14271aba5: sete cl
    rcx = t52;

    // 0x14271aba8: mov r10, rcx
    r10 = v6263;

    // 0x14271abb5: mov r12, rdx
    r12 = v6183;

    // 0x14271abb8: xor r12, rax
    r12 = t53;

    // 0x14271abbb: imul r12, rax
    r12 = t54;

    // 0x14271abbf: mov rcx, r12
    rcx = v6278;

    // 0x14271abc2: shr rcx, 0x3c
    rcx = t55;

    // 0x14271abc6: mov rdx, r12
    rdx = v6278;

    // 0x14271abc9: shr rdx, 0x20
    rdx = t56;

    // 0x14271abcd: shr rdx, cl
    rdx = t57;

    // 0x14271abd6: xor rdx, r12
    rdx = t58;

    // 0x14271abd9: imul rdx, rax
    rdx = t59;

    // 0x14271abdd: xor rdx, rsi
    rdx = t60;

    // 0x14271abe4: mov rax, rdx
    rax = v6327;

    // 0x14271abe7: sub rax, r13
    rax = t61;

    // 0x14271abea: sub rax, r15
    rax = v6347;

    // 0x14271abed: sub rax, r9
    rax = v6355;

    // 0x14271abf0: sub rax, r8
    rax = v6363;

    // 0x14271abfd: add rcx, rax
    rcx = t62;

    // 0x14271ac04: add rdi, r8
    rdi = v6389;

    // 0x14271ac18: add rdi, rcx
    rdi = v6411;

    // 0x14271ac1b: mov r13, rdi
    r13 = v6419;

    // 0x14271ac32: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2842;

    // 0x14271ac36: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3130;

    // 0x14271ac3a: sub rcx, rsi
    rcx = t63;

    // 0x14271ac3d: add rcx, rax
    rcx = t64;

    // 0x14271ac4a: add rdx, rcx
    rdx = t65;

    // 0x14271ac4d: imul rdx, qword ptr [rbp - 0x30]
    rdx = v6471;

    // 0x14271ac52: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5770;

    // 0x14271ac59: or r12, qword ptr [rbp - 0x28]
    r12 = v5861;

    // 0x14271ac67: mov rcx, rsi
    rcx = v6451;

    // 0x14271ac6a: imul rax, rsi
    rax = t66;

    // 0x14271ac6e: sub rax, rdx
    rax = t67;

    // 0x14271ac75: add rax, rdx
    rax = v6479;

    // 0x14271ac78: add rcx, rax
    rcx = t68;

    // 0x14271ac7b: mov r14, r10
    r14 = v6309;

    // 0x14271ac7e: mov r11, r10
    r11 = v6309;

    // 0x14271ac88: mov r8, qword ptr [rbp - 0x20]
    r8 = v6155;

    // 0x14271ac8c: or r14, r8
    r14 = v6543;

    // 0x14271ac8f: neg rax
    rax = t69;

    // 0x14271ac96: add rax, rcx
    rax = v6520;

    // 0x14271aca3: mov r10, qword ptr [rbp - 0x88]
    r10 = v3158;

    // 0x14271acaa: mov rsi, r10
    rsi = v6574;

    // 0x14271acad: and rsi, rdx
    rsi = t70;

    // 0x14271acb0: add rsi, rsi
    rsi = t71;

    // 0x14271acb3: add rdx, r10
    rdx = t72;

    // 0x14271acb6: mov rcx, rdx
    rcx = v6593;

    // 0x14271acb9: sub rdx, rsi
    rdx = t73;

    // 0x14271acbc: mov rdi, r10
    rdi = v6574;

    // 0x14271acc9: and rdi, rsi
    rdi = t74;

    // 0x14271accc: and rcx, rsi
    rcx = t75;

    // 0x14271accf: and rdx, rsi
    rdx = t76;

    // 0x14271acd2: mov rsi, r10
    rsi = v6574;

    // 0x14271acd5: shr rsi, 0x23
    rsi = t77;

    // 0x14271acd9: mov r9, r10
    r9 = v6574;

    // 0x14271acdc: shr r9, 0x22
    r9 = t78;

    // 0x14271ace0: and r9d, 0x11743f2e
    r9 = t79;

    // 0x14271acec: seta bl
    rbx = t80;

    // 0x14271acef: or ebx, r9d
    rbx = t81;

    // 0x14271acff: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3958;

    // 0x14271ad0e: adc esi, 0
    rsi = t82;

    // 0x14271ad15: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5698;

    // 0x14271ad1c: mov r9b, byte ptr [rbp - 1]
    r9 = t83;

    // 0x14271ad24: sub esi, ebx
    rsi = t84;

    // 0x14271ad26: add esi, 0x8ba1f97
    rsi = t85;

    // 0x14271ad2c: shl rsi, 0x23
    rsi = t86;

    // 0x14271ad30: or rsi, rdx
    rsi = t87;

    // 0x14271ad33: mov r9, qword ptr [rbp - 0x108]
    r9 = v4660;

    // 0x14271ad41: mov r15, qword ptr [rbp - 0x160]
    r15 = v3143;

    // 0x14271ad48: sub r15, rsi
    r15 = t88;

    // 0x14271ad5e: setne bl
    rbx = t89;

    // 0x14271ad61: or bl, dil
    rbx = t89;

    // 0x14271ad64: and bl, dl
    rbx = t90;

    // 0x14271ad66: mov rdi, r12
    rdi = v6485;

    // 0x14271ad69: or rdi, r8
    rdi = v6543;

    // 0x14271ad6f: or rdx, r11
    rdx = v6530;

    // 0x14271ad72: or rdx, rdi
    rdx = v6820;

    // 0x14271ad79: add r15, rsi
    r15 = v6756;

    // 0x14271ad7c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3156;

    // 0x14271ad80: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4958;

    // 0x14271ad8b: imul rdi, qword ptr [rbp - 0x100]
    rdi = v6859;

    // 0x14271ada4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4977;

    // 0x14271adbc: sub r9, rsi
    r9 = v6889;

    // 0x14271adbf: add rdi, rsi
    rdi = v6897;

    // 0x14271add3: add rsi, r9
    rsi = v6927;

    // 0x14271ade8: mov r11, qword ptr [rbp - 0x118]
    r11 = v4834;

    // 0x14271adef: add rdi, r11
    rdi = t91;

    // 0x14271adf2: mov r9, qword ptr [rbp - 0x18]
    r9 = t4;

    // 0x14271adf6: sub r9, r11
    r9 = t92;

    // 0x14271adf9: mov r11, qword ptr [rbp - 0x68]
    r11 = v4861;

    // 0x14271ae01: add rdi, r11
    rdi = v6955;

    // 0x14271ae04: sub r9, r11
    r9 = v6965;

    // 0x14271ae0b: add r9, rdi
    r9 = v6979;

    // 0x14271ae0e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5676;

    // 0x14271ae1c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4321;

    // 0x14271ae23: sub r10, rdi
    r10 = v6574;

    // 0x14271ae26: mov bl, byte ptr [rbp - 3]
    rbx = t89;

    // 0x14271ae32: mov r11, qword ptr [rbp - 0x158]
    r11 = v2673;

    // 0x14271ae4c: setne al
    rax = t93;

    // 0x14271ae4f: or al, bl
    rax = t93;

    // 0x14271ae51: and al, cl
    rax = t93;

    // 0x14271ae56: or rsi, r14
    rsi = v7115;

    // 0x14271ae59: imul r10, rsi
    r10 = v7018;

    // 0x14271ae5d: add r10, rdi
    r10 = v7124;

    // 0x14271ae82: mov r8, qword ptr [rbp - 0x60]
    r8 = v2794;

    // 0x14271ae93: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2842;

    // 0x14271aea0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3070;

    // 0x14271aea4: lea rax, [rcx + r9]
    rax = v7180;

    // 0x14271aebd: mov r13, qword ptr [rbp - 0x90]
    r13 = v4338;

    // 0x14271aec8: add rdi, rbx
    rdi = v7170;

    // 0x14271aecb: mov rax, qword ptr [rbp - 0x180]
    rax = v3171;

    // 0x14271aed2: sub rbx, rax
    rbx = t94;

    // 0x14271aed5: add rbx, r10
    rbx = t95;

    // 0x14271aee2: add r10, rbx
    r10 = t96;

    // 0x14271aee5: imul r10, qword ptr [rbp - 0x30]
    r10 = v7250;

    // 0x14271aef4: imul rbx, rax
    rbx = t97;

    // 0x14271aef8: sub rbx, r10
    rbx = t98;

    // 0x14271aefb: mov rcx, r12
    rcx = v6485;

    // 0x14271af02: add rbx, r10
    rbx = v7258;

    // 0x14271af05: add rax, rbx
    rax = t99;

    // 0x14271af08: neg rbx
    rbx = t100;

    // 0x14271af0f: add rbx, rax
    rbx = v7290;

    // 0x14271af19: mov rax, qword ptr [rbp - 0x188]
    rax = v3223;

    // 0x14271af20: imul r10d, eax, 0x5ec3065b
    r10 = t101;

    // 0x14271af27: mov r12, qword ptr [rbp - 0x98]
    r12 = v3184;

    // 0x14271af2e: sub r10, r12
    r10 = v7332;

    // 0x14271af43: add r12, r10
    r12 = v7346;

    // 0x14271af46: sub rbx, r10
    rbx = v7352;

    // 0x14271af4d: add rbx, r12
    rbx = v7356;

    // 0x14271af57: mov r10, qword ptr [rbp - 0x70]
    r10 = v4813;

    // 0x14271af65: add r10, rbx
    r10 = t102;

    // 0x14271af68: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4765;

    // 0x14271af6c: mov r12, qword ptr [rbp - 0x150]
    r12 = v4786;

    // 0x14271af73: sub rbx, r12
    rbx = t103;

    // 0x14271af76: add r15, r12
    r15 = t104;

    // 0x14271af7d: sub rbx, r10
    rbx = v7411;

    // 0x14271af80: add r15, r10
    r15 = v7419;

    // 0x14271af8d: add r10, r15
    r10 = t105;

    // 0x14271af94: add r10, rbx
    r10 = v7449;

    // 0x14271af9e: mov r10, qword ptr [rbp - 0x190]
    r10 = v3210;

    // 0x14271afa5: mov rbx, qword ptr [rbp - 0x168]
    rbx = v4291;

    // 0x14271afac: sub r10, rbx
    r10 = v7480;

    // 0x14271afaf: imul r10, rsi
    r10 = v7484;

    // 0x14271afb3: add r10, rbx
    r10 = v7492;

    // 0x14271afbd: mov rbx, rax
    rbx = v7329;

    // 0x14271afc0: mov rax, qword ptr [rbp - 0x170]
    rax = v4276;

    // 0x14271afc7: sub rax, rbx
    rax = t106;

    // 0x14271afce: mov r12, rcx
    r12 = v7276;

    // 0x14271afdb: imul r10, rbx
    r10 = t107;

    // 0x14271afdf: add rbx, rax
    rbx = v7515;

    // 0x14271afe2: sub r10, rax
    r10 = v7535;

    // 0x14271afe9: add r10, rbx
    r10 = v7539;

    // 0x14271aff3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3236;

    // 0x14271affa: mov rax, qword ptr [rbp - 0x178]
    rax = v4306;

    // 0x14271b001: sub r10, rax
    r10 = v7578;

    // 0x14271b004: imul r10, rsi
    r10 = v7582;

    // 0x14271b008: add r10, rax
    r10 = v7590;

    // 0x14271b01c: mov r15, r8
    r15 = v7159;

    // 0x14271b022: mov rbx, qword ptr [rbp - 0x198]
    rbx = v3249;

    // 0x14271b029: sub rbx, rsi
    rbx = t108;

    // 0x14271b036: add r10, rbx
    r10 = t109;

    // 0x14271b04a: add rdx, r10
    rdx = v7650;

    // 0x14271b054: mov rax, qword ptr [rbp - 0x50]
    rax = v6699;

    // 0x14271b058: mov r8, qword ptr [rbp - 0x18]
    r8 = v7182;

    // 0x14271b070: add r9, rdx
    r9 = v7699;

    // 0x14271b07d: sub rcx, r9
    rcx = v7711;

    // 0x14271b085: mov rax, qword ptr [rbp - 0x48]
    rax = v6327;

    // 0x14271b089: sub rax, r9
    rax = v7725;

    // 0x14271b08c: sub rax, rcx
    rax = v7727;

    // 0x14271b099: add rsi, rax
    rsi = t110;

    // 0x14271b0a4: add rdx, r8
    rdx = v7679;

    // 0x14271b0a7: add rdx, rcx
    rdx = v7757;

    // 0x14271b0b7: add rax, rsi
    rax = v7775;

    // 0x14271b106: add rcx, rax
    rcx = v7848;

    // 0x14271b128: add rcx, rax
    rcx = v7881;

    // 0x14271b12b: imul rcx, qword ptr [rbp - 0x148]
    rcx = v7883;

    // 0x14271b14f: sub rax, rdx
    rax = v7895;

    // 0x14271b163: sub rax, rsi
    rax = v7925;

    // 0x14271b17a: add rdi, rdx
    rdi = v7969;

    // 0x14271b17d: add rdi, rsi
    rdi = v7977;

    // 0x14271b180: add rdi, r8
    rdi = v7985;

    // 0x14271b197: mov r12, r11
    r12 = v7042;

    // 0x14271b1a1: pop rbp
    rbp = v2057;

    // 0x1403a49a3: mov rsp, r12
    rsp = v8019;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6564;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6847;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6939;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6999;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7128;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7310;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7376;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7461;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7496;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7559;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7594;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7658;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140156a7e: mov rdi, r8
    rdi = v8053;

    // 0x140156a81: mov rbp, rcx
    rbp = v8047;

    // 0x140156a8e: imul r8, rax
    r8 = t111;

    // 0x140156a92: mov r10, r8
    r10 = v8235;

    // 0x140156a95: shr r10, 0x20
    r10 = t112;

    // 0x140156a99: mov rcx, r8
    rcx = v8235;

    // 0x140156a9c: shr rcx, 0x3c
    rcx = t113;

    // 0x140156aa0: shr r10, cl
    r10 = t114;

    // 0x140156aa8: xor r10, r8
    r10 = t115;

    // 0x140156aab: imul r10, rax
    r10 = t116;

    // 0x140156aaf: xor r10, rdi
    r10 = t117;

    // 0x140156ab2: mov r14, r9
    r14 = v8077;

    // 0x140156ab5: sub r14, rbp
    r14 = t118;

    // 0x140156ac2: imul rax, r10
    rax = t119;

    // 0x140156ad0: xor rcx, rax
    rcx = t120;

    // 0x140156afc: imul rax, r10
    rax = t121;

    // 0x140156b0a: xor rbx, rax
    rbx = t122;

    // 0x140156b17: imul rax, r10
    rax = t123;

    // 0x140156b25: xor rcx, rax
    rcx = t124;

    // 0x140156b37: imul rax, r10
    rax = t125;

    // 0x140156b45: xor rcx, rax
    rcx = t126;

    // 0x140156b57: imul rax, r10
    rax = t127;

    // 0x140156b65: xor rcx, rax
    rcx = t128;

    // 0x140156b7a: imul rax, r10
    rax = t129;

    // 0x140156b88: xor rcx, rdi
    rcx = t130;

    // 0x140156b8b: xor rcx, rax
    rcx = t131;

    // 0x140156b98: imul rax, r10
    rax = t132;

    // 0x140156ba6: xor rdx, rax
    rdx = t133;

    // 0x140156bbb: imul rax, r10
    rax = t134;

    // 0x140156bc9: xor r15, rax
    r15 = t135;

    // 0x140156bd6: imul rax, r10
    rax = t136;

    // 0x140156be4: xor rdx, rax
    rdx = t137;

    // 0x140156bf9: imul rax, r10
    rax = t138;

    // 0x140156c04: sub rdx, rax
    rdx = t139;

    // 0x140156c16: sub rdx, rax
    rdx = t140;

    // 0x140156c28: sub rdx, rax
    rdx = t141;

    // 0x140156c3a: sub rdx, rax
    rdx = t142;

    // 0x140156c4c: sub rdx, rax
    rdx = t143;

    // 0x140156c61: imul rax, r10
    rax = t144;

    // 0x140156c6c: sub rdx, rax
    rdx = t145;

    // 0x140156c7e: sub rdx, rax
    rdx = t146;

    // 0x140156c93: and rax, rcx
    rax = t147;

    // 0x140156c9b: shr rcx, 0x33
    rcx = t148;

    // 0x140156ca4: mov r13, rbp
    r13 = v8231;

    // 0x140156cc1: mov rcx, qword ptr [rsp + 0x68]
    rcx = v8383;

    // 0x140156cc6: shr r14, cl
    r14 = t149;

    // 0x140156cc9: shl r14, 5
    r14 = t150;

    // 0x140156ccd: lea rsi, [r14 + r13]
    rsi = t151;

    // 0x140156cd1: mov rax, qword ptr [rsp + 0x28]
    rax = v8077;

    // 0x140156cd6: lea rdi, [rax - 0x20]
    rdi = t152;

    // 0x140156cda: mov rbp, rdi
    rbp = v8803;

    // 0x140156cdd: sub rbp, r13
    rbp = t153;

    // 0x140156ce0: mov rcx, qword ptr [rsp + 0x48]
    rcx = v8409;

    // 0x140156ce5: sar rbp, cl
    rbp = t154;

    // 0x140156da8: mov rax, qword ptr [rsp + 0x50]
    rax = v8703;

    // 0x140156db2: mov rcx, qword ptr [rsp + 0x38]
    rcx = v8721;

    // 0x140156db7: mov rdx, r13
    rdx = v8739;

    // 0x140156dba: mov r8, rdi
    r8 = v8803;

    // 0x140156dbd: mov r9, rsi
    r9 = v8799;

    // 0x140156dc0: call qword ptr [rsp + 0xa8]
    rsp = 0x7fff001feeb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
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
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140405386: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14011b5a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14011b5b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14271a01f: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14271a044: cmp r13, rax
    *(bytes<0>*)<sym> = 0x63ba891ba4c079cf;

    // 0x14271a047: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14271a057: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x63ba891ba4c079d0;

    // 0x14271a060: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2827;

    // 0x14271a06c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2842;

    // 0x14271a0a5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe62d19f97654e5e1;

    // 0x14271a0ac: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14271a0bd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe62d19f97654e5e2;

    // 0x14271a0ee: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2933;

    // 0x14271a101: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc013d0ab0003fa52;

    // 0x14271a149: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3070;

    // 0x14271a166: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3014;

    // 0x14271a16f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t239;
    *(uint8_t*)0x7fff001fede6 = t240;
    *(uint8_t*)0x7fff001fede5 = t241;
    *(uint8_t*)0x7fff001fede4 = t242;
    *(uint8_t*)0x7fff001fede3 = t243;
    *(uint8_t*)0x7fff001fede2 = t244;
    *(uint8_t*)0x7fff001fede1 = t245;
    *(uint64_t*)0x7fff001fede0 = v3130;

    // 0x14271a178: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t246;
    *(uint8_t*)0x7fff001fecd6 = t247;
    *(uint8_t*)0x7fff001fecd5 = t248;
    *(uint8_t*)0x7fff001fecd4 = t249;
    *(uint8_t*)0x7fff001fecd3 = t250;
    *(uint8_t*)0x7fff001fecd2 = t251;
    *(uint8_t*)0x7fff001fecd1 = t252;
    *(uint64_t*)0x7fff001fecd0 = v3143;

    // 0x14271a18c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t253;
    *(uint8_t*)0x7fff001fedae = t254;
    *(uint8_t*)0x7fff001fedad = t255;
    *(uint8_t*)0x7fff001fedac = t256;
    *(uint8_t*)0x7fff001fedab = t257;
    *(uint8_t*)0x7fff001fedaa = t258;
    *(uint8_t*)0x7fff001feda9 = t259;
    *(uint64_t*)0x7fff001feda8 = v3158;

    // 0x14271a19b: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t260;
    *(uint8_t*)0x7fff001fecb6 = t261;
    *(uint8_t*)0x7fff001fecb5 = t262;
    *(uint8_t*)0x7fff001fecb4 = t263;
    *(uint8_t*)0x7fff001fecb3 = t264;
    *(uint8_t*)0x7fff001fecb2 = t265;
    *(uint8_t*)0x7fff001fecb1 = t266;
    *(uint64_t*)0x7fff001fecb0 = v3171;

    // 0x14271a1aa: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3184;

    // 0x14271a1b9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t267;
    *(uint8_t*)0x7fff001fee16 = t268;
    *(uint8_t*)0x7fff001fee15 = t269;
    *(uint8_t*)0x7fff001fee14 = t270;
    *(uint8_t*)0x7fff001fee13 = t271;
    *(uint8_t*)0x7fff001fee12 = t272;
    *(uint8_t*)0x7fff001fee11 = t273;
    *(uint64_t*)0x7fff001fee10 = v3197;

    // 0x14271a1c5: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t274;
    *(uint8_t*)0x7fff001feca6 = t275;
    *(uint8_t*)0x7fff001feca5 = t276;
    *(uint8_t*)0x7fff001feca4 = t277;
    *(uint8_t*)0x7fff001feca3 = t278;
    *(uint8_t*)0x7fff001feca2 = t279;
    *(uint8_t*)0x7fff001feca1 = t280;
    *(uint64_t*)0x7fff001feca0 = v3210;

    // 0x14271a1d4: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t281;
    *(uint8_t*)0x7fff001fecae = t282;
    *(uint8_t*)0x7fff001fecad = t283;
    *(uint8_t*)0x7fff001fecac = t284;
    *(uint8_t*)0x7fff001fecab = t285;
    *(uint8_t*)0x7fff001fecaa = t286;
    *(uint8_t*)0x7fff001feca9 = t287;
    *(uint64_t*)0x7fff001feca8 = v3223;

    // 0x14271a1e3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t288;
    *(uint8_t*)0x7fff001fed96 = t289;
    *(uint8_t*)0x7fff001fed95 = t290;
    *(uint8_t*)0x7fff001fed94 = t291;
    *(uint8_t*)0x7fff001fed93 = t292;
    *(uint8_t*)0x7fff001fed92 = t293;
    *(uint8_t*)0x7fff001fed91 = t294;
    *(uint64_t*)0x7fff001fed90 = v3236;

    // 0x14271a1f2: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t295;
    *(uint8_t*)0x7fff001fec9e = t296;
    *(uint8_t*)0x7fff001fec9d = t297;
    *(uint8_t*)0x7fff001fec9c = t298;
    *(uint8_t*)0x7fff001fec9b = t299;
    *(uint8_t*)0x7fff001fec9a = t300;
    *(uint8_t*)0x7fff001fec99 = t301;
    *(uint64_t*)0x7fff001fec98 = v3249;

    // 0x14271a1fe: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t302;
    *(uint8_t*)0x7fff001fee1e = t303;
    *(uint8_t*)0x7fff001fee1d = t304;
    *(uint8_t*)0x7fff001fee1c = t305;
    *(uint8_t*)0x7fff001fee1b = t306;
    *(uint8_t*)0x7fff001fee1a = t307;
    *(uint8_t*)0x7fff001fee19 = t308;
    *(uint64_t*)0x7fff001fee18 = v3262;

    // 0x14271a20a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t309;
    *(uint8_t*)0x7fff001fedfe = t310;
    *(uint8_t*)0x7fff001fedfd = t311;
    *(uint8_t*)0x7fff001fedfc = t312;
    *(uint8_t*)0x7fff001fedfb = t313;
    *(uint8_t*)0x7fff001fedfa = t314;
    *(uint8_t*)0x7fff001fedf9 = t315;
    *(uint64_t*)0x7fff001fedf8 = v3275;

    // 0x14271a20e: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0x6a;
    *(uint64_t*)0x7fff001ff008 = v3087;

    // 0x14271a21c: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3156;

    // 0x14271a25c: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xfffffffffffff800;

    // 0x14271a265: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x2f38e27cf;

    // 0x14271a27d: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x87;
    *(uint8_t*)0x7fff001fed8e = 0x13;
    *(uint8_t*)0x7fff001fed8d = 0xca;
    *(uint8_t*)0x7fff001fed8c = 0x32;
    *(uint8_t*)0x7fff001fed8b = 0xf3;
    *(uint8_t*)0x7fff001fed8a = 0x8e;
    *(uint8_t*)0x7fff001fed89 = 0x23;
    *(uint64_t*)0x7fff001fed88 = v3458;

    // 0x14271a2bf: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3540;

    // 0x14271a341: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x14271a382: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x8a;
    *(uint8_t*)0x7fff001fedd6 = 0xf2;
    *(uint8_t*)0x7fff001fedd5 = 0x5b;
    *(uint8_t*)0x7fff001fedd4 = 0x16;
    *(uint8_t*)0x7fff001fedd3 = 0xf2;
    *(uint8_t*)0x7fff001fedd2 = 0x58;
    *(uint8_t*)0x7fff001fedd1 = 0xec;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x14271a41d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xb4;
    *(uint8_t*)0x7fff001fecfe = 0x91;
    *(uint8_t*)0x7fff001fecfd = 0x43;
    *(uint8_t*)0x7fff001fecfc = 0x7;
    *(uint8_t*)0x7fff001fecfb = 0xc6;
    *(uint8_t*)0x7fff001fecfa = 0xa6;
    *(uint8_t*)0x7fff001fecf9 = 0xb0;
    *(uint64_t*)0x7fff001fecf8 = v3958;

    // 0x14271a4b5: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4124;

    // 0x14271a4b9: add qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t316;
    *(uint8_t*)0x7fff001fee1e = t317;
    *(uint8_t*)0x7fff001fee1d = t318;
    *(uint8_t*)0x7fff001fee1c = t319;
    *(uint8_t*)0x7fff001fee1b = t320;
    *(uint8_t*)0x7fff001fee1a = t321;
    *(uint8_t*)0x7fff001fee19 = t322;
    *(uint64_t*)0x7fff001fee18 = t4;

    // 0x14271a4cc: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4158;

    // 0x14271a4d0: add qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t323;
    *(uint8_t*)0x7fff001fedfe = t324;
    *(uint8_t*)0x7fff001fedfd = t325;
    *(uint8_t*)0x7fff001fedfc = t326;
    *(uint8_t*)0x7fff001fedfb = t327;
    *(uint8_t*)0x7fff001fedfa = t328;
    *(uint8_t*)0x7fff001fedf9 = t329;
    *(uint64_t*)0x7fff001fedf8 = t1;

    // 0x14271a512: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7e036d34b08ae41a;

    // 0x14271a527: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4276;

    // 0x14271a53c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4291;

    // 0x14271a551: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4306;

    // 0x14271a566: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4321;

    // 0x14271a577: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4338;

    // 0x14271a612: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x60;
    *(uint8_t*)0x7fff001fed16 = 0x38;
    *(uint8_t*)0x7fff001fed15 = 0x85;
    *(uint8_t*)0x7fff001fed14 = 0xd5;
    *(uint8_t*)0x7fff001fed13 = 0x12;
    *(uint8_t*)0x7fff001fed12 = 0xd6;
    *(uint8_t*)0x7fff001fed11 = 0x4c;
    *(uint64_t*)0x7fff001fed10 = v4509;

    // 0x14271a630: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x3b;
    *(uint8_t*)0x7fff001fed0e = 0x21;
    *(uint8_t*)0x7fff001fed0d = 0x9a;
    *(uint8_t*)0x7fff001fed0c = 0xd3;
    *(uint8_t*)0x7fff001fed0b = 0x8;
    *(uint8_t*)0x7fff001fed0a = 0x4d;
    *(uint8_t*)0x7fff001fed09 = 0xbf;
    *(uint64_t*)0x7fff001fed08 = v4547;

    // 0x14271a691: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xe;
    *(uint8_t*)0x7fff001fed2e = 0x61;
    *(uint8_t*)0x7fff001fed2d = 0x47;
    *(uint8_t*)0x7fff001fed2c = 0x65;
    *(uint8_t*)0x7fff001fed2b = 0x95;
    *(uint8_t*)0x7fff001fed2a = 0x2d;
    *(uint8_t*)0x7fff001fed29 = 0xe8;
    *(uint64_t*)0x7fff001fed28 = v4660;

    // 0x14271a6a5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4684;

    // 0x14271a6bd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4708;

    // 0x14271a6c4: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4578;

    // 0x14271a6d8: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4743;

    // 0x14271a6f0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t330;
    *(uint8_t*)0x7fff001fedfe = t331;
    *(uint8_t*)0x7fff001fedfd = t332;
    *(uint8_t*)0x7fff001fedfc = t333;
    *(uint8_t*)0x7fff001fedfb = t334;
    *(uint8_t*)0x7fff001fedfa = t335;
    *(uint8_t*)0x7fff001fedf9 = t336;
    *(uint64_t*)0x7fff001fedf8 = v4765;

    // 0x14271a6fb: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t337;
    *(uint8_t*)0x7fff001fece6 = t338;
    *(uint8_t*)0x7fff001fece5 = t339;
    *(uint8_t*)0x7fff001fece4 = t340;
    *(uint8_t*)0x7fff001fece3 = t341;
    *(uint8_t*)0x7fff001fece2 = t342;
    *(uint8_t*)0x7fff001fece1 = t343;
    *(uint64_t*)0x7fff001fece0 = v4786;

    // 0x14271a717: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t344;
    *(uint8_t*)0x7fff001fedc6 = t345;
    *(uint8_t*)0x7fff001fedc5 = t346;
    *(uint8_t*)0x7fff001fedc4 = t347;
    *(uint8_t*)0x7fff001fedc3 = t348;
    *(uint8_t*)0x7fff001fedc2 = t349;
    *(uint8_t*)0x7fff001fedc1 = t350;
    *(uint64_t*)0x7fff001fedc0 = v4813;

    // 0x14271a723: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t351;
    *(uint8_t*)0x7fff001fed1e = t352;
    *(uint8_t*)0x7fff001fed1d = t353;
    *(uint8_t*)0x7fff001fed1c = t354;
    *(uint8_t*)0x7fff001fed1b = t355;
    *(uint8_t*)0x7fff001fed1a = t356;
    *(uint8_t*)0x7fff001fed19 = t357;
    *(uint64_t*)0x7fff001fed18 = v4834;

    // 0x14271a73f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t358;
    *(uint8_t*)0x7fff001fedce = t359;
    *(uint8_t*)0x7fff001fedcd = t360;
    *(uint8_t*)0x7fff001fedcc = t361;
    *(uint8_t*)0x7fff001fedcb = t362;
    *(uint8_t*)0x7fff001fedca = t363;
    *(uint8_t*)0x7fff001fedc9 = t364;
    *(uint64_t*)0x7fff001fedc8 = v4861;

    // 0x14271a783: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xb1;
    *(uint8_t*)0x7fff001fed3e = 0x4f;
    *(uint8_t*)0x7fff001fed3d = 0x49;
    *(uint8_t*)0x7fff001fed3c = 0xcc;
    *(uint8_t*)0x7fff001fed3b = 0x31;
    *(uint8_t*)0x7fff001fed3a = 0x4e;
    *(uint8_t*)0x7fff001fed39 = 0x7c;
    *(uint64_t*)0x7fff001fed38 = v4936;

    // 0x14271a797: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x80;
    *(uint8_t*)0x7fff001fed4e = 0x32;
    *(uint8_t*)0x7fff001fed4d = 0x23;
    *(uint8_t*)0x7fff001fed4c = 0x62;
    *(uint8_t*)0x7fff001fed4b = 0xca;
    *(uint8_t*)0x7fff001fed4a = 0xe6;
    *(uint8_t*)0x7fff001fed49 = 0xc2;
    *(uint64_t*)0x7fff001fed48 = v4958;

    // 0x14271a7a1: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x80;
    *(uint8_t*)0x7fff001fed46 = 0x32;
    *(uint8_t*)0x7fff001fed45 = 0x23;
    *(uint8_t*)0x7fff001fed44 = 0x62;
    *(uint8_t*)0x7fff001fed43 = 0xca;
    *(uint8_t*)0x7fff001fed42 = 0xe6;
    *(uint8_t*)0x7fff001fed41 = 0xc2;
    *(uint64_t*)0x7fff001fed40 = v4977;

    // 0x14271a80b: cmp rdx, r8
    *(bytes<0>*)<sym> = t365;

    // 0x14271a80e: adc eax, edi
    *(bytes<0>*)<sym> = t366;

    // 0x14271a813: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14271a89c: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x1a;
    *(uint8_t*)0x7fff001fed26 = 0xf6;
    *(uint8_t*)0x7fff001fed25 = 0xe8;
    *(uint8_t*)0x7fff001fed24 = 0xfa;
    *(uint8_t*)0x7fff001fed23 = 0xf7;
    *(uint8_t*)0x7fff001fed22 = 0xd0;
    *(uint8_t*)0x7fff001fed21 = 0x34;
    *(uint64_t*)0x7fff001fed20 = v5327;

    // 0x14271a963: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x1c;
    *(uint8_t*)0x7fff001fed56 = 0x27;
    *(uint8_t*)0x7fff001fed55 = 0x9a;
    *(uint8_t*)0x7fff001fed54 = 0x64;
    *(uint8_t*)0x7fff001fed53 = 0xe7;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0x4d;
    *(uint64_t*)0x7fff001fed50 = v5554;

    // 0x14271a9ac: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x68;
    *(uint8_t*)0x7fff001fed5e = 0x6c;
    *(uint8_t*)0x7fff001fed5d = 0xfa;
    *(uint8_t*)0x7fff001fed5c = 0xe1;
    *(uint8_t*)0x7fff001fed5b = 0x45;
    *(uint8_t*)0x7fff001fed5a = 0xfc;
    *(uint8_t*)0x7fff001fed59 = 0x99;
    *(uint64_t*)0x7fff001fed58 = v5636;

    // 0x14271a9cd: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x6d;
    *(uint8_t*)0x7fff001fed6e = 0x6;
    *(uint8_t*)0x7fff001fed6d = 0xa8;
    *(uint8_t*)0x7fff001fed6c = 0x6d;
    *(uint8_t*)0x7fff001fed6b = 0x12;
    *(uint8_t*)0x7fff001fed6a = 0xca;
    *(uint8_t*)0x7fff001fed69 = 0xf6;
    *(uint64_t*)0x7fff001fed68 = v5676;

    // 0x14271a9dc: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5698;

    // 0x14271a9ee: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x14271a9f6: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x60;

    // 0x14271aa11: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5770;

    // 0x14271aa62: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0xd;
    *(uint8_t*)0x7fff001fed06 = 0x18;
    *(uint8_t*)0x7fff001fed05 = 0x6e;
    *(uint8_t*)0x7fff001fed04 = 0xd3;
    *(uint8_t*)0x7fff001fed03 = 0x52;
    *(uint8_t*)0x7fff001fed02 = 0x78;
    *(uint8_t*)0x7fff001fed01 = 0xd5;
    *(uint64_t*)0x7fff001fed00 = v5874;

    // 0x14271ab2d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5861;

    // 0x14271ab56: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6155;

    // 0x14271aba2: cmp r12, rax
    *(bytes<0>*)<sym> = t367;

    // 0x14271abe0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t368;
    *(uint8_t*)0x7fff001fedee = t369;
    *(uint8_t*)0x7fff001feded = t370;
    *(uint8_t*)0x7fff001fedec = t371;
    *(uint8_t*)0x7fff001fedeb = t372;
    *(uint8_t*)0x7fff001fedea = t373;
    *(uint8_t*)0x7fff001fede9 = t374;
    *(uint64_t*)0x7fff001fede8 = v6327;

    // 0x14271ac1e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xb9;
    *(uint8_t*)0x7fff001fed76 = 0xe7;
    *(uint8_t*)0x7fff001fed75 = 0xd0;
    *(uint8_t*)0x7fff001fed74 = 0xd1;
    *(uint8_t*)0x7fff001fed73 = 0xd9;
    *(uint8_t*)0x7fff001fed72 = 0x9e;
    *(uint8_t*)0x7fff001fed71 = 0xe6;
    *(uint64_t*)0x7fff001fed70 = v6419;

    // 0x14271ac81: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6309;

    // 0x14271ace0: and r9d, 0x11743f2e
    *(bytes<0>*)<sym> = t375;

    // 0x14271ace9: cmp rdx, rcx
    *(bytes<0>*)<sym> = t376;

    // 0x14271acef: or ebx, r9d
    *(bytes<0>*)<sym> = t377;

    // 0x14271acf2: cmp rcx, rdi
    *(bytes<0>*)<sym> = t378;

    // 0x14271ad0a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6699;

    // 0x14271ad0e: adc esi, 0
    *(bytes<0>*)<sym> = t379;

    // 0x14271ad20: mov byte ptr [rcx + rdi], r9b
    *(uint8_t*)0x7fff001fedb0 = 0x74;

    // 0x14271ad24: sub esi, ebx
    *(bytes<0>*)<sym> = t380;

    // 0x14271ad26: add esi, 0x8ba1f97
    *(bytes<0>*)<sym> = t381;

    // 0x14271ae39: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = 0xb9;
    *(uint8_t*)0x7fff001fee46 = 0xe7;
    *(uint8_t*)0x7fff001fee45 = 0xd0;
    *(uint8_t*)0x7fff001fee44 = 0xd1;
    *(uint8_t*)0x7fff001fee43 = 0xd9;
    *(uint8_t*)0x7fff001fee42 = 0x9e;
    *(uint8_t*)0x7fff001fee41 = 0xe6;
    *(uint64_t*)0x7fff001fee40 = v6427;

    // 0x14271ae3c: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t382;
    *(uint8_t*)0x7fff001fee4e = t383;
    *(uint8_t*)0x7fff001fee4d = t384;
    *(uint8_t*)0x7fff001fee4c = t385;
    *(uint8_t*)0x7fff001fee4b = t386;
    *(uint8_t*)0x7fff001fee4a = t387;
    *(uint8_t*)0x7fff001fee49 = t388;
    *(uint64_t*)0x7fff001fee48 = v6564;

    // 0x14271ae40: mov qword ptr [r11 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t389;
    *(uint8_t*)0x7fff001fee76 = t390;
    *(uint8_t*)0x7fff001fee75 = t391;
    *(uint8_t*)0x7fff001fee74 = t392;
    *(uint8_t*)0x7fff001fee73 = t393;
    *(uint8_t*)0x7fff001fee72 = t394;
    *(uint8_t*)0x7fff001fee71 = t395;
    *(uint64_t*)0x7fff001fee70 = v6847;

    // 0x14271ae44: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6939;

    // 0x14271ae48: mov qword ptr [r11 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t396;
    *(uint8_t*)0x7fff001fee96 = t397;
    *(uint8_t*)0x7fff001fee95 = t398;
    *(uint8_t*)0x7fff001fee94 = t399;
    *(uint8_t*)0x7fff001fee93 = t400;
    *(uint8_t*)0x7fff001fee92 = t401;
    *(uint8_t*)0x7fff001fee91 = t402;
    *(uint64_t*)0x7fff001fee90 = v6999;

    // 0x14271ae60: mov qword ptr [r11 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t403;
    *(uint8_t*)0x7fff001feece = t404;
    *(uint8_t*)0x7fff001feecd = t405;
    *(uint8_t*)0x7fff001feecc = t406;
    *(uint8_t*)0x7fff001feecb = t407;
    *(uint8_t*)0x7fff001feeca = t408;
    *(uint8_t*)0x7fff001feec9 = t409;
    *(uint64_t*)0x7fff001feec8 = v7128;

    // 0x14271aea8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x7c;
    *(uint8_t*)0x7fff001fee1e = 0xbd;
    *(uint8_t*)0x7fff001fee1d = 0x50;
    *(uint8_t*)0x7fff001fee1c = 0x10;
    *(uint8_t*)0x7fff001fee1b = 0xfb;
    *(uint8_t*)0x7fff001fee1a = 0x60;
    *(uint8_t*)0x7fff001fee19 = 0x84;
    *(uint64_t*)0x7fff001fee18 = v7182;

    // 0x14271aeaf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x7c;
    *(uint8_t*)0x7fff001fedf6 = 0xbd;
    *(uint8_t*)0x7fff001fedf5 = 0x50;
    *(uint8_t*)0x7fff001fedf4 = 0x12;
    *(uint8_t*)0x7fff001fedf3 = 0x3b;
    *(uint8_t*)0x7fff001fedf2 = 0x60;
    *(uint8_t*)0x7fff001fedf1 = 0xc1;
    *(uint64_t*)0x7fff001fedf0 = v7195;

    // 0x14271af12: mov qword ptr [r11 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t410;
    *(uint8_t*)0x7fff001fef2e = t411;
    *(uint8_t*)0x7fff001fef2d = t412;
    *(uint8_t*)0x7fff001fef2c = t413;
    *(uint8_t*)0x7fff001fef2b = t414;
    *(uint8_t*)0x7fff001fef2a = t415;
    *(uint8_t*)0x7fff001fef29 = t416;
    *(uint64_t*)0x7fff001fef28 = v7310;

    // 0x14271af20: imul r10d, eax, 0x5ec3065b
    *(bytes<0>*)<sym> = t417;

    // 0x14271af50: mov qword ptr [r11 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v7376;

    // 0x14271af97: mov qword ptr [r11 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v7461;

    // 0x14271afb6: mov qword ptr [r11 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
    *(uint64_t*)0x7fff001fef60 = v7496;

    // 0x14271afec: mov qword ptr [r11 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t432;
    *(uint8_t*)0x7fff001fef96 = t433;
    *(uint8_t*)0x7fff001fef95 = t434;
    *(uint8_t*)0x7fff001fef94 = t435;
    *(uint8_t*)0x7fff001fef93 = t436;
    *(uint8_t*)0x7fff001fef92 = t437;
    *(uint8_t*)0x7fff001fef91 = t438;
    *(uint64_t*)0x7fff001fef90 = v7559;

    // 0x14271b00b: mov qword ptr [r11 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t439;
    *(uint8_t*)0x7fff001fef9e = t440;
    *(uint8_t*)0x7fff001fef9d = t441;
    *(uint8_t*)0x7fff001fef9c = t442;
    *(uint8_t*)0x7fff001fef9b = t443;
    *(uint8_t*)0x7fff001fef9a = t444;
    *(uint8_t*)0x7fff001fef99 = t445;
    *(uint64_t*)0x7fff001fef98 = v7594;

    // 0x14271b04d: mov qword ptr [r11 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v7658;

    // 0x14271b0ba: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7783;

    // 0x14271b0db: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7813;

    // 0x14271b109: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7856;

    // 0x1403a49a6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x1403a49ab;

    // 0x1403a49b3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x1403a49b7;

    // 0x140156a6b: push r15
    *(uint8_t*)0x7fff001feff7 = t446;
    *(uint8_t*)0x7fff001feff6 = t447;
    *(uint8_t*)0x7fff001feff5 = t448;
    *(uint8_t*)0x7fff001feff4 = t449;
    *(uint8_t*)0x7fff001feff3 = t450;
    *(uint8_t*)0x7fff001feff2 = t451;
    *(uint8_t*)0x7fff001feff1 = t452;
    *(uint64_t*)0x7fff001feff0 = v8083;

    // 0x140156a6d: push r14
    *(uint8_t*)0x7fff001fefef = t453;
    *(uint8_t*)0x7fff001fefee = t454;
    *(uint8_t*)0x7fff001fefed = t455;
    *(uint8_t*)0x7fff001fefec = t456;
    *(uint8_t*)0x7fff001fefeb = t457;
    *(uint8_t*)0x7fff001fefea = t458;
    *(uint8_t*)0x7fff001fefe9 = t459;
    *(uint64_t*)0x7fff001fefe8 = v8059;

    // 0x140156a6f: push r13
    *(uint8_t*)0x7fff001fefe7 = t460;
    *(uint8_t*)0x7fff001fefe6 = t461;
    *(uint8_t*)0x7fff001fefe5 = t462;
    *(uint8_t*)0x7fff001fefe4 = t463;
    *(uint8_t*)0x7fff001fefe3 = t464;
    *(uint8_t*)0x7fff001fefe2 = t465;
    *(uint8_t*)0x7fff001fefe1 = t466;
    *(uint64_t*)0x7fff001fefe0 = v8081;

    // 0x140156a71: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8057;

    // 0x140156a73: push rsi
    *(uint8_t*)0x7fff001fefd7 = t467;
    *(uint8_t*)0x7fff001fefd6 = t468;
    *(uint8_t*)0x7fff001fefd5 = t469;
    *(uint8_t*)0x7fff001fefd4 = t470;
    *(uint8_t*)0x7fff001fefd3 = t471;
    *(uint8_t*)0x7fff001fefd2 = t472;
    *(uint8_t*)0x7fff001fefd1 = t473;
    *(uint64_t*)0x7fff001fefd0 = v8067;

    // 0x140156a74: push rdi
    *(uint8_t*)0x7fff001fefcf = t474;
    *(uint8_t*)0x7fff001fefce = t475;
    *(uint8_t*)0x7fff001fefcd = t476;
    *(uint8_t*)0x7fff001fefcc = t477;
    *(uint8_t*)0x7fff001fefcb = t478;
    *(uint8_t*)0x7fff001fefca = t479;
    *(uint8_t*)0x7fff001fefc9 = t480;
    *(uint64_t*)0x7fff001fefc8 = v8099;

    // 0x140156a75: push rbp
    *(uint8_t*)0x7fff001fefc7 = t481;
    *(uint8_t*)0x7fff001fefc6 = t482;
    *(uint8_t*)0x7fff001fefc5 = t483;
    *(uint8_t*)0x7fff001fefc4 = t484;
    *(uint8_t*)0x7fff001fefc3 = t485;
    *(uint8_t*)0x7fff001fefc2 = t486;
    *(uint8_t*)0x7fff001fefc1 = t487;
    *(uint64_t*)0x7fff001fefc0 = v8089;

    // 0x140156a76: push rbx
    *(uint8_t*)0x7fff001fefbf = t488;
    *(uint8_t*)0x7fff001fefbe = t489;
    *(uint8_t*)0x7fff001fefbd = t490;
    *(uint8_t*)0x7fff001fefbc = t491;
    *(uint8_t*)0x7fff001fefbb = t492;
    *(uint8_t*)0x7fff001fefba = t493;
    *(uint8_t*)0x7fff001fefb9 = t494;
    *(uint64_t*)0x7fff001fefb8 = v8097;

    // 0x140156aa3: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x1;
    *(uint64_t*)0x7fff001feef0 = v8103;

    // 0x140156ad3: mov qword ptr [rsp + 0xf0], rcx
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v8311;

    // 0x140156adb: cmp r14, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x140156ade: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001feeef = t503;
    *(uint8_t*)0x7fff001feeee = t504;
    *(uint8_t*)0x7fff001feeed = t505;
    *(uint8_t*)0x7fff001feeec = t506;
    *(uint8_t*)0x7fff001feeeb = t507;
    *(uint8_t*)0x7fff001feeea = t508;
    *(uint8_t*)0x7fff001feee9 = t509;
    *(uint64_t*)0x7fff001feee8 = v8077;

    // 0x140156ae3: mov qword ptr [rsp + 0x60], r10
    *(uint8_t*)0x7fff001fef27 = t510;
    *(uint8_t*)0x7fff001fef26 = t511;
    *(uint8_t*)0x7fff001fef25 = t512;
    *(uint8_t*)0x7fff001fef24 = t513;
    *(uint8_t*)0x7fff001fef23 = t514;
    *(uint8_t*)0x7fff001fef22 = t515;
    *(uint8_t*)0x7fff001fef21 = t516;
    *(uint64_t*)0x7fff001fef20 = v8286;

    // 0x140156b28: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fef2f = t517;
    *(uint8_t*)0x7fff001fef2e = t518;
    *(uint8_t*)0x7fff001fef2d = t519;
    *(uint8_t*)0x7fff001fef2c = t520;
    *(uint8_t*)0x7fff001fef2b = t521;
    *(uint8_t*)0x7fff001fef2a = t522;
    *(uint8_t*)0x7fff001fef29 = t523;
    *(uint64_t*)0x7fff001fef28 = v8383;

    // 0x140156b48: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef0f = t524;
    *(uint8_t*)0x7fff001fef0e = t525;
    *(uint8_t*)0x7fff001fef0d = t526;
    *(uint8_t*)0x7fff001fef0c = t527;
    *(uint8_t*)0x7fff001fef0b = t528;
    *(uint8_t*)0x7fff001fef0a = t529;
    *(uint8_t*)0x7fff001fef09 = t530;
    *(uint64_t*)0x7fff001fef08 = v8409;

    // 0x140156b68: mov qword ptr [rsp + 0xe8], rcx
    *(uint8_t*)0x7fff001fefaf = t531;
    *(uint8_t*)0x7fff001fefae = t532;
    *(uint8_t*)0x7fff001fefad = t533;
    *(uint8_t*)0x7fff001fefac = t534;
    *(uint8_t*)0x7fff001fefab = t535;
    *(uint8_t*)0x7fff001fefaa = t536;
    *(uint8_t*)0x7fff001fefa9 = t537;
    *(uint64_t*)0x7fff001fefa8 = v8435;

    // 0x140156ba9: mov qword ptr [rsp + 0xd0], rdx
    *(uint8_t*)0x7fff001fef97 = t538;
    *(uint8_t*)0x7fff001fef96 = t539;
    *(uint8_t*)0x7fff001fef95 = t540;
    *(uint8_t*)0x7fff001fef94 = t541;
    *(uint8_t*)0x7fff001fef93 = t542;
    *(uint8_t*)0x7fff001fef92 = t543;
    *(uint8_t*)0x7fff001fef91 = t544;
    *(uint64_t*)0x7fff001fef90 = v8483;

    // 0x140156be7: mov qword ptr [rsp + 0xe0], rdx
    *(uint8_t*)0x7fff001fefa7 = t545;
    *(uint8_t*)0x7fff001fefa6 = t546;
    *(uint8_t*)0x7fff001fefa5 = t547;
    *(uint8_t*)0x7fff001fefa4 = t548;
    *(uint8_t*)0x7fff001fefa3 = t549;
    *(uint8_t*)0x7fff001fefa2 = t550;
    *(uint8_t*)0x7fff001fefa1 = t551;
    *(uint64_t*)0x7fff001fefa0 = v8524;

    // 0x140156c07: mov qword ptr [rsp + 0xc8], rdx
    *(uint8_t*)0x7fff001fef8f = t552;
    *(uint8_t*)0x7fff001fef8e = t553;
    *(uint8_t*)0x7fff001fef8d = t554;
    *(uint8_t*)0x7fff001fef8c = t555;
    *(uint8_t*)0x7fff001fef8b = t556;
    *(uint8_t*)0x7fff001fef8a = t557;
    *(uint8_t*)0x7fff001fef89 = t558;
    *(uint64_t*)0x7fff001fef88 = v8550;

    // 0x140156c19: mov qword ptr [rsp + 0xc0], rdx
    *(uint8_t*)0x7fff001fef87 = t559;
    *(uint8_t*)0x7fff001fef86 = t560;
    *(uint8_t*)0x7fff001fef85 = t561;
    *(uint8_t*)0x7fff001fef84 = t562;
    *(uint8_t*)0x7fff001fef83 = t563;
    *(uint8_t*)0x7fff001fef82 = t564;
    *(uint8_t*)0x7fff001fef81 = t565;
    *(uint64_t*)0x7fff001fef80 = v8571;

    // 0x140156c2b: mov qword ptr [rsp + 0xb8], rdx
    *(uint8_t*)0x7fff001fef7f = t566;
    *(uint8_t*)0x7fff001fef7e = t567;
    *(uint8_t*)0x7fff001fef7d = t568;
    *(uint8_t*)0x7fff001fef7c = t569;
    *(uint8_t*)0x7fff001fef7b = t570;
    *(uint8_t*)0x7fff001fef7a = t571;
    *(uint8_t*)0x7fff001fef79 = t572;
    *(uint64_t*)0x7fff001fef78 = v8592;

    // 0x140156c3d: mov qword ptr [rsp + 0xb0], rdx
    *(uint8_t*)0x7fff001fef77 = t573;
    *(uint8_t*)0x7fff001fef76 = t574;
    *(uint8_t*)0x7fff001fef75 = t575;
    *(uint8_t*)0x7fff001fef74 = t576;
    *(uint8_t*)0x7fff001fef73 = t577;
    *(uint8_t*)0x7fff001fef72 = t578;
    *(uint8_t*)0x7fff001fef71 = t579;
    *(uint64_t*)0x7fff001fef70 = v8613;

    // 0x140156c4f: mov qword ptr [rsp + 0xa8], rdx
    *(uint8_t*)0x7fff001fef6f = t580;
    *(uint8_t*)0x7fff001fef6e = t581;
    *(uint8_t*)0x7fff001fef6d = t582;
    *(uint8_t*)0x7fff001fef6c = t583;
    *(uint8_t*)0x7fff001fef6b = t584;
    *(uint8_t*)0x7fff001fef6a = t585;
    *(uint8_t*)0x7fff001fef69 = t586;
    *(uint64_t*)0x7fff001fef68 = v8634;

    // 0x140156c6f: mov qword ptr [rsp + 0xa0], rdx
    *(uint8_t*)0x7fff001fef67 = t587;
    *(uint8_t*)0x7fff001fef66 = t588;
    *(uint8_t*)0x7fff001fef65 = t589;
    *(uint8_t*)0x7fff001fef64 = t590;
    *(uint8_t*)0x7fff001fef63 = t591;
    *(uint8_t*)0x7fff001fef62 = t592;
    *(uint8_t*)0x7fff001fef61 = t593;
    *(uint64_t*)0x7fff001fef60 = v8661;

    // 0x140156c81: mov qword ptr [rsp + 0x98], rdx
    *(uint8_t*)0x7fff001fef5f = t594;
    *(uint8_t*)0x7fff001fef5e = t595;
    *(uint8_t*)0x7fff001fef5d = t596;
    *(uint8_t*)0x7fff001fef5c = t597;
    *(uint8_t*)0x7fff001fef5b = t598;
    *(uint8_t*)0x7fff001fef5a = t599;
    *(uint8_t*)0x7fff001fef59 = t600;
    *(uint64_t*)0x7fff001fef58 = v8682;

    // 0x140156c96: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fef17 = t601;
    *(uint8_t*)0x7fff001fef16 = t602;
    *(uint8_t*)0x7fff001fef15 = t603;
    *(uint8_t*)0x7fff001fef14 = t604;
    *(uint8_t*)0x7fff001fef13 = t605;
    *(uint8_t*)0x7fff001fef12 = t606;
    *(uint8_t*)0x7fff001fef11 = t607;
    *(uint64_t*)0x7fff001fef10 = v8703;

    // 0x140156c9f: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001feeff = t608;
    *(uint8_t*)0x7fff001feefe = t609;
    *(uint8_t*)0x7fff001feefd = t610;
    *(uint8_t*)0x7fff001feefc = t611;
    *(uint8_t*)0x7fff001feefb = t612;
    *(uint8_t*)0x7fff001feefa = t613;
    *(uint8_t*)0x7fff001feef9 = t614;
    *(uint64_t*)0x7fff001feef8 = v8721;

    // 0x140156ca7: mov qword ptr [rsp + 0x40], rdi
    *(uint8_t*)0x7fff001fef07 = t615;
    *(uint8_t*)0x7fff001fef06 = t616;
    *(uint8_t*)0x7fff001fef05 = t617;
    *(uint8_t*)0x7fff001fef04 = t618;
    *(uint8_t*)0x7fff001fef03 = t619;
    *(uint8_t*)0x7fff001fef02 = t620;
    *(uint8_t*)0x7fff001fef01 = t621;
    *(uint64_t*)0x7fff001fef00 = v8229;

    // 0x140156cac: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fef37 = t622;
    *(uint8_t*)0x7fff001fef36 = t623;
    *(uint8_t*)0x7fff001fef35 = t624;
    *(uint8_t*)0x7fff001fef34 = t625;
    *(uint8_t*)0x7fff001fef33 = t626;
    *(uint8_t*)0x7fff001fef32 = t627;
    *(uint8_t*)0x7fff001fef31 = t628;
    *(uint64_t*)0x7fff001fef30 = v8368;

    // 0x140156cb1: cmp qword ptr [rsp + 0x30], rbx
    *(bytes<0>*)<sym> = t629;

    // 0x140156cbc: mov qword ptr [rsp + 0x58], r9
    *(uint8_t*)0x7fff001fef1f = t503;
    *(uint8_t*)0x7fff001fef1e = t504;
    *(uint8_t*)0x7fff001fef1d = t505;
    *(uint8_t*)0x7fff001fef1c = t506;
    *(uint8_t*)0x7fff001fef1b = t507;
    *(uint8_t*)0x7fff001fef1a = t508;
    *(uint8_t*)0x7fff001fef19 = t509;
    *(uint64_t*)0x7fff001fef18 = v8077;

    // 0x140156ce8: cmp rbp, qword ptr [rsp + 0xe8]
    *(bytes<0>*)<sym> = t630;

    // 0x140156dad: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001feee7 = t631;
    *(uint8_t*)0x7fff001feee6 = t632;
    *(uint8_t*)0x7fff001feee5 = t633;
    *(uint8_t*)0x7fff001feee4 = t634;
    *(uint8_t*)0x7fff001feee3 = t635;
    *(uint8_t*)0x7fff001feee2 = t636;
    *(uint8_t*)0x7fff001feee1 = t637;
    *(uint64_t*)0x7fff001feee0 = v8833;

    // 0x140156dc0: call qword ptr [rsp + 0xa8]
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x15;
    *(uint8_t*)0x7fff001feeb9 = 0x6d;
    *(uint64_t*)0x7fff001feeb8 = 0x140156dc7;

    // 0x5a36d1844fd16626: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t638;
    *(uint8_t*)0x454547b71d6ea = t638;

    // 0x5a36d1844fd16628: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t639;
    *(uint8_t*)0x454547b71d6ea = t639;

    // 0x5a36d1844fd1662a: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t640;
    *(uint8_t*)0x454547b71d6ea = t640;

    // 0x5a36d1844fd1662c: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t641;
    *(uint8_t*)0x454547b71d6ea = t641;

    // 0x5a36d1844fd1662e: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t642;
    *(uint8_t*)0x454547b71d6ea = t642;

    // 0x5a36d1844fd16630: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t643;
    *(uint8_t*)0x454547b71d6ea = t643;

    // 0x5a36d1844fd16632: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t644;
    *(uint8_t*)0x454547b71d6ea = t644;

    // 0x5a36d1844fd16634: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t645;
    *(uint8_t*)0x454547b71d6ea = t645;

    // 0x5a36d1844fd16636: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t646;
    *(uint8_t*)0x454547b71d6ea = t646;

    // 0x5a36d1844fd16638: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t647;
    *(uint8_t*)0x454547b71d6ea = t647;

    // 0x5a36d1844fd1663a: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t648;
    *(uint8_t*)0x454547b71d6ea = t648;

    // 0x5a36d1844fd1663c: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t649;
    *(uint8_t*)0x454547b71d6ea = t649;

    // 0x5a36d1844fd1663e: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t650;
    *(uint8_t*)0x454547b71d6ea = t650;

    // 0x5a36d1844fd16640: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t651;
    *(uint8_t*)0x454547b71d6ea = t651;

    // 0x5a36d1844fd16642: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t652;
    *(uint8_t*)0x454547b71d6ea = t652;

    // 0x5a36d1844fd16644: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t653;
    *(uint8_t*)0x454547b71d6ea = t653;

    // 0x5a36d1844fd16646: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t654;
    *(uint8_t*)0x454547b71d6ea = t654;

    // 0x5a36d1844fd16648: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t655;
    *(uint8_t*)0x454547b71d6ea = t655;

    // 0x5a36d1844fd1664a: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t656;
    *(uint8_t*)0x454547b71d6ea = t656;

    // 0x5a36d1844fd1664c: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t657;
    *(uint8_t*)0x454547b71d6ea = t657;

    // 0x5a36d1844fd1664e: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t658;
    *(uint8_t*)0x454547b71d6ea = t658;

    // 0x5a36d1844fd16650: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t659;
    *(uint8_t*)0x454547b71d6ea = t659;

    // 0x5a36d1844fd16652: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t660;
    *(uint8_t*)0x454547b71d6ea = t660;

    // 0x5a36d1844fd16654: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t661;
    *(uint8_t*)0x454547b71d6ea = t661;

    // 0x5a36d1844fd16656: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t662;
    *(uint8_t*)0x454547b71d6ea = t662;

    // 0x5a36d1844fd16658: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t663;
    *(uint8_t*)0x454547b71d6ea = t663;

    // 0x5a36d1844fd1665a: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t664;
    *(uint8_t*)0x454547b71d6ea = t664;

    // 0x5a36d1844fd1665c: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t665;
    *(uint8_t*)0x454547b71d6ea = t665;

    // 0x5a36d1844fd1665e: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t666;
    *(uint8_t*)0x454547b71d6ea = t666;

    // 0x5a36d1844fd16660: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t667;
    *(uint8_t*)0x454547b71d6ea = t667;

    // 0x5a36d1844fd16662: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t668;
    *(uint8_t*)0x454547b71d6ea = t668;

    // 0x5a36d1844fd16664: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t669;
    *(uint8_t*)0x454547b71d6ea = t669;

    // 0x5a36d1844fd16666: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t670;
    *(uint8_t*)0x454547b71d6ea = t670;

    // 0x5a36d1844fd16668: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t671;
    *(uint8_t*)0x454547b71d6ea = t671;

    // 0x5a36d1844fd1666a: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t672;
    *(uint8_t*)0x454547b71d6ea = t672;

    // 0x5a36d1844fd1666c: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t673;
    *(uint8_t*)0x454547b71d6ea = t673;

    // 0x5a36d1844fd1666e: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t674;
    *(uint8_t*)0x454547b71d6ea = t674;

    // 0x5a36d1844fd16670: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t675;
    *(uint8_t*)0x454547b71d6ea = t675;

    // 0x5a36d1844fd16672: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t676;
    *(uint8_t*)0x454547b71d6ea = t676;

    // 0x5a36d1844fd16674: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t677;
    *(uint8_t*)0x454547b71d6ea = t677;

    // 0x5a36d1844fd16676: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t678;
    *(uint8_t*)0x454547b71d6ea = t678;

    // 0x5a36d1844fd16678: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t679;
    *(uint8_t*)0x454547b71d6ea = t679;

    // 0x5a36d1844fd1667a: add byte ptr [rax], al
    *(uint8_t*)0x454547b71d6ea = t680;
    *(uint8_t*)0x454547b71d6ea = t680;
```
