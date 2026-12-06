# Devirtualized pseudocode — chain driver_1403ad2ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ad2ff` |
| seed | `0x66d5e8aa7cfe3d91` |
| insns_emulated | `4000` |
| expected_insns | `2169` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdd2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1908 |
| raw mem_writes | 5849 |
| stmts after lifting | 4299 |
| constant-only writes before fold | 2851 |
| constant-only writes after fold  | 2851 |
| byte-stores coalesced | 238 |
| stmts killed by DCE | 1844 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.81 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xdd4
```

## CSE common sub-expressions

```
    t1 = (v4095 + v4076)
    t2 = (v6452 - v6173)
    t3 = (v6454 - v6379)
    t4 = (v6472 + v6464)
    t5 = (v6482 - v6450)
    t6 = (v6474 + v6526)
    t7 = (v6567 + v6379)
    t8 = (v6540 - v6571)
    t9 = (v6587 + v6579)
   t10 = (v6589 + v6597)
   t11 = (v6615 - v6571)
   t12 = (v6622 - v6609)
   t13 = (v6638 + v6630)
   t14 = (v6571 + v6462)
   t15 = (v6648 + v6609)
   t16 = (v6656 + v6664)
   t17 = zext<?>(v7491)
   t18 = (v7531 >> 0x1b)
   t19 = zext<?>(v7605)
   t20 = zext<?>(v7613)
   t21 = (v7621 >> 0x1c)
   t22 = zext<?>(v7648)
   t23 = concat(0x0, (((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v7691)
   t25 = (v7710 << 0x1c)
   t26 = (v7614 | v7720)
   t27 = zext<?>(v7734)
   t28 = zext<?>(v7742)
   t29 = (v7750 >> 0x38)
   t30 = concat(0x0, (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v7782)
   t32 = concat(extract<63:8>(v7754), ((v7796 == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7796 == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, (((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7796 == 1) ? 0x1 : 0x0)) | (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0)))
   t35 = (v7988 >> 0x37)
   t36 = concat(extract<63:8>(v7735), 0x0)
   t37 = concat(0x0, v7769)
   t38 = concat(0x0, (v7769 + (((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7796 == 1) ? 0x1 : 0x0)) | (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0))))
   t39 = zext<?>(v8101)
   t40 = (v8102 << 0x38)
   t41 = (v7727 & v8111)
   t42 = (v8113 | v8104)
   t43 = (v8120 - v7227)
   t44 = (v8127 - v7307)
   t45 = (v8146 - v7560)
   t46 = (v8162 + v7577)
   t47 = (v8539 ^ v8535)
   t48 = (v8541 * v8535)
   t49 = (v8552 >> 0x3c)
   t50 = (v8561 >> 0x20)
   t51 = (v8563 >> (zext<64>(extract<7:0>(v8554)) & 0x3f))
   t52 = (v8579 ^ v8577)
   t53 = (v8581 * v8577)
   t54 = (v8592 >> 0x3c)
   t55 = (v8601 >> 0x20)
   t56 = (v8603 >> (zext<64>(extract<7:0>(v8594)) & 0x3f))
   t57 = (v8570 ^ v8548)
   t58 = (v8617 * v8535)
   t59 = (v8610 ^ v8588)
   t60 = (v8628 * v8577)
   t61 = (v8635 ^ v8624)
   t62 = (v8646 ^ v8639)
   t63 = (v8657 ^ v8655)
   t64 = (v8659 * v8655)
   t65 = (v8670 >> 0x3c)
   t66 = (v8679 >> 0x20)
   t67 = (v8681 >> (zext<64>(extract<7:0>(v8672)) & 0x3f))
   t68 = (v8688 ^ v8666)
   t69 = (v8695 * v8655)
   t70 = (v8702 ^ v8624)
   t71 = (v8713 ^ v8706)
   t72 = (v8715 | v8648)
   t73 = (v8731 ^ v8729)
   t74 = (v8733 * v8729)
   t75 = (v8744 >> 0x3c)
   t76 = (v8753 >> 0x20)
   t77 = (v8755 >> (zext<64>(extract<7:0>(v8746)) & 0x3f))
   t78 = (v8762 ^ v8740)
   t79 = (v8769 * v8729)
   t80 = (v8776 ^ v8624)
   t81 = (v8787 ^ v8780)
   t82 = (v8789 | v8722)
   t83 = concat(0x0, ((v8856 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v8862)
   t85 = zext<?>(v8870)
   t86 = (v8908 * v8871)
   t87 = (v8889 + v8916)
   t88 = -(v8933)
   t89 = (v8943 - v8931)
   t90 = (v9080 - v8931)
   t91 = (v9082 - v8966)
   t92 = (v9098 + v9090)
   t93 = (v8966 + v9108)
   t94 = (v8935 - v9112)
   t95 = (v9122 + v9114)
   t96 = (v9190 - v8916)
   t97 = (v9198 - v8966)
   t98 = (v9206 - v9108)
   t99 = (v9214 - v9222)
  t100 = (v9234 + v9226)
  t101 = (v9244 + v8916)
  t102 = (v9252 + v9112)
  t103 = (v9260 + v9222)
  t104 = (v9276 + v9268)
  t105 = zext<?>(v9311)
  t106 = zext<?>(v9316)
  t107 = zext<?>(v9331)
  t108 = zext<?>(v9340)
  t109 = zext<?>(v9348)
  t110 = zext<?>(v9351)
  t111 = zext<?>(v9360)
  t112 = zext<?>(v9373)
  t113 = zext<?>(v9384)
  t114 = zext<?>(v9387)
  t115 = zext<?>(v9397)
  t116 = zext<?>(v9405)
  t117 = zext<?>(v9415)
  t118 = (v9426 + v9424)
  t119 = zext<?>(v9464)
  t120 = zext<?>(v9467)
  t121 = zext<?>(v9475)
  t122 = zext<?>(v9483)
  t123 = zext<?>(v9491)
  t124 = zext<?>(v9499)
  t125 = (v9514 >> 0x17)
  t126 = zext<?>(v9523)
  t127 = zext<?>(v9526)
  t128 = (v9541 >> 0x17)
  t129 = zext<?>(v9550)
  t130 = zext<?>(v9565)
  t131 = zext<?>(v9570)
  t132 = concat(0x0, (((~(v9587) & ~(v9591)) == 1) ? 0x1 : 0x0))
  t133 = concat(0x0, (((~(v9611) & ~(v9615)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v9626)
  t135 = zext<?>(v9635)
  t136 = zext<?>(v9646)
  t137 = zext<?>(v9661)
  t138 = zext<?>(v9670)
  t139 = zext<?>(v9681)
  t140 = zext<?>(v9696)
  t141 = concat(0x0, (((~(v9720) & ~(v9724)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v9736)
  t143 = zext<?>(v9747)
  t144 = zext<?>(v9755)
  t145 = zext<?>(v9769)
  t146 = zext<?>(v9780)
  t147 = zext<?>(v9795)
  t148 = concat(0x0, (((~(v9812) & ~(v9816)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v9827)
  t150 = zext<?>(v9836)
  t151 = zext<?>(v9845)
  t152 = (v9837 << 0x17)
  t153 = (v9500 | v9853)
  t154 = (v9876 >> 0x2e)
  t155 = zext<?>(v9885)
  t156 = zext<?>(v9898)
  t157 = (v9907 >> 0x2e)
  t158 = zext<?>(v9918)
  t159 = concat(0x0, (((~(v9944) & ~(v9948)) == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, ((v9964 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v9968)
  t162 = zext<?>(v9976)
  t163 = concat(0x0, ((v9996 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v10000)
  t165 = concat(0x0, (((~(v10019) & ~(v10023)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v10027)
  t167 = concat(0x0, (((~(v10044) & ~(v10048)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v10052)
  t169 = zext<?>(v10055)
  t170 = zext<?>(v10064)
  t171 = concat(0x0, ((v10085 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v10089)
  t173 = zext<?>(v10097)
  t174 = concat(0x0, (((~(v10114) & ~(v10118)) == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, ((v10134 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v10138)
  t177 = zext<?>(v10146)
  t178 = zext<?>(v10154)
  t179 = zext<?>(v10163)
  t180 = zext<?>(v10172)
  t181 = zext<?>(v10181)
  t182 = zext<?>(v10190)
  t183 = zext<?>(v10199)
  t184 = (v10208 & v9860)
  t185 = (v10240 + v10210)
  t186 = (v10248 + v10256)
  t187 = (v10200 << 0x2e)
  t188 = (v10258 + v10266)
  t189 = (v10289 | v10291)
  t190 = (v10293 | v10300)
  t191 = (v10311 - v10283)
  t192 = (v10319 * v10302)
  t193 = (v10331 - v10283)
  t194 = (v10339 - v10327)
  t195 = (v10355 + v10347)
  t196 = (v10375 + v10283)
  t197 = (v10383 + v10327)
  t198 = (v10399 + v10391)
  t199 = (v10401 + v10433)
  t200 = zext<?>(v10456)
  t201 = zext<?>(v10464)
  t202 = (v10477 - v10465)
  t203 = (v10530 | v10287)
  t204 = (v10537 | v10300)
  t205 = (v10562 * v10544)
  t206 = (v10564 + v10465)
  t207 = concat(extract<63:8>(v12944), 0x1)
  t208 = concat(extract<63:8>(v12944), 0x0)
  t209 = (v13680 - v10655)
  t210 = (v13690 - v13714)
  t211 = (v13718 - v13700)
  t212 = (v13845 - v13847)
  t213 = (v13849 * v10544)
  t214 = (v13857 + v13847)
  t215 = (v13880 - v13884)
  t216 = (v13882 - v13900)
  t217 = (v13884 - v13928)
  t218 = (v13936 + v13898)
  t219 = (v13928 + v13954)
  t220 = (v13902 - v13968)
  t221 = (v14052 * v14060)
  t222 = (v14009 * v14060)
  t223 = (v14080 * v14060)
  t224 = (v14060 * v13976)
  t225 = (v13966 + v14092)
  t226 = (v13976 - v14092)
  t227 = (v14112 - v14096)
  t228 = (v14096 + v14122)
  t229 = (v14104 - v14122)
  t230 = (v14153 + v14126)
  t231 = (v14178 - v14062)
  t232 = (v14194 + v14186)
  t233 = (v14186 + v9062)
  t234 = (v14204 - v14212)
  t235 = (v14224 + v14216)
  t236 = (v14236 + v14062)
  t237 = (v14244 + v14212)
  t238 = (v14260 + v14252)
  t239 = (v14262 + v14270)
  t240 = (v14307 + v14066)
  t241 = (v14070 - v14088)
  t242 = (v14376 + v14368)
  t243 = (v14368 - v14386)
  t244 = (v14398 + v14390)
  t245 = (v14390 - v14408)
  t246 = (v14420 + v14412)
  t247 = (v14412 - v14430)
  t248 = (v14442 + v14434)
  t249 = (v14464 + v14088)
  t250 = (v14472 + v14386)
  t251 = (v14480 + v14408)
  t252 = (v14488 + v14430)
  t253 = (v14512 + v14504)
  t254 = (v14514 + v9290)
  t255 = extract<63:56>(v2048)
  t256 = extract<55:48>(v2048)
  t257 = extract<47:40>(v2048)
  t258 = extract<39:32>(v2048)
  t259 = extract<31:24>(v2048)
  t260 = extract<23:16>(v2048)
  t261 = extract<15:8>(v2048)
  t262 = extract<63:56>(v2050)
  t263 = extract<55:48>(v2050)
  t264 = extract<47:40>(v2050)
  t265 = extract<39:32>(v2050)
  t266 = extract<31:24>(v2050)
  t267 = extract<23:16>(v2050)
  t268 = extract<15:8>(v2050)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2056)
  t284 = extract<55:48>(v2056)
  t285 = extract<47:40>(v2056)
  t286 = extract<39:32>(v2056)
  t287 = extract<31:24>(v2056)
  t288 = extract<23:16>(v2056)
  t289 = extract<15:8>(v2056)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2055)
  t305 = extract<55:48>(v2055)
  t306 = extract<47:40>(v2055)
  t307 = extract<39:32>(v2055)
  t308 = extract<31:24>(v2055)
  t309 = extract<23:16>(v2055)
  t310 = extract<15:8>(v2055)
  t311 = extract<63:56>(v2057)
  t312 = extract<55:48>(v2057)
  t313 = extract<47:40>(v2057)
  t314 = extract<39:32>(v2057)
  t315 = extract<31:24>(v2057)
  t316 = extract<23:16>(v2057)
  t317 = extract<15:8>(v2057)
  t318 = extract<63:56>(v2403)
  t319 = extract<55:48>(v2403)
  t320 = extract<47:40>(v2403)
  t321 = extract<39:32>(v2403)
  t322 = extract<31:24>(v2403)
  t323 = extract<23:16>(v2403)
  t324 = extract<15:8>(v2403)
  t325 = extract<63:56>(v2059)
  t326 = extract<55:48>(v2059)
  t327 = extract<47:40>(v2059)
  t328 = extract<39:32>(v2059)
  t329 = extract<31:24>(v2059)
  t330 = extract<23:16>(v2059)
  t331 = extract<15:8>(v2059)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = extract<63:56>(v4097)
  t340 = extract<55:48>(v4097)
  t341 = extract<47:40>(v4097)
  t342 = extract<39:32>(v4097)
  t343 = extract<31:24>(v4097)
  t344 = extract<23:16>(v4097)
  t345 = extract<15:8>(v4097)
  t346 = extract<63:56>(v4240)
  t347 = extract<55:48>(v4240)
  t348 = extract<47:40>(v4240)
  t349 = extract<39:32>(v4240)
  t350 = extract<31:24>(v4240)
  t351 = extract<23:16>(v4240)
  t352 = extract<15:8>(v4240)
  t353 = extract<63:56>(v4268)
  t354 = extract<55:48>(v4268)
  t355 = extract<47:40>(v4268)
  t356 = extract<39:32>(v4268)
  t357 = extract<31:24>(v4268)
  t358 = extract<23:16>(v4268)
  t359 = extract<15:8>(v4268)
  t360 = extract<63:56>(v4281)
  t361 = extract<55:48>(v4281)
  t362 = extract<47:40>(v4281)
  t363 = extract<39:32>(v4281)
  t364 = extract<31:24>(v4281)
  t365 = extract<23:16>(v4281)
  t366 = extract<15:8>(v4281)
  t367 = extract<63:56>(v4296)
  t368 = extract<55:48>(v4296)
  t369 = extract<47:40>(v4296)
  t370 = extract<39:32>(v4296)
  t371 = extract<31:24>(v4296)
  t372 = extract<23:16>(v4296)
  t373 = extract<15:8>(v4296)
  t374 = extract<63:56>(v4322)
  t375 = extract<55:48>(v4322)
  t376 = extract<47:40>(v4322)
  t377 = extract<39:32>(v4322)
  t378 = extract<31:24>(v4322)
  t379 = extract<23:16>(v4322)
  t380 = extract<15:8>(v4322)
  t381 = extract<63:56>(v4335)
  t382 = extract<55:48>(v4335)
  t383 = extract<47:40>(v4335)
  t384 = extract<39:32>(v4335)
  t385 = extract<31:24>(v4335)
  t386 = extract<23:16>(v4335)
  t387 = extract<15:8>(v4335)
  t388 = extract<63:56>(v4348)
  t389 = extract<55:48>(v4348)
  t390 = extract<47:40>(v4348)
  t391 = extract<39:32>(v4348)
  t392 = extract<31:24>(v4348)
  t393 = extract<23:16>(v4348)
  t394 = extract<15:8>(v4348)
  t395 = extract<63:56>(v6668)
  t396 = extract<55:48>(v6668)
  t397 = extract<47:40>(v6668)
  t398 = extract<39:32>(v6668)
  t399 = extract<31:24>(v6668)
  t400 = extract<23:16>(v6668)
  t401 = extract<15:8>(v6668)
  t402 = extract<31:0>(v7474)
  t403 = (v7491 & 0xfffffff)
  t404 = extract<31:0>(v7625)
  t405 = -(v7605)
  t406 = (v7648 + extract<31:0>(v7672))
  t407 = (v7691 & 0xfffffff)
  t408 = extract<63:56>(v7754)
  t409 = extract<55:48>(v7754)
  t410 = extract<47:40>(v7754)
  t411 = extract<39:32>(v7754)
  t412 = extract<31:24>(v7754)
  t413 = extract<23:16>(v7754)
  t414 = extract<15:8>(v7754)
  t415 = -(v7734)
  t416 = (extract<31:0>(v7625) + extract<31:0>(v7672))
  t417 = (v7782 & 0xfffffff)
  t418 = (v7769 + (((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7796 == 1) ? 0x1 : 0x0)) | (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0)))
  t419 = zext<?>(v8100)
  t420 = extract<63:56>(v8127)
  t421 = extract<55:48>(v8127)
  t422 = extract<47:40>(v8127)
  t423 = extract<39:32>(v8127)
  t424 = extract<31:24>(v8127)
  t425 = extract<23:16>(v8127)
  t426 = extract<15:8>(v8127)
  t427 = extract<63:56>(v8166)
  t428 = extract<55:48>(v8166)
  t429 = extract<47:40>(v8166)
  t430 = extract<39:32>(v8166)
  t431 = extract<31:24>(v8166)
  t432 = extract<23:16>(v8166)
  t433 = extract<15:8>(v8166)
  t434 = (extract<31:0>(v8860) | 0x2be6a45)
  t435 = (v8862 & 0x1)
  t436 = extract<63:56>(v8871)
  t437 = extract<55:48>(v8871)
  t438 = extract<47:40>(v8871)
  t439 = extract<39:32>(v8871)
  t440 = extract<31:24>(v8870)
  t441 = extract<23:16>(v8870)
  t442 = extract<15:8>(v8870)
  t443 = extract<63:56>(v9290)
  t444 = extract<55:48>(v9290)
  t445 = extract<47:40>(v9290)
  t446 = extract<39:32>(v9290)
  t447 = extract<31:24>(v9290)
  t448 = extract<23:16>(v9290)
  t449 = extract<15:8>(v9290)
  t450 = extract<31:0>(v9309)
  t451 = (v9311 - 0xfe7c06e)
  t452 = extract<31:0>((v9327 + v9314))
  t453 = (v9331 | extract<31:0>(v9338))
  t454 = extract<31:0>((v9338 + (v9332 * 0x2)))
  t455 = (v9348 - v9340)
  t456 = (v9331 + extract<31:0>(v9338))
  t457 = (v9360 - v9340)
  t458 = extract<31:0>((v9327 + v9334))
  t459 = (v9384 + 0x1)
  t460 = (v9373 & v9387)
  t461 = (v9351 + 0x1)
  t462 = (v9405 - v9397)
  t463 = extract<63:56>(v9428)
  t464 = extract<55:48>(v9428)
  t465 = extract<47:40>(v9428)
  t466 = extract<39:32>(v9428)
  t467 = extract<31:24>(v9428)
  t468 = extract<23:16>(v9428)
  t469 = extract<15:8>(v9428)
  t470 = extract<31:0>(v9369)
  t471 = (v9464 & 0x7fffff)
  t472 = (v9360 & 0x7fffff)
  t473 = (v9373 & 0x7fffff)
  t474 = (v9405 & 0x7fffff)
  t475 = (v9415 & 0x7fffff)
  t476 = extract<31:0>(v9516)
  t477 = (v9523 & 0x7fffff)
  t478 = extract<31:24>(v9526)
  t479 = extract<23:16>(v9526)
  t480 = extract<15:8>(v9526)
  t481 = (extract<31:0>(v9543) - 0x1d06ac1f)
  t482 = extract<31:0>((v9559 + v9507))
  t483 = (v9565 | extract<31:0>(v9516))
  t484 = (v9467 - v9475)
  t485 = extract<31:0>(v9593)
  t486 = (v9483 - v9475)
  t487 = extract<31:0>(v9617)
  t488 = (v9565 + extract<31:0>(v9593))
  t489 = (extract<31:0>(v9516) + v9626)
  t490 = (v9635 & 0x7fffff)
  t491 = extract<31:24>(v9646)
  t492 = extract<23:16>(v9646)
  t493 = extract<15:8>(v9646)
  t494 = (v9635 - v9570)
  t495 = (v9661 - extract<31:0>(v9617))
  t496 = (v9670 & 0x7fffff)
  t497 = extract<31:24>(v9681)
  t498 = extract<23:16>(v9681)
  t499 = extract<15:8>(v9681)
  t500 = (v9387 & 0x7fffff)
  t501 = extract<31:24>(v9696)
  t502 = extract<23:16>(v9696)
  t503 = extract<15:8>(v9696)
  t504 = (v9696 - v9491)
  t505 = (v9696 - 0x1)
  t506 = ((v9550 + 0x1d06ac1f) + zext<?>(v9730))
  t507 = (v9736 & 0x1ff)
  t508 = extract<31:0>((v9671 + v9726))
  t509 = extract<63:56>(v9756)
  t510 = extract<55:48>(v9756)
  t511 = extract<47:40>(v9756)
  t512 = extract<39:32>(v9756)
  t513 = extract<31:24>((v9671 + v9726))
  t514 = extract<23:16>((v9671 + v9726))
  t515 = extract<15:8>((v9671 + v9726))
  t516 = (v9755 + v9747)
  t517 = (v9769 & 0x7fffff)
  t518 = extract<31:24>(v9780)
  t519 = extract<23:16>(v9780)
  t520 = extract<15:8>(v9780)
  t521 = (v9670 & v9747)
  t522 = (v9499 - v9491)
  t523 = extract<31:0>(v9818)
  t524 = (v9795 + extract<31:0>(v9818))
  t525 = (v9769 - v9827)
  t526 = (0x7fffff & v9836)
  t527 = (extract<31:0>(v9878) - 0xde3a)
  t528 = (v9885 + 0xde3a)
  t529 = (v9898 | extract<31:0>(v9909))
  t530 = extract<31:24>(v9918)
  t531 = extract<23:16>(v9918)
  t532 = extract<15:8>(v9918)
  t533 = (v9526 - v9646)
  t534 = (v9626 & 0x7fffff)
  t535 = (extract<31:0>(v9966) & extract<31:0>(v9593))
  t536 = (v9968 | extract<31:0>(v9950))
  t537 = (extract<31:0>((v9671 + v9726)) & 0x7fffff)
  t538 = (extract<31:0>(v9998) & extract<31:0>(v9726))
  t539 = (v9747 - v9780)
  t540 = (extract<31:0>(v10025) | v10000)
  t541 = (v9681 - v9646)
  t542 = (v9570 + v10052)
  t543 = -(v10055)
  t544 = (v10064 & 0x7fffff)
  t545 = (extract<31:0>(v10087) & v10052)
  t546 = (v10089 | extract<31:0>(v10050))
  t547 = (v9845 - v9780)
  t548 = (extract<31:0>(v10136) & extract<31:0>(v9818))
  t549 = (v10138 | extract<31:0>(v10120))
  t550 = (v10097 + v9918)
  t551 = (v10154 + v10146)
  t552 = (v9898 + extract<31:0>(v9909))
  t553 = (v10172 + v9976)
  t554 = (v10181 + v10027)
  t555 = (v10190 - v10163)
  t556 = extract<63:56>(v10437)
  t557 = extract<55:48>(v10437)
  t558 = extract<47:40>(v10437)
  t559 = extract<39:32>(v10437)
  t560 = extract<31:24>(v10437)
  t561 = extract<23:16>(v10437)
  t562 = extract<15:8>(v10437)
  t563 = (v9736 << 0x17)
  t564 = (v10456 + v9696)
  t565 = extract<63:56>(v10544)
  t566 = extract<55:48>(v10544)
  t567 = extract<47:40>(v10544)
  t568 = extract<39:32>(v10544)
  t569 = extract<31:24>(v10544)
  t570 = extract<23:16>(v10544)
  t571 = extract<15:8>(v10544)
  t572 = extract<63:56>(v10568)
  t573 = extract<55:48>(v10568)
  t574 = extract<47:40>(v10568)
  t575 = extract<39:32>(v10568)
  t576 = extract<31:24>(v10568)
  t577 = extract<23:16>(v10568)
  t578 = extract<15:8>(v10568)
  t579 = extract<63:56>(v12946)
  t580 = extract<55:48>(v12946)
  t581 = extract<47:40>(v12946)
  t582 = extract<39:32>(v12946)
  t583 = extract<31:24>(v12946)
  t584 = extract<23:16>(v12946)
  t585 = extract<15:8>(v12946)
  t586 = extract<63:56>(v13445)
  t587 = extract<55:48>(v13445)
  t588 = extract<47:40>(v13445)
  t589 = extract<39:32>(v13445)
  t590 = extract<31:24>(v13445)
  t591 = extract<23:16>(v13445)
  t592 = extract<15:8>(v13445)
  t593 = extract<63:56>(v13458)
  t594 = extract<55:48>(v13458)
  t595 = extract<47:40>(v13458)
  t596 = extract<39:32>(v13458)
  t597 = extract<31:24>(v13458)
  t598 = extract<23:16>(v13458)
  t599 = extract<15:8>(v13458)
  t600 = extract<63:56>(v13471)
  t601 = extract<55:48>(v13471)
  t602 = extract<47:40>(v13471)
  t603 = extract<39:32>(v13471)
  t604 = extract<31:24>(v13471)
  t605 = extract<23:16>(v13471)
  t606 = extract<15:8>(v13471)
  t607 = extract<63:56>(v13754)
  t608 = extract<55:48>(v13754)
  t609 = extract<47:40>(v13754)
  t610 = extract<39:32>(v13754)
  t611 = extract<31:24>(v13754)
  t612 = extract<23:16>(v13754)
  t613 = extract<15:8>(v13754)
  t614 = extract<63:56>(v13773)
  t615 = extract<55:48>(v13773)
  t616 = extract<47:40>(v13773)
  t617 = extract<39:32>(v13773)
  t618 = extract<31:24>(v13773)
  t619 = extract<23:16>(v13773)
  t620 = extract<15:8>(v13773)
  t621 = extract<63:56>(v13861)
  t622 = extract<55:48>(v13861)
  t623 = extract<47:40>(v13861)
  t624 = extract<39:32>(v13861)
  t625 = extract<31:24>(v13861)
  t626 = extract<23:16>(v13861)
  t627 = extract<15:8>(v13861)
  t628 = extract<63:56>(v14157)
  t629 = extract<55:48>(v14157)
  t630 = extract<47:40>(v14157)
  t631 = extract<39:32>(v14157)
  t632 = extract<31:24>(v14157)
  t633 = extract<23:16>(v14157)
  t634 = extract<15:8>(v14157)
  t635 = extract<63:56>(v14274)
  t636 = extract<55:48>(v14274)
  t637 = extract<47:40>(v14274)
  t638 = extract<39:32>(v14274)
  t639 = extract<31:24>(v14274)
  t640 = extract<23:16>(v14274)
  t641 = extract<15:8>(v14274)
  t642 = extract<63:56>(v14315)
  t643 = extract<55:48>(v14315)
  t644 = extract<47:40>(v14315)
  t645 = extract<39:32>(v14315)
  t646 = extract<31:24>(v14315)
  t647 = extract<23:16>(v14315)
  t648 = extract<15:8>(v14315)
  t649 = extract<7:0>(v14590)
  t650 = (0x2 * extract<7:0>(v14590))
  t651 = (0x3 * extract<7:0>(v14590))
  t652 = (0x4 * extract<7:0>(v14590))
  t653 = (0x5 * extract<7:0>(v14590))
  t654 = (0x6 * extract<7:0>(v14590))
  t655 = (0x7 * extract<7:0>(v14590))
  t656 = (0x8 * extract<7:0>(v14590))
  t657 = (0x9 * extract<7:0>(v14590))
  t658 = (0xa * extract<7:0>(v14590))
  t659 = (0xb * extract<7:0>(v14590))
  t660 = (0xc * extract<7:0>(v14590))
  t661 = (0xd * extract<7:0>(v14590))
  t662 = (0xe * extract<7:0>(v14590))
  t663 = (0xf * extract<7:0>(v14590))
  t664 = (0x10 * extract<7:0>(v14590))
  t665 = (0x11 * extract<7:0>(v14590))
  t666 = (0x12 * extract<7:0>(v14590))
  t667 = (0x13 * extract<7:0>(v14590))
  t668 = (0x14 * extract<7:0>(v14590))
  t669 = (0x15 * extract<7:0>(v14590))
  t670 = (0x16 * extract<7:0>(v14590))
  t671 = (0x17 * extract<7:0>(v14590))
  t672 = (0x18 * extract<7:0>(v14590))
  t673 = (0x19 * extract<7:0>(v14590))
  t674 = (0x1a * extract<7:0>(v14590))
  t675 = (0x1b * extract<7:0>(v14590))
  t676 = (0x1c * extract<7:0>(v14590))
  t677 = (0x1d * extract<7:0>(v14590))
  t678 = (0x1e * extract<7:0>(v14590))
  t679 = (0x1f * extract<7:0>(v14590))
  t680 = (0x20 * extract<7:0>(v14590))
  t681 = (0x21 * extract<7:0>(v14590))
  t682 = (0x22 * extract<7:0>(v14590))
  t683 = (0x23 * extract<7:0>(v14590))
  t684 = (0x24 * extract<7:0>(v14590))
  t685 = (0x25 * extract<7:0>(v14590))
  t686 = (0x26 * extract<7:0>(v14590))
  t687 = (0x27 * extract<7:0>(v14590))
  t688 = (0x28 * extract<7:0>(v14590))
  t689 = (0x29 * extract<7:0>(v14590))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a1bf4a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425b7c56: mov rbp, rsp
    rbp = v2809;

    // 0x1425b7c60: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1425b7c68: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x1425b7c77: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x1425b7ca7: mov rsi, rcx
    rsi = v2898;

    // 0x1425b7caa: mov rdi, rcx
    rdi = v2898;

    // 0x1425b7cad: xor rsi, rdx
    rsi = v2906;

    // 0x1425b7cb4: mov rcx, rsi
    rcx = v2919;

    // 0x1425b7cbb: mov rax, rsi
    rax = v2919;

    // 0x1425b7cc5: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x1425b7cde: mov rsi, rdi
    rsi = v2910;

    // 0x1425b7ce1: mov r8, rdi
    r8 = v2910;

    // 0x1425b7ce4: xor rsi, rdx
    rsi = v2961;

    // 0x1425b7ceb: mov rcx, rsi
    rcx = v2974;

    // 0x1425b7cf2: mov rdi, rsi
    rdi = v2974;

    // 0x1425b7d06: mov r9, rdi
    r9 = v3010;

    // 0x1425b7d20: mov rsi, r8
    rsi = v2965;

    // 0x1425b7d23: mov r11, r8
    r11 = v2965;

    // 0x1425b7d2d: xor rsi, rax
    rsi = v3032;

    // 0x1425b7d34: mov rcx, rsi
    rcx = v3056;

    // 0x1425b7d3b: mov r8, rsi
    r8 = v3056;

    // 0x1425b7d69: mov rbx, r9
    rbx = v3021;

    // 0x1425b7d82: or rcx, rdi
    rcx = v3025;

    // 0x1425b7d96: mov r8, r11
    r8 = v3036;

    // 0x1425b7d99: xor r8, rdi
    r8 = v3171;

    // 0x1425b7da0: mov rcx, r8
    rcx = v3182;

    // 0x1425b7da7: mov r9, r8
    r9 = v3182;

    // 0x1425b7de5: imul rdi, rcx
    rdi = v3273;

    // 0x1425b7df5: mov r9, r14
    r9 = v2948;

    // 0x1425b7e39: mov rax, r8
    rax = v3347;

    // 0x1425b7e3c: or rax, rsi
    rax = v3298;

    // 0x1425b7e4d: mov r14, r13
    r14 = v2831;

    // 0x1425b7e50: xor r14, rbx
    r14 = v3395;

    // 0x1425b7e57: mov rcx, r14
    rcx = v3406;

    // 0x1425b7e5e: mov r11, r14
    r11 = v3406;

    // 0x1425b7e68: imul r10, rax
    r10 = v3359;

    // 0x1425b7e80: mov r14, r13
    r14 = v2831;

    // 0x1425b7e83: xor r14, r10
    r14 = v3458;

    // 0x1425b7e8a: mov rcx, r14
    rcx = v3469;

    // 0x1425b7e91: mov rbx, r14
    rbx = v3469;

    // 0x1425b7eaf: mov r15, r13
    r15 = v2831;

    // 0x1425b7eb2: xor r15, r14
    r15 = v3516;

    // 0x1425b7eb9: mov rcx, r15
    rcx = v3527;

    // 0x1425b7ec0: mov r10, r15
    r10 = v3527;

    // 0x1425b7eef: mov r14, r13
    r14 = v2831;

    // 0x1425b7ef2: xor r14, rbx
    r14 = v3594;

    // 0x1425b7ef9: mov rcx, r14
    rcx = v3605;

    // 0x1425b7f00: mov r15, r14
    r15 = v3605;

    // 0x1425b7f32: mov r15, rax
    r15 = v3674;

    // 0x1425b7f46: mov rbx, r13
    rbx = v2831;

    // 0x1425b7f49: xor rbx, r11
    rbx = v3694;

    // 0x1425b7f50: mov rcx, rbx
    rcx = v3705;

    // 0x1425b7f57: mov r10, rbx
    r10 = v3705;

    // 0x1425b7f6e: mov r14, r13
    r14 = v2831;

    // 0x1425b7f71: xor r14, rbx
    r14 = v3741;

    // 0x1425b7f78: mov rcx, r14
    rcx = v3752;

    // 0x1425b7f7f: mov rax, r14
    rax = v3752;

    // 0x1425b7fa1: mov rbx, r13
    rbx = v2831;

    // 0x1425b7fa8: xor rbx, r11
    rbx = v3803;

    // 0x1425b7faf: mov rcx, rbx
    rcx = v3825;

    // 0x1425b7fb6: mov r14, rbx
    r14 = v3825;

    // 0x1425b7ff8: xor r13, r11
    r13 = v3908;

    // 0x1425b7fff: mov rcx, r13
    rcx = v3917;

    // 0x1425b8006: mov r14, r13
    r14 = v3917;

    // 0x1425b803d: mov rdx, rax
    rdx = v4004;

    // 0x1425b8058: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1425b8078: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1425b807d: add rcx, rax
    rcx = t1;

    // 0x1425b808e: or r8, rax
    r8 = v4116;

    // 0x1425b8098: mov rcx, rdx
    rcx = v4011;

    // 0x1425b809b: or rcx, r8
    rcx = v4129;

    // 0x1425b809e: mov r10, qword ptr [rbp - 0x58]
    r10 = v3636;

    // 0x1425b80b1: mov rax, qword ptr [rbp - 0x60]
    rax = v3231;

    // 0x1425b80b5: or rax, qword ptr [rbp - 0x20]
    rax = v3151;

    // 0x1425b80c0: or r10, rcx
    r10 = v4149;

    // 0x1425b80cd: imul rcx, r10
    rcx = v4213;

    // 0x1425b80e5: imul rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1425b80f5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425b8100: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425b810c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1425b8118: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1425b8120: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1425b813e: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1425b814d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1425b815c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1425b81af: mov r15, qword ptr [rbp - 0x18]
    r15 = v3253;

    // 0x1425b81b3: imul r8, r15
    r8 = v4406;

    // 0x1425b81c7: mov r12, qword ptr [rbp - 0x38]
    r12 = v3377;

    // 0x1425b81cb: imul rdi, r12
    rdi = v4424;

    // 0x1425b8205: imul r8, r15
    r8 = v4488;

    // 0x1425b8212: imul rdi, r12
    rdi = v4502;

    // 0x1425b8249: imul r8, r15
    r8 = v4564;

    // 0x1425b8256: imul rdi, r12
    rdi = v4578;

    // 0x1425b8290: imul r8, r15
    r8 = v4640;

    // 0x1425b829d: imul rdi, r12
    rdi = v4654;

    // 0x1425b82c6: mov rdx, rax
    rdx = v4404;

    // 0x1425b82dd: imul r10, r15
    r10 = v4726;

    // 0x1425b8318: imul r8, r12
    r8 = v4779;

    // 0x1425b8331: imul r14, r15
    r14 = v4751;

    // 0x1425b833b: imul rbx, r12
    rbx = v4834;

    // 0x1425b8375: imul r10, r15
    r10 = v4896;

    // 0x1425b8379: mov rbx, r15
    rbx = v4408;

    // 0x1425b8388: imul r8, r12
    r8 = v4912;

    // 0x1425b83ea: imul r8, rbx
    r8 = v5021;

    // 0x1425b83fe: imul rsi, r12
    rsi = v5046;

    // 0x1425b8423: imul r10, rbx
    r10 = v5112;

    // 0x1425b8433: imul rsi, r12
    rsi = v5126;

    // 0x1425b843a: mov rax, qword ptr [rbp - 0x20]
    rax = v4532;

    // 0x1425b8440: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4456;

    // 0x1425b8526: mov r10, r9
    r10 = v3288;

    // 0x1425b8539: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4708;

    // 0x1425b8544: mov r8, qword ptr [rbp - 0x18]
    r8 = v3253;

    // 0x1425b8548: imul rdx, r8
    rdx = v5498;

    // 0x1425b8552: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4294;

    // 0x1425b855c: mov r9, qword ptr [rbp - 0x38]
    r9 = v3377;

    // 0x1425b8560: imul rcx, r9
    rcx = v5514;

    // 0x1425b8582: mov r12, r10
    r12 = v5477;

    // 0x1425b859d: imul rcx, r8
    rcx = v5590;

    // 0x1425b85a1: mov r10, r8
    r10 = v5500;

    // 0x1425b85b0: imul rax, r9
    rax = v5606;

    // 0x1425b85c1: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4608;

    // 0x1425b862f: imul rcx, r10
    rcx = v5814;

    // 0x1425b863f: imul rax, r9
    rax = v5828;

    // 0x1425b864d: mov rax, qword ptr [rbp - 0xf0]
    rax = v4684;

    // 0x1425b8657: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4372;

    // 0x1425b8665: mov rdx, rax
    rdx = v5875;

    // 0x1425b86c9: mov r8, rcx
    r8 = v6040;

    // 0x1425b86ef: mov r10, r8
    r10 = v6112;

    // 0x1425b86fc: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5477;

    // 0x1425b8713: mov rbx, r13
    rbx = v5496;

    // 0x1425b871d: mov r13, qword ptr [rbp - 0x18]
    r13 = v3253;

    // 0x1425b8721: imul rcx, r13
    rcx = v6145;

    // 0x1425b8728: imul rax, r9
    rax = v6161;

    // 0x1425b872c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4294;

    // 0x1425b8740: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4864;

    // 0x1425b87de: mov r10, r11
    r10 = v6124;

    // 0x1425b87e5: mov r9, rsi
    r9 = v6435;

    // 0x1425b87ec: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4296;

    // 0x1425b87f3: mov rax, rcx
    rax = v6450;

    // 0x1425b87f6: sub rax, rdi
    rax = t2;

    // 0x1425b87f9: mov r11, rdi
    r11 = v6173;

    // 0x1425b87fc: sub rax, rdx
    rax = t3;

    // 0x1425b8809: add rsi, rax
    rsi = t4;

    // 0x1425b8813: sub r8, rcx
    r8 = t5;

    // 0x1425b8829: imul r8, rax
    r8 = v6484;

    // 0x1425b882d: add rsi, r8
    rsi = t6;

    // 0x1425b883d: mov rdi, rbx
    rdi = v6143;

    // 0x1425b8850: imul rsi, r9
    rsi = v6530;

    // 0x1425b8854: add rsi, rdx
    rsi = t7;

    // 0x1425b8857: sub rax, rsi
    rax = t8;

    // 0x1425b8864: add rdx, rax
    rdx = t9;

    // 0x1425b8867: imul rcx, r13
    rcx = v6559;

    // 0x1425b886b: add rdx, rcx
    rdx = t10;

    // 0x1425b886e: imul rdx, qword ptr [rbp - 8]
    rdx = v6601;

    // 0x1425b8880: sub rax, rsi
    rax = t11;

    // 0x1425b8883: sub rax, rdx
    rax = t12;

    // 0x1425b8890: add rcx, rax
    rcx = t13;

    // 0x1425b8893: add rsi, r11
    rsi = t14;

    // 0x1425b8896: add rsi, rdx
    rsi = t15;

    // 0x1425b8899: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6640;

    // 0x1425b889e: add rsi, rcx
    rsi = t16;

    // 0x1425b88ad: mov r14, qword ptr [rbp - 0x10]
    r14 = v2831;

    // 0x1425b88b1: mov r8, r14
    r8 = v6689;

    // 0x1425b88c5: mov rdi, rdx
    rdi = v6714;

    // 0x1425b88d7: add rdi, rax
    rdi = v6727;

    // 0x1425b88e1: mov rcx, r10
    rcx = v6750;

    // 0x1425b88e8: add rcx, rdi
    rcx = v6742;

    // 0x1425b88f8: mov r11, rcx
    r11 = v6763;

    // 0x1425b8925: mov r15, r11
    r15 = v6782;

    // 0x1425b896d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2831;

    // 0x1425b8a0d: mov r11, qword ptr [rbp - 0x10]
    r11 = v2831;

    // 0x1425b8a11: mov rcx, r11
    rcx = v7234;

    // 0x1425b8a14: mov rax, qword ptr [rbp - 0x1e0]
    rax = v2833;

    // 0x1425b8a25: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6508;

    // 0x1425b8a2c: imul rdx, rcx
    rdx = v7240;

    // 0x1425b8a3a: mov rax, rdx
    rax = v7265;

    // 0x1425b8a44: mov rcx, rax
    rcx = v7286;

    // 0x1425b8a47: imul rcx, qword ptr [rbp - 0x28]
    rcx = v7305;

    // 0x1425b8a60: mov r8, r9
    r8 = v7227;

    // 0x1425b8a6a: mov r12, rcx
    r12 = v7307;

    // 0x1425b8a86: mov r13, r11
    r13 = v7234;

    // 0x1425b8ab3: add r14, rax
    r14 = v7419;

    // 0x1425b8ac8: add rsi, r14
    rsi = v7434;

    // 0x1425b8acd: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4296;

    // 0x1425b8ad8: lea r15d, [rsi + rcx]
    r15 = t17;

    // 0x1425b8adc: mov edx, r15d
    rdx = t17;

    // 0x1425b8adf: sub r15d, eax
    r15 = t17;

    // 0x1425b8af9: mov rax, rcx
    rax = v7474;

    // 0x1425b8afc: mov rdi, rcx
    rdi = v7474;

    // 0x1425b8aff: shr rax, 0x1b
    rax = t18;

    // 0x1425b8b05: mov rbx, rsi
    rbx = v7464;

    // 0x1425b8b0e: imul r10, qword ptr [rbp - 8]
    r10 = v7364;

    // 0x1425b8b1e: add rax, r10
    rax = v7560;

    // 0x1425b8b31: and edx, r8d
    rdx = t19;

    // 0x1425b8b34: and r15d, r8d
    r15 = t20;

    // 0x1425b8b37: mov rax, rdi
    rax = v7533;

    // 0x1425b8b3a: mov r10, rdi
    r10 = v7533;

    // 0x1425b8b3d: shr rax, 0x1c
    rax = t21;

    // 0x1425b8b4b: add ebx, eax
    rbx = t22;

    // 0x1425b8b51: seta dil
    rdi = t23;

    // 0x1425b8b5d: add ebx, edi
    rbx = t24;

    // 0x1425b8b5f: mov edx, ebx
    rdx = t24;

    // 0x1425b8b61: sub ebx, esi
    rbx = t24;

    // 0x1425b8b63: sub ebx, ecx
    rbx = t24;

    // 0x1425b8b65: mov r14d, ebx
    r14 = t24;

    // 0x1425b8b68: shl rbx, 0x1c
    rbx = t25;

    // 0x1425b8b6c: or r15, rbx
    r15 = t26;

    // 0x1425b8b6f: and edx, r8d
    rdx = t27;

    // 0x1425b8b72: and r14d, r8d
    r14 = t28;

    // 0x1425b8b75: mov rbx, r10
    rbx = v7623;

    // 0x1425b8b78: mov r8, r10
    r8 = v7623;

    // 0x1425b8b7b: shr rbx, 0x38
    rbx = t29;

    // 0x1425b8b89: seta r12b
    r12 = t30;

    // 0x1425b8b8d: add eax, edi
    rax = t31;

    // 0x1425b8b94: sete bl
    rbx = t32;

    // 0x1425b8ba0: mov r13, qword ptr [rbp - 0x10]
    r13 = v2831;

    // 0x1425b8ba4: mov r10, r13
    r10 = v7817;

    // 0x1425b8bbf: mov rax, qword ptr [rbp - 0x98]
    rax = v7397;

    // 0x1425b8bcd: mov r10, rax
    r10 = v7861;

    // 0x1425b8bd0: mov rax, qword ptr [rbp - 0xa0]
    rax = v7442;

    // 0x1425b8bde: mov r11, rax
    r11 = v7880;

    // 0x1425b8be1: and dil, bl
    rdi = t33;

    // 0x1425b8be4: or dil, r12b
    rdi = t34;

    // 0x1425b8be7: mov r10, r9
    r10 = v7524;

    // 0x1425b8bf0: mov r12, qword ptr [rbp - 0x100]
    r12 = v7506;

    // 0x1425b8c1a: mov r11, r8
    r11 = v7752;

    // 0x1425b8c1d: shr r11, 0x37
    r11 = t35;

    // 0x1425b8c2a: seta dl
    rdx = t36;

    // 0x1425b8c41: add r10b, byte ptr [rbp - 0x90]
    r10 = t37;

    // 0x1425b8c48: add r10b, al
    r10 = t37;

    // 0x1425b8c4b: add r10b, dil
    r10 = t38;

    // 0x1425b8c4e: sub r10b, cl
    r10 = t38;

    // 0x1425b8c51: movzx eax, r10b
    rax = t39;

    // 0x1425b8c55: shl rax, 0x38
    rax = t40;

    // 0x1425b8c63: and r15, rcx
    r15 = t41;

    // 0x1425b8c66: or r15, rax
    r15 = t42;

    // 0x1425b8c69: sub r15, qword ptr [rbp - 0x38]
    r15 = t43;

    // 0x1425b8c74: sub r15, qword ptr [rbp - 0xb0]
    r15 = t44;

    // 0x1425b8c7b: sub r15, qword ptr [rbp - 0x120]
    r15 = t45;

    // 0x1425b8c82: imul r15, qword ptr [rbp - 0x30]
    r15 = v8154;

    // 0x1425b8c87: add r15, qword ptr [rbp - 0xc8]
    r15 = t46;

    // 0x1425b8c9f: mov rsi, r13
    rsi = v7817;

    // 0x1425b8ca2: xor rsi, rax
    rsi = v8185;

    // 0x1425b8ca9: mov rcx, rsi
    rcx = v8196;

    // 0x1425b8cb0: mov rdx, rsi
    rdx = v8196;

    // 0x1425b8cc4: mov r8, r13
    r8 = v7817;

    // 0x1425b8cc7: xor r8, rdi
    r8 = v8225;

    // 0x1425b8cce: mov rcx, r8
    rcx = v8236;

    // 0x1425b8cd5: mov r9, r8
    r9 = v8236;

    // 0x1425b8cdc: shr r9, cl
    r9 = v8251;

    // 0x1425b8d07: mov rdi, r13
    rdi = v7817;

    // 0x1425b8d0a: xor rdi, rsi
    rdi = v8304;

    // 0x1425b8d11: mov rcx, rdi
    rcx = v8315;

    // 0x1425b8d18: mov r8, rdi
    r8 = v8315;

    // 0x1425b8d43: mov r8, r13
    r8 = v7817;

    // 0x1425b8d46: xor r8, rsi
    r8 = v8371;

    // 0x1425b8d4d: mov rcx, r8
    rcx = v8382;

    // 0x1425b8d54: mov r9, r8
    r9 = v8382;

    // 0x1425b8d88: mov r8, r13
    r8 = v7817;

    // 0x1425b8d8b: xor r8, rdi
    r8 = v8454;

    // 0x1425b8d92: mov rcx, r8
    rcx = v8465;

    // 0x1425b8d99: mov r9, r8
    r9 = v8465;

    // 0x1425b8dc4: mov r11, rcx
    r11 = v8526;

    // 0x1425b8dd1: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4335;

    // 0x1425b8dd8: mov rdi, rbx
    rdi = v8537;

    // 0x1425b8ddb: xor rdi, rsi
    rdi = t47;

    // 0x1425b8dde: imul rdi, rsi
    rdi = t48;

    // 0x1425b8de2: mov rcx, rdi
    rcx = v8548;

    // 0x1425b8de5: shr rcx, 0x3c
    rcx = t49;

    // 0x1425b8de9: mov rdx, rdi
    rdx = v8548;

    // 0x1425b8dec: shr rdx, 0x20
    rdx = t50;

    // 0x1425b8df0: shr rdx, cl
    rdx = t51;

    // 0x1425b8dfd: mov r9, rbx
    r9 = v8537;

    // 0x1425b8e00: xor r9, r8
    r9 = t52;

    // 0x1425b8e03: imul r9, r8
    r9 = t53;

    // 0x1425b8e07: mov rcx, r9
    rcx = v8588;

    // 0x1425b8e0a: shr rcx, 0x3c
    rcx = t54;

    // 0x1425b8e0e: mov r10, r9
    r10 = v8588;

    // 0x1425b8e11: shr r10, 0x20
    r10 = t55;

    // 0x1425b8e15: shr r10, cl
    r10 = t56;

    // 0x1425b8e18: xor rdx, rdi
    rdx = t57;

    // 0x1425b8e1b: imul rdx, rsi
    rdx = t58;

    // 0x1425b8e1f: xor r10, r9
    r10 = t59;

    // 0x1425b8e22: imul r10, r8
    r10 = t60;

    // 0x1425b8e26: xor r10, rdx
    r10 = t61;

    // 0x1425b8e33: xor rsi, r10
    rsi = t62;

    // 0x1425b8e40: mov r8, rbx
    r8 = v8537;

    // 0x1425b8e43: xor r8, rdi
    r8 = t63;

    // 0x1425b8e46: imul r8, rdi
    r8 = t64;

    // 0x1425b8e4a: mov rcx, r8
    rcx = v8666;

    // 0x1425b8e4d: shr rcx, 0x3c
    rcx = t65;

    // 0x1425b8e51: mov r9, r8
    r9 = v8666;

    // 0x1425b8e54: shr r9, 0x20
    r9 = t66;

    // 0x1425b8e58: shr r9, cl
    r9 = t67;

    // 0x1425b8e5b: xor r9, r8
    r9 = t68;

    // 0x1425b8e5e: imul r9, rdi
    r9 = t69;

    // 0x1425b8e62: xor r9, rdx
    r9 = t70;

    // 0x1425b8e6f: xor rdi, r9
    rdi = t71;

    // 0x1425b8e72: or rdi, rsi
    rdi = t72;

    // 0x1425b8e7f: mov r9, rbx
    r9 = v8537;

    // 0x1425b8e82: xor r9, rsi
    r9 = t73;

    // 0x1425b8e85: imul r9, rsi
    r9 = t74;

    // 0x1425b8e89: mov rcx, r9
    rcx = v8740;

    // 0x1425b8e8c: shr rcx, 0x3c
    rcx = t75;

    // 0x1425b8e90: mov r8, r9
    r8 = v8740;

    // 0x1425b8e93: shr r8, 0x20
    r8 = t76;

    // 0x1425b8e97: shr r8, cl
    r8 = t77;

    // 0x1425b8e9a: xor r8, r9
    r8 = t78;

    // 0x1425b8e9d: imul r8, rsi
    r8 = t79;

    // 0x1425b8ea1: xor r8, rdx
    r8 = t80;

    // 0x1425b8eae: xor rcx, r8
    rcx = t81;

    // 0x1425b8eb5: mov r14, r11
    r14 = v8533;

    // 0x1425b8ebf: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5477;

    // 0x1425b8ec9: mov r9, qword ptr [rbp - 0x28]
    r9 = v6435;

    // 0x1425b8ee1: sub rsi, rax
    rsi = v8837;

    // 0x1425b8ee4: imul rsi, r8
    rsi = v8839;

    // 0x1425b8ee8: or rcx, rdi
    rcx = t82;

    // 0x1425b8ef0: sete cl
    rcx = t83;

    // 0x1425b8ef3: or ecx, dword ptr [rbp - 0x70]
    rcx = t84;

    // 0x1425b8ef6: and ecx, r9d
    rcx = t85;

    // 0x1425b8efd: add rsi, rax
    rsi = v8847;

    // 0x1425b8f00: mov r9, qword ptr [rbp - 0x58]
    r9 = v3636;

    // 0x1425b8f15: imul rax, rcx
    rax = t86;

    // 0x1425b8f19: mov r11, qword ptr [rbp - 8]
    r11 = v3317;

    // 0x1425b8f22: lea r8, [rsi + rax]
    r8 = t87;

    // 0x1425b8f26: mov rdi, r8
    rdi = v8931;

    // 0x1425b8f29: neg rdi
    rdi = t88;

    // 0x1425b8f36: sub rdx, r8
    rdx = t89;

    // 0x1425b8f43: imul rdx, rcx
    rdx = v8945;

    // 0x1425b8f5d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2965;

    // 0x1425b8f64: xor r10, r9
    r10 = v8986;

    // 0x1425b8f6b: mov rcx, r10
    rcx = v8997;

    // 0x1425b8f72: mov r15, r10
    r15 = v8997;

    // 0x1425b8f9e: mov rcx, r15
    rcx = v9062;

    // 0x1425b8fa1: sub rcx, r8
    rcx = t90;

    // 0x1425b8fa4: sub rcx, rdx
    rcx = t91;

    // 0x1425b8fb1: add r10, rcx
    r10 = t92;

    // 0x1425b8fb4: imul r10, rbx
    r10 = v9100;

    // 0x1425b8fb8: lea r8, [rdx + r10]
    r8 = t93;

    // 0x1425b8fbc: sub rdi, r8
    rdi = t94;

    // 0x1425b8fc9: add r9, rdi
    r9 = t95;

    // 0x1425b8fd6: mov r11, r13
    r11 = v7817;

    // 0x1425b8fd9: xor r11, rdi
    r11 = v9132;

    // 0x1425b8fe0: mov rcx, r11
    rcx = v9143;

    // 0x1425b8fe7: mov rbx, r11
    rbx = v9143;

    // 0x1425b9002: sub rbx, rax
    rbx = t96;

    // 0x1425b9005: sub rbx, rdx
    rbx = t97;

    // 0x1425b9008: sub rbx, r10
    rbx = t98;

    // 0x1425b900b: imul r9, qword ptr [rbp - 0x1c0]
    r9 = v9124;

    // 0x1425b9013: sub rbx, r9
    rbx = t99;

    // 0x1425b9020: add rcx, rbx
    rcx = t100;

    // 0x1425b902a: add rsi, rax
    rsi = t101;

    // 0x1425b902d: add rsi, r8
    rsi = t102;

    // 0x1425b9030: add rsi, r9
    rsi = t103;

    // 0x1425b903d: add rax, rsi
    rax = t104;

    // 0x1425b9048: add rax, rcx
    rax = v9278;

    // 0x1425b9052: mov r10, qword ptr [rbp - 0x198]
    r10 = v4348;

    // 0x1425b9059: mov eax, r10d
    rax = t105;

    // 0x1425b905c: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v2846;

    // 0x1425b9063: sub eax, ecx
    rax = t106;

    // 0x1425b9065: mov r11, qword ptr [rbp - 0x188]
    r11 = v6508;

    // 0x1425b906c: imul eax, r11d
    rax = t106;

    // 0x1425b9070: lea edx, [rax + rcx]
    rdx = t107;

    // 0x1425b9073: mov r8, rcx
    r8 = v9314;

    // 0x1425b9076: mov esi, edx
    rsi = t107;

    // 0x1425b9078: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4281;

    // 0x1425b907f: or esi, ecx
    rsi = t108;

    // 0x1425b9081: lea edi, [rcx + rdx*2]
    rdi = t109;

    // 0x1425b9084: sub edi, esi
    rdi = t110;

    // 0x1425b9086: add edx, ecx
    rdx = t111;

    // 0x1425b9088: mov r12, rcx
    r12 = v9338;

    // 0x1425b908b: mov ecx, edx
    rcx = t111;

    // 0x1425b908d: sub edx, esi
    rdx = t112;

    // 0x1425b908f: mov rsi, r8
    rsi = v9334;

    // 0x1425b9092: lea r13d, [rax + r8]
    r13 = t113;

    // 0x1425b9096: inc r13d
    r13 = t114;

    // 0x1425b9099: mov r15d, edx
    r15 = t112;

    // 0x1425b909c: and edx, r13d
    rdx = t115;

    // 0x1425b909f: inc edi
    rdi = t116;

    // 0x1425b90a1: mov r9d, edi
    r9 = t116;

    // 0x1425b90a4: sub edi, edx
    rdi = t117;

    // 0x1425b90b0: mov rax, qword ptr [rbp - 0x78]
    rax = v4097;

    // 0x1425b90b4: add rax, rdx
    rax = t118;

    // 0x1425b90c8: mov r14d, r12d
    r14 = t119;

    // 0x1425b90cb: and r14d, ebx
    r14 = t120;

    // 0x1425b90ce: and ecx, ebx
    rcx = t121;

    // 0x1425b90d0: and r15d, ebx
    r15 = t122;

    // 0x1425b90d3: and r9d, ebx
    r9 = t123;

    // 0x1425b90d6: and edi, ebx
    rdi = t124;

    // 0x1425b90dc: mov r8, r12
    r8 = v9369;

    // 0x1425b90df: shr r8, 0x17
    r8 = t125;

    // 0x1425b90e3: mov edx, r8d
    rdx = t126;

    // 0x1425b90e6: and edx, ebx
    rdx = t127;

    // 0x1425b90eb: mov r12, r10
    r12 = v9309;

    // 0x1425b90ee: shr r12, 0x17
    r12 = t128;

    // 0x1425b90f2: sub r12d, esi
    r12 = t129;

    // 0x1425b90f5: imul r12d, r11d
    r12 = t129;

    // 0x1425b90f9: mov rdx, r11
    rdx = v9325;

    // 0x1425b90fc: lea r11d, [r12 + rsi]
    r11 = t130;

    // 0x1425b9100: mov r10d, r11d
    r10 = t130;

    // 0x1425b9103: or r10d, r8d
    r10 = t131;

    // 0x1425b910b: seta al
    rax = t132;

    // 0x1425b911a: seta r14b
    r14 = t133;

    // 0x1425b9122: add r11d, eax
    r11 = t134;

    // 0x1425b9125: add r8d, r11d
    r8 = t135;

    // 0x1425b9128: mov eax, r8d
    rax = t135;

    // 0x1425b912b: and eax, ebx
    rax = t136;

    // 0x1425b9133: sub r8d, r10d
    r8 = t137;

    // 0x1425b9136: sub r8d, r14d
    r8 = t138;

    // 0x1425b9139: mov eax, r8d
    rax = t138;

    // 0x1425b913c: and eax, ebx
    rax = t139;

    // 0x1425b9141: and r13d, ebx
    r13 = t140;

    // 0x1425b914e: seta r15b
    r15 = t141;

    // 0x1425b9156: adc r12d, esi
    r12 = t142;

    // 0x1425b9159: mov ecx, r12d
    rcx = t142;

    // 0x1425b915c: and ecx, 0x1ff
    rcx = t143;

    // 0x1425b9162: lea eax, [r8 + r15]
    rax = t144;

    // 0x1425b916d: add eax, ecx
    rax = t145;

    // 0x1425b916f: mov esi, eax
    rsi = t145;

    // 0x1425b9171: and esi, ebx
    rsi = t146;

    // 0x1425b9179: and r8d, ecx
    r8 = t147;

    // 0x1425b9181: seta sil
    rsi = t148;

    // 0x1425b9188: add r8d, esi
    r8 = t149;

    // 0x1425b918b: sub eax, r8d
    rax = t150;

    // 0x1425b918e: and ebx, eax
    rbx = t151;

    // 0x1425b9190: shl rax, 0x17
    rax = t152;

    // 0x1425b9194: or rdi, rax
    rdi = t153;

    // 0x1425b9197: mov rax, qword ptr [rbp - 0x1c8]
    rax = v2846;

    // 0x1425b91a2: mov r9, qword ptr [rbp - 0x198]
    r9 = v4348;

    // 0x1425b91a9: shr r9, 0x2e
    r9 = t154;

    // 0x1425b91ad: sub r9d, eax
    r9 = t155;

    // 0x1425b91b0: imul r9d, edx
    r9 = t155;

    // 0x1425b91b4: add r9d, eax
    r9 = t156;

    // 0x1425b91b7: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v4281;

    // 0x1425b91be: shr r13, 0x2e
    r13 = t157;

    // 0x1425b91c2: mov eax, r9d
    rax = t156;

    // 0x1425b91c5: or eax, r13d
    rax = t158;

    // 0x1425b91d0: mov r14d, dword ptr [rbp - 0xb8]
    r14 = t136;

    // 0x1425b91db: seta al
    rax = t159;

    // 0x1425b91e7: sete dl
    rdx = t160;

    // 0x1425b91ea: and edx, dword ptr [rbp - 0xc0]
    rdx = t161;

    // 0x1425b91f0: or edx, eax
    rdx = t162;

    // 0x1425b91fe: sete al
    rax = t163;

    // 0x1425b9201: and eax, r15d
    rax = t164;

    // 0x1425b9207: mov esi, dword ptr [rbp - 0xa8]
    rsi = t146;

    // 0x1425b920f: seta r11b
    r11 = t165;

    // 0x1425b9213: or r11d, eax
    r11 = t166;

    // 0x1425b921c: seta al
    rax = t167;

    // 0x1425b921f: mov r15d, dword ptr [rbp - 0x58]
    r15 = t168;

    // 0x1425b9223: add r10d, r15d
    r10 = t169;

    // 0x1425b9226: neg r10d
    r10 = t170;

    // 0x1425b9232: sete cl
    rcx = t171;

    // 0x1425b9235: and ecx, r15d
    rcx = t172;

    // 0x1425b9238: or ecx, eax
    rcx = t173;

    // 0x1425b923e: seta al
    rax = t174;

    // 0x1425b9246: sete bl
    rbx = t175;

    // 0x1425b9249: and ebx, dword ptr [rbp - 0x28]
    rbx = t176;

    // 0x1425b924c: or ebx, eax
    rbx = t177;

    // 0x1425b924e: add ecx, dword ptr [rbp - 0xb0]
    rcx = t178;

    // 0x1425b9254: add ecx, ebx
    rcx = t179;

    // 0x1425b9256: add r9d, r13d
    r9 = t180;

    // 0x1425b9259: add r9d, edx
    r9 = t181;

    // 0x1425b925c: add r9d, r11d
    r9 = t182;

    // 0x1425b925f: sub r9d, ecx
    r9 = t183;

    // 0x1425b926c: and rax, rdi
    rax = t184;

    // 0x1425b9279: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5477;

    // 0x1425b9283: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4076;

    // 0x1425b928a: mov r14, qword ptr [rbp - 0x18]
    r14 = v9447;

    // 0x1425b928e: sub rcx, r14
    rcx = v10228;

    // 0x1425b9291: add rcx, rax
    rcx = t185;

    // 0x1425b929e: add rcx, rax
    rcx = t186;

    // 0x1425b92a1: shl r9, 0x2e
    r9 = t187;

    // 0x1425b92a5: add rcx, r9
    rcx = t188;

    // 0x1425b92a8: mov r8, qword ptr [rbp - 0x128]
    r8 = v8819;

    // 0x1425b92af: imul rcx, r8
    rcx = v10273;

    // 0x1425b92b3: mov r10, qword ptr [rbp - 0x70]
    r10 = v8871;

    // 0x1425b92b7: mov rax, r10
    rax = v10287;

    // 0x1425b92ba: mov r9, qword ptr [rbp - 0x120]
    r9 = v8953;

    // 0x1425b92c1: or rax, r9
    rax = t189;

    // 0x1425b92c4: mov rbx, qword ptr [rbp - 0x118]
    rbx = v9033;

    // 0x1425b92cb: or rax, rbx
    rax = t190;

    // 0x1425b92ce: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9428;

    // 0x1425b92d2: sub rdi, r14
    rdi = v10309;

    // 0x1425b92d5: sub rdi, rcx
    rdi = t191;

    // 0x1425b92d8: imul rdi, rax
    rdi = t192;

    // 0x1425b92dc: sub rdx, r14
    rdx = v10230;

    // 0x1425b92df: sub rdx, rcx
    rdx = t193;

    // 0x1425b92e2: sub rdx, rdi
    rdx = t194;

    // 0x1425b92ef: add rax, rdx
    rax = t195;

    // 0x1425b92f2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4026;

    // 0x1425b92fd: add rdx, r14
    rdx = v10367;

    // 0x1425b9300: add rdx, rcx
    rdx = t196;

    // 0x1425b9303: add rdx, rdi
    rdx = t197;

    // 0x1425b9310: add r14, rdx
    r14 = t198;

    // 0x1425b9313: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4004;

    // 0x1425b931a: mov rdi, rcx
    rdi = v10409;

    // 0x1425b931d: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4116;

    // 0x1425b9324: or rdi, rdx
    rdi = v10413;

    // 0x1425b932e: imul rax, rdi
    rax = v10357;

    // 0x1425b9332: add r14, rax
    r14 = t199;

    // 0x1425b933c: shl r12d, 0x17
    r12 = t200;

    // 0x1425b9340: add r12d, dword ptr [rbp - 8]
    r12 = t201;

    // 0x1425b9349: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v4268;

    // 0x1425b9350: sub rdi, r12
    rdi = t202;

    // 0x1425b9359: or rax, rcx
    rax = v10409;

    // 0x1425b9363: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6403;

    // 0x1425b936a: or rcx, rdx
    rcx = v10413;

    // 0x1425b9370: or rcx, rax
    rcx = v10523;

    // 0x1425b9373: or rcx, r10
    rcx = t203;

    // 0x1425b9376: or rcx, rbx
    rcx = t204;

    // 0x1425b9380: mov rax, rdi
    rax = v10479;

    // 0x1425b9383: imul rax, rcx
    rax = t205;

    // 0x1425b9387: add rax, r12
    rax = t206;

    // 0x1425b93a7: mov rax, qword ptr [rbp - 0x10]
    rax = v2831;

    // 0x1425b93ab: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7227;

    // 0x1425b93ba: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7286;

    // 0x1425b93be: sub rcx, rax
    rcx = v10620;

    // 0x1425b93c1: imul rcx, r8
    rcx = v10622;

    // 0x1425b93c5: lea rsi, [rax + rdx]
    rsi = v10606;

    // 0x1425b93d3: add rcx, rax
    rcx = v10630;

    // 0x1425b93da: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4372;

    // 0x1425b93e1: mov rax, qword ptr [rbp - 0xe0]
    rax = v4864;

    // 0x1425b93f3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4817;

    // 0x1425b93f9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4532;

    // 0x1425b9408: mov r15, rsi
    r15 = v10688;

    // 0x1425b941a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4608;

    // 0x1425b943f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4456;

    // 0x1425b945b: mov rdi, r9
    rdi = v10822;

    // 0x1425b9494: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4684;

    // 0x1425b94ae: mov rdx, r12
    rdx = v10996;

    // 0x1425b94d7: mov r9, rcx
    r9 = v11078;

    // 0x1425b94da: mov r14, qword ptr [rbp - 0x38]
    r14 = v7227;

    // 0x1425b94e6: mov rax, qword ptr [rbp - 0x78]
    rax = v10589;

    // 0x1425b94ea: sub rax, r14
    rax = v11109;

    // 0x1425b9508: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4532;

    // 0x1425b9526: mov r13, qword ptr [rbp - 8]
    r13 = v10777;

    // 0x1425b9534: mov r13, qword ptr [rbp - 0x48]
    r13 = v10856;

    // 0x1425b9542: mov r13, qword ptr [rbp - 0x28]
    r13 = v10917;

    // 0x1425b9553: mov r13, qword ptr [rbp - 0x68]
    r13 = v10968;

    // 0x1425b9593: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4372;

    // 0x1425b95b3: mov rax, qword ptr [rbp - 0xe8]
    rax = v4608;

    // 0x1425b95c4: mov rax, qword ptr [rbp - 0xe0]
    rax = v4864;

    // 0x1425b95e4: mov rdi, rcx
    rdi = v11512;

    // 0x1425b95e7: mov r10, qword ptr [rbp - 0x60]
    r10 = v4817;

    // 0x1425b9602: mov r14, qword ptr [rbp - 0x30]
    r14 = v10694;

    // 0x1425b960c: mov r9, qword ptr [rbp - 8]
    r9 = v11200;

    // 0x1425b9639: mov r11, qword ptr [rbp - 0x48]
    r11 = v11232;

    // 0x1425b964e: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5634;

    // 0x1425b9655: mov r15, qword ptr [rbp - 0x160]
    r15 = v5777;

    // 0x1425b9660: mov rsi, r8
    rsi = v11410;

    // 0x1425b9678: mov rbx, rdi
    rbx = v11519;

    // 0x1425b9686: mov r10, r14
    r10 = v11573;

    // 0x1425b968d: mov rdi, rax
    rdi = v11623;

    // 0x1425b96b8: mov r14, qword ptr [rbp - 0x28]
    r14 = v11264;

    // 0x1425b96dc: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6059;

    // 0x1425b96e3: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6276;

    // 0x1425b96f8: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4456;

    // 0x1425b9703: mov rax, r11
    rax = v11658;

    // 0x1425b9709: mov r15, qword ptr [rbp - 0xa0]
    r15 = v11414;

    // 0x1425b9721: mov r11, rdi
    r11 = v11749;

    // 0x1425b975a: mov r13, qword ptr [rbp - 0x68]
    r13 = v11296;

    // 0x1425b9785: mov rdi, qword ptr [rbp - 0x170]
    rdi = v5856;

    // 0x1425b9796: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11523;

    // 0x1425b979c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11494;

    // 0x1425b97b7: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4864;

    // 0x1425b97cc: mov r11, qword ptr [rbp - 8]
    r11 = v11855;

    // 0x1425b9811: mov r14, qword ptr [rbp - 0x140]
    r14 = v11342;

    // 0x1425b9825: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11474;

    // 0x1425b982c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v11827;

    // 0x1425b983d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4608;

    // 0x1425b984b: mov r8, qword ptr [rbp - 0x48]
    r8 = v12066;

    // 0x1425b986a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v11454;

    // 0x1425b9871: mov r10, qword ptr [rbp - 0xd8]
    r10 = v12038;

    // 0x1425b98a0: mov rax, qword ptr [rbp - 0x110]
    rax = v11434;

    // 0x1425b98da: mov r8, rcx
    r8 = v12533;

    // 0x1425b98e6: mov r15, qword ptr [rbp - 0x148]
    r15 = v11360;

    // 0x1425b98fc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4684;

    // 0x1425b9943: mov r9, qword ptr [rbp - 0x58]
    r9 = v11392;

    // 0x1425b994e: mov rax, qword ptr [rbp - 0x180]
    rax = v6258;

    // 0x1425b9955: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6359;

    // 0x1425b9963: mov rcx, r15
    rcx = v12555;

    // 0x1425b99aa: mov rdx, qword ptr [rbp - 0x210]
    rdx = v11712;

    // 0x1425b99c1: mov r13, qword ptr [rbp - 0x250]
    r13 = v6191;

    // 0x1425b99d6: mov r8, qword ptr [rbp - 0x18]
    r8 = v11558;

    // 0x1425b99ea: mov rax, qword ptr [rbp - 0xa0]
    rax = v11414;

    // 0x1425b9a20: mov r13, qword ptr [rbp - 0x248]
    r13 = v6668;

    // 0x1425b9a27: mov r15, qword ptr [rbp - 0x228]
    r15 = v8166;

    // 0x1425b9a3a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11749;

    // 0x1425b9a4e: mov r15, qword ptr [rbp - 0x208]
    r15 = v11668;

    // 0x1425b9a89: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11474;

    // 0x1425b9a90: mov rax, qword ptr [rbp - 0xd0]
    rax = v11827;

    // 0x1425b9ac5: sete r13b
    r13 = t207;

    // 0x1425b9ac9: mov rax, qword ptr [rbp - 8]
    rax = v11855;

    // 0x1425b9ad7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v11454;

    // 0x1425b9ade: mov rax, qword ptr [rbp - 0xd8]
    rax = v12038;

    // 0x1425b9b06: seta r13b
    r13 = t208;

    // 0x1425b9b15: mov r15, qword ptr [rbp - 0x48]
    r15 = v12066;

    // 0x1425b9b2c: mov rax, qword ptr [rbp - 0x28]
    rax = v12273;

    // 0x1425b9b38: sete r13b
    r13 = t207;

    // 0x1425b9b42: mov r13, rax
    r13 = v13293;

    // 0x1425b9b7f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v12533;

    // 0x1425b9bbb: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v2673;

    // 0x1425b9bc2: mov rdi, qword ptr [rbp - 0x130]
    rdi = v9290;

    // 0x1425b9bcd: mov rdi, qword ptr [rbp - 0x218]
    rdi = v10437;

    // 0x1425b9bd9: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v10568;

    // 0x1425b9c15: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12812;

    // 0x1425b9c2c: or rdi, rax
    rdi = v13577;

    // 0x1425b9c3d: mov rcx, qword ptr [rbp - 0x290]
    rcx = v2876;

    // 0x1425b9c44: imul rcx, qword ptr [rbp - 0x240]
    rcx = v7240;

    // 0x1425b9c53: mov rdx, rcx
    rdx = v13636;

    // 0x1425b9c64: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11090;

    // 0x1425b9c68: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11119;

    // 0x1425b9c6c: add rdx, rsi
    rdx = v13654;

    // 0x1425b9c6f: sub rax, rdx
    rax = v13626;

    // 0x1425b9c72: sub rcx, rdx
    rcx = v13648;

    // 0x1425b9c75: mov rdx, qword ptr [rbp - 0x238]
    rdx = v8127;

    // 0x1425b9c7c: sub rdx, qword ptr [rbp - 0x80]
    rdx = t209;

    // 0x1425b9c80: sub rdx, rsi
    rdx = v13682;

    // 0x1425b9c83: mov r15, qword ptr [rbp - 0x120]
    r15 = v8953;

    // 0x1425b9c8a: imul rax, r15
    rax = v13664;

    // 0x1425b9c91: mov r14, qword ptr [rbp - 0x118]
    r14 = v9033;

    // 0x1425b9c98: imul rcx, r14
    rcx = v13704;

    // 0x1425b9c9c: sub rdx, rcx
    rdx = t210;

    // 0x1425b9c9f: sub rdx, rax
    rdx = t211;

    // 0x1425b9ca2: add rax, qword ptr [rbp - 0xb8]
    rax = v13700;

    // 0x1425b9cac: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v13726;

    // 0x1425b9cb4: add rax, rdx
    rax = v13750;

    // 0x1425b9cbf: mov rax, qword ptr [rbp - 0x270]
    rax = v4240;

    // 0x1425b9cce: mov rcx, qword ptr [rbp - 0x268]
    rcx = v4309;

    // 0x1425b9ce9: mov rcx, qword ptr [rbp - 0x220]
    rcx = v10496;

    // 0x1425b9cf0: or rcx, qword ptr [rbp - 0x280]
    rcx = v4129;

    // 0x1425b9cfa: imul rcx, rax
    rcx = v13798;

    // 0x1425b9d0d: mov rax, qword ptr [rbp - 0x278]
    rax = v4322;

    // 0x1425b9d14: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4296;

    // 0x1425b9d1b: sub rax, rcx
    rax = t212;

    // 0x1425b9d1e: imul rax, qword ptr [rbp - 0x190]
    rax = t213;

    // 0x1425b9d26: add rax, rcx
    rax = t214;

    // 0x1425b9d31: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4348;

    // 0x1425b9d38: mov r8, rcx
    r8 = v13880;

    // 0x1425b9d3b: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v2846;

    // 0x1425b9d42: sub rcx, rdi
    rcx = t215;

    // 0x1425b9d45: imul rcx, qword ptr [rbp - 0x188]
    rcx = v13886;

    // 0x1425b9d4d: mov rax, rcx
    rax = v13894;

    // 0x1425b9d50: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v4281;

    // 0x1425b9d57: sub r8, r9
    r8 = t216;

    // 0x1425b9d64: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8533;

    // 0x1425b9d81: add r9, rsi
    r9 = v13900;

    // 0x1425b9d84: sub rdi, r9
    rdi = t217;

    // 0x1425b9d87: add rdi, rax
    rdi = t218;

    // 0x1425b9d8a: mov r11, qword ptr [rbp - 0x128]
    r11 = v8819;

    // 0x1425b9d91: imul rdi, r11
    rdi = v13944;

    // 0x1425b9d95: add r9, rdi
    r9 = t219;

    // 0x1425b9d98: mov rax, r9
    rax = v13958;

    // 0x1425b9d9b: add rdi, rsi
    rdi = v13954;

    // 0x1425b9d9e: sub r8, rdi
    r8 = t220;

    // 0x1425b9db2: mov rsi, qword ptr [rbp - 0x288]
    rsi = v4057;

    // 0x1425b9db9: mov r10, rsi
    r10 = v13993;

    // 0x1425b9dbc: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v4255;

    // 0x1425b9ddd: add rsi, rdx
    rsi = v14017;

    // 0x1425b9de0: imul rsi, r11
    rsi = v14019;

    // 0x1425b9df8: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8871;

    // 0x1425b9dfc: imul r11, rbx
    r11 = t221;

    // 0x1425b9e00: imul rdi, rbx
    rdi = t222;

    // 0x1425b9e14: imul r13, rbx
    r13 = t223;

    // 0x1425b9e18: imul rbx, r8
    rbx = t224;

    // 0x1425b9e1c: add rax, rbx
    rax = t225;

    // 0x1425b9e1f: sub r8, rbx
    r8 = t226;

    // 0x1425b9e2c: sub rbx, rax
    rbx = t227;

    // 0x1425b9e2f: imul rbx, r15
    rbx = v14114;

    // 0x1425b9e33: add rax, rbx
    rax = t228;

    // 0x1425b9e36: sub r8, rbx
    r8 = t229;

    // 0x1425b9e39: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10415;

    // 0x1425b9e40: mov rsi, r14
    rsi = v13712;

    // 0x1425b9e46: imul r8, rbx
    r8 = v14134;

    // 0x1425b9e4a: add r8, rax
    r8 = t230;

    // 0x1425b9e4d: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v2673;

    // 0x1425b9e5e: sub r10, r11
    r10 = t231;

    // 0x1425b9e6b: add rax, r10
    rax = t232;

    // 0x1425b9e6e: add r10, qword ptr [rbp - 0x230]
    r10 = t233;

    // 0x1425b9e75: imul rax, r15
    rax = v14196;

    // 0x1425b9e79: sub r10, rax
    r10 = t234;

    // 0x1425b9e86: add rbx, r10
    rbx = t235;

    // 0x1425b9e89: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v4044;

    // 0x1425b9e93: add r9, r11
    r9 = t236;

    // 0x1425b9e96: add r9, rax
    r9 = t237;

    // 0x1425b9ea3: add rax, r9
    rax = t238;

    // 0x1425b9ea6: imul rbx, rsi
    rbx = v14226;

    // 0x1425b9eaa: add rax, rbx
    rax = t239;

    // 0x1425b9eb4: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v4255;

    // 0x1425b9ebb: mov r11, r10
    r11 = v14234;

    // 0x1425b9ece: add r9, rdi
    r9 = t240;

    // 0x1425b9efd: sub rdx, r13
    rdx = t241;

    // 0x1425b9f0a: add rax, rdx
    rax = t242;

    // 0x1425b9f0d: imul rax, r15
    rax = v14378;

    // 0x1425b9f11: sub rdx, rax
    rdx = t243;

    // 0x1425b9f1e: add r8, rdx
    r8 = t244;

    // 0x1425b9f21: imul r8, rsi
    r8 = v14400;

    // 0x1425b9f25: sub rdx, r8
    rdx = t245;

    // 0x1425b9f32: add r9, rdx
    r9 = t246;

    // 0x1425b9f35: imul r9, qword ptr [rbp - 0x1c0]
    r9 = v14422;

    // 0x1425b9f3d: sub rdx, r9
    rdx = t247;

    // 0x1425b9f4a: add r10, rdx
    r10 = t248;

    // 0x1425b9f55: add rcx, r11
    rcx = v14295;

    // 0x1425b9f5c: add rcx, r13
    rcx = t249;

    // 0x1425b9f5f: add rcx, rax
    rcx = t250;

    // 0x1425b9f62: add rcx, r8
    rcx = t251;

    // 0x1425b9f65: add rcx, r9
    rcx = t252;

    // 0x1425b9f68: add rcx, r10
    rcx = v14496;

    // 0x1425b9f75: add rax, rcx
    rax = t253;

    // 0x1425b9f78: add rax, qword ptr [rbp - 0x130]
    rax = t254;

    // 0x1425b9f7f: mov r12, r14
    r12 = v14165;

    // 0x1425b9f89: pop rbp
    rbp = v2057;

    // 0x1403e0422: mov rsp, r12
    rsp = v14530;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13458;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13471;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13754;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13773;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13826;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13861;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14157;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e0432: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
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
    *(uint8_t*)0x7fff001fee77 = t262;
    *(uint8_t*)0x7fff001fee76 = t263;
    *(uint8_t*)0x7fff001fee75 = t264;
    *(uint8_t*)0x7fff001fee74 = t265;
    *(uint8_t*)0x7fff001fee73 = t266;
    *(uint8_t*)0x7fff001fee72 = t267;
    *(uint8_t*)0x7fff001fee71 = t268;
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
    *(uint8_t*)0x7fff001fee97 = t269;
    *(uint8_t*)0x7fff001fee96 = t270;
    *(uint8_t*)0x7fff001fee95 = t271;
    *(uint8_t*)0x7fff001fee94 = t272;
    *(uint8_t*)0x7fff001fee93 = t273;
    *(uint8_t*)0x7fff001fee92 = t274;
    *(uint8_t*)0x7fff001fee91 = t275;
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
    *(uint8_t*)0x7fff001feecf = t276;
    *(uint8_t*)0x7fff001feece = t277;
    *(uint8_t*)0x7fff001feecd = t278;
    *(uint8_t*)0x7fff001feecc = t279;
    *(uint8_t*)0x7fff001feecb = t280;
    *(uint8_t*)0x7fff001feeca = t281;
    *(uint8_t*)0x7fff001feec9 = t282;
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
    *(uint8_t*)0x7fff001fee27 = t283;
    *(uint8_t*)0x7fff001fee26 = t284;
    *(uint8_t*)0x7fff001fee25 = t285;
    *(uint8_t*)0x7fff001fee24 = t286;
    *(uint8_t*)0x7fff001fee23 = t287;
    *(uint8_t*)0x7fff001fee22 = t288;
    *(uint8_t*)0x7fff001fee21 = t289;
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
    *(uint8_t*)0x7fff001fef2f = t290;
    *(uint8_t*)0x7fff001fef2e = t291;
    *(uint8_t*)0x7fff001fef2d = t292;
    *(uint8_t*)0x7fff001fef2c = t293;
    *(uint8_t*)0x7fff001fef2b = t294;
    *(uint8_t*)0x7fff001fef2a = t295;
    *(uint8_t*)0x7fff001fef29 = t296;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t297;
    *(uint8_t*)0x7fff001fef3e = t298;
    *(uint8_t*)0x7fff001fef3d = t299;
    *(uint8_t*)0x7fff001fef3c = t300;
    *(uint8_t*)0x7fff001fef3b = t301;
    *(uint8_t*)0x7fff001fef3a = t302;
    *(uint8_t*)0x7fff001fef39 = t303;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t304;
    *(uint8_t*)0x7fff001fef46 = t305;
    *(uint8_t*)0x7fff001fef45 = t306;
    *(uint8_t*)0x7fff001fef44 = t307;
    *(uint8_t*)0x7fff001fef43 = t308;
    *(uint8_t*)0x7fff001fef42 = t309;
    *(uint8_t*)0x7fff001fef41 = t310;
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
    *(uint8_t*)0x7fff001fef67 = t311;
    *(uint8_t*)0x7fff001fef66 = t312;
    *(uint8_t*)0x7fff001fef65 = t313;
    *(uint8_t*)0x7fff001fef64 = t314;
    *(uint8_t*)0x7fff001fef63 = t315;
    *(uint8_t*)0x7fff001fef62 = t316;
    *(uint8_t*)0x7fff001fef61 = t317;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t318;
    *(uint8_t*)0x7fff001fef96 = t319;
    *(uint8_t*)0x7fff001fef95 = t320;
    *(uint8_t*)0x7fff001fef94 = t321;
    *(uint8_t*)0x7fff001fef93 = t322;
    *(uint8_t*)0x7fff001fef92 = t323;
    *(uint8_t*)0x7fff001fef91 = t324;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t325;
    *(uint8_t*)0x7fff001fef9e = t326;
    *(uint8_t*)0x7fff001fef9d = t327;
    *(uint8_t*)0x7fff001fef9c = t328;
    *(uint8_t*)0x7fff001fef9b = t329;
    *(uint8_t*)0x7fff001fef9a = t330;
    *(uint8_t*)0x7fff001fef99 = t331;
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
    *(uint8_t*)0x7fff001fefb7 = t332;
    *(uint8_t*)0x7fff001fefb6 = t333;
    *(uint8_t*)0x7fff001fefb5 = t334;
    *(uint8_t*)0x7fff001fefb4 = t335;
    *(uint8_t*)0x7fff001fefb3 = t336;
    *(uint8_t*)0x7fff001fefb2 = t337;
    *(uint8_t*)0x7fff001fefb1 = t338;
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

    // 0x1403ad316: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a1bf5b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a1bf69: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a1bf7b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141a1bf8d: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141a1bfa2: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1425b7c55: push rbp
    *(uint8_t*)0x7fff001fee37 = t311;
    *(uint8_t*)0x7fff001fee36 = t312;
    *(uint8_t*)0x7fff001fee35 = t313;
    *(uint8_t*)0x7fff001fee34 = t314;
    *(uint8_t*)0x7fff001fee33 = t315;
    *(uint8_t*)0x7fff001fee32 = t316;
    *(uint8_t*)0x7fff001fee31 = t317;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425b7c70: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x36;
    *(uint8_t*)0x7fff001fec56 = 0xd0;
    *(uint8_t*)0x7fff001fec55 = 0x33;
    *(uint8_t*)0x7fff001fec54 = 0x3c;
    *(uint8_t*)0x7fff001fec53 = 0x41;
    *(uint8_t*)0x7fff001fec52 = 0xa0;
    *(uint8_t*)0x7fff001fec51 = 0x17;
    *(uint64_t*)0x7fff001fec50 = v2833;

    // 0x1425b7c7f: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x37;
    *(uint8_t*)0x7fff001fec6e = 0x8e;
    *(uint8_t*)0x7fff001fec6d = 0x83;
    *(uint8_t*)0x7fff001fec6c = 0x56;
    *(uint8_t*)0x7fff001fec6b = 0xf;
    *(uint8_t*)0x7fff001fec6a = 0xe7;
    *(uint8_t*)0x7fff001fec69 = 0xc0;
    *(uint64_t*)0x7fff001fec68 = v2846;

    // 0x1425b7c91: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v2876;

    // 0x1425b7d26: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v2965;

    // 0x1425b7d6c: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3021;

    // 0x1425b7d85: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3151;

    // 0x1425b7dc8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3231;

    // 0x1425b7dd6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3253;

    // 0x1425b7df8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x81bfd36e205a9a;

    // 0x1425b7e0b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x995bcf23bfc9e640;

    // 0x1425b7e11: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3317;

    // 0x1425b7e22: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x995bcf23bfc9e63f;

    // 0x1425b7e3f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3377;

    // 0x1425b7ed7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3558;

    // 0x1425b7f17: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3636;

    // 0x1425b7f35: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3674;

    // 0x1425b7fa4: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x1425b7fd7: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3792;

    // 0x1425b8027: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3298;

    // 0x1425b8040: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4004;

    // 0x1425b8054: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4026;

    // 0x1425b8060: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint8_t*)0x7fff001fec43 = 0x40;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x3d;
    *(uint64_t*)0x7fff001fec40 = v4044;

    // 0x1425b806a: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0xff;
    *(uint8_t*)0x7fff001febae = 0xff;
    *(uint8_t*)0x7fff001febad = 0xff;
    *(uint8_t*)0x7fff001febac = 0xfe;
    *(uint8_t*)0x7fff001febab = 0xbf;
    *(uint8_t*)0x7fff001febaa = 0xff;
    *(uint8_t*)0x7fff001feba9 = 0xc2;
    *(uint64_t*)0x7fff001feba8 = v4057;

    // 0x1425b8074: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4076;

    // 0x1425b8080: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t339;
    *(uint8_t*)0x7fff001fedbe = t340;
    *(uint8_t*)0x7fff001fedbd = t341;
    *(uint8_t*)0x7fff001fedbc = t342;
    *(uint8_t*)0x7fff001fedbb = t343;
    *(uint8_t*)0x7fff001fedba = t344;
    *(uint8_t*)0x7fff001fedb9 = t345;
    *(uint64_t*)0x7fff001fedb8 = v4097;

    // 0x1425b8087: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4116;

    // 0x1425b8091: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v4129;

    // 0x1425b80de: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v2673;

    // 0x1425b80ee: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t346;
    *(uint8_t*)0x7fff001febc6 = t347;
    *(uint8_t*)0x7fff001febc5 = t348;
    *(uint8_t*)0x7fff001febc4 = t349;
    *(uint8_t*)0x7fff001febc3 = t350;
    *(uint8_t*)0x7fff001febc2 = t351;
    *(uint8_t*)0x7fff001febc1 = t352;
    *(uint64_t*)0x7fff001febc0 = v4240;

    // 0x1425b80f9: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x53;
    *(uint8_t*)0x7fff001fec66 = 0x94;
    *(uint8_t*)0x7fff001fec65 = 0xe4;
    *(uint8_t*)0x7fff001fec64 = 0xce;
    *(uint8_t*)0x7fff001fec63 = 0xf3;
    *(uint8_t*)0x7fff001fec62 = 0x20;
    *(uint8_t*)0x7fff001fec61 = 0x98;
    *(uint64_t*)0x7fff001fec60 = v4255;

    // 0x1425b8105: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t353;
    *(uint8_t*)0x7fff001fec86 = t354;
    *(uint8_t*)0x7fff001fec85 = t355;
    *(uint8_t*)0x7fff001fec84 = t356;
    *(uint8_t*)0x7fff001fec83 = t357;
    *(uint8_t*)0x7fff001fec82 = t358;
    *(uint8_t*)0x7fff001fec81 = t359;
    *(uint64_t*)0x7fff001fec80 = v4268;

    // 0x1425b8111: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t360;
    *(uint8_t*)0x7fff001fec8e = t361;
    *(uint8_t*)0x7fff001fec8d = t362;
    *(uint8_t*)0x7fff001fec8c = t363;
    *(uint8_t*)0x7fff001fec8b = t364;
    *(uint8_t*)0x7fff001fec8a = t365;
    *(uint8_t*)0x7fff001fec89 = t366;
    *(uint64_t*)0x7fff001fec88 = v4281;

    // 0x1425b8128: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t367;
    *(uint8_t*)0x7fff001fec96 = t368;
    *(uint8_t*)0x7fff001fec95 = t369;
    *(uint8_t*)0x7fff001fec94 = t370;
    *(uint8_t*)0x7fff001fec93 = t371;
    *(uint8_t*)0x7fff001fec92 = t372;
    *(uint8_t*)0x7fff001fec91 = t373;
    *(uint64_t*)0x7fff001fec90 = v4296;

    // 0x1425b8137: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v4309;

    // 0x1425b8146: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = t374;
    *(uint8_t*)0x7fff001febbe = t375;
    *(uint8_t*)0x7fff001febbd = t376;
    *(uint8_t*)0x7fff001febbc = t377;
    *(uint8_t*)0x7fff001febbb = t378;
    *(uint8_t*)0x7fff001febba = t379;
    *(uint8_t*)0x7fff001febb9 = t380;
    *(uint64_t*)0x7fff001febb8 = v4322;

    // 0x1425b8155: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t381;
    *(uint8_t*)0x7fff001fed0e = t382;
    *(uint8_t*)0x7fff001fed0d = t383;
    *(uint8_t*)0x7fff001fed0c = t384;
    *(uint8_t*)0x7fff001fed0b = t385;
    *(uint8_t*)0x7fff001fed0a = t386;
    *(uint8_t*)0x7fff001fed09 = t387;
    *(uint64_t*)0x7fff001fed08 = v4335;

    // 0x1425b8164: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t388;
    *(uint8_t*)0x7fff001fec9e = t389;
    *(uint8_t*)0x7fff001fec9d = t390;
    *(uint8_t*)0x7fff001fec9c = t391;
    *(uint8_t*)0x7fff001fec9b = t392;
    *(uint8_t*)0x7fff001fec9a = t393;
    *(uint8_t*)0x7fff001fec99 = t394;
    *(uint64_t*)0x7fff001fec98 = v4348;

    // 0x1425b8183: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4372;

    // 0x1425b81e0: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4456;

    // 0x1425b8227: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4532;

    // 0x1425b826b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4608;

    // 0x1425b82b2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4684;

    // 0x1425b832d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4817;

    // 0x1425b8350: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4864;

    // 0x1425b839c: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x35;
    *(uint8_t*)0x7fff001febde = 0x77;
    *(uint8_t*)0x7fff001febdd = 0x45;
    *(uint8_t*)0x7fff001febdc = 0x7b;
    *(uint8_t*)0x7fff001febdb = 0x68;
    *(uint8_t*)0x7fff001febda = 0x95;
    *(uint8_t*)0x7fff001febd9 = 0xc6;
    *(uint64_t*)0x7fff001febd8 = v4950;

    // 0x1425b83b0: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x15;
    *(uint8_t*)0x7fff001febd6 = 0xe3;
    *(uint8_t*)0x7fff001febd5 = 0xae;
    *(uint8_t*)0x7fff001febd4 = 0x57;
    *(uint8_t*)0x7fff001febd3 = 0xe8;
    *(uint8_t*)0x7fff001febd2 = 0x7b;
    *(uint8_t*)0x7fff001febd1 = 0xb9;
    *(uint64_t*)0x7fff001febd0 = v4970;

    // 0x1425b83c1: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec37 = 0x15;
    *(uint8_t*)0x7fff001fec36 = 0xe3;
    *(uint8_t*)0x7fff001fec35 = 0xae;
    *(uint8_t*)0x7fff001fec34 = 0x57;
    *(uint64_t*)0x7fff001fec30 = v4970;

    // 0x1425b83e3: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4708;

    // 0x1425b83f7: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4294;

    // 0x1425b8450: mov dword ptr [rbp - 0x110], edx
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1425b84b5: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b84c4: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b84e2: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b84f7: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8585: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xfa;
    *(uint8_t*)0x7fff001fed3e = 0xcb;
    *(uint8_t*)0x7fff001fed3d = 0x18;
    *(uint8_t*)0x7fff001fed3c = 0x46;
    *(uint8_t*)0x7fff001fed3b = 0x18;
    *(uint8_t*)0x7fff001fed3a = 0x4b;
    *(uint8_t*)0x7fff001fed39 = 0xb7;
    *(uint64_t*)0x7fff001fed38 = v5477;

    // 0x1425b85b7: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v5634;

    // 0x1425b85f3: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b85fa: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x140a86;

    // 0x1425b860a: mov qword ptr [rbp - 0x160], r11
    *(uint64_t*)0x7fff001fecd0 = v5777;

    // 0x1425b8646: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xef;
    *(uint8_t*)0x7fff001fecc6 = 0x10;
    *(uint8_t*)0x7fff001fecc5 = 0x87;
    *(uint8_t*)0x7fff001fecc4 = 0xe0;
    *(uint64_t*)0x7fff001fecc0 = v5856;

    // 0x1425b86ae: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b86b6: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b86d3: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6059;

    // 0x1425b86dc: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b86e1: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xa81f6;

    // 0x1425b8739: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x8e;
    *(uint8_t*)0x7fff001febe6 = 0x21;
    *(uint8_t*)0x7fff001febe5 = 0x78;
    *(uint8_t*)0x7fff001febe4 = 0xc8;
    *(uint8_t*)0x7fff001febe3 = 0x5;
    *(uint8_t*)0x7fff001febe2 = 0x92;
    *(uint8_t*)0x7fff001febe1 = 0x63;
    *(uint64_t*)0x7fff001febe0 = v6191;

    // 0x1425b876c: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6258;

    // 0x1425b8777: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6276;

    // 0x1425b878f: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8796: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b87a1: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6359;

    // 0x1425b87c1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbef36a391f87b8e9;

    // 0x1425b87c8: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v6403;

    // 0x1425b87db: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbef36a391f87b8ea;

    // 0x1425b87e8: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6435;

    // 0x1425b881c: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x2be6a45;

    // 0x1425b8822: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6508;

    // 0x1425b88a1: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = t395;
    *(uint8_t*)0x7fff001febee = t396;
    *(uint8_t*)0x7fff001febed = t397;
    *(uint8_t*)0x7fff001febec = t398;
    *(uint8_t*)0x7fff001febeb = t399;
    *(uint8_t*)0x7fff001febea = t400;
    *(uint8_t*)0x7fff001febe9 = t401;
    *(uint64_t*)0x7fff001febe8 = v6668;

    // 0x1425b88d3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6727;

    // 0x1425b8939: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8942: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b899a: cmp qword ptr [rbp - 0x38], rdi
    *(bytes<0>*)<sym> = v6727;

    // 0x1425b89a2: cmp r11, rdi
    *(bytes<0>*)<sym> = v6782;

    // 0x1425b89af: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b89b7: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b89d1: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b89de: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8a1e: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0xc9;
    *(uint8_t*)0x7fff001febf6 = 0x2f;
    *(uint8_t*)0x7fff001febf5 = 0xcc;
    *(uint8_t*)0x7fff001febf4 = 0xc3;
    *(uint8_t*)0x7fff001febf3 = 0xbe;
    *(uint8_t*)0x7fff001febf2 = 0x5f;
    *(uint8_t*)0x7fff001febf1 = 0xe8;
    *(uint64_t*)0x7fff001febf0 = v7240;

    // 0x1425b8a33: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v7265;

    // 0x1425b8a40: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7286;

    // 0x1425b8a63: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v7227;

    // 0x1425b8a6d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7307;

    // 0x1425b8a9a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7397;

    // 0x1425b8aac: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7419;

    // 0x1425b8abd: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7442;

    // 0x1425b8ad8: lea r15d, [rsi + rcx]
    *(bytes<0>*)<sym> = t402;

    // 0x1425b8aef: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7506;

    // 0x1425b8b13: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v7560;

    // 0x1425b8b21: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7577;

    // 0x1425b8b31: and edx, r8d
    *(bytes<0>*)<sym> = t403;

    // 0x1425b8b34: and r15d, r8d
    *(bytes<0>*)<sym> = t403;

    // 0x1425b8b4b: add ebx, eax
    *(bytes<0>*)<sym> = t404;

    // 0x1425b8b4f: cmp ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x1425b8b57: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8b5d: add ebx, edi
    *(bytes<0>*)<sym> = t406;

    // 0x1425b8b6f: and edx, r8d
    *(bytes<0>*)<sym> = t407;

    // 0x1425b8b72: and r14d, r8d
    *(bytes<0>*)<sym> = t407;

    // 0x1425b8b7f: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t408;
    *(uint8_t*)0x7fff001feda6 = t409;
    *(uint8_t*)0x7fff001feda5 = t410;
    *(uint8_t*)0x7fff001feda4 = t411;
    *(uint8_t*)0x7fff001feda3 = t412;
    *(uint8_t*)0x7fff001feda2 = t413;
    *(uint8_t*)0x7fff001feda1 = t414;
    *(uint64_t*)0x7fff001feda0 = v7754;

    // 0x1425b8b86: cmp r12d, edx
    *(bytes<0>*)<sym> = t415;

    // 0x1425b8b8d: add eax, edi
    *(bytes<0>*)<sym> = t416;

    // 0x1425b8b8f: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t417;

    // 0x1425b8bf7: cmp qword ptr [rbp - 0xa8], r12
    *(bytes<0>*)<sym> = v7419;

    // 0x1425b8c06: cmp r12, r9
    *(bytes<0>*)<sym> = v7920;

    // 0x1425b8c27: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8c31: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8c51: movzx eax, r10b
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x1425b8c6d: mov qword ptr [rbp - 0x238], r15
    *(uint8_t*)0x7fff001febff = t420;
    *(uint8_t*)0x7fff001febfe = t421;
    *(uint8_t*)0x7fff001febfd = t422;
    *(uint8_t*)0x7fff001febfc = t423;
    *(uint8_t*)0x7fff001febfb = t424;
    *(uint8_t*)0x7fff001febfa = t425;
    *(uint8_t*)0x7fff001febf9 = t426;
    *(uint64_t*)0x7fff001febf8 = v8127;

    // 0x1425b8c8e: mov qword ptr [rbp - 0x228], r15
    *(uint8_t*)0x7fff001fec0f = t427;
    *(uint8_t*)0x7fff001fec0e = t428;
    *(uint8_t*)0x7fff001fec0d = t429;
    *(uint8_t*)0x7fff001fec0c = t430;
    *(uint8_t*)0x7fff001fec0b = t431;
    *(uint8_t*)0x7fff001fec0a = t432;
    *(uint8_t*)0x7fff001fec09 = t433;
    *(uint64_t*)0x7fff001fec08 = v8166;

    // 0x1425b8db7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa3aa36a396f2a947;

    // 0x1425b8eb8: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8533;

    // 0x1425b8ed0: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8819;

    // 0x1425b8ef3: or ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t434;

    // 0x1425b8ef6: and ecx, r9d
    *(bytes<0>*)<sym> = t435;

    // 0x1425b8ef9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t436;
    *(uint8_t*)0x7fff001fedc6 = t437;
    *(uint8_t*)0x7fff001fedc5 = t438;
    *(uint8_t*)0x7fff001fedc4 = t439;
    *(uint8_t*)0x7fff001fedc3 = t440;
    *(uint8_t*)0x7fff001fedc2 = t441;
    *(uint8_t*)0x7fff001fedc1 = t442;
    *(uint64_t*)0x7fff001fedc0 = v8871;

    // 0x1425b8f3c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8953;

    // 0x1425b8f82: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9033;

    // 0x1425b8f97: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001fec07 = 0x72;
    *(uint8_t*)0x7fff001fec06 = 0x5a;
    *(uint8_t*)0x7fff001fec05 = 0xce;
    *(uint8_t*)0x7fff001fec04 = 0x93;
    *(uint8_t*)0x7fff001fec03 = 0x34;
    *(uint8_t*)0x7fff001fec02 = 0x8e;
    *(uint8_t*)0x7fff001fec01 = 0x8f;
    *(uint64_t*)0x7fff001fec00 = v9062;

    // 0x1425b904b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t443;
    *(uint8_t*)0x7fff001fed06 = t444;
    *(uint8_t*)0x7fff001fed05 = t445;
    *(uint8_t*)0x7fff001fed04 = t446;
    *(uint8_t*)0x7fff001fed03 = t447;
    *(uint8_t*)0x7fff001fed02 = t448;
    *(uint8_t*)0x7fff001fed01 = t449;
    *(uint64_t*)0x7fff001fed00 = v9290;

    // 0x1425b9059: mov eax, r10d
    *(bytes<0>*)<sym> = t450;

    // 0x1425b9063: sub eax, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x1425b9070: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t452;

    // 0x1425b907f: or esi, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x1425b9081: lea edi, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t454;

    // 0x1425b9084: sub edi, esi
    *(bytes<0>*)<sym> = t455;

    // 0x1425b9086: add edx, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x1425b908d: sub edx, esi
    *(bytes<0>*)<sym> = t457;

    // 0x1425b9092: lea r13d, [rax + r8]
    *(bytes<0>*)<sym> = t458;

    // 0x1425b9096: inc r13d
    *(bytes<0>*)<sym> = t459;

    // 0x1425b909c: and edx, r13d
    *(bytes<0>*)<sym> = t460;

    // 0x1425b909f: inc edi
    *(bytes<0>*)<sym> = t461;

    // 0x1425b90a4: sub edi, edx
    *(bytes<0>*)<sym> = t462;

    // 0x1425b90b7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t463;
    *(uint8_t*)0x7fff001fedbe = t464;
    *(uint8_t*)0x7fff001fedbd = t465;
    *(uint8_t*)0x7fff001fedbc = t466;
    *(uint8_t*)0x7fff001fedbb = t467;
    *(uint8_t*)0x7fff001fedba = t468;
    *(uint8_t*)0x7fff001fedb9 = t469;
    *(uint64_t*)0x7fff001fedb8 = v9428;

    // 0x1425b90bf: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v9447;

    // 0x1425b90c8: mov r14d, r12d
    *(bytes<0>*)<sym> = t470;

    // 0x1425b90cb: and r14d, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x1425b90ce: and ecx, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x1425b90d0: and r15d, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x1425b90d3: and r9d, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x1425b90d6: and edi, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1425b90e3: mov edx, r8d
    *(bytes<0>*)<sym> = t476;

    // 0x1425b90e6: and edx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x1425b90e8: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = t478;
    *(uint8_t*)0x7fff001fede2 = t479;
    *(uint8_t*)0x7fff001fede1 = t480;
    *(uint32_t*)0x7fff001fede0 = v9526;

    // 0x1425b90f2: sub r12d, esi
    *(bytes<0>*)<sym> = t481;

    // 0x1425b90fc: lea r11d, [r12 + rsi]
    *(bytes<0>*)<sym> = t482;

    // 0x1425b9103: or r10d, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x1425b9108: cmp r14d, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x1425b910e: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = t485;

    // 0x1425b9117: cmp r15d, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x1425b911e: mov dword ptr [rbp - 0x58], r14d
    *(uint32_t*)0x7fff001fedd8 = t487;

    // 0x1425b9122: add r11d, eax
    *(bytes<0>*)<sym> = t488;

    // 0x1425b9125: add r8d, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x1425b912b: and eax, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x1425b912d: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = t491;
    *(uint8_t*)0x7fff001fed7a = t492;
    *(uint8_t*)0x7fff001fed79 = t493;
    *(uint32_t*)0x7fff001fed78 = v9646;

    // 0x1425b9133: sub r8d, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x1425b9136: sub r8d, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x1425b913c: and eax, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x1425b913e: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t497;
    *(uint8_t*)0x7fff001fee02 = t498;
    *(uint8_t*)0x7fff001fee01 = t499;
    *(uint32_t*)0x7fff001fee00 = v9681;

    // 0x1425b9141: and r13d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x1425b9144: mov dword ptr [rbp - 8], r13d
    *(uint8_t*)0x7fff001fee2b = t501;
    *(uint8_t*)0x7fff001fee2a = t502;
    *(uint8_t*)0x7fff001fee29 = t503;
    *(uint32_t*)0x7fff001fee28 = v9696;

    // 0x1425b914b: cmp r13d, r9d
    *(bytes<0>*)<sym> = t504;

    // 0x1425b9152: cmp r13d, 1
    *(bytes<0>*)<sym> = t505;

    // 0x1425b9156: adc r12d, esi
    *(bytes<0>*)<sym> = t506;

    // 0x1425b915c: and ecx, 0x1ff
    *(bytes<0>*)<sym> = t507;

    // 0x1425b9162: lea eax, [r8 + r15]
    *(bytes<0>*)<sym> = t508;

    // 0x1425b9166: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t509;
    *(uint8_t*)0x7fff001fed96 = t510;
    *(uint8_t*)0x7fff001fed95 = t511;
    *(uint8_t*)0x7fff001fed94 = t512;
    *(uint8_t*)0x7fff001fed93 = t513;
    *(uint8_t*)0x7fff001fed92 = t514;
    *(uint8_t*)0x7fff001fed91 = t515;
    *(uint64_t*)0x7fff001fed90 = v9756;

    // 0x1425b916d: add eax, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x1425b9171: and esi, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x1425b9173: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = t518;
    *(uint8_t*)0x7fff001fed8a = t519;
    *(uint8_t*)0x7fff001fed89 = t520;
    *(uint32_t*)0x7fff001fed88 = v9780;

    // 0x1425b9179: and r8d, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x1425b917e: cmp edi, r9d
    *(bytes<0>*)<sym> = t522;

    // 0x1425b9185: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = t523;

    // 0x1425b9188: add r8d, esi
    *(bytes<0>*)<sym> = t524;

    // 0x1425b918b: sub eax, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x1425b918e: and ebx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x1425b91ad: sub r9d, eax
    *(bytes<0>*)<sym> = t527;

    // 0x1425b91b4: add r9d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x1425b91c5: or eax, r13d
    *(bytes<0>*)<sym> = t529;

    // 0x1425b91c8: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = t530;
    *(uint8_t*)0x7fff001fed82 = t531;
    *(uint8_t*)0x7fff001fed81 = t532;
    *(uint32_t*)0x7fff001fed80 = v9918;

    // 0x1425b91d7: cmp dword ptr [rbp - 0x50], r14d
    *(bytes<0>*)<sym> = t533;

    // 0x1425b91e0: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t534;

    // 0x1425b91ea: and edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t535;

    // 0x1425b91f0: or edx, eax
    *(bytes<0>*)<sym> = t536;

    // 0x1425b91f4: test dword ptr [rbp - 0xa0], 0x7fffff
    *(bytes<0>*)<sym> = t537;

    // 0x1425b9201: and eax, r15d
    *(bytes<0>*)<sym> = t538;

    // 0x1425b920d: cmp ecx, esi
    *(bytes<0>*)<sym> = t539;

    // 0x1425b9213: or r11d, eax
    *(bytes<0>*)<sym> = t540;

    // 0x1425b9218: cmp dword ptr [rbp - 0x30], r14d
    *(bytes<0>*)<sym> = t541;

    // 0x1425b921f: mov r15d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t487;

    // 0x1425b9223: add r10d, r15d
    *(bytes<0>*)<sym> = t542;

    // 0x1425b9226: neg r10d
    *(bytes<0>*)<sym> = t543;

    // 0x1425b922b: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t544;

    // 0x1425b9235: and ecx, r15d
    *(bytes<0>*)<sym> = t545;

    // 0x1425b9238: or ecx, eax
    *(bytes<0>*)<sym> = t546;

    // 0x1425b923c: cmp ebx, esi
    *(bytes<0>*)<sym> = t547;

    // 0x1425b9243: test r8d, r8d
    *(bytes<0>*)<sym> = v9827;

    // 0x1425b9249: and ebx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t548;

    // 0x1425b924c: or ebx, eax
    *(bytes<0>*)<sym> = t549;

    // 0x1425b924e: add ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t550;

    // 0x1425b9254: add ecx, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x1425b9256: add r9d, r13d
    *(bytes<0>*)<sym> = t552;

    // 0x1425b9259: add r9d, edx
    *(bytes<0>*)<sym> = t553;

    // 0x1425b925c: add r9d, r11d
    *(bytes<0>*)<sym> = t554;

    // 0x1425b925f: sub r9d, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x1425b9327: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10415;

    // 0x1425b9335: mov qword ptr [rbp - 0x218], r14
    *(uint8_t*)0x7fff001fec1f = t556;
    *(uint8_t*)0x7fff001fec1e = t557;
    *(uint8_t*)0x7fff001fec1d = t558;
    *(uint8_t*)0x7fff001fec1c = t559;
    *(uint8_t*)0x7fff001fec1b = t560;
    *(uint8_t*)0x7fff001fec1a = t561;
    *(uint8_t*)0x7fff001fec19 = t562;
    *(uint64_t*)0x7fff001fec18 = v10437;

    // 0x1425b933c: shl r12d, 0x17
    *(bytes<0>*)<sym> = t563;

    // 0x1425b9340: add r12d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t564;

    // 0x1425b935c: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10496;

    // 0x1425b9379: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t565;
    *(uint8_t*)0x7fff001feca6 = t566;
    *(uint8_t*)0x7fff001feca5 = t567;
    *(uint8_t*)0x7fff001feca4 = t568;
    *(uint8_t*)0x7fff001feca3 = t569;
    *(uint8_t*)0x7fff001feca2 = t570;
    *(uint8_t*)0x7fff001feca1 = t571;
    *(uint64_t*)0x7fff001feca0 = v10544;

    // 0x1425b938a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t572;
    *(uint8_t*)0x7fff001fec86 = t573;
    *(uint8_t*)0x7fff001fec85 = t574;
    *(uint8_t*)0x7fff001fec84 = t575;
    *(uint8_t*)0x7fff001fec83 = t576;
    *(uint8_t*)0x7fff001fec82 = t577;
    *(uint8_t*)0x7fff001fec81 = t578;
    *(uint64_t*)0x7fff001fec80 = v10568;

    // 0x1425b93a3: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10589;

    // 0x1425b93cc: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v10636;

    // 0x1425b93d6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb9;
    *(uint8_t*)0x7fff001fedb6 = 0xaf;
    *(uint8_t*)0x7fff001fedb5 = 0xab;
    *(uint8_t*)0x7fff001fedb4 = 0xa4;
    *(uint8_t*)0x7fff001fedb3 = 0x9d;
    *(uint8_t*)0x7fff001fedb2 = 0x6d;
    *(uint8_t*)0x7fff001fedb1 = 0xe4;
    *(uint64_t*)0x7fff001fedb0 = v10655;

    // 0x1425b93ff: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10694;

    // 0x1425b942d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10777;

    // 0x1425b9454: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10856;

    // 0x1425b9470: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10917;

    // 0x1425b948a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10968;

    // 0x1425b94e2: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11090;

    // 0x1425b94f2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11119;

    // 0x1425b94f6: add qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11119;

    // 0x1425b952d: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v11200;

    // 0x1425b953b: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v11232;

    // 0x1425b9549: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v11264;

    // 0x1425b955a: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11296;

    // 0x1425b9573: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11342;

    // 0x1425b957d: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11360;

    // 0x1425b9586: mov dword ptr [rbp - 0x1d4], esi
    *(uint8_t*)0x7fff001fec5f = 0xb;
    *(uint8_t*)0x7fff001fec5e = 0x4d;
    *(uint8_t*)0x7fff001fec5d = 0x13;
    *(uint8_t*)0x7fff001fec5c = 0x39;
    *(uint32_t*)0x7fff001fec5c = 0xb4d1339;

    // 0x1425b958f: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v11392;

    // 0x1425b95a0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11414;

    // 0x1425b95ac: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11434;

    // 0x1425b95bd: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11454;

    // 0x1425b95ce: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11474;

    // 0x1425b95da: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11494;

    // 0x1425b95ef: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11523;

    // 0x1425b95f8: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b95fe: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11558;

    // 0x1425b9613: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9619: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1425b9621: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b962d: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b963d: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b966e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11699;

    // 0x1425b967b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v11519;

    // 0x1425b9683: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1425b9689: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11573;

    // 0x1425b9692: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v11712;

    // 0x1425b969b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11764;

    // 0x1425b96b0: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1425b96c3: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b96c9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11827;

    // 0x1425b96d2: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b96d8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v11855;

    // 0x1425b96f2: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0xb56a81f6;

    // 0x1425b9724: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v11749;

    // 0x1425b972a: mov qword ptr [rbp - 0x208], r12
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v11668;

    // 0x1425b9735: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1425b9748: mov dword ptr [rbp - 0x150], edx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1425b9752: mov dword ptr [rbp - 0x158], edx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1425b975e: cmp r13d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9768: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12038;

    // 0x1425b9771: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9777: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12066;

    // 0x1425b97d4: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1425b97eb: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1425b97f2: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1425b9801: cmp dword ptr [rbp - 0x88], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b980b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12273;

    // 0x1425b9818: cmp r14d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9853: mov dword ptr [rbp - 0xe8], r10d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1425b988a: mov dword ptr [rbp - 0x88], r12d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1425b989a: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1425b98b1: mov dword ptr [rbp - 0x98], r15d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1425b98c3: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1425b98d4: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b98dd: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12533;

    // 0x1425b98ed: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b98f6: mov dword ptr [rbp - 0x170], eax
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1425b991f: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1425b9929: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1425b993a: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1425b9947: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b998a: mov dword ptr [rbp - 0x148], r8d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x3;

    // 0x1425b9999: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x3;

    // 0x1425b99a6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x3b;
    *(uint8_t*)0x7fff001fedda = 0x4d;
    *(uint8_t*)0x7fff001fedd9 = 0x13;
    *(uint64_t*)0x7fff001fedd8 = v12812;

    // 0x1425b99b1: cmp dword ptr [rbp - 0x20], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b99c8: mov dword ptr [r12 + r13], eax
    *(uint8_t*)0x7fff001fec33 = 0x6a;
    *(uint8_t*)0x7fff001fec32 = 0x1e;
    *(uint8_t*)0x7fff001fec31 = 0x55;
    *(uint32_t*)0x7fff001fec30 = 0x6a1e5583;

    // 0x1425b99cc: cmp dword ptr [rbp - 0x160], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b99e0: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12872;

    // 0x1425b9a00: cmp dword ptr [rbp - 0x1d8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a0d: cmp dword ptr [rbp - 0x168], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a2e: mov qword ptr [r12 + r13], r15
    *(uint8_t*)0x7fff001ff00f = t579;
    *(uint8_t*)0x7fff001ff00e = t580;
    *(uint8_t*)0x7fff001ff00d = t581;
    *(uint8_t*)0x7fff001ff00c = t582;
    *(uint8_t*)0x7fff001ff00b = t583;
    *(uint8_t*)0x7fff001ff00a = t584;
    *(uint8_t*)0x7fff001ff009 = t585;
    *(uint64_t*)0x7fff001ff008 = v12946;

    // 0x1425b9a32: cmp dword ptr [rbp - 0x3c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a43: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12978;

    // 0x1425b9a47: cmp dword ptr [rbp - 0x40], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a58: cmp dword ptr [rbp - 0x158], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a67: cmp dword ptr [rbp - 0xa8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a76: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a86: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1425b9aad: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9abb: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9ac1: cmp dword ptr [rbp - 0x60], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9ad3: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13159;

    // 0x1425b9afa: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b03: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b0a: cmp dword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b22: cmp dword ptr [rbp - 0x110], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b32: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b45: cmp dword ptr [rbp - 0x140], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b4f: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b62: cmp dword ptr [rbp - 0xf0], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b6c: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b8a: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b9d: cmp r10d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9ba7: add dword ptr [rbp - 0x178], r14d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1425b9bb4: cmp dword ptr [rbp - 0x180], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9bc9: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t586;
    *(uint8_t*)0x7fff001fee46 = t587;
    *(uint8_t*)0x7fff001fee45 = t588;
    *(uint8_t*)0x7fff001fee44 = t589;
    *(uint8_t*)0x7fff001fee43 = t590;
    *(uint8_t*)0x7fff001fee42 = t591;
    *(uint8_t*)0x7fff001fee41 = t592;
    *(uint64_t*)0x7fff001fee40 = v13445;

    // 0x1425b9bd4: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t593;
    *(uint8_t*)0x7fff001fee4e = t594;
    *(uint8_t*)0x7fff001fee4d = t595;
    *(uint8_t*)0x7fff001fee4c = t596;
    *(uint8_t*)0x7fff001fee4b = t597;
    *(uint8_t*)0x7fff001fee4a = t598;
    *(uint8_t*)0x7fff001fee49 = t599;
    *(uint64_t*)0x7fff001fee48 = v13458;

    // 0x1425b9be0: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t600;
    *(uint8_t*)0x7fff001fee76 = t601;
    *(uint8_t*)0x7fff001fee75 = t602;
    *(uint8_t*)0x7fff001fee74 = t603;
    *(uint8_t*)0x7fff001fee73 = t604;
    *(uint8_t*)0x7fff001fee72 = t605;
    *(uint8_t*)0x7fff001fee71 = t606;
    *(uint64_t*)0x7fff001fee70 = v13471;

    // 0x1425b9cb7: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t607;
    *(uint8_t*)0x7fff001fef36 = t608;
    *(uint8_t*)0x7fff001fef35 = t609;
    *(uint8_t*)0x7fff001fef34 = t610;
    *(uint8_t*)0x7fff001fef33 = t611;
    *(uint8_t*)0x7fff001fef32 = t612;
    *(uint8_t*)0x7fff001fef31 = t613;
    *(uint64_t*)0x7fff001fef30 = v13754;

    // 0x1425b9cc6: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t614;
    *(uint8_t*)0x7fff001fef46 = t615;
    *(uint8_t*)0x7fff001fef45 = t616;
    *(uint8_t*)0x7fff001fef44 = t617;
    *(uint8_t*)0x7fff001fef43 = t618;
    *(uint8_t*)0x7fff001fef42 = t619;
    *(uint8_t*)0x7fff001fef41 = t620;
    *(uint64_t*)0x7fff001fef40 = v13773;

    // 0x1425b9d05: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13826;

    // 0x1425b9d29: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t621;
    *(uint8_t*)0x7fff001fef96 = t622;
    *(uint8_t*)0x7fff001fef95 = t623;
    *(uint8_t*)0x7fff001fef94 = t624;
    *(uint8_t*)0x7fff001fef93 = t625;
    *(uint8_t*)0x7fff001fef92 = t626;
    *(uint8_t*)0x7fff001fef91 = t627;
    *(uint64_t*)0x7fff001fef90 = v13861;

    // 0x1425b9de4: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x24;
    *(uint8_t*)0x7fff001fee16 = 0x9d;
    *(uint8_t*)0x7fff001fee15 = 0x27;
    *(uint8_t*)0x7fff001fee14 = 0xd1;
    *(uint8_t*)0x7fff001fee13 = 0x27;
    *(uint8_t*)0x7fff001fee12 = 0xfa;
    *(uint8_t*)0x7fff001fee11 = 0xf5;
    *(uint64_t*)0x7fff001fee10 = v14027;

    // 0x1425b9e54: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t628;
    *(uint8_t*)0x7fff001fefb6 = t629;
    *(uint8_t*)0x7fff001fefb5 = t630;
    *(uint8_t*)0x7fff001fefb4 = t631;
    *(uint8_t*)0x7fff001fefb3 = t632;
    *(uint8_t*)0x7fff001fefb2 = t633;
    *(uint8_t*)0x7fff001fefb1 = t634;
    *(uint64_t*)0x7fff001fefb0 = v14157;

    // 0x1425b9ead: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t635;
    *(uint8_t*)0x7fff001fefde = t636;
    *(uint8_t*)0x7fff001fefdd = t637;
    *(uint8_t*)0x7fff001fefdc = t638;
    *(uint8_t*)0x7fff001fefdb = t639;
    *(uint8_t*)0x7fff001fefda = t640;
    *(uint8_t*)0x7fff001fefd9 = t641;
    *(uint64_t*)0x7fff001fefd8 = v14274;

    // 0x1425b9ed1: mov qword ptr [r14 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = t642;
    *(uint8_t*)0x7fff001fefe6 = t643;
    *(uint8_t*)0x7fff001fefe5 = t644;
    *(uint8_t*)0x7fff001fefe4 = t645;
    *(uint8_t*)0x7fff001fefe3 = t646;
    *(uint8_t*)0x7fff001fefe2 = t647;
    *(uint8_t*)0x7fff001fefe1 = t648;
    *(uint64_t*)0x7fff001fefe0 = v14315;

    // 0x1425b9ee2: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x5d;
    *(uint8_t*)0x7fff001fefee = 0x95;
    *(uint8_t*)0x7fff001fefed = 0x6d;
    *(uint8_t*)0x7fff001fefec = 0x22;
    *(uint8_t*)0x7fff001fefeb = 0x81;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0x88;
    *(uint64_t*)0x7fff001fefe8 = v14334;

    // 0x1425b9ef6: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x7d;
    *(uint8_t*)0x7fff001feff6 = 0xc2;
    *(uint8_t*)0x7fff001feff5 = 0x86;
    *(uint8_t*)0x7fff001feff4 = 0x5d;
    *(uint8_t*)0x7fff001feff3 = 0x3;
    *(uint8_t*)0x7fff001feff2 = 0x94;
    *(uint8_t*)0x7fff001feff1 = 0x20;
    *(uint64_t*)0x7fff001feff0 = v14349;

    // 0x1403e0425: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x1403e042a;

    // 0x1403e0432: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x1403e0436;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;
```
