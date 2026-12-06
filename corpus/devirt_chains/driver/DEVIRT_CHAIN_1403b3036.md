# Devirtualized pseudocode — chain driver_1403b3036

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b3036` |
| seed | `0x87715106595e5d8c` |
| insns_emulated | `3764` |
| expected_insns | `1251` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x41fb996a0cfeefb4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1184 |
| raw mem_writes | 6352 |
| stmts after lifting | 2782 |
| constant-only writes before fold | 1651 |
| constant-only writes after fold  | 1651 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 870 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.94 |

## Final register state (meta.final_regs)

```
   rax = 0x4d74aaee990dfe64
   rcx = 0xa54ccbf37e336253
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x41fb996a0cfeefb6
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2050), 0x0)
    t2 = (v3091 * v3078)
    t3 = concat(0x0, (0xe6 - extract<7:0>(v3093)))
    t4 = concat(0x0, zext<16>((0xe6 - extract<7:0>(v3093))))
    t5 = concat(extract<63:8>(v3258), ((0xe6 - extract<7:0>(v3093)) + extract<7:0>(v3093)))
    t6 = zext<?>(v3510)
    t7 = concat(extract<63:8>(v3511), 0x0)
    t8 = (v3553 ^ v3374)
    t9 = (v3628 * v3387)
   t10 = (v3630 + v3622)
   t11 = (v3661 - v2945)
   t12 = (v3653 + v3663)
   t13 = zext<?>(v3709)
   t14 = zext<?>(v3712)
   t15 = zext<?>(v3769)
   t16 = zext<?>(v3786)
   t17 = (v3794 >> 0x1b)
   t18 = zext<?>(v3803)
   t19 = zext<?>(v3806)
   t20 = zext<?>(v3840)
   t21 = zext<?>(v3849)
   t22 = (v3841 << 0x1b)
   t23 = (v3787 | v3857)
   t24 = (v3413 >> 0x36)
   t25 = zext<?>(v3909)
   t26 = (v3918 & v3864)
   t27 = (v3910 << 0x36)
   t28 = (v3920 - v2945)
   t29 = (v3934 + v3927)
   t30 = (v3634 - v4066)
   t31 = (v4333 + v4078)
   t32 = (v4352 + v4078)
   t33 = (v4371 + v4078)
   t34 = (v4388 + v4070)
   t35 = (v4474 + v4070)
   t36 = (v4486 + v4070)
   t37 = (v4509 + v4070)
   t38 = (v5946 ^ v5942)
   t39 = (v5948 * v5942)
   t40 = (v5959 >> 0x3c)
   t41 = (v5968 >> 0x20)
   t42 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
   t43 = (v5986 ^ v5984)
   t44 = (v5990 * v5984)
   t45 = (v6001 >> 0x3c)
   t46 = (v6010 >> 0x20)
   t47 = (v6012 >> (zext<64>(extract<7:0>(v6003)) & 0x3f))
   t48 = (v5977 ^ v5955)
   t49 = (v6026 * v5942)
   t50 = (v6019 ^ v5997)
   t51 = (v6037 * v5984)
   t52 = (v6033 ^ v6044)
   t53 = (v6055 ^ v6048)
   t54 = (v6081 ^ v6077)
   t55 = (v6083 * v6077)
   t56 = (v6094 >> 0x3c)
   t57 = (v6103 >> 0x20)
   t58 = (v6105 >> (zext<64>(extract<7:0>(v6096)) & 0x3f))
   t59 = (v6112 ^ v6090)
   t60 = (v6119 * v6077)
   t61 = (v6126 ^ v6044)
   t62 = (v6137 ^ v6130)
   t63 = (v6161 ^ v6159)
   t64 = (v6165 * v6159)
   t65 = (v6176 >> 0x3c)
   t66 = (v6185 >> 0x20)
   t67 = (v6187 >> (zext<64>(extract<7:0>(v6178)) & 0x3f))
   t68 = (v6194 ^ v6172)
   t69 = (v6201 * v6159)
   t70 = (v6208 ^ v6044)
   t71 = (v6219 ^ v6212)
   t72 = (v6281 | v6064)
   t73 = (v6283 | v6228)
   t74 = concat(0x0, ((v6302 == 1) ? 0x1 : 0x0))
   t75 = (v6308 ^ v6306)
   t76 = (v6310 * v6306)
   t77 = (v6321 >> 0x3c)
   t78 = (v6330 >> 0x20)
   t79 = (v6332 >> (zext<64>(extract<7:0>(v6323)) & 0x3f))
   t80 = (v6339 ^ v6317)
   t81 = (v6364 * v6306)
   t82 = (v6371 ^ v6044)
   t83 = (v6375 - v5934)
   t84 = (v6398 + v6390)
   t85 = zext<?>(v6622)
   t86 = zext<?>(v6625)
   t87 = zext<?>(v6633)
   t88 = zext<?>(v6644)
   t89 = zext<?>(v6649)
   t90 = zext<?>(v6657)
   t91 = zext<?>(v6666)
   t92 = zext<?>(v6669)
   t93 = zext<?>(v6678)
   t94 = (v6686 >> 0x17)
   t95 = (v6695 >> 0x16)
   t96 = zext<?>(v6704)
   t97 = concat(0x0, ((v6721 == 1) ? 0x1 : 0x0))
   t98 = concat(0x0, (((~(v6738) & ~(v6742)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6746)
  t100 = zext<?>(v6757)
  t101 = zext<?>(v6762)
  t102 = zext<?>(v6770)
  t103 = zext<?>(v6779)
  t104 = zext<?>(v6788)
  t105 = (v6780 << 0x17)
  t106 = (v6679 | v6796)
  t107 = (v6812 >> 0x2e)
  t108 = (v6810 >> 0x2d)
  t109 = zext<?>(v6828)
  t110 = concat(0x0, ((v6848 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v6852)
  t112 = concat(0x0, ((v6869 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6877)
  t114 = zext<?>(v6892)
  t115 = concat(0x0, ((v6899 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v6903)
  t117 = concat(0x0, (((~(v6920) & ~(v6924)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6972)
  t119 = zext<?>(v6980)
  t120 = zext<?>(v6988)
  t121 = zext<?>(v6997)
  t122 = (v7006 & v6803)
  t123 = zext<?>(v7015)
  t124 = (v7016 << 0x2e)
  t125 = (v7008 | v7024)
  t126 = (v7038 - v7031)
  t127 = (v7088 - v7056)
  t128 = (v7040 - v7102)
  t129 = (v7118 - v7056)
  t130 = -(v7056)
  t131 = (v7056 + v7098)
  t132 = (v7120 - v7098)
  t133 = (v7128 - v7098)
  t134 = (v7244 * v3078)
  t135 = (v7321 + v3093)
  t136 = -(v7397)
  t137 = (v7486 * v7482)
  t138 = (v7498 * v7492)
  t139 = (v7500 + v7488)
  t140 = (v7484 * v7496)
  t141 = (v7524 * v7492)
  t142 = (v7531 + v7512)
  t143 = (v8179 * v8177)
  t144 = -(v8208)
  t145 = (v8265 | v6139)
  t146 = (v8267 | v6057)
  t147 = concat(0x0, ((v8286 == 0) ? 0x1 : 0x0))
  t148 = concat(0x0, (((v8286 == 0) ? 0x1 : 0x0) | 0x1))
  t149 = zext<?>(v8455)
  t150 = -(v8483)
  t151 = (v8571 + v8563)
  t152 = (v8585 - v8581)
  t153 = (v8581 + v8554)
  t154 = (v8609 + v8601)
  t155 = (v8759 * v8755)
  t156 = (v8747 + v8761)
  t157 = (v8788 ^ v8208)
  t158 = (v8761 - v8773)
  t159 = (v8796 + v8803)
  t160 = (v8823 * v8757)
  t161 = (v8829 * v8757)
  t162 = (v8825 + v8840)
  t163 = (v8836 - v8840)
  t164 = (v8866 + v8803)
  t165 = (v8909 + v8901)
  t166 = (v9425 * v9423)
  t167 = (v9431 >> 0x20)
  t168 = (v9440 >> 0x3c)
  t169 = (v9433 >> (zext<64>(extract<7:0>(v9442)) & 0x3f))
  t170 = (v9449 ^ v9427)
  t171 = (v9456 * v9423)
  t172 = (v9463 ^ v9421)
  t173 = (v9474 * v9467)
  t174 = (v9480 ^ v9421)
  t175 = (v9482 ^ v9476)
  t176 = (v9496 * v9467)
  t177 = (v9502 ^ v9498)
  t178 = (v9511 * v9467)
  t179 = (v9517 - v9513)
  t180 = extract<63:56>(v2048)
  t181 = extract<55:48>(v2048)
  t182 = extract<47:40>(v2048)
  t183 = extract<39:32>(v2048)
  t184 = extract<31:24>(v2048)
  t185 = extract<23:16>(v2048)
  t186 = extract<15:8>(v2048)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2053)
  t223 = extract<55:48>(v2053)
  t224 = extract<47:40>(v2053)
  t225 = extract<39:32>(v2053)
  t226 = extract<31:24>(v2053)
  t227 = extract<23:16>(v2053)
  t228 = extract<15:8>(v2053)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2057)
  t237 = extract<55:48>(v2057)
  t238 = extract<47:40>(v2057)
  t239 = extract<39:32>(v2057)
  t240 = extract<31:24>(v2057)
  t241 = extract<23:16>(v2057)
  t242 = extract<15:8>(v2057)
  t243 = extract<63:56>(v2403)
  t244 = extract<55:48>(v2403)
  t245 = extract<47:40>(v2403)
  t246 = extract<39:32>(v2403)
  t247 = extract<31:24>(v2403)
  t248 = extract<23:16>(v2403)
  t249 = extract<15:8>(v2403)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v3078)
  t265 = extract<55:48>(v3078)
  t266 = extract<47:40>(v3078)
  t267 = extract<39:32>(v3078)
  t268 = extract<31:24>(v3078)
  t269 = extract<23:16>(v3078)
  t270 = extract<15:8>(v3078)
  t271 = extract<63:56>(v3093)
  t272 = extract<55:48>(v3093)
  t273 = extract<47:40>(v3093)
  t274 = extract<39:32>(v3093)
  t275 = extract<31:24>(v3093)
  t276 = extract<23:16>(v3093)
  t277 = extract<15:8>(v3093)
  t278 = extract<63:56>(v3283)
  t279 = extract<55:48>(v3283)
  t280 = extract<47:40>(v3283)
  t281 = extract<39:32>(v3283)
  t282 = extract<31:24>(v3283)
  t283 = extract<23:16>(v3283)
  t284 = extract<15:8>(v3283)
  t285 = extract<63:56>(v3309)
  t286 = extract<55:48>(v3309)
  t287 = extract<47:40>(v3309)
  t288 = extract<39:32>(v3309)
  t289 = extract<31:24>(v3309)
  t290 = extract<23:16>(v3309)
  t291 = extract<15:8>(v3309)
  t292 = extract<63:56>(v3322)
  t293 = extract<55:48>(v3322)
  t294 = extract<47:40>(v3322)
  t295 = extract<39:32>(v3322)
  t296 = extract<31:24>(v3322)
  t297 = extract<23:16>(v3322)
  t298 = extract<15:8>(v3322)
  t299 = extract<63:56>(v3374)
  t300 = extract<55:48>(v3374)
  t301 = extract<47:40>(v3374)
  t302 = extract<39:32>(v3374)
  t303 = extract<31:24>(v3374)
  t304 = extract<23:16>(v3374)
  t305 = extract<15:8>(v3374)
  t306 = extract<63:56>(v3387)
  t307 = extract<55:48>(v3387)
  t308 = extract<47:40>(v3387)
  t309 = extract<39:32>(v3387)
  t310 = extract<31:24>(v3387)
  t311 = extract<23:16>(v3387)
  t312 = extract<15:8>(v3387)
  t313 = extract<63:56>(v3400)
  t314 = extract<55:48>(v3400)
  t315 = extract<47:40>(v3400)
  t316 = extract<39:32>(v3400)
  t317 = extract<31:24>(v3400)
  t318 = extract<23:16>(v3400)
  t319 = extract<15:8>(v3400)
  t320 = extract<63:56>(v3415)
  t321 = extract<55:48>(v3415)
  t322 = extract<47:40>(v3415)
  t323 = extract<39:32>(v3415)
  t324 = extract<31:24>(v3415)
  t325 = extract<23:16>(v3415)
  t326 = extract<15:8>(v3415)
  t327 = extract<63:56>(v3454)
  t328 = extract<55:48>(v3454)
  t329 = extract<47:40>(v3454)
  t330 = extract<39:32>(v3454)
  t331 = extract<31:24>(v3454)
  t332 = extract<23:16>(v3454)
  t333 = extract<15:8>(v3454)
  t334 = ((0xe6 - extract<7:0>(v3093)) + extract<7:0>(v3093))
  t335 = extract<31:0>(v2841)
  t336 = extract<63:56>(v3561)
  t337 = extract<55:48>(v3561)
  t338 = extract<47:40>(v3561)
  t339 = extract<39:32>(v3561)
  t340 = extract<31:24>(v3561)
  t341 = extract<23:16>(v3561)
  t342 = extract<15:8>(v3561)
  t343 = extract<31:0>(v3413)
  t344 = (v3709 & 0x7ffffff)
  t345 = (v3769 & 0x7ffffff)
  t346 = extract<31:0>(v3796)
  t347 = (v3803 & 0x7ffffff)
  t348 = (0x7ffffff & v3840)
  t349 = extract<31:0>(v3871)
  t350 = extract<63:56>(v4455)
  t351 = extract<55:48>(v4455)
  t352 = extract<47:40>(v4455)
  t353 = extract<39:32>(v4455)
  t354 = extract<31:24>(v4455)
  t355 = extract<23:16>(v4455)
  t356 = extract<15:8>(v4455)
  t357 = extract<63:56>(v4490)
  t358 = extract<55:48>(v4490)
  t359 = extract<47:40>(v4490)
  t360 = extract<39:32>(v4490)
  t361 = extract<31:24>(v4490)
  t362 = extract<23:16>(v4490)
  t363 = extract<15:8>(v4490)
  t364 = extract<63:56>(v6057)
  t365 = extract<55:48>(v6057)
  t366 = extract<47:40>(v6057)
  t367 = extract<39:32>(v6057)
  t368 = extract<31:24>(v6057)
  t369 = extract<23:16>(v6057)
  t370 = extract<15:8>(v6057)
  t371 = extract<63:56>(v6139)
  t372 = extract<55:48>(v6139)
  t373 = extract<47:40>(v6139)
  t374 = extract<39:32>(v6139)
  t375 = extract<31:24>(v6139)
  t376 = extract<23:16>(v6139)
  t377 = extract<15:8>(v6139)
  t378 = extract<63:56>(v6221)
  t379 = extract<55:48>(v6221)
  t380 = extract<47:40>(v6221)
  t381 = extract<39:32>(v6221)
  t382 = extract<31:24>(v6221)
  t383 = extract<23:16>(v6221)
  t384 = extract<15:8>(v6221)
  t385 = extract<31:0>(v6620)
  t386 = (v6622 & 0x6dee9)
  t387 = (v6625 + v6625)
  t388 = extract<31:0>((v6620 + v6642))
  t389 = (v6644 & 0x7fffff)
  t390 = -(v6633)
  t391 = extract<31:0>((v6620 + v6658))
  t392 = (v6666 + 0x46dee9)
  t393 = (v6669 & 0x7fffff)
  t394 = (extract<31:0>(v6697) & 0xdd729)
  t395 = (v6649 - 0x46dee9)
  t396 = (v6678 - v6649)
  t397 = (extract<31:0>(v6688) + extract<31:0>(v6727))
  t398 = extract<31:0>((v6747 + v6755))
  t399 = (v6757 & 0x7fffff)
  t400 = (v6757 - v6704)
  t401 = (v6770 - extract<31:0>(v6744))
  t402 = (0x7fffff & v6779)
  t403 = (extract<31:0>(v6821) & 0x17aac)
  t404 = (v6746 & 0x7fffff)
  t405 = (extract<31:0>(v6850) & extract<31:0>(v6727))
  t406 = (v6762 - 0x6eb94)
  t407 = (extract<31:0>(v6875) | v6852)
  t408 = (v6704 + extract<31:0>(v6744))
  t409 = (extract<31:0>(v6901) & extract<31:0>(v6744))
  t410 = (v6788 - v6762)
  t411 = (extract<31:0>(v6966) | v6903)
  t412 = (v6972 | v6828)
  t413 = (v6877 + extract<31:0>(v6814))
  t414 = (v6988 - v6980)
  t415 = (v6997 + 0xbd56)
  t416 = extract<63:56>(v7225)
  t417 = extract<55:48>(v7225)
  t418 = extract<47:40>(v7225)
  t419 = extract<39:32>(v7225)
  t420 = extract<31:24>(v7225)
  t421 = extract<23:16>(v7225)
  t422 = extract<15:8>(v7225)
  t423 = extract<63:56>(v7325)
  t424 = extract<55:48>(v7325)
  t425 = extract<47:40>(v7325)
  t426 = extract<39:32>(v7325)
  t427 = extract<31:24>(v7325)
  t428 = extract<23:16>(v7325)
  t429 = extract<15:8>(v7325)
  t430 = extract<63:56>(v7424)
  t431 = extract<55:48>(v7424)
  t432 = extract<47:40>(v7424)
  t433 = extract<39:32>(v7424)
  t434 = extract<31:24>(v7424)
  t435 = extract<23:16>(v7424)
  t436 = extract<15:8>(v7424)
  t437 = extract<63:56>(v8303)
  t438 = extract<55:48>(v8303)
  t439 = extract<47:40>(v8303)
  t440 = extract<39:32>(v8303)
  t441 = extract<31:24>(v8303)
  t442 = extract<23:16>(v8303)
  t443 = extract<15:8>(v8303)
  t444 = extract<63:56>(v8316)
  t445 = extract<55:48>(v8316)
  t446 = extract<47:40>(v8316)
  t447 = extract<39:32>(v8316)
  t448 = extract<31:24>(v8316)
  t449 = extract<23:16>(v8316)
  t450 = extract<15:8>(v8316)
  t451 = extract<63:56>(v8342)
  t452 = extract<55:48>(v8342)
  t453 = extract<47:40>(v8342)
  t454 = extract<39:32>(v8342)
  t455 = extract<31:24>(v8342)
  t456 = extract<23:16>(v8342)
  t457 = extract<15:8>(v8342)
  t458 = extract<63:56>(v7583)
  t459 = extract<55:48>(v7583)
  t460 = extract<47:40>(v7583)
  t461 = extract<39:32>(v7583)
  t462 = extract<31:24>(v7583)
  t463 = extract<23:16>(v7583)
  t464 = extract<15:8>(v7583)
  t465 = extract<63:56>(v8230)
  t466 = extract<55:48>(v8230)
  t467 = extract<47:40>(v8230)
  t468 = extract<39:32>(v8230)
  t469 = extract<31:24>(v8230)
  t470 = extract<23:16>(v8230)
  t471 = extract<15:8>(v8230)
  t472 = extract<63:56>(v8189)
  t473 = extract<55:48>(v8189)
  t474 = extract<47:40>(v8189)
  t475 = extract<39:32>(v8189)
  t476 = extract<31:24>(v8189)
  t477 = extract<23:16>(v8189)
  t478 = extract<15:8>(v8189)
  t479 = (((v8286 == 0) ? 0x1 : 0x0) | 0x1)
  t480 = zext<?>(v8454)
  t481 = extract<63:56>(v8531)
  t482 = extract<55:48>(v8531)
  t483 = extract<47:40>(v8531)
  t484 = extract<39:32>(v8531)
  t485 = extract<31:24>(v8531)
  t486 = extract<23:16>(v8531)
  t487 = extract<15:8>(v8531)
  t488 = extract<63:56>(v8623)
  t489 = extract<55:48>(v8623)
  t490 = extract<47:40>(v8623)
  t491 = extract<39:32>(v8623)
  t492 = extract<31:24>(v8623)
  t493 = extract<23:16>(v8623)
  t494 = extract<15:8>(v8623)
  t495 = extract<63:56>(v8923)
  t496 = extract<55:48>(v8923)
  t497 = extract<47:40>(v8923)
  t498 = extract<39:32>(v8923)
  t499 = extract<31:24>(v8923)
  t500 = extract<23:16>(v8923)
  t501 = extract<15:8>(v8923)
  t502 = extract<63:56>(v9317)
  t503 = extract<55:48>(v9317)
  t504 = extract<47:40>(v9317)
  t505 = extract<39:32>(v9317)
  t506 = extract<31:24>(v9317)
  t507 = extract<23:16>(v9317)
  t508 = extract<15:8>(v9317)
  t509 = extract<63:56>(v9349)
  t510 = extract<55:48>(v9349)
  t511 = extract<47:40>(v9349)
  t512 = extract<39:32>(v9349)
  t513 = extract<31:24>(v9349)
  t514 = extract<23:16>(v9349)
  t515 = extract<15:8>(v9349)
  t516 = extract<63:56>(v9347)
  t517 = extract<55:48>(v9347)
  t518 = extract<47:40>(v9347)
  t519 = extract<39:32>(v9347)
  t520 = extract<31:24>(v9347)
  t521 = extract<23:16>(v9347)
  t522 = extract<15:8>(v9347)
  t523 = extract<7:0>(v9513)
  t524 = (0x2 * extract<7:0>(v9513))
  t525 = (0x3 * extract<7:0>(v9513))
  t526 = (0x4 * extract<7:0>(v9513))
  t527 = (0x5 * extract<7:0>(v9513))
  t528 = (0x6 * extract<7:0>(v9513))
  t529 = (0x7 * extract<7:0>(v9513))
  t530 = (0x8 * extract<7:0>(v9513))
  t531 = (0x9 * extract<7:0>(v9513))
  t532 = (0xa * extract<7:0>(v9513))
  t533 = (0xb * extract<7:0>(v9513))
  t534 = (0xc * extract<7:0>(v9513))
  t535 = (0xd * extract<7:0>(v9513))
  t536 = (0xe * extract<7:0>(v9513))
  t537 = (0xf * extract<7:0>(v9513))
  t538 = (0x10 * extract<7:0>(v9513))
  t539 = (0x11 * extract<7:0>(v9513))
  t540 = (0x12 * extract<7:0>(v9513))
  t541 = (0x13 * extract<7:0>(v9513))
  t542 = (0x14 * extract<7:0>(v9513))
  t543 = (0x15 * extract<7:0>(v9513))
  t544 = (0x16 * extract<7:0>(v9513))
  t545 = (0x17 * extract<7:0>(v9513))
  t546 = (0x18 * extract<7:0>(v9513))
  t547 = (0x19 * extract<7:0>(v9513))
  t548 = (0x1a * extract<7:0>(v9513))
  t549 = (0x1b * extract<7:0>(v9513))
  t550 = (0x1c * extract<7:0>(v9513))
  t551 = (0x1d * extract<7:0>(v9513))
  t552 = (0x1e * extract<7:0>(v9513))
  t553 = (0x1f * extract<7:0>(v9513))
  t554 = (0x20 * extract<7:0>(v9513))
  t555 = (0x21 * extract<7:0>(v9513))
  t556 = (0x22 * extract<7:0>(v9513))
  t557 = (0x23 * extract<7:0>(v9513))
  t558 = (0x24 * extract<7:0>(v9513))
  t559 = (0x25 * extract<7:0>(v9513))
  t560 = (0x26 * extract<7:0>(v9513))
  t561 = (0x27 * extract<7:0>(v9513))
  t562 = (0x28 * extract<7:0>(v9513))
  t563 = (0x29 * extract<7:0>(v9513))
  t564 = (0x2a * extract<7:0>(v9513))
  t565 = (0x2b * extract<7:0>(v9513))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424a3332: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411df6a3: mov rbp, rsp
    rbp = v2770;

    // 0x1411df6ad: mov r13, r12
    r13 = v2673;

    // 0x1411df6b0: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1411df6bf: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1411df6cb: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1411df6ed: setb r8b
    r8 = t1;

    // 0x1411df707: mov r9, rdx
    r9 = v2864;

    // 0x1411df727: imul rax, r9
    rax = v2887;

    // 0x1411df72b: mov r11, r9
    r11 = v2866;

    // 0x1411df75e: mov rsi, r14
    rsi = v2945;

    // 0x1411df77b: mov r12, r9
    r12 = v2943;

    // 0x1411df788: add rcx, rdx
    rcx = v3008;

    // 0x1411df7b5: mov rsi, qword ptr [r13 + 0x30]
    rsi = v2050;

    // 0x1411df7ca: imul r10, rsi
    r10 = t2;

    // 0x1411df82b: sub al, r10b
    rax = t3;

    // 0x1411df82e: mul r11b
    rax = t4;

    // 0x1411df831: add al, r10b
    rax = t5;

    // 0x1411df834: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x1411df83f: mov rdx, qword ptr [r13 + 8]
    rdx = v2048;

    // 0x1411df84f: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2054;

    // 0x1411df857: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x1411df862: mov rsi, qword ptr [r13 + 0xa8]
    rsi = v2315;

    // 0x1411df889: mov r11, qword ptr [r13 + 0xf8]
    r11 = v2053;

    // 0x1411df897: mov r9, qword ptr [r13 + 0x100]
    r9 = v2055;

    // 0x1411df8a5: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x1411df8b3: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x1411df8ba: mov rdi, qword ptr [r13 + 0x158]
    rdi = v2059;

    // 0x1411df8e4: mov rdi, qword ptr [r13 + 0x170]
    rdi = v2049;

    // 0x1411df90c: mov rcx, r14
    rcx = v2945;

    // 0x1411df922: mov ecx, r8d
    rcx = t6;

    // 0x1411df925: or cl, r12b
    rcx = t7;

    // 0x1411df932: add rax, rdi
    rax = v3526;

    // 0x1411df94f: xor rdi, r11
    rdi = t8;

    // 0x1411df976: mov rsi, rcx
    rsi = v3609;

    // 0x1411df998: imul r8, r9
    r8 = t9;

    // 0x1411df99c: add r8, rax
    r8 = t10;

    // 0x1411df9b9: mov rax, r8
    rax = v3634;

    // 0x1411df9bc: sub rax, r14
    rax = t11;

    // 0x1411df9bf: add rcx, rax
    rcx = t12;

    // 0x1411df9da: mov ebx, edx
    rbx = t13;

    // 0x1411df9dc: and ebx, ecx
    rbx = t14;

    // 0x1411df9fe: add eax, edx
    rax = t15;

    // 0x1411dfa00: add eax, r9d
    rax = t15;

    // 0x1411dfa03: and eax, ecx
    rax = t16;

    // 0x1411dfa05: mov r9, rdx
    r9 = v3413;

    // 0x1411dfa08: shr r9, 0x1b
    r9 = t17;

    // 0x1411dfa0c: mov r10d, r9d
    r10 = t18;

    // 0x1411dfa0f: and r10d, ecx
    r10 = t19;

    // 0x1411dfa21: add r9d, r11d
    r9 = t20;

    // 0x1411dfa24: and ecx, r9d
    rcx = t21;

    // 0x1411dfa27: shl r9, 0x1b
    r9 = t22;

    // 0x1411dfa2b: or rax, r9
    rax = t23;

    // 0x1411dfa2e: shr rdx, 0x36
    rdx = t24;

    // 0x1411dfa3f: add edi, edx
    rdi = t25;

    // 0x1411dfa4b: and rcx, rax
    rcx = t26;

    // 0x1411dfa4e: shl rdi, 0x36
    rdi = t27;

    // 0x1411dfa52: sub rcx, r14
    rcx = t28;

    // 0x1411dfa55: add rcx, rdi
    rcx = t29;

    // 0x1411dfa60: mov rbx, r14
    rbx = v2945;

    // 0x1411dfa6d: mov rdi, rcx
    rdi = v3954;

    // 0x1411dfa70: mov r10, rcx
    r10 = v3954;

    // 0x1411dfa73: xor rdi, rdx
    rdi = v3958;

    // 0x1411dfa7a: mov rcx, rdi
    rcx = v3971;

    // 0x1411dfa81: mov rax, rdi
    rax = v3971;

    // 0x1411dfa88: shr rax, cl
    rax = v3986;

    // 0x1411dfa8e: mov r11, rax
    r11 = v4000;

    // 0x1411dfa9b: mov r9, r10
    r9 = v3962;

    // 0x1411dfa9e: mov rax, r10
    rax = v3962;

    // 0x1411dfaa1: xor r9, rdi
    r9 = v4009;

    // 0x1411dfaa8: mov rcx, r9
    rcx = v4022;

    // 0x1411dfaaf: mov r10, r9
    r10 = v4022;

    // 0x1411dfacb: mov r14, rdi
    r14 = v4066;

    // 0x1411dfad1: sub r8, rdi
    r8 = t30;

    // 0x1411dfafb: mov r9, rax
    r9 = v4013;

    // 0x1411dfafe: mov r12, rax
    r12 = v4013;

    // 0x1411dfb05: xor r9, rdx
    r9 = v4121;

    // 0x1411dfb0c: mov rcx, r9
    rcx = v4145;

    // 0x1411dfb13: mov r10, r9
    r10 = v4145;

    // 0x1411dfb4d: mov r9, r12
    r9 = v4125;

    // 0x1411dfb50: xor r9, rdx
    r9 = v4229;

    // 0x1411dfb57: mov rcx, r9
    rcx = v4240;

    // 0x1411dfb5e: mov r10, r9
    r10 = v4240;

    // 0x1411dfbde: mov rax, rsi
    rax = v4379;

    // 0x1411dfbe1: imul rax, r8
    rax = v4078;

    // 0x1411dfbe5: add r9, r8
    r9 = t31;

    // 0x1411dfbe8: add r10, r8
    r10 = t32;

    // 0x1411dfbeb: add rbx, r8
    rbx = t33;

    // 0x1411dfbfb: mov r11, qword ptr [rbp - 0x48]
    r11 = v3335;

    // 0x1411dfbff: mov rcx, r11
    rcx = v4425;

    // 0x1411dfc15: add rax, r14
    rax = t34;

    // 0x1411dfc1c: imul r9, rsi
    r9 = v4392;

    // 0x1411dfc20: add r9, r14
    r9 = t35;

    // 0x1411dfc23: imul r10, rsi
    r10 = v4400;

    // 0x1411dfc27: add r10, r14
    r10 = t36;

    // 0x1411dfc2e: imul rbx, rsi
    rbx = v4408;

    // 0x1411dfc32: add rbx, r14
    rbx = t37;

    // 0x1411dfc35: imul r12, rsi
    r12 = v4447;

    // 0x1411dfc4d: mov r14, r15
    r14 = v2820;

    // 0x1411dfc70: mov rax, qword ptr [rbp - 0x28]
    rax = v2866;

    // 0x1411dfc74: imul rdx, rax
    rdx = v4574;

    // 0x1411dfcb5: mov r15, qword ptr [rbp - 0x10]
    r15 = v2943;

    // 0x1411dfcc3: sub rdi, r8
    rdi = v4664;

    // 0x1411dfcd3: imul rcx, rsi
    rcx = v4642;

    // 0x1411dfcdd: add rdx, r8
    rdx = v4702;

    // 0x1411dfce0: mov r11, qword ptr [rbp - 0x30]
    r11 = v3611;

    // 0x1411dfce8: add rdx, r10
    rdx = v4710;

    // 0x1411dfd1c: imul rcx, rax
    rcx = v4771;

    // 0x1411dfd54: sub r8, rdi
    r8 = v4831;

    // 0x1411dfd6b: add rcx, rdi
    rcx = v4857;

    // 0x1411dfd7b: mov rdx, rax
    rdx = v4875;

    // 0x1411dfd9b: mov r10, rax
    r10 = v4891;

    // 0x1411dfd9e: xor r10, r8
    r10 = v4895;

    // 0x1411dfda5: mov rcx, r10
    rcx = v4906;

    // 0x1411dfdac: mov rdi, r10
    rdi = v4906;

    // 0x1411dfdb6: add rdx, rsi
    rdx = v4883;

    // 0x1411dfdd1: mov r8, rax
    r8 = v4891;

    // 0x1411dfdd4: xor r8, rsi
    r8 = v4965;

    // 0x1411dfddb: mov rcx, r8
    rcx = v4976;

    // 0x1411dfde2: mov rdx, r8
    rdx = v4976;

    // 0x1411dfdf9: mov r10, rax
    r10 = v4891;

    // 0x1411dfdfc: xor r10, r8
    r10 = v5012;

    // 0x1411dfe03: mov rcx, r10
    rcx = v5023;

    // 0x1411dfe0a: mov r15, r10
    r15 = v5023;

    // 0x1411dfe1f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4455;

    // 0x1411dfe36: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4490;

    // 0x1411dfe9c: mov r10, rax
    r10 = v4891;

    // 0x1411dfe9f: xor r10, r8
    r10 = v5210;

    // 0x1411dfea6: mov rcx, r10
    rcx = v5232;

    // 0x1411dfead: mov r15, r10
    r15 = v5232;

    // 0x1411dfeee: mov r15, rax
    r15 = v4891;

    // 0x1411dfef1: xor r15, rbx
    r15 = v5324;

    // 0x1411dfef8: mov rcx, r15
    rcx = v5335;

    // 0x1411dff06: mov r12, r15
    r12 = v5335;

    // 0x1411dff38: mov r10, rdx
    r10 = v5430;

    // 0x1411dff45: mov r9, qword ptr [rbp - 0x50]
    r9 = v2807;

    // 0x1411dff49: mov r15, r9
    r15 = v5436;

    // 0x1411dff4c: xor r15, rdi
    r15 = v5434;

    // 0x1411dff53: mov rcx, r15
    rcx = v5447;

    // 0x1411dff5a: mov rbx, r15
    rbx = v5447;

    // 0x1411dff7f: mov r15, r9
    r15 = v5436;

    // 0x1411dff82: xor r15, r8
    r15 = v5505;

    // 0x1411dff89: mov rcx, r15
    rcx = v5516;

    // 0x1411dff90: mov rdi, r15
    rdi = v5516;

    // 0x1411dffae: mov r12, r9
    r12 = v5436;

    // 0x1411dffb1: xor r12, r15
    r12 = v5563;

    // 0x1411dffb8: mov rcx, r12
    rcx = v5574;

    // 0x1411dffbf: mov r8, r12
    r8 = v5574;

    // 0x1411dfff1: mov r15, r9
    r15 = v5436;

    // 0x1411dfff4: xor r15, rbx
    r15 = v5641;

    // 0x1411dfffb: mov rcx, r15
    rcx = v5652;

    // 0x1411e0002: mov r12, r15
    r12 = v5652;

    // 0x1411e0037: mov rsi, rax
    rsi = v5721;

    // 0x1411e0057: mov r10, qword ptr [rbp - 0x28]
    r10 = v2866;

    // 0x1411e006f: sub r8, r11
    r8 = v5791;

    // 0x1411e0072: imul r8, rax
    r8 = v5793;

    // 0x1411e008d: xor r9, rbx
    r9 = v5828;

    // 0x1411e0094: mov rcx, r9
    rcx = v5837;

    // 0x1411e009b: mov rdx, r9
    rdx = v5837;

    // 0x1411e00b9: add r8, r11
    r8 = v5801;

    // 0x1411e00bc: mov rcx, rdx
    rcx = v5884;

    // 0x1411e00d3: add rsi, r8
    rsi = v5902;

    // 0x1411e00e0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3322;

    // 0x1411e00e4: mov r15, rdx
    r15 = v5944;

    // 0x1411e00e7: xor r15, rbx
    r15 = t38;

    // 0x1411e00ea: imul r15, rbx
    r15 = t39;

    // 0x1411e00ee: mov rcx, r15
    rcx = v5955;

    // 0x1411e00f1: shr rcx, 0x3c
    rcx = t40;

    // 0x1411e00f5: mov r8, r15
    r8 = v5955;

    // 0x1411e00f8: shr r8, 0x20
    r8 = t41;

    // 0x1411e00fc: shr r8, cl
    r8 = t42;

    // 0x1411e0109: mov r13, rdx
    r13 = v5944;

    // 0x1411e010c: mov r9, rdx
    r9 = v5944;

    // 0x1411e010f: xor r13, r12
    r13 = t43;

    // 0x1411e0112: imul r13, r12
    r13 = t44;

    // 0x1411e0116: mov rcx, r13
    rcx = v5997;

    // 0x1411e0119: shr rcx, 0x3c
    rcx = t45;

    // 0x1411e011d: mov rdi, r13
    rdi = v5997;

    // 0x1411e0120: shr rdi, 0x20
    rdi = t46;

    // 0x1411e0124: shr rdi, cl
    rdi = t47;

    // 0x1411e0127: xor r8, r15
    r8 = t48;

    // 0x1411e012a: imul r8, rbx
    r8 = t49;

    // 0x1411e012e: xor rdi, r13
    rdi = t50;

    // 0x1411e0131: imul rdi, r12
    rdi = t51;

    // 0x1411e0135: xor r8, rdi
    r8 = t52;

    // 0x1411e0142: xor rax, r8
    rax = t53;

    // 0x1411e0145: mov rdx, rax
    rdx = v6057;

    // 0x1411e0159: mov r10, r9
    r10 = v5988;

    // 0x1411e015c: mov rbx, r9
    rbx = v5988;

    // 0x1411e015f: xor rbx, r8
    rbx = t54;

    // 0x1411e0162: imul rbx, r8
    rbx = t55;

    // 0x1411e0166: mov rcx, rbx
    rcx = v6090;

    // 0x1411e0169: shr rcx, 0x3c
    rcx = t56;

    // 0x1411e016d: mov r15, rbx
    r15 = v6090;

    // 0x1411e0170: shr r15, 0x20
    r15 = t57;

    // 0x1411e0174: shr r15, cl
    r15 = t58;

    // 0x1411e0177: xor r15, rbx
    r15 = t59;

    // 0x1411e017a: imul r15, r8
    r15 = t60;

    // 0x1411e017e: xor r15, rdi
    r15 = t61;

    // 0x1411e018b: xor rax, r15
    rax = t62;

    // 0x1411e018e: mov r9, rax
    r9 = v6139;

    // 0x1411e01a2: mov rbx, r10
    rbx = v6079;

    // 0x1411e01a5: mov r12, r10
    r12 = v6079;

    // 0x1411e01a8: xor rbx, r8
    rbx = t63;

    // 0x1411e01ab: imul rbx, r8
    rbx = t64;

    // 0x1411e01af: mov rcx, rbx
    rcx = v6172;

    // 0x1411e01b2: shr rcx, 0x3c
    rcx = t65;

    // 0x1411e01b6: mov r15, rbx
    r15 = v6172;

    // 0x1411e01b9: shr r15, 0x20
    r15 = t66;

    // 0x1411e01bd: shr r15, cl
    r15 = t67;

    // 0x1411e01c0: xor r15, rbx
    r15 = t68;

    // 0x1411e01c3: imul r15, r8
    r15 = t69;

    // 0x1411e01c7: xor r15, rdi
    r15 = t70;

    // 0x1411e01d4: xor rax, r15
    rax = t71;

    // 0x1411e01d7: mov r11, rax
    r11 = v6221;

    // 0x1411e01e1: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4546;

    // 0x1411e01eb: mov rax, qword ptr [rbp - 0x10]
    rax = v2943;

    // 0x1411e0209: mov rcx, r9
    rcx = v6146;

    // 0x1411e020c: or rcx, rdx
    rcx = t72;

    // 0x1411e0211: or rcx, r11
    rcx = t73;

    // 0x1411e0214: sete dl
    rdx = t74;

    // 0x1411e0221: mov r15, r12
    r15 = v6163;

    // 0x1411e0224: xor r15, rbx
    r15 = t75;

    // 0x1411e0227: imul r15, rbx
    r15 = t76;

    // 0x1411e022b: mov rcx, r15
    rcx = v6317;

    // 0x1411e022e: shr rcx, 0x3c
    rcx = t77;

    // 0x1411e0232: mov r12, r15
    r12 = v6317;

    // 0x1411e0235: shr r12, 0x20
    r12 = t78;

    // 0x1411e0239: shr r12, cl
    r12 = t79;

    // 0x1411e0242: xor r12, r15
    r12 = t80;

    // 0x1411e0245: imul r12, rbx
    r12 = t81;

    // 0x1411e0249: xor r12, rdi
    r12 = t82;

    // 0x1411e024c: sub r12, rsi
    r12 = t83;

    // 0x1411e024f: sub r12, r8
    r12 = v6382;

    // 0x1411e025c: add rdi, r12
    rdi = t84;

    // 0x1411e0269: mov rax, qword ptr [rbp - 0x38]
    rax = v4013;

    // 0x1411e026d: xor rax, r15
    rax = v6408;

    // 0x1411e0274: mov rcx, rax
    rcx = v6419;

    // 0x1411e027b: mov rbx, rax
    rbx = v6419;

    // 0x1411e0298: add rax, rsi
    rax = v5934;

    // 0x1411e029e: sub rbx, r8
    rbx = v6480;

    // 0x1411e02a1: sub rbx, rdi
    rbx = v6488;

    // 0x1411e02a4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3611;

    // 0x1411e02c5: sub rbx, rsi
    rbx = v6496;

    // 0x1411e02dc: add rax, rsi
    rax = v6560;

    // 0x1411e02ec: mov rax, qword ptr [rbp - 0x98]
    rax = v4379;

    // 0x1411e02f9: mov r9, rax
    r9 = v6588;

    // 0x1411e02fc: add rdx, rcx
    rdx = v6578;

    // 0x1411e0303: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3374;

    // 0x1411e030a: mov eax, r10d
    rax = t85;

    // 0x1411e030d: and eax, 0x6dee9
    rax = t86;

    // 0x1411e0312: add eax, eax
    rax = t87;

    // 0x1411e0319: lea ebx, [r10 + rdi]
    rbx = t88;

    // 0x1411e0322: and ebx, ecx
    rbx = t89;

    // 0x1411e0324: neg eax
    rax = t90;

    // 0x1411e0326: lea edx, [r10 + rax]
    rdx = t91;

    // 0x1411e032a: add edx, 0x46dee9
    rdx = t92;

    // 0x1411e0330: and edx, ecx
    rdx = t93;

    // 0x1411e0332: mov r8, r10
    r8 = v6620;

    // 0x1411e0335: shr r8, 0x17
    r8 = t94;

    // 0x1411e0339: mov rsi, r10
    rsi = v6620;

    // 0x1411e033c: shr rsi, 0x16
    rsi = t95;

    // 0x1411e0340: and esi, 0xdd729
    rsi = t96;

    // 0x1411e034b: setb r13b
    r13 = t97;

    // 0x1411e0353: seta dil
    rdi = t98;

    // 0x1411e0357: add r8d, r13d
    r8 = t99;

    // 0x1411e0360: lea ebx, [r8 + r15]
    rbx = t100;

    // 0x1411e0364: mov r11d, ebx
    r11 = t100;

    // 0x1411e0367: and r11d, ecx
    r11 = t101;

    // 0x1411e036a: sub ebx, esi
    rbx = t102;

    // 0x1411e036c: sub ebx, edi
    rbx = t103;

    // 0x1411e036e: and ecx, ebx
    rcx = t104;

    // 0x1411e0370: shl rbx, 0x17
    rbx = t105;

    // 0x1411e0374: or rdx, rbx
    rdx = t106;

    // 0x1411e0377: mov rbx, r10
    rbx = v6620;

    // 0x1411e037a: mov r12, r10
    r12 = v6620;

    // 0x1411e037d: shr r12, 0x2e
    r12 = t107;

    // 0x1411e0381: shr rbx, 0x2d
    rbx = t108;

    // 0x1411e0385: and ebx, 0x17aac
    rbx = t109;

    // 0x1411e0394: sete al
    rax = t110;

    // 0x1411e0397: and eax, r13d
    rax = t111;

    // 0x1411e03a0: setb r8b
    r8 = t112;

    // 0x1411e03a4: or r8d, eax
    r8 = t113;

    // 0x1411e03a9: add esi, edi
    rsi = t114;

    // 0x1411e03ab: sete al
    rax = t115;

    // 0x1411e03ae: and eax, edi
    rax = t116;

    // 0x1411e03bc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5069;

    // 0x1411e03cb: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5084;

    // 0x1411e03d9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5101;

    // 0x1411e03e1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5116;

    // 0x1411e03ec: seta sil
    rsi = t117;

    // 0x1411e03f0: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5131;

    // 0x1411e03fb: or esi, eax
    rsi = t118;

    // 0x1411e03fd: or esi, ebx
    rsi = t119;

    // 0x1411e03ff: add r8d, r12d
    r8 = t120;

    // 0x1411e0402: sub r8d, esi
    r8 = t121;

    // 0x1411e040f: and rcx, rdx
    rcx = t122;

    // 0x1411e0412: add r8d, 0xbd56
    r8 = t123;

    // 0x1411e0419: shl r8, 0x2e
    r8 = t124;

    // 0x1411e041d: or rcx, r8
    rcx = t125;

    // 0x1411e0420: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3283;

    // 0x1411e0424: sub rdx, rcx
    rdx = t126;

    // 0x1411e0427: mov rax, rdx
    rax = v7040;

    // 0x1411e042a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5476;

    // 0x1411e0435: add rcx, rax
    rcx = v7031;

    // 0x1411e0438: mov rbx, r14
    rbx = v5866;

    // 0x1411e043b: mov rdi, r14
    rdi = v5866;

    // 0x1411e043e: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5773;

    // 0x1411e0445: or rdi, r14
    rdi = v7068;

    // 0x1411e044c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3561;

    // 0x1411e0450: sub rsi, rcx
    rsi = t127;

    // 0x1411e0453: imul rsi, rdi
    rsi = v7090;

    // 0x1411e0457: add rax, rsi
    rax = v7098;

    // 0x1411e045a: sub rdx, rax
    rdx = t128;

    // 0x1411e045d: mov rax, qword ptr [rbp - 0xe8]
    rax = v3415;

    // 0x1411e0464: sub rax, rcx
    rax = t129;

    // 0x1411e0467: sub r15, rcx
    r15 = t130;

    // 0x1411e046a: add rcx, rsi
    rcx = t131;

    // 0x1411e046d: sub rax, rsi
    rax = t132;

    // 0x1411e0470: sub r15, rsi
    r15 = t133;

    // 0x1411e0473: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6346;

    // 0x1411e0477: or rsi, qword ptr [rbp - 0x28]
    rsi = v6264;

    // 0x1411e047f: mov rdi, rsi
    rdi = v7162;

    // 0x1411e0482: add rcx, rax
    rcx = v7136;

    // 0x1411e0485: sub rdx, rax
    rdx = v7110;

    // 0x1411e0488: sub r15, rax
    r15 = v7152;

    // 0x1411e048b: mov rax, qword ptr [rbp - 0x10]
    rax = v6525;

    // 0x1411e0493: add rcx, rdx
    rcx = v7175;

    // 0x1411e0496: sub r15, rdx
    r15 = v7191;

    // 0x1411e049d: add r15, rcx
    r15 = v7205;

    // 0x1411e04ae: imul r12, qword ptr [rbp - 0x88]
    r12 = t134;

    // 0x1411e04b6: mov rcx, rax
    rcx = v7199;

    // 0x1411e04b9: mov r15, rax
    r15 = v7199;

    // 0x1411e04bc: mov rdx, r14
    rdx = v7068;

    // 0x1411e04bf: or r15, r14
    r15 = v7068;

    // 0x1411e04c2: mov rsi, rbx
    rsi = v7064;

    // 0x1411e04cc: or r15, rbx
    r15 = v7256;

    // 0x1411e04cf: or r15, rdi
    r15 = v7276;

    // 0x1411e04dd: mov rax, r9
    rax = v6599;

    // 0x1411e04e0: or rax, r15
    rax = v7283;

    // 0x1411e04e3: imul r12, rax
    r12 = v7246;

    // 0x1411e04e7: add r12, qword ptr [rbp - 0x78]
    r12 = t135;

    // 0x1411e04ef: mov r14, r9
    r14 = v6599;

    // 0x1411e04f2: or r14, rcx
    r14 = v7250;

    // 0x1411e04f9: mov rbx, rcx
    rbx = v7250;

    // 0x1411e0506: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3296;

    // 0x1411e0512: add rax, rcx
    rax = v7368;

    // 0x1411e0519: mov rax, qword ptr [rbp - 0x80]
    rax = v3309;

    // 0x1411e051d: sub r11, rax
    r11 = t136;

    // 0x1411e0524: mov r14, r9
    r14 = v6599;

    // 0x1411e052e: add r11, rax
    r11 = v7397;

    // 0x1411e0535: mov rax, qword ptr [rbp - 0x128]
    rax = v5417;

    // 0x1411e0543: or rax, rdi
    rax = v7445;

    // 0x1411e0546: mov r9, qword ptr [rbp - 0x120]
    r9 = v5295;

    // 0x1411e0550: or r9, rsi
    r9 = v7461;

    // 0x1411e0553: or r9, rax
    r9 = v7468;

    // 0x1411e0560: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3322;

    // 0x1411e0564: mov rdx, rdi
    rdx = v7484;

    // 0x1411e0567: imul rdx, rax
    rdx = t137;

    // 0x1411e056b: imul r9, rdi
    r9 = v7484;

    // 0x1411e057d: imul rcx, r9
    rcx = t138;

    // 0x1411e0581: add rcx, rdx
    rcx = t139;

    // 0x1411e0584: imul rdi, rsi
    rdi = t140;

    // 0x1411e058f: mov r11, rdx
    r11 = v7516;

    // 0x1411e0599: imul rax, r9
    rax = t141;

    // 0x1411e059d: add rax, rdi
    rax = t142;

    // 0x1411e05a0: add r11, rax
    r11 = v7535;

    // 0x1411e05a3: add rax, rdx
    rax = v7535;

    // 0x1411e05aa: sub rax, r11
    rax = v7551;

    // 0x1411e05ad: add r11, rcx
    r11 = v7504;

    // 0x1411e05b4: add r11, rax
    r11 = v7571;

    // 0x1411e05b9: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3361;

    // 0x1411e05c0: sub r10, rcx
    r10 = v6960;

    // 0x1411e05c3: mov rax, qword ptr [rbp - 0x90]
    rax = v3348;

    // 0x1411e05ca: sbb rsi, rax
    rsi = v7591;

    // 0x1411e05f1: add r10, rcx
    r10 = v7598;

    // 0x1411e060c: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4935;

    // 0x1411e0613: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4724;

    // 0x1411e061e: mov rax, r8
    rax = v7050;

    // 0x1411e0621: mov r12, qword ptr [rbp - 0x50]
    r12 = v2807;

    // 0x1411e0637: add r15, qword ptr [rbp - 0x150]
    r15 = v4891;

    // 0x1411e0665: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3024;

    // 0x1411e0706: add rax, r12
    rax = v8032;

    // 0x1411e0709: add rax, rsi
    rax = v8034;

    // 0x1411e070f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x1411e0725: add rax, r9
    rax = v8042;

    // 0x1411e0728: imul rax, qword ptr [rbp - 0x20]
    rax = v8069;

    // 0x1411e0730: add r14, r9
    r14 = v8081;

    // 0x1411e0733: add rcx, r9
    rcx = v8081;

    // 0x1411e0736: add rax, r15
    rax = v8077;

    // 0x1411e0739: mov rdx, r14
    rdx = v8089;

    // 0x1411e0741: sub rcx, rdx
    rcx = v8097;

    // 0x1411e0744: sub r14, rdx
    r14 = v8089;

    // 0x1411e0747: add rax, rdx
    rax = v8105;

    // 0x1411e074f: sub r14, rcx
    r14 = v8127;

    // 0x1411e0752: add rax, rcx
    rax = v8135;

    // 0x1411e0755: mov r13, qword ptr [rbp - 0x98]
    r13 = v6599;

    // 0x1411e0760: add rax, r14
    rax = v8155;

    // 0x1411e0763: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3387;

    // 0x1411e0774: imul rdi, rcx
    rdi = t143;

    // 0x1411e077d: add rdi, rcx
    rdi = v8177;

    // 0x1411e0780: mov r10, qword ptr [rbp - 0x158]
    r10 = v5721;

    // 0x1411e078e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3694;

    // 0x1411e0795: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3374;

    // 0x1411e079c: sub rcx, r15
    rcx = t144;

    // 0x1411e07a3: add rcx, r15
    rcx = v8208;

    // 0x1411e07a6: mov r8, rcx
    r8 = v8222;

    // 0x1411e07c7: mov r10, qword ptr [rbp - 0x130]
    r10 = v6221;

    // 0x1411e07ce: or r10, qword ptr [rbp - 0x138]
    r10 = t145;

    // 0x1411e07d8: or r10, qword ptr [rbp - 0x140]
    r10 = t146;

    // 0x1411e07df: mov r12, qword ptr [rbp - 0x180]
    r12 = v2792;

    // 0x1411e07e6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6601;

    // 0x1411e07ee: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7225;

    // 0x1411e07f7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7325;

    // 0x1411e0800: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7378;

    // 0x1411e0809: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7424;

    // 0x1411e081a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7681;

    // 0x1411e0829: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7662;

    // 0x1411e084d: setne al
    rax = t147;

    // 0x1411e0859: or al, bl
    rax = t148;

    // 0x1411e0860: movzx eax, al
    rax = t149;

    // 0x1411e0865: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5476;

    // 0x1411e086f: mov r11, qword ptr [rbp - 0x10]
    r11 = v6525;

    // 0x1411e0873: or rax, r11
    rax = v8474;

    // 0x1411e0876: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3400;

    // 0x1411e088f: add rdx, rsi
    rdx = v8483;

    // 0x1411e0892: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6930;

    // 0x1411e0899: sub rdi, rsi
    rdi = t150;

    // 0x1411e08aa: add rsi, rdi
    rsi = v8505;

    // 0x1411e08b1: add rsi, rdx
    rsi = v8495;

    // 0x1411e08c6: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4546;

    // 0x1411e08dd: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3415;

    // 0x1411e08e4: add rsi, rdx
    rsi = t151;

    // 0x1411e08e7: imul rsi, qword ptr [rbp - 0x88]
    rsi = v8573;

    // 0x1411e08ef: add rdx, qword ptr [rbp - 0x58]
    rdx = v8563;

    // 0x1411e08f3: sub rdx, rsi
    rdx = t152;

    // 0x1411e08f6: add rsi, rax
    rsi = t153;

    // 0x1411e0903: add rax, rsi
    rax = t154;

    // 0x1411e090a: add rax, rdx
    rax = v8611;

    // 0x1411e0915: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7636;

    // 0x1411e0919: or rcx, r11
    rcx = v8474;

    // 0x1411e091c: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v3428;

    // 0x1411e0923: mov rax, r9
    rax = v8651;

    // 0x1411e0945: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3441;

    // 0x1411e0954: add rdi, rdx
    rdi = v8668;

    // 0x1411e0957: add rdi, rsi
    rdi = v8661;

    // 0x1411e095a: add rax, r9
    rax = v8651;

    // 0x1411e0994: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3454;

    // 0x1411e099b: mov rdx, r9
    rdx = v8757;

    // 0x1411e099e: imul rdx, rax
    rdx = t155;

    // 0x1411e09a2: add rsi, rdx
    rsi = t156;

    // 0x1411e09a5: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8765;

    // 0x1411e09c4: xor rdi, r15
    rdi = t157;

    // 0x1411e09c7: sub rdx, rsi
    rdx = t158;

    // 0x1411e09ca: add rdi, rdx
    rdi = t159;

    // 0x1411e09dc: imul r8, r9
    r8 = t160;

    // 0x1411e09e3: imul rax, r9
    rax = t161;

    // 0x1411e09e7: add rsi, rdi
    rsi = v8773;

    // 0x1411e09ea: add r8, rsi
    r8 = t162;

    // 0x1411e09ed: sub rax, rsi
    rax = t163;

    // 0x1411e09fd: add rsi, rdx
    rsi = t164;

    // 0x1411e0a00: sub rsi, rdi
    rsi = v8873;

    // 0x1411e0a07: add r8, rax
    r8 = v8848;

    // 0x1411e0a0a: sub rsi, rax
    rsi = v8881;

    // 0x1411e0a17: add rax, rsi
    rax = t165;

    // 0x1411e0a1e: add rax, r8
    rax = v8893;

    // 0x1411e0a29: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3270;

    // 0x1411e0a30: mov rsi, qword ptr [rbp - 0x188]
    rsi = v5884;

    // 0x1411e0a4d: imul rcx, rax
    rcx = v8956;

    // 0x1411e0a73: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5146;

    // 0x1411e0a80: mov rdx, rcx
    rdx = v9018;

    // 0x1411e0a94: add rcx, rax
    rcx = v9030;

    // 0x1411e0abe: add rax, r10
    rax = v9075;

    // 0x1411e0ac1: imul rax, qword ptr [rbp - 0xc0]
    rax = v9077;

    // 0x1411e0ae1: sub r10, rcx
    r10 = v9089;

    // 0x1411e0b04: sub r10, rsi
    r10 = v9111;

    // 0x1411e0b07: mov r8, qword ptr [rbp - 0x48]
    r8 = v6346;

    // 0x1411e0b0f: sub r10, r8
    r10 = v9139;

    // 0x1411e0b12: mov r9, r8
    r9 = v9149;

    // 0x1411e0b1c: sub r10, rdi
    r10 = v9153;

    // 0x1411e0b30: add r14, qword ptr [rbp - 0xd8]
    r14 = v2794;

    // 0x1411e0b3a: add r14, rcx
    r14 = v9205;

    // 0x1411e0b3d: add r14, rsi
    r14 = v9213;

    // 0x1411e0b40: add r14, r9
    r14 = v9221;

    // 0x1411e0b43: add r14, rdi
    r14 = v9229;

    // 0x1411e0b46: add r14, r8
    r14 = v9237;

    // 0x1411e0b61: pop rbp
    rbp = v2057;

    // 0x1403ab4bb: mov rsp, r12
    rsp = v8288;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8303;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8316;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8329;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8342;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7583;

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
    rax = v8169;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8230;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8189;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8531;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8623;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8923;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9353;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9297;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9297;

    // 0x1401b0898: imul rdx, rax
    rdx = t166;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9427;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t167;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9427;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t168;

    // 0x1401b08aa: shr rbx, cl
    rbx = t169;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t170;

    // 0x1401b08b0: imul rbx, rax
    rbx = t171;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t172;

    // 0x1401b08c1: imul rax, rbx
    rax = t173;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t174;

    // 0x1401b08d2: xor rcx, rax
    rcx = t175;

    // 0x1401b08df: imul rax, rbx
    rax = t176;

    // 0x1401b08ed: xor r8, rax
    r8 = t177;

    // 0x1401b08fa: imul rax, rbx
    rax = t178;

    // 0x1401b0905: sub r9, rax
    r9 = t179;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee77 = t187;
    *(uint8_t*)0x7fff001fee76 = t188;
    *(uint8_t*)0x7fff001fee75 = t189;
    *(uint8_t*)0x7fff001fee74 = t190;
    *(uint8_t*)0x7fff001fee73 = t191;
    *(uint8_t*)0x7fff001fee72 = t192;
    *(uint8_t*)0x7fff001fee71 = t193;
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
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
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
    *(uint8_t*)0x7fff001feecf = t201;
    *(uint8_t*)0x7fff001feece = t202;
    *(uint8_t*)0x7fff001feecd = t203;
    *(uint8_t*)0x7fff001feecc = t204;
    *(uint8_t*)0x7fff001feecb = t205;
    *(uint8_t*)0x7fff001feeca = t206;
    *(uint8_t*)0x7fff001feec9 = t207;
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
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t229;
    *(uint8_t*)0x7fff001fef46 = t230;
    *(uint8_t*)0x7fff001fef45 = t231;
    *(uint8_t*)0x7fff001fef44 = t232;
    *(uint8_t*)0x7fff001fef43 = t233;
    *(uint8_t*)0x7fff001fef42 = t234;
    *(uint8_t*)0x7fff001fef41 = t235;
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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint8_t*)0x7fff001fef97 = t243;
    *(uint8_t*)0x7fff001fef96 = t244;
    *(uint8_t*)0x7fff001fef95 = t245;
    *(uint8_t*)0x7fff001fef94 = t246;
    *(uint8_t*)0x7fff001fef93 = t247;
    *(uint8_t*)0x7fff001fef92 = t248;
    *(uint8_t*)0x7fff001fef91 = t249;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t250;
    *(uint8_t*)0x7fff001fef9e = t251;
    *(uint8_t*)0x7fff001fef9d = t252;
    *(uint8_t*)0x7fff001fef9c = t253;
    *(uint8_t*)0x7fff001fef9b = t254;
    *(uint8_t*)0x7fff001fef9a = t255;
    *(uint8_t*)0x7fff001fef99 = t256;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t257;
    *(uint8_t*)0x7fff001fefb6 = t258;
    *(uint8_t*)0x7fff001fefb5 = t259;
    *(uint8_t*)0x7fff001fefb4 = t260;
    *(uint8_t*)0x7fff001fefb3 = t261;
    *(uint8_t*)0x7fff001fefb2 = t262;
    *(uint8_t*)0x7fff001fefb1 = t263;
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

    // 0x1403b304d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424a3343: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424a3354: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411df6a2: push rbp
    *(uint8_t*)0x7fff001fee37 = t236;
    *(uint8_t*)0x7fff001fee36 = t237;
    *(uint8_t*)0x7fff001fee35 = t238;
    *(uint8_t*)0x7fff001fee34 = t239;
    *(uint8_t*)0x7fff001fee33 = t240;
    *(uint8_t*)0x7fff001fee32 = t241;
    *(uint8_t*)0x7fff001fee31 = t242;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411df6b8: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x1411df6c7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1411df6ea: cmp r15, rax
    *(bytes<0>*)<sym> = 0x88a572c2a8d56d1;

    // 0x1411df6f1: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1411df701: cmp r15, rax
    *(bytes<0>*)<sym> = 0x88a572c2a8d56d2;

    // 0x1411df72e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2866;

    // 0x1411df73c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xde2da78200937725;

    // 0x1411df73f: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1411df750: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xde2da78200937726;

    // 0x1411df77e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x1411df78f: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3024;

    // 0x1411df7b9: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t264;
    *(uint8_t*)0x7fff001fedae = t265;
    *(uint8_t*)0x7fff001fedad = t266;
    *(uint8_t*)0x7fff001fedac = t267;
    *(uint8_t*)0x7fff001fedab = t268;
    *(uint8_t*)0x7fff001fedaa = t269;
    *(uint8_t*)0x7fff001feda9 = t270;
    *(uint64_t*)0x7fff001feda8 = v3078;

    // 0x1411df7d1: mov dword ptr [rbp - 0xac], r9d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1411df7e3: mov dword ptr [rbp - 0xa8], r9d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1411df7f4: cmp dil, 0x17
    *(bytes<0>*)<sym> = 0xf1;

    // 0x1411df806: cmp dil, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1411df80d: cmp bl, 0x11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411df820: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0xe6;

    // 0x1411df827: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t271;
    *(uint8_t*)0x7fff001fedbe = t272;
    *(uint8_t*)0x7fff001fedbd = t273;
    *(uint8_t*)0x7fff001fedbc = t274;
    *(uint8_t*)0x7fff001fedbb = t275;
    *(uint8_t*)0x7fff001fedba = t276;
    *(uint8_t*)0x7fff001fedb9 = t277;
    *(uint64_t*)0x7fff001fedb8 = v3093;

    // 0x1411df838: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x21;
    *(uint8_t*)0x7fff001fed46 = 0xfb;
    *(uint8_t*)0x7fff001fed45 = 0x2e;
    *(uint8_t*)0x7fff001fed44 = 0x54;
    *(uint8_t*)0x7fff001fed43 = 0xe7;
    *(uint8_t*)0x7fff001fed42 = 0x75;
    *(uint8_t*)0x7fff001fed41 = 0x1c;
    *(uint64_t*)0x7fff001fed40 = v3270;

    // 0x1411df843: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t278;
    *(uint8_t*)0x7fff001fedce = t279;
    *(uint8_t*)0x7fff001fedcd = t280;
    *(uint8_t*)0x7fff001fedcc = t281;
    *(uint8_t*)0x7fff001fedcb = t282;
    *(uint8_t*)0x7fff001fedca = t283;
    *(uint8_t*)0x7fff001fedc9 = t284;
    *(uint64_t*)0x7fff001fedc8 = v3283;

    // 0x1411df84b: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3296;

    // 0x1411df853: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t285;
    *(uint8_t*)0x7fff001fedb6 = t286;
    *(uint8_t*)0x7fff001fedb5 = t287;
    *(uint8_t*)0x7fff001fedb4 = t288;
    *(uint8_t*)0x7fff001fedb3 = t289;
    *(uint8_t*)0x7fff001fedb2 = t290;
    *(uint8_t*)0x7fff001fedb1 = t291;
    *(uint64_t*)0x7fff001fedb0 = v3309;

    // 0x1411df85e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t292;
    *(uint8_t*)0x7fff001fedf6 = t293;
    *(uint8_t*)0x7fff001fedf5 = t294;
    *(uint8_t*)0x7fff001fedf4 = t295;
    *(uint8_t*)0x7fff001fedf3 = t296;
    *(uint8_t*)0x7fff001fedf2 = t297;
    *(uint8_t*)0x7fff001fedf1 = t298;
    *(uint64_t*)0x7fff001fedf0 = v3322;

    // 0x1411df869: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3335;

    // 0x1411df874: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3348;

    // 0x1411df882: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3361;

    // 0x1411df890: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t299;
    *(uint8_t*)0x7fff001fed66 = t300;
    *(uint8_t*)0x7fff001fed65 = t301;
    *(uint8_t*)0x7fff001fed64 = t302;
    *(uint8_t*)0x7fff001fed63 = t303;
    *(uint8_t*)0x7fff001fed62 = t304;
    *(uint8_t*)0x7fff001fed61 = t305;
    *(uint64_t*)0x7fff001fed60 = v3374;

    // 0x1411df89e: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t306;
    *(uint8_t*)0x7fff001fec8e = t307;
    *(uint8_t*)0x7fff001fec8d = t308;
    *(uint8_t*)0x7fff001fec8c = t309;
    *(uint8_t*)0x7fff001fec8b = t310;
    *(uint8_t*)0x7fff001fec8a = t311;
    *(uint8_t*)0x7fff001fec89 = t312;
    *(uint64_t*)0x7fff001fec88 = v3387;

    // 0x1411df8ac: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t313;
    *(uint8_t*)0x7fff001fec86 = t314;
    *(uint8_t*)0x7fff001fec85 = t315;
    *(uint8_t*)0x7fff001fec84 = t316;
    *(uint8_t*)0x7fff001fec83 = t317;
    *(uint8_t*)0x7fff001fec82 = t318;
    *(uint8_t*)0x7fff001fec81 = t319;
    *(uint64_t*)0x7fff001fec80 = v3400;

    // 0x1411df8c1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t320;
    *(uint8_t*)0x7fff001fed4e = t321;
    *(uint8_t*)0x7fff001fed4d = t322;
    *(uint8_t*)0x7fff001fed4c = t323;
    *(uint8_t*)0x7fff001fed4b = t324;
    *(uint8_t*)0x7fff001fed4a = t325;
    *(uint8_t*)0x7fff001fed49 = t326;
    *(uint64_t*)0x7fff001fed48 = v3415;

    // 0x1411df8cf: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3428;

    // 0x1411df8dd: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3441;

    // 0x1411df8eb: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t327;
    *(uint8_t*)0x7fff001fec6e = t328;
    *(uint8_t*)0x7fff001fec6d = t329;
    *(uint8_t*)0x7fff001fec6c = t330;
    *(uint8_t*)0x7fff001fec6b = t331;
    *(uint8_t*)0x7fff001fec6a = t332;
    *(uint8_t*)0x7fff001fec69 = t333;
    *(uint64_t*)0x7fff001fec68 = v3454;

    // 0x1411df8fc: mov byte ptr [rdi + rcx], al
    *(uint8_t*)0x140328eac = t334;
    *(uint8_t*)0x140328eac = t334;

    // 0x1411df922: mov ecx, r8d
    *(bytes<0>*)<sym> = t335;

    // 0x1411df952: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t336;
    *(uint8_t*)0x7fff001fedd6 = t337;
    *(uint8_t*)0x7fff001fedd5 = t338;
    *(uint8_t*)0x7fff001fedd4 = t339;
    *(uint8_t*)0x7fff001fedd3 = t340;
    *(uint8_t*)0x7fff001fedd2 = t341;
    *(uint8_t*)0x7fff001fedd1 = t342;
    *(uint64_t*)0x7fff001fedd0 = v3561;

    // 0x1411df960: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff037 = t336;
    *(uint8_t*)0x7fff001ff036 = t337;
    *(uint8_t*)0x7fff001ff035 = t338;
    *(uint8_t*)0x7fff001ff034 = t339;
    *(uint8_t*)0x7fff001ff033 = t340;
    *(uint8_t*)0x7fff001ff032 = t341;
    *(uint8_t*)0x7fff001ff031 = t342;
    *(uint64_t*)0x7fff001ff030 = v3561;

    // 0x1411df970: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc08d1fea5961d264;

    // 0x1411df9c6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3611;

    // 0x1411df9ce: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3694;

    // 0x1411df9da: mov ebx, edx
    *(bytes<0>*)<sym> = t343;

    // 0x1411df9dc: and ebx, ecx
    *(bytes<0>*)<sym> = t344;

    // 0x1411df9f4: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411df9fe: add eax, edx
    *(bytes<0>*)<sym> = t343;

    // 0x1411dfa03: and eax, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x1411dfa0c: mov r10d, r9d
    *(bytes<0>*)<sym> = t346;

    // 0x1411dfa0f: and r10d, ecx
    *(bytes<0>*)<sym> = t347;

    // 0x1411dfa17: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411dfa21: add r9d, r11d
    *(bytes<0>*)<sym> = t346;

    // 0x1411dfa24: and ecx, r9d
    *(bytes<0>*)<sym> = t348;

    // 0x1411dfa34: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411dfa3f: add edi, edx
    *(bytes<0>*)<sym> = t349;

    // 0x1411dfae3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411dfaeb: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1411dfb01: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4013;

    // 0x1411dfb27: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4051;

    // 0x1411dfb37: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411dfb3d: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1411dfb82: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411dfb88: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1411dfc18: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t350;
    *(uint8_t*)0x7fff001fee16 = t351;
    *(uint8_t*)0x7fff001fee15 = t352;
    *(uint8_t*)0x7fff001fee14 = t353;
    *(uint8_t*)0x7fff001fee13 = t354;
    *(uint8_t*)0x7fff001fee12 = t355;
    *(uint8_t*)0x7fff001fee11 = t356;
    *(uint64_t*)0x7fff001fee10 = v4455;

    // 0x1411dfc2a: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t357;
    *(uint8_t*)0x7fff001fee1e = t358;
    *(uint8_t*)0x7fff001fee1d = t359;
    *(uint8_t*)0x7fff001fee1c = t360;
    *(uint8_t*)0x7fff001fee1b = t361;
    *(uint8_t*)0x7fff001fee1a = t362;
    *(uint8_t*)0x7fff001fee19 = t363;
    *(uint64_t*)0x7fff001fee18 = v4490;

    // 0x1411dfc39: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4379;

    // 0x1411dfceb: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x1d;
    *(uint8_t*)0x7fff001fecc6 = 0xd8;
    *(uint8_t*)0x7fff001fecc5 = 0xe;
    *(uint8_t*)0x7fff001fecc4 = 0x2d;
    *(uint8_t*)0x7fff001fecc3 = 0x58;
    *(uint8_t*)0x7fff001fecc2 = 0xf3;
    *(uint8_t*)0x7fff001fecc1 = 0xdd;
    *(uint64_t*)0x7fff001fecc0 = v4724;

    // 0x1411dfdb9: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x1b;
    *(uint8_t*)0x7fff001fecb9 = 0x8;
    *(uint64_t*)0x7fff001fecb8 = v4935;

    // 0x1411dfe27: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5069;

    // 0x1411dfe2f: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5084;

    // 0x1411dfe3e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5101;

    // 0x1411dfe46: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5116;

    // 0x1411dfe51: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5131;

    // 0x1411dfe5b: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0xad;
    *(uint8_t*)0x7fff001feca6 = 0xa6;
    *(uint8_t*)0x7fff001feca5 = 0x56;
    *(uint8_t*)0x7fff001feca4 = 0x25;
    *(uint8_t*)0x7fff001feca3 = 0x46;
    *(uint8_t*)0x7fff001feca2 = 0x3d;
    *(uint8_t*)0x7fff001feca1 = 0xb5;
    *(uint64_t*)0x7fff001feca0 = v5146;

    // 0x1411dfe84: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5197;

    // 0x1411dfe95: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4891;

    // 0x1411dfed3: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5295;

    // 0x1411dfeff: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2792;

    // 0x1411dff28: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x883b89980b697e20;

    // 0x1411dff2e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5417;

    // 0x1411dff67: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5476;

    // 0x1411dffd6: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xf7;
    *(uint8_t*)0x7fff001fecd6 = 0xac;
    *(uint8_t*)0x7fff001fecd5 = 0xa1;
    *(uint8_t*)0x7fff001fecd4 = 0x8c;
    *(uint8_t*)0x7fff001fecd3 = 0xbf;
    *(uint8_t*)0x7fff001fecd2 = 0x44;
    *(uint8_t*)0x7fff001fecd1 = 0x73;
    *(uint64_t*)0x7fff001fecd0 = v5605;

    // 0x1411e0019: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x5a;
    *(uint8_t*)0x7fff001fecce = 0xbf;
    *(uint8_t*)0x7fff001feccd = 0x24;
    *(uint8_t*)0x7fff001feccc = 0x14;
    *(uint8_t*)0x7fff001feccb = 0x73;
    *(uint8_t*)0x7fff001fecca = 0x25;
    *(uint8_t*)0x7fff001fecc9 = 0xfd;
    *(uint64_t*)0x7fff001fecc8 = v5683;

    // 0x1411e003a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xaf;
    *(uint8_t*)0x7fff001fecde = 0x6a;
    *(uint8_t*)0x7fff001fecdd = 0xbc;
    *(uint8_t*)0x7fff001fecdc = 0xcd;
    *(uint8_t*)0x7fff001fecdb = 0xfc;
    *(uint8_t*)0x7fff001fecda = 0x2f;
    *(uint8_t*)0x7fff001fecd9 = 0x49;
    *(uint64_t*)0x7fff001fecd8 = v5721;

    // 0x1411e0045: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x54;
    *(uint8_t*)0x7fff001fed6e = 0xf3;
    *(uint8_t*)0x7fff001fed6d = 0xe7;
    *(uint8_t*)0x7fff001fed6c = 0x29;
    *(uint8_t*)0x7fff001fed6b = 0x58;
    *(uint8_t*)0x7fff001fed6a = 0x8d;
    *(uint8_t*)0x7fff001fed69 = 0x1;
    *(uint64_t*)0x7fff001fed68 = v4546;

    // 0x1411e0051: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x3c;

    // 0x1411e005e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5773;

    // 0x1411e00b2: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0xe6;
    *(uint8_t*)0x7fff001fecae = 0x5c;
    *(uint8_t*)0x7fff001fecad = 0x46;
    *(uint8_t*)0x7fff001fecac = 0xdb;
    *(uint8_t*)0x7fff001fecab = 0xd5;
    *(uint8_t*)0x7fff001fecaa = 0xc8;
    *(uint8_t*)0x7fff001feca9 = 0x8a;
    *(uint64_t*)0x7fff001feca8 = v5884;

    // 0x1411e0148: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t364;
    *(uint8_t*)0x7fff001fecf6 = t365;
    *(uint8_t*)0x7fff001fecf5 = t366;
    *(uint8_t*)0x7fff001fecf4 = t367;
    *(uint8_t*)0x7fff001fecf3 = t368;
    *(uint8_t*)0x7fff001fecf2 = t369;
    *(uint8_t*)0x7fff001fecf1 = t370;
    *(uint64_t*)0x7fff001fecf0 = v6057;

    // 0x1411e0191: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t371;
    *(uint8_t*)0x7fff001fecfe = t372;
    *(uint8_t*)0x7fff001fecfd = t373;
    *(uint8_t*)0x7fff001fecfc = t374;
    *(uint8_t*)0x7fff001fecfb = t375;
    *(uint8_t*)0x7fff001fecfa = t376;
    *(uint8_t*)0x7fff001fecf9 = t377;
    *(uint64_t*)0x7fff001fecf8 = v6139;

    // 0x1411e01da: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t378;
    *(uint8_t*)0x7fff001fed06 = t379;
    *(uint8_t*)0x7fff001fed05 = t380;
    *(uint8_t*)0x7fff001fed04 = t381;
    *(uint8_t*)0x7fff001fed03 = t382;
    *(uint8_t*)0x7fff001fed02 = t383;
    *(uint8_t*)0x7fff001fed01 = t384;
    *(uint64_t*)0x7fff001fed00 = v6221;

    // 0x1411e0201: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6264;

    // 0x1411e023e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6346;

    // 0x1411e02bd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6525;

    // 0x1411e02ff: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xd;
    *(uint8_t*)0x7fff001fedfe = 0xa9;
    *(uint8_t*)0x7fff001fedfd = 0xc2;
    *(uint8_t*)0x7fff001fedfc = 0x25;
    *(uint8_t*)0x7fff001fedfb = 0x55;
    *(uint8_t*)0x7fff001fedfa = 0xcd;
    *(uint8_t*)0x7fff001fedf9 = 0xf2;
    *(uint64_t*)0x7fff001fedf8 = v6601;

    // 0x1411e030a: mov eax, r10d
    *(bytes<0>*)<sym> = t385;

    // 0x1411e030d: and eax, 0x6dee9
    *(bytes<0>*)<sym> = t386;

    // 0x1411e0312: add eax, eax
    *(bytes<0>*)<sym> = t387;

    // 0x1411e0319: lea ebx, [r10 + rdi]
    *(bytes<0>*)<sym> = t388;

    // 0x1411e0322: and ebx, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x1411e0324: neg eax
    *(bytes<0>*)<sym> = t390;

    // 0x1411e0326: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t391;

    // 0x1411e032a: add edx, 0x46dee9
    *(bytes<0>*)<sym> = t392;

    // 0x1411e0330: and edx, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x1411e0340: and esi, 0xdd729
    *(bytes<0>*)<sym> = t394;

    // 0x1411e0349: cmp ebx, edi
    *(bytes<0>*)<sym> = t395;

    // 0x1411e0351: cmp edx, ebx
    *(bytes<0>*)<sym> = t396;

    // 0x1411e0357: add r8d, r13d
    *(bytes<0>*)<sym> = t397;

    // 0x1411e0360: lea ebx, [r8 + r15]
    *(bytes<0>*)<sym> = t398;

    // 0x1411e0367: and r11d, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x1411e036a: sub ebx, esi
    *(bytes<0>*)<sym> = t400;

    // 0x1411e036c: sub ebx, edi
    *(bytes<0>*)<sym> = t401;

    // 0x1411e036e: and ecx, ebx
    *(bytes<0>*)<sym> = t402;

    // 0x1411e0385: and ebx, 0x17aac
    *(bytes<0>*)<sym> = t403;

    // 0x1411e038d: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t404;

    // 0x1411e0397: and eax, r13d
    *(bytes<0>*)<sym> = t405;

    // 0x1411e039d: cmp r11d, r15d
    *(bytes<0>*)<sym> = t406;

    // 0x1411e03a4: or r8d, eax
    *(bytes<0>*)<sym> = t407;

    // 0x1411e03a9: add esi, edi
    *(bytes<0>*)<sym> = t408;

    // 0x1411e03ae: and eax, edi
    *(bytes<0>*)<sym> = t409;

    // 0x1411e03b2: cmp ecx, r11d
    *(bytes<0>*)<sym> = t410;

    // 0x1411e03c4: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6930;

    // 0x1411e03d5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6945;

    // 0x1411e03fb: or esi, eax
    *(bytes<0>*)<sym> = t411;

    // 0x1411e03fd: or esi, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x1411e03ff: add r8d, r12d
    *(bytes<0>*)<sym> = t413;

    // 0x1411e0402: sub r8d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x1411e0412: add r8d, 0xbd56
    *(bytes<0>*)<sym> = t415;

    // 0x1411e0448: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7070;

    // 0x1411e04a0: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t416;
    *(uint8_t*)0x7fff001fedce = t417;
    *(uint8_t*)0x7fff001fedcd = t418;
    *(uint8_t*)0x7fff001fedcc = t419;
    *(uint8_t*)0x7fff001fedcb = t420;
    *(uint8_t*)0x7fff001fedca = t421;
    *(uint8_t*)0x7fff001fedc9 = t422;
    *(uint64_t*)0x7fff001fedc8 = v7225;

    // 0x1411e04c5: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7064;

    // 0x1411e04d2: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7283;

    // 0x1411e04d9: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7173;

    // 0x1411e04eb: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t423;
    *(uint8_t*)0x7fff001fedbe = t424;
    *(uint8_t*)0x7fff001fedbd = t425;
    *(uint8_t*)0x7fff001fedbc = t426;
    *(uint8_t*)0x7fff001fedbb = t427;
    *(uint8_t*)0x7fff001fedba = t428;
    *(uint8_t*)0x7fff001fedb9 = t429;
    *(uint64_t*)0x7fff001fedb8 = v7325;

    // 0x1411e04f5: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7346;

    // 0x1411e0515: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v7378;

    // 0x1411e0527: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6599;

    // 0x1411e0531: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t430;
    *(uint8_t*)0x7fff001fedb6 = t431;
    *(uint8_t*)0x7fff001fedb5 = t432;
    *(uint8_t*)0x7fff001fedb4 = t433;
    *(uint8_t*)0x7fff001fedb3 = t434;
    *(uint8_t*)0x7fff001fedb2 = t435;
    *(uint8_t*)0x7fff001fedb1 = t436;
    *(uint64_t*)0x7fff001fedb0 = v7424;

    // 0x1411e05e5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7636;

    // 0x1411e05f4: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7662;

    // 0x1411e05fb: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7681;

    // 0x1411e061a: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v7702;

    // 0x1411e0673: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e067c: test dword ptr [rbp - 0xac], 0x3f8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e06a4: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e06bb: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e07ea: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xd;
    *(uint8_t*)0x7fff001fee46 = 0xa9;
    *(uint8_t*)0x7fff001fee45 = 0xc2;
    *(uint8_t*)0x7fff001fee44 = 0x25;
    *(uint8_t*)0x7fff001fee43 = 0x55;
    *(uint8_t*)0x7fff001fee42 = 0xcd;
    *(uint8_t*)0x7fff001fee41 = 0xf2;
    *(uint64_t*)0x7fff001fee40 = v8290;

    // 0x1411e07f2: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t437;
    *(uint8_t*)0x7fff001fee4e = t438;
    *(uint8_t*)0x7fff001fee4d = t439;
    *(uint8_t*)0x7fff001fee4c = t440;
    *(uint8_t*)0x7fff001fee4b = t441;
    *(uint8_t*)0x7fff001fee4a = t442;
    *(uint8_t*)0x7fff001fee49 = t443;
    *(uint64_t*)0x7fff001fee48 = v8303;

    // 0x1411e07fb: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t444;
    *(uint8_t*)0x7fff001fee76 = t445;
    *(uint8_t*)0x7fff001fee75 = t446;
    *(uint8_t*)0x7fff001fee74 = t447;
    *(uint8_t*)0x7fff001fee73 = t448;
    *(uint8_t*)0x7fff001fee72 = t449;
    *(uint8_t*)0x7fff001fee71 = t450;
    *(uint64_t*)0x7fff001fee70 = v8316;

    // 0x1411e0804: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8329;

    // 0x1411e080d: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t451;
    *(uint8_t*)0x7fff001fee96 = t452;
    *(uint8_t*)0x7fff001fee95 = t453;
    *(uint8_t*)0x7fff001fee94 = t454;
    *(uint8_t*)0x7fff001fee93 = t455;
    *(uint8_t*)0x7fff001fee92 = t456;
    *(uint8_t*)0x7fff001fee91 = t457;
    *(uint64_t*)0x7fff001fee90 = v8342;

    // 0x1411e0812: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t458;
    *(uint8_t*)0x7fff001feece = t459;
    *(uint8_t*)0x7fff001feecd = t460;
    *(uint8_t*)0x7fff001feecc = t461;
    *(uint8_t*)0x7fff001feecb = t462;
    *(uint8_t*)0x7fff001feeca = t463;
    *(uint8_t*)0x7fff001feec9 = t464;
    *(uint64_t*)0x7fff001feec8 = v7583;

    // 0x1411e0821: mov qword ptr [r12 + 0xe0], rsi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8366;

    // 0x1411e082d: mov qword ptr [r12 + 0xd8], rsi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8379;

    // 0x1411e0835: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8169;

    // 0x1411e083d: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v8230;

    // 0x1411e0845: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t472;
    *(uint8_t*)0x7fff001fef46 = t473;
    *(uint8_t*)0x7fff001fef45 = t474;
    *(uint8_t*)0x7fff001fef44 = t475;
    *(uint8_t*)0x7fff001fef43 = t476;
    *(uint8_t*)0x7fff001fef42 = t477;
    *(uint8_t*)0x7fff001fef41 = t478;
    *(uint64_t*)0x7fff001fef40 = v8189;

    // 0x1411e0860: movzx eax, al
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x1411e08b4: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
    *(uint64_t*)0x7fff001fef60 = v8531;

    // 0x1411e090d: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t488;
    *(uint8_t*)0x7fff001fef9e = t489;
    *(uint8_t*)0x7fff001fef9d = t490;
    *(uint8_t*)0x7fff001fef9c = t491;
    *(uint8_t*)0x7fff001fef9b = t492;
    *(uint8_t*)0x7fff001fef9a = t493;
    *(uint8_t*)0x7fff001fef99 = t494;
    *(uint64_t*)0x7fff001fef98 = v8623;

    // 0x1411e0960: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8706;

    // 0x1411e0968: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8698;

    // 0x1411e0a21: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v8923;

    // 0x1411e0a61: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6f;
    *(uint8_t*)0x7fff001fefde = 0xa5;
    *(uint8_t*)0x7fff001fefdd = 0xeb;
    *(uint8_t*)0x7fff001fefdc = 0x72;
    *(uint8_t*)0x7fff001fefdb = 0x91;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0xb5;
    *(uint64_t*)0x7fff001fefd8 = v8987;

    // 0x1411e0a97: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9042;

    // 0x1403ab4be: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x1403ab4c3;

    // 0x1403ab4cb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x1403ab4cf;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t502;
    *(uint8_t*)0x7fff001feff6 = t503;
    *(uint8_t*)0x7fff001feff5 = t504;
    *(uint8_t*)0x7fff001feff4 = t505;
    *(uint8_t*)0x7fff001feff3 = t506;
    *(uint8_t*)0x7fff001feff2 = t507;
    *(uint8_t*)0x7fff001feff1 = t508;
    *(uint64_t*)0x7fff001feff0 = v9317;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t509;
    *(uint8_t*)0x7fff001fefee = t510;
    *(uint8_t*)0x7fff001fefed = t511;
    *(uint8_t*)0x7fff001fefec = t512;
    *(uint8_t*)0x7fff001fefeb = t513;
    *(uint8_t*)0x7fff001fefea = t514;
    *(uint8_t*)0x7fff001fefe9 = t515;
    *(uint64_t*)0x7fff001fefe8 = v9349;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t516;
    *(uint8_t*)0x7fff001fefe6 = t517;
    *(uint8_t*)0x7fff001fefe5 = t518;
    *(uint8_t*)0x7fff001fefe4 = t519;
    *(uint8_t*)0x7fff001fefe3 = t520;
    *(uint8_t*)0x7fff001fefe2 = t521;
    *(uint8_t*)0x7fff001fefe1 = t522;
    *(uint64_t*)0x7fff001fefe0 = v9347;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x41fb996a0cfedcce: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t523;
    *(uint8_t*)0x4d74aaee990dfe64 = t523;

    // 0x41fb996a0cfedcd0: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t524;
    *(uint8_t*)0x4d74aaee990dfe64 = t524;

    // 0x41fb996a0cfedcd2: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t525;
    *(uint8_t*)0x4d74aaee990dfe64 = t525;

    // 0x41fb996a0cfedcd4: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t526;
    *(uint8_t*)0x4d74aaee990dfe64 = t526;

    // 0x41fb996a0cfedcd6: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t527;
    *(uint8_t*)0x4d74aaee990dfe64 = t527;

    // 0x41fb996a0cfedcd8: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t528;
    *(uint8_t*)0x4d74aaee990dfe64 = t528;

    // 0x41fb996a0cfedcda: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t529;
    *(uint8_t*)0x4d74aaee990dfe64 = t529;

    // 0x41fb996a0cfedcdc: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t530;
    *(uint8_t*)0x4d74aaee990dfe64 = t530;

    // 0x41fb996a0cfedcde: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t531;
    *(uint8_t*)0x4d74aaee990dfe64 = t531;

    // 0x41fb996a0cfedce0: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t532;
    *(uint8_t*)0x4d74aaee990dfe64 = t532;

    // 0x41fb996a0cfedce2: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t533;
    *(uint8_t*)0x4d74aaee990dfe64 = t533;

    // 0x41fb996a0cfedce4: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t534;
    *(uint8_t*)0x4d74aaee990dfe64 = t534;

    // 0x41fb996a0cfedce6: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t535;
    *(uint8_t*)0x4d74aaee990dfe64 = t535;

    // 0x41fb996a0cfedce8: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t536;
    *(uint8_t*)0x4d74aaee990dfe64 = t536;

    // 0x41fb996a0cfedcea: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t537;
    *(uint8_t*)0x4d74aaee990dfe64 = t537;

    // 0x41fb996a0cfedcec: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t538;
    *(uint8_t*)0x4d74aaee990dfe64 = t538;

    // 0x41fb996a0cfedcee: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t539;
    *(uint8_t*)0x4d74aaee990dfe64 = t539;

    // 0x41fb996a0cfedcf0: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t540;
    *(uint8_t*)0x4d74aaee990dfe64 = t540;

    // 0x41fb996a0cfedcf2: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t541;
    *(uint8_t*)0x4d74aaee990dfe64 = t541;

    // 0x41fb996a0cfedcf4: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t542;
    *(uint8_t*)0x4d74aaee990dfe64 = t542;

    // 0x41fb996a0cfedcf6: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t543;
    *(uint8_t*)0x4d74aaee990dfe64 = t543;

    // 0x41fb996a0cfedcf8: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t544;
    *(uint8_t*)0x4d74aaee990dfe64 = t544;

    // 0x41fb996a0cfedcfa: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t545;
    *(uint8_t*)0x4d74aaee990dfe64 = t545;

    // 0x41fb996a0cfedcfc: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t546;
    *(uint8_t*)0x4d74aaee990dfe64 = t546;

    // 0x41fb996a0cfedcfe: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t547;
    *(uint8_t*)0x4d74aaee990dfe64 = t547;

    // 0x41fb996a0cfedd00: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t548;
    *(uint8_t*)0x4d74aaee990dfe64 = t548;

    // 0x41fb996a0cfedd02: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t549;
    *(uint8_t*)0x4d74aaee990dfe64 = t549;

    // 0x41fb996a0cfedd04: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t550;
    *(uint8_t*)0x4d74aaee990dfe64 = t550;

    // 0x41fb996a0cfedd06: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t551;
    *(uint8_t*)0x4d74aaee990dfe64 = t551;

    // 0x41fb996a0cfedd08: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t552;
    *(uint8_t*)0x4d74aaee990dfe64 = t552;

    // 0x41fb996a0cfedd0a: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t553;
    *(uint8_t*)0x4d74aaee990dfe64 = t553;

    // 0x41fb996a0cfedd0c: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t554;
    *(uint8_t*)0x4d74aaee990dfe64 = t554;

    // 0x41fb996a0cfedd0e: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t555;
    *(uint8_t*)0x4d74aaee990dfe64 = t555;

    // 0x41fb996a0cfedd10: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t556;
    *(uint8_t*)0x4d74aaee990dfe64 = t556;

    // 0x41fb996a0cfedd12: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t557;
    *(uint8_t*)0x4d74aaee990dfe64 = t557;

    // 0x41fb996a0cfedd14: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t558;
    *(uint8_t*)0x4d74aaee990dfe64 = t558;

    // 0x41fb996a0cfedd16: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t559;
    *(uint8_t*)0x4d74aaee990dfe64 = t559;

    // 0x41fb996a0cfedd18: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t560;
    *(uint8_t*)0x4d74aaee990dfe64 = t560;

    // 0x41fb996a0cfedd1a: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t561;
    *(uint8_t*)0x4d74aaee990dfe64 = t561;

    // 0x41fb996a0cfedd1c: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t562;
    *(uint8_t*)0x4d74aaee990dfe64 = t562;

    // 0x41fb996a0cfedd1e: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t563;
    *(uint8_t*)0x4d74aaee990dfe64 = t563;

    // 0x41fb996a0cfedd20: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t564;
    *(uint8_t*)0x4d74aaee990dfe64 = t564;

    // 0x41fb996a0cfedd22: add byte ptr [rax], al
    *(uint8_t*)0x4d74aaee990dfe64 = t565;
    *(uint8_t*)0x4d74aaee990dfe64 = t565;
```
