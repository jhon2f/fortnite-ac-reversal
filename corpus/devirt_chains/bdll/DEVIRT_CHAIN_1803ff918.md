# Devirtualized pseudocode — chain bdll_1803ff918

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ff918` |
| seed | `0xeb45ce12dd6e234d` |
| insns_emulated | `4000` |
| expected_insns | `1337` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1801f4999` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3060 |
| raw mem_writes | 2869 |
| stmts after lifting | 5929 |
| constant-only writes before fold | 3762 |
| constant-only writes after fold  | 3762 |
| byte-stores coalesced | 234 |
| stmts killed by DCE | 2612 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x59d36600a92434c0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff0
   rip = 0x1801f499d
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = zext<?>(v2953)
    t3 = concat(extract<63:8>(v2954), 0x0)
    t4 = zext<?>(v4411)
    t5 = zext<?>(v4416)
    t6 = zext<?>(v4433)
    t7 = zext<?>(v4436)
    t8 = (v4444 >> 0x1f)
    t9 = zext<?>(v4453)
   t10 = zext<?>(v4456)
   t11 = zext<?>(v4483)
   t12 = zext<?>(v4486)
   t13 = (v4487 << 0x1f)
   t14 = (v4437 | v4497)
   t15 = zext<?>(v4511)
   t16 = (v4519 >> 0x3e)
   t17 = zext<?>(v4536)
   t18 = concat(extract<63:8>(v4537), (extract<7:0>(v4521) + zext<?>(v4530)))
   t19 = (v4504 & v4547)
   t20 = (v4558 + v4549)
   t21 = zext<?>(v4575)
   t22 = (v4576 << 0x3e)
   t23 = (v4566 - v4405)
   t24 = (v4585 + v4578)
   t25 = (v4593 - v4366)
   t26 = zext<?>(v5463)
   t27 = zext<?>(v5466)
   t28 = zext<?>(v5482)
   t29 = (v5483 << 0x1f)
   t30 = (v5467 | v5493)
   t31 = zext<?>(v5507)
   t32 = concat(extract<63:8>(v4521), (extract<7:0>(v4521) + zext<?>(v5517)))
   t33 = zext<?>(v5532)
   t34 = (v5533 << 0x3e)
   t35 = (v5500 & v5542)
   t36 = (v5544 - v5408)
   t37 = (v5551 + v5535)
   t38 = (v5559 - v5457)
   t39 = (v8044 * v8046)
   t40 = -(v8064)
   t41 = (v8123 - v8064)
   t42 = (v8064 + v8106)
   t43 = (v8131 - v8106)
   t44 = (v8052 - v8139)
   t45 = (v8227 - v8229)
   t46 = -(v8229)
   t47 = (v8243 + v8229)
   t48 = (v8249 - v8243)
   t49 = (v8231 - v8243)
   t50 = (v8257 + v8275)
   t51 = (v8267 - v8275)
   t52 = (v8479 - v8475)
   t53 = (v8477 + v8491)
   t54 = (v8497 - v8516)
   t55 = (v8544 - v8491)
   t56 = (v8491 + v8552)
   t57 = (v8556 - v8552)
   t58 = (v8580 + v8572)
   t59 = (v8564 + 0x1)
   t60 = (v8481 - v8564)
   t61 = (v8590 + v8600)
   t62 = (v8592 - v8600)
   t63 = (v8710 - v8730)
   t64 = (v8742 + v8734)
   t65 = (v8720 - v8730)
   t66 = (v8752 + v8770)
   t67 = (v8760 - v8770)
   t68 = -(v8813)
   t69 = (v8841 * v8837)
   t70 = (v8904 * v8898)
   t71 = (v8906 + v8843)
   t72 = (v8839 * v8902)
   t73 = (v8924 * v8898)
   t74 = (v8926 + v8922)
   t75 = (v9765 * v9763)
   t76 = (v9771 >> 0x20)
   t77 = (v9780 >> 0x3c)
   t78 = (v9773 >> (zext<64>(extract<7:0>(v9782)) & 0x3f))
   t79 = (v9789 ^ v9767)
   t80 = (v9796 * v9763)
   t81 = (v9803 ^ v9761)
   t82 = (v9816 * v9807)
   t83 = (v9822 ^ v9818)
   t84 = zext<?>(v10883)
   t85 = (v11976 ^ v11974)
   t86 = (v11978 * v11974)
   t87 = (v11989 >> 0x3c)
   t88 = (v11998 >> 0x20)
   t89 = (v12000 >> (zext<64>(extract<7:0>(v11991)) & 0x3f))
   t90 = (v12007 ^ v11985)
   t91 = (v12023 ^ v12021)
   t92 = (v12025 * v12021)
   t93 = (v12036 >> 0x3c)
   t94 = (v12045 >> 0x20)
   t95 = (v12047 >> (zext<64>(extract<7:0>(v12038)) & 0x3f))
   t96 = (v12014 * v11974)
   t97 = (v12054 ^ v12032)
   t98 = (v12065 * v12021)
   t99 = (v12072 ^ v12061)
  t100 = (v12085 ^ v12083)
  t101 = (v12087 * v12083)
  t102 = (v12098 >> 0x3c)
  t103 = (v12107 >> 0x20)
  t104 = (v12109 >> (zext<64>(extract<7:0>(v12100)) & 0x3f))
  t105 = (v12123 ^ v12076)
  t106 = (v12116 ^ v12094)
  t107 = (v12143 * v12083)
  t108 = (v12150 ^ v12061)
  t109 = (v12161 ^ v12154)
  t110 = (v12185 ^ v12183)
  t111 = (v12187 * v12183)
  t112 = (v12198 >> 0x3c)
  t113 = (v12207 >> 0x20)
  t114 = (v12209 >> (zext<64>(extract<7:0>(v12200)) & 0x3f))
  t115 = (v12216 ^ v12194)
  t116 = (v12223 * v12183)
  t117 = (v12230 ^ v12061)
  t118 = (v12241 ^ v12234)
  t119 = (v12305 | v12125)
  t120 = (v12307 | v12250)
  t121 = concat(0x0, ((v12326 == 1) ? 0x1 : 0x0))
  t122 = (v10690 ^ v12330)
  t123 = (v12332 * v12330)
  t124 = (v12343 >> 0x3c)
  t125 = (v12352 >> 0x20)
  t126 = (v12354 >> (zext<64>(extract<7:0>(v12345)) & 0x3f))
  t127 = (v12361 ^ v12339)
  t128 = (v12392 * v12330)
  t129 = (v12399 ^ v12061)
  t130 = (v12426 + v12418)
  t131 = (v12881 ^ v12877)
  t132 = (v12883 * v12877)
  t133 = (v12894 >> 0x3c)
  t134 = (v12903 >> 0x20)
  t135 = (v12905 >> (zext<64>(extract<7:0>(v12896)) & 0x3f))
  t136 = (v12912 ^ v12890)
  t137 = (v12929 * v12877)
  t138 = (v12942 ^ v12940)
  t139 = (v12944 * v12940)
  t140 = (v12955 >> 0x3c)
  t141 = (v12964 >> 0x20)
  t142 = (v12966 >> (zext<64>(extract<7:0>(v12957)) & 0x3f))
  t143 = (v12973 ^ v12951)
  t144 = (v12980 * v12940)
  t145 = (v12987 ^ v12936)
  t146 = (v12998 ^ v12991)
  t147 = (v13009 ^ v13007)
  t148 = (v13013 * v13007)
  t149 = (v13024 >> 0x3c)
  t150 = (v13033 >> 0x20)
  t151 = (v13035 >> (zext<64>(extract<7:0>(v13026)) & 0x3f))
  t152 = (v13042 ^ v13020)
  t153 = (v13049 * v13007)
  t154 = (v13056 ^ v12936)
  t155 = (v13067 ^ v13060)
  t156 = (v13069 | v13000)
  t157 = concat(0xb0cf9c, ((v13133 == 1) ? 0x1 : 0x0))
  t158 = (v13139 ^ v13137)
  t159 = (v13143 * v13137)
  t160 = (v13154 >> 0x3c)
  t161 = (v13163 >> 0x20)
  t162 = (v13165 >> (zext<64>(extract<7:0>(v13156)) & 0x3f))
  t163 = (v13172 ^ v13150)
  t164 = (v13186 * v13137)
  t165 = (v13193 ^ v12936)
  t166 = concat(0x0, ((v13219 == 1) ? 0x1 : 0x0))
  t167 = (v13227 ^ v13225)
  t168 = (v13229 * v13225)
  t169 = (v13240 >> 0x3c)
  t170 = (v13249 >> 0x20)
  t171 = (v13251 >> (zext<64>(extract<7:0>(v13242)) & 0x3f))
  t172 = (v13258 ^ v13236)
  t173 = (v13274 * v13225)
  t174 = (v13281 ^ v12936)
  t175 = (v13337 + v13329)
  t176 = zext<?>(v13588)
  t177 = zext<?>(v13596)
  t178 = zext<?>(v13671)
  t179 = zext<?>(v13674)
  t180 = zext<?>(v13682)
  t181 = (v13599 >> 0x1b)
  t182 = zext<?>(v13704)
  t183 = zext<?>(v13707)
  t184 = zext<?>(v13724)
  t185 = zext<?>(v13727)
  t186 = concat(0x0, (((~(v13744) & ~(v13748)) == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((~(v13761) & ~(v13765)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v13769)
  t189 = zext<?>(v13780)
  t190 = zext<?>(v13788)
  t191 = zext<?>(v13797)
  t192 = zext<?>(v13806)
  t193 = (v13798 << 0x1b)
  t194 = (v13835 >> 0x36)
  t195 = zext<?>(v13846)
  t196 = concat(0x0, (((~(v13863) & ~(v13867)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v13871)
  t198 = concat(0x0, ((v13892 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v13896)
  t200 = zext<?>(v13904)
  t201 = concat(0x0, (((~(v13921) & ~(v13925)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v13929)
  t203 = zext<?>(v13938)
  t204 = concat(0x0, ((v13959 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v13963)
  t206 = zext<?>(v13971)
  t207 = zext<?>(v13979)
  t208 = zext<?>(v13988)
  t209 = zext<?>(v13997)
  t210 = zext<?>(v14006)
  t211 = (v14015 & v13821)
  t212 = (v14007 << 0x36)
  t213 = (v14017 | v14024)
  t214 = (v14443 | v12163)
  t215 = (v14458 - v14456)
  t216 = (v14445 | v12125)
  t217 = concat(0x0, ((v14482 == 0) ? 0x1 : 0x0))
  t218 = concat(0x0, (((v14482 == 0) ? 0x1 : 0x0) | 0x1))
  t219 = concat(0x0, ((((v14482 == 0) ? 0x1 : 0x0) | 0x1) & 0x95))
  t220 = zext<?>(v14575)
  t221 = (v14585 * v14578)
  t222 = (v14587 + v14456)
  t223 = (v14614 * v14578)
  t224 = (v14695 - v14671)
  t225 = (v14715 + v14713)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2247)
  t283 = extract<55:48>(v2247)
  t284 = extract<47:40>(v2247)
  t285 = extract<39:32>(v2247)
  t286 = extract<31:24>(v2247)
  t287 = extract<23:16>(v2247)
  t288 = extract<15:8>(v2247)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2805)
  t311 = extract<55:48>(v2805)
  t312 = extract<47:40>(v2805)
  t313 = extract<39:32>(v2805)
  t314 = extract<31:24>(v2805)
  t315 = extract<23:16>(v2805)
  t316 = extract<15:8>(v2805)
  t317 = extract<31:0>(v2917)
  t318 = extract<63:56>(v3009)
  t319 = extract<55:48>(v3009)
  t320 = extract<47:40>(v3009)
  t321 = extract<39:32>(v3009)
  t322 = extract<31:24>(v3009)
  t323 = extract<23:16>(v3009)
  t324 = extract<15:8>(v3009)
  t325 = extract<63:56>(v3022)
  t326 = extract<55:48>(v3022)
  t327 = extract<47:40>(v3022)
  t328 = extract<39:32>(v3022)
  t329 = extract<31:24>(v3022)
  t330 = extract<23:16>(v3022)
  t331 = extract<15:8>(v3022)
  t332 = extract<63:56>(v3035)
  t333 = extract<55:48>(v3035)
  t334 = extract<47:40>(v3035)
  t335 = extract<39:32>(v3035)
  t336 = extract<31:24>(v3035)
  t337 = extract<23:16>(v3035)
  t338 = extract<15:8>(v3035)
  t339 = extract<63:56>(v3048)
  t340 = extract<55:48>(v3048)
  t341 = extract<47:40>(v3048)
  t342 = extract<39:32>(v3048)
  t343 = extract<31:24>(v3048)
  t344 = extract<23:16>(v3048)
  t345 = extract<15:8>(v3048)
  t346 = extract<63:56>(v3061)
  t347 = extract<55:48>(v3061)
  t348 = extract<47:40>(v3061)
  t349 = extract<39:32>(v3061)
  t350 = extract<31:24>(v3061)
  t351 = extract<23:16>(v3061)
  t352 = extract<15:8>(v3061)
  t353 = extract<63:56>(v3074)
  t354 = extract<55:48>(v3074)
  t355 = extract<47:40>(v3074)
  t356 = extract<39:32>(v3074)
  t357 = extract<31:24>(v3074)
  t358 = extract<23:16>(v3074)
  t359 = extract<15:8>(v3074)
  t360 = extract<63:56>(v3100)
  t361 = extract<55:48>(v3100)
  t362 = extract<47:40>(v3100)
  t363 = extract<39:32>(v3100)
  t364 = extract<31:24>(v3100)
  t365 = extract<23:16>(v3100)
  t366 = extract<15:8>(v3100)
  t367 = extract<31:0>(v4409)
  t368 = (v4411 & 0x7fffffff)
  t369 = extract<31:24>(v4416)
  t370 = extract<23:16>(v4416)
  t371 = extract<15:8>(v4416)
  t372 = extract<31:0>((0x30 + v4409))
  t373 = (v4433 & 0x7fffffff)
  t374 = extract<31:0>(v4446)
  t375 = (v4453 & 0x7fffffff)
  t376 = extract<31:24>(v4456)
  t377 = extract<23:16>(v4456)
  t378 = extract<15:8>(v4456)
  t379 = (v4436 - v4416)
  t380 = (v4483 + zext<?>(v4477))
  t381 = (v4486 & 0x7fffffff)
  t382 = (v4511 - v4456)
  t383 = extract<31:0>(v4521)
  t384 = (extract<7:0>(v4521) + zext<?>(v4530))
  t385 = zext<?>(v4574)
  t386 = extract<31:0>((0x38 + v5461))
  t387 = (v5463 & 0x7fffffff)
  t388 = (v5466 - v4416)
  t389 = (extract<31:0>(v4446) + zext<?>(v5476))
  t390 = (v5482 & 0x7fffffff)
  t391 = (v5507 - v4456)
  t392 = (extract<7:0>(v4521) + zext<?>(v5517))
  t393 = zext<?>(v5531)
  t394 = extract<63:56>(v6263)
  t395 = extract<55:48>(v6263)
  t396 = extract<47:40>(v6263)
  t397 = extract<39:32>(v6263)
  t398 = extract<31:24>(v6263)
  t399 = extract<23:16>(v6263)
  t400 = extract<15:8>(v6263)
  t401 = extract<63:56>(v8306)
  t402 = extract<55:48>(v8306)
  t403 = extract<47:40>(v8306)
  t404 = extract<39:32>(v8306)
  t405 = extract<31:24>(v8306)
  t406 = extract<23:16>(v8306)
  t407 = extract<15:8>(v8306)
  t408 = extract<63:56>(v8794)
  t409 = extract<55:48>(v8794)
  t410 = extract<47:40>(v8794)
  t411 = extract<39:32>(v8794)
  t412 = extract<31:24>(v8794)
  t413 = extract<23:16>(v8794)
  t414 = extract<15:8>(v8794)
  t415 = extract<63:56>(v8219)
  t416 = extract<55:48>(v8219)
  t417 = extract<47:40>(v8219)
  t418 = extract<39:32>(v8219)
  t419 = extract<31:24>(v8219)
  t420 = extract<23:16>(v8219)
  t421 = extract<15:8>(v8219)
  t422 = extract<63:56>(v9139)
  t423 = extract<55:48>(v9139)
  t424 = extract<47:40>(v9139)
  t425 = extract<39:32>(v9139)
  t426 = extract<31:24>(v9139)
  t427 = extract<23:16>(v9139)
  t428 = extract<15:8>(v9139)
  t429 = extract<63:56>(v8654)
  t430 = extract<55:48>(v8654)
  t431 = extract<47:40>(v8654)
  t432 = extract<39:32>(v8654)
  t433 = extract<31:24>(v8654)
  t434 = extract<23:16>(v8654)
  t435 = extract<15:8>(v8654)
  t436 = extract<63:56>(v9163)
  t437 = extract<55:48>(v9163)
  t438 = extract<47:40>(v9163)
  t439 = extract<39:32>(v9163)
  t440 = extract<31:24>(v9163)
  t441 = extract<23:16>(v9163)
  t442 = extract<15:8>(v9163)
  t443 = extract<63:56>(v8829)
  t444 = extract<55:48>(v8829)
  t445 = extract<47:40>(v8829)
  t446 = extract<39:32>(v8829)
  t447 = extract<31:24>(v8829)
  t448 = extract<23:16>(v8829)
  t449 = extract<15:8>(v8829)
  t450 = extract<63:56>(v8992)
  t451 = extract<55:48>(v8992)
  t452 = extract<47:40>(v8992)
  t453 = extract<39:32>(v8992)
  t454 = extract<31:24>(v8992)
  t455 = extract<23:16>(v8992)
  t456 = extract<15:8>(v8992)
  t457 = extract<63:56>(v9599)
  t458 = extract<55:48>(v9599)
  t459 = extract<47:40>(v9599)
  t460 = extract<39:32>(v9599)
  t461 = extract<31:24>(v9599)
  t462 = extract<23:16>(v9599)
  t463 = extract<15:8>(v9599)
  t464 = extract<63:56>(v9603)
  t465 = extract<55:48>(v9603)
  t466 = extract<47:40>(v9603)
  t467 = extract<39:32>(v9603)
  t468 = extract<31:24>(v9603)
  t469 = extract<23:16>(v9603)
  t470 = extract<15:8>(v9603)
  t471 = extract<63:56>(v9623)
  t472 = extract<55:48>(v9623)
  t473 = extract<47:40>(v9623)
  t474 = extract<39:32>(v9623)
  t475 = extract<31:24>(v9623)
  t476 = extract<23:16>(v9623)
  t477 = extract<15:8>(v9623)
  t478 = extract<63:56>(v9619)
  t479 = extract<55:48>(v9619)
  t480 = extract<47:40>(v9619)
  t481 = extract<39:32>(v9619)
  t482 = extract<31:24>(v9619)
  t483 = extract<23:16>(v9619)
  t484 = extract<15:8>(v9619)
  t485 = extract<63:56>(v9577)
  t486 = extract<55:48>(v9577)
  t487 = extract<47:40>(v9577)
  t488 = extract<39:32>(v9577)
  t489 = extract<31:24>(v9577)
  t490 = extract<23:16>(v9577)
  t491 = extract<15:8>(v9577)
  t492 = extract<63:56>(v9633)
  t493 = extract<55:48>(v9633)
  t494 = extract<47:40>(v9633)
  t495 = extract<39:32>(v9633)
  t496 = extract<31:24>(v9633)
  t497 = extract<23:16>(v9633)
  t498 = extract<15:8>(v9633)
  t499 = extract<63:56>(v9611)
  t500 = extract<55:48>(v9611)
  t501 = extract<47:40>(v9611)
  t502 = extract<39:32>(v9611)
  t503 = extract<31:24>(v9611)
  t504 = extract<23:16>(v9611)
  t505 = extract<15:8>(v9611)
  t506 = -(v9824)
  t507 = extract<63:56>(v9759)
  t508 = extract<55:48>(v9759)
  t509 = extract<47:40>(v9759)
  t510 = extract<39:32>(v9759)
  t511 = extract<31:24>(v9759)
  t512 = extract<23:16>(v9759)
  t513 = extract<15:8>(v9759)
  t514 = (v9864 - 0xf)
  t515 = extract<63:56>(v9923)
  t516 = extract<55:48>(v9923)
  t517 = extract<47:40>(v9923)
  t518 = extract<39:32>(v9923)
  t519 = extract<31:24>(v9923)
  t520 = extract<23:16>(v9923)
  t521 = extract<15:8>(v9923)
  t522 = extract<63:56>(v9878)
  t523 = extract<55:48>(v9878)
  t524 = extract<47:40>(v9878)
  t525 = extract<39:32>(v9878)
  t526 = extract<31:24>(v9878)
  t527 = extract<23:16>(v9878)
  t528 = extract<15:8>(v9878)
  t529 = extract<63:56>(v9864)
  t530 = extract<55:48>(v9864)
  t531 = extract<47:40>(v9864)
  t532 = extract<39:32>(v9864)
  t533 = extract<31:24>(v9864)
  t534 = extract<23:16>(v9864)
  t535 = extract<15:8>(v9864)
  t536 = extract<63:56>(v10006)
  t537 = extract<55:48>(v10006)
  t538 = extract<47:40>(v10006)
  t539 = extract<39:32>(v10006)
  t540 = extract<31:24>(v10006)
  t541 = extract<23:16>(v10006)
  t542 = extract<15:8>(v10006)
  t543 = extract<63:56>(v9917)
  t544 = extract<55:48>(v9917)
  t545 = extract<47:40>(v9917)
  t546 = extract<39:32>(v9917)
  t547 = extract<31:24>(v9917)
  t548 = extract<23:16>(v9917)
  t549 = extract<15:8>(v9917)
  t550 = extract<63:56>(v9862)
  t551 = extract<55:48>(v9862)
  t552 = extract<47:40>(v9862)
  t553 = extract<39:32>(v9862)
  t554 = extract<31:24>(v9862)
  t555 = extract<23:16>(v9862)
  t556 = extract<15:8>(v9862)
  t557 = extract<63:56>(v9593)
  t558 = extract<55:48>(v9593)
  t559 = extract<47:40>(v9593)
  t560 = extract<39:32>(v9593)
  t561 = extract<31:24>(v9593)
  t562 = extract<23:16>(v9593)
  t563 = extract<15:8>(v9593)
  t564 = extract<63:56>(v9938)
  t565 = extract<55:48>(v9938)
  t566 = extract<47:40>(v9938)
  t567 = extract<39:32>(v9938)
  t568 = extract<31:24>(v9938)
  t569 = extract<23:16>(v9938)
  t570 = extract<15:8>(v9938)
  t571 = extract<63:56>(v9935)
  t572 = extract<55:48>(v9935)
  t573 = extract<47:40>(v9935)
  t574 = extract<39:32>(v9935)
  t575 = extract<31:24>(v9935)
  t576 = extract<23:16>(v9935)
  t577 = extract<15:8>(v9935)
  t578 = extract<63:56>(v10133)
  t579 = extract<55:48>(v10133)
  t580 = extract<47:40>(v10133)
  t581 = extract<39:32>(v10133)
  t582 = extract<31:24>(v10133)
  t583 = extract<23:16>(v10133)
  t584 = extract<15:8>(v10133)
  t585 = extract<63:56>(v10130)
  t586 = extract<55:48>(v10130)
  t587 = extract<47:40>(v10130)
  t588 = extract<39:32>(v10130)
  t589 = extract<31:24>(v10130)
  t590 = extract<23:16>(v10130)
  t591 = extract<15:8>(v10130)
  t592 = extract<63:56>(v9926)
  t593 = extract<55:48>(v9926)
  t594 = extract<47:40>(v9926)
  t595 = extract<39:32>(v9926)
  t596 = extract<31:24>(v9926)
  t597 = extract<23:16>(v9926)
  t598 = extract<15:8>(v9926)
  t599 = extract<63:56>(v9932)
  t600 = extract<55:48>(v9932)
  t601 = extract<47:40>(v9932)
  t602 = extract<39:32>(v9932)
  t603 = extract<31:24>(v9932)
  t604 = extract<23:16>(v9932)
  t605 = extract<15:8>(v9932)
  t606 = extract<63:56>(v10294)
  t607 = extract<55:48>(v10294)
  t608 = extract<47:40>(v10294)
  t609 = extract<39:32>(v10294)
  t610 = extract<31:24>(v10294)
  t611 = extract<23:16>(v10294)
  t612 = extract<15:8>(v10294)
  t613 = extract<63:56>(v9920)
  t614 = extract<55:48>(v9920)
  t615 = extract<47:40>(v9920)
  t616 = extract<39:32>(v9920)
  t617 = extract<31:24>(v9920)
  t618 = extract<23:16>(v9920)
  t619 = extract<15:8>(v9920)
  t620 = extract<63:56>(v10692)
  t621 = extract<55:48>(v10692)
  t622 = extract<47:40>(v10692)
  t623 = extract<39:32>(v10692)
  t624 = extract<31:24>(v10692)
  t625 = extract<23:16>(v10692)
  t626 = extract<15:8>(v10692)
  t627 = extract<63:56>(v10816)
  t628 = extract<55:48>(v10816)
  t629 = extract<47:40>(v10816)
  t630 = extract<39:32>(v10816)
  t631 = extract<31:24>(v10816)
  t632 = extract<23:16>(v10816)
  t633 = extract<15:8>(v10816)
  t634 = extract<63:56>(v10831)
  t635 = extract<55:48>(v10831)
  t636 = extract<47:40>(v10831)
  t637 = extract<39:32>(v10831)
  t638 = extract<31:24>(v10831)
  t639 = extract<23:16>(v10831)
  t640 = extract<15:8>(v10831)
  t641 = extract<63:56>(v10844)
  t642 = extract<55:48>(v10844)
  t643 = extract<47:40>(v10844)
  t644 = extract<39:32>(v10844)
  t645 = extract<31:24>(v10844)
  t646 = extract<23:16>(v10844)
  t647 = extract<15:8>(v10844)
  t648 = extract<63:56>(v10857)
  t649 = extract<55:48>(v10857)
  t650 = extract<47:40>(v10857)
  t651 = extract<39:32>(v10857)
  t652 = extract<31:24>(v10857)
  t653 = extract<23:16>(v10857)
  t654 = extract<15:8>(v10857)
  t655 = extract<31:0>(v10130)
  t656 = extract<63:56>(v10884)
  t657 = extract<55:48>(v10884)
  t658 = extract<47:40>(v10884)
  t659 = extract<39:32>(v10884)
  t660 = extract<63:56>(v10910)
  t661 = extract<55:48>(v10910)
  t662 = extract<47:40>(v10910)
  t663 = extract<39:32>(v10910)
  t664 = extract<31:24>(v10910)
  t665 = extract<23:16>(v10910)
  t666 = extract<15:8>(v10910)
  t667 = extract<63:56>(v12125)
  t668 = extract<55:48>(v12125)
  t669 = extract<47:40>(v12125)
  t670 = extract<39:32>(v12125)
  t671 = extract<31:24>(v12125)
  t672 = extract<23:16>(v12125)
  t673 = extract<15:8>(v12125)
  t674 = extract<63:56>(v12163)
  t675 = extract<55:48>(v12163)
  t676 = extract<47:40>(v12163)
  t677 = extract<39:32>(v12163)
  t678 = extract<31:24>(v12163)
  t679 = extract<23:16>(v12163)
  t680 = extract<15:8>(v12163)
  t681 = extract<63:56>(v12243)
  t682 = extract<55:48>(v12243)
  t683 = extract<47:40>(v12243)
  t684 = extract<39:32>(v12243)
  t685 = extract<31:24>(v12243)
  t686 = extract<23:16>(v12243)
  t687 = extract<15:8>(v12243)
  t688 = (v13197 - v13204)
  t689 = extract<63:56>(v13285)
  t690 = extract<55:48>(v13285)
  t691 = extract<47:40>(v13285)
  t692 = extract<39:32>(v13285)
  t693 = extract<31:24>(v13285)
  t694 = extract<23:16>(v13285)
  t695 = extract<15:8>(v13285)
  t696 = extract<31:0>(v13586)
  t697 = extract<63:56>(v13636)
  t698 = extract<55:48>(v13636)
  t699 = extract<47:40>(v13636)
  t700 = extract<39:32>(v13636)
  t701 = extract<31:24>(v13636)
  t702 = extract<23:16>(v13636)
  t703 = extract<15:8>(v13636)
  t704 = extract<31:0>(v13599)
  t705 = (v13671 & 0x7ffffff)
  t706 = (v13596 & 0x7ffffff)
  t707 = extract<31:0>(v13697)
  t708 = (v13704 & 0x7ffffff)
  t709 = (v13674 - v13682)
  t710 = -(v13682)
  t711 = (v13724 + extract<31:0>(v13750))
  t712 = (v13769 & 0x7ffffff)
  t713 = (v13769 - v13727)
  t714 = (v13788 - extract<31:0>(v13767))
  t715 = (0x7ffffff & v13797)
  t716 = extract<31:0>(v13837)
  t717 = (v13707 - v13780)
  t718 = extract<31:0>(v13750)
  t719 = (v13871 & 0x7ffffff)
  t720 = (extract<31:0>(v13894) & extract<31:0>(v13750))
  t721 = (v13896 | extract<31:0>(v13869))
  t722 = (v13806 - v13780)
  t723 = (v13727 + extract<31:0>(v13767))
  t724 = -(v13929)
  t725 = (v13938 & 0x7ffffff)
  t726 = (extract<31:0>(v13961) & extract<31:0>(v13767))
  t727 = (v13963 | extract<31:0>(v13927))
  t728 = (v13971 + v13846)
  t729 = (v13988 + v13904)
  t730 = (v13997 - v13979)
  t731 = ((((v14482 == 0) ? 0x1 : 0x0) | 0x1) & 0x95)
  t732 = zext<?>(v14574)
  t733 = extract<63:56>(v14591)
  t734 = extract<55:48>(v14591)
  t735 = extract<47:40>(v14591)
  t736 = extract<39:32>(v14591)
  t737 = extract<31:24>(v14591)
  t738 = extract<23:16>(v14591)
  t739 = extract<15:8>(v14591)
  t740 = extract<63:56>(v14626)
  t741 = extract<55:48>(v14626)
  t742 = extract<47:40>(v14626)
  t743 = extract<39:32>(v14626)
  t744 = extract<31:24>(v14626)
  t745 = extract<23:16>(v14626)
  t746 = extract<15:8>(v14626)
  t747 = extract<63:56>(v15026)
  t748 = extract<55:48>(v15026)
  t749 = extract<47:40>(v15026)
  t750 = extract<39:32>(v15026)
  t751 = extract<31:24>(v15026)
  t752 = extract<23:16>(v15026)
  t753 = extract<15:8>(v15026)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800ef69f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18121f5e1: mov rbp, rsp
    rbp = v2770;

    // 0x18121f5eb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18121f5f6: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18121f602: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18121f60a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18121f643: mov rdi, rsi
    rdi = v2862;

    // 0x18121f66e: setb bl
    rbx = t1;

    // 0x18121f67e: mov rdx, rax
    rdx = v2925;

    // 0x18121f691: mov edx, ebx
    rdx = t2;

    // 0x18121f693: or dl, dil
    rdx = t3;

    // 0x18121f69d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18121f6b0: add rcx, rsi
    rcx = v2993;

    // 0x18121f6b3: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18121f6bf: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18121f6ce: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x18121f6dd: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18121f6ec: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18121f6fb: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x18121f70a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18121f719: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x18121f771: mov r9, r15
    r9 = v3128;

    // 0x18121f774: xor r9, r8
    r9 = v3179;

    // 0x18121f77b: mov rcx, r9
    rcx = v3190;

    // 0x18121f782: mov rsi, r9
    rsi = v3190;

    // 0x18121f7aa: mov r8, r15
    r8 = v3128;

    // 0x18121f7ad: xor r8, rdi
    r8 = v3240;

    // 0x18121f7b4: mov rcx, r8
    rcx = v3251;

    // 0x18121f7bb: mov r9, r8
    r9 = v3251;

    // 0x18121f7e6: mov r10, r15
    r10 = v3128;

    // 0x18121f7e9: xor r10, r9
    r10 = v3307;

    // 0x18121f7f0: mov rcx, r10
    rcx = v3318;

    // 0x18121f7f7: mov r8, r10
    r8 = v3318;

    // 0x18121f815: mov r10, r15
    r10 = v3128;

    // 0x18121f818: xor r10, r9
    r10 = v3365;

    // 0x18121f81f: mov rcx, r10
    rcx = v3376;

    // 0x18121f826: mov r11, r10
    r11 = v3376;

    // 0x18121f86a: mov rsi, r15
    rsi = v3128;

    // 0x18121f883: sub r8, r15
    r8 = v3485;

    // 0x18121f889: mov rdi, r15
    rdi = v3128;

    // 0x18121f8ac: mov rsi, r15
    rsi = v3128;

    // 0x18121f8e4: imul rdx, rsi
    rdx = v3221;

    // 0x18121f8eb: mov r13, qword ptr [rbp - 0x18]
    r13 = v2894;

    // 0x18121f8ef: imul r9, r13
    r9 = v3664;

    // 0x18121f912: add rcx, rdx
    rcx = v3712;

    // 0x18121f92d: mov rsi, r9
    rsi = v3734;

    // 0x18121f930: xor rsi, rdx
    rsi = v3736;

    // 0x18121f937: mov rcx, rsi
    rcx = v3747;

    // 0x18121f93e: mov rax, rsi
    rax = v3747;

    // 0x18121f959: mov rdi, r9
    rdi = v3734;

    // 0x18121f95c: xor rdi, rsi
    rdi = v3787;

    // 0x18121f963: mov rcx, rdi
    rcx = v3798;

    // 0x18121f96a: mov rdx, rdi
    rdx = v3798;

    // 0x18121f988: mov rdi, r9
    rdi = v3734;

    // 0x18121f98b: xor rdi, rsi
    rdi = v3845;

    // 0x18121f992: mov rcx, rdi
    rcx = v3856;

    // 0x18121f999: mov r8, rdi
    r8 = v3856;

    // 0x18121f9d4: mov rdi, r9
    rdi = v3734;

    // 0x18121f9d7: xor rdi, rsi
    rdi = v3928;

    // 0x18121f9de: mov rcx, rdi
    rcx = v3939;

    // 0x18121f9e5: mov r8, rdi
    r8 = v3939;

    // 0x18121fa10: mov r15, r14
    r15 = v2820;

    // 0x18121fa2d: mov rdx, r9
    rdx = v3734;

    // 0x18121fa34: mov r10, rdx
    r10 = v4038;

    // 0x18121fa3e: mov r8, r9
    r8 = v3734;

    // 0x18121fa4d: mov rbx, r8
    rbx = v4060;

    // 0x18121fa6d: mov rdx, r9
    rdx = v3734;

    // 0x18121fadd: mov r10, rdx
    r10 = v4116;

    // 0x18121fb03: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3141;

    // 0x18121fb0b: imul rbx, rax
    rbx = v4364;

    // 0x18121fb2f: imul r14, r13
    r14 = v4397;

    // 0x18121fb33: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3100;

    // 0x18121fb37: mov r9d, edi
    r9 = t4;

    // 0x18121fb3f: and r9d, eax
    r9 = t5;

    // 0x18121fb42: mov r15d, r9d
    r15 = t5;

    // 0x18121fb49: lea r13d, [rdi + 0x30]
    r13 = t6;

    // 0x18121fb4d: and r13d, eax
    r13 = t7;

    // 0x18121fb50: mov r10, rdi
    r10 = v4409;

    // 0x18121fb53: shr r10, 0x1f
    r10 = t8;

    // 0x18121fb57: mov r9d, r10d
    r9 = t9;

    // 0x18121fb5a: and r9d, eax
    r9 = t10;

    // 0x18121fb5d: mov r11d, r9d
    r11 = t10;

    // 0x18121fb6d: mov eax, r10d
    rax = t11;

    // 0x18121fb70: adc eax, 0
    rax = t12;

    // 0x18121fb73: mov r15d, eax
    r15 = t12;

    // 0x18121fb76: shl rax, 0x1f
    rax = t13;

    // 0x18121fb7a: or r13, rax
    r13 = t14;

    // 0x18121fb7d: and r15d, r9d
    r15 = t15;

    // 0x18121fb80: mov r9, rdi
    r9 = v4409;

    // 0x18121fb83: shr r9, 0x3e
    r9 = t16;

    // 0x18121fb8a: mov r15d, r9d
    r15 = t17;

    // 0x18121fb8d: adc r15b, 0
    r15 = t18;

    // 0x18121fb9b: and r13, rax
    r13 = t19;

    // 0x18121fb9e: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x18121fba5: add rsi, r13
    rsi = t20;

    // 0x18121fba8: movzx r15d, r15b
    r15 = t21;

    // 0x18121fbac: shl r15, 0x3e
    r15 = t22;

    // 0x18121fbb0: sub rsi, r14
    rsi = t23;

    // 0x18121fbb3: add rsi, r15
    rsi = t24;

    // 0x18121fbb6: sub rsi, rbx
    rsi = t25;

    // 0x18121fbc7: add rcx, rsi
    rcx = v4625;

    // 0x18121fbf0: mov rdi, rax
    rdi = v4647;

    // 0x18121fc1e: mov rsi, r15
    rsi = v4746;

    // 0x18121fc6c: mov rdi, rdx
    rdi = v4116;

    // 0x18121fc6f: mov rax, rdx
    rax = v4116;

    // 0x18121fc72: xor rax, r13
    rax = v4849;

    // 0x18121fc79: mov rcx, rax
    rcx = v4862;

    // 0x18121fc80: mov r15, rax
    r15 = v4862;

    // 0x18121fc9e: mov r13, rdx
    r13 = v4116;

    // 0x18121fca1: xor r13, rax
    r13 = v4909;

    // 0x18121fca8: mov rcx, r13
    rcx = v4920;

    // 0x18121fcaf: mov rbx, r13
    rbx = v4920;

    // 0x18121fcb6: shr rbx, cl
    rbx = v4935;

    // 0x18121fcda: mov rax, rdi
    rax = v4851;

    // 0x18121fcdd: xor rax, rdx
    rax = v4976;

    // 0x18121fce4: mov rcx, rax
    rcx = v4987;

    // 0x18121fceb: mov r15, rax
    r15 = v4987;

    // 0x18121fd09: mov rax, rdi
    rax = v4851;

    // 0x18121fd0c: xor rax, rsi
    rax = v5034;

    // 0x18121fd13: mov rcx, rax
    rcx = v5045;

    // 0x18121fd1a: mov rdx, rax
    rdx = v5045;

    // 0x18121fda7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4060;

    // 0x18121fdc0: mov rax, qword ptr [rbp - 0xc8]
    rax = v4038;

    // 0x18121fde8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4349;

    // 0x18121fdf2: imul rcx, rsi
    rcx = v5119;

    // 0x18121fe03: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2820;

    // 0x18121fe17: mov r14, qword ptr [rbp - 0x58]
    r14 = v2818;

    // 0x18121fe1b: mov rax, r14
    rax = v5437;

    // 0x18121fe24: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5449;

    // 0x18121fe29: mov rax, qword ptr [rbp - 0x10]
    rax = v3100;

    // 0x18121fe2d: lea edi, [rax + 0x38]
    rdi = t26;

    // 0x18121fe30: and edi, r11d
    rdi = t27;

    // 0x18121fe36: adc r10d, 0
    r10 = t28;

    // 0x18121fe3a: mov eax, r10d
    rax = t28;

    // 0x18121fe3d: shl r10, 0x1f
    r10 = t29;

    // 0x18121fe41: or rdi, r10
    rdi = t30;

    // 0x18121fe44: and eax, r11d
    rax = t31;

    // 0x18121fe4a: adc r9b, 0
    r9 = t32;

    // 0x18121fe4e: movzx eax, r9b
    rax = t33;

    // 0x18121fe52: shl rax, 0x3e
    rax = t34;

    // 0x18121fe60: and rdi, r15
    rdi = t35;

    // 0x18121fe63: sub rdi, rcx
    rdi = t36;

    // 0x18121fe66: add rdi, rax
    rdi = t37;

    // 0x18121fe69: sub rdi, rdx
    rdi = t38;

    // 0x18121fe6f: mov r10, qword ptr [rbp - 0x20]
    r10 = v2862;

    // 0x18121fe88: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3141;

    // 0x18121fea1: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4647;

    // 0x18121feae: mov rcx, r12
    rcx = v5589;

    // 0x18121feb5: mov r8, rcx
    r8 = v5649;

    // 0x18121fedc: mov r8, qword ptr [rbp - 0x50]
    r8 = v4691;

    // 0x18121feea: or r13, r8
    r13 = v5726;

    // 0x18121fef2: mov r8, r12
    r8 = v5589;

    // 0x18121ff38: or r13, rcx
    r13 = v5848;

    // 0x18121ff45: mov rdi, r13
    rdi = v5862;

    // 0x18121ff48: xor rdi, rsi
    rdi = v5869;

    // 0x18121ff4f: mov rcx, rdi
    rcx = v5880;

    // 0x18121ff56: mov r8, rdi
    r8 = v5880;

    // 0x18121ff67: mov r9, r8
    r9 = v5916;

    // 0x18121ff74: mov rdi, r13
    rdi = v5862;

    // 0x18121ff77: xor rdi, rsi
    rdi = v5922;

    // 0x18121ff7e: mov rcx, rdi
    rcx = v5933;

    // 0x18121ff85: mov r8, rdi
    r8 = v5933;

    // 0x18121ff99: mov rbx, r9
    rbx = v5920;

    // 0x18121ffb3: mov r8, r13
    r8 = v5862;

    // 0x18121ffb6: xor r8, rsi
    r8 = v5991;

    // 0x18121ffbd: mov rcx, r8
    rcx = v6002;

    // 0x18121ffc4: mov r9, r8
    r9 = v6002;

    // 0x18121ffee: or rcx, rdi
    rcx = v5984;

    // 0x18121ffff: mov r8, r13
    r8 = v5862;

    // 0x181220002: xor r8, rdi
    r8 = v6085;

    // 0x181220009: mov rcx, r8
    rcx = v6096;

    // 0x181220010: mov r9, r8
    r9 = v6096;

    // 0x18122003b: mov rsi, rcx
    rsi = v6157;

    // 0x181220042: mov rcx, r14
    rcx = v5437;

    // 0x18122005f: imul rax, rsi
    rax = v5612;

    // 0x181220074: mov rdi, r12
    rdi = v5589;

    // 0x181220077: xor rdi, rax
    rdi = v6223;

    // 0x18122007e: mov rcx, rdi
    rcx = v6234;

    // 0x181220085: mov rsi, rdi
    rsi = v6234;

    // 0x18122008f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3100;

    // 0x1812200a8: mov rdi, r12
    rdi = v5589;

    // 0x1812200ab: xor rdi, rdx
    rdi = v6287;

    // 0x1812200b2: mov rcx, rdi
    rcx = v6298;

    // 0x1812200b9: mov rax, rdi
    rax = v6298;

    // 0x1812200e4: mov r8, r12
    r8 = v5589;

    // 0x1812200eb: xor r8, rdi
    r8 = v6354;

    // 0x1812200f2: mov rcx, r8
    rcx = v6376;

    // 0x1812200f9: mov rsi, r8
    rsi = v6376;

    // 0x181220117: xor r12, rdi
    r12 = v6423;

    // 0x18122011e: mov rcx, r12
    rcx = v6432;

    // 0x181220125: mov r9, r12
    r9 = v6432;

    // 0x18122013f: mov rdx, rcx
    rdx = v6470;

    // 0x18122017a: mov r14, qword ptr [rbp - 0x88]
    r14 = v3128;

    // 0x181220181: mov rdi, r14
    rdi = v6555;

    // 0x181220184: xor rdi, rdx
    rdi = v6553;

    // 0x18122018b: mov rcx, rdi
    rcx = v6566;

    // 0x181220192: mov rax, rdi
    rax = v6566;

    // 0x1812201a6: mov r9, r14
    r9 = v6555;

    // 0x1812201a9: xor r9, r8
    r9 = v6595;

    // 0x1812201b0: mov rcx, r9
    rcx = v6606;

    // 0x1812201b7: mov rsi, r9
    rsi = v6606;

    // 0x1812201df: mov r9, rcx
    r9 = v6666;

    // 0x1812201f0: mov rdx, r14
    rdx = v6555;

    // 0x1812201f3: xor rdx, rax
    rdx = v6686;

    // 0x1812201fa: mov rcx, rdx
    rcx = v6697;

    // 0x181220201: mov rdi, rdx
    rdi = v6697;

    // 0x181220222: mov rbx, rax
    rbx = v6746;

    // 0x181220229: mov rcx, r10
    rcx = v6551;

    // 0x181220247: imul r8, rcx
    r8 = v6788;

    // 0x18122024b: mov rax, qword ptr [rbp - 0x38]
    rax = v2820;

    // 0x181220251: mov r10, qword ptr [rbp - 0x18]
    r10 = v2894;

    // 0x18122026d: imul rdi, rcx
    rdi = v6820;

    // 0x18122027f: imul rax, rdx
    rax = v6828;

    // 0x181220283: mov r15, rax
    r15 = v6830;

    // 0x18122028d: mov rax, r9
    rax = v6673;

    // 0x1812202a0: mov r9, r14
    r9 = v6555;

    // 0x1812202a3: xor r9, rdx
    r9 = v6858;

    // 0x1812202aa: mov rcx, r9
    rcx = v6869;

    // 0x1812202b1: mov rbx, r9
    rbx = v6869;

    // 0x1812202c5: mov rdx, r10
    rdx = v6798;

    // 0x1812202ec: mov r11, rcx
    r11 = v6951;

    // 0x1812202fd: mov r10, r14
    r10 = v6555;

    // 0x181220300: xor r10, rax
    r10 = v6971;

    // 0x181220307: mov rcx, r10
    rcx = v6982;

    // 0x18122030e: mov r9, r10
    r9 = v6982;

    // 0x181220339: mov rax, rdx
    rax = v6916;

    // 0x181220349: sub rdi, r10
    rdi = v7039;

    // 0x181220353: mov rsi, rdi
    rsi = v7081;

    // 0x181220356: sub rsi, r12
    rsi = v7101;

    // 0x181220363: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3087;

    // 0x18122036a: mov rdx, r11
    rdx = v7113;

    // 0x18122036d: xor rdx, rbx
    rdx = v7111;

    // 0x181220374: mov rcx, rdx
    rcx = v7124;

    // 0x18122037b: mov rax, rdx
    rax = v7124;

    // 0x1812203a3: mov rsi, r11
    rsi = v7113;

    // 0x1812203a6: xor rsi, rdx
    rsi = v7174;

    // 0x1812203ad: mov rcx, rsi
    rcx = v7185;

    // 0x1812203b4: mov rbx, rsi
    rbx = v7185;

    // 0x1812203df: mov rdx, r11
    rdx = v7113;

    // 0x1812203e2: xor rdx, r9
    rdx = v7241;

    // 0x1812203e9: mov rcx, rdx
    rcx = v7252;

    // 0x1812203f0: mov rax, rdx
    rax = v7252;

    // 0x18122040e: xor r11, r14
    r11 = v7299;

    // 0x181220415: mov rcx, r11
    rcx = v7308;

    // 0x18122041c: mov r9, r11
    r9 = v7308;

    // 0x18122044d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2862;

    // 0x18122045d: mov r14, rdx
    r14 = v7391;

    // 0x181220470: mov rsi, rax
    rsi = v7417;

    // 0x18122047d: xor r13, rax
    r13 = v7426;

    // 0x181220484: mov rcx, r13
    rcx = v7435;

    // 0x18122048b: mov rdx, r13
    rdx = v7435;

    // 0x1812204aa: sub rdi, r12
    rdi = v7493;

    // 0x1812204ad: sub rdi, r15
    rdi = v7501;

    // 0x1812204cb: add r8, r10
    r8 = v7535;

    // 0x1812204ce: add r8, r12
    r8 = v7543;

    // 0x1812204d1: add r8, r15
    r8 = v7551;

    // 0x1812204e5: mov r13, rsi
    r13 = v7424;

    // 0x1812204e8: add rcx, rax
    rcx = v7569;

    // 0x1812204f7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5589;

    // 0x18122052d: mov r8, rdi
    r8 = v7695;

    // 0x181220534: or rax, r8
    rax = v7705;

    // 0x181220537: mov r9, qword ptr [rbp - 0x100]
    r9 = v5649;

    // 0x18122057a: or rax, rcx
    rax = v7791;

    // 0x18122057d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4647;

    // 0x181220598: mov r15, rsi
    r15 = v7814;

    // 0x1812205b1: mov r8, rdi
    r8 = v7903;

    // 0x1812205b8: or rcx, r8
    rcx = v7913;

    // 0x1812205bb: mov r10, qword ptr [rbp - 0x50]
    r10 = v4691;

    // 0x1812205c9: mov r11, r10
    r11 = v7929;

    // 0x1812205f5: or rcx, rdx
    rcx = v8001;

    // 0x1812205f8: sub rcx, rax
    rcx = v8015;

    // 0x1812205fb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5382;

    // 0x181220603: add rcx, rax
    rcx = v7807;

    // 0x181220610: mov rax, qword ptr [rbp - 0x138]
    rax = v2805;

    // 0x181220617: imul r9, rax
    r9 = t39;

    // 0x18122061b: sub r9, rcx
    r9 = v8048;

    // 0x18122061e: mov rsi, r9
    rsi = v8052;

    // 0x181220621: mov r8, qword ptr [rbp - 0x10]
    r8 = v6768;

    // 0x181220625: imul rsi, r8
    rsi = v8060;

    // 0x181220629: mov r12, qword ptr [rbp - 0x40]
    r12 = v6951;

    // 0x18122062d: or r12, qword ptr [rbp - 0x28]
    r12 = v6800;

    // 0x181220631: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7068;

    // 0x181220635: mov r10, rbx
    r10 = v8077;

    // 0x18122063b: mov rdi, r15
    rdi = v7858;

    // 0x18122063e: sub rdi, rcx
    rdi = v8088;

    // 0x181220641: sub rdi, rsi
    rdi = t40;

    // 0x181220644: imul rdi, r10
    rdi = v8098;

    // 0x181220648: mov r11, r10
    r11 = v8081;

    // 0x18122064f: sub rax, rcx
    rax = v8046;

    // 0x181220652: sub rax, rsi
    rax = t41;

    // 0x181220655: add rsi, rdi
    rsi = t42;

    // 0x181220658: sub rax, rdi
    rax = t43;

    // 0x18122065b: add rcx, rsi
    rcx = v8139;

    // 0x18122065e: sub r9, rsi
    r9 = t44;

    // 0x18122066c: add rcx, rax
    rcx = v8155;

    // 0x18122066f: sub r9, rax
    r9 = v8163;

    // 0x181220672: mov rdi, r13
    rdi = v7581;

    // 0x18122067d: add r9, rcx
    r9 = v8186;

    // 0x181220680: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3009;

    // 0x181220687: mov rax, qword ptr [rbp - 0x130]
    rax = v3074;

    // 0x18122068e: sub r13, rax
    r13 = t45;

    // 0x181220691: mov rcx, r8
    rcx = v8062;

    // 0x181220694: mov r10, r8
    r10 = v8062;

    // 0x181220697: imul rcx, r13
    rcx = v8231;

    // 0x18122069b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5589;

    // 0x18122069f: sub rsi, rax
    rsi = t46;

    // 0x1812206a2: lea r8, [rcx + rax]
    r8 = t47;

    // 0x1812206a6: sub rsi, rcx
    rsi = t48;

    // 0x1812206a9: sub r13, rcx
    r13 = t49;

    // 0x1812206ac: imul rsi, r11
    rsi = v8259;

    // 0x1812206b0: add r8, rsi
    r8 = t50;

    // 0x1812206b3: sub r13, rsi
    r13 = t51;

    // 0x1812206b6: or rdi, r14
    rdi = v7397;

    // 0x1812206bd: add r13, r8
    r13 = v8279;

    // 0x1812206c7: mov r13, qword ptr [rbp - 0x98]
    r13 = v4851;

    // 0x1812206df: mov rax, qword ptr [rbp - 0xd0]
    rax = v4060;

    // 0x1812206ef: or rsi, rax
    rsi = v8331;

    // 0x1812206f8: mov rax, qword ptr [rbp - 0xc8]
    rax = v4038;

    // 0x181220715: or rsi, rcx
    rsi = v8406;

    // 0x181220718: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5269;

    // 0x181220723: mov r8, qword ptr [rbp - 0x118]
    r8 = v5241;

    // 0x18122072a: or r8, rcx
    r8 = v8429;

    // 0x181220738: or r8, rcx
    r8 = v8438;

    // 0x18122073e: imul r8, rdx
    r8 = v8461;

    // 0x181220742: mov r11, rdx
    r11 = v8030;

    // 0x181220749: mov rax, r8
    rax = v8469;

    // 0x18122074c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3022;

    // 0x181220753: sub rdx, rcx
    rdx = t52;

    // 0x181220756: mov r8, r10
    r8 = v8241;

    // 0x181220759: imul r8, rdx
    r8 = v8481;

    // 0x18122075d: mov r10, r13
    r10 = v8325;

    // 0x18122076a: add rax, r8
    rax = t53;

    // 0x18122076d: sub r10, rax
    r10 = t54;

    // 0x181220770: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x181220774: mov r14, rax
    r14 = v8532;

    // 0x181220781: imul r10, r12
    r10 = v8524;

    // 0x181220785: sub r14, r8
    r14 = t55;

    // 0x181220788: add r8, r10
    r8 = t56;

    // 0x18122078b: sub r14, r10
    r14 = t57;

    // 0x181220798: add r10, r14
    r10 = t58;

    // 0x18122079b: lea r14, [r8 + rcx]
    r14 = t59;

    // 0x18122079f: sub rdx, r8
    rdx = t60;

    // 0x1812207a2: imul r10, rbx
    r10 = v8582;

    // 0x1812207a6: add r14, r10
    r14 = t61;

    // 0x1812207a9: sub rdx, r10
    rdx = t62;

    // 0x1812207ac: mov r15, qword ptr [rbp - 0x38]
    r15 = v2820;

    // 0x1812207b9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5589;

    // 0x1812207bd: mov r10, rbx
    r10 = v8639;

    // 0x1812207c7: add rdx, r14
    rdx = v8604;

    // 0x1812207ca: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4647;

    // 0x1812207d1: mov r8, r13
    r8 = v8662;

    // 0x1812207d7: sub r8, r10
    r8 = v8666;

    // 0x1812207de: add r8, r10
    r8 = v8643;

    // 0x1812207ee: sub rax, r8
    rax = v8532;

    // 0x1812207f4: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3035;

    // 0x1812207fb: sub r14, r8
    r14 = v8718;

    // 0x1812207fe: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6768;

    // 0x181220802: imul rcx, r14
    rcx = v8720;

    // 0x181220806: sub rax, rcx
    rax = t63;

    // 0x181220813: add r10, rax
    r10 = t64;

    // 0x181220816: add r8, rcx
    r8 = v8730;

    // 0x181220819: sub r14, rcx
    r14 = t65;

    // 0x18122081c: mov r11, qword ptr [rbp - 0x50]
    r11 = v8081;

    // 0x181220820: imul r10, r11
    r10 = v8744;

    // 0x181220824: add r8, r10
    r8 = t66;

    // 0x181220827: sub r14, r10
    r14 = t67;

    // 0x18122082e: add r14, r8
    r14 = v8774;

    // 0x181220838: mov rax, qword ptr [rbp - 0x148]
    rax = v3048;

    // 0x18122083f: mov r15, rbx
    r15 = v8639;

    // 0x181220842: sub r15, rax
    r15 = t68;

    // 0x181220849: add r15, rax
    r15 = v8813;

    // 0x181220856: mov r8, qword ptr [rbp - 0x150]
    r8 = v3061;

    // 0x18122085d: mov rcx, r8
    rcx = v8839;

    // 0x181220860: imul rcx, rbx
    rcx = t69;

    // 0x18122086f: mov rax, qword ptr [rbp - 0x80]
    rax = v6524;

    // 0x181220875: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4349;

    // 0x181220884: or r10, r11
    r10 = v8768;

    // 0x181220887: or r10, rax
    r10 = v8884;

    // 0x18122088a: imul r10, r8
    r10 = v8839;

    // 0x18122089c: imul rdi, r10
    rdi = t70;

    // 0x1812208a0: add rdi, rcx
    rdi = t71;

    // 0x1812208a3: imul r8, r11
    r8 = t72;

    // 0x1812208a7: mov rax, r8
    rax = v8918;

    // 0x1812208ae: imul r8, r10
    r8 = t73;

    // 0x1812208b2: add r8, rax
    r8 = t74;

    // 0x1812208c7: add rax, r8
    rax = v8930;

    // 0x1812208ca: add r13, r8
    r13 = v8930;

    // 0x1812208cd: mov r10, qword ptr [rbp - 0xf0]
    r10 = v7397;

    // 0x1812208d8: sub r13, rax
    r13 = v8956;

    // 0x1812208db: add rax, rdi
    rax = v8910;

    // 0x1812208de: mov r11, qword ptr [rbp - 0x60]
    r11 = v7581;

    // 0x1812208e6: add rax, r13
    rax = v8978;

    // 0x1812208e9: mov r8, qword ptr [rbp - 0x98]
    r8 = v8497;

    // 0x1812208f0: imul r8, qword ptr [rbp - 0x48]
    r8 = v9000;

    // 0x1812208f5: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3087;

    // 0x181220906: or r12, r10
    r12 = v8070;

    // 0x181220909: mov r14, qword ptr [rbp - 0x18]
    r14 = v7068;

    // 0x181220910: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6768;

    // 0x181220917: or r12, r11
    r12 = v9044;

    // 0x18122091e: add r12, rcx
    r12 = v9016;

    // 0x181220921: mov r8, qword ptr [rbp - 0x108]
    r8 = v6927;

    // 0x18122092c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2820;

    // 0x181220945: mov r8, qword ptr [rbp - 0x128]
    r8 = v2673;

    // 0x18122094c: mov r13, qword ptr [rbp - 0x88]
    r13 = v7583;

    // 0x18122095a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8306;

    // 0x18122096c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8794;

    // 0x18122098f: mov r12, r8
    r12 = v9113;

    // 0x1812209a6: mov rax, qword ptr [rbp - 0xd8]
    rax = v3647;

    // 0x1812209c6: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3113;

    // 0x1812209d5: add rcx, rdx
    rcx = v9281;

    // 0x1812209f7: add rcx, rax
    rcx = v9316;

    // 0x181220a0c: add rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x181220a24: add rdx, rcx
    rdx = v9350;

    // 0x181220a38: imul r8, rbx
    r8 = v9381;

    // 0x181220a46: imul rbx, r9
    rbx = v9387;

    // 0x181220a5f: imul rax, qword ptr [rbp - 0x28]
    rax = v9403;

    // 0x181220a79: sub r8, rsi
    r8 = v9409;

    // 0x181220a83: sub r8, rcx
    r8 = v9431;

    // 0x181220a97: sub r8, rdi
    r8 = v9451;

    // 0x181220aa4: add rax, rsi
    rax = v9493;

    // 0x181220aa7: add rax, rcx
    rax = v9501;

    // 0x181220aaa: add rax, rdi
    rax = v9509;

    // 0x181220aad: add rax, r8
    rax = v9517;

    // 0x181220ac7: pop rbp
    rbp = v2057;

    // 0x180390f13: mov rsp, r12
    rsp = v9209;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8219;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9139;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8654;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9163;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8829;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8992;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9062;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9291;

    // 0x180002790: mov rbx, r8
    rbx = v9583;

    // 0x180002793: mov rdi, rcx
    rdi = v9591;

    // 0x1800027a0: mov r8, rcx
    r8 = v9591;

    // 0x1800027a3: imul r8, rax
    r8 = t75;

    // 0x1800027a7: mov r13, r8
    r13 = v9767;

    // 0x1800027aa: shr r13, 0x20
    r13 = t76;

    // 0x1800027ae: mov rcx, r8
    rcx = v9767;

    // 0x1800027b1: shr rcx, 0x3c
    rcx = t77;

    // 0x1800027b5: shr r13, cl
    r13 = t78;

    // 0x1800027b8: xor r13, r8
    r13 = t79;

    // 0x1800027bb: imul r13, rax
    r13 = t80;

    // 0x1800027bf: xor r13, rdi
    r13 = t81;

    // 0x1800027d0: imul rax, r13
    rax = t82;

    // 0x1800027de: xor r15, rax
    r15 = t83;

    // 0x180002965: mov rdi, r9
    rdi = v9605;

    // 0x180002974: mov rcx, rdi
    rcx = v9840;

    // 0x180002977: mov r8, rbx
    r8 = v9759;

    // 0x180291f30: mov rax, rcx
    rax = v9862;

    // 0x180002987: pop rbx
    rbx = v9611;

    // 0x180002988: pop rbp
    rbp = v9633;

    // 0x180002989: pop rdi
    rdi = v9577;

    // 0x18000298a: pop rsi
    rsi = v9619;

    // 0x18000298b: pop r12
    r12 = v9613;

    // 0x18000298d: pop r13
    r13 = v9623;

    // 0x18000298f: pop r14
    r14 = v9603;

    // 0x180002991: pop r15
    r15 = v9599;

    // 0x180390143: pop rax
    rax = v9878;

    // 0x18039025e: pop rbx
    rbx = v9917;

    // 0x18039025f: pop rax
    rax = v10006;

    // 0x1803901b4: pop rax
    rax = v10133;

    // 0x18016d1ab: mov rax, qword ptr [r12]
    rax = v10560;

    // 0x180a55545: mov rbp, rsp
    rbp = v10653;

    // 0x180a5554f: mov rsi, r12
    rsi = v10556;

    // 0x180a55552: mov rax, qword ptr [r12]
    rax = v10593;

    // 0x180a5555d: mov r12, qword ptr [r12 + 8]
    r12 = v9923;

    // 0x180a55562: mov rax, qword ptr [rsi + 0x38]
    rax = v9864;

    // 0x180a5556a: mov r8, qword ptr [rsi + 0xc0]
    r8 = v10281;

    // 0x180a55571: mov rbx, qword ptr [rsi + 0x198]
    rbx = v10614;

    // 0x180a555b1: mov r10, rcx
    r10 = v10751;

    // 0x180a555b7: mov rdi, r10
    rdi = v10755;

    // 0x180a555ca: mov r14, qword ptr [rsi + 0x50]
    r14 = v10117;

    // 0x180a555d5: add rdx, r9
    rdx = v10789;

    // 0x180a555df: mov rax, qword ptr [rsi + 0x78]
    rax = v9862;

    // 0x180a555ee: mov rdi, qword ptr [rsi + 0x80]
    rdi = v9593;

    // 0x180a555fc: mov rdi, qword ptr [rsi + 0xa0]
    rdi = v9938;

    // 0x180a5560a: mov rax, qword ptr [rsi + 0xb8]
    rax = v9935;

    // 0x180a55615: mov rdi, qword ptr [rsi + 0xc8]
    rdi = v9894;

    // 0x180a55623: mov edi, dword ptr [rsi + 0xf0]
    rdi = t84;

    // 0x180a55630: mov rax, qword ptr [rsi + 0xf8]
    rax = v9929;

    // 0x180a5563b: mov rax, qword ptr [rsi + 0x170]
    rax = v10294;

    // 0x180a55665: mov rdx, r10
    rdx = v10755;

    // 0x180a5567f: add rdi, r9
    rdi = v10971;

    // 0x180a55692: mov r11, rcx
    r11 = v10996;

    // 0x180a556ea: mov rsi, rbx
    rsi = v10707;

    // 0x180a556fa: imul r9, r11
    r9 = v11016;

    // 0x180a5573d: imul r9, r11
    r9 = v11176;

    // 0x180a55769: mov rdx, r14
    rdx = v10783;

    // 0x180a55793: add rcx, r9
    rcx = v11265;

    // 0x180a557bb: mov rdx, r10
    rdx = v10755;

    // 0x180a557c1: sub rdx, r9
    rdx = v11346;

    // 0x180a557d4: add rcx, r9
    rcx = v11372;

    // 0x180a557db: add rcx, r11
    rcx = v11380;

    // 0x180a557fd: mov rcx, r10
    rcx = v10755;

    // 0x180a5581a: imul r11, r9
    r11 = v11436;

    // 0x180a55851: mov rdi, rsi
    rdi = v11087;

    // 0x180a55868: imul rcx, r9
    rcx = v11555;

    // 0x180a5587c: mov r9, qword ptr [rbp - 0x20]
    r9 = v11045;

    // 0x180a55880: mov r10, r9
    r10 = v11585;

    // 0x180a55883: xor r10, r8
    r10 = v11583;

    // 0x180a5588a: mov rcx, r10
    rcx = v11596;

    // 0x180a55891: mov rax, r10
    rax = v11596;

    // 0x180a558a5: mov rbx, r9
    rbx = v11585;

    // 0x180a558a8: mov rsi, r9
    rsi = v11585;

    // 0x180a558ab: xor rbx, r11
    rbx = v11625;

    // 0x180a558b2: mov rcx, rbx
    rcx = v11638;

    // 0x180a558b9: mov r9, rbx
    r9 = v11638;

    // 0x180a558db: mov r11, rsi
    r11 = v11629;

    // 0x180a558de: xor r11, r10
    r11 = v11689;

    // 0x180a558e5: mov rcx, r11
    rcx = v11700;

    // 0x180a558ec: mov r8, r11
    r8 = v11700;

    // 0x180a5590a: mov r11, rsi
    r11 = v11629;

    // 0x180a5590d: mov r14, rsi
    r14 = v11629;

    // 0x180a55910: xor r11, r10
    r11 = v11747;

    // 0x180a55917: mov rcx, r11
    rcx = v11760;

    // 0x180a5591e: mov rbx, r11
    rbx = v11760;

    // 0x180a55980: xor r14, r11
    r14 = v11886;

    // 0x180a55987: mov rcx, r14
    rcx = v11895;

    // 0x180a5598e: mov r15, r14
    r15 = v11895;

    // 0x180a559c8: mov rbx, r12
    rbx = v10690;

    // 0x180a559cb: xor rbx, r11
    rbx = t85;

    // 0x180a559ce: imul rbx, r11
    rbx = t86;

    // 0x180a559d2: mov rcx, rbx
    rcx = v11985;

    // 0x180a559d5: shr rcx, 0x3c
    rcx = t87;

    // 0x180a559d9: mov r9, rbx
    r9 = v11985;

    // 0x180a559dc: shr r9, 0x20
    r9 = t88;

    // 0x180a559e0: shr r9, cl
    r9 = t89;

    // 0x180a559e3: xor r9, rbx
    r9 = t90;

    // 0x180a559f0: mov r15, r12
    r15 = v10690;

    // 0x180a559f3: xor r15, r14
    r15 = t91;

    // 0x180a559f6: imul r15, r14
    r15 = t92;

    // 0x180a559fa: mov rcx, r15
    rcx = v12032;

    // 0x180a559fd: shr rcx, 0x3c
    rcx = t93;

    // 0x180a55a01: mov rbx, r15
    rbx = v12032;

    // 0x180a55a04: shr rbx, 0x20
    rbx = t94;

    // 0x180a55a08: shr rbx, cl
    rbx = t95;

    // 0x180a55a0b: imul r9, r11
    r9 = t96;

    // 0x180a55a0f: xor rbx, r15
    rbx = t97;

    // 0x180a55a12: imul rbx, r14
    rbx = t98;

    // 0x180a55a16: xor rbx, r9
    rbx = t99;

    // 0x180a55a23: mov r14, r12
    r14 = v10690;

    // 0x180a55a26: xor r14, r11
    r14 = t100;

    // 0x180a55a29: imul r14, r11
    r14 = t101;

    // 0x180a55a2d: mov rcx, r14
    rcx = v12094;

    // 0x180a55a30: shr rcx, 0x3c
    rcx = t102;

    // 0x180a55a34: mov r15, r14
    r15 = v12094;

    // 0x180a55a37: shr r15, 0x20
    r15 = t103;

    // 0x180a55a3b: shr r15, cl
    r15 = t104;

    // 0x180a55a48: xor rax, rbx
    rax = t105;

    // 0x180a55a52: xor r15, r14
    r15 = t106;

    // 0x180a55a55: imul r15, r11
    r15 = t107;

    // 0x180a55a59: xor r15, r9
    r15 = t108;

    // 0x180a55a66: xor rcx, r15
    rcx = t109;

    // 0x180a55a69: mov rsi, rcx
    rsi = v12163;

    // 0x180a55a7d: mov rbx, r12
    rbx = v10690;

    // 0x180a55a80: xor rbx, r11
    rbx = t110;

    // 0x180a55a83: imul rbx, r11
    rbx = t111;

    // 0x180a55a87: mov rcx, rbx
    rcx = v12194;

    // 0x180a55a8a: shr rcx, 0x3c
    rcx = t112;

    // 0x180a55a8e: mov r14, rbx
    r14 = v12194;

    // 0x180a55a91: shr r14, 0x20
    r14 = t113;

    // 0x180a55a95: shr r14, cl
    r14 = t114;

    // 0x180a55a98: xor r14, rbx
    r14 = t115;

    // 0x180a55a9b: imul r14, r11
    r14 = t116;

    // 0x180a55a9f: xor r14, r9
    r14 = t117;

    // 0x180a55aac: xor rcx, r14
    rcx = t118;

    // 0x180a55aaf: mov rbx, rcx
    rbx = v12243;

    // 0x180a55ac0: mov r15, qword ptr [rbp - 0x68]
    r15 = v11087;

    // 0x180a55ad1: sub r11, r8
    r11 = v12278;

    // 0x180a55adf: mov rcx, rsi
    rcx = v12170;

    // 0x180a55ae2: or rcx, rax
    rcx = t119;

    // 0x180a55ae7: or rcx, rbx
    rcx = t120;

    // 0x180a55aea: sete al
    rax = t121;

    // 0x180a55af7: xor r12, rbx
    r12 = t122;

    // 0x180a55afa: imul r12, rbx
    r12 = t123;

    // 0x180a55afe: mov rcx, r12
    rcx = v12339;

    // 0x180a55b01: shr rcx, 0x3c
    rcx = t124;

    // 0x180a55b05: mov r14, r12
    r14 = v12339;

    // 0x180a55b08: shr r14, 0x20
    r14 = t125;

    // 0x180a55b0c: shr r14, cl
    r14 = t126;

    // 0x180a55b24: xor r14, r12
    r14 = t127;

    // 0x180a55b27: imul r14, rbx
    r14 = t128;

    // 0x180a55b2b: xor r14, r9
    r14 = t129;

    // 0x180a55b2e: add r11, r8
    r11 = v12263;

    // 0x180a55b31: sub r14, r11
    r14 = v12403;

    // 0x180a55b3e: add rdx, r14
    rdx = t130;

    // 0x180a55b45: add rdx, r11
    rdx = v12410;

    // 0x180a55b52: mov r13, qword ptr [rbp - 0x40]
    r13 = v11402;

    // 0x180a55b56: mov r8, r13
    r8 = v12450;

    // 0x180a55b59: xor r8, rax
    r8 = v12448;

    // 0x180a55b60: mov rcx, r8
    rcx = v12461;

    // 0x180a55b67: mov rsi, r8
    rsi = v12461;

    // 0x180a55b7e: mov r10, r13
    r10 = v12450;

    // 0x180a55b81: xor r10, r9
    r10 = v12497;

    // 0x180a55b88: mov rcx, r10
    rcx = v12508;

    // 0x180a55b8f: mov r8, r10
    r8 = v12508;

    // 0x180a55bb1: mov r9, r13
    r9 = v12450;

    // 0x180a55bb4: xor r9, rax
    r9 = v12559;

    // 0x180a55bbb: mov rcx, r9
    rcx = v12570;

    // 0x180a55bc2: mov r10, r9
    r10 = v12570;

    // 0x180a55bf3: mov r9, qword ptr [rbp - 0x18]
    r9 = v11075;

    // 0x180a55c04: sub r12, rdx
    r12 = v12646;

    // 0x180a55c25: mov r8, r13
    r8 = v12450;

    // 0x180a55c28: xor r8, rdi
    r8 = v12689;

    // 0x180a55c2f: mov rcx, r8
    rcx = v12700;

    // 0x180a55c36: mov r9, r8
    r9 = v12700;

    // 0x180a55c5d: mov r9, rdi
    r9 = v12764;

    // 0x180a55c6a: mov r8, r13
    r8 = v12450;

    // 0x180a55c6d: xor r8, rdi
    r8 = v12768;

    // 0x180a55c74: mov rcx, r8
    rcx = v12779;

    // 0x180a55c7b: mov r10, r8
    r10 = v12779;

    // 0x180a55c8b: mov rax, r9
    rax = v12810;

    // 0x180a55ca3: mov rdi, r10
    rdi = v12841;

    // 0x180a55ca6: sub rdi, rdx
    rdi = v12859;

    // 0x180a55ca9: sub rdi, r12
    rdi = v12861;

    // 0x180a55cb6: mov r11, qword ptr [rbp - 0x78]
    r11 = v10910;

    // 0x180a55cba: mov r10, r11
    r10 = v12879;

    // 0x180a55cbd: xor r10, r9
    r10 = t131;

    // 0x180a55cc0: imul r10, r9
    r10 = t132;

    // 0x180a55cc4: mov rcx, r10
    rcx = v12890;

    // 0x180a55cc7: shr rcx, 0x3c
    rcx = t133;

    // 0x180a55ccb: mov r8, r10
    r8 = v12890;

    // 0x180a55cce: shr r8, 0x20
    r8 = t134;

    // 0x180a55cd2: shr r8, cl
    r8 = t135;

    // 0x180a55ce2: xor r8, r10
    r8 = t136;

    // 0x180a55ce5: imul r8, r9
    r8 = t137;

    // 0x180a55cf3: mov r9, r11
    r9 = v12879;

    // 0x180a55cf6: xor r9, rdi
    r9 = t138;

    // 0x180a55cf9: imul r9, rdi
    r9 = t139;

    // 0x180a55cfd: mov rcx, r9
    rcx = v12951;

    // 0x180a55d00: shr rcx, 0x3c
    rcx = t140;

    // 0x180a55d04: mov r10, r9
    r10 = v12951;

    // 0x180a55d07: shr r10, 0x20
    r10 = t141;

    // 0x180a55d0b: shr r10, cl
    r10 = t142;

    // 0x180a55d0e: xor r10, r9
    r10 = t143;

    // 0x180a55d11: imul r10, rdi
    r10 = t144;

    // 0x180a55d15: xor r10, r8
    r10 = t145;

    // 0x180a55d22: xor r9, r10
    r9 = t146;

    // 0x180a55d2f: mov r10, r11
    r10 = v12879;

    // 0x180a55d32: mov r14, r11
    r14 = v12879;

    // 0x180a55d35: xor r10, rdi
    r10 = t147;

    // 0x180a55d38: imul r10, rdi
    r10 = t148;

    // 0x180a55d3c: mov rcx, r10
    rcx = v13020;

    // 0x180a55d3f: shr rcx, 0x3c
    rcx = t149;

    // 0x180a55d43: mov r11, r10
    r11 = v13020;

    // 0x180a55d46: shr r11, 0x20
    r11 = t150;

    // 0x180a55d4a: shr r11, cl
    r11 = t151;

    // 0x180a55d4d: xor r11, r10
    r11 = t152;

    // 0x180a55d50: imul r11, rdi
    r11 = t153;

    // 0x180a55d54: xor r11, r8
    r11 = t154;

    // 0x180a55d61: xor rcx, r11
    rcx = t155;

    // 0x180a55d6b: mov r15, qword ptr [rbp - 0x30]
    r15 = v11041;

    // 0x180a55d76: add rdi, rdx
    rdi = v12440;

    // 0x180a55d83: sub r10, rdi
    r10 = v13101;

    // 0x180a55d95: or rcx, r9
    rcx = t156;

    // 0x180a55d98: sete bl
    rbx = t157;

    // 0x180a55da5: mov r11, r14
    r11 = v13011;

    // 0x180a55da8: mov rax, r14
    rax = v13011;

    // 0x180a55dab: xor r11, r9
    r11 = t158;

    // 0x180a55dae: imul r11, r9
    r11 = t159;

    // 0x180a55db2: mov rcx, r11
    rcx = v13150;

    // 0x180a55db5: shr rcx, 0x3c
    rcx = t160;

    // 0x180a55db9: mov r14, r11
    r14 = v13150;

    // 0x180a55dbc: shr r14, 0x20
    r14 = t161;

    // 0x180a55dc0: shr r14, cl
    r14 = t162;

    // 0x180a55dc6: xor r14, r11
    r14 = t163;

    // 0x180a55dc9: imul r14, r9
    r14 = t164;

    // 0x180a55dcd: xor r14, r8
    r14 = t165;

    // 0x180a55de0: sete r9b
    r9 = t166;

    // 0x180a55de4: mov r14, r9
    r14 = v13221;

    // 0x180a55df1: mov r11, rax
    r11 = v13141;

    // 0x180a55df4: xor r11, r9
    r11 = t167;

    // 0x180a55df7: imul r11, r9
    r11 = t168;

    // 0x180a55dfb: mov rcx, r11
    rcx = v13236;

    // 0x180a55dfe: shr rcx, 0x3c
    rcx = t169;

    // 0x180a55e02: mov rax, r11
    rax = v13236;

    // 0x180a55e05: shr rax, 0x20
    rax = t170;

    // 0x180a55e09: shr rax, cl
    rax = t171;

    // 0x180a55e12: xor rax, r11
    rax = t172;

    // 0x180a55e15: imul rax, r9
    rax = t173;

    // 0x180a55e19: xor rax, r8
    rax = t174;

    // 0x180a55e20: mov rcx, rax
    rcx = v13285;

    // 0x180a55e23: sub rcx, rdx
    rcx = v13303;

    // 0x180a55e26: sub rcx, r12
    rcx = v13305;

    // 0x180a55e29: sub rcx, rsi
    rcx = v13313;

    // 0x180a55e2c: sub rcx, r10
    rcx = v13321;

    // 0x180a55e39: add rax, rcx
    rax = t175;

    // 0x180a55e3c: add rdi, qword ptr [rbp - 0x88]
    rdi = v10677;

    // 0x180a55e43: add rdi, r10
    rdi = v13347;

    // 0x180a55e5e: add rcx, rax
    rcx = v13365;

    // 0x180a55e68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v12374;

    // 0x180a55e6c: or rdi, qword ptr [rbp - 0x28]
    rdi = v12288;

    // 0x180a55e74: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10692;

    // 0x180a55e78: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10925;

    // 0x180a55e7c: sub rcx, rdx
    rcx = v13427;

    // 0x180a55e7f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11956;

    // 0x180a55e83: mov rax, rsi
    rax = v13439;

    // 0x180a55e8a: mov r8, rcx
    r8 = v13431;

    // 0x180a55e8d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10897;

    // 0x180a55e91: sub rcx, rdx
    rcx = v13449;

    // 0x180a55e94: sub rcx, rax
    rcx = v13451;

    // 0x180a55e97: sub r8, rax
    r8 = v13447;

    // 0x180a55e9a: add rax, rdx
    rax = v13429;

    // 0x180a55ea1: add rax, rcx
    rax = v13483;

    // 0x180a55ea4: sub r8, rcx
    r8 = v13467;

    // 0x180a55ea7: or r14, r13
    r14 = v13111;

    // 0x180a55eb1: mov rcx, r14
    rcx = v13503;

    // 0x180a55eb4: or rcx, qword ptr [rbp - 0x50]
    rcx = v12656;

    // 0x180a55ebc: or rcx, qword ptr [rbp - 0x18]
    rcx = v12810;

    // 0x180a55ec8: add r8, rax
    r8 = v13487;

    // 0x180a55ecf: mov r15, qword ptr [rbp - 0x40]
    r15 = v11402;

    // 0x180a55ed6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10857;

    // 0x180a55eda: or eax, ecx
    rax = t176;

    // 0x180a55edc: lea r10d, [r15 + rcx]
    r10 = t177;

    // 0x180a55ee0: mov rdx, rcx
    rdx = v13586;

    // 0x180a55ee3: mov ebx, r10d
    rbx = t177;

    // 0x180a55ee9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11045;

    // 0x180a55eed: mov r9, rcx
    r9 = v13611;

    // 0x180a55efa: mov rax, qword ptr [rbp - 0x10]
    rax = v10816;

    // 0x180a55efe: sub rax, rcx
    rax = v13634;

    // 0x180a55f05: mov r13, rsi
    r13 = v13439;

    // 0x180a55f0c: sub r9, r13
    r9 = v13615;

    // 0x180a55f14: mov r8d, edx
    r8 = t178;

    // 0x180a55f17: and r8d, esi
    r8 = t179;

    // 0x180a55f1a: and ebx, esi
    rbx = t180;

    // 0x180a55f1f: shr rdx, 0x1b
    rdx = t181;

    // 0x180a55f23: mov r14d, edx
    r14 = t182;

    // 0x180a55f26: and r14d, esi
    r14 = t183;

    // 0x180a55f29: mov rax, r15
    rax = v13582;

    // 0x180a55f30: lea r11d, [rax + rdx]
    r11 = t184;

    // 0x180a55f34: or edx, eax
    rdx = t185;

    // 0x180a55f3b: seta dil
    rdi = t186;

    // 0x180a55f45: seta r12b
    r12 = t187;

    // 0x180a55f49: add r11d, edi
    r11 = t188;

    // 0x180a55f4c: mov ebx, r11d
    rbx = t188;

    // 0x180a55f4f: and ebx, esi
    rbx = t189;

    // 0x180a55f51: sub r11d, edx
    r11 = t190;

    // 0x180a55f54: sub r11d, r12d
    r11 = t191;

    // 0x180a55f57: and esi, r11d
    rsi = t192;

    // 0x180a55f5a: shl r11, 0x1b
    r11 = t193;

    // 0x180a55f5e: or r10, r11
    r10 = v13814;

    // 0x180a55f65: mov r8, qword ptr [rbp - 0x60]
    r8 = v10857;

    // 0x180a55f69: shr r8, 0x36
    r8 = t194;

    // 0x180a55f70: or r11d, r8d
    r11 = t195;

    // 0x180a55f78: seta cl
    rcx = t196;

    // 0x180a55f7b: add eax, edi
    rax = t197;

    // 0x180a55f85: sete r14b
    r14 = t198;

    // 0x180a55f89: and r14d, edi
    r14 = t199;

    // 0x180a55f8c: or r14d, ecx
    r14 = t200;

    // 0x180a55f93: seta al
    rax = t201;

    // 0x180a55f96: add edx, r12d
    rdx = t202;

    // 0x180a55f99: neg edx
    rdx = t203;

    // 0x180a55fa3: sete cl
    rcx = t204;

    // 0x180a55fa6: and ecx, r12d
    rcx = t205;

    // 0x180a55fa9: or ecx, eax
    rcx = t206;

    // 0x180a55fab: add ecx, r11d
    rcx = t207;

    // 0x180a55fae: add r15d, r8d
    r15 = t208;

    // 0x180a55fb1: add r15d, r14d
    r15 = t209;

    // 0x180a55fb4: sub r15d, ecx
    r15 = t210;

    // 0x180a55fc1: and rbx, r10
    rbx = t211;

    // 0x180a55fc4: shl r15, 0x36
    r15 = t212;

    // 0x180a55fc8: or rbx, r15
    rbx = t213;

    // 0x180a55fcb: lea rax, [r9 + rbx]
    rax = v14031;

    // 0x180a55fcf: mov r12, qword ptr [rbp - 0x48]
    r12 = v13409;

    // 0x180a55fd7: add r13, rax
    r13 = v14042;

    // 0x180a55fda: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11402;

    // 0x180a55fde: add r9, rcx
    r9 = v14054;

    // 0x180a55fe1: sub r9, rax
    r9 = v14056;

    // 0x180a55fe4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13636;

    // 0x180a55fe8: sub rdx, r13
    rdx = v14072;

    // 0x180a55feb: mov rax, qword ptr [rbp - 0x20]
    rax = v11045;

    // 0x180a55fef: add rax, r13
    rax = v14046;

    // 0x180a55ff2: mov r14, qword ptr [rbp - 0x50]
    r14 = v12656;

    // 0x180a55ffa: add rax, r9
    rax = v14094;

    // 0x180a55ffd: sub rdx, r9
    rdx = v14074;

    // 0x180a56000: mov r15, qword ptr [rbp - 0x18]
    r15 = v12810;

    // 0x180a56004: mov r11, qword ptr [rbp - 0x90]
    r11 = v13503;

    // 0x180a5600b: or r11, r15
    r11 = v14114;

    // 0x180a56012: add rdx, rax
    rdx = v14098;

    // 0x180a56019: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10831;

    // 0x180a56020: mov rdx, rcx
    rdx = v14054;

    // 0x180a56023: sub r9, rcx
    r9 = v14148;

    // 0x180a56026: mov r8, qword ptr [rbp - 0x70]
    r8 = v11956;

    // 0x180a5602a: mov rcx, r8
    rcx = v14160;

    // 0x180a5603b: mov r13, qword ptr [rbp - 0x68]
    r13 = v11087;

    // 0x180a56042: add rdx, rcx
    rdx = v14164;

    // 0x180a56045: sub rsi, rdx
    rsi = v14172;

    // 0x180a56066: sub rsi, rdx
    rsi = v14211;

    // 0x180a56069: sub rsi, rax
    rsi = v14218;

    // 0x180a56079: add rcx, rax
    rcx = v14205;

    // 0x180a5607c: mov rsi, r9
    rsi = v14152;

    // 0x180a5607f: sub rsi, rcx
    rsi = v14252;

    // 0x180a56086: sub rsi, rdi
    rsi = v14254;

    // 0x180a5608d: add rax, rdx
    rax = v14179;

    // 0x180a56090: add rax, rdi
    rax = v14262;

    // 0x180a56093: add rax, rsi
    rax = v14274;

    // 0x180a56096: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10844;

    // 0x180a5609d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10925;

    // 0x180a560a1: sub rcx, rsi
    rcx = v14302;

    // 0x180a560a4: mov r10, qword ptr [rbp - 0x28]
    r10 = v13523;

    // 0x180a560a8: or r10, r12
    r10 = v14040;

    // 0x180a560ab: mov rdi, r8
    rdi = v14160;

    // 0x180a560ae: or r10, r8
    r10 = v14160;

    // 0x180a560b1: or r10, r15
    r10 = v14114;

    // 0x180a560b8: add r10, rsi
    r10 = v14304;

    // 0x180a560bb: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10857;

    // 0x180a560bf: mov r8, qword ptr [rbp - 0x20]
    r8 = v11045;

    // 0x180a560c3: sub rsi, r8
    rsi = v14351;

    // 0x180a560c6: mov rcx, rdi
    rcx = v14323;

    // 0x180a560c9: mov r11, rdi
    r11 = v14323;

    // 0x180a560d0: mov rdi, qword ptr [rbp - 0x98]
    rdi = v13615;

    // 0x180a560d7: sub rdi, rcx
    rdi = v14371;

    // 0x180a560da: add rdi, rbx
    rdi = v14031;

    // 0x180a560dd: add r8, rcx
    r8 = v14367;

    // 0x180a560e0: sub rsi, rcx
    rsi = v14355;

    // 0x180a560e7: add r8, rdi
    r8 = v14405;

    // 0x180a560ea: mov rcx, r8
    rcx = v14409;

    // 0x180a560ed: sub rsi, rdi
    rsi = v14397;

    // 0x180a560f0: mov r8, qword ptr [rbp - 0x38]
    r8 = v13541;

    // 0x180a560f8: add rsi, rcx
    rsi = v14417;

    // 0x180a560fb: mov r9, rsi
    r9 = v14433;

    // 0x180a560fe: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v12243;

    // 0x180a56105: or rbx, qword ptr [rbp - 0xc8]
    rbx = t214;

    // 0x180a56111: mov rsi, qword ptr [rbp - 0x100]
    rsi = v10884;

    // 0x180a56118: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10870;

    // 0x180a5611f: sub rdi, rsi
    rdi = t215;

    // 0x180a56127: or rbx, qword ptr [rbp - 0xd0]
    rbx = t216;

    // 0x180a5612e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v13388;

    // 0x180a56135: mov r13, qword ptr [rbp - 0xd8]
    r13 = v10675;

    // 0x180a56140: mov rbx, qword ptr [rbp - 0x58]
    rbx = v13563;

    // 0x180a56148: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14129;

    // 0x180a56165: setne al
    rax = t217;

    // 0x180a56168: or al, dl
    rax = t218;

    // 0x180a5616a: and al, cl
    rax = t219;

    // 0x180a5616c: movzx eax, al
    rax = t220;

    // 0x180a5616f: or rax, r8
    rax = v14576;

    // 0x180a56172: mov rcx, rdi
    rcx = v14460;

    // 0x180a56175: imul rcx, rax
    rcx = t221;

    // 0x180a56179: add rcx, rsi
    rcx = t222;

    // 0x180a56183: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10910;

    // 0x180a56187: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v11476;

    // 0x180a5618e: sub rcx, rdx
    rcx = v14610;

    // 0x180a56191: imul rcx, rax
    rcx = t223;

    // 0x180a56195: add rcx, rdx
    rcx = v14622;

    // 0x180a5619f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11842;

    // 0x180a561a6: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v12841;

    // 0x180a561c1: add rax, rcx
    rax = v14645;

    // 0x180a561d1: mov r9, qword ptr [rbp - 0xa8]
    r9 = v13111;

    // 0x180a561dc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v13285;

    // 0x180a561e0: sub rdx, rax
    rdx = t224;

    // 0x180a561e3: sub rdx, rcx
    rdx = v14697;

    // 0x180a561e6: mov rsi, rdx
    rsi = v14705;

    // 0x180a561f3: add rdx, rsi
    rdx = t225;

    // 0x180a561fd: add rax, rcx
    rax = v14725;

    // 0x180a5620d: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v13267;

    // 0x180a56218: add rcx, rdx
    rcx = v14743;

    // 0x180a56248: add rcx, rdx
    rcx = v14788;

    // 0x180a5624f: sub rdx, rcx
    rdx = v14784;

    // 0x180a5625c: add rsi, rdx
    rsi = v14810;

    // 0x180a56264: sub rdx, rsi
    rdx = v14802;

    // 0x180a56271: add rdi, rdx
    rdi = v14832;

    // 0x180a56278: sub rdx, rdi
    rdx = v14824;

    // 0x180a56285: add r8, rdx
    r8 = v14854;

    // 0x180a5628c: sub rdx, r8
    rdx = v14846;

    // 0x180a56299: add r9, rdx
    r9 = v14876;

    // 0x180a562a0: add rax, qword ptr [rbp - 0x110]
    rax = v10783;

    // 0x180a562a7: add rax, rcx
    rax = v14890;

    // 0x180a562aa: add rax, rsi
    rax = v14898;

    // 0x180a562ad: add rax, rdi
    rax = v14906;

    // 0x180a562b0: add rax, r8
    rax = v14914;

    // 0x180a562b3: add rax, r9
    rax = v14922;

    // 0x180a562c6: mov r12, r13
    r12 = v14486;

    // 0x180a562d0: pop rbp
    rbp = v9920;

    // 0x1803b443a: mov rsp, r12
    rsp = v14956;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9923;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14499;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14512;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14294;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9595;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14343;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14441;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14591;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10130;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9929;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9926;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9932;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14626;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9920;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9880;

    // 0x1801f4930: push rsi
    rsp = 0x7fff001feff0;

    // 0x1801f4931: mov r9, rcx
    r9 = v14998;

    // 0x1801f493d: mov rax, rcx
    rax = v14998;

    // 0x1801f494c: mov r11, rdx
    r11 = v15000;

    // 0x1801f494f: imul r11, rax
    r11 = 0x0;

    // 0x1801f4953: mov rsi, r11
    rsi = v15093;

    // 0x1801f495a: mov rcx, r11
    rcx = v15093;

    // 0x1801f4964: xor rsi, r11
    rsi = v15115;

    // 0x1801f496b: xor rsi, rdx
    rsi = v15129;

    // 0x1801f4986: xor rcx, rax
    rcx = v15146;

    // 0x1801f4989: mov rax, r9
    rax = v15074;

    // 0x1801f4990: cmovae rax, r10
    rax = v15076;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15167;

    // 0x1801f4990: cmovae rax, r10
    rax = v15171;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15192;

    // 0x1801f4990: cmovae rax, r10
    rax = v15196;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15217;

    // 0x1801f4990: cmovae rax, r10
    rax = v15221;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15242;

    // 0x1801f4990: cmovae rax, r10
    rax = v15246;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15267;

    // 0x1801f4990: cmovae rax, r10
    rax = v15271;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15292;

    // 0x1801f4990: cmovae rax, r10
    rax = v15296;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15317;

    // 0x1801f4990: cmovae rax, r10
    rax = v15321;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15342;

    // 0x1801f4990: cmovae rax, r10
    rax = v15346;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15367;

    // 0x1801f4990: cmovae rax, r10
    rax = v15371;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15392;

    // 0x1801f4990: cmovae rax, r10
    rax = v15396;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15417;

    // 0x1801f4990: cmovae rax, r10
    rax = v15421;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15442;

    // 0x1801f4990: cmovae rax, r10
    rax = v15446;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15467;

    // 0x1801f4990: cmovae rax, r10
    rax = v15471;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15492;

    // 0x1801f4990: cmovae rax, r10
    rax = v15496;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15517;

    // 0x1801f4990: cmovae rax, r10
    rax = v15521;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15542;

    // 0x1801f4990: cmovae rax, r10
    rax = v15546;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15567;

    // 0x1801f4990: cmovae rax, r10
    rax = v15571;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15592;

    // 0x1801f4990: cmovae rax, r10
    rax = v15596;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15617;

    // 0x1801f4990: cmovae rax, r10
    rax = v15621;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15642;

    // 0x1801f4990: cmovae rax, r10
    rax = v15646;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15667;

    // 0x1801f4990: cmovae rax, r10
    rax = v15671;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15692;

    // 0x1801f4990: cmovae rax, r10
    rax = v15696;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15717;

    // 0x1801f4990: cmovae rax, r10
    rax = v15721;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15742;

    // 0x1801f4990: cmovae rax, r10
    rax = v15746;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15767;

    // 0x1801f4990: cmovae rax, r10
    rax = v15771;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15792;

    // 0x1801f4990: cmovae rax, r10
    rax = v15796;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15817;

    // 0x1801f4990: cmovae rax, r10
    rax = v15821;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15842;

    // 0x1801f4990: cmovae rax, r10
    rax = v15846;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15867;

    // 0x1801f4990: cmovae rax, r10
    rax = v15871;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15892;

    // 0x1801f4990: cmovae rax, r10
    rax = v15896;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15917;

    // 0x1801f4990: cmovae rax, r10
    rax = v15921;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15942;

    // 0x1801f4990: cmovae rax, r10
    rax = v15946;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15967;

    // 0x1801f4990: cmovae rax, r10
    rax = v15971;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15992;

    // 0x1801f4990: cmovae rax, r10
    rax = v15996;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16017;

    // 0x1801f4990: cmovae rax, r10
    rax = v16021;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16042;

    // 0x1801f4990: cmovae rax, r10
    rax = v16046;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16067;

    // 0x1801f4990: cmovae rax, r10
    rax = v16071;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16092;

    // 0x1801f4990: cmovae rax, r10
    rax = v16096;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16117;

    // 0x1801f4990: cmovae rax, r10
    rax = v16121;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16142;

    // 0x1801f4990: cmovae rax, r10
    rax = v16146;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16167;

    // 0x1801f4990: cmovae rax, r10
    rax = v16171;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16192;

    // 0x1801f4990: cmovae rax, r10
    rax = v16196;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16217;

    // 0x1801f4990: cmovae rax, r10
    rax = v16221;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16242;

    // 0x1801f4990: cmovae rax, r10
    rax = v16246;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16267;

    // 0x1801f4990: cmovae rax, r10
    rax = v16271;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16292;

    // 0x1801f4990: cmovae rax, r10
    rax = v16296;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16317;

    // 0x1801f4990: cmovae rax, r10
    rax = v16321;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16342;

    // 0x1801f4990: cmovae rax, r10
    rax = v16346;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16367;

    // 0x1801f4990: cmovae rax, r10
    rax = v16371;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16392;

    // 0x1801f4990: cmovae rax, r10
    rax = v16396;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16417;

    // 0x1801f4990: cmovae rax, r10
    rax = v16421;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16442;

    // 0x1801f4990: cmovae rax, r10
    rax = v16446;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16467;

    // 0x1801f4990: cmovae rax, r10
    rax = v16471;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16492;

    // 0x1801f4990: cmovae rax, r10
    rax = v16496;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16517;

    // 0x1801f4990: cmovae rax, r10
    rax = v16521;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16542;

    // 0x1801f4990: cmovae rax, r10
    rax = v16546;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16567;

    // 0x1801f4990: cmovae rax, r10
    rax = v16571;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16592;

    // 0x1801f4990: cmovae rax, r10
    rax = v16596;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16617;

    // 0x1801f4990: cmovae rax, r10
    rax = v16621;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16642;

    // 0x1801f4990: cmovae rax, r10
    rax = v16646;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16667;

    // 0x1801f4990: cmovae rax, r10
    rax = v16671;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16692;

    // 0x1801f4990: cmovae rax, r10
    rax = v16696;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16717;

    // 0x1801f4990: cmovae rax, r10
    rax = v16721;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16742;

    // 0x1801f4990: cmovae rax, r10
    rax = v16746;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16767;

    // 0x1801f4990: cmovae rax, r10
    rax = v16771;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16792;

    // 0x1801f4990: cmovae rax, r10
    rax = v16796;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16817;

    // 0x1801f4990: cmovae rax, r10
    rax = v16821;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16842;

    // 0x1801f4990: cmovae rax, r10
    rax = v16846;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16867;

    // 0x1801f4990: cmovae rax, r10
    rax = v16871;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16892;

    // 0x1801f4990: cmovae rax, r10
    rax = v16896;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16917;

    // 0x1801f4990: cmovae rax, r10
    rax = v16921;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16942;

    // 0x1801f4990: cmovae rax, r10
    rax = v16946;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16967;

    // 0x1801f4990: cmovae rax, r10
    rax = v16971;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16992;

    // 0x1801f4990: cmovae rax, r10
    rax = v16996;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17017;

    // 0x1801f4990: cmovae rax, r10
    rax = v17021;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17042;

    // 0x1801f4990: cmovae rax, r10
    rax = v17046;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17067;

    // 0x1801f4990: cmovae rax, r10
    rax = v17071;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17092;

    // 0x1801f4990: cmovae rax, r10
    rax = v17096;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17117;

    // 0x1801f4990: cmovae rax, r10
    rax = v17121;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17142;

    // 0x1801f4990: cmovae rax, r10
    rax = v17146;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17167;

    // 0x1801f4990: cmovae rax, r10
    rax = v17171;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17192;

    // 0x1801f4990: cmovae rax, r10
    rax = v17196;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17217;

    // 0x1801f4990: cmovae rax, r10
    rax = v17221;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17242;

    // 0x1801f4990: cmovae rax, r10
    rax = v17246;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17267;

    // 0x1801f4990: cmovae rax, r10
    rax = v17271;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17292;

    // 0x1801f4990: cmovae rax, r10
    rax = v17296;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17317;

    // 0x1801f4990: cmovae rax, r10
    rax = v17321;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17342;

    // 0x1801f4990: cmovae rax, r10
    rax = v17346;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17367;

    // 0x1801f4990: cmovae rax, r10
    rax = v17371;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17392;

    // 0x1801f4990: cmovae rax, r10
    rax = v17396;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17417;

    // 0x1801f4990: cmovae rax, r10
    rax = v17421;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17442;

    // 0x1801f4990: cmovae rax, r10
    rax = v17446;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17467;

    // 0x1801f4990: cmovae rax, r10
    rax = v17471;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17492;

    // 0x1801f4990: cmovae rax, r10
    rax = v17496;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17517;

    // 0x1801f4990: cmovae rax, r10
    rax = v17521;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17542;

    // 0x1801f4990: cmovae rax, r10
    rax = v17546;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17567;

    // 0x1801f4990: cmovae rax, r10
    rax = v17571;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17592;

    // 0x1801f4990: cmovae rax, r10
    rax = v17596;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17617;

    // 0x1801f4990: cmovae rax, r10
    rax = v17621;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17642;

    // 0x1801f4990: cmovae rax, r10
    rax = v17646;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17667;

    // 0x1801f4990: cmovae rax, r10
    rax = v17671;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17692;

    // 0x1801f4990: cmovae rax, r10
    rax = v17696;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17717;

    // 0x1801f4990: cmovae rax, r10
    rax = v17721;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17742;

    // 0x1801f4990: cmovae rax, r10
    rax = v17746;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17767;

    // 0x1801f4990: cmovae rax, r10
    rax = v17771;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17792;

    // 0x1801f4990: cmovae rax, r10
    rax = v17796;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17817;

    // 0x1801f4990: cmovae rax, r10
    rax = v17821;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17842;

    // 0x1801f4990: cmovae rax, r10
    rax = v17846;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17867;

    // 0x1801f4990: cmovae rax, r10
    rax = v17871;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17892;

    // 0x1801f4990: cmovae rax, r10
    rax = v17896;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17917;

    // 0x1801f4990: cmovae rax, r10
    rax = v17921;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17942;

    // 0x1801f4990: cmovae rax, r10
    rax = v17946;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17967;

    // 0x1801f4990: cmovae rax, r10
    rax = v17971;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17992;

    // 0x1801f4990: cmovae rax, r10
    rax = v17996;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18017;

    // 0x1801f4990: cmovae rax, r10
    rax = v18021;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18042;

    // 0x1801f4990: cmovae rax, r10
    rax = v18046;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18067;

    // 0x1801f4990: cmovae rax, r10
    rax = v18071;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18092;

    // 0x1801f4990: cmovae rax, r10
    rax = v18096;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18117;

    // 0x1801f4990: cmovae rax, r10
    rax = v18121;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18142;

    // 0x1801f4990: cmovae rax, r10
    rax = v18146;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18167;

    // 0x1801f4990: cmovae rax, r10
    rax = v18171;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18192;

    // 0x1801f4990: cmovae rax, r10
    rax = v18196;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18217;

    // 0x1801f4990: cmovae rax, r10
    rax = v18221;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18242;

    // 0x1801f4990: cmovae rax, r10
    rax = v18246;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18267;

    // 0x1801f4990: cmovae rax, r10
    rax = v18271;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18292;

    // 0x1801f4990: cmovae rax, r10
    rax = v18296;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18317;

    // 0x1801f4990: cmovae rax, r10
    rax = v18321;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18342;

    // 0x1801f4990: cmovae rax, r10
    rax = v18346;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18367;

    // 0x1801f4990: cmovae rax, r10
    rax = v18371;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18392;

    // 0x1801f4990: cmovae rax, r10
    rax = v18396;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18417;

    // 0x1801f4990: cmovae rax, r10
    rax = v18421;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18442;

    // 0x1801f4990: cmovae rax, r10
    rax = v18446;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18467;

    // 0x1801f4990: cmovae rax, r10
    rax = v18471;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18492;

    // 0x1801f4990: cmovae rax, r10
    rax = v18496;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18517;

    // 0x1801f4990: cmovae rax, r10
    rax = v18521;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18542;

    // 0x1801f4990: cmovae rax, r10
    rax = v18546;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18567;

    // 0x1801f4990: cmovae rax, r10
    rax = v18571;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18592;

    // 0x1801f4990: cmovae rax, r10
    rax = v18596;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18617;

    // 0x1801f4990: cmovae rax, r10
    rax = v18621;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18642;

    // 0x1801f4990: cmovae rax, r10
    rax = v18646;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18667;

    // 0x1801f4990: cmovae rax, r10
    rax = v18671;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18692;

    // 0x1801f4990: cmovae rax, r10
    rax = v18696;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18717;

    // 0x1801f4990: cmovae rax, r10
    rax = v18721;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18742;

    // 0x1801f4990: cmovae rax, r10
    rax = v18746;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18767;

    // 0x1801f4990: cmovae rax, r10
    rax = v18771;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18792;

    // 0x1801f4990: cmovae rax, r10
    rax = v18796;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18817;

    // 0x1801f4990: cmovae rax, r10
    rax = v18821;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18842;

    // 0x1801f4990: cmovae rax, r10
    rax = v18846;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18867;

    // 0x1801f4990: cmovae rax, r10
    rax = v18871;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18892;

    // 0x1801f4990: cmovae rax, r10
    rax = v18896;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18917;

    // 0x1801f4990: cmovae rax, r10
    rax = v18921;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18942;

    // 0x1801f4990: cmovae rax, r10
    rax = v18946;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18967;

    // 0x1801f4990: cmovae rax, r10
    rax = v18971;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18992;

    // 0x1801f4990: cmovae rax, r10
    rax = v18996;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19017;

    // 0x1801f4990: cmovae rax, r10
    rax = v19021;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19042;

    // 0x1801f4990: cmovae rax, r10
    rax = v19046;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19067;

    // 0x1801f4990: cmovae rax, r10
    rax = v19071;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19092;

    // 0x1801f4990: cmovae rax, r10
    rax = v19096;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19117;

    // 0x1801f4990: cmovae rax, r10
    rax = v19121;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19142;

    // 0x1801f4990: cmovae rax, r10
    rax = v19146;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19167;

    // 0x1801f4990: cmovae rax, r10
    rax = v19171;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19192;

    // 0x1801f4990: cmovae rax, r10
    rax = v19196;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19217;

    // 0x1801f4990: cmovae rax, r10
    rax = v19221;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19242;

    // 0x1801f4990: cmovae rax, r10
    rax = v19246;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19267;

    // 0x1801f4990: cmovae rax, r10
    rax = v19271;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19292;

    // 0x1801f4990: cmovae rax, r10
    rax = v19296;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19317;

    // 0x1801f4990: cmovae rax, r10
    rax = v19321;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19342;

    // 0x1801f4990: cmovae rax, r10
    rax = v19346;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19367;

    // 0x1801f4990: cmovae rax, r10
    rax = v19371;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19392;

    // 0x1801f4990: cmovae rax, r10
    rax = v19396;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19417;

    // 0x1801f4990: cmovae rax, r10
    rax = v19421;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19442;

    // 0x1801f4990: cmovae rax, r10
    rax = v19446;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19467;

    // 0x1801f4990: cmovae rax, r10
    rax = v19471;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19492;

    // 0x1801f4990: cmovae rax, r10
    rax = v19496;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19517;

    // 0x1801f4990: cmovae rax, r10
    rax = v19521;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19542;

    // 0x1801f4990: cmovae rax, r10
    rax = v19546;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19567;

    // 0x1801f4990: cmovae rax, r10
    rax = v19571;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19592;

    // 0x1801f4990: cmovae rax, r10
    rax = v19596;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19617;

    // 0x1801f4990: cmovae rax, r10
    rax = v19621;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19642;

    // 0x1801f4990: cmovae rax, r10
    rax = v19646;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19667;

    // 0x1801f4990: cmovae rax, r10
    rax = v19671;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19692;

    // 0x1801f4990: cmovae rax, r10
    rax = v19696;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19717;

    // 0x1801f4990: cmovae rax, r10
    rax = v19721;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19742;

    // 0x1801f4990: cmovae rax, r10
    rax = v19746;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19767;

    // 0x1801f4990: cmovae rax, r10
    rax = v19771;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19792;

    // 0x1801f4990: cmovae rax, r10
    rax = v19796;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19817;

    // 0x1801f4990: cmovae rax, r10
    rax = v19821;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19842;

    // 0x1801f4990: cmovae rax, r10
    rax = v19846;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19867;

    // 0x1801f4990: cmovae rax, r10
    rax = v19871;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19892;

    // 0x1801f4990: cmovae rax, r10
    rax = v19896;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19917;

    // 0x1801f4990: cmovae rax, r10
    rax = v19921;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19942;

    // 0x1801f4990: cmovae rax, r10
    rax = v19946;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19967;

    // 0x1801f4990: cmovae rax, r10
    rax = v19971;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19992;

    // 0x1801f4990: cmovae rax, r10
    rax = v19996;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20017;

    // 0x1801f4990: cmovae rax, r10
    rax = v20021;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20042;

    // 0x1801f4990: cmovae rax, r10
    rax = v20046;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20067;

    // 0x1801f4990: cmovae rax, r10
    rax = v20071;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20092;

    // 0x1801f4990: cmovae rax, r10
    rax = v20096;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20117;

    // 0x1801f4990: cmovae rax, r10
    rax = v20121;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20142;

    // 0x1801f4990: cmovae rax, r10
    rax = v20146;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20167;

    // 0x1801f4990: cmovae rax, r10
    rax = v20171;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20192;

    // 0x1801f4990: cmovae rax, r10
    rax = v20196;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20217;

    // 0x1801f4990: cmovae rax, r10
    rax = v20221;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20242;

    // 0x1801f4990: cmovae rax, r10
    rax = v20246;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20267;

    // 0x1801f4990: cmovae rax, r10
    rax = v20271;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20292;

    // 0x1801f4990: cmovae rax, r10
    rax = v20296;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20317;

    // 0x1801f4990: cmovae rax, r10
    rax = v20321;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20342;

    // 0x1801f4990: cmovae rax, r10
    rax = v20346;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20367;

    // 0x1801f4990: cmovae rax, r10
    rax = v20371;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20392;

    // 0x1801f4990: cmovae rax, r10
    rax = v20396;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20417;

    // 0x1801f4990: cmovae rax, r10
    rax = v20421;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20442;

    // 0x1801f4990: cmovae rax, r10
    rax = v20446;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20467;

    // 0x1801f4990: cmovae rax, r10
    rax = v20471;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20492;

    // 0x1801f4990: cmovae rax, r10
    rax = v20496;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20517;

    // 0x1801f4990: cmovae rax, r10
    rax = v20521;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20542;

    // 0x1801f4990: cmovae rax, r10
    rax = v20546;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20567;

    // 0x1801f4990: cmovae rax, r10
    rax = v20571;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20592;

    // 0x1801f4990: cmovae rax, r10
    rax = v20596;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20617;

    // 0x1801f4990: cmovae rax, r10
    rax = v20621;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20642;

    // 0x1801f4990: cmovae rax, r10
    rax = v20646;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20667;

    // 0x1801f4990: cmovae rax, r10
    rax = v20671;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20692;

    // 0x1801f4990: cmovae rax, r10
    rax = v20696;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20717;

    // 0x1801f4990: cmovae rax, r10
    rax = v20721;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20742;

    // 0x1801f4990: cmovae rax, r10
    rax = v20746;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20767;

    // 0x1801f4990: cmovae rax, r10
    rax = v20771;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20792;

    // 0x1801f4990: cmovae rax, r10
    rax = v20796;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20817;

    // 0x1801f4990: cmovae rax, r10
    rax = v20821;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20842;

    // 0x1801f4990: cmovae rax, r10
    rax = v20846;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20867;

    // 0x1801f499d: mov r10, qword ptr [r10 + rdx]
    r10 = 0x0;

    // 0x1801f4990: cmovae rax, r10
    rax = v20871;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20892;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t233;
    *(uint8_t*)0x7fff001fee7e = t234;
    *(uint8_t*)0x7fff001fee7d = t235;
    *(uint8_t*)0x7fff001fee7c = t236;
    *(uint8_t*)0x7fff001fee7b = t237;
    *(uint8_t*)0x7fff001fee7a = t238;
    *(uint8_t*)0x7fff001fee79 = t239;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t247;
    *(uint8_t*)0x7fff001feebe = t248;
    *(uint8_t*)0x7fff001feebd = t249;
    *(uint8_t*)0x7fff001feebc = t250;
    *(uint8_t*)0x7fff001feebb = t251;
    *(uint8_t*)0x7fff001feeba = t252;
    *(uint8_t*)0x7fff001feeb9 = t253;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t254;
    *(uint8_t*)0x7fff001feec6 = t255;
    *(uint8_t*)0x7fff001feec5 = t256;
    *(uint8_t*)0x7fff001feec4 = t257;
    *(uint8_t*)0x7fff001feec3 = t258;
    *(uint8_t*)0x7fff001feec2 = t259;
    *(uint8_t*)0x7fff001feec1 = t260;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t261;
    *(uint8_t*)0x7fff001feee6 = t262;
    *(uint8_t*)0x7fff001feee5 = t263;
    *(uint8_t*)0x7fff001feee4 = t264;
    *(uint8_t*)0x7fff001feee3 = t265;
    *(uint8_t*)0x7fff001feee2 = t266;
    *(uint8_t*)0x7fff001feee1 = t267;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t268;
    *(uint8_t*)0x7fff001feefe = t269;
    *(uint8_t*)0x7fff001feefd = t270;
    *(uint8_t*)0x7fff001feefc = t271;
    *(uint8_t*)0x7fff001feefb = t272;
    *(uint8_t*)0x7fff001feefa = t273;
    *(uint8_t*)0x7fff001feef9 = t274;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t275;
    *(uint8_t*)0x7fff001fef0e = t276;
    *(uint8_t*)0x7fff001fef0d = t277;
    *(uint8_t*)0x7fff001fef0c = t278;
    *(uint8_t*)0x7fff001fef0b = t279;
    *(uint8_t*)0x7fff001fef0a = t280;
    *(uint8_t*)0x7fff001fef09 = t281;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t282;
    *(uint8_t*)0x7fff001fef36 = t283;
    *(uint8_t*)0x7fff001fef35 = t284;
    *(uint8_t*)0x7fff001fef34 = t285;
    *(uint8_t*)0x7fff001fef33 = t286;
    *(uint8_t*)0x7fff001fef32 = t287;
    *(uint8_t*)0x7fff001fef31 = t288;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t296;
    *(uint8_t*)0x7fff001fef7e = t297;
    *(uint8_t*)0x7fff001fef7d = t298;
    *(uint8_t*)0x7fff001fef7c = t299;
    *(uint8_t*)0x7fff001fef7b = t300;
    *(uint8_t*)0x7fff001fef7a = t301;
    *(uint8_t*)0x7fff001fef79 = t302;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t303;
    *(uint8_t*)0x7fff001fefbe = t304;
    *(uint8_t*)0x7fff001fefbd = t305;
    *(uint8_t*)0x7fff001fefbc = t306;
    *(uint8_t*)0x7fff001fefbb = t307;
    *(uint8_t*)0x7fff001fefba = t308;
    *(uint8_t*)0x7fff001fefb9 = t309;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ff92f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800ef6b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800ef6c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18121f5e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18121f5ef: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x18121f5fb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t310;
    *(uint8_t*)0x7fff001fecfe = t311;
    *(uint8_t*)0x7fff001fecfd = t312;
    *(uint8_t*)0x7fff001fecfc = t313;
    *(uint8_t*)0x7fff001fecfb = t314;
    *(uint8_t*)0x7fff001fecfa = t315;
    *(uint8_t*)0x7fff001fecf9 = t316;
    *(uint64_t*)0x7fff001fecf8 = v2805;

    // 0x18121f629: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfd317cff00d007a7;

    // 0x18121f63c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfd317cff00d007a8;

    // 0x18121f646: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2862;

    // 0x18121f656: cmp r14, rax
    *(bytes<0>*)<sym> = 0x42ea63a40a51826;

    // 0x18121f65d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2894;

    // 0x18121f66b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x42ea63a40a51825;

    // 0x18121f691: mov edx, ebx
    *(bytes<0>*)<sym> = t317;

    // 0x18121f6a2: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v2969;

    // 0x18121f6a9: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x18121f6b8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t318;
    *(uint8_t*)0x7fff001fed8e = t319;
    *(uint8_t*)0x7fff001fed8d = t320;
    *(uint8_t*)0x7fff001fed8c = t321;
    *(uint8_t*)0x7fff001fed8b = t322;
    *(uint8_t*)0x7fff001fed8a = t323;
    *(uint8_t*)0x7fff001fed89 = t324;
    *(uint64_t*)0x7fff001fed88 = v3009;

    // 0x18121f6c7: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t325;
    *(uint8_t*)0x7fff001fecf6 = t326;
    *(uint8_t*)0x7fff001fecf5 = t327;
    *(uint8_t*)0x7fff001fecf4 = t328;
    *(uint8_t*)0x7fff001fecf3 = t329;
    *(uint8_t*)0x7fff001fecf2 = t330;
    *(uint8_t*)0x7fff001fecf1 = t331;
    *(uint64_t*)0x7fff001fecf0 = v3022;

    // 0x18121f6d6: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t332;
    *(uint8_t*)0x7fff001fed86 = t333;
    *(uint8_t*)0x7fff001fed85 = t334;
    *(uint8_t*)0x7fff001fed84 = t335;
    *(uint8_t*)0x7fff001fed83 = t336;
    *(uint8_t*)0x7fff001fed82 = t337;
    *(uint8_t*)0x7fff001fed81 = t338;
    *(uint64_t*)0x7fff001fed80 = v3035;

    // 0x18121f6e5: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t339;
    *(uint8_t*)0x7fff001fecee = t340;
    *(uint8_t*)0x7fff001feced = t341;
    *(uint8_t*)0x7fff001fecec = t342;
    *(uint8_t*)0x7fff001feceb = t343;
    *(uint8_t*)0x7fff001fecea = t344;
    *(uint8_t*)0x7fff001fece9 = t345;
    *(uint64_t*)0x7fff001fece8 = v3048;

    // 0x18121f6f4: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t346;
    *(uint8_t*)0x7fff001fece6 = t347;
    *(uint8_t*)0x7fff001fece5 = t348;
    *(uint8_t*)0x7fff001fece4 = t349;
    *(uint8_t*)0x7fff001fece3 = t350;
    *(uint8_t*)0x7fff001fece2 = t351;
    *(uint8_t*)0x7fff001fece1 = t352;
    *(uint64_t*)0x7fff001fece0 = v3061;

    // 0x18121f703: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t353;
    *(uint8_t*)0x7fff001fed06 = t354;
    *(uint8_t*)0x7fff001fed05 = t355;
    *(uint8_t*)0x7fff001fed04 = t356;
    *(uint8_t*)0x7fff001fed03 = t357;
    *(uint8_t*)0x7fff001fed02 = t358;
    *(uint8_t*)0x7fff001fed01 = t359;
    *(uint64_t*)0x7fff001fed00 = v3074;

    // 0x18121f712: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3087;

    // 0x18121f721: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t360;
    *(uint8_t*)0x7fff001fee26 = t361;
    *(uint8_t*)0x7fff001fee25 = t362;
    *(uint8_t*)0x7fff001fee24 = t363;
    *(uint8_t*)0x7fff001fee23 = t364;
    *(uint8_t*)0x7fff001fee22 = t365;
    *(uint8_t*)0x7fff001fee21 = t366;
    *(uint64_t*)0x7fff001fee20 = v3100;

    // 0x18121f72d: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3113;

    // 0x18121f759: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3141;

    // 0x18121f760: mov qword ptr [rbp - 0x120], r13
    *(uint64_t*)0x7fff001fed10 = v3132;

    // 0x18121f88c: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v3128;

    // 0x18121f897: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18121f89e: cmp r8, rsi
    *(bytes<0>*)<sym> = v3495;

    // 0x18121f8dd: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3647;

    // 0x18121fa13: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x18121fa37: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4038;

    // 0x18121fa50: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4060;

    // 0x18121fa59: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18121fa64: mov dword ptr [rbp - 0xb4], edx
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x18121fa79: mov dword ptr [rbp - 0x30], r11d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x18121fa87: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x18121fa9a: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18121faba: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121fac7: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121fafc: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4349;

    // 0x18121fb37: mov r9d, edi
    *(bytes<0>*)<sym> = t367;

    // 0x18121fb3f: and r9d, eax
    *(bytes<0>*)<sym> = t368;

    // 0x18121fb45: mov dword ptr [rbp - 0x70], r9d
    *(uint8_t*)0x7fff001fedc3 = t369;
    *(uint8_t*)0x7fff001fedc2 = t370;
    *(uint8_t*)0x7fff001fedc1 = t371;
    *(uint32_t*)0x7fff001fedc0 = v4416;

    // 0x18121fb49: lea r13d, [rdi + 0x30]
    *(bytes<0>*)<sym> = t372;

    // 0x18121fb4d: and r13d, eax
    *(bytes<0>*)<sym> = t373;

    // 0x18121fb57: mov r9d, r10d
    *(bytes<0>*)<sym> = t374;

    // 0x18121fb5a: and r9d, eax
    *(bytes<0>*)<sym> = t375;

    // 0x18121fb60: mov dword ptr [rbp - 0x68], r9d
    *(uint8_t*)0x7fff001fedcb = t376;
    *(uint8_t*)0x7fff001fedca = t377;
    *(uint8_t*)0x7fff001fedc9 = t378;
    *(uint32_t*)0x7fff001fedc8 = v4456;

    // 0x18121fb6a: cmp r13d, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x18121fb6d: mov eax, r10d
    *(bytes<0>*)<sym> = t374;

    // 0x18121fb70: adc eax, 0
    *(bytes<0>*)<sym> = t380;

    // 0x18121fb7d: and r15d, r9d
    *(bytes<0>*)<sym> = t381;

    // 0x18121fb87: cmp r15d, r11d
    *(bytes<0>*)<sym> = t382;

    // 0x18121fb8a: mov r15d, r9d
    *(bytes<0>*)<sym> = t383;

    // 0x18121fba8: movzx r15d, r15b
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x18121fbe1: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18121fbf3: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4647;

    // 0x18121fc00: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4691;

    // 0x18121fc06: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18121fc11: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121fc2c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4764;

    // 0x18121fc30: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121fc3e: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121fd60: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4851;

    // 0x18121fd70: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0xfff;

    // 0x18121fd83: cmp r12d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121fd9d: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v5241;

    // 0x18121fda4: cmp edx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121fdb1: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v5269;

    // 0x18121fdbd: cmp eax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121fde4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5382;

    // 0x18121fe2d: lea edi, [rax + 0x38]
    *(bytes<0>*)<sym> = t386;

    // 0x18121fe30: and edi, r11d
    *(bytes<0>*)<sym> = t387;

    // 0x18121fe33: cmp edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t388;

    // 0x18121fe36: adc r10d, 0
    *(bytes<0>*)<sym> = t389;

    // 0x18121fe44: and eax, r11d
    *(bytes<0>*)<sym> = t390;

    // 0x18121fe47: cmp eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t391;

    // 0x18121fe4e: movzx eax, r9b
    *(bytes<0>*)<sym> = t392;
    *(bytes<0>*)<sym> = t393;

    // 0x18121feb8: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5649;

    // 0x18121fec1: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121fecc: cmp dword ptr [rbp - 0x78], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121fef9: cmp dword ptr [rbp - 0x40], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121ff01: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121ff11: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18121ffd8: mov qword ptr [rbp - 0xf8], rbx
    *(uint64_t*)0x7fff001fed38 = v5980;

    // 0x18122002e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18122003e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6157;

    // 0x181220093: mov qword ptr [rdx + r8], rcx
    *(uint8_t*)0x7fff001fecc7 = t394;
    *(uint8_t*)0x7fff001fecc6 = t395;
    *(uint8_t*)0x7fff001fecc5 = t396;
    *(uint8_t*)0x7fff001fecc4 = t397;
    *(uint8_t*)0x7fff001fecc3 = t398;
    *(uint8_t*)0x7fff001fecc2 = t399;
    *(uint8_t*)0x7fff001fecc1 = t400;
    *(uint64_t*)0x7fff001fecc0 = v6263;

    // 0x1812200e7: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5589;

    // 0x181220142: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6470;

    // 0x181220162: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6524;

    // 0x1812201e2: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6666;

    // 0x181220225: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6746;

    // 0x181220232: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6768;

    // 0x181220258: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6800;

    // 0x181220286: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v6830;

    // 0x1812202d8: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v6927;

    // 0x1812202ef: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6951;

    // 0x181220345: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7068;

    // 0x1812204a3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7475;

    // 0x1812204eb: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7583;

    // 0x18122051c: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181220523: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18122054f: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812205a0: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812205a8: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1812205d3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18122064b: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v8081;

    // 0x181220661: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v7397;

    // 0x181220675: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v7581;

    // 0x1812206c0: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t401;
    *(uint8_t*)0x7fff001fed8e = t402;
    *(uint8_t*)0x7fff001fed8d = t403;
    *(uint8_t*)0x7fff001fed8c = t404;
    *(uint8_t*)0x7fff001fed8b = t405;
    *(uint8_t*)0x7fff001fed8a = t406;
    *(uint8_t*)0x7fff001fed89 = t407;
    *(uint64_t*)0x7fff001fed88 = v8306;

    // 0x1812206d9: cmp esi, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = 0x28;

    // 0x1812206f2: cmp ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181220763: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v8497;

    // 0x181220831: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t408;
    *(uint8_t*)0x7fff001fed86 = t409;
    *(uint8_t*)0x7fff001fed85 = t410;
    *(uint8_t*)0x7fff001fed84 = t411;
    *(uint8_t*)0x7fff001fed83 = t412;
    *(uint8_t*)0x7fff001fed82 = t413;
    *(uint8_t*)0x7fff001fed81 = t414;
    *(uint64_t*)0x7fff001fed80 = v8794;

    // 0x181220866: cmp qword ptr [rbp - 0x78], 0
    *(bytes<0>*)<sym> = v6470;

    // 0x181220953: mov qword ptr [r8], r13
    *(uint64_t*)0x7fff001fee40 = v9115;

    // 0x181220956: mov qword ptr [r8 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t415;
    *(uint8_t*)0x7fff001fee7e = t416;
    *(uint8_t*)0x7fff001fee7d = t417;
    *(uint8_t*)0x7fff001fee7c = t418;
    *(uint8_t*)0x7fff001fee7b = t419;
    *(uint8_t*)0x7fff001fee7a = t420;
    *(uint8_t*)0x7fff001fee79 = t421;
    *(uint64_t*)0x7fff001fee78 = v8219;

    // 0x181220961: mov qword ptr [r8 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t422;
    *(uint8_t*)0x7fff001feebe = t423;
    *(uint8_t*)0x7fff001feebd = t424;
    *(uint8_t*)0x7fff001feebc = t425;
    *(uint8_t*)0x7fff001feebb = t426;
    *(uint8_t*)0x7fff001feeba = t427;
    *(uint8_t*)0x7fff001feeb9 = t428;
    *(uint64_t*)0x7fff001feeb8 = v9139;

    // 0x181220965: mov qword ptr [r8 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t429;
    *(uint8_t*)0x7fff001feec6 = t430;
    *(uint8_t*)0x7fff001feec5 = t431;
    *(uint8_t*)0x7fff001feec4 = t432;
    *(uint8_t*)0x7fff001feec3 = t433;
    *(uint8_t*)0x7fff001feec2 = t434;
    *(uint8_t*)0x7fff001feec1 = t435;
    *(uint64_t*)0x7fff001feec0 = v8654;

    // 0x181220973: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t436;
    *(uint8_t*)0x7fff001fef0e = t437;
    *(uint8_t*)0x7fff001fef0d = t438;
    *(uint8_t*)0x7fff001fef0c = t439;
    *(uint8_t*)0x7fff001fef0b = t440;
    *(uint8_t*)0x7fff001fef0a = t441;
    *(uint8_t*)0x7fff001fef09 = t442;
    *(uint64_t*)0x7fff001fef08 = v9163;

    // 0x18122097a: mov qword ptr [r8 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t443;
    *(uint8_t*)0x7fff001fef36 = t444;
    *(uint8_t*)0x7fff001fef35 = t445;
    *(uint8_t*)0x7fff001fef34 = t446;
    *(uint8_t*)0x7fff001fef33 = t447;
    *(uint8_t*)0x7fff001fef32 = t448;
    *(uint8_t*)0x7fff001fef31 = t449;
    *(uint64_t*)0x7fff001fef30 = v8829;

    // 0x181220981: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t450;
    *(uint8_t*)0x7fff001fef66 = t451;
    *(uint8_t*)0x7fff001fef65 = t452;
    *(uint8_t*)0x7fff001fef64 = t453;
    *(uint8_t*)0x7fff001fef63 = t454;
    *(uint8_t*)0x7fff001fef62 = t455;
    *(uint8_t*)0x7fff001fef61 = t456;
    *(uint64_t*)0x7fff001fef60 = v8992;

    // 0x181220988: mov qword ptr [r8 + 0x170], r12
    *(uint64_t*)0x7fff001fefb0 = v9062;

    // 0x1812209d8: mov qword ptr [r8 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v9291;

    // 0x181220a27: mov qword ptr [r8 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9362;

    // 0x180002780: push r15
    *(uint8_t*)0x7fff001feff7 = t457;
    *(uint8_t*)0x7fff001feff6 = t458;
    *(uint8_t*)0x7fff001feff5 = t459;
    *(uint8_t*)0x7fff001feff4 = t460;
    *(uint8_t*)0x7fff001feff3 = t461;
    *(uint8_t*)0x7fff001feff2 = t462;
    *(uint8_t*)0x7fff001feff1 = t463;
    *(uint64_t*)0x7fff001feff0 = v9599;

    // 0x180002782: push r14
    *(uint8_t*)0x7fff001fefef = t464;
    *(uint8_t*)0x7fff001fefee = t465;
    *(uint8_t*)0x7fff001fefed = t466;
    *(uint8_t*)0x7fff001fefec = t467;
    *(uint8_t*)0x7fff001fefeb = t468;
    *(uint8_t*)0x7fff001fefea = t469;
    *(uint8_t*)0x7fff001fefe9 = t470;
    *(uint64_t*)0x7fff001fefe8 = v9603;

    // 0x180002784: push r13
    *(uint8_t*)0x7fff001fefe7 = t471;
    *(uint8_t*)0x7fff001fefe6 = t472;
    *(uint8_t*)0x7fff001fefe5 = t473;
    *(uint8_t*)0x7fff001fefe4 = t474;
    *(uint8_t*)0x7fff001fefe3 = t475;
    *(uint8_t*)0x7fff001fefe2 = t476;
    *(uint8_t*)0x7fff001fefe1 = t477;
    *(uint64_t*)0x7fff001fefe0 = v9623;

    // 0x180002786: push r12
    *(uint64_t*)0x7fff001fefd8 = v9613;

    // 0x180002788: push rsi
    *(uint8_t*)0x7fff001fefd7 = t478;
    *(uint8_t*)0x7fff001fefd6 = t479;
    *(uint8_t*)0x7fff001fefd5 = t480;
    *(uint8_t*)0x7fff001fefd4 = t481;
    *(uint8_t*)0x7fff001fefd3 = t482;
    *(uint8_t*)0x7fff001fefd2 = t483;
    *(uint8_t*)0x7fff001fefd1 = t484;
    *(uint64_t*)0x7fff001fefd0 = v9619;

    // 0x180002789: push rdi
    *(uint8_t*)0x7fff001fefcf = t485;
    *(uint8_t*)0x7fff001fefce = t486;
    *(uint8_t*)0x7fff001fefcd = t487;
    *(uint8_t*)0x7fff001fefcc = t488;
    *(uint8_t*)0x7fff001fefcb = t489;
    *(uint8_t*)0x7fff001fefca = t490;
    *(uint8_t*)0x7fff001fefc9 = t491;
    *(uint64_t*)0x7fff001fefc8 = v9577;

    // 0x18000278a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t492;
    *(uint8_t*)0x7fff001fefc6 = t493;
    *(uint8_t*)0x7fff001fefc5 = t494;
    *(uint8_t*)0x7fff001fefc4 = t495;
    *(uint8_t*)0x7fff001fefc3 = t496;
    *(uint8_t*)0x7fff001fefc2 = t497;
    *(uint8_t*)0x7fff001fefc1 = t498;
    *(uint64_t*)0x7fff001fefc0 = v9633;

    // 0x18000278b: push rbx
    *(uint8_t*)0x7fff001fefbf = t499;
    *(uint8_t*)0x7fff001fefbe = t500;
    *(uint8_t*)0x7fff001fefbd = t501;
    *(uint8_t*)0x7fff001fefbc = t502;
    *(uint8_t*)0x7fff001fefbb = t503;
    *(uint8_t*)0x7fff001fefba = t504;
    *(uint8_t*)0x7fff001fefb9 = t505;
    *(uint64_t*)0x7fff001fefb8 = v9611;

    // 0x1800027e1: cmp rbx, rbp
    *(bytes<0>*)<sym> = v9759;

    // 0x180002968: cmp rbp, r15
    *(bytes<0>*)<sym> = t506;

    // 0x180002970: mov qword ptr [r9 + 0x10], rbx
    *(uint8_t*)0x7fff001ff197 = t507;
    *(uint8_t*)0x7fff001ff196 = t508;
    *(uint8_t*)0x7fff001ff195 = t509;
    *(uint8_t*)0x7fff001ff194 = t510;
    *(uint8_t*)0x7fff001ff193 = t511;
    *(uint8_t*)0x7fff001ff192 = t512;
    *(uint8_t*)0x7fff001ff191 = t513;
    *(uint64_t*)0x7fff001ff190 = v9759;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t514;

    // 0x18000297f: mov byte ptr [rdi + rbx], 0
    *(uint8_t*)0x7fff001ff180 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t515;
    *(uint8_t*)0x7fff001fee4e = t516;
    *(uint8_t*)0x7fff001fee4d = t517;
    *(uint8_t*)0x7fff001fee4c = t518;
    *(uint8_t*)0x7fff001fee4b = t519;
    *(uint8_t*)0x7fff001fee4a = t520;
    *(uint8_t*)0x7fff001fee49 = t521;
    *(uint64_t*)0x7fff001fee48 = v9923;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t522;
    *(uint8_t*)0x7fff001fee36 = t523;
    *(uint8_t*)0x7fff001fee35 = t524;
    *(uint8_t*)0x7fff001fee34 = t525;
    *(uint8_t*)0x7fff001fee33 = t526;
    *(uint8_t*)0x7fff001fee32 = t527;
    *(uint8_t*)0x7fff001fee31 = t528;
    *(uint64_t*)0x7fff001fee30 = v9878;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9992;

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
    *(uint8_t*)0x7fff001fee7f = t529;
    *(uint8_t*)0x7fff001fee7e = t530;
    *(uint8_t*)0x7fff001fee7d = t531;
    *(uint8_t*)0x7fff001fee7c = t532;
    *(uint8_t*)0x7fff001fee7b = t533;
    *(uint8_t*)0x7fff001fee7a = t534;
    *(uint8_t*)0x7fff001fee79 = t535;
    *(uint64_t*)0x7fff001fee78 = v9864;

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
    *(uint8_t*)0x7fff001fee2f = t536;
    *(uint8_t*)0x7fff001fee2e = t537;
    *(uint8_t*)0x7fff001fee2d = t538;
    *(uint8_t*)0x7fff001fee2c = t539;
    *(uint8_t*)0x7fff001fee2b = t540;
    *(uint8_t*)0x7fff001fee2a = t541;
    *(uint8_t*)0x7fff001fee29 = t542;
    *(uint64_t*)0x7fff001fee28 = v10006;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t543;
    *(uint8_t*)0x7fff001fee26 = t544;
    *(uint8_t*)0x7fff001fee25 = t545;
    *(uint8_t*)0x7fff001fee24 = t546;
    *(uint8_t*)0x7fff001fee23 = t547;
    *(uint8_t*)0x7fff001fee22 = t548;
    *(uint8_t*)0x7fff001fee21 = t549;
    *(uint64_t*)0x7fff001fee20 = v9917;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v10117;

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
    *(uint8_t*)0x7fff001feebf = t550;
    *(uint8_t*)0x7fff001feebe = t551;
    *(uint8_t*)0x7fff001feebd = t552;
    *(uint8_t*)0x7fff001feebc = t553;
    *(uint8_t*)0x7fff001feebb = t554;
    *(uint8_t*)0x7fff001feeba = t555;
    *(uint8_t*)0x7fff001feeb9 = t556;
    *(uint64_t*)0x7fff001feeb8 = v9862;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t557;
    *(uint8_t*)0x7fff001feec6 = t558;
    *(uint8_t*)0x7fff001feec5 = t559;
    *(uint8_t*)0x7fff001feec4 = t560;
    *(uint8_t*)0x7fff001feec3 = t561;
    *(uint8_t*)0x7fff001feec2 = t562;
    *(uint8_t*)0x7fff001feec1 = t563;
    *(uint64_t*)0x7fff001feec0 = v9593;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9595;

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
    *(uint8_t*)0x7fff001feee7 = t564;
    *(uint8_t*)0x7fff001feee6 = t565;
    *(uint8_t*)0x7fff001feee5 = t566;
    *(uint8_t*)0x7fff001feee4 = t567;
    *(uint8_t*)0x7fff001feee3 = t568;
    *(uint8_t*)0x7fff001feee2 = t569;
    *(uint8_t*)0x7fff001feee1 = t570;
    *(uint64_t*)0x7fff001feee0 = v9938;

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
    *(uint8_t*)0x7fff001feeff = t571;
    *(uint8_t*)0x7fff001feefe = t572;
    *(uint8_t*)0x7fff001feefd = t573;
    *(uint8_t*)0x7fff001feefc = t574;
    *(uint8_t*)0x7fff001feefb = t575;
    *(uint8_t*)0x7fff001feefa = t576;
    *(uint8_t*)0x7fff001feef9 = t577;
    *(uint64_t*)0x7fff001feef8 = v9935;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t578;
    *(uint8_t*)0x7fff001fee36 = t579;
    *(uint8_t*)0x7fff001fee35 = t580;
    *(uint8_t*)0x7fff001fee34 = t581;
    *(uint8_t*)0x7fff001fee33 = t582;
    *(uint8_t*)0x7fff001fee32 = t583;
    *(uint8_t*)0x7fff001fee31 = t584;
    *(uint64_t*)0x7fff001fee30 = v10133;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v10281;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v9894;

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
    *(uint8_t*)0x7fff001fef37 = t585;
    *(uint8_t*)0x7fff001fef36 = t586;
    *(uint8_t*)0x7fff001fef35 = t587;
    *(uint8_t*)0x7fff001fef34 = t588;
    *(uint8_t*)0x7fff001fef33 = t589;
    *(uint8_t*)0x7fff001fef32 = t590;
    *(uint8_t*)0x7fff001fef31 = t591;
    *(uint64_t*)0x7fff001fef30 = v10130;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9929;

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
    *(uint8_t*)0x7fff001fef67 = t592;
    *(uint8_t*)0x7fff001fef66 = t593;
    *(uint8_t*)0x7fff001fef65 = t594;
    *(uint8_t*)0x7fff001fef64 = t595;
    *(uint8_t*)0x7fff001fef63 = t596;
    *(uint8_t*)0x7fff001fef62 = t597;
    *(uint8_t*)0x7fff001fef61 = t598;
    *(uint64_t*)0x7fff001fef60 = v9926;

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
    *(uint8_t*)0x7fff001fef7f = t599;
    *(uint8_t*)0x7fff001fef7e = t600;
    *(uint8_t*)0x7fff001fef7d = t601;
    *(uint8_t*)0x7fff001fef7c = t602;
    *(uint8_t*)0x7fff001fef7b = t603;
    *(uint8_t*)0x7fff001fef7a = t604;
    *(uint8_t*)0x7fff001fef79 = t605;
    *(uint64_t*)0x7fff001fef78 = v9932;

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
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefb7 = t606;
    *(uint8_t*)0x7fff001fefb6 = t607;
    *(uint8_t*)0x7fff001fefb5 = t608;
    *(uint8_t*)0x7fff001fefb4 = t609;
    *(uint8_t*)0x7fff001fefb3 = t610;
    *(uint8_t*)0x7fff001fefb2 = t611;
    *(uint8_t*)0x7fff001fefb1 = t612;
    *(uint64_t*)0x7fff001fefb0 = v10294;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t613;
    *(uint8_t*)0x7fff001fefbe = t614;
    *(uint8_t*)0x7fff001fefbd = t615;
    *(uint8_t*)0x7fff001fefbc = t616;
    *(uint8_t*)0x7fff001fefbb = t617;
    *(uint8_t*)0x7fff001fefba = t618;
    *(uint8_t*)0x7fff001fefb9 = t619;
    *(uint64_t*)0x7fff001fefb8 = v9920;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9880;

    // 0x180390f3f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10560;

    // 0x18016d1bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10593;

    // 0x18016d1cd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10614;

    // 0x180a55544: push rbp
    *(uint8_t*)0x7fff001fee37 = t613;
    *(uint8_t*)0x7fff001fee36 = t614;
    *(uint8_t*)0x7fff001fee35 = t615;
    *(uint8_t*)0x7fff001fee34 = t616;
    *(uint8_t*)0x7fff001fee33 = t617;
    *(uint8_t*)0x7fff001fee32 = t618;
    *(uint8_t*)0x7fff001fee31 = t619;
    *(uint64_t*)0x7fff001fee30 = v9920;

    // 0x180a55556: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x88;
    *(uint8_t*)0x7fff001fedae = 0x62;
    *(uint8_t*)0x7fff001fedad = 0x87;
    *(uint8_t*)0x7fff001fedac = 0xc8;
    *(uint8_t*)0x7fff001fedab = 0xf4;
    *(uint8_t*)0x7fff001fedaa = 0xb;
    *(uint8_t*)0x7fff001feda9 = 0xa6;
    *(uint64_t*)0x7fff001feda8 = v10677;

    // 0x180a55566: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t620;
    *(uint8_t*)0x7fff001fedde = t621;
    *(uint8_t*)0x7fff001feddd = t622;
    *(uint8_t*)0x7fff001feddc = t623;
    *(uint8_t*)0x7fff001feddb = t624;
    *(uint8_t*)0x7fff001fedda = t625;
    *(uint8_t*)0x7fff001fedd9 = t626;
    *(uint64_t*)0x7fff001fedd8 = v10692;

    // 0x180a5558f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe5df5ec62c84149b;

    // 0x180a55592: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180a555a3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe5df5ec62c84149c;

    // 0x180a555d8: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v10675;

    // 0x180a555e3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t627;
    *(uint8_t*)0x7fff001fee26 = t628;
    *(uint8_t*)0x7fff001fee25 = t629;
    *(uint8_t*)0x7fff001fee24 = t630;
    *(uint8_t*)0x7fff001fee23 = t631;
    *(uint8_t*)0x7fff001fee22 = t632;
    *(uint8_t*)0x7fff001fee21 = t633;
    *(uint64_t*)0x7fff001fee20 = v10816;

    // 0x180a555f5: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t634;
    *(uint8_t*)0x7fff001fed46 = t635;
    *(uint8_t*)0x7fff001fed45 = t636;
    *(uint8_t*)0x7fff001fed44 = t637;
    *(uint8_t*)0x7fff001fed43 = t638;
    *(uint8_t*)0x7fff001fed42 = t639;
    *(uint8_t*)0x7fff001fed41 = t640;
    *(uint64_t*)0x7fff001fed40 = v10831;

    // 0x180a55603: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t641;
    *(uint8_t*)0x7fff001fed3e = t642;
    *(uint8_t*)0x7fff001fed3d = t643;
    *(uint8_t*)0x7fff001fed3c = t644;
    *(uint8_t*)0x7fff001fed3b = t645;
    *(uint8_t*)0x7fff001fed3a = t646;
    *(uint8_t*)0x7fff001fed39 = t647;
    *(uint64_t*)0x7fff001fed38 = v10844;

    // 0x180a55611: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t648;
    *(uint8_t*)0x7fff001fedd6 = t649;
    *(uint8_t*)0x7fff001fedd5 = t650;
    *(uint8_t*)0x7fff001fedd4 = t651;
    *(uint8_t*)0x7fff001fedd3 = t652;
    *(uint8_t*)0x7fff001fedd2 = t653;
    *(uint8_t*)0x7fff001fedd1 = t654;
    *(uint64_t*)0x7fff001fedd0 = v10857;

    // 0x180a5561c: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x80;
    *(uint8_t*)0x7fff001fed2a = 0x29;
    *(uint8_t*)0x7fff001fed29 = 0x1f;
    *(uint64_t*)0x7fff001fed28 = v10870;

    // 0x180a55623: mov edi, dword ptr [rsi + 0xf0]
    *(bytes<0>*)<sym> = t655;

    // 0x180a55629: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t656;
    *(uint8_t*)0x7fff001fed36 = t657;
    *(uint8_t*)0x7fff001fed35 = t658;
    *(uint8_t*)0x7fff001fed34 = t659;
    *(uint8_t*)0x7fff001fed33 = t589;
    *(uint8_t*)0x7fff001fed32 = t590;
    *(uint8_t*)0x7fff001fed31 = t591;
    *(uint64_t*)0x7fff001fed30 = v10884;

    // 0x180a55637: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10897;

    // 0x180a55642: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t660;
    *(uint8_t*)0x7fff001fedbe = t661;
    *(uint8_t*)0x7fff001fedbd = t662;
    *(uint8_t*)0x7fff001fedbc = t663;
    *(uint8_t*)0x7fff001fedbb = t664;
    *(uint8_t*)0x7fff001fedba = t665;
    *(uint8_t*)0x7fff001fedb9 = t666;
    *(uint64_t*)0x7fff001fedb8 = v10910;

    // 0x180a55654: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10925;

    // 0x180a556b1: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xabad40117bf42848;

    // 0x180a556c5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11045;

    // 0x180a556d6: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xc57ccaef6c62cf9c;

    // 0x180a556e7: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xc57ccaef6c62cf9b;

    // 0x180a556f2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11041;

    // 0x180a5571c: mov dword ptr [r9 + rdx], ebx
    *(uint32_t*)0x7fff001fed10 = 0x37bdefcc;

    // 0x180a55741: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v10783;

    // 0x180a55758: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x180a557b3: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v11075;

    // 0x180a557ec: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11402;

    // 0x180a55829: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11476;

    // 0x180a55840: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11476;

    // 0x180a55854: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x3b;
    *(uint8_t*)0x7fff001fedce = 0xc5;
    *(uint8_t*)0x7fff001fedcd = 0x1f;
    *(uint8_t*)0x7fff001fedcc = 0x51;
    *(uint8_t*)0x7fff001fedcb = 0xb0;
    *(uint8_t*)0x7fff001fedca = 0xcf;
    *(uint8_t*)0x7fff001fedc9 = 0x9c;
    *(uint64_t*)0x7fff001fedc8 = v11087;

    // 0x180a5595a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x29;
    *(uint8_t*)0x7fff001fed56 = 0x1f;
    *(uint8_t*)0x7fff001fed55 = 0x58;
    *(uint8_t*)0x7fff001fed54 = 0xd4;
    *(uint8_t*)0x7fff001fed53 = 0x12;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0xd6;
    *(uint64_t*)0x7fff001fed50 = v11842;

    // 0x180a559ac: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69c1a8ca9b8df089;

    // 0x180a559ba: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11956;

    // 0x180a55a4b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t667;
    *(uint8_t*)0x7fff001fed66 = t668;
    *(uint8_t*)0x7fff001fed65 = t669;
    *(uint8_t*)0x7fff001fed64 = t670;
    *(uint8_t*)0x7fff001fed63 = t671;
    *(uint8_t*)0x7fff001fed62 = t672;
    *(uint8_t*)0x7fff001fed61 = t673;
    *(uint64_t*)0x7fff001fed60 = v12125;

    // 0x180a55a6c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t674;
    *(uint8_t*)0x7fff001fed6e = t675;
    *(uint8_t*)0x7fff001fed6d = t676;
    *(uint8_t*)0x7fff001fed6c = t677;
    *(uint8_t*)0x7fff001fed6b = t678;
    *(uint8_t*)0x7fff001fed6a = t679;
    *(uint8_t*)0x7fff001fed69 = t680;
    *(uint64_t*)0x7fff001fed68 = v12163;

    // 0x180a55ab2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t681;
    *(uint8_t*)0x7fff001fed76 = t682;
    *(uint8_t*)0x7fff001fed75 = t683;
    *(uint8_t*)0x7fff001fed74 = t684;
    *(uint8_t*)0x7fff001fed73 = t685;
    *(uint8_t*)0x7fff001fed72 = t686;
    *(uint8_t*)0x7fff001fed71 = t687;
    *(uint64_t*)0x7fff001fed70 = v12243;

    // 0x180a55ad7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12288;

    // 0x180a55b20: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12374;

    // 0x180a55c0a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12656;

    // 0x180a55c56: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6eaf82002ae11fe3;

    // 0x180a55c8e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12810;

    // 0x180a55c9c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xb;
    *(uint8_t*)0x7fff001fed7e = 0xcb;
    *(uint8_t*)0x7fff001fed7d = 0xb8;
    *(uint8_t*)0x7fff001fed7c = 0x86;
    *(uint8_t*)0x7fff001fed7b = 0x24;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0xbb;
    *(uint64_t*)0x7fff001fed78 = v12841;

    // 0x180a55d8e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13111;

    // 0x180a55ddd: cmp r14, rcx
    *(bytes<0>*)<sym> = t688;

    // 0x180a55e1c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t689;
    *(uint8_t*)0x7fff001fee06 = t690;
    *(uint8_t*)0x7fff001fee05 = t691;
    *(uint8_t*)0x7fff001fee04 = t692;
    *(uint8_t*)0x7fff001fee03 = t693;
    *(uint8_t*)0x7fff001fee02 = t694;
    *(uint8_t*)0x7fff001fee01 = t695;
    *(uint64_t*)0x7fff001fee00 = v13285;

    // 0x180a55e57: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13267;

    // 0x180a55e61: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xfd;
    *(uint8_t*)0x7fff001fed96 = 0xac;
    *(uint8_t*)0x7fff001fed95 = 0x5f;
    *(uint8_t*)0x7fff001fed94 = 0xe3;
    *(uint8_t*)0x7fff001fed93 = 0xf8;
    *(uint8_t*)0x7fff001fed92 = 0xf9;
    *(uint8_t*)0x7fff001fed91 = 0x1c;
    *(uint64_t*)0x7fff001fed90 = v13388;

    // 0x180a55e70: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13409;

    // 0x180a55eaa: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13503;

    // 0x180a55eb8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13523;

    // 0x180a55ec0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13541;

    // 0x180a55ecb: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13563;

    // 0x180a55eda: or eax, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x180a55edc: lea r10d, [r15 + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x180a55ef3: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13615;

    // 0x180a55f01: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t697;
    *(uint8_t*)0x7fff001fee26 = t698;
    *(uint8_t*)0x7fff001fee25 = t699;
    *(uint8_t*)0x7fff001fee24 = t700;
    *(uint8_t*)0x7fff001fee23 = t701;
    *(uint8_t*)0x7fff001fee22 = t702;
    *(uint8_t*)0x7fff001fee21 = t703;
    *(uint64_t*)0x7fff001fee20 = v13636;

    // 0x180a55f14: mov r8d, edx
    *(bytes<0>*)<sym> = t704;

    // 0x180a55f17: and r8d, esi
    *(bytes<0>*)<sym> = t705;

    // 0x180a55f1a: and ebx, esi
    *(bytes<0>*)<sym> = t706;

    // 0x180a55f23: mov r14d, edx
    *(bytes<0>*)<sym> = t707;

    // 0x180a55f26: and r14d, esi
    *(bytes<0>*)<sym> = t708;

    // 0x180a55f30: lea r11d, [rax + rdx]
    *(bytes<0>*)<sym> = t707;

    // 0x180a55f34: or edx, eax
    *(bytes<0>*)<sym> = t707;

    // 0x180a55f38: cmp r8d, ebx
    *(bytes<0>*)<sym> = t709;

    // 0x180a55f42: cmp r10d, ebx
    *(bytes<0>*)<sym> = t710;

    // 0x180a55f49: add r11d, edi
    *(bytes<0>*)<sym> = t711;

    // 0x180a55f4f: and ebx, esi
    *(bytes<0>*)<sym> = t712;

    // 0x180a55f51: sub r11d, edx
    *(bytes<0>*)<sym> = t713;

    // 0x180a55f54: sub r11d, r12d
    *(bytes<0>*)<sym> = t714;

    // 0x180a55f57: and esi, r11d
    *(bytes<0>*)<sym> = t715;

    // 0x180a55f70: or r11d, r8d
    *(bytes<0>*)<sym> = t716;

    // 0x180a55f75: cmp r14d, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x180a55f7b: add eax, edi
    *(bytes<0>*)<sym> = t718;

    // 0x180a55f80: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t719;

    // 0x180a55f89: and r14d, edi
    *(bytes<0>*)<sym> = t720;

    // 0x180a55f8c: or r14d, ecx
    *(bytes<0>*)<sym> = t721;

    // 0x180a55f91: cmp esi, ebx
    *(bytes<0>*)<sym> = t722;

    // 0x180a55f96: add edx, r12d
    *(bytes<0>*)<sym> = t723;

    // 0x180a55f99: neg edx
    *(bytes<0>*)<sym> = t724;

    // 0x180a55f9d: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t725;

    // 0x180a55fa6: and ecx, r12d
    *(bytes<0>*)<sym> = t726;

    // 0x180a55fa9: or ecx, eax
    *(bytes<0>*)<sym> = t727;

    // 0x180a55fab: add ecx, r11d
    *(bytes<0>*)<sym> = t728;

    // 0x180a55fae: add r15d, r8d
    *(bytes<0>*)<sym> = t716;

    // 0x180a55fb1: add r15d, r14d
    *(bytes<0>*)<sym> = t729;

    // 0x180a55fb4: sub r15d, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x180a56015: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14129;

    // 0x180a5613c: mov qword ptr [r13], r14
    *(uint8_t*)0x7fff001fee47 = 0xfd;
    *(uint8_t*)0x7fff001fee46 = 0xac;
    *(uint8_t*)0x7fff001fee45 = 0x5f;
    *(uint8_t*)0x7fff001fee44 = 0xe3;
    *(uint8_t*)0x7fff001fee43 = 0xf8;
    *(uint8_t*)0x7fff001fee42 = 0xf9;
    *(uint8_t*)0x7fff001fee41 = 0x1c;
    *(uint64_t*)0x7fff001fee40 = v14484;

    // 0x180a56144: mov qword ptr [r13 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v14499;

    // 0x180a5614c: mov qword ptr [r13 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v14512;

    // 0x180a56150: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v14294;

    // 0x180a56157: mov qword ptr [r13 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v14343;

    // 0x180a5615e: mov qword ptr [r13 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v14441;

    // 0x180a5616c: movzx eax, al
    *(bytes<0>*)<sym> = t731;
    *(bytes<0>*)<sym> = t732;

    // 0x180a5617c: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t733;
    *(uint8_t*)0x7fff001fef0e = t734;
    *(uint8_t*)0x7fff001fef0d = t735;
    *(uint8_t*)0x7fff001fef0c = t736;
    *(uint8_t*)0x7fff001fef0b = t737;
    *(uint8_t*)0x7fff001fef0a = t738;
    *(uint8_t*)0x7fff001fef09 = t739;
    *(uint64_t*)0x7fff001fef08 = v14591;

    // 0x180a56198: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t740;
    *(uint8_t*)0x7fff001fefb6 = t741;
    *(uint8_t*)0x7fff001fefb5 = t742;
    *(uint8_t*)0x7fff001fefb4 = t743;
    *(uint8_t*)0x7fff001fefb3 = t744;
    *(uint8_t*)0x7fff001fefb2 = t745;
    *(uint8_t*)0x7fff001fefb1 = t746;
    *(uint64_t*)0x7fff001fefb0 = v14626;

    // 0x180a5621b: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf;
    *(uint8_t*)0x7fff001fefde = 0x92;
    *(uint8_t*)0x7fff001fefdd = 0xce;
    *(uint8_t*)0x7fff001fefdc = 0xf4;
    *(uint8_t*)0x7fff001fefdb = 0x8d;
    *(uint8_t*)0x7fff001fefda = 0xa0;
    *(uint8_t*)0x7fff001fefd9 = 0x58;
    *(uint64_t*)0x7fff001fefd8 = v14757;

    // 0x1803b443d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1803b4442;

    // 0x1803b444a: call 0x1801f4930
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x1803b444f;

    // 0x1801f4930: push rsi
    *(uint8_t*)0x7fff001feff7 = t747;
    *(uint8_t*)0x7fff001feff6 = t748;
    *(uint8_t*)0x7fff001feff5 = t749;
    *(uint8_t*)0x7fff001feff4 = t750;
    *(uint8_t*)0x7fff001feff3 = t751;
    *(uint8_t*)0x7fff001feff2 = t752;
    *(uint8_t*)0x7fff001feff1 = t753;
    *(uint64_t*)0x7fff001feff0 = v15026;

    // 0x1801f4938: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;
```
