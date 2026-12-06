# Devirtualized pseudocode — chain driver_1404319dd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404319dd` |
| seed | `0xe8e02150bfa6f1c2` |
| insns_emulated | `3632` |
| expected_insns | `1036` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25994` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1025 |
| raw mem_writes | 6083 |
| stmts after lifting | 2198 |
| constant-only writes before fold | 1226 |
| constant-only writes after fold  | 1226 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 686 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25996
```

## CSE common sub-expressions

```
    t1 = (v4109 ^ v4107)
    t2 = (v4111 * v4107)
    t3 = (v4122 >> 0x3c)
    t4 = (v4150 >> 0x12)
    t5 = zext<?>(v4161)
    t6 = (v4154 >> (zext<64>(extract<7:0>(v4124)) & 0x3f))
    t7 = (v4192 ^ v4190)
    t8 = (v4194 * v4190)
    t9 = (v4205 >> 0x3c)
   t10 = (v4214 >> 0x12)
   t11 = zext<?>(v4225)
   t12 = (v4218 >> (zext<64>(extract<7:0>(v4207)) & 0x3f))
   t13 = (v4164 ^ v4118)
   t14 = (v4235 * v4107)
   t15 = (v4228 ^ v4201)
   t16 = (v4246 * v4190)
   t17 = (v4253 ^ v4242)
   t18 = (v4266 ^ v4264)
   t19 = (v4268 * v4264)
   t20 = (v4279 >> 0x3c)
   t21 = (v4288 >> 0x12)
   t22 = zext<?>(v4299)
   t23 = (v4292 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t24 = (v4309 + v4257)
   t25 = (v4302 ^ v4275)
   t26 = (v4319 * v4264)
   t27 = (v4326 ^ v4242)
   t28 = (v4339 ^ v4337)
   t29 = (v4341 * v4337)
   t30 = (v4352 >> 0x3c)
   t31 = (v4361 >> 0x12)
   t32 = zext<?>(v4372)
   t33 = (v4365 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t34 = (v4382 ^ v4330)
   t35 = (v4375 ^ v4348)
   t36 = (v4391 * v4337)
   t37 = (v4398 ^ v4242)
   t38 = (v4409 ^ v4402)
   t39 = (v4411 | v4384)
   t40 = concat(0x0, ((v4430 == 1) ? 0x1 : 0x0))
   t41 = (v3279 ^ v4434)
   t42 = (v4436 * v4434)
   t43 = (v4447 >> 0x3c)
   t44 = (v4456 >> 0x12)
   t45 = zext<?>(v4467)
   t46 = (v4460 >> (zext<64>(extract<7:0>(v4449)) & 0x3f))
   t47 = (v4470 ^ v4443)
   t48 = (v4477 * v4434)
   t49 = (v4484 ^ v4242)
   t50 = concat(0x0, ((v4503 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4509)
   t52 = (v4311 * v4517)
   t53 = (v4774 - v4748)
   t54 = (v4784 + v4748)
   t55 = (v4959 - v4966)
   t56 = (v4982 + v4974)
   t57 = (v4998 * v3294)
   t58 = (v5006 ^ v5004)
   t59 = (v5008 * v5004)
   t60 = (v5019 >> 0x3c)
   t61 = (v5045 >> 0x32)
   t62 = zext<?>(v5056)
   t63 = (v5049 >> (zext<64>(extract<7:0>(v5021)) & 0x3f))
   t64 = (v5076 ^ v5074)
   t65 = (v5078 * v5074)
   t66 = (v5089 >> 0x3c)
   t67 = (v5098 >> 0x32)
   t68 = zext<?>(v5109)
   t69 = (v5102 >> (zext<64>(extract<7:0>(v5091)) & 0x3f))
   t70 = (v5059 ^ v5015)
   t71 = (v5119 * v5004)
   t72 = (v5112 ^ v5085)
   t73 = (v5130 * v5074)
   t74 = (v5126 ^ v5137)
   t75 = (v5150 ^ v5148)
   t76 = (v5152 * v5148)
   t77 = (v5163 >> 0x3c)
   t78 = (v5172 >> 0x32)
   t79 = zext<?>(v5183)
   t80 = (v5176 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
   t81 = (v5193 ^ v5141)
   t82 = (v5186 ^ v5159)
   t83 = (v5202 * v5148)
   t84 = (v5209 ^ v5137)
   t85 = (v5220 ^ v5213)
   t86 = (v5251 - v5066)
   t87 = (v5222 | v5195)
   t88 = concat(0x0, ((v5283 == 1) ? 0x1 : 0x0))
   t89 = concat(0x0, (((v5283 == 1) ? 0x1 : 0x0) & 0x1))
   t90 = (v5296 ^ v5294)
   t91 = (v5298 * v5294)
   t92 = (v5309 >> 0x3c)
   t93 = (v5318 >> 0x32)
   t94 = zext<?>(v5329)
   t95 = (v5322 >> (zext<64>(extract<7:0>(v5311)) & 0x3f))
   t96 = (v5332 ^ v5305)
   t97 = (v5339 * v5294)
   t98 = (v5346 ^ v5137)
   t99 = concat(0x0, ((v5372 == 1) ? 0x1 : 0x0))
  t100 = (v5000 ^ v5376)
  t101 = (v5378 * v5376)
  t102 = (v5389 >> 0x3c)
  t103 = (v5398 >> 0x32)
  t104 = zext<?>(v5409)
  t105 = (v5402 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
  t106 = zext<?>(v5420)
  t107 = zext<?>(v5423)
  t108 = (v5412 ^ v5385)
  t109 = (v5442 * v5376)
  t110 = (v5449 ^ v5137)
  t111 = (v5471 - v5066)
  t112 = (v5473 - v5274)
  t113 = (v5489 + v5481)
  t114 = (v5491 * v5424)
  t115 = (v5066 + v5274)
  t116 = (v5842 + v5784)
  t117 = (v5852 - v5844)
  t118 = (v5844 + v5862)
  t119 = (v5887 - v5879)
  t120 = (v5066 + v3227)
  t121 = (v5897 + v5274)
  t122 = (v5905 + v5784)
  t123 = (v5913 + v5862)
  t124 = (v5929 + v5921)
  t125 = (v5966 - v5964)
  t126 = (v5976 | v4756)
  t127 = (v5987 * v5968)
  t128 = (v5964 + v6005)
  t129 = (v6013 - v6020)
  t130 = (v6030 + v6022)
  t131 = (v6005 + v6042)
  t132 = (v5968 - v6046)
  t133 = -(v6020)
  t134 = (v6088 - v6042)
  t135 = (v6042 + v6020)
  t136 = (v6114 * v6116)
  t137 = (v6096 - v6118)
  t138 = (v6112 - v6118)
  t139 = (v6104 + v6118)
  t140 = (v6130 - v6146)
  t141 = (v6138 + v6146)
  t142 = (v6209 - v6211)
  t143 = (v6116 | v6040)
  t144 = (v6344 * v6313)
  t145 = (v6357 * v6351)
  t146 = (v6359 + v6315)
  t147 = (v6351 * v6309)
  t148 = (v6375 + v6371)
  t149 = (v6731 + v6371)
  t150 = (v6363 + v6745)
  t151 = (v6735 - v6745)
  t152 = concat(extract<63:8>(v6771), 0x0)
  t153 = (v7142 | v7144)
  t154 = (v7146 * v7157)
  t155 = (v7180 - v7165)
  t156 = (v7196 + v7188)
  t157 = (v7165 + v7155)
  t158 = (v7157 - v7165)
  t159 = (v7206 + v7216)
  t160 = (v7228 - v7216)
  t161 = (v7263 * v7261)
  t162 = (v7269 * v7265)
  t163 = (v7271 + v7261)
  t164 = -(v7261)
  t165 = (v7297 * v7275)
  t166 = (v7289 + v7299)
  t167 = (v7285 + v7311)
  t168 = (v7299 - v7311)
  t169 = (v7373 & 0xffffffffffffff00)
  t170 = (v7382 | v7375)
  t171 = (v7371 - v7384)
  t172 = (v7399 * v7391)
  t173 = (v7384 + v7401)
  t174 = (v7413 - v7405)
  t175 = (v7401 + v7425)
  t176 = (v7391 - v7429)
  t177 = -(v7405)
  t178 = (v7447 - v7425)
  t179 = (v7425 + v7405)
  t180 = (v7471 * v7473)
  t181 = (v7455 - v7475)
  t182 = (v7437 - v7475)
  t183 = (v7463 + v7475)
  t184 = (v7487 - v7503)
  t185 = (v7495 + v7503)
  t186 = (v7546 + v5453)
  t187 = (v7548 * v7473)
  t188 = (v7556 + v7560)
  t189 = (v7570 - v7562)
  t190 = (v7580 + v7562)
  t191 = (v7636 * v7644)
  t192 = (v7650 + v7646)
  t193 = (v7646 - v7660)
  t194 = (v7672 + v7664)
  t195 = (v7694 + v7686)
  t196 = (v7686 - v7704)
  t197 = (v7716 + v7708)
  t198 = (v7718 * v7473)
  t199 = (v7644 * v7730)
  t200 = (v7708 - v7726)
  t201 = (v7730 + v7736)
  t202 = (v7736 - v7752)
  t203 = (v7764 + v7756)
  t204 = (v7732 + v3011)
  t205 = (v7778 + v7660)
  t206 = (v7794 + v7704)
  t207 = (v7802 + v7726)
  t208 = (v7810 + v7752)
  t209 = (v7834 + v7826)
  t210 = (v7836 + v7022)
  t211 = (v8018 * v8016)
  t212 = (v8024 >> 0x20)
  t213 = (v8033 >> 0x3c)
  t214 = (v8026 >> (zext<64>(extract<7:0>(v8035)) & 0x3f))
  t215 = (v8042 ^ v8020)
  t216 = (v8051 * v8016)
  t217 = (v8058 ^ v8012)
  t218 = (v8014 << 0x30)
  t219 = (v8083 * v8062)
  t220 = -(v8085)
  t221 = (v8101 * v8062)
  t222 = (v8107 ^ v8012)
  t223 = (v8109 ^ v8103)
  t224 = (v8123 * v8062)
  t225 = (v8129 - v8125)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2054)
  t241 = extract<55:48>(v2054)
  t242 = extract<47:40>(v2054)
  t243 = extract<39:32>(v2054)
  t244 = extract<31:24>(v2054)
  t245 = extract<23:16>(v2054)
  t246 = extract<15:8>(v2054)
  t247 = extract<63:56>(v2058)
  t248 = extract<55:48>(v2058)
  t249 = extract<47:40>(v2058)
  t250 = extract<39:32>(v2058)
  t251 = extract<31:24>(v2058)
  t252 = extract<23:16>(v2058)
  t253 = extract<15:8>(v2058)
  t254 = extract<63:56>(v2056)
  t255 = extract<55:48>(v2056)
  t256 = extract<47:40>(v2056)
  t257 = extract<39:32>(v2056)
  t258 = extract<31:24>(v2056)
  t259 = extract<23:16>(v2056)
  t260 = extract<15:8>(v2056)
  t261 = extract<63:56>(v2051)
  t262 = extract<55:48>(v2051)
  t263 = extract<47:40>(v2051)
  t264 = extract<39:32>(v2051)
  t265 = extract<31:24>(v2051)
  t266 = extract<23:16>(v2051)
  t267 = extract<15:8>(v2051)
  t268 = extract<63:56>(v2053)
  t269 = extract<55:48>(v2053)
  t270 = extract<47:40>(v2053)
  t271 = extract<39:32>(v2053)
  t272 = extract<31:24>(v2053)
  t273 = extract<23:16>(v2053)
  t274 = extract<15:8>(v2053)
  t275 = extract<63:56>(v2055)
  t276 = extract<55:48>(v2055)
  t277 = extract<47:40>(v2055)
  t278 = extract<39:32>(v2055)
  t279 = extract<31:24>(v2055)
  t280 = extract<23:16>(v2055)
  t281 = extract<15:8>(v2055)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v2403)
  t290 = extract<55:48>(v2403)
  t291 = extract<47:40>(v2403)
  t292 = extract<39:32>(v2403)
  t293 = extract<31:24>(v2403)
  t294 = extract<23:16>(v2403)
  t295 = extract<15:8>(v2403)
  t296 = extract<63:56>(v2059)
  t297 = extract<55:48>(v2059)
  t298 = extract<47:40>(v2059)
  t299 = extract<39:32>(v2059)
  t300 = extract<31:24>(v2059)
  t301 = extract<23:16>(v2059)
  t302 = extract<15:8>(v2059)
  t303 = extract<63:56>(v2049)
  t304 = extract<55:48>(v2049)
  t305 = extract<47:40>(v2049)
  t306 = extract<39:32>(v2049)
  t307 = extract<31:24>(v2049)
  t308 = extract<23:16>(v2049)
  t309 = extract<15:8>(v2049)
  t310 = extract<63:56>(v3240)
  t311 = extract<55:48>(v3240)
  t312 = extract<47:40>(v3240)
  t313 = extract<39:32>(v3240)
  t314 = extract<31:24>(v3240)
  t315 = extract<23:16>(v3240)
  t316 = extract<15:8>(v3240)
  t317 = extract<63:56>(v3253)
  t318 = extract<55:48>(v3253)
  t319 = extract<47:40>(v3253)
  t320 = extract<39:32>(v3253)
  t321 = extract<31:24>(v3253)
  t322 = extract<23:16>(v3253)
  t323 = extract<15:8>(v3253)
  t324 = extract<63:56>(v3281)
  t325 = extract<55:48>(v3281)
  t326 = extract<47:40>(v3281)
  t327 = extract<39:32>(v3281)
  t328 = extract<31:24>(v3281)
  t329 = extract<23:16>(v3281)
  t330 = extract<15:8>(v3281)
  t331 = extract<63:56>(v3294)
  t332 = extract<55:48>(v3294)
  t333 = extract<47:40>(v3294)
  t334 = extract<39:32>(v3294)
  t335 = extract<31:24>(v3294)
  t336 = extract<23:16>(v3294)
  t337 = extract<15:8>(v3294)
  t338 = extract<63:56>(v3307)
  t339 = extract<55:48>(v3307)
  t340 = extract<47:40>(v3307)
  t341 = extract<39:32>(v3307)
  t342 = extract<31:24>(v3307)
  t343 = extract<23:16>(v3307)
  t344 = extract<15:8>(v3307)
  t345 = extract<63:56>(v3320)
  t346 = extract<55:48>(v3320)
  t347 = extract<47:40>(v3320)
  t348 = extract<39:32>(v3320)
  t349 = extract<31:24>(v3320)
  t350 = extract<23:16>(v3320)
  t351 = extract<15:8>(v3320)
  t352 = extract<63:56>(v3333)
  t353 = extract<55:48>(v3333)
  t354 = extract<47:40>(v3333)
  t355 = extract<39:32>(v3333)
  t356 = extract<31:24>(v3333)
  t357 = extract<23:16>(v3333)
  t358 = extract<15:8>(v3333)
  t359 = extract<31:0>(v4124)
  t360 = extract<31:0>(v4207)
  t361 = extract<31:0>(v4281)
  t362 = extract<31:0>(v4354)
  t363 = extract<31:0>(v4449)
  t364 = (v4488 - v4495)
  t365 = (extract<31:0>(v4507) & extract<31:0>(v4432))
  t366 = extract<63:56>(v4510)
  t367 = extract<55:48>(v4510)
  t368 = extract<47:40>(v4510)
  t369 = extract<39:32>(v4510)
  t370 = extract<31:24>(v4509)
  t371 = extract<23:16>(v4509)
  t372 = extract<15:8>(v4509)
  t373 = extract<31:0>(v5021)
  t374 = extract<31:0>(v5091)
  t375 = extract<31:0>(v5165)
  t376 = extract<31:0>(v5311)
  t377 = (v5350 - v5357)
  t378 = extract<31:0>(v5391)
  t379 = (((v5283 == 1) ? 0x1 : 0x0) & 0x1)
  t380 = zext<?>(v5419)
  t381 = (extract<31:0>(v5374) & v5420)
  t382 = extract<63:56>(v5424)
  t383 = extract<55:48>(v5424)
  t384 = extract<47:40>(v5424)
  t385 = extract<39:32>(v5424)
  t386 = extract<31:24>(v5423)
  t387 = extract<23:16>(v5423)
  t388 = extract<15:8>(v5423)
  t389 = extract<63:56>(v5453)
  t390 = extract<55:48>(v5453)
  t391 = extract<47:40>(v5453)
  t392 = extract<39:32>(v5453)
  t393 = extract<31:24>(v5453)
  t394 = extract<23:16>(v5453)
  t395 = extract<15:8>(v5453)
  t396 = extract<63:56>(v5945)
  t397 = extract<55:48>(v5945)
  t398 = extract<47:40>(v5945)
  t399 = extract<39:32>(v5945)
  t400 = extract<31:24>(v5945)
  t401 = extract<23:16>(v5945)
  t402 = extract<15:8>(v5945)
  t403 = extract<63:56>(v5987)
  t404 = extract<55:48>(v5987)
  t405 = extract<47:40>(v5987)
  t406 = extract<39:32>(v5987)
  t407 = extract<31:24>(v5987)
  t408 = extract<23:16>(v5987)
  t409 = extract<15:8>(v5987)
  t410 = extract<63:56>(v6181)
  t411 = extract<55:48>(v6181)
  t412 = extract<47:40>(v6181)
  t413 = extract<39:32>(v6181)
  t414 = extract<31:24>(v6181)
  t415 = extract<23:16>(v6181)
  t416 = extract<15:8>(v6181)
  t417 = extract<63:56>(v6270)
  t418 = extract<55:48>(v6270)
  t419 = extract<47:40>(v6270)
  t420 = extract<39:32>(v6270)
  t421 = extract<31:24>(v6270)
  t422 = extract<23:16>(v6270)
  t423 = extract<15:8>(v6270)
  t424 = extract<63:56>(v6319)
  t425 = extract<55:48>(v6319)
  t426 = extract<47:40>(v6319)
  t427 = extract<39:32>(v6319)
  t428 = extract<31:24>(v6319)
  t429 = extract<23:16>(v6319)
  t430 = extract<15:8>(v6319)
  t431 = extract<63:56>(v7022)
  t432 = extract<55:48>(v7022)
  t433 = extract<47:40>(v7022)
  t434 = extract<39:32>(v7022)
  t435 = extract<31:24>(v7022)
  t436 = extract<23:16>(v7022)
  t437 = extract<15:8>(v7022)
  t438 = extract<63:56>(v7035)
  t439 = extract<55:48>(v7035)
  t440 = extract<47:40>(v7035)
  t441 = extract<39:32>(v7035)
  t442 = extract<31:24>(v7035)
  t443 = extract<23:16>(v7035)
  t444 = extract<15:8>(v7035)
  t445 = extract<63:56>(v7048)
  t446 = extract<55:48>(v7048)
  t447 = extract<47:40>(v7048)
  t448 = extract<39:32>(v7048)
  t449 = extract<31:24>(v7048)
  t450 = extract<23:16>(v7048)
  t451 = extract<15:8>(v7048)
  t452 = extract<63:56>(v6771)
  t453 = extract<55:48>(v6771)
  t454 = extract<47:40>(v6771)
  t455 = extract<39:32>(v6771)
  t456 = extract<31:24>(v6771)
  t457 = extract<23:16>(v6771)
  t458 = extract<15:8>(v6771)
  t459 = extract<63:56>(v7242)
  t460 = extract<55:48>(v7242)
  t461 = extract<47:40>(v7242)
  t462 = extract<39:32>(v7242)
  t463 = extract<31:24>(v7242)
  t464 = extract<23:16>(v7242)
  t465 = extract<15:8>(v7242)
  t466 = extract<63:56>(v7335)
  t467 = extract<55:48>(v7335)
  t468 = extract<47:40>(v7335)
  t469 = extract<39:32>(v7335)
  t470 = extract<31:24>(v7335)
  t471 = extract<23:16>(v7335)
  t472 = extract<15:8>(v7335)
  t473 = extract<63:56>(v7527)
  t474 = extract<55:48>(v7527)
  t475 = extract<47:40>(v7527)
  t476 = extract<39:32>(v7527)
  t477 = extract<31:24>(v7527)
  t478 = extract<23:16>(v7527)
  t479 = extract<15:8>(v7527)
  t480 = extract<63:56>(v7594)
  t481 = extract<55:48>(v7594)
  t482 = extract<47:40>(v7594)
  t483 = extract<39:32>(v7594)
  t484 = extract<31:24>(v7594)
  t485 = extract<23:16>(v7594)
  t486 = extract<15:8>(v7594)
  t487 = extract<63:56>(v7890)
  t488 = extract<55:48>(v7890)
  t489 = extract<47:40>(v7890)
  t490 = extract<39:32>(v7890)
  t491 = extract<31:24>(v7890)
  t492 = extract<23:16>(v7890)
  t493 = extract<15:8>(v7890)
  t494 = extract<63:56>(v7898)
  t495 = extract<55:48>(v7898)
  t496 = extract<47:40>(v7898)
  t497 = extract<39:32>(v7898)
  t498 = extract<31:24>(v7898)
  t499 = extract<23:16>(v7898)
  t500 = extract<15:8>(v7898)
  t501 = extract<63:56>(v7930)
  t502 = extract<55:48>(v7930)
  t503 = extract<47:40>(v7930)
  t504 = extract<39:32>(v7930)
  t505 = extract<31:24>(v7930)
  t506 = extract<23:16>(v7930)
  t507 = extract<15:8>(v7930)
  t508 = extract<63:56>(v7928)
  t509 = extract<55:48>(v7928)
  t510 = extract<47:40>(v7928)
  t511 = extract<39:32>(v7928)
  t512 = extract<31:24>(v7928)
  t513 = extract<23:16>(v7928)
  t514 = extract<15:8>(v7928)
  t515 = extract<7:0>(v8076)
  t516 = (0x2 * extract<7:0>(v8076))
  t517 = (0x3 * extract<7:0>(v8076))
  t518 = (0x4 * extract<7:0>(v8076))
  t519 = (0x5 * extract<7:0>(v8076))
  t520 = (0x6 * extract<7:0>(v8076))
  t521 = (0x7 * extract<7:0>(v8076))
  t522 = (0x8 * extract<7:0>(v8076))
  t523 = (0x9 * extract<7:0>(v8076))
  t524 = (0xa * extract<7:0>(v8076))
  t525 = (0xb * extract<7:0>(v8076))
  t526 = (0xc * extract<7:0>(v8076))
  t527 = (0xd * extract<7:0>(v8076))
  t528 = (0xe * extract<7:0>(v8076))
  t529 = (0xf * extract<7:0>(v8076))
  t530 = (0x10 * extract<7:0>(v8076))
  t531 = (0x11 * extract<7:0>(v8076))
  t532 = (0x12 * extract<7:0>(v8076))
  t533 = (0x13 * extract<7:0>(v8076))
  t534 = (0x14 * extract<7:0>(v8076))
  t535 = (0x15 * extract<7:0>(v8076))
  t536 = (0x16 * extract<7:0>(v8076))
  t537 = (0x17 * extract<7:0>(v8076))
  t538 = (0x18 * extract<7:0>(v8076))
  t539 = (0x19 * extract<7:0>(v8076))
  t540 = (0x1a * extract<7:0>(v8076))
  t541 = (0x1b * extract<7:0>(v8076))
  t542 = (0x1c * extract<7:0>(v8076))
  t543 = (0x1d * extract<7:0>(v8076))
  t544 = (0x1e * extract<7:0>(v8076))
  t545 = (0x1f * extract<7:0>(v8076))
  t546 = (0x20 * extract<7:0>(v8076))
  t547 = (0x21 * extract<7:0>(v8076))
  t548 = (0x22 * extract<7:0>(v8076))
  t549 = (0x23 * extract<7:0>(v8076))
  t550 = (0x24 * extract<7:0>(v8076))
  t551 = (0x25 * extract<7:0>(v8076))
  t552 = (0x26 * extract<7:0>(v8076))
  t553 = (0x27 * extract<7:0>(v8076))
  t554 = (0x28 * extract<7:0>(v8076))
  t555 = (0x29 * extract<7:0>(v8076))
  t556 = (0x2a * extract<7:0>(v8076))
  t557 = (0x2b * extract<7:0>(v8076))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414df383: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142893283: mov rbp, rsp
    rbp = v2770;

    // 0x14289328d: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142893299: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1428932a8: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1428932dc: mov rdi, rsi
    rdi = v2792;

    // 0x1428932f6: mov rcx, r8
    rcx = v2874;

    // 0x1428932fc: mov rsi, rcx
    rsi = v2878;

    // 0x142893326: add rsi, r10
    rsi = v2916;

    // 0x142893336: mov r10, rcx
    r10 = v2878;

    // 0x14289335d: add rdi, r11
    rdi = v2982;

    // 0x14289336d: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14289337f: mov r10, r8
    r10 = v3024;

    // 0x142893392: mov r10, r11
    r10 = v3011;

    // 0x1428933ac: add r11, rbx
    r11 = v3072;

    // 0x1428933e0: mov r10, rax
    r10 = v2924;

    // 0x1428933e7: add rbx, r14
    rbx = v3129;

    // 0x1428933ea: imul rsi, r13
    rsi = v2935;

    // 0x1428933ee: imul rdi, r13
    rdi = v2994;

    // 0x1428933f2: imul r11, r13
    r11 = v3084;

    // 0x1428933f6: imul rbx, r13
    rbx = v3154;

    // 0x14289342a: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x142893435: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14289343e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142893450: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x142893458: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x142893467: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142893473: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142893482: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x142893491: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x1428934d1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2792;

    // 0x1428934e8: imul r11, rax
    r11 = v3433;

    // 0x142893543: add rsi, r8
    rsi = v3530;

    // 0x142893546: imul rdx, rdi
    rdx = v3491;

    // 0x142893560: imul r8, r13
    r8 = v3560;

    // 0x142893564: mov r10, r13
    r10 = v2851;

    // 0x14289356b: mov r13, qword ptr [rbp - 0x88]
    r13 = v2805;

    // 0x142893572: mov rsi, r13
    rsi = v3601;

    // 0x142893583: mov rax, rsi
    rax = v3605;

    // 0x142893589: mov rcx, rax
    rcx = v3616;

    // 0x1428935c3: add rax, rcx
    rax = v3621;

    // 0x1428935fd: mov rsi, rax
    rsi = v3695;

    // 0x142893608: mov r14, rax
    r14 = v3695;

    // 0x142893641: mov rcx, rax
    rcx = v3695;

    // 0x1428936a0: mov rax, qword ptr [rbp - 0x98]
    rax = v3011;

    // 0x1428936aa: mov rsi, rdx
    rsi = v4003;

    // 0x1428936c7: imul rcx, rdi
    rcx = v4052;

    // 0x1428936df: imul rax, r10
    rax = v4091;

    // 0x1428936e3: mov r14, rax
    r14 = v4101;

    // 0x1428936f0: mov r11, r9
    r11 = v3279;

    // 0x1428936f3: xor r11, rsi
    r11 = t1;

    // 0x1428936f6: imul r11, rsi
    r11 = t2;

    // 0x1428936fa: mov rdx, r11
    rdx = v4118;

    // 0x1428936fd: shr rdx, 0x3c
    rdx = t3;

    // 0x142893704: mov r13, r15
    r13 = v2818;

    // 0x14289370b: mov r8, r11
    r8 = v4118;

    // 0x142893710: shr r8, cl
    r8 = t4;

    // 0x142893713: mov ecx, edx
    rcx = t5;

    // 0x142893715: shr r8, cl
    r8 = t6;

    // 0x14289372c: mov r12, r9
    r12 = v3279;

    // 0x14289372f: xor r12, r14
    r12 = t7;

    // 0x142893732: imul r12, r14
    r12 = t8;

    // 0x142893736: mov rdx, r12
    rdx = v4201;

    // 0x142893739: shr rdx, 0x3c
    rdx = t9;

    // 0x14289373d: mov rbx, r12
    rbx = v4201;

    // 0x142893742: shr rbx, cl
    rbx = t10;

    // 0x142893745: mov ecx, edx
    rcx = t11;

    // 0x142893747: shr rbx, cl
    rbx = t12;

    // 0x14289374a: xor r8, r11
    r8 = t13;

    // 0x14289374d: imul r8, rsi
    r8 = t14;

    // 0x142893751: xor rbx, r12
    rbx = t15;

    // 0x142893754: imul rbx, r14
    rbx = t16;

    // 0x142893758: xor rbx, r8
    rbx = t17;

    // 0x142893765: mov r12, r9
    r12 = v3279;

    // 0x142893768: xor r12, r14
    r12 = t18;

    // 0x14289376b: imul r12, r14
    r12 = t19;

    // 0x14289376f: mov rdx, r12
    rdx = v4275;

    // 0x142893772: shr rdx, 0x3c
    rdx = t20;

    // 0x142893776: mov r11, r12
    r11 = v4275;

    // 0x14289377b: shr r11, cl
    r11 = t21;

    // 0x14289377e: mov ecx, edx
    rcx = t22;

    // 0x142893780: shr r11, cl
    r11 = t23;

    // 0x14289378d: add rsi, rbx
    rsi = t24;

    // 0x142893790: xor r11, r12
    r11 = t25;

    // 0x142893793: imul r11, r14
    r11 = t26;

    // 0x142893797: xor r11, r8
    r11 = t27;

    // 0x1428937a4: mov r14, r9
    r14 = v3279;

    // 0x1428937a7: xor r14, rbx
    r14 = t28;

    // 0x1428937aa: imul r14, rbx
    r14 = t29;

    // 0x1428937ae: mov rdx, r14
    rdx = v4348;

    // 0x1428937b1: shr rdx, 0x3c
    rdx = t30;

    // 0x1428937b5: mov r12, r14
    r12 = v4348;

    // 0x1428937ba: shr r12, cl
    r12 = t31;

    // 0x1428937bd: mov ecx, edx
    rcx = t32;

    // 0x1428937bf: shr r12, cl
    r12 = t33;

    // 0x1428937cc: xor rcx, r11
    rcx = t34;

    // 0x1428937cf: xor r12, r14
    r12 = t35;

    // 0x1428937d2: imul r12, rbx
    r12 = t36;

    // 0x1428937d6: xor r12, r8
    r12 = t37;

    // 0x1428937e3: xor rdx, r12
    rdx = t38;

    // 0x1428937e8: or rdx, rcx
    rdx = t39;

    // 0x1428937eb: sete bl
    rbx = t40;

    // 0x1428937f8: xor r9, r11
    r9 = t41;

    // 0x1428937fb: imul r9, r11
    r9 = t42;

    // 0x1428937ff: mov rdx, r9
    rdx = v4443;

    // 0x142893802: shr rdx, 0x3c
    rdx = t43;

    // 0x142893806: mov r14, r9
    r14 = v4443;

    // 0x14289380b: shr r14, cl
    r14 = t44;

    // 0x14289380e: mov ecx, edx
    rcx = t45;

    // 0x142893810: shr r14, cl
    r14 = t46;

    // 0x142893813: xor r14, r9
    r14 = t47;

    // 0x142893816: imul r14, r11
    r14 = t48;

    // 0x14289381a: xor r14, r8
    r14 = t49;

    // 0x14289382f: sete al
    rax = t50;

    // 0x142893832: and eax, ebx
    rax = t51;

    // 0x142893834: mov r15, rax
    r15 = v4510;

    // 0x142893845: mov r14, qword ptr [rbp - 0x48]
    r14 = v3266;

    // 0x142893849: mov r11, r14
    r11 = v4532;

    // 0x142893853: mov rdx, r11
    rdx = v4543;

    // 0x142893861: mov r8, r11
    r8 = v4543;

    // 0x142893866: shr r8, cl
    r8 = v4573;

    // 0x14289387f: mov rbx, r14
    rbx = v4532;

    // 0x142893889: mov rdx, rbx
    rdx = v4615;

    // 0x142893890: mov r9, rbx
    r9 = v4615;

    // 0x142893895: shr r9, cl
    r9 = v4628;

    // 0x1428938be: mov rbx, r14
    rbx = v4532;

    // 0x1428938c1: mov r12, r14
    r12 = v4532;

    // 0x1428938cb: mov rdx, rbx
    rdx = v4688;

    // 0x1428938d2: mov r14, rbx
    r14 = v4688;

    // 0x1428938d7: shr r14, cl
    r14 = v4701;

    // 0x1428938f6: imul rsi, r15
    rsi = t52;

    // 0x1428938fd: mov r10, qword ptr [rbp - 8]
    r10 = v3400;

    // 0x142893912: sub r8, rsi
    r8 = t53;

    // 0x142893915: imul r8, rdx
    r8 = v4776;

    // 0x142893929: mov r14, r12
    r14 = v4679;

    // 0x14289392c: mov r15, r12
    r15 = v4679;

    // 0x142893936: mov rdx, r14
    rdx = v4810;

    // 0x14289393d: mov r12, r14
    r12 = v4810;

    // 0x142893942: shr r12, cl
    r12 = v4823;

    // 0x142893972: mov r14, rdx
    r14 = v4884;

    // 0x142893983: mov r11, r15
    r11 = v4801;

    // 0x14289398d: mov rdx, r11
    rdx = v4915;

    // 0x142893994: mov rbx, r11
    rbx = v4915;

    // 0x142893999: shr rbx, cl
    rbx = v4928;

    // 0x1428939ab: add r8, rsi
    r8 = t54;

    // 0x1428939ae: sub rbx, r8
    rbx = t55;

    // 0x1428939bb: add rsi, rbx
    rsi = t56;

    // 0x1428939d0: imul r9, qword ptr [rbp - 0x58]
    r9 = t57;

    // 0x1428939df: mov rbx, r9
    rbx = v5000;

    // 0x1428939e2: xor rbx, r11
    rbx = t58;

    // 0x1428939e5: imul rbx, r11
    rbx = t59;

    // 0x1428939e9: mov rdx, rbx
    rdx = v5015;

    // 0x1428939ec: shr rdx, 0x3c
    rdx = t60;

    // 0x1428939f7: mov r10, rbx
    r10 = v5015;

    // 0x1428939fc: shr r10, cl
    r10 = t61;

    // 0x1428939ff: mov ecx, edx
    rcx = t62;

    // 0x142893a01: shr r10, cl
    r10 = t63;

    // 0x142893a04: add rsi, r8
    rsi = v4966;

    // 0x142893a11: mov r12, r9
    r12 = v5000;

    // 0x142893a14: xor r12, r14
    r12 = t64;

    // 0x142893a17: imul r12, r14
    r12 = t65;

    // 0x142893a1b: mov rdx, r12
    rdx = v5085;

    // 0x142893a1e: shr rdx, 0x3c
    rdx = t66;

    // 0x142893a22: mov r8, r12
    r8 = v5085;

    // 0x142893a27: shr r8, cl
    r8 = t67;

    // 0x142893a2a: mov ecx, edx
    rcx = t68;

    // 0x142893a2c: shr r8, cl
    r8 = t69;

    // 0x142893a2f: xor r10, rbx
    r10 = t70;

    // 0x142893a32: imul r10, r11
    r10 = t71;

    // 0x142893a36: xor r8, r12
    r8 = t72;

    // 0x142893a39: imul r8, r14
    r8 = t73;

    // 0x142893a3d: xor r10, r8
    r10 = t74;

    // 0x142893a4a: mov rbx, r9
    rbx = v5000;

    // 0x142893a4d: xor rbx, r11
    rbx = t75;

    // 0x142893a50: imul rbx, r11
    rbx = t76;

    // 0x142893a54: mov rdx, rbx
    rdx = v5159;

    // 0x142893a57: shr rdx, 0x3c
    rdx = t77;

    // 0x142893a5b: mov r14, rbx
    r14 = v5159;

    // 0x142893a60: shr r14, cl
    r14 = t78;

    // 0x142893a63: mov ecx, edx
    rcx = t79;

    // 0x142893a65: shr r14, cl
    r14 = t80;

    // 0x142893a72: xor rcx, r10
    rcx = t81;

    // 0x142893a75: xor r14, rbx
    r14 = t82;

    // 0x142893a78: imul r14, r11
    r14 = t83;

    // 0x142893a7c: xor r14, r8
    r14 = t84;

    // 0x142893a89: xor rdx, r14
    rdx = t85;

    // 0x142893a92: mov r12, r13
    r12 = v4133;

    // 0x142893aa3: sub rbx, rsi
    rbx = t86;

    // 0x142893aae: imul rbx, r10
    rbx = v5253;

    // 0x142893ab2: or rdx, rcx
    rdx = t87;

    // 0x142893ab5: sete r10b
    r10 = t88;

    // 0x142893ab9: and r10b, dil
    r10 = t89;

    // 0x142893ac6: mov r11, r9
    r11 = v5000;

    // 0x142893ac9: xor r11, rdi
    r11 = t90;

    // 0x142893acc: imul r11, rdi
    r11 = t91;

    // 0x142893ad0: mov rdx, r11
    rdx = v5305;

    // 0x142893ad3: shr rdx, 0x3c
    rdx = t92;

    // 0x142893ad7: mov r14, r11
    r14 = v5305;

    // 0x142893adc: shr r14, cl
    r14 = t93;

    // 0x142893adf: mov ecx, edx
    rcx = t94;

    // 0x142893ae1: shr r14, cl
    r14 = t95;

    // 0x142893ae4: xor r14, r11
    r14 = t96;

    // 0x142893ae7: imul r14, rdi
    r14 = t97;

    // 0x142893aeb: xor r14, r8
    r14 = t98;

    // 0x142893afe: sete r13b
    r13 = t99;

    // 0x142893b0c: xor r9, rdi
    r9 = t100;

    // 0x142893b0f: imul r9, rdi
    r9 = t101;

    // 0x142893b13: mov rdx, r9
    rdx = v5385;

    // 0x142893b16: shr rdx, 0x3c
    rdx = t102;

    // 0x142893b1a: mov r11, r9
    r11 = v5385;

    // 0x142893b1f: shr r11, cl
    r11 = t103;

    // 0x142893b22: mov ecx, edx
    rcx = t104;

    // 0x142893b24: shr r11, cl
    r11 = t105;

    // 0x142893b27: movzx eax, r10b
    rax = t106;

    // 0x142893b2b: and r13d, eax
    r13 = t107;

    // 0x142893b32: xor r11, r9
    r11 = t108;

    // 0x142893b35: imul r11, rdi
    r11 = t109;

    // 0x142893b39: xor r11, r8
    r11 = t110;

    // 0x142893b43: mov rax, r11
    rax = v5453;

    // 0x142893b46: sub rax, rsi
    rax = t111;

    // 0x142893b49: sub rax, rbx
    rax = t112;

    // 0x142893b56: add rdi, rax
    rdi = t113;

    // 0x142893b63: mov r15, qword ptr [rbp - 0x50]
    r15 = v3372;

    // 0x142893b67: mov r10, r15
    r10 = v5501;

    // 0x142893b6a: xor r10, r9
    r10 = v5499;

    // 0x142893b71: mov rdx, r10
    rdx = v5512;

    // 0x142893b7f: mov r8, r10
    r8 = v5512;

    // 0x142893b99: mov r14, r15
    r14 = v5501;

    // 0x142893b9c: xor r14, r11
    r14 = v5569;

    // 0x142893ba3: mov rdx, r14
    rdx = v5580;

    // 0x142893baa: mov r10, r14
    r10 = v5580;

    // 0x142893bcf: mov r12, r15
    r12 = v5501;

    // 0x142893bd2: xor r12, r14
    r12 = v5635;

    // 0x142893bd9: mov rdx, r12
    rdx = v5646;

    // 0x142893be0: mov r9, r12
    r9 = v5646;

    // 0x142893c0e: mov r14, r15
    r14 = v5501;

    // 0x142893c11: xor r14, r10
    r14 = v5706;

    // 0x142893c18: mov rdx, r14
    rdx = v5717;

    // 0x142893c1f: mov r12, r14
    r12 = v5717;

    // 0x142893c46: imul rdi, r13
    rdi = t114;

    // 0x142893c66: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2851;

    // 0x142893c6c: mov r8, rdx
    r8 = v5824;

    // 0x142893c72: mov r9, rcx
    r9 = v5833;

    // 0x142893c75: lea rcx, [rsi + rbx]
    rcx = t115;

    // 0x142893c79: add rcx, rdi
    rcx = t116;

    // 0x142893c86: sub rdx, rcx
    rdx = t117;

    // 0x142893c89: imul rdx, r8
    rdx = v5854;

    // 0x142893c8d: mov r15, r8
    r15 = v5831;

    // 0x142893c97: add rcx, rdx
    rcx = t118;

    // 0x142893ca4: sub r8, rcx
    r8 = t119;

    // 0x142893ca7: add rsi, qword ptr [rbp - 0x90]
    rsi = t120;

    // 0x142893cae: add rsi, rbx
    rsi = t121;

    // 0x142893cb1: add rsi, rdi
    rsi = t122;

    // 0x142893cb4: add rsi, rdx
    rsi = t123;

    // 0x142893cc1: add rcx, rsi
    rcx = t124;

    // 0x142893ccc: add rcx, r8
    rcx = v5931;

    // 0x142893cd3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3294;

    // 0x142893cd7: mov r8, qword ptr [rbp - 0x28]
    r8 = v3240;

    // 0x142893cdb: sub r8, rdi
    r8 = t125;

    // 0x142893cde: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4510;

    // 0x142893ce2: or rcx, qword ptr [rbp - 0x10]
    rcx = t126;

    // 0x142893ce6: mov r9, qword ptr [rbp - 8]
    r9 = v4884;

    // 0x142893cea: or rcx, r9
    rcx = v5978;

    // 0x142893cf1: imul rcx, r8
    rcx = t127;

    // 0x142893cff: mov r13, qword ptr [rbp - 0x68]
    r13 = v4133;

    // 0x142893d06: lea rdx, [rdi + rcx]
    rdx = t128;

    // 0x142893d0a: sub rsi, rdx
    rsi = t129;

    // 0x142893d17: add rdi, rsi
    rdi = t130;

    // 0x142893d1a: mov r10, qword ptr [rbp - 0x70]
    r10 = v5261;

    // 0x142893d1e: imul rdi, r10
    rdi = v6032;

    // 0x142893d22: add rcx, rdi
    rcx = t131;

    // 0x142893d25: sub r8, rcx
    r8 = t132;

    // 0x142893d31: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3372;

    // 0x142893d38: sub rsi, rdx
    rsi = t133;

    // 0x142893d3b: sub rsi, rdi
    rsi = t134;

    // 0x142893d3e: add rdi, rdx
    rdi = t135;

    // 0x142893d41: mov rdx, r8
    rdx = v6054;

    // 0x142893d44: mov rcx, r8
    rcx = v6054;

    // 0x142893d47: mov r8, qword ptr [rbp - 0x78]
    r8 = v5424;

    // 0x142893d4b: imul rcx, r8
    rcx = t136;

    // 0x142893d4f: sub rsi, rcx
    rsi = t137;

    // 0x142893d52: sub rdx, rcx
    rdx = t138;

    // 0x142893d55: add rdi, rcx
    rdi = t139;

    // 0x142893d58: imul rsi, r15
    rsi = v6122;

    // 0x142893d5c: sub rdx, rsi
    rdx = t140;

    // 0x142893d5f: add rdi, rsi
    rdi = t141;

    // 0x142893d6d: add rdi, rdx
    rdi = v6158;

    // 0x142893d7a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3253;

    // 0x142893d7e: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3307;

    // 0x142893d85: sub rsi, rdi
    rsi = t142;

    // 0x142893d96: or r14, rax
    r14 = v6244;

    // 0x142893d9d: mov rax, rsi
    rax = v6213;

    // 0x142893da4: add rax, rdi
    rax = v6211;

    // 0x142893db6: or rdi, qword ptr [rbp - 0x30]
    rdi = v3204;

    // 0x142893dc8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3266;

    // 0x142893dd0: or r8, r10
    r8 = t143;

    // 0x142893dd7: or rdi, r9
    rdi = v5985;

    // 0x142893dda: or rdi, r8
    rdi = v6319;

    // 0x142893ddd: imul rdi, rdx
    rdi = t144;

    // 0x142893def: imul r13, rdi
    r13 = t145;

    // 0x142893df3: add r13, rcx
    r13 = t146;

    // 0x142893df6: imul rdi, rax
    rdi = t147;

    // 0x142893e03: mov r8, qword ptr [rbp - 0x38]
    r8 = v3346;

    // 0x142893e3d: mov rax, rcx
    rax = v6464;

    // 0x142893e44: or rdx, rax
    rdx = v6474;

    // 0x142893e47: mov rax, r8
    rax = v6381;

    // 0x142893e54: mov r8, rax
    r8 = v6490;

    // 0x142893e83: mov r9, r10
    r9 = v6583;

    // 0x142893e97: or rdx, r9
    rdx = v6593;

    // 0x142893ebd: btr rdx, 0x3f
    rdx = v6609;

    // 0x142893ec2: add r11, rdi
    r11 = t148;

    // 0x142893ec5: add r11, rdx
    r11 = v6696;

    // 0x142893ecf: add r11, rax
    r11 = v6704;

    // 0x142893ee1: add rax, rdi
    rax = t149;

    // 0x142893ee4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5831;

    // 0x142893eeb: imul r11, r14
    r11 = v6721;

    // 0x142893eef: add r13, r11
    r13 = t150;

    // 0x142893ef2: sub rax, r11
    rax = t151;

    // 0x142893ef5: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5939;

    // 0x142893f00: add rax, r13
    rax = v6749;

    // 0x142893f03: mov r10, qword ptr [rbp - 0x50]
    r10 = v3372;

    // 0x142893f07: mov rsi, r10
    rsi = v6779;

    // 0x142893f21: or r15, rdi
    r15 = v6811;

    // 0x142893f87: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3623;

    // 0x142893f8e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4171;

    // 0x142893faa: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x142893fb1: mov r13, qword ptr [rbp - 0x20]
    r13 = v5945;

    // 0x142893fb9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6181;

    // 0x142893fc2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6270;

    // 0x142893fd0: seta al
    rax = t152;

    // 0x142893fd3: or al, r8b
    rax = t152;

    // 0x142893fd6: xor al, bl
    rax = t152;

    // 0x142893fdf: btr r15, 0x3f
    r15 = v6825;

    // 0x142893fe4: or r15, rax
    r15 = v7090;

    // 0x142893fe7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3281;

    // 0x142893fee: sub rax, r15
    rax = v7107;

    // 0x142893ff6: add rax, r15
    rax = v7100;

    // 0x142894001: mov r15, qword ptr [rbp - 0x30]
    r15 = v6319;

    // 0x142894005: mov rax, r15
    rax = v7140;

    // 0x142894008: mov r8, qword ptr [rbp - 0x28]
    r8 = v5987;

    // 0x14289400c: or rax, r8
    rax = t153;

    // 0x14289400f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2805;

    // 0x142894016: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4003;

    // 0x142894020: imul rax, rsi
    rax = t154;

    // 0x14289402e: mov r10, qword ptr [rbp - 0x68]
    r10 = v4133;

    // 0x142894038: sub rcx, rax
    rcx = t155;

    // 0x142894045: add rdx, rcx
    rdx = t156;

    // 0x142894048: lea rcx, [rax + rdi]
    rcx = t157;

    // 0x14289404c: sub rsi, rax
    rsi = t158;

    // 0x14289404f: imul rdx, r14
    rdx = v7198;

    // 0x142894053: add rcx, rdx
    rcx = t159;

    // 0x142894056: mov rax, rsi
    rax = v7208;

    // 0x142894059: sub rax, rdx
    rax = t160;

    // 0x142894060: add rax, rcx
    rax = v7220;

    // 0x14289406b: mov rax, qword ptr [rbp - 0x58]
    rax = v3294;

    // 0x14289406f: mov rdx, r15
    rdx = v7140;

    // 0x142894072: imul rdx, rax
    rdx = t161;

    // 0x142894080: imul rcx, rdx
    rcx = t162;

    // 0x142894084: mov rsi, rdx
    rsi = v7265;

    // 0x142894087: add rcx, rax
    rcx = t163;

    // 0x14289408a: mov rdx, rcx
    rdx = v7277;

    // 0x14289408d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3359;

    // 0x142894094: sub rcx, rax
    rcx = t164;

    // 0x1428940a1: imul rax, rsi
    rax = t165;

    // 0x1428940a5: add rcx, rax
    rcx = t166;

    // 0x1428940a8: imul rcx, r14
    rcx = v7303;

    // 0x1428940ac: add rdx, rcx
    rdx = t167;

    // 0x1428940af: sub rax, rcx
    rax = t168;

    // 0x1428940b6: add rax, rdx
    rax = v7315;

    // 0x1428940c1: mov rax, r10
    rax = v7171;

    // 0x1428940c8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3333;

    // 0x1428940cf: mov rcx, rdx
    rcx = v7371;

    // 0x1428940d2: and rcx, 0xffffffffffffff00
    rcx = t169;

    // 0x1428940dc: or rax, rcx
    rax = t170;

    // 0x1428940df: sub rdx, rax
    rdx = t171;

    // 0x1428940e2: mov rsi, r8
    rsi = v7144;

    // 0x1428940e5: imul rsi, rdx
    rsi = t172;

    // 0x1428940e9: add rax, rsi
    rax = t173;

    // 0x1428940ec: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3320;

    // 0x1428940f3: sub rcx, rax
    rcx = t174;

    // 0x1428940f6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5261;

    // 0x1428940fa: imul rcx, rdi
    rcx = v7415;

    // 0x1428940fe: add rsi, rcx
    rsi = t175;

    // 0x142894101: sub rdx, rsi
    rdx = t176;

    // 0x142894104: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3385;

    // 0x14289410b: sub rsi, rax
    rsi = t177;

    // 0x14289410e: sub rsi, rcx
    rsi = t178;

    // 0x142894111: add rcx, rax
    rcx = t179;

    // 0x142894114: mov rax, rdx
    rax = v7437;

    // 0x142894117: mov r8, qword ptr [rbp - 0x78]
    r8 = v5424;

    // 0x14289411b: imul rax, r8
    rax = t180;

    // 0x14289411f: sub rsi, rax
    rsi = t181;

    // 0x142894122: sub rdx, rax
    rdx = t182;

    // 0x142894125: add rcx, rax
    rcx = t183;

    // 0x142894128: imul rsi, r14
    rsi = v7479;

    // 0x14289412c: sub rdx, rsi
    rdx = t184;

    // 0x14289412f: add rcx, rsi
    rcx = t185;

    // 0x142894136: add rcx, rdx
    rcx = v7515;

    // 0x14289414b: add rax, qword ptr [rbp - 0xb0]
    rax = t186;

    // 0x142894152: imul rax, r8
    rax = t187;

    // 0x142894156: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3227;

    // 0x14289415d: add rax, rsi
    rax = t188;

    // 0x14289416a: sub rcx, rax
    rcx = t189;

    // 0x142894177: add rdx, rax
    rdx = t190;

    // 0x14289417e: add rdx, rcx
    rdx = v7582;

    // 0x1428941af: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4510;

    // 0x1428941b3: imul r10, rsi
    r10 = t191;

    // 0x1428941c1: add rax, r10
    rax = t192;

    // 0x1428941c4: imul rax, qword ptr [rbp - 0x10]
    rax = v7652;

    // 0x1428941c9: sub r10, rax
    r10 = t193;

    // 0x1428941d6: add rcx, r10
    rcx = t194;

    // 0x1428941de: sub r10, rcx
    r10 = v7664;

    // 0x1428941eb: add rdx, r10
    rdx = t195;

    // 0x1428941ee: imul rdx, rdi
    rdx = v7696;

    // 0x1428941f2: sub r10, rdx
    r10 = t196;

    // 0x1428941ff: add rdi, r10
    rdi = t197;

    // 0x142894202: imul rdi, r8
    rdi = t198;

    // 0x142894210: imul rsi, r8
    rsi = t199;

    // 0x142894214: sub r10, rdi
    r10 = t200;

    // 0x142894217: add r8, r10
    r8 = t201;

    // 0x14289421a: imul r8, r14
    r8 = v7744;

    // 0x14289421e: sub r10, r8
    r10 = t202;

    // 0x14289422b: add r9, r10
    r9 = t203;

    // 0x142894232: add rsi, qword ptr [rbp - 0x98]
    rsi = t204;

    // 0x142894239: add rsi, rax
    rsi = t205;

    // 0x14289423c: add rsi, rcx
    rsi = v7786;

    // 0x14289423f: add rsi, rdx
    rsi = t206;

    // 0x142894242: add rsi, rdi
    rsi = t207;

    // 0x142894245: add rsi, r8
    rsi = t208;

    // 0x142894248: add rsi, r9
    rsi = v7818;

    // 0x142894255: add rax, rsi
    rax = t209;

    // 0x142894258: add rax, r13
    rax = t210;

    // 0x142894262: pop rbp
    rbp = v2057;

    // 0x14039aefc: mov rsp, r12
    rsp = v7020;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7035;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7048;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6771;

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
    r9 = v7121;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7242;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7335;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7527;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7884;

    // 0x14014ff7b: mov rax, rcx
    rax = v7878;

    // 0x14014ff88: mov r10, rsi
    r10 = v8012;

    // 0x14014ff8b: imul r10, r8
    r10 = t211;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8020;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t212;

    // 0x14014ff96: mov rcx, r10
    rcx = v8020;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t213;

    // 0x14014ff9d: shr rbx, cl
    rbx = t214;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7934;

    // 0x14014ffa3: xor rbx, r10
    rbx = t215;

    // 0x14014ffa6: imul rbx, r8
    rbx = t216;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t217;

    // 0x14014ffad: shl rax, 0x30
    rax = t218;

    // 0x14014ffb1: or rax, r9
    rax = v8069;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t219;

    // 0x14014ffc9: neg rcx
    rcx = t220;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t221;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t222;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t223;

    // 0x14014fff8: imul rdx, rbx
    rdx = t224;

    // 0x140150003: sub r9, rdx
    r9 = t225;

    // 0x140150006: mov rdx, rax
    rdx = v8076;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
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
    *(uint8_t*)0x7fff001fee77 = t233;
    *(uint8_t*)0x7fff001fee76 = t234;
    *(uint8_t*)0x7fff001fee75 = t235;
    *(uint8_t*)0x7fff001fee74 = t236;
    *(uint8_t*)0x7fff001fee73 = t237;
    *(uint8_t*)0x7fff001fee72 = t238;
    *(uint8_t*)0x7fff001fee71 = t239;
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
    *(uint8_t*)0x7fff001fee97 = t240;
    *(uint8_t*)0x7fff001fee96 = t241;
    *(uint8_t*)0x7fff001fee95 = t242;
    *(uint8_t*)0x7fff001fee94 = t243;
    *(uint8_t*)0x7fff001fee93 = t244;
    *(uint8_t*)0x7fff001fee92 = t245;
    *(uint8_t*)0x7fff001fee91 = t246;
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
    *(uint8_t*)0x7fff001feecf = t247;
    *(uint8_t*)0x7fff001feece = t248;
    *(uint8_t*)0x7fff001feecd = t249;
    *(uint8_t*)0x7fff001feecc = t250;
    *(uint8_t*)0x7fff001feecb = t251;
    *(uint8_t*)0x7fff001feeca = t252;
    *(uint8_t*)0x7fff001feec9 = t253;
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
    *(uint8_t*)0x7fff001fee27 = t254;
    *(uint8_t*)0x7fff001fee26 = t255;
    *(uint8_t*)0x7fff001fee25 = t256;
    *(uint8_t*)0x7fff001fee24 = t257;
    *(uint8_t*)0x7fff001fee23 = t258;
    *(uint8_t*)0x7fff001fee22 = t259;
    *(uint8_t*)0x7fff001fee21 = t260;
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
    *(uint8_t*)0x7fff001fef2f = t261;
    *(uint8_t*)0x7fff001fef2e = t262;
    *(uint8_t*)0x7fff001fef2d = t263;
    *(uint8_t*)0x7fff001fef2c = t264;
    *(uint8_t*)0x7fff001fef2b = t265;
    *(uint8_t*)0x7fff001fef2a = t266;
    *(uint8_t*)0x7fff001fef29 = t267;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t268;
    *(uint8_t*)0x7fff001fef3e = t269;
    *(uint8_t*)0x7fff001fef3d = t270;
    *(uint8_t*)0x7fff001fef3c = t271;
    *(uint8_t*)0x7fff001fef3b = t272;
    *(uint8_t*)0x7fff001fef3a = t273;
    *(uint8_t*)0x7fff001fef39 = t274;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t275;
    *(uint8_t*)0x7fff001fef46 = t276;
    *(uint8_t*)0x7fff001fef45 = t277;
    *(uint8_t*)0x7fff001fef44 = t278;
    *(uint8_t*)0x7fff001fef43 = t279;
    *(uint8_t*)0x7fff001fef42 = t280;
    *(uint8_t*)0x7fff001fef41 = t281;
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
    *(uint8_t*)0x7fff001fef67 = t282;
    *(uint8_t*)0x7fff001fef66 = t283;
    *(uint8_t*)0x7fff001fef65 = t284;
    *(uint8_t*)0x7fff001fef64 = t285;
    *(uint8_t*)0x7fff001fef63 = t286;
    *(uint8_t*)0x7fff001fef62 = t287;
    *(uint8_t*)0x7fff001fef61 = t288;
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
    *(uint8_t*)0x7fff001fef97 = t289;
    *(uint8_t*)0x7fff001fef96 = t290;
    *(uint8_t*)0x7fff001fef95 = t291;
    *(uint8_t*)0x7fff001fef94 = t292;
    *(uint8_t*)0x7fff001fef93 = t293;
    *(uint8_t*)0x7fff001fef92 = t294;
    *(uint8_t*)0x7fff001fef91 = t295;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t296;
    *(uint8_t*)0x7fff001fef9e = t297;
    *(uint8_t*)0x7fff001fef9d = t298;
    *(uint8_t*)0x7fff001fef9c = t299;
    *(uint8_t*)0x7fff001fef9b = t300;
    *(uint8_t*)0x7fff001fef9a = t301;
    *(uint8_t*)0x7fff001fef99 = t302;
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
    *(uint8_t*)0x7fff001fefb7 = t303;
    *(uint8_t*)0x7fff001fefb6 = t304;
    *(uint8_t*)0x7fff001fefb5 = t305;
    *(uint8_t*)0x7fff001fefb4 = t306;
    *(uint8_t*)0x7fff001fefb3 = t307;
    *(uint8_t*)0x7fff001fefb2 = t308;
    *(uint8_t*)0x7fff001fefb1 = t309;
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

    // 0x1404319f4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414df394: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414df3a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142893282: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142893295: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1428932a1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1428932ba: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1a6c99299098f991;

    // 0x1428932ce: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1a6c99299098f992;

    // 0x142893375: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3011;

    // 0x1428933e3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2924;

    // 0x142893413: cmp r15, r9
    *(bytes<0>*)<sym> = 0x7ced9b0612f9481f;

    // 0x142893419: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3204;

    // 0x142893427: cmp r15, r9
    *(bytes<0>*)<sym> = 0x7ced9b0612f94820;

    // 0x14289342e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x96;
    *(uint8_t*)0x7fff001feda6 = 0x86;
    *(uint8_t*)0x7fff001feda5 = 0xee;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0x63;
    *(uint8_t*)0x7fff001feda2 = 0x51;
    *(uint8_t*)0x7fff001feda1 = 0xcf;
    *(uint64_t*)0x7fff001feda0 = v3227;

    // 0x14289343a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t310;
    *(uint8_t*)0x7fff001fee0e = t311;
    *(uint8_t*)0x7fff001fee0d = t312;
    *(uint8_t*)0x7fff001fee0c = t313;
    *(uint8_t*)0x7fff001fee0b = t314;
    *(uint8_t*)0x7fff001fee0a = t315;
    *(uint8_t*)0x7fff001fee09 = t316;
    *(uint64_t*)0x7fff001fee08 = v3240;

    // 0x142893443: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t317;
    *(uint8_t*)0x7fff001fedd6 = t318;
    *(uint8_t*)0x7fff001fedd5 = t319;
    *(uint8_t*)0x7fff001fedd4 = t320;
    *(uint8_t*)0x7fff001fedd3 = t321;
    *(uint8_t*)0x7fff001fedd2 = t322;
    *(uint8_t*)0x7fff001fedd1 = t323;
    *(uint64_t*)0x7fff001fedd0 = v3253;

    // 0x14289344c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v3266;

    // 0x142893460: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t324;
    *(uint8_t*)0x7fff001fed56 = t325;
    *(uint8_t*)0x7fff001fed55 = t326;
    *(uint8_t*)0x7fff001fed54 = t327;
    *(uint8_t*)0x7fff001fed53 = t328;
    *(uint8_t*)0x7fff001fed52 = t329;
    *(uint8_t*)0x7fff001fed51 = t330;
    *(uint64_t*)0x7fff001fed50 = v3281;

    // 0x14289346f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t331;
    *(uint8_t*)0x7fff001fedde = t332;
    *(uint8_t*)0x7fff001feddd = t333;
    *(uint8_t*)0x7fff001feddc = t334;
    *(uint8_t*)0x7fff001feddb = t335;
    *(uint8_t*)0x7fff001fedda = t336;
    *(uint8_t*)0x7fff001fedd9 = t337;
    *(uint64_t*)0x7fff001fedd8 = v3294;

    // 0x14289347b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t338;
    *(uint8_t*)0x7fff001fed76 = t339;
    *(uint8_t*)0x7fff001fed75 = t340;
    *(uint8_t*)0x7fff001fed74 = t341;
    *(uint8_t*)0x7fff001fed73 = t342;
    *(uint8_t*)0x7fff001fed72 = t343;
    *(uint8_t*)0x7fff001fed71 = t344;
    *(uint64_t*)0x7fff001fed70 = v3307;

    // 0x14289348a: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t345;
    *(uint8_t*)0x7fff001fed3e = t346;
    *(uint8_t*)0x7fff001fed3d = t347;
    *(uint8_t*)0x7fff001fed3c = t348;
    *(uint8_t*)0x7fff001fed3b = t349;
    *(uint8_t*)0x7fff001fed3a = t350;
    *(uint8_t*)0x7fff001fed39 = t351;
    *(uint64_t*)0x7fff001fed38 = v3320;

    // 0x142893499: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t352;
    *(uint8_t*)0x7fff001fed46 = t353;
    *(uint8_t*)0x7fff001fed45 = t354;
    *(uint8_t*)0x7fff001fed44 = t355;
    *(uint8_t*)0x7fff001fed43 = t356;
    *(uint8_t*)0x7fff001fed42 = t357;
    *(uint8_t*)0x7fff001fed41 = t358;
    *(uint64_t*)0x7fff001fed40 = v3333;

    // 0x1428934a3: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3346;

    // 0x1428934ab: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3359;

    // 0x1428934b6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3372;

    // 0x1428934be: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3385;

    // 0x1428934cd: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3400;

    // 0x1428934f8: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5d5278e4cffe789a;

    // 0x142893567: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2851;

    // 0x14289358f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xc0;
    *(uint8_t*)0x7fff001fed5e = 0x82;
    *(uint8_t*)0x7fff001fed5d = 0xa8;
    *(uint8_t*)0x7fff001fed5c = 0x73;
    *(uint8_t*)0x7fff001fed5b = 0xa4;
    *(uint8_t*)0x7fff001fed5a = 0xe6;
    *(uint8_t*)0x7fff001fed59 = 0x40;
    *(uint64_t*)0x7fff001fed58 = v3623;

    // 0x1428935e8: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x142893619: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142893620: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x395c63a8;

    // 0x142893652: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289365c: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x4e1ff2e0;

    // 0x1428936ad: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xa7;
    *(uint8_t*)0x7fff001fed6e = 0xf;
    *(uint8_t*)0x7fff001fed6d = 0xf9;
    *(uint8_t*)0x7fff001fed6c = 0x70;
    *(uint8_t*)0x7fff001fed6b = 0x39;
    *(uint8_t*)0x7fff001fed6a = 0x5c;
    *(uint8_t*)0x7fff001fed69 = 0x63;
    *(uint64_t*)0x7fff001fed68 = v4003;

    // 0x142893713: mov ecx, edx
    *(bytes<0>*)<sym> = t359;

    // 0x14289371b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x14;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v4171;

    // 0x142893745: mov ecx, edx
    *(bytes<0>*)<sym> = t360;

    // 0x14289377e: mov ecx, edx
    *(bytes<0>*)<sym> = t361;

    // 0x1428937bd: mov ecx, edx
    *(bytes<0>*)<sym> = t362;

    // 0x14289380e: mov ecx, edx
    *(bytes<0>*)<sym> = t363;

    // 0x142893827: cmp r14, rax
    *(bytes<0>*)<sym> = t364;

    // 0x142893832: and eax, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x142893837: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t366;
    *(uint8_t*)0x7fff001fedb6 = t367;
    *(uint8_t*)0x7fff001fedb5 = t368;
    *(uint8_t*)0x7fff001fedb4 = t369;
    *(uint8_t*)0x7fff001fedb3 = t370;
    *(uint8_t*)0x7fff001fedb2 = t371;
    *(uint8_t*)0x7fff001fedb1 = t372;
    *(uint64_t*)0x7fff001fedb0 = v4510;

    // 0x142893904: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4756;

    // 0x142893961: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5fef9ea52dc4a1a2;

    // 0x142893975: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4884;

    // 0x1428939ff: mov ecx, edx
    *(bytes<0>*)<sym> = t373;

    // 0x142893a2a: mov ecx, edx
    *(bytes<0>*)<sym> = t374;

    // 0x142893a63: mov ecx, edx
    *(bytes<0>*)<sym> = t375;

    // 0x142893a95: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xd9;
    *(uint8_t*)0x7fff001fedce = 0xb2;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0x93;
    *(uint8_t*)0x7fff001fedcb = 0x4d;
    *(uint8_t*)0x7fff001fedca = 0x58;
    *(uint8_t*)0x7fff001fedc9 = 0xd2;
    *(uint64_t*)0x7fff001fedc8 = v4133;

    // 0x142893aaa: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5261;

    // 0x142893adf: mov ecx, edx
    *(bytes<0>*)<sym> = t376;

    // 0x142893afb: cmp r14, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x142893b22: mov ecx, edx
    *(bytes<0>*)<sym> = t378;

    // 0x142893b27: movzx eax, r10b
    *(bytes<0>*)<sym> = t379;
    *(bytes<0>*)<sym> = t380;

    // 0x142893b2b: and r13d, eax
    *(bytes<0>*)<sym> = t381;

    // 0x142893b2e: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t382;
    *(uint8_t*)0x7fff001fedbe = t383;
    *(uint8_t*)0x7fff001fedbd = t384;
    *(uint8_t*)0x7fff001fedbc = t385;
    *(uint8_t*)0x7fff001fedbb = t386;
    *(uint8_t*)0x7fff001fedba = t387;
    *(uint8_t*)0x7fff001fedb9 = t388;
    *(uint64_t*)0x7fff001fedb8 = v5424;

    // 0x142893b3c: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t389;
    *(uint8_t*)0x7fff001fed86 = t390;
    *(uint8_t*)0x7fff001fed85 = t391;
    *(uint8_t*)0x7fff001fed84 = t392;
    *(uint8_t*)0x7fff001fed83 = t393;
    *(uint8_t*)0x7fff001fed82 = t394;
    *(uint8_t*)0x7fff001fed81 = t395;
    *(uint64_t*)0x7fff001fed80 = v5453;

    // 0x142893c90: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5831;

    // 0x142893ccf: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t396;
    *(uint8_t*)0x7fff001fee16 = t397;
    *(uint8_t*)0x7fff001fee15 = t398;
    *(uint8_t*)0x7fff001fee14 = t399;
    *(uint8_t*)0x7fff001fee13 = t400;
    *(uint8_t*)0x7fff001fee12 = t401;
    *(uint8_t*)0x7fff001fee11 = t402;
    *(uint64_t*)0x7fff001fee10 = v5945;

    // 0x142893ced: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t403;
    *(uint8_t*)0x7fff001fee0e = t404;
    *(uint8_t*)0x7fff001fee0d = t405;
    *(uint8_t*)0x7fff001fee0c = t406;
    *(uint8_t*)0x7fff001fee0b = t407;
    *(uint8_t*)0x7fff001fee0a = t408;
    *(uint8_t*)0x7fff001fee09 = t409;
    *(uint64_t*)0x7fff001fee08 = v5987;

    // 0x142893d62: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5939;

    // 0x142893d70: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t410;
    *(uint8_t*)0x7fff001fee1e = t411;
    *(uint8_t*)0x7fff001fee1d = t412;
    *(uint8_t*)0x7fff001fee1c = t413;
    *(uint8_t*)0x7fff001fee1b = t414;
    *(uint8_t*)0x7fff001fee1a = t415;
    *(uint8_t*)0x7fff001fee19 = t416;
    *(uint64_t*)0x7fff001fee18 = v6181;

    // 0x142893d8a: test rax, rax
    *(bytes<0>*)<sym> = v5759;

    // 0x142893d99: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6246;

    // 0x142893da7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t417;
    *(uint8_t*)0x7fff001fedd6 = t418;
    *(uint8_t*)0x7fff001fedd5 = t419;
    *(uint8_t*)0x7fff001fedd4 = t420;
    *(uint8_t*)0x7fff001fedd3 = t421;
    *(uint8_t*)0x7fff001fedd2 = t422;
    *(uint8_t*)0x7fff001fedd1 = t423;
    *(uint64_t*)0x7fff001fedd0 = v6270;

    // 0x142893dd3: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t424;
    *(uint8_t*)0x7fff001fee06 = t425;
    *(uint8_t*)0x7fff001fee05 = t426;
    *(uint8_t*)0x7fff001fee04 = t427;
    *(uint8_t*)0x7fff001fee03 = t428;
    *(uint8_t*)0x7fff001fee02 = t429;
    *(uint8_t*)0x7fff001fee01 = t430;
    *(uint64_t*)0x7fff001fee00 = v6319;

    // 0x142893e28: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142893e31: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfff1f146;

    // 0x142893e60: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142893eaa: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142893eb2: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142893f48: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x142893f62: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x142893f78: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x142893f95: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6975;

    // 0x142893f9c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x3f;

    // 0x142893fa8: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x142893fb5: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t431;
    *(uint8_t*)0x7fff001fee46 = t432;
    *(uint8_t*)0x7fff001fee45 = t433;
    *(uint8_t*)0x7fff001fee44 = t434;
    *(uint8_t*)0x7fff001fee43 = t435;
    *(uint8_t*)0x7fff001fee42 = t436;
    *(uint8_t*)0x7fff001fee41 = t437;
    *(uint64_t*)0x7fff001fee40 = v7022;

    // 0x142893fbd: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v7035;

    // 0x142893fc6: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
    *(uint64_t*)0x7fff001fee70 = v7048;

    // 0x142893fcb: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t452;
    *(uint8_t*)0x7fff001fee8e = t453;
    *(uint8_t*)0x7fff001fee8d = t454;
    *(uint8_t*)0x7fff001fee8c = t455;
    *(uint8_t*)0x7fff001fee8b = t456;
    *(uint8_t*)0x7fff001fee8a = t457;
    *(uint8_t*)0x7fff001fee89 = t458;
    *(uint64_t*)0x7fff001fee88 = v6771;

    // 0x142893ff9: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7121;

    // 0x142894063: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t459;
    *(uint8_t*)0x7fff001fef36 = t460;
    *(uint8_t*)0x7fff001fef35 = t461;
    *(uint8_t*)0x7fff001fef34 = t462;
    *(uint8_t*)0x7fff001fef33 = t463;
    *(uint8_t*)0x7fff001fef32 = t464;
    *(uint8_t*)0x7fff001fef31 = t465;
    *(uint64_t*)0x7fff001fef30 = v7242;

    // 0x1428940b9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t466;
    *(uint8_t*)0x7fff001fef3e = t467;
    *(uint8_t*)0x7fff001fef3d = t468;
    *(uint8_t*)0x7fff001fef3c = t469;
    *(uint8_t*)0x7fff001fef3b = t470;
    *(uint8_t*)0x7fff001fef3a = t471;
    *(uint8_t*)0x7fff001fef39 = t472;
    *(uint64_t*)0x7fff001fef38 = v7335;

    // 0x142894139: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t473;
    *(uint8_t*)0x7fff001fefb6 = t474;
    *(uint8_t*)0x7fff001fefb5 = t475;
    *(uint8_t*)0x7fff001fefb4 = t476;
    *(uint8_t*)0x7fff001fefb3 = t477;
    *(uint8_t*)0x7fff001fefb2 = t478;
    *(uint8_t*)0x7fff001fefb1 = t479;
    *(uint64_t*)0x7fff001fefb0 = v7527;

    // 0x142894181: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t480;
    *(uint8_t*)0x7fff001fefde = t481;
    *(uint8_t*)0x7fff001fefdd = t482;
    *(uint8_t*)0x7fff001fefdc = t483;
    *(uint8_t*)0x7fff001fefdb = t484;
    *(uint8_t*)0x7fff001fefda = t485;
    *(uint8_t*)0x7fff001fefd9 = t486;
    *(uint64_t*)0x7fff001fefd8 = v7594;

    // 0x142894196: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7615;

    // 0x14039aeff: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x14039af04;

    // 0x14039af0c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x14039af10;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t487;
    *(uint8_t*)0x7fff001feff6 = t488;
    *(uint8_t*)0x7fff001feff5 = t489;
    *(uint8_t*)0x7fff001feff4 = t490;
    *(uint8_t*)0x7fff001feff3 = t491;
    *(uint8_t*)0x7fff001feff2 = t492;
    *(uint8_t*)0x7fff001feff1 = t493;
    *(uint64_t*)0x7fff001feff0 = v7890;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t494;
    *(uint8_t*)0x7fff001fefee = t495;
    *(uint8_t*)0x7fff001fefed = t496;
    *(uint8_t*)0x7fff001fefec = t497;
    *(uint8_t*)0x7fff001fefeb = t498;
    *(uint8_t*)0x7fff001fefea = t499;
    *(uint8_t*)0x7fff001fefe9 = t500;
    *(uint64_t*)0x7fff001fefe8 = v7898;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t501;
    *(uint8_t*)0x7fff001fefe6 = t502;
    *(uint8_t*)0x7fff001fefe5 = t503;
    *(uint8_t*)0x7fff001fefe4 = t504;
    *(uint8_t*)0x7fff001fefe3 = t505;
    *(uint8_t*)0x7fff001fefe2 = t506;
    *(uint8_t*)0x7fff001fefe1 = t507;
    *(uint64_t*)0x7fff001fefe0 = v7930;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t508;
    *(uint8_t*)0x7fff001fefde = t509;
    *(uint8_t*)0x7fff001fefdd = t510;
    *(uint8_t*)0x7fff001fefdc = t511;
    *(uint8_t*)0x7fff001fefdb = t512;
    *(uint8_t*)0x7fff001fefda = t513;
    *(uint8_t*)0x7fff001fefd9 = t514;
    *(uint64_t*)0x7fff001fefd8 = v7928;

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
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;
```
