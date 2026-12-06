# Devirtualized pseudocode — chain driver_14039774b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039774b` |
| seed | `0x1f33b1c4b3d07099` |
| insns_emulated | `3956` |
| expected_insns | `1556` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1244` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1466 |
| raw mem_writes | 6102 |
| stmts after lifting | 2972 |
| constant-only writes before fold | 1568 |
| constant-only writes after fold  | 1568 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 943 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x67
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1246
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
   t10 = (v3692 + v3542)
   t11 = (v3707 + v2782)
   t12 = (v3745 + 0xffffffffffffff40)
   t13 = -(v3707)
   t14 = (v4045 - v2967)
   t15 = (v4876 >> 0x24)
   t16 = (v4865 + 0x4)
   t17 = (v4885 & v4893)
   t18 = zext<?>(v4910)
   t19 = (v4911 << 0x24)
   t20 = (v4919 | v4895)
   t21 = (v4935 - v4926)
   t22 = (v5205 - v5197)
   t23 = (v5207 - v5154)
   t24 = (v5215 - v5193)
   t25 = (v5231 + v5223)
   t26 = (v5249 + v5259)
   t27 = (v6404 ^ v6400)
   t28 = (v6406 * v6400)
   t29 = (v6417 >> 0x3c)
   t30 = (v6426 >> 0x20)
   t31 = (v6428 >> (zext<64>(extract<7:0>(v6419)) & 0x3f))
   t32 = (v6435 ^ v6413)
   t33 = (v6451 ^ v6449)
   t34 = (v6453 * v6449)
   t35 = (v6464 >> 0x3c)
   t36 = (v6473 >> 0x20)
   t37 = (v6475 >> (zext<64>(extract<7:0>(v6466)) & 0x3f))
   t38 = (v6442 * v6400)
   t39 = (v6482 ^ v6460)
   t40 = (v6493 * v6449)
   t41 = (v6489 ^ v6500)
   t42 = (v6513 ^ v6511)
   t43 = (v6515 * v6511)
   t44 = (v6526 >> 0x3c)
   t45 = (v6535 >> 0x20)
   t46 = (v6537 >> (zext<64>(extract<7:0>(v6528)) & 0x3f))
   t47 = (v6551 ^ v6504)
   t48 = (v6544 ^ v6522)
   t49 = (v6560 * v6511)
   t50 = (v6567 ^ v6500)
   t51 = (v6578 ^ v6571)
   t52 = (v6580 | v6553)
   t53 = (v6596 ^ v6594)
   t54 = (v6598 * v6594)
   t55 = (v6609 >> 0x3c)
   t56 = (v6618 >> 0x20)
   t57 = (v6620 >> (zext<64>(extract<7:0>(v6611)) & 0x3f))
   t58 = (v6627 ^ v6605)
   t59 = (v6634 * v6594)
   t60 = (v6641 ^ v6500)
   t61 = (v6652 ^ v6645)
   t62 = concat(extract<63:8>(v6687), (extract<7:0>(v3635) & 0x1))
   t63 = zext<?>(v6697)
   t64 = (v6698 | v6711)
   t65 = (v6752 * v6724)
   t66 = (v6654 | v6587)
   t67 = concat(0x0, ((v6776 == 1) ? 0x1 : 0x0))
   t68 = (v6784 ^ v6782)
   t69 = (v6786 * v6782)
   t70 = (v6797 >> 0x3c)
   t71 = (v6806 >> 0x20)
   t72 = (v6808 >> (zext<64>(extract<7:0>(v6799)) & 0x3f))
   t73 = zext<?>(v6822)
   t74 = (v6815 ^ v6793)
   t75 = (v6841 * v6782)
   t76 = (v6848 ^ v6500)
   t77 = (v6870 - v6742)
   t78 = (v6872 - v6760)
   t79 = (v6888 + v6880)
   t80 = (v6890 * v6823)
   t81 = (v6760 + v6898)
   t82 = (v6902 + v6742)
   t83 = (v6923 - v6915)
   t84 = (v6937 ^ v6933)
   t85 = (v6939 * v6933)
   t86 = (v6950 >> 0x3c)
   t87 = (v6959 >> 0x20)
   t88 = (v6961 >> (zext<64>(extract<7:0>(v6952)) & 0x3f))
   t89 = (v6968 ^ v6946)
   t90 = (v6984 ^ v6982)
   t91 = (v6986 * v6982)
   t92 = (v6997 >> 0x3c)
   t93 = (v7006 >> 0x20)
   t94 = (v7008 >> (zext<64>(extract<7:0>(v6999)) & 0x3f))
   t95 = (v6975 * v6933)
   t96 = (v7015 ^ v6993)
   t97 = (v7026 * v6982)
   t98 = (v7033 ^ v7022)
   t99 = (v7046 ^ v7044)
  t100 = (v7048 * v7044)
  t101 = (v7059 >> 0x3c)
  t102 = (v7068 >> 0x20)
  t103 = (v7070 >> (zext<64>(extract<7:0>(v7061)) & 0x3f))
  t104 = (v7084 ^ v7037)
  t105 = (v7077 ^ v7055)
  t106 = (v7093 * v7044)
  t107 = (v7100 ^ v7022)
  t108 = (v7111 ^ v7104)
  t109 = (v7113 | v7086)
  t110 = (v7129 ^ v7127)
  t111 = (v7131 * v7127)
  t112 = (v7142 >> 0x3c)
  t113 = (v7151 >> 0x20)
  t114 = (v7153 >> (zext<64>(extract<7:0>(v7144)) & 0x3f))
  t115 = (v7160 ^ v7138)
  t116 = (v7167 * v7127)
  t117 = (v7174 ^ v7022)
  t118 = (v7185 ^ v7178)
  t119 = (v7187 | v7120)
  t120 = concat(0x0, ((v7234 == 1) ? 0x1 : 0x0))
  t121 = (v6935 ^ v7238)
  t122 = (v7240 * v7238)
  t123 = (v7251 >> 0x3c)
  t124 = (v7260 >> 0x20)
  t125 = (v7262 >> (zext<64>(extract<7:0>(v7253)) & 0x3f))
  t126 = zext<?>(v7276)
  t127 = (v7269 ^ v7247)
  t128 = (v7295 * v7238)
  t129 = (v7302 ^ v7022)
  t130 = (v7306 - v6742)
  t131 = (v7313 - v6760)
  t132 = (v7321 - v6898)
  t133 = (v7329 - v7218)
  t134 = (v7345 + v7337)
  t135 = (v7363 + v6902)
  t136 = (v7371 + v7218)
  t137 = (v7347 * v7277)
  t138 = (v7379 + v7391)
  t139 = (v7393 + v7387)
  t140 = (v7453 * v7455)
  t141 = (v7489 * v7487)
  t142 = (v7480 + v7491)
  t143 = (v7457 + v7503)
  t144 = (v7515 * v7455)
  t145 = (v7522 - v7503)
  t146 = (v7491 - v7628)
  t147 = (v7590 + v7636)
  t148 = (v7644 + v7621)
  t149 = (v7660 * v7526)
  t150 = (v7662 - v7628)
  t151 = (v7676 + v7636)
  t152 = (v7652 * v7691)
  t153 = (v7666 - v7693)
  t154 = (v7683 - v7693)
  t155 = (v7705 * v7721)
  t156 = (v7713 - v7723)
  t157 = (v7735 + v7727)
  t158 = (v7507 + v7697)
  t159 = (v7528 - v7697)
  t160 = (v7745 + v7723)
  t161 = (v7753 - v7723)
  t162 = (v7761 + v7779)
  t163 = (v7769 - v7779)
  t164 = (v7791 * v7799)
  t165 = (v7801 + v7783)
  t166 = (v7839 - v7837)
  t167 = (v7871 | v7721)
  t168 = (v7896 * v7841)
  t169 = (v7902 - v7837)
  t170 = (v7904 - v7898)
  t171 = (v7912 + v7920)
  t172 = (v7841 - v7898)
  t173 = (v7898 + v7837)
  t174 = (v7938 + v7946)
  t175 = (v7930 - v7946)
  t176 = (v7958 * v7799)
  t177 = (v7966 + v7950)
  t178 = (v8001 | v8005)
  t179 = (v8014 | v7777)
  t180 = (v8034 | v7878)
  t181 = (v8061 | v8043)
  t182 = (v7993 * v8065)
  t183 = (v8072 + v7991)
  t184 = (v8095 - v8097)
  t185 = (v8099 * v8065)
  t186 = (v8149 - v8151)
  t187 = (v8151 + v8187)
  t188 = (v8191 - v8187)
  t189 = (v8153 - v8187)
  t190 = (v8207 * v8003)
  t191 = (v8199 + v8223)
  t192 = (v8215 - v8223)
  t193 = (v8235 * v8063)
  t194 = (v8243 + v8227)
  t195 = (v8281 | v8283)
  t196 = (v8097 + v8283)
  t197 = (v8292 - v8285)
  t198 = (v8107 + v8097)
  t199 = (v8294 & v8325)
  t200 = (v8283 >> 0x24)
  t201 = zext<?>(v8357)
  t202 = zext<?>(v8373)
  t203 = (v8296 & v8325)
  t204 = zext<?>(v8397)
  t205 = (v8398 << 0x24)
  t206 = (v8406 | v8382)
  t207 = (v8420 - v8413)
  t208 = (v7889 * v8422)
  t209 = (v8436 - v8413)
  t210 = (v8443 - v8430)
  t211 = (v8459 + v8451)
  t212 = (v8430 + v8413)
  t213 = (v8422 - v8430)
  t214 = (v8469 + v8479)
  t215 = (v8471 - v8479)
  t216 = (v8491 * v7277)
  t217 = (v8499 + v8483)
  t218 = zext<?>(v8522)
  t219 = (v8527 - v8523)
  t220 = (v8537 + v8523)
  t221 = -(v8541)
  t222 = (v8581 - v8563)
  t223 = (v8571 - v8591)
  t224 = (v8591 + v8563)
  t225 = (v8611 | v8247)
  t226 = (v8595 * v8613)
  t227 = (v8603 + v8631)
  t228 = zext<?>(v8654)
  t229 = zext<?>(v8657)
  t230 = zext<?>(v8666)
  t231 = zext<?>(v8677)
  t232 = (v8675 - v8815)
  t233 = (v8815 + v8827)
  t234 = zext<?>(v9390)
  t235 = zext<?>(v9393)
  t236 = zext<?>(v9400)
  t237 = zext<?>(v9413)
  t238 = zext<?>(v9422)
  t239 = (v9423 - v8842)
  t240 = (v8817 - v8827)
  t241 = (v8842 + v9439)
  t242 = (v9443 - v9439)
  t243 = (v9459 * v8613)
  t244 = (v9507 + v9451)
  t245 = (v9995 - v9971)
  t246 = (v9997 - v9991)
  t247 = (v10051 - v10053)
  t248 = (v10053 + v10076)
  t249 = -(v10080)
  t250 = (v10092 * v10100)
  t251 = (v10143 * v10100)
  t252 = (v10190 * v10100)
  t253 = (v10202 | v10209)
  t254 = (v10218 * v10211)
  t255 = (v10080 + v10102)
  t256 = -(v10102)
  t257 = (v10263 * v10209)
  t258 = (v10271 + v10255)
  t259 = (v10296 * v10298)
  t260 = (v10298 - v10304)
  t261 = (v10314 * v10306)
  t262 = (v10300 - v10304)
  t263 = (v10304 + v10316)
  t264 = (v10320 - v10316)
  t265 = (v10306 - v10316)
  t266 = (v10336 * v10352)
  t267 = (v10328 + v10354)
  t268 = (v10344 - v10354)
  t269 = (v10366 * v10374)
  t270 = (v10376 + v10358)
  t271 = (v10108 - v10401)
  t272 = (v10419 - v10151)
  t273 = (v10443 * v10352)
  t274 = (v10435 - v10445)
  t275 = (v10427 + v10445)
  t276 = (v10409 - v10445)
  t277 = (v10461 + v10457)
  t278 = (v10485 - v10457)
  t279 = (v10487 * v7277)
  t280 = (v10495 + v10477)
  t281 = (v10532 + v6852)
  t282 = (v10576 + v10568)
  t283 = (v10578 * v10352)
  t284 = (v10670 - v10198)
  t285 = (v10680 + v10672)
  t286 = (v10682 + 0xabe83)
  t287 = (v10690 * v10352)
  t288 = (v10672 - v10698)
  t289 = (v10712 + v10710)
  t290 = (v10714 * v10374)
  t291 = (v10734 + v10198)
  t292 = (v10742 + v10698)
  t293 = (v10750 + v10722)
  t294 = (v10766 + v10758)
  t295 = (v10768 + v7401)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2050)
  t304 = extract<55:48>(v2050)
  t305 = extract<47:40>(v2050)
  t306 = extract<39:32>(v2050)
  t307 = extract<31:24>(v2050)
  t308 = extract<23:16>(v2050)
  t309 = extract<15:8>(v2050)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2056)
  t325 = extract<55:48>(v2056)
  t326 = extract<47:40>(v2056)
  t327 = extract<39:32>(v2056)
  t328 = extract<31:24>(v2056)
  t329 = extract<23:16>(v2056)
  t330 = extract<15:8>(v2056)
  t331 = extract<63:56>(v2051)
  t332 = extract<55:48>(v2051)
  t333 = extract<47:40>(v2051)
  t334 = extract<39:32>(v2051)
  t335 = extract<31:24>(v2051)
  t336 = extract<23:16>(v2051)
  t337 = extract<15:8>(v2051)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2055)
  t346 = extract<55:48>(v2055)
  t347 = extract<47:40>(v2055)
  t348 = extract<39:32>(v2055)
  t349 = extract<31:24>(v2055)
  t350 = extract<23:16>(v2055)
  t351 = extract<15:8>(v2055)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2403)
  t360 = extract<55:48>(v2403)
  t361 = extract<47:40>(v2403)
  t362 = extract<39:32>(v2403)
  t363 = extract<31:24>(v2403)
  t364 = extract<23:16>(v2403)
  t365 = extract<15:8>(v2403)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2049)
  t374 = extract<55:48>(v2049)
  t375 = extract<47:40>(v2049)
  t376 = extract<39:32>(v2049)
  t377 = extract<31:24>(v2049)
  t378 = extract<23:16>(v2049)
  t379 = extract<15:8>(v2049)
  t380 = extract<63:56>(v2805)
  t381 = extract<55:48>(v2805)
  t382 = extract<47:40>(v2805)
  t383 = extract<39:32>(v2805)
  t384 = extract<31:24>(v2805)
  t385 = extract<23:16>(v2805)
  t386 = extract<15:8>(v2805)
  t387 = extract<63:56>(v2818)
  t388 = extract<55:48>(v2818)
  t389 = extract<47:40>(v2818)
  t390 = extract<39:32>(v2818)
  t391 = extract<31:24>(v2818)
  t392 = extract<23:16>(v2818)
  t393 = extract<15:8>(v2818)
  t394 = extract<63:56>(v2967)
  t395 = extract<55:48>(v2967)
  t396 = extract<47:40>(v2967)
  t397 = extract<39:32>(v2967)
  t398 = extract<31:24>(v2967)
  t399 = extract<23:16>(v2967)
  t400 = extract<15:8>(v2967)
  t401 = extract<63:56>(v2980)
  t402 = extract<55:48>(v2980)
  t403 = extract<47:40>(v2980)
  t404 = extract<39:32>(v2980)
  t405 = extract<31:24>(v2980)
  t406 = extract<23:16>(v2980)
  t407 = extract<15:8>(v2980)
  t408 = extract<63:56>(v3006)
  t409 = extract<55:48>(v3006)
  t410 = extract<47:40>(v3006)
  t411 = extract<39:32>(v3006)
  t412 = extract<31:24>(v3006)
  t413 = extract<23:16>(v3006)
  t414 = extract<15:8>(v3006)
  t415 = extract<63:56>(v3032)
  t416 = extract<55:48>(v3032)
  t417 = extract<47:40>(v3032)
  t418 = extract<39:32>(v3032)
  t419 = extract<31:24>(v3032)
  t420 = extract<23:16>(v3032)
  t421 = extract<15:8>(v3032)
  t422 = extract<63:56>(v3047)
  t423 = extract<55:48>(v3047)
  t424 = extract<47:40>(v3047)
  t425 = extract<39:32>(v3047)
  t426 = extract<31:24>(v3047)
  t427 = extract<23:16>(v3047)
  t428 = extract<15:8>(v3047)
  t429 = extract<63:56>(v3060)
  t430 = extract<55:48>(v3060)
  t431 = extract<47:40>(v3060)
  t432 = extract<39:32>(v3060)
  t433 = extract<31:24>(v3060)
  t434 = extract<23:16>(v3060)
  t435 = extract<15:8>(v3060)
  t436 = extract<63:56>(v3073)
  t437 = extract<55:48>(v3073)
  t438 = extract<47:40>(v3073)
  t439 = extract<39:32>(v3073)
  t440 = extract<31:24>(v3073)
  t441 = extract<23:16>(v3073)
  t442 = extract<15:8>(v3073)
  t443 = extract<63:56>(v3086)
  t444 = extract<55:48>(v3086)
  t445 = extract<47:40>(v3086)
  t446 = extract<39:32>(v3086)
  t447 = extract<31:24>(v3086)
  t448 = extract<23:16>(v3086)
  t449 = extract<15:8>(v3086)
  t450 = extract<31:0>(v2980)
  t451 = (v3632 >> 0x1f)
  t452 = extract<63:56>(v3636)
  t453 = extract<55:48>(v3636)
  t454 = extract<47:40>(v3636)
  t455 = extract<39:32>(v3636)
  t456 = extract<31:24>(v3635)
  t457 = extract<23:16>(v3635)
  t458 = extract<15:8>(v3635)
  t459 = extract<63:56>(v4077)
  t460 = extract<55:48>(v4077)
  t461 = extract<47:40>(v4077)
  t462 = extract<39:32>(v4077)
  t463 = extract<31:24>(v4077)
  t464 = extract<23:16>(v4077)
  t465 = extract<15:8>(v4077)
  t466 = (v4895 - 0x4)
  t467 = (extract<31:0>(v4878) + zext<?>(v4904))
  t468 = (extract<7:0>(v3635) & 0x1)
  t469 = zext<?>(v6696)
  t470 = extract<63:56>(v6698)
  t471 = extract<55:48>(v6698)
  t472 = extract<47:40>(v6698)
  t473 = extract<39:32>(v6698)
  t474 = extract<31:24>(v6697)
  t475 = extract<23:16>(v6697)
  t476 = extract<15:8>(v6697)
  t477 = extract<63:56>(v6724)
  t478 = extract<55:48>(v6724)
  t479 = extract<47:40>(v6724)
  t480 = extract<39:32>(v6724)
  t481 = extract<31:24>(v6724)
  t482 = extract<23:16>(v6724)
  t483 = extract<15:8>(v6724)
  t484 = (extract<31:0>(v6780) & 0x1)
  t485 = extract<63:56>(v6823)
  t486 = extract<55:48>(v6823)
  t487 = extract<47:40>(v6823)
  t488 = extract<39:32>(v6823)
  t489 = extract<31:24>(v6822)
  t490 = extract<23:16>(v6822)
  t491 = extract<15:8>(v6822)
  t492 = extract<63:56>(v6852)
  t493 = extract<55:48>(v6852)
  t494 = extract<47:40>(v6852)
  t495 = extract<39:32>(v6852)
  t496 = extract<31:24>(v6852)
  t497 = extract<23:16>(v6852)
  t498 = extract<15:8>(v6852)
  t499 = extract<63:56>(v6902)
  t500 = extract<55:48>(v6902)
  t501 = extract<47:40>(v6902)
  t502 = extract<39:32>(v6902)
  t503 = extract<31:24>(v6902)
  t504 = extract<23:16>(v6902)
  t505 = extract<15:8>(v6902)
  t506 = (extract<31:0>(v7236) & 0x1)
  t507 = extract<63:56>(v7277)
  t508 = extract<55:48>(v7277)
  t509 = extract<47:40>(v7277)
  t510 = extract<39:32>(v7277)
  t511 = extract<31:24>(v7276)
  t512 = extract<23:16>(v7276)
  t513 = extract<15:8>(v7276)
  t514 = extract<63:56>(v7401)
  t515 = extract<55:48>(v7401)
  t516 = extract<47:40>(v7401)
  t517 = extract<39:32>(v7401)
  t518 = extract<31:24>(v7401)
  t519 = extract<23:16>(v7401)
  t520 = extract<15:8>(v7401)
  t521 = extract<63:56>(v7805)
  t522 = extract<55:48>(v7805)
  t523 = extract<47:40>(v7805)
  t524 = extract<39:32>(v7805)
  t525 = extract<31:24>(v7805)
  t526 = extract<23:16>(v7805)
  t527 = extract<15:8>(v7805)
  t528 = extract<63:56>(v7970)
  t529 = extract<55:48>(v7970)
  t530 = extract<47:40>(v7970)
  t531 = extract<39:32>(v7970)
  t532 = extract<31:24>(v7970)
  t533 = extract<23:16>(v7970)
  t534 = extract<15:8>(v7970)
  t535 = extract<63:56>(v8016)
  t536 = extract<55:48>(v8016)
  t537 = extract<47:40>(v8016)
  t538 = extract<39:32>(v8016)
  t539 = extract<31:24>(v8016)
  t540 = extract<23:16>(v8016)
  t541 = extract<15:8>(v8016)
  t542 = extract<63:56>(v8043)
  t543 = extract<55:48>(v8043)
  t544 = extract<47:40>(v8043)
  t545 = extract<39:32>(v8043)
  t546 = extract<31:24>(v8043)
  t547 = extract<23:16>(v8043)
  t548 = extract<15:8>(v8043)
  t549 = extract<63:56>(v8076)
  t550 = extract<55:48>(v8076)
  t551 = extract<47:40>(v8076)
  t552 = extract<39:32>(v8076)
  t553 = extract<31:24>(v8076)
  t554 = extract<23:16>(v8076)
  t555 = extract<15:8>(v8076)
  t556 = extract<63:56>(v8063)
  t557 = extract<55:48>(v8063)
  t558 = extract<47:40>(v8063)
  t559 = extract<39:32>(v8063)
  t560 = extract<31:24>(v8063)
  t561 = extract<23:16>(v8063)
  t562 = extract<15:8>(v8063)
  t563 = extract<63:56>(v8260)
  t564 = extract<55:48>(v8260)
  t565 = extract<47:40>(v8260)
  t566 = extract<39:32>(v8260)
  t567 = extract<31:24>(v8260)
  t568 = extract<23:16>(v8260)
  t569 = extract<15:8>(v8260)
  t570 = extract<63:56>(v8304)
  t571 = extract<55:48>(v8304)
  t572 = extract<47:40>(v8304)
  t573 = extract<39:32>(v8304)
  t574 = extract<31:24>(v8304)
  t575 = extract<23:16>(v8304)
  t576 = extract<15:8>(v8304)
  t577 = (0x5d12d7d | extract<31:0>(v8341))
  t578 = (v8334 - v8327)
  t579 = ((0x5d12d7d + extract<31:0>(v8341)) + zext<?>(v8367))
  t580 = (v8334 - v8382)
  t581 = (v8373 - (v8357 + zext<?>(v8391)))
  t582 = extract<63:56>(v8503)
  t583 = extract<55:48>(v8503)
  t584 = extract<47:40>(v8503)
  t585 = extract<39:32>(v8503)
  t586 = extract<31:24>(v8503)
  t587 = extract<23:16>(v8503)
  t588 = extract<15:8>(v8503)
  t589 = (extract<31:0>(v3073) * 0x370c9617)
  t590 = extract<63:56>(v8613)
  t591 = extract<55:48>(v8613)
  t592 = extract<47:40>(v8613)
  t593 = extract<39:32>(v8613)
  t594 = extract<31:24>(v8613)
  t595 = extract<23:16>(v8613)
  t596 = extract<15:8>(v8613)
  t597 = extract<31:0>((v8652 + v8645))
  t598 = (0xdce7a292 + extract<31:0>(v8652))
  t599 = (v8657 + 0xb4ec154c)
  t600 = (extract<31:0>(v8652) - v8666)
  t601 = extract<63:56>(v8678)
  t602 = extract<55:48>(v8678)
  t603 = extract<47:40>(v8678)
  t604 = extract<39:32>(v8678)
  t605 = extract<31:24>(v8677)
  t606 = extract<23:16>(v8677)
  t607 = extract<15:8>(v8677)
  t608 = extract<63:56>(v8827)
  t609 = extract<55:48>(v8827)
  t610 = extract<47:40>(v8827)
  t611 = extract<39:32>(v8827)
  t612 = extract<31:24>(v8827)
  t613 = extract<23:16>(v8827)
  t614 = extract<15:8>(v8827)
  t615 = extract<31:0>((0xffffffffb4ec154c + (v9155 + v8655)))
  t616 = extract<31:0>((0xffffffffb4ec155c + (v9155 + v8655)))
  t617 = (v9390 - v9393)
  t618 = (v9390 + v9400)
  t619 = (v9413 + 0x10)
  t620 = extract<63:56>(v9755)
  t621 = extract<55:48>(v9755)
  t622 = extract<47:40>(v9755)
  t623 = extract<39:32>(v9755)
  t624 = extract<31:24>(v9755)
  t625 = extract<23:16>(v9755)
  t626 = extract<15:8>(v9755)
  t627 = extract<63:56>(v9768)
  t628 = extract<55:48>(v9768)
  t629 = extract<47:40>(v9768)
  t630 = extract<39:32>(v9768)
  t631 = extract<31:24>(v9768)
  t632 = extract<23:16>(v9768)
  t633 = extract<15:8>(v9768)
  t634 = extract<63:56>(v9781)
  t635 = extract<55:48>(v9781)
  t636 = extract<47:40>(v9781)
  t637 = extract<39:32>(v9781)
  t638 = extract<31:24>(v9781)
  t639 = extract<23:16>(v9781)
  t640 = extract<15:8>(v9781)
  t641 = extract<63:56>(v9794)
  t642 = extract<55:48>(v9794)
  t643 = extract<47:40>(v9794)
  t644 = extract<39:32>(v9794)
  t645 = extract<31:24>(v9794)
  t646 = extract<23:16>(v9794)
  t647 = extract<15:8>(v9794)
  t648 = extract<63:56>(v9807)
  t649 = extract<55:48>(v9807)
  t650 = extract<47:40>(v9807)
  t651 = extract<39:32>(v9807)
  t652 = extract<31:24>(v9807)
  t653 = extract<23:16>(v9807)
  t654 = extract<15:8>(v9807)
  t655 = extract<63:56>(v9820)
  t656 = extract<55:48>(v9820)
  t657 = extract<47:40>(v9820)
  t658 = extract<39:32>(v9820)
  t659 = extract<31:24>(v9820)
  t660 = extract<23:16>(v9820)
  t661 = extract<15:8>(v9820)
  t662 = extract<63:56>(v9833)
  t663 = extract<55:48>(v9833)
  t664 = extract<47:40>(v9833)
  t665 = extract<39:32>(v9833)
  t666 = extract<31:24>(v9833)
  t667 = extract<23:16>(v9833)
  t668 = extract<15:8>(v9833)
  t669 = extract<63:56>(v8635)
  t670 = extract<55:48>(v8635)
  t671 = extract<47:40>(v8635)
  t672 = extract<39:32>(v8635)
  t673 = extract<31:24>(v8635)
  t674 = extract<23:16>(v8635)
  t675 = extract<15:8>(v8635)
  t676 = extract<63:56>(v9511)
  t677 = extract<55:48>(v9511)
  t678 = extract<47:40>(v9511)
  t679 = extract<39:32>(v9511)
  t680 = extract<31:24>(v9511)
  t681 = extract<23:16>(v9511)
  t682 = extract<15:8>(v9511)
  t683 = extract<63:56>(v10018)
  t684 = extract<55:48>(v10018)
  t685 = extract<47:40>(v10018)
  t686 = extract<39:32>(v10018)
  t687 = extract<31:24>(v10018)
  t688 = extract<23:16>(v10018)
  t689 = extract<15:8>(v10018)
  t690 = extract<63:56>(v10055)
  t691 = extract<55:48>(v10055)
  t692 = extract<47:40>(v10055)
  t693 = extract<39:32>(v10055)
  t694 = extract<31:24>(v10055)
  t695 = extract<23:16>(v10055)
  t696 = extract<15:8>(v10055)
  t697 = extract<63:56>(v10224)
  t698 = extract<55:48>(v10224)
  t699 = extract<47:40>(v10224)
  t700 = extract<39:32>(v10224)
  t701 = extract<31:24>(v10224)
  t702 = extract<23:16>(v10224)
  t703 = extract<15:8>(v10224)
  t704 = extract<63:56>(v10275)
  t705 = extract<55:48>(v10275)
  t706 = extract<47:40>(v10275)
  t707 = extract<39:32>(v10275)
  t708 = extract<31:24>(v10275)
  t709 = extract<23:16>(v10275)
  t710 = extract<15:8>(v10275)
  t711 = extract<63:56>(v10380)
  t712 = extract<55:48>(v10380)
  t713 = extract<47:40>(v10380)
  t714 = extract<39:32>(v10380)
  t715 = extract<31:24>(v10380)
  t716 = extract<23:16>(v10380)
  t717 = extract<15:8>(v10380)
  t718 = extract<63:56>(v10499)
  t719 = extract<55:48>(v10499)
  t720 = extract<47:40>(v10499)
  t721 = extract<39:32>(v10499)
  t722 = extract<31:24>(v10499)
  t723 = extract<23:16>(v10499)
  t724 = extract<15:8>(v10499)
  t725 = extract<63:56>(v10590)
  t726 = extract<55:48>(v10590)
  t727 = extract<47:40>(v10590)
  t728 = extract<39:32>(v10590)
  t729 = extract<31:24>(v10590)
  t730 = extract<23:16>(v10590)
  t731 = extract<15:8>(v10590)
  t732 = extract<7:0>(v10842)
  t733 = (0x2 * extract<7:0>(v10842))
  t734 = (0x3 * extract<7:0>(v10842))
  t735 = (0x4 * extract<7:0>(v10842))
  t736 = (0x5 * extract<7:0>(v10842))
  t737 = (0x6 * extract<7:0>(v10842))
  t738 = (0x7 * extract<7:0>(v10842))
  t739 = (0x8 * extract<7:0>(v10842))
  t740 = (0x9 * extract<7:0>(v10842))
  t741 = (0xa * extract<7:0>(v10842))
  t742 = (0xb * extract<7:0>(v10842))
  t743 = (0xc * extract<7:0>(v10842))
  t744 = (0xd * extract<7:0>(v10842))
  t745 = (0xe * extract<7:0>(v10842))
  t746 = (0xf * extract<7:0>(v10842))
  t747 = (0x10 * extract<7:0>(v10842))
  t748 = (0x11 * extract<7:0>(v10842))
  t749 = (0x12 * extract<7:0>(v10842))
  t750 = (0x13 * extract<7:0>(v10842))
  t751 = (0x14 * extract<7:0>(v10842))
  t752 = (0x15 * extract<7:0>(v10842))
  t753 = (0x16 * extract<7:0>(v10842))
  t754 = (0x17 * extract<7:0>(v10842))
  t755 = (0x18 * extract<7:0>(v10842))
  t756 = (0x19 * extract<7:0>(v10842))
  t757 = (0x1a * extract<7:0>(v10842))
  t758 = (0x1b * extract<7:0>(v10842))
  t759 = (0x1c * extract<7:0>(v10842))
  t760 = (0x1d * extract<7:0>(v10842))
  t761 = (0x1e * extract<7:0>(v10842))
  t762 = (0x1f * extract<7:0>(v10842))
  t763 = (0x20 * extract<7:0>(v10842))
  t764 = (0x21 * extract<7:0>(v10842))
  t765 = (0x22 * extract<7:0>(v10842))
  t766 = (0x23 * extract<7:0>(v10842))
  t767 = (0x24 * extract<7:0>(v10842))
  t768 = (0x25 * extract<7:0>(v10842))
  t769 = (0x26 * extract<7:0>(v10842))
  t770 = (0x27 * extract<7:0>(v10842))
  t771 = (0x28 * extract<7:0>(v10842))
  t772 = (0x29 * extract<7:0>(v10842))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14000b15a: mov rax, qword ptr [r12]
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

    // 0x141c7c980: imul rsi, r15
    rsi = v3684;

    // 0x141c7c988: add rsi, rcx
    rsi = t10;

    // 0x141c7c9a1: lea rax, [rsi + rbp]
    rax = t11;

    // 0x141c7c9a5: add rax, -0xc0
    rax = t12;

    // 0x141c7c9ab: neg rsi
    rsi = t13;

    // 0x141c7c9ae: imul rsi, rcx
    rsi = v3755;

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
    rcx = t14;

    // 0x141c7cab6: imul rcx, rax
    rcx = v4047;

    // 0x141c7caff: or rax, rsi
    rax = v3974;

    // 0x141c7cb06: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3767;

    // 0x141c7cb1d: mov rbx, rdx
    rbx = v4186;

    // 0x141c7cb27: mov rcx, rbx
    rcx = v4204;

    // 0x141c7cb35: mov r12, rbx
    r12 = v4204;

    // 0x141c7cb49: mov rax, rdx
    rax = v4186;

    // 0x141c7cb53: mov rcx, rax
    rcx = v4255;

    // 0x141c7cb5a: mov r15, rax
    r15 = v4255;

    // 0x141c7cb8f: mov rdi, rdx
    rdi = v4186;

    // 0x141c7cb99: mov rcx, rdi
    rcx = v4336;

    // 0x141c7cba0: mov rbx, rdi
    rbx = v4336;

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
    rax = t15;

    // 0x141c7cd46: add rcx, 4
    rcx = t16;

    // 0x141c7cd54: and rcx, rdx
    rcx = t17;

    // 0x141c7cd5b: adc eax, 0
    rax = t18;

    // 0x141c7cd5e: shl rax, 0x24
    rax = t19;

    // 0x141c7cd62: or rax, rcx
    rax = t20;

    // 0x141c7cd6c: mov rcx, r12
    rcx = v4933;

    // 0x141c7cd6f: sub rcx, rax
    rcx = t21;

    // 0x141c7cd72: imul rcx, qword ptr [rbp - 8]
    rcx = v4937;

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

    // 0x141c7cdee: imul rdx, rbx
    rdx = v5057;

    // 0x141c7ce37: imul rcx, r14
    rcx = v5146;

    // 0x141c7ce5b: imul rsi, rbx
    rsi = v5185;

    // 0x141c7ce62: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3073;

    // 0x141c7ce66: sub rdx, rax
    rdx = t22;

    // 0x141c7ce69: sub rdx, rcx
    rdx = t23;

    // 0x141c7ce6c: sub rdx, rsi
    rdx = t24;

    // 0x141c7ce79: add rdi, rdx
    rdi = t25;

    // 0x141c7ce82: mov r9, qword ptr [rbp - 0x20]
    r9 = v3732;

    // 0x141c7ce86: imul rdi, r9
    rdi = v5233;

    // 0x141c7ce8a: add rax, rdi
    rax = t26;

    // 0x141c7ceaf: mov r15, qword ptr [rbp - 0x88]
    r15 = v3613;

    // 0x141c7cec6: imul rcx, r14
    rcx = v5307;

    // 0x141c7ceea: mov rax, r12
    rax = v4933;

    // 0x141c7cf07: imul rdx, rbx
    rdx = v5346;

    // 0x141c7cf42: imul rdx, rbx
    rdx = v5459;

    // 0x141c7cf4c: mov rcx, rdi
    rcx = v5273;

    // 0x141c7cf6c: mov r10, rcx
    r10 = v5509;

    // 0x141c7cf6f: imul rsi, r9
    rsi = v5499;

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

    // 0x141c7cf9c: shr rdx, cl
    rdx = v5553;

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

    // 0x141c7d03d: shr r10, cl
    r10 = v5749;

    // 0x141c7d06e: mov rax, r15
    rax = v5423;

    // 0x141c7d074: imul rax, r12
    rax = v5803;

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
    rdx = t27;

    // 0x141c7d273: imul rdx, rsi
    rdx = t28;

    // 0x141c7d277: mov rcx, rdx
    rcx = v6413;

    // 0x141c7d27a: shr rcx, 0x3c
    rcx = t29;

    // 0x141c7d27e: mov rax, rdx
    rax = v6413;

    // 0x141c7d281: shr rax, 0x20
    rax = t30;

    // 0x141c7d285: shr rax, cl
    rax = t31;

    // 0x141c7d288: xor rax, rdx
    rax = t32;

    // 0x141c7d295: mov r8, r11
    r8 = v6402;

    // 0x141c7d298: xor r8, rdi
    r8 = t33;

    // 0x141c7d29b: imul r8, rdi
    r8 = t34;

    // 0x141c7d29f: mov rcx, r8
    rcx = v6460;

    // 0x141c7d2a2: shr rcx, 0x3c
    rcx = t35;

    // 0x141c7d2a6: mov rdx, r8
    rdx = v6460;

    // 0x141c7d2a9: shr rdx, 0x20
    rdx = t36;

    // 0x141c7d2ad: shr rdx, cl
    rdx = t37;

    // 0x141c7d2b0: imul rax, rsi
    rax = t38;

    // 0x141c7d2b4: xor rdx, r8
    rdx = t39;

    // 0x141c7d2b7: imul rdx, rdi
    rdx = t40;

    // 0x141c7d2bb: xor rax, rdx
    rax = t41;

    // 0x141c7d2c8: mov rdi, r11
    rdi = v6402;

    // 0x141c7d2cb: xor rdi, rsi
    rdi = t42;

    // 0x141c7d2ce: imul rdi, rsi
    rdi = t43;

    // 0x141c7d2d2: mov rcx, rdi
    rcx = v6522;

    // 0x141c7d2d5: shr rcx, 0x3c
    rcx = t44;

    // 0x141c7d2d9: mov r8, rdi
    r8 = v6522;

    // 0x141c7d2dc: shr r8, 0x20
    r8 = t45;

    // 0x141c7d2e0: shr r8, cl
    r8 = t46;

    // 0x141c7d2ed: xor rcx, rax
    rcx = t47;

    // 0x141c7d2f0: xor r8, rdi
    r8 = t48;

    // 0x141c7d2f3: imul r8, rsi
    r8 = t49;

    // 0x141c7d2f7: xor r8, rdx
    r8 = t50;

    // 0x141c7d304: xor rax, r8
    rax = t51;

    // 0x141c7d307: or rax, rcx
    rax = t52;

    // 0x141c7d314: mov rdi, r11
    rdi = v6402;

    // 0x141c7d317: xor rdi, rsi
    rdi = t53;

    // 0x141c7d31a: imul rdi, rsi
    rdi = t54;

    // 0x141c7d31e: mov rcx, rdi
    rcx = v6605;

    // 0x141c7d321: shr rcx, 0x3c
    rcx = t55;

    // 0x141c7d325: mov r8, rdi
    r8 = v6605;

    // 0x141c7d328: shr r8, 0x20
    r8 = t56;

    // 0x141c7d32c: shr r8, cl
    r8 = t57;

    // 0x141c7d32f: xor r8, rdi
    r8 = t58;

    // 0x141c7d332: imul r8, rsi
    r8 = t59;

    // 0x141c7d336: xor r8, rdx
    r8 = t60;

    // 0x141c7d343: xor rcx, r8
    rcx = t61;

    // 0x141c7d34e: mov r8, rbx
    r8 = v5081;

    // 0x141c7d351: mov r12, r10
    r12 = v6121;

    // 0x141c7d357: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3636;

    // 0x141c7d35b: and sil, r8b
    rsi = t62;

    // 0x141c7d35e: movzx esi, sil
    rsi = t63;

    // 0x141c7d370: or rsi, rdi
    rsi = t64;

    // 0x141c7d37a: add r15, r9
    r15 = v6370;

    // 0x141c7d38a: imul r10, rsi
    r10 = t65;

    // 0x141c7d390: or rcx, rax
    rcx = t66;

    // 0x141c7d393: sete sil
    rsi = t67;

    // 0x141c7d397: mov rbx, rsi
    rbx = v6778;

    // 0x141c7d3a4: mov rdi, r11
    rdi = v6402;

    // 0x141c7d3a7: xor rdi, rax
    rdi = t68;

    // 0x141c7d3aa: imul rdi, rax
    rdi = t69;

    // 0x141c7d3ae: mov rcx, rdi
    rcx = v6793;

    // 0x141c7d3b1: shr rcx, 0x3c
    rcx = t70;

    // 0x141c7d3b5: mov rsi, rdi
    rsi = v6793;

    // 0x141c7d3b8: shr rsi, 0x20
    rsi = t71;

    // 0x141c7d3bc: shr rsi, cl
    rsi = t72;

    // 0x141c7d3bf: and ebx, r8d
    rbx = t73;

    // 0x141c7d3c9: xor rsi, rdi
    rsi = t74;

    // 0x141c7d3cc: imul rsi, rax
    rsi = t75;

    // 0x141c7d3d0: xor rsi, rdx
    rsi = t76;

    // 0x141c7d3da: mov rax, rsi
    rax = v6852;

    // 0x141c7d3dd: sub rax, r15
    rax = t77;

    // 0x141c7d3e0: sub rax, r10
    rax = t78;

    // 0x141c7d3ed: add r9, rax
    r9 = t79;

    // 0x141c7d3f0: imul r9, rbx
    r9 = t80;

    // 0x141c7d3f4: lea rax, [r10 + r9]
    rax = t81;

    // 0x141c7d3fc: add rax, r15
    rax = t82;

    // 0x141c7d409: sub r13, rax
    r13 = t83;

    // 0x141c7d416: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2967;

    // 0x141c7d41a: mov r11, rsi
    r11 = v6935;

    // 0x141c7d41d: xor r11, rdi
    r11 = t84;

    // 0x141c7d420: imul r11, rdi
    r11 = t85;

    // 0x141c7d424: mov rcx, r11
    rcx = v6946;

    // 0x141c7d427: shr rcx, 0x3c
    rcx = t86;

    // 0x141c7d42b: mov rdx, r11
    rdx = v6946;

    // 0x141c7d42e: shr rdx, 0x20
    rdx = t87;

    // 0x141c7d432: shr rdx, cl
    rdx = t88;

    // 0x141c7d435: xor rdx, r11
    rdx = t89;

    // 0x141c7d442: mov rax, rsi
    rax = v6935;

    // 0x141c7d445: xor rax, rbx
    rax = t90;

    // 0x141c7d448: imul rax, rbx
    rax = t91;

    // 0x141c7d44c: mov rcx, rax
    rcx = v6993;

    // 0x141c7d44f: shr rcx, 0x3c
    rcx = t92;

    // 0x141c7d453: mov r11, rax
    r11 = v6993;

    // 0x141c7d456: shr r11, 0x20
    r11 = t93;

    // 0x141c7d45a: shr r11, cl
    r11 = t94;

    // 0x141c7d45d: imul rdx, rdi
    rdx = t95;

    // 0x141c7d461: xor r11, rax
    r11 = t96;

    // 0x141c7d464: imul r11, rbx
    r11 = t97;

    // 0x141c7d468: xor r11, rdx
    r11 = t98;

    // 0x141c7d475: mov rdi, rsi
    rdi = v6935;

    // 0x141c7d478: xor rdi, rax
    rdi = t99;

    // 0x141c7d47b: imul rdi, rax
    rdi = t100;

    // 0x141c7d47f: mov rcx, rdi
    rcx = v7055;

    // 0x141c7d482: shr rcx, 0x3c
    rcx = t101;

    // 0x141c7d486: mov rbx, rdi
    rbx = v7055;

    // 0x141c7d489: shr rbx, 0x20
    rbx = t102;

    // 0x141c7d48d: shr rbx, cl
    rbx = t103;

    // 0x141c7d49a: xor rcx, r11
    rcx = t104;

    // 0x141c7d49d: xor rbx, rdi
    rbx = t105;

    // 0x141c7d4a0: imul rbx, rax
    rbx = t106;

    // 0x141c7d4a4: xor rbx, rdx
    rbx = t107;

    // 0x141c7d4b1: xor r11, rbx
    r11 = t108;

    // 0x141c7d4b4: or r11, rcx
    r11 = t109;

    // 0x141c7d4c1: mov rdi, rsi
    rdi = v6935;

    // 0x141c7d4c4: xor rdi, rax
    rdi = t110;

    // 0x141c7d4c7: imul rdi, rax
    rdi = t111;

    // 0x141c7d4cb: mov rcx, rdi
    rcx = v7138;

    // 0x141c7d4ce: shr rcx, 0x3c
    rcx = t112;

    // 0x141c7d4d2: mov rbx, rdi
    rbx = v7138;

    // 0x141c7d4d5: shr rbx, 0x20
    rbx = t113;

    // 0x141c7d4d9: shr rbx, cl
    rbx = t114;

    // 0x141c7d4dc: xor rbx, rdi
    rbx = t115;

    // 0x141c7d4df: imul rbx, rax
    rbx = t116;

    // 0x141c7d4e3: xor rbx, rdx
    rbx = t117;

    // 0x141c7d4f0: xor rax, rbx
    rax = t118;

    // 0x141c7d4f3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3732;

    // 0x141c7d503: imul r13, rcx
    r13 = v6925;

    // 0x141c7d50a: or rax, r11
    rax = t119;

    // 0x141c7d50d: sete r8b
    r8 = t120;

    // 0x141c7d51b: xor rsi, rax
    rsi = t121;

    // 0x141c7d51e: imul rsi, rax
    rsi = t122;

    // 0x141c7d522: mov rcx, rsi
    rcx = v7247;

    // 0x141c7d525: shr rcx, 0x3c
    rcx = t123;

    // 0x141c7d529: mov r11, rsi
    r11 = v7247;

    // 0x141c7d52c: shr r11, 0x20
    r11 = t124;

    // 0x141c7d530: shr r11, cl
    r11 = t125;

    // 0x141c7d533: and r8d, ebx
    r8 = t126;

    // 0x141c7d53a: xor r11, rsi
    r11 = t127;

    // 0x141c7d53d: imul r11, rax
    r11 = t128;

    // 0x141c7d541: xor r11, rdx
    r11 = t129;

    // 0x141c7d544: sub r11, r15
    r11 = t130;

    // 0x141c7d547: sub r11, r10
    r11 = t131;

    // 0x141c7d54a: sub r11, r9
    r11 = t132;

    // 0x141c7d54d: sub r11, r13
    r11 = t133;

    // 0x141c7d55a: add rax, r11
    rax = t134;

    // 0x141c7d564: add r14, qword ptr [rbp - 0x70]
    r14 = v7355;

    // 0x141c7d568: add r14, qword ptr [rbp - 0x18]
    r14 = t135;

    // 0x141c7d56c: add r14, r13
    r14 = t136;

    // 0x141c7d56f: imul rax, r8
    rax = t137;

    // 0x141c7d57d: add r14, rcx
    r14 = t138;

    // 0x141c7d580: add r14, rax
    r14 = t139;

    // 0x141c7d591: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5273;

    // 0x141c7d59b: add rcx, rcx
    rcx = v7424;

    // 0x141c7d5a8: lea rax, [r14 + rbx]
    rax = v7439;

    // 0x141c7d5ac: mov r11, rax
    r11 = v7441;

    // 0x141c7d5af: sub rax, rcx
    rax = v7441;

    // 0x141c7d5bc: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2805;

    // 0x141c7d5c0: imul rdx, rsi
    rdx = t140;

    // 0x141c7d5cd: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5097;

    // 0x141c7d5e1: mov r8, rsi
    r8 = v7455;

    // 0x141c7d5e4: imul r8, r9
    r8 = t141;

    // 0x141c7d5e8: add r10, r8
    r10 = t142;

    // 0x141c7d5eb: imul r10, qword ptr [rbp - 8]
    r10 = v7495;

    // 0x141c7d5f0: add rdx, r10
    rdx = t143;

    // 0x141c7d5f6: imul r9, rsi
    r9 = t144;

    // 0x141c7d5fa: mov rcx, rsi
    rcx = v7455;

    // 0x141c7d5fd: sub r9, r10
    r9 = t145;

    // 0x141c7d600: mov r13, r9
    r13 = v7528;

    // 0x141c7d615: mov r15, r14
    r15 = v7422;

    // 0x141c7d642: add r10, r13
    r10 = v7503;

    // 0x141c7d645: sub r8, r10
    r8 = t146;

    // 0x141c7d648: add rax, r8
    rax = t147;

    // 0x141c7d64b: add rax, r14
    rax = t148;

    // 0x141c7d658: imul r11, rcx
    r11 = t149;

    // 0x141c7d65c: sub r11, r10
    r11 = t150;

    // 0x141c7d66c: add rsi, r8
    rsi = t151;

    // 0x141c7d66f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6724;

    // 0x141c7d676: imul rax, rdi
    rax = t152;

    // 0x141c7d67a: add r13, rax
    r13 = v7693;

    // 0x141c7d67d: sub r11, rax
    r11 = t153;

    // 0x141c7d680: sub rsi, rax
    rsi = t154;

    // 0x141c7d683: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v6823;

    // 0x141c7d68a: imul r11, rbx
    r11 = t155;

    // 0x141c7d68e: sub rsi, r11
    rsi = t156;

    // 0x141c7d69b: add rax, rsi
    rax = t157;

    // 0x141c7d69e: add rdx, r13
    rdx = t158;

    // 0x141c7d6a1: sub r9, r13
    r9 = t159;

    // 0x141c7d6a4: add rdx, r11
    rdx = t160;

    // 0x141c7d6a7: sub r9, r11
    r9 = t161;

    // 0x141c7d6aa: mov r10, qword ptr [rbp - 0x40]
    r10 = v7205;

    // 0x141c7d6ae: imul rax, r10
    rax = v7737;

    // 0x141c7d6b2: add rdx, rax
    rdx = t162;

    // 0x141c7d6b5: sub r9, rax
    r9 = t163;

    // 0x141c7d6b8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7277;

    // 0x141c7d6bc: imul r9, rcx
    r9 = t164;

    // 0x141c7d6c0: add r9, rdx
    r9 = t165;

    // 0x141c7d6cd: mov r13, r12
    r13 = v6678;

    // 0x141c7d6d5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3073;

    // 0x141c7d6d9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2818;

    // 0x141c7d6e0: sub rsi, rdx
    rsi = t166;

    // 0x141c7d6ed: mov r9, rdi
    r9 = v7691;

    // 0x141c7d6f0: or r9, rax
    r9 = v7869;

    // 0x141c7d6f3: mov r11, rbx
    r11 = v7721;

    // 0x141c7d6f6: or r9, rbx
    r9 = t167;

    // 0x141c7d6f9: mov r15, qword ptr [rbp - 0x38]
    r15 = v6302;

    // 0x141c7d6fd: or r9, r15
    r9 = v7880;

    // 0x141c7d700: mov rax, r9
    rax = v7889;

    // 0x141c7d703: imul rax, rsi
    rax = t168;

    // 0x141c7d707: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5366;

    // 0x141c7d70b: sub rbx, rdx
    rbx = t169;

    // 0x141c7d70e: sub rbx, rax
    rbx = t170;

    // 0x141c7d71b: add rbx, r14
    rbx = t171;

    // 0x141c7d71e: sub rsi, rax
    rsi = t172;

    // 0x141c7d721: add rax, rdx
    rax = t173;

    // 0x141c7d724: imul rbx, r10
    rbx = v7922;

    // 0x141c7d728: add rax, rbx
    rax = t174;

    // 0x141c7d72b: sub rsi, rbx
    rsi = t175;

    // 0x141c7d72e: imul rsi, rcx
    rsi = t176;

    // 0x141c7d732: add rsi, rax
    rsi = t177;

    // 0x141c7d73c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2954;

    // 0x141c7d743: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3419;

    // 0x141c7d74a: mov rbx, rdi
    rbx = v7691;

    // 0x141c7d74d: mov r14, rdi
    r14 = v7691;

    // 0x141c7d750: mov rdi, qword ptr [rbp - 8]
    rdi = v6125;

    // 0x141c7d754: or rbx, rdi
    rbx = t178;

    // 0x141c7d757: mov rax, rcx
    rax = v7799;

    // 0x141c7d75a: or rax, r10
    rax = t179;

    // 0x141c7d761: mov r10, rax
    r10 = v8016;

    // 0x141c7d764: or r10, r11
    r10 = t180;

    // 0x141c7d767: or rbx, r15
    rbx = v8007;

    // 0x141c7d76e: mov rax, r10
    rax = v8036;

    // 0x141c7d771: mov r8, r10
    r8 = v8036;

    // 0x141c7d774: or rax, rbx
    rax = t181;

    // 0x141c7d777: imul rdx, rax
    rdx = t182;

    // 0x141c7d77b: add rdx, rsi
    rdx = t183;

    // 0x141c7d785: mov r10, qword ptr [rbp - 0x10]
    r10 = v2967;

    // 0x141c7d789: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5097;

    // 0x141c7d790: sub r10, rbx
    r10 = t184;

    // 0x141c7d793: imul r10, rax
    r10 = t185;

    // 0x141c7d7b9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2980;

    // 0x141c7d7c0: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3355;

    // 0x141c7d7c7: sub rcx, rsi
    rcx = t186;

    // 0x141c7d7ca: mov r11, r15
    r11 = v7887;

    // 0x141c7d7cd: mov r12, r15
    r12 = v7887;

    // 0x141c7d7d0: or r11, rdi
    r11 = v8005;

    // 0x141c7d7d7: mov r15, rdi
    r15 = v8005;

    // 0x141c7d7da: mov rax, rcx
    rax = v8153;

    // 0x141c7d7dd: imul rax, r11
    rax = v8185;

    // 0x141c7d7e4: add rsi, rax
    rsi = t187;

    // 0x141c7d7e7: sub rdx, rax
    rdx = t188;

    // 0x141c7d7ea: sub rcx, rax
    rcx = t189;

    // 0x141c7d7ed: imul rdx, r14
    rdx = t190;

    // 0x141c7d7f1: add rsi, rdx
    rsi = t191;

    // 0x141c7d7f4: sub rcx, rdx
    rcx = t192;

    // 0x141c7d7f7: imul rcx, r8
    rcx = t193;

    // 0x141c7d7fb: mov r11, r8
    r11 = v8063;

    // 0x141c7d805: add rcx, rsi
    rcx = t194;

    // 0x141c7d80c: mov r14, rbx
    r14 = v8097;

    // 0x141c7d80f: mov rax, rbx
    rax = v8097;

    // 0x141c7d812: mov r8, qword ptr [rbp - 0x68]
    r8 = v3060;

    // 0x141c7d816: or rax, r8
    rax = t195;

    // 0x141c7d819: lea rdx, [rbx + r8]
    rdx = t196;

    // 0x141c7d81d: mov rsi, rdx
    rsi = v8292;

    // 0x141c7d820: sub rdx, rax
    rdx = t197;

    // 0x141c7d823: add r10, rbx
    r10 = t198;

    // 0x141c7d82a: mov rax, rbx
    rax = v8097;

    // 0x141c7d83a: and rsi, rdi
    rsi = t199;

    // 0x141c7d83d: shr r8, 0x24
    r8 = t200;

    // 0x141c7d848: or ebx, r8d
    rbx = t201;

    // 0x141c7d84e: adc r14d, r8d
    r14 = t202;

    // 0x141c7d851: and rdx, rdi
    rdx = t203;

    // 0x141c7d857: sbb r14d, ebx
    r14 = t204;

    // 0x141c7d85a: shl r14, 0x24
    r14 = t205;

    // 0x141c7d85e: or r14, rdx
    r14 = t206;

    // 0x141c7d861: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3006;

    // 0x141c7d868: sub rcx, r14
    rcx = t207;

    // 0x141c7d86b: imul r9, rcx
    r9 = t208;

    // 0x141c7d87c: sub rax, r14
    rax = t209;

    // 0x141c7d87f: sub rax, r9
    rax = t210;

    // 0x141c7d88c: add rdx, rax
    rdx = t211;

    // 0x141c7d88f: lea rax, [r9 + r14]
    rax = t212;

    // 0x141c7d893: sub rcx, r9
    rcx = t213;

    // 0x141c7d896: imul rdx, qword ptr [rbp - 0x40]
    rdx = v8461;

    // 0x141c7d89b: add rax, rdx
    rax = t214;

    // 0x141c7d89e: sub rcx, rdx
    rcx = t215;

    // 0x141c7d8a1: imul rcx, qword ptr [rbp - 0x20]
    rcx = t216;

    // 0x141c7d8a6: add rcx, rax
    rcx = t217;

    // 0x141c7d8b0: imul eax, dword ptr [rbp - 0x60], 0x370c9617
    rax = t218;

    // 0x141c7d8b7: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4846;

    // 0x141c7d8be: sub rdx, rax
    rdx = t219;

    // 0x141c7d8c1: imul rdx, r15
    rdx = v8529;

    // 0x141c7d8c5: add rdx, rax
    rdx = t220;

    // 0x141c7d8c8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3019;

    // 0x141c7d8cc: sub rcx, rdx
    rcx = t221;

    // 0x141c7d8d3: add rdx, r12
    rdx = v8541;

    // 0x141c7d8d6: sub rcx, r12
    rcx = v8551;

    // 0x141c7d8d9: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3767;

    // 0x141c7d8e0: mov r8, rdi
    r8 = v8579;

    // 0x141c7d8e3: sub r8, rdx
    r8 = t222;

    // 0x141c7d8e6: imul r8, qword ptr [rbp - 0xe8]
    r8 = v8583;

    // 0x141c7d8ee: sub rcx, r8
    rcx = t223;

    // 0x141c7d8f1: add r8, rdx
    r8 = t224;

    // 0x141c7d8f4: mov rax, qword ptr [rbp - 0x30]
    rax = v6698;

    // 0x141c7d8f8: or rax, r11
    rax = t225;

    // 0x141c7d8ff: imul rcx, rax
    rcx = t226;

    // 0x141c7d903: add r8, rcx
    r8 = t227;

    // 0x141c7d90e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3032;

    // 0x141c7d915: lea r10d, [rcx + rax]
    r10 = t228;

    // 0x141c7d919: add eax, ecx
    rax = t229;

    // 0x141c7d91b: add eax, 0xb4ec154c
    rax = t230;

    // 0x141c7d920: mov r14, rcx
    r14 = v8652;

    // 0x141c7d923: sub ecx, eax
    rcx = t231;

    // 0x141c7d941: mov rsi, r9
    rsi = v8706;

    // 0x141c7d94b: mov rcx, rsi
    rcx = v8724;

    // 0x141c7d952: mov rax, rsi
    rax = v8724;

    // 0x141c7d969: mov r11, r9
    r11 = v8706;

    // 0x141c7d973: mov rcx, r11
    rcx = v8771;

    // 0x141c7d97a: mov rbx, r11
    rbx = v8771;

    // 0x141c7d98f: mov r13, qword ptr [rbp - 0x160]
    r13 = v3494;

    // 0x141c7d996: sub r14, r13
    r14 = t232;

    // 0x141c7d999: mov rcx, r14
    rcx = v8817;

    // 0x141c7d99c: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8825;

    // 0x141c7d9a5: add r13, rcx
    r13 = t233;

    // 0x141c7d9ce: mov rbx, r9
    rbx = v8706;

    // 0x141c7d9d8: mov rcx, rbx
    rcx = v8898;

    // 0x141c7d9df: mov r12, rbx
    r12 = v8898;

    // 0x141c7da14: mov rcx, r9
    rcx = v8966;

    // 0x141c7da1b: mov r12, r9
    r12 = v8966;

    // 0x141c7da25: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5404;

    // 0x141c7da2c: mov r15, qword ptr [rbp - 0x130]
    r15 = v5567;

    // 0x141c7da33: mov r11, qword ptr [rbp - 0x88]
    r11 = v5811;

    // 0x141c7da58: mov r15, rdi
    r15 = v8579;

    // 0x141c7da8f: mov rbx, rdi
    rbx = v9108;

    // 0x141c7da99: mov rcx, rbx
    rcx = v9126;

    // 0x141c7daa0: mov rax, rbx
    rax = v9126;

    // 0x141c7daaa: imul r9d, dword ptr [rbp - 0xb0]
    r9 = t231;

    // 0x141c7dac3: mov r12, rdi
    r12 = v9108;

    // 0x141c7dacd: mov rcx, r12
    rcx = v9181;

    // 0x141c7dad4: mov rdx, r12
    rdx = v9181;

    // 0x141c7daff: mov rsi, rdi
    rsi = v9108;

    // 0x141c7db09: mov rcx, rsi
    rcx = v9248;

    // 0x141c7db10: mov r12, rsi
    r12 = v9248;

    // 0x141c7db42: mov rcx, rdi
    rcx = v9313;

    // 0x141c7db49: mov r12, rdi
    r12 = v9313;

    // 0x141c7db72: lea eax, [r9 + r10 - 0x4b13eab4]
    rax = t234;

    // 0x141c7db7a: lea ecx, [r9 + r10 - 0x4b13eaa4]
    rcx = t235;

    // 0x141c7db85: mov esi, eax
    rsi = t234;

    // 0x141c7db87: sub esi, ecx
    rsi = t236;

    // 0x141c7db89: imul esi, edx
    rsi = t236;

    // 0x141c7db8c: add eax, esi
    rax = t237;

    // 0x141c7db8e: add eax, 0x10
    rax = t238;

    // 0x141c7db91: sub rax, r13
    rax = t239;

    // 0x141c7db94: imul rax, qword ptr [rbp - 0xe8]
    rax = v9431;

    // 0x141c7db9c: sub r14, qword ptr [rbp - 0x48]
    r14 = t240;

    // 0x141c7dba0: add r13, rax
    r13 = t241;

    // 0x141c7dba3: sub r14, rax
    r14 = t242;

    // 0x141c7dbb0: mov rsi, r15
    rsi = v9042;

    // 0x141c7dbba: mov rcx, rsi
    rcx = v9478;

    // 0x141c7dbc1: mov rax, rsi
    rax = v9478;

    // 0x141c7dbcb: imul r14, qword ptr [rbp - 0x30]
    r14 = t243;

    // 0x141c7dbd0: add r14, r13
    r14 = t244;

    // 0x141c7dbe4: mov rdi, r15
    rdi = v9042;

    // 0x141c7dbee: mov rcx, rdi
    rcx = v9541;

    // 0x141c7dbf5: mov rdx, rdi
    rdx = v9541;

    // 0x141c7dc13: mov rdi, r15
    rdi = v9042;

    // 0x141c7dc1d: mov rcx, rdi
    rcx = v9599;

    // 0x141c7dc24: mov r9, rdi
    r9 = v9599;

    // 0x141c7dc6b: mov rcx, r15
    rcx = v9689;

    // 0x141c7dc72: mov rdi, r15
    rdi = v9689;

    // 0x141c7dc95: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x141c7dc9c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7401;

    // 0x141c7dca4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7805;

    // 0x141c7dcb0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7970;

    // 0x141c7dcbc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8076;

    // 0x141c7dcc8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8304;

    // 0x141c7dcd1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8260;

    // 0x141c7dcdd: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8503;

    // 0x141c7dd06: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4153;

    // 0x141c7dd13: or rax, rsi
    rax = v9885;

    // 0x141c7dd16: mov rcx, rdx
    rcx = v9892;

    // 0x141c7dd43: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3227;

    // 0x141c7dd4d: add rcx, rax
    rcx = v9973;

    // 0x141c7dd50: mov r15, qword ptr [rbp - 8]
    r15 = v6125;

    // 0x141c7dd54: imul rcx, r15
    rcx = v9981;

    // 0x141c7dd58: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3047;

    // 0x141c7dd5f: sub rsi, rdx
    rsi = t245;

    // 0x141c7dd6a: sub rsi, rcx
    rsi = t246;

    // 0x141c7dd7e: mov rax, r15
    rax = v9989;

    // 0x141c7dd81: imul rcx, r15
    rcx = v10037;

    // 0x141c7dd8f: imul rax, rdx
    rax = v10045;

    // 0x141c7dd93: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3060;

    // 0x141c7dd97: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3163;

    // 0x141c7dd9e: sub rsi, rbx
    rsi = t247;

    // 0x141c7dda5: mov r10, qword ptr [rbp - 0x28]
    r10 = v8165;

    // 0x141c7dda9: imul r10, rsi
    r10 = v10055;

    // 0x141c7ddad: add rbx, r10
    rbx = t248;

    // 0x141c7ddb0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5273;

    // 0x141c7ddb7: mov rdi, rdx
    rdi = v10088;

    // 0x141c7ddba: sub rdi, rbx
    rdi = t249;

    // 0x141c7ddbd: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6724;

    // 0x141c7ddc4: imul rdi, r8
    rdi = t250;

    // 0x141c7ddc8: mov r9, qword ptr [rbp - 0x190]
    r9 = v3086;

    // 0x141c7ddcf: sub r9, rdx
    r9 = v10106;

    // 0x141c7ddd2: mov r13, qword ptr [rbp - 0x38]
    r13 = v6302;

    // 0x141c7ddd6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7851;

    // 0x141c7ddda: or rsi, r13
    rsi = v10116;

    // 0x141c7dde1: mov r12, qword ptr [rbp - 0x58]
    r12 = v8130;

    // 0x141c7dde5: sub r12, rdx
    r12 = v10131;

    // 0x141c7dde8: mov r14, rdx
    r14 = v10088;

    // 0x141c7ddeb: sub r12, rsi
    r12 = v10133;

    // 0x141c7ddee: imul r12, r8
    r12 = t251;

    // 0x141c7de03: sub rax, r15
    rax = v10047;

    // 0x141c7de17: imul r11, r8
    r11 = t252;

    // 0x141c7de1b: or r8, r13
    r8 = v10100;

    // 0x141c7de1e: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8063;

    // 0x141c7de25: or r8, rdx
    r8 = t253;

    // 0x141c7de28: mov rax, qword ptr [rbp - 0xb8]
    rax = v10018;

    // 0x141c7de2f: imul rax, r8
    rax = t254;

    // 0x141c7de33: add rax, qword ptr [rbp - 0x10]
    rax = v10220;

    // 0x141c7de37: mov r8, qword ptr [rbp - 0x110]
    r8 = v2673;

    // 0x141c7de45: mov rax, qword ptr [rbp - 0x68]
    rax = v10055;

    // 0x141c7de4c: add rbx, rdi
    rbx = t255;

    // 0x141c7de4f: sub rax, rdi
    rax = t256;

    // 0x141c7de52: imul rax, rdx
    rax = t257;

    // 0x141c7de56: add rax, rbx
    rax = t258;

    // 0x141c7de60: mov rdx, r8
    rdx = v10232;

    // 0x141c7de6d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3073;

    // 0x141c7de71: imul rax, rdi
    rax = t259;

    // 0x141c7de75: mov r8, qword ptr [rbp - 0x188]
    r8 = v3291;

    // 0x141c7de7c: sub rdi, r8
    rdi = t260;

    // 0x141c7de7f: mov r10, qword ptr [rbp - 0x78]
    r10 = v8043;

    // 0x141c7de83: imul r10, rdi
    r10 = t261;

    // 0x141c7de87: sub rax, r8
    rax = t262;

    // 0x141c7de8a: add r8, r10
    r8 = t263;

    // 0x141c7de8d: sub rax, r10
    rax = t264;

    // 0x141c7de90: sub rdi, r10
    rdi = t265;

    // 0x141c7de93: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6823;

    // 0x141c7de9a: imul rax, r10
    rax = t266;

    // 0x141c7de9e: add r8, rax
    r8 = t267;

    // 0x141c7dea1: sub rdi, rax
    rdi = t268;

    // 0x141c7dea4: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8016;

    // 0x141c7dea8: imul rdi, rbx
    rdi = t269;

    // 0x141c7deac: add rdi, r8
    rdi = t270;

    // 0x141c7deba: add rsi, r12
    rsi = v10151;

    // 0x141c7debd: sub r9, rsi
    r9 = t271;

    // 0x141c7dec0: mov r8, qword ptr [rbp - 0x90]
    r8 = v2980;

    // 0x141c7dec7: sub r8, rax
    r8 = v10417;

    // 0x141c7deca: add rax, r12
    rax = v10151;

    // 0x141c7decd: sub r8, r12
    r8 = t272;

    // 0x141c7ded0: mov rdi, r9
    rdi = v10409;

    // 0x141c7ded3: imul rdi, r10
    rdi = t273;

    // 0x141c7ded7: sub r8, rdi
    r8 = t274;

    // 0x141c7deda: imul r8, qword ptr [rbp - 0x40]
    r8 = v10449;

    // 0x141c7dedf: add rax, rdi
    rax = t275;

    // 0x141c7dee2: sub r9, rdi
    r9 = t276;

    // 0x141c7dee5: add rax, r8
    rax = t277;

    // 0x141c7dee8: mov rdi, r9
    rdi = v10469;

    // 0x141c7deeb: sub rdi, r8
    rdi = t278;

    // 0x141c7deee: imul rdi, qword ptr [rbp - 0x20]
    rdi = t279;

    // 0x141c7def3: add rdi, rax
    rdi = t280;

    // 0x141c7def6: mov r12, rdx
    r12 = v10294;

    // 0x141c7df11: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2792;

    // 0x141c7df18: sub rdi, r14
    rdi = v10530;

    // 0x141c7df22: add rdi, qword ptr [rbp - 0x148]
    rdi = t281;

    // 0x141c7df29: add r14, rax
    r14 = v10548;

    // 0x141c7df2c: sub rdi, rax
    rdi = v10552;

    // 0x141c7df39: add rax, rdi
    rax = t282;

    // 0x141c7df3c: imul rax, r10
    rax = t283;

    // 0x141c7df40: add rax, r14
    rax = v10586;

    // 0x141c7df79: mov r8, qword ptr [rbp - 0x108]
    r8 = v2993;

    // 0x141c7df91: mov rdi, qword ptr [rbp - 8]
    rdi = v10169;

    // 0x141c7df95: sub rdi, r11
    rdi = t284;

    // 0x141c7dfa2: add rax, rdi
    rax = t285;

    // 0x141c7dfa5: add rax, 0xabe83
    rax = t286;

    // 0x141c7dfab: imul rax, r10
    rax = t287;

    // 0x141c7dfaf: sub rdi, rax
    rdi = t288;

    // 0x141c7dfb2: mov r9, rdi
    r9 = v10702;

    // 0x141c7dfbf: add rdi, r9
    rdi = t289;

    // 0x141c7dfc2: imul rdi, rbx
    rdi = t290;

    // 0x141c7dfc9: add rcx, r15
    rcx = v10726;

    // 0x141c7dfcc: add rcx, r11
    rcx = t291;

    // 0x141c7dfcf: add rcx, rax
    rcx = t292;

    // 0x141c7dfd2: add rcx, rdi
    rcx = t293;

    // 0x141c7dfdf: add rax, rcx
    rax = t294;

    // 0x141c7dfe2: add rax, qword ptr [rbp - 0x18]
    rax = t295;

    // 0x141c7dfed: pop rbp
    rbp = v2057;

    // 0x1403bd7da: mov rsp, r12
    rsp = v10507;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9768;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9781;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9794;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9807;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9820;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9833;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8635;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9511;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10224;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10275;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10380;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10499;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bd7ea: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t296;
    *(uint8_t*)0x7fff001fee4e = t297;
    *(uint8_t*)0x7fff001fee4d = t298;
    *(uint8_t*)0x7fff001fee4c = t299;
    *(uint8_t*)0x7fff001fee4b = t300;
    *(uint8_t*)0x7fff001fee4a = t301;
    *(uint8_t*)0x7fff001fee49 = t302;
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
    *(uint8_t*)0x7fff001fee77 = t303;
    *(uint8_t*)0x7fff001fee76 = t304;
    *(uint8_t*)0x7fff001fee75 = t305;
    *(uint8_t*)0x7fff001fee74 = t306;
    *(uint8_t*)0x7fff001fee73 = t307;
    *(uint8_t*)0x7fff001fee72 = t308;
    *(uint8_t*)0x7fff001fee71 = t309;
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
    *(uint8_t*)0x7fff001fee97 = t310;
    *(uint8_t*)0x7fff001fee96 = t311;
    *(uint8_t*)0x7fff001fee95 = t312;
    *(uint8_t*)0x7fff001fee94 = t313;
    *(uint8_t*)0x7fff001fee93 = t314;
    *(uint8_t*)0x7fff001fee92 = t315;
    *(uint8_t*)0x7fff001fee91 = t316;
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
    *(uint8_t*)0x7fff001feecf = t317;
    *(uint8_t*)0x7fff001feece = t318;
    *(uint8_t*)0x7fff001feecd = t319;
    *(uint8_t*)0x7fff001feecc = t320;
    *(uint8_t*)0x7fff001feecb = t321;
    *(uint8_t*)0x7fff001feeca = t322;
    *(uint8_t*)0x7fff001feec9 = t323;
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
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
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
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t345;
    *(uint8_t*)0x7fff001fef46 = t346;
    *(uint8_t*)0x7fff001fef45 = t347;
    *(uint8_t*)0x7fff001fef44 = t348;
    *(uint8_t*)0x7fff001fef43 = t349;
    *(uint8_t*)0x7fff001fef42 = t350;
    *(uint8_t*)0x7fff001fef41 = t351;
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
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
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
    *(uint8_t*)0x7fff001fef97 = t359;
    *(uint8_t*)0x7fff001fef96 = t360;
    *(uint8_t*)0x7fff001fef95 = t361;
    *(uint8_t*)0x7fff001fef94 = t362;
    *(uint8_t*)0x7fff001fef93 = t363;
    *(uint8_t*)0x7fff001fef92 = t364;
    *(uint8_t*)0x7fff001fef91 = t365;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t366;
    *(uint8_t*)0x7fff001fef9e = t367;
    *(uint8_t*)0x7fff001fef9d = t368;
    *(uint8_t*)0x7fff001fef9c = t369;
    *(uint8_t*)0x7fff001fef9b = t370;
    *(uint8_t*)0x7fff001fef9a = t371;
    *(uint8_t*)0x7fff001fef99 = t372;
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
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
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

    // 0x140397762: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14000b16b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14000b17c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c7c612: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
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
    *(uint8_t*)0x7fff001fedb7 = t380;
    *(uint8_t*)0x7fff001fedb6 = t381;
    *(uint8_t*)0x7fff001fedb5 = t382;
    *(uint8_t*)0x7fff001fedb4 = t383;
    *(uint8_t*)0x7fff001fedb3 = t384;
    *(uint8_t*)0x7fff001fedb2 = t385;
    *(uint8_t*)0x7fff001fedb1 = t386;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x141c7c636: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t387;
    *(uint8_t*)0x7fff001fed96 = t388;
    *(uint8_t*)0x7fff001fed95 = t389;
    *(uint8_t*)0x7fff001fed94 = t390;
    *(uint8_t*)0x7fff001fed93 = t391;
    *(uint8_t*)0x7fff001fed92 = t392;
    *(uint8_t*)0x7fff001fed91 = t393;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x141c7c664: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdfa704a77028fc6f;

    // 0x141c7c677: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdfa704a77028fc70;

    // 0x141c7c6d0: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2954;

    // 0x141c7c6dc: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x141c7c6e8: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t401;
    *(uint8_t*)0x7fff001feda6 = t402;
    *(uint8_t*)0x7fff001feda5 = t403;
    *(uint8_t*)0x7fff001feda4 = t404;
    *(uint8_t*)0x7fff001feda3 = t405;
    *(uint8_t*)0x7fff001feda2 = t406;
    *(uint8_t*)0x7fff001feda1 = t407;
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
    *(uint8_t*)0x7fff001fed8f = t408;
    *(uint8_t*)0x7fff001fed8e = t409;
    *(uint8_t*)0x7fff001fed8d = t410;
    *(uint8_t*)0x7fff001fed8c = t411;
    *(uint8_t*)0x7fff001fed8b = t412;
    *(uint8_t*)0x7fff001fed8a = t413;
    *(uint8_t*)0x7fff001fed89 = t414;
    *(uint64_t*)0x7fff001fed88 = v3006;

    // 0x141c7c715: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3019;

    // 0x141c7c721: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t415;
    *(uint8_t*)0x7fff001fed86 = t416;
    *(uint8_t*)0x7fff001fed85 = t417;
    *(uint8_t*)0x7fff001fed84 = t418;
    *(uint8_t*)0x7fff001fed83 = t419;
    *(uint8_t*)0x7fff001fed82 = t420;
    *(uint8_t*)0x7fff001fed81 = t421;
    *(uint64_t*)0x7fff001fed80 = v3032;

    // 0x141c7c738: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t422;
    *(uint8_t*)0x7fff001fed7e = t423;
    *(uint8_t*)0x7fff001fed7d = t424;
    *(uint8_t*)0x7fff001fed7c = t425;
    *(uint8_t*)0x7fff001fed7b = t426;
    *(uint8_t*)0x7fff001fed7a = t427;
    *(uint8_t*)0x7fff001fed79 = t428;
    *(uint64_t*)0x7fff001fed78 = v3047;

    // 0x141c7c747: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t429;
    *(uint8_t*)0x7fff001fedce = t430;
    *(uint8_t*)0x7fff001fedcd = t431;
    *(uint8_t*)0x7fff001fedcc = t432;
    *(uint8_t*)0x7fff001fedcb = t433;
    *(uint8_t*)0x7fff001fedca = t434;
    *(uint8_t*)0x7fff001fedc9 = t435;
    *(uint64_t*)0x7fff001fedc8 = v3060;

    // 0x141c7c753: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v3073;

    // 0x141c7c75f: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t443;
    *(uint8_t*)0x7fff001feca6 = t444;
    *(uint8_t*)0x7fff001feca5 = t445;
    *(uint8_t*)0x7fff001feca4 = t446;
    *(uint8_t*)0x7fff001feca3 = t447;
    *(uint8_t*)0x7fff001feca2 = t448;
    *(uint8_t*)0x7fff001feca1 = t449;
    *(uint64_t*)0x7fff001feca0 = v3086;

    // 0x141c7c770: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001fed77 = 0x5d;
    *(uint8_t*)0x7fff001fed76 = 0x12;
    *(uint8_t*)0x7fff001fed75 = 0xd7;
    *(uint8_t*)0x7fff001fed74 = 0xda;
    *(uint64_t*)0x7fff001fed70 = v2946;

    // 0x141c7c7ac: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x5d;
    *(uint8_t*)0x7fff001fecb6 = 0x12;
    *(uint8_t*)0x7fff001fecb5 = 0xd7;
    *(uint8_t*)0x7fff001fecb4 = 0xda;
    *(uint8_t*)0x7fff001fecb3 = 0xf5;
    *(uint8_t*)0x7fff001fecb2 = 0x67;
    *(uint8_t*)0x7fff001fecb1 = 0xa1;
    *(uint64_t*)0x7fff001fecb0 = v3163;

    // 0x141c7c7eb: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x5d;
    *(uint8_t*)0x7fff001fecbe = 0x12;
    *(uint8_t*)0x7fff001fecbd = 0xd7;
    *(uint8_t*)0x7fff001fecbc = 0xda;
    *(uint8_t*)0x7fff001fecbb = 0xf5;
    *(uint8_t*)0x7fff001fecba = 0x67;
    *(uint8_t*)0x7fff001fecb9 = 0xa1;
    *(uint64_t*)0x7fff001fecb8 = v3227;

    // 0x141c7c82a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x5d;
    *(uint8_t*)0x7fff001fecae = 0x12;
    *(uint8_t*)0x7fff001fecad = 0xd7;
    *(uint8_t*)0x7fff001fecac = 0xda;
    *(uint8_t*)0x7fff001fecab = 0xf5;
    *(uint8_t*)0x7fff001fecaa = 0x67;
    *(uint8_t*)0x7fff001feca9 = 0xa1;
    *(uint64_t*)0x7fff001feca8 = v3291;

    // 0x141c7c869: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x5d;
    *(uint8_t*)0x7fff001fecde = 0x12;
    *(uint8_t*)0x7fff001fecdd = 0xd7;
    *(uint8_t*)0x7fff001fecdc = 0xda;
    *(uint8_t*)0x7fff001fecdb = 0xf5;
    *(uint8_t*)0x7fff001fecda = 0x67;
    *(uint8_t*)0x7fff001fecd9 = 0xa1;
    *(uint64_t*)0x7fff001fecd8 = v3355;

    // 0x141c7c8a8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3419;

    // 0x141c7c8d0: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2917;

    // 0x141c7c8e8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x5d;
    *(uint8_t*)0x7fff001fecd6 = 0x12;
    *(uint8_t*)0x7fff001fecd5 = 0xd7;
    *(uint8_t*)0x7fff001fecd4 = 0xda;
    *(uint8_t*)0x7fff001fecd3 = 0xf5;
    *(uint8_t*)0x7fff001fecd2 = 0x67;
    *(uint8_t*)0x7fff001fecd1 = 0xa1;
    *(uint64_t*)0x7fff001fecd0 = v3494;

    // 0x141c7c920: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3f837d11159501f8;

    // 0x141c7c93b: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x141c7c955: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3613;

    // 0x141c7c95c: mov esi, r9d
    *(bytes<0>*)<sym> = t450;

    // 0x141c7c95f: shr esi, 0x1f
    *(bytes<0>*)<sym> = t451;

    // 0x141c7c962: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t452;
    *(uint8_t*)0x7fff001fedf6 = t453;
    *(uint8_t*)0x7fff001fedf5 = t454;
    *(uint8_t*)0x7fff001fedf4 = t455;
    *(uint8_t*)0x7fff001fedf3 = t456;
    *(uint8_t*)0x7fff001fedf2 = t457;
    *(uint8_t*)0x7fff001fedf1 = t458;
    *(uint64_t*)0x7fff001fedf0 = v3636;

    // 0x141c7c984: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3563;

    // 0x141c7c997: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x19fe3164379fd746;

    // 0x141c7c99d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3732;

    // 0x141c7c9b5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xf5;
    *(uint8_t*)0x7fff001fed3a = 0x67;
    *(uint8_t*)0x7fff001fed39 = 0xa1;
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
    *(uint8_t*)0x7fff001fee07 = t459;
    *(uint8_t*)0x7fff001fee06 = t460;
    *(uint8_t*)0x7fff001fee05 = t461;
    *(uint8_t*)0x7fff001fee04 = t462;
    *(uint8_t*)0x7fff001fee03 = t463;
    *(uint8_t*)0x7fff001fee02 = t464;
    *(uint8_t*)0x7fff001fee01 = t465;
    *(uint64_t*)0x7fff001fee00 = v4077;

    // 0x141c7cabe: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xf7;
    *(uint8_t*)0x7fff001fed66 = 0x2;
    *(uint8_t*)0x7fff001fed65 = 0x67;
    *(uint8_t*)0x7fff001fed64 = 0x7d;
    *(uint8_t*)0x7fff001fed63 = 0x2;
    *(uint8_t*)0x7fff001fed62 = 0x70;
    *(uint8_t*)0x7fff001fed61 = 0x35;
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
    *(bytes<0>*)<sym> = 0x66eea14a1ae5add0;

    // 0x141c7cbc5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x617c7a28c7ade1d9;

    // 0x141c7cc06: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x45e6e601a72c0ebf;

    // 0x141c7ccfe: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xadbb4c7416e590e9;

    // 0x141c7cd2d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x7a;
    *(uint8_t*)0x7fff001fecf2 = 0x60;
    *(uint8_t*)0x7fff001fecf1 = 0x4d;
    *(uint64_t*)0x7fff001fecf0 = v4846;

    // 0x141c7cd57: cmp rcx, 4
    *(bytes<0>*)<sym> = t466;

    // 0x141c7cd5b: adc eax, 0
    *(bytes<0>*)<sym> = t467;

    // 0x141c7cd85: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fed73 = 0x99;
    *(uint8_t*)0x7fff001fed72 = 0xdf;
    *(uint8_t*)0x7fff001fed71 = 0xcf;
    *(uint32_t*)0x7fff001fed70 = 0x99dfcf32;

    // 0x141c7ce03: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x5d;
    *(uint8_t*)0x7fff001fed6e = 0x12;
    *(uint8_t*)0x7fff001fed6d = 0xd7;
    *(uint8_t*)0x7fff001fed6c = 0xda;
    *(uint8_t*)0x7fff001fed6b = 0x99;
    *(uint8_t*)0x7fff001fed6a = 0xdf;
    *(uint8_t*)0x7fff001fed69 = 0xcf;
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
    *(uint8_t*)0x7fff001fecff = 0x1b;
    *(uint8_t*)0x7fff001fecfe = 0x5e;
    *(uint8_t*)0x7fff001fecfd = 0x5f;
    *(uint8_t*)0x7fff001fecfc = 0x30;
    *(uint8_t*)0x7fff001fecfb = 0x96;
    *(uint8_t*)0x7fff001fecfa = 0x93;
    *(uint8_t*)0x7fff001fecf9 = 0xb8;
    *(uint64_t*)0x7fff001fecf8 = v5404;

    // 0x141c7cfa2: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5567;

    // 0x141c7d078: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xe4;
    *(uint8_t*)0x7fff001fedae = 0xa2;
    *(uint8_t*)0x7fff001fedad = 0x20;
    *(uint8_t*)0x7fff001fedac = 0xce;
    *(uint8_t*)0x7fff001fedab = 0x69;
    *(uint8_t*)0x7fff001fedaa = 0x8c;
    *(uint8_t*)0x7fff001feda9 = 0x37;
    *(uint64_t*)0x7fff001feda8 = v5811;

    // 0x141c7d0c3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc47aaac4df2e8b4e;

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

    // 0x141c7d35e: movzx esi, sil
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x141c7d362: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t470;
    *(uint8_t*)0x7fff001fee06 = t471;
    *(uint8_t*)0x7fff001fee05 = t472;
    *(uint8_t*)0x7fff001fee04 = t473;
    *(uint8_t*)0x7fff001fee03 = t474;
    *(uint8_t*)0x7fff001fee02 = t475;
    *(uint8_t*)0x7fff001fee01 = t476;
    *(uint64_t*)0x7fff001fee00 = v6698;

    // 0x141c7d369: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6711;

    // 0x141c7d373: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t477;
    *(uint8_t*)0x7fff001fed5e = t478;
    *(uint8_t*)0x7fff001fed5d = t479;
    *(uint8_t*)0x7fff001fed5c = t480;
    *(uint8_t*)0x7fff001fed5b = t481;
    *(uint8_t*)0x7fff001fed5a = t482;
    *(uint8_t*)0x7fff001fed59 = t483;
    *(uint64_t*)0x7fff001fed58 = v6724;

    // 0x141c7d3bf: and ebx, r8d
    *(bytes<0>*)<sym> = t484;

    // 0x141c7d3c2: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t485;
    *(uint8_t*)0x7fff001fed56 = t486;
    *(uint8_t*)0x7fff001fed55 = t487;
    *(uint8_t*)0x7fff001fed54 = t488;
    *(uint8_t*)0x7fff001fed53 = t489;
    *(uint8_t*)0x7fff001fed52 = t490;
    *(uint8_t*)0x7fff001fed51 = t491;
    *(uint64_t*)0x7fff001fed50 = v6823;

    // 0x141c7d3d3: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t492;
    *(uint8_t*)0x7fff001fecee = t493;
    *(uint8_t*)0x7fff001feced = t494;
    *(uint8_t*)0x7fff001fecec = t495;
    *(uint8_t*)0x7fff001feceb = t496;
    *(uint8_t*)0x7fff001fecea = t497;
    *(uint8_t*)0x7fff001fece9 = t498;
    *(uint64_t*)0x7fff001fece8 = v6852;

    // 0x141c7d3f8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t499;
    *(uint8_t*)0x7fff001fee1e = t500;
    *(uint8_t*)0x7fff001fee1d = t501;
    *(uint8_t*)0x7fff001fee1c = t502;
    *(uint8_t*)0x7fff001fee1b = t503;
    *(uint8_t*)0x7fff001fee1a = t504;
    *(uint8_t*)0x7fff001fee19 = t505;
    *(uint64_t*)0x7fff001fee18 = v6902;

    // 0x141c7d4ff: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7205;

    // 0x141c7d533: and r8d, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x141c7d536: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t507;
    *(uint8_t*)0x7fff001fee16 = t508;
    *(uint8_t*)0x7fff001fee15 = t509;
    *(uint8_t*)0x7fff001fee14 = t510;
    *(uint8_t*)0x7fff001fee13 = t511;
    *(uint8_t*)0x7fff001fee12 = t512;
    *(uint8_t*)0x7fff001fee11 = t513;
    *(uint64_t*)0x7fff001fee10 = v7277;

    // 0x141c7d583: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t514;
    *(uint8_t*)0x7fff001fee1e = t515;
    *(uint8_t*)0x7fff001fee1d = t516;
    *(uint8_t*)0x7fff001fee1c = t517;
    *(uint8_t*)0x7fff001fee1b = t518;
    *(uint8_t*)0x7fff001fee1a = t519;
    *(uint8_t*)0x7fff001fee19 = t520;
    *(uint64_t*)0x7fff001fee18 = v7401;

    // 0x141c7d627: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c7d631: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c7d6c3: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t521;
    *(uint8_t*)0x7fff001fed16 = t522;
    *(uint8_t*)0x7fff001fed15 = t523;
    *(uint8_t*)0x7fff001fed14 = t524;
    *(uint8_t*)0x7fff001fed13 = t525;
    *(uint8_t*)0x7fff001fed12 = t526;
    *(uint8_t*)0x7fff001fed11 = t527;
    *(uint64_t*)0x7fff001fed10 = v7805;

    // 0x141c7d6e9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7851;

    // 0x141c7d735: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t528;
    *(uint8_t*)0x7fff001fed96 = t529;
    *(uint8_t*)0x7fff001fed95 = t530;
    *(uint8_t*)0x7fff001fed94 = t531;
    *(uint8_t*)0x7fff001fed93 = t532;
    *(uint8_t*)0x7fff001fed92 = t533;
    *(uint8_t*)0x7fff001fed91 = t534;
    *(uint64_t*)0x7fff001fed90 = v7970;

    // 0x141c7d75d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t535;
    *(uint8_t*)0x7fff001fedb6 = t536;
    *(uint8_t*)0x7fff001fedb5 = t537;
    *(uint8_t*)0x7fff001fedb4 = t538;
    *(uint8_t*)0x7fff001fedb3 = t539;
    *(uint8_t*)0x7fff001fedb2 = t540;
    *(uint8_t*)0x7fff001fedb1 = t541;
    *(uint64_t*)0x7fff001fedb0 = v8016;

    // 0x141c7d76a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t542;
    *(uint8_t*)0x7fff001fedbe = t543;
    *(uint8_t*)0x7fff001fedbd = t544;
    *(uint8_t*)0x7fff001fedbc = t545;
    *(uint8_t*)0x7fff001fedbb = t546;
    *(uint8_t*)0x7fff001fedba = t547;
    *(uint8_t*)0x7fff001fedb9 = t548;
    *(uint64_t*)0x7fff001fedb8 = v8043;

    // 0x141c7d77e: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t549;
    *(uint8_t*)0x7fff001fed9e = t550;
    *(uint8_t*)0x7fff001fed9d = t551;
    *(uint8_t*)0x7fff001fed9c = t552;
    *(uint8_t*)0x7fff001fed9b = t553;
    *(uint8_t*)0x7fff001fed9a = t554;
    *(uint8_t*)0x7fff001fed99 = t555;
    *(uint64_t*)0x7fff001fed98 = v8076;

    // 0x141c7d7b5: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xe3;
    *(uint8_t*)0x7fff001fedde = 0xb3;
    *(uint8_t*)0x7fff001feddd = 0xa0;
    *(uint8_t*)0x7fff001feddc = 0xca;
    *(uint8_t*)0x7fff001feddb = 0x94;
    *(uint8_t*)0x7fff001fedda = 0xb;
    *(uint8_t*)0x7fff001fedd9 = 0xa8;
    *(uint64_t*)0x7fff001fedd8 = v8130;

    // 0x141c7d7d3: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8165;

    // 0x141c7d7fe: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t556;
    *(uint8_t*)0x7fff001fed0e = t557;
    *(uint8_t*)0x7fff001fed0d = t558;
    *(uint8_t*)0x7fff001fed0c = t559;
    *(uint8_t*)0x7fff001fed0b = t560;
    *(uint8_t*)0x7fff001fed0a = t561;
    *(uint8_t*)0x7fff001fed09 = t562;
    *(uint64_t*)0x7fff001fed08 = v8063;

    // 0x141c7d808: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t563;
    *(uint8_t*)0x7fff001fede6 = t564;
    *(uint8_t*)0x7fff001fede5 = t565;
    *(uint8_t*)0x7fff001fede4 = t566;
    *(uint8_t*)0x7fff001fede3 = t567;
    *(uint8_t*)0x7fff001fede2 = t568;
    *(uint8_t*)0x7fff001fede1 = t569;
    *(uint64_t*)0x7fff001fede0 = v8260;

    // 0x141c7d826: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t570;
    *(uint8_t*)0x7fff001fee26 = t571;
    *(uint8_t*)0x7fff001fee25 = t572;
    *(uint8_t*)0x7fff001fee24 = t573;
    *(uint8_t*)0x7fff001fee23 = t574;
    *(uint8_t*)0x7fff001fee22 = t575;
    *(uint8_t*)0x7fff001fee21 = t576;
    *(uint64_t*)0x7fff001fee20 = v8304;

    // 0x141c7d848: or ebx, r8d
    *(bytes<0>*)<sym> = t577;

    // 0x141c7d84b: cmp rsi, rax
    *(bytes<0>*)<sym> = t578;

    // 0x141c7d84e: adc r14d, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x141c7d854: cmp rsi, rdx
    *(bytes<0>*)<sym> = t580;

    // 0x141c7d857: sbb r14d, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x141c7d8a9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t582;
    *(uint8_t*)0x7fff001fed8e = t583;
    *(uint8_t*)0x7fff001fed8d = t584;
    *(uint8_t*)0x7fff001fed8c = t585;
    *(uint8_t*)0x7fff001fed8b = t586;
    *(uint8_t*)0x7fff001fed8a = t587;
    *(uint8_t*)0x7fff001fed89 = t588;
    *(uint64_t*)0x7fff001fed88 = v8503;

    // 0x141c7d8b0: imul eax, dword ptr [rbp - 0x60], 0x370c9617
    *(bytes<0>*)<sym> = t589;

    // 0x141c7d8fb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t590;
    *(uint8_t*)0x7fff001fee06 = t591;
    *(uint8_t*)0x7fff001fee05 = t592;
    *(uint8_t*)0x7fff001fee04 = t593;
    *(uint8_t*)0x7fff001fee03 = t594;
    *(uint8_t*)0x7fff001fee02 = t595;
    *(uint8_t*)0x7fff001fee01 = t596;
    *(uint64_t*)0x7fff001fee00 = v8613;

    // 0x141c7d915: lea r10d, [rcx + rax]
    *(bytes<0>*)<sym> = t597;

    // 0x141c7d919: add eax, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x141c7d91b: add eax, 0xb4ec154c
    *(bytes<0>*)<sym> = t599;

    // 0x141c7d923: sub ecx, eax
    *(bytes<0>*)<sym> = t600;

    // 0x141c7d925: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t601;
    *(uint8_t*)0x7fff001fed86 = t602;
    *(uint8_t*)0x7fff001fed85 = t603;
    *(uint8_t*)0x7fff001fed84 = t604;
    *(uint8_t*)0x7fff001fed83 = t605;
    *(uint8_t*)0x7fff001fed82 = t606;
    *(uint8_t*)0x7fff001fed81 = t607;
    *(uint64_t*)0x7fff001fed80 = v8678;

    // 0x141c7d9a1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t608;
    *(uint8_t*)0x7fff001fedee = t609;
    *(uint8_t*)0x7fff001feded = t610;
    *(uint8_t*)0x7fff001fedec = t611;
    *(uint8_t*)0x7fff001fedeb = t612;
    *(uint8_t*)0x7fff001fedea = t613;
    *(uint8_t*)0x7fff001fede9 = t614;
    *(uint64_t*)0x7fff001fede8 = v8827;

    // 0x141c7d9ba: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf1260c1910c67d3f;

    // 0x141c7d9fd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8462185942b4602;

    // 0x141c7da3a: mov qword ptr [r11 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v8997;

    // 0x141c7da52: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc87a46a9d6032089;

    // 0x141c7db72: lea eax, [r9 + r10 - 0x4b13eab4]
    *(bytes<0>*)<sym> = t615;

    // 0x141c7db7a: lea ecx, [r9 + r10 - 0x4b13eaa4]
    *(bytes<0>*)<sym> = t616;

    // 0x141c7db87: sub esi, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x141c7db8c: add eax, esi
    *(bytes<0>*)<sym> = t618;

    // 0x141c7db8e: add eax, 0x10
    *(bytes<0>*)<sym> = t619;

    // 0x141c7dc92: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x20960515369898c;

    // 0x141c7dca0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t620;
    *(uint8_t*)0x7fff001fee46 = t621;
    *(uint8_t*)0x7fff001fee45 = t622;
    *(uint8_t*)0x7fff001fee44 = t623;
    *(uint8_t*)0x7fff001fee43 = t624;
    *(uint8_t*)0x7fff001fee42 = t625;
    *(uint8_t*)0x7fff001fee41 = t626;
    *(uint64_t*)0x7fff001fee40 = v9755;

    // 0x141c7dcab: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t627;
    *(uint8_t*)0x7fff001fee4e = t628;
    *(uint8_t*)0x7fff001fee4d = t629;
    *(uint8_t*)0x7fff001fee4c = t630;
    *(uint8_t*)0x7fff001fee4b = t631;
    *(uint8_t*)0x7fff001fee4a = t632;
    *(uint8_t*)0x7fff001fee49 = t633;
    *(uint64_t*)0x7fff001fee48 = v9768;

    // 0x141c7dcb7: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t634;
    *(uint8_t*)0x7fff001fee76 = t635;
    *(uint8_t*)0x7fff001fee75 = t636;
    *(uint8_t*)0x7fff001fee74 = t637;
    *(uint8_t*)0x7fff001fee73 = t638;
    *(uint8_t*)0x7fff001fee72 = t639;
    *(uint8_t*)0x7fff001fee71 = t640;
    *(uint64_t*)0x7fff001fee70 = v9781;

    // 0x141c7dcc3: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t641;
    *(uint8_t*)0x7fff001fee8e = t642;
    *(uint8_t*)0x7fff001fee8d = t643;
    *(uint8_t*)0x7fff001fee8c = t644;
    *(uint8_t*)0x7fff001fee8b = t645;
    *(uint8_t*)0x7fff001fee8a = t646;
    *(uint8_t*)0x7fff001fee89 = t647;
    *(uint64_t*)0x7fff001fee88 = v9794;

    // 0x141c7dccc: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t648;
    *(uint8_t*)0x7fff001fee96 = t649;
    *(uint8_t*)0x7fff001fee95 = t650;
    *(uint8_t*)0x7fff001fee94 = t651;
    *(uint8_t*)0x7fff001fee93 = t652;
    *(uint8_t*)0x7fff001fee92 = t653;
    *(uint8_t*)0x7fff001fee91 = t654;
    *(uint64_t*)0x7fff001fee90 = v9807;

    // 0x141c7dcd5: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t655;
    *(uint8_t*)0x7fff001feece = t656;
    *(uint8_t*)0x7fff001feecd = t657;
    *(uint8_t*)0x7fff001feecc = t658;
    *(uint8_t*)0x7fff001feecb = t659;
    *(uint8_t*)0x7fff001feeca = t660;
    *(uint8_t*)0x7fff001feec9 = t661;
    *(uint64_t*)0x7fff001feec8 = v9820;

    // 0x141c7dce4: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t662;
    *(uint8_t*)0x7fff001fef2e = t663;
    *(uint8_t*)0x7fff001fef2d = t664;
    *(uint8_t*)0x7fff001fef2c = t665;
    *(uint8_t*)0x7fff001fef2b = t666;
    *(uint8_t*)0x7fff001fef2a = t667;
    *(uint8_t*)0x7fff001fef29 = t668;
    *(uint64_t*)0x7fff001fef28 = v9833;

    // 0x141c7dcec: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t669;
    *(uint8_t*)0x7fff001fef36 = t670;
    *(uint8_t*)0x7fff001fef35 = t671;
    *(uint8_t*)0x7fff001fef34 = t672;
    *(uint8_t*)0x7fff001fef33 = t673;
    *(uint8_t*)0x7fff001fef32 = t674;
    *(uint8_t*)0x7fff001fef31 = t675;
    *(uint64_t*)0x7fff001fef30 = v8635;

    // 0x141c7dcfb: cmp qword ptr [rbp - 0x168], 0
    *(bytes<0>*)<sym> = v3967;

    // 0x141c7dd1e: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c7dd24: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t676;
    *(uint8_t*)0x7fff001fef3e = t677;
    *(uint8_t*)0x7fff001fef3d = t678;
    *(uint8_t*)0x7fff001fef3c = t679;
    *(uint8_t*)0x7fff001fef3b = t680;
    *(uint8_t*)0x7fff001fef3a = t681;
    *(uint8_t*)0x7fff001fef39 = t682;
    *(uint64_t*)0x7fff001fef38 = v9511;

    // 0x141c7dd2c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v9892;

    // 0x141c7dd66: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10005;

    // 0x141c7dd6d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t683;
    *(uint8_t*)0x7fff001fed7e = t684;
    *(uint8_t*)0x7fff001fed7d = t685;
    *(uint8_t*)0x7fff001fed7c = t686;
    *(uint8_t*)0x7fff001fed7b = t687;
    *(uint8_t*)0x7fff001fed7a = t688;
    *(uint8_t*)0x7fff001fed79 = t689;
    *(uint64_t*)0x7fff001fed78 = v10018;

    // 0x141c7dda1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t690;
    *(uint8_t*)0x7fff001fedce = t691;
    *(uint8_t*)0x7fff001fedcd = t692;
    *(uint8_t*)0x7fff001fedcc = t693;
    *(uint8_t*)0x7fff001fedcb = t694;
    *(uint8_t*)0x7fff001fedca = t695;
    *(uint8_t*)0x7fff001fedc9 = t696;
    *(uint64_t*)0x7fff001fedc8 = v10055;

    // 0x141c7de06: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0xa5;
    *(uint8_t*)0x7fff001fee2e = 0x1a;
    *(uint8_t*)0x7fff001fee2d = 0xec;
    *(uint8_t*)0x7fff001fee2c = 0x8f;
    *(uint8_t*)0x7fff001fee2b = 0xe6;
    *(uint8_t*)0x7fff001fee2a = 0x2;
    *(uint8_t*)0x7fff001fee29 = 0xc6;
    *(uint64_t*)0x7fff001fee28 = v10169;

    // 0x141c7de3e: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t697;
    *(uint8_t*)0x7fff001fef66 = t698;
    *(uint8_t*)0x7fff001fef65 = t699;
    *(uint8_t*)0x7fff001fef64 = t700;
    *(uint8_t*)0x7fff001fef63 = t701;
    *(uint8_t*)0x7fff001fef62 = t702;
    *(uint8_t*)0x7fff001fef61 = t703;
    *(uint64_t*)0x7fff001fef60 = v10224;

    // 0x141c7de59: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t704;
    *(uint8_t*)0x7fff001fef96 = t705;
    *(uint8_t*)0x7fff001fef95 = t706;
    *(uint8_t*)0x7fff001fef94 = t707;
    *(uint8_t*)0x7fff001fef93 = t708;
    *(uint8_t*)0x7fff001fef92 = t709;
    *(uint8_t*)0x7fff001fef91 = t710;
    *(uint64_t*)0x7fff001fef90 = v10275;

    // 0x141c7deaf: mov qword ptr [rdx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t711;
    *(uint8_t*)0x7fff001fef9e = t712;
    *(uint8_t*)0x7fff001fef9d = t713;
    *(uint8_t*)0x7fff001fef9c = t714;
    *(uint8_t*)0x7fff001fef9b = t715;
    *(uint8_t*)0x7fff001fef9a = t716;
    *(uint8_t*)0x7fff001fef99 = t717;
    *(uint64_t*)0x7fff001fef98 = v10380;

    // 0x141c7def9: mov qword ptr [rdx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t718;
    *(uint8_t*)0x7fff001fefb6 = t719;
    *(uint8_t*)0x7fff001fefb5 = t720;
    *(uint8_t*)0x7fff001fefb4 = t721;
    *(uint8_t*)0x7fff001fefb3 = t722;
    *(uint8_t*)0x7fff001fefb2 = t723;
    *(uint8_t*)0x7fff001fefb1 = t724;
    *(uint64_t*)0x7fff001fefb0 = v10499;

    // 0x141c7df43: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t725;
    *(uint8_t*)0x7fff001fefde = t726;
    *(uint8_t*)0x7fff001fefdd = t727;
    *(uint8_t*)0x7fff001fefdc = t728;
    *(uint8_t*)0x7fff001fefdb = t729;
    *(uint8_t*)0x7fff001fefda = t730;
    *(uint8_t*)0x7fff001fefd9 = t731;
    *(uint64_t*)0x7fff001fefd8 = v10590;

    // 0x141c7df68: mov qword ptr [rdx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x27;
    *(uint8_t*)0x7fff001fefe6 = 0x11;
    *(uint8_t*)0x7fff001fefe5 = 0x58;
    *(uint8_t*)0x7fff001fefe4 = 0x5c;
    *(uint8_t*)0x7fff001fefe3 = 0xc5;
    *(uint8_t*)0x7fff001fefe2 = 0x84;
    *(uint8_t*)0x7fff001fefe1 = 0xac;
    *(uint64_t*)0x7fff001fefe0 = v10620;

    // 0x141c7df8a: mov qword ptr [rdx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0xff;
    *(uint64_t*)0x7fff001fefe8 = v10651;

    // 0x1403bd7dd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x1403bd7e2;

    // 0x1403bd7ea: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x1403bd7ee;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;
```
