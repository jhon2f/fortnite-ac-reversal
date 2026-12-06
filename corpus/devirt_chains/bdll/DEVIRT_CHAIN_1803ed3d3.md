# Devirtualized pseudocode — chain bdll_1803ed3d3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ed3d3` |
| seed | `0xc7c9687ef2072248` |
| insns_emulated | `3466` |
| expected_insns | `724` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b3d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 753 |
| raw mem_writes | 6344 |
| stmts after lifting | 1963 |
| constant-only writes before fold | 988 |
| constant-only writes after fold  | 988 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 516 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b3f
```

## CSE common sub-expressions

```
    t1 = (v3128 - v3074)
    t2 = (v3154 + v3146)
    t3 = (v3166 ^ v3164)
    t4 = (v3168 * v3164)
    t5 = (v3179 >> 0x3c)
    t6 = (v3188 >> 0x20)
    t7 = (v3190 >> (zext<64>(extract<7:0>(v3181)) & 0x3f))
    t8 = (v3204 + v3074)
    t9 = (v3197 ^ v3175)
   t10 = (v3227 * v3164)
   t11 = (v3240 ^ v3238)
   t12 = (v3242 * v3238)
   t13 = (v3253 >> 0x3c)
   t14 = (v3262 >> 0x20)
   t15 = (v3264 >> (zext<64>(extract<7:0>(v3255)) & 0x3f))
   t16 = (v3271 ^ v3249)
   t17 = (v3278 * v3238)
   t18 = (v3285 ^ v3234)
   t19 = (v3298 ^ v3296)
   t20 = (v3300 * v3296)
   t21 = (v3311 >> 0x3c)
   t22 = (v3320 >> 0x20)
   t23 = (v3322 >> (zext<64>(extract<7:0>(v3313)) & 0x3f))
   t24 = (v3336 + v3289)
   t25 = (v3329 ^ v3307)
   t26 = (v3346 * v3296)
   t27 = (v3353 ^ v3234)
   t28 = (v3366 ^ v3364)
   t29 = (v3368 * v3364)
   t30 = (v3379 >> 0x3c)
   t31 = (v3388 >> 0x20)
   t32 = (v3390 >> (zext<64>(extract<7:0>(v3381)) & 0x3f))
   t33 = (v3404 ^ v3357)
   t34 = (v3397 ^ v3375)
   t35 = (v3413 * v3364)
   t36 = (v3420 ^ v3234)
   t37 = (v3476 ^ v3469)
   t38 = (v3478 | v3406)
   t39 = concat(0x0, ((v3497 == 1) ? 0x1 : 0x0))
   t40 = (v3503 ^ v3501)
   t41 = (v3505 * v3501)
   t42 = (v3516 >> 0x3c)
   t43 = (v3525 >> 0x20)
   t44 = (v3527 >> (zext<64>(extract<7:0>(v3518)) & 0x3f))
   t45 = (v3534 ^ v3512)
   t46 = (v3541 * v3501)
   t47 = (v3548 ^ v3234)
   t48 = concat(0x0, ((v3574 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3699)
   t50 = (v3700 * v3338)
   t51 = (v3922 - v3707)
   t52 = (v3924 + 0x14046)
   t53 = (v3707 + v3576)
   t54 = (v3707 + v3940)
   t55 = (v4128 - v4148)
   t56 = (v4164 + v4156)
   t57 = (v4176 ^ v4174)
   t58 = (v4178 * v4174)
   t59 = (v4189 >> 0x3c)
   t60 = (v4198 >> 0x20)
   t61 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t62 = (v4207 ^ v4185)
   t63 = (v4223 ^ v4221)
   t64 = (v4225 * v4221)
   t65 = (v4236 >> 0x3c)
   t66 = (v4245 >> 0x20)
   t67 = (v4247 >> (zext<64>(extract<7:0>(v4238)) & 0x3f))
   t68 = (v4214 * v4174)
   t69 = (v4254 ^ v4232)
   t70 = (v4265 * v4221)
   t71 = (v4272 ^ v4261)
   t72 = (v4285 ^ v4283)
   t73 = (v4287 * v4283)
   t74 = (v4298 >> 0x3c)
   t75 = (v4307 >> 0x20)
   t76 = (v4309 >> (zext<64>(extract<7:0>(v4300)) & 0x3f))
   t77 = (v4323 ^ v4276)
   t78 = (v4316 ^ v4294)
   t79 = (v4332 * v4283)
   t80 = (v4339 ^ v4261)
   t81 = (v4350 ^ v4343)
   t82 = concat(extract<63:8>(v4276), 0x1)
   t83 = (v4410 - v4402)
   t84 = (v4359 | v4325)
   t85 = concat(0x0, ((v4442 == 1) ? 0x1 : 0x0))
   t86 = (v4470 ^ v4457)
   t87 = (v4472 * v4457)
   t88 = (v4483 >> 0x3c)
   t89 = (v4503 >> 0x20)
   t90 = (v4505 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t91 = (v4512 ^ v4479)
   t92 = (v4519 * v4457)
   t93 = concat(0x0, (((v4442 == 1) ? 0x1 : 0x0) & 0x1))
   t94 = (v4526 ^ v4261)
   t95 = (v4544 ^ v4537)
   t96 = concat(0x0, ((v4558 == 1) ? 0x1 : 0x0))
   t97 = (v2978 ^ v4575)
   t98 = (v4577 * v4575)
   t99 = (v4588 >> 0x3c)
  t100 = (v4597 >> 0x20)
  t101 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
  t102 = zext<?>(v4614)
  t103 = zext<?>(v4617)
  t104 = (v4606 ^ v4584)
  t105 = (v4636 * v4575)
  t106 = (v4643 ^ v4261)
  t107 = (v4647 - v4402)
  t108 = (v4654 - v4433)
  t109 = (v4681 + v4673)
  t110 = (v4683 * v4618)
  t111 = (v4433 + v4733)
  t112 = (v4737 + v4402)
  t113 = (v4758 - v4750)
  t114 = (v5128 - v4402)
  t115 = (v5130 - v4433)
  t116 = (v5138 - v4733)
  t117 = (v5146 - v4939)
  t118 = (v5162 + v5154)
  t119 = (v3940 + v4135)
  t120 = (v5180 + v4737)
  t121 = (v5188 + v4939)
  t122 = (v5204 + v5196)
  t123 = (v5263 - v5261)
  t124 = (v5329 | v4437)
  t125 = concat(extract<63:8>(v5331), ((v5336 == 0) ? 0x1 : 0x0))
  t126 = zext<?>(v5348)
  t127 = (v5374 + v5261)
  t128 = (v5414 * v5410)
  t129 = (v5428 * v5412)
  t130 = (v5434 * v5412)
  t131 = (v5430 + v5447)
  t132 = (v5441 - v5447)
  t133 = (v5420 - v5447)
  t134 = (v5538 * v5548)
  t135 = (v5548 | v5522)
  t136 = (v5459 * v5568)
  t137 = (v5451 + v5577)
  t138 = (v5467 - v5577)
  t139 = (v5597 + v5581)
  t140 = (v5626 + v3654)
  t141 = (v5641 - v5633)
  t142 = (v5651 + v5643)
  t143 = (v5661 * v5653)
  t144 = (v5683 - v5633)
  t145 = (v5685 + v5674)
  t146 = (v5693 - v5668)
  t147 = (v5709 + v5701)
  t148 = (v5719 * v5681)
  t149 = (v5721 - v5633)
  t150 = (v5731 - v5668)
  t151 = (v5739 - v5727)
  t152 = (v5755 + v5747)
  t153 = (v5668 + v5633)
  t154 = (v5765 + v5727)
  t155 = (v5781 + v5773)
  t156 = (v5820 * v5816)
  t157 = (v5822 + v2978)
  t158 = (v5834 * v5818)
  t159 = (v5840 * v5818)
  t160 = (v5836 + v5853)
  t161 = (v5847 - v5853)
  t162 = (v5826 - v5853)
  t163 = (v5568 * v5865)
  t164 = (v5857 + v5881)
  t165 = (v5873 - v5881)
  t166 = (v5865 - v5881)
  t167 = (v5885 + v5909)
  t168 = (v5901 - v5909)
  t169 = (v5963 * v5681)
  t170 = (v5969 - v5971)
  t171 = (v5973 + v5956)
  t172 = (v5989 + v5981)
  t173 = (v5965 - v5971)
  t174 = (v5999 + v5971)
  t175 = (v6003 - v5999)
  t176 = (v6021 + v6013)
  t177 = (v6188 + v4135)
  t178 = (v5546 - v5550)
  t179 = (v6217 + v6209)
  t180 = (v6209 - v6227)
  t181 = (v6239 + v6231)
  t182 = (v6261 + v5550)
  t183 = (v6269 + v6227)
  t184 = (v6293 + v6285)
  t185 = (v6295 + v5231)
  t186 = (v6529 * v6527)
  t187 = (v6535 >> 0x20)
  t188 = (v6544 >> 0x3c)
  t189 = (v6537 >> (zext<64>(extract<7:0>(v6546)) & 0x3f))
  t190 = (v6531 ^ v6553)
  t191 = (v6591 * v6527)
  t192 = (v6598 ^ v6365)
  t193 = (v6653 * v6602)
  t194 = (v6659 ^ v6655)
  t195 = zext<?>(v6681)
  t196 = (v6691 * v6602)
  t197 = (v6697 ^ v6693)
  t198 = (((v6725 | v6729) == 1) ? v6643 : v6715)
  t199 = (((~(v6746) & ~(v6750)) == 1) ? v6699 : v6742)
  t200 = (v6754 * v6602)
  t201 = (v6760 ^ v6365)
  t202 = (v6773 ^ v6756)
  t203 = (v6787 * v6602)
  t204 = (v6793 - v6789)
  t205 = extract<63:56>(v2059)
  t206 = extract<55:48>(v2059)
  t207 = extract<47:40>(v2059)
  t208 = extract<39:32>(v2059)
  t209 = extract<31:24>(v2059)
  t210 = extract<23:16>(v2059)
  t211 = extract<15:8>(v2059)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2247)
  t262 = extract<55:48>(v2247)
  t263 = extract<47:40>(v2247)
  t264 = extract<39:32>(v2247)
  t265 = extract<31:24>(v2247)
  t266 = extract<23:16>(v2247)
  t267 = extract<15:8>(v2247)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v3208)
  t290 = extract<55:48>(v3208)
  t291 = extract<47:40>(v3208)
  t292 = extract<39:32>(v3208)
  t293 = extract<31:24>(v3208)
  t294 = extract<23:16>(v3208)
  t295 = extract<15:8>(v3208)
  t296 = (v3552 - v3559)
  t297 = extract<63:56>(v3589)
  t298 = extract<55:48>(v3589)
  t299 = extract<47:40>(v3589)
  t300 = extract<39:32>(v3589)
  t301 = extract<31:24>(v3589)
  t302 = extract<23:16>(v3589)
  t303 = extract<15:8>(v3589)
  t304 = extract<63:56>(v3602)
  t305 = extract<55:48>(v3602)
  t306 = extract<47:40>(v3602)
  t307 = extract<39:32>(v3602)
  t308 = extract<31:24>(v3602)
  t309 = extract<23:16>(v3602)
  t310 = extract<15:8>(v3602)
  t311 = extract<63:56>(v3615)
  t312 = extract<55:48>(v3615)
  t313 = extract<47:40>(v3615)
  t314 = extract<39:32>(v3615)
  t315 = extract<31:24>(v3615)
  t316 = extract<23:16>(v3615)
  t317 = extract<15:8>(v3615)
  t318 = extract<63:56>(v3628)
  t319 = extract<55:48>(v3628)
  t320 = extract<47:40>(v3628)
  t321 = extract<39:32>(v3628)
  t322 = extract<31:24>(v3628)
  t323 = extract<23:16>(v3628)
  t324 = extract<15:8>(v3628)
  t325 = extract<63:56>(v3641)
  t326 = extract<55:48>(v3641)
  t327 = extract<47:40>(v3641)
  t328 = extract<39:32>(v3641)
  t329 = extract<31:24>(v3641)
  t330 = extract<23:16>(v3641)
  t331 = extract<15:8>(v3641)
  t332 = extract<63:56>(v3654)
  t333 = extract<55:48>(v3654)
  t334 = extract<47:40>(v3654)
  t335 = extract<39:32>(v3654)
  t336 = extract<31:24>(v3654)
  t337 = extract<23:16>(v3654)
  t338 = extract<15:8>(v3654)
  t339 = extract<63:56>(v3680)
  t340 = extract<55:48>(v3680)
  t341 = extract<47:40>(v3680)
  t342 = extract<39:32>(v3680)
  t343 = extract<31:24>(v3680)
  t344 = extract<23:16>(v3680)
  t345 = extract<15:8>(v3680)
  t346 = (extract<31:0>(v3697) & extract<31:0>(v3499))
  t347 = extract<63:56>(v4135)
  t348 = extract<55:48>(v4135)
  t349 = extract<47:40>(v4135)
  t350 = extract<39:32>(v4135)
  t351 = extract<31:24>(v4135)
  t352 = extract<23:16>(v4135)
  t353 = extract<15:8>(v4135)
  t354 = extract<63:56>(v4437)
  t355 = extract<55:48>(v4437)
  t356 = extract<47:40>(v4437)
  t357 = extract<39:32>(v4437)
  t358 = extract<31:24>(v4437)
  t359 = extract<23:16>(v4437)
  t360 = extract<15:8>(v4437)
  t361 = extract<63:56>(v2978)
  t362 = extract<55:48>(v2978)
  t363 = extract<47:40>(v2978)
  t364 = extract<39:32>(v2978)
  t365 = extract<31:24>(v2978)
  t366 = extract<23:16>(v2978)
  t367 = extract<15:8>(v2978)
  t368 = extract<63:56>(v4553)
  t369 = extract<55:48>(v4553)
  t370 = extract<47:40>(v4553)
  t371 = extract<39:32>(v4553)
  t372 = extract<31:24>(v4553)
  t373 = extract<23:16>(v4553)
  t374 = extract<15:8>(v4553)
  t375 = (((v4442 == 1) ? 0x1 : 0x0) & 0x1)
  t376 = zext<?>(v4613)
  t377 = (extract<31:0>(v4573) & v4614)
  t378 = extract<63:56>(v4618)
  t379 = extract<55:48>(v4618)
  t380 = extract<47:40>(v4618)
  t381 = extract<39:32>(v4618)
  t382 = extract<31:24>(v4617)
  t383 = extract<23:16>(v4617)
  t384 = extract<15:8>(v4617)
  t385 = extract<63:56>(v4433)
  t386 = extract<55:48>(v4433)
  t387 = extract<47:40>(v4433)
  t388 = extract<39:32>(v4433)
  t389 = extract<31:24>(v4433)
  t390 = extract<23:16>(v4433)
  t391 = extract<15:8>(v4433)
  t392 = extract<63:56>(v4737)
  t393 = extract<55:48>(v4737)
  t394 = extract<47:40>(v4737)
  t395 = extract<39:32>(v4737)
  t396 = extract<31:24>(v4737)
  t397 = extract<23:16>(v4737)
  t398 = extract<15:8>(v4737)
  t399 = extract<63:56>(v4996)
  t400 = extract<55:48>(v4996)
  t401 = extract<47:40>(v4996)
  t402 = extract<39:32>(v4996)
  t403 = extract<31:24>(v4996)
  t404 = extract<23:16>(v4996)
  t405 = extract<15:8>(v4996)
  t406 = extract<63:56>(v5231)
  t407 = extract<55:48>(v5231)
  t408 = extract<47:40>(v5231)
  t409 = extract<39:32>(v5231)
  t410 = extract<31:24>(v5231)
  t411 = extract<23:16>(v5231)
  t412 = extract<15:8>(v5231)
  t413 = ((v5336 == 0) ? 0x1 : 0x0)
  t414 = zext<?>(v5347)
  t415 = extract<63:56>(v5239)
  t416 = extract<55:48>(v5239)
  t417 = extract<47:40>(v5239)
  t418 = extract<39:32>(v5239)
  t419 = extract<31:24>(v5239)
  t420 = extract<23:16>(v5239)
  t421 = extract<15:8>(v5239)
  t422 = extract<63:56>(v5378)
  t423 = extract<55:48>(v5378)
  t424 = extract<47:40>(v5378)
  t425 = extract<39:32>(v5378)
  t426 = extract<31:24>(v5378)
  t427 = extract<23:16>(v5378)
  t428 = extract<15:8>(v5378)
  t429 = extract<63:56>(v5601)
  t430 = extract<55:48>(v5601)
  t431 = extract<47:40>(v5601)
  t432 = extract<39:32>(v5601)
  t433 = extract<31:24>(v5601)
  t434 = extract<23:16>(v5601)
  t435 = extract<15:8>(v5601)
  t436 = extract<63:56>(v5797)
  t437 = extract<55:48>(v5797)
  t438 = extract<47:40>(v5797)
  t439 = extract<39:32>(v5797)
  t440 = extract<31:24>(v5797)
  t441 = extract<23:16>(v5797)
  t442 = extract<15:8>(v5797)
  t443 = extract<63:56>(v5935)
  t444 = extract<55:48>(v5935)
  t445 = extract<47:40>(v5935)
  t446 = extract<39:32>(v5935)
  t447 = extract<31:24>(v5935)
  t448 = extract<23:16>(v5935)
  t449 = extract<15:8>(v5935)
  t450 = extract<63:56>(v6035)
  t451 = extract<55:48>(v6035)
  t452 = extract<47:40>(v6035)
  t453 = extract<39:32>(v6035)
  t454 = extract<31:24>(v6035)
  t455 = extract<23:16>(v6035)
  t456 = extract<15:8>(v6035)
  t457 = extract<63:56>(v6190)
  t458 = extract<55:48>(v6190)
  t459 = extract<47:40>(v6190)
  t460 = extract<39:32>(v6190)
  t461 = extract<31:24>(v6190)
  t462 = extract<23:16>(v6190)
  t463 = extract<15:8>(v6190)
  t464 = extract<63:56>(v6359)
  t465 = extract<55:48>(v6359)
  t466 = extract<47:40>(v6359)
  t467 = extract<39:32>(v6359)
  t468 = extract<31:24>(v6359)
  t469 = extract<23:16>(v6359)
  t470 = extract<15:8>(v6359)
  t471 = extract<63:56>(v6363)
  t472 = extract<55:48>(v6363)
  t473 = extract<47:40>(v6363)
  t474 = extract<39:32>(v6363)
  t475 = extract<31:24>(v6363)
  t476 = extract<23:16>(v6363)
  t477 = extract<15:8>(v6363)
  t478 = extract<63:56>(v6383)
  t479 = extract<55:48>(v6383)
  t480 = extract<47:40>(v6383)
  t481 = extract<39:32>(v6383)
  t482 = extract<31:24>(v6383)
  t483 = extract<23:16>(v6383)
  t484 = extract<15:8>(v6383)
  t485 = extract<63:56>(v6379)
  t486 = extract<55:48>(v6379)
  t487 = extract<47:40>(v6379)
  t488 = extract<39:32>(v6379)
  t489 = extract<31:24>(v6379)
  t490 = extract<23:16>(v6379)
  t491 = extract<15:8>(v6379)
  t492 = extract<63:56>(v6337)
  t493 = extract<55:48>(v6337)
  t494 = extract<47:40>(v6337)
  t495 = extract<39:32>(v6337)
  t496 = extract<31:24>(v6337)
  t497 = extract<23:16>(v6337)
  t498 = extract<15:8>(v6337)
  t499 = extract<63:56>(v6393)
  t500 = extract<55:48>(v6393)
  t501 = extract<47:40>(v6393)
  t502 = extract<39:32>(v6393)
  t503 = extract<31:24>(v6393)
  t504 = extract<23:16>(v6393)
  t505 = extract<15:8>(v6393)
  t506 = extract<63:56>(v6371)
  t507 = extract<55:48>(v6371)
  t508 = extract<47:40>(v6371)
  t509 = extract<39:32>(v6371)
  t510 = extract<31:24>(v6371)
  t511 = extract<23:16>(v6371)
  t512 = extract<15:8>(v6371)
  t513 = extract<63:56>(v6519)
  t514 = extract<55:48>(v6519)
  t515 = extract<47:40>(v6519)
  t516 = extract<39:32>(v6519)
  t517 = extract<31:24>(v6519)
  t518 = extract<23:16>(v6519)
  t519 = extract<15:8>(v6519)
  t520 = extract<63:56>(v6521)
  t521 = extract<55:48>(v6521)
  t522 = extract<47:40>(v6521)
  t523 = extract<39:32>(v6521)
  t524 = extract<31:24>(v6521)
  t525 = extract<23:16>(v6521)
  t526 = extract<15:8>(v6521)
  t527 = extract<31:0>(v6661)
  t528 = -(v6643)
  t529 = extract<63:56>(v6643)
  t530 = extract<55:48>(v6643)
  t531 = extract<47:40>(v6643)
  t532 = extract<39:32>(v6643)
  t533 = extract<31:24>(v6643)
  t534 = extract<23:16>(v6643)
  t535 = extract<15:8>(v6643)
  t536 = -(v6708)
  t537 = extract<63:56>(v6365)
  t538 = extract<55:48>(v6365)
  t539 = extract<47:40>(v6365)
  t540 = extract<39:32>(v6365)
  t541 = extract<31:24>(v6365)
  t542 = extract<23:16>(v6365)
  t543 = extract<15:8>(v6365)
  t544 = extract<7:0>(v6789)
  t545 = (0x2 * extract<7:0>(v6789))
  t546 = (0x3 * extract<7:0>(v6789))
  t547 = (0x4 * extract<7:0>(v6789))
  t548 = (0x5 * extract<7:0>(v6789))
  t549 = (0x6 * extract<7:0>(v6789))
  t550 = (0x7 * extract<7:0>(v6789))
  t551 = (0x8 * extract<7:0>(v6789))
  t552 = (0x9 * extract<7:0>(v6789))
  t553 = (0xa * extract<7:0>(v6789))
  t554 = (0xb * extract<7:0>(v6789))
  t555 = (0xc * extract<7:0>(v6789))
  t556 = (0xd * extract<7:0>(v6789))
  t557 = (0xe * extract<7:0>(v6789))
  t558 = (0xf * extract<7:0>(v6789))
  t559 = (0x10 * extract<7:0>(v6789))
  t560 = (0x11 * extract<7:0>(v6789))
  t561 = (0x12 * extract<7:0>(v6789))
  t562 = (0x13 * extract<7:0>(v6789))
  t563 = (0x14 * extract<7:0>(v6789))
  t564 = (0x15 * extract<7:0>(v6789))
  t565 = (0x16 * extract<7:0>(v6789))
  t566 = (0x17 * extract<7:0>(v6789))
  t567 = (0x18 * extract<7:0>(v6789))
  t568 = (0x19 * extract<7:0>(v6789))
  t569 = (0x1a * extract<7:0>(v6789))
  t570 = (0x1b * extract<7:0>(v6789))
  t571 = (0x1c * extract<7:0>(v6789))
  t572 = (0x1d * extract<7:0>(v6789))
  t573 = (0x1e * extract<7:0>(v6789))
  t574 = (0x1f * extract<7:0>(v6789))
  t575 = (0x20 * extract<7:0>(v6789))
  t576 = (0x21 * extract<7:0>(v6789))
  t577 = (0x22 * extract<7:0>(v6789))
  t578 = (0x23 * extract<7:0>(v6789))
  t579 = (0x24 * extract<7:0>(v6789))
  t580 = (0x25 * extract<7:0>(v6789))
  t581 = (0x26 * extract<7:0>(v6789))
  t582 = (0x27 * extract<7:0>(v6789))
  t583 = (0x28 * extract<7:0>(v6789))
  t584 = (0x29 * extract<7:0>(v6789))
  t585 = (0x2a * extract<7:0>(v6789))
  t586 = (0x2b * extract<7:0>(v6789))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18097897c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c0d7a2: mov rbp, rsp
    rbp = v2770;

    // 0x180c0d7ac: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180c0d7b4: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180c0d7d3: mov rax, rdx
    rax = v2807;

    // 0x180c0d844: imul r8, rdi
    r8 = v2827;

    // 0x180c0d87a: mov r13, qword ptr [r12 + 0xb8]
    r13 = v2054;

    // 0x180c0d882: imul r11, rax
    r11 = v2970;

    // 0x180c0d8ac: imul r8, rdi
    r8 = v3027;

    // 0x180c0d8d0: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x180c0d8dc: imul r9, rax
    r9 = v3066;

    // 0x180c0d8fe: sub rcx, rdi
    rcx = t1;

    // 0x180c0d90b: add r11, rcx
    r11 = t2;

    // 0x180c0d918: mov r9, r13
    r9 = v2978;

    // 0x180c0d91b: xor r9, r8
    r9 = t3;

    // 0x180c0d91e: imul r9, r8
    r9 = t4;

    // 0x180c0d922: mov rcx, r9
    rcx = v3175;

    // 0x180c0d925: shr rcx, 0x3c
    rcx = t5;

    // 0x180c0d929: mov rdx, r9
    rdx = v3175;

    // 0x180c0d92c: shr rdx, 0x20
    rdx = t6;

    // 0x180c0d930: shr rdx, cl
    rdx = t7;

    // 0x180c0d933: imul r11, rax
    r11 = v3156;

    // 0x180c0d937: add r11, rdi
    r11 = t8;

    // 0x180c0d93e: xor rdx, r9
    rdx = t9;

    // 0x180c0d941: imul rdx, r8
    rdx = t10;

    // 0x180c0d94f: mov r8, r13
    r8 = v2978;

    // 0x180c0d952: xor r8, rdi
    r8 = t11;

    // 0x180c0d955: imul r8, rdi
    r8 = t12;

    // 0x180c0d959: mov rcx, r8
    rcx = v3249;

    // 0x180c0d95c: shr rcx, 0x3c
    rcx = t13;

    // 0x180c0d960: mov r9, r8
    r9 = v3249;

    // 0x180c0d963: shr r9, 0x20
    r9 = t14;

    // 0x180c0d967: shr r9, cl
    r9 = t15;

    // 0x180c0d96a: xor r9, r8
    r9 = t16;

    // 0x180c0d96d: imul r9, rdi
    r9 = t17;

    // 0x180c0d971: xor r9, rdx
    r9 = t18;

    // 0x180c0d97e: mov rbx, r13
    rbx = v2978;

    // 0x180c0d981: xor rbx, r11
    rbx = t19;

    // 0x180c0d984: imul rbx, r11
    rbx = t20;

    // 0x180c0d988: mov rcx, rbx
    rcx = v3307;

    // 0x180c0d98b: shr rcx, 0x3c
    rcx = t21;

    // 0x180c0d98f: mov rdi, rbx
    rdi = v3307;

    // 0x180c0d992: shr rdi, 0x20
    rdi = t22;

    // 0x180c0d996: shr rdi, cl
    rdi = t23;

    // 0x180c0d9a3: add r8, r9
    r8 = t24;

    // 0x180c0d9a6: xor rdi, rbx
    rdi = t25;

    // 0x180c0d9a9: imul rdi, r11
    rdi = t26;

    // 0x180c0d9ad: xor rdi, rdx
    rdi = t27;

    // 0x180c0d9ba: mov r11, r13
    r11 = v2978;

    // 0x180c0d9bd: xor r11, r9
    r11 = t28;

    // 0x180c0d9c0: imul r11, r9
    r11 = t29;

    // 0x180c0d9c4: mov rcx, r11
    rcx = v3375;

    // 0x180c0d9c7: shr rcx, 0x3c
    rcx = t30;

    // 0x180c0d9cb: mov rbx, r11
    rbx = v3375;

    // 0x180c0d9ce: shr rbx, 0x20
    rbx = t31;

    // 0x180c0d9d2: shr rbx, cl
    rbx = t32;

    // 0x180c0d9df: xor rcx, rdi
    rcx = t33;

    // 0x180c0d9e2: xor rbx, r11
    rbx = t34;

    // 0x180c0d9e5: imul rbx, r9
    rbx = t35;

    // 0x180c0d9f9: imul rdi, rax
    rdi = v3433;

    // 0x180c0da0d: xor rbx, rdx
    rbx = t36;

    // 0x180c0da1a: xor rdi, rbx
    rdi = t37;

    // 0x180c0da1f: or rdi, rcx
    rdi = t38;

    // 0x180c0da22: sete bl
    rbx = t39;

    // 0x180c0da2f: mov r9, r13
    r9 = v2978;

    // 0x180c0da32: xor r9, rdi
    r9 = t40;

    // 0x180c0da35: imul r9, rdi
    r9 = t41;

    // 0x180c0da39: mov rcx, r9
    rcx = v3512;

    // 0x180c0da3c: shr rcx, 0x3c
    rcx = t42;

    // 0x180c0da40: mov r11, r9
    r11 = v3512;

    // 0x180c0da43: shr r11, 0x20
    r11 = t43;

    // 0x180c0da47: shr r11, cl
    r11 = t44;

    // 0x180c0da4a: xor r11, r9
    r11 = t45;

    // 0x180c0da4d: imul r11, rdi
    r11 = t46;

    // 0x180c0da51: xor r11, rdx
    r11 = t47;

    // 0x180c0da64: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x180c0da6f: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180c0da7b: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180c0da87: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180c0da96: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180c0daa5: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180c0dab4: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180c0dac0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180c0dacc: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180c0dae9: sete r14b
    r14 = t48;

    // 0x180c0daed: and r14d, ebx
    r14 = t49;

    // 0x180c0daf0: imul r14, r8
    r14 = t50;

    // 0x180c0dafe: mov r8, r15
    r8 = v3695;

    // 0x180c0db01: xor r8, rsi
    r8 = v3711;

    // 0x180c0db08: mov rcx, r8
    rcx = v3722;

    // 0x180c0db0f: mov rdx, r8
    rdx = v3722;

    // 0x180c0db23: mov r11, r15
    r11 = v3695;

    // 0x180c0db26: xor r11, r9
    r11 = v3751;

    // 0x180c0db2d: mov rcx, r11
    rcx = v3762;

    // 0x180c0db34: mov rbx, r11
    rbx = v3762;

    // 0x180c0db5c: mov rbx, rcx
    rbx = v3822;

    // 0x180c0db70: mov r11, r15
    r11 = v3695;

    // 0x180c0db73: mov r8, r15
    r8 = v3695;

    // 0x180c0db76: xor r8, rsi
    r8 = v3842;

    // 0x180c0db7d: mov rcx, r8
    rcx = v3855;

    // 0x180c0db84: mov r9, r8
    r9 = v3855;

    // 0x180c0dbb6: sub r15, r14
    r15 = t51;

    // 0x180c0dbb9: add r15, 0x14046
    r15 = t52;

    // 0x180c0dbc0: imul r15, rax
    r15 = v3932;

    // 0x180c0dbc4: mov rcx, rbx
    rcx = v3829;

    // 0x180c0dbd7: mov r8, r11
    r8 = v3844;

    // 0x180c0dbe1: xor r8, rsi
    r8 = v3955;

    // 0x180c0dbe8: mov rcx, r8
    rcx = v3977;

    // 0x180c0dbef: mov r9, r8
    r9 = v3977;

    // 0x180c0dc29: mov r9, rsi
    r9 = v4057;

    // 0x180c0dc3d: mov r8, r11
    r8 = v3844;

    // 0x180c0dc40: xor r8, rsi
    r8 = v4077;

    // 0x180c0dc47: mov rcx, r8
    rcx = v4088;

    // 0x180c0dc4e: mov r10, r8
    r10 = v4088;

    // 0x180c0dc62: lea rcx, [r14 + rdi]
    rcx = t53;

    // 0x180c0dc6a: add r14, r15
    r14 = t54;

    // 0x180c0dc6d: sub r10, r14
    r10 = t55;

    // 0x180c0dc7a: add rdi, r10
    rdi = t56;

    // 0x180c0dc87: mov r8, r13
    r8 = v2978;

    // 0x180c0dc8a: xor r8, rsi
    r8 = t57;

    // 0x180c0dc8d: imul r8, rsi
    r8 = t58;

    // 0x180c0dc91: mov rcx, r8
    rcx = v4185;

    // 0x180c0dc94: shr rcx, 0x3c
    rcx = t59;

    // 0x180c0dc98: mov rdx, r8
    rdx = v4185;

    // 0x180c0dc9b: shr rdx, 0x20
    rdx = t60;

    // 0x180c0dc9f: shr rdx, cl
    rdx = t61;

    // 0x180c0dca2: xor rdx, r8
    rdx = t62;

    // 0x180c0dcaf: mov r11, r13
    r11 = v2978;

    // 0x180c0dcb2: xor r11, r10
    r11 = t63;

    // 0x180c0dcb5: imul r11, r10
    r11 = t64;

    // 0x180c0dcb9: mov rcx, r11
    rcx = v4232;

    // 0x180c0dcbc: shr rcx, 0x3c
    rcx = t65;

    // 0x180c0dcc0: mov r8, r11
    r8 = v4232;

    // 0x180c0dcc3: shr r8, 0x20
    r8 = t66;

    // 0x180c0dcc7: shr r8, cl
    r8 = t67;

    // 0x180c0dcca: imul rdx, rsi
    rdx = t68;

    // 0x180c0dcce: xor r8, r11
    r8 = t69;

    // 0x180c0dcd1: imul r8, r10
    r8 = t70;

    // 0x180c0dcd5: xor r8, rdx
    r8 = t71;

    // 0x180c0dce2: mov r10, r13
    r10 = v2978;

    // 0x180c0dce5: xor r10, rsi
    r10 = t72;

    // 0x180c0dce8: imul r10, rsi
    r10 = t73;

    // 0x180c0dcec: mov rcx, r10
    rcx = v4294;

    // 0x180c0dcef: shr rcx, 0x3c
    rcx = t74;

    // 0x180c0dcf3: mov r11, r10
    r11 = v4294;

    // 0x180c0dcf6: shr r11, 0x20
    r11 = t75;

    // 0x180c0dcfa: shr r11, cl
    r11 = t76;

    // 0x180c0dd07: xor rcx, r8
    rcx = t77;

    // 0x180c0dd0a: xor r11, r10
    r11 = t78;

    // 0x180c0dd0d: imul r11, rsi
    r11 = t79;

    // 0x180c0dd11: xor r11, rdx
    r11 = t80;

    // 0x180c0dd1e: xor rsi, r11
    rsi = t81;

    // 0x180c0dd21: mov r10, rsi
    r10 = v4352;

    // 0x180c0dd2c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2794;

    // 0x180c0dd3a: mov r8b, byte ptr [rbp - 0x10]
    r8 = t82;

    // 0x180c0dd41: add r14, rdi
    r14 = v4148;

    // 0x180c0dd4e: sub rdi, r14
    rdi = t83;

    // 0x180c0dd58: imul rdi, rsi
    rdi = v4412;

    // 0x180c0dd5c: or r10, rcx
    r10 = t84;

    // 0x180c0dd66: sete sil
    rsi = t85;

    // 0x180c0dd7b: mov rbx, r13
    rbx = v2978;

    // 0x180c0dd7e: xor rbx, r11
    rbx = t86;

    // 0x180c0dd81: imul rbx, r11
    rbx = t87;

    // 0x180c0dd85: mov rcx, rbx
    rcx = v4479;

    // 0x180c0dd88: shr rcx, 0x3c
    rcx = t88;

    // 0x180c0dd90: mov r12, rbx
    r12 = v4479;

    // 0x180c0dd93: shr r12, 0x20
    r12 = t89;

    // 0x180c0dd97: shr r12, cl
    r12 = t90;

    // 0x180c0dd9a: xor r12, rbx
    r12 = t91;

    // 0x180c0dd9d: imul r12, r11
    r12 = t92;

    // 0x180c0dda1: and sil, r8b
    rsi = t93;

    // 0x180c0dda4: xor r12, rdx
    r12 = t94;

    // 0x180c0ddb3: xor rcx, r12
    rcx = t95;

    // 0x180c0ddba: sete al
    rax = t96;

    // 0x180c0ddbd: mov r8, rax
    r8 = v4571;

    // 0x180c0ddca: xor r13, rax
    r13 = t97;

    // 0x180c0ddcd: imul r13, rax
    r13 = t98;

    // 0x180c0ddd1: mov rcx, r13
    rcx = v4584;

    // 0x180c0ddd4: shr rcx, 0x3c
    rcx = t99;

    // 0x180c0ddd8: mov r12, r13
    r12 = v4584;

    // 0x180c0dddb: shr r12, 0x20
    r12 = t100;

    // 0x180c0dddf: shr r12, cl
    r12 = t101;

    // 0x180c0dde2: movzx ecx, sil
    rcx = t102;

    // 0x180c0dde6: and r8d, ecx
    r8 = t103;

    // 0x180c0ddf0: xor r12, r13
    r12 = t104;

    // 0x180c0ddf3: imul r12, rax
    r12 = t105;

    // 0x180c0ddf7: xor r12, rdx
    r12 = t106;

    // 0x180c0ddfa: sub r12, r14
    r12 = t107;

    // 0x180c0de01: sub r12, rdi
    r12 = t108;

    // 0x180c0de0e: add r10, r12
    r10 = t109;

    // 0x180c0de1b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3667;

    // 0x180c0de1f: mov r13, rdx
    r13 = v4693;

    // 0x180c0de22: xor r13, rax
    r13 = v4691;

    // 0x180c0de29: mov rcx, r13
    rcx = v4704;

    // 0x180c0de30: mov r12, r13
    r12 = v4704;

    // 0x180c0de3a: imul r10, r8
    r10 = t110;

    // 0x180c0de3e: lea rcx, [rdi + r10]
    rcx = t111;

    // 0x180c0de46: add rcx, r14
    rcx = t112;

    // 0x180c0de53: sub r9, rcx
    r9 = t113;

    // 0x180c0de67: mov rax, rdx
    rax = v4693;

    // 0x180c0de6a: mov r8, rdx
    r8 = v4693;

    // 0x180c0de6d: xor rax, r13
    rax = v4779;

    // 0x180c0de74: mov rcx, rax
    rcx = v4792;

    // 0x180c0de7b: mov rdx, rax
    rdx = v4792;

    // 0x180c0dea6: mov rax, r8
    rax = v4783;

    // 0x180c0dea9: xor rax, rsi
    rax = v4848;

    // 0x180c0deb0: mov rcx, rax
    rcx = v4859;

    // 0x180c0deb7: mov r12, rax
    r12 = v4859;

    // 0x180c0ded8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x180c0dedc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2941;

    // 0x180c0deea: imul r9, rcx
    r9 = v4760;

    // 0x180c0deff: mov r12, r8
    r12 = v4783;

    // 0x180c0df02: xor r12, rax
    r12 = v4952;

    // 0x180c0df09: mov rcx, r12
    rcx = v4963;

    // 0x180c0df10: mov rsi, r12
    rsi = v4963;

    // 0x180c0df24: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3107;

    // 0x180c0df28: mov r11, qword ptr [rbp - 0x28]
    r11 = v3208;

    // 0x180c0df58: mov rdi, rcx
    rdi = v5050;

    // 0x180c0df65: mov rsi, r8
    rsi = v4783;

    // 0x180c0df68: xor rsi, rax
    rsi = v5059;

    // 0x180c0df6f: mov rcx, rsi
    rcx = v5070;

    // 0x180c0df76: mov r8, rsi
    r8 = v5070;

    // 0x180c0df8e: mov rax, r8
    rax = v5110;

    // 0x180c0df91: sub rax, r14
    rax = t114;

    // 0x180c0df94: sub rax, qword ptr [rbp - 0x68]
    rax = t115;

    // 0x180c0df98: sub rax, r10
    rax = t116;

    // 0x180c0df9b: sub rax, r9
    rax = t117;

    // 0x180c0dfa8: add rcx, rax
    rcx = t118;

    // 0x180c0dfab: add r15, qword ptr [rbp - 0x58]
    r15 = t119;

    // 0x180c0dfaf: add r15, qword ptr [rbp - 0x78]
    r15 = v5172;

    // 0x180c0dfb3: add r15, qword ptr [rbp - 0x70]
    r15 = t120;

    // 0x180c0dfb7: add r15, r9
    r15 = t121;

    // 0x180c0dfc4: add rax, r15
    rax = t122;

    // 0x180c0dfc7: mov rdx, rdi
    rdx = v5057;

    // 0x180c0dfd2: add rax, rcx
    rax = v5206;

    // 0x180c0dfd5: mov r11, rax
    r11 = v5231;

    // 0x180c0dfdc: mov rax, qword ptr [rbp - 0x90]
    rax = v4033;

    // 0x180c0dfea: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3589;

    // 0x180c0dff1: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3680;

    // 0x180c0dff8: sub r10, r9
    r10 = t123;

    // 0x180c0dffb: or rdx, qword ptr [rbp - 0x10]
    rdx = v4926;

    // 0x180c0e013: mov r14, qword ptr [rbp - 0x48]
    r14 = v3426;

    // 0x180c0e025: mov rax, qword ptr [rbp - 0xe8]
    rax = v2896;

    // 0x180c0e02f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4553;

    // 0x180c0e033: or rbx, qword ptr [rbp - 0x88]
    rbx = t124;

    // 0x180c0e03a: setne bl
    rbx = t125;

    // 0x180c0e03d: or bl, r8b
    rbx = t125;

    // 0x180c0e040: movzx ebx, bl
    rbx = t126;

    // 0x180c0e04b: or rsi, rdx
    rsi = v5273;

    // 0x180c0e04e: imul rsi, r10
    rsi = v5265;

    // 0x180c0e052: add rsi, r9
    rsi = t127;

    // 0x180c0e055: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2673;

    // 0x180c0e06a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3602;

    // 0x180c0e071: mov r9, rsi
    r9 = v5412;

    // 0x180c0e074: imul r9, r10
    r9 = t128;

    // 0x180c0e078: add r9, qword ptr [rbp - 0xa0]
    r9 = v5416;

    // 0x180c0e089: imul r11, rsi
    r11 = t129;

    // 0x180c0e090: imul r10, rsi
    r10 = t130;

    // 0x180c0e094: mov rsi, r14
    rsi = v5302;

    // 0x180c0e097: imul rsi, r9
    rsi = v5420;

    // 0x180c0e09b: add r11, rsi
    r11 = t131;

    // 0x180c0e09e: sub r10, rsi
    r10 = t132;

    // 0x180c0e0a1: sub r9, rsi
    r9 = t133;

    // 0x180c0e0a4: or rcx, rax
    rcx = v5320;

    // 0x180c0e0b1: imul rax, r14
    rax = v5482;

    // 0x180c0e0c2: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4057;

    // 0x180c0e0cd: sub rax, rbx
    rax = v5484;

    // 0x180c0e0dd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4420;

    // 0x180c0e0e1: imul r13, rsi
    r13 = v5514;

    // 0x180c0e0f5: mov r14, rax
    r14 = v5528;

    // 0x180c0e0f8: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4618;

    // 0x180c0e0ff: imul r15, rdi
    r15 = t134;

    // 0x180c0e103: or rdi, rsi
    rdi = t135;

    // 0x180c0e106: or rcx, rdi
    rcx = v5554;

    // 0x180c0e109: or rdi, r8
    rdi = v5554;

    // 0x180c0e10c: mov rax, r8
    rax = v5498;

    // 0x180c0e10f: imul r10, rdi
    r10 = t136;

    // 0x180c0e113: add r11, r10
    r11 = t137;

    // 0x180c0e116: sub r9, r10
    r9 = t138;

    // 0x180c0e119: imul r9, rdx
    r9 = v5589;

    // 0x180c0e11d: add r9, r11
    r9 = t139;

    // 0x180c0e120: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x180c0e133: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2794;

    // 0x180c0e13a: add rdx, qword ptr [rbp - 0x60]
    rdx = t140;

    // 0x180c0e13e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3615;

    // 0x180c0e145: sub r9, rdx
    r9 = t141;

    // 0x180c0e152: add r8, r9
    r8 = t142;

    // 0x180c0e155: or rcx, rax
    rcx = v5561;

    // 0x180c0e158: imul rcx, r8
    rcx = t143;

    // 0x180c0e169: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3628;

    // 0x180c0e170: mov r9, r11
    r9 = v5681;

    // 0x180c0e173: sub r9, rdx
    r9 = t144;

    // 0x180c0e176: add r9, r8
    r9 = t145;

    // 0x180c0e179: sub r9, rcx
    r9 = t146;

    // 0x180c0e186: add r8, r9
    r8 = t147;

    // 0x180c0e193: imul r9, r11
    r9 = t148;

    // 0x180c0e197: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4926;

    // 0x180c0e19b: imul r8, rsi
    r8 = v5711;

    // 0x180c0e19f: sub r9, rdx
    r9 = t149;

    // 0x180c0e1a2: sub r9, rcx
    r9 = t150;

    // 0x180c0e1a5: sub r9, r8
    r9 = t151;

    // 0x180c0e1b2: add r10, r9
    r10 = t152;

    // 0x180c0e1b5: add rcx, rdx
    rcx = t153;

    // 0x180c0e1b8: add rcx, r8
    rcx = t154;

    // 0x180c0e1c5: add rdx, rcx
    rdx = t155;

    // 0x180c0e1c8: mov rax, qword ptr [rbp - 0x20]
    rax = v5057;

    // 0x180c0e1d0: add rdx, r10
    rdx = v5783;

    // 0x180c0e1e5: mov r9, qword ptr [rbp - 0x100]
    r9 = v3641;

    // 0x180c0e1ec: mov rdx, r9
    rdx = v5818;

    // 0x180c0e1ef: imul rdx, rcx
    rdx = t156;

    // 0x180c0e1f3: add rdx, qword ptr [rbp - 0xd0]
    rdx = t157;

    // 0x180c0e204: imul r8, r9
    r8 = t158;

    // 0x180c0e20b: imul rcx, r9
    rcx = t159;

    // 0x180c0e20f: mov r9, qword ptr [rbp - 0x48]
    r9 = v3426;

    // 0x180c0e213: imul r9, rdx
    r9 = v5826;

    // 0x180c0e217: add r8, r9
    r8 = t160;

    // 0x180c0e21a: sub rcx, r9
    rcx = t161;

    // 0x180c0e21d: sub rdx, r9
    rdx = t162;

    // 0x180c0e220: imul rdi, rcx
    rdi = t163;

    // 0x180c0e224: add r8, rdi
    r8 = t164;

    // 0x180c0e227: sub rdx, rdi
    rdx = t165;

    // 0x180c0e22a: sub rcx, rdi
    rcx = t166;

    // 0x180c0e22d: imul rdx, rsi
    rdx = v5893;

    // 0x180c0e231: add r8, rdx
    r8 = t167;

    // 0x180c0e234: sub rcx, rdx
    rcx = t168;

    // 0x180c0e237: mov r10, rax
    r10 = v5791;

    // 0x180c0e23e: add rcx, r8
    rcx = v5913;

    // 0x180c0e261: imul rdx, r11
    rdx = t169;

    // 0x180c0e265: mov rdi, r11
    rdi = v5681;

    // 0x180c0e268: mov r8, qword ptr [rbp - 0x60]
    r8 = v3654;

    // 0x180c0e26c: sub rdi, r8
    rdi = t170;

    // 0x180c0e26f: add rdi, rcx
    rdi = t171;

    // 0x180c0e27c: add rcx, rdi
    rcx = t172;

    // 0x180c0e27f: imul rcx, rsi
    rcx = v5991;

    // 0x180c0e283: sub rdx, r8
    rdx = t173;

    // 0x180c0e286: lea rdi, [rcx + r8]
    rdi = t174;

    // 0x180c0e28a: sub rdx, rcx
    rdx = t175;

    // 0x180c0e297: add rcx, rdx
    rcx = t176;

    // 0x180c0e29e: add rcx, rdi
    rcx = v6011;

    // 0x180c0e2b3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3667;

    // 0x180c0e2bf: add rcx, rdx
    rcx = v6056;

    // 0x180c0e2d4: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3576;

    // 0x180c0e2de: imul rcx, qword ptr [rbp - 0x50]
    rcx = v6089;

    // 0x180c0e2e6: mov rdi, rdx
    rdi = v6101;

    // 0x180c0e30b: add rdi, rdx
    rdi = v6131;

    // 0x180c0e344: add rcx, qword ptr [rbp - 0x58]
    rcx = t177;

    // 0x180c0e350: sub r14, r15
    r14 = t178;

    // 0x180c0e35d: add rcx, r14
    rcx = t179;

    // 0x180c0e360: imul rcx, rsi
    rcx = v6219;

    // 0x180c0e364: sub r14, rcx
    r14 = t180;

    // 0x180c0e371: add rdx, r14
    rdx = t181;

    // 0x180c0e378: add rbx, qword ptr [rbp - 0x108]
    rbx = v3450;

    // 0x180c0e382: add rbx, r15
    rbx = t182;

    // 0x180c0e385: add rbx, rcx
    rbx = t183;

    // 0x180c0e388: add rbx, rdx
    rbx = v6277;

    // 0x180c0e395: add rcx, rbx
    rcx = t184;

    // 0x180c0e398: add rcx, qword ptr [rbp - 0x30]
    rcx = t185;

    // 0x180c0e3a3: pop rbp
    rbp = v2057;

    // 0x1803cefaa: mov rsp, r12
    rsp = v5609;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5378;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5601;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5797;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5935;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6035;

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
    rax = v6066;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v6343;

    // 0x180019c53: mov rbp, rdx
    rbp = v6353;

    // 0x180019c56: mov rsi, rcx
    rsi = v6351;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4996;

    // 0x180019c6b: mov rdi, r9
    rdi = v6365;

    // 0x180019c6e: imul rdi, rdx
    rdi = t186;

    // 0x180019c72: mov r8, rdi
    r8 = v6531;

    // 0x180019c75: shr r8, 0x20
    r8 = t187;

    // 0x180019c79: mov rcx, rdi
    rcx = v6531;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t188;

    // 0x180019c80: shr r8, cl
    r8 = t189;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v6570;

    // 0x180019c97: sub rcx, r12
    rcx = v6572;

    // 0x180019ca3: xor rdi, r8
    rdi = t190;

    // 0x180019ca6: imul rdi, rdx
    rdi = t191;

    // 0x180019caa: xor rdi, r9
    rdi = t192;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v6568;

    // 0x180019cb8: sub rcx, r13
    rcx = v6622;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v6525;

    // 0x180019cc4: sub rax, r13
    rax = v6570;

    // 0x180019cd1: imul rcx, rdi
    rcx = t193;

    // 0x180019cdf: xor r15, rcx
    r15 = t194;

    // 0x180019ce7: mov rbp, rax
    rbp = v6645;

    // 0x180019cea: mov ecx, r15d
    rcx = t195;

    // 0x180019cfa: imul rcx, rdi
    rcx = t196;

    // 0x180019d08: xor rdx, rcx
    rdx = t197;

    // 0x180019d0b: mov rcx, rdx
    rcx = v6699;

    // 0x180019d0e: xor rcx, rbp
    rcx = v6706;

    // 0x180019d11: add rbp, rax
    rbp = v6645;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t198;

    // 0x180019d23: cmova rbp, rdx
    rbp = t199;

    // 0x180019d31: imul rax, rdi
    rax = t200;

    // 0x180019d44: xor rcx, r9
    rcx = t201;

    // 0x180019d47: xor rcx, rax
    rcx = t202;

    // 0x180019d54: imul rax, rdi
    rax = t203;

    // 0x180019d5f: sub r8, rax
    r8 = t204;

    // 0x180019d62: mov rdx, rbp
    rdx = v6752;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee7f = t212;
    *(uint8_t*)0x7fff001fee7e = t213;
    *(uint8_t*)0x7fff001fee7d = t214;
    *(uint8_t*)0x7fff001fee7c = t215;
    *(uint8_t*)0x7fff001fee7b = t216;
    *(uint8_t*)0x7fff001fee7a = t217;
    *(uint8_t*)0x7fff001fee79 = t218;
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
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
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
    *(uint8_t*)0x7fff001feebf = t226;
    *(uint8_t*)0x7fff001feebe = t227;
    *(uint8_t*)0x7fff001feebd = t228;
    *(uint8_t*)0x7fff001feebc = t229;
    *(uint8_t*)0x7fff001feebb = t230;
    *(uint8_t*)0x7fff001feeba = t231;
    *(uint8_t*)0x7fff001feeb9 = t232;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t233;
    *(uint8_t*)0x7fff001feec6 = t234;
    *(uint8_t*)0x7fff001feec5 = t235;
    *(uint8_t*)0x7fff001feec4 = t236;
    *(uint8_t*)0x7fff001feec3 = t237;
    *(uint8_t*)0x7fff001feec2 = t238;
    *(uint8_t*)0x7fff001feec1 = t239;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t240;
    *(uint8_t*)0x7fff001feee6 = t241;
    *(uint8_t*)0x7fff001feee5 = t242;
    *(uint8_t*)0x7fff001feee4 = t243;
    *(uint8_t*)0x7fff001feee3 = t244;
    *(uint8_t*)0x7fff001feee2 = t245;
    *(uint8_t*)0x7fff001feee1 = t246;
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
    *(uint8_t*)0x7fff001feeff = t247;
    *(uint8_t*)0x7fff001feefe = t248;
    *(uint8_t*)0x7fff001feefd = t249;
    *(uint8_t*)0x7fff001feefc = t250;
    *(uint8_t*)0x7fff001feefb = t251;
    *(uint8_t*)0x7fff001feefa = t252;
    *(uint8_t*)0x7fff001feef9 = t253;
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
    *(uint8_t*)0x7fff001fef0f = t254;
    *(uint8_t*)0x7fff001fef0e = t255;
    *(uint8_t*)0x7fff001fef0d = t256;
    *(uint8_t*)0x7fff001fef0c = t257;
    *(uint8_t*)0x7fff001fef0b = t258;
    *(uint8_t*)0x7fff001fef0a = t259;
    *(uint8_t*)0x7fff001fef09 = t260;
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
    *(uint8_t*)0x7fff001fef37 = t261;
    *(uint8_t*)0x7fff001fef36 = t262;
    *(uint8_t*)0x7fff001fef35 = t263;
    *(uint8_t*)0x7fff001fef34 = t264;
    *(uint8_t*)0x7fff001fef33 = t265;
    *(uint8_t*)0x7fff001fef32 = t266;
    *(uint8_t*)0x7fff001fef31 = t267;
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
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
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
    *(uint8_t*)0x7fff001fef7f = t275;
    *(uint8_t*)0x7fff001fef7e = t276;
    *(uint8_t*)0x7fff001fef7d = t277;
    *(uint8_t*)0x7fff001fef7c = t278;
    *(uint8_t*)0x7fff001fef7b = t279;
    *(uint8_t*)0x7fff001fef7a = t280;
    *(uint8_t*)0x7fff001fef79 = t281;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t282;
    *(uint8_t*)0x7fff001fefbe = t283;
    *(uint8_t*)0x7fff001fefbd = t284;
    *(uint8_t*)0x7fff001fefbc = t285;
    *(uint8_t*)0x7fff001fefbb = t286;
    *(uint8_t*)0x7fff001fefba = t287;
    *(uint8_t*)0x7fff001fefb9 = t288;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ed3ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18097898d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18097899e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c0d7a1: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c0d7f0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18a5589017d8a297;

    // 0x180c0d7f3: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180c0d801: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18a5589017d8a298;

    // 0x180c0d819: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa170783f66ef3c4a;

    // 0x180c0d82a: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa170783f66ef3c49;

    // 0x180c0d835: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2896;

    // 0x180c0d854: cmp r14, r9
    *(bytes<0>*)<sym> = 0xa4fb6b5f1162b4;

    // 0x180c0d8d8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2941;

    // 0x180c0d8e9: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3107;

    // 0x180c0d8fa: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0xe4;
    *(uint8_t*)0x7fff001fee1e = 0x24;
    *(uint8_t*)0x7fff001fee1d = 0x8;
    *(uint8_t*)0x7fff001fee1c = 0x46;
    *(uint8_t*)0x7fff001fee1b = 0xe0;
    *(uint8_t*)0x7fff001fee1a = 0xf2;
    *(uint8_t*)0x7fff001fee19 = 0x45;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x180c0d93a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t289;
    *(uint8_t*)0x7fff001fee0e = t290;
    *(uint8_t*)0x7fff001fee0d = t291;
    *(uint8_t*)0x7fff001fee0c = t292;
    *(uint8_t*)0x7fff001fee0b = t293;
    *(uint8_t*)0x7fff001fee0a = t294;
    *(uint8_t*)0x7fff001fee09 = t295;
    *(uint64_t*)0x7fff001fee08 = v3208;

    // 0x180c0d9fd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3426;

    // 0x180c0da06: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x61;
    *(uint8_t*)0x7fff001fed2e = 0xc8;
    *(uint8_t*)0x7fff001fed2d = 0x84;
    *(uint8_t*)0x7fff001fed2c = 0xb5;
    *(uint8_t*)0x7fff001fed2b = 0x6f;
    *(uint8_t*)0x7fff001fed2a = 0x6b;
    *(uint8_t*)0x7fff001fed29 = 0xbf;
    *(uint64_t*)0x7fff001fed28 = v3450;

    // 0x180c0da61: cmp r11, rcx
    *(bytes<0>*)<sym> = t296;

    // 0x180c0da68: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xd;
    *(uint8_t*)0x7fff001fed56 = 0x51;
    *(uint8_t*)0x7fff001fed55 = 0x7b;
    *(uint8_t*)0x7fff001fed54 = 0x11;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0x4d;
    *(uint64_t*)0x7fff001fed50 = v3576;

    // 0x180c0da74: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t297;
    *(uint8_t*)0x7fff001fed6e = t298;
    *(uint8_t*)0x7fff001fed6d = t299;
    *(uint8_t*)0x7fff001fed6c = t300;
    *(uint8_t*)0x7fff001fed6b = t301;
    *(uint8_t*)0x7fff001fed6a = t302;
    *(uint8_t*)0x7fff001fed69 = t303;
    *(uint64_t*)0x7fff001fed68 = v3589;

    // 0x180c0da80: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t304;
    *(uint8_t*)0x7fff001fed5e = t305;
    *(uint8_t*)0x7fff001fed5d = t306;
    *(uint8_t*)0x7fff001fed5c = t307;
    *(uint8_t*)0x7fff001fed5b = t308;
    *(uint8_t*)0x7fff001fed5a = t309;
    *(uint8_t*)0x7fff001fed59 = t310;
    *(uint64_t*)0x7fff001fed58 = v3602;

    // 0x180c0da8f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t311;
    *(uint8_t*)0x7fff001fed46 = t312;
    *(uint8_t*)0x7fff001fed45 = t313;
    *(uint8_t*)0x7fff001fed44 = t314;
    *(uint8_t*)0x7fff001fed43 = t315;
    *(uint8_t*)0x7fff001fed42 = t316;
    *(uint8_t*)0x7fff001fed41 = t317;
    *(uint64_t*)0x7fff001fed40 = v3615;

    // 0x180c0da9e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t318;
    *(uint8_t*)0x7fff001fed3e = t319;
    *(uint8_t*)0x7fff001fed3d = t320;
    *(uint8_t*)0x7fff001fed3c = t321;
    *(uint8_t*)0x7fff001fed3b = t322;
    *(uint8_t*)0x7fff001fed3a = t323;
    *(uint8_t*)0x7fff001fed39 = t324;
    *(uint64_t*)0x7fff001fed38 = v3628;

    // 0x180c0daad: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t325;
    *(uint8_t*)0x7fff001fed36 = t326;
    *(uint8_t*)0x7fff001fed35 = t327;
    *(uint8_t*)0x7fff001fed34 = t328;
    *(uint8_t*)0x7fff001fed33 = t329;
    *(uint8_t*)0x7fff001fed32 = t330;
    *(uint8_t*)0x7fff001fed31 = t331;
    *(uint64_t*)0x7fff001fed30 = v3641;

    // 0x180c0dabc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t332;
    *(uint8_t*)0x7fff001fedd6 = t333;
    *(uint8_t*)0x7fff001fedd5 = t334;
    *(uint8_t*)0x7fff001fedd4 = t335;
    *(uint8_t*)0x7fff001fedd3 = t336;
    *(uint8_t*)0x7fff001fedd2 = t337;
    *(uint8_t*)0x7fff001fedd1 = t338;
    *(uint64_t*)0x7fff001fedd0 = v3654;

    // 0x180c0dac8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3667;

    // 0x180c0dad4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t339;
    *(uint8_t*)0x7fff001fed7e = t340;
    *(uint8_t*)0x7fff001fed7d = t341;
    *(uint8_t*)0x7fff001fed7c = t342;
    *(uint8_t*)0x7fff001fed7b = t343;
    *(uint8_t*)0x7fff001fed7a = t344;
    *(uint8_t*)0x7fff001fed79 = t345;
    *(uint64_t*)0x7fff001fed78 = v3680;

    // 0x180c0daed: and r14d, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x180c0db5f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc0;
    *(uint8_t*)0x7fff001fed9e = 0xb4;
    *(uint8_t*)0x7fff001fed9d = 0xa2;
    *(uint8_t*)0x7fff001fed9c = 0x1e;
    *(uint8_t*)0x7fff001fed9b = 0xe5;
    *(uint8_t*)0x7fff001fed9a = 0x8c;
    *(uint8_t*)0x7fff001fed99 = 0x37;
    *(uint64_t*)0x7fff001fed98 = v3822;

    // 0x180c0dba5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x96;
    *(uint8_t*)0x7fff001fed86 = 0x12;
    *(uint8_t*)0x7fff001fed85 = 0x6d;
    *(uint8_t*)0x7fff001fed84 = 0x41;
    *(uint8_t*)0x7fff001fed83 = 0x13;
    *(uint8_t*)0x7fff001fed82 = 0x20;
    *(uint8_t*)0x7fff001fed81 = 0x78;
    *(uint64_t*)0x7fff001fed80 = v3904;

    // 0x180c0dbda: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3844;

    // 0x180c0dc13: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x70;
    *(uint8_t*)0x7fff001feda6 = 0x79;
    *(uint8_t*)0x7fff001feda5 = 0x4c;
    *(uint8_t*)0x7fff001feda4 = 0x9b;
    *(uint8_t*)0x7fff001feda3 = 0xcc;
    *(uint8_t*)0x7fff001feda2 = 0x32;
    *(uint8_t*)0x7fff001feda1 = 0x6b;
    *(uint64_t*)0x7fff001feda0 = v4033;

    // 0x180c0dc2c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4057;

    // 0x180c0dc66: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t347;
    *(uint8_t*)0x7fff001fedde = t348;
    *(uint8_t*)0x7fff001feddd = t349;
    *(uint8_t*)0x7fff001feddc = t350;
    *(uint8_t*)0x7fff001feddb = t351;
    *(uint8_t*)0x7fff001fedda = t352;
    *(uint8_t*)0x7fff001fedd9 = t353;
    *(uint64_t*)0x7fff001fedd8 = v4135;

    // 0x180c0dd28: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4361;

    // 0x180c0dd35: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x180c0dd54: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4420;

    // 0x180c0dd5f: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t354;
    *(uint8_t*)0x7fff001fedae = t355;
    *(uint8_t*)0x7fff001fedad = t356;
    *(uint8_t*)0x7fff001fedac = t357;
    *(uint8_t*)0x7fff001fedab = t358;
    *(uint8_t*)0x7fff001fedaa = t359;
    *(uint8_t*)0x7fff001feda9 = t360;
    *(uint64_t*)0x7fff001feda8 = v4437;

    // 0x180c0dd74: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t361;
    *(uint8_t*)0x7fff001fed66 = t362;
    *(uint8_t*)0x7fff001fed65 = t363;
    *(uint8_t*)0x7fff001fed64 = t364;
    *(uint8_t*)0x7fff001fed63 = t365;
    *(uint8_t*)0x7fff001fed62 = t366;
    *(uint8_t*)0x7fff001fed61 = t367;
    *(uint64_t*)0x7fff001fed60 = v2978;

    // 0x180c0dd8c: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x180c0ddb6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t368;
    *(uint8_t*)0x7fff001fedb6 = t369;
    *(uint8_t*)0x7fff001fedb5 = t370;
    *(uint8_t*)0x7fff001fedb4 = t371;
    *(uint8_t*)0x7fff001fedb3 = t372;
    *(uint8_t*)0x7fff001fedb2 = t373;
    *(uint8_t*)0x7fff001fedb1 = t374;
    *(uint64_t*)0x7fff001fedb0 = v4553;

    // 0x180c0dde2: movzx ecx, sil
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x180c0dde6: and r8d, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x180c0dde9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t378;
    *(uint8_t*)0x7fff001fed8e = t379;
    *(uint8_t*)0x7fff001fed8d = t380;
    *(uint8_t*)0x7fff001fed8c = t381;
    *(uint8_t*)0x7fff001fed8b = t382;
    *(uint8_t*)0x7fff001fed8a = t383;
    *(uint8_t*)0x7fff001fed89 = t384;
    *(uint64_t*)0x7fff001fed88 = v4618;

    // 0x180c0ddfd: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t385;
    *(uint8_t*)0x7fff001fedce = t386;
    *(uint8_t*)0x7fff001fedcd = t387;
    *(uint8_t*)0x7fff001fedcc = t388;
    *(uint8_t*)0x7fff001fedcb = t389;
    *(uint8_t*)0x7fff001fedca = t390;
    *(uint8_t*)0x7fff001fedc9 = t391;
    *(uint64_t*)0x7fff001fedc8 = v4433;

    // 0x180c0de42: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t392;
    *(uint8_t*)0x7fff001fedc6 = t393;
    *(uint8_t*)0x7fff001fedc5 = t394;
    *(uint8_t*)0x7fff001fedc4 = t395;
    *(uint8_t*)0x7fff001fedc3 = t396;
    *(uint8_t*)0x7fff001fedc2 = t397;
    *(uint8_t*)0x7fff001fedc1 = t398;
    *(uint64_t*)0x7fff001fedc0 = v4737;

    // 0x180c0dee6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4926;

    // 0x180c0df2c: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001ff027 = t399;
    *(uint8_t*)0x7fff001ff026 = t400;
    *(uint8_t*)0x7fff001ff025 = t401;
    *(uint8_t*)0x7fff001ff024 = t402;
    *(uint8_t*)0x7fff001ff023 = t403;
    *(uint8_t*)0x7fff001ff022 = t404;
    *(uint8_t*)0x7fff001ff021 = t405;
    *(uint64_t*)0x7fff001ff020 = v4996;

    // 0x180c0df47: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5aab4eb49d444e85;

    // 0x180c0df8a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xb3;
    *(uint8_t*)0x7fff001fee0e = 0x6a;
    *(uint8_t*)0x7fff001fee0d = 0x6d;
    *(uint8_t*)0x7fff001fee0c = 0x2d;
    *(uint8_t*)0x7fff001fee0b = 0x8b;
    *(uint8_t*)0x7fff001fee0a = 0x78;
    *(uint8_t*)0x7fff001fee09 = 0xf5;
    *(uint64_t*)0x7fff001fee08 = v5110;

    // 0x180c0dfca: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5057;

    // 0x180c0dfd8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t406;
    *(uint8_t*)0x7fff001fee06 = t407;
    *(uint8_t*)0x7fff001fee05 = t408;
    *(uint8_t*)0x7fff001fee04 = t409;
    *(uint8_t*)0x7fff001fee03 = t410;
    *(uint8_t*)0x7fff001fee02 = t411;
    *(uint8_t*)0x7fff001fee01 = t412;
    *(uint64_t*)0x7fff001fee00 = v5231;

    // 0x180c0e040: movzx ebx, bl
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x180c0e059: mov qword ptr [rdi], r11
    *(uint8_t*)0x7fff001fee47 = t415;
    *(uint8_t*)0x7fff001fee46 = t416;
    *(uint8_t*)0x7fff001fee45 = t417;
    *(uint8_t*)0x7fff001fee44 = t418;
    *(uint8_t*)0x7fff001fee43 = t419;
    *(uint8_t*)0x7fff001fee42 = t420;
    *(uint8_t*)0x7fff001fee41 = t421;
    *(uint64_t*)0x7fff001fee40 = v5239;

    // 0x180c0e05c: mov qword ptr [rdi + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t422;
    *(uint8_t*)0x7fff001fee7e = t423;
    *(uint8_t*)0x7fff001fee7d = t424;
    *(uint8_t*)0x7fff001fee7c = t425;
    *(uint8_t*)0x7fff001fee7b = t426;
    *(uint8_t*)0x7fff001fee7a = t427;
    *(uint8_t*)0x7fff001fee79 = t428;
    *(uint64_t*)0x7fff001fee78 = v5378;

    // 0x180c0e124: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t429;
    *(uint8_t*)0x7fff001feebe = t430;
    *(uint8_t*)0x7fff001feebd = t431;
    *(uint8_t*)0x7fff001feebc = t432;
    *(uint8_t*)0x7fff001feebb = t433;
    *(uint8_t*)0x7fff001feeba = t434;
    *(uint8_t*)0x7fff001feeb9 = t435;
    *(uint64_t*)0x7fff001feeb8 = v5601;

    // 0x180c0e1d3: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t436;
    *(uint8_t*)0x7fff001feec6 = t437;
    *(uint8_t*)0x7fff001feec5 = t438;
    *(uint8_t*)0x7fff001feec4 = t439;
    *(uint8_t*)0x7fff001feec3 = t440;
    *(uint8_t*)0x7fff001feec2 = t441;
    *(uint8_t*)0x7fff001feec1 = t442;
    *(uint64_t*)0x7fff001feec0 = v5797;

    // 0x180c0e241: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t443;
    *(uint8_t*)0x7fff001fef0e = t444;
    *(uint8_t*)0x7fff001fef0d = t445;
    *(uint8_t*)0x7fff001fef0c = t446;
    *(uint8_t*)0x7fff001fef0b = t447;
    *(uint8_t*)0x7fff001fef0a = t448;
    *(uint8_t*)0x7fff001fef09 = t449;
    *(uint64_t*)0x7fff001fef08 = v5935;

    // 0x180c0e2a1: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t450;
    *(uint8_t*)0x7fff001fef66 = t451;
    *(uint8_t*)0x7fff001fef65 = t452;
    *(uint8_t*)0x7fff001fef64 = t453;
    *(uint8_t*)0x7fff001fef63 = t454;
    *(uint8_t*)0x7fff001fef62 = t455;
    *(uint8_t*)0x7fff001fef61 = t456;
    *(uint64_t*)0x7fff001fef60 = v6035;

    // 0x180c0e2c2: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v6066;

    // 0x180c0e30e: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6143;

    // 0x180c0e320: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6162;

    // 0x180c0e332: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6175;

    // 0x180c0e348: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t457;
    *(uint8_t*)0x7fff001feff6 = t458;
    *(uint8_t*)0x7fff001feff5 = t459;
    *(uint8_t*)0x7fff001feff4 = t460;
    *(uint8_t*)0x7fff001feff3 = t461;
    *(uint8_t*)0x7fff001feff2 = t462;
    *(uint8_t*)0x7fff001feff1 = t463;
    *(uint64_t*)0x7fff001feff0 = v6190;

    // 0x1803cefad: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x1803cefb2;

    // 0x1803cefba: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x1803cefbf;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t464;
    *(uint8_t*)0x7fff001feff6 = t465;
    *(uint8_t*)0x7fff001feff5 = t466;
    *(uint8_t*)0x7fff001feff4 = t467;
    *(uint8_t*)0x7fff001feff3 = t468;
    *(uint8_t*)0x7fff001feff2 = t469;
    *(uint8_t*)0x7fff001feff1 = t470;
    *(uint64_t*)0x7fff001feff0 = v6359;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t471;
    *(uint8_t*)0x7fff001fefee = t472;
    *(uint8_t*)0x7fff001fefed = t473;
    *(uint8_t*)0x7fff001fefec = t474;
    *(uint8_t*)0x7fff001fefeb = t475;
    *(uint8_t*)0x7fff001fefea = t476;
    *(uint8_t*)0x7fff001fefe9 = t477;
    *(uint64_t*)0x7fff001fefe8 = v6363;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t478;
    *(uint8_t*)0x7fff001fefe6 = t479;
    *(uint8_t*)0x7fff001fefe5 = t480;
    *(uint8_t*)0x7fff001fefe4 = t481;
    *(uint8_t*)0x7fff001fefe3 = t482;
    *(uint8_t*)0x7fff001fefe2 = t483;
    *(uint8_t*)0x7fff001fefe1 = t484;
    *(uint64_t*)0x7fff001fefe0 = v6383;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6373;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t485;
    *(uint8_t*)0x7fff001fefd6 = t486;
    *(uint8_t*)0x7fff001fefd5 = t487;
    *(uint8_t*)0x7fff001fefd4 = t488;
    *(uint8_t*)0x7fff001fefd3 = t489;
    *(uint8_t*)0x7fff001fefd2 = t490;
    *(uint8_t*)0x7fff001fefd1 = t491;
    *(uint64_t*)0x7fff001fefd0 = v6379;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t492;
    *(uint8_t*)0x7fff001fefce = t493;
    *(uint8_t*)0x7fff001fefcd = t494;
    *(uint8_t*)0x7fff001fefcc = t495;
    *(uint8_t*)0x7fff001fefcb = t496;
    *(uint8_t*)0x7fff001fefca = t497;
    *(uint8_t*)0x7fff001fefc9 = t498;
    *(uint64_t*)0x7fff001fefc8 = v6337;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t499;
    *(uint8_t*)0x7fff001fefc6 = t500;
    *(uint8_t*)0x7fff001fefc5 = t501;
    *(uint8_t*)0x7fff001fefc4 = t502;
    *(uint8_t*)0x7fff001fefc3 = t503;
    *(uint8_t*)0x7fff001fefc2 = t504;
    *(uint8_t*)0x7fff001fefc1 = t505;
    *(uint64_t*)0x7fff001fefc0 = v6393;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t506;
    *(uint8_t*)0x7fff001fefbe = t507;
    *(uint8_t*)0x7fff001fefbd = t508;
    *(uint8_t*)0x7fff001fefbc = t509;
    *(uint8_t*)0x7fff001fefbb = t510;
    *(uint8_t*)0x7fff001fefba = t511;
    *(uint8_t*)0x7fff001fefb9 = t512;
    *(uint64_t*)0x7fff001fefb8 = v6371;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v6525;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v6525;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t513;
    *(uint8_t*)0x7fff001fefb6 = t514;
    *(uint8_t*)0x7fff001fefb5 = t515;
    *(uint8_t*)0x7fff001fefb4 = t516;
    *(uint8_t*)0x7fff001fefb3 = t517;
    *(uint8_t*)0x7fff001fefb2 = t518;
    *(uint8_t*)0x7fff001fefb1 = t519;
    *(uint64_t*)0x7fff001fefb0 = v6519;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6624;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t520;
    *(uint8_t*)0x7fff001fef86 = t521;
    *(uint8_t*)0x7fff001fef85 = t522;
    *(uint8_t*)0x7fff001fef84 = t523;
    *(uint8_t*)0x7fff001fef83 = t524;
    *(uint8_t*)0x7fff001fef82 = t525;
    *(uint8_t*)0x7fff001fef81 = t526;
    *(uint64_t*)0x7fff001fef80 = v6521;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t527;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t528;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t529;
    *(uint8_t*)0x7fff001fefae = t530;
    *(uint8_t*)0x7fff001fefad = t531;
    *(uint8_t*)0x7fff001fefac = t532;
    *(uint8_t*)0x7fff001fefab = t533;
    *(uint8_t*)0x7fff001fefaa = t534;
    *(uint8_t*)0x7fff001fefa9 = t535;
    *(uint64_t*)0x7fff001fefa8 = v6643;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t536;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t537;
    *(uint8_t*)0x7fff001fefa6 = t538;
    *(uint8_t*)0x7fff001fefa5 = t539;
    *(uint8_t*)0x7fff001fefa4 = t540;
    *(uint8_t*)0x7fff001fefa3 = t541;
    *(uint8_t*)0x7fff001fefa2 = t542;
    *(uint8_t*)0x7fff001fefa1 = t543;
    *(uint64_t*)0x7fff001fefa0 = v6365;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;
```
