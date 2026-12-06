# Devirtualized pseudocode — chain driver_1404473f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404473f3` |
| seed | `0x5daf72c8307f705c` |
| insns_emulated | `3616` |
| expected_insns | `968` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf69f0ebd335aa57e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 946 |
| raw mem_writes | 6276 |
| stmts after lifting | 2196 |
| constant-only writes before fold | 1281 |
| constant-only writes after fold  | 1281 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 677 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0xf69f0ebd335a9188
   rcx = 0x7b88877a3489a7a4
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf69f0ebd335aa580
```

## CSE common sub-expressions

```
    t1 = (v2917 - v2831)
    t2 = (v2919 - v2848)
    t3 = (v2935 + v2927)
    t4 = (v2848 + v2831)
    t5 = (v2949 + v2945)
    t6 = (v3580 ^ v3448)
    t7 = (v4241 ^ v4239)
    t8 = (v4243 * v4239)
    t9 = (v4254 >> 0x3c)
   t10 = (v4263 >> 0x20)
   t11 = (v4265 >> (zext<64>(extract<7:0>(v4256)) & 0x3f))
   t12 = (v4272 ^ v4250)
   t13 = (v4297 * v4239)
   t14 = (v4310 ^ v4308)
   t15 = (v4312 * v4308)
   t16 = (v4323 >> 0x3c)
   t17 = (v4332 >> 0x20)
   t18 = (v4334 >> (zext<64>(extract<7:0>(v4325)) & 0x3f))
   t19 = (v4341 ^ v4319)
   t20 = (v4348 * v4308)
   t21 = (v4304 ^ v4355)
   t22 = (v4366 ^ v4359)
   t23 = (v4377 ^ v4375)
   t24 = (v4379 * v4375)
   t25 = (v4390 >> 0x3c)
   t26 = (v4399 >> 0x20)
   t27 = (v4401 >> (zext<64>(extract<7:0>(v4392)) & 0x3f))
   t28 = (v4408 ^ v4386)
   t29 = (v4415 * v4375)
   t30 = (v4422 ^ v4355)
   t31 = (v4433 ^ v4426)
   t32 = (v3420 ^ v4444)
   t33 = (v4446 * v4444)
   t34 = (v4457 >> 0x3c)
   t35 = (v4466 >> 0x20)
   t36 = (v4468 >> (zext<64>(extract<7:0>(v4459)) & 0x3f))
   t37 = (v4442 | v4368)
   t38 = (v4475 ^ v4453)
   t39 = (v4500 * v4444)
   t40 = (v4507 ^ v4355)
   t41 = (v4522 ^ v4511)
   t42 = concat(0x0, ((v4536 == 1) ? 0x1 : 0x0))
   t43 = (v4531 | v4482)
   t44 = concat(0x0, ((v4563 == 0) ? 0x1 : 0x0))
   t45 = zext<?>(v4754)
   t46 = (v4775 * v4755)
   t47 = (v4977 - v4969)
   t48 = (v4987 + v4979)
   t49 = (v5242 - v5001)
   t50 = (v5443 - v5001)
   t51 = (v5445 - v5252)
   t52 = (v5501 + v5453)
   t53 = (v5544 + v5001)
   t54 = (v5554 - v5001)
   t55 = (v5556 - v5252)
   t56 = (v5600 - v5546)
   t57 = (v5637 + v5629)
   t58 = (v5546 + v3368)
   t59 = (v5663 + v5655)
   t60 = (v5718 ^ v3448)
   t61 = (v5733 * v5735)
   t62 = (v5735 - v5726)
   t63 = concat(extract<63:8>(v5688), 0x0)
   t64 = concat(extract<63:8>(v5688), 0x38)
   t65 = (v5834 - v5726)
   t66 = (v5737 - v5844)
   t67 = (v6350 - v6372)
   t68 = (v6374 + v6365)
   t69 = (v6400 - v6372)
   t70 = (v6407 - v6392)
   t71 = (v6425 + v6417)
   t72 = (v6435 * v6415)
   t73 = (v6415 + v6392)
   t74 = (v6437 - v6392)
   t75 = (v6511 - v6513)
   t76 = (v6515 + v6523)
   t77 = (v6525 - v6504)
   t78 = concat(extract<63:8>(v6485), 0x1)
   t79 = (v6610 * v6523)
   t80 = (v6612 + v6515)
   t81 = (v6616 - v6504)
   t82 = (v6632 + v6513)
   t83 = (v6634 + v6504)
   t84 = (v6682 & v6678)
   t85 = (v6680 + v6523)
   t86 = (v6691 & v6678)
   t87 = (v6700 + 0x30)
   t88 = (v6702 & v6678)
   t89 = (v6523 >> 0x26)
   t90 = (v6726 >> 0x26)
   t91 = zext<?>(v6735)
   t92 = concat(0x0, (((~(v6753) & ~(v6757)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6780)
   t94 = (v6781 << 0x26)
   t95 = (v6789 | v6710)
   t96 = (v6812 - v6796)
   t97 = (v6838 + v6796)
   t98 = (v6881 | v6390)
   t99 = (v6680 - v3487)
  t100 = concat(0x0, ((v6999 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7005)
  t102 = (v7013 | v6390)
  t103 = (v6642 - v7038)
  t104 = (v7060 * v6875)
  t105 = -(v7068)
  t106 = (v7080 + v7072)
  t107 = (v7102 + v7094)
  t108 = (v7116 - v7038)
  t109 = (v7118 - v7048)
  t110 = (v7094 - v7112)
  t111 = (v7148 + v7140)
  t112 = (v7172 + v7164)
  t113 = (v7200 * v6978)
  t114 = (v7207 + v3487)
  t115 = (v7232 * v7038)
  t116 = (v7038 + v7048)
  t117 = (v7234 - v7048)
  t118 = (v7304 - v7306)
  t119 = (v7308 + v7297)
  t120 = (v7324 + v7316)
  t121 = (v7326 * v4755)
  t122 = (v7338 - v7334)
  t123 = (v7334 + v7306)
  t124 = (v7356 - v7348)
  t125 = (v7386 - v7370)
  t126 = (v7410 + v7408)
  t127 = (v7428 + v7420)
  t128 = (v7582 + v7574)
  t129 = (v7596 + v7068)
  t130 = (v7612 + v7112)
  t131 = (v7652 + v7644)
  t132 = (v7654 + v5688)
  t133 = (v7838 * v7836)
  t134 = (v7844 >> 0x20)
  t135 = (v7853 >> 0x3c)
  t136 = (v7846 >> (zext<64>(extract<7:0>(v7855)) & 0x3f))
  t137 = (v7862 ^ v7840)
  t138 = (v7869 * v7836)
  t139 = (v7876 ^ v7832)
  t140 = (v7900 * v7880)
  t141 = (v7906 ^ v7832)
  t142 = (v7908 ^ v7902)
  t143 = (v7880 * v7834)
  t144 = (v7926 - v7922)
  t145 = extract<63:56>(v2048)
  t146 = extract<55:48>(v2048)
  t147 = extract<47:40>(v2048)
  t148 = extract<39:32>(v2048)
  t149 = extract<31:24>(v2048)
  t150 = extract<23:16>(v2048)
  t151 = extract<15:8>(v2048)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2054)
  t160 = extract<55:48>(v2054)
  t161 = extract<47:40>(v2054)
  t162 = extract<39:32>(v2054)
  t163 = extract<31:24>(v2054)
  t164 = extract<23:16>(v2054)
  t165 = extract<15:8>(v2054)
  t166 = extract<63:56>(v2058)
  t167 = extract<55:48>(v2058)
  t168 = extract<47:40>(v2058)
  t169 = extract<39:32>(v2058)
  t170 = extract<31:24>(v2058)
  t171 = extract<23:16>(v2058)
  t172 = extract<15:8>(v2058)
  t173 = extract<63:56>(v2056)
  t174 = extract<55:48>(v2056)
  t175 = extract<47:40>(v2056)
  t176 = extract<39:32>(v2056)
  t177 = extract<31:24>(v2056)
  t178 = extract<23:16>(v2056)
  t179 = extract<15:8>(v2056)
  t180 = extract<63:56>(v2051)
  t181 = extract<55:48>(v2051)
  t182 = extract<47:40>(v2051)
  t183 = extract<39:32>(v2051)
  t184 = extract<31:24>(v2051)
  t185 = extract<23:16>(v2051)
  t186 = extract<15:8>(v2051)
  t187 = extract<63:56>(v2053)
  t188 = extract<55:48>(v2053)
  t189 = extract<47:40>(v2053)
  t190 = extract<39:32>(v2053)
  t191 = extract<31:24>(v2053)
  t192 = extract<23:16>(v2053)
  t193 = extract<15:8>(v2053)
  t194 = extract<63:56>(v2055)
  t195 = extract<55:48>(v2055)
  t196 = extract<47:40>(v2055)
  t197 = extract<39:32>(v2055)
  t198 = extract<31:24>(v2055)
  t199 = extract<23:16>(v2055)
  t200 = extract<15:8>(v2055)
  t201 = extract<63:56>(v2057)
  t202 = extract<55:48>(v2057)
  t203 = extract<47:40>(v2057)
  t204 = extract<39:32>(v2057)
  t205 = extract<31:24>(v2057)
  t206 = extract<23:16>(v2057)
  t207 = extract<15:8>(v2057)
  t208 = extract<63:56>(v2403)
  t209 = extract<55:48>(v2403)
  t210 = extract<47:40>(v2403)
  t211 = extract<39:32>(v2403)
  t212 = extract<31:24>(v2403)
  t213 = extract<23:16>(v2403)
  t214 = extract<15:8>(v2403)
  t215 = extract<63:56>(v2059)
  t216 = extract<55:48>(v2059)
  t217 = extract<47:40>(v2059)
  t218 = extract<39:32>(v2059)
  t219 = extract<31:24>(v2059)
  t220 = extract<23:16>(v2059)
  t221 = extract<15:8>(v2059)
  t222 = extract<63:56>(v2049)
  t223 = extract<55:48>(v2049)
  t224 = extract<47:40>(v2049)
  t225 = extract<39:32>(v2049)
  t226 = extract<31:24>(v2049)
  t227 = extract<23:16>(v2049)
  t228 = extract<15:8>(v2049)
  t229 = extract<63:56>(v2831)
  t230 = extract<55:48>(v2831)
  t231 = extract<47:40>(v2831)
  t232 = extract<39:32>(v2831)
  t233 = extract<31:24>(v2831)
  t234 = extract<23:16>(v2831)
  t235 = extract<15:8>(v2831)
  t236 = extract<63:56>(v3381)
  t237 = extract<55:48>(v3381)
  t238 = extract<47:40>(v3381)
  t239 = extract<39:32>(v3381)
  t240 = extract<31:24>(v3381)
  t241 = extract<23:16>(v3381)
  t242 = extract<15:8>(v3381)
  t243 = extract<63:56>(v3394)
  t244 = extract<55:48>(v3394)
  t245 = extract<47:40>(v3394)
  t246 = extract<39:32>(v3394)
  t247 = extract<31:24>(v3394)
  t248 = extract<23:16>(v3394)
  t249 = extract<15:8>(v3394)
  t250 = extract<63:56>(v3407)
  t251 = extract<55:48>(v3407)
  t252 = extract<47:40>(v3407)
  t253 = extract<39:32>(v3407)
  t254 = extract<31:24>(v3407)
  t255 = extract<23:16>(v3407)
  t256 = extract<15:8>(v3407)
  t257 = extract<63:56>(v3435)
  t258 = extract<55:48>(v3435)
  t259 = extract<47:40>(v3435)
  t260 = extract<39:32>(v3435)
  t261 = extract<31:24>(v3435)
  t262 = extract<23:16>(v3435)
  t263 = extract<15:8>(v3435)
  t264 = extract<63:56>(v3448)
  t265 = extract<55:48>(v3448)
  t266 = extract<47:40>(v3448)
  t267 = extract<39:32>(v3448)
  t268 = extract<31:24>(v3448)
  t269 = extract<23:16>(v3448)
  t270 = extract<15:8>(v3448)
  t271 = extract<63:56>(v3461)
  t272 = extract<55:48>(v3461)
  t273 = extract<47:40>(v3461)
  t274 = extract<39:32>(v3461)
  t275 = extract<31:24>(v3461)
  t276 = extract<23:16>(v3461)
  t277 = extract<15:8>(v3461)
  t278 = extract<63:56>(v3474)
  t279 = extract<55:48>(v3474)
  t280 = extract<47:40>(v3474)
  t281 = extract<39:32>(v3474)
  t282 = extract<31:24>(v3474)
  t283 = extract<23:16>(v3474)
  t284 = extract<15:8>(v3474)
  t285 = extract<63:56>(v3594)
  t286 = extract<55:48>(v3594)
  t287 = extract<47:40>(v3594)
  t288 = extract<39:32>(v3594)
  t289 = extract<31:24>(v3594)
  t290 = extract<23:16>(v3594)
  t291 = extract<15:8>(v3594)
  t292 = extract<63:56>(v3601)
  t293 = extract<55:48>(v3601)
  t294 = extract<47:40>(v3601)
  t295 = extract<39:32>(v3601)
  t296 = extract<31:24>(v3601)
  t297 = extract<23:16>(v3601)
  t298 = extract<15:8>(v3601)
  t299 = extract<63:56>(v4482)
  t300 = extract<55:48>(v4482)
  t301 = extract<47:40>(v4482)
  t302 = extract<39:32>(v4482)
  t303 = extract<31:24>(v4482)
  t304 = extract<23:16>(v4482)
  t305 = extract<15:8>(v4482)
  t306 = (extract<31:0>(v4565) & 0x1)
  t307 = extract<63:56>(v4755)
  t308 = extract<55:48>(v4755)
  t309 = extract<47:40>(v4755)
  t310 = extract<39:32>(v4755)
  t311 = extract<31:24>(v4754)
  t312 = extract<23:16>(v4754)
  t313 = extract<15:8>(v4754)
  t314 = extract<63:56>(v5688)
  t315 = extract<55:48>(v5688)
  t316 = extract<47:40>(v5688)
  t317 = extract<39:32>(v5688)
  t318 = extract<31:24>(v5688)
  t319 = extract<23:16>(v5688)
  t320 = extract<15:8>(v5688)
  t321 = extract<63:56>(v6544)
  t322 = extract<55:48>(v6544)
  t323 = extract<47:40>(v6544)
  t324 = extract<39:32>(v6544)
  t325 = extract<31:24>(v6544)
  t326 = extract<23:16>(v6544)
  t327 = extract<15:8>(v6544)
  t328 = extract<63:56>(v5906)
  t329 = extract<55:48>(v5906)
  t330 = extract<47:40>(v5906)
  t331 = extract<39:32>(v5906)
  t332 = extract<31:24>(v5906)
  t333 = extract<23:16>(v5906)
  t334 = extract<15:8>(v5906)
  t335 = extract<63:56>(v6485)
  t336 = extract<55:48>(v6485)
  t337 = extract<47:40>(v6485)
  t338 = extract<39:32>(v6485)
  t339 = extract<31:24>(v6485)
  t340 = extract<23:16>(v6485)
  t341 = extract<15:8>(v6485)
  t342 = (extract<31:0>(v6728) + extract<31:0>(v6724))
  t343 = (v6684 - v6693)
  t344 = extract<63:56>(v6670)
  t345 = extract<55:48>(v6670)
  t346 = extract<47:40>(v6670)
  t347 = extract<39:32>(v6670)
  t348 = extract<31:24>(v6670)
  t349 = extract<23:16>(v6670)
  t350 = extract<15:8>(v6670)
  t351 = (v6710 - v6693)
  t352 = ((extract<31:0>(v6759) + v6735) + zext<?>(v6774))
  t353 = extract<63:56>(v6842)
  t354 = extract<55:48>(v6842)
  t355 = extract<47:40>(v6842)
  t356 = extract<39:32>(v6842)
  t357 = extract<31:24>(v6842)
  t358 = extract<23:16>(v6842)
  t359 = extract<15:8>(v6842)
  t360 = (extract<31:0>(v7003) & extract<31:0>(v7001))
  t361 = extract<63:56>(v7020)
  t362 = extract<55:48>(v7020)
  t363 = extract<47:40>(v7020)
  t364 = extract<39:32>(v7020)
  t365 = extract<31:24>(v7020)
  t366 = extract<23:16>(v7020)
  t367 = extract<15:8>(v7020)
  t368 = extract<63:56>(v7211)
  t369 = extract<55:48>(v7211)
  t370 = extract<47:40>(v7211)
  t371 = extract<39:32>(v7211)
  t372 = extract<31:24>(v7211)
  t373 = extract<23:16>(v7211)
  t374 = extract<15:8>(v7211)
  t375 = extract<63:56>(v7274)
  t376 = extract<55:48>(v7274)
  t377 = extract<47:40>(v7274)
  t378 = extract<39:32>(v7274)
  t379 = extract<31:24>(v7274)
  t380 = extract<23:16>(v7274)
  t381 = extract<15:8>(v7274)
  t382 = extract<63:56>(v7444)
  t383 = extract<55:48>(v7444)
  t384 = extract<47:40>(v7444)
  t385 = extract<39:32>(v7444)
  t386 = extract<31:24>(v7444)
  t387 = extract<23:16>(v7444)
  t388 = extract<15:8>(v7444)
  t389 = extract<63:56>(v7708)
  t390 = extract<55:48>(v7708)
  t391 = extract<47:40>(v7708)
  t392 = extract<39:32>(v7708)
  t393 = extract<31:24>(v7708)
  t394 = extract<23:16>(v7708)
  t395 = extract<15:8>(v7708)
  t396 = extract<63:56>(v7716)
  t397 = extract<55:48>(v7716)
  t398 = extract<47:40>(v7716)
  t399 = extract<39:32>(v7716)
  t400 = extract<31:24>(v7716)
  t401 = extract<23:16>(v7716)
  t402 = extract<15:8>(v7716)
  t403 = extract<63:56>(v7748)
  t404 = extract<55:48>(v7748)
  t405 = extract<47:40>(v7748)
  t406 = extract<39:32>(v7748)
  t407 = extract<31:24>(v7748)
  t408 = extract<23:16>(v7748)
  t409 = extract<15:8>(v7748)
  t410 = extract<63:56>(v7746)
  t411 = extract<55:48>(v7746)
  t412 = extract<47:40>(v7746)
  t413 = extract<39:32>(v7746)
  t414 = extract<31:24>(v7746)
  t415 = extract<23:16>(v7746)
  t416 = extract<15:8>(v7746)
  t417 = extract<63:56>(v7702)
  t418 = extract<55:48>(v7702)
  t419 = extract<47:40>(v7702)
  t420 = extract<39:32>(v7702)
  t421 = extract<31:24>(v7702)
  t422 = extract<23:16>(v7702)
  t423 = extract<15:8>(v7702)
  t424 = extract<7:0>(v7928)
  t425 = (0x2 * extract<7:0>(v7928))
  t426 = (0x3 * extract<7:0>(v7928))
  t427 = (0x4 * extract<7:0>(v7928))
  t428 = (0x5 * extract<7:0>(v7928))
  t429 = (0x6 * extract<7:0>(v7928))
  t430 = (0x7 * extract<7:0>(v7928))
  t431 = (0x8 * extract<7:0>(v7928))
  t432 = (0x9 * extract<7:0>(v7928))
  t433 = (0xa * extract<7:0>(v7928))
  t434 = (0xb * extract<7:0>(v7928))
  t435 = (0xc * extract<7:0>(v7928))
  t436 = (0xd * extract<7:0>(v7928))
  t437 = (0xe * extract<7:0>(v7928))
  t438 = (0xf * extract<7:0>(v7928))
  t439 = (0x10 * extract<7:0>(v7928))
  t440 = (0x11 * extract<7:0>(v7928))
  t441 = (0x12 * extract<7:0>(v7928))
  t442 = (0x13 * extract<7:0>(v7928))
  t443 = (0x14 * extract<7:0>(v7928))
  t444 = (0x15 * extract<7:0>(v7928))
  t445 = (0x16 * extract<7:0>(v7928))
  t446 = (0x17 * extract<7:0>(v7928))
  t447 = (0x18 * extract<7:0>(v7928))
  t448 = (0x19 * extract<7:0>(v7928))
  t449 = (0x1a * extract<7:0>(v7928))
  t450 = (0x1b * extract<7:0>(v7928))
  t451 = (0x1c * extract<7:0>(v7928))
  t452 = (0x1d * extract<7:0>(v7928))
  t453 = (0x1e * extract<7:0>(v7928))
  t454 = (0x1f * extract<7:0>(v7928))
  t455 = (0x20 * extract<7:0>(v7928))
  t456 = (0x21 * extract<7:0>(v7928))
  t457 = (0x22 * extract<7:0>(v7928))
  t458 = (0x23 * extract<7:0>(v7928))
  t459 = (0x24 * extract<7:0>(v7928))
  t460 = (0x25 * extract<7:0>(v7928))
  t461 = (0x26 * extract<7:0>(v7928))
  t462 = (0x27 * extract<7:0>(v7928))
  t463 = (0x28 * extract<7:0>(v7928))
  t464 = (0x29 * extract<7:0>(v7928))
  t465 = (0x2a * extract<7:0>(v7928))
  t466 = (0x2b * extract<7:0>(v7928))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14185ceaa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d5ff66: mov rbp, rsp
    rbp = v2809;

    // 0x140d5ff70: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140d5ff7f: mov rcx, qword ptr [r12 + 0x1b0]
    rcx = v2770;

    // 0x140d5ffbd: mov rsi, rcx
    rsi = v2844;

    // 0x140d5ffcf: sub rax, rdx
    rax = t1;

    // 0x140d5ffd2: sub rax, r10
    rax = t2;

    // 0x140d5ffdf: add rcx, rax
    rcx = t3;

    // 0x140d5ffe2: imul rcx, rdi
    rcx = v2937;

    // 0x140d5ffe6: add r10, rdx
    r10 = t4;

    // 0x140d5ffe9: add r10, rcx
    r10 = t5;

    // 0x140d60013: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140d60032: mov rax, rbx
    rax = v3022;

    // 0x140d60045: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140d6005e: mov r8, rcx
    r8 = v3063;

    // 0x140d60061: mov rdi, rcx
    rdi = v3063;

    // 0x140d60064: xor r8, rax
    r8 = v3065;

    // 0x140d6006b: mov rcx, r8
    rcx = v3078;

    // 0x140d60072: mov rdx, r8
    rdx = v3078;

    // 0x140d60089: mov r14, rdi
    r14 = v3069;

    // 0x140d6008c: xor r14, r11
    r14 = v3114;

    // 0x140d60093: mov rcx, r14
    rcx = v3125;

    // 0x140d6009a: mov r8, r14
    r8 = v3125;

    // 0x140d600a1: shr r8, cl
    r8 = v3140;

    // 0x140d600bc: mov r11, rdi
    r11 = v3069;

    // 0x140d600c3: xor r11, rax
    r11 = v3176;

    // 0x140d600ca: mov rcx, r11
    rcx = v3198;

    // 0x140d600d1: mov r14, r11
    r14 = v3198;

    // 0x140d6010f: or r8, rcx
    r8 = v3229;

    // 0x140d6011f: mov r11, rdi
    r11 = v3069;

    // 0x140d60122: xor r11, r8
    r11 = v3300;

    // 0x140d60129: mov rcx, r11
    rcx = v3311;

    // 0x140d60130: mov r14, r11
    r14 = v3311;

    // 0x140d60151: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140d6015c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140d60165: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140d60171: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140d6017d: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x140d60185: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140d60194: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140d601a3: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x140d601af: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140d601be: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140d601cd: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140d601d9: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2755;

    // 0x140d6020d: imul r13, rdx
    r13 = v3042;

    // 0x140d60232: mov r15, qword ptr [rbp - 0x28]
    r15 = v2996;

    // 0x140d6023a: xor r10, r14
    r10 = t6;

    // 0x140d6023d: mov r14, r10
    r14 = v3594;

    // 0x140d602b2: imul r10, rax
    r10 = v3679;

    // 0x140d602d0: imul r14, rdx
    r14 = v3706;

    // 0x140d60319: mov rsi, r15
    rsi = v3588;

    // 0x140d6031c: add rdx, r10
    rdx = v3832;

    // 0x140d60330: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3504;

    // 0x140d60334: mov r9, rdx
    r9 = v3867;

    // 0x140d60337: xor r9, rbx
    r9 = v3865;

    // 0x140d6033e: mov rcx, r9
    rcx = v3878;

    // 0x140d60345: mov r10, r9
    r10 = v3878;

    // 0x140d6035c: mov r15, rdx
    r15 = v3867;

    // 0x140d6035f: xor r15, r14
    r15 = v3914;

    // 0x140d60366: mov rcx, r15
    rcx = v3925;

    // 0x140d6036d: mov r9, r15
    r9 = v3925;

    // 0x140d6038f: mov r15, rdx
    r15 = v3867;

    // 0x140d60392: xor r15, r14
    r15 = v3976;

    // 0x140d60399: mov rcx, r15
    rcx = v3987;

    // 0x140d603a4: mov r12, r15
    r12 = v3987;

    // 0x140d603dc: mov r15, rdx
    r15 = v3867;

    // 0x140d603df: xor r15, r10
    r15 = v4064;

    // 0x140d603e6: mov rcx, r15
    rcx = v4075;

    // 0x140d603ed: mov r12, r15
    r12 = v4075;

    // 0x140d6042d: mov r15, rdx
    r15 = v3867;

    // 0x140d60430: xor r15, r14
    r15 = v4162;

    // 0x140d60437: mov rcx, r15
    rcx = v4173;

    // 0x140d6043e: mov r12, r15
    r12 = v4173;

    // 0x140d6046e: mov r15, r11
    r15 = v3420;

    // 0x140d60471: xor r15, r9
    r15 = t7;

    // 0x140d60474: imul r15, r9
    r15 = t8;

    // 0x140d60478: mov rcx, r15
    rcx = v4250;

    // 0x140d6047b: shr rcx, 0x3c
    rcx = t9;

    // 0x140d6047f: mov r14, r15
    r14 = v4250;

    // 0x140d60482: shr r14, 0x20
    r14 = t10;

    // 0x140d60486: shr r14, cl
    r14 = t11;

    // 0x140d60490: xor r14, r15
    r14 = t12;

    // 0x140d60493: imul r14, r9
    r14 = t13;

    // 0x140d604a1: mov r15, r11
    r15 = v3420;

    // 0x140d604a4: xor r15, r10
    r15 = t14;

    // 0x140d604a7: imul r15, r10
    r15 = t15;

    // 0x140d604ab: mov rcx, r15
    rcx = v4319;

    // 0x140d604ae: shr rcx, 0x3c
    rcx = t16;

    // 0x140d604b2: mov r9, r15
    r9 = v4319;

    // 0x140d604b5: shr r9, 0x20
    r9 = t17;

    // 0x140d604b9: shr r9, cl
    r9 = t18;

    // 0x140d604bc: xor r9, r15
    r9 = t19;

    // 0x140d604bf: imul r9, r10
    r9 = t20;

    // 0x140d604c3: xor r14, r9
    r14 = t21;

    // 0x140d604d0: xor r10, r14
    r10 = t22;

    // 0x140d604dd: mov r15, r11
    r15 = v3420;

    // 0x140d604e0: xor r15, r14
    r15 = t23;

    // 0x140d604e3: imul r15, r14
    r15 = t24;

    // 0x140d604e7: mov rcx, r15
    rcx = v4386;

    // 0x140d604ea: shr rcx, 0x3c
    rcx = t25;

    // 0x140d604ee: mov r12, r15
    r12 = v4386;

    // 0x140d604f1: shr r12, 0x20
    r12 = t26;

    // 0x140d604f5: shr r12, cl
    r12 = t27;

    // 0x140d604f8: xor r12, r15
    r12 = t28;

    // 0x140d604fb: imul r12, r14
    r12 = t29;

    // 0x140d604ff: xor r12, r9
    r12 = t30;

    // 0x140d6050c: xor rcx, r12
    rcx = t31;

    // 0x140d6050f: mov rdi, rcx
    rdi = v4435;

    // 0x140d6051c: xor r11, r14
    r11 = t32;

    // 0x140d6051f: imul r11, r14
    r11 = t33;

    // 0x140d60523: mov rcx, r11
    rcx = v4453;

    // 0x140d60526: shr rcx, 0x3c
    rcx = t34;

    // 0x140d6052a: mov r15, r11
    r15 = v4453;

    // 0x140d6052d: shr r15, 0x20
    r15 = t35;

    // 0x140d60531: shr r15, cl
    r15 = t36;

    // 0x140d60534: or rdi, r10
    rdi = t37;

    // 0x140d6053e: xor r15, r11
    r15 = t38;

    // 0x140d60541: imul r15, r14
    r15 = t39;

    // 0x140d60545: xor r15, r9
    r15 = t40;

    // 0x140d60558: xor rcx, r15
    rcx = t41;

    // 0x140d6055b: sete dl
    rdx = t42;

    // 0x140d60564: or rcx, rdi
    rcx = t43;

    // 0x140d60567: setne dl
    rdx = t44;

    // 0x140d60574: mov r11, r8
    r11 = v3500;

    // 0x140d6057e: mov rcx, r11
    rcx = v4578;

    // 0x140d60585: mov r10, r11
    r10 = v4578;

    // 0x140d605a0: mov r14, r8
    r14 = v3500;

    // 0x140d605aa: mov rcx, r14
    rcx = v4629;

    // 0x140d605b1: mov r9, r14
    r9 = v4629;

    // 0x140d605cf: mov r14, r8
    r14 = v3500;

    // 0x140d605d9: mov rcx, r14
    rcx = v4687;

    // 0x140d605e0: mov r15, r14
    r15 = v4687;

    // 0x140d6060e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2904;

    // 0x140d60612: and edx, edi
    rdx = t45;

    // 0x140d60622: sub r11, rbx
    r11 = v4773;

    // 0x140d60625: imul r11, rdx
    r11 = t46;

    // 0x140d6063a: mov r15, r8
    r15 = v3500;

    // 0x140d60644: mov rcx, r15
    rcx = v4807;

    // 0x140d6064b: mov r12, r15
    r12 = v4807;

    // 0x140d6065f: mov r14, rdi
    r14 = v4847;

    // 0x140d60688: mov rcx, r8
    rcx = v4891;

    // 0x140d6068f: mov rdi, r8
    rdi = v4891;

    // 0x140d606b7: add r11, rbx
    r11 = v4783;

    // 0x140d606ba: mov rcx, rdi
    rcx = v4951;

    // 0x140d606bd: sub rcx, r11
    rcx = t47;

    // 0x140d606ca: add rdi, rcx
    rdi = t48;

    // 0x140d606d1: add rdi, r11
    rdi = v4969;

    // 0x140d606de: mov r12, qword ptr [rbp - 0x58]
    r12 = v3050;

    // 0x140d606e2: mov r11, r12
    r11 = v5011;

    // 0x140d606e5: xor r11, r10
    r11 = v5009;

    // 0x140d606ec: mov rcx, r11
    rcx = v5022;

    // 0x140d606f3: mov r9, r11
    r9 = v5022;

    // 0x140d60707: mov r14, r12
    r14 = v5011;

    // 0x140d6070a: xor r14, rbx
    r14 = v5051;

    // 0x140d60711: mov rcx, r14
    rcx = v5062;

    // 0x140d60718: mov r8, r14
    r8 = v5062;

    // 0x140d60740: mov rbx, rcx
    rbx = v5122;

    // 0x140d60754: mov r10, r12
    r10 = v5011;

    // 0x140d60757: xor r10, r9
    r10 = v5142;

    // 0x140d6075e: mov rcx, r10
    rcx = v5153;

    // 0x140d60765: mov r11, r10
    r11 = v5153;

    // 0x140d6078d: mov r15, qword ptr [rbp - 0x48]
    r15 = v2902;

    // 0x140d607a4: sub r11, rdi
    r11 = t49;

    // 0x140d607a7: imul r11, rcx
    r11 = v5244;

    // 0x140d607ab: mov rcx, rbx
    rcx = v5129;

    // 0x140d607be: mov r10, r12
    r10 = v5011;

    // 0x140d607c1: xor r10, r9
    r10 = v5267;

    // 0x140d607c8: mov rcx, r10
    rcx = v5278;

    // 0x140d607cf: mov r14, r10
    r14 = v5278;

    // 0x140d607fe: mov rdx, rcx
    rdx = v5359;

    // 0x140d6080b: mov r10, r12
    r10 = v5011;

    // 0x140d6080e: xor r10, r9
    r10 = v5363;

    // 0x140d60815: mov rcx, r10
    rcx = v5374;

    // 0x140d6081c: mov rbx, r10
    rbx = v5374;

    // 0x140d6082b: mov r14, rdx
    r14 = v5405;

    // 0x140d6083f: mov rax, rbx
    rax = v5425;

    // 0x140d60842: sub rax, rdi
    rax = t50;

    // 0x140d60845: sub rax, r11
    rax = t51;

    // 0x140d60852: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3069;

    // 0x140d60856: xor rdx, r8
    rdx = v5461;

    // 0x140d6085d: mov rcx, rdx
    rcx = v5472;

    // 0x140d60864: mov r9, rdx
    r9 = v5472;

    // 0x140d60878: add rcx, rax
    rcx = t52;

    // 0x140d6088e: lea rax, [r11 + rcx]
    rax = v5252;

    // 0x140d60892: add rax, rdi
    rax = t53;

    // 0x140d60895: mov rdx, r9
    rdx = v5522;

    // 0x140d60898: sub rdx, rdi
    rdx = t54;

    // 0x140d6089b: sub rdx, r11
    rdx = t55;

    // 0x140d6089e: sub rdx, rcx
    rdx = v5564;

    // 0x140d608a1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3521;

    // 0x140d608a9: mov r8, r15
    r8 = v5220;

    // 0x140d608b9: sub rsi, rax
    rsi = t56;

    // 0x140d608c3: mov r9, rcx
    r9 = v5610;

    // 0x140d608ca: sub rdx, rsi
    rdx = v5572;

    // 0x140d608d7: add rcx, rdx
    rcx = t57;

    // 0x140d608da: add rax, qword ptr [rbp - 0x90]
    rax = t58;

    // 0x140d608e1: add rax, rsi
    rax = v5647;

    // 0x140d608ee: add rdx, rax
    rdx = t59;

    // 0x140d608f9: add rdx, rcx
    rdx = v5665;

    // 0x140d6091a: xor rax, qword ptr [rbp - 0x30]
    rax = t60;

    // 0x140d60928: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3381;

    // 0x140d6092c: imul r11, rcx
    r11 = t61;

    // 0x140d60930: sub rcx, rax
    rcx = t62;

    // 0x140d6093c: mov dl, byte ptr [rbp - 1]
    rdx = t63;

    // 0x140d6093f: or dl, bl
    rdx = t64;

    // 0x140d6094b: or rdx, r14
    rdx = v5412;

    // 0x140d60977: mov rcx, rsi
    rcx = v5815;

    // 0x140d6097a: sub rcx, rax
    rcx = t65;

    // 0x140d6097d: lea r8, [rdx + rax]
    r8 = v5726;

    // 0x140d60981: sub rcx, rdx
    rcx = v5836;

    // 0x140d60988: sub r11, r8
    r11 = t66;

    // 0x140d6098b: add r8, rcx
    r8 = v5844;

    // 0x140d6098e: sub r11, rcx
    r11 = v5858;

    // 0x140d60995: mov rsi, r12
    rsi = v5011;

    // 0x140d609a6: mov rax, rsi
    rax = v5888;

    // 0x140d609ac: mov rdi, rax
    rdi = v5899;

    // 0x140d609af: add r11, r8
    r11 = v5866;

    // 0x140d609d7: mov rcx, rax
    rcx = v5937;

    // 0x140d609da: mov rsi, rdx
    rsi = v5938;

    // 0x140d609e0: or r14, qword ptr [rbp - 0x10]
    r14 = v5224;

    // 0x140d609eb: add rcx, rdi
    rcx = v5904;

    // 0x140d609f1: mov rax, qword ptr [rbp - 0xe8]
    rax = v3726;

    // 0x140d609f8: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3846;

    // 0x140d609ff: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4131;

    // 0x140d60a30: mov r12, rcx
    r12 = v5972;

    // 0x140d60a37: mov rax, rcx
    rax = v5972;

    // 0x140d60a7c: mov rdx, rcx
    rdx = v5972;

    // 0x140d60ae7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3394;

    // 0x140d60aee: sub rcx, rdx
    rcx = t67;

    // 0x140d60af1: add rcx, rsi
    rcx = t68;

    // 0x140d60af4: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5954;

    // 0x140d60afb: imul rcx, r15
    rcx = v6382;

    // 0x140d60b09: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2902;

    // 0x140d60b10: sub rax, rdx
    rax = t69;

    // 0x140d60b13: mov rsi, rdx
    rsi = v6372;

    // 0x140d60b16: sub rax, rcx
    rax = t70;

    // 0x140d60b23: add rdx, rax
    rdx = t71;

    // 0x140d60b30: imul rax, rsi
    rax = t72;

    // 0x140d60b34: add rsi, rcx
    rsi = t73;

    // 0x140d60b37: sub rax, rcx
    rax = t74;

    // 0x140d60b3a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5610;

    // 0x140d60b42: add rsi, rdx
    rsi = v6441;

    // 0x140d60b45: sub rax, rdx
    rax = v6449;

    // 0x140d60b48: mov r12, qword ptr [rbp - 0x20]
    r12 = v5582;

    // 0x140d60b50: add rax, rsi
    rax = v6463;

    // 0x140d60b53: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5341;

    // 0x140d60b78: mov r10, qword ptr [rbp - 0x88]
    r10 = v2831;

    // 0x140d60b7f: sub rsi, r10
    rsi = t75;

    // 0x140d60b82: mov r9, qword ptr [rbp - 0x108]
    r9 = v3407;

    // 0x140d60b89: lea rdi, [rsi + r9]
    rdi = t76;

    // 0x140d60b8d: sub rdi, rdx
    rdi = t77;

    // 0x140d60b97: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x140d60b9b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5688;

    // 0x140d60baa: setne al
    rax = t78;

    // 0x140d60bad: or al, byte ptr [rbp - 1]
    rax = t78;

    // 0x140d60bc9: imul rdi, r9
    rdi = t79;

    // 0x140d60bcd: add rdi, rsi
    rdi = t80;

    // 0x140d60bd0: sub rdi, rdx
    rdi = t81;

    // 0x140d60bdd: add r13, r10
    r13 = t82;

    // 0x140d60be0: add r13, rdx
    r13 = t83;

    // 0x140d60be3: sub rdi, rcx
    rdi = v6624;

    // 0x140d60bea: add rcx, r13
    rcx = v6642;

    // 0x140d60bed: add rcx, rdi
    rcx = v6662;

    // 0x140d60bfa: mov r10, qword ptr [rbp - 0x110]
    r10 = v3461;

    // 0x140d60c01: mov rsi, r10
    rsi = v6680;

    // 0x140d60c04: and rsi, rdx
    rsi = t84;

    // 0x140d60c07: lea rdi, [r10 + r9]
    rdi = t85;

    // 0x140d60c0b: and rdi, rdx
    rdi = t86;

    // 0x140d60c0e: lea r8, [r10 + r9]
    r8 = t85;

    // 0x140d60c12: add r8, 0x30
    r8 = t87;

    // 0x140d60c16: and r8, rdx
    r8 = t88;

    // 0x140d60c19: shr r9, 0x26
    r9 = t89;

    // 0x140d60c1d: mov rdx, r9
    rdx = v6717;

    // 0x140d60c20: mov r9, r10
    r9 = v6680;

    // 0x140d60c23: shr r9, 0x26
    r9 = t90;

    // 0x140d60c27: add r9d, edx
    r9 = t91;

    // 0x140d60c2f: seta dl
    rdx = t92;

    // 0x140d60c39: adc edx, r9d
    rdx = t93;

    // 0x140d60c3c: shl rdx, 0x26
    rdx = t94;

    // 0x140d60c40: or rdx, r8
    rdx = t95;

    // 0x140d60c49: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3435;

    // 0x140d60c50: sub rsi, rdx
    rsi = t96;

    // 0x140d60c59: or rcx, r12
    rcx = v6824;

    // 0x140d60c5c: imul rcx, rsi
    rcx = v6814;

    // 0x140d60c60: add rcx, rdx
    rcx = t97;

    // 0x140d60c6a: mov r9, r14
    r9 = v6542;

    // 0x140d60c6d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3050;

    // 0x140d60c71: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3504;

    // 0x140d60c75: sub rsi, rdx
    rsi = v6863;

    // 0x140d60c78: mov r8, qword ptr [rbp - 0x60]
    r8 = v4755;

    // 0x140d60c7c: mov rcx, r8
    rcx = v6875;

    // 0x140d60c7f: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4922;

    // 0x140d60c86: or rcx, r14
    rcx = v6877;

    // 0x140d60c89: or rcx, r15
    rcx = t98;

    // 0x140d60c90: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3594;

    // 0x140d60c97: sub rdi, rdx
    rdi = v6899;

    // 0x140d60c9a: add rdx, rcx
    rdx = v6895;

    // 0x140d60c9d: sub rdi, rcx
    rdi = v6901;

    // 0x140d60ca0: sub rsi, rcx
    rsi = v6867;

    // 0x140d60ca7: add rdx, rdi
    rdx = v6933;

    // 0x140d60caa: mov rcx, rsi
    rcx = v6925;

    // 0x140d60cad: sub rcx, rdi
    rcx = v6945;

    // 0x140d60cb4: add rcx, rdx
    rcx = v6937;

    // 0x140d60cbe: sub r10, qword ptr [rbp - 0x80]
    r10 = t99;

    // 0x140d60ccc: sete cl
    rcx = t100;

    // 0x140d60ccf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4538;

    // 0x140d60cd3: and edx, ecx
    rdx = t101;

    // 0x140d60cd5: or rdx, qword ptr [rbp - 0x138]
    rdx = v7006;

    // 0x140d60cdc: or rdx, r15
    rdx = t102;

    // 0x140d60ce3: mov r9, qword ptr [rbp - 0x128]
    r9 = v3474;

    // 0x140d60cea: sub r13, r9
    r13 = t103;

    // 0x140d60ced: imul r13, r15
    r13 = v7040;

    // 0x140d60d0a: add r15, rdx
    r15 = v7058;

    // 0x140d60d0d: imul r15, r8
    r15 = t104;

    // 0x140d60d11: sub rdx, r15
    rdx = t105;

    // 0x140d60d1e: add rsi, rdx
    rsi = t106;

    // 0x140d60d25: sub rdx, rsi
    rdx = v7072;

    // 0x140d60d32: add rdi, rdx
    rdi = t107;

    // 0x140d60d35: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7104;

    // 0x140d60d3a: mov rax, qword ptr [rbp - 0x40]
    rax = v5815;

    // 0x140d60d3e: sub rax, r9
    rax = t108;

    // 0x140d60d41: sub rax, r13
    rax = t109;

    // 0x140d60d44: mov r8, rbx
    r8 = v6457;

    // 0x140d60d4b: sub rdx, rdi
    rdx = t110;

    // 0x140d60d58: add r11, rdx
    r11 = t111;

    // 0x140d60d5b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5412;

    // 0x140d60d66: sub rdx, r11
    rdx = v7140;

    // 0x140d60d73: add rbx, rdx
    rbx = t112;

    // 0x140d60d7a: or r8, r12
    r8 = v6479;

    // 0x140d60d7d: or r8, qword ptr [rbp - 0x50]
    r8 = v7020;

    // 0x140d60d81: or r8, r14
    r8 = v7193;

    // 0x140d60d84: imul r8, r10
    r8 = t113;

    // 0x140d60d88: add r8, qword ptr [rbp - 0x80]
    r8 = t114;

    // 0x140d60d8c: mov r10, qword ptr [rbp - 0x68]
    r10 = v2673;

    // 0x140d60da1: imul r8, r9
    r8 = t115;

    // 0x140d60da5: add r9, r13
    r9 = t116;

    // 0x140d60da8: sub r8, r13
    r8 = t117;

    // 0x140d60dab: add r9, rax
    r9 = v7238;

    // 0x140d60dae: sub r8, rax
    r8 = v7246;

    // 0x140d60db5: add r8, r9
    r8 = v7254;

    // 0x140d60dbf: mov r12, r10
    r12 = v7219;

    // 0x140d60dd0: mov r8, qword ptr [rbp - 0x88]
    r8 = v2831;

    // 0x140d60dd7: mov r10, qword ptr [rbp - 0x90]
    r10 = v3368;

    // 0x140d60dde: sub r8, r10
    r8 = t118;

    // 0x140d60de1: add r8, rax
    r8 = t119;

    // 0x140d60dee: add rax, r8
    rax = t120;

    // 0x140d60df1: imul rax, qword ptr [rbp - 0x60]
    rax = t121;

    // 0x140d60df6: mov r9, qword ptr [rbp - 0x38]
    r9 = v5522;

    // 0x140d60dfa: sub r9, rax
    r9 = t122;

    // 0x140d60dfd: add rax, r10
    rax = t123;

    // 0x140d60e0a: sub r8, rax
    r8 = t124;

    // 0x140d60e11: add rax, r8
    rax = v7348;

    // 0x140d60e14: sub r9, r8
    r9 = v7340;

    // 0x140d60e21: sub r8, rax
    r8 = t125;

    // 0x140d60e28: sub r9, r8
    r9 = v7378;

    // 0x140d60e2b: mov r13, r9
    r13 = v7400;

    // 0x140d60e38: add r9, r13
    r9 = t126;

    // 0x140d60e3b: add r8, rax
    r8 = v7370;

    // 0x140d60e48: add rax, r8
    rax = t127;

    // 0x140d60e4b: mov r13, qword ptr [rbp - 0x20]
    r13 = v5582;

    // 0x140d60e53: add rax, r9
    rax = v7430;

    // 0x140d60e5e: mov r9, qword ptr [rbp - 0x130]
    r9 = v3422;

    // 0x140d60e65: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4951;

    // 0x140d60e80: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5425;

    // 0x140d60e8a: sub r8, rax
    r8 = v7491;

    // 0x140d60e8d: mov r14, r8
    r14 = v7499;

    // 0x140d60ea4: add r10, rax
    r10 = v7523;

    // 0x140d60eb4: add rax, r8
    rax = v7541;

    // 0x140d60ece: sub rdx, rbx
    rdx = v7164;

    // 0x140d60edb: add r8, rdx
    r8 = t128;

    // 0x140d60ee2: add rax, r9
    rax = v7463;

    // 0x140d60ee5: add rax, r15
    rax = t129;

    // 0x140d60ee8: add rax, rsi
    rax = v7604;

    // 0x140d60eeb: add rax, rdi
    rax = t130;

    // 0x140d60eee: add rax, r11
    rax = v7620;

    // 0x140d60ef1: add rax, rbx
    rax = v7628;

    // 0x140d60ef4: add rax, r8
    rax = v7636;

    // 0x140d60f01: add rcx, rax
    rcx = t131;

    // 0x140d60f04: add rcx, qword ptr [rbp - 0x18]
    rcx = t132;

    // 0x140d60f0f: pop rbp
    rbp = v2057;

    // 0x1403fedbe: mov rsp, r12
    rsp = v7293;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5906;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6485;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6670;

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
    r9 = v6842;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6959;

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
    rdi = v7211;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7274;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7752;

    // 0x14001603c: mov rax, rcx
    rax = v7696;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7696;

    // 0x140016056: imul r10, r9
    r10 = t133;

    // 0x14001605a: mov rbx, r10
    rbx = v7840;

    // 0x14001605d: shr rbx, 0x20
    rbx = t134;

    // 0x140016061: mov rcx, r10
    rcx = v7840;

    // 0x140016064: shr rcx, 0x3c
    rcx = t135;

    // 0x140016068: shr rbx, cl
    rbx = t136;

    // 0x14001606b: xor rbx, r10
    rbx = t137;

    // 0x14001606e: imul rbx, r9
    rbx = t138;

    // 0x140016072: xor rbx, rax
    rbx = t139;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t140;

    // 0x140016099: xor rdi, rax
    rdi = t141;

    // 0x14001609c: xor rdi, rcx
    rdi = t142;

    // 0x14001609f: imul rbx, rdx
    rbx = t143;

    // 0x1400160aa: sub rax, rbx
    rax = t144;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7915;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee77 = t152;
    *(uint8_t*)0x7fff001fee76 = t153;
    *(uint8_t*)0x7fff001fee75 = t154;
    *(uint8_t*)0x7fff001fee74 = t155;
    *(uint8_t*)0x7fff001fee73 = t156;
    *(uint8_t*)0x7fff001fee72 = t157;
    *(uint8_t*)0x7fff001fee71 = t158;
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
    *(uint8_t*)0x7fff001fee97 = t159;
    *(uint8_t*)0x7fff001fee96 = t160;
    *(uint8_t*)0x7fff001fee95 = t161;
    *(uint8_t*)0x7fff001fee94 = t162;
    *(uint8_t*)0x7fff001fee93 = t163;
    *(uint8_t*)0x7fff001fee92 = t164;
    *(uint8_t*)0x7fff001fee91 = t165;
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
    *(uint8_t*)0x7fff001feecf = t166;
    *(uint8_t*)0x7fff001feece = t167;
    *(uint8_t*)0x7fff001feecd = t168;
    *(uint8_t*)0x7fff001feecc = t169;
    *(uint8_t*)0x7fff001feecb = t170;
    *(uint8_t*)0x7fff001feeca = t171;
    *(uint8_t*)0x7fff001feec9 = t172;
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
    *(uint8_t*)0x7fff001fee27 = t173;
    *(uint8_t*)0x7fff001fee26 = t174;
    *(uint8_t*)0x7fff001fee25 = t175;
    *(uint8_t*)0x7fff001fee24 = t176;
    *(uint8_t*)0x7fff001fee23 = t177;
    *(uint8_t*)0x7fff001fee22 = t178;
    *(uint8_t*)0x7fff001fee21 = t179;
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
    *(uint8_t*)0x7fff001fef2f = t180;
    *(uint8_t*)0x7fff001fef2e = t181;
    *(uint8_t*)0x7fff001fef2d = t182;
    *(uint8_t*)0x7fff001fef2c = t183;
    *(uint8_t*)0x7fff001fef2b = t184;
    *(uint8_t*)0x7fff001fef2a = t185;
    *(uint8_t*)0x7fff001fef29 = t186;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t187;
    *(uint8_t*)0x7fff001fef3e = t188;
    *(uint8_t*)0x7fff001fef3d = t189;
    *(uint8_t*)0x7fff001fef3c = t190;
    *(uint8_t*)0x7fff001fef3b = t191;
    *(uint8_t*)0x7fff001fef3a = t192;
    *(uint8_t*)0x7fff001fef39 = t193;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t194;
    *(uint8_t*)0x7fff001fef46 = t195;
    *(uint8_t*)0x7fff001fef45 = t196;
    *(uint8_t*)0x7fff001fef44 = t197;
    *(uint8_t*)0x7fff001fef43 = t198;
    *(uint8_t*)0x7fff001fef42 = t199;
    *(uint8_t*)0x7fff001fef41 = t200;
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
    *(uint8_t*)0x7fff001fef67 = t201;
    *(uint8_t*)0x7fff001fef66 = t202;
    *(uint8_t*)0x7fff001fef65 = t203;
    *(uint8_t*)0x7fff001fef64 = t204;
    *(uint8_t*)0x7fff001fef63 = t205;
    *(uint8_t*)0x7fff001fef62 = t206;
    *(uint8_t*)0x7fff001fef61 = t207;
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
    *(uint8_t*)0x7fff001fef97 = t208;
    *(uint8_t*)0x7fff001fef96 = t209;
    *(uint8_t*)0x7fff001fef95 = t210;
    *(uint8_t*)0x7fff001fef94 = t211;
    *(uint8_t*)0x7fff001fef93 = t212;
    *(uint8_t*)0x7fff001fef92 = t213;
    *(uint8_t*)0x7fff001fef91 = t214;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t215;
    *(uint8_t*)0x7fff001fef9e = t216;
    *(uint8_t*)0x7fff001fef9d = t217;
    *(uint8_t*)0x7fff001fef9c = t218;
    *(uint8_t*)0x7fff001fef9b = t219;
    *(uint8_t*)0x7fff001fef9a = t220;
    *(uint8_t*)0x7fff001fef99 = t221;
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
    *(uint8_t*)0x7fff001fefb7 = t222;
    *(uint8_t*)0x7fff001fefb6 = t223;
    *(uint8_t*)0x7fff001fefb5 = t224;
    *(uint8_t*)0x7fff001fefb4 = t225;
    *(uint8_t*)0x7fff001fefb3 = t226;
    *(uint8_t*)0x7fff001fefb2 = t227;
    *(uint8_t*)0x7fff001fefb1 = t228;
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

    // 0x14044740a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14185cebb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14185cec9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14185cedb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14185ceed: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14185cf02: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140d5ff65: push rbp
    *(uint8_t*)0x7fff001fee37 = t201;
    *(uint8_t*)0x7fff001fee36 = t202;
    *(uint8_t*)0x7fff001fee35 = t203;
    *(uint8_t*)0x7fff001fee34 = t204;
    *(uint8_t*)0x7fff001fee33 = t205;
    *(uint8_t*)0x7fff001fee32 = t206;
    *(uint8_t*)0x7fff001fee31 = t207;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d5ff78: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t229;
    *(uint8_t*)0x7fff001fedae = t230;
    *(uint8_t*)0x7fff001fedad = t231;
    *(uint8_t*)0x7fff001fedac = t232;
    *(uint8_t*)0x7fff001fedab = t233;
    *(uint8_t*)0x7fff001fedaa = t234;
    *(uint8_t*)0x7fff001feda9 = t235;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x140d5ffa0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xcbc0d8487b64b809;

    // 0x140d5ffa7: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2872;

    // 0x140d5ffba: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xcbc0d8487b64b80a;

    // 0x140d5ffc4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x140d5fff6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xeef64c723ae0522f;

    // 0x140d5fff9: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140d60009: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xeef64c723ae05230;

    // 0x140d6000f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2996;

    // 0x140d6004d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3050;

    // 0x140d600bf: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3069;

    // 0x140d600f2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3154;

    // 0x140d6014e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d60155: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x5c;
    *(uint8_t*)0x7fff001feda6 = 0x7f;
    *(uint8_t*)0x7fff001feda5 = 0xc9;
    *(uint8_t*)0x7fff001feda4 = 0xf4;
    *(uint8_t*)0x7fff001feda3 = 0x14;
    *(uint8_t*)0x7fff001feda2 = 0xb;
    *(uint8_t*)0x7fff001feda1 = 0x21;
    *(uint64_t*)0x7fff001feda0 = v3368;

    // 0x140d60161: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t236;
    *(uint8_t*)0x7fff001fedf6 = t237;
    *(uint8_t*)0x7fff001fedf5 = t238;
    *(uint8_t*)0x7fff001fedf4 = t239;
    *(uint8_t*)0x7fff001fedf3 = t240;
    *(uint8_t*)0x7fff001fedf2 = t241;
    *(uint8_t*)0x7fff001fedf1 = t242;
    *(uint64_t*)0x7fff001fedf0 = v3381;

    // 0x140d6016a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t243;
    *(uint8_t*)0x7fff001fed36 = t244;
    *(uint8_t*)0x7fff001fed35 = t245;
    *(uint8_t*)0x7fff001fed34 = t246;
    *(uint8_t*)0x7fff001fed33 = t247;
    *(uint8_t*)0x7fff001fed32 = t248;
    *(uint8_t*)0x7fff001fed31 = t249;
    *(uint64_t*)0x7fff001fed30 = v3394;

    // 0x140d60176: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t250;
    *(uint8_t*)0x7fff001fed2e = t251;
    *(uint8_t*)0x7fff001fed2d = t252;
    *(uint8_t*)0x7fff001fed2c = t253;
    *(uint8_t*)0x7fff001fed2b = t254;
    *(uint8_t*)0x7fff001fed2a = t255;
    *(uint8_t*)0x7fff001fed29 = t256;
    *(uint64_t*)0x7fff001fed28 = v3407;

    // 0x140d6018d: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3422;

    // 0x140d6019c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t257;
    *(uint8_t*)0x7fff001fed16 = t258;
    *(uint8_t*)0x7fff001fed15 = t259;
    *(uint8_t*)0x7fff001fed14 = t260;
    *(uint8_t*)0x7fff001fed13 = t261;
    *(uint8_t*)0x7fff001fed12 = t262;
    *(uint8_t*)0x7fff001fed11 = t263;
    *(uint64_t*)0x7fff001fed10 = v3435;

    // 0x140d601ab: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t264;
    *(uint8_t*)0x7fff001fee06 = t265;
    *(uint8_t*)0x7fff001fee05 = t266;
    *(uint8_t*)0x7fff001fee04 = t267;
    *(uint8_t*)0x7fff001fee03 = t268;
    *(uint8_t*)0x7fff001fee02 = t269;
    *(uint8_t*)0x7fff001fee01 = t270;
    *(uint64_t*)0x7fff001fee00 = v3448;

    // 0x140d601b7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t271;
    *(uint8_t*)0x7fff001fed26 = t272;
    *(uint8_t*)0x7fff001fed25 = t273;
    *(uint8_t*)0x7fff001fed24 = t274;
    *(uint8_t*)0x7fff001fed23 = t275;
    *(uint8_t*)0x7fff001fed22 = t276;
    *(uint8_t*)0x7fff001fed21 = t277;
    *(uint64_t*)0x7fff001fed20 = v3461;

    // 0x140d601c6: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t278;
    *(uint8_t*)0x7fff001fed0e = t279;
    *(uint8_t*)0x7fff001fed0d = t280;
    *(uint8_t*)0x7fff001fed0c = t281;
    *(uint8_t*)0x7fff001fed0b = t282;
    *(uint8_t*)0x7fff001fed0a = t283;
    *(uint8_t*)0x7fff001fed09 = t284;
    *(uint64_t*)0x7fff001fed08 = v3474;

    // 0x140d601d5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x6a;
    *(uint8_t*)0x7fff001fedb6 = 0xd4;
    *(uint8_t*)0x7fff001fedb5 = 0x20;
    *(uint8_t*)0x7fff001fedb4 = 0xef;
    *(uint8_t*)0x7fff001fedb3 = 0xe9;
    *(uint8_t*)0x7fff001fedb2 = 0x8f;
    *(uint8_t*)0x7fff001fedb1 = 0xfc;
    *(uint64_t*)0x7fff001fedb0 = v3487;

    // 0x140d601ef: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3504;

    // 0x140d60211: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3521;

    // 0x140d60240: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t285;
    *(uint8_t*)0x7fff001fed1e = t286;
    *(uint8_t*)0x7fff001fed1d = t287;
    *(uint8_t*)0x7fff001fed1c = t288;
    *(uint8_t*)0x7fff001fed1b = t289;
    *(uint8_t*)0x7fff001fed1a = t290;
    *(uint8_t*)0x7fff001fed19 = t291;
    *(uint64_t*)0x7fff001fed18 = v3594;

    // 0x140d60251: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4255338bd9a0bbfd;

    // 0x140d60254: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140d60264: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x4255338bd9a0bbfe;

    // 0x140d60271: mov qword ptr [rcx + r13], r14
    *(uint8_t*)0x7fff001fed9f = t292;
    *(uint8_t*)0x7fff001fed9e = t293;
    *(uint8_t*)0x7fff001fed9d = t294;
    *(uint8_t*)0x7fff001fed9c = t295;
    *(uint8_t*)0x7fff001fed9b = t296;
    *(uint8_t*)0x7fff001fed9a = t297;
    *(uint8_t*)0x7fff001fed99 = t298;
    *(uint64_t*)0x7fff001fed98 = v3601;

    // 0x140d602b9: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3726;

    // 0x140d602e1: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xe4;
    *(uint8_t*)0x7fff001fedee = 0x5;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xdc;
    *(uint8_t*)0x7fff001fedeb = 0x48;
    *(uint8_t*)0x7fff001fedea = 0x83;
    *(uint8_t*)0x7fff001fede9 = 0x54;
    *(uint64_t*)0x7fff001fede8 = v2902;

    // 0x140d6031f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x1;
    *(uint8_t*)0x7fff001fed59 = 0x60;
    *(uint64_t*)0x7fff001fed58 = v3846;

    // 0x140d603a0: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x140d60412: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4131;

    // 0x140d6045e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xed211592e4a5d1fb;

    // 0x140d6048c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4279;

    // 0x140d60537: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t299;
    *(uint8_t*)0x7fff001fed46 = t300;
    *(uint8_t*)0x7fff001fed45 = t301;
    *(uint8_t*)0x7fff001fed44 = t302;
    *(uint8_t*)0x7fff001fed43 = t303;
    *(uint8_t*)0x7fff001fed42 = t304;
    *(uint8_t*)0x7fff001fed41 = t305;
    *(uint64_t*)0x7fff001fed40 = v4482;

    // 0x140d6055e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4538;

    // 0x140d60612: and edx, edi
    *(bytes<0>*)<sym> = t306;

    // 0x140d60614: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t307;
    *(uint8_t*)0x7fff001fedd6 = t308;
    *(uint8_t*)0x7fff001fedd5 = t309;
    *(uint8_t*)0x7fff001fedd4 = t310;
    *(uint8_t*)0x7fff001fedd3 = t311;
    *(uint8_t*)0x7fff001fedd2 = t312;
    *(uint8_t*)0x7fff001fedd1 = t313;
    *(uint64_t*)0x7fff001fedd0 = v4755;

    // 0x140d60671: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xafd71ce75dde7532;

    // 0x140d6069f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4922;

    // 0x140d606b0: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xa8;
    *(uint8_t*)0x7fff001fed3e = 0x6f;
    *(uint8_t*)0x7fff001fed3d = 0x3;
    *(uint8_t*)0x7fff001fed3c = 0x2f;
    *(uint8_t*)0x7fff001fed3b = 0x3e;
    *(uint8_t*)0x7fff001fed3a = 0xf9;
    *(uint8_t*)0x7fff001fed39 = 0xef;
    *(uint64_t*)0x7fff001fed38 = v4951;

    // 0x140d60743: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x18;
    *(uint8_t*)0x7fff001fed86 = 0x40;
    *(uint8_t*)0x7fff001fed85 = 0x4b;
    *(uint8_t*)0x7fff001fed84 = 0x94;
    *(uint8_t*)0x7fff001fed83 = 0x9e;
    *(uint8_t*)0x7fff001fed82 = 0x65;
    *(uint8_t*)0x7fff001fed81 = 0x9e;
    *(uint64_t*)0x7fff001fed80 = v5122;

    // 0x140d60786: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xd6;
    *(uint8_t*)0x7fff001fed7e = 0xd8;
    *(uint8_t*)0x7fff001fed7d = 0xf3;
    *(uint8_t*)0x7fff001fed7c = 0xa5;
    *(uint8_t*)0x7fff001fed7b = 0xce;
    *(uint8_t*)0x7fff001fed7a = 0x98;
    *(uint8_t*)0x7fff001fed79 = 0xc4;
    *(uint64_t*)0x7fff001fed78 = v5202;

    // 0x140d60796: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5224;

    // 0x140d607f4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xe7;
    *(uint8_t*)0x7fff001fed8e = 0xc3;
    *(uint8_t*)0x7fff001fed8d = 0x99;
    *(uint8_t*)0x7fff001fed8c = 0xb8;
    *(uint8_t*)0x7fff001fed8b = 0xb2;
    *(uint8_t*)0x7fff001fed8a = 0xd5;
    *(uint8_t*)0x7fff001fed89 = 0xe1;
    *(uint64_t*)0x7fff001fed88 = v5341;

    // 0x140d60838: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x3b;
    *(uint8_t*)0x7fff001fed56 = 0x60;
    *(uint8_t*)0x7fff001fed55 = 0x73;
    *(uint8_t*)0x7fff001fed54 = 0x98;
    *(uint8_t*)0x7fff001fed53 = 0x49;
    *(uint8_t*)0x7fff001fed52 = 0x1a;
    *(uint8_t*)0x7fff001fed51 = 0x33;
    *(uint64_t*)0x7fff001fed50 = v5425;

    // 0x140d60886: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x6b;
    *(uint8_t*)0x7fff001fedfe = 0x4d;
    *(uint8_t*)0x7fff001fedfd = 0x2a;
    *(uint8_t*)0x7fff001fedfc = 0x90;
    *(uint8_t*)0x7fff001fedfb = 0x18;
    *(uint8_t*)0x7fff001fedfa = 0x2d;
    *(uint8_t*)0x7fff001fedf9 = 0xde;
    *(uint64_t*)0x7fff001fedf8 = v5522;

    // 0x140d608c6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5610;

    // 0x140d608f5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5582;

    // 0x140d608fc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t314;
    *(uint8_t*)0x7fff001fee1e = t315;
    *(uint8_t*)0x7fff001fee1d = t316;
    *(uint8_t*)0x7fff001fee1c = t317;
    *(uint8_t*)0x7fff001fee1b = t318;
    *(uint8_t*)0x7fff001fee1a = t319;
    *(uint8_t*)0x7fff001fee19 = t320;
    *(uint64_t*)0x7fff001fee18 = v5688;

    // 0x140d6094e: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5412;

    // 0x140d60973: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xe4;
    *(uint8_t*)0x7fff001fedf6 = 0x62;
    *(uint8_t*)0x7fff001fedf5 = 0xd7;
    *(uint8_t*)0x7fff001fedf4 = 0xd4;
    *(uint8_t*)0x7fff001fedf3 = 0x88;
    *(uint8_t*)0x7fff001fedf2 = 0xe6;
    *(uint8_t*)0x7fff001fedf1 = 0xb1;
    *(uint64_t*)0x7fff001fedf0 = v5815;

    // 0x140d609e4: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5954;

    // 0x140d60a06: mov qword ptr [rdi + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5990;

    // 0x140d60a46: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d60a4f: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d60a92: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d60aa2: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d60ab3: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d60ac1: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d60b9f: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t321;
    *(uint8_t*)0x7fff001fee46 = t322;
    *(uint8_t*)0x7fff001fee45 = t323;
    *(uint8_t*)0x7fff001fee44 = t324;
    *(uint8_t*)0x7fff001fee43 = t325;
    *(uint8_t*)0x7fff001fee42 = t326;
    *(uint8_t*)0x7fff001fee41 = t327;
    *(uint64_t*)0x7fff001fee40 = v6544;

    // 0x140d60ba2: mov qword ptr [r14 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
    *(uint64_t*)0x7fff001fee48 = v5906;

    // 0x140d60ba6: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
    *(uint64_t*)0x7fff001fee70 = v6485;

    // 0x140d60c27: add r9d, edx
    *(bytes<0>*)<sym> = t342;

    // 0x140d60c2c: cmp rsi, rdi
    *(bytes<0>*)<sym> = t343;

    // 0x140d60c32: mov qword ptr [r14 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t344;
    *(uint8_t*)0x7fff001fee96 = t345;
    *(uint8_t*)0x7fff001fee95 = t346;
    *(uint8_t*)0x7fff001fee94 = t347;
    *(uint8_t*)0x7fff001fee93 = t348;
    *(uint8_t*)0x7fff001fee92 = t349;
    *(uint8_t*)0x7fff001fee91 = t350;
    *(uint64_t*)0x7fff001fee90 = v6670;

    // 0x140d60c36: cmp r8, rdi
    *(bytes<0>*)<sym> = t351;

    // 0x140d60c39: adc edx, r9d
    *(bytes<0>*)<sym> = t352;

    // 0x140d60c63: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t353;
    *(uint8_t*)0x7fff001fef2e = t354;
    *(uint8_t*)0x7fff001fef2d = t355;
    *(uint8_t*)0x7fff001fef2c = t356;
    *(uint8_t*)0x7fff001fef2b = t357;
    *(uint8_t*)0x7fff001fef2a = t358;
    *(uint8_t*)0x7fff001fef29 = t359;
    *(uint64_t*)0x7fff001fef28 = v6842;

    // 0x140d60cb7: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6959;

    // 0x140d60cc4: cmp qword ptr [rbp - 0xf0], 0
    *(bytes<0>*)<sym> = v4482;

    // 0x140d60cd3: and edx, ecx
    *(bytes<0>*)<sym> = t360;

    // 0x140d60cdf: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t361;
    *(uint8_t*)0x7fff001fede6 = t362;
    *(uint8_t*)0x7fff001fede5 = t363;
    *(uint8_t*)0x7fff001fede4 = t364;
    *(uint8_t*)0x7fff001fede3 = t365;
    *(uint8_t*)0x7fff001fede2 = t366;
    *(uint8_t*)0x7fff001fede1 = t367;
    *(uint64_t*)0x7fff001fede0 = v7020;

    // 0x140d60d90: mov qword ptr [r10 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
    *(uint64_t*)0x7fff001fef98 = v7211;

    // 0x140d60db8: mov qword ptr [r10 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
    *(uint64_t*)0x7fff001fefb0 = v7274;

    // 0x140d60e56: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t382;
    *(uint8_t*)0x7fff001fefde = t383;
    *(uint8_t*)0x7fff001fefdd = t384;
    *(uint8_t*)0x7fff001fefdc = t385;
    *(uint8_t*)0x7fff001fefdb = t386;
    *(uint8_t*)0x7fff001fefda = t387;
    *(uint8_t*)0x7fff001fefd9 = t388;
    *(uint64_t*)0x7fff001fefd8 = v7444;

    // 0x140d60eb7: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7549;

    // 0x1403fedc1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = 0x1403fedc6;

    // 0x1403fedce: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xed;
    *(uint64_t*)0x7fff001feff8 = 0x1403fedd2;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t389;
    *(uint8_t*)0x7fff001feff6 = t390;
    *(uint8_t*)0x7fff001feff5 = t391;
    *(uint8_t*)0x7fff001feff4 = t392;
    *(uint8_t*)0x7fff001feff3 = t393;
    *(uint8_t*)0x7fff001feff2 = t394;
    *(uint8_t*)0x7fff001feff1 = t395;
    *(uint64_t*)0x7fff001feff0 = v7708;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t396;
    *(uint8_t*)0x7fff001fefee = t397;
    *(uint8_t*)0x7fff001fefed = t398;
    *(uint8_t*)0x7fff001fefec = t399;
    *(uint8_t*)0x7fff001fefeb = t400;
    *(uint8_t*)0x7fff001fefea = t401;
    *(uint8_t*)0x7fff001fefe9 = t402;
    *(uint64_t*)0x7fff001fefe8 = v7716;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t403;
    *(uint8_t*)0x7fff001fefe6 = t404;
    *(uint8_t*)0x7fff001fefe5 = t405;
    *(uint8_t*)0x7fff001fefe4 = t406;
    *(uint8_t*)0x7fff001fefe3 = t407;
    *(uint8_t*)0x7fff001fefe2 = t408;
    *(uint8_t*)0x7fff001fefe1 = t409;
    *(uint64_t*)0x7fff001fefe0 = v7748;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t410;
    *(uint8_t*)0x7fff001fefde = t411;
    *(uint8_t*)0x7fff001fefdd = t412;
    *(uint8_t*)0x7fff001fefdc = t413;
    *(uint8_t*)0x7fff001fefdb = t414;
    *(uint8_t*)0x7fff001fefda = t415;
    *(uint8_t*)0x7fff001fefd9 = t416;
    *(uint64_t*)0x7fff001fefd8 = v7746;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x9f = t417;
    *(uint8_t*)0x9e = t418;
    *(uint8_t*)0x9d = t419;
    *(uint8_t*)0x9c = t420;
    *(uint8_t*)0x9b = t421;
    *(uint8_t*)0x9a = t422;
    *(uint8_t*)0x99 = t423;
    *(uint64_t*)0x98 = v7702;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xf69f0ebd335a9188: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t424;
    *(uint8_t*)0xf69f0ebd335a9188 = t424;

    // 0xf69f0ebd335a918a: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t425;
    *(uint8_t*)0xf69f0ebd335a9188 = t425;

    // 0xf69f0ebd335a918c: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t426;
    *(uint8_t*)0xf69f0ebd335a9188 = t426;

    // 0xf69f0ebd335a918e: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t427;
    *(uint8_t*)0xf69f0ebd335a9188 = t427;

    // 0xf69f0ebd335a9190: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t428;
    *(uint8_t*)0xf69f0ebd335a9188 = t428;

    // 0xf69f0ebd335a9192: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t429;
    *(uint8_t*)0xf69f0ebd335a9188 = t429;

    // 0xf69f0ebd335a9194: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t430;
    *(uint8_t*)0xf69f0ebd335a9188 = t430;

    // 0xf69f0ebd335a9196: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t431;
    *(uint8_t*)0xf69f0ebd335a9188 = t431;

    // 0xf69f0ebd335a9198: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t432;
    *(uint8_t*)0xf69f0ebd335a9188 = t432;

    // 0xf69f0ebd335a919a: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t433;
    *(uint8_t*)0xf69f0ebd335a9188 = t433;

    // 0xf69f0ebd335a919c: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t434;
    *(uint8_t*)0xf69f0ebd335a9188 = t434;

    // 0xf69f0ebd335a919e: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t435;
    *(uint8_t*)0xf69f0ebd335a9188 = t435;

    // 0xf69f0ebd335a91a0: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t436;
    *(uint8_t*)0xf69f0ebd335a9188 = t436;

    // 0xf69f0ebd335a91a2: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t437;
    *(uint8_t*)0xf69f0ebd335a9188 = t437;

    // 0xf69f0ebd335a91a4: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t438;
    *(uint8_t*)0xf69f0ebd335a9188 = t438;

    // 0xf69f0ebd335a91a6: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t439;
    *(uint8_t*)0xf69f0ebd335a9188 = t439;

    // 0xf69f0ebd335a91a8: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t440;
    *(uint8_t*)0xf69f0ebd335a9188 = t440;

    // 0xf69f0ebd335a91aa: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t441;
    *(uint8_t*)0xf69f0ebd335a9188 = t441;

    // 0xf69f0ebd335a91ac: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t442;
    *(uint8_t*)0xf69f0ebd335a9188 = t442;

    // 0xf69f0ebd335a91ae: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t443;
    *(uint8_t*)0xf69f0ebd335a9188 = t443;

    // 0xf69f0ebd335a91b0: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t444;
    *(uint8_t*)0xf69f0ebd335a9188 = t444;

    // 0xf69f0ebd335a91b2: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t445;
    *(uint8_t*)0xf69f0ebd335a9188 = t445;

    // 0xf69f0ebd335a91b4: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t446;
    *(uint8_t*)0xf69f0ebd335a9188 = t446;

    // 0xf69f0ebd335a91b6: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t447;
    *(uint8_t*)0xf69f0ebd335a9188 = t447;

    // 0xf69f0ebd335a91b8: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t448;
    *(uint8_t*)0xf69f0ebd335a9188 = t448;

    // 0xf69f0ebd335a91ba: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t449;
    *(uint8_t*)0xf69f0ebd335a9188 = t449;

    // 0xf69f0ebd335a91bc: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t450;
    *(uint8_t*)0xf69f0ebd335a9188 = t450;

    // 0xf69f0ebd335a91be: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t451;
    *(uint8_t*)0xf69f0ebd335a9188 = t451;

    // 0xf69f0ebd335a91c0: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t452;
    *(uint8_t*)0xf69f0ebd335a9188 = t452;

    // 0xf69f0ebd335a91c2: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t453;
    *(uint8_t*)0xf69f0ebd335a9188 = t453;

    // 0xf69f0ebd335a91c4: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t454;
    *(uint8_t*)0xf69f0ebd335a9188 = t454;

    // 0xf69f0ebd335a91c6: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t455;
    *(uint8_t*)0xf69f0ebd335a9188 = t455;

    // 0xf69f0ebd335a91c8: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t456;
    *(uint8_t*)0xf69f0ebd335a9188 = t456;

    // 0xf69f0ebd335a91ca: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t457;
    *(uint8_t*)0xf69f0ebd335a9188 = t457;

    // 0xf69f0ebd335a91cc: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t458;
    *(uint8_t*)0xf69f0ebd335a9188 = t458;

    // 0xf69f0ebd335a91ce: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t459;
    *(uint8_t*)0xf69f0ebd335a9188 = t459;

    // 0xf69f0ebd335a91d0: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t460;
    *(uint8_t*)0xf69f0ebd335a9188 = t460;

    // 0xf69f0ebd335a91d2: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t461;
    *(uint8_t*)0xf69f0ebd335a9188 = t461;

    // 0xf69f0ebd335a91d4: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t462;
    *(uint8_t*)0xf69f0ebd335a9188 = t462;

    // 0xf69f0ebd335a91d6: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t463;
    *(uint8_t*)0xf69f0ebd335a9188 = t463;

    // 0xf69f0ebd335a91d8: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t464;
    *(uint8_t*)0xf69f0ebd335a9188 = t464;

    // 0xf69f0ebd335a91da: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t465;
    *(uint8_t*)0xf69f0ebd335a9188 = t465;

    // 0xf69f0ebd335a91dc: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t466;
    *(uint8_t*)0xf69f0ebd335a9188 = t466;
```
