# Devirtualized pseudocode — chain driver_140450422

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140450422` |
| seed | `0x109613bcc86fa8c5` |
| insns_emulated | `3745` |
| expected_insns | `1045` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x84c10ded3383552` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1017 |
| raw mem_writes | 6458 |
| stmts after lifting | 2345 |
| constant-only writes before fold | 1302 |
| constant-only writes after fold  | 1302 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 701 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x84c10ded33820f4
   rcx = 0x3266625ca356bb89
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x7fff001ff050
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x84c10ded3383554
```

## CSE common sub-expressions

```
    t1 = (v4315 ^ v4311)
    t2 = (v4317 * v4311)
    t3 = (v4328 >> 0x3c)
    t4 = (v4337 >> 0x20)
    t5 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
    t6 = (v4346 ^ v4324)
    t7 = (v4371 * v4311)
    t8 = (v4384 ^ v4382)
    t9 = (v4386 * v4382)
   t10 = (v4397 >> 0x3c)
   t11 = (v4406 >> 0x20)
   t12 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t13 = (v4415 ^ v4393)
   t14 = (v4422 * v4382)
   t15 = (v4378 ^ v4429)
   t16 = (v4440 ^ v4433)
   t17 = (v4451 ^ v4449)
   t18 = (v4453 * v4449)
   t19 = (v4464 >> 0x3c)
   t20 = (v4473 >> 0x20)
   t21 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t22 = (v4482 ^ v4460)
   t23 = (v4489 * v4449)
   t24 = (v4496 ^ v4429)
   t25 = (v4509 ^ v4507)
   t26 = (v4511 * v4507)
   t27 = (v4522 >> 0x3c)
   t28 = (v4531 >> 0x20)
   t29 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t30 = (v4547 ^ v4500)
   t31 = (v4549 | v4442)
   t32 = (v4540 ^ v4518)
   t33 = (v4563 * v4507)
   t34 = (v4570 ^ v4429)
   t35 = (v4581 ^ v4574)
   t36 = (v4583 | v4556)
   t37 = concat(0x0, ((v4644 == 1) ? 0x1 : 0x0))
   t38 = (v4731 ^ v4729)
   t39 = (v4733 * v4729)
   t40 = (v4744 >> 0x3c)
   t41 = (v4753 >> 0x20)
   t42 = (v4755 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
   t43 = zext<?>(v4773)
   t44 = (v4762 ^ v4740)
   t45 = (v4792 * v4729)
   t46 = (v4799 ^ v4429)
   t47 = (v4829 - v4821)
   t48 = (v4839 + v4831)
   t49 = (v4841 * v4774)
   t50 = (v4849 + v4821)
   t51 = (v5074 - v4853)
   t52 = (v5301 - v4853)
   t53 = (v5319 + v5311)
   t54 = (v5331 ^ v5329)
   t55 = (v5333 * v5329)
   t56 = (v5344 >> 0x3c)
   t57 = (v5353 >> 0x20)
   t58 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
   t59 = (v5371 ^ v5369)
   t60 = (v5373 * v5369)
   t61 = (v5384 >> 0x3c)
   t62 = (v5393 >> 0x20)
   t63 = (v5395 >> (zext<64>(extract<7:0>(v5386)) & 0x3f))
   t64 = (v5362 ^ v5340)
   t65 = (v5409 * v5329)
   t66 = (v5402 ^ v5380)
   t67 = (v5420 * v5369)
   t68 = (v5427 ^ v5416)
   t69 = (v5438 ^ v5431)
   t70 = (v5449 ^ v5447)
   t71 = (v5451 * v5447)
   t72 = (v5462 >> 0x3c)
   t73 = (v5471 >> 0x20)
   t74 = (v5473 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
   t75 = (v5480 ^ v5458)
   t76 = (v5487 * v5447)
   t77 = (v5494 ^ v5416)
   t78 = (v5505 ^ v5498)
   t79 = (v5516 ^ v5514)
   t80 = (v5518 * v5514)
   t81 = (v5529 >> 0x3c)
   t82 = (v5538 >> 0x20)
   t83 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
   t84 = (v5507 | v5440)
   t85 = (v5547 ^ v5525)
   t86 = (v5561 * v5514)
   t87 = (v5568 ^ v5416)
   t88 = (v5579 ^ v5572)
   t89 = (v5613 - v5605)
   t90 = (v5581 | v5554)
   t91 = concat(0x0, ((v5645 == 1) ? 0x1 : 0x0))
   t92 = (v4313 ^ v5658)
   t93 = (v5660 * v5658)
   t94 = (v5671 >> 0x3c)
   t95 = (v5680 >> 0x20)
   t96 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t97 = (v5689 ^ v5667)
   t98 = (v5696 * v5658)
   t99 = (v5703 ^ v5416)
  t100 = (v5707 - v4853)
  t101 = (v5746 + v5738)
  t102 = (v5605 + v3126)
  t103 = (v5764 + v5789)
  t104 = (v5867 * v5869)
  t105 = (v5869 - v5875)
  t106 = (v5840 ^ v5891)
  t107 = (v5900 * v5893)
  t108 = (v5893 - v5906)
  t109 = (v5877 - v5926)
  t110 = (v5902 - v5906)
  t111 = (v5942 - v5922)
  t112 = (v5871 - v5906)
  t113 = (v5958 - v5922)
  t114 = (v5859 ^ v5891)
  t115 = (v5974 - v5906)
  t116 = (v5981 - v5922)
  t117 = (v5922 + v5906)
  t118 = (v5950 * v4774)
  t119 = (v5966 - v6005)
  t120 = (v5989 - v6005)
  t121 = (v5934 - v6005)
  t122 = (v5997 + v6005)
  t123 = (v6691 - v6704)
  t124 = (v6700 - v6704)
  t125 = (v6718 - v6714)
  t126 = (v6726 * v6734)
  t127 = (v6736 + v6714)
  t128 = (v6748 * v6704)
  t129 = (v6704 + v6740)
  t130 = (v6750 - v6740)
  t131 = -(v6784)
  t132 = concat(extract<63:8>(v6740), 0x0)
  t133 = (v6880 * v6852)
  t134 = (v6893 - v6887)
  t135 = (v6901 + v6850)
  t136 = (v6942 - v6887)
  t137 = (v6887 + v6919)
  t138 = concat(extract<63:8>(v6813), 0x1)
  t139 = (v7179 * v6830)
  t140 = (v7185 * v7181)
  t141 = (v7191 * v7181)
  t142 = (v7187 + v6830)
  t143 = (v7205 + v7193)
  t144 = zext<?>(v7262)
  t145 = -(v7263)
  t146 = (v7275 + v7263)
  t147 = (v7306 - v7304)
  t148 = (v7304 + v7318)
  t149 = (v7300 - v7333)
  t150 = (v7343 + v7335)
  t151 = (v7355 + v4803)
  t152 = (v7345 * v6734)
  t153 = (v7363 * v6734)
  t154 = (v7417 * v6734)
  t155 = (v7440 * v7260)
  t156 = (v7448 * v7444)
  t157 = (v7454 * v7444)
  t158 = (v7450 + v7442)
  t159 = (v7468 - v7442)
  t160 = -(v7533)
  t161 = (v7333 + v7391)
  t162 = (v7391 + v7318)
  t163 = (v7708 * v7710)
  t164 = (v7716 - v7700)
  t165 = (v7718 - v7710)
  t166 = (v7712 - v7700)
  t167 = -(v7782)
  t168 = -(v7395)
  t169 = (v7831 + v7823)
  t170 = (v7841 + v7395)
  t171 = (v7399 - v8007)
  t172 = (v8017 + v8009)
  t173 = (v8039 + v8031)
  t174 = (v8061 + v8053)
  t175 = (v8083 + v8007)
  t176 = (v8123 + v8115)
  t177 = (v8125 + v5799)
  t178 = (v8309 * v8307)
  t179 = (v8315 >> 0x20)
  t180 = (v8324 >> 0x3c)
  t181 = (v8317 >> (zext<64>(extract<7:0>(v8326)) & 0x3f))
  t182 = (v8333 ^ v8311)
  t183 = (v8340 * v8307)
  t184 = (v8347 ^ v8303)
  t185 = (v8371 * v8351)
  t186 = (v8377 ^ v8303)
  t187 = (v8379 ^ v8373)
  t188 = (v8351 * v8305)
  t189 = (v8397 - v8393)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v3139)
  t275 = extract<55:48>(v3139)
  t276 = extract<47:40>(v3139)
  t277 = extract<39:32>(v3139)
  t278 = extract<31:24>(v3139)
  t279 = extract<23:16>(v3139)
  t280 = extract<15:8>(v3139)
  t281 = extract<63:56>(v3152)
  t282 = extract<55:48>(v3152)
  t283 = extract<47:40>(v3152)
  t284 = extract<39:32>(v3152)
  t285 = extract<31:24>(v3152)
  t286 = extract<23:16>(v3152)
  t287 = extract<15:8>(v3152)
  t288 = extract<63:56>(v3165)
  t289 = extract<55:48>(v3165)
  t290 = extract<47:40>(v3165)
  t291 = extract<39:32>(v3165)
  t292 = extract<31:24>(v3165)
  t293 = extract<23:16>(v3165)
  t294 = extract<15:8>(v3165)
  t295 = extract<63:56>(v3178)
  t296 = extract<55:48>(v3178)
  t297 = extract<47:40>(v3178)
  t298 = extract<39:32>(v3178)
  t299 = extract<31:24>(v3178)
  t300 = extract<23:16>(v3178)
  t301 = extract<15:8>(v3178)
  t302 = extract<63:56>(v3217)
  t303 = extract<55:48>(v3217)
  t304 = extract<47:40>(v3217)
  t305 = extract<39:32>(v3217)
  t306 = extract<31:24>(v3217)
  t307 = extract<23:16>(v3217)
  t308 = extract<15:8>(v3217)
  t309 = extract<63:56>(v3230)
  t310 = extract<55:48>(v3230)
  t311 = extract<47:40>(v3230)
  t312 = extract<39:32>(v3230)
  t313 = extract<31:24>(v3230)
  t314 = extract<23:16>(v3230)
  t315 = extract<15:8>(v3230)
  t316 = extract<63:56>(v3243)
  t317 = extract<55:48>(v3243)
  t318 = extract<47:40>(v3243)
  t319 = extract<39:32>(v3243)
  t320 = extract<31:24>(v3243)
  t321 = extract<23:16>(v3243)
  t322 = extract<15:8>(v3243)
  t323 = extract<63:56>(v3256)
  t324 = extract<55:48>(v3256)
  t325 = extract<47:40>(v3256)
  t326 = extract<39:32>(v3256)
  t327 = extract<31:24>(v3256)
  t328 = extract<23:16>(v3256)
  t329 = extract<15:8>(v3256)
  t330 = extract<63:56>(v3269)
  t331 = extract<55:48>(v3269)
  t332 = extract<47:40>(v3269)
  t333 = extract<39:32>(v3269)
  t334 = extract<31:24>(v3269)
  t335 = extract<23:16>(v3269)
  t336 = extract<15:8>(v3269)
  t337 = extract<63:56>(v3282)
  t338 = extract<55:48>(v3282)
  t339 = extract<47:40>(v3282)
  t340 = extract<39:32>(v3282)
  t341 = extract<31:24>(v3282)
  t342 = extract<23:16>(v3282)
  t343 = extract<15:8>(v3282)
  t344 = (extract<31:0>(v4727) & 0x1)
  t345 = extract<63:56>(v4774)
  t346 = extract<55:48>(v4774)
  t347 = extract<47:40>(v4774)
  t348 = extract<39:32>(v4774)
  t349 = extract<31:24>(v4773)
  t350 = extract<23:16>(v4773)
  t351 = extract<15:8>(v4773)
  t352 = extract<63:56>(v4803)
  t353 = extract<55:48>(v4803)
  t354 = extract<47:40>(v4803)
  t355 = extract<39:32>(v4803)
  t356 = extract<31:24>(v4803)
  t357 = extract<23:16>(v4803)
  t358 = extract<15:8>(v4803)
  t359 = extract<63:56>(v5799)
  t360 = extract<55:48>(v5799)
  t361 = extract<47:40>(v5799)
  t362 = extract<39:32>(v5799)
  t363 = extract<31:24>(v5799)
  t364 = extract<23:16>(v5799)
  t365 = extract<15:8>(v5799)
  t366 = extract<63:56>(v7035)
  t367 = extract<55:48>(v7035)
  t368 = extract<47:40>(v7035)
  t369 = extract<39:32>(v7035)
  t370 = extract<31:24>(v7035)
  t371 = extract<23:16>(v7035)
  t372 = extract<15:8>(v7035)
  t373 = extract<63:56>(v6111)
  t374 = extract<55:48>(v6111)
  t375 = extract<47:40>(v6111)
  t376 = extract<39:32>(v6111)
  t377 = extract<31:24>(v6111)
  t378 = extract<23:16>(v6111)
  t379 = extract<15:8>(v6111)
  t380 = extract<63:56>(v6813)
  t381 = extract<55:48>(v6813)
  t382 = extract<47:40>(v6813)
  t383 = extract<39:32>(v6813)
  t384 = extract<31:24>(v6813)
  t385 = extract<23:16>(v6813)
  t386 = extract<15:8>(v6813)
  t387 = extract<63:56>(v6980)
  t388 = extract<55:48>(v6980)
  t389 = extract<47:40>(v6980)
  t390 = extract<39:32>(v6980)
  t391 = extract<31:24>(v6980)
  t392 = extract<23:16>(v6980)
  t393 = extract<15:8>(v6980)
  t394 = extract<63:56>(v7123)
  t395 = extract<55:48>(v7123)
  t396 = extract<47:40>(v7123)
  t397 = extract<39:32>(v7123)
  t398 = extract<31:24>(v7123)
  t399 = extract<23:16>(v7123)
  t400 = extract<15:8>(v7123)
  t401 = extract<63:56>(v7158)
  t402 = extract<55:48>(v7158)
  t403 = extract<47:40>(v7158)
  t404 = extract<39:32>(v7158)
  t405 = extract<31:24>(v7158)
  t406 = extract<23:16>(v7158)
  t407 = extract<15:8>(v7158)
  t408 = extract<63:56>(v7239)
  t409 = extract<55:48>(v7239)
  t410 = extract<47:40>(v7239)
  t411 = extract<39:32>(v7239)
  t412 = extract<31:24>(v7239)
  t413 = extract<23:16>(v7239)
  t414 = extract<15:8>(v7239)
  t415 = (extract<31:0>(v7260) * 0xb44b50ef)
  t416 = extract<63:56>(v7279)
  t417 = extract<55:48>(v7279)
  t418 = extract<47:40>(v7279)
  t419 = extract<39:32>(v7279)
  t420 = extract<31:24>(v7279)
  t421 = extract<23:16>(v7279)
  t422 = extract<15:8>(v7279)
  t423 = extract<63:56>(v7318)
  t424 = extract<55:48>(v7318)
  t425 = extract<47:40>(v7318)
  t426 = extract<39:32>(v7318)
  t427 = extract<31:24>(v7318)
  t428 = extract<23:16>(v7318)
  t429 = extract<15:8>(v7318)
  t430 = extract<63:56>(v7425)
  t431 = extract<55:48>(v7425)
  t432 = extract<47:40>(v7425)
  t433 = extract<39:32>(v7425)
  t434 = extract<31:24>(v7425)
  t435 = extract<23:16>(v7425)
  t436 = extract<15:8>(v7425)
  t437 = extract<63:56>(v7512)
  t438 = extract<55:48>(v7512)
  t439 = extract<47:40>(v7512)
  t440 = extract<39:32>(v7512)
  t441 = extract<31:24>(v7512)
  t442 = extract<23:16>(v7512)
  t443 = extract<15:8>(v7512)
  t444 = extract<63:56>(v7601)
  t445 = extract<55:48>(v7601)
  t446 = extract<47:40>(v7601)
  t447 = extract<39:32>(v7601)
  t448 = extract<31:24>(v7601)
  t449 = extract<23:16>(v7601)
  t450 = extract<15:8>(v7601)
  t451 = extract<63:56>(v7636)
  t452 = extract<55:48>(v7636)
  t453 = extract<47:40>(v7636)
  t454 = extract<39:32>(v7636)
  t455 = extract<31:24>(v7636)
  t456 = extract<23:16>(v7636)
  t457 = extract<15:8>(v7636)
  t458 = extract<63:56>(v7671)
  t459 = extract<55:48>(v7671)
  t460 = extract<47:40>(v7671)
  t461 = extract<39:32>(v7671)
  t462 = extract<31:24>(v7671)
  t463 = extract<23:16>(v7671)
  t464 = extract<15:8>(v7671)
  t465 = extract<63:56>(v7802)
  t466 = extract<55:48>(v7802)
  t467 = extract<47:40>(v7802)
  t468 = extract<39:32>(v7802)
  t469 = extract<31:24>(v7802)
  t470 = extract<23:16>(v7802)
  t471 = extract<15:8>(v7802)
  t472 = extract<63:56>(v7855)
  t473 = extract<55:48>(v7855)
  t474 = extract<47:40>(v7855)
  t475 = extract<39:32>(v7855)
  t476 = extract<31:24>(v7855)
  t477 = extract<23:16>(v7855)
  t478 = extract<15:8>(v7855)
  t479 = extract<63:56>(v8179)
  t480 = extract<55:48>(v8179)
  t481 = extract<47:40>(v8179)
  t482 = extract<39:32>(v8179)
  t483 = extract<31:24>(v8179)
  t484 = extract<23:16>(v8179)
  t485 = extract<15:8>(v8179)
  t486 = extract<63:56>(v8187)
  t487 = extract<55:48>(v8187)
  t488 = extract<47:40>(v8187)
  t489 = extract<39:32>(v8187)
  t490 = extract<31:24>(v8187)
  t491 = extract<23:16>(v8187)
  t492 = extract<15:8>(v8187)
  t493 = extract<63:56>(v8219)
  t494 = extract<55:48>(v8219)
  t495 = extract<47:40>(v8219)
  t496 = extract<39:32>(v8219)
  t497 = extract<31:24>(v8219)
  t498 = extract<23:16>(v8219)
  t499 = extract<15:8>(v8219)
  t500 = extract<63:56>(v8217)
  t501 = extract<55:48>(v8217)
  t502 = extract<47:40>(v8217)
  t503 = extract<39:32>(v8217)
  t504 = extract<31:24>(v8217)
  t505 = extract<23:16>(v8217)
  t506 = extract<15:8>(v8217)
  t507 = extract<63:56>(v8173)
  t508 = extract<55:48>(v8173)
  t509 = extract<47:40>(v8173)
  t510 = extract<39:32>(v8173)
  t511 = extract<31:24>(v8173)
  t512 = extract<23:16>(v8173)
  t513 = extract<15:8>(v8173)
  t514 = extract<7:0>(v8399)
  t515 = (0x2 * extract<7:0>(v8399))
  t516 = (0x3 * extract<7:0>(v8399))
  t517 = (0x4 * extract<7:0>(v8399))
  t518 = (0x5 * extract<7:0>(v8399))
  t519 = (0x6 * extract<7:0>(v8399))
  t520 = (0x7 * extract<7:0>(v8399))
  t521 = (0x8 * extract<7:0>(v8399))
  t522 = (0x9 * extract<7:0>(v8399))
  t523 = (0xa * extract<7:0>(v8399))
  t524 = (0xb * extract<7:0>(v8399))
  t525 = (0xc * extract<7:0>(v8399))
  t526 = (0xd * extract<7:0>(v8399))
  t527 = (0xe * extract<7:0>(v8399))
  t528 = (0xf * extract<7:0>(v8399))
  t529 = (0x10 * extract<7:0>(v8399))
  t530 = (0x11 * extract<7:0>(v8399))
  t531 = (0x12 * extract<7:0>(v8399))
  t532 = (0x13 * extract<7:0>(v8399))
  t533 = (0x14 * extract<7:0>(v8399))
  t534 = (0x15 * extract<7:0>(v8399))
  t535 = (0x16 * extract<7:0>(v8399))
  t536 = (0x17 * extract<7:0>(v8399))
  t537 = (0x18 * extract<7:0>(v8399))
  t538 = (0x19 * extract<7:0>(v8399))
  t539 = (0x1a * extract<7:0>(v8399))
  t540 = (0x1b * extract<7:0>(v8399))
  t541 = (0x1c * extract<7:0>(v8399))
  t542 = (0x1d * extract<7:0>(v8399))
  t543 = (0x1e * extract<7:0>(v8399))
  t544 = (0x1f * extract<7:0>(v8399))
  t545 = (0x20 * extract<7:0>(v8399))
  t546 = (0x21 * extract<7:0>(v8399))
  t547 = (0x22 * extract<7:0>(v8399))
  t548 = (0x23 * extract<7:0>(v8399))
  t549 = (0x24 * extract<7:0>(v8399))
  t550 = (0x25 * extract<7:0>(v8399))
  t551 = (0x26 * extract<7:0>(v8399))
  t552 = (0x27 * extract<7:0>(v8399))
  t553 = (0x28 * extract<7:0>(v8399))
  t554 = (0x29 * extract<7:0>(v8399))
  t555 = (0x2a * extract<7:0>(v8399))
  t556 = (0x2b * extract<7:0>(v8399))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14142fe32: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e11cd9: mov rbp, rsp
    rbp = v2770;

    // 0x140e11ce8: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140e11cf0: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140e11d2c: imul rax, rcx
    rax = v2833;

    // 0x140e11d5a: imul rdi, rcx
    rdi = v2884;

    // 0x140e11d8b: mov r9, r8
    r9 = v2940;

    // 0x140e11db5: mov r8, r10
    r8 = v2794;

    // 0x140e11dcd: mov r13, r9
    r13 = v2942;

    // 0x140e11de8: mov r15, r9
    r15 = v3040;

    // 0x140e11dfb: sub r8, rsi
    r8 = v3053;

    // 0x140e11e0e: add rdi, rsi
    rdi = v3079;

    // 0x140e11e15: add rdi, r9
    rdi = v3087;

    // 0x140e11e32: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x140e11e3a: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140e11e43: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140e11e4c: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x140e11e55: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140e11e64: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140e11e73: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140e11e7f: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x140e11e8e: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x140e11e9d: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x140e11eac: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x140e11ebb: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x140e11eca: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x140e11edd: mov rax, r8
    rax = v3191;

    // 0x140e11ee0: sub rax, r14
    rax = v3297;

    // 0x140e11ee6: imul rsi, rcx
    rsi = v3307;

    // 0x140e11ef7: sub r8, r14
    r8 = v3321;

    // 0x140e11f1d: lea rax, [rsi + r14]
    rax = v3315;

    // 0x140e11f25: add rax, r9
    rax = v3379;

    // 0x140e11f28: sub r8, r9
    r8 = v3371;

    // 0x140e11f40: add r9, rax
    r9 = v3385;

    // 0x140e11f6f: mov rcx, rax
    rcx = v3453;

    // 0x140e11f92: imul r8, rcx
    r8 = v3482;

    // 0x140e11fad: mov r8, rax
    r8 = v3453;

    // 0x140e11fc0: imul r11, rcx
    r11 = v3564;

    // 0x140e11fdb: mov r8, rax
    r8 = v3453;

    // 0x140e11fee: imul r11, rcx
    r11 = v3624;

    // 0x140e12009: mov r8, rax
    r8 = v3453;

    // 0x140e1201c: imul r15, rcx
    r15 = v3684;

    // 0x140e12033: mov r15, rax
    r15 = v3453;

    // 0x140e1204d: imul r12, rcx
    r12 = v3744;

    // 0x140e12064: mov r12, rax
    r12 = v3453;

    // 0x140e12077: imul r13, rcx
    r13 = v3793;

    // 0x140e1208e: mov r12, rax
    r12 = v3453;

    // 0x140e120a1: imul r13, rcx
    r13 = v3842;

    // 0x140e120cf: imul r12, rcx
    r12 = v3900;

    // 0x140e120ea: mov r12, r14
    r12 = v3295;

    // 0x140e120ed: xor r12, r8
    r12 = v3939;

    // 0x140e120f4: mov rcx, r12
    rcx = v3950;

    // 0x140e120fb: mov rax, r12
    rax = v3950;

    // 0x140e1210f: mov rdx, r14
    rdx = v3295;

    // 0x140e12112: xor rdx, r13
    rdx = v3979;

    // 0x140e12119: mov rcx, rdx
    rcx = v3990;

    // 0x140e12120: mov rsi, rdx
    rsi = v3990;

    // 0x140e12131: mov r8, rax
    r8 = v4026;

    // 0x140e12145: mov r12, r14
    r12 = v3295;

    // 0x140e12148: xor r12, rdx
    r12 = v4043;

    // 0x140e1214f: mov rcx, r12
    rcx = v4054;

    // 0x140e12156: mov rax, r12
    rax = v4054;

    // 0x140e12174: mov r12, r14
    r12 = v3295;

    // 0x140e12177: xor r12, rdx
    r12 = v4101;

    // 0x140e1217e: mov rcx, r12
    rcx = v4112;

    // 0x140e12185: mov r13, r12
    r13 = v4112;

    // 0x140e121de: xor r14, rdx
    r14 = v4221;

    // 0x140e121e5: mov rcx, r14
    rcx = v4230;

    // 0x140e121ec: mov r13, r14
    r13 = v4230;

    // 0x140e12220: mov r8, rdx
    r8 = v4307;

    // 0x140e1222d: mov r13, qword ptr [rbp - 0x30]
    r13 = v3165;

    // 0x140e12231: mov rsi, r13
    rsi = v4313;

    // 0x140e12234: xor rsi, rdx
    rsi = t1;

    // 0x140e12237: imul rsi, rdx
    rsi = t2;

    // 0x140e1223b: mov rcx, rsi
    rcx = v4324;

    // 0x140e1223e: shr rcx, 0x3c
    rcx = t3;

    // 0x140e12242: mov rdi, rsi
    rdi = v4324;

    // 0x140e12245: shr rdi, 0x20
    rdi = t4;

    // 0x140e12249: shr rdi, cl
    rdi = t5;

    // 0x140e12253: xor rdi, rsi
    rdi = t6;

    // 0x140e12256: imul rdi, rdx
    rdi = t7;

    // 0x140e12264: mov r9, r13
    r9 = v4313;

    // 0x140e12267: xor r9, rsi
    r9 = t8;

    // 0x140e1226a: imul r9, rsi
    r9 = t9;

    // 0x140e1226e: mov rcx, r9
    rcx = v4393;

    // 0x140e12271: shr rcx, 0x3c
    rcx = t10;

    // 0x140e12275: mov rdx, r9
    rdx = v4393;

    // 0x140e12278: shr rdx, 0x20
    rdx = t11;

    // 0x140e1227c: shr rdx, cl
    rdx = t12;

    // 0x140e1227f: xor rdx, r9
    rdx = t13;

    // 0x140e12282: imul rdx, rsi
    rdx = t14;

    // 0x140e12286: xor rdi, rdx
    rdi = t15;

    // 0x140e12293: xor rsi, rdi
    rsi = t16;

    // 0x140e122a0: mov r14, r13
    r14 = v4313;

    // 0x140e122a3: xor r14, r9
    r14 = t17;

    // 0x140e122a6: imul r14, r9
    r14 = t18;

    // 0x140e122aa: mov rcx, r14
    rcx = v4460;

    // 0x140e122ad: shr rcx, 0x3c
    rcx = t19;

    // 0x140e122b1: mov rdi, r14
    rdi = v4460;

    // 0x140e122b4: shr rdi, 0x20
    rdi = t20;

    // 0x140e122b8: shr rdi, cl
    rdi = t21;

    // 0x140e122bb: xor rdi, r14
    rdi = t22;

    // 0x140e122be: imul rdi, r9
    rdi = t23;

    // 0x140e122c2: xor rdi, rdx
    rdi = t24;

    // 0x140e122cf: mov r14, r13
    r14 = v4313;

    // 0x140e122d2: xor r14, r9
    r14 = t25;

    // 0x140e122d5: imul r14, r9
    r14 = t26;

    // 0x140e122d9: mov rcx, r14
    rcx = v4518;

    // 0x140e122dc: shr rcx, 0x3c
    rcx = t27;

    // 0x140e122e0: mov r12, r14
    r12 = v4518;

    // 0x140e122e3: shr r12, 0x20
    r12 = t28;

    // 0x140e122e7: shr r12, cl
    r12 = t29;

    // 0x140e122f4: xor rcx, rdi
    rcx = t30;

    // 0x140e122f7: or rcx, rsi
    rcx = t31;

    // 0x140e122fa: xor r12, r14
    r12 = t32;

    // 0x140e122fd: imul r12, r9
    r12 = t33;

    // 0x140e12301: xor r12, rdx
    r12 = t34;

    // 0x140e1230e: xor rdi, r12
    rdi = t35;

    // 0x140e12315: mov r14, qword ptr [rbp - 0x48]
    r14 = v2829;

    // 0x140e12329: sub rsi, rax
    rsi = v4605;

    // 0x140e12334: imul rsi, r8
    rsi = v4607;

    // 0x140e1233b: or rdi, rcx
    rdi = t36;

    // 0x140e12348: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3524;

    // 0x140e12361: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3584;

    // 0x140e1237a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3644;

    // 0x140e123b0: sete r9b
    r9 = t37;

    // 0x140e123be: mov r8, r13
    r8 = v4313;

    // 0x140e123c1: xor r8, rdi
    r8 = t38;

    // 0x140e123c4: imul r8, rdi
    r8 = t39;

    // 0x140e123c8: mov rcx, r8
    rcx = v4740;

    // 0x140e123cb: shr rcx, 0x3c
    rcx = t40;

    // 0x140e123cf: mov r10, r8
    r10 = v4740;

    // 0x140e123d2: shr r10, 0x20
    r10 = t41;

    // 0x140e123d6: shr r10, cl
    r10 = t42;

    // 0x140e123e7: and r9d, r14d
    r9 = t43;

    // 0x140e123ee: xor r10, r8
    r10 = t44;

    // 0x140e123f1: imul r10, rdi
    r10 = t45;

    // 0x140e123f5: xor r10, rdx
    r10 = t46;

    // 0x140e123ff: add rsi, rax
    rsi = v4628;

    // 0x140e12402: mov rax, r10
    rax = v4803;

    // 0x140e12405: sub rax, rsi
    rax = t47;

    // 0x140e12412: add r14, rax
    r14 = t48;

    // 0x140e12415: imul r14, r9
    r14 = t49;

    // 0x140e12419: add r14, rsi
    r14 = t50;

    // 0x140e12426: mov rdi, r11
    rdi = v4771;

    // 0x140e12429: xor rdi, rax
    rdi = v4861;

    // 0x140e12430: mov rcx, rdi
    rcx = v4872;

    // 0x140e12437: mov rsi, rdi
    rsi = v4872;

    // 0x140e1244b: mov r9, r11
    r9 = v4771;

    // 0x140e1244e: xor r9, r8
    r9 = v4901;

    // 0x140e12455: mov rcx, r9
    rcx = v4912;

    // 0x140e1245c: mov r10, r9
    r10 = v4912;

    // 0x140e1248e: mov r8, r11
    r8 = v4771;

    // 0x140e12491: xor r8, rdi
    r8 = v4979;

    // 0x140e12498: mov rcx, r8
    rcx = v4990;

    // 0x140e1249f: mov r9, r8
    r9 = v4990;

    // 0x140e124c0: mov rdi, rcx
    rdi = v5039;

    // 0x140e124cd: mov r12, rbx
    r12 = v2796;

    // 0x140e124d0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2942;

    // 0x140e124e0: sub rbx, r14
    rbx = t51;

    // 0x140e12504: mov r8, r11
    r8 = v4771;

    // 0x140e1250e: xor r8, rdi
    r8 = v5117;

    // 0x140e12515: mov rcx, r8
    rcx = v5139;

    // 0x140e1251c: mov r9, r8
    r9 = v5139;

    // 0x140e12551: mov rdx, rcx
    rdx = v5212;

    // 0x140e12562: mov rdi, r11
    rdi = v4771;

    // 0x140e12565: xor rdi, rax
    rdi = v5232;

    // 0x140e1256c: mov rcx, rdi
    rcx = v5243;

    // 0x140e12573: mov r8, rdi
    r8 = v5243;

    // 0x140e1258e: mov rax, r8
    rax = v5283;

    // 0x140e12591: sub rax, r14
    rax = t52;

    // 0x140e12594: sub rax, rbx
    rax = v5303;

    // 0x140e125a1: add rsi, rax
    rsi = t53;

    // 0x140e125ae: mov r8, r13
    r8 = v4313;

    // 0x140e125b1: xor r8, rdi
    r8 = t54;

    // 0x140e125b4: imul r8, rdi
    r8 = t55;

    // 0x140e125b8: mov rcx, r8
    rcx = v5340;

    // 0x140e125bb: shr rcx, 0x3c
    rcx = t56;

    // 0x140e125bf: mov rax, r8
    rax = v5340;

    // 0x140e125c2: shr rax, 0x20
    rax = t57;

    // 0x140e125c6: shr rax, cl
    rax = t58;

    // 0x140e125d3: mov r10, r13
    r10 = v4313;

    // 0x140e125d6: xor r10, r9
    r10 = t59;

    // 0x140e125d9: imul r10, r9
    r10 = t60;

    // 0x140e125dd: mov rcx, r10
    rcx = v5380;

    // 0x140e125e0: shr rcx, 0x3c
    rcx = t61;

    // 0x140e125e4: mov r11, r10
    r11 = v5380;

    // 0x140e125e7: shr r11, 0x20
    r11 = t62;

    // 0x140e125eb: shr r11, cl
    r11 = t63;

    // 0x140e125ee: xor rax, r8
    rax = t64;

    // 0x140e125f1: imul rax, rdi
    rax = t65;

    // 0x140e125f5: xor r11, r10
    r11 = t66;

    // 0x140e125f8: imul r11, r9
    r11 = t67;

    // 0x140e125fc: xor r11, rax
    r11 = t68;

    // 0x140e12609: xor rdi, r11
    rdi = t69;

    // 0x140e12616: mov r9, r13
    r9 = v4313;

    // 0x140e12619: xor r9, r8
    r9 = t70;

    // 0x140e1261c: imul r9, r8
    r9 = t71;

    // 0x140e12620: mov rcx, r9
    rcx = v5458;

    // 0x140e12623: shr rcx, 0x3c
    rcx = t72;

    // 0x140e12627: mov r10, r9
    r10 = v5458;

    // 0x140e1262a: shr r10, 0x20
    r10 = t73;

    // 0x140e1262e: shr r10, cl
    r10 = t74;

    // 0x140e12631: xor r10, r9
    r10 = t75;

    // 0x140e12634: imul r10, r8
    r10 = t76;

    // 0x140e12638: xor r10, rax
    r10 = t77;

    // 0x140e12645: xor r8, r10
    r8 = t78;

    // 0x140e12652: mov r10, r13
    r10 = v4313;

    // 0x140e12655: xor r10, r9
    r10 = t79;

    // 0x140e12658: imul r10, r9
    r10 = t80;

    // 0x140e1265c: mov rcx, r10
    rcx = v5525;

    // 0x140e1265f: shr rcx, 0x3c
    rcx = t81;

    // 0x140e12663: mov r11, r10
    r11 = v5525;

    // 0x140e12666: shr r11, 0x20
    r11 = t82;

    // 0x140e1266a: shr r11, cl
    r11 = t83;

    // 0x140e1266d: or r8, rdi
    r8 = t84;

    // 0x140e12670: xor r11, r10
    r11 = t85;

    // 0x140e12673: imul r11, r9
    r11 = t86;

    // 0x140e12677: xor r11, rax
    r11 = t87;

    // 0x140e12684: xor rcx, r11
    rcx = t88;

    // 0x140e1268e: mov r10, qword ptr [rbp - 0x50]
    r10 = v3042;

    // 0x140e12699: add r11, r14
    r11 = v4853;

    // 0x140e126a6: sub rdi, r11
    rdi = t89;

    // 0x140e126b5: or rcx, r8
    rcx = t90;

    // 0x140e126bd: sete dl
    rdx = t91;

    // 0x140e126cd: xor r13, r8
    r13 = t92;

    // 0x140e126d0: imul r13, r8
    r13 = t93;

    // 0x140e126d4: mov rcx, r13
    rcx = v5667;

    // 0x140e126d7: shr rcx, 0x3c
    rcx = t94;

    // 0x140e126db: mov r10, r13
    r10 = v5667;

    // 0x140e126de: shr r10, 0x20
    r10 = t95;

    // 0x140e126e2: shr r10, cl
    r10 = t96;

    // 0x140e126e5: xor r10, r13
    r10 = t97;

    // 0x140e126e8: imul r10, r8
    r10 = t98;

    // 0x140e126ec: xor r10, rax
    r10 = t99;

    // 0x140e126ef: sub r10, r14
    r10 = t100;

    // 0x140e126f2: sub r10, rbx
    r10 = v5714;

    // 0x140e126f5: sub r10, rsi
    r10 = v5722;

    // 0x140e126f8: sub r10, rdi
    r10 = v5730;

    // 0x140e12705: add rax, r10
    rax = t101;

    // 0x140e12708: add r11, qword ptr [rbp - 0x78]
    r11 = t102;

    // 0x140e1270c: add r11, rdi
    r11 = v5756;

    // 0x140e12713: mov r10, rdx
    r10 = v5651;

    // 0x140e12724: add r11, rcx
    r11 = t103;

    // 0x140e12727: add r11, rax
    r11 = v5791;

    // 0x140e12773: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3139;

    // 0x140e12777: imul rdx, rcx
    rdx = t104;

    // 0x140e1277b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3230;

    // 0x140e12782: sub rcx, rdi
    rcx = t105;

    // 0x140e12785: mov r8, qword ptr [rbp - 0x68]
    r8 = v4353;

    // 0x140e1278d: mov r9, qword ptr [rbp - 0x98]
    r9 = v3256;

    // 0x140e12794: xor rbx, r9
    rbx = t106;

    // 0x140e127a1: imul rsi, rbx
    rsi = t107;

    // 0x140e127a5: add rdi, r8
    rdi = v5875;

    // 0x140e127a8: sub rbx, rdi
    rbx = t108;

    // 0x140e127ab: imul rbx, qword ptr [rbp - 0x20]
    rbx = v5914;

    // 0x140e127b0: add r8, rbx
    r8 = v5922;

    // 0x140e127b3: sub rcx, r8
    rcx = t109;

    // 0x140e127b6: sub rsi, rdi
    rsi = t110;

    // 0x140e127b9: sub rsi, rbx
    rsi = t111;

    // 0x140e127bc: sub rdx, rdi
    rdx = t112;

    // 0x140e127bf: sub rdx, rbx
    rdx = t113;

    // 0x140e127c2: xor rax, r9
    rax = t114;

    // 0x140e127c5: sub rax, rdi
    rax = t115;

    // 0x140e127c8: sub rax, rbx
    rax = t116;

    // 0x140e127cb: add rbx, rdi
    rbx = t117;

    // 0x140e127ce: imul rsi, qword ptr [rbp - 0x40]
    rsi = t118;

    // 0x140e127d3: sub rdx, rsi
    rdx = t119;

    // 0x140e127d6: sub rax, rsi
    rax = t120;

    // 0x140e127d9: sub rcx, rsi
    rcx = t121;

    // 0x140e127dc: add rbx, rsi
    rbx = t122;

    // 0x140e127df: or r15, qword ptr [rbp - 0x48]
    r15 = v5212;

    // 0x140e127eb: sub rax, rdx
    rax = v6017;

    // 0x140e127ee: sub rcx, rdx
    rcx = v6025;

    // 0x140e127f1: add rbx, rdx
    rbx = v6033;

    // 0x140e127f9: sub rcx, rax
    rcx = v6071;

    // 0x140e127fc: add rbx, rax
    rbx = v6079;

    // 0x140e12803: add rbx, rcx
    rbx = v6099;

    // 0x140e1280b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3204;

    // 0x140e1280f: mov r11, rcx
    r11 = v6121;

    // 0x140e12815: mov r9, rcx
    r9 = v6121;

    // 0x140e12818: mov rdi, rcx
    rdi = v6121;

    // 0x140e12829: mov rdx, rcx
    rdx = v6150;

    // 0x140e12837: mov rax, r10
    rax = v6163;

    // 0x140e1284c: add rax, rsi
    rax = v6176;

    // 0x140e1284f: mov r15, rax
    r15 = v6191;

    // 0x140e12852: add rax, rdx
    rax = v6156;

    // 0x140e1289d: mov r8, rsi
    r8 = v6218;

    // 0x140e128a8: mov rax, rdi
    rax = v6134;

    // 0x140e12970: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3862;

    // 0x140e129ac: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3152;

    // 0x140e129b0: sub rax, rdx
    rax = t123;

    // 0x140e129b3: imul rax, qword ptr [rbp - 0x20]
    rax = v6706;

    // 0x140e129b8: sub rcx, rdx
    rcx = t124;

    // 0x140e129bb: sub rcx, rax
    rcx = t125;

    // 0x140e129be: mov r14, qword ptr [rbp - 0x40]
    r14 = v4774;

    // 0x140e129c2: imul rcx, r14
    rcx = t126;

    // 0x140e129c6: add rcx, rax
    rcx = t127;

    // 0x140e129d3: imul rax, rdx
    rax = t128;

    // 0x140e129d7: add rdx, rcx
    rdx = t129;

    // 0x140e129da: sub rax, rcx
    rax = t130;

    // 0x140e129dd: mov r10, qword ptr [rbp - 0x28]
    r10 = v6041;

    // 0x140e129e5: add rdx, rax
    rdx = v6754;

    // 0x140e129e8: add rax, rcx
    rax = v6740;

    // 0x140e129eb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5651;

    // 0x140e129ef: or rsi, qword ptr [rbp - 0x18]
    rsi = v5623;

    // 0x140e129f3: neg rax
    rax = t131;

    // 0x140e129fa: add rax, rdx
    rax = v6776;

    // 0x140e12a0e: mov r13, qword ptr [rbp - 0x110]
    r13 = v2794;

    // 0x140e12a18: mov r8, qword ptr [rbp - 0x118]
    r8 = v2792;

    // 0x140e12a2f: mov cl, byte ptr [rbp - 0x10]
    rcx = t132;

    // 0x140e12a36: or cl, r12b
    rcx = t132;

    // 0x140e12a3f: or rcx, r14
    rcx = v6734;

    // 0x140e12a42: imul rcx, r8
    rcx = t133;

    // 0x140e12a46: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4714;

    // 0x140e12a50: sub r11, rcx
    r11 = t134;

    // 0x140e12a53: add r11, rdx
    r11 = t135;

    // 0x140e12a6b: mov rdi, r8
    rdi = v6852;

    // 0x140e12a6e: sub rdi, rcx
    rdi = t136;

    // 0x140e12a71: sub rdi, r11
    rdi = v6944;

    // 0x140e12a74: add rcx, rdx
    rcx = t137;

    // 0x140e12a77: add rcx, r11
    rcx = v6960;

    // 0x140e12a7e: add rcx, rdi
    rcx = v6968;

    // 0x140e12a81: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3165;

    // 0x140e12a85: sub rdx, r9
    rdx = v6988;

    // 0x140e12a8f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5188;

    // 0x140e12aa7: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3920;

    // 0x140e12ab6: mov r15, qword ptr [rbp - 0x108]
    r15 = v2673;

    // 0x140e12abd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5799;

    // 0x140e12ad0: setne al
    rax = t138;

    // 0x140e12ad3: or al, r8b
    rax = t138;

    // 0x140e12ad6: and al, r12b
    rax = t138;

    // 0x140e12adc: or rcx, rsi
    rcx = v7097;

    // 0x140e12adf: mov r11, rsi
    r11 = v6794;

    // 0x140e12ae6: imul rdx, rcx
    rdx = v6990;

    // 0x140e12aea: add rdx, r9
    rdx = v7119;

    // 0x140e12af1: mov rax, qword ptr [rbp - 0x128]
    rax = v3178;

    // 0x140e12af8: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4699;

    // 0x140e12aff: sub rax, rsi
    rax = v7142;

    // 0x140e12b02: imul rax, rcx
    rax = v7146;

    // 0x140e12b06: add rax, rsi
    rax = v7154;

    // 0x140e12b10: mov rdx, r15
    rdx = v7033;

    // 0x140e12b13: mov rax, r14
    rax = v6734;

    // 0x140e12b16: imul rax, r13
    rax = t139;

    // 0x140e12b24: imul rsi, rax
    rsi = t140;

    // 0x140e12b32: imul rdi, rax
    rdi = t141;

    // 0x140e12b36: add rsi, r13
    rsi = t142;

    // 0x140e12b39: mov rax, qword ptr [rbp - 0x138]
    rax = v2975;

    // 0x140e12b40: add rax, rdi
    rax = t143;

    // 0x140e12b47: add rsi, rax
    rsi = v7197;

    // 0x140e12b4a: sub rdi, rax
    rdi = v7193;

    // 0x140e12b51: add rdi, rsi
    rdi = v7219;

    // 0x140e12b5b: mov rax, qword ptr [rbp - 0x70]
    rax = v3204;

    // 0x140e12b5f: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3217;

    // 0x140e12b66: imul esi, ebx, 0xb44b50ef
    rsi = t144;

    // 0x140e12b6c: sub rax, rsi
    rax = t145;

    // 0x140e12b6f: imul rax, rcx
    rax = v7267;

    // 0x140e12b73: add rax, rsi
    rax = t146;

    // 0x140e12b8b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3282;

    // 0x140e12b92: mov r13, qword ptr [rbp - 0x10]
    r13 = v6919;

    // 0x140e12b96: sub r13, rsi
    r13 = t147;

    // 0x140e12b99: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4615;

    // 0x140e12b9d: imul r13, rdi
    r13 = v7308;

    // 0x140e12ba5: lea r8, [rsi + r13]
    r8 = t148;

    // 0x140e12ba9: sub rax, r8
    rax = t149;

    // 0x140e12bb6: add r13, rax
    r13 = t150;

    // 0x140e12bc7: add rsi, qword ptr [rbp - 0xe8]
    rsi = t151;

    // 0x140e12be7: add r11, r9
    r11 = v7377;

    // 0x140e12bea: imul r11, rdi
    r11 = v7379;

    // 0x140e12bee: imul r13, r14
    r13 = t152;

    // 0x140e12bf2: imul rsi, r14
    rsi = t153;

    // 0x140e12c0c: imul rax, r14
    rax = t154;

    // 0x140e12c14: mov r15, r14
    r15 = v6734;

    // 0x140e12c17: mov rax, rbx
    rax = v7260;

    // 0x140e12c1a: imul r15, rbx
    r15 = t155;

    // 0x140e12c28: imul rbx, r15
    rbx = t156;

    // 0x140e12c36: imul r14, r15
    r14 = t157;

    // 0x140e12c3a: add rbx, rax
    rbx = t158;

    // 0x140e12c3d: mov rdi, r14
    rdi = v7456;

    // 0x140e12c40: sub rdi, rax
    rdi = t159;

    // 0x140e12c43: add rdi, qword ptr [rbp - 0xd0]
    rdi = v7470;

    // 0x140e12c4a: mov r15, qword ptr [rbp - 0x28]
    r15 = v6041;

    // 0x140e12c52: add rbx, rdi
    rbx = v7460;

    // 0x140e12c55: sub r14, rdi
    r14 = v7456;

    // 0x140e12c5d: add r14, rbx
    r14 = v7492;

    // 0x140e12c6a: mov r10, qword ptr [rbp - 0x140]
    r10 = v3243;

    // 0x140e12c71: mov rax, qword ptr [rbp - 0xf8]
    rax = v4667;

    // 0x140e12c78: sub rax, r10
    rax = t160;

    // 0x140e12c7f: sub rdi, r10
    rdi = t160;

    // 0x140e12c82: sub rdi, rax
    rdi = v7549;

    // 0x140e12c85: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5623;

    // 0x140e12c8d: add rdi, rax
    rdi = v7545;

    // 0x140e12c90: add r10, rdi
    r10 = v7533;

    // 0x140e12c96: mov r14, qword ptr [rbp - 0x38]
    r14 = v5651;

    // 0x140e12c9e: add rdi, r10
    rdi = v7579;

    // 0x140e12ca8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3256;

    // 0x140e12caf: mov rax, qword ptr [rbp - 0x100]
    rax = v4650;

    // 0x140e12cb6: sub rdi, rax
    rdi = v7620;

    // 0x140e12cb9: imul rdi, rcx
    rdi = v7624;

    // 0x140e12cbd: add rdi, rax
    rdi = v7632;

    // 0x140e12cc7: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3269;

    // 0x140e12cce: mov rax, qword ptr [rbp - 0x58]
    rax = v4684;

    // 0x140e12cd2: sub rdi, rax
    rdi = v7655;

    // 0x140e12cd5: imul rdi, rcx
    rdi = v7659;

    // 0x140e12cd9: add rdi, rax
    rdi = v7667;

    // 0x140e12ce3: mov r12, rdx
    r12 = v7177;

    // 0x140e12ce6: add r8, r13
    r8 = t161;

    // 0x140e12ce9: add r13, qword ptr [rbp - 0x10]
    r13 = t162;

    // 0x140e12cf7: mov rax, qword ptr [rbp - 0xa0]
    rax = v3282;

    // 0x140e12cfe: imul rcx, rax
    rcx = t163;

    // 0x140e12d02: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3230;

    // 0x140e12d09: sub rdx, r13
    rdx = t164;

    // 0x140e12d0c: sub rdx, rax
    rdx = t165;

    // 0x140e12d0f: sub rcx, r13
    rcx = t166;

    // 0x140e12d16: add r8, rcx
    r8 = v7692;

    // 0x140e12d19: sub rdx, rcx
    rdx = v7726;

    // 0x140e12d1c: add rcx, r13
    rcx = v7700;

    // 0x140e12d23: add r8, rdx
    r8 = v7746;

    // 0x140e12d26: add rcx, rdx
    rcx = v7762;

    // 0x140e12d29: neg rcx
    rcx = t167;

    // 0x140e12d30: add rcx, r8
    rcx = v7774;

    // 0x140e12d3b: mov rax, qword ptr [rbp - 0x30]
    rax = v7020;

    // 0x140e12d3f: sub rax, rsi
    rax = t168;

    // 0x140e12d4c: add rcx, rax
    rcx = t169;

    // 0x140e12d59: add rdx, rsi
    rdx = t170;

    // 0x140e12d60: add rdx, rcx
    rdx = v7843;

    // 0x140e12d7c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3126;

    // 0x140e12d80: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4177;

    // 0x140e12d8d: mov rsi, rcx
    rsi = v7887;

    // 0x140e12dae: add rax, rcx
    rax = v7917;

    // 0x140e12dcf: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3191;

    // 0x140e12de6: add rcx, rax
    rcx = v7974;

    // 0x140e12e00: mov r8, qword ptr [rbp - 0x20]
    r8 = v7425;

    // 0x140e12e04: sub r9, r8
    r9 = t171;

    // 0x140e12e11: add rcx, r9
    rcx = t172;

    // 0x140e12e18: sub r9, rcx
    r9 = v8009;

    // 0x140e12e25: add rdx, r9
    rdx = t173;

    // 0x140e12e2c: sub r9, rdx
    r9 = v8031;

    // 0x140e12e39: add rsi, r9
    rsi = t174;

    // 0x140e12e40: add rax, rdi
    rax = v7962;

    // 0x140e12e46: add rax, r8
    rax = t175;

    // 0x140e12e49: add rax, rcx
    rax = v8091;

    // 0x140e12e4c: add rax, rdx
    rax = v8099;

    // 0x140e12e4f: add rax, rsi
    rax = v8107;

    // 0x140e12e5c: add rcx, rax
    rcx = t176;

    // 0x140e12e5f: add rcx, qword ptr [rbp - 0x50]
    rcx = t177;

    // 0x140e12e6a: pop rbp
    rbp = v2057;

    // 0x1403d86b0: mov rsp, r12
    rsp = v7690;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6111;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6813;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6980;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7123;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7158;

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
    rax = v7279;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7512;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7601;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7636;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7671;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7802;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8223;

    // 0x14001603c: mov rax, rcx
    rax = v8167;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8167;

    // 0x140016056: imul r10, r9
    r10 = t178;

    // 0x14001605a: mov rbx, r10
    rbx = v8311;

    // 0x14001605d: shr rbx, 0x20
    rbx = t179;

    // 0x140016061: mov rcx, r10
    rcx = v8311;

    // 0x140016064: shr rcx, 0x3c
    rcx = t180;

    // 0x140016068: shr rbx, cl
    rbx = t181;

    // 0x14001606b: xor rbx, r10
    rbx = t182;

    // 0x14001606e: imul rbx, r9
    rbx = t183;

    // 0x140016072: xor rbx, rax
    rbx = t184;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t185;

    // 0x140016099: xor rdi, rax
    rdi = t186;

    // 0x14001609c: xor rdi, rcx
    rdi = t187;

    // 0x14001609f: imul rbx, rdx
    rbx = t188;

    // 0x1400160aa: sub rax, rbx
    rax = t189;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8386;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x140450439: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14142fe43: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14142fe54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e11cd8: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e11d02: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x301c2e309b4b5d;

    // 0x140e11d15: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x301c2e309b4b5e;

    // 0x140e11d25: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x140e11d5e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2829;

    // 0x140e11d6c: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xea6b10b23481c90b;

    // 0x140e11d73: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140e11d84: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xea6b10b23481c90c;

    // 0x140e11dbc: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x4a;
    *(uint8_t*)0x7fff001fecfe = 0xd2;
    *(uint8_t*)0x7fff001fecfd = 0x7e;
    *(uint8_t*)0x7fff001fecfc = 0x6e;
    *(uint8_t*)0x7fff001fecfb = 0x93;
    *(uint8_t*)0x7fff001fecfa = 0xbc;
    *(uint8_t*)0x7fff001fecf9 = 0x80;
    *(uint64_t*)0x7fff001fecf8 = v2975;

    // 0x140e11dd0: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x140e11de1: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xcacbb9e36808061e;

    // 0x140e11e36: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x6a;
    *(uint8_t*)0x7fff001fedbe = 0xe8;
    *(uint8_t*)0x7fff001fedbd = 0x96;
    *(uint8_t*)0x7fff001fedbc = 0xfa;
    *(uint8_t*)0x7fff001fedbb = 0x4b;
    *(uint8_t*)0x7fff001fedba = 0xc6;
    *(uint8_t*)0x7fff001fedb9 = 0x44;
    *(uint64_t*)0x7fff001fedb8 = v3126;

    // 0x140e11e3f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t274;
    *(uint8_t*)0x7fff001fee0e = t275;
    *(uint8_t*)0x7fff001fee0d = t276;
    *(uint8_t*)0x7fff001fee0c = t277;
    *(uint8_t*)0x7fff001fee0b = t278;
    *(uint8_t*)0x7fff001fee0a = t279;
    *(uint8_t*)0x7fff001fee09 = t280;
    *(uint64_t*)0x7fff001fee08 = v3139;

    // 0x140e11e48: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t281;
    *(uint8_t*)0x7fff001fedd6 = t282;
    *(uint8_t*)0x7fff001fedd5 = t283;
    *(uint8_t*)0x7fff001fedd4 = t284;
    *(uint8_t*)0x7fff001fedd3 = t285;
    *(uint8_t*)0x7fff001fedd2 = t286;
    *(uint8_t*)0x7fff001fedd1 = t287;
    *(uint64_t*)0x7fff001fedd0 = v3152;

    // 0x140e11e51: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t288;
    *(uint8_t*)0x7fff001fee06 = t289;
    *(uint8_t*)0x7fff001fee05 = t290;
    *(uint8_t*)0x7fff001fee04 = t291;
    *(uint8_t*)0x7fff001fee03 = t292;
    *(uint8_t*)0x7fff001fee02 = t293;
    *(uint8_t*)0x7fff001fee01 = t294;
    *(uint64_t*)0x7fff001fee00 = v3165;

    // 0x140e11e5d: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t295;
    *(uint8_t*)0x7fff001fed0e = t296;
    *(uint8_t*)0x7fff001fed0d = t297;
    *(uint8_t*)0x7fff001fed0c = t298;
    *(uint8_t*)0x7fff001fed0b = t299;
    *(uint8_t*)0x7fff001fed0a = t300;
    *(uint8_t*)0x7fff001fed09 = t301;
    *(uint64_t*)0x7fff001fed08 = v3178;

    // 0x140e11e6c: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v3191;

    // 0x140e11e7b: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3204;

    // 0x140e11e87: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t302;
    *(uint8_t*)0x7fff001fed06 = t303;
    *(uint8_t*)0x7fff001fed05 = t304;
    *(uint8_t*)0x7fff001fed04 = t305;
    *(uint8_t*)0x7fff001fed03 = t306;
    *(uint8_t*)0x7fff001fed02 = t307;
    *(uint8_t*)0x7fff001fed01 = t308;
    *(uint64_t*)0x7fff001fed00 = v3217;

    // 0x140e11e96: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t309;
    *(uint8_t*)0x7fff001feda6 = t310;
    *(uint8_t*)0x7fff001feda5 = t311;
    *(uint8_t*)0x7fff001feda4 = t312;
    *(uint8_t*)0x7fff001feda3 = t313;
    *(uint8_t*)0x7fff001feda2 = t314;
    *(uint8_t*)0x7fff001feda1 = t315;
    *(uint64_t*)0x7fff001feda0 = v3230;

    // 0x140e11ea5: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t316;
    *(uint8_t*)0x7fff001fecf6 = t317;
    *(uint8_t*)0x7fff001fecf5 = t318;
    *(uint8_t*)0x7fff001fecf4 = t319;
    *(uint8_t*)0x7fff001fecf3 = t320;
    *(uint8_t*)0x7fff001fecf2 = t321;
    *(uint8_t*)0x7fff001fecf1 = t322;
    *(uint64_t*)0x7fff001fecf0 = v3243;

    // 0x140e11eb4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t323;
    *(uint8_t*)0x7fff001fed9e = t324;
    *(uint8_t*)0x7fff001fed9d = t325;
    *(uint8_t*)0x7fff001fed9c = t326;
    *(uint8_t*)0x7fff001fed9b = t327;
    *(uint8_t*)0x7fff001fed9a = t328;
    *(uint8_t*)0x7fff001fed99 = t329;
    *(uint64_t*)0x7fff001fed98 = v3256;

    // 0x140e11ec3: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t330;
    *(uint8_t*)0x7fff001fecee = t331;
    *(uint8_t*)0x7fff001feced = t332;
    *(uint8_t*)0x7fff001fecec = t333;
    *(uint8_t*)0x7fff001feceb = t334;
    *(uint8_t*)0x7fff001fecea = t335;
    *(uint8_t*)0x7fff001fece9 = t336;
    *(uint64_t*)0x7fff001fece8 = v3269;

    // 0x140e11ed2: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t337;
    *(uint8_t*)0x7fff001fed96 = t338;
    *(uint8_t*)0x7fff001fed95 = t339;
    *(uint8_t*)0x7fff001fed94 = t340;
    *(uint8_t*)0x7fff001fed93 = t341;
    *(uint8_t*)0x7fff001fed92 = t342;
    *(uint8_t*)0x7fff001fed91 = t343;
    *(uint64_t*)0x7fff001fed90 = v3282;

    // 0x140e11f38: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3042;

    // 0x140e11f4d: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2794;

    // 0x140e11f9c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3524;

    // 0x140e11fca: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3584;

    // 0x140e11ff8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3644;

    // 0x140e12039: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x140e120ab: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xa4;
    *(uint8_t*)0x7fff001fed56 = 0x7;
    *(uint8_t*)0x7fff001fed55 = 0x3f;
    *(uint8_t*)0x7fff001fed54 = 0xae;
    *(uint8_t*)0x7fff001fed53 = 0xe;
    *(uint8_t*)0x7fff001fed52 = 0xfb;
    *(uint8_t*)0x7fff001fed51 = 0x73;
    *(uint64_t*)0x7fff001fed50 = v3862;

    // 0x140e120d9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x96;
    *(uint8_t*)0x7fff001fed46 = 0x34;
    *(uint8_t*)0x7fff001fed45 = 0xb1;
    *(uint8_t*)0x7fff001fed44 = 0xc;
    *(uint8_t*)0x7fff001fed43 = 0x46;
    *(uint8_t*)0x7fff001fed42 = 0x96;
    *(uint8_t*)0x7fff001fed41 = 0x9d;
    *(uint64_t*)0x7fff001fed40 = v3920;

    // 0x140e121b6: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0xed;
    *(uint8_t*)0x7fff001fed16 = 0xb2;
    *(uint8_t*)0x7fff001fed15 = 0x1b;
    *(uint8_t*)0x7fff001fed14 = 0xda;
    *(uint8_t*)0x7fff001fed13 = 0x3c;
    *(uint8_t*)0x7fff001fed12 = 0x3d;
    *(uint8_t*)0x7fff001fed11 = 0x15;
    *(uint64_t*)0x7fff001fed10 = v4177;

    // 0x140e12200: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3426;

    // 0x140e1221a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfc23d77b11f5f2b2;

    // 0x140e1224f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4353;

    // 0x140e12330: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4615;

    // 0x140e12350: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4650;

    // 0x140e12369: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4667;

    // 0x140e12382: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4684;

    // 0x140e12394: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4699;

    // 0x140e123a9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4714;

    // 0x140e123e7: and r9d, r14d
    *(bytes<0>*)<sym> = t344;

    // 0x140e123ea: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t345;
    *(uint8_t*)0x7fff001fedf6 = t346;
    *(uint8_t*)0x7fff001fedf5 = t347;
    *(uint8_t*)0x7fff001fedf4 = t348;
    *(uint8_t*)0x7fff001fedf3 = t349;
    *(uint8_t*)0x7fff001fedf2 = t350;
    *(uint8_t*)0x7fff001fedf1 = t351;
    *(uint64_t*)0x7fff001fedf0 = v4774;

    // 0x140e123f8: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t352;
    *(uint8_t*)0x7fff001fed4e = t353;
    *(uint8_t*)0x7fff001fed4d = t354;
    *(uint8_t*)0x7fff001fed4c = t355;
    *(uint8_t*)0x7fff001fed4b = t356;
    *(uint8_t*)0x7fff001fed4a = t357;
    *(uint8_t*)0x7fff001fed49 = t358;
    *(uint64_t*)0x7fff001fed48 = v4803;

    // 0x140e124c8: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e124ee: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x3f;
    *(uint8_t*)0x7fff001fed7e = 0x5c;
    *(uint8_t*)0x7fff001fed7d = 0xbd;
    *(uint8_t*)0x7fff001fed7c = 0x7f;
    *(uint8_t*)0x7fff001fed7b = 0xed;
    *(uint8_t*)0x7fff001fed7a = 0xaf;
    *(uint8_t*)0x7fff001fed79 = 0xdf;
    *(uint64_t*)0x7fff001fed78 = v5090;

    // 0x140e12507: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4771;

    // 0x140e1253d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x65;
    *(uint8_t*)0x7fff001fed86 = 0x8;
    *(uint8_t*)0x7fff001fed85 = 0xe6;
    *(uint8_t*)0x7fff001fed84 = 0x6b;
    *(uint8_t*)0x7fff001fed83 = 0xe2;
    *(uint8_t*)0x7fff001fed82 = 0xa0;
    *(uint8_t*)0x7fff001fed81 = 0xb4;
    *(uint64_t*)0x7fff001fed80 = v5188;

    // 0x140e12554: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5212;

    // 0x140e12587: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xe1;
    *(uint8_t*)0x7fff001fed5e = 0xd4;
    *(uint8_t*)0x7fff001fed5d = 0x49;
    *(uint8_t*)0x7fff001fed5c = 0x84;
    *(uint8_t*)0x7fff001fed5b = 0xe7;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0xfb;
    *(uint64_t*)0x7fff001fed58 = v5283;

    // 0x140e126ad: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5623;

    // 0x140e12716: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5651;

    // 0x140e1272a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t359;
    *(uint8_t*)0x7fff001fede6 = t360;
    *(uint8_t*)0x7fff001fede5 = t361;
    *(uint8_t*)0x7fff001fede4 = t362;
    *(uint8_t*)0x7fff001fede3 = t363;
    *(uint8_t*)0x7fff001fede2 = t364;
    *(uint8_t*)0x7fff001fede1 = t365;
    *(uint64_t*)0x7fff001fede0 = v5799;

    // 0x140e12738: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x71;
    *(uint8_t*)0x7fff001fedae = 0xe2;
    *(uint8_t*)0x7fff001fedad = 0x6b;
    *(uint8_t*)0x7fff001fedac = 0x76;
    *(uint8_t*)0x7fff001fedab = 0xe8;
    *(uint8_t*)0x7fff001fedaa = 0x11;
    *(uint8_t*)0x7fff001feda9 = 0xe1;
    *(uint64_t*)0x7fff001feda8 = v5063;

    // 0x140e127e3: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6041;

    // 0x140e12845: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6176;

    // 0x140e1288c: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140e12897: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e128c7: cmp qword ptr [rbp - 0xa8], r15
    *(bytes<0>*)<sym> = v6176;

    // 0x140e128f3: cmp rsi, r15
    *(bytes<0>*)<sym> = v6218;

    // 0x140e1291d: cmp r14d, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = 0x32efe44c;

    // 0x140e1294e: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12963: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x58512d7;

    // 0x140e12a63: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6919;

    // 0x140e12ab2: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7020;

    // 0x140e12ac1: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t366;
    *(uint8_t*)0x7fff001fee46 = t367;
    *(uint8_t*)0x7fff001fee45 = t368;
    *(uint8_t*)0x7fff001fee44 = t369;
    *(uint8_t*)0x7fff001fee43 = t370;
    *(uint8_t*)0x7fff001fee42 = t371;
    *(uint8_t*)0x7fff001fee41 = t372;
    *(uint64_t*)0x7fff001fee40 = v7035;

    // 0x140e12ac4: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t373;
    *(uint8_t*)0x7fff001fee4e = t374;
    *(uint8_t*)0x7fff001fee4d = t375;
    *(uint8_t*)0x7fff001fee4c = t376;
    *(uint8_t*)0x7fff001fee4b = t377;
    *(uint8_t*)0x7fff001fee4a = t378;
    *(uint8_t*)0x7fff001fee49 = t379;
    *(uint64_t*)0x7fff001fee48 = v6111;

    // 0x140e12ac8: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t380;
    *(uint8_t*)0x7fff001fee76 = t381;
    *(uint8_t*)0x7fff001fee75 = t382;
    *(uint8_t*)0x7fff001fee74 = t383;
    *(uint8_t*)0x7fff001fee73 = t384;
    *(uint8_t*)0x7fff001fee72 = t385;
    *(uint8_t*)0x7fff001fee71 = t386;
    *(uint64_t*)0x7fff001fee70 = v6813;

    // 0x140e12acc: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t387;
    *(uint8_t*)0x7fff001fee8e = t388;
    *(uint8_t*)0x7fff001fee8d = t389;
    *(uint8_t*)0x7fff001fee8c = t390;
    *(uint8_t*)0x7fff001fee8b = t391;
    *(uint8_t*)0x7fff001fee8a = t392;
    *(uint8_t*)0x7fff001fee89 = t393;
    *(uint64_t*)0x7fff001fee88 = v6980;

    // 0x140e12ae2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6794;

    // 0x140e12aed: mov qword ptr [r15 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t394;
    *(uint8_t*)0x7fff001fee96 = t395;
    *(uint8_t*)0x7fff001fee95 = t396;
    *(uint8_t*)0x7fff001fee94 = t397;
    *(uint8_t*)0x7fff001fee93 = t398;
    *(uint8_t*)0x7fff001fee92 = t399;
    *(uint8_t*)0x7fff001fee91 = t400;
    *(uint64_t*)0x7fff001fee90 = v7123;

    // 0x140e12b09: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
    *(uint64_t*)0x7fff001feec8 = v7158;

    // 0x140e12b54: mov qword ptr [r15 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t408;
    *(uint8_t*)0x7fff001feeee = t409;
    *(uint8_t*)0x7fff001feeed = t410;
    *(uint8_t*)0x7fff001feeec = t411;
    *(uint8_t*)0x7fff001feeeb = t412;
    *(uint8_t*)0x7fff001feeea = t413;
    *(uint8_t*)0x7fff001feee9 = t414;
    *(uint64_t*)0x7fff001feee8 = v7239;

    // 0x140e12b66: imul esi, ebx, 0xb44b50ef
    *(bytes<0>*)<sym> = t415;

    // 0x140e12b76: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t416;
    *(uint8_t*)0x7fff001fef36 = t417;
    *(uint8_t*)0x7fff001fef35 = t418;
    *(uint8_t*)0x7fff001fef34 = t419;
    *(uint8_t*)0x7fff001fef33 = t420;
    *(uint8_t*)0x7fff001fef32 = t421;
    *(uint8_t*)0x7fff001fef31 = t422;
    *(uint64_t*)0x7fff001fef30 = v7279;

    // 0x140e12ba1: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
    *(uint64_t*)0x7fff001fee20 = v7318;

    // 0x140e12c10: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t430;
    *(uint8_t*)0x7fff001fee16 = t431;
    *(uint8_t*)0x7fff001fee15 = t432;
    *(uint8_t*)0x7fff001fee14 = t433;
    *(uint8_t*)0x7fff001fee13 = t434;
    *(uint8_t*)0x7fff001fee12 = t435;
    *(uint8_t*)0x7fff001fee11 = t436;
    *(uint64_t*)0x7fff001fee10 = v7425;

    // 0x140e12c60: mov qword ptr [rdx + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t437;
    *(uint8_t*)0x7fff001fef3e = t438;
    *(uint8_t*)0x7fff001fef3d = t439;
    *(uint8_t*)0x7fff001fef3c = t440;
    *(uint8_t*)0x7fff001fef3b = t441;
    *(uint8_t*)0x7fff001fef3a = t442;
    *(uint8_t*)0x7fff001fef39 = t443;
    *(uint64_t*)0x7fff001fef38 = v7512;

    // 0x140e12ca1: mov qword ptr [rdx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
    *(uint64_t*)0x7fff001fef60 = v7601;

    // 0x140e12cc0: mov qword ptr [rdx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t451;
    *(uint8_t*)0x7fff001fef96 = t452;
    *(uint8_t*)0x7fff001fef95 = t453;
    *(uint8_t*)0x7fff001fef94 = t454;
    *(uint8_t*)0x7fff001fef93 = t455;
    *(uint8_t*)0x7fff001fef92 = t456;
    *(uint8_t*)0x7fff001fef91 = t457;
    *(uint64_t*)0x7fff001fef90 = v7636;

    // 0x140e12cdc: mov qword ptr [rdx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t458;
    *(uint8_t*)0x7fff001fef9e = t459;
    *(uint8_t*)0x7fff001fef9d = t460;
    *(uint8_t*)0x7fff001fef9c = t461;
    *(uint8_t*)0x7fff001fef9b = t462;
    *(uint8_t*)0x7fff001fef9a = t463;
    *(uint8_t*)0x7fff001fef99 = t464;
    *(uint64_t*)0x7fff001fef98 = v7671;

    // 0x140e12d33: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v7802;

    // 0x140e12d63: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t472;
    *(uint8_t*)0x7fff001fefde = t473;
    *(uint8_t*)0x7fff001fefdd = t474;
    *(uint8_t*)0x7fff001fefdc = t475;
    *(uint8_t*)0x7fff001fefdb = t476;
    *(uint8_t*)0x7fff001fefda = t477;
    *(uint8_t*)0x7fff001fefd9 = t478;
    *(uint64_t*)0x7fff001fefd8 = v7855;

    // 0x140e12db1: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7929;

    // 0x140e12de9: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7982;

    // 0x1403d86b3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x1403d86b8;

    // 0x1403d86c0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x1403d86c4;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t479;
    *(uint8_t*)0x7fff001feff6 = t480;
    *(uint8_t*)0x7fff001feff5 = t481;
    *(uint8_t*)0x7fff001feff4 = t482;
    *(uint8_t*)0x7fff001feff3 = t483;
    *(uint8_t*)0x7fff001feff2 = t484;
    *(uint8_t*)0x7fff001feff1 = t485;
    *(uint64_t*)0x7fff001feff0 = v8179;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t486;
    *(uint8_t*)0x7fff001fefee = t487;
    *(uint8_t*)0x7fff001fefed = t488;
    *(uint8_t*)0x7fff001fefec = t489;
    *(uint8_t*)0x7fff001fefeb = t490;
    *(uint8_t*)0x7fff001fefea = t491;
    *(uint8_t*)0x7fff001fefe9 = t492;
    *(uint64_t*)0x7fff001fefe8 = v8187;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t493;
    *(uint8_t*)0x7fff001fefe6 = t494;
    *(uint8_t*)0x7fff001fefe5 = t495;
    *(uint8_t*)0x7fff001fefe4 = t496;
    *(uint8_t*)0x7fff001fefe3 = t497;
    *(uint8_t*)0x7fff001fefe2 = t498;
    *(uint8_t*)0x7fff001fefe1 = t499;
    *(uint64_t*)0x7fff001fefe0 = v8219;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t500;
    *(uint8_t*)0x7fff001fefde = t501;
    *(uint8_t*)0x7fff001fefdd = t502;
    *(uint8_t*)0x7fff001fefdc = t503;
    *(uint8_t*)0x7fff001fefdb = t504;
    *(uint8_t*)0x7fff001fefda = t505;
    *(uint8_t*)0x7fff001fefd9 = t506;
    *(uint64_t*)0x7fff001fefd8 = v8217;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff057 = t507;
    *(uint8_t*)0x7fff001ff056 = t508;
    *(uint8_t*)0x7fff001ff055 = t509;
    *(uint8_t*)0x7fff001ff054 = t510;
    *(uint8_t*)0x7fff001ff053 = t511;
    *(uint8_t*)0x7fff001ff052 = t512;
    *(uint8_t*)0x7fff001ff051 = t513;
    *(uint64_t*)0x7fff001ff050 = v8173;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x84c10ded33820f4: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t514;
    *(uint8_t*)0x84c10ded33820f4 = t514;

    // 0x84c10ded33820f6: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t515;
    *(uint8_t*)0x84c10ded33820f4 = t515;

    // 0x84c10ded33820f8: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t516;
    *(uint8_t*)0x84c10ded33820f4 = t516;

    // 0x84c10ded33820fa: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t517;
    *(uint8_t*)0x84c10ded33820f4 = t517;

    // 0x84c10ded33820fc: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t518;
    *(uint8_t*)0x84c10ded33820f4 = t518;

    // 0x84c10ded33820fe: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t519;
    *(uint8_t*)0x84c10ded33820f4 = t519;

    // 0x84c10ded3382100: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t520;
    *(uint8_t*)0x84c10ded33820f4 = t520;

    // 0x84c10ded3382102: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t521;
    *(uint8_t*)0x84c10ded33820f4 = t521;

    // 0x84c10ded3382104: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t522;
    *(uint8_t*)0x84c10ded33820f4 = t522;

    // 0x84c10ded3382106: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t523;
    *(uint8_t*)0x84c10ded33820f4 = t523;

    // 0x84c10ded3382108: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t524;
    *(uint8_t*)0x84c10ded33820f4 = t524;

    // 0x84c10ded338210a: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t525;
    *(uint8_t*)0x84c10ded33820f4 = t525;

    // 0x84c10ded338210c: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t526;
    *(uint8_t*)0x84c10ded33820f4 = t526;

    // 0x84c10ded338210e: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t527;
    *(uint8_t*)0x84c10ded33820f4 = t527;

    // 0x84c10ded3382110: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t528;
    *(uint8_t*)0x84c10ded33820f4 = t528;

    // 0x84c10ded3382112: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t529;
    *(uint8_t*)0x84c10ded33820f4 = t529;

    // 0x84c10ded3382114: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t530;
    *(uint8_t*)0x84c10ded33820f4 = t530;

    // 0x84c10ded3382116: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t531;
    *(uint8_t*)0x84c10ded33820f4 = t531;

    // 0x84c10ded3382118: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t532;
    *(uint8_t*)0x84c10ded33820f4 = t532;

    // 0x84c10ded338211a: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t533;
    *(uint8_t*)0x84c10ded33820f4 = t533;

    // 0x84c10ded338211c: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t534;
    *(uint8_t*)0x84c10ded33820f4 = t534;

    // 0x84c10ded338211e: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t535;
    *(uint8_t*)0x84c10ded33820f4 = t535;

    // 0x84c10ded3382120: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t536;
    *(uint8_t*)0x84c10ded33820f4 = t536;

    // 0x84c10ded3382122: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t537;
    *(uint8_t*)0x84c10ded33820f4 = t537;

    // 0x84c10ded3382124: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t538;
    *(uint8_t*)0x84c10ded33820f4 = t538;

    // 0x84c10ded3382126: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t539;
    *(uint8_t*)0x84c10ded33820f4 = t539;

    // 0x84c10ded3382128: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t540;
    *(uint8_t*)0x84c10ded33820f4 = t540;

    // 0x84c10ded338212a: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t541;
    *(uint8_t*)0x84c10ded33820f4 = t541;

    // 0x84c10ded338212c: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t542;
    *(uint8_t*)0x84c10ded33820f4 = t542;

    // 0x84c10ded338212e: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t543;
    *(uint8_t*)0x84c10ded33820f4 = t543;

    // 0x84c10ded3382130: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t544;
    *(uint8_t*)0x84c10ded33820f4 = t544;

    // 0x84c10ded3382132: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t545;
    *(uint8_t*)0x84c10ded33820f4 = t545;

    // 0x84c10ded3382134: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t546;
    *(uint8_t*)0x84c10ded33820f4 = t546;

    // 0x84c10ded3382136: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t547;
    *(uint8_t*)0x84c10ded33820f4 = t547;

    // 0x84c10ded3382138: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t548;
    *(uint8_t*)0x84c10ded33820f4 = t548;

    // 0x84c10ded338213a: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t549;
    *(uint8_t*)0x84c10ded33820f4 = t549;

    // 0x84c10ded338213c: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t550;
    *(uint8_t*)0x84c10ded33820f4 = t550;

    // 0x84c10ded338213e: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t551;
    *(uint8_t*)0x84c10ded33820f4 = t551;

    // 0x84c10ded3382140: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t552;
    *(uint8_t*)0x84c10ded33820f4 = t552;

    // 0x84c10ded3382142: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t553;
    *(uint8_t*)0x84c10ded33820f4 = t553;

    // 0x84c10ded3382144: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t554;
    *(uint8_t*)0x84c10ded33820f4 = t554;

    // 0x84c10ded3382146: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t555;
    *(uint8_t*)0x84c10ded33820f4 = t555;

    // 0x84c10ded3382148: add byte ptr [rax], al
    *(uint8_t*)0x84c10ded33820f4 = t556;
    *(uint8_t*)0x84c10ded33820f4 = t556;
```
