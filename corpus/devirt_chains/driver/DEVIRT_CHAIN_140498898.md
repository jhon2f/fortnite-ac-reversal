# Devirtualized pseudocode — chain driver_140498898

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140498898` |
| seed | `0xa7f9ad101a0edf64` |
| insns_emulated | `2042` |
| expected_insns | `1911` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1846 |
| raw mem_writes | 1701 |
| stmts after lifting | 3547 |
| constant-only writes before fold | 2377 |
| constant-only writes after fold  | 2377 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1704 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v5622 - v5597)
    t2 = (v5659 + v5597)
    t3 = (v6118 * v6126)
    t4 = (v6320 + v6126)
    t5 = (v6322 + v6332)
    t6 = zext<?>(v6460)
    t7 = (v6339 >> 0x20)
    t8 = zext<?>(v6678)
    t9 = (v7709 & v7707)
   t10 = (0x30 + v7690)
   t11 = (v7718 & v7707)
   t12 = (v7727 >> 0x25)
   t13 = zext<?>(v7744)
   t14 = zext<?>(v7747)
   t15 = (v7748 << 0x25)
   t16 = (v7756 | v7720)
   t17 = concat(extract<63:8>(v7720), 0x0)
   t18 = (v7827 - v7763)
   t19 = (v7869 * v7692)
   t20 = (v7886 >> 0x25)
   t21 = (v7871 + 0x14)
   t22 = (v7895 & v7707)
   t23 = zext<?>(v7918)
   t24 = (v7919 << 0x25)
   t25 = (v7927 | v7903)
   t26 = (v7941 - v7934)
   t27 = (v7690 + 0x38)
   t28 = (v7966 & v7707)
   t29 = zext<?>(v7989)
   t30 = (v7990 << 0x25)
   t31 = (v7998 | v7974)
   t32 = (v8153 - v8005)
   t33 = (v9818 ^ v9814)
   t34 = (v9820 * v9814)
   t35 = (v9831 >> 0x3c)
   t36 = (v9857 >> 0x20)
   t37 = zext<?>(v9868)
   t38 = (v9861 >> (zext<64>(extract<7:0>(v9833)) & 0x3f))
   t39 = (v9890 ^ v9888)
   t40 = (v9892 * v9888)
   t41 = (v9903 >> 0x3c)
   t42 = (v9912 >> 0x20)
   t43 = zext<?>(v9923)
   t44 = (v9916 >> (zext<64>(extract<7:0>(v9905)) & 0x3f))
   t45 = (v9871 ^ v9827)
   t46 = (v9933 * v9814)
   t47 = (v9926 ^ v9899)
   t48 = (v9944 * v9888)
   t49 = (v9940 ^ v9951)
   t50 = (v9964 ^ v9962)
   t51 = (v9966 * v9962)
   t52 = (v9977 >> 0x3c)
   t53 = (v9986 >> 0x20)
   t54 = zext<?>(v9997)
   t55 = (v9990 >> (zext<64>(extract<7:0>(v9979)) & 0x3f))
   t56 = (v10007 ^ v9955)
   t57 = (v10000 ^ v9973)
   t58 = (v10016 * v9962)
   t59 = (v10023 ^ v9951)
   t60 = (v10034 ^ v10027)
   t61 = concat(extract<63:8>(v10027), 0x1)
   t62 = (v10043 | v10009)
   t63 = concat(extract<63:8>(v9899), ((v10118 == 1) ? 0x1 : 0x0))
   t64 = (v10135 ^ v10133)
   t65 = (v10137 * v10133)
   t66 = (v10148 >> 0x3c)
   t67 = (v10157 >> 0x20)
   t68 = zext<?>(v10168)
   t69 = (v10161 >> (zext<64>(extract<7:0>(v10150)) & 0x3f))
   t70 = (v10171 ^ v10144)
   t71 = (v10178 * v10133)
   t72 = concat(extract<63:8>(v9899), (((v10118 == 1) ? 0x1 : 0x0) & 0x1))
   t73 = (v10185 ^ v9951)
   t74 = (v10203 ^ v10196)
   t75 = concat(0x0, ((v10217 == 1) ? 0x1 : 0x0))
   t76 = (v10236 ^ v10234)
   t77 = (v10238 * v10234)
   t78 = (v10249 >> 0x3c)
   t79 = (v10258 >> 0x20)
   t80 = zext<?>(v10269)
   t81 = (v10262 >> (zext<64>(extract<7:0>(v10251)) & 0x3f))
   t82 = zext<?>(v10280)
   t83 = zext<?>(v10283)
   t84 = (v10272 ^ v10245)
   t85 = (v10304 * v10234)
   t86 = (v10311 ^ v9951)
   t87 = (v10333 - v10081)
   t88 = (v10335 - v10100)
   t89 = (v10364 + v10356)
   t90 = (v10366 * v10291)
   t91 = concat(extract<63:8>(v10291), 0x0)
   t92 = zext<?>(v10598)
   t93 = concat(extract<63:8>(v10599), 0x0)
   t94 = (v10608 + v10592)
   t95 = (v10610 + v10343)
   t96 = (v10626 - v10618)
   t97 = (v10844 - v10592)
   t98 = (v10868 + v10860)
   t99 = (v10618 + v8657)
  t100 = (v10894 + v10886)
  t101 = (v10966 * v11025)
  t102 = (v11055 - v10931)
  t103 = (v11065 + v11057)
  t104 = (v11067 * v11025)
  t105 = (v11077 + v11085)
  t106 = (v11104 | v10113)
  t107 = concat(0x7b567b3d614329, ((v11111 == 0) ? 0x1 : 0x0))
  t108 = concat(0x7b567b3d614329, (((v11111 == 0) ? 0x1 : 0x0) & 0x5a))
  t109 = zext<?>(v11130)
  t110 = (v11142 * v11133)
  t111 = (v11146 + v8193)
  t112 = (v11219 * v11025)
  t113 = (v11480 * v7692)
  t114 = (v11482 * v11133)
  t115 = (v11486 + v7871)
  t116 = (v11500 * v11025)
  t117 = (v11788 + v10315)
  t118 = (v11796 - v11816)
  t119 = (v11836 + v11828)
  t120 = (v11838 * v11846)
  t121 = (v11848 + v11820)
  t122 = (v11758 - v11852)
  t123 = (v12166 * v11846)
  t124 = (v12156 - v12174)
  t125 = (v12186 + v12178)
  t126 = (v12206 + v12200)
  t127 = (v12242 + v12174)
  t128 = (v12274 + v12266)
  t129 = (v12276 + v11631)
  t130 = (v12460 * v12458)
  t131 = (v12466 >> 0x20)
  t132 = (v12475 >> 0x3c)
  t133 = (v12468 >> (zext<64>(extract<7:0>(v12477)) & 0x3f))
  t134 = (v12484 ^ v12462)
  t135 = (v12493 * v12458)
  t136 = (v12500 ^ v12454)
  t137 = (v12456 << 0x30)
  t138 = (v12511 | v12350)
  t139 = (v12525 * v12504)
  t140 = -(v12527)
  t141 = (v12543 * v12504)
  t142 = (v12549 ^ v12454)
  t143 = (v12551 ^ v12545)
  t144 = (v12565 * v12504)
  t145 = (v12571 - v12567)
  t146 = (v12637 * v12635)
  t147 = (v12643 >> 0x20)
  t148 = (v12652 >> 0x3c)
  t149 = (v12645 >> (zext<64>(extract<7:0>(v12654)) & 0x3f))
  t150 = (v12661 ^ v12639)
  t151 = (v12668 * v12635)
  t152 = (v12675 ^ v12633)
  t153 = (v12686 * v12679)
  t154 = (v12692 ^ v12688)
  t155 = (v12701 * v12679)
  t156 = (v12707 ^ v12703)
  t157 = (v12716 * v12679)
  t158 = (v12722 ^ v12718)
  t159 = (v12741 * v12631)
  t160 = extract<127:64>((zext<?>(v12741) * zext<?>(v12631)))
  t161 = extract<63:0>(bvudiv(concat(v12744, v12743), 0x0))
  t162 = extract<63:0>(bvurem(concat(v12744, v12743), 0x0))
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v5699)
  t248 = extract<55:48>(v5699)
  t249 = extract<47:40>(v5699)
  t250 = extract<39:32>(v5699)
  t251 = extract<31:24>(v5699)
  t252 = extract<23:16>(v5699)
  t253 = extract<15:8>(v5699)
  t254 = extract<63:56>(v5663)
  t255 = extract<55:48>(v5663)
  t256 = extract<47:40>(v5663)
  t257 = extract<39:32>(v5663)
  t258 = extract<31:24>(v5663)
  t259 = extract<23:16>(v5663)
  t260 = extract<15:8>(v5663)
  t261 = extract<63:56>(v5852)
  t262 = extract<55:48>(v5852)
  t263 = extract<47:40>(v5852)
  t264 = extract<39:32>(v5852)
  t265 = extract<31:24>(v5852)
  t266 = extract<23:16>(v5852)
  t267 = extract<15:8>(v5852)
  t268 = extract<63:56>(v6128)
  t269 = extract<55:48>(v6128)
  t270 = extract<47:40>(v6128)
  t271 = extract<39:32>(v6128)
  t272 = extract<31:24>(v6128)
  t273 = extract<23:16>(v6128)
  t274 = extract<15:8>(v6128)
  t275 = extract<63:56>(v6267)
  t276 = extract<55:48>(v6267)
  t277 = extract<47:40>(v6267)
  t278 = extract<39:32>(v6267)
  t279 = extract<31:24>(v6267)
  t280 = extract<23:16>(v6267)
  t281 = extract<15:8>(v6267)
  t282 = extract<31:0>((v6452 + v6339))
  t283 = (extract<31:0>(v6663) + 0x8ea5d303)
  t284 = extract<63:56>(v7663)
  t285 = extract<55:48>(v7663)
  t286 = extract<47:40>(v7663)
  t287 = extract<39:32>(v7663)
  t288 = extract<31:24>(v7663)
  t289 = extract<23:16>(v7663)
  t290 = extract<15:8>(v7663)
  t291 = extract<63:56>(v7692)
  t292 = extract<55:48>(v7692)
  t293 = extract<47:40>(v7692)
  t294 = extract<39:32>(v7692)
  t295 = extract<31:24>(v7692)
  t296 = extract<23:16>(v7692)
  t297 = extract<15:8>(v7692)
  t298 = (v7720 - v7711)
  t299 = extract<31:0>(v7729)
  t300 = (v7744 + zext<?>(v7738))
  t301 = extract<63:56>(v7871)
  t302 = extract<55:48>(v7871)
  t303 = extract<47:40>(v7871)
  t304 = extract<39:32>(v7871)
  t305 = extract<31:24>(v7871)
  t306 = extract<23:16>(v7871)
  t307 = extract<15:8>(v7871)
  t308 = (v7903 - 0x14)
  t309 = (extract<31:0>(v7888) + zext<?>(v7912))
  t310 = (v7974 - 0x38)
  t311 = (extract<31:0>(v7729) + zext<?>(v7983))
  t312 = extract<63:56>(v8670)
  t313 = extract<55:48>(v8670)
  t314 = extract<47:40>(v8670)
  t315 = extract<39:32>(v8670)
  t316 = extract<31:24>(v8670)
  t317 = extract<23:16>(v8670)
  t318 = extract<15:8>(v8670)
  t319 = extract<63:56>(v8683)
  t320 = extract<55:48>(v8683)
  t321 = extract<47:40>(v8683)
  t322 = extract<39:32>(v8683)
  t323 = extract<31:24>(v8683)
  t324 = extract<23:16>(v8683)
  t325 = extract<15:8>(v8683)
  t326 = extract<63:56>(v8696)
  t327 = extract<55:48>(v8696)
  t328 = extract<47:40>(v8696)
  t329 = extract<39:32>(v8696)
  t330 = extract<31:24>(v8696)
  t331 = extract<23:16>(v8696)
  t332 = extract<15:8>(v8696)
  t333 = extract<63:56>(v8722)
  t334 = extract<55:48>(v8722)
  t335 = extract<47:40>(v8722)
  t336 = extract<39:32>(v8722)
  t337 = extract<31:24>(v8722)
  t338 = extract<23:16>(v8722)
  t339 = extract<15:8>(v8722)
  t340 = extract<31:0>(v9833)
  t341 = extract<31:0>(v9905)
  t342 = extract<31:0>(v9979)
  t343 = extract<63:56>(v10113)
  t344 = extract<55:48>(v10113)
  t345 = extract<47:40>(v10113)
  t346 = extract<39:32>(v10113)
  t347 = extract<31:24>(v10113)
  t348 = extract<23:16>(v10113)
  t349 = extract<15:8>(v10113)
  t350 = extract<31:0>(v10150)
  t351 = extract<63:56>(v10212)
  t352 = extract<55:48>(v10212)
  t353 = extract<47:40>(v10212)
  t354 = extract<39:32>(v10212)
  t355 = extract<31:24>(v10212)
  t356 = extract<23:16>(v10212)
  t357 = extract<15:8>(v10212)
  t358 = extract<31:0>(v10251)
  t359 = (((v10118 == 1) ? 0x1 : 0x0) & 0x1)
  t360 = zext<?>(v10279)
  t361 = (extract<31:0>(v10232) & v10280)
  t362 = extract<63:56>(v10284)
  t363 = extract<55:48>(v10284)
  t364 = extract<47:40>(v10284)
  t365 = extract<39:32>(v10284)
  t366 = extract<31:24>(v10283)
  t367 = extract<23:16>(v10283)
  t368 = extract<15:8>(v10283)
  t369 = extract<63:56>(v10315)
  t370 = extract<55:48>(v10315)
  t371 = extract<47:40>(v10315)
  t372 = extract<39:32>(v10315)
  t373 = extract<31:24>(v10315)
  t374 = extract<23:16>(v10315)
  t375 = extract<15:8>(v10315)
  t376 = extract<31:0>(v10596)
  t377 = extract<63:56>(v10908)
  t378 = extract<55:48>(v10908)
  t379 = extract<47:40>(v10908)
  t380 = extract<39:32>(v10908)
  t381 = extract<31:24>(v10908)
  t382 = extract<23:16>(v10908)
  t383 = extract<15:8>(v10908)
  t384 = extract<63:56>(v11036)
  t385 = extract<55:48>(v11036)
  t386 = extract<47:40>(v11036)
  t387 = extract<39:32>(v11036)
  t388 = extract<31:24>(v11036)
  t389 = extract<23:16>(v11036)
  t390 = extract<15:8>(v11036)
  t391 = (((v11111 == 0) ? 0x1 : 0x0) & 0x5a)
  t392 = zext<?>(v11129)
  t393 = extract<63:56>(v11231)
  t394 = extract<55:48>(v11231)
  t395 = extract<47:40>(v11231)
  t396 = extract<39:32>(v11231)
  t397 = extract<31:24>(v11231)
  t398 = extract<23:16>(v11231)
  t399 = extract<15:8>(v11231)
  t400 = extract<63:56>(v11631)
  t401 = extract<55:48>(v11631)
  t402 = extract<47:40>(v11631)
  t403 = extract<39:32>(v11631)
  t404 = extract<31:24>(v11631)
  t405 = extract<23:16>(v11631)
  t406 = extract<15:8>(v11631)
  t407 = extract<63:56>(v11644)
  t408 = extract<55:48>(v11644)
  t409 = extract<47:40>(v11644)
  t410 = extract<39:32>(v11644)
  t411 = extract<31:24>(v11644)
  t412 = extract<23:16>(v11644)
  t413 = extract<15:8>(v11644)
  t414 = extract<63:56>(v11089)
  t415 = extract<55:48>(v11089)
  t416 = extract<47:40>(v11089)
  t417 = extract<39:32>(v11089)
  t418 = extract<31:24>(v11089)
  t419 = extract<23:16>(v11089)
  t420 = extract<15:8>(v11089)
  t421 = extract<63:56>(v11150)
  t422 = extract<55:48>(v11150)
  t423 = extract<47:40>(v11150)
  t424 = extract<39:32>(v11150)
  t425 = extract<31:24>(v11150)
  t426 = extract<23:16>(v11150)
  t427 = extract<15:8>(v11150)
  t428 = extract<63:56>(v11679)
  t429 = extract<55:48>(v11679)
  t430 = extract<47:40>(v11679)
  t431 = extract<39:32>(v11679)
  t432 = extract<31:24>(v11679)
  t433 = extract<23:16>(v11679)
  t434 = extract<15:8>(v11679)
  t435 = extract<63:56>(v11490)
  t436 = extract<55:48>(v11490)
  t437 = extract<47:40>(v11490)
  t438 = extract<39:32>(v11490)
  t439 = extract<31:24>(v11490)
  t440 = extract<23:16>(v11490)
  t441 = extract<15:8>(v11490)
  t442 = extract<63:56>(v11512)
  t443 = extract<55:48>(v11512)
  t444 = extract<47:40>(v11512)
  t445 = extract<39:32>(v11512)
  t446 = extract<31:24>(v11512)
  t447 = extract<23:16>(v11512)
  t448 = extract<15:8>(v11512)
  t449 = extract<63:56>(v11874)
  t450 = extract<55:48>(v11874)
  t451 = extract<47:40>(v11874)
  t452 = extract<39:32>(v11874)
  t453 = extract<31:24>(v11874)
  t454 = extract<23:16>(v11874)
  t455 = extract<15:8>(v11874)
  t456 = extract<63:56>(v12332)
  t457 = extract<55:48>(v12332)
  t458 = extract<47:40>(v12332)
  t459 = extract<39:32>(v12332)
  t460 = extract<31:24>(v12332)
  t461 = extract<23:16>(v12332)
  t462 = extract<15:8>(v12332)
  t463 = extract<63:56>(v12340)
  t464 = extract<55:48>(v12340)
  t465 = extract<47:40>(v12340)
  t466 = extract<39:32>(v12340)
  t467 = extract<31:24>(v12340)
  t468 = extract<23:16>(v12340)
  t469 = extract<15:8>(v12340)
  t470 = extract<63:56>(v12372)
  t471 = extract<55:48>(v12372)
  t472 = extract<47:40>(v12372)
  t473 = extract<39:32>(v12372)
  t474 = extract<31:24>(v12372)
  t475 = extract<23:16>(v12372)
  t476 = extract<15:8>(v12372)
  t477 = extract<63:56>(v12370)
  t478 = extract<55:48>(v12370)
  t479 = extract<47:40>(v12370)
  t480 = extract<39:32>(v12370)
  t481 = extract<31:24>(v12370)
  t482 = extract<23:16>(v12370)
  t483 = extract<15:8>(v12370)
  t484 = extract<63:56>(v12454)
  t485 = extract<55:48>(v12454)
  t486 = extract<47:40>(v12454)
  t487 = extract<39:32>(v12454)
  t488 = extract<31:24>(v12454)
  t489 = extract<23:16>(v12454)
  t490 = extract<15:8>(v12454)
  t491 = extract<63:56>(v12491)
  t492 = extract<55:48>(v12491)
  t493 = extract<47:40>(v12491)
  t494 = extract<39:32>(v12491)
  t495 = extract<31:24>(v12491)
  t496 = extract<23:16>(v12491)
  t497 = extract<15:8>(v12491)
  t498 = extract<63:56>(v12504)
  t499 = extract<55:48>(v12504)
  t500 = extract<47:40>(v12504)
  t501 = extract<39:32>(v12504)
  t502 = extract<31:24>(v12504)
  t503 = extract<23:16>(v12504)
  t504 = extract<15:8>(v12504)
  t505 = (v12709 & v12694)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14193966c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141386abd: mov r13, r12
    r13 = v2673;

    // 0x141386ac0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141386ac8: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x141386ada: mov rdi, rax
    rdi = v2831;

    // 0x141386add: mov r8, rax
    r8 = v2831;

    // 0x141386ae0: mov r9, rax
    r9 = v2831;

    // 0x141386ae3: mov r11, rax
    r11 = v2831;

    // 0x141386aeb: mov r10, rax
    r10 = v2831;

    // 0x141386aee: xor r11, rsi
    r11 = v2835;

    // 0x141386af5: mov rdx, r11
    rdx = v2865;

    // 0x141386b03: mov rbx, r11
    rbx = v2865;

    // 0x141386b21: xor rdi, rsi
    rdi = v2926;

    // 0x141386b28: mov rdx, rdi
    rdx = v2935;

    // 0x141386b2f: mov r11, rdi
    r11 = v2935;

    // 0x141386b65: xor r8, rdi
    r8 = v3007;

    // 0x141386b6c: mov rdx, r8
    rdx = v3016;

    // 0x141386b73: mov rbx, r8
    rbx = v3016;

    // 0x141386bac: xor r9, rdi
    r9 = v3095;

    // 0x141386bb3: mov rdx, r9
    rdx = v3104;

    // 0x141386bba: mov r8, r9
    r8 = v3104;

    // 0x141386bfa: xor r10, rdi
    r10 = v3185;

    // 0x141386c01: mov rdx, r10
    rdx = v3194;

    // 0x141386c08: mov r8, r10
    r8 = v3194;

    // 0x141386c6d: mov rax, qword ptr [r13 + 0x198]
    rax = v2729;

    // 0x141386c88: mov r8, rax
    r8 = v3336;

    // 0x141386c92: mov rdx, r8
    rdx = v3349;

    // 0x141386ca4: mov r9, r8
    r9 = v3349;

    // 0x141386cc2: mov r10, rax
    r10 = v3336;

    // 0x141386cc5: mov r11, rax
    r11 = v3336;

    // 0x141386ccf: mov rdx, r10
    rdx = v3423;

    // 0x141386cd6: mov r8, r10
    r8 = v3423;

    // 0x141386ce3: xor r8, r10
    r8 = v3423;

    // 0x141386cea: mov rcx, r14
    rcx = v2833;

    // 0x141386d11: sub r15, r12
    r15 = v3513;

    // 0x141386d3d: mov rsi, r11
    rsi = v3414;

    // 0x141386d40: mov r10, r11
    r10 = v3414;

    // 0x141386d4a: mov rdx, r10
    rdx = v3575;

    // 0x141386d51: mov r11, r10
    r11 = v3575;

    // 0x141386d96: mov r10, rsi
    r10 = v3564;

    // 0x141386da5: mov rdx, r10
    rdx = v3692;

    // 0x141386dac: mov r11, r10
    r11 = v3692;

    // 0x141386de3: mov r10, rsi
    r10 = v3564;

    // 0x141386ded: mov rdx, r10
    rdx = v3780;

    // 0x141386df4: mov r11, r10
    r11 = v3780;

    // 0x141386e08: mov rsi, rcx
    rsi = v3822;

    // 0x141386e13: xor r11, r10
    r11 = v3780;

    // 0x141386e1d: mov r10, r11
    r10 = v3853;

    // 0x141386e28: add r15, r12
    r15 = v3284;

    // 0x141386e2b: mov rax, qword ptr [r13 + 0x1a0]
    rax = v2742;

    // 0x141386e32: mov r8, qword ptr [r13 + 0x1a8]
    r8 = v2755;

    // 0x141386e4e: sub r10, r15
    r10 = v3860;

    // 0x141386e5b: mov rbx, r8
    rbx = v3896;

    // 0x141386e65: mov rdx, rbx
    rdx = v3933;

    // 0x141386e6c: mov r9, rbx
    r9 = v3933;

    // 0x141386e8e: xor r9, rbx
    r9 = v3933;

    // 0x141386e9f: mov r11, r8
    r11 = v3896;

    // 0x141386ea9: mov rdx, r11
    rdx = v4009;

    // 0x141386eb0: mov rbx, r11
    rbx = v4009;

    // 0x141386ec8: mov rcx, rax
    rcx = v3881;

    // 0x141386efc: mov r11, r8
    r11 = v3896;

    // 0x141386f06: mov rdx, r11
    rdx = v4123;

    // 0x141386f0d: mov r14, r11
    r14 = v4123;

    // 0x141386f1a: xor r14, r11
    r14 = v4123;

    // 0x141386f46: mov r11, r8
    r11 = v3896;

    // 0x141386f50: mov rdx, r11
    rdx = v4218;

    // 0x141386f57: mov r14, r11
    r14 = v4218;

    // 0x141386f64: xor r14, r11
    r14 = v4218;

    // 0x141386f8d: mov rsi, rcx
    rsi = v4299;

    // 0x141386fa6: mov rdx, r8
    rdx = v4328;

    // 0x141386fad: mov rbx, r8
    rbx = v4328;

    // 0x141386fcc: add r12, r15
    r12 = v3873;

    // 0x141386fcf: mov rax, rbx
    rax = v4372;

    // 0x141386fd2: sub rax, r12
    rax = v4398;

    // 0x141386fe6: mov rbx, rcx
    rbx = v4418;

    // 0x141386ff5: mov r13, qword ptr [rsp + 0x58]
    r13 = v2833;

    // 0x141387019: mov r15, qword ptr [rsp + 0x60]
    r15 = v2831;

    // 0x14138701e: mov rdi, r15
    rdi = v4477;

    // 0x14138702b: xor rdi, r8
    rdi = v4481;

    // 0x141387032: mov rdx, rdi
    rdx = v4490;

    // 0x141387040: mov r9, rdi
    r9 = v4490;

    // 0x141387054: mov rdi, r15
    rdi = v4477;

    // 0x141387061: xor rdi, r8
    rdi = v4553;

    // 0x141387068: mov rdx, rdi
    rdx = v4562;

    // 0x14138706f: mov r11, rdi
    r11 = v4562;

    // 0x141387093: mov rdi, r15
    rdi = v4477;

    // 0x1413870a0: xor rdi, r8
    rdi = v4624;

    // 0x1413870a7: mov rdx, rdi
    rdx = v4633;

    // 0x1413870ae: mov r11, rdi
    r11 = v4633;

    // 0x1413870dc: mov rdi, rbx
    rdi = v4422;

    // 0x1413870f2: sub rbx, r8
    rbx = v4724;

    // 0x141387108: mov r11, r15
    r11 = v4477;

    // 0x14138710b: mov rbp, r15
    rbp = v4477;

    // 0x141387118: xor r11, r14
    r11 = v4764;

    // 0x14138711f: mov rdx, r11
    rdx = v4773;

    // 0x141387126: mov r15, r11
    r15 = v4773;

    // 0x141387152: mov r13, rdx
    r13 = v4848;

    // 0x141387155: mov r11, rbp
    r11 = v4762;

    // 0x141387162: xor r11, r14
    r11 = v4854;

    // 0x141387169: mov rdx, r11
    rdx = v4863;

    // 0x141387170: mov r15, r11
    r15 = v4863;

    // 0x141387184: mov rbp, r13
    rbp = v4898;

    // 0x141387191: sub r15, r12
    r15 = v4918;

    // 0x141387194: sub r15, rdi
    r15 = v4925;

    // 0x141387197: sub r15, rbx
    r15 = v4933;

    // 0x1413871a7: mov rsi, qword ptr [rsp + 0x90]
    rsi = v3883;

    // 0x1413871af: mov r10, rsi
    r10 = v4959;

    // 0x1413871c3: mov rdx, r10
    rdx = v4972;

    // 0x1413871ca: mov r11, r10
    r11 = v4972;

    // 0x1413871da: mov r15, rsi
    r15 = v4959;

    // 0x1413871ee: mov rdx, r15
    rdx = v5023;

    // 0x1413871f5: mov r10, r15
    r10 = v5023;

    // 0x141387211: mov r13, rbp
    r13 = v4905;

    // 0x14138722f: mov r11, rsi
    r11 = v4959;

    // 0x141387243: mov rdx, r11
    rdx = v5123;

    // 0x14138724a: mov r15, r11
    r15 = v5123;

    // 0x141387280: mov rdx, rsi
    rdx = v4959;

    // 0x141387283: mov rbp, rsi
    rbp = v4959;

    // 0x141387297: mov r15, rdx
    r15 = v5222;

    // 0x14138729e: mov r14, rdx
    r14 = v5222;

    // 0x1413872cf: mov rsi, rbp
    rsi = v5211;

    // 0x1413872e3: mov rdx, rsi
    rdx = v5312;

    // 0x1413872ea: mov r14, rsi
    r14 = v5312;

    // 0x1413872ff: mov rdx, rax
    rdx = v5354;

    // 0x141387314: mov rax, r14
    rax = v5374;

    // 0x141387317: sub rax, r12
    rax = v5392;

    // 0x14138731a: sub rax, qword ptr [rsp + 8]
    rax = v5394;

    // 0x14138731f: sub rax, rbx
    rax = v5402;

    // 0x141387322: sub rax, r9
    rax = v5410;

    // 0x141387332: mov r14, qword ptr [rsp + 0xb8]
    r14 = v2829;

    // 0x14138733a: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x141387342: add r8, rax
    r8 = v5438;

    // 0x141387345: add r8, rbx
    r8 = v5451;

    // 0x141387348: add r8, r9
    r8 = v5459;

    // 0x141387358: mov rbx, rdx
    rbx = v5361;

    // 0x141387367: add rax, rcx
    rax = v5477;

    // 0x14138736a: mov r15, rax
    r15 = v5502;

    // 0x14138737a: mov rsi, qword ptr [rsp + 0x78]
    rsi = v3564;

    // 0x14138737f: mov rcx, rsi
    rcx = v5525;

    // 0x1413873b4: or rcx, rdi
    rcx = v5590;

    // 0x1413873c3: or rax, qword ptr [rsp + 0x10]
    rax = v4443;

    // 0x1413873c8: mov rdi, qword ptr [r14 + 8]
    rdi = v2048;

    // 0x1413873cc: sub rdi, rcx
    rdi = t1;

    // 0x1413873cf: mov r8, r13
    r8 = v5075;

    // 0x1413873da: or rbx, r13
    rbx = v5075;

    // 0x1413873dd: or rax, rbx
    rax = v5615;

    // 0x1413873e0: imul rdi, rax
    rdi = v5624;

    // 0x1413873e4: add rdi, rcx
    rdi = t2;

    // 0x1413873e7: mov r9, qword ptr [r14 + 0xa8]
    r9 = v2315;

    // 0x1413873f3: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2390;

    // 0x1413873ff: mov r11, qword ptr [r14 + 0xe8]
    r11 = v2051;

    // 0x141387406: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2057;

    // 0x141387415: mov rdx, qword ptr [r14 + 0x170]
    rdx = v2049;

    // 0x141387423: mov rdi, qword ptr [rsp + 0xa8]
    rdi = v3493;

    // 0x14138742b: mov rbp, qword ptr [rsp + 0x68]
    rbp = v4734;

    // 0x141387430: or rdi, rbp
    rdi = v5738;

    // 0x141387433: or rdi, qword ptr [rsp + 0xa0]
    rdi = v3266;

    // 0x14138743b: mov rsi, qword ptr [rsp + 0x88]
    rsi = v3822;

    // 0x141387443: or rdi, rsi
    rdi = v5754;

    // 0x141387446: or rdi, rbx
    rdi = v5645;

    // 0x141387449: mov r12, qword ptr [rsp + 0x70]
    r12 = v4299;

    // 0x14138744e: or rdi, r12
    rdi = v5770;

    // 0x141387469: add rbx, rcx
    rbx = v5785;

    // 0x141387477: mov r15, qword ptr [rsp + 0x58]
    r15 = v2833;

    // 0x141387485: mov r13, qword ptr [rsp + 0xd8]
    r13 = v3323;

    // 0x14138748d: mov rbx, r13
    rbx = v5829;

    // 0x141387493: sub r11, rbx
    r11 = v5697;

    // 0x141387496: imul r11, rax
    r11 = v5840;

    // 0x14138749a: add r11, rbx
    r11 = v5848;

    // 0x1413874a9: mov r9, qword ptr [rsp + 0x60]
    r9 = v2831;

    // 0x1413874ae: mov rcx, r9
    rcx = v5878;

    // 0x1413874b1: mov r11, qword ptr [rsp + 0x78]
    r11 = v3564;

    // 0x1413874c1: or r10, rsi
    r10 = v5894;

    // 0x1413874c4: imul r10, rcx
    r10 = v5884;

    // 0x1413874cb: mov rsi, qword ptr [rsp + 0x80]
    rsi = v3881;

    // 0x1413874d3: mov r11, rsi
    r11 = v5920;

    // 0x1413874e9: mov rbx, rsi
    rbx = v5920;

    // 0x1413874f0: sub r11, r10
    r11 = v5933;

    // 0x141387506: sub r12, r10
    r12 = v5974;

    // 0x141387509: mov rcx, rsi
    rcx = v5920;

    // 0x14138750c: sub rcx, r10
    rcx = v5989;

    // 0x14138750f: sub rbx, r10
    rbx = v5939;

    // 0x141387512: add r10, r11
    r10 = v5951;

    // 0x141387515: sub r12, r11
    r12 = v5981;

    // 0x141387518: sub rcx, r11
    rcx = v5991;

    // 0x14138751b: sub rbx, r11
    rbx = v5999;

    // 0x141387522: add r10, r12
    r10 = v6039;

    // 0x141387525: sub rcx, r12
    rcx = v6023;

    // 0x141387528: sub rbx, r12
    rbx = v6031;

    // 0x14138752f: add r10, rcx
    r10 = v6067;

    // 0x141387532: sub rbx, rcx
    rbx = v6059;

    // 0x14138753e: add rbx, r10
    rbx = v6071;

    // 0x141387560: add rdi, rcx
    rdi = v6116;

    // 0x141387563: mov rsi, qword ptr [rsp + 0xb0]
    rsi = v5699;

    // 0x14138756b: imul rdi, rsi
    rdi = t3;

    // 0x141387579: mov rdi, r13
    rdi = v5829;

    // 0x14138757c: mov r12, r13
    r12 = v5829;

    // 0x141387589: mov r11, rcx
    r11 = v6143;

    // 0x14138758c: or r11, r10
    r11 = v6156;

    // 0x14138758f: add r10, rcx
    r10 = v6156;

    // 0x14138759d: add rcx, r11
    rcx = v6175;

    // 0x1413875be: or rcx, rbx
    rcx = v6241;

    // 0x1413875c1: sub rdx, rcx
    rdx = v5712;

    // 0x1413875c4: imul rdx, rax
    rdx = v6255;

    // 0x1413875c8: add rdx, rcx
    rdx = v6263;

    // 0x1413875ff: add rax, rsi
    rax = t4;

    // 0x14138760f: add rax, rcx
    rax = t5;

    // 0x141387633: mov rcx, r15
    rcx = v5810;

    // 0x141387677: lea r11d, [r10 + rax]
    r11 = t6;

    // 0x1413876f9: shr rax, 0x20
    rax = t7;

    // 0x141387700: add eax, ebx
    rax = t8;

    // 0x14138774b: mov r11, qword ptr [rsp + 0x18]
    r11 = v5684;

    // 0x141387750: mov r12, qword ptr [rsp + 8]
    r12 = v5438;

    // 0x14138777f: mov r9, qword ptr [rsp + 0x80]
    r9 = v3881;

    // 0x1413877de: mov r8, qword ptr [rsp + 0xe8]
    r8 = v4059;

    // 0x1413877ef: mov rdi, r8
    rdi = v7037;

    // 0x14138785b: mov rdi, qword ptr [rsp + 0x90]
    rdi = v3883;

    // 0x14138790b: mov rdx, qword ptr [rsp + 0xa0]
    rdx = v3266;

    // 0x14138792f: add rdx, rcx
    rdx = v7463;

    // 0x14138793b: sub rcx, rdx
    rcx = v7459;

    // 0x141387948: add rsi, rcx
    rsi = v7485;

    // 0x141387954: sub rcx, rsi
    rcx = v7477;

    // 0x141387961: lea r8, [rcx + rdi]
    r8 = v7507;

    // 0x14138796b: sub rcx, r8
    rcx = v7499;

    // 0x141387978: add r9, rcx
    r9 = v7523;

    // 0x141387981: sub rcx, r9
    rcx = v7515;

    // 0x14138798e: add r10, rcx
    r10 = v7545;

    // 0x14138799a: sub rcx, r10
    rcx = v7537;

    // 0x14138799d: add rcx, rdi
    rcx = v7507;

    // 0x1413879a9: add rax, r11
    rax = v6845;

    // 0x1413879ac: add rax, rdx
    rax = v7579;

    // 0x1413879af: add rax, rsi
    rax = v7587;

    // 0x1413879b2: add rax, r8
    rax = v7595;

    // 0x1413879b5: add rax, r9
    rax = v7603;

    // 0x1413879b8: add rax, r10
    rax = v7611;

    // 0x1413879bb: add rax, rcx
    rax = v7619;

    // 0x1413879d3: mov r12, r14
    r12 = v5436;

    // 0x1413879dd: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v7668;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v6128;

    // 0x1418a23a5: mov rax, rcx
    rax = v7690;

    // 0x1418a23a8: and rax, r10
    rax = t9;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t10;

    // 0x1418a23af: and rdx, r10
    rdx = t11;

    // 0x1418a23b2: mov r13, rcx
    r13 = v7690;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t12;

    // 0x1418a23bc: mov esi, r13d
    rsi = t13;

    // 0x1418a23bf: adc esi, 0
    rsi = t14;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t15;

    // 0x1418a23c6: or rsi, rdx
    rsi = t16;

    // 0x1418a23d6: seta dl
    rdx = t17;

    // 0x1418a240c: mov rdx, r9
    rdx = v7825;

    // 0x1418a240f: sub rdx, rsi
    rdx = t18;

    // 0x1418a2433: imul rdx, rdi
    rdx = t19;

    // 0x1418a243e: mov r11, rdx
    r11 = v7871;

    // 0x1418a2441: shr r11, 0x25
    r11 = t20;

    // 0x1418a2445: add rdx, 0x14
    rdx = t21;

    // 0x1418a2449: and rdx, r10
    rdx = t22;

    // 0x1418a2450: adc r11d, 0
    r11 = t23;

    // 0x1418a2454: shl r11, 0x25
    r11 = t24;

    // 0x1418a2458: or r11, rdx
    r11 = t25;

    // 0x1418a245b: mov rdx, r9
    rdx = v7825;

    // 0x1418a245e: sub rdx, r11
    rdx = t26;

    // 0x1418a2469: add rcx, 0x38
    rcx = t27;

    // 0x1418a246d: and rcx, r10
    rcx = t28;

    // 0x1418a2474: adc r13d, 0
    r13 = t29;

    // 0x1418a2478: shl r13, 0x25
    r13 = t30;

    // 0x1418a247c: or r13, rcx
    r13 = t31;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v7825;

    // 0x1418a249a: mov rdx, rcx
    rdx = v8025;

    // 0x1418a24b4: add r14, r8
    r14 = v8057;

    // 0x1418a24e9: add r8, rdx
    r8 = v8115;

    // 0x1418a24f3: mov rcx, r9
    rcx = v7825;

    // 0x1418a24f6: sub rcx, r13
    rcx = t32;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5795;

    // 0x1418a2525: mov rdx, r8
    rdx = v8193;

    // 0x1418a2574: mov rdi, rax
    rdi = v8312;

    // 0x1418a258d: mov r12, r14
    r12 = v8322;

    // 0x1418a2597: mov rdx, r12
    rdx = v8346;

    // 0x1418a25a5: mov r15, r12
    r15 = v8346;

    // 0x1418a25c6: mov rdx, r14
    rdx = v8322;

    // 0x1418a25d0: mov r8, rdx
    r8 = v8426;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v8426;

    // 0x1418a25fd: mov r8, r14
    r8 = v8322;

    // 0x1418a2607: mov rdx, r8
    rdx = v8492;

    // 0x1418a260e: mov r9, r8
    r9 = v8492;

    // 0x1418a2663: mov rdx, r14
    rdx = v8322;

    // 0x1418a266d: mov r8, rdx
    r8 = v8622;

    // 0x1418a2674: mov r9, rdx
    r9 = v8622;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7653;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5510;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v5663;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v5852;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v6091;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v6267;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7837;

    // 0x1418a2714: mov rdx, r14
    rdx = v8822;

    // 0x1418a271b: mov r8, r14
    r8 = v8822;

    // 0x1418a275d: mov rsi, r10
    rsi = v8748;

    // 0x1418a2760: mov r15, r10
    r15 = v8748;

    // 0x1418a276a: mov rdx, r15
    rdx = v8931;

    // 0x1418a2771: mov r10, r15
    r10 = v8931;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7951;

    // 0x1418a2797: mov r8, rsi
    r8 = v8920;

    // 0x1418a279a: mov r12, rsi
    r12 = v8920;

    // 0x1418a27a4: mov rdx, r8
    rdx = v8992;

    // 0x1418a27ab: mov rsi, r8
    rsi = v8992;

    // 0x1418a27d3: mov r8, r12
    r8 = v8983;

    // 0x1418a27dd: mov rdx, r8
    rdx = v9065;

    // 0x1418a27e4: mov r9, r8
    r9 = v9065;

    // 0x1418a27fe: mov r14, rcx
    r14 = v9100;

    // 0x1418a2835: mov r8, r12
    r8 = v8983;

    // 0x1418a283f: mov rdx, r8
    rdx = v9178;

    // 0x1418a2846: mov r9, r8
    r9 = v9178;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v8556;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v7705;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v8163;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v8709;

    // 0x1418a28b9: mov r8, r10
    r8 = v9332;

    // 0x1418a28bc: xor r8, rsi
    r8 = v9330;

    // 0x1418a28c3: mov rdx, r8
    rdx = v9343;

    // 0x1418a28d1: mov rdi, r8
    rdi = v9343;

    // 0x1418a28ef: mov r9, r10
    r9 = v9332;

    // 0x1418a28f2: xor r9, r8
    r9 = v9404;

    // 0x1418a28f9: mov rdx, r9
    rdx = v9415;

    // 0x1418a2900: mov rsi, r9
    rsi = v9415;

    // 0x1418a292e: mov r8, r10
    r8 = v9332;

    // 0x1418a2931: mov r11, r10
    r11 = v9332;

    // 0x1418a2934: xor r8, rdi
    r8 = v9475;

    // 0x1418a293b: mov rdx, r8
    rdx = v9488;

    // 0x1418a2942: mov r10, r8
    r10 = v9488;

    // 0x1418a297c: mov r13, r14
    r13 = v9292;

    // 0x1418a297f: sub rdi, r14
    rdi = v9570;

    // 0x1418a2982: imul rdi, rdx
    rdi = v9574;

    // 0x1418a2997: mov r10, r11
    r10 = v9479;

    // 0x1418a299a: mov r14, r11
    r14 = v9479;

    // 0x1418a299d: xor r10, r9
    r10 = v9595;

    // 0x1418a29a4: mov rdx, r10
    rdx = v9608;

    // 0x1418a29ab: mov r11, r10
    r11 = v9608;

    // 0x1418a29d7: mov r10, rdx
    r10 = v9683;

    // 0x1418a29e7: mov r9, r14
    r9 = v9599;

    // 0x1418a29ea: xor r9, r8
    r9 = v9689;

    // 0x1418a29f1: mov rdx, r9
    rdx = v9700;

    // 0x1418a29f8: mov r11, r9
    r11 = v9700;

    // 0x1418a2a1d: add rdi, r13
    rdi = v9582;

    // 0x1418a2a20: mov rax, r11
    rax = v9762;

    // 0x1418a2a37: mov r10, rcx
    r10 = v9808;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v8683;

    // 0x1418a2a48: mov r9, r14
    r9 = v9816;

    // 0x1418a2a4b: xor r9, r8
    r9 = t33;

    // 0x1418a2a4e: imul r9, r8
    r9 = t34;

    // 0x1418a2a52: mov rdx, r9
    rdx = v9827;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t35;

    // 0x1418a2a60: mov rsi, r9
    rsi = v9827;

    // 0x1418a2a65: shr rsi, cl
    rsi = t36;

    // 0x1418a2a68: mov ecx, edx
    rcx = t37;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t38;

    // 0x1418a2a6d: add r10, rdi
    r10 = v9780;

    // 0x1418a2a70: mov r11, r10
    r11 = v9878;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v9816;

    // 0x1418a2a80: xor rbx, r10
    rbx = t39;

    // 0x1418a2a83: imul rbx, r10
    rbx = t40;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v9899;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t41;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v9899;

    // 0x1418a2a93: shr rdi, cl
    rdi = t42;

    // 0x1418a2a96: mov ecx, edx
    rcx = t43;

    // 0x1418a2a98: shr rdi, cl
    rdi = t44;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t45;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t46;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t47;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t48;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t49;

    // 0x1418a2ab6: mov r9, r14
    r9 = v9816;

    // 0x1418a2ab9: xor r9, r8
    r9 = t50;

    // 0x1418a2abc: imul r9, r8
    r9 = t51;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v9973;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t52;

    // 0x1418a2ac7: mov r10, r9
    r10 = v9973;

    // 0x1418a2acc: shr r10, cl
    r10 = t53;

    // 0x1418a2acf: mov ecx, edx
    rcx = t54;

    // 0x1418a2ad1: shr r10, cl
    r10 = t55;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t56;

    // 0x1418a2ae1: xor r10, r9
    r10 = t57;

    // 0x1418a2ae4: imul r10, r8
    r10 = t58;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t59;

    // 0x1418a2af5: xor rdx, r10
    rdx = t60;

    // 0x1418a2af8: mov r8, rdx
    r8 = v10036;

    // 0x1418a2afb: mov rsi, r15
    rsi = v9305;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t61;

    // 0x1418a2b1c: mov r15, r11
    r15 = v9886;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v10073;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v10096;

    // 0x1418a2b31: or r8, rcx
    r8 = t62;

    // 0x1418a2b3b: sete bl
    rbx = t63;

    // 0x1418a2b48: mov r8, r14
    r8 = v9816;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t64;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t65;

    // 0x1418a2b52: mov rdx, r8
    rdx = v10144;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t66;

    // 0x1418a2b59: mov r9, r8
    r9 = v10144;

    // 0x1418a2b5e: shr r9, cl
    r9 = t67;

    // 0x1418a2b61: mov ecx, edx
    rcx = t68;

    // 0x1418a2b63: shr r9, cl
    r9 = t69;

    // 0x1418a2b66: xor r9, r8
    r9 = t70;

    // 0x1418a2b69: imul r9, rsi
    r9 = t71;

    // 0x1418a2b6d: and bl, r10b
    rbx = t72;

    // 0x1418a2b70: xor r9, rdi
    r9 = t73;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t74;

    // 0x1418a2b89: sete cl
    rcx = t75;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v10230;

    // 0x1418a2b99: mov r8, r14
    r8 = v9816;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t76;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t77;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v10245;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t78;

    // 0x1418a2baa: mov r11, r8
    r11 = v10245;

    // 0x1418a2baf: shr r11, cl
    r11 = t79;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t80;

    // 0x1418a2bb4: shr r11, cl
    r11 = t81;

    // 0x1418a2bb7: movzx eax, bl
    rax = t82;

    // 0x1418a2bba: and r9d, eax
    r9 = t83;

    // 0x1418a2bbd: mov r10, r9
    r10 = v10284;

    // 0x1418a2bc4: xor r11, r8
    r11 = t84;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t85;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t86;

    // 0x1418a2bd5: mov rax, r11
    rax = v10315;

    // 0x1418a2bd8: sub rax, r15
    rax = t87;

    // 0x1418a2bdb: mov r14, r15
    r14 = v10081;

    // 0x1418a2be2: sub rax, r13
    rax = t88;

    // 0x1418a2bef: add r13, rax
    r13 = t89;

    // 0x1418a2bfc: mov r11, r12
    r11 = v8983;

    // 0x1418a2bff: mov r8, r12
    r8 = v8983;

    // 0x1418a2c09: mov rdx, r8
    rdx = v10387;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v7705;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v10387;

    // 0x1418a2c39: mov r8, r12
    r8 = v8983;

    // 0x1418a2c43: mov rdx, r8
    rdx = v10461;

    // 0x1418a2c4a: mov r9, r8
    r9 = v10461;

    // 0x1418a2c78: mov rdi, r12
    rdi = v8983;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v10532;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v10532;

    // 0x1418a2cad: imul r13, r10
    r13 = t90;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t91;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t92;

    // 0x1418a2cb8: and dl, r15b
    rdx = t93;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10096;

    // 0x1418a2cbf: add rsi, r13
    rsi = t94;

    // 0x1418a2cc2: add rsi, r14
    rsi = t95;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t96;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v10682;

    // 0x1418a2d02: mov r15, r12
    r15 = v10682;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8065;

    // 0x1418a2d56: mov r8, r11
    r8 = v10774;

    // 0x1418a2d5d: mov r12, r11
    r12 = v10774;

    // 0x1418a2d7b: mov rax, r12
    rax = v10827;

    // 0x1418a2d86: sub rax, r13
    rax = t97;

    // 0x1418a2d89: sub rax, rdi
    rax = v10852;

    // 0x1418a2d96: add rcx, rax
    rcx = t98;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t99;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v10878;

    // 0x1418a2daa: add rax, rsi
    rax = t100;

    // 0x1418a2db1: add rax, rcx
    rax = v10896;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v7705;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v10761;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v8670;

    // 0x1418a2ddb: sub rax, rsi
    rax = v10964;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v10636;

    // 0x1418a2e00: or r9, r14
    r9 = v10809;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v10284;

    // 0x1418a2e07: imul rax, r9
    rax = t101;

    // 0x1418a2e0b: add rax, rsi
    rax = v11032;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v8683;

    // 0x1418a2e16: sub rax, rdx
    rax = t102;

    // 0x1418a2e23: add rsi, rax
    rsi = t103;

    // 0x1418a2e33: imul rsi, r9
    rsi = t104;

    // 0x1418a2e37: add r13, rsi
    r13 = t105;

    // 0x1418a2e3a: or r14, r8
    r14 = v10985;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v10212;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t106;

    // 0x1418a2e4b: setne bl
    rbx = t107;

    // 0x1418a2e4e: or bl, dil
    rbx = t107;

    // 0x1418a2e51: and bl, r10b
    rbx = t108;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t109;

    // 0x1418a2e58: or r8, r14
    r8 = v11131;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t110;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t111;

    // 0x1418a2e78: mov rsi, r15
    rsi = v10761;

    // 0x1418a2e9d: or r15, rsi
    r15 = v11203;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v8696;

    // 0x1418a2ea4: sub rax, r15
    rax = v11217;

    // 0x1418a2ea7: imul rax, r9
    rax = t112;

    // 0x1418a2eab: add rax, r15
    rax = v11227;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v8983;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v8709;

    // 0x1418a2ed9: add r15, r14
    r15 = v11254;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v9231;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v8134;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v9154;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8793;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v11309;

    // 0x1418a2f22: or rcx, rax
    rcx = v11316;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v9557;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v11330;

    // 0x1418a2f31: or rcx, rax
    rcx = v11323;

    // 0x1418a2f34: mov rax, r15
    rax = v11266;

    // 0x1418a2f37: imul rcx, r15
    rcx = v11266;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8966;

    // 0x1418a2f45: add rbx, r14
    rbx = v11363;

    // 0x1418a2f50: sub rax, rbx
    rax = v11385;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v10284;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v11401;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v8735;

    // 0x1418a2f6a: add rsi, r14
    rsi = v11416;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v11420;

    // 0x1418a2f73: add rcx, rbx
    rcx = v11381;

    // 0x1418a2f76: sub rsi, rax
    rsi = v11436;

    // 0x1418a2f79: add rcx, rax
    rcx = v11410;

    // 0x1418a2f81: add rcx, rsi
    rcx = v11468;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t113;

    // 0x1418a2f96: imul rsi, r8
    rsi = t114;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t115;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v8722;

    // 0x1418a2fa8: sub rax, rdi
    rax = v11498;

    // 0x1418a2fab: imul rax, r9
    rax = t116;

    // 0x1418a2faf: add rax, rdi
    rax = v11508;

    // 0x1418a2fc3: mov r9, r10
    r9 = v11414;

    // 0x1418a2fc6: mov r15, r10
    r15 = v11414;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v8249;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v8275;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v8396;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v7653;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v10908;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v11036;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11231;

    // 0x1418a3069: mov rdx, rcx
    rdx = v11758;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9272;

    // 0x1418a307a: add rdx, rsi
    rdx = v11751;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v8657;

    // 0x1418a3081: mov rsi, r8
    rsi = v11784;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t117;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v11332;

    // 0x1418a309f: imul rdi, r9
    rdi = v11806;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t118;

    // 0x1418a30b3: add rdi, rsi
    rdi = t119;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v10284;

    // 0x1418a30ba: imul rdi, rax
    rdi = t120;

    // 0x1418a30be: add rdi, rdx
    rdi = t121;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t122;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v10809;

    // 0x1418a30cc: add rcx, rdi
    rcx = v11852;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v8021;

    // 0x1418a30e1: mov rdi, r8
    rdi = v11784;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v11899;

    // 0x1418a30f8: add rsi, rcx
    rsi = v11895;

    // 0x1418a3108: imul rcx, r9
    rcx = v11925;

    // 0x1418a3123: add rsi, rdx
    rsi = v11955;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8536;

    // 0x1418a3155: imul rsi, r9
    rsi = v12010;

    // 0x1418a317d: add rdx, rdi
    rdx = v12050;

    // 0x1418a319d: add rcx, rdx
    rcx = v11988;

    // 0x1418a31bf: add rdx, rcx
    rdx = v12120;

    // 0x1418a31c2: imul rdx, r9
    rdx = v12122;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v12144;

    // 0x1418a31eb: imul rdi, rax
    rdi = t123;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t124;

    // 0x1418a31fc: add r8, rcx
    r8 = t125;

    // 0x1418a3212: sub rcx, r8
    rcx = v12178;

    // 0x1418a3215: add rcx, r9
    rcx = t126;

    // 0x1418a321c: add r10, rbx
    r10 = v11893;

    // 0x1418a3225: add r10, rdi
    r10 = t127;

    // 0x1418a3228: add r10, r8
    r10 = v12250;

    // 0x1418a322b: add r10, rcx
    r10 = v12258;

    // 0x1418a3238: add rcx, r10
    rcx = t128;

    // 0x1418a323b: add rcx, r14
    rcx = t129;

    // 0x1418a323e: mov r12, r11
    r12 = v11629;

    // 0x1418a3248: pop rbp
    rbp = v7663;

    // 0x1403a06c4: mov rsp, r12
    rsp = v12292;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11644;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11089;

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
    r9 = v11679;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11472;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11490;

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
    rdx = v11512;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12326;

    // 0x14014ff7b: mov rax, rcx
    rax = v12320;

    // 0x14014ff88: mov r10, rsi
    r10 = v12454;

    // 0x14014ff8b: imul r10, r8
    r10 = t130;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12462;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t131;

    // 0x14014ff96: mov rcx, r10
    rcx = v12462;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t132;

    // 0x14014ff9d: shr rbx, cl
    rbx = t133;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12376;

    // 0x14014ffa3: xor rbx, r10
    rbx = t134;

    // 0x14014ffa6: imul rbx, r8
    rbx = t135;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t136;

    // 0x14014ffad: shl rax, 0x30
    rax = t137;

    // 0x14014ffb1: or rax, r9
    rax = t138;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t139;

    // 0x14014ffc9: neg rcx
    rcx = t140;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t141;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t142;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t143;

    // 0x14014fff8: imul rdx, rbx
    rdx = t144;

    // 0x140150003: sub r9, rdx
    r9 = t145;

    // 0x140150006: mov rdx, rax
    rdx = v12518;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v12581;

    // 0x140097d94: mov rax, rcx
    rax = v12558;

    // 0x140097da1: mov r10, rcx
    r10 = v12558;

    // 0x140097da4: imul r10, rdx
    r10 = t146;

    // 0x140097da8: mov rsi, r10
    rsi = v12639;

    // 0x140097dab: shr rsi, 0x20
    rsi = t147;

    // 0x140097daf: mov rcx, r10
    rcx = v12639;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t148;

    // 0x140097db6: shr rsi, cl
    rsi = t149;

    // 0x140097db9: xor rsi, r10
    rsi = t150;

    // 0x140097dbc: imul rsi, rdx
    rsi = t151;

    // 0x140097dc0: xor rsi, rax
    rsi = t152;

    // 0x140097dcd: imul rax, rsi
    rax = t153;

    // 0x140097ddb: xor rcx, rax
    rcx = t154;

    // 0x140097de8: imul rax, rsi
    rax = t155;

    // 0x140097df6: xor r11, rax
    r11 = t156;

    // 0x140097e03: imul rax, rsi
    rax = t157;

    // 0x140097e11: xor rsi, rax
    rsi = t158;

    // 0x140097e14: mov r10, rcx
    r10 = v12694;

    // 0x140097e1c: mov rax, r10
    rax = v12731;

    // 0x140097e1f: mul r9
    rax = t159;
    rdx = t160;

    // 0x140097e22: div r8
    rax = t161;
    rdx = t162;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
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
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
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
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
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
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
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
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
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

    // 0x1404988af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14193967d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14193968b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14193969d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1419396af: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1419396c4: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141386ab5: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141386ae6: mov qword ptr [rsp + 0x60], rax
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x141386b46: mov qword ptr [rsp + 0xf0], rbx
    *(uint64_t*)0x7fff001fee20 = v2979;

    // 0x141386b96: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6b24d4dea8a2621a;

    // 0x141386b9e: mov dword ptr [rsp + 0x50], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141386bdb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x20e9aaf590b0cd75;

    // 0x141386be6: mov dword ptr [rsp + 0x54], ecx
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x141386c29: cmp r8, rax
    *(bytes<0>*)<sym> = 0x56c016902e17cc87;

    // 0x141386c34: mov dword ptr [rsp + 0x4c], eax
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141386c3b: mov qword ptr [rsp + 0xa0], r9
    *(uint64_t*)0x7fff001fedd0 = v3266;

    // 0x141386c51: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe3dd0b17c48a94d1;

    // 0x141386c65: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe3dd0b17c48a94d2;

    // 0x141386c74: mov qword ptr [rsp + 0xd8], rax
    *(uint64_t*)0x7fff001fee08 = v3323;

    // 0x141386ced: mov qword ptr [rsp + 0x58], r14
    *(uint64_t*)0x7fff001fed88 = v2833;

    // 0x141386cff: mov qword ptr [rsp + 0xa8], rcx
    *(uint64_t*)0x7fff001fedd8 = v3493;

    // 0x141386d27: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x73513deb934e280c;

    // 0x141386d2f: mov dword ptr [rsp + 0x48], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141386d6b: mov dword ptr [rsp + 0x38], r14d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141386d7f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x586c9f91c87a0125;

    // 0x141386d88: mov dword ptr [rsp + 0x44], edx
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x141386d99: mov qword ptr [rsp + 0x78], rsi
    *(uint64_t*)0x7fff001feda8 = v3564;

    // 0x141386dcf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdd8114d44fbd38b2;

    // 0x141386dd5: mov dword ptr [rsp + 0x40], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141386e0b: mov qword ptr [rsp + 0x88], rcx
    *(uint64_t*)0x7fff001fedb8 = v3822;

    // 0x141386e20: mov qword ptr [rsp + 0xf8], r11
    *(uint8_t*)0x7fff001fee2d = 0xb9;
    *(uint8_t*)0x7fff001fee2c = 0x7c;
    *(uint8_t*)0x7fff001fee2b = 0xd0;
    *(uint8_t*)0x7fff001fee2a = 0x70;
    *(uint8_t*)0x7fff001fee29 = 0x37;
    *(uint64_t*)0x7fff001fee28 = v3853;

    // 0x141386e39: mov qword ptr [rsp + 0x90], r8
    *(uint64_t*)0x7fff001fedc0 = v3883;

    // 0x141386e46: mov qword ptr [rsp + 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3881;

    // 0x141386e79: mov qword ptr [rsp + 0xb8], r13
    *(uint64_t*)0x7fff001fede8 = v2829;

    // 0x141386ecf: mov qword ptr [rsp + 0xe8], rcx
    *(uint64_t*)0x7fff001fee18 = v4059;

    // 0x141386ee6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfd5731bbb4a2000;

    // 0x141386eee: mov dword ptr [rsp + 0x3c], eax
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x141386f32: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x852751effc033704;

    // 0x141386f38: mov dword ptr [rsp + 0x34], eax
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141386f78: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x80f607532abfd03;

    // 0x141386f83: mov dword ptr [rsp + 0x30], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141386f90: mov qword ptr [rsp + 0x70], rcx
    *(uint64_t*)0x7fff001feda0 = v4299;

    // 0x141386fc4: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fee10 = v4372;

    // 0x141386ffa: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcbcd9e9c36af47ff;

    // 0x141387000: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fed40 = v4443;

    // 0x141387011: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcbcd9e9c36af4800;

    // 0x1413870d5: mov dword ptr [rsp + 4], esi
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x1413870df: mov qword ptr [rsp + 8], rbx
    *(uint64_t*)0x7fff001fed38 = v4422;

    // 0x1413870f8: mov qword ptr [rsp + 0x68], rdx
    *(uint64_t*)0x7fff001fed98 = v4734;

    // 0x14138714c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9ec74b428aa1d723;

    // 0x141387223: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7531598f9d85eb6a;

    // 0x14138722b: mov dword ptr [rsp + 0x2c], edx
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x141387275: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xad4af742440706cf;

    // 0x14138727c: mov dword ptr [rsp + 0x24], edi
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1413872c2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xda033453f38c7cc9;

    // 0x1413872cb: mov dword ptr [rsp + 0x28], edx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14138730c: mov qword ptr [rsp + 0xc8], r14
    *(uint64_t*)0x7fff001fedf8 = v5374;

    // 0x14138733d: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fed38 = v5438;

    // 0x14138735b: mov qword ptr [rsp + 0x98], rdx
    *(uint64_t*)0x7fff001fedc8 = v5361;

    // 0x14138736d: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fee00 = v5502;

    // 0x14138738e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x19b428e3;

    // 0x14138739d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x19b7ffff;

    // 0x1413873d2: mov qword ptr [rsp + 0xc0], r13
    *(uint64_t*)0x7fff001fedf0 = v5075;

    // 0x1413873ee: mov qword ptr [rsp + 0x10], r9
    *(uint64_t*)0x7fff001fed40 = v5671;

    // 0x1413873fa: mov qword ptr [rsp + 0x18], rcx
    *(uint64_t*)0x7fff001fed48 = v5684;

    // 0x14138740d: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fede7 = t247;
    *(uint8_t*)0x7fff001fede6 = t248;
    *(uint8_t*)0x7fff001fede5 = t249;
    *(uint8_t*)0x7fff001fede4 = t250;
    *(uint8_t*)0x7fff001fede3 = t251;
    *(uint8_t*)0x7fff001fede2 = t252;
    *(uint8_t*)0x7fff001fede1 = t253;
    *(uint64_t*)0x7fff001fede0 = v5699;

    // 0x14138741c: mov qword ptr [r14], r15
    *(uint64_t*)0x7fff001fee40 = v5510;

    // 0x14138741f: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
    *(uint64_t*)0x7fff001fee48 = v5663;

    // 0x141387470: mov qword ptr [r14 + 0xa8], rbx
    *(uint64_t*)0x7fff001feee8 = v5795;

    // 0x14138749d: mov qword ptr [r14 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t261;
    *(uint8_t*)0x7fff001fef2e = t262;
    *(uint8_t*)0x7fff001fef2d = t263;
    *(uint8_t*)0x7fff001fef2c = t264;
    *(uint8_t*)0x7fff001fef2b = t265;
    *(uint8_t*)0x7fff001fef2a = t266;
    *(uint8_t*)0x7fff001fef29 = t267;
    *(uint64_t*)0x7fff001fef28 = v5852;

    // 0x141387541: mov qword ptr [r14 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v6091;

    // 0x14138756f: mov qword ptr [r14 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
    *(uint64_t*)0x7fff001fef60 = v6128;

    // 0x141387597: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1413875a7: cmp r10, rcx
    *(bytes<0>*)<sym> = v6167;

    // 0x1413875cb: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
    *(uint64_t*)0x7fff001fefb0 = v6267;

    // 0x141387677: lea r11d, [r10 + rax]
    *(bytes<0>*)<sym> = t282;

    // 0x1413876e2: mov dword ptr [r14 + 0x198], ebx
    *(uint32_t*)0x7fff001fefd8 = 0xd9d6d8e;

    // 0x141387700: add eax, ebx
    *(bytes<0>*)<sym> = t283;

    // 0x141387744: mov dword ptr [r14 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x715a2cfd;

    // 0x1413877c6: mov dword ptr [r14 + 0x1a0], edi
    *(uint32_t*)0x7fff001fefe0 = 0xd4c608da;

    // 0x141387825: mov dword ptr [r14 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0xad21aa29;

    // 0x141387887: mov dword ptr [r14 + 0x1a8], edx
    *(uint32_t*)0x7fff001fefe8 = 0x271403a6;

    // 0x1413878cf: mov dword ptr [r14 + 0x1ac], eax
    *(uint32_t*)0x7fff001fefec = 0x780092d0;

    // 0x1413878ef: mov dword ptr [r14 + 0x1b0], edx
    *(uint32_t*)0x7fff001feff0 = 0x5212045b;

    // 0x1413878fa: mov dword ptr [r14 + 0x1b4], eax
    *(uint32_t*)0x7fff001feff4 = 0xd1a92ccd;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t284;
    *(uint8_t*)0x7fff001fee36 = t285;
    *(uint8_t*)0x7fff001fee35 = t286;
    *(uint8_t*)0x7fff001fee34 = t287;
    *(uint8_t*)0x7fff001fee33 = t288;
    *(uint8_t*)0x7fff001fee32 = t289;
    *(uint8_t*)0x7fff001fee31 = t290;
    *(uint64_t*)0x7fff001fee30 = v7663;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t291;
    *(uint8_t*)0x7fff001fece6 = t292;
    *(uint8_t*)0x7fff001fece5 = t293;
    *(uint8_t*)0x7fff001fece4 = t294;
    *(uint8_t*)0x7fff001fece3 = t295;
    *(uint8_t*)0x7fff001fece2 = t296;
    *(uint8_t*)0x7fff001fece1 = t297;
    *(uint64_t*)0x7fff001fece0 = v7692;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t298;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t299;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t300;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7837;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t301;
    *(uint8_t*)0x7fff001fecee = t302;
    *(uint8_t*)0x7fff001feced = t303;
    *(uint8_t*)0x7fff001fecec = t304;
    *(uint8_t*)0x7fff001feceb = t305;
    *(uint8_t*)0x7fff001fecea = t306;
    *(uint8_t*)0x7fff001fece9 = t307;
    *(uint64_t*)0x7fff001fece8 = v7871;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t308;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t309;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7951;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t310;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t311;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v8065;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v8021;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v8134;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8163;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0xe6;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc2;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v8178;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v8193;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x1f001ff000;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v8249;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8275;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v7705;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v7653;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v8396;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v8536;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8556;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8598;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x76;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0x94;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v8657;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t312;
    *(uint8_t*)0x7fff001fede6 = t313;
    *(uint8_t*)0x7fff001fede5 = t314;
    *(uint8_t*)0x7fff001fede4 = t315;
    *(uint8_t*)0x7fff001fede3 = t316;
    *(uint8_t*)0x7fff001fede2 = t317;
    *(uint8_t*)0x7fff001fede1 = t318;
    *(uint64_t*)0x7fff001fede0 = v8670;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t319;
    *(uint8_t*)0x7fff001fedd6 = t320;
    *(uint8_t*)0x7fff001fedd5 = t321;
    *(uint8_t*)0x7fff001fedd4 = t322;
    *(uint8_t*)0x7fff001fedd3 = t323;
    *(uint8_t*)0x7fff001fedd2 = t324;
    *(uint8_t*)0x7fff001fedd1 = t325;
    *(uint64_t*)0x7fff001fedd0 = v8683;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t326;
    *(uint8_t*)0x7fff001fedde = t327;
    *(uint8_t*)0x7fff001feddd = t328;
    *(uint8_t*)0x7fff001feddc = t329;
    *(uint8_t*)0x7fff001feddb = t330;
    *(uint8_t*)0x7fff001fedda = t331;
    *(uint8_t*)0x7fff001fedd9 = t332;
    *(uint64_t*)0x7fff001fedd8 = v8696;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8709;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t333;
    *(uint8_t*)0x7fff001fed36 = t334;
    *(uint8_t*)0x7fff001fed35 = t335;
    *(uint8_t*)0x7fff001fed34 = t336;
    *(uint8_t*)0x7fff001fed33 = t337;
    *(uint8_t*)0x7fff001fed32 = t338;
    *(uint8_t*)0x7fff001fed31 = t339;
    *(uint64_t*)0x7fff001fed30 = v8722;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x71;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v8735;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8793;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8889;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8966;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v9100;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9154;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v9231;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9272;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v8966;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9557;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9733;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v9762;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t340;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t341;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t342;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10083;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10096;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t343;
    *(uint8_t*)0x7fff001fed9e = t344;
    *(uint8_t*)0x7fff001fed9d = t345;
    *(uint8_t*)0x7fff001fed9c = t346;
    *(uint8_t*)0x7fff001fed9b = t347;
    *(uint8_t*)0x7fff001fed9a = t348;
    *(uint8_t*)0x7fff001fed99 = t349;
    *(uint64_t*)0x7fff001fed98 = v10113;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t351;
    *(uint8_t*)0x7fff001feda6 = t352;
    *(uint8_t*)0x7fff001feda5 = t353;
    *(uint8_t*)0x7fff001feda4 = t354;
    *(uint8_t*)0x7fff001feda3 = t355;
    *(uint8_t*)0x7fff001feda2 = t356;
    *(uint8_t*)0x7fff001feda1 = t357;
    *(uint64_t*)0x7fff001feda0 = v10212;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t358;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t359;
    *(bytes<0>*)<sym> = t360;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t361;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t362;
    *(uint8_t*)0x7fff001fee1e = t363;
    *(uint8_t*)0x7fff001fee1d = t364;
    *(uint8_t*)0x7fff001fee1c = t365;
    *(uint8_t*)0x7fff001fee1b = t366;
    *(uint8_t*)0x7fff001fee1a = t367;
    *(uint8_t*)0x7fff001fee19 = t368;
    *(uint64_t*)0x7fff001fee18 = v10284;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t369;
    *(uint8_t*)0x7fff001fed96 = t370;
    *(uint8_t*)0x7fff001fed95 = t371;
    *(uint8_t*)0x7fff001fed94 = t372;
    *(uint8_t*)0x7fff001fed93 = t373;
    *(uint8_t*)0x7fff001fed92 = t374;
    *(uint8_t*)0x7fff001fed91 = t375;
    *(uint64_t*)0x7fff001fed90 = v10315;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v10081;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t376;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10636;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v8983;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t377;
    *(uint8_t*)0x7fff001fee0e = t378;
    *(uint8_t*)0x7fff001fee0d = t379;
    *(uint8_t*)0x7fff001fee0c = t380;
    *(uint8_t*)0x7fff001fee0b = t381;
    *(uint8_t*)0x7fff001fee0a = t382;
    *(uint8_t*)0x7fff001fee09 = t383;
    *(uint64_t*)0x7fff001fee08 = v10908;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10809;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t384;
    *(uint8_t*)0x7fff001fede6 = t385;
    *(uint8_t*)0x7fff001fede5 = t386;
    *(uint8_t*)0x7fff001fede4 = t387;
    *(uint8_t*)0x7fff001fede3 = t388;
    *(uint8_t*)0x7fff001fede2 = t389;
    *(uint8_t*)0x7fff001fede1 = t390;
    *(uint64_t*)0x7fff001fede0 = v11036;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t393;
    *(uint8_t*)0x7fff001fedde = t394;
    *(uint8_t*)0x7fff001feddd = t395;
    *(uint8_t*)0x7fff001feddc = t396;
    *(uint8_t*)0x7fff001feddb = t397;
    *(uint8_t*)0x7fff001fedda = t398;
    *(uint8_t*)0x7fff001fedd9 = t399;
    *(uint64_t*)0x7fff001fedd8 = v11231;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11332;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11580;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t400;
    *(uint8_t*)0x7fff001fee46 = t401;
    *(uint8_t*)0x7fff001fee45 = t402;
    *(uint8_t*)0x7fff001fee44 = t403;
    *(uint8_t*)0x7fff001fee43 = t404;
    *(uint8_t*)0x7fff001fee42 = t405;
    *(uint8_t*)0x7fff001fee41 = t406;
    *(uint64_t*)0x7fff001fee40 = v11631;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t407;
    *(uint8_t*)0x7fff001fee4e = t408;
    *(uint8_t*)0x7fff001fee4d = t409;
    *(uint8_t*)0x7fff001fee4c = t410;
    *(uint8_t*)0x7fff001fee4b = t411;
    *(uint8_t*)0x7fff001fee4a = t412;
    *(uint8_t*)0x7fff001fee49 = t413;
    *(uint64_t*)0x7fff001fee48 = v11644;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t414;
    *(uint8_t*)0x7fff001fee76 = t415;
    *(uint8_t*)0x7fff001fee75 = t416;
    *(uint8_t*)0x7fff001fee74 = t417;
    *(uint8_t*)0x7fff001fee73 = t418;
    *(uint8_t*)0x7fff001fee72 = t419;
    *(uint8_t*)0x7fff001fee71 = t420;
    *(uint64_t*)0x7fff001fee70 = v11089;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t421;
    *(uint8_t*)0x7fff001feeee = t422;
    *(uint8_t*)0x7fff001feeed = t423;
    *(uint8_t*)0x7fff001feeec = t424;
    *(uint8_t*)0x7fff001feeeb = t425;
    *(uint8_t*)0x7fff001feeea = t426;
    *(uint8_t*)0x7fff001feee9 = t427;
    *(uint64_t*)0x7fff001feee8 = v11150;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t428;
    *(uint8_t*)0x7fff001fef2e = t429;
    *(uint8_t*)0x7fff001fef2d = t430;
    *(uint8_t*)0x7fff001fef2c = t431;
    *(uint8_t*)0x7fff001fef2b = t432;
    *(uint8_t*)0x7fff001fef2a = t433;
    *(uint8_t*)0x7fff001fef29 = t434;
    *(uint64_t*)0x7fff001fef28 = v11679;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11472;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t435;
    *(uint8_t*)0x7fff001fef66 = t436;
    *(uint8_t*)0x7fff001fef65 = t437;
    *(uint8_t*)0x7fff001fef64 = t438;
    *(uint8_t*)0x7fff001fef63 = t439;
    *(uint8_t*)0x7fff001fef62 = t440;
    *(uint8_t*)0x7fff001fef61 = t441;
    *(uint64_t*)0x7fff001fef60 = v11490;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
    *(uint64_t*)0x7fff001fefb0 = v11512;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t449;
    *(uint8_t*)0x7fff001fefde = t450;
    *(uint8_t*)0x7fff001fefdd = t451;
    *(uint8_t*)0x7fff001fefdc = t452;
    *(uint8_t*)0x7fff001fefdb = t453;
    *(uint8_t*)0x7fff001fefda = t454;
    *(uint8_t*)0x7fff001fefd9 = t455;
    *(uint64_t*)0x7fff001fefd8 = v11874;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v11967;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v12062;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v12095;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t456;
    *(uint8_t*)0x7fff001feff6 = t457;
    *(uint8_t*)0x7fff001feff5 = t458;
    *(uint8_t*)0x7fff001feff4 = t459;
    *(uint8_t*)0x7fff001feff3 = t460;
    *(uint8_t*)0x7fff001feff2 = t461;
    *(uint8_t*)0x7fff001feff1 = t462;
    *(uint64_t*)0x7fff001feff0 = v12332;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t463;
    *(uint8_t*)0x7fff001fefee = t464;
    *(uint8_t*)0x7fff001fefed = t465;
    *(uint8_t*)0x7fff001fefec = t466;
    *(uint8_t*)0x7fff001fefeb = t467;
    *(uint8_t*)0x7fff001fefea = t468;
    *(uint8_t*)0x7fff001fefe9 = t469;
    *(uint64_t*)0x7fff001fefe8 = v12340;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t470;
    *(uint8_t*)0x7fff001fefe6 = t471;
    *(uint8_t*)0x7fff001fefe5 = t472;
    *(uint8_t*)0x7fff001fefe4 = t473;
    *(uint8_t*)0x7fff001fefe3 = t474;
    *(uint8_t*)0x7fff001fefe2 = t475;
    *(uint8_t*)0x7fff001fefe1 = t476;
    *(uint64_t*)0x7fff001fefe0 = v12372;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t477;
    *(uint8_t*)0x7fff001fefde = t478;
    *(uint8_t*)0x7fff001fefdd = t479;
    *(uint8_t*)0x7fff001fefdc = t480;
    *(uint8_t*)0x7fff001fefdb = t481;
    *(uint8_t*)0x7fff001fefda = t482;
    *(uint8_t*)0x7fff001fefd9 = t483;
    *(uint64_t*)0x7fff001fefd8 = v12370;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t484;
    *(uint8_t*)0x7fff001fefa6 = t485;
    *(uint8_t*)0x7fff001fefa5 = t486;
    *(uint8_t*)0x7fff001fefa4 = t487;
    *(uint8_t*)0x7fff001fefa3 = t488;
    *(uint8_t*)0x7fff001fefa2 = t489;
    *(uint8_t*)0x7fff001fefa1 = t490;
    *(uint64_t*)0x7fff001fefa0 = v12454;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t491;
    *(uint8_t*)0x7fff001fef9e = t492;
    *(uint8_t*)0x7fff001fef9d = t493;
    *(uint8_t*)0x7fff001fef9c = t494;
    *(uint8_t*)0x7fff001fef9b = t495;
    *(uint8_t*)0x7fff001fef9a = t496;
    *(uint8_t*)0x7fff001fef99 = t497;
    *(uint64_t*)0x7fff001fef98 = v12491;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t498;
    *(uint8_t*)0x7fff001fef96 = t499;
    *(uint8_t*)0x7fff001fef95 = t500;
    *(uint8_t*)0x7fff001fef94 = t501;
    *(uint8_t*)0x7fff001fef93 = t502;
    *(uint8_t*)0x7fff001fef92 = t503;
    *(uint8_t*)0x7fff001fef91 = t504;
    *(uint64_t*)0x7fff001fef90 = v12504;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t505;
```
