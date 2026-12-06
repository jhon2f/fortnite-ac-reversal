# Devirtualized pseudocode — chain driver_14040e049

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040e049` |
| seed | `0x5dc8991eed7eb8c9` |
| insns_emulated | `4000` |
| expected_insns | `1365` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1313 |
| raw mem_writes | 6493 |
| stmts after lifting | 7806 |
| constant-only writes before fold | 6793 |
| constant-only writes after fold  | 6793 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 6052 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259e4
```

## CSE common sub-expressions

```
    t1 = (v3080 - v3024)
    t2 = (v3263 + v3242)
    t3 = (v3301 - v3024)
    t4 = (v3327 + v3024)
    t5 = (v3009 - v3240)
    t6 = (v3370 + v3377)
    t7 = (v3404 + v3396)
    t8 = (v4079 + v3377)
    t9 = (v4102 + v4094)
   t10 = (v4343 - v4336)
   t11 = (v4353 + v4345)
   t12 = (v3024 - v4667)
   t13 = (v4669 + v4336)
   t14 = (v4677 - v4288)
   t15 = (v4701 + v4693)
   t16 = (v6082 ^ v6078)
   t17 = (v6084 * v6078)
   t18 = (v6095 >> 0x3c)
   t19 = (v6104 >> 0x20)
   t20 = (v6106 >> (zext<64>(extract<7:0>(v6097)) & 0x3f))
   t21 = (v6113 ^ v6091)
   t22 = (v6145 * v6078)
   t23 = (v6158 ^ v6156)
   t24 = (v6162 * v6156)
   t25 = (v6173 >> 0x3c)
   t26 = (v6182 >> 0x20)
   t27 = (v6184 >> (zext<64>(extract<7:0>(v6175)) & 0x3f))
   t28 = (v6200 ^ v6198)
   t29 = (v6202 * v6198)
   t30 = (v6213 >> 0x3c)
   t31 = (v6222 >> 0x20)
   t32 = (v6224 >> (zext<64>(extract<7:0>(v6215)) & 0x3f))
   t33 = (v6191 ^ v6169)
   t34 = (v6238 * v6156)
   t35 = (v6231 ^ v6209)
   t36 = (v6249 * v6198)
   t37 = (v6256 ^ v6245)
   t38 = (v6267 ^ v6260)
   t39 = (v6293 ^ v6289)
   t40 = (v6295 * v6289)
   t41 = (v6306 >> 0x3c)
   t42 = (v6315 >> 0x20)
   t43 = (v6317 >> (zext<64>(extract<7:0>(v6308)) & 0x3f))
   t44 = (v6324 ^ v6302)
   t45 = (v6331 * v6289)
   t46 = (v6338 ^ v6245)
   t47 = (v6349 ^ v6342)
   t48 = (v6152 ^ v6245)
   t49 = (v6402 + v6384)
   t50 = (v6351 | v6276)
   t51 = concat(0x0, ((v6424 == 1) ? 0x1 : 0x0))
   t52 = (v6291 ^ v6428)
   t53 = (v6430 * v6428)
   t54 = (v6441 >> 0x3c)
   t55 = (v6450 >> 0x20)
   t56 = (v6452 >> (zext<64>(extract<7:0>(v6443)) & 0x3f))
   t57 = (v6459 ^ v6437)
   t58 = (v6466 * v6428)
   t59 = (v6473 ^ v6245)
   t60 = (v6484 ^ v6477)
   t61 = concat(0x0, ((v6491 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v6508)
   t63 = (v6404 * v6516)
   t64 = (v6580 - v6587)
   t65 = (v6599 + v6591)
   t66 = (v6609 + v6587)
   t67 = (v6692 - v6653)
   t68 = (v6728 - v6726)
   t69 = (v6679 - v6653)
   t70 = (v6766 + v6758)
   t71 = (v7212 - v6653)
   t72 = (v7246 + v7238)
   t73 = (v7334 - v6653)
   t74 = (v7391 + v7383)
   t75 = (v6726 + v2792)
   t76 = (v7433 + v7425)
   t77 = (v7612 - v7614)
   t78 = (v7649 - v7143)
   t79 = (v7659 * v7479)
   t80 = (v7661 + 0x1)
   t81 = -(v7665)
   t82 = (v7661 + v7677)
   t83 = (v7651 - v7681)
   t84 = (v8013 + v7665)
   t85 = (v8009 - v8015)
   t86 = (v8061 - v8065)
   t87 = (v7647 * v8059)
   t88 = (v8081 - v7665)
   t89 = (v8109 - v7677)
   t90 = (v8101 + v7677)
   t91 = (v8566 - v8568)
   t92 = (v8653 + v8568)
   t93 = (v8667 - v3011)
   t94 = (v8682 + v8674)
   t95 = (v8692 | v6269)
   t96 = (v8694 | v6351)
   t97 = concat(0x0, ((v8706 == 0) ? 0x1 : 0x0))
   t98 = (v8710 | v4204)
   t99 = (v8730 * v8684)
  t100 = (v8737 + v9172)
  t101 = (v9168 - v9174)
  t102 = -(v9214)
  t103 = (v9216 - v9172)
  t104 = (v9226 + v9210)
  t105 = (v9242 * v9206)
  t106 = (v9244 - v9198)
  t107 = (v9333 - v9331)
  t108 = (v9343 + v9335)
  t109 = (v9353 - v9355)
  t110 = (v9379 * v9381)
  t111 = (v9383 + v9387)
  t112 = (v9395 - v9371)
  t113 = (v9419 + v9411)
  t114 = (v9437 * v9331)
  t115 = (v9577 - v9575)
  t116 = (v9587 + v9579)
  t117 = (v9603 - v9575)
  t118 = (v9621 + v9613)
  t119 = (v9635 - v9575)
  t120 = (v9661 + v9653)
  t121 = (v9371 + v2792)
  t122 = (v9707 + v9699)
  t123 = (v9736 * v9381)
  t124 = (v9750 + v9742)
  t125 = (v9764 + v9772)
  t126 = (v9738 + v2957)
  t127 = (v9826 + v9818)
  t128 = (v9828 + v7458)
  t129 = (v10010 * v10008)
  t130 = (v10016 >> 0x20)
  t131 = (v10025 >> 0x3c)
  t132 = (v10018 >> (zext<64>(extract<7:0>(v10027)) & 0x3f))
  t133 = (v10034 ^ v10012)
  t134 = (v10043 * v10008)
  t135 = (v10050 ^ v10004)
  t136 = (v10075 * v10054)
  t137 = -(v10077)
  t138 = (v10093 * v10054)
  t139 = (v10099 ^ v10004)
  t140 = (v10101 ^ v10095)
  t141 = (v10115 * v10054)
  t142 = (v10121 - v10117)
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
  t227 = extract<63:56>(v2805)
  t228 = extract<55:48>(v2805)
  t229 = extract<47:40>(v2805)
  t230 = extract<39:32>(v2805)
  t231 = extract<31:24>(v2805)
  t232 = extract<23:16>(v2805)
  t233 = extract<15:8>(v2805)
  t234 = extract<63:56>(v2818)
  t235 = extract<55:48>(v2818)
  t236 = extract<47:40>(v2818)
  t237 = extract<39:32>(v2818)
  t238 = extract<31:24>(v2818)
  t239 = extract<23:16>(v2818)
  t240 = extract<15:8>(v2818)
  t241 = extract<63:56>(v2911)
  t242 = extract<55:48>(v2911)
  t243 = extract<47:40>(v2911)
  t244 = extract<39:32>(v2911)
  t245 = extract<31:24>(v2911)
  t246 = extract<23:16>(v2911)
  t247 = extract<15:8>(v2911)
  t248 = extract<63:56>(v2944)
  t249 = extract<55:48>(v2944)
  t250 = extract<47:40>(v2944)
  t251 = extract<39:32>(v2944)
  t252 = extract<31:24>(v2944)
  t253 = extract<23:16>(v2944)
  t254 = extract<15:8>(v2944)
  t255 = extract<63:56>(v2970)
  t256 = extract<55:48>(v2970)
  t257 = extract<47:40>(v2970)
  t258 = extract<39:32>(v2970)
  t259 = extract<31:24>(v2970)
  t260 = extract<23:16>(v2970)
  t261 = extract<15:8>(v2970)
  t262 = extract<63:56>(v2996)
  t263 = extract<55:48>(v2996)
  t264 = extract<47:40>(v2996)
  t265 = extract<39:32>(v2996)
  t266 = extract<31:24>(v2996)
  t267 = extract<23:16>(v2996)
  t268 = extract<15:8>(v2996)
  t269 = extract<63:56>(v3011)
  t270 = extract<55:48>(v3011)
  t271 = extract<47:40>(v3011)
  t272 = extract<39:32>(v3011)
  t273 = extract<31:24>(v3011)
  t274 = extract<23:16>(v3011)
  t275 = extract<15:8>(v3011)
  t276 = extract<63:56>(v3026)
  t277 = extract<55:48>(v3026)
  t278 = extract<47:40>(v3026)
  t279 = extract<39:32>(v3026)
  t280 = extract<31:24>(v3026)
  t281 = extract<23:16>(v3026)
  t282 = extract<15:8>(v3026)
  t283 = extract<63:56>(v3039)
  t284 = extract<55:48>(v3039)
  t285 = extract<47:40>(v3039)
  t286 = extract<39:32>(v3039)
  t287 = extract<31:24>(v3039)
  t288 = extract<23:16>(v3039)
  t289 = extract<15:8>(v3039)
  t290 = extract<63:56>(v3242)
  t291 = extract<55:48>(v3242)
  t292 = extract<47:40>(v3242)
  t293 = extract<39:32>(v3242)
  t294 = extract<31:24>(v3242)
  t295 = extract<23:16>(v3242)
  t296 = extract<15:8>(v3242)
  t297 = extract<63:56>(v3377)
  t298 = extract<55:48>(v3377)
  t299 = extract<47:40>(v3377)
  t300 = extract<39:32>(v3377)
  t301 = extract<31:24>(v3377)
  t302 = extract<23:16>(v3377)
  t303 = extract<15:8>(v3377)
  t304 = extract<63:56>(v3406)
  t305 = extract<55:48>(v3406)
  t306 = extract<47:40>(v3406)
  t307 = extract<39:32>(v3406)
  t308 = extract<31:24>(v3406)
  t309 = extract<23:16>(v3406)
  t310 = extract<15:8>(v3406)
  t311 = extract<63:56>(v6269)
  t312 = extract<55:48>(v6269)
  t313 = extract<47:40>(v6269)
  t314 = extract<39:32>(v6269)
  t315 = extract<31:24>(v6269)
  t316 = extract<23:16>(v6269)
  t317 = extract<15:8>(v6269)
  t318 = extract<63:56>(v6351)
  t319 = extract<55:48>(v6351)
  t320 = extract<47:40>(v6351)
  t321 = extract<39:32>(v6351)
  t322 = extract<31:24>(v6351)
  t323 = extract<23:16>(v6351)
  t324 = extract<15:8>(v6351)
  t325 = extract<63:56>(v6384)
  t326 = extract<55:48>(v6384)
  t327 = extract<47:40>(v6384)
  t328 = extract<39:32>(v6384)
  t329 = extract<31:24>(v6384)
  t330 = extract<23:16>(v6384)
  t331 = extract<15:8>(v6384)
  t332 = extract<63:56>(v6486)
  t333 = extract<55:48>(v6486)
  t334 = extract<47:40>(v6486)
  t335 = extract<39:32>(v6486)
  t336 = extract<31:24>(v6486)
  t337 = extract<23:16>(v6486)
  t338 = extract<15:8>(v6486)
  t339 = (extract<31:0>(v6506) & extract<31:0>(v6426))
  t340 = extract<63:56>(v6509)
  t341 = extract<55:48>(v6509)
  t342 = extract<47:40>(v6509)
  t343 = extract<39:32>(v6509)
  t344 = extract<31:24>(v6508)
  t345 = extract<23:16>(v6508)
  t346 = extract<15:8>(v6508)
  t347 = extract<63:56>(v7458)
  t348 = extract<55:48>(v7458)
  t349 = extract<47:40>(v7458)
  t350 = extract<39:32>(v7458)
  t351 = extract<31:24>(v7458)
  t352 = extract<23:16>(v7458)
  t353 = extract<15:8>(v7458)
  t354 = extract<63:56>(v7628)
  t355 = extract<55:48>(v7628)
  t356 = extract<47:40>(v7628)
  t357 = extract<39:32>(v7628)
  t358 = extract<31:24>(v7628)
  t359 = extract<23:16>(v7628)
  t360 = extract<15:8>(v7628)
  t361 = extract<63:56>(v8712)
  t362 = extract<55:48>(v8712)
  t363 = extract<47:40>(v8712)
  t364 = extract<39:32>(v8712)
  t365 = extract<31:24>(v8712)
  t366 = extract<23:16>(v8712)
  t367 = extract<15:8>(v8712)
  t368 = extract<63:56>(v8976)
  t369 = extract<55:48>(v8976)
  t370 = extract<47:40>(v8976)
  t371 = extract<39:32>(v8976)
  t372 = extract<31:24>(v8976)
  t373 = extract<23:16>(v8976)
  t374 = extract<15:8>(v8976)
  t375 = extract<63:56>(v9002)
  t376 = extract<55:48>(v9002)
  t377 = extract<47:40>(v9002)
  t378 = extract<39:32>(v9002)
  t379 = extract<31:24>(v9002)
  t380 = extract<23:16>(v9002)
  t381 = extract<15:8>(v9002)
  t382 = extract<63:56>(v8193)
  t383 = extract<55:48>(v8193)
  t384 = extract<47:40>(v8193)
  t385 = extract<39:32>(v8193)
  t386 = extract<31:24>(v8193)
  t387 = extract<23:16>(v8193)
  t388 = extract<15:8>(v8193)
  t389 = extract<63:56>(v8657)
  t390 = extract<55:48>(v8657)
  t391 = extract<47:40>(v8657)
  t392 = extract<39:32>(v8657)
  t393 = extract<31:24>(v8657)
  t394 = extract<23:16>(v8657)
  t395 = extract<15:8>(v8657)
  t396 = extract<63:56>(v9312)
  t397 = extract<55:48>(v9312)
  t398 = extract<47:40>(v9312)
  t399 = extract<39:32>(v9312)
  t400 = extract<31:24>(v9312)
  t401 = extract<23:16>(v9312)
  t402 = extract<15:8>(v9312)
  t403 = extract<63:56>(v9517)
  t404 = extract<55:48>(v9517)
  t405 = extract<47:40>(v9517)
  t406 = extract<39:32>(v9517)
  t407 = extract<31:24>(v9517)
  t408 = extract<23:16>(v9517)
  t409 = extract<15:8>(v9517)
  t410 = extract<63:56>(v9717)
  t411 = extract<55:48>(v9717)
  t412 = extract<47:40>(v9717)
  t413 = extract<39:32>(v9717)
  t414 = extract<31:24>(v9717)
  t415 = extract<23:16>(v9717)
  t416 = extract<15:8>(v9717)
  t417 = extract<63:56>(v9882)
  t418 = extract<55:48>(v9882)
  t419 = extract<47:40>(v9882)
  t420 = extract<39:32>(v9882)
  t421 = extract<31:24>(v9882)
  t422 = extract<23:16>(v9882)
  t423 = extract<15:8>(v9882)
  t424 = extract<63:56>(v9890)
  t425 = extract<55:48>(v9890)
  t426 = extract<47:40>(v9890)
  t427 = extract<39:32>(v9890)
  t428 = extract<31:24>(v9890)
  t429 = extract<23:16>(v9890)
  t430 = extract<15:8>(v9890)
  t431 = extract<63:56>(v9922)
  t432 = extract<55:48>(v9922)
  t433 = extract<47:40>(v9922)
  t434 = extract<39:32>(v9922)
  t435 = extract<31:24>(v9922)
  t436 = extract<23:16>(v9922)
  t437 = extract<15:8>(v9922)
  t438 = extract<63:56>(v9920)
  t439 = extract<55:48>(v9920)
  t440 = extract<47:40>(v9920)
  t441 = extract<39:32>(v9920)
  t442 = extract<31:24>(v9920)
  t443 = extract<23:16>(v9920)
  t444 = extract<15:8>(v9920)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140194fdb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14140e7ec: mov rbp, rsp
    rbp = v2770;

    // 0x14140e7f6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14140e801: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14140e80d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14140e819: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14140e821: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14140e862: mov rcx, rax
    rcx = v2877;

    // 0x14140e865: mov r9, rax
    r9 = v2877;

    // 0x14140e86b: mov rax, rcx
    rax = v2883;

    // 0x14140e87e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14140e891: add rdx, rsi
    rdx = v2928;

    // 0x14140e894: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14140e8a3: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14140e8af: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14140e8be: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14140e8cd: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14140e8dc: mov r13, qword ptr [r12 + 0x100]
    r13 = v2055;

    // 0x14140e8e4: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14140e8f3: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x14140e8fb: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14140e90a: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14140e934: mov rdi, rax
    rdi = v3067;

    // 0x14140e93e: mov rdx, rax
    rdx = v3076;

    // 0x14140e941: mov r11, rax
    r11 = v3076;

    // 0x14140e970: mov rcx, rbx
    rcx = v3133;

    // 0x14140e97b: sub rax, rcx
    rax = v3146;

    // 0x14140e992: add rcx, rbx
    rcx = v3202;

    // 0x14140e9aa: mov rsi, r11
    rsi = v3080;

    // 0x14140e9ad: sub r11, r15
    r11 = t1;

    // 0x14140e9c8: mov r8, rax
    r8 = v3233;

    // 0x14140e9cf: lea rax, [rcx + r11]
    rax = t2;

    // 0x14140e9da: sub rcx, r15
    rcx = t3;

    // 0x14140e9dd: sub rcx, rax
    rcx = v3309;

    // 0x14140e9f4: add rdx, r15
    rdx = t4;

    // 0x14140e9f7: add rax, rdx
    rax = v3346;

    // 0x14140ea0f: sub r13, rsi
    r13 = t5;

    // 0x14140ea16: add rax, r13
    rax = t6;

    // 0x14140ea23: add rcx, rax
    rcx = t7;

    // 0x14140ea40: mov rsi, rdi
    rsi = v3218;

    // 0x14140ea4d: mov rcx, r11
    rcx = v3366;

    // 0x14140ea59: mov r8, rsi
    r8 = v3449;

    // 0x14140ea8e: or r9, rcx
    r9 = v3580;

    // 0x14140eae2: or r9, rax
    r9 = v3726;

    // 0x14140eaef: mov rdx, r9
    rdx = v3742;

    // 0x14140eaf2: xor rdx, rax
    rdx = v3749;

    // 0x14140eaf9: mov rcx, rdx
    rcx = v3760;

    // 0x14140eb00: mov r14, rdx
    r14 = v3760;

    // 0x14140eb1b: mov rdx, r9
    rdx = v3742;

    // 0x14140eb1e: xor rdx, rax
    rdx = v3800;

    // 0x14140eb25: mov rcx, rdx
    rcx = v3811;

    // 0x14140eb2c: mov rsi, rdx
    rsi = v3811;

    // 0x14140eb40: mov rdi, rsi
    rdi = v3847;

    // 0x14140eb4d: mov rdx, r9
    rdx = v3742;

    // 0x14140eb50: mov r11, r9
    r11 = v3742;

    // 0x14140eb5a: xor rdx, rax
    rdx = v3860;

    // 0x14140eb61: mov rcx, rdx
    rcx = v3884;

    // 0x14140eb68: mov rsi, rdx
    rsi = v3884;

    // 0x14140eb86: mov r9, rdi
    r9 = v3858;

    // 0x14140ebae: mov rsi, r11
    rsi = v3864;

    // 0x14140ebb1: xor rsi, rdx
    rsi = v3971;

    // 0x14140ebb8: mov rcx, rsi
    rcx = v3982;

    // 0x14140ebbf: mov rdi, rsi
    rdi = v3982;

    // 0x14140ebe3: or rax, r12
    rax = v3915;

    // 0x14140ebf1: mov r13, qword ptr [rbp - 0x28]
    r13 = v3156;

    // 0x14140ec0b: mov r9, qword ptr [rbp - 0x30]
    r9 = v2833;

    // 0x14140ec12: add rax, qword ptr [rbp - 0x60]
    rax = t8;

    // 0x14140ec16: sub rax, r14
    rax = v4086;

    // 0x14140ec23: add rdx, rax
    rdx = t9;

    // 0x14140ec2d: mov rax, qword ptr [rbp - 0xf0]
    rax = v2983;

    // 0x14140ec46: add r14, rsi
    r14 = v4151;

    // 0x14140ec59: or rcx, r12
    rcx = v3915;

    // 0x14140ec66: mov rax, r8
    rax = v4204;

    // 0x14140ec69: or rax, r13
    rax = v4222;

    // 0x14140ec6c: imul rax, qword ptr [rbp - 0x18]
    rax = v3133;

    // 0x14140eca7: mov rdx, r9
    rdx = v4077;

    // 0x14140ecad: mov rcx, rsi
    rcx = v4151;

    // 0x14140ecd5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3242;

    // 0x14140ecd9: sub rcx, rbx
    rcx = t10;

    // 0x14140ece6: add r10, rcx
    r10 = t11;

    // 0x14140ecf3: mov r8, rdi
    r8 = v4282;

    // 0x14140ecfd: mov rcx, r8
    rcx = v4374;

    // 0x14140ed04: mov rdx, r8
    rdx = v4374;

    // 0x14140ed18: mov r11, rdi
    r11 = v4282;

    // 0x14140ed22: mov rcx, r11
    rcx = v4414;

    // 0x14140ed29: mov r12, r11
    r12 = v4414;

    // 0x14140ed5b: mov r8, rdi
    r8 = v4282;

    // 0x14140ed69: mov rcx, r8
    rcx = v4503;

    // 0x14140ed70: mov r11, r8
    r11 = v4503;

    // 0x14140edb5: mov rcx, rdi
    rcx = v4599;

    // 0x14140edbc: mov r11, rdi
    r11 = v4599;

    // 0x14140edea: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2957;

    // 0x14140edee: sub r15, rdx
    r15 = t12;

    // 0x14140edf1: add r15, rbx
    r15 = t13;

    // 0x14140edf4: sub r15, rax
    r15 = t14;

    // 0x14140edf7: sub r15, r9
    r15 = v4685;

    // 0x14140ee04: add rcx, r15
    rcx = t15;

    // 0x14140ee0f: add rcx, r10
    rcx = v4703;

    // 0x14140ee15: add rax, r9
    rax = v4734;

    // 0x14140ee18: mov r13, qword ptr [rbp - 0x38]
    r13 = v2875;

    // 0x14140ee20: add rax, rcx
    rax = v4742;

    // 0x14140ee3b: mov r14, qword ptr [rbp - 0x30]
    r14 = v2833;

    // 0x14140ee42: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3093;

    // 0x14140ee60: mov rsi, r8
    rsi = v4766;

    // 0x14140ee63: mov rbx, r8
    rbx = v4766;

    // 0x14140ee66: xor rsi, rdx
    rsi = v4799;

    // 0x14140ee6d: mov rcx, rsi
    rcx = v4812;

    // 0x14140ee74: mov r15, rsi
    r15 = v4812;

    // 0x14140ee88: mov r10, r8
    r10 = v4766;

    // 0x14140ee8b: xor r10, r9
    r10 = v4841;

    // 0x14140ee92: mov rcx, r10
    rcx = v4852;

    // 0x14140ee99: mov r11, r10
    r11 = v4852;

    // 0x14140eec1: mov r8, rcx
    r8 = v4912;

    // 0x14140eed5: mov rsi, rbx
    rsi = v4803;

    // 0x14140eed8: xor rsi, rdx
    rsi = v4932;

    // 0x14140eedf: mov rcx, rsi
    rcx = v4943;

    // 0x14140eee6: mov r9, rsi
    r9 = v4943;

    // 0x14140ef10: or rcx, r8
    rcx = v4919;

    // 0x14140ef20: mov r9, rbx
    r9 = v4803;

    // 0x14140ef27: xor r9, rsi
    r9 = v5026;

    // 0x14140ef2e: mov rcx, r9
    rcx = v5048;

    // 0x14140ef35: mov r10, r9
    r10 = v5048;

    // 0x14140ef67: mov rsi, rcx
    rsi = v5119;

    // 0x14140ef6e: mov r11, qword ptr [rbp - 0x40]
    r11 = v2831;

    // 0x14140ef72: mov rcx, r11
    rcx = v5139;

    // 0x14140ef92: imul rdi, rsi
    rdi = v4791;

    // 0x14140efae: mov rax, qword ptr [rbp - 0x48]
    rax = v4297;

    // 0x14140efcf: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3093;

    // 0x14140efd3: mov rdx, rbx
    rdx = v5243;

    // 0x14140efe6: mov rdx, r11
    rdx = v5139;

    // 0x14140efe9: mov r8, qword ptr [rbp - 0x68]
    r8 = v2957;

    // 0x14140effb: sub rdx, r9
    rdx = v5289;

    // 0x14140f00b: imul r10, rsi
    r10 = v5257;

    // 0x14140f015: add rdi, r9
    rdi = v5327;

    // 0x14140f01c: add rdi, rax
    rdi = v5335;

    // 0x14140f03a: mov rdx, rbx
    rdx = v5243;

    // 0x14140f05d: imul rdi, rsi
    rdi = v5380;

    // 0x14140f071: mov rcx, r8
    rcx = v5357;

    // 0x14140f0a2: mov rax, r8
    rax = v5357;

    // 0x14140f0ac: mov r8, rax
    r8 = v5508;

    // 0x14140f0c0: mov rax, rcx
    rax = v5435;

    // 0x14140f0c3: mov r11, rcx
    r11 = v5435;

    // 0x14140f117: mov rdx, r11
    rdx = v5546;

    // 0x14140f11e: mov r8, rdx
    r8 = v5678;

    // 0x14140f128: mov rdx, r11
    rdx = v5546;

    // 0x14140f195: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3093;

    // 0x14140f199: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3263;

    // 0x14140f1b3: mov rdx, rcx
    rdx = v5906;

    // 0x14140f1c3: imul rcx, rsi
    rcx = v5918;

    // 0x14140f1d0: sub rax, rdi
    rax = v5930;

    // 0x14140f1e3: mov r12, rdx
    r12 = v5960;

    // 0x14140f1e6: mov rax, qword ptr [rbp - 0xa8]
    rax = v3327;

    // 0x14140f1f1: add rax, rdi
    rax = v5972;

    // 0x14140f21c: mov rcx, rdx
    rcx = v6010;

    // 0x14140f21f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2957;

    // 0x14140f246: mov r9, rcx
    r9 = v6068;

    // 0x14140f253: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2944;

    // 0x14140f25a: mov rsi, r8
    rsi = v6080;

    // 0x14140f25d: xor rsi, rax
    rsi = t16;

    // 0x14140f260: imul rsi, rax
    rsi = t17;

    // 0x14140f264: mov rcx, rsi
    rcx = v6091;

    // 0x14140f267: shr rcx, 0x3c
    rcx = t18;

    // 0x14140f26b: mov rbx, rsi
    rbx = v6091;

    // 0x14140f26e: shr rbx, 0x20
    rbx = t19;

    // 0x14140f272: shr rbx, cl
    rbx = t20;

    // 0x14140f275: mov r13, qword ptr [rbp - 0x38]
    r13 = v2875;

    // 0x14140f27d: add r9, rdx
    r9 = v6076;

    // 0x14140f287: xor rbx, rsi
    rbx = t21;

    // 0x14140f28a: imul rbx, rax
    rbx = t22;

    // 0x14140f298: mov r9, r8
    r9 = v6080;

    // 0x14140f29b: mov rdi, r8
    rdi = v6080;

    // 0x14140f29e: xor r9, r11
    r9 = t23;

    // 0x14140f2a1: imul r9, r11
    r9 = t24;

    // 0x14140f2a5: mov rcx, r9
    rcx = v6169;

    // 0x14140f2a8: shr rcx, 0x3c
    rcx = t25;

    // 0x14140f2ac: mov rax, r9
    rax = v6169;

    // 0x14140f2af: shr rax, 0x20
    rax = t26;

    // 0x14140f2b3: shr rax, cl
    rax = t27;

    // 0x14140f2c0: mov rsi, r8
    rsi = v6080;

    // 0x14140f2c3: xor rsi, rdx
    rsi = t28;

    // 0x14140f2c6: imul rsi, rdx
    rsi = t29;

    // 0x14140f2ca: mov rcx, rsi
    rcx = v6209;

    // 0x14140f2cd: shr rcx, 0x3c
    rcx = t30;

    // 0x14140f2d1: mov r10, rsi
    r10 = v6209;

    // 0x14140f2d4: shr r10, 0x20
    r10 = t31;

    // 0x14140f2d8: shr r10, cl
    r10 = t32;

    // 0x14140f2db: xor rax, r9
    rax = t33;

    // 0x14140f2de: imul rax, r11
    rax = t34;

    // 0x14140f2e2: xor r10, rsi
    r10 = t35;

    // 0x14140f2e5: imul r10, rdx
    r10 = t36;

    // 0x14140f2e9: xor r10, rax
    r10 = t37;

    // 0x14140f2f6: xor rcx, r10
    rcx = t38;

    // 0x14140f2f9: mov r8, rcx
    r8 = v6269;

    // 0x14140f30d: mov r9, rdi
    r9 = v6160;

    // 0x14140f310: mov rsi, rdi
    rsi = v6160;

    // 0x14140f313: xor rsi, rdx
    rsi = t39;

    // 0x14140f316: imul rsi, rdx
    rsi = t40;

    // 0x14140f31a: mov rcx, rsi
    rcx = v6302;

    // 0x14140f31d: shr rcx, 0x3c
    rcx = t41;

    // 0x14140f321: mov rdi, rsi
    rdi = v6302;

    // 0x14140f324: shr rdi, 0x20
    rdi = t42;

    // 0x14140f328: shr rdi, cl
    rdi = t43;

    // 0x14140f32b: xor rdi, rsi
    rdi = t44;

    // 0x14140f32e: imul rdi, rdx
    rdi = t45;

    // 0x14140f332: xor rdi, rax
    rdi = t46;

    // 0x14140f33f: xor rcx, rdi
    rcx = t47;

    // 0x14140f354: xor rbx, rax
    rbx = t48;

    // 0x14140f368: add rdi, rbx
    rdi = t49;

    // 0x14140f36d: or rcx, r8
    rcx = t50;

    // 0x14140f370: sete dl
    rdx = t51;

    // 0x14140f37d: xor r9, rsi
    r9 = t52;

    // 0x14140f380: imul r9, rsi
    r9 = t53;

    // 0x14140f384: mov rcx, r9
    rcx = v6437;

    // 0x14140f387: shr rcx, 0x3c
    rcx = t54;

    // 0x14140f38b: mov r10, r9
    r10 = v6437;

    // 0x14140f38e: shr r10, 0x20
    r10 = t55;

    // 0x14140f392: shr r10, cl
    r10 = t56;

    // 0x14140f395: xor r10, r9
    r10 = t57;

    // 0x14140f398: imul r10, rsi
    r10 = t58;

    // 0x14140f39c: xor r10, rax
    r10 = t59;

    // 0x14140f3a9: xor rax, r10
    rax = t60;

    // 0x14140f3b8: sete al
    rax = t61;

    // 0x14140f3bb: and eax, edx
    rax = t62;

    // 0x14140f3bd: mov r8, rax
    r8 = v6509;

    // 0x14140f3d1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3742;

    // 0x14140f3d8: xor rdx, rax
    rdx = v6529;

    // 0x14140f3df: mov rcx, rdx
    rcx = v6540;

    // 0x14140f3e6: mov rsi, rdx
    rsi = v6540;

    // 0x14140f3fb: imul rdi, r8
    rdi = t63;

    // 0x14140f3ff: sub rsi, rdi
    rsi = t64;

    // 0x14140f40c: add r8, rsi
    r8 = t65;

    // 0x14140f40f: imul r8, qword ptr [rbp - 0x60]
    r8 = v6601;

    // 0x14140f41e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4803;

    // 0x14140f422: xor rsi, rax
    rsi = v6613;

    // 0x14140f429: mov rcx, rsi
    rcx = v6624;

    // 0x14140f430: mov rdx, rsi
    rdx = v6624;

    // 0x14140f43a: add r8, rdi
    r8 = t66;

    // 0x14140f447: mov rax, rdx
    rax = v6672;

    // 0x14140f45b: sub rdi, r8
    rdi = t67;

    // 0x14140f46d: lea rsi, [r8 + rdi]
    rsi = v6653;

    // 0x14140f47b: sub r10, rsi
    r10 = t68;

    // 0x14140f482: sub rax, r8
    rax = t69;

    // 0x14140f485: sub rax, rdi
    rax = v6742;

    // 0x14140f488: sub rax, r10
    rax = v6750;

    // 0x14140f495: add r11, rax
    r11 = t70;

    // 0x14140f4a2: mov r14, qword ptr [rbp - 0x50]
    r14 = v4282;

    // 0x14140f4a6: mov r9, r14
    r9 = v6778;

    // 0x14140f4b0: mov rcx, r9
    rcx = v6789;

    // 0x14140f4b7: mov rax, r9
    rax = v6789;

    // 0x14140f4be: shr rax, cl
    rax = v6804;

    // 0x14140f4ce: mov r9, r14
    r9 = v6778;

    // 0x14140f4d8: mov rcx, r9
    rcx = v6836;

    // 0x14140f4df: mov rdx, r9
    rdx = v6836;

    // 0x14140f501: mov rbx, r14
    rbx = v6778;

    // 0x14140f504: mov r12, r14
    r12 = v6778;

    // 0x14140f50e: mov rcx, rbx
    rcx = v6900;

    // 0x14140f515: mov r15, rbx
    r15 = v6900;

    // 0x14140f551: mov rax, qword ptr [rbp - 0x18]
    rax = v5119;

    // 0x14140f555: mov r14, r13
    r14 = v6120;

    // 0x14140f563: mov rax, rcx
    rax = v6931;

    // 0x14140f576: mov rbx, r12
    rbx = v6891;

    // 0x14140f580: mov rcx, rbx
    rcx = v7035;

    // 0x14140f587: mov r15, rbx
    r15 = v7035;

    // 0x14140f58e: shr r15, cl
    r15 = v7050;

    // 0x14140f598: mov r13, qword ptr [rbp - 0x78]
    r13 = v5418;

    // 0x14140f59c: mov r12, qword ptr [rbp - 0x120]
    r12 = v5867;

    // 0x14140f5d3: mov r13, rcx
    r13 = v7132;

    // 0x14140f5e0: mov r15, qword ptr [rbp - 0x50]
    r15 = v4282;

    // 0x14140f5e4: mov r9, r15
    r9 = v7143;

    // 0x14140f5ee: mov rcx, r9
    rcx = v7154;

    // 0x14140f5f5: mov rbx, r9
    rbx = v7154;

    // 0x14140f60d: mov rcx, rbx
    rcx = v7194;

    // 0x14140f610: sub rcx, r8
    rcx = t71;

    // 0x14140f613: sub rcx, rdi
    rcx = v7214;

    // 0x14140f616: sub rcx, r10
    rcx = v7222;

    // 0x14140f619: sub rcx, r11
    rcx = v7230;

    // 0x14140f626: add rax, rcx
    rax = t72;

    // 0x14140f629: mov r9, qword ptr [rbp - 0x20]
    r9 = v4660;

    // 0x14140f63a: mov rbx, r15
    rbx = v7143;

    // 0x14140f644: mov rcx, rbx
    rcx = v7276;

    // 0x14140f64b: mov r14, rbx
    r14 = v7276;

    // 0x14140f66a: mov rcx, r14
    rcx = v7316;

    // 0x14140f66d: sub rcx, r8
    rcx = t73;

    // 0x14140f670: sub rcx, rdi
    rcx = v7336;

    // 0x14140f67b: sub rcx, r10
    rcx = v7344;

    // 0x14140f67e: sub rcx, r11
    rcx = v7367;

    // 0x14140f681: sub rcx, rax
    rcx = v7375;

    // 0x14140f68e: add rdx, rcx
    rdx = t74;

    // 0x14140f691: add rsi, qword ptr [rbp - 0x108]
    rsi = t75;

    // 0x14140f698: add rsi, r10
    rsi = v7401;

    // 0x14140f69b: add rsi, r11
    rsi = v7409;

    // 0x14140f69e: add rsi, rax
    rsi = v7417;

    // 0x14140f6ab: add rax, rsi
    rax = t76;

    // 0x14140f6b6: add rax, rdx
    rax = v7435;

    // 0x14140f6c4: mov rdi, qword ptr [rbp - 0x118]
    rdi = v6509;

    // 0x14140f6cd: mov rdx, r13
    rdx = v7139;

    // 0x14140f6d0: or rdx, r9
    rdx = v7258;

    // 0x14140f6da: mov r8, qword ptr [rbp - 0x28]
    r8 = v3156;

    // 0x14140f6de: mov rsi, r8
    rsi = v7508;

    // 0x14140f6e1: or rsi, qword ptr [rbp - 0x10]
    rsi = v6708;

    // 0x14140f6e5: or rsi, rdx
    rsi = v7490;

    // 0x14140f6e8: or rsi, rax
    rsi = v7481;

    // 0x14140f6eb: mov rax, qword ptr [rbp - 0x30]
    rax = v2833;

    // 0x14140f6f7: mov rax, qword ptr [rbp - 0x58]
    rax = v4803;

    // 0x14140f6fe: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2805;

    // 0x14140f705: sub rcx, rax
    rcx = v7561;

    // 0x14140f708: or rsi, qword ptr [rbp - 0x18]
    rsi = v6991;

    // 0x14140f714: add rcx, rax
    rcx = v7554;

    // 0x14140f71e: mov rax, qword ptr [rbp - 0xb8]
    rax = v2818;

    // 0x14140f725: mov rcx, qword ptr [rbp - 0x190]
    rcx = v2911;

    // 0x14140f72c: sub rax, rcx
    rax = t77;

    // 0x14140f733: add rax, rcx
    rax = v7614;

    // 0x14140f73d: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2944;

    // 0x14140f744: mov rcx, r13
    rcx = v7647;

    // 0x14140f747: sub rcx, r15
    rcx = t78;

    // 0x14140f74a: mov rax, rcx
    rax = v7651;

    // 0x14140f74d: imul rax, rdi
    rax = t79;

    // 0x14140f751: lea rdi, [rax + r15]
    rdi = t80;

    // 0x14140f755: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3449;

    // 0x14140f75c: sub rsi, rdi
    rsi = t81;

    // 0x14140f75f: imul rsi, qword ptr [rbp - 0x60]
    rsi = v7669;

    // 0x14140f764: add rax, rsi
    rax = t82;

    // 0x14140f767: sub rcx, rax
    rcx = t83;

    // 0x14140f76a: mov rdx, rcx
    rdx = v7689;

    // 0x14140f776: mov r8, qword ptr [rbp - 0x48]
    r8 = v5546;

    // 0x14140f7a2: mov r9, qword ptr [rbp - 0x148]
    r9 = v5548;

    // 0x14140f7c1: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5508;

    // 0x14140f7e7: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5700;

    // 0x14140f81b: mov rax, qword ptr [rbp - 0xe8]
    rax = v5678;

    // 0x14140f826: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5980;

    // 0x14140f82d: mov r11, qword ptr [rbp - 0x140]
    r11 = v6126;

    // 0x14140f834: mov rbx, qword ptr [rbp - 0x138]
    rbx = v6369;

    // 0x14140f869: lea rax, [rsi + rdx]
    rax = v7677;

    // 0x14140f86d: add rax, rdi
    rax = t84;

    // 0x14140f870: sub r11, rax
    r11 = t85;

    // 0x14140f873: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6708;

    // 0x14140f87b: sub rcx, rdx
    rcx = v7689;

    // 0x14140f87e: sub rcx, r11
    rcx = v8037;

    // 0x14140f881: mov r14, qword ptr [rbp - 0x18]
    r14 = v6991;

    // 0x14140f897: add rax, rcx
    rax = v8015;

    // 0x14140f89a: sub r8, rax
    r8 = t86;

    // 0x14140f89d: imul r13, r10
    r13 = t87;

    // 0x14140f8a1: sub r13, rdi
    r13 = t88;

    // 0x14140f8a4: sub r13, rdx
    r13 = v8085;

    // 0x14140f8a7: add rdx, rdi
    rdx = v7665;

    // 0x14140f8aa: sub r13, rcx
    r13 = v8093;

    // 0x14140f8ad: sub r13, rsi
    r13 = t89;

    // 0x14140f8b0: add rdx, rsi
    rdx = t90;

    // 0x14140f8b3: sub r8, r11
    r8 = v8073;

    // 0x14140f8b6: sub r13, r11
    r13 = v8117;

    // 0x14140f8b9: add rdx, r11
    rdx = v8125;

    // 0x14140f8bc: add rdx, rcx
    rdx = v8149;

    // 0x14140f8bf: mov r10, qword ptr [rbp - 0x70]
    r10 = v7139;

    // 0x14140f8c7: sub r13, r8
    r13 = v8141;

    // 0x14140f8ca: add rdx, r8
    rdx = v8157;

    // 0x14140f8cd: mov r11, qword ptr [rbp - 0x20]
    r11 = v7258;

    // 0x14140f8d5: add rdx, r13
    rdx = v8179;

    // 0x14140f8d8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4803;

    // 0x14140f8dc: mov rax, rsi
    rax = v8201;

    // 0x14140f900: or rcx, rax
    rcx = v8245;

    // 0x14140f903: mov rax, qword ptr [rbp - 0xc0]
    rax = v2970;

    // 0x14140f90a: sub rax, rcx
    rax = v8268;

    // 0x14140f912: add rax, rcx
    rax = v8261;

    // 0x14140f926: mov rdi, rsi
    rdi = v8201;

    // 0x14140f929: xor rdi, rax
    rdi = v8301;

    // 0x14140f930: mov rcx, rdi
    rcx = v8312;

    // 0x14140f937: mov r8, rdi
    r8 = v8312;

    // 0x14140f952: xor rsi, rax
    rsi = v8352;

    // 0x14140f959: mov rcx, rsi
    rcx = v8361;

    // 0x14140f960: mov rdi, rsi
    rdi = v8361;

    // 0x14140f999: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5546;

    // 0x14140f9a1: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2983;

    // 0x14140f9a8: sub rax, r8
    rax = v8427;

    // 0x14140f9af: add r8, rax
    r8 = v8441;

    // 0x14140f9b2: sub rcx, r8
    rcx = v8419;

    // 0x14140f9c6: mov rcx, rsi
    rcx = v8425;

    // 0x14140f9c9: mov r14, rsi
    r14 = v8425;

    // 0x14140f9cc: sub rcx, r8
    rcx = v8475;

    // 0x14140f9cf: add r8, rdi
    r8 = v8471;

    // 0x14140f9d2: sub rcx, rdi
    rcx = v8479;

    // 0x14140f9d5: add rdi, rax
    rdi = v8441;

    // 0x14140f9dc: add r8, rcx
    r8 = v8511;

    // 0x14140f9df: add rdi, rcx
    rdi = v8511;

    // 0x14140f9e9: add rdi, r8
    rdi = v8515;

    // 0x14140f9ec: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7108;

    // 0x14140f9f7: mov r10, qword ptr [rbp - 0x30]
    r10 = v2833;

    // 0x14140fa00: mov r8, qword ptr [rbp - 0x198]
    r8 = v2996;

    // 0x14140fa07: mov r15, qword ptr [rbp - 0x50]
    r15 = v4282;

    // 0x14140fa0b: sub r8, r15
    r8 = t91;

    // 0x14140fa1d: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5097;

    // 0x14140fa24: or rsi, qword ptr [rbp - 0x178]
    rsi = v4992;

    // 0x14140fa2f: or rsi, qword ptr [rbp - 0x180]
    rsi = v4912;

    // 0x14140fa46: imul rbx, r8
    rbx = v8570;

    // 0x14140fa4a: add rbx, r15
    rbx = t92;

    // 0x14140fa5a: sub rax, qword ptr [rbp - 0x100]
    rax = t93;

    // 0x14140fa6b: add r10, rax
    r10 = t94;

    // 0x14140fa6e: mov rax, qword ptr [rbp - 0x150]
    rax = v6486;

    // 0x14140fa75: or rax, qword ptr [rbp - 0x158]
    rax = t95;

    // 0x14140fa7c: or rax, qword ptr [rbp - 0x160]
    rax = t96;

    // 0x14140fa89: setne r15b
    r15 = t97;

    // 0x14140fa8d: or r15, qword ptr [rbp - 0x60]
    r15 = t98;

    // 0x14140fa95: or r15, qword ptr [rbp - 0x28]
    r15 = v8712;

    // 0x14140fa99: imul r15, r10
    r15 = t99;

    // 0x14140faa3: mov rcx, r14
    rcx = v8477;

    // 0x14140face: mov rsi, r9
    rsi = v7774;

    // 0x14140fae9: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5508;

    // 0x14140fb13: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5700;

    // 0x14140fb44: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x14140fb4b: mov r9, qword ptr [rbp - 0x40]
    r9 = v7458;

    // 0x14140fb53: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7593;

    // 0x14140fb5f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7628;

    // 0x14140fb73: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8282;

    // 0x14140fb95: mov rdx, rsi
    rdx = v8802;

    // 0x14140fb9d: mov rsi, rdx
    rsi = v9072;

    // 0x14140fbe6: mov r14, qword ptr [rbp - 0x100]
    r14 = v3011;

    // 0x14140fbed: lea rax, [r15 + r14]
    rax = t100;

    // 0x14140fbf1: sub rdx, rax
    rdx = t101;

    // 0x14140fbf4: mov r9, qword ptr [rbp - 0x10]
    r9 = v6708;

    // 0x14140fbfc: add rax, rdx
    rax = v9174;

    // 0x14140fbff: add rdx, r15
    rdx = v8737;

    // 0x14140fc14: mov r10, rdx
    r10 = v9198;

    // 0x14140fc17: neg r10
    r10 = t102;

    // 0x14140fc1a: mov r11, r10
    r11 = v9216;

    // 0x14140fc1d: sub r10, r14
    r10 = t103;

    // 0x14140fc20: add r10, r8
    r10 = t104;

    // 0x14140fc23: mov r8, r14
    r8 = v9172;

    // 0x14140fc26: imul r8, rdi
    r8 = t105;

    // 0x14140fc2a: sub r8, rdx
    r8 = t106;

    // 0x14140fc2d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6991;

    // 0x14140fc35: add rax, r11
    rax = v9190;

    // 0x14140fc38: sub r10, r11
    r10 = v9234;

    // 0x14140fc3b: sub r8, r11
    r8 = v9248;

    // 0x14140fc3e: mov r15, qword ptr [rbp - 0x70]
    r15 = v7139;

    // 0x14140fc46: add rax, r10
    rax = v9262;

    // 0x14140fc49: sub r8, r10
    r8 = v9278;

    // 0x14140fc51: add r8, rax
    r8 = v9292;

    // 0x14140fc5c: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v3026;

    // 0x14140fc63: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6010;

    // 0x14140fc6a: sub rcx, r13
    rcx = t107;

    // 0x14140fc77: add rax, rcx
    rax = t108;

    // 0x14140fc84: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6384;

    // 0x14140fc8b: sub rdi, rcx
    rdi = t109;

    // 0x14140fc8e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3156;

    // 0x14140fc96: add rdi, rcx
    rdi = v9355;

    // 0x14140fca3: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8712;

    // 0x14140fca7: imul r8, rbx
    r8 = t110;

    // 0x14140fcb5: lea r11, [r8 + rcx]
    r11 = t111;

    // 0x14140fcc7: sub r10, rdi
    r10 = t112;

    // 0x14140fcca: mov rdx, r9
    rdx = v9184;

    // 0x14140fcd1: sub r8, r11
    r8 = v9383;

    // 0x14140fcde: add r14, r8
    r14 = t113;

    // 0x14140fcf3: imul r12, r13
    r12 = t114;

    // 0x14140fcf7: sub r12, rdx
    r12 = v9439;

    // 0x14140fcfe: sub rax, rdx
    rax = v9345;

    // 0x14140fd01: sub rax, r12
    rax = v9455;

    // 0x14140fd04: add r12, rdx
    r12 = v9433;

    // 0x14140fd07: mov r9, r15
    r9 = v9286;

    // 0x14140fd0e: add r12, rax
    r12 = v9481;

    // 0x14140fd11: mov rax, r13
    rax = v9331;

    // 0x14140fd14: add rax, r12
    rax = v9493;

    // 0x14140fd1a: mov r13, qword ptr [rbp - 0x20]
    r13 = v7258;

    // 0x14140fd22: add r12, rax
    r12 = v9495;

    // 0x14140fd25: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2673;

    // 0x14140fd33: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3039;

    // 0x14140fd3a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5546;

    // 0x14140fd3e: sub rax, rcx
    rax = v9538;

    // 0x14140fd46: add rax, rcx
    rax = v9540;

    // 0x14140fd50: mov r12, rdx
    r12 = v9525;

    // 0x14140fd53: lea rax, [rdi + r10]
    rax = v9371;

    // 0x14140fd57: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6672;

    // 0x14140fd5e: sub rcx, rax
    rcx = t115;

    // 0x14140fd6b: add rdx, rcx
    rdx = t116;

    // 0x14140fd72: mov r15, rsi
    r15 = v9256;

    // 0x14140fd75: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7194;

    // 0x14140fd79: sub rcx, rax
    rcx = t117;

    // 0x14140fd7c: sub rcx, rdx
    rcx = v9605;

    // 0x14140fd89: add rsi, rcx
    rsi = t118;

    // 0x14140fd90: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7316;

    // 0x14140fd97: sub rcx, rax
    rcx = t119;

    // 0x14140fd9a: sub rcx, rdx
    rcx = v9637;

    // 0x14140fd9d: sub rcx, rsi
    rcx = v9645;

    // 0x14140fdaa: add rax, rcx
    rax = t120;

    // 0x14140fdb1: add rdi, qword ptr [rbp - 0x108]
    rdi = t121;

    // 0x14140fdb8: add rdi, r10
    rdi = v9675;

    // 0x14140fdbb: add rdi, rdx
    rdi = v9683;

    // 0x14140fdbe: add rdi, rsi
    rdi = v9691;

    // 0x14140fdcb: add rdx, rdi
    rdx = t122;

    // 0x14140fdce: add rdx, rax
    rdx = v9709;

    // 0x14140fde3: imul rax, rbx
    rax = t123;

    // 0x14140fde7: sub r8, r14
    r8 = v9411;

    // 0x14140fdf4: add rcx, r8
    rcx = t124;

    // 0x14140fdfb: sub r8, rcx
    r8 = v9742;

    // 0x14140fe08: add r8, rdx
    r8 = t125;

    // 0x14140fe13: add rax, qword ptr [rbp - 0x68]
    rax = t126;

    // 0x14140fe17: add rax, r11
    rax = v9786;

    // 0x14140fe1a: add rax, r14
    rax = v9794;

    // 0x14140fe1d: add rax, rcx
    rax = v9802;

    // 0x14140fe20: add rax, r8
    rax = v9810;

    // 0x14140fe2d: add rcx, rax
    rcx = t127;

    // 0x14140fe30: add rcx, qword ptr [rbp - 0x40]
    rcx = t128;

    // 0x14140fe3b: pop rbp
    rbp = v2057;

    // 0x1404701ea: mov rsp, r12
    rsp = v9573;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8989;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9002;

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
    rsi = v8193;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9026;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8543;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8657;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9312;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9517;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9554;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9876;

    // 0x14014ff7b: mov rax, rcx
    rax = v9870;

    // 0x14014ff88: mov r10, rsi
    r10 = v10004;

    // 0x14014ff8b: imul r10, r8
    r10 = t129;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10012;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t130;

    // 0x14014ff96: mov rcx, r10
    rcx = v10012;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t131;

    // 0x14014ff9d: shr rbx, cl
    rbx = t132;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9926;

    // 0x14014ffa3: xor rbx, r10
    rbx = t133;

    // 0x14014ffa6: imul rbx, r8
    rbx = t134;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t135;

    // 0x14014ffb1: or rax, r9
    rax = v9900;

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
    rdx = v10068;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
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

    // 0x14040e060: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140194fec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140194ffd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14140e7eb: push rbp
    *(uint8_t*)0x7fff001fee37 = t199;
    *(uint8_t*)0x7fff001fee36 = t200;
    *(uint8_t*)0x7fff001fee35 = t201;
    *(uint8_t*)0x7fff001fee34 = t202;
    *(uint8_t*)0x7fff001fee33 = t203;
    *(uint8_t*)0x7fff001fee32 = t204;
    *(uint8_t*)0x7fff001fee31 = t205;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14140e7fa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xb1;
    *(uint8_t*)0x7fff001fed2e = 0x17;
    *(uint8_t*)0x7fff001fed2d = 0x77;
    *(uint8_t*)0x7fff001fed2c = 0x66;
    *(uint8_t*)0x7fff001fed2b = 0xae;
    *(uint8_t*)0x7fff001fed2a = 0x3a;
    *(uint8_t*)0x7fff001fed29 = 0xb8;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x14140e806: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t227;
    *(uint8_t*)0x7fff001fed86 = t228;
    *(uint8_t*)0x7fff001fed85 = t229;
    *(uint8_t*)0x7fff001fed84 = t230;
    *(uint8_t*)0x7fff001fed83 = t231;
    *(uint8_t*)0x7fff001fed82 = t232;
    *(uint8_t*)0x7fff001fed81 = t233;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x14140e812: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t234;
    *(uint8_t*)0x7fff001fed7e = t235;
    *(uint8_t*)0x7fff001fed7d = t236;
    *(uint8_t*)0x7fff001fed7c = t237;
    *(uint8_t*)0x7fff001fed7b = t238;
    *(uint8_t*)0x7fff001fed7a = t239;
    *(uint8_t*)0x7fff001fed79 = t240;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x14140e840: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9aa7fd47bd963bdb;

    // 0x14140e843: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14140e854: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9aa7fd47bd963bdc;

    // 0x14140e883: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t241;
    *(uint8_t*)0x7fff001feca6 = t242;
    *(uint8_t*)0x7fff001feca5 = t243;
    *(uint8_t*)0x7fff001feca4 = t244;
    *(uint8_t*)0x7fff001feca3 = t245;
    *(uint8_t*)0x7fff001feca2 = t246;
    *(uint8_t*)0x7fff001feca1 = t247;
    *(uint64_t*)0x7fff001feca0 = v2911;

    // 0x14140e89c: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t248;
    *(uint8_t*)0x7fff001fed66 = t249;
    *(uint8_t*)0x7fff001fed65 = t250;
    *(uint8_t*)0x7fff001fed64 = t251;
    *(uint8_t*)0x7fff001fed63 = t252;
    *(uint8_t*)0x7fff001fed62 = t253;
    *(uint8_t*)0x7fff001fed61 = t254;
    *(uint64_t*)0x7fff001fed60 = v2944;

    // 0x14140e8ab: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2957;

    // 0x14140e8b7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t255;
    *(uint8_t*)0x7fff001fed76 = t256;
    *(uint8_t*)0x7fff001fed75 = t257;
    *(uint8_t*)0x7fff001fed74 = t258;
    *(uint8_t*)0x7fff001fed73 = t259;
    *(uint8_t*)0x7fff001fed72 = t260;
    *(uint8_t*)0x7fff001fed71 = t261;
    *(uint64_t*)0x7fff001fed70 = v2970;

    // 0x14140e8c6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2983;

    // 0x14140e8d5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t262;
    *(uint8_t*)0x7fff001fec9e = t263;
    *(uint8_t*)0x7fff001fec9d = t264;
    *(uint8_t*)0x7fff001fec9c = t265;
    *(uint8_t*)0x7fff001fec9b = t266;
    *(uint8_t*)0x7fff001fec9a = t267;
    *(uint8_t*)0x7fff001fec99 = t268;
    *(uint64_t*)0x7fff001fec98 = v2996;

    // 0x14140e8ec: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t269;
    *(uint8_t*)0x7fff001fed36 = t270;
    *(uint8_t*)0x7fff001fed35 = t271;
    *(uint8_t*)0x7fff001fed34 = t272;
    *(uint8_t*)0x7fff001fed33 = t273;
    *(uint8_t*)0x7fff001fed32 = t274;
    *(uint8_t*)0x7fff001fed31 = t275;
    *(uint64_t*)0x7fff001fed30 = v3011;

    // 0x14140e903: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t276;
    *(uint8_t*)0x7fff001fec96 = t277;
    *(uint8_t*)0x7fff001fec95 = t278;
    *(uint8_t*)0x7fff001fec94 = t279;
    *(uint8_t*)0x7fff001fec93 = t280;
    *(uint8_t*)0x7fff001fec92 = t281;
    *(uint8_t*)0x7fff001fec91 = t282;
    *(uint64_t*)0x7fff001fec90 = v3026;

    // 0x14140e912: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t283;
    *(uint8_t*)0x7fff001fec8e = t284;
    *(uint8_t*)0x7fff001fec8d = t285;
    *(uint8_t*)0x7fff001fec8c = t286;
    *(uint8_t*)0x7fff001fec8b = t287;
    *(uint8_t*)0x7fff001fec8a = t288;
    *(uint8_t*)0x7fff001fec89 = t289;
    *(uint64_t*)0x7fff001fec88 = v3039;

    // 0x14140e923: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001ff05f = t248;
    *(uint8_t*)0x7fff001ff05e = t249;
    *(uint8_t*)0x7fff001ff05d = t250;
    *(uint8_t*)0x7fff001ff05c = t251;
    *(uint8_t*)0x7fff001ff05b = t252;
    *(uint8_t*)0x7fff001ff05a = t253;
    *(uint8_t*)0x7fff001ff059 = t254;
    *(uint64_t*)0x7fff001ff058 = v2944;

    // 0x14140e944: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x14140e94b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3093;

    // 0x14140e95c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3074;

    // 0x14140e964: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3133;

    // 0x14140e977: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3156;

    // 0x14140e9a3: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2833;

    // 0x14140e9b0: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t290;
    *(uint8_t*)0x7fff001fee16 = t291;
    *(uint8_t*)0x7fff001fee15 = t292;
    *(uint8_t*)0x7fff001fee14 = t293;
    *(uint8_t*)0x7fff001fee13 = t294;
    *(uint8_t*)0x7fff001fee12 = t295;
    *(uint8_t*)0x7fff001fee11 = t296;
    *(uint64_t*)0x7fff001fee10 = v3242;

    // 0x14140e9c1: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3263;

    // 0x14140e9cb: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3233;

    // 0x14140e9ed: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3327;

    // 0x14140ea12: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t297;
    *(uint8_t*)0x7fff001fedd6 = t298;
    *(uint8_t*)0x7fff001fedd5 = t299;
    *(uint8_t*)0x7fff001fedd4 = t300;
    *(uint8_t*)0x7fff001fedd3 = t301;
    *(uint8_t*)0x7fff001fedd2 = t302;
    *(uint8_t*)0x7fff001fedd1 = t303;
    *(uint64_t*)0x7fff001fedd0 = v3377;

    // 0x14140ea26: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t304;
    *(uint8_t*)0x7fff001fede6 = t305;
    *(uint8_t*)0x7fff001fede5 = t306;
    *(uint8_t*)0x7fff001fede4 = t307;
    *(uint8_t*)0x7fff001fede3 = t308;
    *(uint8_t*)0x7fff001fede2 = t309;
    *(uint8_t*)0x7fff001fede1 = t310;
    *(uint64_t*)0x7fff001fede0 = v3406;

    // 0x14140ea30: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x14140ea5c: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3449;

    // 0x14140ea69: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140ea72: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140ea9e: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140eaa6: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140eab8: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140eb53: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3742;

    // 0x14140eb89: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3858;

    // 0x14140ec4d: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2875;

    // 0x14140ec53: mov byte ptr [rdx + r14], al
    *(uint8_t*)0x7fff001fec80 = 0x1;

    // 0x14140ec62: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4204;

    // 0x14140ecb4: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4297;

    // 0x14140ed5e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4282;

    // 0x14140ed84: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v4461;

    // 0x14140edda: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8e05e1ed8f40884f;

    // 0x14140ee0b: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4660;

    // 0x14140eec4: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4912;

    // 0x14140ef07: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4992;

    // 0x14140ef23: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4803;

    // 0x14140ef56: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5097;

    // 0x14140ef6a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5119;

    // 0x14140ef9d: mov qword ptr [rdx + r8], rbx
    *(uint64_t*)0x7fff001fed20 = v4803;

    // 0x14140f068: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5418;

    // 0x14140f078: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x14140f0af: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5508;

    // 0x14140f0b9: mov dword ptr [rbp - 0xc8], r9d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14140f0ca: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5548;

    // 0x14140f0dc: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140f0e4: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140f113: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5546;

    // 0x14140f121: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5678;

    // 0x14140f12f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5700;

    // 0x14140f13f: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140f14e: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140f163: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140f18e: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x75;
    *(uint8_t*)0x7fff001fed16 = 0xe0;
    *(uint8_t*)0x7fff001fed15 = 0xb8;
    *(uint8_t*)0x7fff001fed14 = 0x13;
    *(uint8_t*)0x7fff001fed13 = 0x36;
    *(uint8_t*)0x7fff001fed12 = 0x47;
    *(uint8_t*)0x7fff001fed11 = 0x93;
    *(uint64_t*)0x7fff001fed10 = v5867;

    // 0x14140f1f4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v5980;

    // 0x14140f215: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xaf;
    *(uint8_t*)0x7fff001fed9e = 0x87;
    *(uint8_t*)0x7fff001fed9d = 0xf;
    *(uint8_t*)0x7fff001fed9c = 0x2e;
    *(uint8_t*)0x7fff001fed9b = 0x75;
    *(uint8_t*)0x7fff001fed9a = 0xe9;
    *(uint8_t*)0x7fff001fed99 = 0xde;
    *(uint64_t*)0x7fff001fed98 = v6010;

    // 0x14140f280: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x14;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v6126;

    // 0x14140f2fc: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t311;
    *(uint8_t*)0x7fff001fecde = t312;
    *(uint8_t*)0x7fff001fecdd = t313;
    *(uint8_t*)0x7fff001fecdc = t314;
    *(uint8_t*)0x7fff001fecdb = t315;
    *(uint8_t*)0x7fff001fecda = t316;
    *(uint8_t*)0x7fff001fecd9 = t317;
    *(uint64_t*)0x7fff001fecd8 = v6269;

    // 0x14140f342: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t318;
    *(uint8_t*)0x7fff001fecd6 = t319;
    *(uint8_t*)0x7fff001fecd5 = t320;
    *(uint8_t*)0x7fff001fecd4 = t321;
    *(uint8_t*)0x7fff001fecd3 = t322;
    *(uint8_t*)0x7fff001fecd2 = t323;
    *(uint8_t*)0x7fff001fecd1 = t324;
    *(uint64_t*)0x7fff001fecd0 = v6351;

    // 0x14140f34d: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6369;

    // 0x14140f357: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t325;
    *(uint8_t*)0x7fff001fecce = t326;
    *(uint8_t*)0x7fff001feccd = t327;
    *(uint8_t*)0x7fff001feccc = t328;
    *(uint8_t*)0x7fff001feccb = t329;
    *(uint8_t*)0x7fff001fecca = t330;
    *(uint8_t*)0x7fff001fecc9 = t331;
    *(uint64_t*)0x7fff001fecc8 = v6384;

    // 0x14140f3ac: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t332;
    *(uint8_t*)0x7fff001fece6 = t333;
    *(uint8_t*)0x7fff001fece5 = t334;
    *(uint8_t*)0x7fff001fece4 = t335;
    *(uint8_t*)0x7fff001fece3 = t336;
    *(uint8_t*)0x7fff001fece2 = t337;
    *(uint8_t*)0x7fff001fece1 = t338;
    *(uint64_t*)0x7fff001fece0 = v6486;

    // 0x14140f3bb: and eax, edx
    *(bytes<0>*)<sym> = t339;

    // 0x14140f3c0: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t340;
    *(uint8_t*)0x7fff001fed1e = t341;
    *(uint8_t*)0x7fff001fed1d = t342;
    *(uint8_t*)0x7fff001fed1c = t343;
    *(uint8_t*)0x7fff001fed1b = t344;
    *(uint8_t*)0x7fff001fed1a = t345;
    *(uint8_t*)0x7fff001fed19 = t346;
    *(uint64_t*)0x7fff001fed18 = v6509;

    // 0x14140f44a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xef;
    *(uint8_t*)0x7fff001feda6 = 0x44;
    *(uint8_t*)0x7fff001feda5 = 0x5f;
    *(uint8_t*)0x7fff001feda4 = 0xb1;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0xbc;
    *(uint8_t*)0x7fff001feda1 = 0x5d;
    *(uint64_t*)0x7fff001feda0 = v6672;

    // 0x14140f469: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6708;

    // 0x14140f52c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x8b;
    *(uint8_t*)0x7fff001fed0e = 0x3a;
    *(uint8_t*)0x7fff001fed0d = 0x7a;
    *(uint8_t*)0x7fff001fed0c = 0xf;
    *(uint8_t*)0x7fff001fed0b = 0x1a;
    *(uint8_t*)0x7fff001fed0a = 0xaf;
    *(uint8_t*)0x7fff001fed09 = 0x2e;
    *(uint64_t*)0x7fff001fed08 = v6931;

    // 0x14140f54a: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x51;
    *(uint8_t*)0x7fff001fed06 = 0xa4;
    *(uint8_t*)0x7fff001fed05 = 0xb;
    *(uint8_t*)0x7fff001fed04 = 0x99;
    *(uint8_t*)0x7fff001fed03 = 0x8c;
    *(uint8_t*)0x7fff001fed02 = 0x8f;
    *(uint8_t*)0x7fff001fed01 = 0x25;
    *(uint64_t*)0x7fff001fed00 = v6969;

    // 0x14140f55b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6991;

    // 0x14140f5a3: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001fed27 = 0x75;
    *(uint8_t*)0x7fff001fed26 = 0xe0;
    *(uint8_t*)0x7fff001fed25 = 0xb8;
    *(uint8_t*)0x7fff001fed24 = 0x13;
    *(uint8_t*)0x7fff001fed23 = 0x36;
    *(uint8_t*)0x7fff001fed22 = 0x47;
    *(uint8_t*)0x7fff001fed21 = 0x93;
    *(uint64_t*)0x7fff001fed20 = v7068;

    // 0x14140f5c2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x35;
    *(uint8_t*)0x7fff001fedbe = 0x4f;
    *(uint8_t*)0x7fff001fedbd = 0xd5;
    *(uint8_t*)0x7fff001fedbc = 0xc1;
    *(uint8_t*)0x7fff001fedbb = 0x84;
    *(uint8_t*)0x7fff001fedba = 0x31;
    *(uint8_t*)0x7fff001fedb9 = 0x5;
    *(uint64_t*)0x7fff001fedb8 = v7108;

    // 0x14140f609: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x5;
    *(uint8_t*)0x7fff001fedb6 = 0xdd;
    *(uint8_t*)0x7fff001fedb5 = 0x87;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x8a;
    *(uint8_t*)0x7fff001fedb2 = 0x12;
    *(uint8_t*)0x7fff001fedb1 = 0x79;
    *(uint64_t*)0x7fff001fedb0 = v7194;

    // 0x14140f663: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xfa;
    *(uint8_t*)0x7fff001fedae = 0x7b;
    *(uint8_t*)0x7fff001fedad = 0xcd;
    *(uint8_t*)0x7fff001fedac = 0xf1;
    *(uint8_t*)0x7fff001fedab = 0x8e;
    *(uint8_t*)0x7fff001fedaa = 0x27;
    *(uint8_t*)0x7fff001feda9 = 0x6e;
    *(uint64_t*)0x7fff001feda8 = v7316;

    // 0x14140f673: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7139;

    // 0x14140f6ae: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7258;

    // 0x14140f6b9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t347;
    *(uint8_t*)0x7fff001fedf6 = t348;
    *(uint8_t*)0x7fff001fedf5 = t349;
    *(uint8_t*)0x7fff001fedf4 = t350;
    *(uint8_t*)0x7fff001fedf3 = t351;
    *(uint8_t*)0x7fff001fedf2 = t352;
    *(uint8_t*)0x7fff001fedf1 = t353;
    *(uint64_t*)0x7fff001fedf0 = v7458;

    // 0x14140f6d3: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7490;

    // 0x14140f710: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7571;

    // 0x14140f717: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7593;

    // 0x14140f736: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t354;
    *(uint8_t*)0x7fff001fed7e = t355;
    *(uint8_t*)0x7fff001fed7d = t356;
    *(uint8_t*)0x7fff001fed7c = t357;
    *(uint8_t*)0x7fff001fed7b = t358;
    *(uint8_t*)0x7fff001fed7a = t359;
    *(uint8_t*)0x7fff001fed79 = t360;
    *(uint64_t*)0x7fff001fed78 = v7628;

    // 0x14140f7b5: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140f7bb: cmp ebx, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = 0x1a2c0df;

    // 0x14140f7fb: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140f815: cmp ebx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x5c1c3f;

    // 0x14140f83b: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7953;

    // 0x14140f915: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8282;

    // 0x14140fa91: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t361;
    *(uint8_t*)0x7fff001fee06 = t362;
    *(uint8_t*)0x7fff001fee05 = t363;
    *(uint8_t*)0x7fff001fee04 = t364;
    *(uint8_t*)0x7fff001fee03 = t365;
    *(uint8_t*)0x7fff001fee02 = t366;
    *(uint8_t*)0x7fff001fee01 = t367;
    *(uint64_t*)0x7fff001fee00 = v8712;

    // 0x14140fad9: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140fae2: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140fb24: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140fb2e: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140fb41: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140fb4f: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t368;
    *(uint8_t*)0x7fff001fee46 = t369;
    *(uint8_t*)0x7fff001fee45 = t370;
    *(uint8_t*)0x7fff001fee44 = t371;
    *(uint8_t*)0x7fff001fee43 = t372;
    *(uint8_t*)0x7fff001fee42 = t373;
    *(uint8_t*)0x7fff001fee41 = t374;
    *(uint64_t*)0x7fff001fee40 = v8976;

    // 0x14140fb5a: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8989;

    // 0x14140fb66: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t375;
    *(uint8_t*)0x7fff001fee76 = t376;
    *(uint8_t*)0x7fff001fee75 = t377;
    *(uint8_t*)0x7fff001fee74 = t378;
    *(uint8_t*)0x7fff001fee73 = t379;
    *(uint8_t*)0x7fff001fee72 = t380;
    *(uint8_t*)0x7fff001fee71 = t381;
    *(uint64_t*)0x7fff001fee70 = v9002;

    // 0x14140fb6b: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t382;
    *(uint8_t*)0x7fff001feece = t383;
    *(uint8_t*)0x7fff001feecd = t384;
    *(uint8_t*)0x7fff001feecc = t385;
    *(uint8_t*)0x7fff001feecb = t386;
    *(uint8_t*)0x7fff001feeca = t387;
    *(uint8_t*)0x7fff001feec9 = t388;
    *(uint64_t*)0x7fff001feec8 = v8193;

    // 0x14140fb7a: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9026;

    // 0x14140fb82: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8543;

    // 0x14140fb8a: mov qword ptr [r12 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t389;
    *(uint8_t*)0x7fff001fef3e = t390;
    *(uint8_t*)0x7fff001fef3d = t391;
    *(uint8_t*)0x7fff001fef3c = t392;
    *(uint8_t*)0x7fff001fef3b = t393;
    *(uint8_t*)0x7fff001fef3a = t394;
    *(uint8_t*)0x7fff001fef39 = t395;
    *(uint64_t*)0x7fff001fef38 = v8657;

    // 0x14140fba2: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140fc54: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
    *(uint64_t*)0x7fff001fef60 = v9312;

    // 0x14140fd2c: mov qword ptr [rdx + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
    *(uint64_t*)0x7fff001fef98 = v9517;

    // 0x14140fd49: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9554;

    // 0x14140fdd1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t410;
    *(uint8_t*)0x7fff001fefde = t411;
    *(uint8_t*)0x7fff001fefdd = t412;
    *(uint8_t*)0x7fff001fefdc = t413;
    *(uint8_t*)0x7fff001fefdb = t414;
    *(uint8_t*)0x7fff001fefda = t415;
    *(uint8_t*)0x7fff001fefd9 = t416;
    *(uint64_t*)0x7fff001fefd8 = v9717;

    // 0x1404701ed: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x1404701f2;

    // 0x1404701fa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x1404701fe;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t417;
    *(uint8_t*)0x7fff001feff6 = t418;
    *(uint8_t*)0x7fff001feff5 = t419;
    *(uint8_t*)0x7fff001feff4 = t420;
    *(uint8_t*)0x7fff001feff3 = t421;
    *(uint8_t*)0x7fff001feff2 = t422;
    *(uint8_t*)0x7fff001feff1 = t423;
    *(uint64_t*)0x7fff001feff0 = v9882;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t424;
    *(uint8_t*)0x7fff001fefee = t425;
    *(uint8_t*)0x7fff001fefed = t426;
    *(uint8_t*)0x7fff001fefec = t427;
    *(uint8_t*)0x7fff001fefeb = t428;
    *(uint8_t*)0x7fff001fefea = t429;
    *(uint8_t*)0x7fff001fefe9 = t430;
    *(uint64_t*)0x7fff001fefe8 = v9890;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t431;
    *(uint8_t*)0x7fff001fefe6 = t432;
    *(uint8_t*)0x7fff001fefe5 = t433;
    *(uint8_t*)0x7fff001fefe4 = t434;
    *(uint8_t*)0x7fff001fefe3 = t435;
    *(uint8_t*)0x7fff001fefe2 = t436;
    *(uint8_t*)0x7fff001fefe1 = t437;
    *(uint64_t*)0x7fff001fefe0 = v9922;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t438;
    *(uint8_t*)0x7fff001fefde = t439;
    *(uint8_t*)0x7fff001fefdd = t440;
    *(uint8_t*)0x7fff001fefdc = t441;
    *(uint8_t*)0x7fff001fefdb = t442;
    *(uint8_t*)0x7fff001fefda = t443;
    *(uint8_t*)0x7fff001fefd9 = t444;
    *(uint64_t*)0x7fff001fefd8 = v9920;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd259e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
