# Devirtualized pseudocode — chain bdll_1803e0500

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e0500` |
| seed | `0x4d79073fb6e11983` |
| insns_emulated | `3819` |
| expected_insns | `2103` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd726` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1090 |
| raw mem_writes | 6564 |
| stmts after lifting | 2542 |
| constant-only writes before fold | 1502 |
| constant-only writes after fold  | 1502 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 815 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd728
```

## CSE common sub-expressions

```
    t1 = (v2890 - v2877)
    t2 = (v2892 - v2837)
    t3 = (v2919 + v2911)
    t4 = (v2837 + v2877)
    t5 = concat(extract<63:8>(v2054), 0x0)
    t6 = (v3983 ^ v3981)
    t7 = (v3987 * v3981)
    t8 = (v3998 >> 0x3c)
    t9 = (v4007 >> 0x20)
   t10 = (v4009 >> (zext<64>(extract<7:0>(v4000)) & 0x3f))
   t11 = (v4016 ^ v3994)
   t12 = (v4034 * v3981)
   t13 = (v4047 ^ v4045)
   t14 = (v4049 * v4045)
   t15 = (v4060 >> 0x3c)
   t16 = (v4069 >> 0x20)
   t17 = (v4071 >> (zext<64>(extract<7:0>(v4062)) & 0x3f))
   t18 = (v4078 ^ v4056)
   t19 = (v4085 * v4045)
   t20 = (v4092 ^ v4041)
   t21 = (v4107 ^ v4105)
   t22 = (v4120 * v4105)
   t23 = (v4131 >> 0x3c)
   t24 = (v4140 >> 0x20)
   t25 = (v4142 >> (zext<64>(extract<7:0>(v4133)) & 0x3f))
   t26 = (v4156 ^ v4096)
   t27 = (v4149 ^ v4127)
   t28 = (v4165 * v4105)
   t29 = (v4172 ^ v4103)
   t30 = (v4194 ^ v4176)
   t31 = (v4196 | v4158)
   t32 = (v4212 ^ v4210)
   t33 = (v4214 * v4210)
   t34 = (v4225 >> 0x3c)
   t35 = (v4234 >> 0x20)
   t36 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t37 = (v4243 ^ v4221)
   t38 = (v4250 * v4210)
   t39 = (v4257 ^ v4103)
   t40 = (v4268 ^ v4261)
   t41 = (v4270 | v4203)
   t42 = concat(0x0, ((v4296 == 1) ? 0x1 : 0x0))
   t43 = (v4730 ^ v4728)
   t44 = (v4732 * v4728)
   t45 = (v4743 >> 0x3c)
   t46 = (v4752 >> 0x20)
   t47 = (v4754 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
   t48 = (v4761 ^ v4739)
   t49 = (v4788 * v4728)
   t50 = (v4801 ^ v4799)
   t51 = (v4803 * v4799)
   t52 = (v4814 >> 0x3c)
   t53 = (v4823 >> 0x20)
   t54 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
   t55 = (v4832 ^ v4810)
   t56 = (v4839 * v4799)
   t57 = (v4795 ^ v4846)
   t58 = (v4859 ^ v4857)
   t59 = (v4872 * v4857)
   t60 = (v4883 >> 0x3c)
   t61 = (v4892 >> 0x20)
   t62 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
   t63 = (v4908 ^ v4850)
   t64 = (v4901 ^ v4879)
   t65 = (v4917 * v4857)
   t66 = (v4924 ^ v4846)
   t67 = (v4946 ^ v4928)
   t68 = (v4948 | v4910)
   t69 = concat(extract<63:8>(v4928), ((v4960 == 1) ? 0x1 : 0x0))
   t70 = (v4966 ^ v4964)
   t71 = (v4968 * v4964)
   t72 = (v4979 >> 0x3c)
   t73 = (v4988 >> 0x20)
   t74 = (v4990 >> (zext<64>(extract<7:0>(v4981)) & 0x3f))
   t75 = (v4997 ^ v4975)
   t76 = (v5004 * v4964)
   t77 = concat(extract<63:8>(v4928), 0x0)
   t78 = (v5011 ^ v4846)
   t79 = concat(0x0, ((v5037 == 1) ? 0x1 : 0x0))
   t80 = (v5407 - v5400)
   t81 = (v5417 + v5409)
   t82 = (v5427 + v2877)
   t83 = (v5429 + v5400)
   t84 = (v5437 - v5458)
   t85 = (v5474 - v5468)
   t86 = (v5468 + v5928)
   t87 = (v6060 - v6053)
   t88 = (v6070 + v6062)
   t89 = (v6053 + v2877)
   t90 = concat(extract<63:8>(v6062), 0x0)
   t91 = concat(extract<63:8>(v6062), 0x1)
   t92 = (v6080 + v6099)
   t93 = (v6314 ^ v6312)
   t94 = (v6316 * v6312)
   t95 = (v6327 >> 0x3c)
   t96 = (v6336 >> 0x20)
   t97 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
   t98 = (v6345 ^ v6323)
   t99 = (v6360 * v6312)
  t100 = (v6367 ^ v4103)
  t101 = (v6403 - v6352)
  t102 = (v6421 + v6413)
  t103 = (v6220 ^ v6576)
  t104 = (v6578 * v6576)
  t105 = (v6589 >> 0x3c)
  t106 = (v6598 >> 0x20)
  t107 = (v6600 >> (zext<64>(extract<7:0>(v6591)) & 0x3f))
  t108 = (v6607 ^ v6585)
  t109 = (v6614 * v6576)
  t110 = (v6621 ^ v4846)
  t111 = (v6643 - v6352)
  t112 = (v6689 + v6681)
  t113 = (v6859 - v6857)
  t114 = (v6886 - v6857)
  t115 = -(v6936)
  t116 = (v6928 - v6936)
  t117 = concat(extract<63:8>(v6861), 0x1)
  t118 = concat(0x0, ((v4296 == 0) ? 0x1 : 0x0))
  t119 = concat(0x0, (((v4296 == 0) ? 0x1 : 0x0) | 0x1))
  t120 = concat(0x0, ((((v4296 == 0) ? 0x1 : 0x0) | 0x1) & 0x59))
  t121 = (v7058 - v6948)
  t122 = (v7148 - v7146)
  t123 = zext<?>(v7159)
  t124 = (v7162 * v7150)
  t125 = (v7169 + v7146)
  t126 = (v7219 - v7221)
  t127 = (v7392 - v7396)
  t128 = (v7412 - v7396)
  t129 = (v7418 - v7408)
  t130 = (v7396 + v7438)
  t131 = -(v7438)
  t132 = (v8086 + v8078)
  t133 = (v8152 + v8150)
  t134 = (v8579 * v8577)
  t135 = (v8585 >> 0x20)
  t136 = (v8594 >> 0x3c)
  t137 = (v8587 >> (zext<64>(extract<7:0>(v8596)) & 0x3f))
  t138 = (v8603 ^ v8581)
  t139 = (v8610 * v8577)
  t140 = (v8617 ^ v8575)
  t141 = (v8628 * v8621)
  t142 = -(v8630)
  t143 = (v8646 * v8621)
  t144 = -(v8648)
  t145 = (v8664 * v8621)
  t146 = -(v8666)
  t147 = (v8682 * v8621)
  t148 = -(v8684)
  t149 = (v8700 * v8621)
  t150 = (v8706 ^ v8575)
  t151 = (v8708 ^ v8702)
  t152 = (v8722 * v8621)
  t153 = (v8728 - v8724)
  t154 = extract<63:56>(v2059)
  t155 = extract<55:48>(v2059)
  t156 = extract<47:40>(v2059)
  t157 = extract<39:32>(v2059)
  t158 = extract<31:24>(v2059)
  t159 = extract<23:16>(v2059)
  t160 = extract<15:8>(v2059)
  t161 = extract<63:56>(v2050)
  t162 = extract<55:48>(v2050)
  t163 = extract<47:40>(v2050)
  t164 = extract<39:32>(v2050)
  t165 = extract<31:24>(v2050)
  t166 = extract<23:16>(v2050)
  t167 = extract<15:8>(v2050)
  t168 = extract<63:56>(v2056)
  t169 = extract<55:48>(v2056)
  t170 = extract<47:40>(v2056)
  t171 = extract<39:32>(v2056)
  t172 = extract<31:24>(v2056)
  t173 = extract<23:16>(v2056)
  t174 = extract<15:8>(v2056)
  t175 = extract<63:56>(v2048)
  t176 = extract<55:48>(v2048)
  t177 = extract<47:40>(v2048)
  t178 = extract<39:32>(v2048)
  t179 = extract<31:24>(v2048)
  t180 = extract<23:16>(v2048)
  t181 = extract<15:8>(v2048)
  t182 = extract<63:56>(v2049)
  t183 = extract<55:48>(v2049)
  t184 = extract<47:40>(v2049)
  t185 = extract<39:32>(v2049)
  t186 = extract<31:24>(v2049)
  t187 = extract<23:16>(v2049)
  t188 = extract<15:8>(v2049)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2051)
  t204 = extract<55:48>(v2051)
  t205 = extract<47:40>(v2051)
  t206 = extract<39:32>(v2051)
  t207 = extract<31:24>(v2051)
  t208 = extract<23:16>(v2051)
  t209 = extract<15:8>(v2051)
  t210 = extract<63:56>(v2247)
  t211 = extract<55:48>(v2247)
  t212 = extract<47:40>(v2247)
  t213 = extract<39:32>(v2247)
  t214 = extract<31:24>(v2247)
  t215 = extract<23:16>(v2247)
  t216 = extract<15:8>(v2247)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2057)
  t232 = extract<55:48>(v2057)
  t233 = extract<47:40>(v2057)
  t234 = extract<39:32>(v2057)
  t235 = extract<31:24>(v2057)
  t236 = extract<23:16>(v2057)
  t237 = extract<15:8>(v2057)
  t238 = extract<63:56>(v2877)
  t239 = extract<55:48>(v2877)
  t240 = extract<47:40>(v2877)
  t241 = extract<39:32>(v2877)
  t242 = extract<31:24>(v2877)
  t243 = extract<23:16>(v2877)
  t244 = extract<15:8>(v2877)
  t245 = extract<63:56>(v2892)
  t246 = extract<55:48>(v2892)
  t247 = extract<47:40>(v2892)
  t248 = extract<39:32>(v2892)
  t249 = extract<31:24>(v2892)
  t250 = extract<23:16>(v2892)
  t251 = extract<15:8>(v2892)
  t252 = extract<63:56>(v2941)
  t253 = extract<55:48>(v2941)
  t254 = extract<47:40>(v2941)
  t255 = extract<39:32>(v2941)
  t256 = extract<31:24>(v2941)
  t257 = extract<23:16>(v2941)
  t258 = extract<15:8>(v2941)
  t259 = extract<63:56>(v3985)
  t260 = extract<55:48>(v3985)
  t261 = extract<47:40>(v3985)
  t262 = extract<39:32>(v3985)
  t263 = extract<31:24>(v3985)
  t264 = extract<23:16>(v3985)
  t265 = extract<15:8>(v3985)
  t266 = extract<63:56>(v4103)
  t267 = extract<55:48>(v4103)
  t268 = extract<47:40>(v4103)
  t269 = extract<39:32>(v4103)
  t270 = extract<31:24>(v4103)
  t271 = extract<23:16>(v4103)
  t272 = extract<15:8>(v4103)
  t273 = ((v4296 == 0) ? 0x1 : 0x0)
  t274 = extract<63:56>(v4726)
  t275 = extract<55:48>(v4726)
  t276 = extract<47:40>(v4726)
  t277 = extract<39:32>(v4726)
  t278 = extract<31:24>(v4726)
  t279 = extract<23:16>(v4726)
  t280 = extract<15:8>(v4726)
  t281 = extract<63:56>(v4846)
  t282 = extract<55:48>(v4846)
  t283 = extract<47:40>(v4846)
  t284 = extract<39:32>(v4846)
  t285 = extract<31:24>(v4846)
  t286 = extract<23:16>(v4846)
  t287 = extract<15:8>(v4846)
  t288 = (v5022 - v5029)
  t289 = extract<63:56>(v5277)
  t290 = extract<55:48>(v5277)
  t291 = extract<47:40>(v5277)
  t292 = extract<39:32>(v5277)
  t293 = extract<31:24>(v5277)
  t294 = extract<23:16>(v5277)
  t295 = extract<15:8>(v5277)
  t296 = extract<63:56>(v5290)
  t297 = extract<55:48>(v5290)
  t298 = extract<47:40>(v5290)
  t299 = extract<39:32>(v5290)
  t300 = extract<31:24>(v5290)
  t301 = extract<23:16>(v5290)
  t302 = extract<15:8>(v5290)
  t303 = extract<63:56>(v5303)
  t304 = extract<55:48>(v5303)
  t305 = extract<47:40>(v5303)
  t306 = extract<39:32>(v5303)
  t307 = extract<31:24>(v5303)
  t308 = extract<23:16>(v5303)
  t309 = extract<15:8>(v5303)
  t310 = extract<63:56>(v5316)
  t311 = extract<55:48>(v5316)
  t312 = extract<47:40>(v5316)
  t313 = extract<39:32>(v5316)
  t314 = extract<31:24>(v5316)
  t315 = extract<23:16>(v5316)
  t316 = extract<15:8>(v5316)
  t317 = extract<63:56>(v5329)
  t318 = extract<55:48>(v5329)
  t319 = extract<47:40>(v5329)
  t320 = extract<39:32>(v5329)
  t321 = extract<31:24>(v5329)
  t322 = extract<23:16>(v5329)
  t323 = extract<15:8>(v5329)
  t324 = extract<63:56>(v5342)
  t325 = extract<55:48>(v5342)
  t326 = extract<47:40>(v5342)
  t327 = extract<39:32>(v5342)
  t328 = extract<31:24>(v5342)
  t329 = extract<23:16>(v5342)
  t330 = extract<15:8>(v5342)
  t331 = extract<63:56>(v5355)
  t332 = extract<55:48>(v5355)
  t333 = extract<47:40>(v5355)
  t334 = extract<39:32>(v5355)
  t335 = extract<31:24>(v5355)
  t336 = extract<23:16>(v5355)
  t337 = extract<15:8>(v5355)
  t338 = extract<63:56>(v6220)
  t339 = extract<55:48>(v6220)
  t340 = extract<47:40>(v6220)
  t341 = extract<39:32>(v6220)
  t342 = extract<31:24>(v6220)
  t343 = extract<23:16>(v6220)
  t344 = extract<15:8>(v6220)
  t345 = extract<63:56>(v6371)
  t346 = extract<55:48>(v6371)
  t347 = extract<47:40>(v6371)
  t348 = extract<39:32>(v6371)
  t349 = extract<31:24>(v6371)
  t350 = extract<23:16>(v6371)
  t351 = extract<15:8>(v6371)
  t352 = extract<63:56>(v6625)
  t353 = extract<55:48>(v6625)
  t354 = extract<47:40>(v6625)
  t355 = extract<39:32>(v6625)
  t356 = extract<31:24>(v6625)
  t357 = extract<23:16>(v6625)
  t358 = extract<15:8>(v6625)
  t359 = extract<63:56>(v6940)
  t360 = extract<55:48>(v6940)
  t361 = extract<47:40>(v6940)
  t362 = extract<39:32>(v6940)
  t363 = extract<31:24>(v6940)
  t364 = extract<23:16>(v6940)
  t365 = extract<15:8>(v6940)
  t366 = ((((v4296 == 0) ? 0x1 : 0x0) | 0x1) & 0x59)
  t367 = zext<?>(v7158)
  t368 = extract<63:56>(v7271)
  t369 = extract<55:48>(v7271)
  t370 = extract<47:40>(v7271)
  t371 = extract<39:32>(v7271)
  t372 = extract<31:24>(v7271)
  t373 = extract<23:16>(v7271)
  t374 = extract<15:8>(v7271)
  t375 = extract<63:56>(v7330)
  t376 = extract<55:48>(v7330)
  t377 = extract<47:40>(v7330)
  t378 = extract<39:32>(v7330)
  t379 = extract<31:24>(v7330)
  t380 = extract<23:16>(v7330)
  t381 = extract<15:8>(v7330)
  t382 = extract<63:56>(v7475)
  t383 = extract<55:48>(v7475)
  t384 = extract<47:40>(v7475)
  t385 = extract<39:32>(v7475)
  t386 = extract<31:24>(v7475)
  t387 = extract<23:16>(v7475)
  t388 = extract<15:8>(v7475)
  t389 = extract<63:56>(v7414)
  t390 = extract<55:48>(v7414)
  t391 = extract<47:40>(v7414)
  t392 = extract<39:32>(v7414)
  t393 = extract<31:24>(v7414)
  t394 = extract<23:16>(v7414)
  t395 = extract<15:8>(v7414)
  t396 = extract<63:56>(v7211)
  t397 = extract<55:48>(v7211)
  t398 = extract<47:40>(v7211)
  t399 = extract<39:32>(v7211)
  t400 = extract<31:24>(v7211)
  t401 = extract<23:16>(v7211)
  t402 = extract<15:8>(v7211)
  t403 = extract<63:56>(v8437)
  t404 = extract<55:48>(v8437)
  t405 = extract<47:40>(v8437)
  t406 = extract<39:32>(v8437)
  t407 = extract<31:24>(v8437)
  t408 = extract<23:16>(v8437)
  t409 = extract<15:8>(v8437)
  t410 = extract<63:56>(v8441)
  t411 = extract<55:48>(v8441)
  t412 = extract<47:40>(v8441)
  t413 = extract<39:32>(v8441)
  t414 = extract<31:24>(v8441)
  t415 = extract<23:16>(v8441)
  t416 = extract<15:8>(v8441)
  t417 = extract<63:56>(v8457)
  t418 = extract<55:48>(v8457)
  t419 = extract<47:40>(v8457)
  t420 = extract<39:32>(v8457)
  t421 = extract<31:24>(v8457)
  t422 = extract<23:16>(v8457)
  t423 = extract<15:8>(v8457)
  t424 = extract<63:56>(v8449)
  t425 = extract<55:48>(v8449)
  t426 = extract<47:40>(v8449)
  t427 = extract<39:32>(v8449)
  t428 = extract<31:24>(v8449)
  t429 = extract<23:16>(v8449)
  t430 = extract<15:8>(v8449)
  t431 = extract<7:0>(v8724)
  t432 = (0x2 * extract<7:0>(v8724))
  t433 = (0x3 * extract<7:0>(v8724))
  t434 = (0x4 * extract<7:0>(v8724))
  t435 = (0x5 * extract<7:0>(v8724))
  t436 = (0x6 * extract<7:0>(v8724))
  t437 = (0x7 * extract<7:0>(v8724))
  t438 = (0x8 * extract<7:0>(v8724))
  t439 = (0x9 * extract<7:0>(v8724))
  t440 = (0xa * extract<7:0>(v8724))
  t441 = (0xb * extract<7:0>(v8724))
  t442 = (0xc * extract<7:0>(v8724))
  t443 = (0xd * extract<7:0>(v8724))
  t444 = (0xe * extract<7:0>(v8724))
  t445 = (0xf * extract<7:0>(v8724))
  t446 = (0x10 * extract<7:0>(v8724))
  t447 = (0x11 * extract<7:0>(v8724))
  t448 = (0x12 * extract<7:0>(v8724))
  t449 = (0x13 * extract<7:0>(v8724))
  t450 = (0x14 * extract<7:0>(v8724))
  t451 = (0x15 * extract<7:0>(v8724))
  t452 = (0x16 * extract<7:0>(v8724))
  t453 = (0x17 * extract<7:0>(v8724))
  t454 = (0x18 * extract<7:0>(v8724))
  t455 = (0x19 * extract<7:0>(v8724))
  t456 = (0x1a * extract<7:0>(v8724))
  t457 = (0x1b * extract<7:0>(v8724))
  t458 = (0x1c * extract<7:0>(v8724))
  t459 = (0x1d * extract<7:0>(v8724))
  t460 = (0x1e * extract<7:0>(v8724))
  t461 = (0x1f * extract<7:0>(v8724))
  t462 = (0x20 * extract<7:0>(v8724))
  t463 = (0x21 * extract<7:0>(v8724))
  t464 = (0x22 * extract<7:0>(v8724))
  t465 = (0x23 * extract<7:0>(v8724))
  t466 = (0x24 * extract<7:0>(v8724))
  t467 = (0x25 * extract<7:0>(v8724))
  t468 = (0x26 * extract<7:0>(v8724))
  t469 = (0x27 * extract<7:0>(v8724))
  t470 = (0x28 * extract<7:0>(v8724))
  t471 = (0x29 * extract<7:0>(v8724))
  t472 = (0x2a * extract<7:0>(v8724))
  t473 = (0x2b * extract<7:0>(v8724))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d7d257: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811944e0: mov rbp, rsp
    rbp = v2809;

    // 0x1811944ea: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x1811944f2: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x18119452c: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x18119453f: sub rax, rsi
    rax = t1;

    // 0x181194546: sub rax, rdx
    rax = t2;

    // 0x181194553: add rcx, rax
    rcx = t3;

    // 0x18119455a: add rdx, rsi
    rdx = t4;

    // 0x18119455d: add rdx, rcx
    rdx = v2933;

    // 0x181194570: mov r9, rax
    r9 = v2960;

    // 0x181194573: xor r9, r8
    r9 = v2962;

    // 0x18119457a: mov rcx, r9
    rcx = v2973;

    // 0x181194581: mov rdi, r9
    rdi = v2973;

    // 0x181194595: mov r11, rax
    r11 = v2960;

    // 0x181194598: xor r11, r10
    r11 = v3002;

    // 0x18119459f: mov rcx, r11
    rcx = v3013;

    // 0x1811945a6: mov rsi, r11
    rsi = v3013;

    // 0x1811945ce: mov r10, rcx
    r10 = v3073;

    // 0x1811945e2: mov r8, rax
    r8 = v2960;

    // 0x1811945e5: xor r8, rdi
    r8 = v3093;

    // 0x1811945ec: mov rcx, r8
    rcx = v3104;

    // 0x1811945f3: mov r9, r8
    r9 = v3104;

    // 0x18119462b: mov r9, rax
    r9 = v2960;

    // 0x18119462e: xor r9, r8
    r9 = v3187;

    // 0x181194635: mov rcx, r9
    rcx = v3198;

    // 0x18119463c: mov r10, r9
    r10 = v3198;

    // 0x181194669: mov r10, rcx
    r10 = v3272;

    // 0x181194676: mov r9, rax
    r9 = v2960;

    // 0x181194679: xor r9, rsi
    r9 = v3276;

    // 0x181194680: mov rcx, r9
    rcx = v3287;

    // 0x181194687: mov r8, r9
    r8 = v3287;

    // 0x181194694: mov r11, r10
    r11 = v3316;

    // 0x1811946af: mov r9, rax
    r9 = v2960;

    // 0x1811946b2: xor r9, rdi
    r9 = v3347;

    // 0x1811946b9: mov rcx, r9
    rcx = v3358;

    // 0x1811946c0: mov rsi, r9
    rsi = v3358;

    // 0x1811946de: mov r9, rax
    r9 = v2960;

    // 0x1811946e1: xor r9, rdi
    r9 = v3405;

    // 0x1811946e8: mov rcx, r9
    rcx = v3416;

    // 0x1811946ef: mov r10, r9
    r10 = v3416;

    // 0x18119471f: or r8, rcx
    r8 = v3447;

    // 0x181194737: xor rax, r8
    rax = v3508;

    // 0x18119473e: mov rcx, rax
    rcx = v3517;

    // 0x181194745: mov r9, rax
    r9 = v3517;

    // 0x18119474c: shr r9, cl
    r9 = v3532;

    // 0x18119477e: or rax, r11
    rax = v3588;

    // 0x181194792: seta r14b
    r14 = t5;

    // 0x1811947a0: mov rsi, rbx
    rsi = v2831;

    // 0x1811947a3: xor rsi, rax
    rsi = v3636;

    // 0x1811947aa: mov rcx, rsi
    rcx = v3647;

    // 0x1811947b1: mov rdi, rsi
    rdi = v3647;

    // 0x1811947be: mov r10, rdi
    r10 = v3676;

    // 0x1811947cb: mov rdi, rbx
    rdi = v2831;

    // 0x1811947ce: mov r9, rbx
    r9 = v2831;

    // 0x1811947d1: xor rdi, rsi
    rdi = v3685;

    // 0x1811947d8: mov rcx, rdi
    rcx = v3698;

    // 0x1811947df: mov r8, rdi
    r8 = v3698;

    // 0x181194801: mov rdx, r12
    rdx = v2673;

    // 0x181194813: mov rsi, r10
    rsi = v3727;

    // 0x18119483a: mov rdi, rbx
    rdi = v2831;

    // 0x181194844: xor rdi, rax
    rdi = v3821;

    // 0x18119484b: mov rcx, rdi
    rcx = v3843;

    // 0x181194852: mov r8, rdi
    r8 = v3843;

    // 0x18119488f: xor r9, r8
    r9 = v3930;

    // 0x181194896: mov rcx, r9
    rcx = v3939;

    // 0x18119489d: mov rdi, r9
    rdi = v3939;

    // 0x1811948a7: mov rcx, qword ptr [rdx + 0xb8]
    rcx = v2054;

    // 0x1811948bf: mov rax, rcx
    rax = v3968;

    // 0x1811948c2: mov rbx, rcx
    rbx = v3968;

    // 0x1811948c5: xor rax, r10
    rax = t6;

    // 0x1811948c8: imul rax, r10
    rax = t7;

    // 0x1811948cc: mov rcx, rax
    rcx = v3994;

    // 0x1811948cf: shr rcx, 0x3c
    rcx = t8;

    // 0x1811948d3: mov r11, rax
    r11 = v3994;

    // 0x1811948d6: shr r11, 0x20
    r11 = t9;

    // 0x1811948da: shr r11, cl
    r11 = t10;

    // 0x1811948e4: xor r11, rax
    r11 = t11;

    // 0x1811948e7: imul r11, r10
    r11 = t12;

    // 0x1811948f5: mov r10, rbx
    r10 = v3985;

    // 0x1811948f8: xor r10, r9
    r10 = t13;

    // 0x1811948fb: imul r10, r9
    r10 = t14;

    // 0x1811948ff: mov rcx, r10
    rcx = v4056;

    // 0x181194902: shr rcx, 0x3c
    rcx = t15;

    // 0x181194906: mov r8, r10
    r8 = v4056;

    // 0x181194909: shr r8, 0x20
    r8 = t16;

    // 0x18119490d: shr r8, cl
    r8 = t17;

    // 0x181194910: xor r8, r10
    r8 = t18;

    // 0x181194913: imul r8, r9
    r8 = t19;

    // 0x181194917: xor r8, r11
    r8 = t20;

    // 0x18119491a: mov rax, r11
    rax = v4041;

    // 0x181194927: mov r10, rbx
    r10 = v3985;

    // 0x18119492e: xor r10, r9
    r10 = t21;

    // 0x181194931: imul r10, r9
    r10 = t22;

    // 0x181194935: mov rcx, r10
    rcx = v4127;

    // 0x181194938: shr rcx, 0x3c
    rcx = t23;

    // 0x18119493c: mov r11, r10
    r11 = v4127;

    // 0x18119493f: shr r11, 0x20
    r11 = t24;

    // 0x181194943: shr r11, cl
    r11 = t25;

    // 0x181194950: xor rcx, r8
    rcx = t26;

    // 0x181194953: xor r11, r10
    r11 = t27;

    // 0x181194956: imul r11, r9
    r11 = t28;

    // 0x18119495a: xor r11, rax
    r11 = t29;

    // 0x18119496e: xor r8, r11
    r8 = t30;

    // 0x181194971: or r8, rcx
    r8 = t31;

    // 0x18119497e: mov r10, rbx
    r10 = v3985;

    // 0x181194981: xor r10, r9
    r10 = t32;

    // 0x181194984: imul r10, r9
    r10 = t33;

    // 0x181194988: mov rcx, r10
    rcx = v4221;

    // 0x18119498b: shr rcx, 0x3c
    rcx = t34;

    // 0x18119498f: mov r11, r10
    r11 = v4221;

    // 0x181194992: shr r11, 0x20
    r11 = t35;

    // 0x181194996: shr r11, cl
    r11 = t36;

    // 0x181194999: xor r11, r10
    r11 = t37;

    // 0x18119499c: imul r11, r9
    r11 = t38;

    // 0x1811949a0: xor r11, rax
    r11 = t39;

    // 0x1811949ad: xor rcx, r11
    rcx = t40;

    // 0x1811949b6: or rcx, r8
    rcx = t41;

    // 0x1811949b9: sete r9b
    r9 = t42;

    // 0x1811949bd: mov r8, r9
    r8 = v4298;

    // 0x1811949e7: mov rdx, qword ptr [rdx + 0x1a8]
    rdx = v2755;

    // 0x1811949f8: mov r9, rdx
    r9 = v4356;

    // 0x181194a02: mov rcx, r9
    rcx = v4369;

    // 0x181194a09: mov rax, r9
    rax = v4369;

    // 0x181194a1d: mov r11, rdx
    r11 = v4356;

    // 0x181194a27: mov rcx, r11
    rcx = v4409;

    // 0x181194a2e: mov rbx, r11
    rbx = v4409;

    // 0x181194a67: mov r10, rdx
    r10 = v4356;

    // 0x181194a71: mov rcx, r10
    rcx = v4498;

    // 0x181194a78: mov r11, r10
    r11 = v4498;

    // 0x181194aaa: mov rsi, rdi
    rsi = v4578;

    // 0x181194abe: mov r13, r15
    r13 = v2833;

    // 0x181194adb: mov rcx, rdx
    rcx = v4645;

    // 0x181194ae2: mov r11, rdx
    r11 = v4645;

    // 0x181194b11: mov r15, r9
    r15 = v4720;

    // 0x181194b14: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3751;

    // 0x181194b1b: mov rax, qword ptr [r8 + 0x120]
    rax = v2058;

    // 0x181194b2c: mov r11, rax
    r11 = v4726;

    // 0x181194b2f: xor r11, r10
    r11 = t43;

    // 0x181194b32: imul r11, r10
    r11 = t44;

    // 0x181194b36: mov rcx, r11
    rcx = v4739;

    // 0x181194b39: shr rcx, 0x3c
    rcx = t45;

    // 0x181194b3d: mov r9, r11
    r9 = v4739;

    // 0x181194b40: shr r9, 0x20
    r9 = t46;

    // 0x181194b44: shr r9, cl
    r9 = t47;

    // 0x181194b54: xor r9, r11
    r9 = t48;

    // 0x181194b57: imul r9, r10
    r9 = t49;

    // 0x181194b65: mov r11, rax
    r11 = v4726;

    // 0x181194b68: xor r11, r10
    r11 = t50;

    // 0x181194b6b: imul r11, r10
    r11 = t51;

    // 0x181194b6f: mov rcx, r11
    rcx = v4810;

    // 0x181194b72: shr rcx, 0x3c
    rcx = t52;

    // 0x181194b76: mov rdx, r11
    rdx = v4810;

    // 0x181194b79: shr rdx, 0x20
    rdx = t53;

    // 0x181194b7d: shr rdx, cl
    rdx = t54;

    // 0x181194b80: xor rdx, r11
    rdx = t55;

    // 0x181194b83: imul rdx, r10
    rdx = t56;

    // 0x181194b87: xor r9, rdx
    r9 = t57;

    // 0x181194b94: mov r11, rax
    r11 = v4726;

    // 0x181194b9b: xor r11, r10
    r11 = t58;

    // 0x181194b9e: imul r11, r10
    r11 = t59;

    // 0x181194ba2: mov rcx, r11
    rcx = v4879;

    // 0x181194ba5: shr rcx, 0x3c
    rcx = t60;

    // 0x181194ba9: mov rbx, r11
    rbx = v4879;

    // 0x181194bac: shr rbx, 0x20
    rbx = t61;

    // 0x181194bb0: shr rbx, cl
    rbx = t62;

    // 0x181194bbd: xor rcx, r9
    rcx = t63;

    // 0x181194bc0: xor rbx, r11
    rbx = t64;

    // 0x181194bc3: imul rbx, r10
    rbx = t65;

    // 0x181194bc7: xor rbx, rdx
    rbx = t66;

    // 0x181194bdb: xor r9, rbx
    r9 = t67;

    // 0x181194bde: or r9, rcx
    r9 = t68;

    // 0x181194be1: sete bl
    rbx = t69;

    // 0x181194bee: mov r10, rax
    r10 = v4726;

    // 0x181194bf1: xor r10, r9
    r10 = t70;

    // 0x181194bf4: imul r10, r9
    r10 = t71;

    // 0x181194bf8: mov rcx, r10
    rcx = v4975;

    // 0x181194bfb: shr rcx, 0x3c
    rcx = t72;

    // 0x181194bff: mov r11, r10
    r11 = v4975;

    // 0x181194c02: shr r11, 0x20
    r11 = t73;

    // 0x181194c06: shr r11, cl
    r11 = t74;

    // 0x181194c09: xor r11, r10
    r11 = t75;

    // 0x181194c0c: imul r11, r9
    r11 = t76;

    // 0x181194c10: and bl, r14b
    rbx = t77;

    // 0x181194c13: xor r11, rdx
    r11 = t78;

    // 0x181194c29: sete r9b
    r9 = t79;

    // 0x181194c3a: mov rax, qword ptr [rbp - 0x30]
    rax = v3808;

    // 0x181194c42: or r12, rax
    r12 = v3928;

    // 0x181194c50: mov rax, rsi
    rax = v4585;

    // 0x181194c53: or rax, rcx
    rax = v5079;

    // 0x181194c5a: or r15, r9
    r15 = v5045;

    // 0x181194c61: or r12, rax
    r12 = v5072;

    // 0x181194c64: or r12, qword ptr [rbp - 0x88]
    r12 = v5130;

    // 0x181194c6b: or r12, r15
    r12 = v5137;

    // 0x181194c6e: mov r14, qword ptr [rbp - 0x38]
    r14 = v3606;

    // 0x181194c7f: imul rcx, r12
    rcx = v5160;

    // 0x181194c9a: imul rcx, r12
    rcx = v5176;

    // 0x181194cec: imul rax, r14
    rax = v5239;

    // 0x181194cfb: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x181194d05: mov rax, qword ptr [r8 + 8]
    rax = v2059;

    // 0x181194d10: mov rax, qword ptr [r8 + 0x38]
    rax = v2050;

    // 0x181194d1b: mov rax, qword ptr [r8 + 0x78]
    rax = v2048;

    // 0x181194d26: mov rax, qword ptr [r8 + 0x80]
    rax = v2049;

    // 0x181194d34: mov rax, qword ptr [r8 + 0xa0]
    rax = v2055;

    // 0x181194d42: mov rax, qword ptr [r8 + 0xc8]
    rax = v2051;

    // 0x181194d50: mov rax, qword ptr [r8 + 0xf0]
    rax = v2247;

    // 0x181194d5e: mov rax, qword ptr [r8 + 0x198]
    rax = v2729;

    // 0x181194d76: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2941;

    // 0x181194d91: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2892;

    // 0x181194d95: sub rcx, rax
    rcx = t80;

    // 0x181194da2: add rdx, rcx
    rdx = t81;

    // 0x181194daf: add r10, qword ptr [rbp - 0x18]
    r10 = t82;

    // 0x181194db3: add r10, rax
    r10 = t83;

    // 0x181194db6: mov rax, qword ptr [rbp - 0x10]
    rax = v2875;

    // 0x181194dc9: sub r10, rcx
    r10 = t84;

    // 0x181194dcc: imul r10, r14
    r10 = v5460;

    // 0x181194dda: sub r12, r10
    r12 = t85;

    // 0x181194de1: mov rax, rsi
    rax = v5385;

    // 0x181194e12: mov r8, rsi
    r8 = v5385;

    // 0x181194e46: mov r13, r8
    r13 = v5640;

    // 0x181194e49: xor r13, rax
    r13 = v5647;

    // 0x181194e50: mov rcx, r13
    rcx = v5658;

    // 0x181194e57: mov rdx, r13
    rdx = v5658;

    // 0x181194e72: mov r13, r8
    r13 = v5640;

    // 0x181194e75: xor r13, rax
    r13 = v5698;

    // 0x181194e7c: mov rcx, r13
    rcx = v5709;

    // 0x181194e83: mov rsi, r13
    rsi = v5709;

    // 0x181194ea1: mov rdi, r8
    rdi = v5640;

    // 0x181194ea4: xor rdi, r13
    rdi = v5756;

    // 0x181194eab: mov rcx, rdi
    rcx = v5767;

    // 0x181194eb2: mov rax, rdi
    rax = v5767;

    // 0x181194edd: xor r8, rdx
    r8 = v5823;

    // 0x181194ee4: mov rcx, r8
    rcx = v5832;

    // 0x181194eeb: mov rdi, r8
    rdi = v5832;

    // 0x181194f2e: lea rax, [r10 + rax]
    rax = t86;

    // 0x181194f39: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5385;

    // 0x181194f86: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2892;

    // 0x181194f8a: sub rdx, rax
    rdx = t87;

    // 0x181194f97: add rcx, rdx
    rcx = t88;

    // 0x181194f9a: add rax, qword ptr [rbp - 0x18]
    rax = t89;

    // 0x181194f9e: mov dl, byte ptr [rbp - 0x58]
    rdx = t90;

    // 0x181194fa1: or dl, byte ptr [rbp - 1]
    rdx = t91;

    // 0x181194fa7: imul rcx, rsi
    rcx = v6072;

    // 0x181194fab: add rax, rcx
    rax = t92;

    // 0x181194fb5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3753;

    // 0x181194fc9: imul rdx, rsi
    rdx = v6125;

    // 0x181194fd2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3910;

    // 0x181194ffa: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2831;

    // 0x181195001: xor r9, rax
    r9 = v6178;

    // 0x181195008: mov rcx, r9
    rcx = v6189;

    // 0x18119500f: mov r8, r9
    r8 = v6189;

    // 0x181195023: mov r15, qword ptr [rbp - 0x40]
    r15 = v4726;

    // 0x18119502b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4330;

    // 0x181195057: mov r11, rcx
    r11 = v6235;

    // 0x18119506b: sub rsi, rax
    rsi = v6298;

    // 0x18119506e: imul rsi, qword ptr [rbp - 0x38]
    rsi = v6300;

    // 0x18119507d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3985;

    // 0x181195081: xor r9, rdx
    r9 = t93;

    // 0x181195084: imul r9, rdx
    r9 = t94;

    // 0x181195088: mov rcx, r9
    rcx = v6323;

    // 0x18119508b: shr rcx, 0x3c
    rcx = t95;

    // 0x18119508f: mov r8, r9
    r8 = v6323;

    // 0x181195092: shr r8, 0x20
    r8 = t96;

    // 0x181195096: shr r8, cl
    r8 = t97;

    // 0x181195099: add rsi, rax
    rsi = v6308;

    // 0x18119509c: xor r8, r9
    r8 = t98;

    // 0x18119509f: imul r8, rdx
    r8 = t99;

    // 0x1811950a3: xor r8, qword ptr [rbp - 0x120]
    r8 = t100;

    // 0x1811950c0: mov rax, r8
    rax = v6371;

    // 0x1811950c3: sub rax, rsi
    rax = t101;

    // 0x1811950c6: sub rax, r12
    rax = v6405;

    // 0x1811950d3: add r13, rax
    r13 = t102;

    // 0x1811950e0: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4356;

    // 0x1811950ee: mov rcx, rdx
    rcx = v6442;

    // 0x1811950f5: mov r8, rdx
    r8 = v6442;

    // 0x1811950fc: shr r8, cl
    r8 = v6457;

    // 0x18119510d: mov rcx, r8
    rcx = v6482;

    // 0x181195114: mov r8, qword ptr [rbp - 0x88]
    r8 = v4598;

    // 0x181195123: add rax, rsi
    rax = v6352;

    // 0x181195133: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5079;

    // 0x181195141: sub rcx, r12
    rcx = v6534;

    // 0x181195144: sub rcx, r13
    rcx = v6542;

    // 0x181195147: sub rcx, rdx
    rcx = v6550;

    // 0x181195161: xor r15, r14
    r15 = t103;

    // 0x181195164: imul r15, r14
    r15 = t104;

    // 0x181195168: mov rcx, r15
    rcx = v6585;

    // 0x18119516b: shr rcx, 0x3c
    rcx = t105;

    // 0x18119516f: mov rdi, r15
    rdi = v6585;

    // 0x181195172: shr rdi, 0x20
    rdi = t106;

    // 0x181195176: shr rdi, cl
    rdi = t107;

    // 0x181195179: xor rdi, r15
    rdi = t108;

    // 0x18119517c: imul rdi, r14
    rdi = t109;

    // 0x181195180: xor rdi, qword ptr [rbp - 0x100]
    rdi = t110;

    // 0x18119518b: mov rcx, rdi
    rcx = v6625;

    // 0x18119518e: sub rcx, rsi
    rcx = t111;

    // 0x181195191: sub rcx, r12
    rcx = v6645;

    // 0x181195194: sub rcx, r13
    rcx = v6653;

    // 0x18119519f: sub rcx, rdx
    rcx = v6661;

    // 0x1811951a2: sub rcx, r10
    rcx = v6673;

    // 0x1811951af: add rsi, rcx
    rsi = t112;

    // 0x1811951b9: add rax, rdx
    rax = v6699;

    // 0x1811951bc: add rax, r10
    rax = v6707;

    // 0x1811951d4: add rcx, rsi
    rcx = v6725;

    // 0x1811951db: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3254;

    // 0x1811951f8: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5303;

    // 0x1811951ff: add rcx, r15
    rcx = v6771;

    // 0x181195206: sub r15, r11
    r15 = v6767;

    // 0x181195209: mov r9, r11
    r9 = v6781;

    // 0x18119520c: mov r10, qword ptr [rbp - 0x58]
    r10 = v6163;

    // 0x181195210: add r10, r15
    r10 = v6785;

    // 0x18119521e: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3566;

    // 0x181195225: or rsi, qword ptr [rbp - 0x168]
    rsi = v3488;

    // 0x181195235: mov rax, qword ptr [rbp - 0xf8]
    rax = v5290;

    // 0x18119523c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5355;

    // 0x181195243: sub rsi, rax
    rsi = t113;

    // 0x181195246: mov rdx, r8
    rdx = v6502;

    // 0x181195249: mov r14, r8
    r14 = v6502;

    // 0x18119524c: mov r13, qword ptr [rbp - 0x80]
    r13 = v4578;

    // 0x181195250: or rdx, r13
    rdx = v6873;

    // 0x181195257: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5368;

    // 0x18119525e: sub r11, rax
    r11 = t114;

    // 0x181195261: mov r8, rax
    r8 = v6857;

    // 0x181195264: sub r11, rdx
    r11 = v6888;

    // 0x18119526b: add r11, rdx
    r11 = v6882;

    // 0x18119526e: mov rax, qword ptr [rbp - 0x50]
    rax = v3985;

    // 0x181195272: add rax, r15
    rax = v6918;

    // 0x181195275: add r15, qword ptr [rbp - 0x40]
    r15 = v4726;

    // 0x181195279: imul rax, qword ptr [rbp - 0x38]
    rax = v6920;

    // 0x18119527e: add r9, rax
    r9 = v6936;

    // 0x181195281: mov r12, r9
    r12 = v6940;

    // 0x181195288: sub r10, rax
    r10 = t115;

    // 0x18119528b: sub r15, rax
    r15 = t116;

    // 0x181195298: mov rax, qword ptr [rbp - 0xb0]
    rax = v4618;

    // 0x1811952aa: mov sil, byte ptr [rbp - 1]
    rsi = t117;

    // 0x1811952b1: mov bl, byte ptr [rbp - 2]
    rbx = t118;

    // 0x1811952b4: or bl, sil
    rbx = t119;

    // 0x1811952b7: and bl, dl
    rbx = t120;

    // 0x1811952b9: mov r9, r8
    r9 = v6896;

    // 0x1811952bc: add r9, r11
    r9 = v7028;

    // 0x1811952c2: mov r8, qword ptr [rbp - 0x28]
    r8 = v5112;

    // 0x1811952ca: mov rax, r10
    rax = v6961;

    // 0x1811952d1: mov rdi, rcx
    rdi = v6773;

    // 0x1811952d4: sub rdi, r12
    rdi = t121;

    // 0x1811952d7: sub rdi, rax
    rdi = v7060;

    // 0x1811952da: mov rsi, rdi
    rsi = v7068;

    // 0x1811952e1: sub r15, rax
    r15 = v6969;

    // 0x1811952e4: mov r12, rax
    r12 = v7054;

    // 0x1811952e7: sub r15, rsi
    r15 = v7082;

    // 0x1811952ea: mov rax, qword ptr [rbp - 0x90]
    rax = v5079;

    // 0x1811952f5: sub rdi, rsi
    rdi = v7068;

    // 0x1811952f8: sub rdi, r15
    rdi = v7106;

    // 0x1811952ff: mov r10, r8
    r10 = v7046;

    // 0x181195302: or r8, rax
    r8 = v7100;

    // 0x181195309: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5277;

    // 0x181195310: mov rax, qword ptr [rbp - 0x128]
    rax = v5342;

    // 0x181195317: sub rax, rcx
    rax = t122;

    // 0x18119531a: movzx edx, bl
    rdx = t123;

    // 0x18119531d: or rdx, r8
    rdx = v7160;

    // 0x181195320: imul rdx, rax
    rdx = t124;

    // 0x181195324: mov rax, qword ptr [rbp - 0x30]
    rax = v5094;

    // 0x181195328: or rax, r14
    rax = v6871;

    // 0x18119532f: mov r8, r14
    r8 = v6871;

    // 0x181195332: or r10, rax
    r10 = v7175;

    // 0x181195335: mov rax, qword ptr [rbp - 0x78]
    rax = v6839;

    // 0x181195339: or rax, r10
    rax = v7195;

    // 0x18119533c: add rdx, rcx
    rdx = t125;

    // 0x18119533f: mov r14, rcx
    r14 = v7146;

    // 0x181195342: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6026;

    // 0x181195346: sub r14, rcx
    r14 = t126;

    // 0x18119534d: mov rax, qword ptr [rbp - 0xa0]
    rax = v3751;

    // 0x181195354: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6737;

    // 0x18119535b: add r14, rcx
    r14 = v7221;

    // 0x18119535e: mov rbx, rcx
    rbx = v7221;

    // 0x181195365: add r11, r9
    r11 = v7030;

    // 0x18119536c: mov r14, rax
    r14 = v7235;

    // 0x18119537e: add rax, qword ptr [rbp - 0x40]
    rax = v6940;

    // 0x181195382: add rax, r12
    rax = v7298;

    // 0x181195385: add rax, rsi
    rax = v7306;

    // 0x181195388: add rax, r15
    rax = v7314;

    // 0x18119538b: add rdi, rax
    rdi = v7322;

    // 0x181195392: mov rax, qword ptr [rbp - 0x188]
    rax = v3316;

    // 0x181195399: mov r11, qword ptr [rbp - 0x98]
    r11 = v6235;

    // 0x1811953a0: or rax, r11
    rax = v7351;

    // 0x1811953a3: or rax, qword ptr [rbp - 0x190]
    rax = v3588;

    // 0x1811953aa: or rax, r10
    rax = v7360;

    // 0x1811953ad: mov rcx, rax
    rcx = v7367;

    // 0x1811953ba: imul rax, rcx
    rax = v7376;

    // 0x1811953cf: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5316;

    // 0x1811953d6: sub rax, rdi
    rax = t127;

    // 0x1811953d9: mov r12, qword ptr [rbp - 0x38]
    r12 = v3606;

    // 0x1811953dd: imul rax, r12
    rax = v7398;

    // 0x1811953e1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5329;

    // 0x1811953e8: imul rcx, rsi
    rcx = v7412;

    // 0x1811953ec: sub rsi, rdi
    rsi = t128;

    // 0x1811953ef: sub rsi, rax
    rsi = t129;

    // 0x1811953f6: add rsi, rax
    rsi = v7408;

    // 0x1811953f9: add rdi, rsi
    rdi = t130;

    // 0x1811953fc: mov rax, qword ptr [rbp - 0x28]
    rax = v7128;

    // 0x181195400: or rax, r8
    rax = v7193;

    // 0x181195403: neg rsi
    rsi = t131;

    // 0x18119540a: add rsi, rdi
    rsi = v7446;

    // 0x181195414: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5192;

    // 0x181195448: mov rbx, r11
    rbx = v7351;

    // 0x181195499: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2831;

    // 0x1811954c0: add r14, r13
    r14 = v7581;

    // 0x1811954c3: mov rbx, r15
    rbx = v7595;

    // 0x1811954c6: sub rbx, r13
    rbx = v7607;

    // 0x1811954d7: add r13, rbx
    r13 = v7619;

    // 0x1811954da: add rbx, qword ptr [rbp - 0x150]
    rbx = v5209;

    // 0x1811954e1: imul r13, r12
    r13 = v7627;

    // 0x1811954e5: add r14, r13
    r14 = v7643;

    // 0x1811954ee: mov rax, qword ptr [rbp - 0x30]
    rax = v7175;

    // 0x1811954f6: add r14, rax
    r14 = v7647;

    // 0x1811954f9: sub rbx, rax
    rbx = v7663;

    // 0x1811954fc: sub r15, rax
    r15 = v7655;

    // 0x1811954ff: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4770;

    // 0x18119550a: add r14, rbx
    r14 = v7677;

    // 0x18119550d: sub r15, rbx
    r15 = v7693;

    // 0x181195510: mov rax, qword ptr [rbp - 0xc0]
    rax = v5045;

    // 0x18119551b: add r15, r14
    r15 = v7707;

    // 0x18119551e: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3751;

    // 0x18119552c: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5224;

    // 0x181195544: add rbx, rsi
    rbx = v7763;

    // 0x181195547: mov r12, qword ptr [rbp - 0x88]
    r12 = v4598;

    // 0x181195552: sub rsi, rbx
    rsi = v7549;

    // 0x18119555f: add r14, rsi
    r14 = v7787;

    // 0x181195566: sub rsi, r14
    rsi = v7779;

    // 0x181195573: add r15, rsi
    r15 = v7809;

    // 0x181195576: add rbx, rdx
    rbx = v7543;

    // 0x181195579: add rbx, r14
    rbx = v7797;

    // 0x181195586: add rdx, rbx
    rdx = v7835;

    // 0x18119558d: add rdx, r15
    rdx = v7837;

    // 0x1811955a1: add rdx, r10
    rdx = v7868;

    // 0x1811955a8: sub r10, rdx
    r10 = v7561;

    // 0x1811955b5: add rsi, r10
    rsi = v7890;

    // 0x1811955bc: sub r10, rsi
    r10 = v7882;

    // 0x1811955c9: add rbx, r10
    rbx = v7912;

    // 0x1811955cc: add rdx, r8
    rdx = v7555;

    // 0x1811955cf: add rdx, rsi
    rdx = v7900;

    // 0x1811955dc: add rsi, rdx
    rsi = v7938;

    // 0x1811955e3: add rsi, rbx
    rsi = v7940;

    // 0x1811955f7: add rdx, rdi
    rdx = v7971;

    // 0x1811955fe: sub rdi, rdx
    rdi = v7573;

    // 0x18119560b: add rsi, rdi
    rsi = v7993;

    // 0x181195612: sub rdi, rsi
    rdi = v7985;

    // 0x18119561f: add r8, rdi
    r8 = v8015;

    // 0x181195622: add rdx, rcx
    rdx = v7567;

    // 0x181195625: add rdx, rsi
    rdx = v8003;

    // 0x181195632: add rcx, rdx
    rcx = v8041;

    // 0x181195639: mov r14, rax
    r14 = v7723;

    // 0x18119563c: add rcx, r8
    rcx = v8043;

    // 0x181195646: mov rax, qword ptr [rbp - 0x48]
    rax = v6371;

    // 0x18119564a: sub rax, r9
    rax = v8076;

    // 0x181195657: add rcx, rax
    rcx = t132;

    // 0x18119565e: add rcx, r9
    rcx = v7577;

    // 0x181195661: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6482;

    // 0x181195665: sub rdx, rcx
    rdx = v8108;

    // 0x181195679: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6625;

    // 0x18119567d: sub rdx, rcx
    rdx = v8132;

    // 0x181195680: sub rdx, rax
    rdx = v8134;

    // 0x181195683: mov rsi, rdx
    rsi = v8142;

    // 0x181195690: add rdx, rsi
    rdx = t133;

    // 0x181195693: add rcx, qword ptr [rbp - 0xc8]
    rcx = v5264;

    // 0x18119569a: add rcx, rax
    rcx = v8162;

    // 0x1811956ae: add rax, rdx
    rax = v8180;

    // 0x1811956c9: imul rdi, qword ptr [rbp - 0x38]
    rdi = v8213;

    // 0x1811956e0: sub rdi, rax
    rdi = v8221;

    // 0x1811956f4: sub rdi, rcx
    rdi = v8239;

    // 0x18119570c: sub rdi, rdx
    rdi = v8261;

    // 0x181195720: sub rdi, rsi
    rdi = v8283;

    // 0x181195723: mov r8, rdi
    r8 = v8305;

    // 0x181195737: add rax, qword ptr [rbp - 0x170]
    rax = v5245;

    // 0x18119573e: add rax, rcx
    rax = v8329;

    // 0x181195741: add rax, rdx
    rax = v8337;

    // 0x181195744: add rax, rsi
    rax = v8345;

    // 0x181195747: add rax, rdi
    rax = v8353;

    // 0x18119575b: mov r12, r11
    r12 = v7737;

    // 0x181195765: pop rbp
    rbp = v2057;

    // 0x180390df7: mov rsp, r12
    rsp = v8387;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7250;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7271;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7330;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7475;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7494;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7414;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7211;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7729;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7750;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8431;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8429;

    // 0x180185aad: mov rdx, rcx
    rdx = v8429;

    // 0x180185ab0: imul rdx, rax
    rdx = t134;

    // 0x180185ab4: mov r15, rdx
    r15 = v8581;

    // 0x180185ab7: shr r15, 0x20
    r15 = t135;

    // 0x180185abb: mov rcx, rdx
    rcx = v8581;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t136;

    // 0x180185ac2: shr r15, cl
    r15 = t137;

    // 0x180185ac5: xor r15, rdx
    r15 = t138;

    // 0x180185ac8: imul r15, rax
    r15 = t139;

    // 0x180185acc: xor r15, rbx
    r15 = t140;

    // 0x180185ad9: imul rax, r15
    rax = t141;

    // 0x180185ae4: neg rax
    rax = t142;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t143;

    // 0x180185b00: neg rax
    rax = t144;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t145;

    // 0x180185b1c: neg rax
    rax = t146;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t147;

    // 0x180185b38: neg rax
    rax = t148;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t149;

    // 0x180185b57: xor r8, rbx
    r8 = t150;

    // 0x180185b5a: xor r8, rax
    r8 = t151;

    // 0x180185b67: imul rax, r15
    rax = t152;

    // 0x180185b72: sub r9, rax
    r9 = t153;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t154;
    *(uint8_t*)0x7fff001fee4e = t155;
    *(uint8_t*)0x7fff001fee4d = t156;
    *(uint8_t*)0x7fff001fee4c = t157;
    *(uint8_t*)0x7fff001fee4b = t158;
    *(uint8_t*)0x7fff001fee4a = t159;
    *(uint8_t*)0x7fff001fee49 = t160;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t161;
    *(uint8_t*)0x7fff001fee7e = t162;
    *(uint8_t*)0x7fff001fee7d = t163;
    *(uint8_t*)0x7fff001fee7c = t164;
    *(uint8_t*)0x7fff001fee7b = t165;
    *(uint8_t*)0x7fff001fee7a = t166;
    *(uint8_t*)0x7fff001fee79 = t167;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t175;
    *(uint8_t*)0x7fff001feebe = t176;
    *(uint8_t*)0x7fff001feebd = t177;
    *(uint8_t*)0x7fff001feebc = t178;
    *(uint8_t*)0x7fff001feebb = t179;
    *(uint8_t*)0x7fff001feeba = t180;
    *(uint8_t*)0x7fff001feeb9 = t181;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t182;
    *(uint8_t*)0x7fff001feec6 = t183;
    *(uint8_t*)0x7fff001feec5 = t184;
    *(uint8_t*)0x7fff001feec4 = t185;
    *(uint8_t*)0x7fff001feec3 = t186;
    *(uint8_t*)0x7fff001feec2 = t187;
    *(uint8_t*)0x7fff001feec1 = t188;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t189;
    *(uint8_t*)0x7fff001feee6 = t190;
    *(uint8_t*)0x7fff001feee5 = t191;
    *(uint8_t*)0x7fff001feee4 = t192;
    *(uint8_t*)0x7fff001feee3 = t193;
    *(uint8_t*)0x7fff001feee2 = t194;
    *(uint8_t*)0x7fff001feee1 = t195;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t196;
    *(uint8_t*)0x7fff001feefe = t197;
    *(uint8_t*)0x7fff001feefd = t198;
    *(uint8_t*)0x7fff001feefc = t199;
    *(uint8_t*)0x7fff001feefb = t200;
    *(uint8_t*)0x7fff001feefa = t201;
    *(uint8_t*)0x7fff001feef9 = t202;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t203;
    *(uint8_t*)0x7fff001fef0e = t204;
    *(uint8_t*)0x7fff001fef0d = t205;
    *(uint8_t*)0x7fff001fef0c = t206;
    *(uint8_t*)0x7fff001fef0b = t207;
    *(uint8_t*)0x7fff001fef0a = t208;
    *(uint8_t*)0x7fff001fef09 = t209;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t210;
    *(uint8_t*)0x7fff001fef36 = t211;
    *(uint8_t*)0x7fff001fef35 = t212;
    *(uint8_t*)0x7fff001fef34 = t213;
    *(uint8_t*)0x7fff001fef33 = t214;
    *(uint8_t*)0x7fff001fef32 = t215;
    *(uint8_t*)0x7fff001fef31 = t216;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t217;
    *(uint8_t*)0x7fff001fef66 = t218;
    *(uint8_t*)0x7fff001fef65 = t219;
    *(uint8_t*)0x7fff001fef64 = t220;
    *(uint8_t*)0x7fff001fef63 = t221;
    *(uint8_t*)0x7fff001fef62 = t222;
    *(uint8_t*)0x7fff001fef61 = t223;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t224;
    *(uint8_t*)0x7fff001fef7e = t225;
    *(uint8_t*)0x7fff001fef7d = t226;
    *(uint8_t*)0x7fff001fef7c = t227;
    *(uint8_t*)0x7fff001fef7b = t228;
    *(uint8_t*)0x7fff001fef7a = t229;
    *(uint8_t*)0x7fff001fef79 = t230;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t231;
    *(uint8_t*)0x7fff001fefbe = t232;
    *(uint8_t*)0x7fff001fefbd = t233;
    *(uint8_t*)0x7fff001fefbc = t234;
    *(uint8_t*)0x7fff001fefbb = t235;
    *(uint8_t*)0x7fff001fefba = t236;
    *(uint8_t*)0x7fff001fefb9 = t237;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e0517: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d7d268: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d7d276: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180d7d288: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180d7d29a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180d7d2af: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1811944df: push rbp
    *(uint8_t*)0x7fff001fee37 = t231;
    *(uint8_t*)0x7fff001fee36 = t232;
    *(uint8_t*)0x7fff001fee35 = t233;
    *(uint8_t*)0x7fff001fee34 = t234;
    *(uint8_t*)0x7fff001fee33 = t235;
    *(uint8_t*)0x7fff001fee32 = t236;
    *(uint8_t*)0x7fff001fee31 = t237;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181194511: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdb39b9c10458f3e9;

    // 0x181194514: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181194525: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdb39b9c10458f3ea;

    // 0x181194534: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t238;
    *(uint8_t*)0x7fff001fee1e = t239;
    *(uint8_t*)0x7fff001fee1d = t240;
    *(uint8_t*)0x7fff001fee1c = t241;
    *(uint8_t*)0x7fff001fee1b = t242;
    *(uint8_t*)0x7fff001fee1a = t243;
    *(uint8_t*)0x7fff001fee19 = t244;
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x181194542: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t245;
    *(uint8_t*)0x7fff001fedee = t246;
    *(uint8_t*)0x7fff001feded = t247;
    *(uint8_t*)0x7fff001fedec = t248;
    *(uint8_t*)0x7fff001fedeb = t249;
    *(uint8_t*)0x7fff001fedea = t250;
    *(uint8_t*)0x7fff001fede9 = t251;
    *(uint64_t*)0x7fff001fede8 = v2892;

    // 0x181194560: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t252;
    *(uint8_t*)0x7fff001fee16 = t253;
    *(uint8_t*)0x7fff001fee15 = t254;
    *(uint8_t*)0x7fff001fee14 = t255;
    *(uint8_t*)0x7fff001fee13 = t256;
    *(uint8_t*)0x7fff001fee12 = t257;
    *(uint8_t*)0x7fff001fee11 = t258;
    *(uint64_t*)0x7fff001fee10 = v2941;

    // 0x1811945d1: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xed;
    *(uint8_t*)0x7fff001fecb6 = 0x6d;
    *(uint8_t*)0x7fff001fecb5 = 0x4e;
    *(uint8_t*)0x7fff001fecb4 = 0x2d;
    *(uint8_t*)0x7fff001fecb3 = 0x5c;
    *(uint8_t*)0x7fff001fecb2 = 0xe3;
    *(uint8_t*)0x7fff001fecb1 = 0x75;
    *(uint64_t*)0x7fff001fecb0 = v3073;

    // 0x181194614: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3153;

    // 0x18119465f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x77;
    *(uint8_t*)0x7fff001fecbe = 0x50;
    *(uint8_t*)0x7fff001fecbd = 0x73;
    *(uint8_t*)0x7fff001fecbc = 0x44;
    *(uint8_t*)0x7fff001fecbb = 0x9d;
    *(uint8_t*)0x7fff001fecba = 0x56;
    *(uint8_t*)0x7fff001fecb9 = 0xf6;
    *(uint64_t*)0x7fff001fecb8 = v3254;

    // 0x181194697: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3316;

    // 0x181194722: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3488;

    // 0x181194766: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3566;

    // 0x181194777: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3588;

    // 0x181194781: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3606;

    // 0x18119478f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc49e9e7dd7f10068;

    // 0x18119480c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3753;

    // 0x181194825: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3790;

    // 0x18119482c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3808;

    // 0x18119483d: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x181194866: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x1f;
    *(uint8_t*)0x7fff001fed1e = 0x80;
    *(uint8_t*)0x7fff001fed1d = 0xaa;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x2a;
    *(uint8_t*)0x7fff001fed1a = 0xa3;
    *(uint8_t*)0x7fff001fed19 = 0x7;
    *(uint64_t*)0x7fff001fed18 = v3727;

    // 0x18119487d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3910;

    // 0x1811948ae: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v3751;

    // 0x18119492a: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t259;
    *(uint8_t*)0x7fff001fede6 = t260;
    *(uint8_t*)0x7fff001fede5 = t261;
    *(uint8_t*)0x7fff001fede4 = t262;
    *(uint8_t*)0x7fff001fede3 = t263;
    *(uint8_t*)0x7fff001fede2 = t264;
    *(uint8_t*)0x7fff001fede1 = t265;
    *(uint64_t*)0x7fff001fede0 = v3985;

    // 0x18119495d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t266;
    *(uint8_t*)0x7fff001fed16 = t267;
    *(uint8_t*)0x7fff001fed15 = t268;
    *(uint8_t*)0x7fff001fed14 = t269;
    *(uint8_t*)0x7fff001fed13 = t270;
    *(uint8_t*)0x7fff001fed12 = t271;
    *(uint8_t*)0x7fff001fed11 = t272;
    *(uint64_t*)0x7fff001fed10 = v4103;

    // 0x1811949c0: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t273;
    *(uint8_t*)0x7fff001fee2e = t273;

    // 0x1811949d2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1b3415320e32345f;

    // 0x1811949d8: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4330;

    // 0x1811949e3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4343;

    // 0x181194a60: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x76;
    *(uint8_t*)0x7fff001fed26 = 0x9f;
    *(uint8_t*)0x7fff001fed25 = 0xd5;
    *(uint8_t*)0x7fff001fed24 = 0xd9;
    *(uint8_t*)0x7fff001fed23 = 0x30;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0x21;
    *(uint64_t*)0x7fff001fed20 = v4356;

    // 0x181194a8c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xa;
    *(uint8_t*)0x7fff001fed2e = 0xc7;
    *(uint8_t*)0x7fff001fed2d = 0xf3;
    *(uint8_t*)0x7fff001fed2c = 0xb5;
    *(uint8_t*)0x7fff001fed2b = 0xc5;
    *(uint8_t*)0x7fff001fed2a = 0xa2;
    *(uint8_t*)0x7fff001fed29 = 0x51;
    *(uint64_t*)0x7fff001fed28 = v4445;

    // 0x181194aa3: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x181194aad: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4578;

    // 0x181194ab4: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4598;

    // 0x181194b0a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdfcea671f3aec0a8;

    // 0x181194b4d: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4770;

    // 0x181194b97: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t274;
    *(uint8_t*)0x7fff001fedf6 = t275;
    *(uint8_t*)0x7fff001fedf5 = t276;
    *(uint8_t*)0x7fff001fedf4 = t277;
    *(uint8_t*)0x7fff001fedf3 = t278;
    *(uint8_t*)0x7fff001fedf2 = t279;
    *(uint8_t*)0x7fff001fedf1 = t280;
    *(uint64_t*)0x7fff001fedf0 = v4726;

    // 0x181194bca: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t281;
    *(uint8_t*)0x7fff001fed36 = t282;
    *(uint8_t*)0x7fff001fed35 = t283;
    *(uint8_t*)0x7fff001fed34 = t284;
    *(uint8_t*)0x7fff001fed33 = t285;
    *(uint8_t*)0x7fff001fed32 = t286;
    *(uint8_t*)0x7fff001fed31 = t287;
    *(uint64_t*)0x7fff001fed30 = v4846;

    // 0x181194c20: cmp r11, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x181194c33: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5045;

    // 0x181194c49: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5079;

    // 0x181194c56: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5094;

    // 0x181194c5d: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v5112;

    // 0x181194cb3: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5192;

    // 0x181194ccc: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x1;
    *(uint8_t*)0x7fff001fece6 = 0x77;
    *(uint8_t*)0x7fff001fece5 = 0xa2;
    *(uint8_t*)0x7fff001fece4 = 0xc;
    *(uint8_t*)0x7fff001fece3 = 0x31;
    *(uint8_t*)0x7fff001fece2 = 0x61;
    *(uint8_t*)0x7fff001fece1 = 0x8b;
    *(uint64_t*)0x7fff001fece0 = v5209;

    // 0x181194cdb: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5224;

    // 0x181194cf4: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xe7;
    *(uint8_t*)0x7fff001fecc6 = 0x65;
    *(uint8_t*)0x7fff001fecc5 = 0xfa;
    *(uint8_t*)0x7fff001fecc4 = 0xc2;
    *(uint8_t*)0x7fff001fecc3 = 0x59;
    *(uint8_t*)0x7fff001fecc2 = 0x4b;
    *(uint8_t*)0x7fff001fecc1 = 0x7a;
    *(uint64_t*)0x7fff001fecc0 = v5245;

    // 0x181194cfe: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x60;
    *(uint8_t*)0x7fff001fed6e = 0x25;
    *(uint8_t*)0x7fff001fed6d = 0x37;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x54;
    *(uint8_t*)0x7fff001fed6a = 0x89;
    *(uint8_t*)0x7fff001fed69 = 0x86;
    *(uint64_t*)0x7fff001fed68 = v5264;

    // 0x181194d09: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t289;
    *(uint8_t*)0x7fff001fed06 = t290;
    *(uint8_t*)0x7fff001fed05 = t291;
    *(uint8_t*)0x7fff001fed04 = t292;
    *(uint8_t*)0x7fff001fed03 = t293;
    *(uint8_t*)0x7fff001fed02 = t294;
    *(uint8_t*)0x7fff001fed01 = t295;
    *(uint64_t*)0x7fff001fed00 = v5277;

    // 0x181194d14: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t296;
    *(uint8_t*)0x7fff001fed3e = t297;
    *(uint8_t*)0x7fff001fed3d = t298;
    *(uint8_t*)0x7fff001fed3c = t299;
    *(uint8_t*)0x7fff001fed3b = t300;
    *(uint8_t*)0x7fff001fed3a = t301;
    *(uint8_t*)0x7fff001fed39 = t302;
    *(uint64_t*)0x7fff001fed38 = v5290;

    // 0x181194d1f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t303;
    *(uint8_t*)0x7fff001fed56 = t304;
    *(uint8_t*)0x7fff001fed55 = t305;
    *(uint8_t*)0x7fff001fed54 = t306;
    *(uint8_t*)0x7fff001fed53 = t307;
    *(uint8_t*)0x7fff001fed52 = t308;
    *(uint8_t*)0x7fff001fed51 = t309;
    *(uint64_t*)0x7fff001fed50 = v5303;

    // 0x181194d2d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t310;
    *(uint8_t*)0x7fff001fecfe = t311;
    *(uint8_t*)0x7fff001fecfd = t312;
    *(uint8_t*)0x7fff001fecfc = t313;
    *(uint8_t*)0x7fff001fecfb = t314;
    *(uint8_t*)0x7fff001fecfa = t315;
    *(uint8_t*)0x7fff001fecf9 = t316;
    *(uint64_t*)0x7fff001fecf8 = v5316;

    // 0x181194d3b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t317;
    *(uint8_t*)0x7fff001fecf6 = t318;
    *(uint8_t*)0x7fff001fecf5 = t319;
    *(uint8_t*)0x7fff001fecf4 = t320;
    *(uint8_t*)0x7fff001fecf3 = t321;
    *(uint8_t*)0x7fff001fecf2 = t322;
    *(uint8_t*)0x7fff001fecf1 = t323;
    *(uint64_t*)0x7fff001fecf0 = v5329;

    // 0x181194d49: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t324;
    *(uint8_t*)0x7fff001fed0e = t325;
    *(uint8_t*)0x7fff001fed0d = t326;
    *(uint8_t*)0x7fff001fed0c = t327;
    *(uint8_t*)0x7fff001fed0b = t328;
    *(uint8_t*)0x7fff001fed0a = t329;
    *(uint8_t*)0x7fff001fed09 = t330;
    *(uint64_t*)0x7fff001fed08 = v5342;

    // 0x181194d57: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t331;
    *(uint8_t*)0x7fff001fed4e = t332;
    *(uint8_t*)0x7fff001fed4d = t333;
    *(uint8_t*)0x7fff001fed4c = t334;
    *(uint8_t*)0x7fff001fed4b = t335;
    *(uint8_t*)0x7fff001fed4a = t336;
    *(uint8_t*)0x7fff001fed49 = t337;
    *(uint64_t*)0x7fff001fed48 = v5355;

    // 0x181194d65: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x30;
    *(uint8_t*)0x7fff001fed46 = 0xf;
    *(uint8_t*)0x7fff001fed45 = 0xe4;
    *(uint8_t*)0x7fff001fed44 = 0x3a;
    *(uint8_t*)0x7fff001fed43 = 0xcc;
    *(uint8_t*)0x7fff001fed42 = 0x38;
    *(uint8_t*)0x7fff001fed41 = 0x40;
    *(uint64_t*)0x7fff001fed40 = v5368;

    // 0x181194d87: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x56;
    *(uint8_t*)0x7fff001fed86 = 0x6d;
    *(uint8_t*)0x7fff001fed85 = 0xbf;
    *(uint8_t*)0x7fff001fed84 = 0xfd;
    *(uint8_t*)0x7fff001fed83 = 0x90;
    *(uint8_t*)0x7fff001fed82 = 0x51;
    *(uint8_t*)0x7fff001fed81 = 0xa3;
    *(uint64_t*)0x7fff001fed80 = v4618;

    // 0x181194df4: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x181194e15: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5385;

    // 0x181194e1f: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181194e29: cmp eax, 0xb
    *(bytes<0>*)<sym> = 0x0;

    // 0x181194f5f: cmp r11d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xa;

    // 0x181194f6d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6026;

    // 0x181194f71: mov dword ptr [r12 + rax], esi
    *(uint8_t*)0x24b = 0x0;
    *(uint8_t*)0x24a = 0x0;
    *(uint8_t*)0x249 = 0x0;
    *(uint8_t*)0x248 = 0xa;
    *(uint32_t*)0x248 = 0xa;

    // 0x181194fe8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6163;

    // 0x181195027: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fed5f = t338;
    *(uint8_t*)0x7fff001fed5e = t339;
    *(uint8_t*)0x7fff001fed5d = t340;
    *(uint8_t*)0x7fff001fed5c = t341;
    *(uint8_t*)0x7fff001fed5b = t342;
    *(uint8_t*)0x7fff001fed5a = t343;
    *(uint8_t*)0x7fff001fed59 = t344;
    *(uint64_t*)0x7fff001fed58 = v6220;

    // 0x181195042: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x93;
    *(uint8_t*)0x7fff001fedce = 0xaf;
    *(uint8_t*)0x7fff001fedcd = 0x35;
    *(uint8_t*)0x7fff001fedcc = 0x87;
    *(uint8_t*)0x7fff001fedcb = 0x75;
    *(uint8_t*)0x7fff001fedca = 0xfd;
    *(uint8_t*)0x7fff001fedc9 = 0x53;
    *(uint64_t*)0x7fff001fedc8 = v6253;

    // 0x18119505a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6235;

    // 0x1811950aa: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t345;
    *(uint8_t*)0x7fff001fedee = t346;
    *(uint8_t*)0x7fff001feded = t347;
    *(uint8_t*)0x7fff001fedec = t348;
    *(uint8_t*)0x7fff001fedeb = t349;
    *(uint8_t*)0x7fff001fedea = t350;
    *(uint8_t*)0x7fff001fede9 = t351;
    *(uint64_t*)0x7fff001fede8 = v6371;

    // 0x181195110: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x21;
    *(uint8_t*)0x7fff001fedc6 = 0x84;
    *(uint8_t*)0x7fff001fedc5 = 0xc4;
    *(uint8_t*)0x7fff001fedc4 = 0x98;
    *(uint8_t*)0x7fff001fedc3 = 0xd9;
    *(uint8_t*)0x7fff001fedc2 = 0x88;
    *(uint8_t*)0x7fff001fedc1 = 0xb5;
    *(uint64_t*)0x7fff001fedc0 = v6482;

    // 0x181195187: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t352;
    *(uint8_t*)0x7fff001fedd6 = t353;
    *(uint8_t*)0x7fff001fedd5 = t354;
    *(uint8_t*)0x7fff001fedd4 = t355;
    *(uint8_t*)0x7fff001fedd3 = t356;
    *(uint8_t*)0x7fff001fedd2 = t357;
    *(uint8_t*)0x7fff001fedd1 = t358;
    *(uint64_t*)0x7fff001fedd0 = v6625;

    // 0x1811951d7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x3c;
    *(uint8_t*)0x7fff001fee1e = 0x30;
    *(uint8_t*)0x7fff001fee1d = 0x38;
    *(uint8_t*)0x7fff001fee1c = 0x71;
    *(uint8_t*)0x7fff001fee1b = 0x23;
    *(uint8_t*)0x7fff001fee1a = 0x2;
    *(uint8_t*)0x7fff001fee19 = 0x6b;
    *(uint64_t*)0x7fff001fee18 = v6737;

    // 0x181195231: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6839;

    // 0x181195284: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t359;
    *(uint8_t*)0x7fff001fedf6 = t360;
    *(uint8_t*)0x7fff001fedf5 = t361;
    *(uint8_t*)0x7fff001fedf4 = t362;
    *(uint8_t*)0x7fff001fedf3 = t363;
    *(uint8_t*)0x7fff001fedf2 = t364;
    *(uint8_t*)0x7fff001fedf1 = t365;
    *(uint64_t*)0x7fff001fedf0 = v6940;

    // 0x1811952a2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x7e;
    *(uint8_t*)0x7fff001fede6 = 0x29;
    *(uint8_t*)0x7fff001fede5 = 0xe2;
    *(uint8_t*)0x7fff001fede4 = 0x20;
    *(uint8_t*)0x7fff001fede3 = 0xe4;
    *(uint8_t*)0x7fff001fede2 = 0xc1;
    *(uint8_t*)0x7fff001fede1 = 0x63;
    *(uint64_t*)0x7fff001fede0 = v6981;

    // 0x181195305: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7128;

    // 0x18119531a: movzx edx, bl
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x18119532b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7175;

    // 0x181195358: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = 0x3c;
    *(uint8_t*)0x7fff001fee46 = 0x30;
    *(uint8_t*)0x7fff001fee45 = 0x38;
    *(uint8_t*)0x7fff001fee44 = 0x71;
    *(uint8_t*)0x7fff001fee43 = 0x23;
    *(uint8_t*)0x7fff001fee42 = 0x2;
    *(uint8_t*)0x7fff001fee41 = 0x6b;
    *(uint64_t*)0x7fff001fee40 = v7237;

    // 0x181195361: mov qword ptr [rax + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7250;

    // 0x181195368: mov qword ptr [rax + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t368;
    *(uint8_t*)0x7fff001fee7e = t369;
    *(uint8_t*)0x7fff001fee7d = t370;
    *(uint8_t*)0x7fff001fee7c = t371;
    *(uint8_t*)0x7fff001fee7b = t372;
    *(uint8_t*)0x7fff001fee7a = t373;
    *(uint8_t*)0x7fff001fee79 = t374;
    *(uint64_t*)0x7fff001fee78 = v7271;

    // 0x18119538e: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t375;
    *(uint8_t*)0x7fff001feebe = t376;
    *(uint8_t*)0x7fff001feebd = t377;
    *(uint8_t*)0x7fff001feebc = t378;
    *(uint8_t*)0x7fff001feebb = t379;
    *(uint8_t*)0x7fff001feeba = t380;
    *(uint8_t*)0x7fff001feeb9 = t381;
    *(uint64_t*)0x7fff001feeb8 = v7330;

    // 0x18119540d: mov qword ptr [r14 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t382;
    *(uint8_t*)0x7fff001feec6 = t383;
    *(uint8_t*)0x7fff001feec5 = t384;
    *(uint8_t*)0x7fff001feec4 = t385;
    *(uint8_t*)0x7fff001feec3 = t386;
    *(uint8_t*)0x7fff001feec2 = t387;
    *(uint8_t*)0x7fff001feec1 = t388;
    *(uint64_t*)0x7fff001feec0 = v7475;

    // 0x18119541b: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7494;

    // 0x181195422: mov qword ptr [r14 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t389;
    *(uint8_t*)0x7fff001feee6 = t390;
    *(uint8_t*)0x7fff001feee5 = t391;
    *(uint8_t*)0x7fff001feee4 = t392;
    *(uint8_t*)0x7fff001feee3 = t393;
    *(uint8_t*)0x7fff001feee2 = t394;
    *(uint8_t*)0x7fff001feee1 = t395;
    *(uint64_t*)0x7fff001feee0 = v7414;

    // 0x181195429: mov qword ptr [r14 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t396;
    *(uint8_t*)0x7fff001fef0e = t397;
    *(uint8_t*)0x7fff001fef0d = t398;
    *(uint8_t*)0x7fff001fef0c = t399;
    *(uint8_t*)0x7fff001fef0b = t400;
    *(uint8_t*)0x7fff001fef0a = t401;
    *(uint8_t*)0x7fff001fef09 = t402;
    *(uint64_t*)0x7fff001fef08 = v7211;

    // 0x181195525: mov qword ptr [r11 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7729;

    // 0x181195533: mov qword ptr [r11 + 0x190], rbx
    *(uint64_t*)0x7fff001fefd0 = v7750;

    // 0x181195590: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7849;

    // 0x1811955e6: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7952;

    // 0x18119563f: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8057;

    // 0x1811956b1: mov qword ptr [r11 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8192;

    // 0x180390dfa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x180390dff;

    // 0x180390e07: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x180390e0c;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t403;
    *(uint8_t*)0x7fff001feff6 = t404;
    *(uint8_t*)0x7fff001feff5 = t405;
    *(uint8_t*)0x7fff001feff4 = t406;
    *(uint8_t*)0x7fff001feff3 = t407;
    *(uint8_t*)0x7fff001feff2 = t408;
    *(uint8_t*)0x7fff001feff1 = t409;
    *(uint64_t*)0x7fff001feff0 = v8437;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t410;
    *(uint8_t*)0x7fff001fefee = t411;
    *(uint8_t*)0x7fff001fefed = t412;
    *(uint8_t*)0x7fff001fefec = t413;
    *(uint8_t*)0x7fff001fefeb = t414;
    *(uint8_t*)0x7fff001fefea = t415;
    *(uint8_t*)0x7fff001fefe9 = t416;
    *(uint64_t*)0x7fff001fefe8 = v8441;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8451;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t417;
    *(uint8_t*)0x7fff001fefde = t418;
    *(uint8_t*)0x7fff001fefdd = t419;
    *(uint8_t*)0x7fff001fefdc = t420;
    *(uint8_t*)0x7fff001fefdb = t421;
    *(uint8_t*)0x7fff001fefda = t422;
    *(uint8_t*)0x7fff001fefd9 = t423;
    *(uint64_t*)0x7fff001fefd8 = v8457;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8415;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t424;
    *(uint8_t*)0x7fff001fefce = t425;
    *(uint8_t*)0x7fff001fefcd = t426;
    *(uint8_t*)0x7fff001fefcc = t427;
    *(uint8_t*)0x7fff001fefcb = t428;
    *(uint8_t*)0x7fff001fefca = t429;
    *(uint8_t*)0x7fff001fefc9 = t430;
    *(uint64_t*)0x7fff001fefc8 = v8449;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;
```
