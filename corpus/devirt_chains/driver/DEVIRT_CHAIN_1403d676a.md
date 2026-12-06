# Devirtualized pseudocode — chain driver_1403d676a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d676a` |
| seed | `0x921b45ac129bd812` |
| insns_emulated | `3838` |
| expected_insns | `1456` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1220` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1372 |
| raw mem_writes | 5943 |
| stmts after lifting | 2755 |
| constant-only writes before fold | 1603 |
| constant-only writes after fold  | 1603 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 947 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.87 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xffff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1222
```

## CSE common sub-expressions

```
    t1 = (v3005 + v3012)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3304 - v3025)
    t4 = (v3327 + v3319)
    t5 = zext<?>(v3337)
    t6 = concat(extract<63:8>(v3338), 0x1)
    t7 = (v3349 + v3306)
    t8 = concat(v4086, v4087, v4088, v4089, v4090, v4091, v4092, v4097)
    t9 = (v4358 >> 0x27)
   t10 = (0x18 + v4275)
   t11 = (v4367 & v4382)
   t12 = zext<?>(v4399)
   t13 = zext<?>(v4402)
   t14 = (v4419 + v4384)
   t15 = (v4403 << 0x27)
   t16 = (v4427 + v4435)
   t17 = (v4442 - v4312)
   t18 = (0x20 + v4369)
   t19 = (v4608 & v4610)
   t20 = zext<?>(v4627)
   t21 = (v4644 + v4612)
   t22 = (v4628 << 0x27)
   t23 = (v4652 + v4660)
   t24 = (v4667 - v4572)
   t25 = (v4849 - v4841)
   t26 = (v4851 - v4861)
   t27 = (v4873 + v4865)
   t28 = (v5069 - v5062)
   t29 = (v5079 + v5071)
   t30 = (v5454 - v5461)
   t31 = (v5471 + v5463)
   t32 = (0x8 + v4753)
   t33 = (v5616 & v5618)
   t34 = (v4753 >> 0x27)
   t35 = zext<?>(v5642)
   t36 = (v5643 << 0x27)
   t37 = (v5651 | v5620)
   t38 = (v5676 - v5658)
   t39 = (v5893 & v5906)
   t40 = (v5919 >> 0x22)
   t41 = zext<?>(v5987)
   t42 = (v6000 >> 0x1b)
   t43 = zext<?>(v6038)
   t44 = zext<?>(v6041)
   t45 = zext<?>(v6049)
   t46 = zext<?>(v6057)
   t47 = (v6065 >> 0x1c)
   t48 = zext<?>(v6083)
   t49 = zext<?>(v6086)
   t50 = zext<?>(v6138)
   t51 = zext<?>(v6162)
   t52 = (v6154 << 0x1c)
   t53 = (v6058 | v6170)
   t54 = (v5970 >> 0x38)
   t55 = concat(extract<63:8>(v6087), (((~(v6233) & ~(v6237)) == 1) ? 0x1 : 0x0))
   t56 = concat(0x0, (((~(v6233) & ~(v6237)) == 1) ? 0x1 : 0x0))
   t57 = concat(extract<63:8>(v6139), 0x0)
   t58 = concat(extract<63:8>(v6333), (extract<7:0>(v6333) + (((~(v6233) & ~(v6237)) == 1) ? 0x1 : 0x0)))
   t59 = (v6349 & v6177)
   t60 = zext<?>(v6367)
   t61 = (v6368 << 0x38)
   t62 = (v6351 | v6370)
   t63 = (v6405 + v6377)
   t64 = (v6419 - v6429)
   t65 = (v6429 + v6395)
   t66 = (v6449 + v6441)
   t67 = (v7949 >> 0xa)
   t68 = (v7994 - v7951)
   t69 = (v7951 + v8008)
   t70 = (v8020 - v8012)
   t71 = (v8008 + v8032)
   t72 = (v7996 - v8036)
   t73 = (v8060 - v8012)
   t74 = (v8062 - v8032)
   t75 = (v8090 * v7947)
   t76 = (v8092 - v8012)
   t77 = (v8096 - v8032)
   t78 = (v8032 + v8012)
   t79 = (v8218 - v8220)
   t80 = -(v8220)
   t81 = (v8240 - v8232)
   t82 = (v8232 + v8220)
   t83 = (v8232 + v8256)
   t84 = (v8222 - v8262)
   t85 = (v8297 & v8295)
   t86 = (v8308 | v8299)
   t87 = (v8322 * v8315)
   t88 = (v8315 - v8260)
   t89 = (v8324 - v8260)
   t90 = (v8260 + v8256)
   t91 = (v8328 - v8256)
   t92 = (v8336 - v8256)
   t93 = (v8462 - v8464)
   t94 = -(v8464)
   t95 = (v8464 + v8476)
   t96 = (v8482 - v8476)
   t97 = (v8466 - v8476)
   t98 = (v8490 + v8514)
   t99 = (v8506 - v8514)
  t100 = zext<?>(v8593)
  t101 = zext<?>(v8598)
  t102 = (v8606 >> 0x17)
  t103 = zext<?>(v8615)
  t104 = zext<?>(v8618)
  t105 = concat(0x0, ((v8639 == 0) ? 0x1 : 0x0))
  t106 = concat(0x0, (((~(v8654) & ~(v8658)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v8662)
  t108 = zext<?>(v8667)
  t109 = (v8668 << 0x17)
  t110 = zext<?>(v8685)
  t111 = zext<?>(v8688)
  t112 = (v8689 | v8678)
  t113 = zext<?>(v8703)
  t114 = (v8591 >> 0x2e)
  t115 = zext<?>(v8718)
  t116 = zext<?>(v8721)
  t117 = concat(0x0, ((v8741 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v8745)
  t119 = zext<?>(v8748)
  t120 = zext<?>(v8756)
  t121 = zext<?>(v8764)
  t122 = concat(0x0, ((v8785 == 0) ? 0x1 : 0x0))
  t123 = zext<?>(v8789)
  t124 = concat(0xa9cffb71a4447b, (((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, ((((~(v8654) & ~(v8658)) == 1) ? 0x1 : 0x0) | (((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0)))
  t126 = zext<?>(v8863)
  t127 = zext<?>(v8866)
  t128 = zext<?>(v8875)
  t129 = zext<?>(v8884)
  t130 = (v8696 & v8893)
  t131 = zext<?>(v8902)
  t132 = (v8903 << 0x2e)
  t133 = (v8895 | v8911)
  t134 = (v8925 - v8918)
  t135 = -(v8918)
  t136 = (v8943 - v8937)
  t137 = (v8961 + v8937)
  t138 = (v8918 + v8965)
  t139 = (v8927 - v8965)
  t140 = (v9009 - v8997)
  t141 = (v9024 + v9016)
  t142 = (v9064 - v9040)
  t143 = -(v9160)
  t144 = (v9194 * v9196)
  t145 = (v9198 + v9180)
  t146 = (v9180 + v9196)
  t147 = (v9493 - v9462)
  t148 = (v9495 - v9489)
  t149 = (v9513 + v9511)
  t150 = (v9523 - v9525)
  t151 = (v9548 + v9525)
  t152 = (v9583 + v9535)
  t153 = concat(extract<63:8>(v9525), 0x1)
  t154 = (v9766 - v9196)
  t155 = (v9196 + v9790)
  t156 = (v9804 - v9794)
  t157 = (v9819 + v9811)
  t158 = (v9794 + v9829)
  t159 = (v9829 + v9790)
  t160 = (v9849 - v9841)
  t161 = (v9560 & v9859)
  t162 = (v9887 | v9861)
  t163 = (v9911 * v9894)
  t164 = (v9894 - v9833)
  t165 = (v9913 - v9833)
  t166 = extract<63:56>(v2048)
  t167 = extract<55:48>(v2048)
  t168 = extract<47:40>(v2048)
  t169 = extract<39:32>(v2048)
  t170 = extract<31:24>(v2048)
  t171 = extract<23:16>(v2048)
  t172 = extract<15:8>(v2048)
  t173 = extract<63:56>(v2050)
  t174 = extract<55:48>(v2050)
  t175 = extract<47:40>(v2050)
  t176 = extract<39:32>(v2050)
  t177 = extract<31:24>(v2050)
  t178 = extract<23:16>(v2050)
  t179 = extract<15:8>(v2050)
  t180 = extract<63:56>(v2054)
  t181 = extract<55:48>(v2054)
  t182 = extract<47:40>(v2054)
  t183 = extract<39:32>(v2054)
  t184 = extract<31:24>(v2054)
  t185 = extract<23:16>(v2054)
  t186 = extract<15:8>(v2054)
  t187 = extract<63:56>(v2058)
  t188 = extract<55:48>(v2058)
  t189 = extract<47:40>(v2058)
  t190 = extract<39:32>(v2058)
  t191 = extract<31:24>(v2058)
  t192 = extract<23:16>(v2058)
  t193 = extract<15:8>(v2058)
  t194 = extract<63:56>(v2056)
  t195 = extract<55:48>(v2056)
  t196 = extract<47:40>(v2056)
  t197 = extract<39:32>(v2056)
  t198 = extract<31:24>(v2056)
  t199 = extract<23:16>(v2056)
  t200 = extract<15:8>(v2056)
  t201 = extract<63:56>(v2051)
  t202 = extract<55:48>(v2051)
  t203 = extract<47:40>(v2051)
  t204 = extract<39:32>(v2051)
  t205 = extract<31:24>(v2051)
  t206 = extract<23:16>(v2051)
  t207 = extract<15:8>(v2051)
  t208 = extract<63:56>(v2053)
  t209 = extract<55:48>(v2053)
  t210 = extract<47:40>(v2053)
  t211 = extract<39:32>(v2053)
  t212 = extract<31:24>(v2053)
  t213 = extract<23:16>(v2053)
  t214 = extract<15:8>(v2053)
  t215 = extract<63:56>(v2055)
  t216 = extract<55:48>(v2055)
  t217 = extract<47:40>(v2055)
  t218 = extract<39:32>(v2055)
  t219 = extract<31:24>(v2055)
  t220 = extract<23:16>(v2055)
  t221 = extract<15:8>(v2055)
  t222 = extract<63:56>(v2057)
  t223 = extract<55:48>(v2057)
  t224 = extract<47:40>(v2057)
  t225 = extract<39:32>(v2057)
  t226 = extract<31:24>(v2057)
  t227 = extract<23:16>(v2057)
  t228 = extract<15:8>(v2057)
  t229 = extract<63:56>(v2403)
  t230 = extract<55:48>(v2403)
  t231 = extract<47:40>(v2403)
  t232 = extract<39:32>(v2403)
  t233 = extract<31:24>(v2403)
  t234 = extract<23:16>(v2403)
  t235 = extract<15:8>(v2403)
  t236 = extract<63:56>(v2059)
  t237 = extract<55:48>(v2059)
  t238 = extract<47:40>(v2059)
  t239 = extract<39:32>(v2059)
  t240 = extract<31:24>(v2059)
  t241 = extract<23:16>(v2059)
  t242 = extract<15:8>(v2059)
  t243 = extract<63:56>(v2049)
  t244 = extract<55:48>(v2049)
  t245 = extract<47:40>(v2049)
  t246 = extract<39:32>(v2049)
  t247 = extract<31:24>(v2049)
  t248 = extract<23:16>(v2049)
  t249 = extract<15:8>(v2049)
  t250 = extract<63:56>(v3012)
  t251 = extract<55:48>(v3012)
  t252 = extract<47:40>(v3012)
  t253 = extract<39:32>(v3012)
  t254 = extract<31:24>(v3012)
  t255 = extract<23:16>(v3012)
  t256 = extract<15:8>(v3012)
  t257 = extract<63:56>(v3106)
  t258 = extract<55:48>(v3106)
  t259 = extract<47:40>(v3106)
  t260 = extract<39:32>(v3106)
  t261 = extract<31:24>(v3106)
  t262 = extract<23:16>(v3106)
  t263 = extract<15:8>(v3106)
  t264 = extract<63:56>(v3119)
  t265 = extract<55:48>(v3119)
  t266 = extract<47:40>(v3119)
  t267 = extract<39:32>(v3119)
  t268 = extract<31:24>(v3119)
  t269 = extract<23:16>(v3119)
  t270 = extract<15:8>(v3119)
  t271 = extract<63:56>(v3132)
  t272 = extract<55:48>(v3132)
  t273 = extract<47:40>(v3132)
  t274 = extract<39:32>(v3132)
  t275 = extract<31:24>(v3132)
  t276 = extract<23:16>(v3132)
  t277 = extract<15:8>(v3132)
  t278 = extract<63:56>(v3145)
  t279 = extract<55:48>(v3145)
  t280 = extract<47:40>(v3145)
  t281 = extract<39:32>(v3145)
  t282 = extract<31:24>(v3145)
  t283 = extract<23:16>(v3145)
  t284 = extract<15:8>(v3145)
  t285 = extract<63:56>(v3184)
  t286 = extract<55:48>(v3184)
  t287 = extract<47:40>(v3184)
  t288 = extract<39:32>(v3184)
  t289 = extract<31:24>(v3184)
  t290 = extract<23:16>(v3184)
  t291 = extract<15:8>(v3184)
  t292 = extract<63:56>(v3210)
  t293 = extract<55:48>(v3210)
  t294 = extract<47:40>(v3210)
  t295 = extract<39:32>(v3210)
  t296 = extract<31:24>(v3210)
  t297 = extract<23:16>(v3210)
  t298 = extract<15:8>(v3210)
  t299 = extract<63:56>(v3223)
  t300 = extract<55:48>(v3223)
  t301 = extract<47:40>(v3223)
  t302 = extract<39:32>(v3223)
  t303 = extract<31:24>(v3223)
  t304 = extract<23:16>(v3223)
  t305 = extract<15:8>(v3223)
  t306 = extract<63:56>(v3262)
  t307 = extract<55:48>(v3262)
  t308 = extract<47:40>(v3262)
  t309 = extract<39:32>(v3262)
  t310 = extract<31:24>(v3262)
  t311 = extract<23:16>(v3262)
  t312 = extract<15:8>(v3262)
  t313 = extract<63:56>(v3025)
  t314 = extract<55:48>(v3025)
  t315 = extract<47:40>(v3025)
  t316 = extract<39:32>(v3025)
  t317 = extract<31:24>(v3025)
  t318 = extract<23:16>(v3025)
  t319 = extract<15:8>(v3025)
  t320 = extract<31:0>(v3298)
  t321 = extract<63:56>(v4083)
  t322 = extract<55:48>(v4083)
  t323 = extract<47:40>(v4083)
  t324 = extract<39:32>(v4083)
  t325 = extract<31:24>(v4083)
  t326 = extract<23:16>(v4083)
  t327 = extract<15:8>(v4083)
  t328 = (v4384 - 0x18)
  t329 = extract<31:0>(v4360)
  t330 = (v4399 + zext<?>(v4393))
  t331 = (v4612 - 0x20)
  t332 = (extract<31:0>(v4360) + zext<?>(v4621))
  t333 = extract<63:56>(v5511)
  t334 = extract<55:48>(v5511)
  t335 = extract<47:40>(v5511)
  t336 = extract<39:32>(v5511)
  t337 = extract<31:24>(v5511)
  t338 = extract<23:16>(v5511)
  t339 = extract<15:8>(v5511)
  t340 = (v5620 - 0x8)
  t341 = (extract<31:0>(v5627) + zext<?>(v5636))
  t342 = extract<63:56>(v5658)
  t343 = extract<55:48>(v5658)
  t344 = extract<47:40>(v5658)
  t345 = extract<39:32>(v5658)
  t346 = extract<31:24>(v5658)
  t347 = extract<23:16>(v5658)
  t348 = extract<15:8>(v5658)
  t349 = extract<63:56>(v5686)
  t350 = extract<55:48>(v5686)
  t351 = extract<47:40>(v5686)
  t352 = extract<39:32>(v5686)
  t353 = extract<31:24>(v5686)
  t354 = extract<23:16>(v5686)
  t355 = extract<15:8>(v5686)
  t356 = extract<31:0>(v5970)
  t357 = (v6038 & 0xfffffff)
  t358 = (v5987 & 0xfffffff)
  t359 = extract<31:0>(v6067)
  t360 = (extract<31:0>(v6067) & 0xfffffff)
  t361 = (v6083 & 0xfffffff)
  t362 = (0xfffffff & v6083)
  t363 = (v6086 - v6138)
  t364 = (extract<7:0>(v6333) + (((~(v6233) & ~(v6237)) == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v6366)
  t366 = extract<63:56>(v6377)
  t367 = extract<55:48>(v6377)
  t368 = extract<47:40>(v6377)
  t369 = extract<39:32>(v6377)
  t370 = extract<31:24>(v6377)
  t371 = extract<23:16>(v6377)
  t372 = extract<15:8>(v6377)
  t373 = extract<63:56>(v6507)
  t374 = extract<55:48>(v6507)
  t375 = extract<47:40>(v6507)
  t376 = extract<39:32>(v6507)
  t377 = extract<31:24>(v6507)
  t378 = extract<23:16>(v6507)
  t379 = extract<15:8>(v6507)
  t380 = extract<63:56>(v7804)
  t381 = extract<55:48>(v7804)
  t382 = extract<47:40>(v7804)
  t383 = extract<39:32>(v7804)
  t384 = extract<31:24>(v7804)
  t385 = extract<23:16>(v7804)
  t386 = extract<15:8>(v7804)
  t387 = extract<31:0>(v8591)
  t388 = (v8593 & 0x7fffff)
  t389 = extract<31:0>((0xffffffffffffffff + v8591))
  t390 = (v8615 & 0x7fffff)
  t391 = (v8618 - 0x7fffff)
  t392 = (v8598 - v8618)
  t393 = extract<31:0>((v8608 + v8643))
  t394 = (v8662 - extract<31:0>(v8660))
  t395 = (v8685 & 0x7fffff)
  t396 = (v8667 & 0x7fffff)
  t397 = extract<31:0>(v8711)
  t398 = (v8718 | 0x3)
  t399 = (v8662 & 0x7fffff)
  t400 = (v8745 - 0x1)
  t401 = (extract<31:0>(v8743) & extract<31:0>(v8643))
  t402 = (v8748 & 0x7fffff)
  t403 = (v8764 - 0x7fffff)
  t404 = (extract<31:0>(v8787) | v8756)
  t405 = (v8703 - v8764)
  t406 = extract<63:56>(v8208)
  t407 = extract<55:48>(v8208)
  t408 = extract<47:40>(v8208)
  t409 = extract<39:32>(v8208)
  t410 = extract<31:24>(v8208)
  t411 = extract<23:16>(v8208)
  t412 = extract<15:8>(v8208)
  t413 = extract<63:56>(v8454)
  t414 = extract<55:48>(v8454)
  t415 = extract<47:40>(v8454)
  t416 = extract<39:32>(v8454)
  t417 = extract<31:24>(v8454)
  t418 = extract<23:16>(v8454)
  t419 = extract<15:8>(v8454)
  t420 = extract<63:56>(v8583)
  t421 = extract<55:48>(v8583)
  t422 = extract<47:40>(v8583)
  t423 = extract<39:32>(v8583)
  t424 = extract<31:24>(v8583)
  t425 = extract<23:16>(v8583)
  t426 = extract<15:8>(v8583)
  t427 = ((((~(v8654) & ~(v8658)) == 1) ? 0x1 : 0x0) | (((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0))
  t428 = zext<?>(v8862)
  t429 = (v8863 + v8721)
  t430 = (v8789 + extract<31:0>(v8711))
  t431 = (v8875 - v8866)
  t432 = (v8884 + 0x3)
  t433 = extract<63:56>(v9104)
  t434 = extract<55:48>(v9104)
  t435 = extract<47:40>(v9104)
  t436 = extract<39:32>(v9104)
  t437 = extract<31:24>(v9104)
  t438 = extract<23:16>(v9104)
  t439 = extract<15:8>(v9104)
  t440 = extract<63:56>(v9294)
  t441 = extract<55:48>(v9294)
  t442 = extract<47:40>(v9294)
  t443 = extract<39:32>(v9294)
  t444 = extract<31:24>(v9294)
  t445 = extract<23:16>(v9294)
  t446 = extract<15:8>(v9294)
  t447 = extract<63:56>(v9552)
  t448 = extract<55:48>(v9552)
  t449 = extract<47:40>(v9552)
  t450 = extract<39:32>(v9552)
  t451 = extract<31:24>(v9552)
  t452 = extract<23:16>(v9552)
  t453 = extract<15:8>(v9552)
  t454 = extract<63:56>(v9591)
  t455 = extract<55:48>(v9591)
  t456 = extract<47:40>(v9591)
  t457 = extract<39:32>(v9591)
  t458 = extract<31:24>(v9591)
  t459 = extract<23:16>(v9591)
  t460 = extract<15:8>(v9591)
  t461 = extract<63:56>(v10007)
  t462 = extract<55:48>(v10007)
  t463 = extract<47:40>(v10007)
  t464 = extract<39:32>(v10007)
  t465 = extract<31:24>(v10007)
  t466 = extract<23:16>(v10007)
  t467 = extract<15:8>(v10007)
  t468 = extract<7:0>(v10401)
  t469 = (0x2 * extract<7:0>(v10401))
  t470 = (0x3 * extract<7:0>(v10401))
  t471 = (0x4 * extract<7:0>(v10401))
  t472 = (0x5 * extract<7:0>(v10401))
  t473 = (0x6 * extract<7:0>(v10401))
  t474 = (0x7 * extract<7:0>(v10401))
  t475 = (0x8 * extract<7:0>(v10401))
  t476 = (0x9 * extract<7:0>(v10401))
  t477 = (0xa * extract<7:0>(v10401))
  t478 = (0xb * extract<7:0>(v10401))
  t479 = (0xc * extract<7:0>(v10401))
  t480 = (0xd * extract<7:0>(v10401))
  t481 = (0xe * extract<7:0>(v10401))
  t482 = (0xf * extract<7:0>(v10401))
  t483 = (0x10 * extract<7:0>(v10401))
  t484 = (0x11 * extract<7:0>(v10401))
  t485 = (0x12 * extract<7:0>(v10401))
  t486 = (0x13 * extract<7:0>(v10401))
  t487 = (0x14 * extract<7:0>(v10401))
  t488 = (0x15 * extract<7:0>(v10401))
  t489 = (0x16 * extract<7:0>(v10401))
  t490 = (0x17 * extract<7:0>(v10401))
  t491 = (0x18 * extract<7:0>(v10401))
  t492 = (0x19 * extract<7:0>(v10401))
  t493 = (0x1a * extract<7:0>(v10401))
  t494 = (0x1b * extract<7:0>(v10401))
  t495 = (0x1c * extract<7:0>(v10401))
  t496 = (0x1d * extract<7:0>(v10401))
  t497 = (0x1e * extract<7:0>(v10401))
  t498 = (0x1f * extract<7:0>(v10401))
  t499 = (0x20 * extract<7:0>(v10401))
  t500 = (0x21 * extract<7:0>(v10401))
  t501 = (0x22 * extract<7:0>(v10401))
  t502 = (0x23 * extract<7:0>(v10401))
  t503 = (0x24 * extract<7:0>(v10401))
  t504 = (0x25 * extract<7:0>(v10401))
  t505 = (0x26 * extract<7:0>(v10401))
  t506 = (0x27 * extract<7:0>(v10401))
  t507 = (0x28 * extract<7:0>(v10401))
  t508 = (0x29 * extract<7:0>(v10401))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d27899: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415c12d4: mov rbp, rsp
    rbp = v2770;

    // 0x1415c12f6: mov rcx, r14
    rcx = v2792;

    // 0x1415c1313: mov rdi, rsi
    rdi = v2874;

    // 0x1415c1346: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1415c136c: mov rdx, r8
    rdx = v2985;

    // 0x1415c136f: mov r11, r8
    r11 = v2985;

    // 0x1415c1375: imul rdx, rsi
    rdx = v2991;

    // 0x1415c1386: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1415c1395: add r8, rsi
    r8 = t1;

    // 0x1415c13c8: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1415c13d3: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1415c13df: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1415c13eb: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1415c13f4: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1415c1400: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1415c140c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1415c141b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1415c142a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1415c1439: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1415c1445: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1415c1472: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1415c1499: setb bl
    rbx = t2;

    // 0x1415c149f: mov rax, r11
    rax = v2989;

    // 0x1415c14a2: mov rsi, r8
    rsi = v3025;

    // 0x1415c14a9: sub rax, r8
    rax = t3;

    // 0x1415c14b6: add rdx, rax
    rdx = t4;

    // 0x1415c14b9: mov eax, ebx
    rax = t5;

    // 0x1415c14bb: or al, r9b
    rax = t6;

    // 0x1415c14c2: imul rdx, r8
    rdx = v3329;

    // 0x1415c14c6: add rdx, rsi
    rdx = t7;

    // 0x1415c14dc: lea rsi, [rax + rdx]
    rsi = v3365;

    // 0x1415c14fb: or rax, rsi
    rax = v3378;

    // 0x1415c14fe: mov rdx, r11
    rdx = v2989;

    // 0x1415c1504: imul rdx, r8
    rdx = v3417;

    // 0x1415c150c: mov r10, r11
    r10 = v3429;

    // 0x1415c1512: mov rdx, r11
    rdx = v3429;

    // 0x1415c1523: add rax, r11
    rax = v3449;

    // 0x1415c153e: lea r9, [r11 + rdi]
    r9 = v3484;

    // 0x1415c1586: imul r9, r8
    r9 = v3567;

    // 0x1415c1598: add rdi, r11
    rdi = v3590;

    // 0x1415c15bc: mov r11, rax
    r11 = v3651;

    // 0x1415c15c6: imul r11, r8
    r11 = v3655;

    // 0x1415c15d1: mov r12, rax
    r12 = v3651;

    // 0x1415c15d7: imul r12, r8
    r12 = v3691;

    // 0x1415c15e4: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x1415c161b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3275;

    // 0x1415c1622: mov r9, r10
    r9 = v3803;

    // 0x1415c1625: xor r9, rdi
    r9 = v3801;

    // 0x1415c162c: mov rcx, r9
    rcx = v3814;

    // 0x1415c1633: mov r15, r9
    r15 = v3814;

    // 0x1415c165e: mov r9, r10
    r9 = v3803;

    // 0x1415c1661: xor r9, r8
    r9 = v3870;

    // 0x1415c1668: mov rcx, r9
    rcx = v3881;

    // 0x1415c166f: mov rdi, r9
    rdi = v3881;

    // 0x1415c168d: mov r9, r10
    r9 = v3803;

    // 0x1415c1690: mov r13, r10
    r13 = v3803;

    // 0x1415c1693: xor r9, r8
    r9 = v3928;

    // 0x1415c169a: mov rcx, r9
    rcx = v3941;

    // 0x1415c16a1: mov r10, r9
    r10 = v3941;

    // 0x1415c16df: or r9, rcx
    r9 = v3972;

    // 0x1415c16f0: mov r10, r13
    r10 = v3932;

    // 0x1415c16f3: xor r10, r9
    r10 = v4043;

    // 0x1415c16fa: mov rcx, r10
    rcx = v4054;

    // 0x1415c1701: mov r13, r10
    r13 = v4054;

    // 0x1415c170b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3132;

    // 0x1415c1738: imul r8, rcx
    r8 = v4019;

    // 0x1415c173c: mov r14, rcx
    r14 = v4132;

    // 0x1415c1750: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2953;

    // 0x1415c1757: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3158;

    // 0x1415c1768: mov rax, r10
    rax = v4193;

    // 0x1415c176e: mov rdx, rax
    rdx = v4197;

    // 0x1415c1771: mov r9, qword ptr [rbp - 0x18]
    r9 = v2972;

    // 0x1415c1775: imul rdx, r9
    rdx = v4205;

    // 0x1415c178f: mov r13, qword ptr [rbp - 0x30]
    r13 = v3080;

    // 0x1415c1797: sub rax, rsi
    rax = v4231;

    // 0x1415c179a: add rdx, rsi
    rdx = v4239;

    // 0x1415c179d: mov r15, qword ptr [rbp - 0x50]
    r15 = v3050;

    // 0x1415c17a5: mov rbx, qword ptr [rax + rdx]
    rbx = t8;

    // 0x1415c17bd: mov r12, qword ptr [rbp - 0x88]
    r12 = v3171;

    // 0x1415c17d1: mov r8, rdx
    r8 = v4298;

    // 0x1415c17db: imul r11, r14
    r11 = v4310;

    // 0x1415c17df: mov rax, r10
    rax = v4193;

    // 0x1415c17e5: mov r10, rax
    r10 = v4318;

    // 0x1415c17f1: mov rdi, r10
    rdi = v4344;

    // 0x1415c17f4: imul rdi, r9
    rdi = v4352;

    // 0x1415c17f8: mov rdx, rbx
    rdx = v4275;

    // 0x1415c17fb: shr rdx, 0x27
    rdx = t9;

    // 0x1415c17ff: lea r9, [rbx + 0x18]
    r9 = t10;

    // 0x1415c1803: mov r14, rbx
    r14 = v4275;

    // 0x1415c1817: and r9, rbx
    r9 = t11;

    // 0x1415c181e: mov ebx, edx
    rbx = t12;

    // 0x1415c1820: adc ebx, 0
    rbx = t13;

    // 0x1415c1829: add r8, r9
    r8 = t14;

    // 0x1415c182c: shl rbx, 0x27
    rbx = t15;

    // 0x1415c1830: add r8, rbx
    r8 = t16;

    // 0x1415c1833: sub r8, r11
    r8 = t17;

    // 0x1415c1842: mov rbx, r13
    rbx = v4247;

    // 0x1415c1849: sub r10, r8
    r10 = v4474;

    // 0x1415c184c: add rsi, r8
    rsi = v4482;

    // 0x1415c1853: add rsi, r10
    rsi = v4504;

    // 0x1415c1860: mov rsi, qword ptr [rdi + rsi]
    rsi = t8;

    // 0x1415c1872: mov r13, qword ptr [rbp - 0x80]
    r13 = v2953;

    // 0x1415c1883: mov r8, rdi
    r8 = v4550;

    // 0x1415c188c: mov r11, qword ptr [rbp - 0x10]
    r11 = v4132;

    // 0x1415c1890: imul rcx, r11
    rcx = v4562;

    // 0x1415c189d: mov rdi, rax
    rdi = v4592;

    // 0x1415c18a0: mov r15, qword ptr [rbp - 0x18]
    r15 = v2972;

    // 0x1415c18a4: imul rdi, r15
    rdi = v4600;

    // 0x1415c18a8: lea r9, [r14 + 0x20]
    r9 = t18;

    // 0x1415c18b6: and r9, r10
    r9 = t19;

    // 0x1415c18bd: adc edx, 0
    rdx = t20;

    // 0x1415c18c6: add r8, r9
    r8 = t21;

    // 0x1415c18c9: shl rdx, 0x27
    rdx = t22;

    // 0x1415c18cd: add r8, rdx
    r8 = t23;

    // 0x1415c18d0: sub r8, rcx
    r8 = t24;

    // 0x1415c18e3: mov r14, rbx
    r14 = v4490;

    // 0x1415c18e6: sub rax, r8
    rax = v4699;

    // 0x1415c18e9: add rsi, r8
    rsi = v4707;

    // 0x1415c18ec: mov r9, qword ptr [rbp - 0x50]
    r9 = v3050;

    // 0x1415c18f4: add rsi, rax
    rsi = v4729;

    // 0x1415c1901: mov r10, qword ptr [rax + rsi]
    r10 = t8;

    // 0x1415c1912: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3158;

    // 0x1415c1934: imul rdx, r11
    rdx = v4797;

    // 0x1415c193f: mov rcx, r12
    rcx = v4809;

    // 0x1415c1949: mov rsi, rcx
    rsi = v4813;

    // 0x1415c1955: mov r11, qword ptr [rbp - 0x70]
    r11 = v3025;

    // 0x1415c1959: sub r11, r8
    r11 = t25;

    // 0x1415c195c: mov rdi, rsi
    rdi = v4833;

    // 0x1415c195f: imul rdi, r15
    rdi = v4859;

    // 0x1415c1963: sub r11, rdi
    r11 = t26;

    // 0x1415c1970: add r8, r11
    r8 = t27;

    // 0x1415c197f: mov r11, r14
    r11 = v4719;

    // 0x1415c1986: sub rsi, r8
    rsi = v4899;

    // 0x1415c1989: add rax, r8
    rax = v4907;

    // 0x1415c1990: add rax, rsi
    rax = v4929;

    // 0x1415c199d: mov r8, qword ptr [rdx + rax]
    r8 = t8;

    // 0x1415c19af: mov r14, r13
    r14 = v4541;

    // 0x1415c19b5: mov rax, rbx
    rax = v4764;

    // 0x1415c19b8: mov r13, rbx
    r13 = v4764;

    // 0x1415c19ce: imul rsi, r15
    rsi = v4997;

    // 0x1415c19d2: mov r12, r15
    r12 = v4602;

    // 0x1415c19f5: mov r15, r11
    r15 = v4915;

    // 0x1415c19fc: add rdx, rsi
    rdx = v5005;

    // 0x1415c1a0c: mov rdi, r8
    rdi = v4951;

    // 0x1415c1a0f: sub rdi, rsi
    rdi = t28;

    // 0x1415c1a1c: add r8, rdi
    r8 = t29;

    // 0x1415c1a49: add r8, rdi
    r8 = v5091;

    // 0x1415c1a5d: mov rsi, rcx
    rsi = v4813;

    // 0x1415c1a70: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3347;

    // 0x1415c1a74: imul rdi, rbx
    rdi = v5176;

    // 0x1415c1add: mov rsi, rcx
    rsi = v4813;

    // 0x1415c1af0: imul rdi, rbx
    rdi = v5321;

    // 0x1415c1b36: imul rsi, r12
    rsi = v5389;

    // 0x1415c1b3a: mov r11, r12
    r11 = v5009;

    // 0x1415c1b4d: mov r8, r15
    r8 = v5046;

    // 0x1415c1b54: add rax, rsi
    rax = v5414;

    // 0x1415c1b64: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3210;

    // 0x1415c1b68: sub rdx, rdi
    rdx = t30;

    // 0x1415c1b75: add rsi, rdx
    rsi = t31;

    // 0x1415c1b8a: mov r15, r9
    r15 = v4737;

    // 0x1415c1b91: mov r12, r8
    r12 = v5438;

    // 0x1415c1b94: add rsi, rdi
    rsi = v5461;

    // 0x1415c1ba8: mov rdx, rcx
    rdx = v4813;

    // 0x1415c1bbb: imul rsi, rbx
    rsi = v5551;

    // 0x1415c1be8: lea rax, [r10 + 8]
    rax = t32;

    // 0x1415c1bf6: and rax, rdx
    rax = t33;

    // 0x1415c1bf9: shr r10, 0x27
    r10 = t34;

    // 0x1415c1c01: adc r10d, 0
    r10 = t35;

    // 0x1415c1c05: shl r10, 0x27
    r10 = t36;

    // 0x1415c1c09: or r10, rax
    r10 = t37;

    // 0x1415c1c1a: sub rax, r10
    rax = t38;

    // 0x1415c1c1d: imul rax, rbx
    rax = v5678;

    // 0x1415c1c32: mov r10, qword ptr [rbp - 0x58]
    r10 = v4768;

    // 0x1415c1c46: imul r10, qword ptr [rbp - 0x10]
    r10 = v5722;

    // 0x1415c1c6c: imul rdx, r11
    rdx = v5755;

    // 0x1415c1c9a: sub rcx, r8
    rcx = v5814;

    // 0x1415c1ca9: add r9, r8
    r9 = v5854;

    // 0x1415c1cb0: add r9, rcx
    r9 = v5862;

    // 0x1415c1cc4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3197;

    // 0x1415c1ccb: mov rcx, rsi
    rcx = v5895;

    // 0x1415c1cd1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3145;

    // 0x1415c1cd5: and rax, rdi
    rax = t39;

    // 0x1415c1cdc: mov rdx, rdi
    rdx = v5906;

    // 0x1415c1cdf: shr rdx, 0x22
    rdx = t40;

    // 0x1415c1ce6: mov rcx, rsi
    rcx = v5895;

    // 0x1415c1cf6: add rcx, rax
    rcx = v5915;

    // 0x1415c1cfb: mov r10, qword ptr [rbp - 0x20]
    r10 = v3132;

    // 0x1415c1d04: lea r8d, [rcx + r10]
    r8 = t41;

    // 0x1415c1d08: mov edx, r8d
    rdx = t41;

    // 0x1415c1d0b: sub r8d, eax
    r8 = t41;

    // 0x1415c1d0e: mov rax, r10
    rax = v5970;

    // 0x1415c1d11: shr rax, 0x1b
    rax = t42;

    // 0x1415c1d15: mov rsi, rcx
    rsi = v5960;

    // 0x1415c1d2b: mov r13, r14
    r13 = v4966;

    // 0x1415c1d34: mov eax, r10d
    rax = t43;

    // 0x1415c1d37: and eax, r14d
    rax = t44;

    // 0x1415c1d3a: and edx, r14d
    rdx = t45;

    // 0x1415c1d3d: and r8d, r14d
    r8 = t46;

    // 0x1415c1d40: mov r12, r10
    r12 = v5970;

    // 0x1415c1d43: shr r12, 0x1c
    r12 = t47;

    // 0x1415c1d47: mov r15, rcx
    r15 = v5960;

    // 0x1415c1d4e: lea r9d, [r15 + r12]
    r9 = t48;

    // 0x1415c1d52: and r12d, r14d
    r12 = t49;

    // 0x1415c1d64: add r9d, ebx
    r9 = t48;

    // 0x1415c1d67: mov edi, r9d
    rdi = t48;

    // 0x1415c1d6a: and edi, r14d
    rdi = t50;

    // 0x1415c1d6d: sub r9d, esi
    r9 = t48;

    // 0x1415c1d70: sub r9d, eax
    r9 = t48;

    // 0x1415c1d73: and r14d, r9d
    r14 = t51;

    // 0x1415c1d76: shl r9, 0x1c
    r9 = t52;

    // 0x1415c1d7a: or r8, r9
    r8 = t53;

    // 0x1415c1d7d: mov r9, rcx
    r9 = v5960;

    // 0x1415c1d90: shr r10, 0x38
    r10 = t54;

    // 0x1415c1d9b: seta r12b
    r12 = t55;

    // 0x1415c1db0: or bl, r12b
    rbx = t56;

    // 0x1415c1db6: seta dil
    rdi = t57;

    // 0x1415c1dd2: add r10b, r9b
    r10 = v6217;

    // 0x1415c1dd5: add r10b, bl
    r10 = t58;

    // 0x1415c1de2: and rdx, r8
    rdx = t59;

    // 0x1415c1de5: add r10b, al
    r10 = t58;

    // 0x1415c1de8: movzx eax, r10b
    rax = t60;

    // 0x1415c1dec: shl rax, 0x38
    rax = t61;

    // 0x1415c1df0: or rdx, rax
    rdx = t62;

    // 0x1415c1e0e: lea rcx, [rax + rdx]
    rcx = t63;

    // 0x1415c1e12: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5658;

    // 0x1415c1e19: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5686;

    // 0x1415c1e21: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2972;

    // 0x1415c1e25: imul rcx, rbx
    rcx = v6413;

    // 0x1415c1e29: sub rax, rcx
    rax = t64;

    // 0x1415c1e2c: add rcx, r11
    rcx = t65;

    // 0x1415c1e39: add rdx, rcx
    rdx = t66;

    // 0x1415c1e3c: mov r8, rdx
    r8 = v6451;

    // 0x1415c1e49: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3275;

    // 0x1415c1e50: xor rsi, rdx
    rsi = v6461;

    // 0x1415c1e57: mov rcx, rsi
    rcx = v6472;

    // 0x1415c1e5e: mov rdi, rsi
    rdi = v6472;

    // 0x1415c1e68: mov r15, qword ptr [rbp - 0x30]
    r15 = v3080;

    // 0x1415c1e70: add r8, rax
    r8 = v6459;

    // 0x1415c1e8b: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x1415c1e8f: mov rsi, r14
    rsi = v6539;

    // 0x1415c1e99: mov rcx, rsi
    rcx = v6550;

    // 0x1415c1ea0: mov rax, rsi
    rax = v6550;

    // 0x1415c1eae: mov r10, rdi
    r10 = v6579;

    // 0x1415c1ec9: mov rsi, r14
    rsi = v6539;

    // 0x1415c1ed3: mov rcx, rsi
    rcx = v6621;

    // 0x1415c1eda: mov rdi, rsi
    rdi = v6621;

    // 0x1415c1f05: mov r8, r14
    r8 = v6539;

    // 0x1415c1f0f: mov rcx, r8
    rcx = v6688;

    // 0x1415c1f16: mov rsi, r8
    rsi = v6688;

    // 0x1415c1f34: mov r8, r14
    r8 = v6539;

    // 0x1415c1f3e: mov rcx, r8
    rcx = v6746;

    // 0x1415c1f45: mov r9, r8
    r9 = v6746;

    // 0x1415c1f83: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6820;

    // 0x1415c1f88: mov r8, rbx
    r8 = v6427;

    // 0x1415c1fa3: imul rdx, r9
    rdx = v6843;

    // 0x1415c1fb5: mov r10, rcx
    r10 = v6879;

    // 0x1415c1fc6: mov r8, r14
    r8 = v6539;

    // 0x1415c1fd0: mov rcx, r8
    rcx = v6910;

    // 0x1415c1fd7: mov r9, r8
    r9 = v6910;

    // 0x1415c1ff5: mov rax, r9
    rax = v6950;

    // 0x1415c2012: mov r8, r14
    r8 = v6539;

    // 0x1415c201c: mov rcx, r8
    rcx = v7007;

    // 0x1415c2023: mov rax, r8
    rax = v7007;

    // 0x1415c2031: add r11, rdx
    r11 = v6968;

    // 0x1415c2045: mov r8, r14
    r8 = v6539;

    // 0x1415c204f: mov rcx, r8
    rcx = v7070;

    // 0x1415c2056: mov rdx, r8
    rdx = v7070;

    // 0x1415c2074: mov r8, r14
    r8 = v6539;

    // 0x1415c207e: mov rcx, r8
    rcx = v7128;

    // 0x1415c2085: mov r9, r8
    r9 = v7128;

    // 0x1415c20c0: mov r8, r14
    r8 = v6539;

    // 0x1415c20ca: mov rcx, r8
    rcx = v7211;

    // 0x1415c20d1: mov r9, r8
    r9 = v7211;

    // 0x1415c20f2: mov rdi, r15
    rdi = v6501;

    // 0x1415c2123: mov rbx, rcx
    rbx = v7320;

    // 0x1415c2134: mov rsi, r14
    rsi = v6539;

    // 0x1415c213e: mov rcx, rsi
    rcx = v7351;

    // 0x1415c2145: mov rdi, rsi
    rdi = v7351;

    // 0x1415c2160: mov rax, rdi
    rax = v7391;

    // 0x1415c2166: sub rax, r8
    rax = v7411;

    // 0x1415c2180: mov rdx, r14
    rdx = v6539;

    // 0x1415c218a: mov rcx, rdx
    rcx = v7448;

    // 0x1415c2191: mov r12, rdx
    r12 = v7448;

    // 0x1415c21a8: mov r9, r14
    r9 = v6539;

    // 0x1415c21b2: mov rcx, r9
    rcx = v7495;

    // 0x1415c21b9: mov r10, r9
    r10 = v7495;

    // 0x1415c21d2: mov rax, qword ptr [rbp - 0x50]
    rax = v3050;

    // 0x1415c21df: add rdx, r11
    rdx = v7040;

    // 0x1415c2218: mov rax, r14
    rax = v6539;

    // 0x1415c2222: mov rcx, rax
    rcx = v7623;

    // 0x1415c2229: mov r10, rax
    r10 = v7623;

    // 0x1415c225c: mov r9, r14
    r9 = v6539;

    // 0x1415c2266: mov rcx, r9
    rcx = v7697;

    // 0x1415c226d: mov r10, r9
    r10 = v7697;

    // 0x1415c229e: mov r10, r14
    r10 = v6539;

    // 0x1415c22a8: mov rcx, r10
    rcx = v7771;

    // 0x1415c22af: mov r9, r10
    r9 = v7771;

    // 0x1415c22c3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5874;

    // 0x1415c22ca: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6507;

    // 0x1415c22e2: sub r9, r8
    r9 = v7835;

    // 0x1415c22e5: sub r9, rsi
    r9 = v7843;

    // 0x1415c22e8: sub r9, rdi
    r9 = v7851;

    // 0x1415c22ff: add rdx, rdi
    rdx = v7877;

    // 0x1415c230f: mov rdi, rax
    rdi = v7895;

    // 0x1415c2320: mov r15, qword ptr [rbp - 0x80]
    r15 = v2953;

    // 0x1415c232d: mov r11, qword ptr [rbp - 0x78]
    r11 = v4526;

    // 0x1415c2331: mov rdx, r11
    rdx = v7947;

    // 0x1415c2334: shr rdx, cl
    rdx = t67;

    // 0x1415c233b: mov r9, rax
    r9 = v7921;

    // 0x1415c2342: add rdi, rsi
    rdi = v7903;

    // 0x1415c2349: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3106;

    // 0x1415c2350: sub rcx, rdx
    rcx = t68;

    // 0x1415c2353: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4132;

    // 0x1415c2357: mov rax, rdi
    rax = v8004;

    // 0x1415c235a: imul rax, rcx
    rax = v7996;

    // 0x1415c235e: add rdx, rax
    rdx = t69;

    // 0x1415c2361: mov r10, qword ptr [rbp - 0x40]
    r10 = v3210;

    // 0x1415c2365: sub r10, rdx
    r10 = t70;

    // 0x1415c2368: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6851;

    // 0x1415c236c: imul r10, rbx
    r10 = v8022;

    // 0x1415c2370: add rax, r10
    rax = t71;

    // 0x1415c2373: sub rcx, rax
    rcx = t72;

    // 0x1415c2376: mov rsi, rcx
    rsi = v8044;

    // 0x1415c2379: mov r8, rcx
    r8 = v8044;

    // 0x1415c2381: mov rcx, r11
    rcx = v7947;

    // 0x1415c2384: sub rcx, rdx
    rcx = t73;

    // 0x1415c2387: sub rcx, r10
    rcx = t74;

    // 0x1415c238a: sub rcx, rsi
    rcx = v8070;

    // 0x1415c239c: imul rax, r11
    rax = t75;

    // 0x1415c23a0: sub rax, rdx
    rax = t76;

    // 0x1415c23a3: sub rax, r10
    rax = t77;

    // 0x1415c23a6: sub rax, rsi
    rax = v8104;

    // 0x1415c23a9: sub rax, rcx
    rax = v8112;

    // 0x1415c23ac: add rcx, rsi
    rcx = v8056;

    // 0x1415c23af: add r10, rdx
    r10 = t78;

    // 0x1415c23b2: sub r8, rcx
    r8 = v8054;

    // 0x1415c23b5: add r10, rcx
    r10 = v8136;

    // 0x1415c23b8: mov r12, qword ptr [rbp - 0x58]
    r12 = v7320;

    // 0x1415c23c0: sub r8, rax
    r8 = v8144;

    // 0x1415c23c3: add r10, rax
    r10 = v8152;

    // 0x1415c23c6: mov r11, r9
    r11 = v7962;

    // 0x1415c23c9: mov r13, qword ptr [rbp - 0x60]
    r13 = v7574;

    // 0x1415c23cd: or r11, r13
    r11 = v8184;

    // 0x1415c23d8: add r10, r8
    r10 = v8174;

    // 0x1415c23db: mov r9, qword ptr [rbp - 0x130]
    r9 = v3119;

    // 0x1415c23e2: mov rdx, r9
    rdx = v8216;

    // 0x1415c23e5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4951;

    // 0x1415c23e9: sub rdx, rcx
    rdx = t79;

    // 0x1415c23ec: mov rax, rdi
    rax = v8004;

    // 0x1415c23ef: imul rax, rdx
    rax = v8222;

    // 0x1415c23f3: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5091;

    // 0x1415c23fa: mov rsi, r14
    rsi = v8236;

    // 0x1415c23fd: sub rsi, rcx
    rsi = t80;

    // 0x1415c2400: sub rsi, rax
    rsi = t81;

    // 0x1415c2403: imul rsi, rbx
    rsi = v8248;

    // 0x1415c2407: lea rdi, [rax + rcx]
    rdi = t82;

    // 0x1415c240b: add rax, rsi
    rax = t83;

    // 0x1415c240e: sub rdx, rax
    rdx = t84;

    // 0x1415c2429: mov rax, r9
    rax = v8216;

    // 0x1415c242c: and rax, rcx
    rax = t85;

    // 0x1415c2437: or r8, rax
    r8 = t86;

    // 0x1415c2444: imul rax, r8
    rax = t87;

    // 0x1415c2448: sub r8, rdi
    r8 = t88;

    // 0x1415c244b: sub rax, rdi
    rax = t89;

    // 0x1415c244e: add rdi, rsi
    rdi = t90;

    // 0x1415c2451: sub r8, rsi
    r8 = t91;

    // 0x1415c2454: sub rax, rsi
    rax = t92;

    // 0x1415c2457: mov rsi, rdx
    rsi = v8270;

    // 0x1415c245a: mov r15, qword ptr [rbp - 0x18]
    r15 = v6879;

    // 0x1415c2462: sub r8, rsi
    r8 = v8352;

    // 0x1415c2465: mov r9, qword ptr [rbp - 0x20]
    r9 = v7288;

    // 0x1415c246d: sub rax, rsi
    rax = v8360;

    // 0x1415c2470: add rsi, r8
    rsi = v8386;

    // 0x1415c2473: sub rax, r8
    rax = v8390;

    // 0x1415c2476: add rdi, rsi
    rdi = v8344;

    // 0x1415c2479: sub rdx, rsi
    rdx = v8270;

    // 0x1415c2480: add rdi, rax
    rdi = v8414;

    // 0x1415c2483: sub rdx, rax
    rdx = v8422;

    // 0x1415c248a: add rdx, rdi
    rdx = v8434;

    // 0x1415c248d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3145;

    // 0x1415c2491: mov rax, qword ptr [rbp - 0x108]
    rax = v4275;

    // 0x1415c2498: sub rcx, rax
    rcx = t93;

    // 0x1415c249b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4132;

    // 0x1415c249f: imul rsi, rcx
    rsi = v8466;

    // 0x1415c24a3: mov rdi, r14
    rdi = v8236;

    // 0x1415c24a6: sub rdi, rax
    rdi = t94;

    // 0x1415c24a9: add rax, rsi
    rax = t95;

    // 0x1415c24ac: sub rdi, rsi
    rdi = t96;

    // 0x1415c24af: sub rcx, rsi
    rcx = t97;

    // 0x1415c24b2: imul rdi, rbx
    rdi = v8498;

    // 0x1415c24b6: add rax, rdi
    rax = t98;

    // 0x1415c24b9: sub rcx, rdi
    rcx = t99;

    // 0x1415c24bc: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7921;

    // 0x1415c24c0: or rdi, r15
    rdi = v8370;

    // 0x1415c24c7: mov r14, r13
    r14 = v8184;

    // 0x1415c24ca: or r14, r9
    r14 = v8384;

    // 0x1415c24cd: mov rsi, r14
    rsi = v8556;

    // 0x1415c24d0: or rsi, r12
    rsi = v8160;

    // 0x1415c24d3: or rsi, rdi
    rsi = v8536;

    // 0x1415c24da: add rcx, rax
    rcx = v8518;

    // 0x1415c24dd: mov r8, qword ptr [rbp - 0x78]
    r8 = v4526;

    // 0x1415c24e1: mov eax, r8d
    rax = t100;

    // 0x1415c24e9: and eax, edi
    rax = t101;

    // 0x1415c24eb: mov r12, r8
    r12 = v8591;

    // 0x1415c24ee: shr r12, 0x17
    r12 = t102;

    // 0x1415c24f2: lea esi, [r8 - 1]
    rsi = t103;

    // 0x1415c24f6: and esi, edi
    rsi = t104;

    // 0x1415c2503: setne r13b
    r13 = t105;

    // 0x1415c250b: seta dil
    rdi = t106;

    // 0x1415c250f: lea r11d, [r12 + r13]
    r11 = t107;

    // 0x1415c2513: mov eax, r11d
    rax = t107;

    // 0x1415c2516: sub eax, edi
    rax = t108;

    // 0x1415c2518: mov r9d, eax
    r9 = t108;

    // 0x1415c251b: shl rax, 0x17
    rax = t109;

    // 0x1415c251f: mov esi, r8d
    rsi = t110;

    // 0x1415c2522: and esi, 0x7fffff
    rsi = t111;

    // 0x1415c2528: or rsi, rax
    rsi = t112;

    // 0x1415c252b: and r9d, r15d
    r9 = t113;

    // 0x1415c252e: shr r8, 0x2e
    r8 = t114;

    // 0x1415c2532: mov ebx, r8d
    rbx = t115;

    // 0x1415c2535: or ebx, 3
    rbx = t116;

    // 0x1415c2541: sete al
    rax = t117;

    // 0x1415c2544: lea r11d, [r12 + r13]
    r11 = t118;

    // 0x1415c2548: dec r11d
    r11 = t119;

    // 0x1415c254b: and eax, r13d
    rax = t120;

    // 0x1415c254e: and r11d, r15d
    r11 = t121;

    // 0x1415c2557: setne r13b
    r13 = t122;

    // 0x1415c255b: or r13d, eax
    r13 = t123;

    // 0x1415c2561: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x1415c2568: mov rax, qword ptr [rbp - 0x48]
    rax = v7975;

    // 0x1415c257a: seta al
    rax = t124;

    // 0x1415c2585: or dil, al
    rdi = t125;

    // 0x1415c2588: movzx eax, dil
    rax = t126;

    // 0x1415c258c: add eax, ebx
    rax = t127;

    // 0x1415c258e: add r13d, r8d
    r13 = t128;

    // 0x1415c2591: sub r13d, eax
    r13 = t129;

    // 0x1415c259e: and rsi, rax
    rsi = t130;

    // 0x1415c25a1: add r13d, 3
    r13 = t131;

    // 0x1415c25a5: shl r13, 0x2e
    r13 = t132;

    // 0x1415c25a9: or rsi, r13
    rsi = t133;

    // 0x1415c25ac: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3184;

    // 0x1415c25b3: sub rdi, rsi
    rdi = t134;

    // 0x1415c25b6: mov rax, rdi
    rax = v8927;

    // 0x1415c25b9: imul rax, qword ptr [rbp - 0x10]
    rax = v8935;

    // 0x1415c25be: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5091;

    // 0x1415c25c5: sub rcx, rsi
    rcx = t135;

    // 0x1415c25c8: sub rcx, rax
    rcx = t136;

    // 0x1415c25cb: mov r15, qword ptr [rbp - 0x28]
    r15 = v6851;

    // 0x1415c25cf: imul rcx, r15
    rcx = v8951;

    // 0x1415c25d3: add rcx, rax
    rcx = t137;

    // 0x1415c25d6: add rsi, rcx
    rsi = t138;

    // 0x1415c25d9: sub rdi, rcx
    rdi = t139;

    // 0x1415c25dc: mov rax, rdi
    rax = v8981;

    // 0x1415c25df: mov r10, qword ptr [rbp - 0x18]
    r10 = v6879;

    // 0x1415c25e7: add rsi, rax
    rsi = v8973;

    // 0x1415c25f4: mov r11, qword ptr [rbp - 0x80]
    r11 = v2953;

    // 0x1415c25fb: sub rcx, rsi
    rcx = t140;

    // 0x1415c2608: add rdx, rcx
    rdx = t141;

    // 0x1415c260b: mov r9, qword ptr [rbp - 0x20]
    r9 = v7288;

    // 0x1415c2613: add rsi, rdx
    rsi = v8997;

    // 0x1415c2616: add rdx, rax
    rdx = v8993;

    // 0x1415c2619: sub rdi, rdx
    rdi = v8981;

    // 0x1415c2626: sub rax, rsi
    rax = t142;

    // 0x1415c2629: mov r13, qword ptr [rbp - 0x58]
    r13 = v7320;

    // 0x1415c2631: add rsi, rax
    rsi = v9040;

    // 0x1415c2634: mov rcx, rdi
    rcx = v9056;

    // 0x1415c2637: sub rcx, rax
    rcx = v9088;

    // 0x1415c263a: mov r8, qword ptr [rbp - 0x40]
    r8 = v8186;

    // 0x1415c2642: add rcx, rsi
    rcx = v9080;

    // 0x1415c2657: mov rax, qword ptr [rbp - 0xc0]
    rax = v3197;

    // 0x1415c266c: mov rdi, rax
    rdi = v9125;

    // 0x1415c267a: mov rax, qword ptr [rbp - 0xe8]
    rax = v6377;

    // 0x1415c2681: add rax, rdi
    rax = v9150;

    // 0x1415c2684: imul rax, r15
    rax = v9152;

    // 0x1415c2688: add rcx, rax
    rcx = v9160;

    // 0x1415c268b: sub rsi, rax
    rsi = t143;

    // 0x1415c268e: sub rdi, rax
    rdi = t143;

    // 0x1415c2691: mov rax, rsi
    rax = v9172;

    // 0x1415c26a2: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4753;

    // 0x1415c26a9: imul rdx, rbx
    rdx = t144;

    // 0x1415c26ad: add rdx, rdi
    rdx = t145;

    // 0x1415c26b0: add rdi, rbx
    rdi = t146;

    // 0x1415c26b3: sub rdi, rax
    rdi = v9210;

    // 0x1415c26ba: sub rdx, rax
    rdx = v9202;

    // 0x1415c26bd: add rax, rdi
    rax = v9226;

    // 0x1415c26c0: sub rdx, rdi
    rdx = v9230;

    // 0x1415c26c3: add rcx, rax
    rcx = v9164;

    // 0x1415c26c6: sub rsi, rax
    rsi = v9172;

    // 0x1415c26cd: add rcx, rdx
    rcx = v9254;

    // 0x1415c26d0: sub rsi, rdx
    rsi = v9262;

    // 0x1415c26d7: add rsi, rcx
    rsi = v9274;

    // 0x1415c26e2: or r14, r15
    r14 = v8959;

    // 0x1415c26e5: or r14, r13
    r14 = v9313;

    // 0x1415c26f2: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3275;

    // 0x1415c26f9: mov rsi, r9
    rsi = v9329;

    // 0x1415c26fc: xor rsi, rax
    rsi = v9327;

    // 0x1415c2703: mov rcx, rsi
    rcx = v9340;

    // 0x1415c270a: mov rdi, rsi
    rdi = v9340;

    // 0x1415c2711: shr rdi, cl
    rdi = v9355;

    // 0x1415c2714: or r14, qword ptr [rbp - 0x68]
    r14 = v9320;

    // 0x1415c2722: xor r9, rdx
    r9 = v9376;

    // 0x1415c2729: mov rcx, r9
    rcx = v9385;

    // 0x1415c2730: mov r8, r9
    r8 = v9385;

    // 0x1415c2770: mov r8, r11
    r8 = v9007;

    // 0x1415c2786: mov r11, qword ptr [rbp - 0x10]
    r11 = v4132;

    // 0x1415c278a: imul rdx, r11
    rdx = v9479;

    // 0x1415c278e: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3223;

    // 0x1415c2795: sub rcx, rax
    rcx = t147;

    // 0x1415c2798: sub rcx, rdx
    rcx = t148;

    // 0x1415c279b: mov rsi, rcx
    rsi = v9503;

    // 0x1415c27a8: add rcx, rsi
    rcx = t149;

    // 0x1415c27ab: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3012;

    // 0x1415c27b2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4951;

    // 0x1415c27b6: sub rsi, rdi
    rsi = t150;

    // 0x1415c27b9: imul rcx, r14
    rcx = v9515;

    // 0x1415c27bd: mov r10, r14
    r10 = v9369;

    // 0x1415c27c3: imul r10, rsi
    r10 = v9527;

    // 0x1415c27c7: add r10, rdi
    r10 = t151;

    // 0x1415c27ca: mov r14, rdi
    r14 = v9525;

    // 0x1415c27e5: add rax, rcx
    rax = t152;

    // 0x1415c27f0: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3249;

    // 0x1415c2808: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3236;

    // 0x1415c2839: mov dil, byte ptr [rbp - 4]
    rdi = t153;

    // 0x1415c284e: or rdx, rcx
    rdx = v9711;

    // 0x1415c2855: imul rdx, rax
    rdx = v9634;

    // 0x1415c2877: mov r9, qword ptr [rbp - 0x168]
    r9 = v3262;

    // 0x1415c287e: sub r9, rbx
    r9 = t154;

    // 0x1415c288b: mov rax, r11
    rax = v9487;

    // 0x1415c288e: imul rcx, r11
    rcx = v9776;

    // 0x1415c289c: imul rsi, r11
    rsi = v9784;

    // 0x1415c28a0: imul rax, r9
    rax = v9768;

    // 0x1415c28a4: add rbx, rax
    rbx = t155;

    // 0x1415c28b4: sub rdx, rbx
    rdx = t156;

    // 0x1415c28c1: add rdi, rdx
    rdi = t157;

    // 0x1415c28c4: imul rdi, r15
    rdi = v9821;

    // 0x1415c28c8: add rbx, rdi
    rbx = t158;

    // 0x1415c28cb: add rdi, rax
    rdi = t159;

    // 0x1415c28ce: mov rdx, r9
    rdx = v9768;

    // 0x1415c28d1: sub rdx, rdi
    rdx = t160;

    // 0x1415c28db: and r14, rax
    r14 = t161;

    // 0x1415c28de: mov rdi, r8
    rdi = v9460;

    // 0x1415c28f4: or rdi, r14
    rdi = t162;

    // 0x1415c28f7: mov rax, rdx
    rax = v9851;

    // 0x1415c28fa: mov r8, rdx
    r8 = v9851;

    // 0x1415c28fd: mov r9, qword ptr [rbp - 0x18]
    r9 = v6879;

    // 0x1415c290f: imul rdx, rdi
    rdx = t163;

    // 0x1415c2913: sub rdi, rbx
    rdi = t164;

    // 0x1415c2916: sub rdi, rax
    rdi = v9917;

    // 0x1415c2919: mov r14, qword ptr [rbp - 0x20]
    r14 = v7288;

    // 0x1415c2921: sub rdx, rbx
    rdx = t165;

    // 0x1415c2924: sub rdx, rax
    rdx = v9939;

    // 0x1415c2927: add rax, rdi
    rax = v9935;

    // 0x1415c292a: sub rdx, rdi
    rdx = v9947;

    // 0x1415c292d: lea rdi, [rax + rbx]
    rdi = v9833;

    // 0x1415c2931: sub r8, rax
    r8 = v9903;

    // 0x1415c2938: add rdi, rdx
    rdi = v9971;

    // 0x1415c293b: sub r8, rdx
    r8 = v9973;

    // 0x1415c293e: mov rax, r8
    rax = v9993;

    // 0x1415c2946: add rax, rdi
    rax = v9985;

    // 0x1415c2951: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6579;

    // 0x1415c2958: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6950;

    // 0x1415c2973: add rax, rdx
    rax = v10026;

    // 0x1415c2976: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v7391;

    // 0x1415c2991: add rdx, rax
    rdx = v10052;

    // 0x1415c29b5: mov r11, qword ptr [rbp - 0x60]
    r11 = v7574;

    // 0x1415c29bd: add rdi, rax
    rdi = v10112;

    // 0x1415c29d5: imul rdx, r15
    rdx = v10147;

    // 0x1415c29ed: sub rsi, rdi
    rsi = v10159;

    // 0x1415c2a01: sub rsi, r8
    rsi = v10181;

    // 0x1415c2a15: sub rsi, rax
    rsi = v10203;

    // 0x1415c2a29: sub rsi, r9
    rsi = v10225;

    // 0x1415c2a48: add rcx, rdi
    rcx = v10277;

    // 0x1415c2a4b: add rcx, r8
    rcx = v10285;

    // 0x1415c2a4e: add rcx, rax
    rcx = v10293;

    // 0x1415c2a51: add rcx, r9
    rcx = v10301;

    // 0x1415c2a54: add rcx, r10
    rcx = v10309;

    // 0x1415c2a6f: pop rbp
    rbp = v2057;

    // 0x14046af28: mov rsp, r12
    rsp = v8805;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8208;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8454;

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
    rsi = v8583;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9104;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9294;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9552;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9591;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10007;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046af38: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t166;
    *(uint8_t*)0x7fff001fee4e = t167;
    *(uint8_t*)0x7fff001fee4d = t168;
    *(uint8_t*)0x7fff001fee4c = t169;
    *(uint8_t*)0x7fff001fee4b = t170;
    *(uint8_t*)0x7fff001fee4a = t171;
    *(uint8_t*)0x7fff001fee49 = t172;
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
    *(uint8_t*)0x7fff001fee77 = t173;
    *(uint8_t*)0x7fff001fee76 = t174;
    *(uint8_t*)0x7fff001fee75 = t175;
    *(uint8_t*)0x7fff001fee74 = t176;
    *(uint8_t*)0x7fff001fee73 = t177;
    *(uint8_t*)0x7fff001fee72 = t178;
    *(uint8_t*)0x7fff001fee71 = t179;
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
    *(uint8_t*)0x7fff001fee97 = t180;
    *(uint8_t*)0x7fff001fee96 = t181;
    *(uint8_t*)0x7fff001fee95 = t182;
    *(uint8_t*)0x7fff001fee94 = t183;
    *(uint8_t*)0x7fff001fee93 = t184;
    *(uint8_t*)0x7fff001fee92 = t185;
    *(uint8_t*)0x7fff001fee91 = t186;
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
    *(uint8_t*)0x7fff001feecf = t187;
    *(uint8_t*)0x7fff001feece = t188;
    *(uint8_t*)0x7fff001feecd = t189;
    *(uint8_t*)0x7fff001feecc = t190;
    *(uint8_t*)0x7fff001feecb = t191;
    *(uint8_t*)0x7fff001feeca = t192;
    *(uint8_t*)0x7fff001feec9 = t193;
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
    *(uint8_t*)0x7fff001fee27 = t194;
    *(uint8_t*)0x7fff001fee26 = t195;
    *(uint8_t*)0x7fff001fee25 = t196;
    *(uint8_t*)0x7fff001fee24 = t197;
    *(uint8_t*)0x7fff001fee23 = t198;
    *(uint8_t*)0x7fff001fee22 = t199;
    *(uint8_t*)0x7fff001fee21 = t200;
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
    *(uint8_t*)0x7fff001fef2f = t201;
    *(uint8_t*)0x7fff001fef2e = t202;
    *(uint8_t*)0x7fff001fef2d = t203;
    *(uint8_t*)0x7fff001fef2c = t204;
    *(uint8_t*)0x7fff001fef2b = t205;
    *(uint8_t*)0x7fff001fef2a = t206;
    *(uint8_t*)0x7fff001fef29 = t207;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t208;
    *(uint8_t*)0x7fff001fef3e = t209;
    *(uint8_t*)0x7fff001fef3d = t210;
    *(uint8_t*)0x7fff001fef3c = t211;
    *(uint8_t*)0x7fff001fef3b = t212;
    *(uint8_t*)0x7fff001fef3a = t213;
    *(uint8_t*)0x7fff001fef39 = t214;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t215;
    *(uint8_t*)0x7fff001fef46 = t216;
    *(uint8_t*)0x7fff001fef45 = t217;
    *(uint8_t*)0x7fff001fef44 = t218;
    *(uint8_t*)0x7fff001fef43 = t219;
    *(uint8_t*)0x7fff001fef42 = t220;
    *(uint8_t*)0x7fff001fef41 = t221;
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
    *(uint8_t*)0x7fff001fef67 = t222;
    *(uint8_t*)0x7fff001fef66 = t223;
    *(uint8_t*)0x7fff001fef65 = t224;
    *(uint8_t*)0x7fff001fef64 = t225;
    *(uint8_t*)0x7fff001fef63 = t226;
    *(uint8_t*)0x7fff001fef62 = t227;
    *(uint8_t*)0x7fff001fef61 = t228;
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
    *(uint8_t*)0x7fff001fef97 = t229;
    *(uint8_t*)0x7fff001fef96 = t230;
    *(uint8_t*)0x7fff001fef95 = t231;
    *(uint8_t*)0x7fff001fef94 = t232;
    *(uint8_t*)0x7fff001fef93 = t233;
    *(uint8_t*)0x7fff001fef92 = t234;
    *(uint8_t*)0x7fff001fef91 = t235;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t236;
    *(uint8_t*)0x7fff001fef9e = t237;
    *(uint8_t*)0x7fff001fef9d = t238;
    *(uint8_t*)0x7fff001fef9c = t239;
    *(uint8_t*)0x7fff001fef9b = t240;
    *(uint8_t*)0x7fff001fef9a = t241;
    *(uint8_t*)0x7fff001fef99 = t242;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t243;
    *(uint8_t*)0x7fff001fefb6 = t244;
    *(uint8_t*)0x7fff001fefb5 = t245;
    *(uint8_t*)0x7fff001fefb4 = t246;
    *(uint8_t*)0x7fff001fefb3 = t247;
    *(uint8_t*)0x7fff001fefb2 = t248;
    *(uint8_t*)0x7fff001fefb1 = t249;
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

    // 0x1403d6781: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d278aa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d278bb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415c12d3: push rbp
    *(uint8_t*)0x7fff001fee37 = t222;
    *(uint8_t*)0x7fff001fee36 = t223;
    *(uint8_t*)0x7fff001fee35 = t224;
    *(uint8_t*)0x7fff001fee34 = t225;
    *(uint8_t*)0x7fff001fee33 = t226;
    *(uint8_t*)0x7fff001fee32 = t227;
    *(uint8_t*)0x7fff001fee31 = t228;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415c12ed: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x400;

    // 0x1415c12f9: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1415c1305: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x400000;

    // 0x1415c130a: cmp eax, 0x58
    *(bytes<0>*)<sym> = 0x400;

    // 0x1415c1323: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x1415c135a: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x4e86772c4223b9c;

    // 0x1415c1361: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2972;

    // 0x1415c138e: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t250;
    *(uint8_t*)0x7fff001fecd6 = t251;
    *(uint8_t*)0x7fff001fecd5 = t252;
    *(uint8_t*)0x7fff001fecd4 = t253;
    *(uint8_t*)0x7fff001fecd3 = t254;
    *(uint8_t*)0x7fff001fecd2 = t255;
    *(uint8_t*)0x7fff001fecd1 = t256;
    *(uint64_t*)0x7fff001fecd0 = v3012;

    // 0x1415c13a5: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x90c1d99bd73b5712;

    // 0x1415c13ac: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3050;

    // 0x1415c13bd: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xd0dbf9563e795aca;

    // 0x1415c13c4: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3080;

    // 0x1415c13cc: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x64;
    *(uint8_t*)0x7fff001fed6e = 0x71;
    *(uint8_t*)0x7fff001fed6d = 0x7b;
    *(uint8_t*)0x7fff001fed6c = 0xbc;
    *(uint8_t*)0x7fff001fed6b = 0xcd;
    *(uint8_t*)0x7fff001fed6a = 0xa0;
    *(uint8_t*)0x7fff001fed69 = 0x48;
    *(uint64_t*)0x7fff001fed68 = v3093;

    // 0x1415c13d8: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t257;
    *(uint8_t*)0x7fff001fed0e = t258;
    *(uint8_t*)0x7fff001fed0d = t259;
    *(uint8_t*)0x7fff001fed0c = t260;
    *(uint8_t*)0x7fff001fed0b = t261;
    *(uint8_t*)0x7fff001fed0a = t262;
    *(uint8_t*)0x7fff001fed09 = t263;
    *(uint64_t*)0x7fff001fed08 = v3106;

    // 0x1415c13e4: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t264;
    *(uint8_t*)0x7fff001fed06 = t265;
    *(uint8_t*)0x7fff001fed05 = t266;
    *(uint8_t*)0x7fff001fed04 = t267;
    *(uint8_t*)0x7fff001fed03 = t268;
    *(uint8_t*)0x7fff001fed02 = t269;
    *(uint8_t*)0x7fff001fed01 = t270;
    *(uint64_t*)0x7fff001fed00 = v3119;

    // 0x1415c13f0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t271;
    *(uint8_t*)0x7fff001fee16 = t272;
    *(uint8_t*)0x7fff001fee15 = t273;
    *(uint8_t*)0x7fff001fee14 = t274;
    *(uint8_t*)0x7fff001fee13 = t275;
    *(uint8_t*)0x7fff001fee12 = t276;
    *(uint8_t*)0x7fff001fee11 = t277;
    *(uint64_t*)0x7fff001fee10 = v3132;

    // 0x1415c13fc: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t278;
    *(uint8_t*)0x7fff001fedce = t279;
    *(uint8_t*)0x7fff001fedcd = t280;
    *(uint8_t*)0x7fff001fedcc = t281;
    *(uint8_t*)0x7fff001fedcb = t282;
    *(uint8_t*)0x7fff001fedca = t283;
    *(uint8_t*)0x7fff001fedc9 = t284;
    *(uint64_t*)0x7fff001fedc8 = v3145;

    // 0x1415c1408: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v3158;

    // 0x1415c1414: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3171;

    // 0x1415c1423: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t285;
    *(uint8_t*)0x7fff001fecf6 = t286;
    *(uint8_t*)0x7fff001fecf5 = t287;
    *(uint8_t*)0x7fff001fecf4 = t288;
    *(uint8_t*)0x7fff001fecf3 = t289;
    *(uint8_t*)0x7fff001fecf2 = t290;
    *(uint8_t*)0x7fff001fecf1 = t291;
    *(uint64_t*)0x7fff001fecf0 = v3184;

    // 0x1415c1432: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3197;

    // 0x1415c1441: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t292;
    *(uint8_t*)0x7fff001fedf6 = t293;
    *(uint8_t*)0x7fff001fedf5 = t294;
    *(uint8_t*)0x7fff001fedf4 = t295;
    *(uint8_t*)0x7fff001fedf3 = t296;
    *(uint8_t*)0x7fff001fedf2 = t297;
    *(uint8_t*)0x7fff001fedf1 = t298;
    *(uint64_t*)0x7fff001fedf0 = v3210;

    // 0x1415c144d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t299;
    *(uint8_t*)0x7fff001fecee = t300;
    *(uint8_t*)0x7fff001feced = t301;
    *(uint8_t*)0x7fff001fecec = t302;
    *(uint8_t*)0x7fff001feceb = t303;
    *(uint8_t*)0x7fff001fecea = t304;
    *(uint8_t*)0x7fff001fece9 = t305;
    *(uint64_t*)0x7fff001fece8 = v3223;

    // 0x1415c145c: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3236;

    // 0x1415c146b: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3249;

    // 0x1415c147a: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t306;
    *(uint8_t*)0x7fff001fecce = t307;
    *(uint8_t*)0x7fff001feccd = t308;
    *(uint8_t*)0x7fff001feccc = t309;
    *(uint8_t*)0x7fff001feccb = t310;
    *(uint8_t*)0x7fff001fecca = t311;
    *(uint8_t*)0x7fff001fecc9 = t312;
    *(uint64_t*)0x7fff001fecc8 = v3262;

    // 0x1415c1485: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3275;

    // 0x1415c1496: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd0dbf9563e795ac9;

    // 0x1415c149c: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1415c14a5: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t313;
    *(uint8_t*)0x7fff001fedc6 = t314;
    *(uint8_t*)0x7fff001fedc5 = t315;
    *(uint8_t*)0x7fff001fedc4 = t316;
    *(uint8_t*)0x7fff001fedc3 = t317;
    *(uint8_t*)0x7fff001fedc2 = t318;
    *(uint8_t*)0x7fff001fedc1 = t319;
    *(uint64_t*)0x7fff001fedc0 = v3025;

    // 0x1415c14b9: mov eax, ebx
    *(bytes<0>*)<sym> = t320;

    // 0x1415c14f1: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1529: cmp rax, r10
    *(bytes<0>*)<sym> = v3459;

    // 0x1415c1545: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1561: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x80;
    *(uint8_t*)0x7fff001fedb6 = 0x95;
    *(uint8_t*)0x7fff001fedb5 = 0x31;
    *(uint8_t*)0x7fff001fedb4 = 0x94;
    *(uint8_t*)0x7fff001fedb3 = 0x16;
    *(uint8_t*)0x7fff001fedb2 = 0xc;
    *(uint8_t*)0x7fff001fedb1 = 0x49;
    *(uint64_t*)0x7fff001fedb0 = v2953;

    // 0x1415c158a: mov qword ptr [r9 + rdi], rbx
    *(uint64_t*)0x7fff001fed90 = v3557;

    // 0x1415c159e: cmp rdi, r10
    *(bytes<0>*)<sym> = v3600;

    // 0x1415c15c2: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3347;

    // 0x1415c15ca: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x1415c15f4: cmp eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x38;

    // 0x1415c1606: cmp edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c16c2: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3866;

    // 0x1415c170f: mov qword ptr [r11 + rdx], rcx
    *(uint8_t*)0x7fff001fed97 = t321;
    *(uint8_t*)0x7fff001fed96 = t322;
    *(uint8_t*)0x7fff001fed95 = t323;
    *(uint8_t*)0x7fff001fed94 = t324;
    *(uint8_t*)0x7fff001fed93 = t325;
    *(uint8_t*)0x7fff001fed92 = t326;
    *(uint8_t*)0x7fff001fed91 = t327;
    *(uint64_t*)0x7fff001fed90 = v4083;

    // 0x1415c172b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c173f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4132;

    // 0x1415c1806: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = v4086;
    *(uint8_t*)0x7fff001fed2e = v4087;
    *(uint8_t*)0x7fff001fed2d = v4088;
    *(uint8_t*)0x7fff001fed2c = v4089;
    *(uint8_t*)0x7fff001fed2b = v4090;
    *(uint8_t*)0x7fff001fed2a = v4091;
    *(uint8_t*)0x7fff001fed29 = v4092;
    *(uint64_t*)0x7fff001fed28 = v4275;

    // 0x1415c181a: cmp r9, 0x18
    *(bytes<0>*)<sym> = t328;

    // 0x1415c181e: mov ebx, edx
    *(bytes<0>*)<sym> = t329;

    // 0x1415c1820: adc ebx, 0
    *(bytes<0>*)<sym> = t330;

    // 0x1415c1864: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = v4086;
    *(uint8_t*)0x7fff001fedbe = v4087;
    *(uint8_t*)0x7fff001fedbd = v4088;
    *(uint8_t*)0x7fff001fedbc = v4089;
    *(uint8_t*)0x7fff001fedbb = v4090;
    *(uint8_t*)0x7fff001fedba = v4091;
    *(uint8_t*)0x7fff001fedb9 = v4092;
    *(uint64_t*)0x7fff001fedb8 = v4526;

    // 0x1415c18b9: cmp r9, 0x20
    *(bytes<0>*)<sym> = t331;

    // 0x1415c18bd: adc edx, 0
    *(bytes<0>*)<sym> = t332;

    // 0x1415c1920: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4768;

    // 0x1415c19a1: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = v4086;
    *(uint8_t*)0x7fff001fedc6 = v4087;
    *(uint8_t*)0x7fff001fedc5 = v4088;
    *(uint8_t*)0x7fff001fedc4 = v4089;
    *(uint8_t*)0x7fff001fedc3 = v4090;
    *(uint8_t*)0x7fff001fedc2 = v4091;
    *(uint8_t*)0x7fff001fedc1 = v4092;
    *(uint64_t*)0x7fff001fedc0 = v4951;

    // 0x1415c1a2c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5091;

    // 0x1415c1a4c: mov qword ptr [rdx + rsi], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5136;

    // 0x1415c1a8b: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xb8;
    *(uint8_t*)0x7fff001fed26 = 0x6c;
    *(uint8_t*)0x7fff001fed25 = 0xa5;
    *(uint8_t*)0x7fff001fed24 = 0xcd;
    *(uint8_t*)0x7fff001fed23 = 0x37;
    *(uint8_t*)0x7fff001fed22 = 0xf6;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v5208;

    // 0x1415c1aa1: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xca;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0xf9;
    *(uint8_t*)0x7fff001fed1c = 0xe;
    *(uint8_t*)0x7fff001fed1b = 0xa8;
    *(uint8_t*)0x7fff001fed1a = 0xbd;
    *(uint8_t*)0x7fff001fed19 = 0x65;
    *(uint64_t*)0x7fff001fed18 = v5235;

    // 0x1415c1aac: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v5254;

    // 0x1415c1b04: movdqu xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0xff;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint8_t*)0x7fff001fed98 = 0xff;
    *(uint8_t*)0x7fff001fed97 = 0xca;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0xf9;
    *(uint8_t*)0x7fff001fed94 = 0xe;
    *(uint128_t*)0x7fff001fed90 = 0xffffffffffffffffca00f90ea8bd65ec;

    // 0x1415c1b97: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff0bf = t333;
    *(uint8_t*)0x7fff001ff0be = t334;
    *(uint8_t*)0x7fff001ff0bd = t335;
    *(uint8_t*)0x7fff001ff0bc = t336;
    *(uint8_t*)0x7fff001ff0bb = t337;
    *(uint8_t*)0x7fff001ff0ba = t338;
    *(uint8_t*)0x7fff001ff0b9 = t339;
    *(uint64_t*)0x7fff001ff0b8 = v5511;

    // 0x1415c1bde: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001fed93 = 0x77;
    *(uint8_t*)0x7fff001fed92 = 0xce;
    *(uint8_t*)0x7fff001fed91 = 0x26;
    *(uint32_t*)0x7fff001fed90 = 0x77ce2668;

    // 0x1415c1be1: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = v4086;
    *(uint8_t*)0x7fff001fed36 = v4087;
    *(uint8_t*)0x7fff001fed35 = v4088;
    *(uint8_t*)0x7fff001fed34 = v4089;
    *(uint8_t*)0x7fff001fed33 = v4090;
    *(uint8_t*)0x7fff001fed32 = v4091;
    *(uint8_t*)0x7fff001fed31 = v4092;
    *(uint64_t*)0x7fff001fed30 = v4753;

    // 0x1415c1bfd: cmp rax, 8
    *(bytes<0>*)<sym> = t340;

    // 0x1415c1c01: adc r10d, 0
    *(bytes<0>*)<sym> = t341;

    // 0x1415c1c0c: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t342;
    *(uint8_t*)0x7fff001fed8e = t343;
    *(uint8_t*)0x7fff001fed8d = t344;
    *(uint8_t*)0x7fff001fed8c = t345;
    *(uint8_t*)0x7fff001fed8b = t346;
    *(uint8_t*)0x7fff001fed8a = t347;
    *(uint8_t*)0x7fff001fed89 = t348;
    *(uint64_t*)0x7fff001fed88 = v5658;

    // 0x1415c1c21: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t349;
    *(uint8_t*)0x7fff001fee0e = t350;
    *(uint8_t*)0x7fff001fee0d = t351;
    *(uint8_t*)0x7fff001fee0c = t352;
    *(uint8_t*)0x7fff001fee0b = t353;
    *(uint8_t*)0x7fff001fee0a = t354;
    *(uint8_t*)0x7fff001fee09 = t355;
    *(uint64_t*)0x7fff001fee08 = v5686;

    // 0x1415c1cb3: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x44;
    *(uint8_t*)0x7fff001fed56 = 0xe4;
    *(uint8_t*)0x7fff001fed55 = 0xf1;
    *(uint8_t*)0x7fff001fed54 = 0x4;
    *(uint8_t*)0x7fff001fed53 = 0xde;
    *(uint8_t*)0x7fff001fed52 = 0x51;
    *(uint8_t*)0x7fff001fed51 = 0xd2;
    *(uint64_t*)0x7fff001fed50 = v5874;

    // 0x1415c1d04: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t356;

    // 0x1415c1d34: mov eax, r10d
    *(bytes<0>*)<sym> = t356;

    // 0x1415c1d37: and eax, r14d
    *(bytes<0>*)<sym> = t357;

    // 0x1415c1d3a: and edx, r14d
    *(bytes<0>*)<sym> = t358;

    // 0x1415c1d3d: and r8d, r14d
    *(bytes<0>*)<sym> = t358;

    // 0x1415c1d4e: lea r9d, [r15 + r12]
    *(bytes<0>*)<sym> = t359;

    // 0x1415c1d52: and r12d, r14d
    *(bytes<0>*)<sym> = t360;

    // 0x1415c1d57: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1d5e: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1d6a: and edi, r14d
    *(bytes<0>*)<sym> = t361;

    // 0x1415c1d73: and r14d, r9d
    *(bytes<0>*)<sym> = t362;

    // 0x1415c1d98: cmp r12d, edi
    *(bytes<0>*)<sym> = t363;

    // 0x1415c1da2: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1db3: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1dbe: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1de8: movzx eax, r10b
    *(bytes<0>*)<sym> = t364;
    *(bytes<0>*)<sym> = t365;

    // 0x1415c1df3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t366;
    *(uint8_t*)0x7fff001fed4e = t367;
    *(uint8_t*)0x7fff001fed4d = t368;
    *(uint8_t*)0x7fff001fed4c = t369;
    *(uint8_t*)0x7fff001fed4b = t370;
    *(uint8_t*)0x7fff001fed4a = t371;
    *(uint8_t*)0x7fff001fed49 = t372;
    *(uint64_t*)0x7fff001fed48 = v6377;

    // 0x1415c1e73: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t373;
    *(uint8_t*)0x7fff001fed5e = t374;
    *(uint8_t*)0x7fff001fed5d = t375;
    *(uint8_t*)0x7fff001fed5c = t376;
    *(uint8_t*)0x7fff001fed5b = t377;
    *(uint8_t*)0x7fff001fed5a = t378;
    *(uint8_t*)0x7fff001fed59 = t379;
    *(uint64_t*)0x7fff001fed58 = v6507;

    // 0x1415c1eb1: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xad;
    *(uint8_t*)0x7fff001fed8e = 0x27;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0x6c;
    *(uint8_t*)0x7fff001fed8b = 0xb2;
    *(uint8_t*)0x7fff001fed8a = 0x22;
    *(uint8_t*)0x7fff001fed89 = 0x4c;
    *(uint64_t*)0x7fff001fed88 = v6579;

    // 0x1415c1f9f: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6851;

    // 0x1415c1fb8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6879;

    // 0x1415c1feb: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x45;
    *(uint8_t*)0x7fff001fed3e = 0xc1;
    *(uint8_t*)0x7fff001fed3d = 0x3a;
    *(uint8_t*)0x7fff001fed3c = 0xcc;
    *(uint8_t*)0x7fff001fed3b = 0x1f;
    *(uint8_t*)0x7fff001fed3a = 0x22;
    *(uint8_t*)0x7fff001fed39 = 0x28;
    *(uint64_t*)0x7fff001fed38 = v6950;

    // 0x1415c210a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7288;

    // 0x1415c211d: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1415c2126: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7320;

    // 0x1415c2159: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x26;
    *(uint8_t*)0x7fff001fed46 = 0x8e;
    *(uint8_t*)0x7fff001fed45 = 0x20;
    *(uint8_t*)0x7fff001fed44 = 0x75;
    *(uint8_t*)0x7fff001fed43 = 0xf9;
    *(uint8_t*)0x7fff001fed42 = 0xb1;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v7391;

    // 0x1415c21f2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7574;

    // 0x1415c2207: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x13a1a61581ea5a17;

    // 0x1415c2247: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6ab0262d2d8b214b;

    // 0x1415c224e: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1415c228b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd496571e6f119f08;

    // 0x1415c2291: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1415c22d1: mov qword ptr [rcx + r14], r13
    *(uint8_t*)0x7fff001ff00f = t380;
    *(uint8_t*)0x7fff001ff00e = t381;
    *(uint8_t*)0x7fff001ff00d = t382;
    *(uint8_t*)0x7fff001ff00c = t383;
    *(uint8_t*)0x7fff001ff00b = t384;
    *(uint8_t*)0x7fff001ff00a = t385;
    *(uint8_t*)0x7fff001ff009 = t386;
    *(uint64_t*)0x7fff001ff008 = v7804;

    // 0x1415c233e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7921;

    // 0x1415c2345: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xa9;
    *(uint8_t*)0x7fff001fedee = 0xcf;
    *(uint8_t*)0x7fff001feded = 0xfb;
    *(uint8_t*)0x7fff001fedec = 0x71;
    *(uint8_t*)0x7fff001fedeb = 0xa4;
    *(uint8_t*)0x7fff001fedea = 0x44;
    *(uint8_t*)0x7fff001fede9 = 0x7b;
    *(uint64_t*)0x7fff001fede8 = v7975;

    // 0x1415c23d4: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8186;

    // 0x1415c24c3: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8536;

    // 0x1415c24e1: mov eax, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x1415c24e9: and eax, edi
    *(bytes<0>*)<sym> = t388;

    // 0x1415c24f2: lea esi, [r8 - 1]
    *(bytes<0>*)<sym> = t389;

    // 0x1415c24f6: and esi, edi
    *(bytes<0>*)<sym> = t390;

    // 0x1415c24fb: cmp esi, edi
    *(bytes<0>*)<sym> = t391;

    // 0x1415c2509: cmp eax, esi
    *(bytes<0>*)<sym> = t392;

    // 0x1415c250f: lea r11d, [r12 + r13]
    *(bytes<0>*)<sym> = t393;

    // 0x1415c2516: sub eax, edi
    *(bytes<0>*)<sym> = t394;

    // 0x1415c251f: mov esi, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x1415c2522: and esi, 0x7fffff
    *(bytes<0>*)<sym> = t395;

    // 0x1415c252b: and r9d, r15d
    *(bytes<0>*)<sym> = t396;

    // 0x1415c2532: mov ebx, r8d
    *(bytes<0>*)<sym> = t397;

    // 0x1415c2535: or ebx, 3
    *(bytes<0>*)<sym> = t398;

    // 0x1415c253a: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t399;

    // 0x1415c2544: lea r11d, [r12 + r13]
    *(bytes<0>*)<sym> = t393;

    // 0x1415c2548: dec r11d
    *(bytes<0>*)<sym> = t400;

    // 0x1415c254b: and eax, r13d
    *(bytes<0>*)<sym> = t401;

    // 0x1415c254e: and r11d, r15d
    *(bytes<0>*)<sym> = t402;

    // 0x1415c2554: cmp r11d, r15d
    *(bytes<0>*)<sym> = t403;

    // 0x1415c255b: or r13d, eax
    *(bytes<0>*)<sym> = t404;

    // 0x1415c255e: cmp r9d, r11d
    *(bytes<0>*)<sym> = t405;

    // 0x1415c256c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xa9;
    *(uint8_t*)0x7fff001fee46 = 0xcf;
    *(uint8_t*)0x7fff001fee45 = 0xfb;
    *(uint8_t*)0x7fff001fee44 = 0x71;
    *(uint8_t*)0x7fff001fee43 = 0xa4;
    *(uint8_t*)0x7fff001fee42 = 0x44;
    *(uint8_t*)0x7fff001fee41 = 0x7b;
    *(uint64_t*)0x7fff001fee40 = v8807;

    // 0x1415c2570: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
    *(uint64_t*)0x7fff001fee48 = v8208;

    // 0x1415c2575: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
    *(uint64_t*)0x7fff001fee70 = v8454;

    // 0x1415c257d: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
    *(uint64_t*)0x7fff001feec8 = v8583;

    // 0x1415c2588: movzx eax, dil
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x1415c258c: add eax, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x1415c258e: add r13d, r8d
    *(bytes<0>*)<sym> = t430;

    // 0x1415c2591: sub r13d, eax
    *(bytes<0>*)<sym> = t431;

    // 0x1415c25a1: add r13d, 3
    *(bytes<0>*)<sym> = t432;

    // 0x1415c2645: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t433;
    *(uint8_t*)0x7fff001fef2e = t434;
    *(uint8_t*)0x7fff001fef2d = t435;
    *(uint8_t*)0x7fff001fef2c = t436;
    *(uint8_t*)0x7fff001fef2b = t437;
    *(uint8_t*)0x7fff001fef2a = t438;
    *(uint8_t*)0x7fff001fef29 = t439;
    *(uint64_t*)0x7fff001fef28 = v9104;

    // 0x1415c26da: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t440;
    *(uint8_t*)0x7fff001fef36 = t441;
    *(uint8_t*)0x7fff001fef35 = t442;
    *(uint8_t*)0x7fff001fef34 = t443;
    *(uint8_t*)0x7fff001fef33 = t444;
    *(uint8_t*)0x7fff001fef32 = t445;
    *(uint8_t*)0x7fff001fef31 = t446;
    *(uint64_t*)0x7fff001fef30 = v9294;

    // 0x1415c27cd: mov qword ptr [r12 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t447;
    *(uint8_t*)0x7fff001fef96 = t448;
    *(uint8_t*)0x7fff001fef95 = t449;
    *(uint8_t*)0x7fff001fef94 = t450;
    *(uint8_t*)0x7fff001fef93 = t451;
    *(uint8_t*)0x7fff001fef92 = t452;
    *(uint8_t*)0x7fff001fef91 = t453;
    *(uint64_t*)0x7fff001fef90 = v9552;

    // 0x1415c27e8: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t454;
    *(uint8_t*)0x7fff001fef9e = t455;
    *(uint8_t*)0x7fff001fef9d = t456;
    *(uint8_t*)0x7fff001fef9c = t457;
    *(uint8_t*)0x7fff001fef9b = t458;
    *(uint8_t*)0x7fff001fef9a = t459;
    *(uint8_t*)0x7fff001fef99 = t460;
    *(uint64_t*)0x7fff001fef98 = v9591;

    // 0x1415c2867: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9736;

    // 0x1415c286f: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9728;

    // 0x1415c2949: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t461;
    *(uint8_t*)0x7fff001fefb6 = t462;
    *(uint8_t*)0x7fff001fefb5 = t463;
    *(uint8_t*)0x7fff001fefb4 = t464;
    *(uint8_t*)0x7fff001fefb3 = t465;
    *(uint8_t*)0x7fff001fefb2 = t466;
    *(uint8_t*)0x7fff001fefb1 = t467;
    *(uint64_t*)0x7fff001fefb0 = v10007;

    // 0x1415c29c0: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xf3;
    *(uint8_t*)0x7fff001fefde = 0x94;
    *(uint8_t*)0x7fff001fefdd = 0x42;
    *(uint8_t*)0x7fff001fefdc = 0x2b;
    *(uint8_t*)0x7fff001fefdb = 0x72;
    *(uint8_t*)0x7fff001fefda = 0x32;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v10126;

    // 0x14046af2b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x14046af30;

    // 0x14046af38: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x14046af3c;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;
```
