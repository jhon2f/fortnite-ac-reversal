# Devirtualized pseudocode — chain driver_14040f43d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040f43d` |
| seed | `0xba29fe4029799f2e` |
| insns_emulated | `3643` |
| expected_insns | `1025` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9d5ab822396f71cb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 994 |
| raw mem_writes | 6340 |
| stmts after lifting | 2384 |
| constant-only writes before fold | 1217 |
| constant-only writes after fold  | 1217 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 637 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.89 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x9d5ab822396f71cd
```

## CSE common sub-expressions

```
    t1 = (v2837 + v2055)
    t2 = (v2900 - v2890)
    t3 = (v2912 + v2904)
    t4 = (v2924 + v2890)
    t5 = zext<?>(v4267)
    t6 = zext<?>(v4270)
    t7 = zext<?>(v4278)
    t8 = zext<?>(v4281)
    t9 = (v4289 >> 0x19)
   t10 = zext<?>(v4300)
   t11 = zext<?>(v4303)
   t12 = zext<?>(v4319)
   t13 = zext<?>(v4328)
   t14 = (v4320 << 0x19)
   t15 = (v4282 | v4336)
   t16 = (v4350 >> 0x32)
   t17 = concat(extract<63:16>(v4352), (extract<15:0>(v4352) + zext<?>(v4361)))
   t18 = (v4343 & v4169)
   t19 = zext<?>(v4383)
   t20 = (v4384 << 0x32)
   t21 = (v4375 - v4393)
   t22 = (v4395 + v4386)
   t23 = (v4426 * v2818)
   t24 = zext<?>(v4432)
   t25 = zext<?>(v4437)
   t26 = zext<?>(v4445)
   t27 = zext<?>(v4452)
   t28 = zext<?>(v4461)
   t29 = zext<?>(v4474)
   t30 = zext<?>(v4482)
   t31 = zext<?>(v4490)
   t32 = zext<?>(v4500)
   t33 = zext<?>(v4510)
   t34 = zext<?>(v4518)
   t35 = zext<?>(v4534)
   t36 = zext<?>(v4542)
   t37 = zext<?>(v4553)
   t38 = concat(0x0, (((~(v4570) & ~(v4574)) == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, (((~(v4587) & ~(v4591)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4595)
   t41 = zext<?>(v4606)
   t42 = zext<?>(v4614)
   t43 = zext<?>(v4623)
   t44 = zext<?>(v4632)
   t45 = zext<?>(v4640)
   t46 = zext<?>(v4648)
   t47 = zext<?>(v4658)
   t48 = zext<?>(v4666)
   t49 = zext<?>(v4669)
   t50 = zext<?>(v4677)
   t51 = concat(0x0, (((~(v4694) & ~(v4698)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4702)
   t53 = concat(0x0, ((v4723 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4727)
   t55 = zext<?>(v4735)
   t56 = concat(0x0, (((~(v4752) & ~(v4756)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4760)
   t58 = zext<?>(v4769)
   t59 = concat(0x0, ((v4790 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4794)
   t61 = zext<?>(v4802)
   t62 = zext<?>(v4810)
   t63 = zext<?>(v4819)
   t64 = zext<?>(v4828)
   t65 = zext<?>(v4837)
   t66 = zext<?>(v4846)
   t67 = zext<?>(v4854)
   t68 = zext<?>(v4862)
   t69 = (v5257 ^ v5253)
   t70 = (v5259 * v5253)
   t71 = (v5270 >> 0x3c)
   t72 = (v5279 >> 0x20)
   t73 = (v5281 >> (zext<64>(extract<7:0>(v5272)) & 0x3f))
   t74 = (v5297 ^ v5295)
   t75 = (v5299 * v5295)
   t76 = (v5310 >> 0x3c)
   t77 = (v5319 >> 0x20)
   t78 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
   t79 = (v5288 ^ v5266)
   t80 = (v5335 * v5253)
   t81 = (v5328 ^ v5306)
   t82 = (v5346 * v5295)
   t83 = (v5353 ^ v5342)
   t84 = (v5364 ^ v5357)
   t85 = (v5377 ^ v5373)
   t86 = (v5379 * v5373)
   t87 = (v5390 >> 0x3c)
   t88 = (v5399 >> 0x20)
   t89 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t90 = (v5408 ^ v5386)
   t91 = (v5415 * v5373)
   t92 = (v5422 ^ v5342)
   t93 = (v5433 ^ v5426)
   t94 = (v5435 | v5366)
   t95 = concat(extract<63:8>(v5426), ((v5489 == 1) ? 0x1 : 0x0))
   t96 = (v5495 ^ v5493)
   t97 = (v5497 * v5493)
   t98 = (v5508 >> 0x3c)
   t99 = (v5517 >> 0x20)
  t100 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
  t101 = (v5526 ^ v5504)
  t102 = (v5533 * v5493)
  t103 = concat(0x0, (0x1 & ((v5489 == 1) ? 0x1 : 0x0)))
  t104 = (v5540 ^ v5342)
  t105 = concat(0x0, ((v5568 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v5575)
  t107 = zext<?>(v5578)
  t108 = (v5601 ^ v5599)
  t109 = (v5603 * v5599)
  t110 = (v5614 >> 0x3c)
  t111 = (v5623 >> 0x20)
  t112 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
  t113 = (v5632 ^ v5610)
  t114 = (v5639 * v5599)
  t115 = (v5646 ^ v5342)
  t116 = (v5650 - v5657)
  t117 = (v5673 + v5665)
  t118 = (v5675 * v5586)
  t119 = (v5693 ^ v5689)
  t120 = (v5695 * v5689)
  t121 = (v5706 >> 0x3c)
  t122 = (v5715 >> 0x20)
  t123 = (v5717 >> (zext<64>(extract<7:0>(v5708)) & 0x3f))
  t124 = (v5687 + v5657)
  t125 = (v5724 ^ v5702)
  t126 = (v5739 * v5689)
  t127 = (v5752 ^ v5750)
  t128 = (v5754 * v5750)
  t129 = (v5765 >> 0x3c)
  t130 = (v5774 >> 0x20)
  t131 = (v5776 >> (zext<64>(extract<7:0>(v5767)) & 0x3f))
  t132 = (v5783 ^ v5761)
  t133 = (v5790 * v5750)
  t134 = (v5797 ^ v5746)
  t135 = (v5808 ^ v5801)
  t136 = (v5819 ^ v5817)
  t137 = (v5821 * v5817)
  t138 = (v5832 >> 0x3c)
  t139 = (v5841 >> 0x20)
  t140 = (v5843 >> (zext<64>(extract<7:0>(v5834)) & 0x3f))
  t141 = (v5850 ^ v5828)
  t142 = (v5857 * v5817)
  t143 = (v5864 ^ v5746)
  t144 = (v5877 ^ v5875)
  t145 = (v5881 * v5875)
  t146 = (v5892 >> 0x3c)
  t147 = (v5901 >> 0x20)
  t148 = (v5903 >> (zext<64>(extract<7:0>(v5894)) & 0x3f))
  t149 = (v5917 ^ v5868)
  t150 = (v5919 | v5810)
  t151 = (v5910 ^ v5888)
  t152 = (v5933 * v5875)
  t153 = (v5940 ^ v5746)
  t154 = (v5951 ^ v5944)
  t155 = (v5973 - v5731)
  t156 = (v5953 | v5926)
  t157 = concat(0x0, ((v6012 == 1) ? 0x1 : 0x0))
  t158 = (v6020 ^ v6018)
  t159 = (v6022 * v6018)
  t160 = (v6033 >> 0x3c)
  t161 = (v6042 >> 0x20)
  t162 = (v6044 >> (zext<64>(extract<7:0>(v6035)) & 0x3f))
  t163 = (v6051 ^ v6029)
  t164 = (v6076 * v6018)
  t165 = (v6083 ^ v5746)
  t166 = (v6105 - v5731)
  t167 = (v6140 ^ v6136)
  t168 = (v6142 * v6136)
  t169 = (v6153 >> 0x3c)
  t170 = (v6162 >> 0x20)
  t171 = (v6164 >> (zext<64>(extract<7:0>(v6155)) & 0x3f))
  t172 = (v6178 + v6128)
  t173 = (v6171 ^ v6149)
  t174 = (v6188 * v6136)
  t175 = (v6201 ^ v6199)
  t176 = (v6203 * v6199)
  t177 = (v6214 >> 0x3c)
  t178 = (v6223 >> 0x20)
  t179 = (v6225 >> (zext<64>(extract<7:0>(v6216)) & 0x3f))
  t180 = (v6232 ^ v6210)
  t181 = (v6239 * v6199)
  t182 = (v6195 ^ v6246)
  t183 = (v6257 ^ v6250)
  t184 = (v6268 ^ v6266)
  t185 = (v6270 * v6266)
  t186 = (v6281 >> 0x3c)
  t187 = (v6290 >> 0x20)
  t188 = (v6292 >> (zext<64>(extract<7:0>(v6283)) & 0x3f))
  t189 = (v6299 ^ v6277)
  t190 = (v6306 * v6266)
  t191 = (v6313 ^ v6246)
  t192 = (v6324 ^ v6317)
  t193 = (v6358 - v6350)
  t194 = (v6326 | v6259)
  t195 = concat(extract<63:8>(v6259), ((v6390 == 1) ? 0x1 : 0x0))
  t196 = (v6396 ^ v6394)
  t197 = (v6398 * v6394)
  t198 = (v6409 >> 0x3c)
  t199 = (v6418 >> 0x20)
  t200 = (v6420 >> (zext<64>(extract<7:0>(v6411)) & 0x3f))
  t201 = concat(extract<63:8>(v6259), 0x0)
  t202 = (v6427 ^ v6405)
  t203 = (v6454 * v6394)
  t204 = (v6461 ^ v6246)
  t205 = concat(0x0, ((v6487 == 1) ? 0x1 : 0x0))
  t206 = (v6495 ^ v6493)
  t207 = (v6497 * v6493)
  t208 = (v6508 >> 0x3c)
  t209 = (v6517 >> 0x20)
  t210 = (v6519 >> (zext<64>(extract<7:0>(v6510)) & 0x3f))
  t211 = (v6526 ^ v6504)
  t212 = (v6553 * v6493)
  t213 = (v6560 ^ v6246)
  t214 = (v6582 - v5731)
  t215 = (v6616 + v6608)
  t216 = (v6350 + v2792)
  t217 = (v6642 + v6634)
  t218 = (v6703 & 0xffffffffffff0000)
  t219 = (v6712 | v6705)
  t220 = (v6701 - v6714)
  t221 = -(v6737)
  t222 = (v6721 - v6772)
  t223 = (v6814 - v5117)
  t224 = (v6824 + v6816)
  t225 = (v6885 * v6893)
  t226 = (v6875 - v6895)
  t227 = (v6918 + v6910)
  t228 = (v6953 + v6945)
  t229 = (v6801 * v6893)
  t230 = (v6679 - v6737)
  t231 = (v7002 - v6780)
  t232 = (v7010 - v6985)
  t233 = (v7026 + v7018)
  t234 = (v7140 & 0xffffffffffffff00)
  t235 = (v7157 | v7000)
  t236 = (v7182 * v7138)
  t237 = (v7138 - v7149)
  t238 = (v7214 - v7206)
  t239 = (v7194 - v7275)
  t240 = (v7337 - v7291)
  t241 = (v7355 + v7347)
  t242 = (v7384 + v7376)
  t243 = (v7417 + v7409)
  t244 = (v7427 - v3005)
  t245 = (v7429 * v7175)
  t246 = (v7268 * v7283)
  t247 = (v7184 - v7206)
  t248 = (v7556 - v7224)
  t249 = (v7564 - v7552)
  t250 = (v7283 - v7552)
  t251 = (v7643 + v6737)
  t252 = (v7653 - v7655)
  t253 = (v7645 + v7655)
  t254 = (v7729 - v7731)
  t255 = (v7731 + v7741)
  t256 = (v7733 - v7741)
  t257 = (v7784 - v7782)
  t258 = (v7461 * v7786)
  t259 = (v7794 + v7782)
  t260 = (v7926 + v7206)
  t261 = (v7928 + v7552)
  t262 = (v8028 + v6895)
  t263 = (v8076 + v8068)
  t264 = (v8078 + v6656)
  t265 = (v8238 * v8236)
  t266 = (v8244 >> 0x20)
  t267 = (v8253 >> 0x3c)
  t268 = (v8246 >> (zext<64>(extract<7:0>(v8255)) & 0x3f))
  t269 = (v8262 ^ v8240)
  t270 = (v8269 * v8236)
  t271 = (v8276 ^ v8234)
  t272 = (v8287 * v8280)
  t273 = -(v8289)
  t274 = (v8305 * v8280)
  t275 = -(v8307)
  t276 = (v8323 * v8280)
  t277 = (v8329 ^ v8234)
  t278 = (v8331 ^ v8325)
  t279 = (v8361 * v8280)
  t280 = (v8367 - v8363)
  t281 = extract<63:56>(v2048)
  t282 = extract<55:48>(v2048)
  t283 = extract<47:40>(v2048)
  t284 = extract<39:32>(v2048)
  t285 = extract<31:24>(v2048)
  t286 = extract<23:16>(v2048)
  t287 = extract<15:8>(v2048)
  t288 = extract<63:56>(v2050)
  t289 = extract<55:48>(v2050)
  t290 = extract<47:40>(v2050)
  t291 = extract<39:32>(v2050)
  t292 = extract<31:24>(v2050)
  t293 = extract<23:16>(v2050)
  t294 = extract<15:8>(v2050)
  t295 = extract<63:56>(v2054)
  t296 = extract<55:48>(v2054)
  t297 = extract<47:40>(v2054)
  t298 = extract<39:32>(v2054)
  t299 = extract<31:24>(v2054)
  t300 = extract<23:16>(v2054)
  t301 = extract<15:8>(v2054)
  t302 = extract<63:56>(v2058)
  t303 = extract<55:48>(v2058)
  t304 = extract<47:40>(v2058)
  t305 = extract<39:32>(v2058)
  t306 = extract<31:24>(v2058)
  t307 = extract<23:16>(v2058)
  t308 = extract<15:8>(v2058)
  t309 = extract<63:56>(v2056)
  t310 = extract<55:48>(v2056)
  t311 = extract<47:40>(v2056)
  t312 = extract<39:32>(v2056)
  t313 = extract<31:24>(v2056)
  t314 = extract<23:16>(v2056)
  t315 = extract<15:8>(v2056)
  t316 = extract<63:56>(v2051)
  t317 = extract<55:48>(v2051)
  t318 = extract<47:40>(v2051)
  t319 = extract<39:32>(v2051)
  t320 = extract<31:24>(v2051)
  t321 = extract<23:16>(v2051)
  t322 = extract<15:8>(v2051)
  t323 = extract<63:56>(v2053)
  t324 = extract<55:48>(v2053)
  t325 = extract<47:40>(v2053)
  t326 = extract<39:32>(v2053)
  t327 = extract<31:24>(v2053)
  t328 = extract<23:16>(v2053)
  t329 = extract<15:8>(v2053)
  t330 = extract<63:56>(v2055)
  t331 = extract<55:48>(v2055)
  t332 = extract<47:40>(v2055)
  t333 = extract<39:32>(v2055)
  t334 = extract<31:24>(v2055)
  t335 = extract<23:16>(v2055)
  t336 = extract<15:8>(v2055)
  t337 = extract<63:56>(v2057)
  t338 = extract<55:48>(v2057)
  t339 = extract<47:40>(v2057)
  t340 = extract<39:32>(v2057)
  t341 = extract<31:24>(v2057)
  t342 = extract<23:16>(v2057)
  t343 = extract<15:8>(v2057)
  t344 = extract<63:56>(v2403)
  t345 = extract<55:48>(v2403)
  t346 = extract<47:40>(v2403)
  t347 = extract<39:32>(v2403)
  t348 = extract<31:24>(v2403)
  t349 = extract<23:16>(v2403)
  t350 = extract<15:8>(v2403)
  t351 = extract<63:56>(v2059)
  t352 = extract<55:48>(v2059)
  t353 = extract<47:40>(v2059)
  t354 = extract<39:32>(v2059)
  t355 = extract<31:24>(v2059)
  t356 = extract<23:16>(v2059)
  t357 = extract<15:8>(v2059)
  t358 = extract<63:56>(v2049)
  t359 = extract<55:48>(v2049)
  t360 = extract<47:40>(v2049)
  t361 = extract<39:32>(v2049)
  t362 = extract<31:24>(v2049)
  t363 = extract<23:16>(v2049)
  t364 = extract<15:8>(v2049)
  t365 = extract<63:56>(v2805)
  t366 = extract<55:48>(v2805)
  t367 = extract<47:40>(v2805)
  t368 = extract<39:32>(v2805)
  t369 = extract<31:24>(v2805)
  t370 = extract<23:16>(v2805)
  t371 = extract<15:8>(v2805)
  t372 = extract<63:56>(v2818)
  t373 = extract<55:48>(v2818)
  t374 = extract<47:40>(v2818)
  t375 = extract<39:32>(v2818)
  t376 = extract<31:24>(v2818)
  t377 = extract<23:16>(v2818)
  t378 = extract<15:8>(v2818)
  t379 = extract<63:56>(v2877)
  t380 = extract<55:48>(v2877)
  t381 = extract<47:40>(v2877)
  t382 = extract<39:32>(v2877)
  t383 = extract<31:24>(v2877)
  t384 = extract<23:16>(v2877)
  t385 = extract<15:8>(v2877)
  t386 = extract<63:56>(v2949)
  t387 = extract<55:48>(v2949)
  t388 = extract<47:40>(v2949)
  t389 = extract<39:32>(v2949)
  t390 = extract<31:24>(v2949)
  t391 = extract<23:16>(v2949)
  t392 = extract<15:8>(v2949)
  t393 = extract<63:56>(v2964)
  t394 = extract<55:48>(v2964)
  t395 = extract<47:40>(v2964)
  t396 = extract<39:32>(v2964)
  t397 = extract<31:24>(v2964)
  t398 = extract<23:16>(v2964)
  t399 = extract<15:8>(v2964)
  t400 = extract<63:56>(v3005)
  t401 = extract<55:48>(v3005)
  t402 = extract<47:40>(v3005)
  t403 = extract<39:32>(v3005)
  t404 = extract<31:24>(v3005)
  t405 = extract<23:16>(v3005)
  t406 = extract<15:8>(v3005)
  t407 = extract<63:56>(v3018)
  t408 = extract<55:48>(v3018)
  t409 = extract<47:40>(v3018)
  t410 = extract<39:32>(v3018)
  t411 = extract<31:24>(v3018)
  t412 = extract<23:16>(v3018)
  t413 = extract<15:8>(v3018)
  t414 = extract<63:56>(v2831)
  t415 = extract<55:48>(v2831)
  t416 = extract<47:40>(v2831)
  t417 = extract<39:32>(v2831)
  t418 = extract<31:24>(v2831)
  t419 = extract<23:16>(v2831)
  t420 = extract<15:8>(v2831)
  t421 = extract<63:56>(v2990)
  t422 = extract<55:48>(v2990)
  t423 = extract<47:40>(v2990)
  t424 = extract<39:32>(v2990)
  t425 = extract<31:24>(v2990)
  t426 = extract<23:16>(v2990)
  t427 = extract<15:8>(v2990)
  t428 = extract<31:0>(v4265)
  t429 = (v4267 & 0x1ffffff)
  t430 = extract<31:0>((0x1c + v4265))
  t431 = (v4278 & 0x1ffffff)
  t432 = extract<31:0>(v4293)
  t433 = (v4300 & 0x1ffffff)
  t434 = (v4281 - v4270)
  t435 = (extract<31:0>(v4293) + zext<?>(v4313))
  t436 = (0x1ffffff & v4319)
  t437 = (v4328 - v4303)
  t438 = (extract<15:0>(v4352) + zext<?>(v4361))
  t439 = zext<?>(v4382)
  t440 = concat(v3174, v3175, v3249, v3250)
  t441 = (v4432 & extract<31:0>(v4428))
  t442 = extract<31:0>((v4433 + v4428))
  t443 = (v4445 - v4437)
  t444 = (v4452 - v4437)
  t445 = (v4432 & 0x7ff)
  t446 = (v4445 & 0x7ff)
  t447 = (v4461 & 0x7ff)
  t448 = (v4432 >> 0xb)
  t449 = (v4500 & 0x7ff)
  t450 = extract<31:0>(v4448)
  t451 = extract<63:56>(v4448)
  t452 = extract<55:48>(v4448)
  t453 = extract<47:40>(v4448)
  t454 = extract<39:32>(v4448)
  t455 = extract<31:24>(v4448)
  t456 = extract<23:16>(v4448)
  t457 = extract<15:8>(v4448)
  t458 = (v4518 >> 0xb)
  t459 = (v4500 + v4534)
  t460 = (v4437 >> 0xa)
  t461 = (extract<15:0>(v4474) - extract<15:0>(v4482))
  t462 = (extract<15:0>(v4490) - extract<15:0>(v4482))
  t463 = (v4542 + extract<31:0>(v4576))
  t464 = (v4595 & 0x7ff)
  t465 = (v4595 - v4553)
  t466 = (v4614 - extract<31:0>(v4593))
  t467 = (0x7ff & v4623)
  t468 = (v4623 << 0xb)
  t469 = (v4640 | v4490)
  t470 = (v4432 >> 0x16)
  t471 = extract<31:0>(v4521)
  t472 = (v4666 >> 0x16)
  t473 = (v4437 >> 0x15)
  t474 = (extract<15:0>(v4510) - extract<15:0>(v4606))
  t475 = (v4534 + extract<31:0>(v4576))
  t476 = (v4702 & 0x7ff)
  t477 = (extract<31:0>(v4725) & extract<31:0>(v4576))
  t478 = (v4727 | extract<31:0>(v4700))
  t479 = (extract<15:0>(v4632) - extract<15:0>(v4606))
  t480 = (v4553 + extract<31:0>(v4593))
  t481 = -(v4760)
  t482 = (v4769 & 0x7ff)
  t483 = (extract<31:0>(v4792) & extract<31:0>(v4593))
  t484 = (v4794 | extract<31:0>(v4758))
  t485 = (v4802 + v4677)
  t486 = (v4669 + v4658)
  t487 = (v4819 + v4735)
  t488 = (v4828 - v4810)
  t489 = (v4837 << 0x16)
  t490 = (v4648 & 0x3fffff)
  t491 = (v4854 | v4846)
  t492 = extract<31:24>(v4862)
  t493 = extract<23:16>(v4862)
  t494 = extract<15:8>(v4862)
  t495 = (v5553 - v5560)
  t496 = (0x1 & ((v5489 == 1) ? 0x1 : 0x0))
  t497 = zext<?>(v5574)
  t498 = (extract<31:0>(v5572) & v5575)
  t499 = extract<63:56>(v5579)
  t500 = extract<55:48>(v5579)
  t501 = extract<47:40>(v5579)
  t502 = extract<39:32>(v5579)
  t503 = extract<31:24>(v5578)
  t504 = extract<23:16>(v5578)
  t505 = extract<15:8>(v5578)
  t506 = extract<63:56>(v6087)
  t507 = extract<55:48>(v6087)
  t508 = extract<47:40>(v6087)
  t509 = extract<39:32>(v6087)
  t510 = extract<31:24>(v6087)
  t511 = extract<23:16>(v6087)
  t512 = extract<15:8>(v6087)
  t513 = extract<63:56>(v5731)
  t514 = extract<55:48>(v5731)
  t515 = extract<47:40>(v5731)
  t516 = extract<39:32>(v5731)
  t517 = extract<31:24>(v5731)
  t518 = extract<23:16>(v5731)
  t519 = extract<15:8>(v5731)
  t520 = (v6465 - v6472)
  t521 = extract<63:56>(v6564)
  t522 = extract<55:48>(v6564)
  t523 = extract<47:40>(v6564)
  t524 = extract<39:32>(v6564)
  t525 = extract<31:24>(v6564)
  t526 = extract<23:16>(v6564)
  t527 = extract<15:8>(v6564)
  t528 = extract<63:56>(v6656)
  t529 = extract<55:48>(v6656)
  t530 = extract<47:40>(v6656)
  t531 = extract<39:32>(v6656)
  t532 = extract<31:24>(v6656)
  t533 = extract<23:16>(v6656)
  t534 = extract<15:8>(v6656)
  t535 = extract<63:56>(v6737)
  t536 = extract<55:48>(v6737)
  t537 = extract<47:40>(v6737)
  t538 = extract<39:32>(v6737)
  t539 = extract<31:24>(v6737)
  t540 = extract<23:16>(v6737)
  t541 = extract<15:8>(v6737)
  t542 = extract<63:56>(v6768)
  t543 = extract<55:48>(v6768)
  t544 = extract<47:40>(v6768)
  t545 = extract<39:32>(v6768)
  t546 = extract<31:24>(v6768)
  t547 = extract<23:16>(v6768)
  t548 = extract<15:8>(v6768)
  t549 = extract<63:56>(v6793)
  t550 = extract<55:48>(v6793)
  t551 = extract<47:40>(v6793)
  t552 = extract<39:32>(v6793)
  t553 = extract<31:24>(v6793)
  t554 = extract<23:16>(v6793)
  t555 = extract<15:8>(v6793)
  t556 = extract<63:56>(v6895)
  t557 = extract<55:48>(v6895)
  t558 = extract<47:40>(v6895)
  t559 = extract<39:32>(v6895)
  t560 = extract<31:24>(v6895)
  t561 = extract<23:16>(v6895)
  t562 = extract<15:8>(v6895)
  t563 = extract<63:56>(v6985)
  t564 = extract<55:48>(v6985)
  t565 = extract<47:40>(v6985)
  t566 = extract<39:32>(v6985)
  t567 = extract<31:24>(v6985)
  t568 = extract<23:16>(v6985)
  t569 = extract<15:8>(v6985)
  t570 = extract<63:56>(v7224)
  t571 = extract<55:48>(v7224)
  t572 = extract<47:40>(v7224)
  t573 = extract<39:32>(v7224)
  t574 = extract<31:24>(v7224)
  t575 = extract<23:16>(v7224)
  t576 = extract<15:8>(v7224)
  t577 = extract<63:56>(v7357)
  t578 = extract<55:48>(v7357)
  t579 = extract<47:40>(v7357)
  t580 = extract<39:32>(v7357)
  t581 = extract<31:24>(v7357)
  t582 = extract<23:16>(v7357)
  t583 = extract<15:8>(v7357)
  t584 = extract<63:56>(v7437)
  t585 = extract<55:48>(v7437)
  t586 = extract<47:40>(v7437)
  t587 = extract<39:32>(v7437)
  t588 = extract<31:24>(v7437)
  t589 = extract<23:16>(v7437)
  t590 = extract<15:8>(v7437)
  t591 = extract<63:56>(v7705)
  t592 = extract<55:48>(v7705)
  t593 = extract<47:40>(v7705)
  t594 = extract<39:32>(v7705)
  t595 = extract<31:24>(v7705)
  t596 = extract<23:16>(v7705)
  t597 = extract<15:8>(v7705)
  t598 = extract<63:56>(v7701)
  t599 = extract<55:48>(v7701)
  t600 = extract<47:40>(v7701)
  t601 = extract<39:32>(v7701)
  t602 = extract<31:24>(v7701)
  t603 = extract<23:16>(v7701)
  t604 = extract<15:8>(v7701)
  t605 = extract<63:56>(v7763)
  t606 = extract<55:48>(v7763)
  t607 = extract<47:40>(v7763)
  t608 = extract<39:32>(v7763)
  t609 = extract<31:24>(v7763)
  t610 = extract<23:16>(v7763)
  t611 = extract<15:8>(v7763)
  t612 = extract<63:56>(v7798)
  t613 = extract<55:48>(v7798)
  t614 = extract<47:40>(v7798)
  t615 = extract<39:32>(v7798)
  t616 = extract<31:24>(v7798)
  t617 = extract<23:16>(v7798)
  t618 = extract<15:8>(v7798)
  t619 = extract<63:56>(v7952)
  t620 = extract<55:48>(v7952)
  t621 = extract<47:40>(v7952)
  t622 = extract<39:32>(v7952)
  t623 = extract<31:24>(v7952)
  t624 = extract<23:16>(v7952)
  t625 = extract<15:8>(v7952)
  t626 = extract<63:56>(v8142)
  t627 = extract<55:48>(v8142)
  t628 = extract<47:40>(v8142)
  t629 = extract<39:32>(v8142)
  t630 = extract<31:24>(v8142)
  t631 = extract<23:16>(v8142)
  t632 = extract<15:8>(v8142)
  t633 = extract<63:56>(v8174)
  t634 = extract<55:48>(v8174)
  t635 = extract<47:40>(v8174)
  t636 = extract<39:32>(v8174)
  t637 = extract<31:24>(v8174)
  t638 = extract<23:16>(v8174)
  t639 = extract<15:8>(v8174)
  t640 = extract<7:0>(v8363)
  t641 = (0x2 * extract<7:0>(v8363))
  t642 = (0x3 * extract<7:0>(v8363))
  t643 = (0x4 * extract<7:0>(v8363))
  t644 = (0x5 * extract<7:0>(v8363))
  t645 = (0x6 * extract<7:0>(v8363))
  t646 = (0x7 * extract<7:0>(v8363))
  t647 = (0x8 * extract<7:0>(v8363))
  t648 = (0x9 * extract<7:0>(v8363))
  t649 = (0xa * extract<7:0>(v8363))
  t650 = (0xb * extract<7:0>(v8363))
  t651 = (0xc * extract<7:0>(v8363))
  t652 = (0xd * extract<7:0>(v8363))
  t653 = (0xe * extract<7:0>(v8363))
  t654 = (0xf * extract<7:0>(v8363))
  t655 = (0x10 * extract<7:0>(v8363))
  t656 = (0x11 * extract<7:0>(v8363))
  t657 = (0x12 * extract<7:0>(v8363))
  t658 = (0x13 * extract<7:0>(v8363))
  t659 = (0x14 * extract<7:0>(v8363))
  t660 = (0x15 * extract<7:0>(v8363))
  t661 = (0x16 * extract<7:0>(v8363))
  t662 = (0x17 * extract<7:0>(v8363))
  t663 = (0x18 * extract<7:0>(v8363))
  t664 = (0x19 * extract<7:0>(v8363))
  t665 = (0x1a * extract<7:0>(v8363))
  t666 = (0x1b * extract<7:0>(v8363))
  t667 = (0x1c * extract<7:0>(v8363))
  t668 = (0x1d * extract<7:0>(v8363))
  t669 = (0x1e * extract<7:0>(v8363))
  t670 = (0x1f * extract<7:0>(v8363))
  t671 = (0x20 * extract<7:0>(v8363))
  t672 = (0x21 * extract<7:0>(v8363))
  t673 = (0x22 * extract<7:0>(v8363))
  t674 = (0x23 * extract<7:0>(v8363))
  t675 = (0x24 * extract<7:0>(v8363))
  t676 = (0x25 * extract<7:0>(v8363))
  t677 = (0x26 * extract<7:0>(v8363))
  t678 = (0x27 * extract<7:0>(v8363))
  t679 = (0x28 * extract<7:0>(v8363))
  t680 = (0x29 * extract<7:0>(v8363))
  t681 = (0x2a * extract<7:0>(v8363))
  t682 = (0x2b * extract<7:0>(v8363))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414f83ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400ece2a: mov rbp, rsp
    rbp = v2770;

    // 0x1400ece34: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1400ece3f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1400ece4b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1400ece54: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1400ece59: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1400ece92: mov r14, r8
    r14 = v2873;

    // 0x1400ece95: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1400ecea4: add rdx, qword ptr [r12 + 0x100]
    rdx = t1;

    // 0x1400eceb3: mov rsi, rdi
    rsi = v2898;

    // 0x1400eceb6: mov r9, rdi
    r9 = v2898;

    // 0x1400eceb9: sub rsi, rdx
    rsi = t2;

    // 0x1400ecec6: add r8, rsi
    r8 = t3;

    // 0x1400ecec9: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1400eced1: imul r8, r14
    r8 = v2914;

    // 0x1400eced5: add r8, rdx
    r8 = t4;

    // 0x1400eced8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1400ecee7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1400ecef6: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1400ecefe: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1400ecf19: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1400ecf30: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1400ecf3f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1400ecf6e: mov rsi, r9
    rsi = v2902;

    // 0x1400ecf74: mov r9, rsi
    r9 = v3057;

    // 0x1400ecf87: imul r10, r14
    r10 = v3077;

    // 0x1400ecfac: mov r8, rsi
    r8 = v3057;

    // 0x1400ecfbf: imul r9, r14
    r9 = v3139;

    // 0x1400ecfe4: mov rdx, rsi
    rdx = v3057;

    // 0x1400ecff7: imul r8, r14
    r8 = v3201;

    // 0x1400ed02c: mov rax, rsi
    rax = v3057;

    // 0x1400ed056: mov r9, r8
    r9 = v3299;

    // 0x1400ed067: add r10, rax
    r10 = v3327;

    // 0x1400ed088: mov r8, r11
    r8 = v2833;

    // 0x1400ed09b: imul rdx, r14
    rdx = v3384;

    // 0x1400ed0e2: sub rsi, rcx
    rsi = v3476;

    // 0x1400ed0f5: add rdx, rcx
    rdx = v3502;

    // 0x1400ed0fc: add rdx, rax
    rdx = v3510;

    // 0x1400ed12d: mov r8, rcx
    r8 = v3569;

    // 0x1400ed135: mov rax, rbx
    rax = v2962;

    // 0x1400ed13c: mov rcx, rbx
    rcx = v2962;

    // 0x1400ed150: mov rdi, r15
    rdi = v3617;

    // 0x1400ed15e: mov rsi, r10
    rsi = v3630;

    // 0x1400ed173: add rsi, r12
    rsi = v3654;

    // 0x1400ed176: mov r13, rsi
    r13 = v3658;

    // 0x1400ed179: add rsi, rdi
    rsi = v3623;

    // 0x1400ed17c: imul r8, r14
    r8 = v3577;

    // 0x1400ed1dd: mov rax, qword ptr [rbp - 0x50]
    rax = v2962;

    // 0x1400ed1f7: mov rcx, rdi
    rcx = v3700;

    // 0x1400ed291: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3335;

    // 0x1400ed2ee: add rcx, rsi
    rcx = v4232;

    // 0x1400ed2ff: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2949;

    // 0x1400ed306: mov ecx, esi
    rcx = t5;

    // 0x1400ed308: and ecx, ebx
    rcx = t6;

    // 0x1400ed30a: lea r8d, [rsi + 0x1c]
    r8 = t7;

    // 0x1400ed30e: and r8d, ebx
    r8 = t8;

    // 0x1400ed311: mov rdx, rsi
    rdx = v4265;

    // 0x1400ed314: mov rdi, rsi
    rdi = v4265;

    // 0x1400ed317: shr rdx, 0x19
    rdx = t9;

    // 0x1400ed31b: mov esi, edx
    rsi = t10;

    // 0x1400ed31d: and esi, ebx
    rsi = t11;

    // 0x1400ed322: adc edx, 0
    rdx = t12;

    // 0x1400ed325: and ebx, edx
    rbx = t13;

    // 0x1400ed327: shl rdx, 0x19
    rdx = t14;

    // 0x1400ed32b: or r8, rdx
    r8 = t15;

    // 0x1400ed32e: mov rcx, rdi
    rcx = v4291;

    // 0x1400ed331: shr rcx, 0x32
    rcx = t16;

    // 0x1400ed337: adc cx, 0
    rcx = t17;

    // 0x1400ed33b: and r8, rax
    r8 = t18;

    // 0x1400ed33e: movzx eax, cx
    rax = t19;

    // 0x1400ed341: shl rax, 0x32
    rax = t20;

    // 0x1400ed34c: sub r8, rdx
    r8 = t21;

    // 0x1400ed34f: add r8, rax
    r8 = t22;

    // 0x1400ed365: imul rcx, qword ptr [rbp - 0x60]
    rcx = t23;

    // 0x1400ed36a: mov r10d, dword ptr [r8 + rdx]
    r10 = t24;

    // 0x1400ed36e: mov eax, r10d
    rax = t24;

    // 0x1400ed371: and eax, ecx
    rax = t25;

    // 0x1400ed373: lea r8d, [r10 + rcx]
    r8 = t26;

    // 0x1400ed377: mov rsi, rcx
    rsi = v4428;

    // 0x1400ed37a: mov r14d, r8d
    r14 = t26;

    // 0x1400ed37d: sub r8d, eax
    r8 = t27;

    // 0x1400ed380: sub r8d, eax
    r8 = t28;

    // 0x1400ed388: mov ebx, r10d
    rbx = t24;

    // 0x1400ed38b: and ebx, ecx
    rbx = t29;

    // 0x1400ed38d: and r14d, ecx
    r14 = t30;

    // 0x1400ed390: and r8d, ecx
    r8 = t31;

    // 0x1400ed393: mov edx, r10d
    rdx = t24;

    // 0x1400ed396: shr edx, 0xb
    rdx = t32;

    // 0x1400ed399: mov r15d, edx
    r15 = t32;

    // 0x1400ed39c: and r15d, ecx
    r15 = t33;

    // 0x1400ed39f: mov r9d, esi
    r9 = t34;

    // 0x1400ed3a2: mov rdi, rsi
    rdi = v4448;

    // 0x1400ed3ac: shr r9d, 0xb
    r9 = t35;

    // 0x1400ed3b0: add edx, r9d
    rdx = t36;

    // 0x1400ed3b3: mov esi, eax
    rsi = t25;

    // 0x1400ed3b5: shr esi, 0xa
    rsi = t37;

    // 0x1400ed3bf: seta r11b
    r11 = t38;

    // 0x1400ed3c9: seta bl
    rbx = t39;

    // 0x1400ed3cc: add edx, r11d
    rdx = t40;

    // 0x1400ed3cf: mov r12d, edx
    r12 = t40;

    // 0x1400ed3d2: and r12d, ecx
    r12 = t41;

    // 0x1400ed3d5: sub edx, esi
    rdx = t42;

    // 0x1400ed3d7: sub edx, ebx
    rdx = t43;

    // 0x1400ed3d9: and ecx, edx
    rcx = t44;

    // 0x1400ed3db: shl edx, 0xb
    rdx = t45;

    // 0x1400ed3de: or edx, r8d
    rdx = t46;

    // 0x1400ed3e1: mov r14d, r10d
    r14 = t24;

    // 0x1400ed3e4: shr r14d, 0x16
    r14 = t47;

    // 0x1400ed3e8: mov r8d, edi
    r8 = t48;

    // 0x1400ed3eb: shr r8d, 0x16
    r8 = t49;

    // 0x1400ed3ef: shr eax, 0x15
    rax = t50;

    // 0x1400ed3f9: seta r13b
    r13 = t51;

    // 0x1400ed3fd: add r9d, r11d
    r9 = t52;

    // 0x1400ed40a: sete r15b
    r15 = t53;

    // 0x1400ed40e: and r15d, r11d
    r15 = t54;

    // 0x1400ed411: or r15d, r13d
    r15 = t55;

    // 0x1400ed41b: seta r9b
    r9 = t56;

    // 0x1400ed41f: add esi, ebx
    rsi = t57;

    // 0x1400ed421: neg esi
    rsi = t58;

    // 0x1400ed42b: sete cl
    rcx = t59;

    // 0x1400ed42e: and ecx, ebx
    rcx = t60;

    // 0x1400ed430: or ecx, r9d
    rcx = t61;

    // 0x1400ed433: add ecx, eax
    rcx = t62;

    // 0x1400ed435: add r8d, r14d
    r8 = t63;

    // 0x1400ed438: add r8d, r15d
    r8 = t64;

    // 0x1400ed43b: sub r8d, ecx
    r8 = t65;

    // 0x1400ed43e: shl r8d, 0x16
    r8 = t66;

    // 0x1400ed442: and edx, 0x3fffff
    rdx = t67;

    // 0x1400ed448: or edx, r8d
    rdx = t68;

    // 0x1400ed458: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3033;

    // 0x1400ed45c: mov r8, rsi
    r8 = v4879;

    // 0x1400ed45f: xor r8, rax
    r8 = v4877;

    // 0x1400ed466: mov rcx, r8
    rcx = v4890;

    // 0x1400ed46d: mov rdi, r8
    rdi = v4890;

    // 0x1400ed481: mov r11, rsi
    r11 = v4879;

    // 0x1400ed484: mov rdx, rsi
    rdx = v4879;

    // 0x1400ed487: xor r11, r9
    r11 = v4919;

    // 0x1400ed48e: mov rcx, r11
    rcx = v4932;

    // 0x1400ed495: mov rsi, r11
    rsi = v4932;

    // 0x1400ed4b7: mov r9, rdx
    r9 = v4923;

    // 0x1400ed4ba: xor r9, r8
    r9 = v4983;

    // 0x1400ed4c1: mov rcx, r9
    rcx = v4994;

    // 0x1400ed4c8: mov rax, r9
    rax = v4994;

    // 0x1400ed4e6: mov r9, rdx
    r9 = v4923;

    // 0x1400ed4e9: xor r9, r8
    r9 = v5041;

    // 0x1400ed4f0: mov rcx, r9
    rcx = v5052;

    // 0x1400ed4f7: mov r11, r9
    r11 = v5052;

    // 0x1400ed54b: mov r9, rdx
    r9 = v4923;

    // 0x1400ed54e: xor r9, r8
    r9 = v5161;

    // 0x1400ed555: mov rcx, r9
    rcx = v5172;

    // 0x1400ed55c: mov r11, r9
    r11 = v5172;

    // 0x1400ed587: mov r15, rcx
    r15 = v5233;

    // 0x1400ed59b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3005;

    // 0x1400ed5a2: mov r9, rdi
    r9 = v5255;

    // 0x1400ed5a5: xor r9, r8
    r9 = t69;

    // 0x1400ed5a8: imul r9, r8
    r9 = t70;

    // 0x1400ed5ac: mov rcx, r9
    rcx = v5266;

    // 0x1400ed5af: shr rcx, 0x3c
    rcx = t71;

    // 0x1400ed5b3: mov rsi, r9
    rsi = v5266;

    // 0x1400ed5b6: shr rsi, 0x20
    rsi = t72;

    // 0x1400ed5ba: shr rsi, cl
    rsi = t73;

    // 0x1400ed5c7: mov rbx, rdi
    rbx = v5255;

    // 0x1400ed5ca: xor rbx, r11
    rbx = t74;

    // 0x1400ed5cd: imul rbx, r11
    rbx = t75;

    // 0x1400ed5d1: mov rcx, rbx
    rcx = v5306;

    // 0x1400ed5d4: shr rcx, 0x3c
    rcx = t76;

    // 0x1400ed5d8: mov r14, rbx
    r14 = v5306;

    // 0x1400ed5db: shr r14, 0x20
    r14 = t77;

    // 0x1400ed5df: shr r14, cl
    r14 = t78;

    // 0x1400ed5e2: xor rsi, r9
    rsi = t79;

    // 0x1400ed5e5: imul rsi, r8
    rsi = t80;

    // 0x1400ed5e9: xor r14, rbx
    r14 = t81;

    // 0x1400ed5ec: imul r14, r11
    r14 = t82;

    // 0x1400ed5f0: xor r14, rsi
    r14 = t83;

    // 0x1400ed5fd: xor r9, r14
    r9 = t84;

    // 0x1400ed60a: mov rdx, rdi
    rdx = v5255;

    // 0x1400ed60d: mov r11, rdi
    r11 = v5255;

    // 0x1400ed610: xor r11, r8
    r11 = t85;

    // 0x1400ed613: imul r11, r8
    r11 = t86;

    // 0x1400ed617: mov rcx, r11
    rcx = v5386;

    // 0x1400ed61a: shr rcx, 0x3c
    rcx = t87;

    // 0x1400ed61e: mov rbx, r11
    rbx = v5386;

    // 0x1400ed621: shr rbx, 0x20
    rbx = t88;

    // 0x1400ed625: shr rbx, cl
    rbx = t89;

    // 0x1400ed628: xor rbx, r11
    rbx = t90;

    // 0x1400ed62b: imul rbx, r8
    rbx = t91;

    // 0x1400ed62f: xor rbx, rsi
    rbx = t92;

    // 0x1400ed63c: xor rcx, rbx
    rcx = t93;

    // 0x1400ed643: mov r15, qword ptr [rbp - 0x38]
    r15 = v3372;

    // 0x1400ed64a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2875;

    // 0x1400ed662: sub r8, rax
    r8 = v5470;

    // 0x1400ed665: imul r8, rdi
    r8 = v5472;

    // 0x1400ed669: or rcx, r9
    rcx = t94;

    // 0x1400ed66c: sete bl
    rbx = t95;

    // 0x1400ed679: mov r11, rdx
    r11 = v5375;

    // 0x1400ed67c: xor r11, r9
    r11 = t96;

    // 0x1400ed67f: imul r11, r9
    r11 = t97;

    // 0x1400ed683: mov rcx, r11
    rcx = v5504;

    // 0x1400ed686: shr rcx, 0x3c
    rcx = t98;

    // 0x1400ed68a: mov r14, r11
    r14 = v5504;

    // 0x1400ed68d: shr r14, 0x20
    r14 = t99;

    // 0x1400ed691: shr r14, cl
    r14 = t100;

    // 0x1400ed694: xor r14, r11
    r14 = t101;

    // 0x1400ed697: imul r14, r9
    r14 = t102;

    // 0x1400ed69b: mov rdi, r12
    rdi = v5450;

    // 0x1400ed69e: and dil, bl
    rdi = t103;

    // 0x1400ed6a1: xor r14, rsi
    r14 = t104;

    // 0x1400ed6b7: sete r9b
    r9 = t105;

    // 0x1400ed6bb: movzx ecx, dil
    rcx = t106;

    // 0x1400ed6bf: and r9d, ecx
    r9 = t107;

    // 0x1400ed6c2: mov rdi, r9
    rdi = v5579;

    // 0x1400ed6d3: mov r11, rdx
    r11 = v5375;

    // 0x1400ed6d6: xor r11, r9
    r11 = t108;

    // 0x1400ed6d9: imul r11, r9
    r11 = t109;

    // 0x1400ed6dd: mov rcx, r11
    rcx = v5610;

    // 0x1400ed6e0: shr rcx, 0x3c
    rcx = t110;

    // 0x1400ed6e4: mov rbx, r11
    rbx = v5610;

    // 0x1400ed6e7: shr rbx, 0x20
    rbx = t111;

    // 0x1400ed6eb: shr rbx, cl
    rbx = t112;

    // 0x1400ed6ee: xor rbx, r11
    rbx = t113;

    // 0x1400ed6f1: imul rbx, r9
    rbx = t114;

    // 0x1400ed6f5: xor rbx, rsi
    rbx = t115;

    // 0x1400ed6f8: add r8, rax
    r8 = v5480;

    // 0x1400ed6fb: sub rbx, r8
    rbx = t116;

    // 0x1400ed708: add rax, rbx
    rax = t117;

    // 0x1400ed70b: imul rax, rdi
    rax = t118;

    // 0x1400ed70f: mov r12, rax
    r12 = v5683;

    // 0x1400ed71c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2877;

    // 0x1400ed723: mov r11, rdi
    r11 = v5691;

    // 0x1400ed726: xor r11, rax
    r11 = t119;

    // 0x1400ed729: imul r11, rax
    r11 = t120;

    // 0x1400ed72d: mov rcx, r11
    rcx = v5702;

    // 0x1400ed730: shr rcx, 0x3c
    rcx = t121;

    // 0x1400ed734: mov r9, r11
    r9 = v5702;

    // 0x1400ed737: shr r9, 0x20
    r9 = t122;

    // 0x1400ed73b: shr r9, cl
    r9 = t123;

    // 0x1400ed73e: add r12, r8
    r12 = t124;

    // 0x1400ed741: xor r9, r11
    r9 = t125;

    // 0x1400ed744: imul r9, rax
    r9 = t126;

    // 0x1400ed752: mov r8, rdi
    r8 = v5691;

    // 0x1400ed755: xor r8, rax
    r8 = t127;

    // 0x1400ed758: imul r8, rax
    r8 = t128;

    // 0x1400ed75c: mov rcx, r8
    rcx = v5761;

    // 0x1400ed75f: shr rcx, 0x3c
    rcx = t129;

    // 0x1400ed763: mov r11, r8
    r11 = v5761;

    // 0x1400ed766: shr r11, 0x20
    r11 = t130;

    // 0x1400ed76a: shr r11, cl
    r11 = t131;

    // 0x1400ed76d: xor r11, r8
    r11 = t132;

    // 0x1400ed770: imul r11, rax
    r11 = t133;

    // 0x1400ed774: xor r11, r9
    r11 = t134;

    // 0x1400ed781: xor rax, r11
    rax = t135;

    // 0x1400ed78e: mov rbx, rdi
    rbx = v5691;

    // 0x1400ed791: xor rbx, r11
    rbx = t136;

    // 0x1400ed794: imul rbx, r11
    rbx = t137;

    // 0x1400ed798: mov rcx, rbx
    rcx = v5828;

    // 0x1400ed79b: shr rcx, 0x3c
    rcx = t138;

    // 0x1400ed79f: mov r8, rbx
    r8 = v5828;

    // 0x1400ed7a2: shr r8, 0x20
    r8 = t139;

    // 0x1400ed7a6: shr r8, cl
    r8 = t140;

    // 0x1400ed7a9: xor r8, rbx
    r8 = t141;

    // 0x1400ed7ac: imul r8, r11
    r8 = t142;

    // 0x1400ed7b0: xor r8, r9
    r8 = t143;

    // 0x1400ed7bd: mov rbx, rdi
    rbx = v5691;

    // 0x1400ed7c0: mov rsi, rdi
    rsi = v5691;

    // 0x1400ed7c3: xor rbx, r11
    rbx = t144;

    // 0x1400ed7c6: imul rbx, r11
    rbx = t145;

    // 0x1400ed7ca: mov rcx, rbx
    rcx = v5888;

    // 0x1400ed7cd: shr rcx, 0x3c
    rcx = t146;

    // 0x1400ed7d1: mov r14, rbx
    r14 = v5888;

    // 0x1400ed7d4: shr r14, 0x20
    r14 = t147;

    // 0x1400ed7d8: shr r14, cl
    r14 = t148;

    // 0x1400ed7e5: xor rcx, r8
    rcx = t149;

    // 0x1400ed7e8: or rcx, rax
    rcx = t150;

    // 0x1400ed7eb: xor r14, rbx
    r14 = t151;

    // 0x1400ed7ee: imul r14, r11
    r14 = t152;

    // 0x1400ed7f2: xor r14, r9
    r14 = t153;

    // 0x1400ed7ff: xor r8, r14
    r8 = t154;

    // 0x1400ed802: mov rdi, r15
    rdi = v5446;

    // 0x1400ed807: mov rax, qword ptr [rbp - 8]
    rax = v3299;

    // 0x1400ed817: sub rdx, r12
    rdx = t155;

    // 0x1400ed829: or r8, rcx
    r8 = t156;

    // 0x1400ed82c: sete r11b
    r11 = t157;

    // 0x1400ed830: mov r8, r11
    r8 = v6014;

    // 0x1400ed83d: mov rbx, rsi
    rbx = v5879;

    // 0x1400ed840: xor rbx, r11
    rbx = t158;

    // 0x1400ed843: imul rbx, r11
    rbx = t159;

    // 0x1400ed847: mov rcx, rbx
    rcx = v6029;

    // 0x1400ed84a: shr rcx, 0x3c
    rcx = t160;

    // 0x1400ed84e: mov rsi, rbx
    rsi = v6029;

    // 0x1400ed851: shr rsi, 0x20
    rsi = t161;

    // 0x1400ed855: shr rsi, cl
    rsi = t162;

    // 0x1400ed85f: xor rsi, rbx
    rsi = t163;

    // 0x1400ed862: imul rsi, r11
    rsi = t164;

    // 0x1400ed866: xor rsi, r9
    rsi = t165;

    // 0x1400ed86d: mov r11, rsi
    r11 = v6087;

    // 0x1400ed870: sub r11, r12
    r11 = t166;

    // 0x1400ed873: mov r14, r12
    r14 = v5731;

    // 0x1400ed87a: sub r11, rdx
    r11 = v6107;

    // 0x1400ed887: mov rsi, r10
    rsi = v4433;

    // 0x1400ed88a: mov r12, r10
    r12 = v4433;

    // 0x1400ed88d: xor r12, rbx
    r12 = t167;

    // 0x1400ed890: imul r12, rbx
    r12 = t168;

    // 0x1400ed894: mov rcx, r12
    rcx = v6149;

    // 0x1400ed897: shr rcx, 0x3c
    rcx = t169;

    // 0x1400ed89b: mov r15, r12
    r15 = v6149;

    // 0x1400ed89e: shr r15, 0x20
    r15 = t170;

    // 0x1400ed8a2: shr r15, cl
    r15 = t171;

    // 0x1400ed8af: add r9, r11
    r9 = t172;

    // 0x1400ed8b2: xor r15, r12
    r15 = t173;

    // 0x1400ed8b5: imul r15, rbx
    r15 = t174;

    // 0x1400ed8c3: mov r12, r10
    r12 = v4433;

    // 0x1400ed8c6: xor r12, r11
    r12 = t175;

    // 0x1400ed8c9: imul r12, r11
    r12 = t176;

    // 0x1400ed8cd: mov rcx, r12
    rcx = v6210;

    // 0x1400ed8d0: shr rcx, 0x3c
    rcx = t177;

    // 0x1400ed8d4: mov rbx, r12
    rbx = v6210;

    // 0x1400ed8d7: shr rbx, 0x20
    rbx = t178;

    // 0x1400ed8db: shr rbx, cl
    rbx = t179;

    // 0x1400ed8de: xor rbx, r12
    rbx = t180;

    // 0x1400ed8e1: imul rbx, r11
    rbx = t181;

    // 0x1400ed8e5: xor r15, rbx
    r15 = t182;

    // 0x1400ed8f2: xor r11, r15
    r11 = t183;

    // 0x1400ed8ff: mov r12, r10
    r12 = v4433;

    // 0x1400ed902: xor r12, r15
    r12 = t184;

    // 0x1400ed905: imul r12, r15
    r12 = t185;

    // 0x1400ed909: mov rcx, r12
    rcx = v6277;

    // 0x1400ed90c: shr rcx, 0x3c
    rcx = t186;

    // 0x1400ed910: mov r13, r12
    r13 = v6277;

    // 0x1400ed913: shr r13, 0x20
    r13 = t187;

    // 0x1400ed917: shr r13, cl
    r13 = t188;

    // 0x1400ed91a: xor r13, r12
    r13 = t189;

    // 0x1400ed91d: imul r13, r15
    r13 = t190;

    // 0x1400ed921: xor r13, rbx
    r13 = t191;

    // 0x1400ed92e: xor rcx, r13
    rcx = t192;

    // 0x1400ed938: mov rax, qword ptr [rbp - 0x20]
    rax = v3463;

    // 0x1400ed943: add r15, r14
    r15 = v6115;

    // 0x1400ed950: sub r13, r15
    r13 = t193;

    // 0x1400ed95f: or rcx, r11
    rcx = t194;

    // 0x1400ed962: sete r11b
    r11 = t195;

    // 0x1400ed970: mov rdi, r10
    rdi = v4433;

    // 0x1400ed973: xor rdi, r12
    rdi = t196;

    // 0x1400ed976: imul rdi, r12
    rdi = t197;

    // 0x1400ed97a: mov rcx, rdi
    rcx = v6405;

    // 0x1400ed97d: shr rcx, 0x3c
    rcx = t198;

    // 0x1400ed981: mov r10, rdi
    r10 = v6405;

    // 0x1400ed984: shr r10, 0x20
    r10 = t199;

    // 0x1400ed988: shr r10, cl
    r10 = t200;

    // 0x1400ed98b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4411;

    // 0x1400ed996: mov r8d, dword ptr [rbp - 0x30]
    r8 = t68;

    // 0x1400ed99e: and r11b, al
    r11 = t201;

    // 0x1400ed9a1: xor r10, rdi
    r10 = t202;

    // 0x1400ed9a4: imul r10, r12
    r10 = t203;

    // 0x1400ed9a8: xor r10, rbx
    r10 = t204;

    // 0x1400ed9ba: sete al
    rax = t205;

    // 0x1400ed9bd: mov r8, rax
    r8 = v6489;

    // 0x1400ed9ca: mov rax, rsi
    rax = v6138;

    // 0x1400ed9cd: xor rax, rdi
    rax = t206;

    // 0x1400ed9d0: imul rax, rdi
    rax = t207;

    // 0x1400ed9d4: mov rcx, rax
    rcx = v6504;

    // 0x1400ed9d7: shr rcx, 0x3c
    rcx = t208;

    // 0x1400ed9db: mov rsi, rax
    rsi = v6504;

    // 0x1400ed9de: shr rsi, 0x20
    rsi = t209;

    // 0x1400ed9e2: shr rsi, cl
    rsi = t210;

    // 0x1400ed9f3: xor rsi, rax
    rsi = t211;

    // 0x1400ed9f6: imul rsi, rdi
    rsi = t212;

    // 0x1400ed9fa: xor rsi, rbx
    rsi = t213;

    // 0x1400eda01: mov rcx, rsi
    rcx = v6564;

    // 0x1400eda04: sub rcx, qword ptr [rbp - 0x68]
    rcx = t214;

    // 0x1400eda08: sub rcx, rdx
    rcx = v6584;

    // 0x1400eda0b: sub rcx, r9
    rcx = v6592;

    // 0x1400eda0e: sub rcx, r13
    rcx = v6600;

    // 0x1400eda1b: add rax, rcx
    rax = t215;

    // 0x1400eda1e: add r15, qword ptr [rbp - 0xd0]
    r15 = t216;

    // 0x1400eda25: add r15, r13
    r15 = v6626;

    // 0x1400eda32: add rcx, r15
    rcx = t217;

    // 0x1400eda39: add rcx, rax
    rcx = v6644;

    // 0x1400eda4a: mov rax, qword ptr [rbp - 0x38]
    rax = v3372;

    // 0x1400eda5b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2805;

    // 0x1400eda62: mov rcx, rdi
    rcx = v6701;

    // 0x1400eda65: and rcx, 0xffffffffffff0000
    rcx = t218;

    // 0x1400eda70: or r8, rcx
    r8 = t219;

    // 0x1400eda73: sub rdi, r8
    rdi = t220;

    // 0x1400eda76: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5233;

    // 0x1400eda7d: mov rax, rdx
    rax = v6729;

    // 0x1400eda84: add r8, rax
    r8 = v6714;

    // 0x1400eda87: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4133;

    // 0x1400eda8e: sub rcx, r8
    rcx = t221;

    // 0x1400eda98: mov r14, qword ptr [rbp - 0x108]
    r14 = v5452;

    // 0x1400eda9f: imul rcx, r14
    rcx = v6747;

    // 0x1400edaa3: add rax, rcx
    rax = v6768;

    // 0x1400edaa6: mov r10, rcx
    r10 = v6768;

    // 0x1400edab0: sub rdi, rax
    rdi = t222;

    // 0x1400edab3: mov r11, rdi
    r11 = v6793;

    // 0x1400edabd: mov rax, qword ptr [rbp - 8]
    rax = v6087;

    // 0x1400edac1: sub rax, qword ptr [rbp - 0x10]
    rax = t223;

    // 0x1400edacf: add r9, rax
    r9 = t224;

    // 0x1400edae0: mov rbx, rdx
    rbx = v6729;

    // 0x1400edae3: mov r12, qword ptr [rbp - 0x70]
    r12 = v6058;

    // 0x1400edaf5: add rcx, rax
    rcx = v6848;

    // 0x1400edaf8: mov rdx, r14
    rdx = v6766;

    // 0x1400edafb: imul rcx, r14
    rcx = v6850;

    // 0x1400edb13: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5579;

    // 0x1400edb17: imul rcx, rdi
    rcx = t225;

    // 0x1400edb22: sub rax, rcx
    rax = t226;

    // 0x1400edb2f: add r14, rax
    r14 = t227;

    // 0x1400edb32: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5983;

    // 0x1400edb41: sub rax, r14
    rax = v6910;

    // 0x1400edb4e: add r14, rax
    r14 = t228;

    // 0x1400edb59: or r12, rcx
    r12 = v6928;

    // 0x1400edb5c: imul r11, rdi
    r11 = t229;

    // 0x1400edb67: mov r14, rdi
    r14 = v6893;

    // 0x1400edb6a: sub rsi, r8
    rsi = t230;

    // 0x1400edb6d: sub rsi, r10
    rsi = t231;

    // 0x1400edb70: sub rsi, r11
    rsi = t232;

    // 0x1400edb7d: add r13, rsi
    r13 = t233;

    // 0x1400edb80: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6368;

    // 0x1400edb84: mov r8, rdi
    r8 = v7036;

    // 0x1400edb87: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2977;

    // 0x1400edbb2: add rsi, rcx
    rsi = v7059;

    // 0x1400edbb9: mov r8, rdi
    r8 = v7036;

    // 0x1400edbbc: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2992;

    // 0x1400edbe7: add rsi, rcx
    rsi = v7109;

    // 0x1400edbee: mov r11, qword ptr [rbp - 0x88]
    r11 = v3018;

    // 0x1400edbf5: mov r15, r11
    r15 = v7138;

    // 0x1400edbf8: and r15, 0xffffffffffffff00
    r15 = t234;

    // 0x1400edbff: add r15, qword ptr [rbp - 0x18]
    r15 = v7142;

    // 0x1400edc03: mov rcx, rdx
    rcx = v6858;

    // 0x1400edc06: or rcx, r14
    rcx = t235;

    // 0x1400edc09: mov r10, r14
    r10 = v7000;

    // 0x1400edc0c: or rcx, r12
    rcx = v7159;

    // 0x1400edc0f: or rcx, rbx
    rcx = v7168;

    // 0x1400edc1c: imul r14, r11
    r14 = t236;

    // 0x1400edc2e: sub r11, r15
    r11 = t237;

    // 0x1400edc35: add r15, rbx
    r15 = v7149;

    // 0x1400edc38: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2964;

    // 0x1400edc3c: sub rsi, r15
    rsi = t238;

    // 0x1400edc3f: imul rsi, rdx
    rsi = v7216;

    // 0x1400edc4b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4178;

    // 0x1400edc4f: sub rdx, qword ptr [rbp - 0x50]
    rdx = v7243;

    // 0x1400edc5b: or r12, r10
    r12 = v7166;

    // 0x1400edc5e: add rbx, rsi
    rbx = v7224;

    // 0x1400edc61: sub r11, rbx
    r11 = t239;

    // 0x1400edc64: add r9, qword ptr [rbp - 0x10]
    r9 = v5117;

    // 0x1400edc7c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6368;

    // 0x1400edc88: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6564;

    // 0x1400edc8c: sub rdx, r9
    rdx = t240;

    // 0x1400edc8f: sub rdx, rsi
    rdx = v7339;

    // 0x1400edc9c: add rsi, rdx
    rsi = t241;

    // 0x1400edca3: sub rax, qword ptr [rbp - 0x38]
    rax = v6945;

    // 0x1400edcb1: add rdx, rax
    rdx = t242;

    // 0x1400edcbc: sub rax, rdx
    rax = v7376;

    // 0x1400edcc9: add r10, rax
    r10 = t243;

    // 0x1400edccc: mov rax, qword ptr [rbp - 0x60]
    rax = v2818;

    // 0x1400edcd0: sub rax, qword ptr [rbp - 0x90]
    rax = t244;

    // 0x1400edcd7: imul rax, rcx
    rax = t245;

    // 0x1400edcdf: or rcx, rbx
    rcx = v7175;

    // 0x1400edce2: mov r9, qword ptr [rbp - 0x100]
    r9 = v6535;

    // 0x1400edce9: or rcx, r9
    rcx = v7452;

    // 0x1400edcf6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2962;

    // 0x1400edcfe: mov rax, qword ptr [rbp - 0x28]
    rax = v7253;

    // 0x1400edd02: sub rdi, rax
    rdi = v7472;

    // 0x1400edd17: sub rdx, rax
    rdx = v7492;

    // 0x1400edd1a: sub rdx, rdi
    rdx = v7496;

    // 0x1400edd1d: mov rsi, r9
    rsi = v7459;

    // 0x1400edd24: mov r9, qword ptr [rbp - 0x20]
    r9 = v7069;

    // 0x1400edd30: mov r9, qword ptr [rbp - 8]
    r9 = v7119;

    // 0x1400edd3c: imul r12, r11
    r12 = t246;

    // 0x1400edd40: sub r14, r15
    r14 = t247;

    // 0x1400edd43: sub r14, qword ptr [rbp - 0x58]
    r14 = t248;

    // 0x1400edd47: sub r14, r12
    r14 = t249;

    // 0x1400edd4e: sub r11, r12
    r11 = t250;

    // 0x1400edd51: sub r11, r14
    r11 = v7584;

    // 0x1400edd58: mov r9, qword ptr [rbp - 0x18]
    r9 = v7357;

    // 0x1400edd6c: or rsi, rbx
    rsi = v7320;

    // 0x1400edd6f: mov r9, qword ptr [rbp - 0x98]
    r9 = v6768;

    // 0x1400edd76: add r9, qword ptr [rbp - 0xe8]
    r9 = t251;

    // 0x1400edd7d: mov rax, qword ptr [rbp - 0xa0]
    rax = v6793;

    // 0x1400edd84: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6985;

    // 0x1400edd8b: sub rax, r10
    rax = t252;

    // 0x1400edd8e: add r9, r10
    r9 = t253;

    // 0x1400edd91: sub rax, r13
    rax = v7657;

    // 0x1400edd94: add r9, r13
    r9 = v7665;

    // 0x1400edd9b: add r9, rax
    r9 = v7681;

    // 0x1400edd9e: mov r13, r9
    r13 = v7693;

    // 0x1400edda1: mov r9, qword ptr [rbp - 0x120]
    r9 = v2673;

    // 0x1400edda8: mov rax, qword ptr [rbp - 0x48]
    rax = v6656;

    // 0x1400eddb3: mov rax, qword ptr [rbp - 0x118]
    rax = v4448;

    // 0x1400eddba: mov r13, qword ptr [rbp - 0x90]
    r13 = v3005;

    // 0x1400eddc1: sub rax, r13
    rax = t254;

    // 0x1400eddc4: mov r10, qword ptr [rbp - 0x60]
    r10 = v7437;

    // 0x1400eddc8: add r13, r10
    r13 = t255;

    // 0x1400eddcb: sub rax, r10
    rax = t256;

    // 0x1400eddd2: add rax, r13
    rax = v7743;

    // 0x1400eddd9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2877;

    // 0x1400edde0: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2949;

    // 0x1400edde7: sub r13, rsi
    r13 = t257;

    // 0x1400eddea: imul rcx, r13
    rcx = t258;

    // 0x1400eddee: add rcx, rsi
    rcx = t259;

    // 0x1400eddf8: mov rax, qword ptr [rbp - 0x50]
    rax = v2962;

    // 0x1400eddfc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7253;

    // 0x1400ede00: add rcx, rax
    rcx = v7817;

    // 0x1400ede03: add rcx, rdi
    rcx = v7486;

    // 0x1400ede06: add rdx, rcx
    rdx = v7829;

    // 0x1400ede1f: add rax, qword ptr [rbp - 0xb8]
    rax = v2977;

    // 0x1400ede26: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7520;

    // 0x1400ede2a: add rdx, rax
    rdx = v7862;

    // 0x1400ede43: add rax, qword ptr [rbp - 0xc0]
    rax = v2992;

    // 0x1400ede4a: mov rdx, qword ptr [rbp - 8]
    rdx = v7537;

    // 0x1400ede4e: add rdx, rax
    rdx = v7897;

    // 0x1400ede58: mov rax, qword ptr [rbp - 0x58]
    rax = v7224;

    // 0x1400ede5c: add rax, r15
    rax = t260;

    // 0x1400ede5f: add rax, r12
    rax = t261;

    // 0x1400ede62: add rax, r14
    rax = v7936;

    // 0x1400ede65: add rax, r11
    rax = v7944;

    // 0x1400ede6f: mov rax, qword ptr [rbp - 0x88]
    rax = v7291;

    // 0x1400ede7d: add rax, qword ptr [rbp - 0x80]
    rax = v7973;

    // 0x1400ede81: mov rdx, rax
    rdx = v7981;

    // 0x1400ede91: add rax, qword ptr [rbp - 0x18]
    rax = v7993;

    // 0x1400ede9c: add r8, qword ptr [rbp - 0xc8]
    r8 = v2936;

    // 0x1400edea7: add r8, qword ptr [rbp - 0xf8]
    r8 = t262;

    // 0x1400edeae: add r8, qword ptr [rbp - 0xf0]
    r8 = v8036;

    // 0x1400edeb5: add r8, qword ptr [rbp - 0x38]
    r8 = v8044;

    // 0x1400edeb9: add r8, qword ptr [rbp - 0x10]
    r8 = v8052;

    // 0x1400edebd: add r8, qword ptr [rbp - 0x30]
    r8 = v8060;

    // 0x1400edecb: add rax, r8
    rax = t263;

    // 0x1400edece: add rax, qword ptr [rbp - 0x48]
    rax = t264;

    // 0x1400eded2: mov r12, r9
    r12 = v7703;

    // 0x1400ededc: pop rbp
    rbp = v2057;

    // 0x14046330e: mov rsp, r12
    rsp = v8094;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7701;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7763;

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
    r9 = v7798;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7837;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7872;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7907;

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
    rdx = v7952;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ccac3: mov rsi, rdx
    rsi = v8178;

    // 0x1400ccac6: mov rax, rcx
    rax = v8122;

    // 0x1400ccad3: mov r8, rcx
    r8 = v8122;

    // 0x1400ccad6: imul r8, rdx
    r8 = t265;

    // 0x1400ccada: mov rdi, r8
    rdi = v8240;

    // 0x1400ccadd: shr rdi, 0x20
    rdi = t266;

    // 0x1400ccae1: mov rcx, r8
    rcx = v8240;

    // 0x1400ccae4: shr rcx, 0x3c
    rcx = t267;

    // 0x1400ccae8: shr rdi, cl
    rdi = t268;

    // 0x1400ccaeb: xor rdi, r8
    rdi = t269;

    // 0x1400ccaee: imul rdi, rdx
    rdi = t270;

    // 0x1400ccaf2: xor rdi, rax
    rdi = t271;

    // 0x1400ccaff: imul rcx, rdi
    rcx = t272;

    // 0x1400ccb0a: neg rcx
    rcx = t273;

    // 0x1400ccb1b: imul rdx, rdi
    rdx = t274;

    // 0x1400ccb26: neg rdx
    rdx = t275;

    // 0x1400ccb29: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x1400ccb37: imul r9, rdi
    r9 = t276;

    // 0x1400ccb45: xor r8, rax
    r8 = t277;

    // 0x1400ccb48: xor r8, r9
    r8 = t278;

    // 0x1400ccb55: and r9, rcx
    r9 = 0x0;

    // 0x1400ccb58: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400ccb66: imul rax, rdi
    rax = t279;

    // 0x1400ccb71: sub r10, rax
    r10 = t280;

    // 0x1400ccb74: call r10
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t281;
    *(uint8_t*)0x7fff001fee4e = t282;
    *(uint8_t*)0x7fff001fee4d = t283;
    *(uint8_t*)0x7fff001fee4c = t284;
    *(uint8_t*)0x7fff001fee4b = t285;
    *(uint8_t*)0x7fff001fee4a = t286;
    *(uint8_t*)0x7fff001fee49 = t287;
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
    *(uint8_t*)0x7fff001fee77 = t288;
    *(uint8_t*)0x7fff001fee76 = t289;
    *(uint8_t*)0x7fff001fee75 = t290;
    *(uint8_t*)0x7fff001fee74 = t291;
    *(uint8_t*)0x7fff001fee73 = t292;
    *(uint8_t*)0x7fff001fee72 = t293;
    *(uint8_t*)0x7fff001fee71 = t294;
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
    *(uint8_t*)0x7fff001fee97 = t295;
    *(uint8_t*)0x7fff001fee96 = t296;
    *(uint8_t*)0x7fff001fee95 = t297;
    *(uint8_t*)0x7fff001fee94 = t298;
    *(uint8_t*)0x7fff001fee93 = t299;
    *(uint8_t*)0x7fff001fee92 = t300;
    *(uint8_t*)0x7fff001fee91 = t301;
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
    *(uint8_t*)0x7fff001feecf = t302;
    *(uint8_t*)0x7fff001feece = t303;
    *(uint8_t*)0x7fff001feecd = t304;
    *(uint8_t*)0x7fff001feecc = t305;
    *(uint8_t*)0x7fff001feecb = t306;
    *(uint8_t*)0x7fff001feeca = t307;
    *(uint8_t*)0x7fff001feec9 = t308;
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
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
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
    *(uint8_t*)0x7fff001fef2f = t316;
    *(uint8_t*)0x7fff001fef2e = t317;
    *(uint8_t*)0x7fff001fef2d = t318;
    *(uint8_t*)0x7fff001fef2c = t319;
    *(uint8_t*)0x7fff001fef2b = t320;
    *(uint8_t*)0x7fff001fef2a = t321;
    *(uint8_t*)0x7fff001fef29 = t322;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t323;
    *(uint8_t*)0x7fff001fef3e = t324;
    *(uint8_t*)0x7fff001fef3d = t325;
    *(uint8_t*)0x7fff001fef3c = t326;
    *(uint8_t*)0x7fff001fef3b = t327;
    *(uint8_t*)0x7fff001fef3a = t328;
    *(uint8_t*)0x7fff001fef39 = t329;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t330;
    *(uint8_t*)0x7fff001fef46 = t331;
    *(uint8_t*)0x7fff001fef45 = t332;
    *(uint8_t*)0x7fff001fef44 = t333;
    *(uint8_t*)0x7fff001fef43 = t334;
    *(uint8_t*)0x7fff001fef42 = t335;
    *(uint8_t*)0x7fff001fef41 = t336;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t337;
    *(uint8_t*)0x7fff001fef66 = t338;
    *(uint8_t*)0x7fff001fef65 = t339;
    *(uint8_t*)0x7fff001fef64 = t340;
    *(uint8_t*)0x7fff001fef63 = t341;
    *(uint8_t*)0x7fff001fef62 = t342;
    *(uint8_t*)0x7fff001fef61 = t343;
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
    *(uint8_t*)0x7fff001fef97 = t344;
    *(uint8_t*)0x7fff001fef96 = t345;
    *(uint8_t*)0x7fff001fef95 = t346;
    *(uint8_t*)0x7fff001fef94 = t347;
    *(uint8_t*)0x7fff001fef93 = t348;
    *(uint8_t*)0x7fff001fef92 = t349;
    *(uint8_t*)0x7fff001fef91 = t350;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t351;
    *(uint8_t*)0x7fff001fef9e = t352;
    *(uint8_t*)0x7fff001fef9d = t353;
    *(uint8_t*)0x7fff001fef9c = t354;
    *(uint8_t*)0x7fff001fef9b = t355;
    *(uint8_t*)0x7fff001fef9a = t356;
    *(uint8_t*)0x7fff001fef99 = t357;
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
    *(uint8_t*)0x7fff001fefb7 = t358;
    *(uint8_t*)0x7fff001fefb6 = t359;
    *(uint8_t*)0x7fff001fefb5 = t360;
    *(uint8_t*)0x7fff001fefb4 = t361;
    *(uint8_t*)0x7fff001fefb3 = t362;
    *(uint8_t*)0x7fff001fefb2 = t363;
    *(uint8_t*)0x7fff001fefb1 = t364;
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

    // 0x14040f454: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414f83bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414f83cd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400ece29: push rbp
    *(uint8_t*)0x7fff001fee37 = t337;
    *(uint8_t*)0x7fff001fee36 = t338;
    *(uint8_t*)0x7fff001fee35 = t339;
    *(uint8_t*)0x7fff001fee34 = t340;
    *(uint8_t*)0x7fff001fee33 = t341;
    *(uint8_t*)0x7fff001fee32 = t342;
    *(uint8_t*)0x7fff001fee31 = t343;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400ece38: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x1d;
    *(uint8_t*)0x7fff001fed66 = 0x81;
    *(uint8_t*)0x7fff001fed65 = 0x43;
    *(uint8_t*)0x7fff001fed64 = 0x2e;
    *(uint8_t*)0x7fff001fed63 = 0x18;
    *(uint8_t*)0x7fff001fed62 = 0x42;
    *(uint8_t*)0x7fff001fed61 = 0xa9;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1400ece44: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t365;
    *(uint8_t*)0x7fff001fed96 = t366;
    *(uint8_t*)0x7fff001fed95 = t367;
    *(uint8_t*)0x7fff001fed94 = t368;
    *(uint8_t*)0x7fff001fed93 = t369;
    *(uint8_t*)0x7fff001fed92 = t370;
    *(uint8_t*)0x7fff001fed91 = t371;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1400ece50: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t372;
    *(uint8_t*)0x7fff001fedd6 = t373;
    *(uint8_t*)0x7fff001fedd5 = t374;
    *(uint8_t*)0x7fff001fedd4 = t375;
    *(uint8_t*)0x7fff001fedd3 = t376;
    *(uint8_t*)0x7fff001fedd2 = t377;
    *(uint8_t*)0x7fff001fedd1 = t378;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x1400ece78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x18405e991d25815b;

    // 0x1400ece8b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x18405e991d25815c;

    // 0x1400ece9d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t379;
    *(uint8_t*)0x7fff001fed8e = t380;
    *(uint8_t*)0x7fff001fed8d = t381;
    *(uint8_t*)0x7fff001fed8c = t382;
    *(uint8_t*)0x7fff001fed8b = t383;
    *(uint8_t*)0x7fff001fed8a = t384;
    *(uint8_t*)0x7fff001fed89 = t385;
    *(uint64_t*)0x7fff001fed88 = v2877;

    // 0x1400ecee0: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2936;

    // 0x1400eceef: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t386;
    *(uint8_t*)0x7fff001fed86 = t387;
    *(uint8_t*)0x7fff001fed85 = t388;
    *(uint8_t*)0x7fff001fed84 = t389;
    *(uint8_t*)0x7fff001fed83 = t390;
    *(uint8_t*)0x7fff001fed82 = t391;
    *(uint8_t*)0x7fff001fed81 = t392;
    *(uint64_t*)0x7fff001fed80 = v2949;

    // 0x1400ecf06: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t393;
    *(uint8_t*)0x7fff001fedde = t394;
    *(uint8_t*)0x7fff001feddd = t395;
    *(uint8_t*)0x7fff001feddc = t396;
    *(uint8_t*)0x7fff001feddb = t397;
    *(uint8_t*)0x7fff001fedda = t398;
    *(uint8_t*)0x7fff001fedd9 = t399;
    *(uint64_t*)0x7fff001fedd8 = v2964;

    // 0x1400ecf12: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2977;

    // 0x1400ecf29: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2992;

    // 0x1400ecf38: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t400;
    *(uint8_t*)0x7fff001feda6 = t401;
    *(uint8_t*)0x7fff001feda5 = t402;
    *(uint8_t*)0x7fff001feda4 = t403;
    *(uint8_t*)0x7fff001feda3 = t404;
    *(uint8_t*)0x7fff001feda2 = t405;
    *(uint8_t*)0x7fff001feda1 = t406;
    *(uint64_t*)0x7fff001feda0 = v3005;

    // 0x1400ecf47: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t407;
    *(uint8_t*)0x7fff001fedae = t408;
    *(uint8_t*)0x7fff001fedad = t409;
    *(uint8_t*)0x7fff001fedac = t410;
    *(uint8_t*)0x7fff001fedab = t411;
    *(uint8_t*)0x7fff001fedaa = t412;
    *(uint8_t*)0x7fff001feda9 = t413;
    *(uint64_t*)0x7fff001feda8 = v3018;

    // 0x1400ecf5d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3033;

    // 0x1400ecf9b: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fed5f = t414;
    *(uint8_t*)0x7fff001fed5e = t415;
    *(uint8_t*)0x7fff001fed5d = t416;
    *(uint8_t*)0x7fff001fed5c = t417;
    *(uint8_t*)0x7fff001fed5b = t418;
    *(uint8_t*)0x7fff001fed5a = t419;
    *(uint8_t*)0x7fff001fed59 = t420;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x1400ecfd3: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001fed5f = t421;
    *(uint8_t*)0x7fff001fed5e = t422;
    *(uint8_t*)0x7fff001fed5d = t423;
    *(uint8_t*)0x7fff001fed5c = t424;
    *(uint8_t*)0x7fff001fed5b = t425;
    *(uint8_t*)0x7fff001fed5a = t426;
    *(uint8_t*)0x7fff001fed59 = t427;
    *(uint64_t*)0x7fff001fed58 = v2990;

    // 0x1400ed01a: mov word ptr [r8 + rax], dx
    *(uint16_t*)0x7fff001fed58 = 0x91ca;

    // 0x1400ed04c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc4816507d2bdd924;

    // 0x1400ed059: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3299;

    // 0x1400ed06a: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3335;

    // 0x1400ed09f: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2875;

    // 0x1400ed0d4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9f8cc10329932eb6;

    // 0x1400ed0db: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3463;

    // 0x1400ed109: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3372;

    // 0x1400ed138: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2962;

    // 0x1400ed165: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x1400ed180: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3676;

    // 0x1400ed1c4: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400ed201: cmp r12, r13
    *(bytes<0>*)<sym> = v3654;

    // 0x1400ed208: cmp rdi, r13
    *(bytes<0>*)<sym> = v3700;

    // 0x1400ed22c: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xfc25bf;

    // 0x1400ed25f: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400ed26e: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400ed281: cmp esi, eax
    *(bytes<0>*)<sym> = 0x15df627;

    // 0x1400ed299: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4133;

    // 0x1400ed2bd: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4178;

    // 0x1400ed2fb: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xca;
    *(uint64_t*)0x7fff001ff008 = v4244;

    // 0x1400ed306: mov ecx, esi
    *(bytes<0>*)<sym> = t428;

    // 0x1400ed308: and ecx, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x1400ed30a: lea r8d, [rsi + 0x1c]
    *(bytes<0>*)<sym> = t430;

    // 0x1400ed30e: and r8d, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x1400ed31b: mov esi, edx
    *(bytes<0>*)<sym> = t432;

    // 0x1400ed31d: and esi, ebx
    *(bytes<0>*)<sym> = t433;

    // 0x1400ed31f: cmp r8d, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x1400ed322: adc edx, 0
    *(bytes<0>*)<sym> = t435;

    // 0x1400ed325: and ebx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x1400ed335: cmp ebx, esi
    *(bytes<0>*)<sym> = t437;

    // 0x1400ed33e: movzx eax, cx
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x1400ed357: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4411;

    // 0x1400ed36a: mov r10d, dword ptr [r8 + rdx]
    *(bytes<0>*)<sym> = t440;

    // 0x1400ed371: and eax, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x1400ed373: lea r8d, [r10 + rcx]
    *(bytes<0>*)<sym> = t442;

    // 0x1400ed37d: sub r8d, eax
    *(bytes<0>*)<sym> = t443;

    // 0x1400ed380: sub r8d, eax
    *(bytes<0>*)<sym> = t444;

    // 0x1400ed38b: and ebx, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x1400ed38d: and r14d, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x1400ed390: and r8d, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x1400ed396: shr edx, 0xb
    *(bytes<0>*)<sym> = t448;

    // 0x1400ed39c: and r15d, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x1400ed39f: mov r9d, esi
    *(bytes<0>*)<sym> = t450;

    // 0x1400ed3a5: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t451;
    *(uint8_t*)0x7fff001fed1e = t452;
    *(uint8_t*)0x7fff001fed1d = t453;
    *(uint8_t*)0x7fff001fed1c = t454;
    *(uint8_t*)0x7fff001fed1b = t455;
    *(uint8_t*)0x7fff001fed1a = t456;
    *(uint8_t*)0x7fff001fed19 = t457;
    *(uint64_t*)0x7fff001fed18 = v4448;

    // 0x1400ed3ac: shr r9d, 0xb
    *(bytes<0>*)<sym> = t458;

    // 0x1400ed3b0: add edx, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x1400ed3b5: shr esi, 0xa
    *(bytes<0>*)<sym> = t460;

    // 0x1400ed3bb: cmp bx, r14w
    *(bytes<0>*)<sym> = t461;

    // 0x1400ed3c5: cmp r8w, r14w
    *(bytes<0>*)<sym> = t462;

    // 0x1400ed3cc: add edx, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x1400ed3d2: and r12d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x1400ed3d5: sub edx, esi
    *(bytes<0>*)<sym> = t465;

    // 0x1400ed3d7: sub edx, ebx
    *(bytes<0>*)<sym> = t466;

    // 0x1400ed3d9: and ecx, edx
    *(bytes<0>*)<sym> = t467;

    // 0x1400ed3db: shl edx, 0xb
    *(bytes<0>*)<sym> = t468;

    // 0x1400ed3de: or edx, r8d
    *(bytes<0>*)<sym> = t469;

    // 0x1400ed3e4: shr r14d, 0x16
    *(bytes<0>*)<sym> = t470;

    // 0x1400ed3e8: mov r8d, edi
    *(bytes<0>*)<sym> = t471;

    // 0x1400ed3eb: shr r8d, 0x16
    *(bytes<0>*)<sym> = t472;

    // 0x1400ed3ef: shr eax, 0x15
    *(bytes<0>*)<sym> = t473;

    // 0x1400ed3f5: cmp r15w, r12w
    *(bytes<0>*)<sym> = t474;

    // 0x1400ed3fd: add r9d, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x1400ed403: test r9d, 0x7ff
    *(bytes<0>*)<sym> = t476;

    // 0x1400ed40e: and r15d, r11d
    *(bytes<0>*)<sym> = t477;

    // 0x1400ed411: or r15d, r13d
    *(bytes<0>*)<sym> = t478;

    // 0x1400ed417: cmp cx, r12w
    *(bytes<0>*)<sym> = t479;

    // 0x1400ed41f: add esi, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x1400ed421: neg esi
    *(bytes<0>*)<sym> = t481;

    // 0x1400ed425: test esi, 0x7ff
    *(bytes<0>*)<sym> = t482;

    // 0x1400ed42e: and ecx, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x1400ed430: or ecx, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x1400ed433: add ecx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1400ed435: add r8d, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x1400ed438: add r8d, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x1400ed43b: sub r8d, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x1400ed43e: shl r8d, 0x16
    *(bytes<0>*)<sym> = t489;

    // 0x1400ed442: and edx, 0x3fffff
    *(bytes<0>*)<sym> = t490;

    // 0x1400ed448: or edx, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x1400ed44b: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = t492;
    *(uint8_t*)0x7fff001fee02 = t493;
    *(uint8_t*)0x7fff001fee01 = t494;
    *(uint32_t*)0x7fff001fee00 = v4862;

    // 0x1400ed528: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5117;

    // 0x1400ed57a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xadf075f5f652a35e;

    // 0x1400ed58a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5233;

    // 0x1400ed651: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5452;

    // 0x1400ed6ae: cmp r14, rcx
    *(bytes<0>*)<sym> = t495;

    // 0x1400ed6bb: movzx ecx, dil
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x1400ed6bf: and r9d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1400ed6c5: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t499;
    *(uint8_t*)0x7fff001fedb6 = t500;
    *(uint8_t*)0x7fff001fedb5 = t501;
    *(uint8_t*)0x7fff001fedb4 = t502;
    *(uint8_t*)0x7fff001fedb3 = t503;
    *(uint8_t*)0x7fff001fedb2 = t504;
    *(uint8_t*)0x7fff001fedb1 = t505;
    *(uint64_t*)0x7fff001fedb0 = v5579;

    // 0x1400ed81e: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v5983;

    // 0x1400ed85b: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v6058;

    // 0x1400ed869: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t506;
    *(uint8_t*)0x7fff001fee2e = t507;
    *(uint8_t*)0x7fff001fee2d = t508;
    *(uint8_t*)0x7fff001fee2c = t509;
    *(uint8_t*)0x7fff001fee2b = t510;
    *(uint8_t*)0x7fff001fee2a = t511;
    *(uint8_t*)0x7fff001fee29 = t512;
    *(uint64_t*)0x7fff001fee28 = v6087;

    // 0x1400ed876: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t513;
    *(uint8_t*)0x7fff001fedce = t514;
    *(uint8_t*)0x7fff001fedcd = t515;
    *(uint8_t*)0x7fff001fedcc = t516;
    *(uint8_t*)0x7fff001fedcb = t517;
    *(uint8_t*)0x7fff001fedca = t518;
    *(uint8_t*)0x7fff001fedc9 = t519;
    *(uint64_t*)0x7fff001fedc8 = v5731;

    // 0x1400ed957: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6368;

    // 0x1400ed99a: mov dword ptr [rcx + r14], r8d
    *(uint8_t*)0x7fff001fed5b = t492;
    *(uint8_t*)0x7fff001fed5a = t493;
    *(uint8_t*)0x7fff001fed59 = t494;
    *(uint32_t*)0x7fff001fed58 = v4862;

    // 0x1400ed9b7: cmp r10, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x1400ed9ec: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6535;

    // 0x1400ed9fd: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t521;
    *(uint8_t*)0x7fff001fee06 = t522;
    *(uint8_t*)0x7fff001fee05 = t523;
    *(uint8_t*)0x7fff001fee04 = t524;
    *(uint8_t*)0x7fff001fee03 = t525;
    *(uint8_t*)0x7fff001fee02 = t526;
    *(uint8_t*)0x7fff001fee01 = t527;
    *(uint64_t*)0x7fff001fee00 = v6564;

    // 0x1400eda3c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t528;
    *(uint8_t*)0x7fff001fedee = t529;
    *(uint8_t*)0x7fff001feded = t530;
    *(uint8_t*)0x7fff001fedec = t531;
    *(uint8_t*)0x7fff001fedeb = t532;
    *(uint8_t*)0x7fff001fedea = t533;
    *(uint8_t*)0x7fff001fede9 = t534;
    *(uint64_t*)0x7fff001fede8 = v6656;

    // 0x1400eda91: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t535;
    *(uint8_t*)0x7fff001fed4e = t536;
    *(uint8_t*)0x7fff001fed4d = t537;
    *(uint8_t*)0x7fff001fed4c = t538;
    *(uint8_t*)0x7fff001fed4b = t539;
    *(uint8_t*)0x7fff001fed4a = t540;
    *(uint8_t*)0x7fff001fed49 = t541;
    *(uint64_t*)0x7fff001fed48 = v6737;

    // 0x1400edaa9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t542;
    *(uint8_t*)0x7fff001fed9e = t543;
    *(uint8_t*)0x7fff001fed9d = t544;
    *(uint8_t*)0x7fff001fed9c = t545;
    *(uint8_t*)0x7fff001fed9b = t546;
    *(uint8_t*)0x7fff001fed9a = t547;
    *(uint8_t*)0x7fff001fed99 = t548;
    *(uint64_t*)0x7fff001fed98 = v6768;

    // 0x1400edab6: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t549;
    *(uint8_t*)0x7fff001fed96 = t550;
    *(uint8_t*)0x7fff001fed95 = t551;
    *(uint8_t*)0x7fff001fed94 = t552;
    *(uint8_t*)0x7fff001fed93 = t553;
    *(uint8_t*)0x7fff001fed92 = t554;
    *(uint8_t*)0x7fff001fed91 = t555;
    *(uint64_t*)0x7fff001fed90 = v6793;

    // 0x1400edaff: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x81;
    *(uint8_t*)0x7fff001fedce = 0xc9;
    *(uint8_t*)0x7fff001fedcd = 0xf3;
    *(uint8_t*)0x7fff001fedcc = 0x23;
    *(uint8_t*)0x7fff001fedcb = 0x3e;
    *(uint8_t*)0x7fff001fedca = 0xf7;
    *(uint8_t*)0x7fff001fedc9 = 0xd;
    *(uint64_t*)0x7fff001fedc8 = v6860;

    // 0x1400edb1b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t556;
    *(uint8_t*)0x7fff001fed3e = t557;
    *(uint8_t*)0x7fff001fed3d = t558;
    *(uint8_t*)0x7fff001fed3c = t559;
    *(uint8_t*)0x7fff001fed3b = t560;
    *(uint8_t*)0x7fff001fed3a = t561;
    *(uint8_t*)0x7fff001fed39 = t562;
    *(uint64_t*)0x7fff001fed38 = v6895;

    // 0x1400edb3a: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6930;

    // 0x1400edb55: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6963;

    // 0x1400edb60: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t563;
    *(uint8_t*)0x7fff001fed56 = t564;
    *(uint8_t*)0x7fff001fed55 = t565;
    *(uint8_t*)0x7fff001fed54 = t566;
    *(uint8_t*)0x7fff001fed53 = t567;
    *(uint8_t*)0x7fff001fed52 = t568;
    *(uint8_t*)0x7fff001fed51 = t569;
    *(uint64_t*)0x7fff001fed50 = v6985;

    // 0x1400edb92: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7042;

    // 0x1400edbb5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7069;

    // 0x1400edbc7: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7092;

    // 0x1400edbea: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7119;

    // 0x1400edc43: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t570;
    *(uint8_t*)0x7fff001fedde = t571;
    *(uint8_t*)0x7fff001feddd = t572;
    *(uint8_t*)0x7fff001feddc = t573;
    *(uint8_t*)0x7fff001feddb = t574;
    *(uint8_t*)0x7fff001fedda = t575;
    *(uint8_t*)0x7fff001fedd9 = t576;
    *(uint64_t*)0x7fff001fedd8 = v7224;

    // 0x1400edc57: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7253;

    // 0x1400edc68: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x70;
    *(uint8_t*)0x7fff001fedae = 0x54;
    *(uint8_t*)0x7fff001fedad = 0xfe;
    *(uint8_t*)0x7fff001fedac = 0xfd;
    *(uint8_t*)0x7fff001fedab = 0xba;
    *(uint8_t*)0x7fff001fedaa = 0x56;
    *(uint8_t*)0x7fff001feda9 = 0xfd;
    *(uint64_t*)0x7fff001feda8 = v7291;

    // 0x1400edc84: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7322;

    // 0x1400edc9f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t577;
    *(uint8_t*)0x7fff001fee1e = t578;
    *(uint8_t*)0x7fff001fee1d = t579;
    *(uint8_t*)0x7fff001fee1c = t580;
    *(uint8_t*)0x7fff001fee1b = t581;
    *(uint8_t*)0x7fff001fee1a = t582;
    *(uint8_t*)0x7fff001fee19 = t583;
    *(uint64_t*)0x7fff001fee18 = v7357;

    // 0x1400edcb8: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7394;

    // 0x1400edcdb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t584;
    *(uint8_t*)0x7fff001fedd6 = t585;
    *(uint8_t*)0x7fff001fedd5 = t586;
    *(uint8_t*)0x7fff001fedd4 = t587;
    *(uint8_t*)0x7fff001fedd3 = t588;
    *(uint8_t*)0x7fff001fedd2 = t589;
    *(uint8_t*)0x7fff001fedd1 = t590;
    *(uint64_t*)0x7fff001fedd0 = v7437;

    // 0x1400edd2c: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7520;

    // 0x1400edd38: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7537;

    // 0x1400edd60: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7606;

    // 0x1400edd68: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7621;

    // 0x1400eddac: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t591;
    *(uint8_t*)0x7fff001fee46 = t592;
    *(uint8_t*)0x7fff001fee45 = t593;
    *(uint8_t*)0x7fff001fee44 = t594;
    *(uint8_t*)0x7fff001fee43 = t595;
    *(uint8_t*)0x7fff001fee42 = t596;
    *(uint8_t*)0x7fff001fee41 = t597;
    *(uint64_t*)0x7fff001fee40 = v7705;

    // 0x1400eddaf: mov qword ptr [r9 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t598;
    *(uint8_t*)0x7fff001fee4e = t599;
    *(uint8_t*)0x7fff001fee4d = t600;
    *(uint8_t*)0x7fff001fee4c = t601;
    *(uint8_t*)0x7fff001fee4b = t602;
    *(uint8_t*)0x7fff001fee4a = t603;
    *(uint8_t*)0x7fff001fee49 = t604;
    *(uint64_t*)0x7fff001fee48 = v7701;

    // 0x1400eddd5: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t605;
    *(uint8_t*)0x7fff001fee76 = t606;
    *(uint8_t*)0x7fff001fee75 = t607;
    *(uint8_t*)0x7fff001fee74 = t608;
    *(uint8_t*)0x7fff001fee73 = t609;
    *(uint8_t*)0x7fff001fee72 = t610;
    *(uint8_t*)0x7fff001fee71 = t611;
    *(uint64_t*)0x7fff001fee70 = v7763;

    // 0x1400eddf1: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t612;
    *(uint8_t*)0x7fff001fef2e = t613;
    *(uint8_t*)0x7fff001fef2d = t614;
    *(uint8_t*)0x7fff001fef2c = t615;
    *(uint8_t*)0x7fff001fef2b = t616;
    *(uint8_t*)0x7fff001fef2a = t617;
    *(uint8_t*)0x7fff001fef29 = t618;
    *(uint64_t*)0x7fff001fef28 = v7798;

    // 0x1400ede09: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7837;

    // 0x1400ede2d: mov qword ptr [r9 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7872;

    // 0x1400ede51: mov qword ptr [r9 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7907;

    // 0x1400ede68: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t619;
    *(uint8_t*)0x7fff001fefb6 = t620;
    *(uint8_t*)0x7fff001fefb5 = t621;
    *(uint8_t*)0x7fff001fefb4 = t622;
    *(uint8_t*)0x7fff001fefb3 = t623;
    *(uint8_t*)0x7fff001fefb2 = t624;
    *(uint8_t*)0x7fff001fefb1 = t625;
    *(uint64_t*)0x7fff001fefb0 = v7952;

    // 0x1400ede95: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xee;
    *(uint8_t*)0x7fff001fefde = 0x18;
    *(uint8_t*)0x7fff001fefdd = 0xc5;
    *(uint8_t*)0x7fff001fefdc = 0xd1;
    *(uint8_t*)0x7fff001fefdb = 0xb8;
    *(uint8_t*)0x7fff001fefda = 0x12;
    *(uint8_t*)0x7fff001fefd9 = 0x1a;
    *(uint64_t*)0x7fff001fefd8 = v8001;

    // 0x140463311: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x140463316;

    // 0x14046331e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x140463322;

    // 0x1400ccabd: push rsi
    *(uint8_t*)0x7fff001feff7 = t626;
    *(uint8_t*)0x7fff001feff6 = t627;
    *(uint8_t*)0x7fff001feff5 = t628;
    *(uint8_t*)0x7fff001feff4 = t629;
    *(uint8_t*)0x7fff001feff3 = t630;
    *(uint8_t*)0x7fff001feff2 = t631;
    *(uint8_t*)0x7fff001feff1 = t632;
    *(uint64_t*)0x7fff001feff0 = v8142;

    // 0x1400ccabe: push rdi
    *(uint8_t*)0x7fff001fefef = t633;
    *(uint8_t*)0x7fff001fefee = t634;
    *(uint8_t*)0x7fff001fefed = t635;
    *(uint8_t*)0x7fff001fefec = t636;
    *(uint8_t*)0x7fff001fefeb = t637;
    *(uint8_t*)0x7fff001fefea = t638;
    *(uint8_t*)0x7fff001fefe9 = t639;
    *(uint64_t*)0x7fff001fefe8 = v8174;

    // 0x1400ccb74: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xc;
    *(uint8_t*)0x7fff001fefb9 = 0xcb;
    *(uint64_t*)0x7fff001fefb8 = 0x1400ccb77;

    // 0x9d5ab822396f5e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x9d5ab822396f5e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x9d5ab822396f5e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x9d5ab822396f5e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x9d5ab822396f5e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x9d5ab822396f5e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x9d5ab822396f5e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x9d5ab822396f5e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x9d5ab822396f5e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x9d5ab822396f5e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x9d5ab822396f5e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x9d5ab822396f5e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x9d5ab822396f5e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x9d5ab822396f5e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x9d5ab822396f5e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x9d5ab822396f5e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x9d5ab822396f5e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x9d5ab822396f5e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x9d5ab822396f5e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x9d5ab822396f5e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x9d5ab822396f5e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x9d5ab822396f5e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x9d5ab822396f5e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x9d5ab822396f5e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x9d5ab822396f5e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x9d5ab822396f5e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x9d5ab822396f5e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x9d5ab822396f5e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x9d5ab822396f5e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x9d5ab822396f5e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x9d5ab822396f5e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x9d5ab822396f5e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x9d5ab822396f5e61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x9d5ab822396f5e63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x9d5ab822396f5e65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x9d5ab822396f5e67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x9d5ab822396f5e69: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x9d5ab822396f5e6b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x9d5ab822396f5e6d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x9d5ab822396f5e6f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x9d5ab822396f5e71: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x9d5ab822396f5e73: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x9d5ab822396f5e75: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;
```
