# Devirtualized pseudocode — chain driver_14045b41d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045b41d` |
| seed | `0x50a5ece4f7201089` |
| insns_emulated | `4000` |
| expected_insns | `1556` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25864` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1503 |
| raw mem_writes | 6156 |
| stmts after lifting | 3049 |
| constant-only writes before fold | 1762 |
| constant-only writes after fold  | 1762 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 1040 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25866
```

## CSE common sub-expressions

```
    t1 = (v3045 - v2883)
    t2 = (v3516 + v3509)
    t3 = (v3532 + v3524)
    t4 = zext<?>(v3632)
    t5 = zext<?>(v3635)
    t6 = (v3605 * v3636)
    t7 = (v3658 + v3654)
    t8 = (v3666 - v3542)
    t9 = (v3682 + v3674)
   t10 = (v3707 + v2782)
   t11 = (v3745 + 0xffffffffffffff40)
   t12 = -(v3707)
   t13 = (v4045 - v2967)
   t14 = (v4876 >> 0x24)
   t15 = (v4865 + 0x4)
   t16 = (v4885 & v4893)
   t17 = zext<?>(v4910)
   t18 = (v4911 << 0x24)
   t19 = (v4919 | v4895)
   t20 = (v4935 - v4926)
   t21 = (v5205 - v5197)
   t22 = (v5207 - v5154)
   t23 = (v5231 + v5223)
   t24 = (v6404 ^ v6400)
   t25 = (v6406 * v6400)
   t26 = (v6417 >> 0x3c)
   t27 = (v6426 >> 0x20)
   t28 = (v6428 >> (zext<64>(extract<7:0>(v6419)) & 0x3f))
   t29 = (v6435 ^ v6413)
   t30 = (v6451 ^ v6449)
   t31 = (v6453 * v6449)
   t32 = (v6464 >> 0x3c)
   t33 = (v6473 >> 0x20)
   t34 = (v6475 >> (zext<64>(extract<7:0>(v6466)) & 0x3f))
   t35 = (v6442 * v6400)
   t36 = (v6482 ^ v6460)
   t37 = (v6493 * v6449)
   t38 = (v6489 ^ v6500)
   t39 = (v6513 ^ v6511)
   t40 = (v6515 * v6511)
   t41 = (v6526 >> 0x3c)
   t42 = (v6535 >> 0x20)
   t43 = (v6537 >> (zext<64>(extract<7:0>(v6528)) & 0x3f))
   t44 = (v6551 ^ v6504)
   t45 = (v6544 ^ v6522)
   t46 = (v6560 * v6511)
   t47 = (v6567 ^ v6500)
   t48 = (v6578 ^ v6571)
   t49 = (v6580 | v6553)
   t50 = (v6596 ^ v6594)
   t51 = (v6598 * v6594)
   t52 = (v6609 >> 0x3c)
   t53 = (v6618 >> 0x20)
   t54 = (v6620 >> (zext<64>(extract<7:0>(v6611)) & 0x3f))
   t55 = (v6627 ^ v6605)
   t56 = (v6634 * v6594)
   t57 = (v6641 ^ v6500)
   t58 = (v6652 ^ v6645)
   t59 = concat(extract<63:8>(v6687), 0x0)
   t60 = (v6654 | v6587)
   t61 = concat(0x0, ((v6774 == 1) ? 0x1 : 0x0))
   t62 = (v6782 ^ v6780)
   t63 = (v6784 * v6780)
   t64 = (v6795 >> 0x3c)
   t65 = (v6804 >> 0x20)
   t66 = (v6806 >> (zext<64>(extract<7:0>(v6797)) & 0x3f))
   t67 = (v6813 ^ v6791)
   t68 = (v6838 * v6780)
   t69 = (v6845 ^ v6500)
   t70 = (v6867 - v6740)
   t71 = (v6885 + v6877)
   t72 = (v6934 ^ v6930)
   t73 = (v6936 * v6930)
   t74 = (v6947 >> 0x3c)
   t75 = (v6956 >> 0x20)
   t76 = (v6958 >> (zext<64>(extract<7:0>(v6949)) & 0x3f))
   t77 = (v6965 ^ v6943)
   t78 = (v6981 ^ v6979)
   t79 = (v6983 * v6979)
   t80 = (v6994 >> 0x3c)
   t81 = (v7003 >> 0x20)
   t82 = (v7005 >> (zext<64>(extract<7:0>(v6996)) & 0x3f))
   t83 = (v6972 * v6930)
   t84 = (v7012 ^ v6990)
   t85 = (v7023 * v6979)
   t86 = (v7030 ^ v7019)
   t87 = (v7043 ^ v7041)
   t88 = (v7045 * v7041)
   t89 = (v7056 >> 0x3c)
   t90 = (v7065 >> 0x20)
   t91 = (v7067 >> (zext<64>(extract<7:0>(v7058)) & 0x3f))
   t92 = (v7081 ^ v7034)
   t93 = (v7074 ^ v7052)
   t94 = (v7090 * v7041)
   t95 = (v7097 ^ v7019)
   t96 = (v7108 ^ v7101)
   t97 = (v7110 | v7083)
   t98 = (v7126 ^ v7124)
   t99 = (v7128 * v7124)
  t100 = (v7139 >> 0x3c)
  t101 = (v7148 >> 0x20)
  t102 = (v7150 >> (zext<64>(extract<7:0>(v7141)) & 0x3f))
  t103 = (v7157 ^ v7135)
  t104 = (v7164 * v7124)
  t105 = (v7171 ^ v7019)
  t106 = (v7182 ^ v7175)
  t107 = (v7184 | v7117)
  t108 = concat(0x0, ((v7231 == 1) ? 0x1 : 0x0))
  t109 = (v6932 ^ v7235)
  t110 = (v7237 * v7235)
  t111 = (v7248 >> 0x3c)
  t112 = (v7257 >> 0x20)
  t113 = (v7259 >> (zext<64>(extract<7:0>(v7250)) & 0x3f))
  t114 = (v7266 ^ v7244)
  t115 = (v7291 * v7235)
  t116 = (v7298 ^ v7019)
  t117 = (v7302 - v6740)
  t118 = (v7341 + v7333)
  t119 = (v7449 * v7451)
  t120 = (v7485 * v7483)
  t121 = (v7453 + v7499)
  t122 = (v7511 * v7451)
  t123 = (v7518 - v7499)
  t124 = (v7487 - v7624)
  t125 = (v7586 + v7632)
  t126 = (v7640 + v7617)
  t127 = (v7656 * v7522)
  t128 = (v7658 - v7624)
  t129 = (v7672 + v7632)
  t130 = (v7731 + v7723)
  t131 = (v7835 - v7833)
  t132 = (v7898 - v7833)
  t133 = (v7908 + v7916)
  t134 = (v8145 - v8147)
  t135 = (v8147 + v8183)
  t136 = (v8187 - v8183)
  t137 = (v8149 - v8183)
  t138 = (v8290 & v8321)
  t139 = (v8279 >> 0x24)
  t140 = zext<?>(v8353)
  t141 = zext<?>(v8369)
  t142 = zext<?>(v8393)
  t143 = (v8394 << 0x24)
  t144 = (v8416 - v8409)
  t145 = (v8432 - v8409)
  t146 = (v8455 + v8447)
  t147 = zext<?>(v8518)
  t148 = (v8523 - v8519)
  t149 = (v8533 + v8519)
  t150 = -(v8537)
  t151 = -(v8559)
  t152 = zext<?>(v8650)
  t153 = zext<?>(v8653)
  t154 = zext<?>(v8662)
  t155 = zext<?>(v8673)
  t156 = (v8671 - v8811)
  t157 = (v8811 + v8823)
  t158 = zext<?>(v9386)
  t159 = zext<?>(v9389)
  t160 = zext<?>(v9396)
  t161 = zext<?>(v9417)
  t162 = (v9418 - v8838)
  t163 = (v8813 - v8823)
  t164 = (v9990 - v9966)
  t165 = (v9992 - v9986)
  t166 = (v10046 - v10048)
  t167 = (v10048 + v10071)
  t168 = -(v10075)
  t169 = (v10291 * v10293)
  t170 = (v10293 - v10299)
  t171 = (v10295 - v10299)
  t172 = (v10299 + v10311)
  t173 = (v10315 - v10311)
  t174 = (v10301 - v10311)
  t175 = (v10527 + v6849)
  t176 = (v10571 + v10563)
  t177 = (v10945 * v10943)
  t178 = (v10951 >> 0x20)
  t179 = (v10960 >> 0x3c)
  t180 = (v10953 >> (zext<64>(extract<7:0>(v10962)) & 0x3f))
  t181 = (v10969 ^ v10947)
  t182 = (v10978 * v10943)
  t183 = (v10985 ^ v10939)
  t184 = (v10941 << 0x30)
  t185 = (v10996 | v10835)
  t186 = (v11010 * v10989)
  t187 = -(v11012)
  t188 = (v11028 * v10989)
  t189 = (v11034 ^ v10939)
  t190 = (v11036 ^ v11030)
  t191 = (v11050 * v10989)
  t192 = (v11056 - v11052)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v2805)
  t278 = extract<55:48>(v2805)
  t279 = extract<47:40>(v2805)
  t280 = extract<39:32>(v2805)
  t281 = extract<31:24>(v2805)
  t282 = extract<23:16>(v2805)
  t283 = extract<15:8>(v2805)
  t284 = extract<63:56>(v2818)
  t285 = extract<55:48>(v2818)
  t286 = extract<47:40>(v2818)
  t287 = extract<39:32>(v2818)
  t288 = extract<31:24>(v2818)
  t289 = extract<23:16>(v2818)
  t290 = extract<15:8>(v2818)
  t291 = extract<63:56>(v2967)
  t292 = extract<55:48>(v2967)
  t293 = extract<47:40>(v2967)
  t294 = extract<39:32>(v2967)
  t295 = extract<31:24>(v2967)
  t296 = extract<23:16>(v2967)
  t297 = extract<15:8>(v2967)
  t298 = extract<63:56>(v2980)
  t299 = extract<55:48>(v2980)
  t300 = extract<47:40>(v2980)
  t301 = extract<39:32>(v2980)
  t302 = extract<31:24>(v2980)
  t303 = extract<23:16>(v2980)
  t304 = extract<15:8>(v2980)
  t305 = extract<63:56>(v3006)
  t306 = extract<55:48>(v3006)
  t307 = extract<47:40>(v3006)
  t308 = extract<39:32>(v3006)
  t309 = extract<31:24>(v3006)
  t310 = extract<23:16>(v3006)
  t311 = extract<15:8>(v3006)
  t312 = extract<63:56>(v3032)
  t313 = extract<55:48>(v3032)
  t314 = extract<47:40>(v3032)
  t315 = extract<39:32>(v3032)
  t316 = extract<31:24>(v3032)
  t317 = extract<23:16>(v3032)
  t318 = extract<15:8>(v3032)
  t319 = extract<63:56>(v3047)
  t320 = extract<55:48>(v3047)
  t321 = extract<47:40>(v3047)
  t322 = extract<39:32>(v3047)
  t323 = extract<31:24>(v3047)
  t324 = extract<23:16>(v3047)
  t325 = extract<15:8>(v3047)
  t326 = extract<63:56>(v3060)
  t327 = extract<55:48>(v3060)
  t328 = extract<47:40>(v3060)
  t329 = extract<39:32>(v3060)
  t330 = extract<31:24>(v3060)
  t331 = extract<23:16>(v3060)
  t332 = extract<15:8>(v3060)
  t333 = extract<63:56>(v3073)
  t334 = extract<55:48>(v3073)
  t335 = extract<47:40>(v3073)
  t336 = extract<39:32>(v3073)
  t337 = extract<31:24>(v3073)
  t338 = extract<23:16>(v3073)
  t339 = extract<15:8>(v3073)
  t340 = extract<63:56>(v3086)
  t341 = extract<55:48>(v3086)
  t342 = extract<47:40>(v3086)
  t343 = extract<39:32>(v3086)
  t344 = extract<31:24>(v3086)
  t345 = extract<23:16>(v3086)
  t346 = extract<15:8>(v3086)
  t347 = extract<31:0>(v2980)
  t348 = (v3632 >> 0x1f)
  t349 = extract<63:56>(v3636)
  t350 = extract<55:48>(v3636)
  t351 = extract<47:40>(v3636)
  t352 = extract<39:32>(v3636)
  t353 = extract<31:24>(v3635)
  t354 = extract<23:16>(v3635)
  t355 = extract<15:8>(v3635)
  t356 = (v4895 - 0x4)
  t357 = (extract<31:0>(v4878) + zext<?>(v4904))
  t358 = extract<63:56>(v6849)
  t359 = extract<55:48>(v6849)
  t360 = extract<47:40>(v6849)
  t361 = extract<39:32>(v6849)
  t362 = extract<31:24>(v6849)
  t363 = extract<23:16>(v6849)
  t364 = extract<15:8>(v6849)
  t365 = extract<63:56>(v7801)
  t366 = extract<55:48>(v7801)
  t367 = extract<47:40>(v7801)
  t368 = extract<39:32>(v7801)
  t369 = extract<31:24>(v7801)
  t370 = extract<23:16>(v7801)
  t371 = extract<15:8>(v7801)
  t372 = extract<63:56>(v7966)
  t373 = extract<55:48>(v7966)
  t374 = extract<47:40>(v7966)
  t375 = extract<39:32>(v7966)
  t376 = extract<31:24>(v7966)
  t377 = extract<23:16>(v7966)
  t378 = extract<15:8>(v7966)
  t379 = extract<63:56>(v8256)
  t380 = extract<55:48>(v8256)
  t381 = extract<47:40>(v8256)
  t382 = extract<39:32>(v8256)
  t383 = extract<31:24>(v8256)
  t384 = extract<23:16>(v8256)
  t385 = extract<15:8>(v8256)
  t386 = extract<63:56>(v8300)
  t387 = extract<55:48>(v8300)
  t388 = extract<47:40>(v8300)
  t389 = extract<39:32>(v8300)
  t390 = extract<31:24>(v8300)
  t391 = extract<23:16>(v8300)
  t392 = extract<15:8>(v8300)
  t393 = extract<31:0>(v8337)
  t394 = (extract<31:0>(v8337) + zext<?>(v8363))
  t395 = (v8369 - (v8353 + zext<?>(v8387)))
  t396 = extract<63:56>(v8499)
  t397 = extract<55:48>(v8499)
  t398 = extract<47:40>(v8499)
  t399 = extract<39:32>(v8499)
  t400 = extract<31:24>(v8499)
  t401 = extract<23:16>(v8499)
  t402 = extract<15:8>(v8499)
  t403 = (extract<31:0>(v3073) * 0x370c9617)
  t404 = extract<31:0>((v8648 + v8641))
  t405 = (0x2687f15c + extract<31:0>(v8648))
  t406 = (v8653 + 0xb4ec154c)
  t407 = (extract<31:0>(v8648) - v8662)
  t408 = extract<63:56>(v8674)
  t409 = extract<55:48>(v8674)
  t410 = extract<47:40>(v8674)
  t411 = extract<39:32>(v8674)
  t412 = extract<31:24>(v8673)
  t413 = extract<23:16>(v8673)
  t414 = extract<15:8>(v8673)
  t415 = extract<63:56>(v8823)
  t416 = extract<55:48>(v8823)
  t417 = extract<47:40>(v8823)
  t418 = extract<39:32>(v8823)
  t419 = extract<31:24>(v8823)
  t420 = extract<23:16>(v8823)
  t421 = extract<15:8>(v8823)
  t422 = extract<31:0>((0xffffffffb4ec154c + (v9151 + v8651)))
  t423 = extract<31:0>((0xffffffffb4ec155c + (v9151 + v8651)))
  t424 = (v9386 - v9389)
  t425 = (v9386 + 0x10)
  t426 = extract<63:56>(v9763)
  t427 = extract<55:48>(v9763)
  t428 = extract<47:40>(v9763)
  t429 = extract<39:32>(v9763)
  t430 = extract<31:24>(v9763)
  t431 = extract<23:16>(v9763)
  t432 = extract<15:8>(v9763)
  t433 = extract<63:56>(v9776)
  t434 = extract<55:48>(v9776)
  t435 = extract<47:40>(v9776)
  t436 = extract<39:32>(v9776)
  t437 = extract<31:24>(v9776)
  t438 = extract<23:16>(v9776)
  t439 = extract<15:8>(v9776)
  t440 = extract<63:56>(v9802)
  t441 = extract<55:48>(v9802)
  t442 = extract<47:40>(v9802)
  t443 = extract<39:32>(v9802)
  t444 = extract<31:24>(v9802)
  t445 = extract<23:16>(v9802)
  t446 = extract<15:8>(v9802)
  t447 = extract<63:56>(v9815)
  t448 = extract<55:48>(v9815)
  t449 = extract<47:40>(v9815)
  t450 = extract<39:32>(v9815)
  t451 = extract<31:24>(v9815)
  t452 = extract<23:16>(v9815)
  t453 = extract<15:8>(v9815)
  t454 = extract<63:56>(v9828)
  t455 = extract<55:48>(v9828)
  t456 = extract<47:40>(v9828)
  t457 = extract<39:32>(v9828)
  t458 = extract<31:24>(v9828)
  t459 = extract<23:16>(v9828)
  t460 = extract<15:8>(v9828)
  t461 = extract<63:56>(v8631)
  t462 = extract<55:48>(v8631)
  t463 = extract<47:40>(v8631)
  t464 = extract<39:32>(v8631)
  t465 = extract<31:24>(v8631)
  t466 = extract<23:16>(v8631)
  t467 = extract<15:8>(v8631)
  t468 = extract<63:56>(v9506)
  t469 = extract<55:48>(v9506)
  t470 = extract<47:40>(v9506)
  t471 = extract<39:32>(v9506)
  t472 = extract<31:24>(v9506)
  t473 = extract<23:16>(v9506)
  t474 = extract<15:8>(v9506)
  t475 = extract<63:56>(v10013)
  t476 = extract<55:48>(v10013)
  t477 = extract<47:40>(v10013)
  t478 = extract<39:32>(v10013)
  t479 = extract<31:24>(v10013)
  t480 = extract<23:16>(v10013)
  t481 = extract<15:8>(v10013)
  t482 = extract<63:56>(v10050)
  t483 = extract<55:48>(v10050)
  t484 = extract<47:40>(v10050)
  t485 = extract<39:32>(v10050)
  t486 = extract<31:24>(v10050)
  t487 = extract<23:16>(v10050)
  t488 = extract<15:8>(v10050)
  t489 = extract<63:56>(v10270)
  t490 = extract<55:48>(v10270)
  t491 = extract<47:40>(v10270)
  t492 = extract<39:32>(v10270)
  t493 = extract<31:24>(v10270)
  t494 = extract<23:16>(v10270)
  t495 = extract<15:8>(v10270)
  t496 = extract<63:56>(v10375)
  t497 = extract<55:48>(v10375)
  t498 = extract<47:40>(v10375)
  t499 = extract<39:32>(v10375)
  t500 = extract<31:24>(v10375)
  t501 = extract<23:16>(v10375)
  t502 = extract<15:8>(v10375)
  t503 = extract<63:56>(v10817)
  t504 = extract<55:48>(v10817)
  t505 = extract<47:40>(v10817)
  t506 = extract<39:32>(v10817)
  t507 = extract<31:24>(v10817)
  t508 = extract<23:16>(v10817)
  t509 = extract<15:8>(v10817)
  t510 = extract<63:56>(v10825)
  t511 = extract<55:48>(v10825)
  t512 = extract<47:40>(v10825)
  t513 = extract<39:32>(v10825)
  t514 = extract<31:24>(v10825)
  t515 = extract<23:16>(v10825)
  t516 = extract<15:8>(v10825)
  t517 = extract<63:56>(v10857)
  t518 = extract<55:48>(v10857)
  t519 = extract<47:40>(v10857)
  t520 = extract<39:32>(v10857)
  t521 = extract<31:24>(v10857)
  t522 = extract<23:16>(v10857)
  t523 = extract<15:8>(v10857)
  t524 = extract<63:56>(v10855)
  t525 = extract<55:48>(v10855)
  t526 = extract<47:40>(v10855)
  t527 = extract<39:32>(v10855)
  t528 = extract<31:24>(v10855)
  t529 = extract<23:16>(v10855)
  t530 = extract<15:8>(v10855)
  t531 = (v4873 + extract<7:0>(v11003))
  t532 = ((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t533 = (((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t534 = ((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t535 = (((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t536 = ((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t537 = (((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t538 = ((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t539 = (((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t540 = ((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t541 = (((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t542 = ((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t543 = (((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t544 = ((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t545 = (((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t546 = ((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t547 = (((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t548 = ((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t549 = (((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t550 = ((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t551 = (((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t552 = ((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t553 = (((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t554 = ((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t555 = (((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t556 = ((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t557 = (((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t558 = ((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t559 = (((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t560 = ((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t561 = (((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t562 = ((((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t563 = (((((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t564 = ((((((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t565 = (((((((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t566 = ((((((((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t567 = (((((((((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t568 = ((((((((((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t569 = (((((((((((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t570 = ((((((((((((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
  t571 = (((((((((((((((((((((((((((((((((((((((((v4873 + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003)) + extract<7:0>(v11003))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414ddda2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c7c613: mov rbp, rsp
    rbp = v2770;

    // 0x141c7c61d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c7c628: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c7c631: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141c7c63d: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141c7c645: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141c7c67e: mov rdi, rsi
    rdi = v2875;

    // 0x141c7c688: mov r10, rax
    r10 = v2879;

    // 0x141c7c68b: mov r11, rax
    r11 = v2879;

    // 0x141c7c691: mov rax, r10
    rax = v2885;

    // 0x141c7c6a4: imul rsi, rdi
    rsi = v2905;

    // 0x141c7c6a8: mov rbx, rdi
    rbx = v2877;

    // 0x141c7c6d7: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x141c7c6e0: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x141c7c6ef: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141c7c6fe: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141c7c70d: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141c7c719: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141c7c728: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141c7c730: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141c7c73f: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141c7c74b: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141c7c757: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141c7c781: mov rsi, r10
    rsi = v2885;

    // 0x141c7c794: imul rdi, rbx
    rdi = v3133;

    // 0x141c7c7a8: mov rcx, qword ptr [rsi + rcx]
    rcx = v2946;

    // 0x141c7c7c0: mov rsi, r10
    rsi = v2885;

    // 0x141c7c7d3: imul rdi, rbx
    rdi = v3197;

    // 0x141c7c7e7: mov rcx, qword ptr [rsi + rcx]
    rcx = v2946;

    // 0x141c7c7ff: mov rsi, r10
    rsi = v2885;

    // 0x141c7c812: imul rdi, rbx
    rdi = v3261;

    // 0x141c7c826: mov rcx, qword ptr [rsi + rcx]
    rcx = v2946;

    // 0x141c7c83e: mov rsi, r10
    rsi = v2885;

    // 0x141c7c851: imul rdi, rbx
    rdi = v3325;

    // 0x141c7c865: mov rcx, qword ptr [rsi + rcx]
    rcx = v2946;

    // 0x141c7c87d: mov rsi, r10
    rsi = v2885;

    // 0x141c7c890: imul rdi, rbx
    rdi = v3389;

    // 0x141c7c8a4: mov rcx, qword ptr [rsi + rcx]
    rcx = v2946;

    // 0x141c7c8b9: mov rsi, r10
    rsi = v2885;

    // 0x141c7c8cc: imul rdi, rbx
    rdi = v3453;

    // 0x141c7c8e4: mov rcx, qword ptr [rsi + rcx]
    rcx = v2946;

    // 0x141c7c8fc: sub rax, r11
    rax = t1;

    // 0x141c7c8ff: add rax, rcx
    rax = t2;

    // 0x141c7c90c: add rcx, rax
    rcx = t3;

    // 0x141c7c90f: imul rcx, rbx
    rcx = v3534;

    // 0x141c7c95c: mov esi, r9d
    rsi = t4;

    // 0x141c7c95f: shr esi, 0x1f
    rsi = t5;

    // 0x141c7c966: imul rdi, rsi
    rdi = t6;

    // 0x141c7c96d: add rax, rdi
    rax = t7;

    // 0x141c7c970: sub rax, rcx
    rax = t8;

    // 0x141c7c97d: add rsi, rax
    rsi = t9;

    // 0x141c7c988: add rsi, rcx
    rsi = v3542;

    // 0x141c7c9a1: lea rax, [rsi + rbp]
    rax = t10;

    // 0x141c7c9a5: add rax, -0xc0
    rax = t11;

    // 0x141c7c9ab: neg rsi
    rsi = t12;

    // 0x141c7c9c9: mov rdi, r8
    rdi = v3780;

    // 0x141c7c9cc: xor rdi, r9
    rdi = v3782;

    // 0x141c7c9d3: mov rcx, rdi
    rcx = v3793;

    // 0x141c7c9da: mov rax, rdi
    rax = v3793;

    // 0x141c7c9f1: mov rbx, r8
    rbx = v3780;

    // 0x141c7c9f4: xor rbx, r11
    rbx = v3829;

    // 0x141c7c9fb: mov rcx, rbx
    rcx = v3840;

    // 0x141c7ca02: mov rdi, rbx
    rdi = v3840;

    // 0x141c7ca24: mov r11, r8
    r11 = v3780;

    // 0x141c7ca27: xor r11, r9
    r11 = v3891;

    // 0x141c7ca2e: mov rcx, r11
    rcx = v3902;

    // 0x141c7ca35: mov rbx, r11
    rbx = v3902;

    // 0x141c7ca63: or rax, rcx
    rax = v3933;

    // 0x141c7ca66: mov rsi, rax
    rsi = v3967;

    // 0x141c7ca7a: mov r9, r8
    r9 = v3780;

    // 0x141c7ca7d: xor r9, rax
    r9 = v3987;

    // 0x141c7ca84: mov rcx, r9
    rcx = v3998;

    // 0x141c7ca8b: mov rbx, r9
    rbx = v3998;

    // 0x141c7caa6: sub rcx, r13
    rcx = t13;

    // 0x141c7caff: or rax, rsi
    rax = v3974;

    // 0x141c7cb06: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3767;

    // 0x141c7cb1d: mov rbx, rdx
    rbx = v4186;

    // 0x141c7cb20: xor rbx, rdi
    rbx = v4193;

    // 0x141c7cb27: mov rcx, rbx
    rcx = v4204;

    // 0x141c7cb35: mov r12, rbx
    r12 = v4204;

    // 0x141c7cb49: mov rax, rdx
    rax = v4186;

    // 0x141c7cb4c: xor rax, rsi
    rax = v4244;

    // 0x141c7cb53: mov rcx, rax
    rcx = v4255;

    // 0x141c7cb5a: mov r15, rax
    r15 = v4255;

    // 0x141c7cb61: shr r15, cl
    r15 = v4270;

    // 0x141c7cb8f: mov rdi, rdx
    rdi = v4186;

    // 0x141c7cb92: xor rdi, rsi
    rdi = v4325;

    // 0x141c7cb99: mov rcx, rdi
    rcx = v4336;

    // 0x141c7cba0: mov rbx, rdi
    rbx = v4336;

    // 0x141c7cbd5: xor rdx, rsi
    rdx = v4406;

    // 0x141c7cbdc: mov rcx, rdx
    rcx = v4415;

    // 0x141c7cbe3: mov rdi, rdx
    rdi = v4415;

    // 0x141c7cc20: mov rdx, r8
    rdx = v3780;

    // 0x141c7cc23: xor rdx, rax
    rdx = v4504;

    // 0x141c7cc2a: mov rcx, rdx
    rcx = v4515;

    // 0x141c7cc31: mov r12, rdx
    r12 = v4515;

    // 0x141c7cc50: mov rdx, r8
    rdx = v3780;

    // 0x141c7cc53: xor rdx, rax
    rdx = v4559;

    // 0x141c7cc5a: mov rcx, rdx
    rcx = v4570;

    // 0x141c7cc61: mov rsi, rdx
    rsi = v4570;

    // 0x141c7cc8c: mov rsi, r8
    rsi = v3780;

    // 0x141c7cc8f: xor rsi, rax
    rsi = v4626;

    // 0x141c7cc96: mov rcx, rsi
    rcx = v4637;

    // 0x141c7cc9d: mov rdi, rsi
    rdi = v4637;

    // 0x141c7ccd0: xor r8, rdx
    r8 = v4709;

    // 0x141c7ccd7: mov rcx, r8
    rcx = v4718;

    // 0x141c7ccde: mov rsi, r8
    rsi = v4718;

    // 0x141c7cd06: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2833;

    // 0x141c7cd34: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2967;

    // 0x141c7cd38: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4077;

    // 0x141c7cd3f: mov rax, rcx
    rax = v4865;

    // 0x141c7cd42: shr rax, 0x24
    rax = t14;

    // 0x141c7cd46: add rcx, 4
    rcx = t15;

    // 0x141c7cd54: and rcx, rdx
    rcx = t16;

    // 0x141c7cd5b: adc eax, 0
    rax = t17;

    // 0x141c7cd5e: shl rax, 0x24
    rax = t18;

    // 0x141c7cd62: or rax, rcx
    rax = t19;

    // 0x141c7cd6c: mov rcx, r12
    rcx = v4933;

    // 0x141c7cd6f: sub rcx, rax
    rcx = t20;

    // 0x141c7cda2: mov r11, rsi
    r11 = v4791;

    // 0x141c7cda5: mov r8, qword ptr [rbp - 0x108]
    r8 = v2993;

    // 0x141c7cdac: mov rax, r8
    rax = v4993;

    // 0x141c7cdaf: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2831;

    // 0x141c7cdc9: mov r14, qword ptr [rbp - 0x38]
    r14 = v2917;

    // 0x141c7cdcd: imul rsi, r14
    rsi = v5025;

    // 0x141c7cdea: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3563;

    // 0x141c7cdf2: add rcx, rdx
    rcx = v5073;

    // 0x141c7ce37: imul rcx, r14
    rcx = v5146;

    // 0x141c7ce62: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3073;

    // 0x141c7ce66: sub rdx, rax
    rdx = t21;

    // 0x141c7ce69: sub rdx, rcx
    rdx = t22;

    // 0x141c7ce6c: sub rdx, rsi
    rdx = v5215;

    // 0x141c7ce79: add rdi, rdx
    rdi = t23;

    // 0x141c7ce7f: add rax, rsi
    rax = v5241;

    // 0x141c7ce82: mov r9, qword ptr [rbp - 0x20]
    r9 = v3732;

    // 0x141c7ce8a: add rax, rdi
    rax = v5249;

    // 0x141c7ceaf: mov r15, qword ptr [rbp - 0x88]
    r15 = v3613;

    // 0x141c7cec6: imul rcx, r14
    rcx = v5307;

    // 0x141c7ceea: mov rax, r12
    rax = v4933;

    // 0x141c7cf0b: add rax, rdx
    rax = v5356;

    // 0x141c7cf15: sub r15, rdx
    r15 = v5392;

    // 0x141c7cf49: add rax, rdx
    rax = v5471;

    // 0x141c7cf4c: mov rcx, rdi
    rcx = v5273;

    // 0x141c7cf6c: mov r10, rcx
    r10 = v5509;

    // 0x141c7cf73: mov r12, r9
    r12 = v5257;

    // 0x141c7cf80: mov r8, qword ptr [rbp - 0x50]
    r8 = v3419;

    // 0x141c7cf84: mov rdi, r8
    rdi = v5527;

    // 0x141c7cf8e: mov rcx, rdi
    rcx = v5538;

    // 0x141c7cf95: mov rdx, rdi
    rdx = v5538;

    // 0x141c7cf9f: add r10, rsi
    r10 = v5517;

    // 0x141c7cfba: mov rsi, r8
    rsi = v5527;

    // 0x141c7cfbd: mov r9, r8
    r9 = v5527;

    // 0x141c7cfc7: mov rcx, rsi
    rcx = v5610;

    // 0x141c7cfce: mov rdi, rsi
    rdi = v5610;

    // 0x141c7d000: mov rcx, r8
    rcx = v5676;

    // 0x141c7d007: mov rax, r8
    rax = v5676;

    // 0x141c7d025: mov r8, r9
    r8 = v5601;

    // 0x141c7d02f: mov rcx, r8
    rcx = v5734;

    // 0x141c7d036: mov r10, r8
    r10 = v5734;

    // 0x141c7d06e: mov rax, r15
    rax = v5423;

    // 0x141c7d091: mov r8, r9
    r8 = v5601;

    // 0x141c7d09b: mov rcx, r8
    rcx = v5853;

    // 0x141c7d0a2: mov r10, r8
    r10 = v5853;

    // 0x141c7d0db: mov r10, qword ptr [rbp - 0x48]
    r10 = v3019;

    // 0x141c7d0df: mov rsi, r10
    rsi = v5932;

    // 0x141c7d0e2: xor rsi, rax
    rsi = v5930;

    // 0x141c7d0e9: mov rcx, rsi
    rcx = v5943;

    // 0x141c7d0f0: mov rdx, rsi
    rdx = v5943;

    // 0x141c7d107: mov r8, r10
    r8 = v5932;

    // 0x141c7d10a: mov r13, r10
    r13 = v5932;

    // 0x141c7d10d: xor r8, rdi
    r8 = v5979;

    // 0x141c7d114: mov rcx, r8
    rcx = v5992;

    // 0x141c7d11b: mov rsi, r8
    rsi = v5992;

    // 0x141c7d13d: mov rdi, r10
    rdi = v5932;

    // 0x141c7d140: xor rdi, rax
    rdi = v6043;

    // 0x141c7d147: mov rcx, rdi
    rcx = v6054;

    // 0x141c7d14e: mov r8, rdi
    r8 = v6054;

    // 0x141c7d155: shr r8, cl
    r8 = v6069;

    // 0x141c7d17f: mov r10, r11
    r10 = v4991;

    // 0x141c7d182: mov r11, r14
    r11 = v5033;

    // 0x141c7d196: sub r14, r15
    r14 = v6143;

    // 0x141c7d1a0: imul r14, rsi
    r14 = v6153;

    // 0x141c7d1b4: mov rdi, r13
    rdi = v5983;

    // 0x141c7d1b7: xor rdi, rsi
    rdi = v6174;

    // 0x141c7d1be: mov rcx, rdi
    rcx = v6185;

    // 0x141c7d1c5: mov r8, rdi
    r8 = v6185;

    // 0x141c7d1ee: mov r12, rcx
    r12 = v6256;

    // 0x141c7d1fb: mov rsi, r13
    rsi = v5983;

    // 0x141c7d1fe: xor rsi, rax
    rsi = v6260;

    // 0x141c7d205: mov rcx, rsi
    rcx = v6271;

    // 0x141c7d20c: mov rdi, rsi
    rdi = v6271;

    // 0x141c7d232: mov rax, qword ptr [rbp - 0x118]
    rax = v2792;

    // 0x141c7d239: add rax, r15
    rax = v6349;

    // 0x141c7d243: add r15, r14
    r15 = v6161;

    // 0x141c7d246: mov rax, rdi
    rax = v6331;

    // 0x141c7d259: mov r9, rcx
    r9 = v6390;

    // 0x141c7d266: mov r11, qword ptr [rbp - 0x90]
    r11 = v2980;

    // 0x141c7d26d: mov rdx, r11
    rdx = v6402;

    // 0x141c7d270: xor rdx, rsi
    rdx = t24;

    // 0x141c7d273: imul rdx, rsi
    rdx = t25;

    // 0x141c7d277: mov rcx, rdx
    rcx = v6413;

    // 0x141c7d27a: shr rcx, 0x3c
    rcx = t26;

    // 0x141c7d27e: mov rax, rdx
    rax = v6413;

    // 0x141c7d281: shr rax, 0x20
    rax = t27;

    // 0x141c7d285: shr rax, cl
    rax = t28;

    // 0x141c7d288: xor rax, rdx
    rax = t29;

    // 0x141c7d295: mov r8, r11
    r8 = v6402;

    // 0x141c7d298: xor r8, rdi
    r8 = t30;

    // 0x141c7d29b: imul r8, rdi
    r8 = t31;

    // 0x141c7d29f: mov rcx, r8
    rcx = v6460;

    // 0x141c7d2a2: shr rcx, 0x3c
    rcx = t32;

    // 0x141c7d2a6: mov rdx, r8
    rdx = v6460;

    // 0x141c7d2a9: shr rdx, 0x20
    rdx = t33;

    // 0x141c7d2ad: shr rdx, cl
    rdx = t34;

    // 0x141c7d2b0: imul rax, rsi
    rax = t35;

    // 0x141c7d2b4: xor rdx, r8
    rdx = t36;

    // 0x141c7d2b7: imul rdx, rdi
    rdx = t37;

    // 0x141c7d2bb: xor rax, rdx
    rax = t38;

    // 0x141c7d2c8: mov rdi, r11
    rdi = v6402;

    // 0x141c7d2cb: xor rdi, rsi
    rdi = t39;

    // 0x141c7d2ce: imul rdi, rsi
    rdi = t40;

    // 0x141c7d2d2: mov rcx, rdi
    rcx = v6522;

    // 0x141c7d2d5: shr rcx, 0x3c
    rcx = t41;

    // 0x141c7d2d9: mov r8, rdi
    r8 = v6522;

    // 0x141c7d2dc: shr r8, 0x20
    r8 = t42;

    // 0x141c7d2e0: shr r8, cl
    r8 = t43;

    // 0x141c7d2ed: xor rcx, rax
    rcx = t44;

    // 0x141c7d2f0: xor r8, rdi
    r8 = t45;

    // 0x141c7d2f3: imul r8, rsi
    r8 = t46;

    // 0x141c7d2f7: xor r8, rdx
    r8 = t47;

    // 0x141c7d304: xor rax, r8
    rax = t48;

    // 0x141c7d307: or rax, rcx
    rax = t49;

    // 0x141c7d314: mov rdi, r11
    rdi = v6402;

    // 0x141c7d317: xor rdi, rsi
    rdi = t50;

    // 0x141c7d31a: imul rdi, rsi
    rdi = t51;

    // 0x141c7d31e: mov rcx, rdi
    rcx = v6605;

    // 0x141c7d321: shr rcx, 0x3c
    rcx = t52;

    // 0x141c7d325: mov r8, rdi
    r8 = v6605;

    // 0x141c7d328: shr r8, 0x20
    r8 = t53;

    // 0x141c7d32c: shr r8, cl
    r8 = t54;

    // 0x141c7d32f: xor r8, rdi
    r8 = t55;

    // 0x141c7d332: imul r8, rsi
    r8 = t56;

    // 0x141c7d336: xor r8, rdx
    r8 = t57;

    // 0x141c7d343: xor rcx, r8
    rcx = t58;

    // 0x141c7d34e: mov r8, rbx
    r8 = v5081;

    // 0x141c7d351: mov r12, r10
    r12 = v6121;

    // 0x141c7d357: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3636;

    // 0x141c7d35b: and sil, r8b
    rsi = t59;

    // 0x141c7d370: or rsi, rdi
    rsi = v6709;

    // 0x141c7d37a: add r15, r9
    r15 = v6370;

    // 0x141c7d390: or rcx, rax
    rcx = t60;

    // 0x141c7d393: sete sil
    rsi = t61;

    // 0x141c7d397: mov rbx, rsi
    rbx = v6776;

    // 0x141c7d3a4: mov rdi, r11
    rdi = v6402;

    // 0x141c7d3a7: xor rdi, rax
    rdi = t62;

    // 0x141c7d3aa: imul rdi, rax
    rdi = t63;

    // 0x141c7d3ae: mov rcx, rdi
    rcx = v6791;

    // 0x141c7d3b1: shr rcx, 0x3c
    rcx = t64;

    // 0x141c7d3b5: mov rsi, rdi
    rsi = v6791;

    // 0x141c7d3b8: shr rsi, 0x20
    rsi = t65;

    // 0x141c7d3bc: shr rsi, cl
    rsi = t66;

    // 0x141c7d3c9: xor rsi, rdi
    rsi = t67;

    // 0x141c7d3cc: imul rsi, rax
    rsi = t68;

    // 0x141c7d3d0: xor rsi, rdx
    rsi = t69;

    // 0x141c7d3da: mov rax, rsi
    rax = v6849;

    // 0x141c7d3dd: sub rax, r15
    rax = t70;

    // 0x141c7d3e0: sub rax, r10
    rax = v6869;

    // 0x141c7d3ed: add r9, rax
    r9 = t71;

    // 0x141c7d3fc: add rax, r15
    rax = v6740;

    // 0x141c7d416: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2967;

    // 0x141c7d41a: mov r11, rsi
    r11 = v6932;

    // 0x141c7d41d: xor r11, rdi
    r11 = t72;

    // 0x141c7d420: imul r11, rdi
    r11 = t73;

    // 0x141c7d424: mov rcx, r11
    rcx = v6943;

    // 0x141c7d427: shr rcx, 0x3c
    rcx = t74;

    // 0x141c7d42b: mov rdx, r11
    rdx = v6943;

    // 0x141c7d42e: shr rdx, 0x20
    rdx = t75;

    // 0x141c7d432: shr rdx, cl
    rdx = t76;

    // 0x141c7d435: xor rdx, r11
    rdx = t77;

    // 0x141c7d442: mov rax, rsi
    rax = v6932;

    // 0x141c7d445: xor rax, rbx
    rax = t78;

    // 0x141c7d448: imul rax, rbx
    rax = t79;

    // 0x141c7d44c: mov rcx, rax
    rcx = v6990;

    // 0x141c7d44f: shr rcx, 0x3c
    rcx = t80;

    // 0x141c7d453: mov r11, rax
    r11 = v6990;

    // 0x141c7d456: shr r11, 0x20
    r11 = t81;

    // 0x141c7d45a: shr r11, cl
    r11 = t82;

    // 0x141c7d45d: imul rdx, rdi
    rdx = t83;

    // 0x141c7d461: xor r11, rax
    r11 = t84;

    // 0x141c7d464: imul r11, rbx
    r11 = t85;

    // 0x141c7d468: xor r11, rdx
    r11 = t86;

    // 0x141c7d475: mov rdi, rsi
    rdi = v6932;

    // 0x141c7d478: xor rdi, rax
    rdi = t87;

    // 0x141c7d47b: imul rdi, rax
    rdi = t88;

    // 0x141c7d47f: mov rcx, rdi
    rcx = v7052;

    // 0x141c7d482: shr rcx, 0x3c
    rcx = t89;

    // 0x141c7d486: mov rbx, rdi
    rbx = v7052;

    // 0x141c7d489: shr rbx, 0x20
    rbx = t90;

    // 0x141c7d48d: shr rbx, cl
    rbx = t91;

    // 0x141c7d49a: xor rcx, r11
    rcx = t92;

    // 0x141c7d49d: xor rbx, rdi
    rbx = t93;

    // 0x141c7d4a0: imul rbx, rax
    rbx = t94;

    // 0x141c7d4a4: xor rbx, rdx
    rbx = t95;

    // 0x141c7d4b1: xor r11, rbx
    r11 = t96;

    // 0x141c7d4b4: or r11, rcx
    r11 = t97;

    // 0x141c7d4c1: mov rdi, rsi
    rdi = v6932;

    // 0x141c7d4c4: xor rdi, rax
    rdi = t98;

    // 0x141c7d4c7: imul rdi, rax
    rdi = t99;

    // 0x141c7d4cb: mov rcx, rdi
    rcx = v7135;

    // 0x141c7d4ce: shr rcx, 0x3c
    rcx = t100;

    // 0x141c7d4d2: mov rbx, rdi
    rbx = v7135;

    // 0x141c7d4d5: shr rbx, 0x20
    rbx = t101;

    // 0x141c7d4d9: shr rbx, cl
    rbx = t102;

    // 0x141c7d4dc: xor rbx, rdi
    rbx = t103;

    // 0x141c7d4df: imul rbx, rax
    rbx = t104;

    // 0x141c7d4e3: xor rbx, rdx
    rbx = t105;

    // 0x141c7d4f0: xor rax, rbx
    rax = t106;

    // 0x141c7d4f3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3732;

    // 0x141c7d50a: or rax, r11
    rax = t107;

    // 0x141c7d50d: sete r8b
    r8 = t108;

    // 0x141c7d51b: xor rsi, rax
    rsi = t109;

    // 0x141c7d51e: imul rsi, rax
    rsi = t110;

    // 0x141c7d522: mov rcx, rsi
    rcx = v7244;

    // 0x141c7d525: shr rcx, 0x3c
    rcx = t111;

    // 0x141c7d529: mov r11, rsi
    r11 = v7244;

    // 0x141c7d52c: shr r11, 0x20
    r11 = t112;

    // 0x141c7d530: shr r11, cl
    r11 = t113;

    // 0x141c7d53a: xor r11, rsi
    r11 = t114;

    // 0x141c7d53d: imul r11, rax
    r11 = t115;

    // 0x141c7d541: xor r11, rdx
    r11 = t116;

    // 0x141c7d544: sub r11, r15
    r11 = t117;

    // 0x141c7d547: sub r11, r10
    r11 = v7309;

    // 0x141c7d54a: sub r11, r9
    r11 = v7317;

    // 0x141c7d54d: sub r11, r13
    r11 = v7325;

    // 0x141c7d55a: add rax, r11
    rax = t118;

    // 0x141c7d564: add r14, qword ptr [rbp - 0x70]
    r14 = v7351;

    // 0x141c7d568: add r14, qword ptr [rbp - 0x18]
    r14 = v7359;

    // 0x141c7d56c: add r14, r13
    r14 = v7367;

    // 0x141c7d580: add r14, rax
    r14 = v7389;

    // 0x141c7d591: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5273;

    // 0x141c7d59b: add rcx, rcx
    rcx = v7420;

    // 0x141c7d5a8: lea rax, [r14 + rbx]
    rax = v7435;

    // 0x141c7d5ac: mov r11, rax
    r11 = v7437;

    // 0x141c7d5af: sub rax, rcx
    rax = v7437;

    // 0x141c7d5bc: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2805;

    // 0x141c7d5c0: imul rdx, rsi
    rdx = t119;

    // 0x141c7d5cd: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5097;

    // 0x141c7d5e1: mov r8, rsi
    r8 = v7451;

    // 0x141c7d5e4: imul r8, r9
    r8 = t120;

    // 0x141c7d5e8: add r10, r8
    r10 = v7487;

    // 0x141c7d5eb: imul r10, qword ptr [rbp - 8]
    r10 = v7491;

    // 0x141c7d5f0: add rdx, r10
    rdx = t121;

    // 0x141c7d5f6: imul r9, rsi
    r9 = t122;

    // 0x141c7d5fa: mov rcx, rsi
    rcx = v7451;

    // 0x141c7d5fd: sub r9, r10
    r9 = t123;

    // 0x141c7d600: mov r13, r9
    r13 = v7524;

    // 0x141c7d615: mov r15, r14
    r15 = v7418;

    // 0x141c7d642: add r10, r13
    r10 = v7499;

    // 0x141c7d645: sub r8, r10
    r8 = t124;

    // 0x141c7d648: add rax, r8
    rax = t125;

    // 0x141c7d64b: add rax, r14
    rax = t126;

    // 0x141c7d658: imul r11, rcx
    r11 = t127;

    // 0x141c7d65c: sub r11, r10
    r11 = t128;

    // 0x141c7d66c: add rsi, r8
    rsi = t129;

    // 0x141c7d66f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6722;

    // 0x141c7d67a: add r13, rax
    r13 = v7689;

    // 0x141c7d67d: sub r11, rax
    r11 = v7662;

    // 0x141c7d680: sub rsi, rax
    rsi = v7679;

    // 0x141c7d683: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v6820;

    // 0x141c7d68e: sub rsi, r11
    rsi = v7709;

    // 0x141c7d69b: add rax, rsi
    rax = t130;

    // 0x141c7d69e: add rdx, r13
    rdx = v7503;

    // 0x141c7d6a1: sub r9, r13
    r9 = v7524;

    // 0x141c7d6a4: add rdx, r11
    rdx = v7741;

    // 0x141c7d6a7: sub r9, r11
    r9 = v7749;

    // 0x141c7d6aa: mov r10, qword ptr [rbp - 0x40]
    r10 = v7202;

    // 0x141c7d6b2: add rdx, rax
    rdx = v7757;

    // 0x141c7d6b5: sub r9, rax
    r9 = v7765;

    // 0x141c7d6b8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7273;

    // 0x141c7d6c0: add r9, rdx
    r9 = v7779;

    // 0x141c7d6cd: mov r13, r12
    r13 = v6678;

    // 0x141c7d6d5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3073;

    // 0x141c7d6d9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2818;

    // 0x141c7d6e0: sub rsi, rdx
    rsi = t131;

    // 0x141c7d6ed: mov r9, rdi
    r9 = v7687;

    // 0x141c7d6f0: or r9, rax
    r9 = v7847;

    // 0x141c7d6f3: mov r11, rbx
    r11 = v7717;

    // 0x141c7d6f6: or r9, rbx
    r9 = v7717;

    // 0x141c7d6f9: mov r15, qword ptr [rbp - 0x38]
    r15 = v6302;

    // 0x141c7d6fd: or r9, r15
    r9 = v7883;

    // 0x141c7d700: mov rax, r9
    rax = v7885;

    // 0x141c7d707: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5366;

    // 0x141c7d70b: sub rbx, rdx
    rbx = t132;

    // 0x141c7d70e: sub rbx, rax
    rbx = v7900;

    // 0x141c7d71b: add rbx, r14
    rbx = t133;

    // 0x141c7d71e: sub rsi, rax
    rsi = v7837;

    // 0x141c7d721: add rax, rdx
    rax = v7833;

    // 0x141c7d728: add rax, rbx
    rax = v7934;

    // 0x141c7d72b: sub rsi, rbx
    rsi = v7926;

    // 0x141c7d732: add rsi, rax
    rsi = v7946;

    // 0x141c7d73c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2954;

    // 0x141c7d743: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3419;

    // 0x141c7d74a: mov rbx, rdi
    rbx = v7687;

    // 0x141c7d74d: mov r14, rdi
    r14 = v7687;

    // 0x141c7d750: mov rdi, qword ptr [rbp - 8]
    rdi = v6125;

    // 0x141c7d754: or rbx, rdi
    rbx = v8001;

    // 0x141c7d757: mov rax, rcx
    rax = v7795;

    // 0x141c7d75a: or rax, r10
    rax = v7773;

    // 0x141c7d761: mov r10, rax
    r10 = v8012;

    // 0x141c7d764: or r10, r11
    r10 = v7874;

    // 0x141c7d767: or rbx, r15
    rbx = v8003;

    // 0x141c7d76e: mov rax, r10
    rax = v8032;

    // 0x141c7d771: mov r8, r10
    r8 = v8032;

    // 0x141c7d774: or rax, rbx
    rax = v8039;

    // 0x141c7d777: imul rdx, rax
    rdx = v7989;

    // 0x141c7d785: mov r10, qword ptr [rbp - 0x10]
    r10 = v2967;

    // 0x141c7d789: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5097;

    // 0x141c7d790: sub r10, rbx
    r10 = v8091;

    // 0x141c7d793: imul r10, rax
    r10 = v8095;

    // 0x141c7d7b9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2980;

    // 0x141c7d7c0: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3355;

    // 0x141c7d7c7: sub rcx, rsi
    rcx = t134;

    // 0x141c7d7ca: mov r11, r15
    r11 = v7883;

    // 0x141c7d7cd: mov r12, r15
    r12 = v7883;

    // 0x141c7d7d0: or r11, rdi
    r11 = v8001;

    // 0x141c7d7d7: mov r15, rdi
    r15 = v8001;

    // 0x141c7d7da: mov rax, rcx
    rax = v8149;

    // 0x141c7d7dd: imul rax, r11
    rax = v8181;

    // 0x141c7d7e4: add rsi, rax
    rsi = t135;

    // 0x141c7d7e7: sub rdx, rax
    rdx = t136;

    // 0x141c7d7ea: sub rcx, rax
    rcx = t137;

    // 0x141c7d7f1: add rsi, rdx
    rsi = v8195;

    // 0x141c7d7f4: sub rcx, rdx
    rcx = v8211;

    // 0x141c7d7fb: mov r11, r8
    r11 = v8059;

    // 0x141c7d805: add rcx, rsi
    rcx = v8223;

    // 0x141c7d80c: mov r14, rbx
    r14 = v8093;

    // 0x141c7d80f: mov rax, rbx
    rax = v8093;

    // 0x141c7d812: mov r8, qword ptr [rbp - 0x68]
    r8 = v3060;

    // 0x141c7d816: or rax, r8
    rax = v8279;

    // 0x141c7d819: lea rdx, [rbx + r8]
    rdx = v8279;

    // 0x141c7d81d: mov rsi, rdx
    rsi = v8288;

    // 0x141c7d823: add r10, rbx
    r10 = v8103;

    // 0x141c7d82a: mov rax, rbx
    rax = v8093;

    // 0x141c7d83a: and rsi, rdi
    rsi = t138;

    // 0x141c7d83d: shr r8, 0x24
    r8 = t139;

    // 0x141c7d848: or ebx, r8d
    rbx = t140;

    // 0x141c7d84e: adc r14d, r8d
    r14 = t141;

    // 0x141c7d857: sbb r14d, ebx
    r14 = t142;

    // 0x141c7d85a: shl r14, 0x24
    r14 = t143;

    // 0x141c7d85e: or r14, rdx
    r14 = v8402;

    // 0x141c7d861: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3006;

    // 0x141c7d868: sub rcx, r14
    rcx = t144;

    // 0x141c7d87c: sub rax, r14
    rax = t145;

    // 0x141c7d87f: sub rax, r9
    rax = v8439;

    // 0x141c7d88c: add rdx, rax
    rdx = t146;

    // 0x141c7d88f: lea rax, [r9 + r14]
    rax = v8409;

    // 0x141c7d893: sub rcx, r9
    rcx = v8418;

    // 0x141c7d89b: add rax, rdx
    rax = v8465;

    // 0x141c7d89e: sub rcx, rdx
    rcx = v8467;

    // 0x141c7d8a6: add rcx, rax
    rcx = v8479;

    // 0x141c7d8b0: imul eax, dword ptr [rbp - 0x60], 0x370c9617
    rax = t147;

    // 0x141c7d8b7: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4846;

    // 0x141c7d8be: sub rdx, rax
    rdx = t148;

    // 0x141c7d8c1: imul rdx, r15
    rdx = v8525;

    // 0x141c7d8c5: add rdx, rax
    rdx = t149;

    // 0x141c7d8c8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3019;

    // 0x141c7d8cc: sub rcx, rdx
    rcx = t150;

    // 0x141c7d8d3: add rdx, r12
    rdx = v8537;

    // 0x141c7d8d6: sub rcx, r12
    rcx = v8547;

    // 0x141c7d8d9: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3767;

    // 0x141c7d8e0: mov r8, rdi
    r8 = v8575;

    // 0x141c7d8e3: sub r8, rdx
    r8 = t151;

    // 0x141c7d8ee: sub rcx, r8
    rcx = v8567;

    // 0x141c7d8f1: add r8, rdx
    r8 = v8559;

    // 0x141c7d8f4: mov rax, qword ptr [rbp - 0x30]
    rax = v6696;

    // 0x141c7d8f8: or rax, r11
    rax = v8243;

    // 0x141c7d903: add r8, rcx
    r8 = v8599;

    // 0x141c7d90e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3032;

    // 0x141c7d915: lea r10d, [rcx + rax]
    r10 = t152;

    // 0x141c7d919: add eax, ecx
    rax = t153;

    // 0x141c7d91b: add eax, 0xb4ec154c
    rax = t154;

    // 0x141c7d920: mov r14, rcx
    r14 = v8648;

    // 0x141c7d923: sub ecx, eax
    rcx = t155;

    // 0x141c7d941: mov rsi, r9
    rsi = v8702;

    // 0x141c7d944: xor rsi, rdx
    rsi = v8709;

    // 0x141c7d94b: mov rcx, rsi
    rcx = v8720;

    // 0x141c7d952: mov rax, rsi
    rax = v8720;

    // 0x141c7d969: mov r11, r9
    r11 = v8702;

    // 0x141c7d96c: xor r11, rsi
    r11 = v8756;

    // 0x141c7d973: mov rcx, r11
    rcx = v8767;

    // 0x141c7d97a: mov rbx, r11
    rbx = v8767;

    // 0x141c7d98f: mov r13, qword ptr [rbp - 0x160]
    r13 = v3494;

    // 0x141c7d996: sub r14, r13
    r14 = t156;

    // 0x141c7d999: mov rcx, r14
    rcx = v8813;

    // 0x141c7d99c: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8821;

    // 0x141c7d9a5: add r13, rcx
    r13 = t157;

    // 0x141c7d9ce: mov rbx, r9
    rbx = v8702;

    // 0x141c7d9d1: xor rbx, rsi
    rbx = v8883;

    // 0x141c7d9d8: mov rcx, rbx
    rcx = v8894;

    // 0x141c7d9df: mov r12, rbx
    r12 = v8894;

    // 0x141c7da0d: xor r9, rsi
    r9 = v8953;

    // 0x141c7da14: mov rcx, r9
    rcx = v8962;

    // 0x141c7da1b: mov r12, r9
    r12 = v8962;

    // 0x141c7da25: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5404;

    // 0x141c7da2c: mov r15, qword ptr [rbp - 0x130]
    r15 = v5567;

    // 0x141c7da33: mov r11, qword ptr [rbp - 0x88]
    r11 = v5811;

    // 0x141c7da58: mov r15, rdi
    r15 = v8575;

    // 0x141c7da8f: mov rbx, rdi
    rbx = v9104;

    // 0x141c7da92: xor rbx, rdx
    rbx = v9111;

    // 0x141c7da99: mov rcx, rbx
    rcx = v9122;

    // 0x141c7daa0: mov rax, rbx
    rax = v9122;

    // 0x141c7daaa: imul r9d, dword ptr [rbp - 0xb0]
    r9 = t155;

    // 0x141c7dac3: mov r12, rdi
    r12 = v9104;

    // 0x141c7dac6: xor r12, rbx
    r12 = v9166;

    // 0x141c7dacd: mov rcx, r12
    rcx = v9177;

    // 0x141c7dad4: mov rdx, r12
    rdx = v9177;

    // 0x141c7dadb: shr rdx, cl
    rdx = v9192;

    // 0x141c7daff: mov rsi, rdi
    rsi = v9104;

    // 0x141c7db02: xor rsi, rax
    rsi = v9233;

    // 0x141c7db09: mov rcx, rsi
    rcx = v9244;

    // 0x141c7db10: mov r12, rsi
    r12 = v9244;

    // 0x141c7db3b: xor rdi, rsi
    rdi = v9300;

    // 0x141c7db42: mov rcx, rdi
    rcx = v9309;

    // 0x141c7db49: mov r12, rdi
    r12 = v9309;

    // 0x141c7db53: or rax, rbx
    rax = v9226;

    // 0x141c7db6f: or rcx, rax
    rcx = v9338;

    // 0x141c7db72: lea eax, [r9 + r10 - 0x4b13eab4]
    rax = t158;

    // 0x141c7db7a: lea ecx, [r9 + r10 - 0x4b13eaa4]
    rcx = t159;

    // 0x141c7db85: mov esi, eax
    rsi = t158;

    // 0x141c7db87: sub esi, ecx
    rsi = t160;

    // 0x141c7db8c: add eax, esi
    rax = t158;

    // 0x141c7db8e: add eax, 0x10
    rax = t161;

    // 0x141c7db91: sub rax, r13
    rax = t162;

    // 0x141c7db9c: sub r14, qword ptr [rbp - 0x48]
    r14 = t163;

    // 0x141c7dba0: add r13, rax
    r13 = v8838;

    // 0x141c7dba3: sub r14, rax
    r14 = v9438;

    // 0x141c7dbb0: mov rsi, r15
    rsi = v9038;

    // 0x141c7dbb3: xor rsi, rdx
    rsi = v9462;

    // 0x141c7dbba: mov rcx, rsi
    rcx = v9473;

    // 0x141c7dbc1: mov rax, rsi
    rax = v9473;

    // 0x141c7dbd0: add r14, r13
    r14 = v9446;

    // 0x141c7dbe4: mov rdi, r15
    rdi = v9038;

    // 0x141c7dbe7: xor rdi, rsi
    rdi = v9525;

    // 0x141c7dbee: mov rcx, rdi
    rcx = v9536;

    // 0x141c7dbf5: mov rdx, rdi
    rdx = v9536;

    // 0x141c7dc13: mov rdi, r15
    rdi = v9038;

    // 0x141c7dc16: xor rdi, rsi
    rdi = v9583;

    // 0x141c7dc1d: mov rcx, rdi
    rcx = v9594;

    // 0x141c7dc24: mov r9, rdi
    r9 = v9594;

    // 0x141c7dc64: xor r15, rsi
    r15 = v9675;

    // 0x141c7dc6b: mov rcx, r15
    rcx = v9684;

    // 0x141c7dc72: mov rdi, r15
    rdi = v9684;

    // 0x141c7dc95: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x141c7dc9c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7397;

    // 0x141c7dca4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7801;

    // 0x141c7dcb0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7966;

    // 0x141c7dcbc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8072;

    // 0x141c7dcc8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8300;

    // 0x141c7dcd1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8256;

    // 0x141c7dcdd: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8499;

    // 0x141c7dd06: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4153;

    // 0x141c7dd13: or rax, rsi
    rax = v9880;

    // 0x141c7dd16: mov rcx, rdx
    rcx = v9887;

    // 0x141c7dd43: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3227;

    // 0x141c7dd4d: add rcx, rax
    rcx = v9968;

    // 0x141c7dd50: mov r15, qword ptr [rbp - 8]
    r15 = v6125;

    // 0x141c7dd54: imul rcx, r15
    rcx = v9976;

    // 0x141c7dd58: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3047;

    // 0x141c7dd5f: sub rsi, rdx
    rsi = t164;

    // 0x141c7dd6a: sub rsi, rcx
    rsi = t165;

    // 0x141c7dd7e: mov rax, r15
    rax = v9984;

    // 0x141c7dd81: imul rcx, r15
    rcx = v10032;

    // 0x141c7dd8f: imul rax, rdx
    rax = v10040;

    // 0x141c7dd93: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3060;

    // 0x141c7dd97: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3163;

    // 0x141c7dd9e: sub rsi, rbx
    rsi = t166;

    // 0x141c7dda5: mov r10, qword ptr [rbp - 0x28]
    r10 = v8161;

    // 0x141c7dda9: imul r10, rsi
    r10 = v10050;

    // 0x141c7ddad: add rbx, r10
    rbx = t167;

    // 0x141c7ddb0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5273;

    // 0x141c7ddb7: mov rdi, rdx
    rdi = v10083;

    // 0x141c7ddba: sub rdi, rbx
    rdi = t168;

    // 0x141c7ddbd: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6722;

    // 0x141c7ddc8: mov r9, qword ptr [rbp - 0x190]
    r9 = v3086;

    // 0x141c7ddcf: sub r9, rdx
    r9 = v10101;

    // 0x141c7ddd2: mov r13, qword ptr [rbp - 0x38]
    r13 = v6302;

    // 0x141c7ddd6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7847;

    // 0x141c7ddda: or rsi, r13
    rsi = v10111;

    // 0x141c7dde1: mov r12, qword ptr [rbp - 0x58]
    r12 = v8126;

    // 0x141c7dde5: sub r12, rdx
    r12 = v10126;

    // 0x141c7dde8: mov r14, rdx
    r14 = v10083;

    // 0x141c7ddeb: sub r12, rsi
    r12 = v10128;

    // 0x141c7de03: sub rax, r15
    rax = v10042;

    // 0x141c7de1b: or r8, r13
    r8 = v10111;

    // 0x141c7de1e: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8059;

    // 0x141c7de25: or r8, rdx
    r8 = v10204;

    // 0x141c7de28: mov rax, qword ptr [rbp - 0xb8]
    rax = v10013;

    // 0x141c7de33: add rax, qword ptr [rbp - 0x10]
    rax = v10000;

    // 0x141c7de37: mov r8, qword ptr [rbp - 0x110]
    r8 = v2673;

    // 0x141c7de45: mov rax, qword ptr [rbp - 0x68]
    rax = v10050;

    // 0x141c7de4c: add rbx, rdi
    rbx = v10075;

    // 0x141c7de4f: sub rax, rdi
    rax = v10242;

    // 0x141c7de56: add rax, rbx
    rax = v10250;

    // 0x141c7de60: mov rdx, r8
    rdx = v10227;

    // 0x141c7de6d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3073;

    // 0x141c7de71: imul rax, rdi
    rax = t169;

    // 0x141c7de75: mov r8, qword ptr [rbp - 0x188]
    r8 = v3291;

    // 0x141c7de7c: sub rdi, r8
    rdi = t170;

    // 0x141c7de7f: mov r10, qword ptr [rbp - 0x78]
    r10 = v8039;

    // 0x141c7de83: imul r10, rdi
    r10 = v10301;

    // 0x141c7de87: sub rax, r8
    rax = t171;

    // 0x141c7de8a: add r8, r10
    r8 = t172;

    // 0x141c7de8d: sub rax, r10
    rax = t173;

    // 0x141c7de90: sub rdi, r10
    rdi = t174;

    // 0x141c7de93: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6820;

    // 0x141c7de9e: add r8, rax
    r8 = v10323;

    // 0x141c7dea1: sub rdi, rax
    rdi = v10339;

    // 0x141c7dea4: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8012;

    // 0x141c7deac: add rdi, r8
    rdi = v10353;

    // 0x141c7deba: add rsi, r12
    rsi = v10146;

    // 0x141c7debd: sub r9, rsi
    r9 = v10103;

    // 0x141c7dec0: mov r8, qword ptr [rbp - 0x90]
    r8 = v2980;

    // 0x141c7dec7: sub r8, rax
    r8 = v10412;

    // 0x141c7deca: add rax, r12
    rax = v10146;

    // 0x141c7decd: sub r8, r12
    r8 = v10414;

    // 0x141c7ded0: mov rdi, r9
    rdi = v10404;

    // 0x141c7ded7: sub r8, rdi
    r8 = v10430;

    // 0x141c7dedf: add rax, rdi
    rax = v10440;

    // 0x141c7dee2: sub r9, rdi
    r9 = v10404;

    // 0x141c7dee5: add rax, r8
    rax = v10452;

    // 0x141c7dee8: mov rdi, r9
    rdi = v10464;

    // 0x141c7deeb: sub rdi, r8
    rdi = v10480;

    // 0x141c7def3: add rdi, rax
    rdi = v10472;

    // 0x141c7def6: mov r12, rdx
    r12 = v10289;

    // 0x141c7df11: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2792;

    // 0x141c7df18: sub rdi, r14
    rdi = v10525;

    // 0x141c7df22: add rdi, qword ptr [rbp - 0x148]
    rdi = t175;

    // 0x141c7df29: add r14, rax
    r14 = v10543;

    // 0x141c7df2c: sub rdi, rax
    rdi = v10547;

    // 0x141c7df39: add rax, rdi
    rax = t176;

    // 0x141c7df40: add rax, r14
    rax = v10555;

    // 0x141c7df79: mov r8, qword ptr [rbp - 0x108]
    r8 = v2993;

    // 0x141c7df91: mov rdi, qword ptr [rbp - 8]
    rdi = v10164;

    // 0x141c7df95: sub rdi, r11
    rdi = v10665;

    // 0x141c7dfaf: sub rdi, rax
    rdi = v10667;

    // 0x141c7dfb2: mov r9, rdi
    r9 = v10697;

    // 0x141c7dfc9: add rcx, r15
    rcx = v10721;

    // 0x141c7dfcc: add rcx, r11
    rcx = v10729;

    // 0x141c7dfcf: add rcx, rax
    rcx = v10737;

    // 0x141c7dfd2: add rcx, rdi
    rcx = v10745;

    // 0x141c7dfed: pop rbp
    rbp = v2057;

    // 0x1403ccc1e: mov rsp, r12
    rsp = v10502;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9763;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9776;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9789;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9802;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9815;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9828;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8631;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9506;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10219;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10270;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10375;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10494;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10811;

    // 0x14014ff7b: mov rax, rcx
    rax = v10805;

    // 0x14014ff88: mov r10, rsi
    r10 = v10939;

    // 0x14014ff8b: imul r10, r8
    r10 = t177;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10947;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t178;

    // 0x14014ff96: mov rcx, r10
    rcx = v10947;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t179;

    // 0x14014ff9d: shr rbx, cl
    rbx = t180;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10861;

    // 0x14014ffa3: xor rbx, r10
    rbx = t181;

    // 0x14014ffa6: imul rbx, r8
    rbx = t182;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t183;

    // 0x14014ffad: shl rax, 0x30
    rax = t184;

    // 0x14014ffb1: or rax, r9
    rax = t185;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t186;

    // 0x14014ffc9: neg rcx
    rcx = t187;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t188;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t189;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t190;

    // 0x14014fff8: imul rdx, rbx
    rdx = t191;

    // 0x140150003: sub r9, rdx
    r9 = t192;

    // 0x140150006: mov rdx, rax
    rdx = v11003;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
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
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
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
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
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

    // 0x14045b434: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414dddb3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414dddc4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c7c612: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c7c621: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xf;
    *(uint8_t*)0x7fff001fed1e = 0x33;
    *(uint8_t*)0x7fff001fed1d = 0x26;
    *(uint8_t*)0x7fff001fed1c = 0x28;
    *(uint8_t*)0x7fff001fed1b = 0xfc;
    *(uint8_t*)0x7fff001fed1a = 0xc1;
    *(uint8_t*)0x7fff001fed19 = 0xed;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x141c7c62d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t277;
    *(uint8_t*)0x7fff001fedb6 = t278;
    *(uint8_t*)0x7fff001fedb5 = t279;
    *(uint8_t*)0x7fff001fedb4 = t280;
    *(uint8_t*)0x7fff001fedb3 = t281;
    *(uint8_t*)0x7fff001fedb2 = t282;
    *(uint8_t*)0x7fff001fedb1 = t283;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x141c7c636: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t284;
    *(uint8_t*)0x7fff001fed96 = t285;
    *(uint8_t*)0x7fff001fed95 = t286;
    *(uint8_t*)0x7fff001fed94 = t287;
    *(uint8_t*)0x7fff001fed93 = t288;
    *(uint8_t*)0x7fff001fed92 = t289;
    *(uint8_t*)0x7fff001fed91 = t290;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x141c7c664: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x93a0222465c92dbd;

    // 0x141c7c677: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x93a0222465c92dbe;

    // 0x141c7c6d0: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2954;

    // 0x141c7c6dc: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x141c7c6e8: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t298;
    *(uint8_t*)0x7fff001feda6 = t299;
    *(uint8_t*)0x7fff001feda5 = t300;
    *(uint8_t*)0x7fff001feda4 = t301;
    *(uint8_t*)0x7fff001feda3 = t302;
    *(uint8_t*)0x7fff001feda2 = t303;
    *(uint8_t*)0x7fff001feda1 = t304;
    *(uint64_t*)0x7fff001feda0 = v2980;

    // 0x141c7c6f7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2993;

    // 0x141c7c706: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t305;
    *(uint8_t*)0x7fff001fed8e = t306;
    *(uint8_t*)0x7fff001fed8d = t307;
    *(uint8_t*)0x7fff001fed8c = t308;
    *(uint8_t*)0x7fff001fed8b = t309;
    *(uint8_t*)0x7fff001fed8a = t310;
    *(uint8_t*)0x7fff001fed89 = t311;
    *(uint64_t*)0x7fff001fed88 = v3006;

    // 0x141c7c715: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3019;

    // 0x141c7c721: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t312;
    *(uint8_t*)0x7fff001fed86 = t313;
    *(uint8_t*)0x7fff001fed85 = t314;
    *(uint8_t*)0x7fff001fed84 = t315;
    *(uint8_t*)0x7fff001fed83 = t316;
    *(uint8_t*)0x7fff001fed82 = t317;
    *(uint8_t*)0x7fff001fed81 = t318;
    *(uint64_t*)0x7fff001fed80 = v3032;

    // 0x141c7c738: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t319;
    *(uint8_t*)0x7fff001fed7e = t320;
    *(uint8_t*)0x7fff001fed7d = t321;
    *(uint8_t*)0x7fff001fed7c = t322;
    *(uint8_t*)0x7fff001fed7b = t323;
    *(uint8_t*)0x7fff001fed7a = t324;
    *(uint8_t*)0x7fff001fed79 = t325;
    *(uint64_t*)0x7fff001fed78 = v3047;

    // 0x141c7c747: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t326;
    *(uint8_t*)0x7fff001fedce = t327;
    *(uint8_t*)0x7fff001fedcd = t328;
    *(uint8_t*)0x7fff001fedcc = t329;
    *(uint8_t*)0x7fff001fedcb = t330;
    *(uint8_t*)0x7fff001fedca = t331;
    *(uint8_t*)0x7fff001fedc9 = t332;
    *(uint64_t*)0x7fff001fedc8 = v3060;

    // 0x141c7c753: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t333;
    *(uint8_t*)0x7fff001fedd6 = t334;
    *(uint8_t*)0x7fff001fedd5 = t335;
    *(uint8_t*)0x7fff001fedd4 = t336;
    *(uint8_t*)0x7fff001fedd3 = t337;
    *(uint8_t*)0x7fff001fedd2 = t338;
    *(uint8_t*)0x7fff001fedd1 = t339;
    *(uint64_t*)0x7fff001fedd0 = v3073;

    // 0x141c7c75f: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t340;
    *(uint8_t*)0x7fff001feca6 = t341;
    *(uint8_t*)0x7fff001feca5 = t342;
    *(uint8_t*)0x7fff001feca4 = t343;
    *(uint8_t*)0x7fff001feca3 = t344;
    *(uint8_t*)0x7fff001feca2 = t345;
    *(uint8_t*)0x7fff001feca1 = t346;
    *(uint64_t*)0x7fff001feca0 = v3086;

    // 0x141c7c770: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001fed77 = 0xa9;
    *(uint8_t*)0x7fff001fed76 = 0x19;
    *(uint8_t*)0x7fff001fed75 = 0x75;
    *(uint8_t*)0x7fff001fed74 = 0x56;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xc7;
    *(uint8_t*)0x7fff001fed71 = 0x54;
    *(uint64_t*)0x7fff001fed70 = v2946;

    // 0x141c7c7ac: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xa9;
    *(uint8_t*)0x7fff001fecb6 = 0x19;
    *(uint8_t*)0x7fff001fecb5 = 0x75;
    *(uint8_t*)0x7fff001fecb4 = 0x56;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xc7;
    *(uint8_t*)0x7fff001fecb1 = 0x54;
    *(uint64_t*)0x7fff001fecb0 = v3163;

    // 0x141c7c7eb: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xa9;
    *(uint8_t*)0x7fff001fecbe = 0x19;
    *(uint8_t*)0x7fff001fecbd = 0x75;
    *(uint8_t*)0x7fff001fecbc = 0x56;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xc7;
    *(uint8_t*)0x7fff001fecb9 = 0x54;
    *(uint64_t*)0x7fff001fecb8 = v3227;

    // 0x141c7c82a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xa9;
    *(uint8_t*)0x7fff001fecae = 0x19;
    *(uint8_t*)0x7fff001fecad = 0x75;
    *(uint8_t*)0x7fff001fecac = 0x56;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xc7;
    *(uint8_t*)0x7fff001feca9 = 0x54;
    *(uint64_t*)0x7fff001feca8 = v3291;

    // 0x141c7c869: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xa9;
    *(uint8_t*)0x7fff001fecde = 0x19;
    *(uint8_t*)0x7fff001fecdd = 0x75;
    *(uint8_t*)0x7fff001fecdc = 0x56;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xc7;
    *(uint8_t*)0x7fff001fecd9 = 0x54;
    *(uint64_t*)0x7fff001fecd8 = v3355;

    // 0x141c7c8a8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3419;

    // 0x141c7c8d0: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2917;

    // 0x141c7c8e8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xa9;
    *(uint8_t*)0x7fff001fecd6 = 0x19;
    *(uint8_t*)0x7fff001fecd5 = 0x75;
    *(uint8_t*)0x7fff001fecd4 = 0x56;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xc7;
    *(uint8_t*)0x7fff001fecd1 = 0x54;
    *(uint64_t*)0x7fff001fecd0 = v3494;

    // 0x141c7c920: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf37c9a8e0b353346;

    // 0x141c7c93b: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x141c7c955: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3613;

    // 0x141c7c95c: mov esi, r9d
    *(bytes<0>*)<sym> = t347;

    // 0x141c7c95f: shr esi, 0x1f
    *(bytes<0>*)<sym> = t348;

    // 0x141c7c962: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t349;
    *(uint8_t*)0x7fff001fedf6 = t350;
    *(uint8_t*)0x7fff001fedf5 = t351;
    *(uint8_t*)0x7fff001fedf4 = t352;
    *(uint8_t*)0x7fff001fedf3 = t353;
    *(uint8_t*)0x7fff001fedf2 = t354;
    *(uint8_t*)0x7fff001fedf1 = t355;
    *(uint64_t*)0x7fff001fedf0 = v3636;

    // 0x141c7c984: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3563;

    // 0x141c7c997: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcdf74ee12d400894;

    // 0x141c7c99d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3732;

    // 0x141c7c9b5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3767;

    // 0x141c7ca69: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3967;

    // 0x141c7cab2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4064;

    // 0x141c7caba: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4077;

    // 0x141c7cabe: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xaa;
    *(uint8_t*)0x7fff001fed66 = 0xfb;
    *(uint8_t*)0x7fff001fed65 = 0x84;
    *(uint8_t*)0x7fff001fed64 = 0xf9;
    *(uint8_t*)0x7fff001fed63 = 0xf8;
    *(uint8_t*)0x7fff001fed62 = 0x10;
    *(uint8_t*)0x7fff001fed61 = 0x66;
    *(uint64_t*)0x7fff001fed60 = v2833;

    // 0x141c7caf5: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4153;

    // 0x141c7cb2e: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141c7cb7f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c7cbc5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c7cc06: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c7ccfe: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xadbb4c7416e590e9;

    // 0x141c7cd2d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4846;

    // 0x141c7cd3c: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x64;

    // 0x141c7cd57: cmp rcx, 4
    *(bytes<0>*)<sym> = t356;

    // 0x141c7cd5b: adc eax, 0
    *(bytes<0>*)<sym> = t357;

    // 0x141c7cd85: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint32_t*)0x4 = 0x0;

    // 0x141c7ce03: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5097;

    // 0x141c7ce9b: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5273;

    // 0x141c7cefd: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5366;

    // 0x141c7cf0e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v5404;

    // 0x141c7cfa2: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v5567;

    // 0x141c7d078: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5811;

    // 0x141c7d0c3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x596ecbcd6d8da87c;

    // 0x141c7d188: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6125;

    // 0x141c7d1e8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x309c03cd579be543;

    // 0x141c7d21d: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6302;

    // 0x141c7d22b: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x36;
    *(uint8_t*)0x7fff001fece6 = 0x77;
    *(uint8_t*)0x7fff001fece5 = 0x3b;
    *(uint8_t*)0x7fff001fece4 = 0x23;
    *(uint8_t*)0x7fff001fece3 = 0x7;
    *(uint8_t*)0x7fff001fece2 = 0x26;
    *(uint8_t*)0x7fff001fece1 = 0x22;
    *(uint64_t*)0x7fff001fece0 = v6331;

    // 0x141c7d23c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xf;
    *(uint8_t*)0x7fff001fed36 = 0x33;
    *(uint8_t*)0x7fff001fed35 = 0x26;
    *(uint8_t*)0x7fff001fed34 = 0x28;
    *(uint8_t*)0x7fff001fed33 = 0xfc;
    *(uint8_t*)0x7fff001fed32 = 0xc1;
    *(uint8_t*)0x7fff001fed31 = 0xed;
    *(uint64_t*)0x7fff001fed30 = v6351;

    // 0x141c7d34a: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v6661;

    // 0x141c7d362: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6696;

    // 0x141c7d369: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6709;

    // 0x141c7d373: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6722;

    // 0x141c7d3c2: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6820;

    // 0x141c7d3d3: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t358;
    *(uint8_t*)0x7fff001fecee = t359;
    *(uint8_t*)0x7fff001feced = t360;
    *(uint8_t*)0x7fff001fecec = t361;
    *(uint8_t*)0x7fff001feceb = t362;
    *(uint8_t*)0x7fff001fecea = t363;
    *(uint8_t*)0x7fff001fece9 = t364;
    *(uint64_t*)0x7fff001fece8 = v6849;

    // 0x141c7d3f8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6899;

    // 0x141c7d4ff: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7202;

    // 0x141c7d536: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7273;

    // 0x141c7d583: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x3d;
    *(uint8_t*)0x7fff001fee1e = 0x27;
    *(uint8_t*)0x7fff001fee1d = 0x3a;
    *(uint8_t*)0x7fff001fee1c = 0xc1;
    *(uint8_t*)0x7fff001fee1b = 0xcc;
    *(uint8_t*)0x7fff001fee1a = 0x4b;
    *(uint8_t*)0x7fff001fee19 = 0x1b;
    *(uint64_t*)0x7fff001fee18 = v7397;

    // 0x141c7d627: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c7d631: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c7d6c3: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t365;
    *(uint8_t*)0x7fff001fed16 = t366;
    *(uint8_t*)0x7fff001fed15 = t367;
    *(uint8_t*)0x7fff001fed14 = t368;
    *(uint8_t*)0x7fff001fed13 = t369;
    *(uint8_t*)0x7fff001fed12 = t370;
    *(uint8_t*)0x7fff001fed11 = t371;
    *(uint64_t*)0x7fff001fed10 = v7801;

    // 0x141c7d6e9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7847;

    // 0x141c7d735: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t372;
    *(uint8_t*)0x7fff001fed96 = t373;
    *(uint8_t*)0x7fff001fed95 = t374;
    *(uint8_t*)0x7fff001fed94 = t375;
    *(uint8_t*)0x7fff001fed93 = t376;
    *(uint8_t*)0x7fff001fed92 = t377;
    *(uint8_t*)0x7fff001fed91 = t378;
    *(uint64_t*)0x7fff001fed90 = v7966;

    // 0x141c7d75d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8012;

    // 0x141c7d76a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8039;

    // 0x141c7d77e: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v8072;

    // 0x141c7d7b5: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x16;
    *(uint8_t*)0x7fff001fedde = 0xdc;
    *(uint8_t*)0x7fff001feddd = 0x7d;
    *(uint8_t*)0x7fff001feddc = 0x45;
    *(uint8_t*)0x7fff001feddb = 0x9d;
    *(uint8_t*)0x7fff001fedda = 0xab;
    *(uint8_t*)0x7fff001fedd9 = 0xf8;
    *(uint64_t*)0x7fff001fedd8 = v8126;

    // 0x141c7d7d3: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8161;

    // 0x141c7d7fe: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8059;

    // 0x141c7d808: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t379;
    *(uint8_t*)0x7fff001fede6 = t380;
    *(uint8_t*)0x7fff001fede5 = t381;
    *(uint8_t*)0x7fff001fede4 = t382;
    *(uint8_t*)0x7fff001fede3 = t383;
    *(uint8_t*)0x7fff001fede2 = t384;
    *(uint8_t*)0x7fff001fede1 = t385;
    *(uint64_t*)0x7fff001fede0 = v8256;

    // 0x141c7d826: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t386;
    *(uint8_t*)0x7fff001fee26 = t387;
    *(uint8_t*)0x7fff001fee25 = t388;
    *(uint8_t*)0x7fff001fee24 = t389;
    *(uint8_t*)0x7fff001fee23 = t390;
    *(uint8_t*)0x7fff001fee22 = t391;
    *(uint8_t*)0x7fff001fee21 = t392;
    *(uint64_t*)0x7fff001fee20 = v8300;

    // 0x141c7d848: or ebx, r8d
    *(bytes<0>*)<sym> = t393;

    // 0x141c7d84b: cmp rsi, rax
    *(bytes<0>*)<sym> = v8330;

    // 0x141c7d84e: adc r14d, r8d
    *(bytes<0>*)<sym> = t394;

    // 0x141c7d854: cmp rsi, rdx
    *(bytes<0>*)<sym> = v8330;

    // 0x141c7d857: sbb r14d, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x141c7d8a9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t396;
    *(uint8_t*)0x7fff001fed8e = t397;
    *(uint8_t*)0x7fff001fed8d = t398;
    *(uint8_t*)0x7fff001fed8c = t399;
    *(uint8_t*)0x7fff001fed8b = t400;
    *(uint8_t*)0x7fff001fed8a = t401;
    *(uint8_t*)0x7fff001fed89 = t402;
    *(uint64_t*)0x7fff001fed88 = v8499;

    // 0x141c7d8b0: imul eax, dword ptr [rbp - 0x60], 0x370c9617
    *(bytes<0>*)<sym> = t403;

    // 0x141c7d8fb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8609;

    // 0x141c7d915: lea r10d, [rcx + rax]
    *(bytes<0>*)<sym> = t404;

    // 0x141c7d919: add eax, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x141c7d91b: add eax, 0xb4ec154c
    *(bytes<0>*)<sym> = t406;

    // 0x141c7d923: sub ecx, eax
    *(bytes<0>*)<sym> = t407;

    // 0x141c7d925: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t408;
    *(uint8_t*)0x7fff001fed86 = t409;
    *(uint8_t*)0x7fff001fed85 = t410;
    *(uint8_t*)0x7fff001fed84 = t411;
    *(uint8_t*)0x7fff001fed83 = t412;
    *(uint8_t*)0x7fff001fed82 = t413;
    *(uint8_t*)0x7fff001fed81 = t414;
    *(uint64_t*)0x7fff001fed80 = v8674;

    // 0x141c7d9a1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t415;
    *(uint8_t*)0x7fff001fedee = t416;
    *(uint8_t*)0x7fff001feded = t417;
    *(uint8_t*)0x7fff001fedec = t418;
    *(uint8_t*)0x7fff001fedeb = t419;
    *(uint8_t*)0x7fff001fedea = t420;
    *(uint8_t*)0x7fff001fede9 = t421;
    *(uint64_t*)0x7fff001fede8 = v8823;

    // 0x141c7d9ba: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x760bb2ce33dbec10;

    // 0x141c7d9fd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4298e66763d9e098;

    // 0x141c7da3a: mov qword ptr [r11 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8993;

    // 0x141c7da52: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3e16b86c2a8269d3;

    // 0x141c7db72: lea eax, [r9 + r10 - 0x4b13eab4]
    *(bytes<0>*)<sym> = t422;

    // 0x141c7db7a: lea ecx, [r9 + r10 - 0x4b13eaa4]
    *(bytes<0>*)<sym> = t423;

    // 0x141c7db87: sub esi, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x141c7db8e: add eax, 0x10
    *(bytes<0>*)<sym> = t425;

    // 0x141c7dc92: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa798f4481166d7cd;

    // 0x141c7dca0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x3d;
    *(uint8_t*)0x7fff001fee46 = 0x27;
    *(uint8_t*)0x7fff001fee45 = 0x3a;
    *(uint8_t*)0x7fff001fee44 = 0xc1;
    *(uint8_t*)0x7fff001fee43 = 0xcc;
    *(uint8_t*)0x7fff001fee42 = 0x4b;
    *(uint8_t*)0x7fff001fee41 = 0x1b;
    *(uint64_t*)0x7fff001fee40 = v9750;

    // 0x141c7dcab: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t426;
    *(uint8_t*)0x7fff001fee4e = t427;
    *(uint8_t*)0x7fff001fee4d = t428;
    *(uint8_t*)0x7fff001fee4c = t429;
    *(uint8_t*)0x7fff001fee4b = t430;
    *(uint8_t*)0x7fff001fee4a = t431;
    *(uint8_t*)0x7fff001fee49 = t432;
    *(uint64_t*)0x7fff001fee48 = v9763;

    // 0x141c7dcb7: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t433;
    *(uint8_t*)0x7fff001fee76 = t434;
    *(uint8_t*)0x7fff001fee75 = t435;
    *(uint8_t*)0x7fff001fee74 = t436;
    *(uint8_t*)0x7fff001fee73 = t437;
    *(uint8_t*)0x7fff001fee72 = t438;
    *(uint8_t*)0x7fff001fee71 = t439;
    *(uint64_t*)0x7fff001fee70 = v9776;

    // 0x141c7dcc3: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9789;

    // 0x141c7dccc: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t440;
    *(uint8_t*)0x7fff001fee96 = t441;
    *(uint8_t*)0x7fff001fee95 = t442;
    *(uint8_t*)0x7fff001fee94 = t443;
    *(uint8_t*)0x7fff001fee93 = t444;
    *(uint8_t*)0x7fff001fee92 = t445;
    *(uint8_t*)0x7fff001fee91 = t446;
    *(uint64_t*)0x7fff001fee90 = v9802;

    // 0x141c7dcd5: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t447;
    *(uint8_t*)0x7fff001feece = t448;
    *(uint8_t*)0x7fff001feecd = t449;
    *(uint8_t*)0x7fff001feecc = t450;
    *(uint8_t*)0x7fff001feecb = t451;
    *(uint8_t*)0x7fff001feeca = t452;
    *(uint8_t*)0x7fff001feec9 = t453;
    *(uint64_t*)0x7fff001feec8 = v9815;

    // 0x141c7dce4: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t454;
    *(uint8_t*)0x7fff001fef2e = t455;
    *(uint8_t*)0x7fff001fef2d = t456;
    *(uint8_t*)0x7fff001fef2c = t457;
    *(uint8_t*)0x7fff001fef2b = t458;
    *(uint8_t*)0x7fff001fef2a = t459;
    *(uint8_t*)0x7fff001fef29 = t460;
    *(uint64_t*)0x7fff001fef28 = v9828;

    // 0x141c7dcec: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t461;
    *(uint8_t*)0x7fff001fef36 = t462;
    *(uint8_t*)0x7fff001fef35 = t463;
    *(uint8_t*)0x7fff001fef34 = t464;
    *(uint8_t*)0x7fff001fef33 = t465;
    *(uint8_t*)0x7fff001fef32 = t466;
    *(uint8_t*)0x7fff001fef31 = t467;
    *(uint64_t*)0x7fff001fef30 = v8631;

    // 0x141c7dcfb: cmp qword ptr [rbp - 0x168], 0
    *(bytes<0>*)<sym> = v3967;

    // 0x141c7dd1e: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c7dd24: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t468;
    *(uint8_t*)0x7fff001fef3e = t469;
    *(uint8_t*)0x7fff001fef3d = t470;
    *(uint8_t*)0x7fff001fef3c = t471;
    *(uint8_t*)0x7fff001fef3b = t472;
    *(uint8_t*)0x7fff001fef3a = t473;
    *(uint8_t*)0x7fff001fef39 = t474;
    *(uint64_t*)0x7fff001fef38 = v9506;

    // 0x141c7dd2c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v9887;

    // 0x141c7dd66: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10000;

    // 0x141c7dd6d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t475;
    *(uint8_t*)0x7fff001fed7e = t476;
    *(uint8_t*)0x7fff001fed7d = t477;
    *(uint8_t*)0x7fff001fed7c = t478;
    *(uint8_t*)0x7fff001fed7b = t479;
    *(uint8_t*)0x7fff001fed7a = t480;
    *(uint8_t*)0x7fff001fed79 = t481;
    *(uint64_t*)0x7fff001fed78 = v10013;

    // 0x141c7dda1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t482;
    *(uint8_t*)0x7fff001fedce = t483;
    *(uint8_t*)0x7fff001fedcd = t484;
    *(uint8_t*)0x7fff001fedcc = t485;
    *(uint8_t*)0x7fff001fedcb = t486;
    *(uint8_t*)0x7fff001fedca = t487;
    *(uint8_t*)0x7fff001fedc9 = t488;
    *(uint64_t*)0x7fff001fedc8 = v10050;

    // 0x141c7de06: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0xa5;
    *(uint8_t*)0x7fff001fee2e = 0x1a;
    *(uint8_t*)0x7fff001fee2d = 0xec;
    *(uint8_t*)0x7fff001fee2c = 0x8f;
    *(uint8_t*)0x7fff001fee2b = 0xe6;
    *(uint8_t*)0x7fff001fee2a = 0x2;
    *(uint8_t*)0x7fff001fee29 = 0xc6;
    *(uint64_t*)0x7fff001fee28 = v10164;

    // 0x141c7de3e: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v10219;

    // 0x141c7de59: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t489;
    *(uint8_t*)0x7fff001fef96 = t490;
    *(uint8_t*)0x7fff001fef95 = t491;
    *(uint8_t*)0x7fff001fef94 = t492;
    *(uint8_t*)0x7fff001fef93 = t493;
    *(uint8_t*)0x7fff001fef92 = t494;
    *(uint8_t*)0x7fff001fef91 = t495;
    *(uint64_t*)0x7fff001fef90 = v10270;

    // 0x141c7deaf: mov qword ptr [rdx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t496;
    *(uint8_t*)0x7fff001fef9e = t497;
    *(uint8_t*)0x7fff001fef9d = t498;
    *(uint8_t*)0x7fff001fef9c = t499;
    *(uint8_t*)0x7fff001fef9b = t500;
    *(uint8_t*)0x7fff001fef9a = t501;
    *(uint8_t*)0x7fff001fef99 = t502;
    *(uint64_t*)0x7fff001fef98 = v10375;

    // 0x141c7def9: mov qword ptr [rdx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10494;

    // 0x141c7df43: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10585;

    // 0x141c7df68: mov qword ptr [rdx + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v10615;

    // 0x141c7df8a: mov qword ptr [rdx + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10646;

    // 0x1403ccc21: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x1403ccc26;

    // 0x1403ccc2e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x1403ccc32;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t503;
    *(uint8_t*)0x7fff001feff6 = t504;
    *(uint8_t*)0x7fff001feff5 = t505;
    *(uint8_t*)0x7fff001feff4 = t506;
    *(uint8_t*)0x7fff001feff3 = t507;
    *(uint8_t*)0x7fff001feff2 = t508;
    *(uint8_t*)0x7fff001feff1 = t509;
    *(uint64_t*)0x7fff001feff0 = v10817;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t510;
    *(uint8_t*)0x7fff001fefee = t511;
    *(uint8_t*)0x7fff001fefed = t512;
    *(uint8_t*)0x7fff001fefec = t513;
    *(uint8_t*)0x7fff001fefeb = t514;
    *(uint8_t*)0x7fff001fefea = t515;
    *(uint8_t*)0x7fff001fefe9 = t516;
    *(uint64_t*)0x7fff001fefe8 = v10825;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t517;
    *(uint8_t*)0x7fff001fefe6 = t518;
    *(uint8_t*)0x7fff001fefe5 = t519;
    *(uint8_t*)0x7fff001fefe4 = t520;
    *(uint8_t*)0x7fff001fefe3 = t521;
    *(uint8_t*)0x7fff001fefe2 = t522;
    *(uint8_t*)0x7fff001fefe1 = t523;
    *(uint64_t*)0x7fff001fefe0 = v10857;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t524;
    *(uint8_t*)0x7fff001fefde = t525;
    *(uint8_t*)0x7fff001fefdd = t526;
    *(uint8_t*)0x7fff001fefdc = t527;
    *(uint8_t*)0x7fff001fefdb = t528;
    *(uint8_t*)0x7fff001fefda = t529;
    *(uint8_t*)0x7fff001fefd9 = t530;
    *(uint64_t*)0x7fff001fefd8 = v10855;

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
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;
```
