# Devirtualized pseudocode — chain adll_18221cf9e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221cf9e` |
| seed | `0x5bc8ffdec376d057` |
| insns_emulated | `1065` |
| expected_insns | `974` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 929 |
| raw mem_writes | 1398 |
| stmts after lifting | 2327 |
| constant-only writes before fold | 1270 |
| constant-only writes after fold  | 1270 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 631 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x3ea5de591083db4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2820)
    t2 = concat(extract<63:8>(v2053), 0x0)
    t3 = (v3056 + v3037)
    t4 = (v3077 + v3004)
    t5 = zext<?>(v3355)
    t6 = concat(extract<63:8>(v3356), 0x1)
    t7 = (v3111 - v2820)
    t8 = (v4110 - v2820)
    t9 = (v2820 - v4108)
   t10 = (v4146 - v4139)
   t11 = (v4162 + v4154)
   t12 = (v4185 - v4172)
   t13 = (v4201 + v4193)
   t14 = (v4139 + v4108)
   t15 = (v4211 + v4172)
   t16 = (v4219 + v4227)
   t17 = (v4243 ^ v4239)
   t18 = (v4245 * v4239)
   t19 = (v4256 >> 0x3c)
   t20 = (v4265 >> 0x20)
   t21 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
   t22 = (v4283 ^ v4281)
   t23 = (v4285 * v4281)
   t24 = (v4296 >> 0x3c)
   t25 = (v4305 >> 0x20)
   t26 = (v4307 >> (zext<64>(extract<7:0>(v4298)) & 0x3f))
   t27 = (v4274 ^ v4252)
   t28 = (v4314 ^ v4292)
   t29 = (v4328 * v4281)
   t30 = (v4321 * v4239)
   t31 = (v4335 ^ v4339)
   t32 = (v4350 + v4343)
   t33 = (v4362 ^ v4360)
   t34 = (v4364 * v4360)
   t35 = (v4375 >> 0x3c)
   t36 = (v4384 >> 0x20)
   t37 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t38 = (v4393 ^ v4371)
   t39 = (v4400 * v4360)
   t40 = (v4407 ^ v4339)
   t41 = (v4418 ^ v4411)
   t42 = (v4429 ^ v4427)
   t43 = (v4431 * v4427)
   t44 = (v4442 >> 0x3c)
   t45 = (v4451 >> 0x20)
   t46 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
   t47 = (v4460 ^ v4438)
   t48 = (v4467 * v4427)
   t49 = (v4474 ^ v4339)
   t50 = (v4485 ^ v4478)
   t51 = (v4487 | v4420)
   t52 = concat(0x0, ((v4506 == 1) ? 0x1 : 0x0))
   t53 = (v4512 ^ v4510)
   t54 = (v4514 * v4510)
   t55 = (v4525 >> 0x3c)
   t56 = (v4534 >> 0x20)
   t57 = (v4536 >> (zext<64>(extract<7:0>(v4527)) & 0x3f))
   t58 = (v4543 ^ v4521)
   t59 = (v4550 * v4510)
   t60 = (v4557 ^ v4339)
   t61 = concat(0x0, ((v4583 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4629)
   t63 = (v4352 * v4630)
   t64 = (v4906 - v4878)
   t65 = (v4916 + v4878)
   t66 = (v5033 - v5025)
   t67 = (v5043 + v5035)
   t68 = (v5348 - v5057)
   t69 = (v5475 - v5057)
   t70 = (v5477 - v5371)
   t71 = (v5493 + v5485)
   t72 = (v5507 ^ v5503)
   t73 = (v5509 * v5503)
   t74 = (v5520 >> 0x3c)
   t75 = (v5529 >> 0x20)
   t76 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
   t77 = (v5538 ^ v5516)
   t78 = (v5554 ^ v5552)
   t79 = (v5556 * v5552)
   t80 = (v5567 >> 0x3c)
   t81 = (v5576 >> 0x20)
   t82 = (v5578 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
   t83 = (v5545 * v5503)
   t84 = (v5585 ^ v5563)
   t85 = (v5596 * v5552)
   t86 = (v5603 ^ v5592)
   t87 = (v5616 ^ v5614)
   t88 = (v5620 * v5614)
   t89 = (v5631 >> 0x3c)
   t90 = (v5640 >> 0x20)
   t91 = (v5642 >> (zext<64>(extract<7:0>(v5633)) & 0x3f))
   t92 = (v5656 ^ v5607)
   t93 = (v5649 ^ v5627)
   t94 = (v5665 * v5614)
   t95 = (v5672 ^ v5592)
   t96 = (v5683 ^ v5676)
   t97 = (v5707 + v5057)
   t98 = (v5717 - v5709)
   t99 = (v5685 | v5658)
  t100 = concat(extract<63:8>(v5744), ((v5749 == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v5744), (((v5749 == 1) ? 0x1 : 0x0) & 0x1))
  t102 = (v5762 ^ v5760)
  t103 = (v5766 * v5760)
  t104 = (v5777 >> 0x3c)
  t105 = (v5786 >> 0x20)
  t106 = (v5788 >> (zext<64>(extract<7:0>(v5779)) & 0x3f))
  t107 = (v5795 ^ v5773)
  t108 = (v5802 * v5760)
  t109 = (v5809 ^ v5592)
  t110 = concat(0x0, ((v5828 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v5835)
  t112 = zext<?>(v5838)
  t113 = (v5861 ^ v5859)
  t114 = (v5865 * v5859)
  t115 = (v5876 >> 0x3c)
  t116 = (v5885 >> 0x20)
  t117 = (v5887 >> (zext<64>(extract<7:0>(v5878)) & 0x3f))
  t118 = (v5894 ^ v5872)
  t119 = (v5901 * v5859)
  t120 = (v5908 ^ v5592)
  t121 = (v5912 - v5057)
  t122 = (v5919 - v5371)
  t123 = (v5935 - v5740)
  t124 = (v5951 + v5943)
  t125 = (v5709 + v3098)
  t126 = (v5961 + v5740)
  t127 = (v5977 + v5969)
  t128 = (v5953 * v5846)
  t129 = (v5979 + v5987)
  t130 = (v6068 - v6053)
  t131 = (v6070 + v6024)
  t132 = (v6170 - v5863)
  t133 = (v6191 - v5863)
  t134 = (v6209 - v6211)
  t135 = (v6238 - v6211)
  t136 = (v6240 - v6234)
  t137 = (v6322 - v6307)
  t138 = (v6324 + v6284)
  t139 = (v6389 - v6383)
  t140 = (v6463 * v4630)
  t141 = (v6469 + v6465)
  t142 = (v6465 - v6479)
  t143 = (v6502 + v6494)
  t144 = (v6562 + v6554)
  t145 = (v6554 - v6572)
  t146 = (v6597 + v6589)
  t147 = (v6630 + v6622)
  t148 = (v6622 - v6642)
  t149 = (v6665 + v6657)
  t150 = (v6667 * v6675)
  t151 = (v6675 | v6640)
  t152 = (v3111 + v6024)
  t153 = (v6730 + v6732)
  t154 = (v6748 - v6744)
  t155 = (v6734 - v6744)
  t156 = (v6762 - v6758)
  t157 = (v6744 + v6717)
  t158 = (v6789 + v6758)
  t159 = (v6805 + v6234)
  t160 = (v6836 - v6828)
  t161 = -(v6828)
  t162 = (v6838 - v6854)
  t163 = (v6954 - v6946)
  t164 = (v7038 + v6383)
  t165 = (v7069 - v7061)
  t166 = -(v7061)
  t167 = (v7071 - v7087)
  t168 = (v7185 - v6858)
  t169 = (v7214 * v6692)
  t170 = (v7254 - v7248)
  t171 = (v7313 * v6692)
  t172 = (v7336 * v6692)
  t173 = (v7353 - v7091)
  t174 = (v7378 * v6692)
  t175 = (v7177 * v6692)
  t176 = (v7403 * v7396)
  t177 = (v6797 + v7405)
  t178 = (v7443 + v6858)
  t179 = (v7222 + v7453)
  t180 = (v7482 + v7484)
  t181 = (v7486 + v3037)
  t182 = (v7226 - v7502)
  t183 = (v7494 - v7502)
  t184 = (v7518 - v7514)
  t185 = (v7526 * v7396)
  t186 = (v7502 + v7550)
  t187 = (v7558 + v7514)
  t188 = (v7566 + v7538)
  t189 = (v7619 + v7321)
  t190 = (v7672 + v7338)
  t191 = (v7699 + v7091)
  t192 = (v7386 + v7709)
  t193 = (v7830 * v4630)
  t194 = (v7832 + v3215)
  t195 = (v7836 + v6479)
  t196 = (v7852 + v6572)
  t197 = (v7868 + v6642)
  t198 = (v7876 + v6677)
  t199 = (v7892 + v7884)
  t200 = (v7894 + v7419)
  t201 = (v8056 * v8054)
  t202 = (v8062 >> 0x20)
  t203 = (v8071 >> 0x3c)
  t204 = (v8064 >> (zext<64>(extract<7:0>(v8073)) & 0x3f))
  t205 = (v8080 ^ v8058)
  t206 = (v8087 * v8054)
  t207 = (v8094 ^ v7946)
  t208 = (v8105 * v8098)
  t209 = (v8111 ^ v8107)
  t210 = (v8098 * v8128)
  t211 = (v8134 ^ v8130)
  t212 = (v8153 * v8052)
  t213 = extract<127:64>((zext<?>(v8153) * zext<?>(v8052)))
  t214 = extract<63:0>(bvudiv(concat(v8156, v8155), zext<?>(v7956)))
  t215 = extract<63:0>(bvurem(concat(v8156, v8155), zext<?>(v7956)))
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2055)
  t224 = extract<55:48>(v2055)
  t225 = extract<47:40>(v2055)
  t226 = extract<39:32>(v2055)
  t227 = extract<31:24>(v2055)
  t228 = extract<23:16>(v2055)
  t229 = extract<15:8>(v2055)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2792)
  t294 = extract<55:48>(v2792)
  t295 = extract<47:40>(v2792)
  t296 = extract<39:32>(v2792)
  t297 = extract<31:24>(v2792)
  t298 = extract<23:16>(v2792)
  t299 = extract<15:8>(v2792)
  t300 = extract<63:56>(v3058)
  t301 = extract<55:48>(v3058)
  t302 = extract<47:40>(v3058)
  t303 = extract<39:32>(v3058)
  t304 = extract<31:24>(v3058)
  t305 = extract<23:16>(v3058)
  t306 = extract<15:8>(v3058)
  t307 = extract<63:56>(v3079)
  t308 = extract<55:48>(v3079)
  t309 = extract<47:40>(v3079)
  t310 = extract<39:32>(v3079)
  t311 = extract<31:24>(v3079)
  t312 = extract<23:16>(v3079)
  t313 = extract<15:8>(v3079)
  t314 = extract<63:56>(v3111)
  t315 = extract<55:48>(v3111)
  t316 = extract<47:40>(v3111)
  t317 = extract<39:32>(v3111)
  t318 = extract<31:24>(v3111)
  t319 = extract<23:16>(v3111)
  t320 = extract<15:8>(v3111)
  t321 = extract<63:56>(v3137)
  t322 = extract<55:48>(v3137)
  t323 = extract<47:40>(v3137)
  t324 = extract<39:32>(v3137)
  t325 = extract<31:24>(v3137)
  t326 = extract<23:16>(v3137)
  t327 = extract<15:8>(v3137)
  t328 = extract<63:56>(v3150)
  t329 = extract<55:48>(v3150)
  t330 = extract<47:40>(v3150)
  t331 = extract<39:32>(v3150)
  t332 = extract<31:24>(v3150)
  t333 = extract<23:16>(v3150)
  t334 = extract<15:8>(v3150)
  t335 = extract<63:56>(v3163)
  t336 = extract<55:48>(v3163)
  t337 = extract<47:40>(v3163)
  t338 = extract<39:32>(v3163)
  t339 = extract<31:24>(v3163)
  t340 = extract<23:16>(v3163)
  t341 = extract<15:8>(v3163)
  t342 = extract<63:56>(v3176)
  t343 = extract<55:48>(v3176)
  t344 = extract<47:40>(v3176)
  t345 = extract<39:32>(v3176)
  t346 = extract<31:24>(v3176)
  t347 = extract<23:16>(v3176)
  t348 = extract<15:8>(v3176)
  t349 = extract<63:56>(v3189)
  t350 = extract<55:48>(v3189)
  t351 = extract<47:40>(v3189)
  t352 = extract<39:32>(v3189)
  t353 = extract<31:24>(v3189)
  t354 = extract<23:16>(v3189)
  t355 = extract<15:8>(v3189)
  t356 = extract<31:0>(v2859)
  t357 = (v4561 - v4568)
  t358 = (extract<31:0>(v4585) & extract<31:0>(v4508))
  t359 = extract<63:56>(v4630)
  t360 = extract<55:48>(v4630)
  t361 = extract<47:40>(v4630)
  t362 = extract<39:32>(v4630)
  t363 = extract<31:24>(v4629)
  t364 = extract<23:16>(v4629)
  t365 = extract<15:8>(v4629)
  t366 = (v5813 - v5820)
  t367 = (((v5749 == 1) ? 0x1 : 0x0) & 0x1)
  t368 = zext<?>(v5834)
  t369 = (extract<31:0>(v5832) & v5835)
  t370 = extract<63:56>(v5839)
  t371 = extract<55:48>(v5839)
  t372 = extract<47:40>(v5839)
  t373 = extract<39:32>(v5839)
  t374 = extract<31:24>(v5838)
  t375 = extract<23:16>(v5838)
  t376 = extract<15:8>(v5838)
  t377 = extract<63:56>(v5991)
  t378 = extract<55:48>(v5991)
  t379 = extract<47:40>(v5991)
  t380 = extract<39:32>(v5991)
  t381 = extract<31:24>(v5991)
  t382 = extract<23:16>(v5991)
  t383 = extract<15:8>(v5991)
  t384 = extract<63:56>((v3111 + v6024))
  t385 = extract<55:48>((v3111 + v6024))
  t386 = extract<47:40>((v3111 + v6024))
  t387 = extract<39:32>((v3111 + v6024))
  t388 = extract<31:24>((v3111 + v6024))
  t389 = extract<23:16>((v3111 + v6024))
  t390 = extract<15:8>((v3111 + v6024))
  t391 = extract<63:56>(v6078)
  t392 = extract<55:48>(v6078)
  t393 = extract<47:40>(v6078)
  t394 = extract<39:32>(v6078)
  t395 = extract<31:24>(v6078)
  t396 = extract<23:16>(v6078)
  t397 = extract<15:8>(v6078)
  t398 = extract<63:56>(v6172)
  t399 = extract<55:48>(v6172)
  t400 = extract<47:40>(v6172)
  t401 = extract<39:32>(v6172)
  t402 = extract<31:24>(v6172)
  t403 = extract<23:16>(v6172)
  t404 = extract<15:8>(v6172)
  t405 = extract<63:56>(v6213)
  t406 = extract<55:48>(v6213)
  t407 = extract<47:40>(v6213)
  t408 = extract<39:32>(v6213)
  t409 = extract<31:24>(v6213)
  t410 = extract<23:16>(v6213)
  t411 = extract<15:8>(v6213)
  t412 = extract<63:56>(v6248)
  t413 = extract<55:48>(v6248)
  t414 = extract<47:40>(v6248)
  t415 = extract<39:32>(v6248)
  t416 = extract<31:24>(v6248)
  t417 = extract<23:16>(v6248)
  t418 = extract<15:8>(v6248)
  t419 = extract<63:56>(v6332)
  t420 = extract<55:48>(v6332)
  t421 = extract<47:40>(v6332)
  t422 = extract<39:32>(v6332)
  t423 = extract<31:24>(v6332)
  t424 = extract<23:16>(v6332)
  t425 = extract<15:8>(v6332)
  t426 = extract<63:56>(v6391)
  t427 = extract<55:48>(v6391)
  t428 = extract<47:40>(v6391)
  t429 = extract<39:32>(v6391)
  t430 = extract<31:24>(v6391)
  t431 = extract<23:16>(v6391)
  t432 = extract<15:8>(v6391)
  t433 = extract<63:56>(v6479)
  t434 = extract<55:48>(v6479)
  t435 = extract<47:40>(v6479)
  t436 = extract<39:32>(v6479)
  t437 = extract<31:24>(v6479)
  t438 = extract<23:16>(v6479)
  t439 = extract<15:8>(v6479)
  t440 = extract<63:56>(v6572)
  t441 = extract<55:48>(v6572)
  t442 = extract<47:40>(v6572)
  t443 = extract<39:32>(v6572)
  t444 = extract<31:24>(v6572)
  t445 = extract<23:16>(v6572)
  t446 = extract<15:8>(v6572)
  t447 = extract<63:56>(v6642)
  t448 = extract<55:48>(v6642)
  t449 = extract<47:40>(v6642)
  t450 = extract<39:32>(v6642)
  t451 = extract<31:24>(v6642)
  t452 = extract<23:16>(v6642)
  t453 = extract<15:8>(v6642)
  t454 = extract<63:56>(v6677)
  t455 = extract<55:48>(v6677)
  t456 = extract<47:40>(v6677)
  t457 = extract<39:32>(v6677)
  t458 = extract<31:24>(v6677)
  t459 = extract<23:16>(v6677)
  t460 = extract<15:8>(v6677)
  t461 = extract<63:56>(v6770)
  t462 = extract<55:48>(v6770)
  t463 = extract<47:40>(v6770)
  t464 = extract<39:32>(v6770)
  t465 = extract<31:24>(v6770)
  t466 = extract<23:16>(v6770)
  t467 = extract<15:8>(v6770)
  t468 = extract<63:56>(v6807)
  t469 = extract<55:48>(v6807)
  t470 = extract<47:40>(v6807)
  t471 = extract<39:32>(v6807)
  t472 = extract<31:24>(v6807)
  t473 = extract<23:16>(v6807)
  t474 = extract<15:8>(v6807)
  t475 = extract<63:56>(v6858)
  t476 = extract<55:48>(v6858)
  t477 = extract<47:40>(v6858)
  t478 = extract<39:32>(v6858)
  t479 = extract<31:24>(v6858)
  t480 = extract<23:16>(v6858)
  t481 = extract<15:8>(v6858)
  t482 = extract<63:56>(v6877)
  t483 = extract<55:48>(v6877)
  t484 = extract<47:40>(v6877)
  t485 = extract<39:32>(v6877)
  t486 = extract<31:24>(v6877)
  t487 = extract<23:16>(v6877)
  t488 = extract<15:8>(v6877)
  t489 = extract<63:56>(v7040)
  t490 = extract<55:48>(v7040)
  t491 = extract<47:40>(v7040)
  t492 = extract<39:32>(v7040)
  t493 = extract<31:24>(v7040)
  t494 = extract<23:16>(v7040)
  t495 = extract<15:8>(v7040)
  t496 = extract<63:56>(v7091)
  t497 = extract<55:48>(v7091)
  t498 = extract<47:40>(v7091)
  t499 = extract<39:32>(v7091)
  t500 = extract<31:24>(v7091)
  t501 = extract<23:16>(v7091)
  t502 = extract<15:8>(v7091)
  t503 = extract<63:56>(v7321)
  t504 = extract<55:48>(v7321)
  t505 = extract<47:40>(v7321)
  t506 = extract<39:32>(v7321)
  t507 = extract<31:24>(v7321)
  t508 = extract<23:16>(v7321)
  t509 = extract<15:8>(v7321)
  t510 = extract<63:56>(v7338)
  t511 = extract<55:48>(v7338)
  t512 = extract<47:40>(v7338)
  t513 = extract<39:32>(v7338)
  t514 = extract<31:24>(v7338)
  t515 = extract<23:16>(v7338)
  t516 = extract<15:8>(v7338)
  t517 = extract<63:56>(v7419)
  t518 = extract<55:48>(v7419)
  t519 = extract<47:40>(v7419)
  t520 = extract<39:32>(v7419)
  t521 = extract<31:24>(v7419)
  t522 = extract<23:16>(v7419)
  t523 = extract<15:8>(v7419)
  t524 = extract<63:56>(v7409)
  t525 = extract<55:48>(v7409)
  t526 = extract<47:40>(v7409)
  t527 = extract<39:32>(v7409)
  t528 = extract<31:24>(v7409)
  t529 = extract<23:16>(v7409)
  t530 = extract<15:8>(v7409)
  t531 = extract<63:56>(v7461)
  t532 = extract<55:48>(v7461)
  t533 = extract<47:40>(v7461)
  t534 = extract<39:32>(v7461)
  t535 = extract<31:24>(v7461)
  t536 = extract<23:16>(v7461)
  t537 = extract<15:8>(v7461)
  t538 = extract<63:56>(v7574)
  t539 = extract<55:48>(v7574)
  t540 = extract<47:40>(v7574)
  t541 = extract<39:32>(v7574)
  t542 = extract<31:24>(v7574)
  t543 = extract<23:16>(v7574)
  t544 = extract<15:8>(v7574)
  t545 = extract<63:56>(v7627)
  t546 = extract<55:48>(v7627)
  t547 = extract<47:40>(v7627)
  t548 = extract<39:32>(v7627)
  t549 = extract<31:24>(v7627)
  t550 = extract<23:16>(v7627)
  t551 = extract<15:8>(v7627)
  t552 = extract<63:56>(v7680)
  t553 = extract<55:48>(v7680)
  t554 = extract<47:40>(v7680)
  t555 = extract<39:32>(v7680)
  t556 = extract<31:24>(v7680)
  t557 = extract<23:16>(v7680)
  t558 = extract<15:8>(v7680)
  t559 = extract<63:56>(v7717)
  t560 = extract<55:48>(v7717)
  t561 = extract<47:40>(v7717)
  t562 = extract<39:32>(v7717)
  t563 = extract<31:24>(v7717)
  t564 = extract<23:16>(v7717)
  t565 = extract<15:8>(v7717)
  t566 = extract<63:56>(v7746)
  t567 = extract<55:48>(v7746)
  t568 = extract<47:40>(v7746)
  t569 = extract<39:32>(v7746)
  t570 = extract<31:24>(v7746)
  t571 = extract<23:16>(v7746)
  t572 = extract<15:8>(v7746)
  t573 = extract<63:56>(v7982)
  t574 = extract<55:48>(v7982)
  t575 = extract<47:40>(v7982)
  t576 = extract<39:32>(v7982)
  t577 = extract<31:24>(v7982)
  t578 = extract<23:16>(v7982)
  t579 = extract<15:8>(v7982)
  t580 = extract<63:56>(v7972)
  t581 = extract<55:48>(v7972)
  t582 = extract<47:40>(v7972)
  t583 = extract<39:32>(v7972)
  t584 = extract<31:24>(v7972)
  t585 = extract<23:16>(v7972)
  t586 = extract<15:8>(v7972)
  t587 = extract<63:56>(v7938)
  t588 = extract<55:48>(v7938)
  t589 = extract<47:40>(v7938)
  t590 = extract<39:32>(v7938)
  t591 = extract<31:24>(v7938)
  t592 = extract<23:16>(v7938)
  t593 = extract<15:8>(v7938)
  t594 = (v7994 & v8113)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1800c851f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182240144: mov rbp, rsp
    rbp = v2770;

    // 0x18224014e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x18224015a: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x182240169: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x182240178: sub rsi, rax
    rsi = t1;

    // 0x18224019c: setb r13b
    r13 = t2;

    // 0x1822401b7: mov r8, rdi
    r8 = v2882;

    // 0x1822401ea: or rcx, r9
    rcx = v2847;

    // 0x1822401ed: imul rsi, rcx
    rsi = v2822;

    // 0x182240205: mov rdi, rdx
    rdi = v2805;

    // 0x18224020b: mov rdx, rdi
    rdx = v2986;

    // 0x182240211: mov r8, rdx
    r8 = v2996;

    // 0x182240239: mov rdx, qword ptr [r12 + 0x68]
    rdx = v2050;

    // 0x18224023e: add rdx, rdi
    rdx = t3;

    // 0x182240245: mov rdx, qword ptr [r12 + 0x160]
    rdx = v2048;

    // 0x18224024d: add rdx, r8
    rdx = t4;

    // 0x182240254: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x18224025f: mov rdi, qword ptr [r12 + 8]
    rdi = v2056;

    // 0x182240271: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2049;

    // 0x18224027a: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2053;

    // 0x182240283: mov rdx, qword ptr [r12 + 0xd8]
    rdx = v2059;

    // 0x18224028f: mov rdx, qword ptr [r12 + 0x130]
    rdx = v2057;

    // 0x18224029b: mov rdx, qword ptr [r12 + 0x168]
    rdx = v2051;

    // 0x1822402a7: mov rdx, qword ptr [r12 + 0x188]
    rdx = v2598;

    // 0x1822402b6: mov rdx, qword ptr [r12 + 0x190]
    rdx = v2652;

    // 0x1822402d5: mov r14, rsi
    r14 = v3217;

    // 0x1822402f0: or r8, r14
    r8 = v3232;

    // 0x1822402f3: mov r11, rsi
    r11 = v3217;

    // 0x182240316: or r10, r8
    r10 = v3321;

    // 0x18224032a: mov r8d, r13d
    r8 = t5;

    // 0x18224032d: mov r13, qword ptr [rbp - 8]
    r13 = v2914;

    // 0x182240331: or r8b, r13b
    r8 = t6;

    // 0x182240334: mov r14, rax
    r14 = v2820;

    // 0x18224033e: imul r14, r8
    r14 = v3369;

    // 0x182240351: or rsi, r11
    rsi = v3348;

    // 0x182240397: imul r15, r9
    r15 = v3472;

    // 0x18224039e: imul rsi, r9
    rsi = v3436;

    // 0x1822403a2: mov r15, r9
    r15 = v2847;

    // 0x1822403da: sub rdi, rax
    rdi = t7;

    // 0x1822403dd: imul rdi, rcx
    rdi = v3574;

    // 0x1822403e1: imul r10, r15
    r10 = v3566;

    // 0x18224040d: mov r10, rax
    r10 = v2820;

    // 0x182240423: imul r11, r8
    r11 = v3659;

    // 0x182240454: imul r14, r15
    r14 = v3698;

    // 0x182240490: imul r11, r15
    r11 = v3795;

    // 0x1822404dc: mov r9, qword ptr [rbp - 0x68]
    r9 = v2882;

    // 0x1822404e0: imul rsi, r9
    rsi = v3866;

    // 0x182240504: imul r11, r13
    r11 = v3907;

    // 0x18224052e: mov r13, r15
    r13 = v3514;

    // 0x182240531: imul r14, r15
    r14 = v3946;

    // 0x182240545: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3202;

    // 0x18224055c: imul r14, r8
    r14 = v4005;

    // 0x182240590: imul r15, r13
    r15 = v4044;

    // 0x182240594: mov rdx, r13
    rdx = v3970;

    // 0x18224059b: add r10, r15
    r10 = v4070;

    // 0x1822405ac: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3150;

    // 0x1822405b0: mov rsi, rdi
    rsi = v4108;

    // 0x1822405b3: sub rsi, rax
    rsi = t8;

    // 0x1822405b6: imul rsi, rcx
    rsi = v4112;

    // 0x1822405ba: mov rcx, qword ptr [rsi + rax]
    rcx = v3611;

    // 0x1822405d2: sub rax, rdi
    rax = t9;

    // 0x1822405d5: sub rax, r13
    rax = t10;

    // 0x1822405e2: add rcx, rax
    rcx = t11;

    // 0x1822405e5: imul rcx, r8
    rcx = v4164;

    // 0x1822405f9: sub rax, rcx
    rax = t12;

    // 0x182240606: add r8, rax
    r8 = t13;

    // 0x182240609: add r13, rdi
    r13 = t14;

    // 0x18224060c: add r13, rcx
    r13 = t15;

    // 0x18224060f: imul r8, rdx
    r8 = v4203;

    // 0x182240613: add r13, r8
    r13 = t16;

    // 0x182240620: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3176;

    // 0x182240624: mov rax, rdx
    rax = v4241;

    // 0x182240627: xor rax, rdi
    rax = t17;

    // 0x18224062a: imul rax, rdi
    rax = t18;

    // 0x18224062e: mov rcx, rax
    rcx = v4252;

    // 0x182240631: shr rcx, 0x3c
    rcx = t19;

    // 0x182240635: mov r8, rax
    r8 = v4252;

    // 0x182240638: shr r8, 0x20
    r8 = t20;

    // 0x18224063c: shr r8, cl
    r8 = t21;

    // 0x182240649: mov r11, rdx
    r11 = v4241;

    // 0x18224064c: xor r11, r10
    r11 = t22;

    // 0x18224064f: imul r11, r10
    r11 = t23;

    // 0x182240653: mov rcx, r11
    rcx = v4292;

    // 0x182240656: shr rcx, 0x3c
    rcx = t24;

    // 0x18224065a: mov r14, r11
    r14 = v4292;

    // 0x18224065d: shr r14, 0x20
    r14 = t25;

    // 0x182240661: shr r14, cl
    r14 = t26;

    // 0x182240664: xor r8, rax
    r8 = t27;

    // 0x182240667: xor r14, r11
    r14 = t28;

    // 0x18224066a: imul r14, r10
    r14 = t29;

    // 0x18224066e: imul r8, rdi
    r8 = t30;

    // 0x182240672: xor r14, r8
    r14 = t31;

    // 0x18224067f: add rax, r14
    rax = t32;

    // 0x18224068c: mov r11, rdx
    r11 = v4241;

    // 0x18224068f: xor r11, r10
    r11 = t33;

    // 0x182240692: imul r11, r10
    r11 = t34;

    // 0x182240696: mov rcx, r11
    rcx = v4371;

    // 0x182240699: shr rcx, 0x3c
    rcx = t35;

    // 0x18224069d: mov r14, r11
    r14 = v4371;

    // 0x1822406a0: shr r14, 0x20
    r14 = t36;

    // 0x1822406a4: shr r14, cl
    r14 = t37;

    // 0x1822406a7: xor r14, r11
    r14 = t38;

    // 0x1822406aa: imul r14, r10
    r14 = t39;

    // 0x1822406ae: xor r14, r8
    r14 = t40;

    // 0x1822406bb: xor r11, r14
    r11 = t41;

    // 0x1822406c8: mov r14, rdx
    r14 = v4241;

    // 0x1822406cb: xor r14, r10
    r14 = t42;

    // 0x1822406ce: imul r14, r10
    r14 = t43;

    // 0x1822406d2: mov rcx, r14
    rcx = v4438;

    // 0x1822406d5: shr rcx, 0x3c
    rcx = t44;

    // 0x1822406d9: mov r15, r14
    r15 = v4438;

    // 0x1822406dc: shr r15, 0x20
    r15 = t45;

    // 0x1822406e0: shr r15, cl
    r15 = t46;

    // 0x1822406e3: xor r15, r14
    r15 = t47;

    // 0x1822406e6: imul r15, r10
    r15 = t48;

    // 0x1822406ea: xor r15, r8
    r15 = t49;

    // 0x1822406f7: xor rcx, r15
    rcx = t50;

    // 0x1822406fd: or rcx, r11
    rcx = t51;

    // 0x182240700: sete r10b
    r10 = t52;

    // 0x18224070e: mov r14, rdx
    r14 = v4241;

    // 0x182240711: xor r14, r11
    r14 = t53;

    // 0x182240714: imul r14, r11
    r14 = t54;

    // 0x182240718: mov rcx, r14
    rcx = v4521;

    // 0x18224071b: shr rcx, 0x3c
    rcx = t55;

    // 0x18224071f: mov r15, r14
    r15 = v4521;

    // 0x182240722: shr r15, 0x20
    r15 = t56;

    // 0x182240726: shr r15, cl
    r15 = t57;

    // 0x182240729: xor r15, r14
    r15 = t58;

    // 0x18224072c: imul r15, r11
    r15 = t59;

    // 0x182240730: xor r15, r8
    r15 = t60;

    // 0x182240742: sete dl
    rdx = t61;

    // 0x18224074f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3124;

    // 0x182240753: mov r14, rsi
    r14 = v4589;

    // 0x18224075d: mov rcx, r14
    rcx = v4600;

    // 0x182240764: mov r11, r14
    r11 = v4600;

    // 0x18224076e: and edx, r10d
    rdx = t62;

    // 0x182240786: mov r14, rsi
    r14 = v4589;

    // 0x182240790: mov rcx, r14
    rcx = v4670;

    // 0x182240797: mov r8, r14
    r8 = v4670;

    // 0x1822407c2: mov r15, rsi
    r15 = v4589;

    // 0x1822407cc: mov rcx, r15
    rcx = v4737;

    // 0x1822407d3: mov r11, r15
    r11 = v4737;

    // 0x1822407f1: mov r15, rsi
    r15 = v4589;

    // 0x1822407fb: mov rcx, r15
    rcx = v4795;

    // 0x182240809: mov r12, r15
    r12 = v4795;

    // 0x18224083a: imul rax, rdx
    rax = t63;

    // 0x18224083e: mov r12, rbx
    r12 = v2818;

    // 0x182240844: mov r15, r9
    r15 = v3874;

    // 0x18224085b: sub r10, rax
    r10 = t64;

    // 0x18224085e: imul r10, rdx
    r10 = v4908;

    // 0x18224086a: mov r9, rdx
    r9 = v4934;

    // 0x182240877: mov r14, rsi
    r14 = v4589;

    // 0x182240881: mov rcx, r14
    rcx = v4949;

    // 0x182240888: mov rdx, r14
    rdx = v4949;

    // 0x1822408ad: add r10, rax
    r10 = t65;

    // 0x1822408b0: mov rcx, rdx
    rcx = v5007;

    // 0x1822408b3: sub rcx, r10
    rcx = t66;

    // 0x1822408c0: add rbx, rcx
    rbx = t67;

    // 0x1822408c7: add rbx, r10
    rbx = v5025;

    // 0x1822408d4: mov r11, rsi
    r11 = v4589;

    // 0x1822408de: mov rcx, r11
    rcx = v5076;

    // 0x1822408e5: mov r9, r11
    r9 = v5076;

    // 0x1822408f9: mov r15, rsi
    r15 = v4589;

    // 0x182240903: mov rcx, r15
    rcx = v5116;

    // 0x18224090a: mov r8, r15
    r8 = v5116;

    // 0x182240911: shr r8, cl
    r8 = v5131;

    // 0x182240925: mov r10, rsi
    r10 = v4589;

    // 0x18224092f: mov rcx, r10
    rcx = v5183;

    // 0x182240936: mov r11, r10
    r11 = v5183;

    // 0x182240971: mov r10, rsi
    r10 = v4589;

    // 0x182240974: mov r14, rsi
    r14 = v4589;

    // 0x18224097e: mov rcx, r10
    rcx = v5268;

    // 0x182240985: mov r11, r10
    r11 = v5268;

    // 0x1822409a6: mov rdx, qword ptr [rbp - 8]
    rdx = v2914;

    // 0x1822409ad: mov rax, r12
    rax = v4882;

    // 0x1822409c1: sub rdi, rbx
    rdi = t68;

    // 0x1822409cc: imul rdi, rsi
    rdi = v5350;

    // 0x1822409dd: mov rsi, rcx
    rsi = v5386;

    // 0x1822409f1: mov r10, r14
    r10 = v5259;

    // 0x1822409fb: mov rcx, r10
    rcx = v5417;

    // 0x182240a02: mov rdx, r10
    rdx = v5417;

    // 0x182240a1d: mov rcx, rdx
    rcx = v5457;

    // 0x182240a20: sub rcx, rbx
    rcx = t69;

    // 0x182240a23: sub rcx, rdi
    rcx = t70;

    // 0x182240a30: add r8, rcx
    r8 = t71;

    // 0x182240a3d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3176;

    // 0x182240a41: mov r11, rdx
    r11 = v5505;

    // 0x182240a44: xor r11, r10
    r11 = t72;

    // 0x182240a47: imul r11, r10
    r11 = t73;

    // 0x182240a4b: mov rcx, r11
    rcx = v5516;

    // 0x182240a4e: shr rcx, 0x3c
    rcx = t74;

    // 0x182240a52: mov r9, r11
    r9 = v5516;

    // 0x182240a55: shr r9, 0x20
    r9 = t75;

    // 0x182240a59: shr r9, cl
    r9 = t76;

    // 0x182240a5c: xor r9, r11
    r9 = t77;

    // 0x182240a69: mov r15, rdx
    r15 = v5505;

    // 0x182240a6c: xor r15, r14
    r15 = t78;

    // 0x182240a6f: imul r15, r14
    r15 = t79;

    // 0x182240a73: mov rcx, r15
    rcx = v5563;

    // 0x182240a76: shr rcx, 0x3c
    rcx = t80;

    // 0x182240a7a: mov r11, r15
    r11 = v5563;

    // 0x182240a7d: shr r11, 0x20
    r11 = t81;

    // 0x182240a81: shr r11, cl
    r11 = t82;

    // 0x182240a84: imul r9, r10
    r9 = t83;

    // 0x182240a88: xor r11, r15
    r11 = t84;

    // 0x182240a8b: imul r11, r14
    r11 = t85;

    // 0x182240a8f: xor r11, r9
    r11 = t86;

    // 0x182240a9c: mov r14, rdx
    r14 = v5505;

    // 0x182240a9f: mov r12, rdx
    r12 = v5505;

    // 0x182240aa2: xor r14, r10
    r14 = t87;

    // 0x182240aa5: imul r14, r10
    r14 = t88;

    // 0x182240aa9: mov rcx, r14
    rcx = v5627;

    // 0x182240aac: shr rcx, 0x3c
    rcx = t89;

    // 0x182240ab0: mov r15, r14
    r15 = v5627;

    // 0x182240ab3: shr r15, 0x20
    r15 = t90;

    // 0x182240ab7: shr r15, cl
    r15 = t91;

    // 0x182240ac4: xor rcx, r11
    rcx = t92;

    // 0x182240ac7: xor r15, r14
    r15 = t93;

    // 0x182240aca: imul r15, r10
    r15 = t94;

    // 0x182240ace: xor r15, r9
    r15 = t95;

    // 0x182240adb: xor r14, r15
    r14 = t96;

    // 0x182240ae5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3970;

    // 0x182240aec: lea r10, [rdi + r8]
    r10 = v5371;

    // 0x182240af0: add r10, rbx
    r10 = t97;

    // 0x182240afd: sub r11, r10
    r11 = t98;

    // 0x182240b08: imul r11, rsi
    r11 = v5719;

    // 0x182240b0c: or r14, rcx
    r14 = t99;

    // 0x182240b0f: sete r14b
    r14 = t100;

    // 0x182240b13: and r14b, dl
    r14 = t101;

    // 0x182240b20: mov r15, r12
    r15 = v5618;

    // 0x182240b23: mov rax, r12
    rax = v5618;

    // 0x182240b26: xor r15, rdx
    r15 = t102;

    // 0x182240b29: imul r15, rdx
    r15 = t103;

    // 0x182240b2d: mov rcx, r15
    rcx = v5773;

    // 0x182240b30: shr rcx, 0x3c
    rcx = t104;

    // 0x182240b34: mov r12, r15
    r12 = v5773;

    // 0x182240b37: shr r12, 0x20
    r12 = t105;

    // 0x182240b3b: shr r12, cl
    r12 = t106;

    // 0x182240b3e: xor r12, r15
    r12 = t107;

    // 0x182240b41: imul r12, rdx
    r12 = t108;

    // 0x182240b45: xor r12, r9
    r12 = t109;

    // 0x182240b5a: sete dl
    rdx = t110;

    // 0x182240b5d: movzx ecx, r14b
    rcx = t111;

    // 0x182240b61: and edx, ecx
    rdx = t112;

    // 0x182240b63: mov rsi, rdx
    rsi = v5839;

    // 0x182240b77: mov r14, rax
    r14 = v5764;

    // 0x182240b7a: mov r12, rax
    r12 = v5764;

    // 0x182240b7d: xor r14, rdx
    r14 = t113;

    // 0x182240b80: imul r14, rdx
    r14 = t114;

    // 0x182240b84: mov rcx, r14
    rcx = v5872;

    // 0x182240b87: shr rcx, 0x3c
    rcx = t115;

    // 0x182240b8b: mov r15, r14
    r15 = v5872;

    // 0x182240b8e: shr r15, 0x20
    r15 = t116;

    // 0x182240b92: shr r15, cl
    r15 = t117;

    // 0x182240b95: xor r15, r14
    r15 = t118;

    // 0x182240b98: imul r15, rdx
    r15 = t119;

    // 0x182240b9c: xor r15, r9
    r15 = t120;

    // 0x182240b9f: sub r15, rbx
    r15 = t121;

    // 0x182240ba2: sub r15, rdi
    r15 = t122;

    // 0x182240ba5: sub r15, r8
    r15 = v5927;

    // 0x182240ba8: sub r15, r11
    r15 = t123;

    // 0x182240bb5: add rax, r15
    rax = t124;

    // 0x182240bb8: add r10, qword ptr [rbp - 0xe8]
    r10 = t125;

    // 0x182240bbf: add r10, r11
    r10 = t126;

    // 0x182240bcc: add rcx, r10
    rcx = t127;

    // 0x182240bcf: imul rax, rsi
    rax = t128;

    // 0x182240bd3: add rcx, rax
    rcx = t129;

    // 0x182240c0e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4888;

    // 0x182240c15: imul rdx, rbx
    rdx = v6043;

    // 0x182240c20: mov r10, qword ptr [rbp - 0x40]
    r10 = v3079;

    // 0x182240c24: sub r10, rdx
    r10 = t130;

    // 0x182240c27: add r10, rax
    r10 = t131;

    // 0x182240c38: mov rax, qword ptr [rbp - 0x60]
    rax = v4882;

    // 0x182240c6e: mov rax, qword ptr [rbp - 0x68]
    rax = v5358;

    // 0x182240c76: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4124;

    // 0x182240c7d: sub r9, r12
    r9 = t132;

    // 0x182240c87: mov r8, qword ptr [rbp - 0x48]
    r8 = v3189;

    // 0x182240c8b: sub r8, r12
    r8 = t133;

    // 0x182240c8e: add r14, qword ptr [rbp - 0xd0]
    r14 = v3037;

    // 0x182240c95: mov r15, qword ptr [rbp - 0x20]
    r15 = v3124;

    // 0x182240c99: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3163;

    // 0x182240c9d: sub r15, rdi
    r15 = t134;

    // 0x182240ca4: mov rcx, rbx
    rcx = v6051;

    // 0x182240ca7: imul rcx, r15
    rcx = v6213;

    // 0x182240cab: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3137;

    // 0x182240caf: sub rsi, rdi
    rsi = t135;

    // 0x182240cb2: sub rsi, rcx
    rsi = t136;

    // 0x182240cb9: mov r12, qword ptr [rbp - 0x90]
    r12 = v4978;

    // 0x182240cd2: mov r15, r14
    r15 = v6201;

    // 0x182240cdc: imul r15, rbx
    r15 = v6288;

    // 0x182240ce7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3058;

    // 0x182240ceb: sub rsi, r15
    rsi = t137;

    // 0x182240cee: add rsi, rdi
    rsi = t138;

    // 0x182240d08: mov rdi, r9
    rdi = v6172;

    // 0x182240d0b: imul rdi, rbx
    rdi = v6381;

    // 0x182240d0f: mov r9, rbx
    r9 = v6051;

    // 0x182240d12: mov rsi, r8
    rsi = v6193;

    // 0x182240d15: sub rsi, rdi
    rsi = t139;

    // 0x182240d2a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5386;

    // 0x182240d31: or rdx, r13
    rdx = v6427;

    // 0x182240d34: or rdx, r12
    rdx = v6436;

    // 0x182240d3b: mov rbx, r12
    rbx = v6267;

    // 0x182240d48: imul rsi, qword ptr [rbp - 0x70]
    rsi = t140;

    // 0x182240d57: add rdx, rsi
    rdx = t141;

    // 0x182240d5a: imul rdx, r9
    rdx = v6471;

    // 0x182240d65: sub rsi, rdx
    rsi = t142;

    // 0x182240d72: add r12, rsi
    r12 = t143;

    // 0x182240d80: or rbx, r9
    rbx = v6387;

    // 0x182240d83: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2966;

    // 0x182240d9a: sub rsi, r12
    rsi = v6494;

    // 0x182240da7: add r8, rsi
    r8 = t144;

    // 0x182240daa: imul r8, rax
    r8 = v6564;

    // 0x182240db5: mov r12, rax
    r12 = v6159;

    // 0x182240db8: sub rsi, r8
    rsi = t145;

    // 0x182240dc5: add rax, rsi
    rax = t146;

    // 0x182240dd3: sub rsi, rax
    rsi = v6589;

    // 0x182240de0: add r8, rsi
    r8 = t147;

    // 0x182240de3: mov rax, qword ptr [rbp - 0x80]
    rax = v5727;

    // 0x182240de7: imul r8, rax
    r8 = v6632;

    // 0x182240df2: sub rsi, r8
    rsi = t148;

    // 0x182240dff: add r8, rsi
    r8 = t149;

    // 0x182240e02: mov r14, qword ptr [rbp - 0x128]
    r14 = v5839;

    // 0x182240e09: imul r8, r14
    r8 = t150;

    // 0x182240e14: or r14, rax
    r14 = t151;

    // 0x182240e2b: mov rdx, rax
    rdx = v6709;

    // 0x182240e35: mov r11, qword ptr [rbp - 0x78]
    r11 = t152;

    // 0x182240e39: mov rax, qword ptr [rbp - 0xc0]
    rax = v2996;

    // 0x182240e40: add r11, rax
    r11 = t153;

    // 0x182240e43: mov r8, rbx
    r8 = v6527;

    // 0x182240e46: imul r8, r11
    r8 = v6734;

    // 0x182240e4a: mov r10, r15
    r10 = v6546;

    // 0x182240e4d: sub r10, r8
    r10 = t154;

    // 0x182240e50: imul r10, r12
    r10 = v6750;

    // 0x182240e54: sub r11, r8
    r11 = t155;

    // 0x182240e57: sub r11, r10
    r11 = t156;

    // 0x182240e5e: add r8, rdx
    r8 = t157;

    // 0x182240e61: add r8, r10
    r8 = t158;

    // 0x182240e64: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3163;

    // 0x182240e68: add rdx, rcx
    rdx = t159;

    // 0x182240e6f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6269;

    // 0x182240e73: add rcx, rdx
    rcx = v6234;

    // 0x182240e76: mov r9, qword ptr [rbp - 0x20]
    r9 = v6213;

    // 0x182240e7a: sub r9, rcx
    r9 = t160;

    // 0x182240e7d: neg rcx
    rcx = t161;

    // 0x182240e80: imul rcx, r12
    rcx = v6846;

    // 0x182240e84: add rdx, rcx
    rdx = v6854;

    // 0x182240e8b: sub r9, rcx
    r9 = t162;

    // 0x182240e92: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6110;

    // 0x182240ead: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3767;

    // 0x182240eb7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6053;

    // 0x182240ec1: mov rax, qword ptr [rbp - 0x60]
    rax = v6366;

    // 0x182240ec5: sub r15, rax
    r15 = v6928;

    // 0x182240ec8: imul r15, r12
    r15 = v6938;

    // 0x182240ecc: mov r9, r12
    r9 = v6587;

    // 0x182240ecf: mov r10, qword ptr [rbp - 0x40]
    r10 = v6078;

    // 0x182240ed3: sub r10, rax
    r10 = v6952;

    // 0x182240ed6: sub r10, r15
    r10 = t163;

    // 0x182240ee4: sub rsi, rax
    rsi = v6985;

    // 0x182240eea: sub rsi, r10
    rsi = v7001;

    // 0x182240efe: mov rax, qword ptr [rbp - 0x38]
    rax = v3176;

    // 0x182240f02: add rax, rdi
    rax = t164;

    // 0x182240f09: mov rax, qword ptr [rbp - 8]
    rax = v6410;

    // 0x182240f0d: add rdi, rax
    rdi = v6383;

    // 0x182240f10: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6172;

    // 0x182240f17: sub r11, rdi
    r11 = t165;

    // 0x182240f1a: neg rdi
    rdi = t166;

    // 0x182240f1d: imul rdi, r12
    rdi = v7079;

    // 0x182240f21: add rax, rdi
    rax = v7087;

    // 0x182240f28: sub r11, rdi
    r11 = t167;

    // 0x182240f2b: mov rax, qword ptr [rbp - 0xc8]
    rax = v3202;

    // 0x182240f32: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3529;

    // 0x182240f49: mov rax, qword ptr [rbp - 0x28]
    rax = v6443;

    // 0x182240f4d: imul rax, rdi
    rax = v7132;

    // 0x182240f55: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6130;

    // 0x182240f6f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6248;

    // 0x182240f73: sub rsi, qword ptr [rbp - 0x18]
    rsi = t168;

    // 0x182240f77: mov rax, r13
    rax = v6434;

    // 0x182240f82: mov r10, qword ptr [rbp - 0x20]
    r10 = v6877;

    // 0x182240f86: sub r10, rsi
    r10 = v7212;

    // 0x182240f89: imul r10, r14
    r10 = t169;

    // 0x182240f8d: mov r13, rcx
    r13 = v6908;

    // 0x182240f90: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6307;

    // 0x182240f9a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6351;

    // 0x182240fa1: sub rcx, rsi
    rcx = v7230;

    // 0x182240fa4: imul rcx, r9
    rcx = v7240;

    // 0x182240fa8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6332;

    // 0x182240fac: sub rdx, rsi
    rdx = v7252;

    // 0x182240faf: mov r9, rsi
    r9 = v7238;

    // 0x182240fb2: sub rdx, rcx
    rdx = t170;

    // 0x182240fbd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6288;

    // 0x182240fc4: sub rsi, r9
    rsi = v7289;

    // 0x182240fca: sub rsi, rdx
    rsi = v7305;

    // 0x182240fcd: imul rsi, r14
    rsi = t171;

    // 0x182240fd5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7019;

    // 0x182240fd9: imul rdx, r14
    rdx = t172;

    // 0x182240fe1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6391;

    // 0x182240fe5: sub rdx, qword ptr [rbp - 8]
    rdx = t173;

    // 0x182240ff1: sub r11, rdx
    r11 = v7110;

    // 0x182240ff4: imul r11, r14
    r11 = t174;

    // 0x182240ff8: imul r12, r14
    r12 = t175;

    // 0x182240ffc: mov rsi, r14
    rsi = v6692;

    // 0x182240fff: or rsi, rax
    rsi = v7394;

    // 0x182241002: mov rax, qword ptr [rbp - 0x78]
    rax = v6770;

    // 0x182241006: imul rax, rsi
    rax = t176;

    // 0x18224100a: add r8, rax
    r8 = t177;

    // 0x18224100d: mov rax, qword ptr [rbp - 0x148]
    rax = v2673;

    // 0x182241014: mov r14, qword ptr [rbp - 0x130]
    r14 = v5991;

    // 0x182241022: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6807;

    // 0x182241026: add rdx, qword ptr [rbp - 0x18]
    rdx = t178;

    // 0x18224102a: add rdx, qword ptr [rbp - 0x50]
    rdx = v7445;

    // 0x18224102e: add r10, rdx
    r10 = t179;

    // 0x182241035: mov rdx, rax
    rdx = v7417;

    // 0x182241038: mov rax, qword ptr [rbp - 0x170]
    rax = v2792;

    // 0x182241049: add rax, rdi
    rax = t180;

    // 0x18224104c: add rax, qword ptr [rbp - 0xd0]
    rax = t181;

    // 0x182241053: imul rbx, rax
    rbx = v7494;

    // 0x182241057: sub r13, rbx
    r13 = t182;

    // 0x18224105a: imul r13, qword ptr [rbp - 0x68]
    r13 = v7506;

    // 0x18224105f: sub rax, rbx
    rax = t183;

    // 0x182241062: sub rax, r13
    rax = t184;

    // 0x182241065: imul rax, rsi
    rax = t185;

    // 0x182241069: mov rsi, rax
    rsi = v7534;

    // 0x182241084: add rbx, rax
    rbx = t186;

    // 0x182241087: add rbx, r13
    rbx = t187;

    // 0x18224108a: add rbx, rsi
    rbx = t188;

    // 0x182241091: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6307;

    // 0x18224109b: add rsi, r9
    rsi = v7262;

    // 0x18224109e: add rsi, rcx
    rsi = v7248;

    // 0x1822410a1: add rsi, qword ptr [rbp - 0x58]
    rsi = v7611;

    // 0x1822410a5: add rsi, qword ptr [rbp - 0x30]
    rsi = t189;

    // 0x1822410ad: mov rax, qword ptr [rbp - 0xb0]
    rax = v6053;

    // 0x1822410bb: add rax, qword ptr [rbp - 0x60]
    rax = v7648;

    // 0x1822410c2: add rax, qword ptr [rbp - 0x40]
    rax = v7664;

    // 0x1822410c6: add rax, qword ptr [rbp - 0x10]
    rax = t190;

    // 0x1822410d1: mov rax, qword ptr [rbp - 0x38]
    rax = v7040;

    // 0x1822410d5: add rax, qword ptr [rbp - 8]
    rax = t191;

    // 0x1822410d9: add rax, qword ptr [rbp - 0x48]
    rax = v7701;

    // 0x1822410dd: add r11, rax
    r11 = t192;

    // 0x1822410e7: mov rax, qword ptr [rbp - 0x28]
    rax = v7142;

    // 0x1822410f2: add rax, r12
    rax = v7390;

    // 0x1822410fc: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5007;

    // 0x182241103: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5457;

    // 0x182241129: mov rsi, rcx
    rsi = v7791;

    // 0x182241139: add rcx, rax
    rcx = v7803;

    // 0x18224114d: imul rax, qword ptr [rbp - 0x70]
    rax = t193;

    // 0x182241152: add rax, qword ptr [rbp - 0x158]
    rax = t194;

    // 0x182241159: add rax, qword ptr [rbp - 0x118]
    rax = t195;

    // 0x182241160: add rax, qword ptr [rbp - 0x108]
    rax = v7844;

    // 0x182241167: add rax, qword ptr [rbp - 0x90]
    rax = t196;

    // 0x18224116e: add rax, qword ptr [rbp - 0x88]
    rax = v7860;

    // 0x182241175: add rax, qword ptr [rbp - 0xf8]
    rax = t197;

    // 0x18224117c: add rax, qword ptr [rbp - 0xf0]
    rax = t198;

    // 0x18224118d: add rcx, rax
    rcx = t199;

    // 0x182241190: add rcx, r14
    rcx = t200;

    // 0x182241193: mov r12, rdx
    r12 = v7480;

    // 0x18224119d: pop rbp
    rbp = v2057;

    // 0x18221ca72: mov rsp, r12
    rsp = v7910;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v7409;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7461;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7574;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7627;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7680;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7717;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7746;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7992;

    // 0x18005c632: mov rsi, rdx
    rsi = v7946;

    // 0x18005c635: imul rsi, r11
    rsi = t201;

    // 0x18005c639: mov rax, rsi
    rax = v8058;

    // 0x18005c63c: shr rax, 0x20
    rax = t202;

    // 0x18005c640: mov rcx, rsi
    rcx = v8058;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t203;

    // 0x18005c647: shr rax, cl
    rax = t204;

    // 0x18005c64a: xor rax, rsi
    rax = t205;

    // 0x18005c64d: imul rax, r11
    rax = t206;

    // 0x18005c651: xor rax, rdx
    rax = t207;

    // 0x18005c65e: imul rdx, rax
    rdx = t208;

    // 0x18005c66c: xor rcx, rdx
    rcx = t209;

    // 0x18005c67e: imul rax, rdx
    rax = t210;

    // 0x18005c68c: xor rsi, rax
    rsi = t211;

    // 0x18005c68f: mov r11, rcx
    r11 = v8113;

    // 0x18005c697: mov rax, r11
    rax = v8143;

    // 0x18005c69a: mul r10
    rax = t212;
    rdx = t213;

    // 0x18005c69d: div r8
    rax = t214;
    rdx = t215;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t223;
    *(uint8_t*)0x7fff001fee6e = t224;
    *(uint8_t*)0x7fff001fee6d = t225;
    *(uint8_t*)0x7fff001fee6c = t226;
    *(uint8_t*)0x7fff001fee6b = t227;
    *(uint8_t*)0x7fff001fee6a = t228;
    *(uint8_t*)0x7fff001fee69 = t229;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t230;
    *(uint8_t*)0x7fff001fee76 = t231;
    *(uint8_t*)0x7fff001fee75 = t232;
    *(uint8_t*)0x7fff001fee74 = t233;
    *(uint8_t*)0x7fff001fee73 = t234;
    *(uint8_t*)0x7fff001fee72 = t235;
    *(uint8_t*)0x7fff001fee71 = t236;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t237;
    *(uint8_t*)0x7fff001fee7e = t238;
    *(uint8_t*)0x7fff001fee7d = t239;
    *(uint8_t*)0x7fff001fee7c = t240;
    *(uint8_t*)0x7fff001fee7b = t241;
    *(uint8_t*)0x7fff001fee7a = t242;
    *(uint8_t*)0x7fff001fee79 = t243;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t251;
    *(uint8_t*)0x7fff001feeae = t252;
    *(uint8_t*)0x7fff001feead = t253;
    *(uint8_t*)0x7fff001feeac = t254;
    *(uint8_t*)0x7fff001feeab = t255;
    *(uint8_t*)0x7fff001feeaa = t256;
    *(uint8_t*)0x7fff001feea9 = t257;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t258;
    *(uint8_t*)0x7fff001fef1e = t259;
    *(uint8_t*)0x7fff001fef1d = t260;
    *(uint8_t*)0x7fff001fef1c = t261;
    *(uint8_t*)0x7fff001fef1b = t262;
    *(uint8_t*)0x7fff001fef1a = t263;
    *(uint8_t*)0x7fff001fef19 = t264;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t265;
    *(uint8_t*)0x7fff001fef5e = t266;
    *(uint8_t*)0x7fff001fef5d = t267;
    *(uint8_t*)0x7fff001fef5c = t268;
    *(uint8_t*)0x7fff001fef5b = t269;
    *(uint8_t*)0x7fff001fef5a = t270;
    *(uint8_t*)0x7fff001fef59 = t271;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t272;
    *(uint8_t*)0x7fff001fef76 = t273;
    *(uint8_t*)0x7fff001fef75 = t274;
    *(uint8_t*)0x7fff001fef74 = t275;
    *(uint8_t*)0x7fff001fef73 = t276;
    *(uint8_t*)0x7fff001fef72 = t277;
    *(uint8_t*)0x7fff001fef71 = t278;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t279;
    *(uint8_t*)0x7fff001fefa6 = t280;
    *(uint8_t*)0x7fff001fefa5 = t281;
    *(uint8_t*)0x7fff001fefa4 = t282;
    *(uint8_t*)0x7fff001fefa3 = t283;
    *(uint8_t*)0x7fff001fefa2 = t284;
    *(uint8_t*)0x7fff001fefa1 = t285;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t286;
    *(uint8_t*)0x7fff001fefae = t287;
    *(uint8_t*)0x7fff001fefad = t288;
    *(uint8_t*)0x7fff001fefac = t289;
    *(uint8_t*)0x7fff001fefab = t290;
    *(uint8_t*)0x7fff001fefaa = t291;
    *(uint8_t*)0x7fff001fefa9 = t292;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221cfb5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c8530: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c8541: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182240143: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182240153: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t293;
    *(uint8_t*)0x7fff001fecc6 = t294;
    *(uint8_t*)0x7fff001fecc5 = t295;
    *(uint8_t*)0x7fff001fecc4 = t296;
    *(uint8_t*)0x7fff001fecc3 = t297;
    *(uint8_t*)0x7fff001fecc2 = t298;
    *(uint8_t*)0x7fff001fecc1 = t299;
    *(uint64_t*)0x7fff001fecc0 = v2792;

    // 0x182240162: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x182240188: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4d25d266f00416e;

    // 0x182240199: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x763c09b5c56a1931;

    // 0x1822401b0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x763c09b5c56a1932;

    // 0x1822401ba: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2882;

    // 0x1822401ca: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4cc3f6bd60dc5ada;

    // 0x1822401d1: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2914;

    // 0x1822401e1: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x4cc3f6bd60dc5ad9;

    // 0x1822401fe: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v2966;

    // 0x182240214: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0x64;
    *(uint8_t*)0x7fff001fed75 = 0x24;
    *(uint8_t*)0x7fff001fed74 = 0xe7;
    *(uint8_t*)0x7fff001fed73 = 0x34;
    *(uint8_t*)0x7fff001fed72 = 0xf5;
    *(uint8_t*)0x7fff001fed71 = 0xf4;
    *(uint64_t*)0x7fff001fed70 = v2996;

    // 0x182240228: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xd3;
    *(uint8_t*)0x7fff001fed5e = 0x99;
    *(uint8_t*)0x7fff001fed5d = 0xc6;
    *(uint8_t*)0x7fff001fed5c = 0xae;
    *(uint8_t*)0x7fff001fed5b = 0x2e;
    *(uint8_t*)0x7fff001fed5a = 0x7d;
    *(uint8_t*)0x7fff001fed59 = 0x5d;
    *(uint64_t*)0x7fff001fed58 = v3019;

    // 0x182240232: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x2c;
    *(uint8_t*)0x7fff001fed66 = 0x65;
    *(uint8_t*)0x7fff001fed65 = 0xb9;
    *(uint8_t*)0x7fff001fed64 = 0x52;
    *(uint8_t*)0x7fff001fed63 = 0xd1;
    *(uint8_t*)0x7fff001fed62 = 0x62;
    *(uint8_t*)0x7fff001fed61 = 0xb2;
    *(uint64_t*)0x7fff001fed60 = v3037;

    // 0x182240241: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t300;
    *(uint8_t*)0x7fff001fedde = t301;
    *(uint8_t*)0x7fff001feddd = t302;
    *(uint8_t*)0x7fff001feddc = t303;
    *(uint8_t*)0x7fff001feddb = t304;
    *(uint8_t*)0x7fff001fedda = t305;
    *(uint8_t*)0x7fff001fedd9 = t306;
    *(uint64_t*)0x7fff001fedd8 = v3058;

    // 0x182240250: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t307;
    *(uint8_t*)0x7fff001fedf6 = t308;
    *(uint8_t*)0x7fff001fedf5 = t309;
    *(uint8_t*)0x7fff001fedf4 = t310;
    *(uint8_t*)0x7fff001fedf3 = t311;
    *(uint8_t*)0x7fff001fedf2 = t312;
    *(uint8_t*)0x7fff001fedf1 = t313;
    *(uint64_t*)0x7fff001fedf0 = v3079;

    // 0x182240258: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x8;
    *(uint8_t*)0x7fff001fed4e = 0xd3;
    *(uint8_t*)0x7fff001fed4d = 0x80;
    *(uint8_t*)0x7fff001fed4c = 0x1a;
    *(uint8_t*)0x7fff001fed4b = 0x44;
    *(uint8_t*)0x7fff001fed4a = 0x4f;
    *(uint8_t*)0x7fff001fed49 = 0x9a;
    *(uint64_t*)0x7fff001fed48 = v3098;

    // 0x182240264: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t314;
    *(uint8_t*)0x7fff001fedbe = t315;
    *(uint8_t*)0x7fff001fedbd = t316;
    *(uint8_t*)0x7fff001fedbc = t317;
    *(uint8_t*)0x7fff001fedbb = t318;
    *(uint8_t*)0x7fff001fedba = t319;
    *(uint8_t*)0x7fff001fedb9 = t320;
    *(uint64_t*)0x7fff001fedb8 = v3111;

    // 0x18224026d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3124;

    // 0x182240276: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t321;
    *(uint8_t*)0x7fff001fede6 = t322;
    *(uint8_t*)0x7fff001fede5 = t323;
    *(uint8_t*)0x7fff001fede4 = t324;
    *(uint8_t*)0x7fff001fede3 = t325;
    *(uint8_t*)0x7fff001fede2 = t326;
    *(uint8_t*)0x7fff001fede1 = t327;
    *(uint64_t*)0x7fff001fede0 = v3137;

    // 0x18224027f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t328;
    *(uint8_t*)0x7fff001fedc6 = t329;
    *(uint8_t*)0x7fff001fedc5 = t330;
    *(uint8_t*)0x7fff001fedc4 = t331;
    *(uint8_t*)0x7fff001fedc3 = t332;
    *(uint8_t*)0x7fff001fedc2 = t333;
    *(uint8_t*)0x7fff001fedc1 = t334;
    *(uint64_t*)0x7fff001fedc0 = v3150;

    // 0x18224028b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v3163;

    // 0x182240297: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t342;
    *(uint8_t*)0x7fff001fedfe = t343;
    *(uint8_t*)0x7fff001fedfd = t344;
    *(uint8_t*)0x7fff001fedfc = t345;
    *(uint8_t*)0x7fff001fedfb = t346;
    *(uint8_t*)0x7fff001fedfa = t347;
    *(uint8_t*)0x7fff001fedf9 = t348;
    *(uint64_t*)0x7fff001fedf8 = v3176;

    // 0x1822402a3: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t349;
    *(uint8_t*)0x7fff001fedee = t350;
    *(uint8_t*)0x7fff001feded = t351;
    *(uint8_t*)0x7fff001fedec = t352;
    *(uint8_t*)0x7fff001fedeb = t353;
    *(uint8_t*)0x7fff001fedea = t354;
    *(uint8_t*)0x7fff001fede9 = t355;
    *(uint64_t*)0x7fff001fede8 = v3189;

    // 0x1822402af: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3202;

    // 0x1822402e2: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822402fa: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18224032a: mov r8d, r13d
    *(bytes<0>*)<sym> = t356;

    // 0x182240346: cmp r11, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822403a5: mov qword ptr [rsi + r10], r14
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x35;
    *(uint64_t*)0x18 = v3502;

    // 0x1822403c6: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0xfc;
    *(uint8_t*)0x7fff001fecd6 = 0xc7;
    *(uint8_t*)0x7fff001fecd5 = 0x23;
    *(uint8_t*)0x7fff001fecd4 = 0x18;
    *(uint8_t*)0x7fff001fecd3 = 0x54;
    *(uint8_t*)0x7fff001fecd2 = 0x19;
    *(uint8_t*)0x7fff001fecd1 = 0x7d;
    *(uint64_t*)0x7fff001fecd0 = v3529;

    // 0x1822403f2: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x1d;
    *(uint8_t*)0x7fff001fecce = 0xd;
    *(uint8_t*)0x7fff001feccd = 0xec;
    *(uint8_t*)0x7fff001feccc = 0xc1;
    *(uint8_t*)0x7fff001feccb = 0xa7;
    *(uint8_t*)0x7fff001fecca = 0xab;
    *(uint8_t*)0x7fff001fecc9 = 0x6f;
    *(uint64_t*)0x7fff001fecc8 = v3592;

    // 0x1822403fc: mov qword ptr [rdi + rax], r10
    *(uint8_t*)0x7 = 0xd1;
    *(uint8_t*)0x6 = 0xc;
    *(uint8_t*)0x5 = 0x82;
    *(uint8_t*)0x4 = 0xf8;
    *(uint8_t*)0x3 = 0xe7;
    *(uint8_t*)0x2 = 0x51;
    *(uint8_t*)0x1 = 0xa0;
    *(uint64_t*)0x0 = v3611;

    // 0x18224044a: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xbd;
    *(uint64_t*)0x7fff001fecd8 = v3215;

    // 0x182240468: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3747;

    // 0x182240479: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x1e;
    *(uint8_t*)0x7fff001fece6 = 0xe;
    *(uint8_t*)0x7fff001fece5 = 0x18;
    *(uint8_t*)0x7fff001fece4 = 0x17;
    *(uint8_t*)0x7fff001fece3 = 0x86;
    *(uint8_t*)0x7fff001fece2 = 0x53;
    *(uint8_t*)0x7fff001fece1 = 0xf5;
    *(uint64_t*)0x7fff001fece0 = v3767;

    // 0x1822404ae: mov qword ptr [r11 + rsi], r10
    *(uint8_t*)0x1821d3607 = 0x0;
    *(uint8_t*)0x1821d3606 = 0x0;
    *(uint8_t*)0x1821d3605 = 0x0;
    *(uint8_t*)0x1821d3604 = 0x0;
    *(uint8_t*)0x1821d3603 = 0x9e;
    *(uint8_t*)0x1821d3602 = 0x6b;
    *(uint8_t*)0x1821d3601 = 0xad;
    *(uint64_t*)0x1821d3600 = v3817;

    // 0x182240597: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3970;

    // 0x1822405a8: mov qword ptr [r11 + rsi], r10
    *(uint8_t*)0x1821d360f = 0x0;
    *(uint8_t*)0x1821d360e = 0x0;
    *(uint8_t*)0x1821d360d = 0x0;
    *(uint8_t*)0x1821d360c = 0x0;
    *(uint8_t*)0x1821d360b = 0x12;
    *(uint8_t*)0x1821d360a = 0x4d;
    *(uint8_t*)0x1821d3609 = 0x92;
    *(uint64_t*)0x1821d3608 = v4087;

    // 0x1822405be: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4124;

    // 0x18224073f: cmp r15, rcx
    *(bytes<0>*)<sym> = t357;

    // 0x18224076e: and edx, r10d
    *(bytes<0>*)<sym> = t358;

    // 0x182240771: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t359;
    *(uint8_t*)0x7fff001fedc6 = t360;
    *(uint8_t*)0x7fff001fedc5 = t361;
    *(uint8_t*)0x7fff001fedc4 = t362;
    *(uint8_t*)0x7fff001fedc3 = t363;
    *(uint8_t*)0x7fff001fedc2 = t364;
    *(uint8_t*)0x7fff001fedc1 = t365;
    *(uint64_t*)0x7fff001fedc0 = v4630;

    // 0x182240802: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x18224084a: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4888;

    // 0x182240895: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4978;

    // 0x1822408a6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x3e;
    *(uint8_t*)0x7fff001fecf6 = 0x92;
    *(uint8_t*)0x7fff001fecf5 = 0x8;
    *(uint8_t*)0x7fff001fecf4 = 0xf7;
    *(uint8_t*)0x7fff001fecf3 = 0xc7;
    *(uint8_t*)0x7fff001fecf2 = 0x94;
    *(uint8_t*)0x7fff001fecf1 = 0xdd;
    *(uint64_t*)0x7fff001fecf0 = v5007;

    // 0x1822409b0: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v4882;

    // 0x1822409c8: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5358;

    // 0x1822409e0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5386;

    // 0x182240a16: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xb3;
    *(uint8_t*)0x7fff001fecfe = 0x50;
    *(uint8_t*)0x7fff001fecfd = 0x22;
    *(uint8_t*)0x7fff001fecfc = 0x18;
    *(uint8_t*)0x7fff001fecfb = 0x71;
    *(uint8_t*)0x7fff001fecfa = 0xc0;
    *(uint8_t*)0x7fff001fecf9 = 0xec;
    *(uint64_t*)0x7fff001fecf8 = v5457;

    // 0x182240b04: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5727;

    // 0x182240b52: cmp r12, rcx
    *(bytes<0>*)<sym> = t366;

    // 0x182240b5d: movzx ecx, r14b
    *(bytes<0>*)<sym> = t367;
    *(bytes<0>*)<sym> = t368;

    // 0x182240b61: and edx, ecx
    *(bytes<0>*)<sym> = t369;

    // 0x182240b66: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t370;
    *(uint8_t*)0x7fff001fed0e = t371;
    *(uint8_t*)0x7fff001fed0d = t372;
    *(uint8_t*)0x7fff001fed0c = t373;
    *(uint8_t*)0x7fff001fed0b = t374;
    *(uint8_t*)0x7fff001fed0a = t375;
    *(uint8_t*)0x7fff001fed09 = t376;
    *(uint64_t*)0x7fff001fed08 = v5839;

    // 0x182240bd6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t377;
    *(uint8_t*)0x7fff001fed06 = t378;
    *(uint8_t*)0x7fff001fed05 = t379;
    *(uint8_t*)0x7fff001fed04 = t380;
    *(uint8_t*)0x7fff001fed03 = t381;
    *(uint8_t*)0x7fff001fed02 = t382;
    *(uint8_t*)0x7fff001fed01 = t383;
    *(uint64_t*)0x7fff001fed00 = v5991;

    // 0x182240c03: add qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t384;
    *(uint8_t*)0x7fff001fedbe = t385;
    *(uint8_t*)0x7fff001fedbd = t386;
    *(uint8_t*)0x7fff001fedbc = t387;
    *(uint8_t*)0x7fff001fedbb = t388;
    *(uint8_t*)0x7fff001fedba = t389;
    *(uint8_t*)0x7fff001fedb9 = t390;
    *(uint64_t*)0x7fff001fedb8 = t152;

    // 0x182240c19: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xe6;
    *(uint8_t*)0x7fff001fed86 = 0x2d;
    *(uint8_t*)0x7fff001fed85 = 0x2f;
    *(uint8_t*)0x7fff001fed84 = 0xb6;
    *(uint8_t*)0x7fff001fed83 = 0xfc;
    *(uint8_t*)0x7fff001fed82 = 0x26;
    *(uint8_t*)0x7fff001fed81 = 0xca;
    *(uint64_t*)0x7fff001fed80 = v6053;

    // 0x182240c2a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t391;
    *(uint8_t*)0x7fff001fedf6 = t392;
    *(uint8_t*)0x7fff001fedf5 = t393;
    *(uint8_t*)0x7fff001fedf4 = t394;
    *(uint8_t*)0x7fff001fedf3 = t395;
    *(uint8_t*)0x7fff001fedf2 = t396;
    *(uint8_t*)0x7fff001fedf1 = t397;
    *(uint64_t*)0x7fff001fedf0 = v6078;

    // 0x182240c4c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x80;
    *(uint8_t*)0x7fff001fed16 = 0xc3;
    *(uint8_t*)0x7fff001fed15 = 0xee;
    *(uint8_t*)0x7fff001fed14 = 0xf3;
    *(uint8_t*)0x7fff001fed13 = 0xc0;
    *(uint8_t*)0x7fff001fed12 = 0xce;
    *(uint8_t*)0x7fff001fed11 = 0x17;
    *(uint64_t*)0x7fff001fed10 = v6110;

    // 0x182240c60: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x79;
    *(uint8_t*)0x7fff001fed26 = 0xc0;
    *(uint8_t*)0x7fff001fed25 = 0x5f;
    *(uint8_t*)0x7fff001fed24 = 0x5;
    *(uint8_t*)0x7fff001fed23 = 0x7d;
    *(uint8_t*)0x7fff001fed22 = 0x66;
    *(uint8_t*)0x7fff001fed21 = 0x4e;
    *(uint64_t*)0x7fff001fed20 = v6130;

    // 0x182240c80: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t398;
    *(uint8_t*)0x7fff001fed96 = t399;
    *(uint8_t*)0x7fff001fed95 = t400;
    *(uint8_t*)0x7fff001fed94 = t401;
    *(uint8_t*)0x7fff001fed93 = t402;
    *(uint8_t*)0x7fff001fed92 = t403;
    *(uint8_t*)0x7fff001fed91 = t404;
    *(uint64_t*)0x7fff001fed90 = v6172;

    // 0x182240ca0: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t405;
    *(uint8_t*)0x7fff001fee16 = t406;
    *(uint8_t*)0x7fff001fee15 = t407;
    *(uint8_t*)0x7fff001fee14 = t408;
    *(uint8_t*)0x7fff001fee13 = t409;
    *(uint8_t*)0x7fff001fee12 = t410;
    *(uint8_t*)0x7fff001fee11 = t411;
    *(uint64_t*)0x7fff001fee10 = v6213;

    // 0x182240cb5: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t412;
    *(uint8_t*)0x7fff001fede6 = t413;
    *(uint8_t*)0x7fff001fede5 = t414;
    *(uint8_t*)0x7fff001fede4 = t415;
    *(uint8_t*)0x7fff001fede3 = t416;
    *(uint8_t*)0x7fff001fede2 = t417;
    *(uint8_t*)0x7fff001fede1 = t418;
    *(uint64_t*)0x7fff001fede0 = v6248;

    // 0x182240cc4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6269;

    // 0x182240cd8: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6288;

    // 0x182240ce0: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xa1;
    *(uint8_t*)0x7fff001fed8e = 0x62;
    *(uint8_t*)0x7fff001fed8d = 0x5e;
    *(uint8_t*)0x7fff001fed8c = 0xc6;
    *(uint8_t*)0x7fff001fed8b = 0xf4;
    *(uint8_t*)0x7fff001fed8a = 0x2c;
    *(uint8_t*)0x7fff001fed89 = 0xe4;
    *(uint64_t*)0x7fff001fed88 = v6307;

    // 0x182240cf1: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t419;
    *(uint8_t*)0x7fff001fedde = t420;
    *(uint8_t*)0x7fff001feddd = t421;
    *(uint8_t*)0x7fff001feddc = t422;
    *(uint8_t*)0x7fff001feddb = t423;
    *(uint8_t*)0x7fff001fedda = t424;
    *(uint8_t*)0x7fff001fedd9 = t425;
    *(uint64_t*)0x7fff001fedd8 = v6332;

    // 0x182240cf9: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6351;

    // 0x182240d04: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6366;

    // 0x182240d18: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t426;
    *(uint8_t*)0x7fff001fedee = t427;
    *(uint8_t*)0x7fff001feded = t428;
    *(uint8_t*)0x7fff001fedec = t429;
    *(uint8_t*)0x7fff001fedeb = t430;
    *(uint8_t*)0x7fff001fedea = t431;
    *(uint8_t*)0x7fff001fede9 = t432;
    *(uint64_t*)0x7fff001fede8 = v6391;

    // 0x182240d20: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6410;

    // 0x182240d37: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6443;

    // 0x182240d5e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t433;
    *(uint8_t*)0x7fff001fed1e = t434;
    *(uint8_t*)0x7fff001fed1d = t435;
    *(uint8_t*)0x7fff001fed1c = t436;
    *(uint8_t*)0x7fff001fed1b = t437;
    *(uint8_t*)0x7fff001fed1a = t438;
    *(uint8_t*)0x7fff001fed19 = t439;
    *(uint64_t*)0x7fff001fed18 = v6479;

    // 0x182240d79: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6512;

    // 0x182240dae: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t440;
    *(uint8_t*)0x7fff001feda6 = t441;
    *(uint8_t*)0x7fff001feda5 = t442;
    *(uint8_t*)0x7fff001feda4 = t443;
    *(uint8_t*)0x7fff001feda3 = t444;
    *(uint8_t*)0x7fff001feda2 = t445;
    *(uint8_t*)0x7fff001feda1 = t446;
    *(uint64_t*)0x7fff001feda0 = v6572;

    // 0x182240dcc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6607;

    // 0x182240deb: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t447;
    *(uint8_t*)0x7fff001fed3e = t448;
    *(uint8_t*)0x7fff001fed3d = t449;
    *(uint8_t*)0x7fff001fed3c = t450;
    *(uint8_t*)0x7fff001fed3b = t451;
    *(uint8_t*)0x7fff001fed3a = t452;
    *(uint8_t*)0x7fff001fed39 = t453;
    *(uint64_t*)0x7fff001fed38 = v6642;

    // 0x182240e0d: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t454;
    *(uint8_t*)0x7fff001fed46 = t455;
    *(uint8_t*)0x7fff001fed45 = t456;
    *(uint8_t*)0x7fff001fed44 = t457;
    *(uint8_t*)0x7fff001fed43 = t458;
    *(uint8_t*)0x7fff001fed42 = t459;
    *(uint8_t*)0x7fff001fed41 = t460;
    *(uint64_t*)0x7fff001fed40 = v6677;

    // 0x182240e2e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x66;
    *(uint8_t*)0x7fff001fed9e = 0x9d;
    *(uint8_t*)0x7fff001fed9d = 0xa2;
    *(uint8_t*)0x7fff001fed9c = 0x55;
    *(uint8_t*)0x7fff001fed9b = 0x4;
    *(uint8_t*)0x7fff001fed9a = 0xac;
    *(uint8_t*)0x7fff001fed99 = 0x94;
    *(uint64_t*)0x7fff001fed98 = v6709;

    // 0x182240e5a: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t461;
    *(uint8_t*)0x7fff001fedbe = t462;
    *(uint8_t*)0x7fff001fedbd = t463;
    *(uint8_t*)0x7fff001fedbc = t464;
    *(uint8_t*)0x7fff001fedbb = t465;
    *(uint8_t*)0x7fff001fedba = t466;
    *(uint8_t*)0x7fff001fedb9 = t467;
    *(uint64_t*)0x7fff001fedb8 = v6770;

    // 0x182240e6b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t468;
    *(uint8_t*)0x7fff001fedb6 = t469;
    *(uint8_t*)0x7fff001fedb5 = t470;
    *(uint8_t*)0x7fff001fedb4 = t471;
    *(uint8_t*)0x7fff001fedb3 = t472;
    *(uint8_t*)0x7fff001fedb2 = t473;
    *(uint8_t*)0x7fff001fedb1 = t474;
    *(uint64_t*)0x7fff001fedb0 = v6807;

    // 0x182240e87: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t475;
    *(uint8_t*)0x7fff001fee1e = t476;
    *(uint8_t*)0x7fff001fee1d = t477;
    *(uint8_t*)0x7fff001fee1c = t478;
    *(uint8_t*)0x7fff001fee1b = t479;
    *(uint8_t*)0x7fff001fee1a = t480;
    *(uint8_t*)0x7fff001fee19 = t481;
    *(uint64_t*)0x7fff001fee18 = v6858;

    // 0x182240e8e: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t482;
    *(uint8_t*)0x7fff001fee16 = t483;
    *(uint8_t*)0x7fff001fee15 = t484;
    *(uint8_t*)0x7fff001fee14 = t485;
    *(uint8_t*)0x7fff001fee13 = t486;
    *(uint8_t*)0x7fff001fee12 = t487;
    *(uint8_t*)0x7fff001fee11 = t488;
    *(uint64_t*)0x7fff001fee10 = v6877;

    // 0x182240edd: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6970;

    // 0x182240efa: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7019;

    // 0x182240f05: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t489;
    *(uint8_t*)0x7fff001fedfe = t490;
    *(uint8_t*)0x7fff001fedfd = t491;
    *(uint8_t*)0x7fff001fedfc = t492;
    *(uint8_t*)0x7fff001fedfb = t493;
    *(uint8_t*)0x7fff001fedfa = t494;
    *(uint8_t*)0x7fff001fedf9 = t495;
    *(uint64_t*)0x7fff001fedf8 = v7040;

    // 0x182240f24: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t496;
    *(uint8_t*)0x7fff001fee2e = t497;
    *(uint8_t*)0x7fff001fee2d = t498;
    *(uint8_t*)0x7fff001fee2c = t499;
    *(uint8_t*)0x7fff001fee2b = t500;
    *(uint8_t*)0x7fff001fee2a = t501;
    *(uint8_t*)0x7fff001fee29 = t502;
    *(uint64_t*)0x7fff001fee28 = v7091;

    // 0x182240f51: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xe2;
    *(uint8_t*)0x7fff001fee0e = 0xf2;
    *(uint8_t*)0x7fff001fee0d = 0x13;
    *(uint8_t*)0x7fff001fee0c = 0x3e;
    *(uint8_t*)0x7fff001fee0b = 0x58;
    *(uint8_t*)0x7fff001fee0a = 0x54;
    *(uint8_t*)0x7fff001fee09 = 0x90;
    *(uint64_t*)0x7fff001fee08 = v7142;

    // 0x182240f7e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7197;

    // 0x182240fb9: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7272;

    // 0x182240fd1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t503;
    *(uint8_t*)0x7fff001fee06 = t504;
    *(uint8_t*)0x7fff001fee05 = t505;
    *(uint8_t*)0x7fff001fee04 = t506;
    *(uint8_t*)0x7fff001fee03 = t507;
    *(uint8_t*)0x7fff001fee02 = t508;
    *(uint8_t*)0x7fff001fee01 = t509;
    *(uint64_t*)0x7fff001fee00 = v7321;

    // 0x182240fdd: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t510;
    *(uint8_t*)0x7fff001fee26 = t511;
    *(uint8_t*)0x7fff001fee25 = t512;
    *(uint8_t*)0x7fff001fee24 = t513;
    *(uint8_t*)0x7fff001fee23 = t514;
    *(uint8_t*)0x7fff001fee22 = t515;
    *(uint8_t*)0x7fff001fee21 = t516;
    *(uint64_t*)0x7fff001fee20 = v7338;

    // 0x182240fed: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7363;

    // 0x18224101b: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = t517;
    *(uint8_t*)0x7fff001fee46 = t518;
    *(uint8_t*)0x7fff001fee45 = t519;
    *(uint8_t*)0x7fff001fee44 = t520;
    *(uint8_t*)0x7fff001fee43 = t521;
    *(uint8_t*)0x7fff001fee42 = t522;
    *(uint8_t*)0x7fff001fee41 = t523;
    *(uint64_t*)0x7fff001fee40 = v7419;

    // 0x18224101e: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t524;
    *(uint8_t*)0x7fff001fee4e = t525;
    *(uint8_t*)0x7fff001fee4d = t526;
    *(uint8_t*)0x7fff001fee4c = t527;
    *(uint8_t*)0x7fff001fee4b = t528;
    *(uint8_t*)0x7fff001fee4a = t529;
    *(uint8_t*)0x7fff001fee49 = t530;
    *(uint64_t*)0x7fff001fee48 = v7409;

    // 0x182241031: mov qword ptr [rax + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t531;
    *(uint8_t*)0x7fff001fee76 = t532;
    *(uint8_t*)0x7fff001fee75 = t533;
    *(uint8_t*)0x7fff001fee74 = t534;
    *(uint8_t*)0x7fff001fee73 = t535;
    *(uint8_t*)0x7fff001fee72 = t536;
    *(uint8_t*)0x7fff001fee71 = t537;
    *(uint64_t*)0x7fff001fee70 = v7461;

    // 0x18224108d: mov qword ptr [rdx + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t538;
    *(uint8_t*)0x7fff001fee96 = t539;
    *(uint8_t*)0x7fff001fee95 = t540;
    *(uint8_t*)0x7fff001fee94 = t541;
    *(uint8_t*)0x7fff001fee93 = t542;
    *(uint8_t*)0x7fff001fee92 = t543;
    *(uint8_t*)0x7fff001fee91 = t544;
    *(uint64_t*)0x7fff001fee90 = v7574;

    // 0x1822410a9: mov qword ptr [rdx + 0x68], rsi
    *(uint8_t*)0x7fff001feeaf = t545;
    *(uint8_t*)0x7fff001feeae = t546;
    *(uint8_t*)0x7fff001feead = t547;
    *(uint8_t*)0x7fff001feeac = t548;
    *(uint8_t*)0x7fff001feeab = t549;
    *(uint8_t*)0x7fff001feeaa = t550;
    *(uint8_t*)0x7fff001feea9 = t551;
    *(uint64_t*)0x7fff001feea8 = v7627;

    // 0x1822410ca: mov qword ptr [rdx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t552;
    *(uint8_t*)0x7fff001fefa6 = t553;
    *(uint8_t*)0x7fff001fefa5 = t554;
    *(uint8_t*)0x7fff001fefa4 = t555;
    *(uint8_t*)0x7fff001fefa3 = t556;
    *(uint8_t*)0x7fff001fefa2 = t557;
    *(uint8_t*)0x7fff001fefa1 = t558;
    *(uint64_t*)0x7fff001fefa0 = v7680;

    // 0x1822410e0: mov qword ptr [rdx + 0x168], r11
    *(uint8_t*)0x7fff001fefaf = t559;
    *(uint8_t*)0x7fff001fefae = t560;
    *(uint8_t*)0x7fff001fefad = t561;
    *(uint8_t*)0x7fff001fefac = t562;
    *(uint8_t*)0x7fff001fefab = t563;
    *(uint8_t*)0x7fff001fefaa = t564;
    *(uint8_t*)0x7fff001fefa9 = t565;
    *(uint64_t*)0x7fff001fefa8 = v7717;

    // 0x1822410f5: mov qword ptr [rdx + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t566;
    *(uint8_t*)0x7fff001fefce = t567;
    *(uint8_t*)0x7fff001fefcd = t568;
    *(uint8_t*)0x7fff001fefcc = t569;
    *(uint8_t*)0x7fff001fefcb = t570;
    *(uint8_t*)0x7fff001fefca = t571;
    *(uint8_t*)0x7fff001fefc9 = t572;
    *(uint64_t*)0x7fff001fefc8 = v7746;

    // 0x18224113c: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xae;
    *(uint8_t*)0x7fff001fefde = 0x96;
    *(uint8_t*)0x7fff001fefdd = 0x63;
    *(uint8_t*)0x7fff001fefdc = 0x6f;
    *(uint8_t*)0x7fff001fefdb = 0xc1;
    *(uint8_t*)0x7fff001fefda = 0xa7;
    *(uint8_t*)0x7fff001fefd9 = 0xf6;
    *(uint64_t*)0x7fff001fefd8 = v7811;

    // 0x18221ca75: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x18221ca7a;

    // 0x18221ca82: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x18221ca87;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t573;
    *(uint8_t*)0x7fff001feff6 = t574;
    *(uint8_t*)0x7fff001feff5 = t575;
    *(uint8_t*)0x7fff001feff4 = t576;
    *(uint8_t*)0x7fff001feff3 = t577;
    *(uint8_t*)0x7fff001feff2 = t578;
    *(uint8_t*)0x7fff001feff1 = t579;
    *(uint64_t*)0x7fff001feff0 = v7982;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t580;
    *(uint8_t*)0x7fff001fefee = t581;
    *(uint8_t*)0x7fff001fefed = t582;
    *(uint8_t*)0x7fff001fefec = t583;
    *(uint8_t*)0x7fff001fefeb = t584;
    *(uint8_t*)0x7fff001fefea = t585;
    *(uint8_t*)0x7fff001fefe9 = t586;
    *(uint64_t*)0x7fff001fefe8 = v7972;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t587;
    *(uint8_t*)0x7fff001fefe6 = t588;
    *(uint8_t*)0x7fff001fefe5 = t589;
    *(uint8_t*)0x7fff001fefe4 = t590;
    *(uint8_t*)0x7fff001fefe3 = t591;
    *(uint8_t*)0x7fff001fefe2 = t592;
    *(uint8_t*)0x7fff001fefe1 = t593;
    *(uint64_t*)0x7fff001fefe0 = v7938;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7994;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t594;
```
