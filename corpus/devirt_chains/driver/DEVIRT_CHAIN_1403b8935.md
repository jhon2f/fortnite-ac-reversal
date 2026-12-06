# Devirtualized pseudocode — chain driver_1403b8935

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b8935` |
| seed | `0x15c52e7fd32feb69` |
| insns_emulated | `3304` |
| expected_insns | `1075` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cb81` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 982 |
| raw mem_writes | 5811 |
| stmts after lifting | 2543 |
| constant-only writes before fold | 1481 |
| constant-only writes after fold  | 1481 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 781 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.01 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cb83
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3993)
    t2 = zext<?>(v3996)
    t3 = zext<?>(v4004)
    t4 = zext<?>(v4027)
    t5 = (v4035 >> 0x1b)
    t6 = zext<?>(v4066)
    t7 = zext<?>(v4069)
    t8 = zext<?>(v4127)
    t9 = zext<?>(v4144)
   t10 = (v4136 << 0x1b)
   t11 = (v4028 | v4152)
   t12 = (v3989 >> 0x36)
   t13 = zext<?>(v4294)
   t14 = (v4311 & v4159)
   t15 = (v4303 << 0x36)
   t16 = (v4313 | v4320)
   t17 = (v4336 ^ v4334)
   t18 = (v4338 * v4334)
   t19 = (v4349 >> 0x3c)
   t20 = (v4358 >> 0x20)
   t21 = (v4360 >> (zext<64>(extract<7:0>(v4351)) & 0x3f))
   t22 = (v4367 ^ v4345)
   t23 = (v4374 * v4334)
   t24 = (v4387 ^ v4385)
   t25 = (v4389 * v4385)
   t26 = (v4400 >> 0x3c)
   t27 = (v4409 >> 0x20)
   t28 = (v4411 >> (zext<64>(extract<7:0>(v4402)) & 0x3f))
   t29 = (v4418 ^ v4396)
   t30 = (v4425 * v4385)
   t31 = (v4432 ^ v4381)
   t32 = (v4443 ^ v4436)
   t33 = (v4454 ^ v4452)
   t34 = (v4456 * v4452)
   t35 = (v4467 >> 0x3c)
   t36 = (v4476 >> 0x20)
   t37 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t38 = (v4485 ^ v4463)
   t39 = (v4492 * v4452)
   t40 = (v4499 ^ v4381)
   t41 = (v4510 ^ v4503)
   t42 = (v4512 | v4445)
   t43 = concat(0x0, ((v4531 == 1) ? 0x1 : 0x0))
   t44 = (v4537 ^ v4535)
   t45 = (v4539 * v4535)
   t46 = (v4550 >> 0x3c)
   t47 = (v4559 >> 0x20)
   t48 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t49 = (v4568 ^ v4546)
   t50 = (v4575 * v4535)
   t51 = (v4582 ^ v4381)
   t52 = concat(0x0, ((v4601 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4607)
   t54 = (v3956 * v4615)
   t55 = (v4641 + v4649)
   t56 = (v4688 * v4653)
   t57 = (v4706 + v4714)
   t58 = (v4834 * v4653)
   t59 = (v4904 + v4923)
   t60 = (v4971 * v4653)
   t61 = (v4989 + v4997)
   t62 = (v4327 ^ v6081)
   t63 = (v6083 * v6081)
   t64 = (v6094 >> 0x3c)
   t65 = (v6103 >> 0x20)
   t66 = (v6105 >> (zext<64>(extract<7:0>(v6096)) & 0x3f))
   t67 = (v6112 ^ v6090)
   t68 = (v6129 * v6081)
   t69 = (v6136 ^ v4381)
   t70 = (v6147 - v6175)
   t71 = (v6230 ^ v6226)
   t72 = (v6232 * v6226)
   t73 = (v6243 >> 0x3c)
   t74 = (v6252 >> 0x20)
   t75 = (v6254 >> (zext<64>(extract<7:0>(v6245)) & 0x3f))
   t76 = (v6268 + v6218)
   t77 = (v6261 ^ v6239)
   t78 = (v6278 * v6226)
   t79 = (v6291 ^ v6289)
   t80 = (v6293 * v6289)
   t81 = (v6304 >> 0x3c)
   t82 = (v6313 >> 0x20)
   t83 = (v6315 >> (zext<64>(extract<7:0>(v6306)) & 0x3f))
   t84 = (v6322 ^ v6300)
   t85 = (v6329 * v6289)
   t86 = (v6336 ^ v6285)
   t87 = (v6349 ^ v6347)
   t88 = (v6351 * v6347)
   t89 = (v6362 >> 0x3c)
   t90 = (v6371 >> 0x20)
   t91 = (v6373 >> (zext<64>(extract<7:0>(v6364)) & 0x3f))
   t92 = (v6387 ^ v6340)
   t93 = (v6380 ^ v6358)
   t94 = (v6396 * v6347)
   t95 = (v6403 ^ v6285)
   t96 = (v6414 ^ v6407)
   t97 = (v6416 | v6389)
   t98 = (v6432 ^ v6430)
   t99 = (v6434 * v6430)
  t100 = (v6445 >> 0x3c)
  t101 = (v6454 >> 0x20)
  t102 = (v6456 >> (zext<64>(extract<7:0>(v6447)) & 0x3f))
  t103 = (v6463 ^ v6441)
  t104 = (v6470 * v6430)
  t105 = (v6477 ^ v6285)
  t106 = (v6488 ^ v6481)
  t107 = (v6490 | v6423)
  t108 = concat(0x0, ((v6533 == 1) ? 0x1 : 0x0))
  t109 = (v6713 ^ v6711)
  t110 = (v6715 * v6711)
  t111 = (v6726 >> 0x3c)
  t112 = (v6735 >> 0x20)
  t113 = (v6737 >> (zext<64>(extract<7:0>(v6728)) & 0x3f))
  t114 = (v6744 ^ v6722)
  t115 = (v6786 * v6711)
  t116 = (v6793 ^ v6285)
  t117 = (v6815 - v6175)
  t118 = (v6841 + v6833)
  t119 = (v6916 * v6918)
  t120 = (v6928 * v6926)
  t121 = (v6934 * v6918)
  t122 = (v6945 + v6930)
  t123 = (v6924 + v6957)
  t124 = (v6941 - v6957)
  t125 = (v6930 - v6957)
  t126 = zext<?>(v7007)
  t127 = (v7012 - v7008)
  t128 = (v7022 + v7008)
  t129 = (v7055 * v7057)
  t130 = (v7092 * v7094)
  t131 = (v7174 - v7077)
  t132 = -(v7026)
  t133 = (v7212 - v7116)
  t134 = (v7458 - v7456)
  t135 = (v7475 + v7456)
  t136 = (v7065 - v7575)
  t137 = -(v7707)
  t138 = (v7102 - v7791)
  t139 = (v7885 * v7887)
  t140 = (v7907 - v7903)
  t141 = (v7895 - v7903)
  t142 = (v8039 + v6140)
  t143 = (v8041 + v8031)
  t144 = (v6797 + v7232)
  t145 = (v8104 - v8106)
  t146 = (v8116 + v8108)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2050)
  t155 = extract<55:48>(v2050)
  t156 = extract<47:40>(v2050)
  t157 = extract<39:32>(v2050)
  t158 = extract<31:24>(v2050)
  t159 = extract<23:16>(v2050)
  t160 = extract<15:8>(v2050)
  t161 = extract<63:56>(v2054)
  t162 = extract<55:48>(v2054)
  t163 = extract<47:40>(v2054)
  t164 = extract<39:32>(v2054)
  t165 = extract<31:24>(v2054)
  t166 = extract<23:16>(v2054)
  t167 = extract<15:8>(v2054)
  t168 = extract<63:56>(v2058)
  t169 = extract<55:48>(v2058)
  t170 = extract<47:40>(v2058)
  t171 = extract<39:32>(v2058)
  t172 = extract<31:24>(v2058)
  t173 = extract<23:16>(v2058)
  t174 = extract<15:8>(v2058)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2051)
  t183 = extract<55:48>(v2051)
  t184 = extract<47:40>(v2051)
  t185 = extract<39:32>(v2051)
  t186 = extract<31:24>(v2051)
  t187 = extract<23:16>(v2051)
  t188 = extract<15:8>(v2051)
  t189 = extract<63:56>(v2053)
  t190 = extract<55:48>(v2053)
  t191 = extract<47:40>(v2053)
  t192 = extract<39:32>(v2053)
  t193 = extract<31:24>(v2053)
  t194 = extract<23:16>(v2053)
  t195 = extract<15:8>(v2053)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2403)
  t211 = extract<55:48>(v2403)
  t212 = extract<47:40>(v2403)
  t213 = extract<39:32>(v2403)
  t214 = extract<31:24>(v2403)
  t215 = extract<23:16>(v2403)
  t216 = extract<15:8>(v2403)
  t217 = extract<63:56>(v2059)
  t218 = extract<55:48>(v2059)
  t219 = extract<47:40>(v2059)
  t220 = extract<39:32>(v2059)
  t221 = extract<31:24>(v2059)
  t222 = extract<23:16>(v2059)
  t223 = extract<15:8>(v2059)
  t224 = extract<63:56>(v2049)
  t225 = extract<55:48>(v2049)
  t226 = extract<47:40>(v2049)
  t227 = extract<39:32>(v2049)
  t228 = extract<31:24>(v2049)
  t229 = extract<23:16>(v2049)
  t230 = extract<15:8>(v2049)
  t231 = extract<31:0>(v3989)
  t232 = (v3993 & 0x7ffffff)
  t233 = (v4004 & 0x7ffffff)
  t234 = extract<63:56>(v3989)
  t235 = extract<55:48>(v3989)
  t236 = extract<47:40>(v3989)
  t237 = extract<39:32>(v3989)
  t238 = extract<31:24>(v3989)
  t239 = extract<23:16>(v3989)
  t240 = extract<15:8>(v3989)
  t241 = extract<31:0>(v4048)
  t242 = (v4066 & 0x7ffffff)
  t243 = (0x7ffffff & v4127)
  t244 = extract<31:0>(v4176)
  t245 = (v4586 - v4593)
  t246 = (extract<31:0>(v4605) & extract<31:0>(v4533))
  t247 = extract<63:56>(v4653)
  t248 = extract<55:48>(v4653)
  t249 = extract<47:40>(v4653)
  t250 = extract<39:32>(v4653)
  t251 = extract<31:24>(v4607)
  t252 = extract<23:16>(v4607)
  t253 = extract<15:8>(v4607)
  t254 = extract<63:56>(v5430)
  t255 = extract<55:48>(v5430)
  t256 = extract<47:40>(v5430)
  t257 = extract<39:32>(v5430)
  t258 = extract<31:24>(v5430)
  t259 = extract<23:16>(v5430)
  t260 = extract<15:8>(v5430)
  t261 = extract<63:56>(v5443)
  t262 = extract<55:48>(v5443)
  t263 = extract<47:40>(v5443)
  t264 = extract<39:32>(v5443)
  t265 = extract<31:24>(v5443)
  t266 = extract<23:16>(v5443)
  t267 = extract<15:8>(v5443)
  t268 = extract<63:56>(v5469)
  t269 = extract<55:48>(v5469)
  t270 = extract<47:40>(v5469)
  t271 = extract<39:32>(v5469)
  t272 = extract<31:24>(v5469)
  t273 = extract<23:16>(v5469)
  t274 = extract<15:8>(v5469)
  t275 = extract<63:56>(v5482)
  t276 = extract<55:48>(v5482)
  t277 = extract<47:40>(v5482)
  t278 = extract<39:32>(v5482)
  t279 = extract<31:24>(v5482)
  t280 = extract<23:16>(v5482)
  t281 = extract<15:8>(v5482)
  t282 = extract<63:56>(v5495)
  t283 = extract<55:48>(v5495)
  t284 = extract<47:40>(v5495)
  t285 = extract<39:32>(v5495)
  t286 = extract<31:24>(v5495)
  t287 = extract<23:16>(v5495)
  t288 = extract<15:8>(v5495)
  t289 = extract<63:56>(v5508)
  t290 = extract<55:48>(v5508)
  t291 = extract<47:40>(v5508)
  t292 = extract<39:32>(v5508)
  t293 = extract<31:24>(v5508)
  t294 = extract<23:16>(v5508)
  t295 = extract<15:8>(v5508)
  t296 = extract<63:56>(v5521)
  t297 = extract<55:48>(v5521)
  t298 = extract<47:40>(v5521)
  t299 = extract<39:32>(v5521)
  t300 = extract<31:24>(v5521)
  t301 = extract<23:16>(v5521)
  t302 = extract<15:8>(v5521)
  t303 = extract<63:56>(v5534)
  t304 = extract<55:48>(v5534)
  t305 = extract<47:40>(v5534)
  t306 = extract<39:32>(v5534)
  t307 = extract<31:24>(v5534)
  t308 = extract<23:16>(v5534)
  t309 = extract<15:8>(v5534)
  t310 = extract<63:56>(v5547)
  t311 = extract<55:48>(v5547)
  t312 = extract<47:40>(v5547)
  t313 = extract<39:32>(v5547)
  t314 = extract<31:24>(v5547)
  t315 = extract<23:16>(v5547)
  t316 = extract<15:8>(v5547)
  t317 = extract<63:56>(v6140)
  t318 = extract<55:48>(v6140)
  t319 = extract<47:40>(v6140)
  t320 = extract<39:32>(v6140)
  t321 = extract<31:24>(v6140)
  t322 = extract<23:16>(v6140)
  t323 = extract<15:8>(v6140)
  t324 = extract<63:56>(v6797)
  t325 = extract<55:48>(v6797)
  t326 = extract<47:40>(v6797)
  t327 = extract<39:32>(v6797)
  t328 = extract<31:24>(v6797)
  t329 = extract<23:16>(v6797)
  t330 = extract<15:8>(v6797)
  t331 = extract<63:56>(v6961)
  t332 = extract<55:48>(v6961)
  t333 = extract<47:40>(v6961)
  t334 = extract<39:32>(v6961)
  t335 = extract<31:24>(v6961)
  t336 = extract<23:16>(v6961)
  t337 = extract<15:8>(v6961)
  t338 = extract<63:56>(v6988)
  t339 = extract<55:48>(v6988)
  t340 = extract<47:40>(v6988)
  t341 = extract<39:32>(v6988)
  t342 = extract<31:24>(v6988)
  t343 = extract<23:16>(v6988)
  t344 = extract<15:8>(v6988)
  t345 = (extract<31:0>(v5534) * 0x769b6b77)
  t346 = extract<63:56>(v7026)
  t347 = extract<55:48>(v7026)
  t348 = extract<47:40>(v7026)
  t349 = extract<39:32>(v7026)
  t350 = extract<31:24>(v7026)
  t351 = extract<23:16>(v7026)
  t352 = extract<15:8>(v7026)
  t353 = extract<63:56>(v7077)
  t354 = extract<55:48>(v7077)
  t355 = extract<47:40>(v7077)
  t356 = extract<39:32>(v7077)
  t357 = extract<31:24>(v7077)
  t358 = extract<23:16>(v7077)
  t359 = extract<15:8>(v7077)
  t360 = extract<63:56>(v7112)
  t361 = extract<55:48>(v7112)
  t362 = extract<47:40>(v7112)
  t363 = extract<39:32>(v7112)
  t364 = extract<31:24>(v7112)
  t365 = extract<23:16>(v7112)
  t366 = extract<15:8>(v7112)
  t367 = extract<63:56>((v6797 + v7232))
  t368 = extract<55:48>((v6797 + v7232))
  t369 = extract<47:40>((v6797 + v7232))
  t370 = extract<39:32>((v6797 + v7232))
  t371 = extract<31:24>((v6797 + v7232))
  t372 = extract<23:16>((v6797 + v7232))
  t373 = extract<15:8>((v6797 + v7232))
  t374 = extract<63:56>(v7380)
  t375 = extract<55:48>(v7380)
  t376 = extract<47:40>(v7380)
  t377 = extract<39:32>(v7380)
  t378 = extract<31:24>(v7380)
  t379 = extract<23:16>(v7380)
  t380 = extract<15:8>(v7380)
  t381 = extract<63:56>(v7479)
  t382 = extract<55:48>(v7479)
  t383 = extract<47:40>(v7479)
  t384 = extract<39:32>(v7479)
  t385 = extract<31:24>(v7479)
  t386 = extract<23:16>(v7479)
  t387 = extract<15:8>(v7479)
  t388 = extract<63:56>(v7556)
  t389 = extract<55:48>(v7556)
  t390 = extract<47:40>(v7556)
  t391 = extract<39:32>(v7556)
  t392 = extract<31:24>(v7556)
  t393 = extract<23:16>(v7556)
  t394 = extract<15:8>(v7556)
  t395 = extract<63:56>(v7622)
  t396 = extract<55:48>(v7622)
  t397 = extract<47:40>(v7622)
  t398 = extract<39:32>(v7622)
  t399 = extract<31:24>(v7622)
  t400 = extract<23:16>(v7622)
  t401 = extract<15:8>(v7622)
  t402 = extract<63:56>(v7686)
  t403 = extract<55:48>(v7686)
  t404 = extract<47:40>(v7686)
  t405 = extract<39:32>(v7686)
  t406 = extract<31:24>(v7686)
  t407 = extract<23:16>(v7686)
  t408 = extract<15:8>(v7686)
  t409 = extract<63:56>(v7737)
  t410 = extract<55:48>(v7737)
  t411 = extract<47:40>(v7737)
  t412 = extract<39:32>(v7737)
  t413 = extract<31:24>(v7737)
  t414 = extract<23:16>(v7737)
  t415 = extract<15:8>(v7737)
  t416 = extract<63:56>(v7772)
  t417 = extract<55:48>(v7772)
  t418 = extract<47:40>(v7772)
  t419 = extract<39:32>(v7772)
  t420 = extract<31:24>(v7772)
  t421 = extract<23:16>(v7772)
  t422 = extract<15:8>(v7772)
  t423 = extract<63:56>(v7831)
  t424 = extract<55:48>(v7831)
  t425 = extract<47:40>(v7831)
  t426 = extract<39:32>(v7831)
  t427 = extract<31:24>(v7831)
  t428 = extract<23:16>(v7831)
  t429 = extract<15:8>(v7831)
  t430 = extract<63:56>(v7866)
  t431 = extract<55:48>(v7866)
  t432 = extract<47:40>(v7866)
  t433 = extract<39:32>(v7866)
  t434 = extract<31:24>(v7866)
  t435 = extract<23:16>(v7866)
  t436 = extract<15:8>(v7866)
  t437 = extract<63:56>(v7967)
  t438 = extract<55:48>(v7967)
  t439 = extract<47:40>(v7967)
  t440 = extract<39:32>(v7967)
  t441 = extract<31:24>(v7967)
  t442 = extract<23:16>(v7967)
  t443 = extract<15:8>(v7967)
  t444 = extract<63:56>(v8002)
  t445 = extract<55:48>(v8002)
  t446 = extract<47:40>(v8002)
  t447 = extract<39:32>(v8002)
  t448 = extract<31:24>(v8002)
  t449 = extract<23:16>(v8002)
  t450 = extract<15:8>(v8002)
  t451 = extract<7:0>(v8380)
  t452 = (0x2 * extract<7:0>(v8380))
  t453 = (0x3 * extract<7:0>(v8380))
  t454 = (0x4 * extract<7:0>(v8380))
  t455 = (0x5 * extract<7:0>(v8380))
  t456 = (0x6 * extract<7:0>(v8380))
  t457 = (0x7 * extract<7:0>(v8380))
  t458 = (0x8 * extract<7:0>(v8380))
  t459 = (0x9 * extract<7:0>(v8380))
  t460 = (0xa * extract<7:0>(v8380))
  t461 = (0xb * extract<7:0>(v8380))
  t462 = (0xc * extract<7:0>(v8380))
  t463 = (0xd * extract<7:0>(v8380))
  t464 = (0xe * extract<7:0>(v8380))
  t465 = (0xf * extract<7:0>(v8380))
  t466 = (0x10 * extract<7:0>(v8380))
  t467 = (0x11 * extract<7:0>(v8380))
  t468 = (0x12 * extract<7:0>(v8380))
  t469 = (0x13 * extract<7:0>(v8380))
  t470 = (0x14 * extract<7:0>(v8380))
  t471 = (0x15 * extract<7:0>(v8380))
  t472 = (0x16 * extract<7:0>(v8380))
  t473 = (0x17 * extract<7:0>(v8380))
  t474 = (0x18 * extract<7:0>(v8380))
  t475 = (0x19 * extract<7:0>(v8380))
  t476 = (0x1a * extract<7:0>(v8380))
  t477 = (0x1b * extract<7:0>(v8380))
  t478 = (0x1c * extract<7:0>(v8380))
  t479 = (0x1d * extract<7:0>(v8380))
  t480 = (0x1e * extract<7:0>(v8380))
  t481 = (0x1f * extract<7:0>(v8380))
  t482 = (0x20 * extract<7:0>(v8380))
  t483 = (0x21 * extract<7:0>(v8380))
  t484 = (0x22 * extract<7:0>(v8380))
  t485 = (0x23 * extract<7:0>(v8380))
  t486 = (0x24 * extract<7:0>(v8380))
  t487 = (0x25 * extract<7:0>(v8380))
  t488 = (0x26 * extract<7:0>(v8380))
  t489 = (0x27 * extract<7:0>(v8380))
  t490 = (0x28 * extract<7:0>(v8380))
  t491 = (0x29 * extract<7:0>(v8380))
  t492 = (0x2a * extract<7:0>(v8380))
  t493 = (0x2b * extract<7:0>(v8380))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14021a79e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141475d67: mov rbp, rsp
    rbp = v2770;

    // 0x141475d71: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141475d79: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141475da0: mov r14, r15
    r14 = v2798;

    // 0x141475db0: mov rdi, r15
    rdi = v2798;

    // 0x141475dca: mov rdi, rcx
    rdi = v2878;

    // 0x141475ddf: mov r13, rcx
    r13 = v2904;

    // 0x141475df5: mov r10, rdi
    r10 = v2885;

    // 0x141475e09: imul rcx, r13
    rcx = v2948;

    // 0x141475e0d: mov r11, rcx
    r11 = v2956;

    // 0x141475e3d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141475e4d: mov rcx, rsi
    rcx = v3020;

    // 0x141475e62: mov rax, rcx
    rax = v3048;

    // 0x141475e68: mov rbx, rax
    rbx = v3059;

    // 0x141475e95: mov r8, r9
    r8 = v2794;

    // 0x141475eb2: add rax, rbx
    rax = v3064;

    // 0x141475ec4: add rsi, rsi
    rsi = v3156;

    // 0x141475ed1: lea r11, [rax + rdi]
    r11 = v3171;

    // 0x141475ed5: mov r10, r11
    r10 = v3173;

    // 0x141475ed8: sub r11, rsi
    r11 = v3173;

    // 0x141475edb: mov rsi, rax
    rsi = v3138;

    // 0x141475f1f: mov rax, rdx
    rax = v3285;

    // 0x141475f3f: imul rdx, r13
    rdx = v3315;

    // 0x141475f4a: mov r9, r15
    r9 = v2798;

    // 0x141475f64: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2835;

    // 0x141475f7f: mov rax, r15
    rax = v3414;

    // 0x141475f85: imul rax, r13
    rax = v3418;

    // 0x141475faa: mov rax, r15
    rax = v3414;

    // 0x141475fb0: imul rax, r13
    rax = v3495;

    // 0x141475fda: mov rcx, r15
    rcx = v3414;

    // 0x141475fe0: imul rcx, r13
    rcx = v3574;

    // 0x14147600d: mov rcx, r15
    rcx = v3414;

    // 0x141476013: imul rcx, r13
    rcx = v3653;

    // 0x14147602d: mov rdi, rsi
    rdi = v3377;

    // 0x141476041: mov rax, r15
    rax = v3414;

    // 0x141476047: imul rax, r13
    rax = v3732;

    // 0x141476062: mov rsi, rdx
    rsi = v3360;

    // 0x14147607b: mov rcx, r15
    rcx = v3414;

    // 0x141476081: imul rcx, r13
    rcx = v3824;

    // 0x141476085: mov rdx, r13
    rdx = v2906;

    // 0x1414760a2: mov r14, rdi
    r14 = v3695;

    // 0x1414760c3: mov r9, r8
    r9 = v3120;

    // 0x1414760e8: mov rax, r15
    rax = v3414;

    // 0x1414760ee: imul rax, rdx
    rax = v3966;

    // 0x1414760f9: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141476107: mov edx, edi
    rdx = t1;

    // 0x141476109: and edx, r8d
    rdx = t2;

    // 0x14147610c: mov ecx, edi
    rcx = t3;

    // 0x14147610e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3020;

    // 0x141476112: sub ecx, esi
    rcx = t3;

    // 0x14147611a: and ecx, r8d
    rcx = t4;

    // 0x14147611d: mov rax, rdi
    rax = v3989;

    // 0x141476127: shr rax, 0x1b
    rax = t5;

    // 0x141476132: mov r12d, eax
    r12 = t6;

    // 0x141476135: and r12d, r8d
    r12 = t7;

    // 0x141476138: mov r10, rsi
    r10 = v4007;

    // 0x141476157: sub eax, r10d
    rax = t8;

    // 0x14147615a: add eax, r15d
    rax = t8;

    // 0x14147615d: and r8d, eax
    r8 = t9;

    // 0x141476160: shl rax, 0x1b
    rax = t10;

    // 0x141476164: or rcx, rax
    rcx = t11;

    // 0x14147616c: shr rdi, 0x36
    rdi = t12;

    // 0x1414761b1: add r8d, edi
    r8 = t13;

    // 0x1414761b4: sub r8d, r10d
    r8 = t13;

    // 0x1414761c1: and r10, rcx
    r10 = t14;

    // 0x1414761c4: shl r8, 0x36
    r8 = t15;

    // 0x1414761c8: or r10, r8
    r10 = t16;

    // 0x1414761d5: mov rdx, r10
    rdx = v4327;

    // 0x1414761d8: xor rdx, rax
    rdx = t17;

    // 0x1414761db: imul rdx, rax
    rdx = t18;

    // 0x1414761df: mov rcx, rdx
    rcx = v4345;

    // 0x1414761e2: shr rcx, 0x3c
    rcx = t19;

    // 0x1414761e6: mov r12, rdx
    r12 = v4345;

    // 0x1414761e9: shr r12, 0x20
    r12 = t20;

    // 0x1414761ed: shr r12, cl
    r12 = t21;

    // 0x1414761f0: xor r12, rdx
    r12 = t22;

    // 0x1414761f3: imul r12, rax
    r12 = t23;

    // 0x141476201: mov rdx, r10
    rdx = v4327;

    // 0x141476204: xor rdx, rax
    rdx = t24;

    // 0x141476207: imul rdx, rax
    rdx = t25;

    // 0x14147620b: mov rcx, rdx
    rcx = v4396;

    // 0x14147620e: shr rcx, 0x3c
    rcx = t26;

    // 0x141476212: mov rsi, rdx
    rsi = v4396;

    // 0x141476215: shr rsi, 0x20
    rsi = t27;

    // 0x141476219: shr rsi, cl
    rsi = t28;

    // 0x14147621c: xor rsi, rdx
    rsi = t29;

    // 0x14147621f: imul rsi, rax
    rsi = t30;

    // 0x141476223: xor rsi, r12
    rsi = t31;

    // 0x141476230: xor rdx, rsi
    rdx = t32;

    // 0x14147623d: mov rsi, r10
    rsi = v4327;

    // 0x141476240: xor rsi, rax
    rsi = t33;

    // 0x141476243: imul rsi, rax
    rsi = t34;

    // 0x141476247: mov rcx, rsi
    rcx = v4463;

    // 0x14147624a: shr rcx, 0x3c
    rcx = t35;

    // 0x14147624e: mov rdi, rsi
    rdi = v4463;

    // 0x141476251: shr rdi, 0x20
    rdi = t36;

    // 0x141476255: shr rdi, cl
    rdi = t37;

    // 0x141476258: xor rdi, rsi
    rdi = t38;

    // 0x14147625b: imul rdi, rax
    rdi = t39;

    // 0x14147625f: xor rdi, r12
    rdi = t40;

    // 0x14147626c: xor rcx, rdi
    rcx = t41;

    // 0x141476271: or rcx, rdx
    rcx = t42;

    // 0x141476274: sete al
    rax = t43;

    // 0x141476281: mov rsi, r10
    rsi = v4327;

    // 0x141476284: xor rsi, rdx
    rsi = t44;

    // 0x141476287: imul rsi, rdx
    rsi = t45;

    // 0x14147628b: mov rcx, rsi
    rcx = v4546;

    // 0x14147628e: shr rcx, 0x3c
    rcx = t46;

    // 0x141476292: mov rdi, rsi
    rdi = v4546;

    // 0x141476295: shr rdi, 0x20
    rdi = t47;

    // 0x141476299: shr rdi, cl
    rdi = t48;

    // 0x14147629c: xor rdi, rsi
    rdi = t49;

    // 0x14147629f: imul rdi, rdx
    rdi = t50;

    // 0x1414762a3: xor rdi, r12
    rdi = t51;

    // 0x1414762b8: sete cl
    rcx = t52;

    // 0x1414762bb: and ecx, eax
    rcx = t53;

    // 0x1414762bd: mov rdx, rcx
    rdx = v4608;

    // 0x1414762c0: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2792;

    // 0x1414762c7: mov rcx, rdi
    rcx = v4617;

    // 0x1414762e4: imul r13, rdx
    r13 = t54;

    // 0x1414762e8: mov r15, rdx
    r15 = v4615;

    // 0x1414762eb: add rax, r13
    rax = t55;

    // 0x1414762ee: mov r8, rax
    r8 = v4655;

    // 0x1414762fe: mov r11, qword ptr [rbp - 8]
    r11 = v3927;

    // 0x141476302: mov rdx, r11
    rdx = v4674;

    // 0x141476325: imul rsi, r15
    rsi = t56;

    // 0x141476329: add rdx, rsi
    rdx = t57;

    // 0x14147632c: mov r13, rdx
    r13 = v4718;

    // 0x141476334: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3356;

    // 0x14147634b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3022;

    // 0x141476365: mov r8, rsi
    r8 = v4749;

    // 0x141476383: mov rdx, r11
    rdx = v4674;

    // 0x141476396: mov rdx, rbx
    rdx = v4621;

    // 0x1414763a0: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4855;

    // 0x1414763c6: imul rsi, r15
    rsi = t58;

    // 0x1414763ca: add rdx, rsi
    rdx = t59;

    // 0x1414763cd: mov rbx, rdx
    rbx = v4927;

    // 0x1414763da: mov rsi, r9
    rsi = v3923;

    // 0x1414763e7: mov rdi, r11
    rdi = v4674;

    // 0x14147640a: imul rdx, r15
    rdx = t60;

    // 0x14147640e: add rcx, rdx
    rcx = t61;

    // 0x141476411: mov r15, rcx
    r15 = v5001;

    // 0x14147641e: mov r13, qword ptr [rbp - 0x80]
    r13 = v3020;

    // 0x141476422: mov rdx, r13
    rdx = v5013;

    // 0x141476425: xor rdx, rax
    rdx = v5011;

    // 0x14147642c: mov rcx, rdx
    rcx = v5024;

    // 0x141476433: mov r9, rdx
    r9 = v5024;

    // 0x14147644a: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2673;

    // 0x141476451: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x141476487: mov rsi, r13
    rsi = v5013;

    // 0x14147648a: xor rsi, rax
    rsi = v5117;

    // 0x141476491: mov rcx, rsi
    rcx = v5128;

    // 0x141476498: mov rdx, rsi
    rdx = v5128;

    // 0x1414764b6: mov r11, r13
    r11 = v5013;

    // 0x1414764b9: xor r11, rdi
    r11 = v5175;

    // 0x1414764c0: mov rcx, r11
    rcx = v5186;

    // 0x1414764c7: mov rax, r11
    rax = v5186;

    // 0x1414764f2: mov r9, r13
    r9 = v5013;

    // 0x1414764f5: xor r9, rdi
    r9 = v5243;

    // 0x1414764fc: mov rcx, r9
    rcx = v5254;

    // 0x141476503: mov r11, r9
    r11 = v5254;

    // 0x141476559: mov rdi, r13
    rdi = v5013;

    // 0x14147655c: xor rdi, rax
    rdi = v5365;

    // 0x141476563: mov rcx, rdi
    rcx = v5376;

    // 0x14147656a: mov r9, rdi
    r9 = v5376;

    // 0x141476574: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2885;

    // 0x141476578: mov r8, qword ptr [rbp - 0x68]
    r8 = v2956;

    // 0x14147657f: mov r15, qword ptr [r14]
    r15 = v2710;

    // 0x141476586: mov r8, qword ptr [r14 + 8]
    r8 = v2048;

    // 0x141476591: mov r15, qword ptr [r14 + 0x30]
    r15 = v2050;

    // 0x1414765a4: mov r15, qword ptr [r14 + 0x50]
    r15 = v2054;

    // 0x1414765af: mov r8, qword ptr [r14 + 0x88]
    r8 = v2058;

    // 0x1414765ba: mov r15, qword ptr [r14 + 0xe8]
    r15 = v2051;

    // 0x1414765c8: mov r15, qword ptr [r14 + 0xf8]
    r15 = v2053;

    // 0x1414765d6: mov r8, qword ptr [r14 + 0x120]
    r8 = v2057;

    // 0x1414765e4: mov r15, qword ptr [r14 + 0x158]
    r15 = v2059;

    // 0x1414765ef: mov r15, qword ptr [r14 + 0x170]
    r15 = v2049;

    // 0x1414765fd: mov r8, qword ptr [rbp - 0x38]
    r8 = v3096;

    // 0x141476601: mov r11, qword ptr [rbp - 0x60]
    r11 = v3337;

    // 0x141476635: mov rbx, r13
    rbx = v5013;

    // 0x141476638: mov rsi, r13
    rsi = v5013;

    // 0x14147663b: xor rsi, rdi
    rsi = v5623;

    // 0x141476642: mov rcx, rsi
    rcx = v5636;

    // 0x141476649: mov rax, rsi
    rax = v5636;

    // 0x141476660: mov r11, r13
    r11 = v5013;

    // 0x141476663: xor r11, r9
    r11 = v5672;

    // 0x14147666a: mov rcx, r11
    rcx = v5683;

    // 0x141476671: mov rsi, r11
    rsi = v5683;

    // 0x141476693: mov r9, r13
    r9 = v5013;

    // 0x141476696: xor r9, rdi
    r9 = v5734;

    // 0x14147669d: mov rcx, r9
    rcx = v5745;

    // 0x1414766a4: mov r11, r9
    r11 = v5745;

    // 0x1414766d2: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3923;

    // 0x1414766dc: mov r15, qword ptr [rbp - 0x10]
    r15 = v2906;

    // 0x1414766f1: sub r13, rdx
    r13 = v5834;

    // 0x1414766fb: imul r13, r8
    r13 = v5844;

    // 0x141476710: mov r9, rbx
    r9 = v5625;

    // 0x141476713: xor r9, rdi
    r9 = v5865;

    // 0x14147671a: mov rcx, r9
    rcx = v5876;

    // 0x141476721: mov r11, r9
    r11 = v5876;

    // 0x14147674b: mov r8, rdi
    r8 = v5947;

    // 0x141476758: mov r11, rbx
    r11 = v5625;

    // 0x14147675b: xor r11, rdi
    r11 = v5951;

    // 0x141476762: mov rcx, r11
    rcx = v5962;

    // 0x141476769: mov rax, r11
    rax = v5962;

    // 0x14147677a: mov rbx, r8
    rbx = v5993;

    // 0x141476795: mov rcx, qword ptr [rbp - 8]
    rcx = v5417;

    // 0x141476799: add rcx, rdx
    rcx = v6042;

    // 0x1414767a0: add rdx, r13
    rdx = v5852;

    // 0x1414767a3: mov rsi, rax
    rsi = v6024;

    // 0x1414767b3: xor r10, r11
    r10 = t62;

    // 0x1414767b6: imul r10, r11
    r10 = t63;

    // 0x1414767ba: mov rcx, r10
    rcx = v6090;

    // 0x1414767bd: shr rcx, 0x3c
    rcx = t64;

    // 0x1414767c1: mov r8, r10
    r8 = v6090;

    // 0x1414767c4: shr r8, 0x20
    r8 = t65;

    // 0x1414767c8: shr r8, cl
    r8 = t66;

    // 0x1414767d8: xor r8, r10
    r8 = t67;

    // 0x1414767db: imul r8, r11
    r8 = t68;

    // 0x1414767df: xor r8, r12
    r8 = t69;

    // 0x1414767e2: mov r11, r8
    r11 = v6140;

    // 0x1414767f0: mov r12, qword ptr [rbp - 0x30]
    r12 = v3022;

    // 0x1414767fa: add rdx, r9
    rdx = v6063;

    // 0x141476815: sub r11, rdx
    r11 = t70;

    // 0x141476818: sub r11, rdi
    r11 = v6210;

    // 0x141476825: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5482;

    // 0x141476829: mov r14, rsi
    r14 = v6228;

    // 0x14147682c: xor r14, rbx
    r14 = t71;

    // 0x14147682f: imul r14, rbx
    r14 = t72;

    // 0x141476833: mov rcx, r14
    rcx = v6239;

    // 0x141476836: shr rcx, 0x3c
    rcx = t73;

    // 0x14147683a: mov r10, r14
    r10 = v6239;

    // 0x14147683d: shr r10, 0x20
    r10 = t74;

    // 0x141476841: shr r10, cl
    r10 = t75;

    // 0x14147684e: add r8, r11
    r8 = t76;

    // 0x141476851: xor r10, r14
    r10 = t77;

    // 0x141476854: imul r10, rbx
    r10 = t78;

    // 0x141476862: mov r14, rsi
    r14 = v6228;

    // 0x141476865: xor r14, rbx
    r14 = t79;

    // 0x141476868: imul r14, rbx
    r14 = t80;

    // 0x14147686c: mov rcx, r14
    rcx = v6300;

    // 0x14147686f: shr rcx, 0x3c
    rcx = t81;

    // 0x141476873: mov r11, r14
    r11 = v6300;

    // 0x141476876: shr r11, 0x20
    r11 = t82;

    // 0x14147687a: shr r11, cl
    r11 = t83;

    // 0x14147687d: xor r11, r14
    r11 = t84;

    // 0x141476880: imul r11, rbx
    r11 = t85;

    // 0x141476884: xor r11, r10
    r11 = t86;

    // 0x141476891: mov r14, rsi
    r14 = v6228;

    // 0x141476894: xor r14, rbx
    r14 = t87;

    // 0x141476897: imul r14, rbx
    r14 = t88;

    // 0x14147689b: mov rcx, r14
    rcx = v6358;

    // 0x14147689e: shr rcx, 0x3c
    rcx = t89;

    // 0x1414768a2: mov r15, r14
    r15 = v6358;

    // 0x1414768a5: shr r15, 0x20
    r15 = t90;

    // 0x1414768a9: shr r15, cl
    r15 = t91;

    // 0x1414768b6: xor rcx, r11
    rcx = t92;

    // 0x1414768b9: xor r15, r14
    r15 = t93;

    // 0x1414768bc: imul r15, rbx
    r15 = t94;

    // 0x1414768c0: xor r15, r10
    r15 = t95;

    // 0x1414768cd: xor r11, r15
    r11 = t96;

    // 0x1414768d0: or r11, rcx
    r11 = t97;

    // 0x1414768dd: mov r14, rsi
    r14 = v6228;

    // 0x1414768e0: xor r14, rbx
    r14 = t98;

    // 0x1414768e3: imul r14, rbx
    r14 = t99;

    // 0x1414768e7: mov rcx, r14
    rcx = v6441;

    // 0x1414768ea: shr rcx, 0x3c
    rcx = t100;

    // 0x1414768ee: mov r15, r14
    r15 = v6441;

    // 0x1414768f1: shr r15, 0x20
    r15 = t101;

    // 0x1414768f5: shr r15, cl
    r15 = t102;

    // 0x1414768f8: xor r15, r14
    r15 = t103;

    // 0x1414768fb: imul r15, rbx
    r15 = t104;

    // 0x1414768ff: xor r15, r10
    r15 = t105;

    // 0x14147690c: xor rcx, r15
    rcx = t106;

    // 0x14147690f: mov rax, qword ptr [rbp - 0x78]
    rax = v4653;

    // 0x141476921: or rcx, r11
    rcx = t107;

    // 0x141476924: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3396;

    // 0x141476928: mov r11, qword ptr [rbp - 0x50]
    r11 = v3426;

    // 0x141476937: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3475;

    // 0x14147693b: mov r11, qword ptr [rbp - 0x40]
    r11 = v3503;

    // 0x141476947: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3554;

    // 0x14147694e: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3582;

    // 0x141476960: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3633;

    // 0x141476967: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3661;

    // 0x141476976: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3712;

    // 0x14147697d: mov r11, qword ptr [rbp - 0x20]
    r11 = v3740;

    // 0x14147698c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3804;

    // 0x141476993: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3832;

    // 0x1414769a5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3896;

    // 0x1414769ac: mov r11, qword ptr [rbp - 0x98]
    r11 = v3974;

    // 0x1414769be: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4806;

    // 0x1414769c2: mov r11, qword ptr [rbp - 0x138]
    r11 = v4863;

    // 0x1414769d4: mov rbx, qword ptr [rbp - 0x140]
    rbx = v4751;

    // 0x1414769e5: mov rbx, qword ptr [rbp - 0x148]
    rbx = v4766;

    // 0x1414769f3: mov rax, qword ptr [rbp - 0x108]
    rax = v5319;

    // 0x141476a02: sete r15b
    r15 = t108;

    // 0x141476a06: mov rax, r15
    rax = v6707;

    // 0x141476a13: mov rbx, rsi
    rbx = v6228;

    // 0x141476a16: xor rbx, r11
    rbx = t109;

    // 0x141476a19: imul rbx, r11
    rbx = t110;

    // 0x141476a1d: mov rcx, rbx
    rcx = v6722;

    // 0x141476a20: shr rcx, 0x3c
    rcx = t111;

    // 0x141476a24: mov r15, rbx
    r15 = v6722;

    // 0x141476a27: shr r15, 0x20
    r15 = t112;

    // 0x141476a2b: shr r15, cl
    r15 = t113;

    // 0x141476a2e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5087;

    // 0x141476a35: mov r14, qword ptr [rbp - 0x110]
    r14 = v5334;

    // 0x141476a4e: xor r15, rbx
    r15 = t114;

    // 0x141476a51: imul r15, r11
    r15 = t115;

    // 0x141476a55: xor r15, r10
    r15 = t116;

    // 0x141476a5c: mov rcx, r15
    rcx = v6797;

    // 0x141476a5f: sub rcx, rdx
    rcx = t117;

    // 0x141476a62: sub rcx, rdi
    rcx = v6817;

    // 0x141476a65: sub rcx, r8
    rcx = v6825;

    // 0x141476a72: add rdx, rcx
    rdx = t118;

    // 0x141476a79: add r13, r9
    r13 = v6851;

    // 0x141476a7c: add r13, rdi
    r13 = v6859;

    // 0x141476a7f: add r13, r8
    r13 = v6867;

    // 0x141476a93: add rcx, rdx
    rcx = v6885;

    // 0x141476aa4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5430;

    // 0x141476aab: imul rax, rcx
    rax = t119;

    // 0x141476aaf: mov rdx, rax
    rdx = v6920;

    // 0x141476abc: mov rax, rcx
    rax = v6918;

    // 0x141476abf: imul rax, r13
    rax = t120;

    // 0x141476ac6: imul r13, rcx
    r13 = t121;

    // 0x141476aca: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5456;

    // 0x141476ace: add rcx, rax
    rcx = t122;

    // 0x141476ad1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5816;

    // 0x141476ad5: imul rcx, rdi
    rcx = v6947;

    // 0x141476ad9: add rdx, rcx
    rdx = t123;

    // 0x141476ae3: sub r13, rcx
    r13 = t124;

    // 0x141476ae6: sub rax, rcx
    rax = t125;

    // 0x141476af0: imul ecx, dword ptr [rbp - 0x70], 0x769b6b77
    rcx = t126;

    // 0x141476af7: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3285;

    // 0x141476afe: sub rdx, rcx
    rdx = t127;

    // 0x141476b01: imul rdx, rdi
    rdx = v7014;

    // 0x141476b05: add rdx, rcx
    rdx = t128;

    // 0x141476b2a: mov r10, qword ptr [rbp - 0x28]
    r10 = v5482;

    // 0x141476b2e: imul r8, r10
    r8 = t129;

    // 0x141476b32: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6590;

    // 0x141476b36: sub r10, rsi
    r10 = v7057;

    // 0x141476b39: mov rax, r10
    rax = v7065;

    // 0x141476b3c: mov rcx, rdi
    rcx = v6955;

    // 0x141476b3f: imul rax, rdi
    rax = v7073;

    // 0x141476b51: mov r9, qword ptr [rbp - 0x158]
    r9 = v5521;

    // 0x141476b58: imul r14, r9
    r14 = t130;

    // 0x141476b5c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6556;

    // 0x141476b60: sub r9, rbx
    r9 = v7094;

    // 0x141476b63: mov rdx, r9
    rdx = v7102;

    // 0x141476b66: imul rdx, rdi
    rdx = v7110;

    // 0x141476b6a: mov rdi, rdx
    rdi = v7112;

    // 0x141476b74: mov rax, rcx
    rax = v7075;

    // 0x141476b81: imul r11, rcx
    r11 = v7131;

    // 0x141476b85: mov r15, rcx
    r15 = v7075;

    // 0x141476b92: imul rax, rcx
    rax = v7139;

    // 0x141476b9a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6193;

    // 0x141476b9e: or r15, rcx
    r15 = v7137;

    // 0x141476ba1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5993;

    // 0x141476ba8: or r15, rdx
    r15 = v7158;

    // 0x141476bab: sub r8, rsi
    r8 = v7059;

    // 0x141476bae: sub r8, qword ptr [rbp - 0x28]
    r8 = t131;

    // 0x141476bc5: sub rsi, qword ptr [rbp - 0x88]
    rsi = t132;

    // 0x141476bd0: sub r14, rbx
    r14 = v7096;

    // 0x141476bd3: sub r14, rdi
    r14 = t133;

    // 0x141476bda: mov rbx, qword ptr [rbp - 8]
    rbx = v5417;

    // 0x141476be2: sub rbx, qword ptr [rbp - 0x58]
    rbx = v7232;

    // 0x141476c0d: mov rax, qword ptr [rbp - 0xa8]
    rax = v6988;

    // 0x141476c14: sub rax, rdx
    rax = v7311;

    // 0x141476c17: add rax, qword ptr [rbp - 0x20]
    rax = v7313;

    // 0x141476c1b: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6961;

    // 0x141476c22: add r12, rdx
    r12 = v7329;

    // 0x141476c25: sub r13, rdx
    r13 = v6980;

    // 0x141476c2c: add r12, rax
    r12 = v7331;

    // 0x141476c2f: sub r13, rax
    r13 = v7339;

    // 0x141476c32: mov rax, qword ptr [rbp - 0x78]
    rax = v6499;

    // 0x141476c36: or rax, qword ptr [rbp - 0x30]
    rax = v6768;

    // 0x141476c3e: add r13, r12
    r13 = v7351;

    // 0x141476c41: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x141476c48: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6897;

    // 0x141476c5f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3923;

    // 0x141476c79: or r13, qword ptr [rbp - 0x198]
    r13 = v2990;

    // 0x141476c80: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5456;

    // 0x141476c84: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5443;

    // 0x141476c8b: sub rdx, rcx
    rdx = t134;

    // 0x141476c8e: or r13, rax
    r13 = v7449;

    // 0x141476c91: imul rdx, r13
    rdx = v7460;

    // 0x141476c95: add rdx, rcx
    rdx = t135;

    // 0x141476c9d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6607;

    // 0x141476ca4: sub rcx, rdi
    rcx = v7456;

    // 0x141476ca7: mov rdx, rax
    rdx = v7369;

    // 0x141476caa: or rdx, r15
    rdx = v7167;

    // 0x141476cad: imul rcx, rdx
    rcx = v7500;

    // 0x141476cb1: add rcx, rdi
    rcx = v7517;

    // 0x141476cb9: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5469;

    // 0x141476cc0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6641;

    // 0x141476cc7: sub rcx, rdi
    rcx = v7540;

    // 0x141476cca: imul rcx, rdx
    rcx = v7544;

    // 0x141476cce: add rcx, rdi
    rcx = v7552;

    // 0x141476cd6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7077;

    // 0x141476cda: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6590;

    // 0x141476cde: add rcx, rdi
    rcx = v7575;

    // 0x141476ce1: sub r10, rdi
    r10 = t136;

    // 0x141476ce4: add rcx, r8
    rcx = v7579;

    // 0x141476ce7: sub r10, r8
    r10 = v7587;

    // 0x141476cea: or rax, qword ptr [rbp - 0x10]
    rax = v6193;

    // 0x141476cf2: add r10, rcx
    r10 = v7595;

    // 0x141476d0f: imul rcx, rdx
    rcx = v7643;

    // 0x141476d22: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5495;

    // 0x141476d29: mov r8, qword ptr [rbp - 0x58]
    r8 = v6694;

    // 0x141476d2d: sub rcx, r8
    rcx = v7670;

    // 0x141476d30: imul rcx, r13
    rcx = v7674;

    // 0x141476d34: add rcx, r8
    rcx = v7682;

    // 0x141476d3f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3020;

    // 0x141476d43: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7026;

    // 0x141476d4a: sub rcx, rdi
    rcx = t137;

    // 0x141476d4d: sub rcx, rsi
    rcx = v7709;

    // 0x141476d50: add rsi, rdi
    rsi = v7707;

    // 0x141476d57: add rsi, rcx
    rsi = v7725;

    // 0x141476d62: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5508;

    // 0x141476d69: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6624;

    // 0x141476d70: sub rcx, rsi
    rcx = v7756;

    // 0x141476d73: imul rcx, rdx
    rcx = v7760;

    // 0x141476d77: add rcx, rsi
    rcx = v7768;

    // 0x141476d82: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7112;

    // 0x141476d89: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6556;

    // 0x141476d8d: add rcx, rsi
    rcx = v7791;

    // 0x141476d90: sub r9, rsi
    r9 = t138;

    // 0x141476d93: add rcx, r14
    rcx = v7795;

    // 0x141476d96: sub r9, r14
    r9 = v7803;

    // 0x141476d9d: add r9, rcx
    r9 = v7811;

    // 0x141476da8: mov rax, qword ptr [rbp - 0x190]
    rax = v3989;

    // 0x141476daf: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6539;

    // 0x141476db6: sub rax, rcx
    rax = v7850;

    // 0x141476db9: imul rax, rdx
    rax = v7854;

    // 0x141476dbd: add rax, rcx
    rax = v7862;

    // 0x141476dd2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5534;

    // 0x141476dd6: imul rax, rcx
    rax = t139;

    // 0x141476dda: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6573;

    // 0x141476de1: sub rcx, rdx
    rcx = v7887;

    // 0x141476de4: imul r15, rcx
    r15 = v7895;

    // 0x141476de8: sub rax, rdx
    rax = v7889;

    // 0x141476deb: add rdx, r15
    rdx = v7903;

    // 0x141476dee: sub rax, r15
    rax = t140;

    // 0x141476df1: sub rcx, r15
    rcx = t141;

    // 0x141476df4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6499;

    // 0x141476dfc: add rdx, rax
    rdx = v7915;

    // 0x141476dff: sub rcx, rax
    rcx = v7931;

    // 0x141476e02: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6768;

    // 0x141476e0a: add rcx, rdx
    rcx = v7945;

    // 0x141476e15: mov rax, qword ptr [rbp - 0x180]
    rax = v5547;

    // 0x141476e1c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6664;

    // 0x141476e23: sub rax, rcx
    rax = v7986;

    // 0x141476e26: imul rax, r13
    rax = v7990;

    // 0x141476e2a: add rax, rcx
    rax = v7998;

    // 0x141476e35: mov rax, qword ptr [rbp - 0xa0]
    rax = v7267;

    // 0x141476e3c: add r8, rax
    r8 = v8021;

    // 0x141476e3f: sub rbx, rax
    rbx = v7251;

    // 0x141476e4c: add rax, qword ptr [rbp - 0x150]
    rax = t142;

    // 0x141476e53: add rax, rbx
    rax = t143;

    // 0x141476e5a: add rax, r8
    rax = v8023;

    // 0x141476e67: sub rcx, rax
    rcx = v8069;

    // 0x141476e6a: mov rdx, rsi
    rdx = v7961;

    // 0x141476e71: add rcx, rax
    rcx = v8061;

    // 0x141476e7c: mov rcx, qword ptr [rbp - 0x50]
    rcx = t144;

    // 0x141476e80: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7418;

    // 0x141476e84: sub rcx, rsi
    rcx = t145;

    // 0x141476e91: add rax, rcx
    rax = t146;

    // 0x141476ea5: mov r8, rdx
    r8 = v8079;

    // 0x141476ea8: add rcx, rax
    rcx = v8128;

    // 0x141476ebd: mov rsi, qword ptr [rbp - 0x188]
    rsi = v5064;

    // 0x141476ed3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7141;

    // 0x141476ed7: mov r9, qword ptr [rbp - 8]
    r9 = v7292;

    // 0x141476edb: sub rdx, r9
    rdx = v8192;

    // 0x141476ef0: sub rdx, rax
    rdx = v8196;

    // 0x141476f04: sub rdx, rcx
    rdx = v8218;

    // 0x141476f07: mov rdi, rdx
    rdi = v8240;

    // 0x141476f1e: add r11, r9
    r11 = v8264;

    // 0x141476f21: add r11, rax
    r11 = v8272;

    // 0x141476f24: add r11, rcx
    r11 = v8280;

    // 0x141476f27: add r11, rdx
    r11 = v8288;

    // 0x141476f42: pop rbp
    rbp = v2057;

    // 0x14047cb84: mov rsp, r12
    rsp = v7388;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7380;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7479;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7521;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7556;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7622;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7686;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7737;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7772;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7831;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7866;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7967;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8002;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047cb94: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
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
    *(uint8_t*)0x7fff001fee77 = t154;
    *(uint8_t*)0x7fff001fee76 = t155;
    *(uint8_t*)0x7fff001fee75 = t156;
    *(uint8_t*)0x7fff001fee74 = t157;
    *(uint8_t*)0x7fff001fee73 = t158;
    *(uint8_t*)0x7fff001fee72 = t159;
    *(uint8_t*)0x7fff001fee71 = t160;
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
    *(uint8_t*)0x7fff001fee97 = t161;
    *(uint8_t*)0x7fff001fee96 = t162;
    *(uint8_t*)0x7fff001fee95 = t163;
    *(uint8_t*)0x7fff001fee94 = t164;
    *(uint8_t*)0x7fff001fee93 = t165;
    *(uint8_t*)0x7fff001fee92 = t166;
    *(uint8_t*)0x7fff001fee91 = t167;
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
    *(uint8_t*)0x7fff001feecf = t168;
    *(uint8_t*)0x7fff001feece = t169;
    *(uint8_t*)0x7fff001feecd = t170;
    *(uint8_t*)0x7fff001feecc = t171;
    *(uint8_t*)0x7fff001feecb = t172;
    *(uint8_t*)0x7fff001feeca = t173;
    *(uint8_t*)0x7fff001feec9 = t174;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001fef2f = t182;
    *(uint8_t*)0x7fff001fef2e = t183;
    *(uint8_t*)0x7fff001fef2d = t184;
    *(uint8_t*)0x7fff001fef2c = t185;
    *(uint8_t*)0x7fff001fef2b = t186;
    *(uint8_t*)0x7fff001fef2a = t187;
    *(uint8_t*)0x7fff001fef29 = t188;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t189;
    *(uint8_t*)0x7fff001fef3e = t190;
    *(uint8_t*)0x7fff001fef3d = t191;
    *(uint8_t*)0x7fff001fef3c = t192;
    *(uint8_t*)0x7fff001fef3b = t193;
    *(uint8_t*)0x7fff001fef3a = t194;
    *(uint8_t*)0x7fff001fef39 = t195;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t196;
    *(uint8_t*)0x7fff001fef46 = t197;
    *(uint8_t*)0x7fff001fef45 = t198;
    *(uint8_t*)0x7fff001fef44 = t199;
    *(uint8_t*)0x7fff001fef43 = t200;
    *(uint8_t*)0x7fff001fef42 = t201;
    *(uint8_t*)0x7fff001fef41 = t202;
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
    *(uint8_t*)0x7fff001fef67 = t203;
    *(uint8_t*)0x7fff001fef66 = t204;
    *(uint8_t*)0x7fff001fef65 = t205;
    *(uint8_t*)0x7fff001fef64 = t206;
    *(uint8_t*)0x7fff001fef63 = t207;
    *(uint8_t*)0x7fff001fef62 = t208;
    *(uint8_t*)0x7fff001fef61 = t209;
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
    *(uint8_t*)0x7fff001fef97 = t210;
    *(uint8_t*)0x7fff001fef96 = t211;
    *(uint8_t*)0x7fff001fef95 = t212;
    *(uint8_t*)0x7fff001fef94 = t213;
    *(uint8_t*)0x7fff001fef93 = t214;
    *(uint8_t*)0x7fff001fef92 = t215;
    *(uint8_t*)0x7fff001fef91 = t216;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t217;
    *(uint8_t*)0x7fff001fef9e = t218;
    *(uint8_t*)0x7fff001fef9d = t219;
    *(uint8_t*)0x7fff001fef9c = t220;
    *(uint8_t*)0x7fff001fef9b = t221;
    *(uint8_t*)0x7fff001fef9a = t222;
    *(uint8_t*)0x7fff001fef99 = t223;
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
    *(uint8_t*)0x7fff001fefb7 = t224;
    *(uint8_t*)0x7fff001fefb6 = t225;
    *(uint8_t*)0x7fff001fefb5 = t226;
    *(uint8_t*)0x7fff001fefb4 = t227;
    *(uint8_t*)0x7fff001fefb3 = t228;
    *(uint8_t*)0x7fff001fefb2 = t229;
    *(uint8_t*)0x7fff001fefb1 = t230;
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

    // 0x1403b894c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14021a7af: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14021a7c0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141475d66: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141475d8f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x141475db7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x141475dbb: cmp rax, r14
    *(bytes<0>*)<sym> = 0xb0;

    // 0x141475dd9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x36288fda25bc87ce;

    // 0x141475df8: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2885;

    // 0x141475e10: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2956;

    // 0x141475e20: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcbe2edf50b5bde23;

    // 0x141475e26: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2990;

    // 0x141475e3a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcbe2edf50b5bde24;

    // 0x141475e49: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3022;

    // 0x141475e50: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3020;

    // 0x141475e84: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3096;

    // 0x141475efd: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475f06: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475f18: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3285;

    // 0x141475f46: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3337;

    // 0x141475f61: cmp rax, r14
    *(bytes<0>*)<sym> = 0xb8;

    // 0x141475f74: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3396;

    // 0x141475f89: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3426;

    // 0x141475f97: cmp rax, r14
    *(bytes<0>*)<sym> = 0xc0;

    // 0x141475fa6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3475;

    // 0x141475fb4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3503;

    // 0x141475fc4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa5c5c1000;

    // 0x141475fd3: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3554;

    // 0x141475fe4: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3582;

    // 0x141475ff7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa5c5c1000;

    // 0x141476006: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3633;

    // 0x141476017: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3661;

    // 0x141476028: cmp rax, r14
    *(bytes<0>*)<sym> = 0xd8;

    // 0x14147603a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3712;

    // 0x14147604b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3740;

    // 0x141476058: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x9;
    *(uint8_t*)0x7fff001fed3e = 0xa3;
    *(uint8_t*)0x7fff001fed3d = 0xc3;
    *(uint8_t*)0x7fff001fed3c = 0xca;
    *(uint8_t*)0x7fff001fed3b = 0x5c;
    *(uint8_t*)0x7fff001fed3a = 0x5c;
    *(uint8_t*)0x7fff001fed39 = 0x10;
    *(uint64_t*)0x7fff001fed38 = v3356;

    // 0x141476065: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa5c5c1000;

    // 0x141476074: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3804;

    // 0x141476088: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2906;

    // 0x14147608c: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3832;

    // 0x14147609d: cmp rax, r14
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1414760af: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3896;

    // 0x1414760d4: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3927;

    // 0x1414760f2: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3974;

    // 0x141476107: mov edx, edi
    *(bytes<0>*)<sym> = t231;

    // 0x141476109: and edx, r8d
    *(bytes<0>*)<sym> = t232;

    // 0x14147610c: mov ecx, edi
    *(bytes<0>*)<sym> = t231;

    // 0x14147611a: and ecx, r8d
    *(bytes<0>*)<sym> = t233;

    // 0x141476120: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t234;
    *(uint8_t*)0x7fff001feca6 = t235;
    *(uint8_t*)0x7fff001feca5 = t236;
    *(uint8_t*)0x7fff001feca4 = t237;
    *(uint8_t*)0x7fff001feca3 = t238;
    *(uint8_t*)0x7fff001feca2 = t239;
    *(uint8_t*)0x7fff001feca1 = t240;
    *(uint64_t*)0x7fff001feca0 = v3989;

    // 0x14147612b: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141476132: mov r12d, eax
    *(bytes<0>*)<sym> = t241;

    // 0x141476135: and r12d, r8d
    *(bytes<0>*)<sym> = t242;

    // 0x141476141: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147614e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141476157: sub eax, r10d
    *(bytes<0>*)<sym> = t241;

    // 0x14147615d: and r8d, eax
    *(bytes<0>*)<sym> = t243;

    // 0x141476176: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141476185: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147619b: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414761b1: add r8d, edi
    *(bytes<0>*)<sym> = t244;

    // 0x1414762b0: cmp rdi, rcx
    *(bytes<0>*)<sym> = t245;

    // 0x1414762bb: and ecx, eax
    *(bytes<0>*)<sym> = t246;

    // 0x141476353: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4751;

    // 0x14147635e: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4766;

    // 0x141476368: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa5c5c1000;

    // 0x141476399: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4806;

    // 0x1414763a5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xf6;
    *(uint8_t*)0x7fff001fecfe = 0x5c;
    *(uint8_t*)0x7fff001fecfd = 0xbc;
    *(uint8_t*)0x7fff001fecfc = 0x34;
    *(uint8_t*)0x7fff001fecfb = 0xa3;
    *(uint8_t*)0x7fff001fecfa = 0xc3;
    *(uint8_t*)0x7fff001fecf9 = 0xdc;
    *(uint64_t*)0x7fff001fecf8 = v4863;

    // 0x1414763c2: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t247;
    *(uint8_t*)0x7fff001fedbe = t248;
    *(uint8_t*)0x7fff001fedbd = t249;
    *(uint8_t*)0x7fff001fedbc = t250;
    *(uint8_t*)0x7fff001fedbb = t251;
    *(uint8_t*)0x7fff001fedba = t252;
    *(uint8_t*)0x7fff001fedb9 = t253;
    *(uint64_t*)0x7fff001fedb8 = v4653;

    // 0x1414763dd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x9e;
    *(uint8_t*)0x7fff001fed4e = 0xb6;
    *(uint8_t*)0x7fff001fed4d = 0x91;
    *(uint8_t*)0x7fff001fed4c = 0x6a;
    *(uint8_t*)0x7fff001fed4b = 0x4c;
    *(uint8_t*)0x7fff001fed4a = 0xc9;
    *(uint8_t*)0x7fff001fed49 = 0x26;
    *(uint64_t*)0x7fff001fed48 = v3923;

    // 0x141476458: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v5064;

    // 0x14147646f: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xb3;
    *(uint8_t*)0x7fff001fed0e = 0x63;
    *(uint8_t*)0x7fff001fed0d = 0x8a;
    *(uint8_t*)0x7fff001fed0c = 0x7a;
    *(uint8_t*)0x7fff001fed0b = 0xe;
    *(uint8_t*)0x7fff001fed0a = 0x76;
    *(uint8_t*)0x7fff001fed09 = 0x66;
    *(uint64_t*)0x7fff001fed08 = v5087;

    // 0x141476535: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5319;

    // 0x141476540: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5334;

    // 0x141476582: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v5417;

    // 0x14147658a: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t254;
    *(uint8_t*)0x7fff001fed1e = t255;
    *(uint8_t*)0x7fff001fed1d = t256;
    *(uint8_t*)0x7fff001fed1c = t257;
    *(uint8_t*)0x7fff001fed1b = t258;
    *(uint8_t*)0x7fff001fed1a = t259;
    *(uint8_t*)0x7fff001fed19 = t260;
    *(uint64_t*)0x7fff001fed18 = v5430;

    // 0x141476595: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = t261;
    *(uint8_t*)0x7fff001fecd6 = t262;
    *(uint8_t*)0x7fff001fecd5 = t263;
    *(uint8_t*)0x7fff001fecd4 = t264;
    *(uint8_t*)0x7fff001fecd3 = t265;
    *(uint8_t*)0x7fff001fecd2 = t266;
    *(uint8_t*)0x7fff001fecd1 = t267;
    *(uint64_t*)0x7fff001fecd0 = v5443;

    // 0x1414765a0: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v5456;

    // 0x1414765a8: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t268;
    *(uint8_t*)0x7fff001fecce = t269;
    *(uint8_t*)0x7fff001feccd = t270;
    *(uint8_t*)0x7fff001feccc = t271;
    *(uint8_t*)0x7fff001feccb = t272;
    *(uint8_t*)0x7fff001fecca = t273;
    *(uint8_t*)0x7fff001fecc9 = t274;
    *(uint64_t*)0x7fff001fecc8 = v5469;

    // 0x1414765b6: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t275;
    *(uint8_t*)0x7fff001fee0e = t276;
    *(uint8_t*)0x7fff001fee0d = t277;
    *(uint8_t*)0x7fff001fee0c = t278;
    *(uint8_t*)0x7fff001fee0b = t279;
    *(uint8_t*)0x7fff001fee0a = t280;
    *(uint8_t*)0x7fff001fee09 = t281;
    *(uint64_t*)0x7fff001fee08 = v5482;

    // 0x1414765c1: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = t282;
    *(uint8_t*)0x7fff001fecc6 = t283;
    *(uint8_t*)0x7fff001fecc5 = t284;
    *(uint8_t*)0x7fff001fecc4 = t285;
    *(uint8_t*)0x7fff001fecc3 = t286;
    *(uint8_t*)0x7fff001fecc2 = t287;
    *(uint8_t*)0x7fff001fecc1 = t288;
    *(uint64_t*)0x7fff001fecc0 = v5495;

    // 0x1414765cf: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = t289;
    *(uint8_t*)0x7fff001fecbe = t290;
    *(uint8_t*)0x7fff001fecbd = t291;
    *(uint8_t*)0x7fff001fecbc = t292;
    *(uint8_t*)0x7fff001fecbb = t293;
    *(uint8_t*)0x7fff001fecba = t294;
    *(uint8_t*)0x7fff001fecb9 = t295;
    *(uint64_t*)0x7fff001fecb8 = v5508;

    // 0x1414765dd: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t296;
    *(uint8_t*)0x7fff001fecde = t297;
    *(uint8_t*)0x7fff001fecdd = t298;
    *(uint8_t*)0x7fff001fecdc = t299;
    *(uint8_t*)0x7fff001fecdb = t300;
    *(uint8_t*)0x7fff001fecda = t301;
    *(uint8_t*)0x7fff001fecd9 = t302;
    *(uint64_t*)0x7fff001fecd8 = v5521;

    // 0x1414765eb: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t303;
    *(uint8_t*)0x7fff001fedc6 = t304;
    *(uint8_t*)0x7fff001fedc5 = t305;
    *(uint8_t*)0x7fff001fedc4 = t306;
    *(uint8_t*)0x7fff001fedc3 = t307;
    *(uint8_t*)0x7fff001fedc2 = t308;
    *(uint8_t*)0x7fff001fedc1 = t309;
    *(uint64_t*)0x7fff001fedc0 = v5534;

    // 0x1414765f6: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = t310;
    *(uint8_t*)0x7fff001fecb6 = t311;
    *(uint8_t*)0x7fff001fecb5 = t312;
    *(uint8_t*)0x7fff001fecb4 = t313;
    *(uint8_t*)0x7fff001fecb3 = t314;
    *(uint8_t*)0x7fff001fecb2 = t315;
    *(uint8_t*)0x7fff001fecb1 = t316;
    *(uint64_t*)0x7fff001fecb0 = v5547;

    // 0x141476605: mov qword ptr [r8 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5562;

    // 0x14147661f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd06fa93d09429ac5;

    // 0x1414766e3: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5816;

    // 0x141476744: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x93c42a9b9a7b01d1;

    // 0x14147677d: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5993;

    // 0x14147678e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xa5;
    *(uint8_t*)0x7fff001fed36 = 0x23;
    *(uint8_t*)0x7fff001fed35 = 0x46;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint8_t*)0x7fff001fed33 = 0x55;
    *(uint8_t*)0x7fff001fed32 = 0xe3;
    *(uint8_t*)0x7fff001fed31 = 0xd9;
    *(uint64_t*)0x7fff001fed30 = v6024;

    // 0x14147679c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xad;
    *(uint8_t*)0x7fff001fedd6 = 0x2a;
    *(uint8_t*)0x7fff001fedd5 = 0x90;
    *(uint8_t*)0x7fff001fedd4 = 0x70;
    *(uint8_t*)0x7fff001fedd3 = 0x52;
    *(uint8_t*)0x7fff001fedd2 = 0xc8;
    *(uint8_t*)0x7fff001fedd1 = 0x4c;
    *(uint64_t*)0x7fff001fedd0 = v6044;

    // 0x1414767e5: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t317;
    *(uint8_t*)0x7fff001fece6 = t318;
    *(uint8_t*)0x7fff001fece5 = t319;
    *(uint8_t*)0x7fff001fece4 = t320;
    *(uint8_t*)0x7fff001fece3 = t321;
    *(uint8_t*)0x7fff001fece2 = t322;
    *(uint8_t*)0x7fff001fece1 = t323;
    *(uint64_t*)0x7fff001fece0 = v6140;

    // 0x14147680d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6193;

    // 0x141476916: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6499;

    // 0x141476930: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6539;

    // 0x141476943: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6556;

    // 0x141476959: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6573;

    // 0x141476972: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6590;

    // 0x141476985: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6607;

    // 0x14147699e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6624;

    // 0x1414769b7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6641;

    // 0x1414769de: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6664;

    // 0x1414769ef: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6679;

    // 0x1414769fe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6694;

    // 0x141476a43: mov qword ptr [r14 + rsi], rcx
    *(uint8_t*)0x7fff001feda7 = 0xb3;
    *(uint8_t*)0x7fff001feda6 = 0x63;
    *(uint8_t*)0x7fff001feda5 = 0x8a;
    *(uint8_t*)0x7fff001feda4 = 0x7a;
    *(uint8_t*)0x7fff001feda3 = 0xe;
    *(uint8_t*)0x7fff001feda2 = 0x76;
    *(uint8_t*)0x7fff001feda1 = 0x66;
    *(uint64_t*)0x7fff001feda0 = v6751;

    // 0x141476a4a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6768;

    // 0x141476a58: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t324;
    *(uint8_t*)0x7fff001fede6 = t325;
    *(uint8_t*)0x7fff001fede5 = t326;
    *(uint8_t*)0x7fff001fede4 = t327;
    *(uint8_t*)0x7fff001fede3 = t328;
    *(uint8_t*)0x7fff001fede2 = t329;
    *(uint8_t*)0x7fff001fede1 = t330;
    *(uint64_t*)0x7fff001fede0 = v6797;

    // 0x141476a96: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xb7;
    *(uint8_t*)0x7fff001fee1e = 0x74;
    *(uint8_t*)0x7fff001fee1d = 0xf1;
    *(uint8_t*)0x7fff001fee1c = 0x15;
    *(uint8_t*)0x7fff001fee1b = 0xbe;
    *(uint8_t*)0x7fff001fee1a = 0x15;
    *(uint8_t*)0x7fff001fee19 = 0xc7;
    *(uint64_t*)0x7fff001fee18 = v6897;

    // 0x141476adc: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t331;
    *(uint8_t*)0x7fff001fed86 = t332;
    *(uint8_t*)0x7fff001fed85 = t333;
    *(uint8_t*)0x7fff001fed84 = t334;
    *(uint8_t*)0x7fff001fed83 = t335;
    *(uint8_t*)0x7fff001fed82 = t336;
    *(uint8_t*)0x7fff001fed81 = t337;
    *(uint64_t*)0x7fff001fed80 = v6961;

    // 0x141476ae9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t338;
    *(uint8_t*)0x7fff001fed8e = t339;
    *(uint8_t*)0x7fff001fed8d = t340;
    *(uint8_t*)0x7fff001fed8c = t341;
    *(uint8_t*)0x7fff001fed8b = t342;
    *(uint8_t*)0x7fff001fed8a = t343;
    *(uint8_t*)0x7fff001fed89 = t344;
    *(uint64_t*)0x7fff001fed88 = v6988;

    // 0x141476af0: imul ecx, dword ptr [rbp - 0x70], 0x769b6b77
    *(bytes<0>*)<sym> = t345;

    // 0x141476b08: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t346;
    *(uint8_t*)0x7fff001fedae = t347;
    *(uint8_t*)0x7fff001fedad = t348;
    *(uint8_t*)0x7fff001fedac = t349;
    *(uint8_t*)0x7fff001fedab = t350;
    *(uint8_t*)0x7fff001fedaa = t351;
    *(uint8_t*)0x7fff001feda9 = t352;
    *(uint64_t*)0x7fff001feda8 = v7026;

    // 0x141476b43: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t353;
    *(uint8_t*)0x7fff001fee0e = t354;
    *(uint8_t*)0x7fff001fee0d = t355;
    *(uint8_t*)0x7fff001fee0c = t356;
    *(uint8_t*)0x7fff001fee0b = t357;
    *(uint8_t*)0x7fff001fee0a = t358;
    *(uint8_t*)0x7fff001fee09 = t359;
    *(uint64_t*)0x7fff001fee08 = v7077;

    // 0x141476b6d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t360;
    *(uint8_t*)0x7fff001fed9e = t361;
    *(uint8_t*)0x7fff001fed9d = t362;
    *(uint8_t*)0x7fff001fed9c = t363;
    *(uint8_t*)0x7fff001fed9b = t364;
    *(uint8_t*)0x7fff001fed9a = t365;
    *(uint8_t*)0x7fff001fed99 = t366;
    *(uint64_t*)0x7fff001fed98 = v7112;

    // 0x141476b96: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x9c;
    *(uint8_t*)0x7fff001fedfe = 0xf4;
    *(uint8_t*)0x7fff001fedfd = 0x9f;
    *(uint8_t*)0x7fff001fedfc = 0x19;
    *(uint8_t*)0x7fff001fedfb = 0x72;
    *(uint8_t*)0x7fff001fedfa = 0x25;
    *(uint8_t*)0x7fff001fedf9 = 0x1c;
    *(uint64_t*)0x7fff001fedf8 = v7141;

    // 0x141476bde: add qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t367;
    *(uint8_t*)0x7fff001fede6 = t368;
    *(uint8_t*)0x7fff001fede5 = t369;
    *(uint8_t*)0x7fff001fede4 = t370;
    *(uint8_t*)0x7fff001fede3 = t371;
    *(uint8_t*)0x7fff001fede2 = t372;
    *(uint8_t*)0x7fff001fede1 = t373;
    *(uint64_t*)0x7fff001fede0 = t144;

    // 0x141476bed: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7267;

    // 0x141476c05: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7292;

    // 0x141476c4c: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb7;
    *(uint8_t*)0x7fff001fee46 = 0x74;
    *(uint8_t*)0x7fff001fee45 = 0xf1;
    *(uint8_t*)0x7fff001fee44 = 0x15;
    *(uint8_t*)0x7fff001fee43 = 0xbe;
    *(uint8_t*)0x7fff001fee42 = 0x15;
    *(uint8_t*)0x7fff001fee41 = 0xc7;
    *(uint64_t*)0x7fff001fee40 = v7390;

    // 0x141476c50: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t374;
    *(uint8_t*)0x7fff001fee4e = t375;
    *(uint8_t*)0x7fff001fee4d = t376;
    *(uint8_t*)0x7fff001fee4c = t377;
    *(uint8_t*)0x7fff001fee4b = t378;
    *(uint8_t*)0x7fff001fee4a = t379;
    *(uint8_t*)0x7fff001fee49 = t380;
    *(uint64_t*)0x7fff001fee48 = v7380;

    // 0x141476c69: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x5f;
    *(uint8_t*)0x7fff001fee16 = 0x6;
    *(uint8_t*)0x7fff001fee15 = 0xf1;
    *(uint8_t*)0x7fff001fee14 = 0x4e;
    *(uint8_t*)0x7fff001fee13 = 0xab;
    *(uint8_t*)0x7fff001fee12 = 0x59;
    *(uint8_t*)0x7fff001fee11 = 0xce;
    *(uint64_t*)0x7fff001fee10 = v7418;

    // 0x141476c98: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t381;
    *(uint8_t*)0x7fff001fee76 = t382;
    *(uint8_t*)0x7fff001fee75 = t383;
    *(uint8_t*)0x7fff001fee74 = t384;
    *(uint8_t*)0x7fff001fee73 = t385;
    *(uint8_t*)0x7fff001fee72 = t386;
    *(uint8_t*)0x7fff001fee71 = t387;
    *(uint64_t*)0x7fff001fee70 = v7479;

    // 0x141476cb4: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7521;

    // 0x141476cd1: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t388;
    *(uint8_t*)0x7fff001fee96 = t389;
    *(uint8_t*)0x7fff001fee95 = t390;
    *(uint8_t*)0x7fff001fee94 = t391;
    *(uint8_t*)0x7fff001fee93 = t392;
    *(uint8_t*)0x7fff001fee92 = t393;
    *(uint8_t*)0x7fff001fee91 = t394;
    *(uint64_t*)0x7fff001fee90 = v7556;

    // 0x141476cf5: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t395;
    *(uint8_t*)0x7fff001feece = t396;
    *(uint8_t*)0x7fff001feecd = t397;
    *(uint8_t*)0x7fff001feecc = t398;
    *(uint8_t*)0x7fff001feecb = t399;
    *(uint8_t*)0x7fff001feeca = t400;
    *(uint8_t*)0x7fff001feec9 = t401;
    *(uint64_t*)0x7fff001feec8 = v7622;

    // 0x141476d1a: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7651;

    // 0x141476d37: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t402;
    *(uint8_t*)0x7fff001fef2e = t403;
    *(uint8_t*)0x7fff001fef2d = t404;
    *(uint8_t*)0x7fff001fef2c = t405;
    *(uint8_t*)0x7fff001fef2b = t406;
    *(uint8_t*)0x7fff001fef2a = t407;
    *(uint8_t*)0x7fff001fef29 = t408;
    *(uint64_t*)0x7fff001fef28 = v7686;

    // 0x141476d5a: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t409;
    *(uint8_t*)0x7fff001fef36 = t410;
    *(uint8_t*)0x7fff001fef35 = t411;
    *(uint8_t*)0x7fff001fef34 = t412;
    *(uint8_t*)0x7fff001fef33 = t413;
    *(uint8_t*)0x7fff001fef32 = t414;
    *(uint8_t*)0x7fff001fef31 = t415;
    *(uint64_t*)0x7fff001fef30 = v7737;

    // 0x141476d7a: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t416;
    *(uint8_t*)0x7fff001fef3e = t417;
    *(uint8_t*)0x7fff001fef3d = t418;
    *(uint8_t*)0x7fff001fef3c = t419;
    *(uint8_t*)0x7fff001fef3b = t420;
    *(uint8_t*)0x7fff001fef3a = t421;
    *(uint8_t*)0x7fff001fef39 = t422;
    *(uint64_t*)0x7fff001fef38 = v7772;

    // 0x141476da0: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t423;
    *(uint8_t*)0x7fff001fef66 = t424;
    *(uint8_t*)0x7fff001fef65 = t425;
    *(uint8_t*)0x7fff001fef64 = t426;
    *(uint8_t*)0x7fff001fef63 = t427;
    *(uint8_t*)0x7fff001fef62 = t428;
    *(uint8_t*)0x7fff001fef61 = t429;
    *(uint64_t*)0x7fff001fef60 = v7831;

    // 0x141476dc0: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t430;
    *(uint8_t*)0x7fff001fef96 = t431;
    *(uint8_t*)0x7fff001fef95 = t432;
    *(uint8_t*)0x7fff001fef94 = t433;
    *(uint8_t*)0x7fff001fef93 = t434;
    *(uint8_t*)0x7fff001fef92 = t435;
    *(uint8_t*)0x7fff001fef91 = t436;
    *(uint64_t*)0x7fff001fef90 = v7866;

    // 0x141476e0d: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t437;
    *(uint8_t*)0x7fff001fef9e = t438;
    *(uint8_t*)0x7fff001fef9d = t439;
    *(uint8_t*)0x7fff001fef9c = t440;
    *(uint8_t*)0x7fff001fef9b = t441;
    *(uint8_t*)0x7fff001fef9a = t442;
    *(uint8_t*)0x7fff001fef99 = t443;
    *(uint64_t*)0x7fff001fef98 = v7967;

    // 0x141476e2d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
    *(uint64_t*)0x7fff001fefb0 = v8002;

    // 0x141476e74: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8085;

    // 0x141476eab: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xde;
    *(uint8_t*)0x7fff001fefe6 = 0xab;
    *(uint8_t*)0x7fff001fefe5 = 0x95;
    *(uint8_t*)0x7fff001fefe4 = 0x8e;
    *(uint8_t*)0x7fff001fefe3 = 0x2f;
    *(uint8_t*)0x7fff001fefe2 = 0x22;
    *(uint8_t*)0x7fff001fefe1 = 0x9b;
    *(uint64_t*)0x7fff001fefe0 = v8142;

    // 0x141476ecb: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x1a;
    *(uint64_t*)0x7fff001fefe8 = v8173;

    // 0x14047cb87: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x14047cb8c;

    // 0x14047cb94: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x14047cb98;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t451;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t451;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t452;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t452;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t453;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t453;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t454;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t454;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t455;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t455;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t456;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t456;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t457;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t457;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t458;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t458;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t459;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t459;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t460;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t460;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t461;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t461;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t462;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t462;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t463;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t463;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t464;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t464;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t465;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t465;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t466;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t466;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t467;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t467;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t468;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t468;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t473;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t473;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t491;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t491;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t492;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t492;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t493;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t493;
```
