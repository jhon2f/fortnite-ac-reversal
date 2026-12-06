# Devirtualized pseudocode — chain bdll_1803ad2a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ad2a2` |
| seed | `0xdb38d1ef44a9dd1f` |
| insns_emulated | `5052` |
| expected_insns | `1186` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x19e461f496f2744f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2423 |
| raw mem_writes | 7391 |
| stmts after lifting | 5170 |
| constant-only writes before fold | 3477 |
| constant-only writes after fold  | 3477 |
| byte-stores coalesced | 264 |
| stmts killed by DCE | 2650 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0xa1ffbbfdc2a0e82a
   rcx = 0x62a1ddfc64b0680f
   rdx = 0x32ce0b5b8e000000
   r12 = 0xd52c30f44f0de287
   r13 = 0xf168dd4e683cc8e3
   rsp = 0x7fff001fef78
   rip = 0x19e461f496f27451
```

## CSE common sub-expressions

```
    t1 = (v3417 + v3924)
    t2 = (v4305 * v3285)
    t3 = (v4311 - v4313)
    t4 = (v4343 & v4341)
    t5 = (0x4 + v4307)
    t6 = (v4352 & v4341)
    t7 = (v4361 >> 0x22)
    t8 = zext<?>(v4391)
    t9 = zext<?>(v4407)
   t10 = (v4408 << 0x22)
   t11 = (v4354 - v4329)
   t12 = (v4423 + v4416)
   t13 = (0x8 + v4363)
   t14 = (v4753 & v4755)
   t15 = zext<?>(v4776)
   t16 = zext<?>(v4779)
   t17 = (v4780 << 0x22)
   t18 = (v4788 | v4757)
   t19 = (v4329 - v4853)
   t20 = (v4853 - v4772)
   t21 = (v5108 + v5085)
   t22 = (v6783 >> 0x1b)
   t23 = (v6851 + v6849)
   t24 = (v6853 & v6855)
   t25 = zext<?>(v6874)
   t26 = zext<?>(v6877)
   t27 = (v6878 << 0x22)
   t28 = (v6886 | v6857)
   t29 = (v6851 + v7028)
   t30 = (v7045 & v6855)
   t31 = (v7060 * v6893)
   t32 = (v7062 - v6900)
   t33 = zext<?>(v7093)
   t34 = (v7094 << 0x22)
   t35 = (v7102 | v7053)
   t36 = (v7116 * v7109)
   t37 = (v7130 * v3285)
   t38 = (v7118 - v7122)
   t39 = (v7132 - v7122)
   t40 = (v6893 - v7122)
   t41 = (v7247 & v7249)
   t42 = (v7237 & v7249)
   t43 = (v7272 >> 0x24)
   t44 = zext<?>(v7283)
   t45 = zext<?>(v7299)
   t46 = zext<?>(v7323)
   t47 = (v7324 << 0x24)
   t48 = (v7348 & v7346)
   t49 = (v7350 - v7339)
   t50 = (v7365 + v7339)
   t51 = (v7377 * v7379)
   t52 = (v7379 - v7369)
   t53 = (v7381 - v7369)
   t54 = (v7467 * v7346)
   t55 = (v7469 + v7475)
   t56 = (v7471 + v7475)
   t57 = (v7557 - v7559)
   t58 = (v8942 * v8940)
   t59 = (v8948 >> 0x20)
   t60 = (v8957 >> 0x3c)
   t61 = (v8950 >> (zext<64>(extract<7:0>(v8959)) & 0x3f))
   t62 = (v8966 ^ v8944)
   t63 = (v8975 * v8940)
   t64 = (v8982 ^ v8776)
   t65 = (v8930 << 0x1b)
   t66 = (v9004 | v8764)
   t67 = (v8973 * v8997)
   t68 = (v9076 ^ v8938)
   t69 = zext<?>(v9100)
   t70 = zext<?>(v9105)
   t71 = (v12012 + v10219)
   t72 = (v12014 + v11994)
   t73 = (v13894 ^ v10206)
   t74 = (v13944 >> 0x1b)
   t75 = -(v14004)
   t76 = (v13984 - v14000)
   t77 = (v14042 + v14034)
   t78 = (v14330 + v9958)
   t79 = (v14473 - v14483)
   t80 = (v14973 - v14987)
   t81 = (v13937 & v10219)
   t82 = (v15005 - v15018)
   t83 = -(v15038)
   t84 = (v15066 - v15018)
   t85 = (v15073 - v15034)
   t86 = (v15097 + v15089)
   t87 = (v15034 + v15018)
   t88 = (v15189 - v15182)
   t89 = (v15241 + v15191)
   t90 = (v15378 + v15182)
   t91 = (v15331 - v15382)
   t92 = (v15398 + v15390)
   t93 = (v15408 + v15382)
   t94 = (v15443 ^ v10206)
   t95 = (v15451 - v15467)
   t96 = (v15809 + v12022)
   t97 = (v16469 << 0x1b)
   t98 = (v16475 | v16303)
   t99 = (v16491 * v16489)
  t100 = (v16497 >> 0x20)
  t101 = (v16506 >> 0x3c)
  t102 = (v16499 >> (zext<64>(extract<7:0>(v16508)) & 0x3f))
  t103 = (v16515 ^ v16493)
  t104 = (v16524 * v16489)
  t105 = (v16531 ^ v16482)
  t106 = (v16546 * v16535)
  t107 = (v16552 ^ v16548)
  t108 = (v16473 * v16535)
  t109 = (v16583 ^ v16522)
  t110 = (v16605 | v16587)
  t111 = (v16614 * v16535)
  t112 = (v16620 ^ v16616)
  t113 = (v16622 + v16554)
  t114 = zext<?>(v16645)
  t115 = (v16643 << (zext<64>(extract<7:0>(v16554)) & 0x3f))
  t116 = (v16655 * v16535)
  t117 = (v16661 ^ v16482)
  t118 = (v16663 ^ v16657)
  t119 = (v16677 * v16535)
  t120 = (v16683 - v16679)
  t121 = extract<63:56>(v2059)
  t122 = extract<55:48>(v2059)
  t123 = extract<47:40>(v2059)
  t124 = extract<39:32>(v2059)
  t125 = extract<31:24>(v2059)
  t126 = extract<23:16>(v2059)
  t127 = extract<15:8>(v2059)
  t128 = extract<63:56>(v2050)
  t129 = extract<55:48>(v2050)
  t130 = extract<47:40>(v2050)
  t131 = extract<39:32>(v2050)
  t132 = extract<31:24>(v2050)
  t133 = extract<23:16>(v2050)
  t134 = extract<15:8>(v2050)
  t135 = extract<63:56>(v2056)
  t136 = extract<55:48>(v2056)
  t137 = extract<47:40>(v2056)
  t138 = extract<39:32>(v2056)
  t139 = extract<31:24>(v2056)
  t140 = extract<23:16>(v2056)
  t141 = extract<15:8>(v2056)
  t142 = extract<63:56>(v2048)
  t143 = extract<55:48>(v2048)
  t144 = extract<47:40>(v2048)
  t145 = extract<39:32>(v2048)
  t146 = extract<31:24>(v2048)
  t147 = extract<23:16>(v2048)
  t148 = extract<15:8>(v2048)
  t149 = extract<63:56>(v2049)
  t150 = extract<55:48>(v2049)
  t151 = extract<47:40>(v2049)
  t152 = extract<39:32>(v2049)
  t153 = extract<31:24>(v2049)
  t154 = extract<23:16>(v2049)
  t155 = extract<15:8>(v2049)
  t156 = extract<63:56>(v2055)
  t157 = extract<55:48>(v2055)
  t158 = extract<47:40>(v2055)
  t159 = extract<39:32>(v2055)
  t160 = extract<31:24>(v2055)
  t161 = extract<23:16>(v2055)
  t162 = extract<15:8>(v2055)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2051)
  t171 = extract<55:48>(v2051)
  t172 = extract<47:40>(v2051)
  t173 = extract<39:32>(v2051)
  t174 = extract<31:24>(v2051)
  t175 = extract<23:16>(v2051)
  t176 = extract<15:8>(v2051)
  t177 = extract<63:56>(v2247)
  t178 = extract<55:48>(v2247)
  t179 = extract<47:40>(v2247)
  t180 = extract<39:32>(v2247)
  t181 = extract<31:24>(v2247)
  t182 = extract<23:16>(v2247)
  t183 = extract<15:8>(v2247)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2057)
  t199 = extract<55:48>(v2057)
  t200 = extract<47:40>(v2057)
  t201 = extract<39:32>(v2057)
  t202 = extract<31:24>(v2057)
  t203 = extract<23:16>(v2057)
  t204 = extract<15:8>(v2057)
  t205 = extract<63:56>(v3285)
  t206 = extract<55:48>(v3285)
  t207 = extract<47:40>(v3285)
  t208 = extract<39:32>(v3285)
  t209 = extract<31:24>(v3285)
  t210 = extract<23:16>(v3285)
  t211 = extract<15:8>(v3285)
  t212 = extract<63:56>(v3298)
  t213 = extract<55:48>(v3298)
  t214 = extract<47:40>(v3298)
  t215 = extract<39:32>(v3298)
  t216 = extract<31:24>(v3298)
  t217 = extract<23:16>(v3298)
  t218 = extract<15:8>(v3298)
  t219 = extract<63:56>(v3311)
  t220 = extract<55:48>(v3311)
  t221 = extract<47:40>(v3311)
  t222 = extract<39:32>(v3311)
  t223 = extract<31:24>(v3311)
  t224 = extract<23:16>(v3311)
  t225 = extract<15:8>(v3311)
  t226 = extract<63:56>(v3324)
  t227 = extract<55:48>(v3324)
  t228 = extract<47:40>(v3324)
  t229 = extract<39:32>(v3324)
  t230 = extract<31:24>(v3324)
  t231 = extract<23:16>(v3324)
  t232 = extract<15:8>(v3324)
  t233 = extract<63:56>(v3339)
  t234 = extract<55:48>(v3339)
  t235 = extract<47:40>(v3339)
  t236 = extract<39:32>(v3339)
  t237 = extract<31:24>(v3339)
  t238 = extract<23:16>(v3339)
  t239 = extract<15:8>(v3339)
  t240 = extract<63:56>(v3352)
  t241 = extract<55:48>(v3352)
  t242 = extract<47:40>(v3352)
  t243 = extract<39:32>(v3352)
  t244 = extract<31:24>(v3352)
  t245 = extract<23:16>(v3352)
  t246 = extract<15:8>(v3352)
  t247 = extract<63:56>(v3365)
  t248 = extract<55:48>(v3365)
  t249 = extract<47:40>(v3365)
  t250 = extract<39:32>(v3365)
  t251 = extract<31:24>(v3365)
  t252 = extract<23:16>(v3365)
  t253 = extract<15:8>(v3365)
  t254 = extract<63:56>(v3404)
  t255 = extract<55:48>(v3404)
  t256 = extract<47:40>(v3404)
  t257 = extract<39:32>(v3404)
  t258 = extract<31:24>(v3404)
  t259 = extract<23:16>(v3404)
  t260 = extract<15:8>(v3404)
  t261 = extract<63:56>(v3943)
  t262 = extract<55:48>(v3943)
  t263 = extract<47:40>(v3943)
  t264 = extract<39:32>(v3943)
  t265 = extract<31:24>(v3943)
  t266 = extract<23:16>(v3943)
  t267 = extract<15:8>(v3943)
  t268 = extract<63:56>(v4307)
  t269 = extract<55:48>(v4307)
  t270 = extract<47:40>(v4307)
  t271 = extract<39:32>(v4307)
  t272 = extract<31:24>(v4307)
  t273 = extract<23:16>(v4307)
  t274 = extract<15:8>(v4307)
  t275 = (v4354 - v4345)
  t276 = extract<31:0>(v4376)
  t277 = extract<63:56>(v4376)
  t278 = extract<55:48>(v4376)
  t279 = extract<47:40>(v4376)
  t280 = extract<39:32>(v4376)
  t281 = extract<31:24>(v4376)
  t282 = extract<23:16>(v4376)
  t283 = extract<15:8>(v4376)
  t284 = (v4391 + zext<?>(v4385))
  t285 = (v4757 - v4345)
  t286 = extract<31:0>(v4394)
  t287 = (v4776 + zext<?>(v4766))
  t288 = (v6857 - v6849)
  t289 = extract<31:0>(v6872)
  t290 = (v6874 + zext<?>(v6866))
  t291 = (v7053 - v7038)
  t292 = ((0x253b4318 + extract<31:0>(v6872)) + zext<?>(v7087))
  t293 = extract<31:0>(v7274)
  t294 = (v7258 - v7251)
  t295 = (extract<31:0>(v7274) + zext<?>(v7293))
  t296 = (v7299 - (v7283 + zext<?>(v7317)))
  t297 = extract<63:56>(v7573)
  t298 = extract<55:48>(v7573)
  t299 = extract<47:40>(v7573)
  t300 = extract<39:32>(v7573)
  t301 = extract<31:24>(v7573)
  t302 = extract<23:16>(v7573)
  t303 = extract<15:8>(v7573)
  t304 = extract<63:56>(v7695)
  t305 = extract<55:48>(v7695)
  t306 = extract<47:40>(v7695)
  t307 = extract<39:32>(v7695)
  t308 = extract<31:24>(v7695)
  t309 = extract<23:16>(v7695)
  t310 = extract<15:8>(v7695)
  t311 = extract<63:56>(v7214)
  t312 = extract<55:48>(v7214)
  t313 = extract<47:40>(v7214)
  t314 = extract<39:32>(v7214)
  t315 = extract<31:24>(v7214)
  t316 = extract<23:16>(v7214)
  t317 = extract<15:8>(v7214)
  t318 = extract<63:56>(v7459)
  t319 = extract<55:48>(v7459)
  t320 = extract<47:40>(v7459)
  t321 = extract<39:32>(v7459)
  t322 = extract<31:24>(v7459)
  t323 = extract<23:16>(v7459)
  t324 = extract<15:8>(v7459)
  t325 = extract<63:56>(v8282)
  t326 = extract<55:48>(v8282)
  t327 = extract<47:40>(v8282)
  t328 = extract<39:32>(v8282)
  t329 = extract<31:24>(v8282)
  t330 = extract<23:16>(v8282)
  t331 = extract<15:8>(v8282)
  t332 = extract<63:56>(v8295)
  t333 = extract<55:48>(v8295)
  t334 = extract<47:40>(v8295)
  t335 = extract<39:32>(v8295)
  t336 = extract<31:24>(v8295)
  t337 = extract<23:16>(v8295)
  t338 = extract<15:8>(v8295)
  t339 = extract<63:56>(v8474)
  t340 = extract<55:48>(v8474)
  t341 = extract<47:40>(v8474)
  t342 = extract<39:32>(v8474)
  t343 = extract<31:24>(v8474)
  t344 = extract<23:16>(v8474)
  t345 = extract<15:8>(v8474)
  t346 = extract<63:56>(v8770)
  t347 = extract<55:48>(v8770)
  t348 = extract<47:40>(v8770)
  t349 = extract<39:32>(v8770)
  t350 = extract<31:24>(v8770)
  t351 = extract<23:16>(v8770)
  t352 = extract<15:8>(v8770)
  t353 = extract<63:56>(v8794)
  t354 = extract<55:48>(v8794)
  t355 = extract<47:40>(v8794)
  t356 = extract<39:32>(v8794)
  t357 = extract<31:24>(v8794)
  t358 = extract<23:16>(v8794)
  t359 = extract<15:8>(v8794)
  t360 = extract<63:56>(v8790)
  t361 = extract<55:48>(v8790)
  t362 = extract<47:40>(v8790)
  t363 = extract<39:32>(v8790)
  t364 = extract<31:24>(v8790)
  t365 = extract<23:16>(v8790)
  t366 = extract<15:8>(v8790)
  t367 = extract<63:56>(v8748)
  t368 = extract<55:48>(v8748)
  t369 = extract<47:40>(v8748)
  t370 = extract<39:32>(v8748)
  t371 = extract<31:24>(v8748)
  t372 = extract<23:16>(v8748)
  t373 = extract<15:8>(v8748)
  t374 = extract<63:56>(v8804)
  t375 = extract<55:48>(v8804)
  t376 = extract<47:40>(v8804)
  t377 = extract<39:32>(v8804)
  t378 = extract<31:24>(v8804)
  t379 = extract<23:16>(v8804)
  t380 = extract<15:8>(v8804)
  t381 = extract<63:56>(v8782)
  t382 = extract<55:48>(v8782)
  t383 = extract<47:40>(v8782)
  t384 = extract<39:32>(v8782)
  t385 = extract<31:24>(v8782)
  t386 = extract<23:16>(v8782)
  t387 = extract<15:8>(v8782)
  t388 = extract<63:56>(v8776)
  t389 = extract<55:48>(v8776)
  t390 = extract<47:40>(v8776)
  t391 = extract<39:32>(v8776)
  t392 = extract<31:24>(v8776)
  t393 = extract<23:16>(v8776)
  t394 = extract<15:8>(v8776)
  t395 = -(v9080)
  t396 = (extract<31:0>(v8997) * 0xe34d7424)
  t397 = (0x254e151d ^ v9100)
  t398 = extract<63:56>(v9193)
  t399 = extract<55:48>(v9193)
  t400 = extract<47:40>(v9193)
  t401 = extract<39:32>(v9193)
  t402 = extract<31:24>(v9193)
  t403 = extract<23:16>(v9193)
  t404 = extract<15:8>(v9193)
  t405 = extract<63:56>(v9187)
  t406 = extract<55:48>(v9187)
  t407 = extract<47:40>(v9187)
  t408 = extract<39:32>(v9187)
  t409 = extract<31:24>(v9187)
  t410 = extract<23:16>(v9187)
  t411 = extract<15:8>(v9187)
  t412 = extract<63:56>(v9124)
  t413 = extract<55:48>(v9124)
  t414 = extract<47:40>(v9124)
  t415 = extract<39:32>(v9124)
  t416 = extract<31:24>(v9124)
  t417 = extract<23:16>(v9124)
  t418 = extract<15:8>(v9124)
  t419 = extract<63:56>(v9208)
  t420 = extract<55:48>(v9208)
  t421 = extract<47:40>(v9208)
  t422 = extract<39:32>(v9208)
  t423 = extract<31:24>(v9208)
  t424 = extract<23:16>(v9208)
  t425 = extract<15:8>(v9208)
  t426 = extract<63:56>(v9400)
  t427 = extract<55:48>(v9400)
  t428 = extract<47:40>(v9400)
  t429 = extract<39:32>(v9400)
  t430 = extract<31:24>(v9400)
  t431 = extract<23:16>(v9400)
  t432 = extract<15:8>(v9400)
  t433 = extract<63:56>(v9196)
  t434 = extract<55:48>(v9196)
  t435 = extract<47:40>(v9196)
  t436 = extract<39:32>(v9196)
  t437 = extract<31:24>(v9196)
  t438 = extract<23:16>(v9196)
  t439 = extract<15:8>(v9196)
  t440 = extract<63:56>(v9202)
  t441 = extract<55:48>(v9202)
  t442 = extract<47:40>(v9202)
  t443 = extract<39:32>(v9202)
  t444 = extract<31:24>(v9202)
  t445 = extract<23:16>(v9202)
  t446 = extract<15:8>(v9202)
  t447 = extract<63:56>(v9190)
  t448 = extract<55:48>(v9190)
  t449 = extract<47:40>(v9190)
  t450 = extract<39:32>(v9190)
  t451 = extract<31:24>(v9190)
  t452 = extract<23:16>(v9190)
  t453 = extract<15:8>(v9190)
  t454 = extract<63:56>(v9958)
  t455 = extract<55:48>(v9958)
  t456 = extract<47:40>(v9958)
  t457 = extract<39:32>(v9958)
  t458 = extract<31:24>(v9958)
  t459 = extract<23:16>(v9958)
  t460 = extract<15:8>(v9958)
  t461 = extract<63:56>(v10141)
  t462 = extract<55:48>(v10141)
  t463 = extract<47:40>(v10141)
  t464 = extract<39:32>(v10141)
  t465 = extract<31:24>(v10141)
  t466 = extract<23:16>(v10141)
  t467 = extract<15:8>(v10141)
  t468 = extract<63:56>(v10154)
  t469 = extract<55:48>(v10154)
  t470 = extract<47:40>(v10154)
  t471 = extract<39:32>(v10154)
  t472 = extract<31:24>(v10154)
  t473 = extract<23:16>(v10154)
  t474 = extract<15:8>(v10154)
  t475 = extract<63:56>(v10206)
  t476 = extract<55:48>(v10206)
  t477 = extract<47:40>(v10206)
  t478 = extract<39:32>(v10206)
  t479 = extract<31:24>(v10206)
  t480 = extract<23:16>(v10206)
  t481 = extract<15:8>(v10206)
  t482 = extract<63:56>(v10219)
  t483 = extract<55:48>(v10219)
  t484 = extract<47:40>(v10219)
  t485 = extract<39:32>(v10219)
  t486 = extract<31:24>(v10219)
  t487 = extract<23:16>(v10219)
  t488 = extract<15:8>(v10219)
  t489 = extract<63:56>(v12022)
  t490 = extract<55:48>(v12022)
  t491 = extract<47:40>(v12022)
  t492 = extract<39:32>(v12022)
  t493 = extract<31:24>(v12022)
  t494 = extract<23:16>(v12022)
  t495 = extract<15:8>(v12022)
  t496 = extract<63:56>(v12030)
  t497 = extract<55:48>(v12030)
  t498 = extract<47:40>(v12030)
  t499 = extract<39:32>(v12030)
  t500 = extract<31:24>(v12030)
  t501 = extract<23:16>(v12030)
  t502 = extract<15:8>(v12030)
  t503 = extract<63:56>(v14120)
  t504 = extract<55:48>(v14120)
  t505 = extract<47:40>(v14120)
  t506 = extract<39:32>(v14120)
  t507 = extract<31:24>(v14120)
  t508 = extract<23:16>(v14120)
  t509 = extract<15:8>(v14120)
  t510 = extract<63:56>(v15159)
  t511 = extract<55:48>(v15159)
  t512 = extract<47:40>(v15159)
  t513 = extract<39:32>(v15159)
  t514 = extract<31:24>(v15159)
  t515 = extract<23:16>(v15159)
  t516 = extract<15:8>(v15159)
  t517 = extract<63:56>(v15422)
  t518 = extract<55:48>(v15422)
  t519 = extract<47:40>(v15422)
  t520 = extract<39:32>(v15422)
  t521 = extract<31:24>(v15422)
  t522 = extract<23:16>(v15422)
  t523 = extract<15:8>(v15422)
  t524 = extract<63:56>(v15813)
  t525 = extract<55:48>(v15813)
  t526 = extract<47:40>(v15813)
  t527 = extract<39:32>(v15813)
  t528 = extract<31:24>(v15813)
  t529 = extract<23:16>(v15813)
  t530 = extract<15:8>(v15813)
  t531 = extract<63:56>(v16309)
  t532 = extract<55:48>(v16309)
  t533 = extract<47:40>(v16309)
  t534 = extract<39:32>(v16309)
  t535 = extract<31:24>(v16309)
  t536 = extract<23:16>(v16309)
  t537 = extract<15:8>(v16309)
  t538 = extract<63:56>(v16333)
  t539 = extract<55:48>(v16333)
  t540 = extract<47:40>(v16333)
  t541 = extract<39:32>(v16333)
  t542 = extract<31:24>(v16333)
  t543 = extract<23:16>(v16333)
  t544 = extract<15:8>(v16333)
  t545 = extract<63:56>(v16329)
  t546 = extract<55:48>(v16329)
  t547 = extract<47:40>(v16329)
  t548 = extract<39:32>(v16329)
  t549 = extract<31:24>(v16329)
  t550 = extract<23:16>(v16329)
  t551 = extract<15:8>(v16329)
  t552 = extract<63:56>(v16287)
  t553 = extract<55:48>(v16287)
  t554 = extract<47:40>(v16287)
  t555 = extract<39:32>(v16287)
  t556 = extract<31:24>(v16287)
  t557 = extract<23:16>(v16287)
  t558 = extract<15:8>(v16287)
  t559 = extract<63:56>(v16343)
  t560 = extract<55:48>(v16343)
  t561 = extract<47:40>(v16343)
  t562 = extract<39:32>(v16343)
  t563 = extract<31:24>(v16343)
  t564 = extract<23:16>(v16343)
  t565 = extract<15:8>(v16343)
  t566 = extract<63:56>(v16321)
  t567 = extract<55:48>(v16321)
  t568 = extract<47:40>(v16321)
  t569 = extract<39:32>(v16321)
  t570 = extract<31:24>(v16321)
  t571 = extract<23:16>(v16321)
  t572 = extract<15:8>(v16321)
  t573 = extract<63:56>(v16561)
  t574 = extract<55:48>(v16561)
  t575 = extract<47:40>(v16561)
  t576 = extract<39:32>(v16561)
  t577 = extract<31:24>(v16561)
  t578 = extract<23:16>(v16561)
  t579 = extract<15:8>(v16561)
  t580 = (v16607 - v16622)
  t581 = extract<31:0>(v16554)
  t582 = extract<7:0>(v16679)
  t583 = (0x2 * extract<7:0>(v16679))
  t584 = (0x3 * extract<7:0>(v16679))
  t585 = (0x4 * extract<7:0>(v16679))
  t586 = (0x5 * extract<7:0>(v16679))
  t587 = (0x6 * extract<7:0>(v16679))
  t588 = (0x7 * extract<7:0>(v16679))
  t589 = (0x8 * extract<7:0>(v16679))
  t590 = (0x9 * extract<7:0>(v16679))
  t591 = (0xa * extract<7:0>(v16679))
  t592 = (0xb * extract<7:0>(v16679))
  t593 = (0xc * extract<7:0>(v16679))
  t594 = (0xd * extract<7:0>(v16679))
  t595 = (0xe * extract<7:0>(v16679))
  t596 = (0xf * extract<7:0>(v16679))
  t597 = (0x10 * extract<7:0>(v16679))
  t598 = (0x11 * extract<7:0>(v16679))
  t599 = (0x12 * extract<7:0>(v16679))
  t600 = (0x13 * extract<7:0>(v16679))
  t601 = (0x14 * extract<7:0>(v16679))
  t602 = (0x15 * extract<7:0>(v16679))
  t603 = (0x16 * extract<7:0>(v16679))
  t604 = (0x17 * extract<7:0>(v16679))
  t605 = (0x18 * extract<7:0>(v16679))
  t606 = (0x19 * extract<7:0>(v16679))
  t607 = (0x1a * extract<7:0>(v16679))
  t608 = (0x1b * extract<7:0>(v16679))
  t609 = (0x1c * extract<7:0>(v16679))
  t610 = (0x1d * extract<7:0>(v16679))
  t611 = (0x1e * extract<7:0>(v16679))
  t612 = (0x1f * extract<7:0>(v16679))
  t613 = (0x20 * extract<7:0>(v16679))
  t614 = (0x21 * extract<7:0>(v16679))
  t615 = (0x22 * extract<7:0>(v16679))
  t616 = (0x23 * extract<7:0>(v16679))
  t617 = (0x24 * extract<7:0>(v16679))
  t618 = (0x25 * extract<7:0>(v16679))
  t619 = (0x26 * extract<7:0>(v16679))
  t620 = (0x27 * extract<7:0>(v16679))
  t621 = (0x28 * extract<7:0>(v16679))
  t622 = (0x29 * extract<7:0>(v16679))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a470d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181131f0b: mov rbp, rsp
    rbp = v2770;

    // 0x181131f1d: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x181131f2f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x181131f8a: mov rbx, rcx
    rbx = v2880;

    // 0x181131f98: mov r14, rax
    r14 = v2901;

    // 0x181131fac: mov r9, r10
    r9 = v2794;

    // 0x181131faf: xor r9, rdx
    r9 = v2922;

    // 0x181131fb6: mov rcx, r9
    rcx = v2933;

    // 0x181131fbd: mov rax, r9
    rax = v2933;

    // 0x181131fd8: mov r9, r10
    r9 = v2794;

    // 0x181131fdb: mov r11, r10
    r11 = v2794;

    // 0x181131fde: xor r9, rdx
    r9 = v2973;

    // 0x181131fe5: mov rcx, r9
    rcx = v2986;

    // 0x181131fec: mov r10, r9
    r10 = v2986;

    // 0x181132017: mov r10, r11
    r10 = v2977;

    // 0x18113201a: mov r13, r11
    r13 = v2977;

    // 0x181132024: xor r10, rdx
    r10 = v3042;

    // 0x18113202b: mov rcx, r10
    rcx = v3066;

    // 0x181132032: mov r11, r10
    r11 = v3066;

    // 0x181132069: mov r10, r13
    r10 = v3046;

    // 0x18113206c: xor r10, r9
    r10 = v3149;

    // 0x181132073: mov rcx, r10
    rcx = v3160;

    // 0x18113207a: mov r11, r10
    r11 = v3160;

    // 0x1811320a5: mov rax, rcx
    rax = v3221;

    // 0x1811320c8: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1811320d4: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1811320df: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1811320eb: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1811320fa: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x181132109: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181132115: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18113211d: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x181132129: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181132138: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x181132165: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x181132174: mov r13, qword ptr [r12 + 0x38]
    r13 = v2050;

    // 0x18113219f: mov r9, qword ptr [rbp - 0x10]
    r9 = v2834;

    // 0x1811321a7: add rcx, r8
    rcx = v3465;

    // 0x1811321d0: mov rsi, rdi
    rsi = v3519;

    // 0x1811321ea: add rcx, r8
    rcx = v3551;

    // 0x18113220f: mov rsi, rdi
    rsi = v3519;

    // 0x181132229: add rcx, r8
    rcx = v3615;

    // 0x181132244: mov rsi, r8
    rsi = v3633;

    // 0x181132247: xor rsi, r10
    rsi = v3635;

    // 0x18113224e: mov rcx, rsi
    rcx = v3646;

    // 0x181132255: mov r9, rsi
    r9 = v3646;

    // 0x18113226c: mov rbx, r8
    rbx = v3633;

    // 0x18113226f: xor rbx, r11
    rbx = v3682;

    // 0x181132276: mov rcx, rbx
    rcx = v3693;

    // 0x18113227d: mov rsi, rbx
    rsi = v3693;

    // 0x18113229f: mov r11, r8
    r11 = v3633;

    // 0x1811322a2: xor r11, r10
    r11 = v3744;

    // 0x1811322a9: mov rcx, r11
    rcx = v3755;

    // 0x1811322b0: mov rbx, r11
    rbx = v3755;

    // 0x1811322eb: mov r10, r8
    r10 = v3633;

    // 0x1811322ee: xor r10, r9
    r10 = v3827;

    // 0x1811322f5: mov rcx, r10
    rcx = v3838;

    // 0x1811322fc: mov rbx, r10
    rbx = v3838;

    // 0x181132345: add r13, rax
    r13 = t1;

    // 0x181132359: mov rax, r15
    rax = v2806;

    // 0x181132381: mov r11, r8
    r11 = v3633;

    // 0x181132388: mov r14, r8
    r14 = v3633;

    // 0x1811323a1: sub r15, r8
    r15 = v4043;

    // 0x1811323e4: imul r10, r8
    r10 = v3998;

    // 0x1811323f4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2834;

    // 0x1811323fc: add rcx, r9
    rcx = v4206;

    // 0x181132438: add rcx, r8
    rcx = v4270;

    // 0x181132445: mov rax, qword ptr [rbp - 0xa0]
    rax = v3569;

    // 0x18113245a: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t2;

    // 0x181132462: mov rcx, rdx
    rcx = v4307;

    // 0x18113246c: sub rcx, r9
    rcx = t3;

    // 0x18113247e: mov r8, r11
    r8 = v4329;

    // 0x18113248e: mov rdi, rdx
    rdi = v4307;

    // 0x181132491: and rdi, rcx
    rdi = t4;

    // 0x181132494: lea r9, [rdx + 4]
    r9 = t5;

    // 0x181132498: and r9, rcx
    r9 = t6;

    // 0x18113249b: mov rcx, rdx
    rcx = v4307;

    // 0x18113249e: mov rbx, rdx
    rbx = v4307;

    // 0x1811324a8: shr rcx, 0x22
    rcx = t7;

    // 0x1811324af: mov r14d, ecx
    r14 = t8;

    // 0x1811324b2: mov rdx, rcx
    rdx = v4376;

    // 0x1811324bc: adc r14d, 0
    r14 = t9;

    // 0x1811324c0: shl r14, 0x22
    r14 = t10;

    // 0x1811324c4: sub r9, r11
    r9 = t11;

    // 0x1811324d8: mov rax, r10
    rax = v4327;

    // 0x1811324db: mov r12, r10
    r12 = v4327;

    // 0x1811324de: xor r12, r15
    r12 = v4431;

    // 0x1811324e5: mov rcx, r12
    rcx = v4455;

    // 0x1811324ec: mov r10, r12
    r10 = v4455;

    // 0x1811324f6: add r9, r14
    r9 = t12;

    // 0x18113250a: mov r15, rax
    r15 = v4444;

    // 0x18113250d: xor r15, r14
    r15 = v4503;

    // 0x181132514: mov rcx, r15
    rcx = v4514;

    // 0x18113251b: mov r12, r15
    r12 = v4514;

    // 0x181132546: mov r12, rax
    r12 = v4444;

    // 0x181132549: xor r12, r14
    r12 = v4570;

    // 0x181132550: mov rcx, r12
    rcx = v4581;

    // 0x181132557: mov r13, r12
    r13 = v4581;

    // 0x18113258c: mov r12, rax
    r12 = v4444;

    // 0x18113258f: xor r12, r15
    r12 = v4653;

    // 0x181132596: mov rcx, r12
    rcx = v4664;

    // 0x18113259d: mov r13, r12
    r13 = v4664;

    // 0x1811325a4: shr r13, cl
    r13 = v4679;

    // 0x1811325cc: add r10, r8
    r10 = v4333;

    // 0x1811325d3: lea r14, [rbx + 8]
    r14 = t13;

    // 0x1811325e1: and r14, rcx
    r14 = t14;

    // 0x1811325f2: mov r8d, edx
    r8 = t15;

    // 0x1811325f5: adc r8d, 0
    r8 = t16;

    // 0x1811325f9: shl r8, 0x22
    r8 = t17;

    // 0x1811325fd: mov r9, rdi
    r9 = v4774;

    // 0x181132604: or r9, rax
    r9 = v4444;

    // 0x181132607: mov rbx, rax
    rbx = v4444;

    // 0x181132614: mov r12, r9
    r12 = v4804;

    // 0x181132617: xor r12, r15
    r12 = v4813;

    // 0x18113261e: mov rcx, r12
    rcx = v4824;

    // 0x181132625: mov r10, r12
    r10 = v4824;

    // 0x18113262f: or r8, r14
    r8 = t18;

    // 0x181132643: mov r15, r9
    r15 = v4804;

    // 0x181132646: xor r15, r14
    r15 = v4871;

    // 0x18113264d: mov rcx, r15
    rcx = v4882;

    // 0x181132654: mov r12, r15
    r12 = v4882;

    // 0x18113267f: mov r12, r9
    r12 = v4804;

    // 0x181132682: xor r12, r15
    r12 = v4938;

    // 0x181132689: mov rcx, r12
    rcx = v4949;

    // 0x181132690: mov r13, r12
    r13 = v4949;

    // 0x1811326bb: xor r9, r12
    r9 = v5005;

    // 0x1811326c2: mov rcx, r9
    rcx = v5014;

    // 0x1811326c9: mov r13, r9
    r13 = v5014;

    // 0x1811326ed: sub r11, r8
    r11 = t19;

    // 0x1811326f0: sub r8, rsi
    r8 = t20;

    // 0x1811326fe: imul rax, r11
    rax = v5077;

    // 0x181132702: mov r10, rax
    r10 = v5104;

    // 0x18113270f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2977;

    // 0x181132716: mov r9, rdx
    r9 = v5112;

    // 0x181132719: xor r9, rsi
    r9 = v5110;

    // 0x181132720: mov rcx, r9
    rcx = v5123;

    // 0x181132727: mov rax, r9
    rax = v5123;

    // 0x18113272e: shr rax, cl
    rax = v5138;

    // 0x181132731: add r10, r8
    r10 = t21;

    // 0x181132734: mov r11, r10
    r11 = v5152;

    // 0x181132752: mov r10, rcx
    r10 = v5171;

    // 0x181132755: mov rdx, rcx
    rdx = v5171;

    // 0x181132758: xor r10, r8
    r10 = v5175;

    // 0x18113275f: mov rcx, r10
    rcx = v5188;

    // 0x181132766: mov r9, r10
    r9 = v5188;

    // 0x181132790: mov r8, rdx
    r8 = v5179;

    // 0x181132793: mov r10, rdx
    r10 = v5179;

    // 0x181132796: xor r8, rsi
    r8 = v5250;

    // 0x18113279d: mov rcx, r8
    rcx = v5263;

    // 0x1811327a4: mov rdx, r8
    rdx = v5263;

    // 0x1811327b5: mov r13, qword ptr [rbp - 0x10]
    r13 = v2834;

    // 0x1811327d6: mov r8, qword ptr [rbp - 0x40]
    r8 = v2806;

    // 0x1811327eb: sub r12, rsi
    r12 = v5354;

    // 0x18113281a: mov r11, r10
    r11 = v5254;

    // 0x18113281d: xor r10, r9
    r10 = v5404;

    // 0x181132824: mov rcx, r10
    rcx = v5415;

    // 0x18113282b: mov r14, r10
    r14 = v5415;

    // 0x181132864: mov r14, r11
    r14 = v5406;

    // 0x18113286b: xor r14, r10
    r14 = v5491;

    // 0x181132872: mov rcx, r14
    rcx = v5513;

    // 0x181132879: mov r15, r14
    r15 = v5513;

    // 0x1811328b5: mov rax, r11
    rax = v5406;

    // 0x1811328b8: xor rax, r15
    rax = v5596;

    // 0x1811328bf: mov rcx, rax
    rcx = v5607;

    // 0x1811328c6: mov r14, rax
    r14 = v5607;

    // 0x1811328d0: mov r11, r10
    r11 = v5594;

    // 0x1811328ee: add r12, rsi
    r12 = v5330;

    // 0x1811328f1: mov r15, rbx
    r15 = v4811;

    // 0x1811328f4: mov rax, rbx
    rax = v4811;

    // 0x1811328fb: or rax, rdi
    rax = v4774;

    // 0x1811328fe: sub r14, r12
    r14 = v5674;

    // 0x18113290b: mov r10, rax
    r10 = v5711;

    // 0x18113290e: xor r10, r9
    r10 = v5726;

    // 0x181132915: mov rcx, r10
    rcx = v5737;

    // 0x18113291c: mov r8, r10
    r8 = v5737;

    // 0x181132944: mov r10, rax
    r10 = v5711;

    // 0x181132947: xor r10, r9
    r10 = v5787;

    // 0x18113294e: mov rcx, r10
    rcx = v5798;

    // 0x181132955: mov rdi, r10
    rdi = v5798;

    // 0x181132995: mov r9, rax
    r9 = v5711;

    // 0x181132998: xor r9, r8
    r9 = v5887;

    // 0x18113299f: mov rcx, r9
    rcx = v5898;

    // 0x1811329a6: mov r10, r9
    r10 = v5898;

    // 0x1811329e8: mov r10, rax
    r10 = v5711;

    // 0x1811329eb: xor r10, r9
    r10 = v5992;

    // 0x1811329f2: mov rcx, r10
    rcx = v6003;

    // 0x1811329f9: mov r14, r10
    r14 = v6003;

    // 0x181132a3d: xor rax, r9
    rax = v6090;

    // 0x181132a44: mov rcx, rax
    rcx = v6099;

    // 0x181132a4b: mov r10, rax
    r10 = v6099;

    // 0x181132a69: mov r9, r10
    r9 = v6146;

    // 0x181132a6c: sub r9, r12
    r9 = v6164;

    // 0x181132a6f: sub r9, rbx
    r9 = v6166;

    // 0x181132a7c: mov rsi, r15
    rsi = v5700;

    // 0x181132a7f: mov r10, r15
    r10 = v5700;

    // 0x181132a82: xor r10, rax
    r10 = v6182;

    // 0x181132a89: mov rcx, r10
    rcx = v6195;

    // 0x181132a90: mov r8, r10
    r8 = v6195;

    // 0x181132ab8: mov r9, r15
    r9 = v5700;

    // 0x181132abb: xor r9, rax
    r9 = v6245;

    // 0x181132ac2: mov rcx, r9
    rcx = v6256;

    // 0x181132ac9: mov r10, r9
    r10 = v6256;

    // 0x181132b0b: mov r10, r15
    r10 = v5700;

    // 0x181132b0e: xor r10, r9
    r10 = v6348;

    // 0x181132b15: mov rcx, r10
    rcx = v6359;

    // 0x181132b1c: mov r14, r10
    r14 = v6359;

    // 0x181132b55: mov r14, r15
    r14 = v5700;

    // 0x181132b58: xor r14, r10
    r14 = v6441;

    // 0x181132b5f: mov rcx, r14
    rcx = v6452;

    // 0x181132b66: mov r15, r14
    r15 = v6452;

    // 0x181132b94: mov r15, rax
    r15 = v6520;

    // 0x181132ba1: xor rsi, r10
    rsi = v6529;

    // 0x181132ba8: mov rcx, rsi
    rcx = v6538;

    // 0x181132baf: mov r14, rsi
    r14 = v6538;

    // 0x181132bc6: sub r14, r12
    r14 = v6585;

    // 0x181132bc9: sub r14, rbx
    r14 = v6592;

    // 0x181132bcc: sub r14, rdi
    r14 = v6600;

    // 0x181132bdc: add r12, qword ptr [rbp - 0xb0]
    r12 = v3272;

    // 0x181132be3: add r12, rbx
    r12 = v6626;

    // 0x181132be6: add r12, rdi
    r12 = v6634;

    // 0x181132be9: mov rax, r15
    rax = v6567;

    // 0x181132c01: add r12, rcx
    r12 = v6669;

    // 0x181132c19: mov rdx, rcx
    rdx = v6698;

    // 0x181132c23: or r11, qword ptr [rbp - 0x18]
    r11 = v5645;

    // 0x181132c2b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5336;

    // 0x181132c2f: mov r15, rbx
    r15 = v6737;

    // 0x181132c32: or r15, rax
    r15 = v6650;

    // 0x181132c35: or r15, r11
    r15 = v6719;

    // 0x181132c38: mov rax, qword ptr [rbp - 0x40]
    rax = v2806;

    // 0x181132c44: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4230;

    // 0x181132c4e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3324;

    // 0x181132c52: shr r8, cl
    r8 = t22;

    // 0x181132c55: mov rax, qword ptr [rbp - 0x50]
    rax = v3943;

    // 0x181132c5d: add rax, rdx
    rax = v6706;

    // 0x181132c64: sub r8, rdi
    r8 = v6785;

    // 0x181132c67: mov rax, qword ptr [rbp - 0x20]
    rax = v4165;

    // 0x181132c6b: or rax, qword ptr [rbp - 0x48]
    rax = v6825;

    // 0x181132c73: imul r8, rax
    r8 = v6817;

    // 0x181132c7c: mov rax, qword ptr [rbp - 0x110]
    rax = v4307;

    // 0x181132c83: lea r9, [rax + rcx]
    r9 = t23;

    // 0x181132c91: and r9, r11
    r9 = t24;

    // 0x181132c97: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4376;

    // 0x181132c9e: mov esi, edx
    rsi = t25;

    // 0x181132ca0: adc esi, 0
    rsi = t26;

    // 0x181132ca3: shl rsi, 0x22
    rsi = t27;

    // 0x181132ca7: or rsi, r9
    rsi = t28;

    // 0x181132caa: add r8, rdi
    r8 = v6845;

    // 0x181132cb7: mov r12, qword ptr [rbp - 0x80]
    r12 = v5406;

    // 0x181132cbb: mov r9, r12
    r9 = v6910;

    // 0x181132cbe: xor r9, rdi
    r9 = v6908;

    // 0x181132cc5: mov rcx, r9
    rcx = v6921;

    // 0x181132ccc: mov r10, r9
    r10 = v6921;

    // 0x181132ce3: xor r12, r14
    r12 = v6957;

    // 0x181132cea: mov rcx, r12
    rcx = v6966;

    // 0x181132cf1: mov r13, r12
    r13 = v6966;

    // 0x181132d23: mov r10, rdi
    r10 = v7028;

    // 0x181132d29: add rax, rdi
    rax = t29;

    // 0x181132d2c: and rax, r11
    rax = t30;

    // 0x181132d39: imul rcx, rsi
    rcx = t31;

    // 0x181132d3d: sub rcx, r8
    rcx = t32;

    // 0x181132d4b: adc edi, edx
    rdi = t33;

    // 0x181132d4d: shl rdi, 0x22
    rdi = t34;

    // 0x181132d51: or rdi, rax
    rdi = t35;

    // 0x181132d5e: imul r14, rdi
    r14 = t36;

    // 0x181132d62: add rcx, r8
    rcx = v6900;

    // 0x181132d6f: imul rdi, qword ptr [rbp - 0xa8]
    rdi = t37;

    // 0x181132d77: sub r14, rcx
    r14 = t38;

    // 0x181132d7f: sub rdi, rcx
    rdi = t39;

    // 0x181132d82: sub rdi, r14
    rdi = v7148;

    // 0x181132d85: sub rsi, rcx
    rsi = t40;

    // 0x181132d88: sub rsi, r14
    rsi = v7164;

    // 0x181132d8b: add r14, rcx
    r14 = v7122;

    // 0x181132d96: sub rsi, rdi
    rsi = v7172;

    // 0x181132d99: add r14, rdi
    r14 = v7180;

    // 0x181132d9c: mov rax, qword ptr [rbp - 0x78]
    rax = v6567;

    // 0x181132da4: add r14, rsi
    r14 = v7200;

    // 0x181132da7: mov r12, qword ptr [rbp - 0x90]
    r12 = v4230;

    // 0x181132dae: mov rcx, r12
    rcx = v7222;

    // 0x181132db1: mov r9, qword ptr [rbp - 0x148]
    r9 = v3365;

    // 0x181132db8: or rcx, r9
    rcx = v7226;

    // 0x181132dbb: lea rsi, [r12 + r9]
    rsi = v7226;

    // 0x181132dbf: mov rdi, rsi
    rdi = v7235;

    // 0x181132dc5: mov rcx, r9
    rcx = v7226;

    // 0x181132dd2: and rcx, rbx
    rcx = t41;

    // 0x181132dd5: and rdi, rbx
    rdi = t42;

    // 0x181132ddc: mov r8, r9
    r8 = v7226;

    // 0x181132ddf: shr r8, 0x24
    r8 = t43;

    // 0x181132de6: or r10d, r8d
    r10 = t44;

    // 0x181132dec: adc r12d, r8d
    r12 = t45;

    // 0x181132df5: sbb r12d, r10d
    r12 = t46;

    // 0x181132df8: shl r12, 0x24
    r12 = t47;

    // 0x181132dfc: or r12, rsi
    r12 = v7332;

    // 0x181132dff: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3324;

    // 0x181132e03: mov r8, r9
    r8 = v7226;

    // 0x181132e06: and r8, rdi
    r8 = t48;

    // 0x181132e09: sub r8, r12
    r8 = t49;

    // 0x181132e0c: imul r8, qword ptr [rbp - 0x20]
    r8 = v7357;

    // 0x181132e11: add r8, r12
    r8 = t50;

    // 0x181132e1e: mov r11, qword ptr [rbp - 0x158]
    r11 = v3298;

    // 0x181132e25: imul rcx, r11
    rcx = t51;

    // 0x181132e29: sub r11, r8
    r11 = t52;

    // 0x181132e2c: mov rsi, r11
    rsi = v7385;

    // 0x181132e2f: mov r10, qword ptr [rbp - 0x38]
    r10 = v5336;

    // 0x181132e37: sub rcx, r8
    rcx = t53;

    // 0x181132e3a: add r8, rsi
    r8 = v7369;

    // 0x181132e3d: sub rcx, rsi
    rcx = v7401;

    // 0x181132e40: sub r11, rsi
    r11 = v7385;

    // 0x181132e43: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6719;

    // 0x181132e4b: add r8, rcx
    r8 = v7409;

    // 0x181132e4e: sub r11, rcx
    r11 = v7425;

    // 0x181132e55: add r11, r8
    r11 = v7439;

    // 0x181132e62: mov rsi, rdi
    rsi = v7346;

    // 0x181132e65: imul rcx, rdi
    rcx = t54;

    // 0x181132e69: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3924;

    // 0x181132e70: add rsi, rdi
    rsi = t55;

    // 0x181132e73: add rcx, rdi
    rcx = t56;

    // 0x181132e76: mov r9, r10
    r9 = v7395;

    // 0x181132e7d: sub rcx, r9
    rcx = v7485;

    // 0x181132e80: sub rsi, r9
    rsi = v7477;

    // 0x181132e83: add r9, qword ptr [rbp - 0xc8]
    r9 = v6698;

    // 0x181132e8e: sub rsi, rcx
    rsi = v7507;

    // 0x181132e91: add r9, rcx
    r9 = v7515;

    // 0x181132e98: mov rdi, rax
    rdi = v7208;

    // 0x181132e9b: add r9, rsi
    r9 = v7535;

    // 0x181132e9e: mov rax, qword ptr [rbp - 0x58]
    rax = v3339;

    // 0x181132ea2: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3311;

    // 0x181132ea9: sub rax, rsi
    rax = t57;

    // 0x181132eb0: add rax, rsi
    rax = v7559;

    // 0x181132eb7: mov rax, qword ptr [rbp - 0x100]
    rax = v5471;

    // 0x181132ecf: mov rax, qword ptr [rbp - 0xe8]
    rax = v5963;

    // 0x181132ef0: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5305;

    // 0x181132f19: imul rcx, rax
    rcx = v7679;

    // 0x181132f2a: imul rax, qword ptr [rbp - 0x170]
    rax = v3352;

    // 0x181132f36: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3391;

    // 0x181132f4e: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3378;

    // 0x181132f6e: mov rax, qword ptr [rbp - 0x10]
    rax = v2834;

    // 0x181132f80: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6335;

    // 0x181132f8c: mov rax, qword ptr [rbp - 0x18]
    rax = v5645;

    // 0x181132f9d: mov rax, rbx
    rax = v7822;

    // 0x181132fa3: mov r15, rdx
    r15 = v7836;

    // 0x181132fa6: add r15, rsi
    r15 = v7829;

    // 0x181132fa9: add rax, qword ptr [rbp - 0x180]
    rax = v2880;

    // 0x181132fbb: mov rax, qword ptr [rbp - 0x98]
    rax = v2977;

    // 0x181132fc2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3569;

    // 0x181132fc9: sub rax, rcx
    rax = v7877;

    // 0x181132fd6: add rdi, rax
    rdi = v7889;

    // 0x181132fdd: add rdi, rcx
    rdi = v7879;

    // 0x181132ffb: sub rax, rdi
    rax = v7922;

    // 0x181133015: mov r13, r8
    r13 = v7639;

    // 0x181133018: xor r13, r12
    r13 = v7944;

    // 0x18113301f: mov rcx, r13
    rcx = v7955;

    // 0x181133026: mov rax, r13
    rax = v7955;

    // 0x18113303a: mov rdx, r8
    rdx = v7639;

    // 0x18113303d: xor rdx, r10
    rdx = v7984;

    // 0x181133044: mov rcx, rdx
    rcx = v7995;

    // 0x18113304b: mov rsi, rdx
    rsi = v7995;

    // 0x18113307d: mov r10, r8
    r10 = v7639;

    // 0x181133080: xor r10, rax
    r10 = v8062;

    // 0x181133087: mov rcx, r10
    rcx = v8073;

    // 0x18113308e: mov r12, r10
    r12 = v8073;

    // 0x1811330af: or r10, rdx
    r10 = v8055;

    // 0x1811330bc: xor r8, rax
    r8 = v8136;

    // 0x1811330c3: mov rcx, r8
    rcx = v8145;

    // 0x1811330ca: mov rdx, r8
    rdx = v8145;

    // 0x1811330eb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5645;

    // 0x1811330f5: or rcx, r10
    rcx = v8129;

    // 0x1811330f8: mov r12, qword ptr [rbp - 0x150]
    r12 = v2673;

    // 0x1811330ff: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6677;

    // 0x18113310a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6798;

    // 0x181133128: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7573;

    // 0x181133134: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7695;

    // 0x181133148: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7850;

    // 0x181133157: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5406;

    // 0x18113315b: mov rcx, rdx
    rcx = v8334;

    // 0x181133165: or rax, rcx
    rax = v8338;

    // 0x181133184: sub rdx, rdi
    rdx = v8334;

    // 0x181133187: add rdx, rcx
    rdx = v8360;

    // 0x18113318e: sub rdx, rbx
    rdx = v8375;

    // 0x181133191: sub rax, rcx
    rax = v8354;

    // 0x181133194: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6128;

    // 0x18113319f: add rcx, rax
    rcx = v8403;

    // 0x1811331a2: sub rdx, rax
    rdx = v8385;

    // 0x1811331b2: mov r9, qword ptr [rbp - 0x78]
    r9 = v6567;

    // 0x1811331ba: add rax, rcx
    rax = v8407;

    // 0x1811331cf: imul rax, qword ptr [rbp - 0x20]
    rax = v8458;

    // 0x1811331e1: imul rcx, qword ptr [rbp - 0x198]
    rcx = v3404;

    // 0x1811331fb: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5221;

    // 0x181133205: mov r10, qword ptr [rbp - 0x38]
    r10 = v5336;

    // 0x18113320d: add rax, rcx
    rax = v8491;

    // 0x181133210: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5674;

    // 0x18113322b: add rcx, rax
    rcx = v8507;

    // 0x18113322e: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6146;

    // 0x18113325d: add rdx, rax
    rdx = v8581;

    // 0x181133281: add rcx, rax
    rcx = v8614;

    // 0x18113328f: sub rax, rcx
    rax = v8610;

    // 0x18113329c: add rdx, rax
    rdx = v8644;

    // 0x1811332a4: sub rax, rdx
    rax = v8636;

    // 0x1811332b1: add rsi, rax
    rsi = v8666;

    // 0x1811332b8: add rcx, qword ptr [rbp - 0x1a0]
    rcx = v3253;

    // 0x1811332bf: add rcx, rdx
    rcx = v8680;

    // 0x1811332cf: add rax, rsi
    rax = v8704;

    // 0x1811332dc: pop rbp
    rbp = v2057;

    // 0x1803a98ff: mov rsp, r12
    rsp = v8221;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8236;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7214;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7459;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7549;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8282;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8295;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8439;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8474;

    // 0x180011a82: mov r14, rcx
    r14 = v8762;

    // 0x180011a85: mov rbx, qword ptr [rsp + 0xb0]
    rbx = v4292;

    // 0x180011ab5: mov r10, r9
    r10 = v8776;

    // 0x180011ab8: imul r10, rsi
    r10 = t58;

    // 0x180011abc: mov r12, r10
    r12 = v8944;

    // 0x180011abf: shr r12, 0x20
    r12 = t59;

    // 0x180011ac3: mov rcx, r10
    rcx = v8944;

    // 0x180011ac6: shr rcx, 0x3c
    rcx = t60;

    // 0x180011aca: shr r12, cl
    r12 = t61;

    // 0x180011ad7: xor r12, r10
    r12 = t62;

    // 0x180011ada: imul r12, rsi
    r12 = t63;

    // 0x180011ae3: xor r12, r9
    r12 = t64;

    // 0x180011ae6: shl r14, 0x1b
    r14 = t65;

    // 0x180011aea: or r14, rdx
    r14 = t66;

    // 0x180011af5: mov rcx, rbp
    rcx = v9020;

    // 0x180011af8: sub rcx, r13
    rcx = v9022;

    // 0x180011c81: imul rdi, r12
    rdi = t67;

    // 0x180011c85: xor rdi, r11
    rdi = t68;

    // 0x180011c88: mov rsi, r8
    rsi = v8754;

    // 0x180011c98: lea rdx, [rsi + r13*2]
    rdx = v9087;

    // 0x180011c9c: imul r12d, r15d
    r12 = t69;

    // 0x180011ca0: xor eax, r12d
    rax = t70;

    // 0x180011ca3: mov ecx, eax
    rcx = t70;

    // 0x180011ca8: mov rcx, rdx
    rcx = v9098;

    // 0x180011cab: mov rdx, r14
    rdx = v9011;

    // 0x180011cae: mov r8, rbx
    r8 = v9115;

    // 0x180291f30: mov rax, rcx
    rax = v9122;

    // 0x180011cb6: mov rax, qword ptr [rsp + 0x28]
    rax = v9032;

    // 0x180011cc1: mov rsi, qword ptr [rsp + 0x30]
    rsi = v8754;

    // 0x180011d5b: mov rax, rsi
    rax = v9174;

    // 0x180011d62: pop rbx
    rbx = v8782;

    // 0x180011d63: pop rbp
    rbp = v8804;

    // 0x180011d64: pop rdi
    rdi = v8748;

    // 0x180011d65: pop rsi
    rsi = v8790;

    // 0x180011d66: pop r12
    r12 = v8784;

    // 0x180011d68: pop r13
    r13 = v8794;

    // 0x180011d6a: pop r14
    r14 = v8774;

    // 0x180011d6c: pop r15
    r15 = v8770;

    // 0x180390143: pop rax
    rax = v9177;

    // 0x18039025e: pop rbx
    rbx = v9187;

    // 0x18039025f: pop rax
    rax = v9276;

    // 0x1803901b4: pop rax
    rax = v9403;

    // 0x18003117d: mov rax, qword ptr [r12]
    rax = v9830;

    // 0x1813e6a08: mov rbp, rsp
    rbp = v9923;

    // 0x1813e6a12: mov rax, qword ptr [r12]
    rax = v9863;

    // 0x1813e6a1d: mov rax, qword ptr [r12 + 8]
    rax = v9193;

    // 0x1813e6a29: mov rax, qword ptr [r12 + 0x38]
    rax = v9126;

    // 0x1813e6a32: mov rdx, qword ptr [r12 + 0x198]
    rdx = v9884;

    // 0x1813e6a6f: mov r8, rsi
    r8 = v10037;

    // 0x1813e6a76: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v9551;

    // 0x1813e6a89: mov rdx, rax
    rdx = v10067;

    // 0x1813e6a9c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v9387;

    // 0x1813e6aa8: imul rsi, r8
    rsi = v10087;

    // 0x1813e6ab2: mov rdx, qword ptr [r12 + 0x78]
    rdx = v9122;

    // 0x1813e6abe: mov rdx, qword ptr [r12 + 0x80]
    rdx = v9124;

    // 0x1813e6acd: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v9208;

    // 0x1813e6adc: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v9205;

    // 0x1813e6aeb: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v9156;

    // 0x1813e6afa: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v9199;

    // 0x1813e6b09: mov rdx, qword ptr [r12 + 0x120]
    rdx = v9196;

    // 0x1813e6b18: mov rdx, qword ptr [r12 + 0x138]
    rdx = v9202;

    // 0x1813e6b27: mov rsi, qword ptr [r12 + 0x170]
    rsi = v9564;

    // 0x1813e6b6d: mov r14, r10
    r14 = v10247;

    // 0x1813e6b7a: mov rsi, rdx
    rsi = v10262;

    // 0x1813e6bb5: mov r8, rdx
    r8 = v10262;

    // 0x1813e6bf9: mov r14, qword ptr [rbp - 0x10]
    r14 = v10037;

    // 0x1813e6bfd: imul r10, r14
    r10 = v10487;

    // 0x1813e6c0f: mov r13, qword ptr [rbp - 0x28]
    r13 = v9984;

    // 0x1813e6c26: imul r10, r14
    r10 = v10524;

    // 0x1813e6c2a: mov r11, qword ptr [rbp - 0x58]
    r11 = v10052;

    // 0x1813e6c4e: mov r9, rax
    r9 = v10556;

    // 0x1813e6c51: mov r12, rax
    r12 = v10556;

    // 0x1813e6c73: mov rsi, r12
    rsi = v10571;

    // 0x1813e6d35: mov rdx, r12
    rdx = v10966;

    // 0x1813e6d3b: imul rdx, r14
    rdx = v10970;

    // 0x1813e6da4: mov r14, r11
    r14 = v10536;

    // 0x1813e6daa: mov rsi, rax
    rsi = v11129;

    // 0x1813e6dc1: mov r8, rcx
    r8 = v11147;

    // 0x1813e6dc4: mov r11, rcx
    r11 = v11147;

    // 0x1813e6dce: mov rcx, r8
    rcx = v11162;

    // 0x1813e6dd5: mov rdx, r8
    rdx = v11162;

    // 0x1813e6ddc: shr rdx, cl
    rdx = v11177;

    // 0x1813e6dfd: mov rdi, r11
    rdi = v11153;

    // 0x1813e6e07: mov rcx, rdi
    rcx = v11223;

    // 0x1813e6e0e: mov r8, rdi
    r8 = v11223;

    // 0x1813e6e39: mov r8, r11
    r8 = v11153;

    // 0x1813e6e4a: mov rcx, r8
    rcx = v11301;

    // 0x1813e6e51: mov rbx, r8
    rbx = v11301;

    // 0x1813e6e89: mov r8, r11
    r8 = v11153;

    // 0x1813e6e93: mov rcx, r8
    rcx = v11395;

    // 0x1813e6e9a: mov rbx, r8
    rbx = v11395;

    // 0x1813e6ec5: mov rsi, rcx
    rsi = v11456;

    // 0x1813e6ec8: mov rdx, r14
    rdx = v11127;

    // 0x1813e6ecb: mov rcx, r14
    rcx = v11127;

    // 0x1813e6ee5: mov rdi, rsi
    rdi = v11463;

    // 0x1813e6ee8: add r14, r10
    r14 = v11487;

    // 0x1813e6ef8: mov r8, rax
    r8 = v11129;

    // 0x1813e6f1f: add r10, r9
    r10 = v11548;

    // 0x1813e6f50: mov r8, rax
    r8 = v11129;

    // 0x1813e6f7b: add r12, rbx
    r12 = v11645;

    // 0x1813e6fb5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10556;

    // 0x1813e6fb9: mov r8, rdx
    r8 = v11723;

    // 0x1813e6fbc: xor r8, rax
    r8 = v11721;

    // 0x1813e6fc3: mov rcx, r8
    rcx = v11734;

    // 0x1813e6fca: mov r11, r8
    r11 = v11734;

    // 0x1813e6fd8: add r9, rsi
    r9 = v11713;

    // 0x1813e6ff3: mov rsi, rdx
    rsi = v11723;

    // 0x1813e6ff6: mov rdi, rdx
    rdi = v11723;

    // 0x1813e6ff9: xor rsi, rax
    rsi = v11797;

    // 0x1813e7000: mov rcx, rsi
    rcx = v11810;

    // 0x1813e7007: mov rbx, rsi
    rbx = v11810;

    // 0x1813e701b: mov r11, rdx
    r11 = v11723;

    // 0x1813e701e: xor r11, r8
    r11 = v11839;

    // 0x1813e7025: mov rcx, r11
    rcx = v11850;

    // 0x1813e702c: mov r13, r11
    r13 = v11850;

    // 0x1813e705e: mov r8, rdx
    r8 = v11723;

    // 0x1813e7061: xor r8, rsi
    r8 = v11917;

    // 0x1813e7068: mov rcx, r8
    rcx = v11928;

    // 0x1813e706f: mov r11, r8
    r11 = v11928;

    // 0x1813e7076: shr r11, cl
    r11 = v11943;

    // 0x1813e7090: mov r11, qword ptr [rbp - 0x30]
    r11 = v11103;

    // 0x1813e70a2: mov r8, qword ptr [rbp - 0x28]
    r8 = v9984;

    // 0x1813e70ba: add rsi, qword ptr [rbp - 0xc0]
    rsi = t71;

    // 0x1813e70c1: add rsi, rdx
    rsi = t72;

    // 0x1813e70c4: mov rdx, rsi
    rdx = v12022;

    // 0x1813e710a: mov r12, qword ptr [rbp - 0x98]
    r12 = v11782;

    // 0x1813e713b: mov r12, rdi
    r12 = v11801;

    // 0x1813e713e: xor r12, rax
    r12 = v12161;

    // 0x1813e7145: mov rcx, r12
    rcx = v12172;

    // 0x1813e714c: mov r11, r12
    r11 = v12172;

    // 0x1813e7156: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10844;

    // 0x1813e715a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10978;

    // 0x1813e7186: mov r14, rcx
    r14 = v12260;

    // 0x1813e7197: mov r15, qword ptr [rbp - 0x90]
    r15 = v10232;

    // 0x1813e71ac: mov rdi, rcx
    rdi = v12270;

    // 0x1813e71af: mov rbx, rcx
    rbx = v12270;

    // 0x1813e71b9: mov rcx, rdi
    rcx = v12287;

    // 0x1813e71c0: mov rdx, rdi
    rdx = v12287;

    // 0x1813e71ca: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11587;

    // 0x1813e71ea: mov rsi, rbx
    rsi = v12278;

    // 0x1813e71f4: mov rcx, rsi
    rcx = v12369;

    // 0x1813e71fb: mov rdi, rsi
    rdi = v12369;

    // 0x1813e7236: mov rdi, rbx
    rdi = v12278;

    // 0x1813e7240: mov rcx, rdi
    rcx = v12460;

    // 0x1813e7247: mov r10, rdi
    r10 = v12460;

    // 0x1813e7251: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12047;

    // 0x1813e728e: mov rdi, rbx
    rdi = v12278;

    // 0x1813e729f: mov rcx, rdi
    rcx = v12587;

    // 0x1813e72a6: mov r9, rdi
    r9 = v12587;

    // 0x1813e72da: mov r10, rsi
    r10 = v12671;

    // 0x1813e72e7: mov rdi, rbx
    rdi = v12278;

    // 0x1813e72f1: mov rcx, rdi
    rcx = v12686;

    // 0x1813e72f8: mov r9, rdi
    r9 = v12686;

    // 0x1813e7313: sub r9, r8
    r9 = v12744;

    // 0x1813e7331: mov rdi, r15
    rdi = v12268;

    // 0x1813e733b: mov rcx, rdi
    rcx = v12784;

    // 0x1813e7342: mov rdx, rdi
    rdx = v12784;

    // 0x1813e734c: add rbx, r8
    rbx = v12409;

    // 0x1813e7360: mov rdi, r15
    rdi = v12268;

    // 0x1813e736a: mov rcx, rdi
    rcx = v12843;

    // 0x1813e7371: mov r8, rdi
    r8 = v12843;

    // 0x1813e739c: mov r8, r15
    r8 = v12268;

    // 0x1813e739f: mov r10, r15
    r10 = v12268;

    // 0x1813e73a9: mov rcx, r8
    rcx = v12912;

    // 0x1813e73b0: mov r9, r8
    r9 = v12912;

    // 0x1813e73d1: mov r15, qword ptr [rbp - 0x28]
    r15 = v9984;

    // 0x1813e73d8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10037;

    // 0x1813e73ec: sub r8, rbx
    r8 = v12992;

    // 0x1813e73ef: imul r8, rdi
    r8 = v12994;

    // 0x1813e7403: mov r9, r10
    r9 = v12903;

    // 0x1813e7406: mov r11, r10
    r11 = v12903;

    // 0x1813e7410: mov rcx, r9
    rcx = v13028;

    // 0x1813e7417: mov r10, r9
    r10 = v13028;

    // 0x1813e742b: mov r14, rsi
    r14 = v13068;

    // 0x1813e7443: mov r9, rcx
    r9 = v13101;

    // 0x1813e7450: mov rdi, r11
    rdi = v13019;

    // 0x1813e745a: mov rcx, rdi
    rcx = v13116;

    // 0x1813e7461: mov rsi, rdi
    rsi = v13116;

    // 0x1813e7487: mov rax, rsi
    rax = v13176;

    // 0x1813e748a: sub rax, rbx
    rax = v13194;

    // 0x1813e74a1: mov rax, qword ptr [rbp - 0xd0]
    rax = v9945;

    // 0x1813e74a8: lea rdi, [rbx + rax]
    rdi = v13226;

    // 0x1813e74ac: lea r10, [r8 + rsi]
    r10 = v13002;

    // 0x1813e74b3: add r10, rbx
    r10 = v13230;

    // 0x1813e74c0: mov rax, qword ptr [rbp - 0x88]
    rax = v10167;

    // 0x1813e74c7: mov r14, rax
    r14 = v13250;

    // 0x1813e74d1: mov rcx, r14
    rcx = v13261;

    // 0x1813e74d8: mov r9, r14
    r9 = v13261;

    // 0x1813e7500: mov r11, rax
    r11 = v13250;

    // 0x1813e750a: mov rcx, r11
    rcx = v13322;

    // 0x1813e7511: mov r14, r11
    r14 = v13322;

    // 0x1813e753c: mov r14, rax
    r14 = v13250;

    // 0x1813e7546: mov rcx, r14
    rcx = v13389;

    // 0x1813e754d: mov r12, r14
    r12 = v13389;

    // 0x1813e7571: mov r13, qword ptr [rbp - 0x30]
    r13 = v11103;

    // 0x1813e7584: add rdi, rdx
    rdi = v13232;

    // 0x1813e7598: mov r11, rax
    r11 = v13250;

    // 0x1813e75a2: mov rcx, r11
    rcx = v13501;

    // 0x1813e75a9: mov r12, r11
    r12 = v13501;

    // 0x1813e75e5: mov rcx, rax
    rcx = v13583;

    // 0x1813e75ec: mov r12, rax
    r12 = v13583;

    // 0x1813e760e: sub r12, rbx
    r12 = v13632;

    // 0x1813e7614: sub r12, rsi
    r12 = v13658;

    // 0x1813e7617: sub r12, rdx
    r12 = v13666;

    // 0x1813e7631: mov r12, qword ptr [rbp - 0xa8]
    r12 = v11153;

    // 0x1813e763f: mov rcx, r12
    rcx = v13703;

    // 0x1813e7646: mov rax, r12
    rax = v13703;

    // 0x1813e7650: mov r10, qword ptr [rbp - 0x50]
    r10 = v11499;

    // 0x1813e7666: mov rcx, rax
    rcx = v13752;

    // 0x1813e7669: sub rcx, rbx
    rcx = v13770;

    // 0x1813e766f: sub rcx, rsi
    rcx = v13780;

    // 0x1813e7672: sub rcx, rdx
    rcx = v13788;

    // 0x1813e7680: add rdi, r14
    rdi = v13473;

    // 0x1813e7683: sub rcx, r14
    rcx = v13796;

    // 0x1813e7697: mov rbx, r10
    rbx = v13734;

    // 0x1813e769e: add rax, rdi
    rax = v13819;

    // 0x1813e76af: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9984;

    // 0x1813e76c3: mov rax, qword ptr [rbp - 0x80]
    rax = v9971;

    // 0x1813e76c7: mov r11, qword ptr [rbp - 0x18]
    r11 = v10556;

    // 0x1813e76cb: sub r11, rax
    r11 = v13904;

    // 0x1813e76d5: mov rsi, rdx
    rsi = v13883;

    // 0x1813e76de: xor r8, qword ptr [rbp - 0xc8]
    r8 = t73;

    // 0x1813e76e5: mov r10, r8
    r10 = v13937;

    // 0x1813e76e8: shr r10, cl
    r10 = t74;

    // 0x1813e76eb: mov rdx, rax
    rdx = v13902;

    // 0x1813e76ee: add rdx, r11
    rdx = v13914;

    // 0x1813e76fe: mov r9, qword ptr [rbp - 0x58]
    r9 = v10052;

    // 0x1813e7702: mov rcx, r9
    rcx = v13972;

    // 0x1813e7705: sub rcx, rdx
    rcx = v13974;

    // 0x1813e770b: sub r10, rdx
    r10 = v13946;

    // 0x1813e770e: imul r10, qword ptr [rbp - 0x40]
    r10 = v13992;

    // 0x1813e7713: add r11, r10
    r11 = v14000;

    // 0x1813e7716: neg r11
    r11 = t75;

    // 0x1813e7719: mov rax, r11
    rax = v14012;

    // 0x1813e7721: sub rcx, r10
    rcx = t76;

    // 0x1813e7724: sub rcx, rax
    rcx = v14026;

    // 0x1813e7731: add rdi, rcx
    rdi = t77;

    // 0x1813e7734: add r10, rdx
    r10 = v14000;

    // 0x1813e7737: sub r11, rax
    r11 = v14012;

    // 0x1813e773a: add r10, rax
    r10 = v14052;

    // 0x1813e773d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13456;

    // 0x1813e7745: sub r11, rdi
    r11 = v14060;

    // 0x1813e7748: add r10, rdi
    r10 = v14068;

    // 0x1813e774b: or rbx, r15
    rbx = v13614;

    // 0x1813e7756: add r10, r11
    r10 = v14090;

    // 0x1813e7763: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10886;

    // 0x1813e7775: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v12278;

    // 0x1813e777c: mov r14, rbx
    r14 = v14138;

    // 0x1813e7786: mov rcx, r14
    rcx = v14149;

    // 0x1813e778d: mov rax, r14
    rax = v14149;

    // 0x1813e77b6: mov rcx, rbx
    rcx = v14193;

    // 0x1813e77bd: mov rdi, rbx
    rdi = v14193;

    // 0x1813e77d5: mov rcx, rdi
    rcx = v14240;

    // 0x1813e77db: mov rbx, rcx
    rbx = v14246;

    // 0x1813e77ec: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10713;

    // 0x1813e77f9: mov rcx, rdx
    rcx = v14290;

    // 0x1813e7804: add r11, rcx
    r11 = v14132;

    // 0x1813e7807: sub r12, rcx
    r12 = v14180;

    // 0x1813e782b: mov rdi, rdx
    rdi = v14368;

    // 0x1813e7832: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9984;

    // 0x1813e7842: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10128;

    // 0x1813e7861: add r12, qword ptr [rbp - 0x130]
    r12 = t78;

    // 0x1813e786d: add r11, r13
    r11 = v14322;

    // 0x1813e7870: sub rcx, r13
    rcx = v14427;

    // 0x1813e7873: sub rbx, r13
    rbx = v14408;

    // 0x1813e7876: sub r12, r13
    r12 = v14437;

    // 0x1813e7879: mov r15, qword ptr [rbp - 0x40]
    r15 = v12974;

    // 0x1813e787d: imul rcx, r15
    rcx = v14457;

    // 0x1813e7887: sub r12, rcx
    r12 = t79;

    // 0x1813e788a: mov rcx, rbx
    rcx = v14495;

    // 0x1813e7892: add r11, rcx
    r11 = v14487;

    // 0x1813e7895: sub r12, rcx
    r12 = v14503;

    // 0x1813e7898: sub rbx, rcx
    rbx = v14495;

    // 0x1813e789f: add r11, r12
    r11 = v14517;

    // 0x1813e78a2: sub rbx, r12
    rbx = v14533;

    // 0x1813e78aa: add rbx, r11
    rbx = v14545;

    // 0x1813e78e5: mov r9, qword ptr [rbp - 0x110]
    r9 = v10501;

    // 0x1813e791c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v12100;

    // 0x1813e7927: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10167;

    // 0x1813e794d: mov r13, rsi
    r13 = v14808;

    // 0x1813e7973: mov r9, qword ptr [rbp - 0xb8]
    r9 = v9826;

    // 0x1813e797a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13862;

    // 0x1813e79ad: mov rdi, qword ptr [rbp - 0x138]
    rdi = v10141;

    // 0x1813e79b4: sub rax, rdi
    rax = t80;

    // 0x1813e79b7: add rax, r13
    rax = v14989;

    // 0x1813e79ba: and r8, qword ptr [rbp - 0xc0]
    r8 = t81;

    // 0x1813e79c1: mov r14, qword ptr [rbp - 0x20]
    r14 = v12715;

    // 0x1813e79c9: add rdi, rax
    rdi = v14987;

    // 0x1813e79cc: sub r8, rdi
    r8 = t82;

    // 0x1813e79cf: imul r8, r15
    r8 = v15026;

    // 0x1813e79d3: add rax, r8
    rax = v15034;

    // 0x1813e79d6: neg rax
    rax = t83;

    // 0x1813e79d9: mov rcx, rax
    rcx = v15046;

    // 0x1813e79dc: mov r12, qword ptr [rbp - 0x38]
    r12 = v13147;

    // 0x1813e79ee: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9984;

    // 0x1813e79f5: sub rdx, rdi
    rdx = t84;

    // 0x1813e79f8: sub rdx, r8
    rdx = t85;

    // 0x1813e79fb: sub rdx, rcx
    rdx = v15081;

    // 0x1813e7a08: add rsi, rdx
    rsi = t86;

    // 0x1813e7a0b: add r8, rdi
    r8 = t87;

    // 0x1813e7a0e: sub rax, rcx
    rax = v15046;

    // 0x1813e7a11: add r8, rcx
    r8 = v15107;

    // 0x1813e7a14: mov r11, qword ptr [rbp - 0x10]
    r11 = v13456;

    // 0x1813e7a1c: sub rax, rsi
    rax = v15115;

    // 0x1813e7a1f: add r8, rsi
    r8 = v15123;

    // 0x1813e7a22: mov r15, qword ptr [rbp - 0x18]
    r15 = v14098;

    // 0x1813e7a2a: add r8, rax
    r8 = v15145;

    // 0x1813e7a34: mov r13, r9
    r13 = v14894;

    // 0x1813e7a44: mov r9, qword ptr [rbp - 0x140]
    r9 = v10154;

    // 0x1813e7a4b: sub r9, rdx
    r9 = t88;

    // 0x1813e7a58: mov r10, qword ptr [rbp - 0xa8]
    r10 = v11153;

    // 0x1813e7a5f: mov r8, r10
    r8 = v15201;

    // 0x1813e7a69: mov rcx, r8
    rcx = v15212;

    // 0x1813e7a70: mov rax, r8
    rax = v15212;

    // 0x1813e7a84: add rsi, r9
    rsi = t89;

    // 0x1813e7a98: mov r8, r10
    r8 = v15201;

    // 0x1813e7aa2: mov rcx, r8
    rcx = v15273;

    // 0x1813e7aa5: mov r9, r8
    r9 = v15273;

    // 0x1813e7af3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v13614;

    // 0x1813e7afa: or rax, r10
    rax = v15362;

    // 0x1813e7afd: imul rsi, rax
    rsi = v15243;

    // 0x1813e7b01: add rsi, rdx
    rsi = t90;

    // 0x1813e7b04: sub rcx, rsi
    rcx = t91;

    // 0x1813e7b11: add rdx, rcx
    rdx = t92;

    // 0x1813e7b1e: add rcx, rsi
    rcx = t93;

    // 0x1813e7b26: add rcx, rdx
    rcx = v15410;

    // 0x1813e7b3d: xor rcx, qword ptr [rbp - 0xc8]
    rcx = t94;

    // 0x1813e7b47: mov rdi, qword ptr [rbp - 0x148]
    rdi = v10180;

    // 0x1813e7b4e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10167;

    // 0x1813e7b5e: or rdx, r12
    rdx = v15056;

    // 0x1813e7b61: mov r8, r12
    r8 = v15056;

    // 0x1813e7b68: sub rcx, rsi
    rcx = t95;

    // 0x1813e7b6b: add rsi, rdx
    rsi = v15467;

    // 0x1813e7b6e: sub rcx, rdx
    rcx = v15499;

    // 0x1813e7b71: sub rdi, rdx
    rdi = v15469;

    // 0x1813e7b78: add rsi, rcx
    rsi = v15507;

    // 0x1813e7b7b: sub rdi, rcx
    rdi = v15523;

    // 0x1813e7b82: add rdi, rsi
    rdi = v15535;

    // 0x1813e7b8c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v10193;

    // 0x1813e7ba8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v12658;

    // 0x1813e7bb6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v12536;

    // 0x1813e7bd1: mov r9, qword ptr [rbp - 0x48]
    r9 = v12329;

    // 0x1813e7bd9: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v13176;

    // 0x1813e7be0: sub rdi, r12
    rdi = v15636;

    // 0x1813e7bf0: mov r15, r8
    r15 = v15493;

    // 0x1813e7c0f: add r8, r11
    r8 = v15668;

    // 0x1813e7c16: sub r11, r8
    r11 = v15664;

    // 0x1813e7c23: add rbx, r11
    rbx = v15690;

    // 0x1813e7c26: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12974;

    // 0x1813e7c2a: imul rbx, rdx
    rbx = v15692;

    // 0x1813e7c42: or r15, rdx
    r15 = v15700;

    // 0x1813e7c45: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13456;

    // 0x1813e7c49: or rdi, r10
    rdi = v15369;

    // 0x1813e7c4c: or rdi, r15
    rdi = v15728;

    // 0x1813e7c52: mov r10, qword ptr [rbp - 0x50]
    r10 = v13734;

    // 0x1813e7c56: or rdi, r10
    rdi = v15751;

    // 0x1813e7c59: imul rdi, r13
    rdi = v15594;

    // 0x1813e7c61: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9826;

    // 0x1813e7c80: or rax, r10
    rax = v15371;

    // 0x1813e7c83: imul rax, rcx
    rax = v15794;

    // 0x1813e7c87: add rax, qword ptr [rbp - 0x118]
    rax = t96;

    // 0x1813e7c95: mov r10, rdx
    r10 = v15779;

    // 0x1813e7ca6: mov r13, qword ptr [rbp - 0x90]
    r13 = v10232;

    // 0x1813e7cbe: mov rdx, rcx
    rdx = v15847;

    // 0x1813e7cd3: sub rax, rdi
    rax = v15851;

    // 0x1813e7cec: sub rcx, rdx
    rcx = v15861;

    // 0x1813e7cef: add rdx, r13
    rdx = v15843;

    // 0x1813e7cf2: mov rax, qword ptr [rbp - 0x128]
    rax = v12071;

    // 0x1813e7cfc: imul r15, rcx
    r15 = v15893;

    // 0x1813e7d03: mov rdx, rax
    rdx = v15923;

    // 0x1813e7d13: add rdi, r13
    rdi = v15843;

    // 0x1813e7d16: add rdi, r9
    rdi = v15943;

    // 0x1813e7d1f: mov r9, qword ptr [rbp - 0x10]
    r9 = v13456;

    // 0x1813e7d27: sub rcx, rax
    rcx = v15959;

    // 0x1813e7d2a: add rdi, rax
    rdi = v15967;

    // 0x1813e7d3a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v14098;

    // 0x1813e7d42: add rax, rcx
    rax = v15999;

    // 0x1813e7d4c: add rsi, r12
    rsi = v15632;

    // 0x1813e7d4f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v13632;

    // 0x1813e7d56: sub rcx, rsi
    rcx = v16040;

    // 0x1813e7d6e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v13752;

    // 0x1813e7d72: sub rcx, rsi
    rcx = v16064;

    // 0x1813e7d75: sub rcx, rax
    rcx = v16066;

    // 0x1813e7d78: mov rdx, rcx
    rdx = v16074;

    // 0x1813e7d8d: add rsi, qword ptr [rbp - 0xd0]
    rsi = v9945;

    // 0x1813e7d94: add rsi, rax
    rsi = v16098;

    // 0x1813e7da4: add rax, rcx
    rax = v16116;

    // 0x1813e7db8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12329;

    // 0x1813e7dc0: add rcx, qword ptr [rbp - 0x158]
    rcx = v10095;

    // 0x1813e7dc7: sub r11, r14
    r11 = v15706;

    // 0x1813e7ddb: sub r11, rdx
    r11 = v16159;

    // 0x1813e7de5: add r8, rcx
    r8 = v16151;

    // 0x1813e7deb: add r8, r14
    r8 = v16209;

    // 0x1813e7dee: add r8, rdx
    r8 = v16217;

    // 0x1813e7df1: add r8, r11
    r8 = v16225;

    // 0x1813e7e05: mov r12, r10
    r12 = v15832;

    // 0x1813e7e0f: pop rbp
    rbp = v9190;

    // 0x1803968f5: mov rsp, r12
    rsp = v16259;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9193;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14120;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14565;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15159;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8938;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15422;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9205;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15555;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9400;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15771;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9196;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15813;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16013;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9190;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9142;

    // 0x180015ba4: mov rdi, r8
    rdi = v16293;

    // 0x180015ba7: mov r10d, ecx
    r10 = 0x1f005c;

    // 0x180015bb4: shl rdi, 0x1b
    rdi = t97;

    // 0x180015bb8: or rdi, rdx
    rdi = t98;

    // 0x180015bc5: mov r8, rdi
    r8 = v16482;

    // 0x180015bc8: imul r8, rdx
    r8 = t99;

    // 0x180015bcc: mov r13, r8
    r13 = v16493;

    // 0x180015bcf: shr r13, 0x20
    r13 = t100;

    // 0x180015bd3: mov rcx, r8
    rcx = v16493;

    // 0x180015bd6: shr rcx, 0x3c
    rcx = t101;

    // 0x180015bda: shr r13, cl
    r13 = t102;

    // 0x180015be7: xor r13, r8
    r13 = t103;

    // 0x180015bea: imul r13, rdx
    r13 = t104;

    // 0x180015bee: xor r13, rdi
    r13 = t105;

    // 0x180015bf1: mov rbx, qword ptr [r9 + 0x10]
    rbx = v9032;

    // 0x180015bf5: mov rbp, qword ptr [r9 + 0x18]
    rbp = 0x0;

    // 0x180015c03: imul rcx, r13
    rcx = t106;

    // 0x180015c11: xor r15, rcx
    r15 = t107;

    // 0x180015c14: lea rcx, [rbx + r15]
    rcx = v16554;

    // 0x180015c46: imul r12, r13
    r12 = t108;

    // 0x180015c4a: xor r12, rax
    r12 = t109;

    // 0x180015c52: mov rax, rcx
    rax = v16561;

    // 0x180015c55: or rax, r12
    rax = t110;

    // 0x180015c62: imul rcx, r13
    rcx = t111;

    // 0x180015c70: xor r14, rcx
    r14 = t112;

    // 0x180015c9f: lea rdx, [r14 + r15]
    rdx = t113;

    // 0x180015ca3: mov ecx, r15d
    rcx = t114;

    // 0x180015ca6: shl rdx, cl
    rdx = t115;

    // 0x180015cb3: imul rax, r13
    rax = t116;

    // 0x180015cc1: xor rcx, rdi
    rcx = t117;

    // 0x180015cc4: xor rcx, rax
    rcx = t118;

    // 0x180015cd1: imul rax, r13
    rax = t119;

    // 0x180015cdc: sub r8, rax
    r8 = t120;

    // 0x180015cdf: call r8
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t121;
    *(uint8_t*)0x7fff001fee4e = t122;
    *(uint8_t*)0x7fff001fee4d = t123;
    *(uint8_t*)0x7fff001fee4c = t124;
    *(uint8_t*)0x7fff001fee4b = t125;
    *(uint8_t*)0x7fff001fee4a = t126;
    *(uint8_t*)0x7fff001fee49 = t127;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t128;
    *(uint8_t*)0x7fff001fee7e = t129;
    *(uint8_t*)0x7fff001fee7d = t130;
    *(uint8_t*)0x7fff001fee7c = t131;
    *(uint8_t*)0x7fff001fee7b = t132;
    *(uint8_t*)0x7fff001fee7a = t133;
    *(uint8_t*)0x7fff001fee79 = t134;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t135;
    *(uint8_t*)0x7fff001fee26 = t136;
    *(uint8_t*)0x7fff001fee25 = t137;
    *(uint8_t*)0x7fff001fee24 = t138;
    *(uint8_t*)0x7fff001fee23 = t139;
    *(uint8_t*)0x7fff001fee22 = t140;
    *(uint8_t*)0x7fff001fee21 = t141;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t142;
    *(uint8_t*)0x7fff001feebe = t143;
    *(uint8_t*)0x7fff001feebd = t144;
    *(uint8_t*)0x7fff001feebc = t145;
    *(uint8_t*)0x7fff001feebb = t146;
    *(uint8_t*)0x7fff001feeba = t147;
    *(uint8_t*)0x7fff001feeb9 = t148;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t149;
    *(uint8_t*)0x7fff001feec6 = t150;
    *(uint8_t*)0x7fff001feec5 = t151;
    *(uint8_t*)0x7fff001feec4 = t152;
    *(uint8_t*)0x7fff001feec3 = t153;
    *(uint8_t*)0x7fff001feec2 = t154;
    *(uint8_t*)0x7fff001feec1 = t155;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t156;
    *(uint8_t*)0x7fff001feee6 = t157;
    *(uint8_t*)0x7fff001feee5 = t158;
    *(uint8_t*)0x7fff001feee4 = t159;
    *(uint8_t*)0x7fff001feee3 = t160;
    *(uint8_t*)0x7fff001feee2 = t161;
    *(uint8_t*)0x7fff001feee1 = t162;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t163;
    *(uint8_t*)0x7fff001feefe = t164;
    *(uint8_t*)0x7fff001feefd = t165;
    *(uint8_t*)0x7fff001feefc = t166;
    *(uint8_t*)0x7fff001feefb = t167;
    *(uint8_t*)0x7fff001feefa = t168;
    *(uint8_t*)0x7fff001feef9 = t169;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t170;
    *(uint8_t*)0x7fff001fef0e = t171;
    *(uint8_t*)0x7fff001fef0d = t172;
    *(uint8_t*)0x7fff001fef0c = t173;
    *(uint8_t*)0x7fff001fef0b = t174;
    *(uint8_t*)0x7fff001fef0a = t175;
    *(uint8_t*)0x7fff001fef09 = t176;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t177;
    *(uint8_t*)0x7fff001fef36 = t178;
    *(uint8_t*)0x7fff001fef35 = t179;
    *(uint8_t*)0x7fff001fef34 = t180;
    *(uint8_t*)0x7fff001fef33 = t181;
    *(uint8_t*)0x7fff001fef32 = t182;
    *(uint8_t*)0x7fff001fef31 = t183;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t184;
    *(uint8_t*)0x7fff001fef66 = t185;
    *(uint8_t*)0x7fff001fef65 = t186;
    *(uint8_t*)0x7fff001fef64 = t187;
    *(uint8_t*)0x7fff001fef63 = t188;
    *(uint8_t*)0x7fff001fef62 = t189;
    *(uint8_t*)0x7fff001fef61 = t190;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t191;
    *(uint8_t*)0x7fff001fef7e = t192;
    *(uint8_t*)0x7fff001fef7d = t193;
    *(uint8_t*)0x7fff001fef7c = t194;
    *(uint8_t*)0x7fff001fef7b = t195;
    *(uint8_t*)0x7fff001fef7a = t196;
    *(uint8_t*)0x7fff001fef79 = t197;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t198;
    *(uint8_t*)0x7fff001fefbe = t199;
    *(uint8_t*)0x7fff001fefbd = t200;
    *(uint8_t*)0x7fff001fefbc = t201;
    *(uint8_t*)0x7fff001fefbb = t202;
    *(uint8_t*)0x7fff001fefba = t203;
    *(uint8_t*)0x7fff001fefb9 = t204;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ad2b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a471e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a472f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181131f0a: push rbp
    *(uint8_t*)0x7fff001fee37 = t198;
    *(uint8_t*)0x7fff001fee36 = t199;
    *(uint8_t*)0x7fff001fee35 = t200;
    *(uint8_t*)0x7fff001fee34 = t201;
    *(uint8_t*)0x7fff001fee33 = t202;
    *(uint8_t*)0x7fff001fee32 = t203;
    *(uint8_t*)0x7fff001fee31 = t204;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181131f41: cmp r15, rax
    *(bytes<0>*)<sym> = 0xaa12c691a33d04f7;

    // 0x181131f52: cmp r15, rax
    *(bytes<0>*)<sym> = 0xaa12c691a33d04f8;

    // 0x181131f5f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2834;

    // 0x181131f74: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x2c;
    *(uint8_t*)0x7fff001feca6 = 0x99;
    *(uint8_t*)0x7fff001feca5 = 0x2e;
    *(uint8_t*)0x7fff001feca4 = 0x29;
    *(uint8_t*)0x7fff001feca3 = 0x16;
    *(uint8_t*)0x7fff001feca2 = 0x69;
    *(uint8_t*)0x7fff001feca1 = 0xde;
    *(uint64_t*)0x7fff001feca0 = v2853;

    // 0x181131f8d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2880;

    // 0x181131f9b: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2901;

    // 0x18113201d: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v2977;

    // 0x181132046: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2969;

    // 0x181132098: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xec1fe51c56695c44;

    // 0x1811320a8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3221;

    // 0x1811320cd: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v3253;

    // 0x1811320d8: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3272;

    // 0x1811320e4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t205;
    *(uint8_t*)0x7fff001fed8e = t206;
    *(uint8_t*)0x7fff001fed8d = t207;
    *(uint8_t*)0x7fff001fed8c = t208;
    *(uint8_t*)0x7fff001fed8b = t209;
    *(uint8_t*)0x7fff001fed8a = t210;
    *(uint8_t*)0x7fff001fed89 = t211;
    *(uint64_t*)0x7fff001fed88 = v3285;

    // 0x1811320f3: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t212;
    *(uint8_t*)0x7fff001fecde = t213;
    *(uint8_t*)0x7fff001fecdd = t214;
    *(uint8_t*)0x7fff001fecdc = t215;
    *(uint8_t*)0x7fff001fecdb = t216;
    *(uint8_t*)0x7fff001fecda = t217;
    *(uint8_t*)0x7fff001fecd9 = t218;
    *(uint64_t*)0x7fff001fecd8 = v3298;

    // 0x181132102: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t219;
    *(uint8_t*)0x7fff001fecd6 = t220;
    *(uint8_t*)0x7fff001fecd5 = t221;
    *(uint8_t*)0x7fff001fecd4 = t222;
    *(uint8_t*)0x7fff001fecd3 = t223;
    *(uint8_t*)0x7fff001fecd2 = t224;
    *(uint8_t*)0x7fff001fecd1 = t225;
    *(uint64_t*)0x7fff001fecd0 = v3311;

    // 0x181132111: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t226;
    *(uint8_t*)0x7fff001fee06 = t227;
    *(uint8_t*)0x7fff001fee05 = t228;
    *(uint8_t*)0x7fff001fee04 = t229;
    *(uint8_t*)0x7fff001fee03 = t230;
    *(uint8_t*)0x7fff001fee02 = t231;
    *(uint8_t*)0x7fff001fee01 = t232;
    *(uint64_t*)0x7fff001fee00 = v3324;

    // 0x181132125: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t233;
    *(uint8_t*)0x7fff001fedde = t234;
    *(uint8_t*)0x7fff001feddd = t235;
    *(uint8_t*)0x7fff001feddc = t236;
    *(uint8_t*)0x7fff001feddb = t237;
    *(uint8_t*)0x7fff001fedda = t238;
    *(uint8_t*)0x7fff001fedd9 = t239;
    *(uint64_t*)0x7fff001fedd8 = v3339;

    // 0x181132131: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t240;
    *(uint8_t*)0x7fff001fecc6 = t241;
    *(uint8_t*)0x7fff001fecc5 = t242;
    *(uint8_t*)0x7fff001fecc4 = t243;
    *(uint8_t*)0x7fff001fecc3 = t244;
    *(uint8_t*)0x7fff001fecc2 = t245;
    *(uint8_t*)0x7fff001fecc1 = t246;
    *(uint64_t*)0x7fff001fecc0 = v3352;

    // 0x181132140: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t247;
    *(uint8_t*)0x7fff001fecee = t248;
    *(uint8_t*)0x7fff001feced = t249;
    *(uint8_t*)0x7fff001fecec = t250;
    *(uint8_t*)0x7fff001feceb = t251;
    *(uint8_t*)0x7fff001fecea = t252;
    *(uint8_t*)0x7fff001fece9 = t253;
    *(uint64_t*)0x7fff001fece8 = v3365;

    // 0x18113214f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3378;

    // 0x18113215e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3391;

    // 0x18113216d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t254;
    *(uint8_t*)0x7fff001fec9e = t255;
    *(uint8_t*)0x7fff001fec9d = t256;
    *(uint8_t*)0x7fff001fec9c = t257;
    *(uint8_t*)0x7fff001fec9b = t258;
    *(uint8_t*)0x7fff001fec9a = t259;
    *(uint8_t*)0x7fff001fec99 = t260;
    *(uint64_t*)0x7fff001fec98 = v3404;

    // 0x181132179: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x0;
    *(uint8_t*)0x60000000040c = 0x0;
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x0;
    *(uint8_t*)0x600000000409 = 0x0;
    *(uint8_t*)0x600000000408 = 0x0;
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x0;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint128_t*)0x600000000400 = 0x0;

    // 0x1811321b4: movdqu xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x60000000041f = 0x0;
    *(uint8_t*)0x60000000041e = 0x0;
    *(uint8_t*)0x60000000041d = 0x0;
    *(uint8_t*)0x60000000041c = 0x0;
    *(uint8_t*)0x60000000041b = 0x0;
    *(uint8_t*)0x60000000041a = 0x0;
    *(uint8_t*)0x600000000419 = 0x0;
    *(uint8_t*)0x600000000418 = 0x0;
    *(uint8_t*)0x600000000417 = 0x0;
    *(uint8_t*)0x600000000416 = 0x0;
    *(uint8_t*)0x600000000415 = 0x0;
    *(uint8_t*)0x600000000414 = 0x0;
    *(uint8_t*)0x600000000413 = 0x0;
    *(uint8_t*)0x600000000412 = 0x0;
    *(uint8_t*)0x600000000411 = 0x0;
    *(uint128_t*)0x600000000410 = 0x0;

    // 0x1811321fb: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3569;

    // 0x18113232d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3903;

    // 0x18113233e: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3924;

    // 0x181132348: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t261;
    *(uint8_t*)0x7fff001fede6 = t262;
    *(uint8_t*)0x7fff001fede5 = t263;
    *(uint8_t*)0x7fff001fede4 = t264;
    *(uint8_t*)0x7fff001fede3 = t265;
    *(uint8_t*)0x7fff001fede2 = t266;
    *(uint8_t*)0x7fff001fede1 = t267;
    *(uint64_t*)0x7fff001fede0 = v3943;

    // 0x18113235c: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2806;

    // 0x1811323a7: cmp r14, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1811323af: cmp r15, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811323e0: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4165;

    // 0x18113240d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4230;

    // 0x18113244c: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4292;

    // 0x1811324a1: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t268;
    *(uint8_t*)0x7fff001fed26 = t269;
    *(uint8_t*)0x7fff001fed25 = t270;
    *(uint8_t*)0x7fff001fed24 = t271;
    *(uint8_t*)0x7fff001fed23 = t272;
    *(uint8_t*)0x7fff001fed22 = t273;
    *(uint8_t*)0x7fff001fed21 = t274;
    *(uint64_t*)0x7fff001fed20 = v4307;

    // 0x1811324ac: cmp r9, rdi
    *(bytes<0>*)<sym> = t275;

    // 0x1811324af: mov r14d, ecx
    *(bytes<0>*)<sym> = t276;

    // 0x1811324b5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t277;
    *(uint8_t*)0x7fff001fed2e = t278;
    *(uint8_t*)0x7fff001fed2d = t279;
    *(uint8_t*)0x7fff001fed2c = t280;
    *(uint8_t*)0x7fff001fed2b = t281;
    *(uint8_t*)0x7fff001fed2a = t282;
    *(uint8_t*)0x7fff001fed29 = t283;
    *(uint64_t*)0x7fff001fed28 = v4376;

    // 0x1811324bc: adc r14d, 0
    *(bytes<0>*)<sym> = t284;

    // 0x1811324d1: mov qword ptr [rbp - 0x150], r12
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x1811325be: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x64ee578114a67970;

    // 0x1811325e4: cmp r14, rdi
    *(bytes<0>*)<sym> = t285;

    // 0x1811325f2: mov r8d, edx
    *(bytes<0>*)<sym> = t286;

    // 0x1811325f5: adc r8d, 0
    *(bytes<0>*)<sym> = t287;

    // 0x181132778: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v5221;

    // 0x1811327bd: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v5305;

    // 0x1811327dd: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5336;

    // 0x181132805: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5384;

    // 0x18113284f: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5471;

    // 0x181132867: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v5406;

    // 0x1811328a0: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v5576;

    // 0x1811328d9: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5645;

    // 0x1811328e7: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v5674;

    // 0x18113297c: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v5858;

    // 0x181132988: mov dword ptr [rbp - 0x6c], ecx
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1811329cf: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5963;

    // 0x1811329db: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x181132a1a: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6052;

    // 0x181132a2a: mov dword ptr [rbp - 0x64], esi
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x181132a62: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v6146;

    // 0x181132ade: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v6128;

    // 0x181132af4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x44de21e3c3414bc3;

    // 0x181132afa: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v6335;

    // 0x181132b42: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe59971f751a666c5;

    // 0x181132b84: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xffbc7e91a8db01e;

    // 0x181132b8f: mov dword ptr [rbp - 0x5c], ecx
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x181132bec: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v6567;

    // 0x181132c04: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v6677;

    // 0x181132c1c: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6698;

    // 0x181132c27: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6719;

    // 0x181132c60: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6798;

    // 0x181132c6f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6827;

    // 0x181132c94: cmp r9, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x181132c9e: mov esi, edx
    *(bytes<0>*)<sym> = t289;

    // 0x181132ca0: adc esi, 0
    *(bytes<0>*)<sym> = t290;

    // 0x181132d48: cmp rax, r10
    *(bytes<0>*)<sym> = t291;

    // 0x181132d4b: adc edi, edx
    *(bytes<0>*)<sym> = t292;

    // 0x181132de6: or r10d, r8d
    *(bytes<0>*)<sym> = t293;

    // 0x181132de9: cmp rdi, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x181132dec: adc r12d, r8d
    *(bytes<0>*)<sym> = t295;

    // 0x181132df2: cmp rdi, rsi
    *(bytes<0>*)<sym> = v7258;

    // 0x181132df5: sbb r12d, r10d
    *(bytes<0>*)<sym> = t296;

    // 0x181132eb3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t297;
    *(uint8_t*)0x7fff001fedde = t298;
    *(uint8_t*)0x7fff001feddd = t299;
    *(uint8_t*)0x7fff001feddc = t300;
    *(uint8_t*)0x7fff001feddb = t301;
    *(uint8_t*)0x7fff001fedda = t302;
    *(uint8_t*)0x7fff001fedd9 = t303;
    *(uint64_t*)0x7fff001fedd8 = v7573;

    // 0x181132f0b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7661;

    // 0x181132f32: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t304;
    *(uint8_t*)0x7fff001fee06 = t305;
    *(uint8_t*)0x7fff001fee05 = t306;
    *(uint8_t*)0x7fff001fee04 = t307;
    *(uint8_t*)0x7fff001fee03 = t308;
    *(uint8_t*)0x7fff001fee02 = t309;
    *(uint8_t*)0x7fff001fee01 = t310;
    *(uint64_t*)0x7fff001fee00 = v7695;

    // 0x181132fb0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7850;

    // 0x181133106: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fee40 = v8223;

    // 0x18113310e: mov qword ptr [r12 + 0x38], rcx
    *(uint64_t*)0x7fff001fee78 = v8236;

    // 0x181133113: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t311;
    *(uint8_t*)0x7fff001feebe = t312;
    *(uint8_t*)0x7fff001feebd = t313;
    *(uint8_t*)0x7fff001feebc = t314;
    *(uint8_t*)0x7fff001feebb = t315;
    *(uint8_t*)0x7fff001feeba = t316;
    *(uint8_t*)0x7fff001feeb9 = t317;
    *(uint64_t*)0x7fff001feeb8 = v7214;

    // 0x181133118: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t318;
    *(uint8_t*)0x7fff001feec6 = t319;
    *(uint8_t*)0x7fff001feec5 = t320;
    *(uint8_t*)0x7fff001feec4 = t321;
    *(uint8_t*)0x7fff001feec3 = t322;
    *(uint8_t*)0x7fff001feec2 = t323;
    *(uint8_t*)0x7fff001feec1 = t324;
    *(uint64_t*)0x7fff001feec0 = v7459;

    // 0x181133120: mov qword ptr [r12 + 0xb8], r9
    *(uint64_t*)0x7fff001feef8 = v7549;

    // 0x18113312c: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t325;
    *(uint8_t*)0x7fff001fef0e = t326;
    *(uint8_t*)0x7fff001fef0d = t327;
    *(uint8_t*)0x7fff001fef0c = t328;
    *(uint8_t*)0x7fff001fef0b = t329;
    *(uint8_t*)0x7fff001fef0a = t330;
    *(uint8_t*)0x7fff001fef09 = t331;
    *(uint64_t*)0x7fff001fef08 = v8282;

    // 0x181133138: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t332;
    *(uint8_t*)0x7fff001fef36 = t333;
    *(uint8_t*)0x7fff001fef35 = t334;
    *(uint8_t*)0x7fff001fef34 = t335;
    *(uint8_t*)0x7fff001fef33 = t336;
    *(uint8_t*)0x7fff001fef32 = t337;
    *(uint8_t*)0x7fff001fef31 = t338;
    *(uint64_t*)0x7fff001fef30 = v8295;

    // 0x181133140: mov qword ptr [r12 + 0x158], r15
    *(uint64_t*)0x7fff001fef98 = v7869;

    // 0x18113314c: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v8319;

    // 0x1811331bd: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8439;

    // 0x1811331e9: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t339;
    *(uint8_t*)0x7fff001fefbe = t340;
    *(uint8_t*)0x7fff001fefbd = t341;
    *(uint8_t*)0x7fff001fefbc = t342;
    *(uint8_t*)0x7fff001fefbb = t343;
    *(uint8_t*)0x7fff001fefba = t344;
    *(uint8_t*)0x7fff001fefb9 = t345;
    *(uint64_t*)0x7fff001fefb8 = v8474;

    // 0x181133260: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8589;

    // 0x180011a72: push r15
    *(uint8_t*)0x7fff001feff7 = t346;
    *(uint8_t*)0x7fff001feff6 = t347;
    *(uint8_t*)0x7fff001feff5 = t348;
    *(uint8_t*)0x7fff001feff4 = t349;
    *(uint8_t*)0x7fff001feff3 = t350;
    *(uint8_t*)0x7fff001feff2 = t351;
    *(uint8_t*)0x7fff001feff1 = t352;
    *(uint64_t*)0x7fff001feff0 = v8770;

    // 0x180011a74: push r14
    *(uint64_t*)0x7fff001fefe8 = v8774;

    // 0x180011a76: push r13
    *(uint8_t*)0x7fff001fefe7 = t353;
    *(uint8_t*)0x7fff001fefe6 = t354;
    *(uint8_t*)0x7fff001fefe5 = t355;
    *(uint8_t*)0x7fff001fefe4 = t356;
    *(uint8_t*)0x7fff001fefe3 = t357;
    *(uint8_t*)0x7fff001fefe2 = t358;
    *(uint8_t*)0x7fff001fefe1 = t359;
    *(uint64_t*)0x7fff001fefe0 = v8794;

    // 0x180011a78: push r12
    *(uint64_t*)0x7fff001fefd8 = v8784;

    // 0x180011a7a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t360;
    *(uint8_t*)0x7fff001fefd6 = t361;
    *(uint8_t*)0x7fff001fefd5 = t362;
    *(uint8_t*)0x7fff001fefd4 = t363;
    *(uint8_t*)0x7fff001fefd3 = t364;
    *(uint8_t*)0x7fff001fefd2 = t365;
    *(uint8_t*)0x7fff001fefd1 = t366;
    *(uint64_t*)0x7fff001fefd0 = v8790;

    // 0x180011a7b: push rdi
    *(uint8_t*)0x7fff001fefcf = t367;
    *(uint8_t*)0x7fff001fefce = t368;
    *(uint8_t*)0x7fff001fefcd = t369;
    *(uint8_t*)0x7fff001fefcc = t370;
    *(uint8_t*)0x7fff001fefcb = t371;
    *(uint8_t*)0x7fff001fefca = t372;
    *(uint8_t*)0x7fff001fefc9 = t373;
    *(uint64_t*)0x7fff001fefc8 = v8748;

    // 0x180011a7c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t374;
    *(uint8_t*)0x7fff001fefc6 = t375;
    *(uint8_t*)0x7fff001fefc5 = t376;
    *(uint8_t*)0x7fff001fefc4 = t377;
    *(uint8_t*)0x7fff001fefc3 = t378;
    *(uint8_t*)0x7fff001fefc2 = t379;
    *(uint8_t*)0x7fff001fefc1 = t380;
    *(uint64_t*)0x7fff001fefc0 = v8804;

    // 0x180011a7d: push rbx
    *(uint8_t*)0x7fff001fefbf = t381;
    *(uint8_t*)0x7fff001fefbe = t382;
    *(uint8_t*)0x7fff001fefbd = t383;
    *(uint8_t*)0x7fff001fefbc = t384;
    *(uint8_t*)0x7fff001fefbb = t385;
    *(uint8_t*)0x7fff001fefba = t386;
    *(uint8_t*)0x7fff001fefb9 = t387;
    *(uint64_t*)0x7fff001fefb8 = v8782;

    // 0x180011ade: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
    *(uint64_t*)0x7fff001fefb0 = v8776;

    // 0x180011aff: cmp rbx, rcx
    *(bytes<0>*)<sym> = v8932;

    // 0x180011b02: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fefa0 = v8754;

    // 0x180011b07: mov qword ptr [rsp + 0x28], rdx
    *(uint64_t*)0x7fff001fef98 = v9032;

    // 0x180011c7d: mov qword ptr [r8 + 0x10], rdx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v9032;

    // 0x180011c8b: cmp rbp, rdi
    *(bytes<0>*)<sym> = t395;

    // 0x180011c9c: imul r12d, r15d
    *(bytes<0>*)<sym> = t396;

    // 0x180011ca0: xor eax, r12d
    *(bytes<0>*)<sym> = t397;

    // 0x180011cb1: call 0x180291f30
    *(uint64_t*)0x7fff001fef68 = 0x180011cb6;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x180011cbb: mov word ptr [rsi + rax*2], 0
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint16_t*)0x7fff001ff060 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v9193;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9177;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9262;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fee78 = v9126;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf0;
    *(uint64_t*)0x7fff001fee28 = v9276;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t405;
    *(uint8_t*)0x7fff001fee26 = t406;
    *(uint8_t*)0x7fff001fee25 = t407;
    *(uint8_t*)0x7fff001fee24 = t408;
    *(uint8_t*)0x7fff001fee23 = t409;
    *(uint8_t*)0x7fff001fee22 = t410;
    *(uint8_t*)0x7fff001fee21 = t411;
    *(uint64_t*)0x7fff001fee20 = v9187;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9387;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001feeb8 = v9122;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t412;
    *(uint8_t*)0x7fff001feec6 = t413;
    *(uint8_t*)0x7fff001feec5 = t414;
    *(uint8_t*)0x7fff001feec4 = t415;
    *(uint8_t*)0x7fff001feec3 = t416;
    *(uint8_t*)0x7fff001feec2 = t417;
    *(uint8_t*)0x7fff001feec1 = t418;
    *(uint64_t*)0x7fff001feec0 = v9124;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0xcd;
    *(uint8_t*)0x7fff001feece = 0x44;
    *(uint8_t*)0x7fff001feecd = 0x19;
    *(uint8_t*)0x7fff001feecc = 0xf4;
    *(uint8_t*)0x7fff001feecb = 0x91;
    *(uint8_t*)0x7fff001feeca = 0x5f;
    *(uint8_t*)0x7fff001feec9 = 0x21;
    *(uint64_t*)0x7fff001feec8 = v8938;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t419;
    *(uint8_t*)0x7fff001feee6 = t420;
    *(uint8_t*)0x7fff001feee5 = t421;
    *(uint8_t*)0x7fff001feee4 = t422;
    *(uint8_t*)0x7fff001feee3 = t423;
    *(uint8_t*)0x7fff001feee2 = t424;
    *(uint8_t*)0x7fff001feee1 = t425;
    *(uint64_t*)0x7fff001feee0 = v9208;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x7f;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x1f;
    *(uint8_t*)0x7fff001feef9 = 0xf0;
    *(uint64_t*)0x7fff001feef8 = v9205;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9403;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9551;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v9156;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t426;
    *(uint8_t*)0x7fff001fef36 = t427;
    *(uint8_t*)0x7fff001fef35 = t428;
    *(uint8_t*)0x7fff001fef34 = t429;
    *(uint8_t*)0x7fff001fef33 = t430;
    *(uint8_t*)0x7fff001fef32 = t431;
    *(uint8_t*)0x7fff001fef31 = t432;
    *(uint64_t*)0x7fff001fef30 = v9400;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v9199;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t433;
    *(uint8_t*)0x7fff001fef66 = t434;
    *(uint8_t*)0x7fff001fef65 = t435;
    *(uint8_t*)0x7fff001fef64 = t436;
    *(uint8_t*)0x7fff001fef63 = t437;
    *(uint8_t*)0x7fff001fef62 = t438;
    *(uint8_t*)0x7fff001fef61 = t439;
    *(uint64_t*)0x7fff001fef60 = v9196;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t440;
    *(uint8_t*)0x7fff001fef7e = t441;
    *(uint8_t*)0x7fff001fef7d = t442;
    *(uint8_t*)0x7fff001fef7c = t443;
    *(uint8_t*)0x7fff001fef7b = t444;
    *(uint8_t*)0x7fff001fef7a = t445;
    *(uint8_t*)0x7fff001fef79 = t446;
    *(uint64_t*)0x7fff001fef78 = v9202;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v9564;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t447;
    *(uint8_t*)0x7fff001fefbe = t448;
    *(uint8_t*)0x7fff001fefbd = t449;
    *(uint8_t*)0x7fff001fefbc = t450;
    *(uint8_t*)0x7fff001fefbb = t451;
    *(uint8_t*)0x7fff001fefba = t452;
    *(uint8_t*)0x7fff001fefb9 = t453;
    *(uint64_t*)0x7fff001fefb8 = v9190;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9142;

    // 0x1803a992b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9830;

    // 0x18003118e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9863;

    // 0x18003119f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9884;

    // 0x1813e6a07: push rbp
    *(uint8_t*)0x7fff001fee37 = t447;
    *(uint8_t*)0x7fff001fee36 = t448;
    *(uint8_t*)0x7fff001fee35 = t449;
    *(uint8_t*)0x7fff001fee34 = t450;
    *(uint8_t*)0x7fff001fee33 = t451;
    *(uint8_t*)0x7fff001fee32 = t452;
    *(uint8_t*)0x7fff001fee31 = t453;
    *(uint64_t*)0x7fff001fee30 = v9190;

    // 0x1813e6a16: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x9e;
    *(uint8_t*)0x7fff001fed66 = 0xc3;
    *(uint8_t*)0x7fff001fed65 = 0x6f;
    *(uint8_t*)0x7fff001fed64 = 0x5a;
    *(uint8_t*)0x7fff001fed63 = 0x6e;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0x6a;
    *(uint64_t*)0x7fff001fed60 = v9945;

    // 0x1813e6a22: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t454;
    *(uint8_t*)0x7fff001fed06 = t455;
    *(uint8_t*)0x7fff001fed05 = t456;
    *(uint8_t*)0x7fff001fed04 = t457;
    *(uint8_t*)0x7fff001fed03 = t458;
    *(uint8_t*)0x7fff001fed02 = t459;
    *(uint8_t*)0x7fff001fed01 = t460;
    *(uint64_t*)0x7fff001fed00 = v9958;

    // 0x1813e6a2e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v9971;

    // 0x1813e6a3a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xe3;
    *(uint8_t*)0x7fff001fee0e = 0x71;
    *(uint8_t*)0x7fff001fee0d = 0x19;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0xa2;
    *(uint8_t*)0x7fff001fee0a = 0xc1;
    *(uint8_t*)0x7fff001fee09 = 0x75;
    *(uint64_t*)0x7fff001fee08 = v9984;

    // 0x1813e6a55: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1be30bb145545313;

    // 0x1813e6a58: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1813e6a68: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1be30bb145545314;

    // 0x1813e6a72: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10037;

    // 0x1813e6a7e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v10052;

    // 0x1813e6aa1: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v10095;

    // 0x1813e6ab7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v10128;

    // 0x1813e6ac6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t461;
    *(uint8_t*)0x7fff001fecfe = t462;
    *(uint8_t*)0x7fff001fecfd = t463;
    *(uint8_t*)0x7fff001fecfc = t464;
    *(uint8_t*)0x7fff001fecfb = t465;
    *(uint8_t*)0x7fff001fecfa = t466;
    *(uint8_t*)0x7fff001fecf9 = t467;
    *(uint64_t*)0x7fff001fecf8 = v10141;

    // 0x1813e6ad5: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t468;
    *(uint8_t*)0x7fff001fecf6 = t469;
    *(uint8_t*)0x7fff001fecf5 = t470;
    *(uint8_t*)0x7fff001fecf4 = t471;
    *(uint8_t*)0x7fff001fecf3 = t472;
    *(uint8_t*)0x7fff001fecf2 = t473;
    *(uint8_t*)0x7fff001fecf1 = t474;
    *(uint64_t*)0x7fff001fecf0 = v10154;

    // 0x1813e6ae4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v10167;

    // 0x1813e6af3: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x80;
    *(uint8_t*)0x7fff001fecea = 0x29;
    *(uint8_t*)0x7fff001fece9 = 0x1f;
    *(uint64_t*)0x7fff001fece8 = v10180;

    // 0x1813e6b02: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v10193;

    // 0x1813e6b11: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t475;
    *(uint8_t*)0x7fff001fed6e = t476;
    *(uint8_t*)0x7fff001fed6d = t477;
    *(uint8_t*)0x7fff001fed6c = t478;
    *(uint8_t*)0x7fff001fed6b = t479;
    *(uint8_t*)0x7fff001fed6a = t480;
    *(uint8_t*)0x7fff001fed69 = t481;
    *(uint64_t*)0x7fff001fed68 = v10206;

    // 0x1813e6b20: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t482;
    *(uint8_t*)0x7fff001fed76 = t483;
    *(uint8_t*)0x7fff001fed75 = t484;
    *(uint8_t*)0x7fff001fed74 = t485;
    *(uint8_t*)0x7fff001fed73 = t486;
    *(uint8_t*)0x7fff001fed72 = t487;
    *(uint8_t*)0x7fff001fed71 = t488;
    *(uint64_t*)0x7fff001fed70 = v10219;

    // 0x1813e6b2f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v10232;

    // 0x1813e6b8f: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xfddc5f80;

    // 0x1813e6b9d: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v9826;

    // 0x1813e6bc2: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xff5701fc;

    // 0x1813e6bcb: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0xa8fe04;

    // 0x1813e6c54: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10556;

    // 0x1813e6c5e: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6c81: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6c89: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6ca9: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v10713;

    // 0x1813e6cf0: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v10844;

    // 0x1813e6d12: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10501;

    // 0x1813e6d27: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v10886;

    // 0x1813e6d3f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10978;

    // 0x1813e6d53: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6d59: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e6d73: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfa9dd7d9fec0fba1;

    // 0x1813e6d76: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1813e6d86: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfa9dd7d9fec0fba2;

    // 0x1813e6d8c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11103;

    // 0x1813e6e3c: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11153;

    // 0x1813e6e65: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v11208;

    // 0x1813e6eb8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6fa0c72f50ceff05;

    // 0x1813e6f3f: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v11587;

    // 0x1813e6f77: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v11499;

    // 0x1813e6fe2: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v11782;

    // 0x1813e70a9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x30;
    *(uint8_t*)0x7fff001fed16 = 0x6a;
    *(uint8_t*)0x7fff001fed15 = 0xb9;
    *(uint8_t*)0x7fff001fed14 = 0x5c;
    *(uint8_t*)0x7fff001fed13 = 0x74;
    *(uint8_t*)0x7fff001fed12 = 0xb6;
    *(uint8_t*)0x7fff001fed11 = 0x79;
    *(uint64_t*)0x7fff001fed10 = v11994;

    // 0x1813e70c7: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t489;
    *(uint8_t*)0x7fff001fed1e = t490;
    *(uint8_t*)0x7fff001fed1d = t491;
    *(uint8_t*)0x7fff001fed1c = t492;
    *(uint8_t*)0x7fff001fed1b = t493;
    *(uint8_t*)0x7fff001fed1a = t494;
    *(uint8_t*)0x7fff001fed19 = t495;
    *(uint64_t*)0x7fff001fed18 = v12022;

    // 0x1813e70d6: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v12047;

    // 0x1813e70eb: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x61;
    *(uint8_t*)0x7fff001fed0e = 0x3b;
    *(uint8_t*)0x7fff001fed0d = 0x87;
    *(uint8_t*)0x7fff001fed0c = 0x75;
    *(uint8_t*)0x7fff001fed0b = 0xeb;
    *(uint8_t*)0x7fff001fed0a = 0xf4;
    *(uint8_t*)0x7fff001fed09 = 0xef;
    *(uint64_t*)0x7fff001fed08 = v12071;

    // 0x1813e7103: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12100;

    // 0x1813e7114: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0xc5;
    *(uint8_t*)0x7fff001fed9e = 0xd0;
    *(uint8_t*)0x7fff001fed9d = 0xa;
    *(uint8_t*)0x7fff001fed9c = 0xd1;
    *(uint8_t*)0x7fff001fed9b = 0x51;
    *(uint8_t*)0x7fff001fed9a = 0x9;
    *(uint8_t*)0x7fff001fed99 = 0xf2;
    *(uint64_t*)0x7fff001fed98 = v12117;

    // 0x1813e715e: mov dword ptr [rdi + rcx], r15d
    *(uint32_t*)0x7fff001fedd0 = 0x7f301e3c;

    // 0x1813e7178: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf10233fcc8c8939a;

    // 0x1813e717f: mov qword ptr [r14 + r11], rdx
    *(uint8_t*)0x7fff001fedd7 = t496;
    *(uint8_t*)0x7fff001fedd6 = t497;
    *(uint8_t*)0x7fff001fedd5 = t498;
    *(uint8_t*)0x7fff001fedd4 = t499;
    *(uint8_t*)0x7fff001fedd3 = t500;
    *(uint8_t*)0x7fff001fedd2 = t501;
    *(uint8_t*)0x7fff001fedd1 = t502;
    *(uint64_t*)0x7fff001fedd0 = v12030;

    // 0x1813e71ce: mov qword ptr [r10 + r11], rcx
    *(uint64_t*)0x7fff001fedd0 = v12316;

    // 0x1813e71d5: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12329;

    // 0x1813e7225: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12436;

    // 0x1813e7255: mov qword ptr [rcx + r11], r13
    *(uint64_t*)0x7fff001fedd0 = v12092;

    // 0x1813e7275: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12536;

    // 0x1813e7291: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x89;
    *(uint8_t*)0x7fff001fed5e = 0x71;
    *(uint8_t*)0x7fff001fed5d = 0x51;
    *(uint8_t*)0x7fff001fed5c = 0xfc;
    *(uint8_t*)0x7fff001fed5b = 0x8;
    *(uint8_t*)0x7fff001fed5a = 0x88;
    *(uint8_t*)0x7fff001fed59 = 0xe8;
    *(uint64_t*)0x7fff001fed58 = v12278;

    // 0x1813e72c8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x63a4b6873ae44f26;

    // 0x1813e72cf: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12658;

    // 0x1813e7305: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12715;

    // 0x1813e73de: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12974;

    // 0x1813e743d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xad402fd94ad9cbb6;

    // 0x1813e7472: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13147;

    // 0x1813e7480: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x57;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0x4c;
    *(uint8_t*)0x7fff001fed44 = 0xaf;
    *(uint8_t*)0x7fff001fed43 = 0x14;
    *(uint8_t*)0x7fff001fed42 = 0xe0;
    *(uint8_t*)0x7fff001fed41 = 0xf4;
    *(uint64_t*)0x7fff001fed40 = v13176;

    // 0x1813e757c: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13456;

    // 0x1813e75cd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2f07f548c4d344a6;

    // 0x1813e7607: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x77;
    *(uint8_t*)0x7fff001fed4e = 0xe8;
    *(uint8_t*)0x7fff001fed4d = 0xdb;
    *(uint8_t*)0x7fff001fed4c = 0x8a;
    *(uint8_t*)0x7fff001fed4b = 0x8b;
    *(uint8_t*)0x7fff001fed4a = 0xe9;
    *(uint8_t*)0x7fff001fed49 = 0x5f;
    *(uint64_t*)0x7fff001fed48 = v13632;

    // 0x1813e7662: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x5e;
    *(uint8_t*)0x7fff001fedce = 0xae;
    *(uint8_t*)0x7fff001fedcd = 0x6e;
    *(uint8_t*)0x7fff001fedcc = 0xf4;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x7a;
    *(uint8_t*)0x7fff001fedc9 = 0xa7;
    *(uint64_t*)0x7fff001fedc8 = v13752;

    // 0x1813e7675: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13614;

    // 0x1813e769a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13734;

    // 0x1813e76a1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x7d;
    *(uint8_t*)0x7fff001fee06 = 0xa3;
    *(uint8_t*)0x7fff001fee05 = 0xc7;
    *(uint8_t*)0x7fff001fee04 = 0xe8;
    *(uint8_t*)0x7fff001fee03 = 0x1c;
    *(uint8_t*)0x7fff001fee02 = 0x8d;
    *(uint8_t*)0x7fff001fee01 = 0xa5;
    *(uint64_t*)0x7fff001fee00 = v13862;

    // 0x1813e774e: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14098;

    // 0x1813e77de: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x79;
    *(uint8_t*)0x7fff001fedb6 = 0xb7;
    *(uint8_t*)0x7fff001fedb5 = 0x82;
    *(uint8_t*)0x7fff001fedb4 = 0x97;
    *(uint8_t*)0x7fff001fedb3 = 0x79;
    *(uint8_t*)0x7fff001fedb2 = 0x54;
    *(uint8_t*)0x7fff001fedb1 = 0xad;
    *(uint64_t*)0x7fff001fedb0 = v14246;

    // 0x1813e7817: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xe4;
    *(uint8_t*)0x7fff001fedc6 = 0x6f;
    *(uint8_t*)0x7fff001fedc5 = 0xca;
    *(uint8_t*)0x7fff001fedc4 = 0xb3;
    *(uint8_t*)0x7fff001fedc3 = 0x84;
    *(uint8_t*)0x7fff001fedc2 = 0x4d;
    *(uint8_t*)0x7fff001fedc1 = 0xe5;
    *(uint64_t*)0x7fff001fedc0 = v14340;

    // 0x1813e782e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x29;
    *(uint8_t*)0x7fff001fedbe = 0xdb;
    *(uint8_t*)0x7fff001fedbd = 0xb7;
    *(uint8_t*)0x7fff001fedbc = 0xcc;
    *(uint8_t*)0x7fff001fedbb = 0x96;
    *(uint8_t*)0x7fff001fedba = 0xd8;
    *(uint8_t*)0x7fff001fedb9 = 0x95;
    *(uint64_t*)0x7fff001fedb8 = v14368;

    // 0x1813e7915: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0xff382f87;

    // 0x1813e792e: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v14751;

    // 0x1813e793b: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e7959: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x1813e7962: test r11d, r11d
    *(bytes<0>*)<sym> = 0x4;

    // 0x1813e7971: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e797e: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = 0x7d;
    *(uint8_t*)0x7fff001fee46 = 0xa3;
    *(uint8_t*)0x7fff001fee45 = 0xc7;
    *(uint8_t*)0x7fff001fee44 = 0xe8;
    *(uint8_t*)0x7fff001fee43 = 0x1c;
    *(uint8_t*)0x7fff001fee42 = 0x8d;
    *(uint8_t*)0x7fff001fee41 = 0xa5;
    *(uint64_t*)0x7fff001fee40 = v14896;

    // 0x1813e7981: mov qword ptr [r9 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t503;
    *(uint8_t*)0x7fff001fee7e = t504;
    *(uint8_t*)0x7fff001fee7d = t505;
    *(uint8_t*)0x7fff001fee7c = t506;
    *(uint8_t*)0x7fff001fee7b = t507;
    *(uint8_t*)0x7fff001fee7a = t508;
    *(uint8_t*)0x7fff001fee79 = t509;
    *(uint64_t*)0x7fff001fee78 = v14120;

    // 0x1813e7985: mov qword ptr [r9 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v14565;

    // 0x1813e798e: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813e7a2d: mov qword ptr [r9 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t510;
    *(uint8_t*)0x7fff001feec6 = t511;
    *(uint8_t*)0x7fff001feec5 = t512;
    *(uint8_t*)0x7fff001feec4 = t513;
    *(uint8_t*)0x7fff001feec3 = t514;
    *(uint8_t*)0x7fff001feec2 = t515;
    *(uint8_t*)0x7fff001feec1 = t516;
    *(uint64_t*)0x7fff001feec0 = v15159;

    // 0x1813e7b29: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t517;
    *(uint8_t*)0x7fff001feee6 = t518;
    *(uint8_t*)0x7fff001feee5 = t519;
    *(uint8_t*)0x7fff001feee4 = t520;
    *(uint8_t*)0x7fff001feee3 = t521;
    *(uint8_t*)0x7fff001feee2 = t522;
    *(uint8_t*)0x7fff001feee1 = t523;
    *(uint64_t*)0x7fff001feee0 = v15422;

    // 0x1813e7b85: mov qword ptr [r13 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf0;
    *(uint64_t*)0x7fff001fef08 = v15555;

    // 0x1813e7c68: mov qword ptr [rdx + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v15771;

    // 0x1813e7c8e: mov qword ptr [rdx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t524;
    *(uint8_t*)0x7fff001fef7e = t525;
    *(uint8_t*)0x7fff001fef7d = t526;
    *(uint8_t*)0x7fff001fef7c = t527;
    *(uint8_t*)0x7fff001fef7b = t528;
    *(uint8_t*)0x7fff001fef7a = t529;
    *(uint8_t*)0x7fff001fef79 = t530;
    *(uint64_t*)0x7fff001fef78 = v15813;

    // 0x1813e7d45: mov qword ptr [r10 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v16013;

    // 0x1813e7da7: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v16124;

    // 0x1803968f8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1803968fd;

    // 0x180396905: call 0x180015b94
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x18039690a;

    // 0x180015b94: push r15
    *(uint8_t*)0x7fff001feff7 = t531;
    *(uint8_t*)0x7fff001feff6 = t532;
    *(uint8_t*)0x7fff001feff5 = t533;
    *(uint8_t*)0x7fff001feff4 = t534;
    *(uint8_t*)0x7fff001feff3 = t535;
    *(uint8_t*)0x7fff001feff2 = t536;
    *(uint8_t*)0x7fff001feff1 = t537;
    *(uint64_t*)0x7fff001feff0 = v16309;

    // 0x180015b96: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x7f;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x1f;
    *(uint8_t*)0x7fff001fefe9 = 0xf0;
    *(uint64_t*)0x7fff001fefe8 = v16313;

    // 0x180015b98: push r13
    *(uint8_t*)0x7fff001fefe7 = t538;
    *(uint8_t*)0x7fff001fefe6 = t539;
    *(uint8_t*)0x7fff001fefe5 = t540;
    *(uint8_t*)0x7fff001fefe4 = t541;
    *(uint8_t*)0x7fff001fefe3 = t542;
    *(uint8_t*)0x7fff001fefe2 = t543;
    *(uint8_t*)0x7fff001fefe1 = t544;
    *(uint64_t*)0x7fff001fefe0 = v16333;

    // 0x180015b9a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16323;

    // 0x180015b9c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t545;
    *(uint8_t*)0x7fff001fefd6 = t546;
    *(uint8_t*)0x7fff001fefd5 = t547;
    *(uint8_t*)0x7fff001fefd4 = t548;
    *(uint8_t*)0x7fff001fefd3 = t549;
    *(uint8_t*)0x7fff001fefd2 = t550;
    *(uint8_t*)0x7fff001fefd1 = t551;
    *(uint64_t*)0x7fff001fefd0 = v16329;

    // 0x180015b9d: push rdi
    *(uint8_t*)0x7fff001fefcf = t552;
    *(uint8_t*)0x7fff001fefce = t553;
    *(uint8_t*)0x7fff001fefcd = t554;
    *(uint8_t*)0x7fff001fefcc = t555;
    *(uint8_t*)0x7fff001fefcb = t556;
    *(uint8_t*)0x7fff001fefca = t557;
    *(uint8_t*)0x7fff001fefc9 = t558;
    *(uint64_t*)0x7fff001fefc8 = v16287;

    // 0x180015b9e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t559;
    *(uint8_t*)0x7fff001fefc6 = t560;
    *(uint8_t*)0x7fff001fefc5 = t561;
    *(uint8_t*)0x7fff001fefc4 = t562;
    *(uint8_t*)0x7fff001fefc3 = t563;
    *(uint8_t*)0x7fff001fefc2 = t564;
    *(uint8_t*)0x7fff001fefc1 = t565;
    *(uint64_t*)0x7fff001fefc0 = v16343;

    // 0x180015b9f: push rbx
    *(uint8_t*)0x7fff001fefbf = t566;
    *(uint8_t*)0x7fff001fefbe = t567;
    *(uint8_t*)0x7fff001fefbd = t568;
    *(uint8_t*)0x7fff001fefbc = t569;
    *(uint8_t*)0x7fff001fefbb = t570;
    *(uint8_t*)0x7fff001fefba = t571;
    *(uint8_t*)0x7fff001fefb9 = t572;
    *(uint64_t*)0x7fff001fefb8 = v16321;

    // 0x180015c18: cmp rbx, rbp
    *(bytes<0>*)<sym> = v16542;

    // 0x180015c41: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v16315;

    // 0x180015c4d: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fefaf = t573;
    *(uint8_t*)0x7fff001fefae = t574;
    *(uint8_t*)0x7fff001fefad = t575;
    *(uint8_t*)0x7fff001fefac = t576;
    *(uint8_t*)0x7fff001fefab = t577;
    *(uint8_t*)0x7fff001fefaa = t578;
    *(uint8_t*)0x7fff001fefa9 = t579;
    *(uint64_t*)0x7fff001fefa8 = v16561;

    // 0x180015c73: cmp rax, r14
    *(bytes<0>*)<sym> = t580;

    // 0x180015c76: mov word ptr [rsp + 0x26], r10w
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x5c;
    *(uint16_t*)0x7fff001fefa6 = 0x5c;

    // 0x180015ca3: mov ecx, r15d
    *(bytes<0>*)<sym> = t581;

    // 0x180015cdf: call r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x1;
    *(uint8_t*)0x7fff001fef79 = 0x5c;
    *(uint64_t*)0x7fff001fef78 = 0x180015ce2;

    // 0x19e461f496f261db: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t582;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t582;

    // 0x19e461f496f261dd: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t583;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t583;

    // 0x19e461f496f261df: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t584;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t584;

    // 0x19e461f496f261e1: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t585;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t585;

    // 0x19e461f496f261e3: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t586;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t586;

    // 0x19e461f496f261e5: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t587;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t587;

    // 0x19e461f496f261e7: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t588;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t588;

    // 0x19e461f496f261e9: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t589;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t589;

    // 0x19e461f496f261eb: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t590;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t590;

    // 0x19e461f496f261ed: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t591;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t591;

    // 0x19e461f496f261ef: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t592;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t592;

    // 0x19e461f496f261f1: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t593;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t593;

    // 0x19e461f496f261f3: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t594;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t594;

    // 0x19e461f496f261f5: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t595;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t595;

    // 0x19e461f496f261f7: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t596;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t596;

    // 0x19e461f496f261f9: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t597;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t597;

    // 0x19e461f496f261fb: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t598;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t598;

    // 0x19e461f496f261fd: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t599;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t599;

    // 0x19e461f496f261ff: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t600;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t600;

    // 0x19e461f496f26201: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t601;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t601;

    // 0x19e461f496f26203: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t602;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t602;

    // 0x19e461f496f26205: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t603;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t603;

    // 0x19e461f496f26207: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t604;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t604;

    // 0x19e461f496f26209: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t605;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t605;

    // 0x19e461f496f2620b: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t606;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t606;

    // 0x19e461f496f2620d: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t607;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t607;

    // 0x19e461f496f2620f: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t608;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t608;

    // 0x19e461f496f26211: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t609;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t609;

    // 0x19e461f496f26213: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t610;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t610;

    // 0x19e461f496f26215: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t611;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t611;

    // 0x19e461f496f26217: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t612;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t612;

    // 0x19e461f496f26219: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t613;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t613;

    // 0x19e461f496f2621b: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t614;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t614;

    // 0x19e461f496f2621d: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t615;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t615;

    // 0x19e461f496f2621f: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t616;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t616;

    // 0x19e461f496f26221: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t617;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t617;

    // 0x19e461f496f26223: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t618;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t618;

    // 0x19e461f496f26225: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t619;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t619;

    // 0x19e461f496f26227: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t620;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t620;

    // 0x19e461f496f26229: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t621;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t621;

    // 0x19e461f496f2622b: add byte ptr [rax], al
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t622;
    *(uint8_t*)0xa1ffbbfdc2a0e82a = t622;
```
