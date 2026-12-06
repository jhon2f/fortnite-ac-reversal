# Devirtualized pseudocode — chain driver_1403d0b6b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d0b6b` |
| seed | `0x7626bb3f9bc6b4e2` |
| insns_emulated | `4000` |
| expected_insns | `1078` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1658` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1001 |
| raw mem_writes | 7060 |
| stmts after lifting | 8061 |
| constant-only writes before fold | 7063 |
| constant-only writes after fold  | 7063 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 6386 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.25 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xca
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x165a
```

## CSE common sub-expressions

```
    t1 = (v2973 - v4099)
    t2 = (v4124 - v4099)
    t3 = (v4117 + v4126)
    t4 = (v4150 + v4142)
    t5 = (v4162 + v4126)
    t6 = (v4207 + v4199)
    t7 = (v4473 ^ v4471)
    t8 = (v4475 * v4471)
    t9 = (v4486 >> 0x3c)
   t10 = (v4495 >> 0x20)
   t11 = (v4497 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
   t12 = (v4504 ^ v4482)
   t13 = (v4530 * v4471)
   t14 = (v4545 ^ v4543)
   t15 = (v4547 * v4543)
   t16 = (v4558 >> 0x3c)
   t17 = (v4567 >> 0x20)
   t18 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
   t19 = (v4576 ^ v4554)
   t20 = (v4592 ^ v4590)
   t21 = (v4594 * v4590)
   t22 = (v4605 >> 0x3c)
   t23 = (v4614 >> 0x20)
   t24 = (v4616 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
   t25 = (v4583 * v4543)
   t26 = (v4623 ^ v4601)
   t27 = (v4634 * v4590)
   t28 = (v4641 ^ v4630)
   t29 = (v4654 ^ v4652)
   t30 = (v4656 * v4652)
   t31 = (v4667 >> 0x3c)
   t32 = (v4676 >> 0x20)
   t33 = (v4678 >> (zext<64>(extract<7:0>(v4669)) & 0x3f))
   t34 = (v4692 ^ v4645)
   t35 = (v4685 ^ v4663)
   t36 = (v4701 * v4652)
   t37 = (v4708 ^ v4630)
   t38 = (v4719 ^ v4712)
   t39 = (v4541 ^ v4630)
   t40 = (v4746 + v4728)
   t41 = (v4721 | v4694)
   t42 = concat(0x0, ((v4768 == 1) ? 0x1 : 0x0))
   t43 = (v3608 ^ v4772)
   t44 = (v4774 * v4772)
   t45 = (v4785 >> 0x3c)
   t46 = (v4794 >> 0x20)
   t47 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t48 = (v4803 ^ v4781)
   t49 = (v4810 * v4772)
   t50 = (v4817 ^ v4630)
   t51 = concat(0x0, ((v4836 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4842)
   t53 = (v4867 ^ v4863)
   t54 = (v4869 * v4863)
   t55 = (v4880 >> 0x3c)
   t56 = (v4889 >> 0x20)
   t57 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
   t58 = (v4907 ^ v4905)
   t59 = (v4909 * v4905)
   t60 = (v4920 >> 0x3c)
   t61 = (v4929 >> 0x20)
   t62 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t63 = (v4898 ^ v4876)
   t64 = (v4945 * v4863)
   t65 = (v4938 ^ v4916)
   t66 = (v4956 * v4905)
   t67 = (v4952 ^ v4963)
   t68 = (v4974 ^ v4967)
   t69 = (v4998 ^ v4996)
   t70 = (v5000 * v4996)
   t71 = (v5011 >> 0x3c)
   t72 = (v5020 >> 0x20)
   t73 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t74 = (v5029 ^ v5007)
   t75 = (v5036 * v4996)
   t76 = (v5043 ^ v4963)
   t77 = (v5054 ^ v5047)
   t78 = (v5078 ^ v5076)
   t79 = (v5080 * v5076)
   t80 = (v5091 >> 0x3c)
   t81 = (v5100 >> 0x20)
   t82 = (v5102 >> (zext<64>(extract<7:0>(v5093)) & 0x3f))
   t83 = (v5109 ^ v5087)
   t84 = (v5116 * v5076)
   t85 = (v5123 ^ v4963)
   t86 = (v5134 ^ v5127)
   t87 = (v4748 * v4850)
   t88 = (v5180 - v5156)
   t89 = (v5194 | v4983)
   t90 = (v5196 | v5143)
   t91 = concat(0x0, ((v5208 == 1) ? 0x1 : 0x0))
   t92 = (v5236 ^ v5234)
   t93 = (v5238 * v5234)
   t94 = (v5249 >> 0x3c)
   t95 = (v5245 >> 0x20)
   t96 = (v5260 >> (zext<64>(extract<7:0>(v5253)) & 0x3f))
   t97 = (v5267 ^ v5251)
   t98 = (v5274 * v5234)
   t99 = (v5281 ^ v4963)
  t100 = (v5285 - v5292)
  t101 = (v5308 + v5300)
  t102 = (v5604 - v5366)
  t103 = (v5720 - v5366)
  t104 = (v5743 + v5735)
  t105 = (v5847 - v5839)
  t106 = (v5804 - v5366)
  t107 = (v5946 + v5898)
  t108 = concat(extract<63:8>(v5366), 0x0)
  t109 = (v6260 - v5366)
  t110 = (v6307 + v6299)
  t111 = (v5839 + v3465)
  t112 = (v6341 + v6333)
  t113 = (v6430 - v6423)
  t114 = (v6432 + v6449)
  t115 = (v6451 * v6442)
  t116 = (v6449 - v6453)
  t117 = (v6497 - v6423)
  t118 = (v6482 + v6499)
  t119 = (v6536 + v6499)
  t120 = (v6489 + v6432)
  t121 = (v6453 + v6423)
  t122 = (v6661 + v6653)
  t123 = (v6714 - v6707)
  t124 = (v6716 + v6724)
  t125 = (v6745 * v6726)
  t126 = (v6751 - v6747)
  t127 = (v6753 - v6707)
  t128 = (v6761 + v6724)
  t129 = (v6808 - v6747)
  t130 = (v6747 + v6707)
  t131 = (v6840 + v6832)
  t132 = (v6873 | v6875)
  t133 = (v6478 + v6875)
  t134 = (v6884 - v6877)
  t135 = (v6905 - v6898)
  t136 = (v6907 + v6937)
  t137 = (v6939 * v6457)
  t138 = (v6886 & v6945)
  t139 = (v6963 >> 0x22)
  t140 = zext<?>(v6983)
  t141 = zext<?>(v6999)
  t142 = (v6888 & v6945)
  t143 = zext<?>(v7023)
  t144 = (v7024 << 0x22)
  t145 = (v7032 + v7008)
  t146 = zext<?>(v7049)
  t147 = zext<?>(v7057)
  t148 = zext<?>(v7064)
  t149 = (v6937 - v6941)
  t150 = (v7081 - v6898)
  t151 = (v7039 + v7083)
  t152 = zext<?>(v7125)
  t153 = zext<?>(v7133)
  t154 = (v7159 >> 0x1a)
  t155 = zext<?>(v7168)
  t156 = zext<?>(v7171)
  t157 = concat(0x0, (((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v7213)
  t160 = zext<?>(v7224)
  t161 = zext<?>(v7232)
  t162 = zext<?>(v7241)
  t163 = zext<?>(v7250)
  t164 = (v7242 << 0x1a)
  t165 = (v7134 | v7258)
  t166 = (v7060 >> 0x34)
  t167 = zext<?>(v7299)
  t168 = concat(0x0, (((~(v7316) & ~(v7320)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v7324)
  t170 = concat(0x0, ((v7345 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v7349)
  t172 = zext<?>(v7357)
  t173 = concat(0x0, (((~(v7374) & ~(v7378)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7399)
  t175 = zext<?>(v7408)
  t176 = concat(0x0, ((v7429 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7433)
  t178 = zext<?>(v7441)
  t179 = zext<?>(v7449)
  t180 = zext<?>(v7458)
  t181 = zext<?>(v7467)
  t182 = zext<?>(v7476)
  t183 = (v7485 & v7265)
  t184 = (v7487 + v7083)
  t185 = (v7477 << 0x34)
  t186 = (v7494 + v7502)
  t187 = (v7073 + v6907)
  t188 = (v6941 + v6898)
  t189 = (v7579 + v7571)
  t190 = (v7672 - v7674)
  t191 = (v7688 - v7674)
  t192 = (v7746 | v5056)
  t193 = (v7755 - v7757)
  t194 = concat(extract<63:8>(v7718), 0x1)
  t195 = (v7748 | v4976)
  t196 = concat(extract<63:8>(v7778), ((v7783 == 0) ? 0x1 : 0x0))
  t197 = concat(extract<63:8>(v7778), (((v7783 == 0) ? 0x1 : 0x0) | 0x1))
  t198 = concat(extract<63:8>(v7778), ((((v7783 == 0) ? 0x1 : 0x0) | 0x1) & 0xa5))
  t199 = zext<?>(v7802)
  t200 = (v7814 * v7759)
  t201 = (v7821 + v7757)
  t202 = concat(extract<63:8>(v7595), 0x0)
  t203 = concat(extract<63:8>(v7595), 0x1)
  t204 = (v8070 - v8072)
  t205 = (v8082 * v8074)
  t206 = (v8090 - v8084)
  t207 = (v8072 + v8084)
  t208 = (v8074 - v8084)
  t209 = (v8167 + v4728)
  t210 = (v8194 * v8196)
  t211 = (v8202 * v8196)
  t212 = (v8208 + v8204)
  t213 = (v8230 + v8222)
  t214 = (v8252 + v8244)
  t215 = (v8274 + v8266)
  t216 = (v8296 + v8288)
  t217 = (v8198 + v3543)
  t218 = (v8358 + v8350)
  t219 = (v8360 + v7916)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2054)
  t235 = extract<55:48>(v2054)
  t236 = extract<47:40>(v2054)
  t237 = extract<39:32>(v2054)
  t238 = extract<31:24>(v2054)
  t239 = extract<23:16>(v2054)
  t240 = extract<15:8>(v2054)
  t241 = extract<63:56>(v2058)
  t242 = extract<55:48>(v2058)
  t243 = extract<47:40>(v2058)
  t244 = extract<39:32>(v2058)
  t245 = extract<31:24>(v2058)
  t246 = extract<23:16>(v2058)
  t247 = extract<15:8>(v2058)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2053)
  t263 = extract<55:48>(v2053)
  t264 = extract<47:40>(v2053)
  t265 = extract<39:32>(v2053)
  t266 = extract<31:24>(v2053)
  t267 = extract<23:16>(v2053)
  t268 = extract<15:8>(v2053)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2403)
  t284 = extract<55:48>(v2403)
  t285 = extract<47:40>(v2403)
  t286 = extract<39:32>(v2403)
  t287 = extract<31:24>(v2403)
  t288 = extract<23:16>(v2403)
  t289 = extract<15:8>(v2403)
  t290 = extract<63:56>(v2059)
  t291 = extract<55:48>(v2059)
  t292 = extract<47:40>(v2059)
  t293 = extract<39:32>(v2059)
  t294 = extract<31:24>(v2059)
  t295 = extract<23:16>(v2059)
  t296 = extract<15:8>(v2059)
  t297 = extract<63:56>(v2049)
  t298 = extract<55:48>(v2049)
  t299 = extract<47:40>(v2049)
  t300 = extract<39:32>(v2049)
  t301 = extract<31:24>(v2049)
  t302 = extract<23:16>(v2049)
  t303 = extract<15:8>(v2049)
  t304 = extract<63:56>(v3478)
  t305 = extract<55:48>(v3478)
  t306 = extract<47:40>(v3478)
  t307 = extract<39:32>(v3478)
  t308 = extract<31:24>(v3478)
  t309 = extract<23:16>(v3478)
  t310 = extract<15:8>(v3478)
  t311 = extract<63:56>(v3491)
  t312 = extract<55:48>(v3491)
  t313 = extract<47:40>(v3491)
  t314 = extract<39:32>(v3491)
  t315 = extract<31:24>(v3491)
  t316 = extract<23:16>(v3491)
  t317 = extract<15:8>(v3491)
  t318 = extract<63:56>(v3517)
  t319 = extract<55:48>(v3517)
  t320 = extract<47:40>(v3517)
  t321 = extract<39:32>(v3517)
  t322 = extract<31:24>(v3517)
  t323 = extract<23:16>(v3517)
  t324 = extract<15:8>(v3517)
  t325 = extract<63:56>(v3530)
  t326 = extract<55:48>(v3530)
  t327 = extract<47:40>(v3530)
  t328 = extract<39:32>(v3530)
  t329 = extract<31:24>(v3530)
  t330 = extract<23:16>(v3530)
  t331 = extract<15:8>(v3530)
  t332 = extract<63:56>(v3556)
  t333 = extract<55:48>(v3556)
  t334 = extract<47:40>(v3556)
  t335 = extract<39:32>(v3556)
  t336 = extract<31:24>(v3556)
  t337 = extract<23:16>(v3556)
  t338 = extract<15:8>(v3556)
  t339 = extract<63:56>(v3569)
  t340 = extract<55:48>(v3569)
  t341 = extract<47:40>(v3569)
  t342 = extract<39:32>(v3569)
  t343 = extract<31:24>(v3569)
  t344 = extract<23:16>(v3569)
  t345 = extract<15:8>(v3569)
  t346 = extract<63:56>(v3582)
  t347 = extract<55:48>(v3582)
  t348 = extract<47:40>(v3582)
  t349 = extract<39:32>(v3582)
  t350 = extract<31:24>(v3582)
  t351 = extract<23:16>(v3582)
  t352 = extract<15:8>(v3582)
  t353 = extract<63:56>(v3595)
  t354 = extract<55:48>(v3595)
  t355 = extract<47:40>(v3595)
  t356 = extract<39:32>(v3595)
  t357 = extract<31:24>(v3595)
  t358 = extract<23:16>(v3595)
  t359 = extract<15:8>(v3595)
  t360 = extract<63:56>(v3636)
  t361 = extract<55:48>(v3636)
  t362 = extract<47:40>(v3636)
  t363 = extract<39:32>(v3636)
  t364 = extract<31:24>(v3636)
  t365 = extract<23:16>(v3636)
  t366 = extract<15:8>(v3636)
  t367 = extract<63:56>(v4728)
  t368 = extract<55:48>(v4728)
  t369 = extract<47:40>(v4728)
  t370 = extract<39:32>(v4728)
  t371 = extract<31:24>(v4728)
  t372 = extract<23:16>(v4728)
  t373 = extract<15:8>(v4728)
  t374 = (v4821 - v4828)
  t375 = (extract<31:0>(v4840) & extract<31:0>(v4770))
  t376 = extract<63:56>(v4843)
  t377 = extract<55:48>(v4843)
  t378 = extract<47:40>(v4843)
  t379 = extract<39:32>(v4843)
  t380 = extract<31:24>(v4842)
  t381 = extract<23:16>(v4842)
  t382 = extract<15:8>(v4842)
  t383 = extract<63:56>(v4976)
  t384 = extract<55:48>(v4976)
  t385 = extract<47:40>(v4976)
  t386 = extract<39:32>(v4976)
  t387 = extract<31:24>(v4976)
  t388 = extract<23:16>(v4976)
  t389 = extract<15:8>(v4976)
  t390 = extract<63:56>(v5056)
  t391 = extract<55:48>(v5056)
  t392 = extract<47:40>(v5056)
  t393 = extract<39:32>(v5056)
  t394 = extract<31:24>(v5056)
  t395 = extract<23:16>(v5056)
  t396 = extract<15:8>(v5056)
  t397 = extract<63:56>(v5136)
  t398 = extract<55:48>(v5136)
  t399 = extract<47:40>(v5136)
  t400 = extract<39:32>(v5136)
  t401 = extract<31:24>(v5136)
  t402 = extract<23:16>(v5136)
  t403 = extract<15:8>(v5136)
  t404 = extract<63:56>(v5366)
  t405 = extract<55:48>(v5366)
  t406 = extract<47:40>(v5366)
  t407 = extract<39:32>(v5366)
  t408 = extract<31:24>(v5366)
  t409 = extract<23:16>(v5366)
  t410 = extract<15:8>(v5366)
  t411 = extract<63:56>(v6380)
  t412 = extract<55:48>(v6380)
  t413 = extract<47:40>(v6380)
  t414 = extract<39:32>(v6380)
  t415 = extract<31:24>(v6380)
  t416 = extract<23:16>(v6380)
  t417 = extract<15:8>(v6380)
  t418 = extract<63:56>(v6686)
  t419 = extract<55:48>(v6686)
  t420 = extract<47:40>(v6686)
  t421 = extract<39:32>(v6686)
  t422 = extract<31:24>(v6686)
  t423 = extract<23:16>(v6686)
  t424 = extract<15:8>(v6686)
  t425 = extract<63:56>(v6457)
  t426 = extract<55:48>(v6457)
  t427 = extract<47:40>(v6457)
  t428 = extract<39:32>(v6457)
  t429 = extract<63:56>(v6854)
  t430 = extract<55:48>(v6854)
  t431 = extract<47:40>(v6854)
  t432 = extract<39:32>(v6854)
  t433 = extract<31:24>(v6854)
  t434 = extract<23:16>(v6854)
  t435 = extract<15:8>(v6854)
  t436 = extract<63:56>(v6907)
  t437 = extract<55:48>(v6907)
  t438 = extract<47:40>(v6907)
  t439 = extract<39:32>(v6907)
  t440 = extract<31:24>(v6907)
  t441 = extract<23:16>(v6907)
  t442 = extract<15:8>(v6907)
  t443 = (0x35267209 | extract<31:0>(v6965))
  t444 = (v6956 - v6949)
  t445 = ((0x35267209 + extract<31:0>(v6965)) + zext<?>(v6993))
  t446 = (v6956 - v7008)
  t447 = (v6999 - (v6983 + zext<?>(v7017)))
  t448 = (0xa1172d36 | extract<31:0>(v6875))
  t449 = extract<31:0>((v6478 + v6875))
  t450 = (v7057 - v7049)
  t451 = extract<63:56>(v7083)
  t452 = extract<55:48>(v7083)
  t453 = extract<47:40>(v7083)
  t454 = extract<39:32>(v7083)
  t455 = extract<31:24>(v7083)
  t456 = extract<23:16>(v7083)
  t457 = extract<15:8>(v7083)
  t458 = (v7057 & 0x3ffffff)
  t459 = (v7064 & 0x3ffffff)
  t460 = extract<31:0>((v7143 + v7161))
  t461 = (0x26720928 | extract<31:0>(v7161))
  t462 = (0x1172d36 - v7125)
  t463 = (v7133 - v7125)
  t464 = (v7168 + extract<31:0>(v7194))
  t465 = (v7213 & 0x3ffffff)
  t466 = (v7213 - v7171)
  t467 = (v7232 - extract<31:0>(v7211))
  t468 = (0x3ffffff & v7241)
  t469 = extract<63:56>(v7272)
  t470 = extract<55:48>(v7272)
  t471 = extract<47:40>(v7272)
  t472 = extract<39:32>(v7272)
  t473 = extract<31:24>(v7272)
  t474 = extract<23:16>(v7272)
  t475 = extract<15:8>(v7272)
  t476 = (0xd49 | extract<31:0>(v7272))
  t477 = (0x2720928 - v7224)
  t478 = (extract<31:0>(v7161) + extract<31:0>(v7194))
  t479 = (v7324 & 0x3ffffff)
  t480 = (extract<31:0>(v7347) & extract<31:0>(v7194))
  t481 = (v7349 | extract<31:0>(v7322))
  t482 = (v7250 - v7224)
  t483 = (v7171 + extract<31:0>(v7211))
  t484 = -(v7399)
  t485 = (v7408 & 0x3ffffff)
  t486 = (extract<31:0>(v7431) & extract<31:0>(v7211))
  t487 = (v7433 | extract<31:0>(v7380))
  t488 = (v7441 + v7299)
  t489 = (0xd49 + extract<31:0>(v7272))
  t490 = (v7458 + v7357)
  t491 = (v7467 - v7449)
  t492 = ((((v7783 == 0) ? 0x1 : 0x0) | 0x1) & 0xa5)
  t493 = zext<?>(v7801)
  t494 = extract<63:56>(v7916)
  t495 = extract<55:48>(v7916)
  t496 = extract<47:40>(v7916)
  t497 = extract<39:32>(v7916)
  t498 = extract<31:24>(v7916)
  t499 = extract<23:16>(v7916)
  t500 = extract<15:8>(v7916)
  t501 = extract<63:56>(v7929)
  t502 = extract<55:48>(v7929)
  t503 = extract<47:40>(v7929)
  t504 = extract<39:32>(v7929)
  t505 = extract<31:24>(v7929)
  t506 = extract<23:16>(v7929)
  t507 = extract<15:8>(v7929)
  t508 = extract<63:56>(v7942)
  t509 = extract<55:48>(v7942)
  t510 = extract<47:40>(v7942)
  t511 = extract<39:32>(v7942)
  t512 = extract<31:24>(v7942)
  t513 = extract<23:16>(v7942)
  t514 = extract<15:8>(v7942)
  t515 = extract<63:56>(v7595)
  t516 = extract<55:48>(v7595)
  t517 = extract<47:40>(v7595)
  t518 = extract<39:32>(v7595)
  t519 = extract<31:24>(v7595)
  t520 = extract<23:16>(v7595)
  t521 = extract<15:8>(v7595)
  t522 = extract<63:56>(v7738)
  t523 = extract<55:48>(v7738)
  t524 = extract<47:40>(v7738)
  t525 = extract<39:32>(v7738)
  t526 = extract<31:24>(v7738)
  t527 = extract<23:16>(v7738)
  t528 = extract<15:8>(v7738)
  t529 = extract<63:56>(v7825)
  t530 = extract<55:48>(v7825)
  t531 = extract<47:40>(v7825)
  t532 = extract<39:32>(v7825)
  t533 = extract<31:24>(v7825)
  t534 = extract<23:16>(v7825)
  t535 = extract<15:8>(v7825)
  t536 = extract<63:56>(v8146)
  t537 = extract<55:48>(v8146)
  t538 = extract<47:40>(v8146)
  t539 = extract<39:32>(v8146)
  t540 = extract<31:24>(v8146)
  t541 = extract<23:16>(v8146)
  t542 = extract<15:8>(v8146)
  t543 = extract<63:56>(v8175)
  t544 = extract<55:48>(v8175)
  t545 = extract<47:40>(v8175)
  t546 = extract<39:32>(v8175)
  t547 = extract<31:24>(v8175)
  t548 = extract<23:16>(v8175)
  t549 = extract<15:8>(v8175)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141eef9ae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ebf6c6: mov rbp, rsp
    rbp = v2783;

    // 0x140ebf6d0: mov r13, r12
    r13 = v2673;

    // 0x140ebf6d3: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x140ebf71b: mov rsi, qword ptr [r13 + 0xa8]
    rsi = v2315;

    // 0x140ebf776: mov rdx, r8
    rdx = v2973;

    // 0x140ebf793: imul rdi, rax
    rdi = v3006;

    // 0x140ebf7d1: mov rax, rdi
    rax = v3093;

    // 0x140ebf7e4: mov rax, qword ptr [r13 + 0xf0]
    rax = v2406;

    // 0x140ebf7ff: mov rdx, rcx
    rdx = v3134;

    // 0x140ebf802: mov r15, rcx
    r15 = v3134;

    // 0x140ebf805: xor rdx, rax
    rdx = v3136;

    // 0x140ebf80c: mov rcx, rdx
    rcx = v3149;

    // 0x140ebf813: mov rsi, rdx
    rsi = v3149;

    // 0x140ebf82a: mov r11, r15
    r11 = v3140;

    // 0x140ebf82d: xor r11, rdx
    r11 = v3185;

    // 0x140ebf834: mov rcx, r11
    rcx = v3196;

    // 0x140ebf83b: mov r10, r11
    r10 = v3196;

    // 0x140ebf85d: mov rdx, r15
    rdx = v3140;

    // 0x140ebf864: xor rdx, rax
    rdx = v3247;

    // 0x140ebf86b: mov rcx, rdx
    rcx = v3269;

    // 0x140ebf872: mov r11, rdx
    r11 = v3269;

    // 0x140ebf8c2: mov r11, qword ptr [rbp - 0x18]
    r11 = v2883;

    // 0x140ebf8cc: or rax, rcx
    rax = v3300;

    // 0x140ebf8e4: mov rdx, r15
    rdx = v3140;

    // 0x140ebf8e7: xor rdx, r10
    rdx = v3412;

    // 0x140ebf8ee: mov rcx, rdx
    rcx = v3423;

    // 0x140ebf8f5: mov rax, rdx
    rax = v3423;

    // 0x140ebf8ff: mov rcx, r13
    rcx = v2805;

    // 0x140ebf909: mov r13, qword ptr [r13]
    r13 = v2710;

    // 0x140ebf914: mov r15, qword ptr [rcx + 8]
    r15 = v2048;

    // 0x140ebf91c: mov r15, qword ptr [rcx + 0x30]
    r15 = v2050;

    // 0x140ebf92f: mov r15, qword ptr [rcx + 0x50]
    r15 = v2054;

    // 0x140ebf937: mov r15, qword ptr [rcx + 0x88]
    r15 = v2058;

    // 0x140ebf942: mov r15, qword ptr [rcx + 0xc0]
    r15 = v2390;

    // 0x140ebf950: mov r15, qword ptr [rcx + 0xe8]
    r15 = v2051;

    // 0x140ebf95e: mov r15, qword ptr [rcx + 0xf8]
    r15 = v2053;

    // 0x140ebf96c: mov r15, qword ptr [rcx + 0x100]
    r15 = v2055;

    // 0x140ebf97a: mov r15, qword ptr [rcx + 0x150]
    r15 = v2403;

    // 0x140ebf988: mov r13, qword ptr [rcx + 0x158]
    r13 = v2059;

    // 0x140ebf9ab: mov r15, qword ptr [rcx + 0x170]
    r15 = v2049;

    // 0x140ebf9b9: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x140ebf9c7: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3052;

    // 0x140ebf9ce: mov r15, qword ptr [rbp - 0x78]
    r15 = v3016;

    // 0x140ebfa0b: imul rbx, r15
    rbx = v3113;

    // 0x140ebfa1c: mov r10, qword ptr [rbp - 0x80]
    r10 = v2807;

    // 0x140ebfa43: imul rdx, r15
    rdx = v3782;

    // 0x140ebfa4a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2944;

    // 0x140ebfa7e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2883;

    // 0x140ebfa8f: mov rax, rdx
    rax = v3869;

    // 0x140ebfaef: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3543;

    // 0x140ebfaf6: mov rcx, rsi
    rcx = v4003;

    // 0x140ebfb1c: mov r14, qword ptr [rbp - 0x60]
    r14 = v2902;

    // 0x140ebfb24: sub rax, rdx
    rax = v4042;

    // 0x140ebfb34: add rdx, r8
    rdx = v2973;

    // 0x140ebfb46: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3569;

    // 0x140ebfb4d: sub r8, r9
    r8 = t1;

    // 0x140ebfb50: mov r11, qword ptr [rbp - 0x38]
    r11 = v2870;

    // 0x140ebfb65: mov rcx, rsi
    rcx = v4003;

    // 0x140ebfb68: sub rcx, r9
    rcx = t2;

    // 0x140ebfb6b: add rax, rcx
    rax = t3;

    // 0x140ebfb6e: sub rax, r8
    rax = v4134;

    // 0x140ebfb7b: add rdx, rax
    rdx = t4;

    // 0x140ebfb8b: add rax, rcx
    rax = t5;

    // 0x140ebfb8e: sub rax, r8
    rax = v4169;

    // 0x140ebfb91: lea rcx, [r8 + r9]
    rcx = v4099;

    // 0x140ebfb99: add rcx, rdx
    rcx = v4185;

    // 0x140ebfb9c: sub rax, rdx
    rax = v4177;

    // 0x140ebfba9: add rdx, rax
    rdx = t6;

    // 0x140ebfbbe: mov rdx, r10
    rdx = v3763;

    // 0x140ebfbc4: mov r9, qword ptr [rbp - 0x48]
    r9 = v2977;

    // 0x140ebfbdc: add rcx, rax
    rcx = v4227;

    // 0x140ebfbdf: mov r10, qword ptr [rbp - 0x10]
    r10 = v3347;

    // 0x140ebfbe6: mov r9, rcx
    r9 = v4258;

    // 0x140ebfc07: mov r10, rdx
    r10 = v4225;

    // 0x140ebfc0d: sub rcx, rax
    rcx = v4303;

    // 0x140ebfc20: add r9, rax
    r9 = v4329;

    // 0x140ebfc27: add r9, rdx
    r9 = v4337;

    // 0x140ebfc4b: mov rcx, rsi
    rcx = v4003;

    // 0x140ebfc55: sub rcx, r8
    rcx = v4387;

    // 0x140ebfc68: mov r12, r10
    r12 = v4301;

    // 0x140ebfc72: sub rdx, rax
    rdx = v4427;

    // 0x140ebfc82: add rax, r8
    rax = v4221;

    // 0x140ebfc89: mov r8, rcx
    r8 = v4465;

    // 0x140ebfc96: mov rsi, r13
    rsi = v3608;

    // 0x140ebfc99: xor rsi, rdx
    rsi = t7;

    // 0x140ebfc9c: imul rsi, rdx
    rsi = t8;

    // 0x140ebfca0: mov rcx, rsi
    rcx = v4482;

    // 0x140ebfca3: shr rcx, 0x3c
    rcx = t9;

    // 0x140ebfca7: mov rdi, rsi
    rdi = v4482;

    // 0x140ebfcaa: shr rdi, 0x20
    rdi = t10;

    // 0x140ebfcae: shr rdi, cl
    rdi = t11;

    // 0x140ebfcb1: add r8, rax
    r8 = v4457;

    // 0x140ebfcbb: xor rdi, rsi
    rdi = t12;

    // 0x140ebfcbe: imul rdi, rdx
    rdi = t13;

    // 0x140ebfcc2: mov r9, rdi
    r9 = v4537;

    // 0x140ebfccf: mov rsi, r13
    rsi = v3608;

    // 0x140ebfcd2: xor rsi, rax
    rsi = t14;

    // 0x140ebfcd5: imul rsi, rax
    rsi = t15;

    // 0x140ebfcd9: mov rcx, rsi
    rcx = v4554;

    // 0x140ebfcdc: shr rcx, 0x3c
    rcx = t16;

    // 0x140ebfce0: mov rdx, rsi
    rdx = v4554;

    // 0x140ebfce3: shr rdx, 0x20
    rdx = t17;

    // 0x140ebfce7: shr rdx, cl
    rdx = t18;

    // 0x140ebfcea: xor rdx, rsi
    rdx = t19;

    // 0x140ebfcf7: mov r8, r13
    r8 = v3608;

    // 0x140ebfcfa: xor r8, rdi
    r8 = t20;

    // 0x140ebfcfd: imul r8, rdi
    r8 = t21;

    // 0x140ebfd01: mov rcx, r8
    rcx = v4601;

    // 0x140ebfd04: shr rcx, 0x3c
    rcx = t22;

    // 0x140ebfd08: mov rsi, r8
    rsi = v4601;

    // 0x140ebfd0b: shr rsi, 0x20
    rsi = t23;

    // 0x140ebfd0f: shr rsi, cl
    rsi = t24;

    // 0x140ebfd12: imul rdx, rax
    rdx = t25;

    // 0x140ebfd16: xor rsi, r8
    rsi = t26;

    // 0x140ebfd19: imul rsi, rdi
    rsi = t27;

    // 0x140ebfd1d: xor rsi, rdx
    rsi = t28;

    // 0x140ebfd2a: mov rdi, r13
    rdi = v3608;

    // 0x140ebfd2d: xor rdi, rax
    rdi = t29;

    // 0x140ebfd30: imul rdi, rax
    rdi = t30;

    // 0x140ebfd34: mov rcx, rdi
    rcx = v4663;

    // 0x140ebfd37: shr rcx, 0x3c
    rcx = t31;

    // 0x140ebfd3b: mov r8, rdi
    r8 = v4663;

    // 0x140ebfd3e: shr r8, 0x20
    r8 = t32;

    // 0x140ebfd42: shr r8, cl
    r8 = t33;

    // 0x140ebfd4f: xor rcx, rsi
    rcx = t34;

    // 0x140ebfd52: xor r8, rdi
    r8 = t35;

    // 0x140ebfd55: imul r8, rax
    r8 = t36;

    // 0x140ebfd59: xor r8, rdx
    r8 = t37;

    // 0x140ebfd66: xor rdi, r8
    rdi = t38;

    // 0x140ebfd69: xor r9, rdx
    r9 = t39;

    // 0x140ebfd7d: add rax, r9
    rax = t40;

    // 0x140ebfd82: or rdi, rcx
    rdi = t41;

    // 0x140ebfd85: sete sil
    rsi = t42;

    // 0x140ebfd93: xor r13, rdi
    r13 = t43;

    // 0x140ebfd96: imul r13, rdi
    r13 = t44;

    // 0x140ebfd9a: mov rcx, r13
    rcx = v4781;

    // 0x140ebfd9d: shr rcx, 0x3c
    rcx = t45;

    // 0x140ebfda1: mov r8, r13
    r8 = v4781;

    // 0x140ebfda4: shr r8, 0x20
    r8 = t46;

    // 0x140ebfda8: shr r8, cl
    r8 = t47;

    // 0x140ebfdab: xor r8, r13
    r8 = t48;

    // 0x140ebfdae: imul r8, rdi
    r8 = t49;

    // 0x140ebfdb2: xor r8, rdx
    r8 = t50;

    // 0x140ebfdc7: sete cl
    rcx = t51;

    // 0x140ebfdca: and ecx, esi
    rcx = t52;

    // 0x140ebfdcc: mov rbx, rcx
    rbx = v4843;

    // 0x140ebfddd: mov r13, qword ptr [rbp - 0x40]
    r13 = v3530;

    // 0x140ebfde1: mov r8, r13
    r8 = v4865;

    // 0x140ebfde4: xor r8, rdi
    r8 = t53;

    // 0x140ebfde7: imul r8, rdi
    r8 = t54;

    // 0x140ebfdeb: mov rcx, r8
    rcx = v4876;

    // 0x140ebfdee: shr rcx, 0x3c
    rcx = t55;

    // 0x140ebfdf2: mov rsi, r8
    rsi = v4876;

    // 0x140ebfdf5: shr rsi, 0x20
    rsi = t56;

    // 0x140ebfdf9: shr rsi, cl
    rsi = t57;

    // 0x140ebfe06: mov r10, r13
    r10 = v4865;

    // 0x140ebfe09: xor r10, r9
    r10 = t58;

    // 0x140ebfe0c: imul r10, r9
    r10 = t59;

    // 0x140ebfe10: mov rcx, r10
    rcx = v4916;

    // 0x140ebfe13: shr rcx, 0x3c
    rcx = t60;

    // 0x140ebfe17: mov rdx, r10
    rdx = v4916;

    // 0x140ebfe1a: shr rdx, 0x20
    rdx = t61;

    // 0x140ebfe1e: shr rdx, cl
    rdx = t62;

    // 0x140ebfe21: xor rsi, r8
    rsi = t63;

    // 0x140ebfe24: imul rsi, rdi
    rsi = t64;

    // 0x140ebfe28: xor rdx, r10
    rdx = t65;

    // 0x140ebfe2b: imul rdx, r9
    rdx = t66;

    // 0x140ebfe2f: xor rsi, rdx
    rsi = t67;

    // 0x140ebfe3c: xor rcx, rsi
    rcx = t68;

    // 0x140ebfe3f: mov r9, rcx
    r9 = v4976;

    // 0x140ebfe53: mov rdi, r13
    rdi = v4865;

    // 0x140ebfe56: xor rdi, rsi
    rdi = t69;

    // 0x140ebfe59: imul rdi, rsi
    rdi = t70;

    // 0x140ebfe5d: mov rcx, rdi
    rcx = v5007;

    // 0x140ebfe60: shr rcx, 0x3c
    rcx = t71;

    // 0x140ebfe64: mov r8, rdi
    r8 = v5007;

    // 0x140ebfe67: shr r8, 0x20
    r8 = t72;

    // 0x140ebfe6b: shr r8, cl
    r8 = t73;

    // 0x140ebfe6e: xor r8, rdi
    r8 = t74;

    // 0x140ebfe71: imul r8, rsi
    r8 = t75;

    // 0x140ebfe75: xor r8, rdx
    r8 = t76;

    // 0x140ebfe82: xor rcx, r8
    rcx = t77;

    // 0x140ebfe85: mov r10, rcx
    r10 = v5056;

    // 0x140ebfe99: mov rdi, r13
    rdi = v4865;

    // 0x140ebfe9c: xor rdi, rsi
    rdi = t78;

    // 0x140ebfe9f: imul rdi, rsi
    rdi = t79;

    // 0x140ebfea3: mov rcx, rdi
    rcx = v5087;

    // 0x140ebfea6: shr rcx, 0x3c
    rcx = t80;

    // 0x140ebfeaa: mov r8, rdi
    r8 = v5087;

    // 0x140ebfead: shr r8, 0x20
    r8 = t81;

    // 0x140ebfeb1: shr r8, cl
    r8 = t82;

    // 0x140ebfeb4: xor r8, rdi
    r8 = t83;

    // 0x140ebfeb7: imul r8, rsi
    r8 = t84;

    // 0x140ebfebb: xor r8, rdx
    r8 = t85;

    // 0x140ebfec8: xor rcx, r8
    rcx = t86;

    // 0x140ebfecb: mov rdi, rcx
    rdi = v5136;

    // 0x140ebfed5: imul rax, rbx
    rax = t87;

    // 0x140ebfeed: sub rsi, rax
    rsi = t88;

    // 0x140ebfef4: mov rcx, r10
    rcx = v5063;

    // 0x140ebfef7: or rcx, r9
    rcx = t89;

    // 0x140ebfefa: or rcx, rdi
    rcx = t90;

    // 0x140ebff02: sete cl
    rcx = t91;

    // 0x140ebff08: mov r10, rcx
    r10 = v5214;

    // 0x140ebff19: mov r8, r13
    r8 = v4865;

    // 0x140ebff1c: xor r8, rdi
    r8 = t92;

    // 0x140ebff1f: imul r8, rdi
    r8 = t93;

    // 0x140ebff23: mov rcx, r8
    rcx = v5245;

    // 0x140ebff26: mov r9, r8
    r9 = v5245;

    // 0x140ebff29: shr rcx, 0x3c
    rcx = t94;

    // 0x140ebff2d: shr r8, 0x20
    r8 = t95;

    // 0x140ebff31: shr r8, cl
    r8 = t96;

    // 0x140ebff34: xor r8, r9
    r8 = t97;

    // 0x140ebff37: imul r8, rdi
    r8 = t98;

    // 0x140ebff3b: xor r8, rdx
    r8 = t99;

    // 0x140ebff3e: add rsi, rax
    rsi = v5156;

    // 0x140ebff41: sub r8, rsi
    r8 = t100;

    // 0x140ebff4e: add rax, r8
    rax = t101;

    // 0x140ebff55: mov r10, rax
    r10 = v5318;

    // 0x140ebff62: mov r13, qword ptr [rbp - 0x98]
    r13 = v3504;

    // 0x140ebff69: mov rdx, r13
    rdx = v5326;

    // 0x140ebff73: mov rcx, rdx
    rcx = v5337;

    // 0x140ebff7a: mov rdi, rdx
    rdi = v5337;

    // 0x140ebff84: add r10, rsi
    r10 = v5292;

    // 0x140ebff98: mov rsi, r13
    rsi = v5326;

    // 0x140ebffa2: mov rcx, rsi
    rcx = v5396;

    // 0x140ebffa9: mov rdx, rsi
    rdx = v5396;

    // 0x140ebffd4: mov r8, r13
    r8 = v5326;

    // 0x140ebffde: mov rcx, r8
    rcx = v5463;

    // 0x140ebffe5: mov rsi, r8
    rsi = v5463;

    // 0x140ec0003: mov r8, r13
    r8 = v5326;

    // 0x140ec000d: mov rcx, r8
    rcx = v5521;

    // 0x140ec0014: mov r9, r8
    r9 = v5521;

    // 0x140ec004b: mov r11, r12
    r11 = v4425;

    // 0x140ec0058: sub rax, r10
    rax = t102;

    // 0x140ec006f: mov r8, rdi
    r8 = v5645;

    // 0x140ec007c: mov rdi, r13
    rdi = v5326;

    // 0x140ec0086: mov rcx, rdi
    rcx = v5660;

    // 0x140ec008d: mov r9, rdi
    r9 = v5660;

    // 0x140ec009a: mov rbx, r8
    rbx = v5689;

    // 0x140ec00ab: sub r9, r10
    r9 = t103;

    // 0x140ec00ae: sub r9, rax
    r9 = v5727;

    // 0x140ec00bb: add r8, r9
    r8 = t104;

    // 0x140ec00c8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3140;

    // 0x140ec00cc: xor rsi, rdx
    rsi = v5753;

    // 0x140ec00d3: mov rcx, rsi
    rcx = v5764;

    // 0x140ec00da: mov r9, rsi
    r9 = v5764;

    // 0x140ec00f3: mov r12, qword ptr [rbp - 0x50]
    r12 = v2944;

    // 0x140ec0105: add rdx, r10
    rdx = v5366;

    // 0x140ec0112: sub r11, rdx
    r11 = t105;

    // 0x140ec0120: sub r9, r10
    r9 = t106;

    // 0x140ec0123: sub r9, rax
    r9 = v5874;

    // 0x140ec0126: sub r9, r8
    r9 = v5882;

    // 0x140ec0129: sub r9, r11
    r9 = v5890;

    // 0x140ec0136: mov r14, r13
    r14 = v5326;

    // 0x140ec0140: mov rcx, r14
    rcx = v5917;

    // 0x140ec0147: mov rsi, r14
    rsi = v5917;

    // 0x140ec015b: add rdi, r9
    rdi = t107;

    // 0x140ec016f: mov rbx, r13
    rbx = v5326;

    // 0x140ec0179: mov rcx, rbx
    rcx = v5978;

    // 0x140ec0180: mov r14, rbx
    r14 = v5978;

    // 0x140ec01be: mov rbx, r13
    rbx = v5326;

    // 0x140ec01c8: mov rcx, rbx
    rcx = v6074;

    // 0x140ec01cf: mov r14, rbx
    r14 = v6074;

    // 0x140ec0202: mov rbx, r13
    rbx = v5326;

    // 0x140ec020c: mov rcx, rbx
    rcx = v6148;

    // 0x140ec0213: mov r14, rbx
    r14 = v6148;

    // 0x140ec0234: sete r10b
    r10 = t108;

    // 0x140ec024d: mov rcx, r13
    rcx = v6220;

    // 0x140ec0254: mov r14, r13
    r14 = v6220;

    // 0x140ec0268: sub r14, qword ptr [rbp - 0x58]
    r14 = t109;

    // 0x140ec026c: sub r14, rax
    r14 = v6267;

    // 0x140ec026f: sub r14, r8
    r14 = v6275;

    // 0x140ec0272: sub r14, r11
    r14 = v6283;

    // 0x140ec0275: sub r14, rdi
    r14 = v6291;

    // 0x140ec0282: add rax, r14
    rax = t110;

    // 0x140ec0285: add rdx, qword ptr [rbp - 0xb8]
    rdx = t111;

    // 0x140ec028c: add rdx, r11
    rdx = v6317;

    // 0x140ec028f: add rdx, rdi
    rdx = v6325;

    // 0x140ec029c: add rsi, rdx
    rsi = t112;

    // 0x140ec02b0: mov rbx, rcx
    rbx = v6367;

    // 0x140ec02b3: add rsi, rax
    rsi = v6343;

    // 0x140ec02ba: mov rax, qword ptr [rbp - 0x18]
    rax = v5214;

    // 0x140ec02be: or rax, qword ptr [rbp - 0x10]
    rax = v5162;

    // 0x140ec02d0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x140ec02d7: mov r10, qword ptr [rbp - 0x30]
    r10 = v3478;

    // 0x140ec02db: sub r10, rsi
    r10 = t113;

    // 0x140ec02de: mov rcx, rax
    rcx = v6401;

    // 0x140ec02e1: or rcx, qword ptr [rbp - 0x48]
    rcx = v4843;

    // 0x140ec02ef: lea rdx, [r10 + rax]
    rdx = t114;

    // 0x140ec02f3: imul rdx, rcx
    rdx = t115;

    // 0x140ec02f7: mov r11, rcx
    r11 = v6442;

    // 0x140ec02fc: mov r8, rdi
    r8 = v6421;

    // 0x140ec0305: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4086;

    // 0x140ec030c: mov rdi, r12
    rdi = v6478;

    // 0x140ec0312: sub rax, rdx
    rax = t116;

    // 0x140ec0315: mov r9, rax
    r9 = v6489;

    // 0x140ec0318: sub r9, rsi
    r9 = t117;

    // 0x140ec031b: add rdi, r9
    rdi = t118;

    // 0x140ec0321: mov r14, r8
    r14 = v6461;

    // 0x140ec032a: mov r8, r12
    r8 = v6478;

    // 0x140ec0330: add r8, r9
    r8 = t119;

    // 0x140ec0333: add rax, r10
    rax = t120;

    // 0x140ec0336: add rdx, rsi
    rdx = t121;

    // 0x140ec0339: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5689;

    // 0x140ec033d: or rcx, qword ptr [rbp - 0x40]
    rcx = v5614;

    // 0x140ec0345: mov r10, rcx
    r10 = v6569;

    // 0x140ec034c: sub r8, rdi
    r8 = v6543;

    // 0x140ec034f: sub rax, rdi
    rax = v6551;

    // 0x140ec0352: add rdx, rdi
    rdx = v6559;

    // 0x140ec0355: mov r9, qword ptr [rbp - 0x28]
    r9 = v6018;

    // 0x140ec0359: mov rcx, r9
    rcx = v6617;

    // 0x140ec035c: mov r15, qword ptr [rbp - 0x20]
    r15 = v5857;

    // 0x140ec0360: or rcx, r15
    rcx = v6621;

    // 0x140ec036b: sub rax, r8
    rax = v6601;

    // 0x140ec036e: add rdx, r8
    rdx = v6609;

    // 0x140ec037b: add rcx, rdx
    rcx = t122;

    // 0x140ec0389: add rcx, rax
    rcx = v6663;

    // 0x140ec039d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3491;

    // 0x140ec03a1: sub rsi, rax
    rsi = t123;

    // 0x140ec03ae: add rsi, rcx
    rsi = t124;

    // 0x140ec03b8: mov rdx, r11
    rdx = v6457;

    // 0x140ec03bb: imul rdx, rsi
    rdx = t125;

    // 0x140ec03bf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3517;

    // 0x140ec03c3: sub rdi, rdx
    rdi = t126;

    // 0x140ec03c6: sub rdi, rax
    rdi = t127;

    // 0x140ec03c9: add rdi, rcx
    rdi = t128;

    // 0x140ec03cc: mov rcx, r15
    rcx = v6621;

    // 0x140ec03cf: or rcx, r10
    rcx = v6580;

    // 0x140ec03d2: or rcx, r9
    rcx = v6617;

    // 0x140ec03dd: sub rsi, rdi
    rsi = v6726;

    // 0x140ec03e0: sub rsi, rdx
    rsi = t129;

    // 0x140ec03e3: add rdx, rax
    rdx = t130;

    // 0x140ec03e6: add rdx, rdi
    rdx = v6824;

    // 0x140ec03f3: add rax, rdx
    rax = t131;

    // 0x140ec03fa: add rax, rsi
    rax = v6842;

    // 0x140ec0401: mov rcx, r12
    rcx = v6478;

    // 0x140ec0404: mov r9, qword ptr [rbp - 0x88]
    r9 = v3595;

    // 0x140ec040b: or rcx, r9
    rcx = t132;

    // 0x140ec040e: lea rax, [r12 + r9]
    rax = t133;

    // 0x140ec0412: mov rsi, rax
    rsi = v6884;

    // 0x140ec0415: sub rax, rcx
    rax = t134;

    // 0x140ec0425: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3556;

    // 0x140ec042c: sub rcx, r10
    rcx = t135;

    // 0x140ec0444: lea r13, [rcx + r15]
    r13 = t136;

    // 0x140ec0448: imul r13, r11
    r13 = t137;

    // 0x140ec0456: mov rdi, r12
    rdi = v6478;

    // 0x140ec045c: and rsi, rcx
    rsi = t138;

    // 0x140ec045f: mov r8, r9
    r8 = v6875;

    // 0x140ec0462: shr r8, 0x22
    r8 = t139;

    // 0x140ec0466: mov rdx, r12
    rdx = v6478;

    // 0x140ec046f: or ebx, r8d
    rbx = t140;

    // 0x140ec0475: adc edx, r8d
    rdx = t141;

    // 0x140ec0478: and rax, rcx
    rax = t142;

    // 0x140ec047e: sbb edx, ebx
    rdx = t143;

    // 0x140ec0480: shl rdx, 0x22
    rdx = t144;

    // 0x140ec0484: add rdx, rax
    rdx = t145;

    // 0x140ec048a: or eax, r9d
    rax = t146;

    // 0x140ec048d: lea r14d, [r12 + r9]
    r14 = t147;

    // 0x140ec0491: mov rcx, r9
    rcx = v6875;

    // 0x140ec0494: mov edi, r14d
    rdi = t147;

    // 0x140ec0497: sub r14d, eax
    r14 = t148;

    // 0x140ec049a: sub r15, r13
    r15 = t149;

    // 0x140ec049d: mov rax, r15
    rax = v7073;

    // 0x140ec04a0: sub rax, r10
    rax = t150;

    // 0x140ec04aa: add rdx, rax
    rdx = t151;

    // 0x140ec04bc: and edi, esi
    rdi = t152;

    // 0x140ec04be: and r14d, esi
    r14 = t153;

    // 0x140ec04c1: mov r9, r12
    r9 = v6478;

    // 0x140ec04ce: mov rax, rcx
    rax = v7060;

    // 0x140ec04d1: shr rax, 0x1a
    rax = t154;

    // 0x140ec04d5: lea r10d, [r9 + rax]
    r10 = t155;

    // 0x140ec04d9: or r9d, eax
    r9 = t156;

    // 0x140ec04e1: seta r8b
    r8 = t157;

    // 0x140ec04ea: seta bl
    rbx = t158;

    // 0x140ec04ed: add r10d, r8d
    r10 = t159;

    // 0x140ec04f0: mov edi, r10d
    rdi = t159;

    // 0x140ec04f3: and edi, esi
    rdi = t160;

    // 0x140ec04f5: sub r10d, r9d
    r10 = t161;

    // 0x140ec04f8: sub r10d, ebx
    r10 = t162;

    // 0x140ec04fb: and esi, r10d
    rsi = t163;

    // 0x140ec04fe: shl r10, 0x1a
    r10 = t164;

    // 0x140ec0502: or r14, r10
    r14 = t165;

    // 0x140ec0505: shr rcx, 0x34
    rcx = t166;

    // 0x140ec0517: or r10d, ecx
    r10 = t167;

    // 0x140ec051f: seta cl
    rcx = t168;

    // 0x140ec0522: add eax, r8d
    rax = t169;

    // 0x140ec052d: sete r11b
    r11 = t170;

    // 0x140ec0531: and r11d, r8d
    r11 = t171;

    // 0x140ec0534: or r11d, ecx
    r11 = t172;

    // 0x140ec053b: seta al
    rax = t173;

    // 0x140ec0548: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4349;

    // 0x140ec054f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4511;

    // 0x140ec055a: add r9d, ebx
    r9 = t174;

    // 0x140ec055d: neg r9d
    r9 = t175;

    // 0x140ec0569: sete cl
    rcx = t176;

    // 0x140ec056c: and ecx, ebx
    rcx = t177;

    // 0x140ec056e: or ecx, eax
    rcx = t178;

    // 0x140ec0570: add ecx, r10d
    rcx = t179;

    // 0x140ec0573: add r12d, dword ptr [rbp - 0x88]
    r12 = t180;

    // 0x140ec057a: add r12d, r11d
    r12 = t181;

    // 0x140ec057d: sub r12d, ecx
    r12 = t182;

    // 0x140ec058a: and rax, r14
    rax = t183;

    // 0x140ec058d: add rax, qword ptr [rbp - 0xc0]
    rax = t184;

    // 0x140ec0594: shl r12, 0x34
    r12 = t185;

    // 0x140ec0598: add rax, r12
    rax = t186;

    // 0x140ec059b: add r15, qword ptr [rbp - 0x90]
    r15 = t187;

    // 0x140ec05a2: add r13, qword ptr [rbp - 0x68]
    r13 = t188;

    // 0x140ec05a6: sub rax, rdx
    rax = v7509;

    // 0x140ec05a9: sub r15, rdx
    r15 = v7517;

    // 0x140ec05ac: add r13, rdx
    r13 = v7525;

    // 0x140ec05af: mov r8, qword ptr [rbp - 0x30]
    r8 = v6623;

    // 0x140ec05b7: sub r15, rax
    r15 = v7541;

    // 0x140ec05ba: add r13, rax
    r13 = v7549;

    // 0x140ec05c7: add rax, r13
    rax = t189;

    // 0x140ec05ca: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6378;

    // 0x140ec05d5: add rax, r15
    rax = v7581;

    // 0x140ec05d8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2807;

    // 0x140ec05e7: or rdx, rsi
    rdx = v7589;

    // 0x140ec05ea: mov r15, rsi
    r15 = v7589;

    // 0x140ec05ed: mov r9, qword ptr [rbp - 0x180]
    r9 = v2840;

    // 0x140ec05f4: or rdx, r9
    rdx = v7632;

    // 0x140ec05f7: or rdx, qword ptr [rbp - 0x28]
    rdx = v7634;

    // 0x140ec05fb: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3121;

    // 0x140ec0602: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3826;

    // 0x140ec060c: imul rdx, rsi
    rdx = v7652;

    // 0x140ec0613: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3052;

    // 0x140ec061a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3569;

    // 0x140ec0621: sub rsi, rdi
    rsi = t190;

    // 0x140ec0629: mov r13, qword ptr [rbp - 0x120]
    r13 = v3869;

    // 0x140ec0630: sub r13, rdi
    r13 = t191;

    // 0x140ec0633: sub r13, rsi
    r13 = v7690;

    // 0x140ec063a: add r13, rsi
    r13 = v7684;

    // 0x140ec063d: add rdi, r13
    rdi = v7674;

    // 0x140ec0647: add r13, rdi
    r13 = v7718;

    // 0x140ec064a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5136;

    // 0x140ec0651: or rsi, qword ptr [rbp - 0xe8]
    rsi = t192;

    // 0x140ec0658: mov r8, qword ptr [rbp - 0x148]
    r8 = v3582;

    // 0x140ec065f: mov r10, qword ptr [rbp - 0x140]
    r10 = v3649;

    // 0x140ec0666: sub r8, r10
    r8 = t193;

    // 0x140ec066b: mov dil, byte ptr [rbp - 4]
    rdi = t194;

    // 0x140ec0672: or rsi, qword ptr [rbp - 0xf0]
    rsi = t195;

    // 0x140ec0679: setne sil
    rsi = t196;

    // 0x140ec067d: or sil, dil
    rsi = t197;

    // 0x140ec0680: and sil, bl
    rsi = t198;

    // 0x140ec0683: movzx esi, sil
    rsi = t199;

    // 0x140ec0687: or rsi, r15
    rsi = v7803;

    // 0x140ec068a: mov r14, qword ptr [rbp - 0x20]
    r14 = v6786;

    // 0x140ec068e: or rsi, r14
    rsi = v7805;

    // 0x140ec0691: imul rsi, r8
    rsi = t200;

    // 0x140ec0695: add rsi, r10
    rsi = t201;

    // 0x140ec0698: mov r11, qword ptr [rbp - 0x150]
    r11 = v3623;

    // 0x140ec06b0: mov r10, qword ptr [rbp - 0x158]
    r10 = v3610;

    // 0x140ec06de: mov r11, qword ptr [rbp - 0x78]
    r11 = v3704;

    // 0x140ec06e2: or r11, qword ptr [rbp - 0x178]
    r11 = v3392;

    // 0x140ec06e9: mov r12, qword ptr [rbp - 0x160]
    r12 = v2805;

    // 0x140ec06f0: mov r11, qword ptr [rbp - 0x60]
    r11 = v6380;

    // 0x140ec06f8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6686;

    // 0x140ec0701: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6854;

    // 0x140ec0722: setne al
    rax = t202;

    // 0x140ec0725: or al, r9b
    rax = t203;

    // 0x140ec0728: and al, cl
    rax = t203;

    // 0x140ec072d: or rax, r8
    rax = v8004;

    // 0x140ec0734: imul rax, rdi
    rax = v7857;

    // 0x140ec075e: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3636;

    // 0x140ec0765: mov rax, qword ptr [rbp - 0x98]
    rax = v3504;

    // 0x140ec076c: sub rcx, rax
    rcx = t204;

    // 0x140ec076f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6457;

    // 0x140ec0776: imul rsi, rcx
    rsi = t205;

    // 0x140ec077a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4221;

    // 0x140ec0784: sub rdx, rsi
    rdx = t206;

    // 0x140ec078b: add rax, rsi
    rax = t207;

    // 0x140ec078e: sub rcx, rsi
    rcx = t208;

    // 0x140ec0791: add rax, rdx
    rax = v8110;

    // 0x140ec0794: sub rcx, rdx
    rcx = v8118;

    // 0x140ec079b: add rcx, rax
    rcx = v8126;

    // 0x140ec07b7: add rax, qword ptr [rbp - 0x108]
    rax = t209;

    // 0x140ec07d0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4843;

    // 0x140ec07d4: imul rax, rcx
    rax = t210;

    // 0x140ec07e2: imul rdx, rcx
    rdx = t211;

    // 0x140ec07f0: add rcx, rdx
    rcx = t212;

    // 0x140ec07f8: sub rdx, rcx
    rdx = v8204;

    // 0x140ec0805: add rsi, rdx
    rsi = t213;

    // 0x140ec080d: sub rdx, rsi
    rdx = v8222;

    // 0x140ec081a: add rdi, rdx
    rdi = t214;

    // 0x140ec0822: sub rdx, rdi
    rdx = v8244;

    // 0x140ec082f: add r8, rdx
    r8 = t215;

    // 0x140ec0837: sub rdx, r8
    rdx = v8266;

    // 0x140ec0844: add r9, rdx
    r9 = t216;

    // 0x140ec084b: add rax, qword ptr [rbp - 0xa8]
    rax = t217;

    // 0x140ec0852: add rax, rcx
    rax = v8310;

    // 0x140ec0855: add rax, rsi
    rax = v8318;

    // 0x140ec0858: add rax, rdi
    rax = v8326;

    // 0x140ec085b: add rax, r8
    rax = v8334;

    // 0x140ec085e: add rax, r9
    rax = v8342;

    // 0x140ec086b: add rcx, rax
    rcx = t218;

    // 0x140ec086e: add rcx, r11
    rcx = t219;

    // 0x140ec0878: pop rbp
    rbp = v2057;

    // 0x14040952a: mov rsp, r12
    rsp = v7914;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7929;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7942;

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
    r9 = v7595;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7664;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7738;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7825;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v8146;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040953a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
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
    *(uint8_t*)0x7fff001fee77 = t227;
    *(uint8_t*)0x7fff001fee76 = t228;
    *(uint8_t*)0x7fff001fee75 = t229;
    *(uint8_t*)0x7fff001fee74 = t230;
    *(uint8_t*)0x7fff001fee73 = t231;
    *(uint8_t*)0x7fff001fee72 = t232;
    *(uint8_t*)0x7fff001fee71 = t233;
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
    *(uint8_t*)0x7fff001fee97 = t234;
    *(uint8_t*)0x7fff001fee96 = t235;
    *(uint8_t*)0x7fff001fee95 = t236;
    *(uint8_t*)0x7fff001fee94 = t237;
    *(uint8_t*)0x7fff001fee93 = t238;
    *(uint8_t*)0x7fff001fee92 = t239;
    *(uint8_t*)0x7fff001fee91 = t240;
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
    *(uint8_t*)0x7fff001feecf = t241;
    *(uint8_t*)0x7fff001feece = t242;
    *(uint8_t*)0x7fff001feecd = t243;
    *(uint8_t*)0x7fff001feecc = t244;
    *(uint8_t*)0x7fff001feecb = t245;
    *(uint8_t*)0x7fff001feeca = t246;
    *(uint8_t*)0x7fff001feec9 = t247;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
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
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef97 = t283;
    *(uint8_t*)0x7fff001fef96 = t284;
    *(uint8_t*)0x7fff001fef95 = t285;
    *(uint8_t*)0x7fff001fef94 = t286;
    *(uint8_t*)0x7fff001fef93 = t287;
    *(uint8_t*)0x7fff001fef92 = t288;
    *(uint8_t*)0x7fff001fef91 = t289;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t290;
    *(uint8_t*)0x7fff001fef9e = t291;
    *(uint8_t*)0x7fff001fef9d = t292;
    *(uint8_t*)0x7fff001fef9c = t293;
    *(uint8_t*)0x7fff001fef9b = t294;
    *(uint8_t*)0x7fff001fef9a = t295;
    *(uint8_t*)0x7fff001fef99 = t296;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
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

    // 0x1403d0b82: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141eef9bf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141eef9cd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141eef9e2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9a;
    *(uint8_t*)0x7fff001fefe6 = 0x49;
    *(uint8_t*)0x7fff001fefe5 = 0xcf;
    *(uint8_t*)0x7fff001fefe4 = 0xa4;
    *(uint8_t*)0x7fff001fefe3 = 0x7b;
    *(uint8_t*)0x7fff001fefe2 = 0x6e;
    *(uint8_t*)0x7fff001fefe1 = 0xf6;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140ebf6c5: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ebf6e5: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe21d7ea4c89412f5;

    // 0x140ebf6e8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140ebf6f8: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb3938455f7e24b99;

    // 0x140ebf6fe: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2840;

    // 0x140ebf711: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe21d7ea4c89412f6;

    // 0x140ebf717: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2870;

    // 0x140ebf72e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdbc9de22251beec2;

    // 0x140ebf734: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2902;

    // 0x140ebf742: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdbc9de22251beec1;

    // 0x140ebf754: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb3938455f7e24b9a;

    // 0x140ebf75b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2944;

    // 0x140ebf77c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2977;

    // 0x140ebf797: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3016;

    // 0x140ebf7a5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2883;

    // 0x140ebf7af: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x32;
    *(uint8_t*)0x7fff001fed86 = 0xdc;
    *(uint8_t*)0x7fff001fed85 = 0xda;
    *(uint8_t*)0x7fff001fed84 = 0xf5;
    *(uint8_t*)0x7fff001fed83 = 0x60;
    *(uint8_t*)0x7fff001fed82 = 0x3b;
    *(uint8_t*)0x7fff001fed81 = 0xb7;
    *(uint64_t*)0x7fff001fed80 = v3052;

    // 0x140ebf7c3: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x9a;
    *(uint8_t*)0x7fff001fedb6 = 0x49;
    *(uint8_t*)0x7fff001fedb5 = 0xcf;
    *(uint8_t*)0x7fff001fedb4 = 0xa4;
    *(uint8_t*)0x7fff001fedb3 = 0x7b;
    *(uint8_t*)0x7fff001fedb2 = 0x6e;
    *(uint8_t*)0x7fff001fedb1 = 0xf6;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x140ebf7eb: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3121;

    // 0x140ebf860: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3140;

    // 0x140ebf893: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3225;

    // 0x140ebf8b1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3347;

    // 0x140ebf8cf: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3392;

    // 0x140ebf902: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2805;

    // 0x140ebf90d: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x41;
    *(uint8_t*)0x7fff001fed7e = 0xdd;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0xcc;
    *(uint8_t*)0x7fff001fed7b = 0xcd;
    *(uint8_t*)0x7fff001fed7a = 0x32;
    *(uint8_t*)0x7fff001fed79 = 0x95;
    *(uint64_t*)0x7fff001fed78 = v3465;

    // 0x140ebf918: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t304;
    *(uint8_t*)0x7fff001fee06 = t305;
    *(uint8_t*)0x7fff001fee05 = t306;
    *(uint8_t*)0x7fff001fee04 = t307;
    *(uint8_t*)0x7fff001fee03 = t308;
    *(uint8_t*)0x7fff001fee02 = t309;
    *(uint8_t*)0x7fff001fee01 = t310;
    *(uint64_t*)0x7fff001fee00 = v3478;

    // 0x140ebf920: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t311;
    *(uint8_t*)0x7fff001fedce = t312;
    *(uint8_t*)0x7fff001fedcd = t313;
    *(uint8_t*)0x7fff001fedcc = t314;
    *(uint8_t*)0x7fff001fedcb = t315;
    *(uint8_t*)0x7fff001fedca = t316;
    *(uint8_t*)0x7fff001fedc9 = t317;
    *(uint64_t*)0x7fff001fedc8 = v3491;

    // 0x140ebf928: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3504;

    // 0x140ebf933: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t318;
    *(uint8_t*)0x7fff001fedc6 = t319;
    *(uint8_t*)0x7fff001fedc5 = t320;
    *(uint8_t*)0x7fff001fedc4 = t321;
    *(uint8_t*)0x7fff001fedc3 = t322;
    *(uint8_t*)0x7fff001fedc2 = t323;
    *(uint8_t*)0x7fff001fedc1 = t324;
    *(uint64_t*)0x7fff001fedc0 = v3517;

    // 0x140ebf93e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t325;
    *(uint8_t*)0x7fff001fedf6 = t326;
    *(uint8_t*)0x7fff001fedf5 = t327;
    *(uint8_t*)0x7fff001fedf4 = t328;
    *(uint8_t*)0x7fff001fedf3 = t329;
    *(uint8_t*)0x7fff001fedf2 = t330;
    *(uint8_t*)0x7fff001fedf1 = t331;
    *(uint64_t*)0x7fff001fedf0 = v3530;

    // 0x140ebf949: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3543;

    // 0x140ebf957: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t332;
    *(uint8_t*)0x7fff001feda6 = t333;
    *(uint8_t*)0x7fff001feda5 = t334;
    *(uint8_t*)0x7fff001feda4 = t335;
    *(uint8_t*)0x7fff001feda3 = t336;
    *(uint8_t*)0x7fff001feda2 = t337;
    *(uint8_t*)0x7fff001feda1 = t338;
    *(uint64_t*)0x7fff001feda0 = v3556;

    // 0x140ebf965: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t339;
    *(uint8_t*)0x7fff001fed96 = t340;
    *(uint8_t*)0x7fff001fed95 = t341;
    *(uint8_t*)0x7fff001fed94 = t342;
    *(uint8_t*)0x7fff001fed93 = t343;
    *(uint8_t*)0x7fff001fed92 = t344;
    *(uint8_t*)0x7fff001fed91 = t345;
    *(uint64_t*)0x7fff001fed90 = v3569;

    // 0x140ebf973: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = t346;
    *(uint8_t*)0x7fff001fecee = t347;
    *(uint8_t*)0x7fff001feced = t348;
    *(uint8_t*)0x7fff001fecec = t349;
    *(uint8_t*)0x7fff001feceb = t350;
    *(uint8_t*)0x7fff001fecea = t351;
    *(uint8_t*)0x7fff001fece9 = t352;
    *(uint64_t*)0x7fff001fece8 = v3582;

    // 0x140ebf981: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t353;
    *(uint8_t*)0x7fff001fedae = t354;
    *(uint8_t*)0x7fff001fedad = t355;
    *(uint8_t*)0x7fff001fedac = t356;
    *(uint8_t*)0x7fff001fedab = t357;
    *(uint8_t*)0x7fff001fedaa = t358;
    *(uint8_t*)0x7fff001feda9 = t359;
    *(uint64_t*)0x7fff001feda8 = v3595;

    // 0x140ebf996: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3610;

    // 0x140ebf9a4: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3623;

    // 0x140ebf9b2: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = t360;
    *(uint8_t*)0x7fff001fecc6 = t361;
    *(uint8_t*)0x7fff001fecc5 = t362;
    *(uint8_t*)0x7fff001fecc4 = t363;
    *(uint8_t*)0x7fff001fecc3 = t364;
    *(uint8_t*)0x7fff001fecc2 = t365;
    *(uint8_t*)0x7fff001fecc1 = t366;
    *(uint64_t*)0x7fff001fecc0 = v3636;

    // 0x140ebf9c0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x60;
    *(uint8_t*)0x7fff001fecf6 = 0xe9;
    *(uint8_t*)0x7fff001fecf5 = 0x57;
    *(uint8_t*)0x7fff001fecf4 = 0x44;
    *(uint8_t*)0x7fff001fecf3 = 0xc;
    *(uint8_t*)0x7fff001fecf2 = 0x53;
    *(uint8_t*)0x7fff001fecf1 = 0xea;
    *(uint64_t*)0x7fff001fecf0 = v3649;

    // 0x140ebf9d2: mov qword ptr [r15 + rcx], r14
    *(uint64_t*)0x7fff001fec90 = v3367;

    // 0x140ebf9f0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3704;

    // 0x140ebfa57: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x48;
    *(uint64_t*)0x7fff001fed18 = v3826;

    // 0x140ebfa62: mov word ptr [rsi + r8], ax
    *(uint16_t*)0x7fff001fec90 = 0x486c;

    // 0x140ebfa88: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x3c;
    *(uint8_t*)0x7fff001fed16 = 0x7a;
    *(uint8_t*)0x7fff001fed15 = 0x37;
    *(uint8_t*)0x7fff001fed14 = 0xdc;
    *(uint8_t*)0x7fff001fed13 = 0x5f;
    *(uint8_t*)0x7fff001fed12 = 0x4;
    *(uint8_t*)0x7fff001fed11 = 0x25;
    *(uint64_t*)0x7fff001fed10 = v3869;

    // 0x140ebfaa6: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x2a;
    *(uint8_t*)0x7fff001fed0e = 0xfb;
    *(uint8_t*)0x7fff001fed0d = 0xda;
    *(uint8_t*)0x7fff001fed0c = 0x57;
    *(uint8_t*)0x7fff001fed0b = 0x3d;
    *(uint8_t*)0x7fff001fed0a = 0x41;
    *(uint8_t*)0x7fff001fed09 = 0x92;
    *(uint64_t*)0x7fff001fed08 = v3904;

    // 0x140ebfabc: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xd4;
    *(uint8_t*)0x7fff001fed06 = 0x99;
    *(uint8_t*)0x7fff001fed05 = 0xc8;
    *(uint8_t*)0x7fff001fed04 = 0x24;
    *(uint8_t*)0x7fff001fed03 = 0xa1;
    *(uint8_t*)0x7fff001fed02 = 0x17;
    *(uint8_t*)0x7fff001fed01 = 0x2d;
    *(uint64_t*)0x7fff001fed00 = v3931;

    // 0x140ebfac7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v3950;

    // 0x140ebfadc: movdqu xmmword ptr [rax + r8], xmm0
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint8_t*)0x7fff001fec98 = 0xff;
    *(uint8_t*)0x7fff001fec97 = 0xd4;
    *(uint8_t*)0x7fff001fec96 = 0x99;
    *(uint8_t*)0x7fff001fec95 = 0xc8;
    *(uint8_t*)0x7fff001fec94 = 0x24;
    *(uint8_t*)0x7fff001fec93 = 0xa1;
    *(uint8_t*)0x7fff001fec92 = 0x17;
    *(uint8_t*)0x7fff001fec91 = 0x2d;
    *(uint128_t*)0x7fff001fec90 = 0xffffffffffffffffd499c824a1172d36;

    // 0x140ebfb3f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xd4;
    *(uint8_t*)0x7fff001fed5e = 0x99;
    *(uint8_t*)0x7fff001fed5d = 0xc8;
    *(uint8_t*)0x7fff001fed5c = 0x24;
    *(uint8_t*)0x7fff001fed5b = 0xa1;
    *(uint8_t*)0x7fff001fed5a = 0x17;
    *(uint8_t*)0x7fff001fed59 = 0x2d;
    *(uint64_t*)0x7fff001fed58 = v4086;

    // 0x140ebfc2a: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x63;
    *(uint8_t*)0x7fff001fed36 = 0x43;
    *(uint8_t*)0x7fff001fed35 = 0x9b;
    *(uint8_t*)0x7fff001fed34 = 0x22;
    *(uint8_t*)0x7fff001fed33 = 0xa1;
    *(uint8_t*)0x7fff001fed32 = 0x63;
    *(uint8_t*)0x7fff001fed31 = 0x1e;
    *(uint64_t*)0x7fff001fed30 = v4349;

    // 0x140ebfc4e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4221;

    // 0x140ebfcb4: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4511;

    // 0x140ebfd6c: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t367;
    *(uint8_t*)0x7fff001fed2e = t368;
    *(uint8_t*)0x7fff001fed2d = t369;
    *(uint8_t*)0x7fff001fed2c = t370;
    *(uint8_t*)0x7fff001fed2b = t371;
    *(uint8_t*)0x7fff001fed2a = t372;
    *(uint8_t*)0x7fff001fed29 = t373;
    *(uint64_t*)0x7fff001fed28 = v4728;

    // 0x140ebfdbf: cmp r8, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x140ebfdca: and ecx, esi
    *(bytes<0>*)<sym> = t375;

    // 0x140ebfdcf: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t376;
    *(uint8_t*)0x7fff001fedee = t377;
    *(uint8_t*)0x7fff001feded = t378;
    *(uint8_t*)0x7fff001fedec = t379;
    *(uint8_t*)0x7fff001fedeb = t380;
    *(uint8_t*)0x7fff001fedea = t381;
    *(uint8_t*)0x7fff001fede9 = t382;
    *(uint64_t*)0x7fff001fede8 = v4843;

    // 0x140ebfe42: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t383;
    *(uint8_t*)0x7fff001fed46 = t384;
    *(uint8_t*)0x7fff001fed45 = t385;
    *(uint8_t*)0x7fff001fed44 = t386;
    *(uint8_t*)0x7fff001fed43 = t387;
    *(uint8_t*)0x7fff001fed42 = t388;
    *(uint8_t*)0x7fff001fed41 = t389;
    *(uint64_t*)0x7fff001fed40 = v4976;

    // 0x140ebfe88: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t390;
    *(uint8_t*)0x7fff001fed4e = t391;
    *(uint8_t*)0x7fff001fed4d = t392;
    *(uint8_t*)0x7fff001fed4c = t393;
    *(uint8_t*)0x7fff001fed4b = t394;
    *(uint8_t*)0x7fff001fed4a = t395;
    *(uint8_t*)0x7fff001fed49 = t396;
    *(uint64_t*)0x7fff001fed48 = v5056;

    // 0x140ebfece: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t397;
    *(uint8_t*)0x7fff001fed56 = t398;
    *(uint8_t*)0x7fff001fed55 = t399;
    *(uint8_t*)0x7fff001fed54 = t400;
    *(uint8_t*)0x7fff001fed53 = t401;
    *(uint8_t*)0x7fff001fed52 = t402;
    *(uint8_t*)0x7fff001fed51 = t403;
    *(uint64_t*)0x7fff001fed50 = v5136;

    // 0x140ebfedf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5162;

    // 0x140ebff0b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5214;

    // 0x140ec005e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5614;

    // 0x140ec009d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5689;

    // 0x140ec0101: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t404;
    *(uint8_t*)0x7fff001fedde = t405;
    *(uint8_t*)0x7fff001feddd = t406;
    *(uint8_t*)0x7fff001feddc = t407;
    *(uint8_t*)0x7fff001feddb = t408;
    *(uint8_t*)0x7fff001fedda = t409;
    *(uint8_t*)0x7fff001fedd9 = t410;
    *(uint64_t*)0x7fff001fedd8 = v5366;

    // 0x140ec0118: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5857;

    // 0x140ec0194: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6018;

    // 0x140ec01a9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1a57c3a2a6fe0f20;

    // 0x140ec01b0: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140ec01ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x453dc978e0f53f01;

    // 0x140ec01f4: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140ec0231: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9152960991535983;

    // 0x140ec0238: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140ec02b6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t411;
    *(uint8_t*)0x7fff001fedd6 = t412;
    *(uint8_t*)0x7fff001fedd5 = t413;
    *(uint8_t*)0x7fff001fedd4 = t414;
    *(uint8_t*)0x7fff001fedd3 = t415;
    *(uint8_t*)0x7fff001fedd2 = t416;
    *(uint8_t*)0x7fff001fedd1 = t417;
    *(uint64_t*)0x7fff001fedd0 = v6380;

    // 0x140ec02c2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6401;

    // 0x140ec0348: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6569;

    // 0x140ec0363: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6623;

    // 0x140ec037e: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6378;

    // 0x140ec038c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t418;
    *(uint8_t*)0x7fff001fedde = t419;
    *(uint8_t*)0x7fff001feddd = t420;
    *(uint8_t*)0x7fff001feddc = t421;
    *(uint8_t*)0x7fff001feddb = t422;
    *(uint8_t*)0x7fff001fedda = t423;
    *(uint8_t*)0x7fff001fedd9 = t424;
    *(uint64_t*)0x7fff001fedd8 = v6686;

    // 0x140ec03b1: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t425;
    *(uint8_t*)0x7fff001fed66 = t426;
    *(uint8_t*)0x7fff001fed65 = t427;
    *(uint8_t*)0x7fff001fed64 = t428;
    *(uint8_t*)0x7fff001fed63 = t380;
    *(uint8_t*)0x7fff001fed62 = t381;
    *(uint8_t*)0x7fff001fed61 = t382;
    *(uint64_t*)0x7fff001fed60 = v6457;

    // 0x140ec03d5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6786;

    // 0x140ec03fd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t429;
    *(uint8_t*)0x7fff001fedc6 = t430;
    *(uint8_t*)0x7fff001fedc5 = t431;
    *(uint8_t*)0x7fff001fedc4 = t432;
    *(uint8_t*)0x7fff001fedc3 = t433;
    *(uint8_t*)0x7fff001fedc2 = t434;
    *(uint8_t*)0x7fff001fedc1 = t435;
    *(uint64_t*)0x7fff001fedc0 = v6854;

    // 0x140ec042f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t436;
    *(uint8_t*)0x7fff001feda6 = t437;
    *(uint8_t*)0x7fff001feda5 = t438;
    *(uint8_t*)0x7fff001feda4 = t439;
    *(uint8_t*)0x7fff001feda3 = t440;
    *(uint8_t*)0x7fff001feda2 = t441;
    *(uint8_t*)0x7fff001feda1 = t442;
    *(uint64_t*)0x7fff001feda0 = v6907;

    // 0x140ec0436: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x82;
    *(uint8_t*)0x7fff001fedce = 0x6d;
    *(uint8_t*)0x7fff001fedcd = 0xb5;
    *(uint8_t*)0x7fff001fedcc = 0x65;
    *(uint8_t*)0x7fff001fedcb = 0xb0;
    *(uint8_t*)0x7fff001fedca = 0x77;
    *(uint8_t*)0x7fff001fedc9 = 0x58;
    *(uint64_t*)0x7fff001fedc8 = v6898;

    // 0x140ec046f: or ebx, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x140ec0472: cmp rsi, rdi
    *(bytes<0>*)<sym> = t444;

    // 0x140ec0475: adc edx, r8d
    *(bytes<0>*)<sym> = t445;

    // 0x140ec047b: cmp rsi, rax
    *(bytes<0>*)<sym> = t446;

    // 0x140ec047e: sbb edx, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x140ec048a: or eax, r9d
    *(bytes<0>*)<sym> = t448;

    // 0x140ec048d: lea r14d, [r12 + r9]
    *(bytes<0>*)<sym> = t449;

    // 0x140ec0497: sub r14d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x140ec04a3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t451;
    *(uint8_t*)0x7fff001fed76 = t452;
    *(uint8_t*)0x7fff001fed75 = t453;
    *(uint8_t*)0x7fff001fed74 = t454;
    *(uint8_t*)0x7fff001fed73 = t455;
    *(uint8_t*)0x7fff001fed72 = t456;
    *(uint8_t*)0x7fff001fed71 = t457;
    *(uint64_t*)0x7fff001fed70 = v7083;

    // 0x140ec04bc: and edi, esi
    *(bytes<0>*)<sym> = t458;

    // 0x140ec04be: and r14d, esi
    *(bytes<0>*)<sym> = t459;

    // 0x140ec04d5: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t460;

    // 0x140ec04d9: or r9d, eax
    *(bytes<0>*)<sym> = t461;

    // 0x140ec04df: cmp ebx, edi
    *(bytes<0>*)<sym> = t462;

    // 0x140ec04e7: cmp r14d, edi
    *(bytes<0>*)<sym> = t463;

    // 0x140ec04ed: add r10d, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x140ec04f3: and edi, esi
    *(bytes<0>*)<sym> = t465;

    // 0x140ec04f5: sub r10d, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x140ec04f8: sub r10d, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x140ec04fb: and esi, r10d
    *(bytes<0>*)<sym> = t468;

    // 0x140ec0509: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t469;
    *(uint8_t*)0x7fff001fedae = t470;
    *(uint8_t*)0x7fff001fedad = t471;
    *(uint8_t*)0x7fff001fedac = t472;
    *(uint8_t*)0x7fff001fedab = t473;
    *(uint8_t*)0x7fff001fedaa = t474;
    *(uint8_t*)0x7fff001feda9 = t475;
    *(uint64_t*)0x7fff001feda8 = v7272;

    // 0x140ec0517: or r10d, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x140ec051c: cmp r11d, edi
    *(bytes<0>*)<sym> = t477;

    // 0x140ec0522: add eax, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x140ec0528: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t479;

    // 0x140ec0531: and r11d, r8d
    *(bytes<0>*)<sym> = t480;

    // 0x140ec0534: or r11d, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x140ec0539: cmp esi, edi
    *(bytes<0>*)<sym> = t482;

    // 0x140ec0556: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7386;

    // 0x140ec055a: add r9d, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x140ec055d: neg r9d
    *(bytes<0>*)<sym> = t484;

    // 0x140ec0562: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t485;

    // 0x140ec056c: and ecx, ebx
    *(bytes<0>*)<sym> = t486;

    // 0x140ec056e: or ecx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x140ec0570: add ecx, r10d
    *(bytes<0>*)<sym> = t488;

    // 0x140ec0573: add r12d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t489;

    // 0x140ec057a: add r12d, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x140ec057d: sub r12d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x140ec0683: movzx esi, sil
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x140ec06f4: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t494;
    *(uint8_t*)0x7fff001fee46 = t495;
    *(uint8_t*)0x7fff001fee45 = t496;
    *(uint8_t*)0x7fff001fee44 = t497;
    *(uint8_t*)0x7fff001fee43 = t498;
    *(uint8_t*)0x7fff001fee42 = t499;
    *(uint8_t*)0x7fff001fee41 = t500;
    *(uint64_t*)0x7fff001fee40 = v7916;

    // 0x140ec06fc: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
    *(uint64_t*)0x7fff001fee48 = v7929;

    // 0x140ec0705: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t508;
    *(uint8_t*)0x7fff001fee76 = t509;
    *(uint8_t*)0x7fff001fee75 = t510;
    *(uint8_t*)0x7fff001fee74 = t511;
    *(uint8_t*)0x7fff001fee73 = t512;
    *(uint8_t*)0x7fff001fee72 = t513;
    *(uint8_t*)0x7fff001fee71 = t514;
    *(uint64_t*)0x7fff001fee70 = v7942;

    // 0x140ec070a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t515;
    *(uint8_t*)0x7fff001fef2e = t516;
    *(uint8_t*)0x7fff001fef2d = t517;
    *(uint8_t*)0x7fff001fef2c = t518;
    *(uint8_t*)0x7fff001fef2b = t519;
    *(uint8_t*)0x7fff001fef2a = t520;
    *(uint8_t*)0x7fff001fef29 = t521;
    *(uint64_t*)0x7fff001fef28 = v7595;

    // 0x140ec0712: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7664;

    // 0x140ec071a: mov qword ptr [r12 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t522;
    *(uint8_t*)0x7fff001fef3e = t523;
    *(uint8_t*)0x7fff001fef3d = t524;
    *(uint8_t*)0x7fff001fef3c = t525;
    *(uint8_t*)0x7fff001fef3b = t526;
    *(uint8_t*)0x7fff001fef3a = t527;
    *(uint8_t*)0x7fff001fef39 = t528;
    *(uint64_t*)0x7fff001fef38 = v7738;

    // 0x140ec0746: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t529;
    *(uint8_t*)0x7fff001fef46 = t530;
    *(uint8_t*)0x7fff001fef45 = t531;
    *(uint8_t*)0x7fff001fef44 = t532;
    *(uint8_t*)0x7fff001fef43 = t533;
    *(uint8_t*)0x7fff001fef42 = t534;
    *(uint8_t*)0x7fff001fef41 = t535;
    *(uint64_t*)0x7fff001fef40 = v7825;

    // 0x140ec074e: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8029;

    // 0x140ec0756: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8021;

    // 0x140ec079e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t536;
    *(uint8_t*)0x7fff001fefb6 = t537;
    *(uint8_t*)0x7fff001fefb5 = t538;
    *(uint8_t*)0x7fff001fefb4 = t539;
    *(uint8_t*)0x7fff001fefb3 = t540;
    *(uint8_t*)0x7fff001fefb2 = t541;
    *(uint8_t*)0x7fff001fefb1 = t542;
    *(uint64_t*)0x7fff001fefb0 = v8146;

    // 0x140ec07be: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t543;
    *(uint8_t*)0x7fff001fefde = t544;
    *(uint8_t*)0x7fff001fefdd = t545;
    *(uint8_t*)0x7fff001fefdc = t546;
    *(uint8_t*)0x7fff001fefdb = t547;
    *(uint8_t*)0x7fff001fefda = t548;
    *(uint8_t*)0x7fff001fefd9 = t549;
    *(uint64_t*)0x7fff001fefd8 = v8175;

    // 0x14040952d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x95;
    *(uint64_t*)0x7fff001fee38 = 0x140409532;

    // 0x14040953a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x14040953e;

    // 0x1658: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
