# Devirtualized pseudocode — chain driver_1404070ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404070ff` |
| seed | `0x4b82df0b0624acc5` |
| insns_emulated | `3836` |
| expected_insns | `1098` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdbe8050b5d424b4b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1132 |
| raw mem_writes | 6445 |
| stmts after lifting | 2493 |
| constant-only writes before fold | 1455 |
| constant-only writes after fold  | 1455 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 751 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xb2216ab97035a70e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x4fd06559c26d5d6
   r13 = 0xd978e6844a3067d2
   rsp = 0x7fff001feee8
   rip = 0xdbe8050b5d424b4d
```

## CSE common sub-expressions

```
    t1 = (v3289 - v2917)
    t2 = (v3281 + v3291)
    t3 = (v2917 + v3307)
    t4 = (v3356 + v3291)
    t5 = (v3363 - v3307)
    t6 = (v3379 + v3371)
    t7 = (v3427 - v3313)
    t8 = (v4239 * v3539)
    t9 = (v4247 ^ v4245)
   t10 = (v4249 * v4245)
   t11 = (v4260 >> 0x3c)
   t12 = (v4269 >> 0x20)
   t13 = (v4271 >> (zext<64>(extract<7:0>(v4262)) & 0x3f))
   t14 = (v4278 ^ v4256)
   t15 = (v4294 ^ v4292)
   t16 = (v4296 * v4292)
   t17 = (v4307 >> 0x3c)
   t18 = (v4316 >> 0x20)
   t19 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
   t20 = (v4285 * v4245)
   t21 = (v4325 ^ v4303)
   t22 = (v4336 * v4292)
   t23 = (v4332 ^ v4343)
   t24 = (v4356 ^ v4354)
   t25 = (v4369 * v4354)
   t26 = (v4380 >> 0x3c)
   t27 = (v4389 >> 0x20)
   t28 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t29 = (v4405 ^ v4347)
   t30 = (v4398 ^ v4376)
   t31 = (v4427 * v4354)
   t32 = (v4434 ^ v4343)
   t33 = (v4445 ^ v4438)
   t34 = (v4241 ^ v4467)
   t35 = (v4469 * v4467)
   t36 = (v4480 >> 0x3c)
   t37 = (v4489 >> 0x20)
   t38 = (v4491 >> (zext<64>(extract<7:0>(v4482)) & 0x3f))
   t39 = (v4498 ^ v4476)
   t40 = (v4505 * v4467)
   t41 = (v4512 ^ v4343)
   t42 = (v4523 ^ v4516)
   t43 = (v4547 | v4414)
   t44 = (v4549 | v4525)
   t45 = concat(0x0, ((v4568 == 0) ? 0x1 : 0x0))
   t46 = (v5532 ^ v5528)
   t47 = (v5534 * v5528)
   t48 = (v5545 >> 0x3c)
   t49 = (v5554 >> 0x20)
   t50 = (v5556 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
   t51 = (v5563 ^ v5541)
   t52 = (v5580 * v5528)
   t53 = (v5593 ^ v5591)
   t54 = (v5595 * v5591)
   t55 = (v5606 >> 0x3c)
   t56 = (v5615 >> 0x20)
   t57 = (v5617 >> (zext<64>(extract<7:0>(v5608)) & 0x3f))
   t58 = (v5624 ^ v5602)
   t59 = (v5631 * v5591)
   t60 = (v5638 ^ v5587)
   t61 = (v5651 ^ v5649)
   t62 = (v5653 * v5649)
   t63 = (v5664 >> 0x3c)
   t64 = (v5673 >> 0x20)
   t65 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
   t66 = (v5689 ^ v5642)
   t67 = (v5682 ^ v5660)
   t68 = (v5698 * v5649)
   t69 = (v5705 ^ v5587)
   t70 = (v5716 ^ v5709)
   t71 = (v5718 | v5691)
   t72 = concat(extract<63:8>(v5753), ((v5758 == 1) ? 0x1 : 0x0))
   t73 = (v5764 ^ v5762)
   t74 = (v5766 * v5762)
   t75 = (v5777 >> 0x3c)
   t76 = (v5786 >> 0x20)
   t77 = (v5788 >> (zext<64>(extract<7:0>(v5779)) & 0x3f))
   t78 = (v5795 ^ v5773)
   t79 = (v5802 * v5762)
   t80 = (v5809 ^ v5587)
   t81 = concat(0x0, ((v5844 == 1) ? 0x1 : 0x0))
   t82 = (v5530 ^ v5850)
   t83 = (v5852 * v5850)
   t84 = (v5863 >> 0x3c)
   t85 = (v5872 >> 0x20)
   t86 = (v5874 >> (zext<64>(extract<7:0>(v5865)) & 0x3f))
   t87 = (v5881 ^ v5859)
   t88 = (v5895 * v5850)
   t89 = (v5902 ^ v5587)
   t90 = (v5924 - v4620)
   t91 = (v5966 + v5958)
   t92 = (v6063 & v6082)
   t93 = (v6418 - v6084)
   t94 = (v6440 + v6433)
   t95 = (v6458 + v6084)
   t96 = (v6470 * v6472)
   t97 = (v6472 - v6462)
   t98 = (v6474 - v6462)
   t99 = (v6683 >> 0x29)
  t100 = (v6700 - v6685)
  t101 = (v6726 + v6685)
  t102 = (v6765 * v6767)
  t103 = (v6773 * v6767)
  t104 = (v6767 - v6779)
  t105 = (v6779 + v6800)
  t106 = (v6769 - v6804)
  t107 = (v6781 - v6824)
  t108 = (v6840 - v6804)
  t109 = (v6775 - v6804)
  t110 = (v7093 | v4407)
  t111 = (v7095 | v4447)
  t112 = concat(0x0, ((v7115 == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, (((v7115 == 1) ? 0x1 : 0x0) | 0x1))
  t114 = concat(extract<63:8>(v7056), 0x0)
  t115 = concat(extract<63:8>(v7056), 0x1)
  t116 = concat(extract<63:8>(v6936), 0x0)
  t117 = concat(extract<63:8>(v6936), 0x1)
  t118 = concat(extract<63:8>(v6936), (0x1 & (((v7115 == 1) ? 0x1 : 0x0) | 0x1)))
  t119 = zext<?>(v7264)
  t120 = zext<?>(v7267)
  t121 = (v7282 * v7275)
  t122 = (v7288 + v7284)
  t123 = (v7324 * v7326)
  t124 = (v7326 - v7317)
  t125 = (v7332 + v7340)
  t126 = (v7370 - v7317)
  t127 = (v7378 + v7340)
  t128 = (v7474 * v7476)
  t129 = (v8092 + v8090)
  t130 = (v8547 * v8545)
  t131 = (v8553 >> 0x20)
  t132 = (v8562 >> 0x3c)
  t133 = (v8555 >> (zext<64>(extract<7:0>(v8564)) & 0x3f))
  t134 = (v8573 ^ v8549)
  t135 = (v8580 * v8545)
  t136 = (v8587 ^ v8533)
  t137 = zext<?>(v8598)
  t138 = zext<?>(v8603)
  t139 = (v8611 * v8591)
  t140 = -(v8613)
  t141 = (v8656 * v8591)
  t142 = (v8662 - v8658)
  t143 = (v8672 * v8591)
  t144 = -(v8674)
  t145 = (v8699 - v8658)
  t146 = (v8709 - v8658)
  t147 = (v8730 * v8591)
  t148 = -(v8732)
  t149 = (v8753 * v8591)
  t150 = -(v8755)
  t151 = (v8780 * v8591)
  t152 = -(v8782)
  t153 = (v8803 * v8537)
  t154 = -(v8805)
  t155 = (v8821 * v8539)
  t156 = -(v8823)
  t157 = (v8839 * v8841)
  t158 = (v8847 ^ v8849)
  t159 = (v8851 ^ v8843)
  t160 = (v8881 * v8541)
  t161 = (v8887 - v8883)
  t162 = extract<63:56>(v2048)
  t163 = extract<55:48>(v2048)
  t164 = extract<47:40>(v2048)
  t165 = extract<39:32>(v2048)
  t166 = extract<31:24>(v2048)
  t167 = extract<23:16>(v2048)
  t168 = extract<15:8>(v2048)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2054)
  t177 = extract<55:48>(v2054)
  t178 = extract<47:40>(v2054)
  t179 = extract<39:32>(v2054)
  t180 = extract<31:24>(v2054)
  t181 = extract<23:16>(v2054)
  t182 = extract<15:8>(v2054)
  t183 = extract<63:56>(v2058)
  t184 = extract<55:48>(v2058)
  t185 = extract<47:40>(v2058)
  t186 = extract<39:32>(v2058)
  t187 = extract<31:24>(v2058)
  t188 = extract<23:16>(v2058)
  t189 = extract<15:8>(v2058)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2053)
  t205 = extract<55:48>(v2053)
  t206 = extract<47:40>(v2053)
  t207 = extract<39:32>(v2053)
  t208 = extract<31:24>(v2053)
  t209 = extract<23:16>(v2053)
  t210 = extract<15:8>(v2053)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2057)
  t219 = extract<55:48>(v2057)
  t220 = extract<47:40>(v2057)
  t221 = extract<39:32>(v2057)
  t222 = extract<31:24>(v2057)
  t223 = extract<23:16>(v2057)
  t224 = extract<15:8>(v2057)
  t225 = extract<63:56>(v2403)
  t226 = extract<55:48>(v2403)
  t227 = extract<47:40>(v2403)
  t228 = extract<39:32>(v2403)
  t229 = extract<31:24>(v2403)
  t230 = extract<23:16>(v2403)
  t231 = extract<15:8>(v2403)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2049)
  t240 = extract<55:48>(v2049)
  t241 = extract<47:40>(v2049)
  t242 = extract<39:32>(v2049)
  t243 = extract<31:24>(v2049)
  t244 = extract<23:16>(v2049)
  t245 = extract<15:8>(v2049)
  t246 = extract<63:56>(v3487)
  t247 = extract<55:48>(v3487)
  t248 = extract<47:40>(v3487)
  t249 = extract<39:32>(v3487)
  t250 = extract<31:24>(v3487)
  t251 = extract<23:16>(v3487)
  t252 = extract<15:8>(v3487)
  t253 = extract<63:56>(v3500)
  t254 = extract<55:48>(v3500)
  t255 = extract<47:40>(v3500)
  t256 = extract<39:32>(v3500)
  t257 = extract<31:24>(v3500)
  t258 = extract<23:16>(v3500)
  t259 = extract<15:8>(v3500)
  t260 = extract<63:56>(v3539)
  t261 = extract<55:48>(v3539)
  t262 = extract<47:40>(v3539)
  t263 = extract<39:32>(v3539)
  t264 = extract<31:24>(v3539)
  t265 = extract<23:16>(v3539)
  t266 = extract<15:8>(v3539)
  t267 = extract<63:56>(v3552)
  t268 = extract<55:48>(v3552)
  t269 = extract<47:40>(v3552)
  t270 = extract<39:32>(v3552)
  t271 = extract<31:24>(v3552)
  t272 = extract<23:16>(v3552)
  t273 = extract<15:8>(v3552)
  t274 = extract<63:56>(v3591)
  t275 = extract<55:48>(v3591)
  t276 = extract<47:40>(v3591)
  t277 = extract<39:32>(v3591)
  t278 = extract<31:24>(v3591)
  t279 = extract<23:16>(v3591)
  t280 = extract<15:8>(v3591)
  t281 = extract<63:56>(v3604)
  t282 = extract<55:48>(v3604)
  t283 = extract<47:40>(v3604)
  t284 = extract<39:32>(v3604)
  t285 = extract<31:24>(v3604)
  t286 = extract<23:16>(v3604)
  t287 = extract<15:8>(v3604)
  t288 = extract<63:56>(v3617)
  t289 = extract<55:48>(v3617)
  t290 = extract<47:40>(v3617)
  t291 = extract<39:32>(v3617)
  t292 = extract<31:24>(v3617)
  t293 = extract<23:16>(v3617)
  t294 = extract<15:8>(v3617)
  t295 = extract<63:56>(v4241)
  t296 = extract<55:48>(v4241)
  t297 = extract<47:40>(v4241)
  t298 = extract<39:32>(v4241)
  t299 = extract<31:24>(v4241)
  t300 = extract<23:16>(v4241)
  t301 = extract<15:8>(v4241)
  t302 = extract<63:56>(v4407)
  t303 = extract<55:48>(v4407)
  t304 = extract<47:40>(v4407)
  t305 = extract<39:32>(v4407)
  t306 = extract<31:24>(v4407)
  t307 = extract<23:16>(v4407)
  t308 = extract<15:8>(v4407)
  t309 = extract<63:56>(v4447)
  t310 = extract<55:48>(v4447)
  t311 = extract<47:40>(v4447)
  t312 = extract<39:32>(v4447)
  t313 = extract<31:24>(v4447)
  t314 = extract<23:16>(v4447)
  t315 = extract<15:8>(v4447)
  t316 = extract<63:56>(v4525)
  t317 = extract<55:48>(v4525)
  t318 = extract<47:40>(v4525)
  t319 = extract<39:32>(v4525)
  t320 = extract<31:24>(v4525)
  t321 = extract<23:16>(v4525)
  t322 = extract<15:8>(v4525)
  t323 = (v5822 - v5829)
  t324 = extract<63:56>(v5906)
  t325 = extract<55:48>(v5906)
  t326 = extract<47:40>(v5906)
  t327 = extract<39:32>(v5906)
  t328 = extract<31:24>(v5906)
  t329 = extract<23:16>(v5906)
  t330 = extract<15:8>(v5906)
  t331 = extract<63:56>(v6730)
  t332 = extract<55:48>(v6730)
  t333 = extract<47:40>(v6730)
  t334 = extract<39:32>(v6730)
  t335 = extract<31:24>(v6730)
  t336 = extract<23:16>(v6730)
  t337 = extract<15:8>(v6730)
  t338 = extract<63:56>(v6692)
  t339 = extract<55:48>(v6692)
  t340 = extract<47:40>(v6692)
  t341 = extract<39:32>(v6692)
  t342 = extract<31:24>(v6692)
  t343 = extract<23:16>(v6692)
  t344 = extract<15:8>(v6692)
  t345 = extract<63:56>(v7188)
  t346 = extract<55:48>(v7188)
  t347 = extract<47:40>(v7188)
  t348 = extract<39:32>(v7188)
  t349 = extract<31:24>(v7188)
  t350 = extract<23:16>(v7188)
  t351 = extract<15:8>(v7188)
  t352 = extract<63:56>(v6936)
  t353 = extract<55:48>(v6936)
  t354 = extract<47:40>(v6936)
  t355 = extract<39:32>(v6936)
  t356 = extract<31:24>(v6936)
  t357 = extract<23:16>(v6936)
  t358 = extract<15:8>(v6936)
  t359 = (0x1 & (((v7115 == 1) ? 0x1 : 0x0) | 0x1))
  t360 = zext<?>(v7263)
  t361 = (v7264 & 0x1)
  t362 = extract<63:56>(v8361)
  t363 = extract<55:48>(v8361)
  t364 = extract<47:40>(v8361)
  t365 = extract<39:32>(v8361)
  t366 = extract<31:24>(v8361)
  t367 = extract<23:16>(v8361)
  t368 = extract<15:8>(v8361)
  t369 = extract<63:56>(v8383)
  t370 = extract<55:48>(v8383)
  t371 = extract<47:40>(v8383)
  t372 = extract<39:32>(v8383)
  t373 = extract<31:24>(v8383)
  t374 = extract<23:16>(v8383)
  t375 = extract<15:8>(v8383)
  t376 = extract<63:56>(v8369)
  t377 = extract<55:48>(v8369)
  t378 = extract<47:40>(v8369)
  t379 = extract<39:32>(v8369)
  t380 = extract<31:24>(v8369)
  t381 = extract<23:16>(v8369)
  t382 = extract<15:8>(v8369)
  t383 = extract<63:56>(v8391)
  t384 = extract<55:48>(v8391)
  t385 = extract<47:40>(v8391)
  t386 = extract<39:32>(v8391)
  t387 = extract<31:24>(v8391)
  t388 = extract<23:16>(v8391)
  t389 = extract<15:8>(v8391)
  t390 = extract<63:56>(v8399)
  t391 = extract<55:48>(v8399)
  t392 = extract<47:40>(v8399)
  t393 = extract<39:32>(v8399)
  t394 = extract<31:24>(v8399)
  t395 = extract<23:16>(v8399)
  t396 = extract<15:8>(v8399)
  t397 = (extract<31:0>(v8591) * 0xbac15e98)
  t398 = (v8598 ^ 0x76e754a9)
  t399 = extract<31:24>(v8603)
  t400 = extract<23:16>(v8603)
  t401 = extract<15:8>(v8603)
  t402 = extract<7:0>(v8603)
  t403 = extract<63:56>(v8664)
  t404 = extract<55:48>(v8664)
  t405 = extract<47:40>(v8664)
  t406 = extract<39:32>(v8664)
  t407 = extract<31:24>(v8664)
  t408 = extract<23:16>(v8664)
  t409 = extract<15:8>(v8664)
  t410 = extract<63:56>(v8701)
  t411 = extract<55:48>(v8701)
  t412 = extract<47:40>(v8701)
  t413 = extract<39:32>(v8701)
  t414 = extract<31:24>(v8701)
  t415 = extract<23:16>(v8701)
  t416 = extract<15:8>(v8701)
  t417 = extract<7:0>(v8883)
  t418 = (0x2 * extract<7:0>(v8883))
  t419 = (0x3 * extract<7:0>(v8883))
  t420 = (0x4 * extract<7:0>(v8883))
  t421 = (0x5 * extract<7:0>(v8883))
  t422 = (0x6 * extract<7:0>(v8883))
  t423 = (0x7 * extract<7:0>(v8883))
  t424 = (0x8 * extract<7:0>(v8883))
  t425 = (0x9 * extract<7:0>(v8883))
  t426 = (0xa * extract<7:0>(v8883))
  t427 = (0xb * extract<7:0>(v8883))
  t428 = (0xc * extract<7:0>(v8883))
  t429 = (0xd * extract<7:0>(v8883))
  t430 = (0xe * extract<7:0>(v8883))
  t431 = (0xf * extract<7:0>(v8883))
  t432 = (0x10 * extract<7:0>(v8883))
  t433 = (0x11 * extract<7:0>(v8883))
  t434 = (0x12 * extract<7:0>(v8883))
  t435 = (0x13 * extract<7:0>(v8883))
  t436 = (0x14 * extract<7:0>(v8883))
  t437 = (0x15 * extract<7:0>(v8883))
  t438 = (0x16 * extract<7:0>(v8883))
  t439 = (0x17 * extract<7:0>(v8883))
  t440 = (0x18 * extract<7:0>(v8883))
  t441 = (0x19 * extract<7:0>(v8883))
  t442 = (0x1a * extract<7:0>(v8883))
  t443 = (0x1b * extract<7:0>(v8883))
  t444 = (0x1c * extract<7:0>(v8883))
  t445 = (0x1d * extract<7:0>(v8883))
  t446 = (0x1e * extract<7:0>(v8883))
  t447 = (0x1f * extract<7:0>(v8883))
  t448 = (0x20 * extract<7:0>(v8883))
  t449 = (0x21 * extract<7:0>(v8883))
  t450 = (0x22 * extract<7:0>(v8883))
  t451 = (0x23 * extract<7:0>(v8883))
  t452 = (0x24 * extract<7:0>(v8883))
  t453 = (0x25 * extract<7:0>(v8883))
  t454 = (0x26 * extract<7:0>(v8883))
  t455 = (0x27 * extract<7:0>(v8883))
  t456 = (0x28 * extract<7:0>(v8883))
  t457 = (0x29 * extract<7:0>(v8883))
  t458 = (0x2a * extract<7:0>(v8883))
  t459 = (0x2b * extract<7:0>(v8883))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140134c92: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14090c3eb: mov rbp, rsp
    rbp = v2770;

    // 0x14090c3f5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14090c40c: mov rcx, rdx
    rcx = v2792;

    // 0x14090c40f: mov rdi, rdx
    rdi = v2792;

    // 0x14090c41f: mov rax, rcx
    rax = v2835;

    // 0x14090c426: or rsi, rax
    rsi = v2800;

    // 0x14090c429: mov rax, rdi
    rax = v2809;

    // 0x14090c42c: mov r8, rdi
    r8 = v2809;

    // 0x14090c454: or rsi, rdi
    rsi = v2910;

    // 0x14090c461: mov rdi, r8
    rdi = v2861;

    // 0x14090c464: xor rdi, rdx
    rdi = v2924;

    // 0x14090c46b: mov rcx, rdi
    rcx = v2935;

    // 0x14090c472: mov rax, rdi
    rax = v2935;

    // 0x14090c489: mov r10, r8
    r10 = v2861;

    // 0x14090c48c: xor r8, rdi
    r8 = v2971;

    // 0x14090c493: mov rcx, r8
    rcx = v2982;

    // 0x14090c49a: mov r9, r8
    r9 = v2982;

    // 0x14090c4d2: mov r8, r10
    r8 = v2973;

    // 0x14090c4d5: xor r8, rdx
    r8 = v3062;

    // 0x14090c4dc: mov rcx, r8
    rcx = v3073;

    // 0x14090c4e3: mov r9, r8
    r9 = v3073;

    // 0x14090c50f: or rcx, rdi
    rcx = v3042;

    // 0x14090c51f: mov r8, r10
    r8 = v2973;

    // 0x14090c522: mov rbx, r10
    rbx = v2973;

    // 0x14090c525: xor r8, rdi
    r8 = v3165;

    // 0x14090c52c: mov rcx, r8
    rcx = v3178;

    // 0x14090c533: mov r9, r8
    r9 = v3178;

    // 0x14090c556: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14090c573: mov rdi, rcx
    rdi = v3261;

    // 0x14090c590: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14090c598: sub rcx, rsi
    rcx = t1;

    // 0x14090c59b: add rdx, rcx
    rdx = t2;

    // 0x14090c59e: imul rdx, rdi
    rdx = v3299;

    // 0x14090c5a2: mov r14, rdi
    r14 = v3268;

    // 0x14090c5a5: add rsi, rdx
    rsi = t3;

    // 0x14090c5da: add rdi, rcx
    rdi = t4;

    // 0x14090c5dd: sub rdi, rdx
    rdi = t5;

    // 0x14090c5ea: add rdx, rdi
    rdx = t6;

    // 0x14090c604: mov r9, rdi
    r9 = v3410;

    // 0x14090c612: mov rdi, rcx
    rdi = v3425;

    // 0x14090c615: sub rdi, rsi
    rdi = t7;

    // 0x14090c618: add rsi, rdx
    rsi = v3313;

    // 0x14090c61b: sub rdi, rdx
    rdi = v3429;

    // 0x14090c637: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x14090c642: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x14090c64e: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x14090c663: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14090c672: mov r15, qword ptr [r12 + 0xe8]
    r15 = v2051;

    // 0x14090c681: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14090c6ab: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x14090c6ba: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14090c6c6: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x14090c6f1: add rsi, rdx
    rsi = v3466;

    // 0x14090c739: mov r10, rdx
    r10 = v3741;

    // 0x14090c746: mov rdi, rbx
    rdi = v3169;

    // 0x14090c749: mov r12, rbx
    r12 = v3169;

    // 0x14090c753: xor rdi, rdx
    rdi = v3751;

    // 0x14090c75a: mov rcx, rdi
    rcx = v3775;

    // 0x14090c761: mov r9, rdi
    r9 = v3775;

    // 0x14090c768: shr r9, cl
    r9 = v3790;

    // 0x14090c76f: imul rsi, r14
    rsi = v3723;

    // 0x14090c79e: mov rsi, r13
    rsi = v3641;

    // 0x14090c7a1: xor rsi, rdx
    rsi = v3866;

    // 0x14090c7a8: mov rcx, rsi
    rcx = v3877;

    // 0x14090c7af: mov rax, rsi
    rax = v3877;

    // 0x14090c7c6: mov rbx, r13
    rbx = v3641;

    // 0x14090c7c9: xor rbx, r9
    rbx = v3913;

    // 0x14090c7d0: mov rcx, rbx
    rcx = v3924;

    // 0x14090c7d7: mov rsi, rbx
    rsi = v3924;

    // 0x14090c7f9: mov r9, r13
    r9 = v3641;

    // 0x14090c7fc: xor r9, rdx
    r9 = v3975;

    // 0x14090c803: mov rcx, r9
    rcx = v3986;

    // 0x14090c80a: mov rbx, r9
    rbx = v3986;

    // 0x14090c811: shr rbx, cl
    rbx = v4001;

    // 0x14090c838: imul rdi, r14
    rdi = v3858;

    // 0x14090c84e: mov r9, r13
    r9 = v3641;

    // 0x14090c851: xor r9, rsi
    r9 = v4071;

    // 0x14090c858: mov rcx, r9
    rcx = v4082;

    // 0x14090c85f: mov rbx, r9
    rbx = v4082;

    // 0x14090c88a: mov r11, rcx
    r11 = v4143;

    // 0x14090c89e: mov rsi, r13
    rsi = v3641;

    // 0x14090c8a1: xor rsi, rdx
    rsi = v4163;

    // 0x14090c8a8: mov rcx, rsi
    rcx = v4174;

    // 0x14090c8af: mov r9, rsi
    r9 = v4174;

    // 0x14090c8dd: imul rsi, r15
    rsi = t8;

    // 0x14090c8eb: mov rax, rsi
    rax = v4241;

    // 0x14090c8ee: xor rax, r9
    rax = t9;

    // 0x14090c8f1: imul rax, r9
    rax = t10;

    // 0x14090c8f5: mov rcx, rax
    rcx = v4256;

    // 0x14090c8f8: shr rcx, 0x3c
    rcx = t11;

    // 0x14090c8fc: mov rdx, rax
    rdx = v4256;

    // 0x14090c8ff: shr rdx, 0x20
    rdx = t12;

    // 0x14090c903: shr rdx, cl
    rdx = t13;

    // 0x14090c906: xor rdx, rax
    rdx = t14;

    // 0x14090c913: mov r15, rsi
    r15 = v4241;

    // 0x14090c916: xor r15, r14
    r15 = t15;

    // 0x14090c919: imul r15, r14
    r15 = t16;

    // 0x14090c91d: mov rcx, r15
    rcx = v4303;

    // 0x14090c920: shr rcx, 0x3c
    rcx = t17;

    // 0x14090c924: mov rax, r15
    rax = v4303;

    // 0x14090c927: shr rax, 0x20
    rax = t18;

    // 0x14090c92b: shr rax, cl
    rax = t19;

    // 0x14090c92e: imul rdx, r9
    rdx = t20;

    // 0x14090c932: xor rax, r15
    rax = t21;

    // 0x14090c935: imul rax, r14
    rax = t22;

    // 0x14090c939: xor rdx, rax
    rdx = t23;

    // 0x14090c946: mov r14, rsi
    r14 = v4241;

    // 0x14090c950: xor r14, r9
    r14 = t24;

    // 0x14090c953: imul r14, r9
    r14 = t25;

    // 0x14090c957: mov rcx, r14
    rcx = v4376;

    // 0x14090c95a: shr rcx, 0x3c
    rcx = t26;

    // 0x14090c95e: mov r15, r14
    r15 = v4376;

    // 0x14090c961: shr r15, 0x20
    r15 = t27;

    // 0x14090c965: shr r15, cl
    r15 = t28;

    // 0x14090c972: xor rcx, rdx
    rcx = t29;

    // 0x14090c975: mov rdx, rcx
    rdx = v4407;

    // 0x14090c97f: xor r15, r14
    r15 = t30;

    // 0x14090c982: imul r15, r9
    r15 = t31;

    // 0x14090c986: xor r15, rax
    r15 = t32;

    // 0x14090c993: xor rcx, r15
    rcx = t33;

    // 0x14090c996: mov rbx, rcx
    rbx = v4447;

    // 0x14090c9aa: xor rsi, r15
    rsi = t34;

    // 0x14090c9ad: imul rsi, r15
    rsi = t35;

    // 0x14090c9b1: mov rcx, rsi
    rcx = v4476;

    // 0x14090c9b4: shr rcx, 0x3c
    rcx = t36;

    // 0x14090c9b8: mov r14, rsi
    r14 = v4476;

    // 0x14090c9bb: shr r14, 0x20
    r14 = t37;

    // 0x14090c9bf: shr r14, cl
    r14 = t38;

    // 0x14090c9c2: xor r14, rsi
    r14 = t39;

    // 0x14090c9c5: imul r14, r15
    r14 = t40;

    // 0x14090c9c9: xor r14, rax
    r14 = t41;

    // 0x14090c9d6: xor rcx, r14
    rcx = t42;

    // 0x14090c9e4: mov rax, rbx
    rax = v4454;

    // 0x14090c9e7: or rax, rdx
    rax = t43;

    // 0x14090c9ed: or rax, rcx
    rax = t44;

    // 0x14090c9f0: setne r11b
    r11 = t45;

    // 0x14090ca0c: mov r9, rax
    r9 = v4574;

    // 0x14090ca0f: mov rsi, rax
    rsi = v4574;

    // 0x14090ca12: xor r9, rdx
    r9 = v4578;

    // 0x14090ca19: mov rcx, r9
    rcx = v4591;

    // 0x14090ca20: mov rax, r9
    rax = v4591;

    // 0x14090ca2a: add r10, rdi
    r10 = v4051;

    // 0x14090ca3e: mov r9, rsi
    r9 = v4582;

    // 0x14090ca41: xor r9, rdi
    r9 = v4639;

    // 0x14090ca48: mov rcx, r9
    rcx = v4650;

    // 0x14090ca4f: mov rdx, r9
    rdx = v4650;

    // 0x14090ca6d: mov r9, rsi
    r9 = v4582;

    // 0x14090ca70: xor r9, rdi
    r9 = v4697;

    // 0x14090ca77: mov rcx, r9
    rcx = v4708;

    // 0x14090ca7e: mov r14, r9
    r14 = v4708;

    // 0x14090cac4: or rdx, rcx
    rdx = v4739;

    // 0x14090cadb: mov r11, rsi
    r11 = v4582;

    // 0x14090cae5: mov r9, rsi
    r9 = v4582;

    // 0x14090cae8: xor r9, rdi
    r9 = v4825;

    // 0x14090caef: mov rcx, r9
    rcx = v4849;

    // 0x14090caf6: mov r14, r9
    r14 = v4849;

    // 0x14090cb2f: mov rbx, rsi
    rbx = v4929;

    // 0x14090cb40: mov rdi, r11
    rdi = v4827;

    // 0x14090cb43: xor rdi, rdx
    rdi = v4949;

    // 0x14090cb4a: mov rcx, rdi
    rcx = v4960;

    // 0x14090cb51: mov rsi, rdi
    rsi = v4960;

    // 0x14090cb6c: mov rax, rsi
    rax = v5000;

    // 0x14090cb72: sub rax, r12
    rax = v5020;

    // 0x14090cb8c: mov rsi, r13
    rsi = v3641;

    // 0x14090cb8f: mov r14, r13
    r14 = v3641;

    // 0x14090cb92: xor r14, r9
    r14 = v5046;

    // 0x14090cb99: mov rcx, r14
    rcx = v5059;

    // 0x14090cba0: mov rdx, r14
    rdx = v5059;

    // 0x14090cbb4: mov rax, rsi
    rax = v5048;

    // 0x14090cbb7: mov r11, rsi
    r11 = v5048;

    // 0x14090cbba: xor rax, r13
    rax = v5088;

    // 0x14090cbc1: mov rcx, rax
    rcx = v5101;

    // 0x14090cbc8: mov rsi, rax
    rsi = v5101;

    // 0x14090cbf0: mov rdi, rax
    rdi = v5161;

    // 0x14090cc04: mov rdx, r11
    rdx = v5092;

    // 0x14090cc07: xor rdx, rax
    rdx = v5181;

    // 0x14090cc0e: mov rcx, rdx
    rcx = v5192;

    // 0x14090cc15: mov r9, rdx
    r9 = v5192;

    // 0x14090cc41: mov rax, rdi
    rax = v5168;

    // 0x14090cc44: or rax, rcx
    rax = v5241;

    // 0x14090cc54: mov r9, r11
    r9 = v5092;

    // 0x14090cc5b: xor r9, rdx
    r9 = v5274;

    // 0x14090cc62: mov rcx, r9
    rcx = v5296;

    // 0x14090cc69: mov r14, r9
    r14 = v5296;

    // 0x14090cca1: mov r8, rcx
    r8 = v5376;

    // 0x14090ccb2: mov rdx, r11
    rdx = v5092;

    // 0x14090ccb5: xor rdx, rax
    rdx = v5396;

    // 0x14090ccbc: mov rcx, rdx
    rcx = v5407;

    // 0x14090ccc3: mov rdi, rdx
    rdi = v5407;

    // 0x14090ccde: mov rax, rdi
    rax = v5447;

    // 0x14090cce4: sub rax, r12
    rax = v5467;

    // 0x14090cce7: sub rax, r15
    rax = v5475;

    // 0x14090cd03: lea rsi, [rax + r10]
    rsi = v4620;

    // 0x14090cd07: add rsi, r13
    rsi = v5518;

    // 0x14090cd14: mov r9, qword ptr [rbp - 0x70]
    r9 = v3604;

    // 0x14090cd18: mov r14, r9
    r14 = v5530;

    // 0x14090cd1b: xor r14, r8
    r14 = t46;

    // 0x14090cd1e: imul r14, r8
    r14 = t47;

    // 0x14090cd22: mov rcx, r14
    rcx = v5541;

    // 0x14090cd25: shr rcx, 0x3c
    rcx = t48;

    // 0x14090cd29: mov rdx, r14
    rdx = v5541;

    // 0x14090cd2c: shr rdx, 0x20
    rdx = t49;

    // 0x14090cd30: shr rdx, cl
    rdx = t50;

    // 0x14090cd40: xor rdx, r14
    rdx = t51;

    // 0x14090cd43: imul rdx, r8
    rdx = t52;

    // 0x14090cd51: mov r14, r9
    r14 = v5530;

    // 0x14090cd54: xor r14, rsi
    r14 = t53;

    // 0x14090cd57: imul r14, rsi
    r14 = t54;

    // 0x14090cd5b: mov rcx, r14
    rcx = v5602;

    // 0x14090cd5e: shr rcx, 0x3c
    rcx = t55;

    // 0x14090cd62: mov r8, r14
    r8 = v5602;

    // 0x14090cd65: shr r8, 0x20
    r8 = t56;

    // 0x14090cd69: shr r8, cl
    r8 = t57;

    // 0x14090cd6c: xor r8, r14
    r8 = t58;

    // 0x14090cd6f: imul r8, rsi
    r8 = t59;

    // 0x14090cd73: xor r8, rdx
    r8 = t60;

    // 0x14090cd80: mov rax, r9
    rax = v5530;

    // 0x14090cd83: xor rax, rsi
    rax = t61;

    // 0x14090cd86: imul rax, rsi
    rax = t62;

    // 0x14090cd8a: mov rcx, rax
    rcx = v5660;

    // 0x14090cd8d: shr rcx, 0x3c
    rcx = t63;

    // 0x14090cd91: mov r14, rax
    r14 = v5660;

    // 0x14090cd94: shr r14, 0x20
    r14 = t64;

    // 0x14090cd98: shr r14, cl
    r14 = t65;

    // 0x14090cda5: xor rcx, r8
    rcx = t66;

    // 0x14090cda8: xor r14, rax
    r14 = t67;

    // 0x14090cdab: imul r14, rsi
    r14 = t68;

    // 0x14090cdaf: xor r14, rdx
    r14 = t69;

    // 0x14090cdbc: xor rax, r14
    rax = t70;

    // 0x14090cdbf: mov r11, qword ptr [rbp - 0x50]
    r11 = v3242;

    // 0x14090cdc6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3410;

    // 0x14090cdd4: or rax, rcx
    rax = t71;

    // 0x14090cdd7: sete al
    rax = t72;

    // 0x14090cde4: mov r8, r9
    r8 = v5530;

    // 0x14090cde7: xor r8, rsi
    r8 = t73;

    // 0x14090cdea: imul r8, rsi
    r8 = t74;

    // 0x14090cdee: mov rcx, r8
    rcx = v5773;

    // 0x14090cdf1: shr rcx, 0x3c
    rcx = t75;

    // 0x14090cdf5: mov r14, r8
    r14 = v5773;

    // 0x14090cdf8: shr r14, 0x20
    r14 = t76;

    // 0x14090cdfc: shr r14, cl
    r14 = t77;

    // 0x14090cdff: xor r14, r8
    r14 = t78;

    // 0x14090ce02: imul r14, rsi
    r14 = t79;

    // 0x14090ce06: mov rcx, rbx
    rcx = v5729;

    // 0x14090ce0b: xor r14, rdx
    r14 = t80;

    // 0x14090ce1e: sete r8b
    r8 = t81;

    // 0x14090ce2f: xor r9, rsi
    r9 = t82;

    // 0x14090ce32: imul r9, rsi
    r9 = t83;

    // 0x14090ce36: mov rcx, r9
    rcx = v5859;

    // 0x14090ce39: shr rcx, 0x3c
    rcx = t84;

    // 0x14090ce3d: mov rbx, r9
    rbx = v5859;

    // 0x14090ce40: shr rbx, 0x20
    rbx = t85;

    // 0x14090ce44: shr rbx, cl
    rbx = t86;

    // 0x14090ce4a: xor rbx, r9
    rbx = t87;

    // 0x14090ce4d: imul rbx, rsi
    rbx = t88;

    // 0x14090ce51: xor rbx, rdx
    rbx = t89;

    // 0x14090ce5b: mov rax, rbx
    rax = v5906;

    // 0x14090ce5e: sub rax, r10
    rax = t90;

    // 0x14090ce61: sub rax, r12
    rax = v5926;

    // 0x14090ce64: sub rax, r15
    rax = v5934;

    // 0x14090ce67: sub rax, r13
    rax = v5942;

    // 0x14090ce6a: sub rax, rdi
    rax = v5950;

    // 0x14090ce77: add rcx, rax
    rcx = t91;

    // 0x14090ce81: add r10, qword ptr [rbp - 0x30]
    r10 = v5976;

    // 0x14090ce85: add r10, r13
    r10 = v5984;

    // 0x14090ce88: add r10, rdi
    r10 = v5992;

    // 0x14090ce9c: add rax, rcx
    rax = v6010;

    // 0x14090cec8: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3552;

    // 0x14090cecc: and r15, rbx
    r15 = t92;

    // 0x14090cecf: mov r12, qword ptr [rbp - 0x68]
    r12 = v5092;

    // 0x14090cf01: mov rcx, r12
    rcx = v6091;

    // 0x14090cf11: mov rsi, r12
    rsi = v6091;

    // 0x14090cf48: mov r10, r12
    r10 = v6091;

    // 0x14090cf4b: mov r14, r12
    r14 = v6091;

    // 0x14090cf91: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3665;

    // 0x14090cf98: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3819;

    // 0x14090cfbb: sub r9, r15
    r9 = t93;

    // 0x14090cfbe: add r9, r14
    r9 = t94;

    // 0x14090cfc1: mov r11, qword ptr [rbp - 0x58]
    r11 = v3311;

    // 0x14090cfc5: imul r9, r11
    r9 = v6448;

    // 0x14090cfc9: add r9, r15
    r9 = t95;

    // 0x14090cfd6: mov rax, qword ptr [rbp - 0x120]
    rax = v3487;

    // 0x14090cfdd: imul rcx, rax
    rcx = t96;

    // 0x14090cfe1: sub rax, r9
    rax = t97;

    // 0x14090cfe4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4143;

    // 0x14090cfeb: mov r12, r13
    r12 = v6486;

    // 0x14090cff2: sub rcx, r9
    rcx = t98;

    // 0x14090cff5: sub rcx, r12
    rcx = v6494;

    // 0x14090cff8: sub rax, r12
    rax = v6478;

    // 0x14090cffb: add r12, r9
    r12 = v6462;

    // 0x14090cffe: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3049;

    // 0x14090d002: or rsi, qword ptr [rbp - 0x148]
    rsi = v3244;

    // 0x14090d009: mov r14, qword ptr [rbp - 0x10]
    r14 = v3136;

    // 0x14090d00d: or r14, rsi
    r14 = v6528;

    // 0x14090d010: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4929;

    // 0x14090d014: mov rsi, rdi
    rsi = v6544;

    // 0x14090d017: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4773;

    // 0x14090d01b: or rsi, rdx
    rsi = v6548;

    // 0x14090d01e: mov r10, qword ptr [rbp - 0x40]
    r10 = v5731;

    // 0x14090d022: mov r9, r10
    r9 = v6557;

    // 0x14090d025: or r9, r11
    r9 = v6456;

    // 0x14090d028: mov r15, r8
    r15 = v5888;

    // 0x14090d032: or r9, r8
    r9 = v6561;

    // 0x14090d035: or r9, rsi
    r9 = v6581;

    // 0x14090d038: or r14, rsi
    r14 = v6550;

    // 0x14090d03f: mov r8, qword ptr [rbp - 0x38]
    r8 = v5376;

    // 0x14090d043: or rsi, r8
    rsi = v6613;

    // 0x14090d04a: sub rax, rcx
    rax = v6510;

    // 0x14090d04d: add r12, rcx
    r12 = v6518;

    // 0x14090d050: mov rcx, r15
    rcx = v6568;

    // 0x14090d053: or rcx, r10
    rcx = v6557;

    // 0x14090d05e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3242;

    // 0x14090d068: mov r10, rbx
    r10 = v6082;

    // 0x14090d06b: shr r10, cl
    r10 = t99;

    // 0x14090d06e: add r12, rax
    r12 = v6634;

    // 0x14090d071: mov rax, qword ptr [rbp - 0x20]
    rax = v3500;

    // 0x14090d075: sub rax, r10
    rax = t100;

    // 0x14090d078: or r9, r13
    r9 = v6588;

    // 0x14090d07b: or r9, r8
    r9 = v6710;

    // 0x14090d07e: mov rbx, r8
    rbx = v6613;

    // 0x14090d081: imul rax, r9
    rax = v6702;

    // 0x14090d085: add rax, r10
    rax = t101;

    // 0x14090d08c: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3169;

    // 0x14090d093: mov r14, qword ptr [rbp - 0x130]
    r14 = v3513;

    // 0x14090d09a: sub r14, r15
    r14 = v6751;

    // 0x14090d09d: imul r14, r9
    r14 = v6753;

    // 0x14090d0ab: mov r10, qword ptr [rbp - 0x118]
    r10 = v3539;

    // 0x14090d0b2: imul rax, r10
    rax = t102;

    // 0x14090d0c0: imul r9, r10
    r9 = t103;

    // 0x14090d0c4: mov r8, qword ptr [rbp - 0x138]
    r8 = v3591;

    // 0x14090d0cb: sub r10, r8
    r10 = t104;

    // 0x14090d0ce: mov rcx, r13
    rcx = v6486;

    // 0x14090d0d1: or rcx, r11
    rcx = v6456;

    // 0x14090d0d4: mov r11, rcx
    r11 = v6791;

    // 0x14090d0d7: imul r11, r10
    r11 = v6781;

    // 0x14090d0db: add r8, r11
    r8 = t105;

    // 0x14090d0de: sub rax, r8
    rax = t106;

    // 0x14090d0e5: add r11, rax
    r11 = v6800;

    // 0x14090d0e8: sub r10, r11
    r10 = t107;

    // 0x14090d0eb: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4241;

    // 0x14090d0f2: sub rdx, r8
    rdx = t108;

    // 0x14090d0f5: sub rdx, rax
    rdx = v6842;

    // 0x14090d0f8: sub r9, r8
    r9 = t109;

    // 0x14090d0fb: sub r9, rax
    r9 = v6858;

    // 0x14090d0fe: add rax, r8
    rax = v6804;

    // 0x14090d105: sub r9, rdx
    r9 = v6866;

    // 0x14090d108: sub r10, rdx
    r10 = v6832;

    // 0x14090d10b: add rax, rdx
    rax = v6874;

    // 0x14090d112: sub r10, r9
    r10 = v6894;

    // 0x14090d115: add rax, r9
    rax = v6902;

    // 0x14090d118: mov r11, qword ptr [rbp - 0x18]
    r11 = v6644;

    // 0x14090d120: add rax, r10
    rax = v6922;

    // 0x14090d123: mov r8, r15
    r8 = v6749;

    // 0x14090d126: add r14, r15
    r14 = v6761;

    // 0x14090d129: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6043;

    // 0x14090d140: imul rcx, r8
    rcx = v6966;

    // 0x14090d144: mov r10, qword ptr [rbp - 0x88]
    r10 = v4582;

    // 0x14090d15f: sub r8, r10
    r8 = v7008;

    // 0x14090d162: add rcx, r10
    rcx = v7004;

    // 0x14090d169: add rcx, r8
    rcx = v7040;

    // 0x14090d16c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3552;

    // 0x14090d170: mov r10, qword ptr [rbp - 0x68]
    r10 = v5092;

    // 0x14090d174: sub rdi, r10
    rdi = v7052;

    // 0x14090d177: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6595;

    // 0x14090d17b: or rsi, r11
    rsi = v6930;

    // 0x14090d17e: or rsi, r13
    rsi = v6486;

    // 0x14090d181: or rsi, rbx
    rsi = v6724;

    // 0x14090d184: mov r15, rbx
    r15 = v6724;

    // 0x14090d18b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4525;

    // 0x14090d192: or rdx, qword ptr [rbp - 0x108]
    rdx = t110;

    // 0x14090d199: add rsi, r10
    rsi = v7054;

    // 0x14090d19c: or rdx, qword ptr [rbp - 0x110]
    rdx = t111;

    // 0x14090d1a3: sete bl
    rbx = t112;

    // 0x14090d1a6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5352;

    // 0x14090d1ad: or rdx, qword ptr [rbp - 0xb8]
    rdx = v5241;

    // 0x14090d1b8: or bl, r9b
    rbx = t113;

    // 0x14090d1bb: or rdx, qword ptr [rbp - 0xc0]
    rdx = v5161;

    // 0x14090d1c2: setne dil
    rdi = t114;

    // 0x14090d1c6: or dil, r9b
    rdi = t115;

    // 0x14090d1c9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4905;

    // 0x14090d1d0: or rdx, qword ptr [rbp - 0xd8]
    rdx = v4805;

    // 0x14090d1d7: mov r8, qword ptr [rbp - 0x60]
    r8 = v2673;

    // 0x14090d1db: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6022;

    // 0x14090d1e6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6730;

    // 0x14090d207: setne al
    rax = t116;

    // 0x14090d20a: or al, r9b
    rax = t117;

    // 0x14090d20d: and al, bl
    rax = t118;

    // 0x14090d213: movzx eax, al
    rax = t119;

    // 0x14090d216: and eax, ecx
    rax = t120;

    // 0x14090d218: or rax, r11
    rax = v7268;

    // 0x14090d225: imul rcx, rax
    rcx = t121;

    // 0x14090d233: add rax, rcx
    rax = t122;

    // 0x14090d24f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3242;

    // 0x14090d260: mov r8, qword ptr [rbp - 0x70]
    r8 = v3604;

    // 0x14090d264: imul r11, r8
    r11 = t123;

    // 0x14090d268: sub r8, rdx
    r8 = t124;

    // 0x14090d275: add r8, rax
    r8 = t125;

    // 0x14090d278: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6595;

    // 0x14090d27c: or rcx, r13
    rcx = v6486;

    // 0x14090d27f: or rcx, r15
    rcx = v7087;

    // 0x14090d286: sub r11, rcx
    r11 = v7328;

    // 0x14090d289: sub r11, rdx
    r11 = t126;

    // 0x14090d28c: add r11, rax
    r11 = t127;

    // 0x14090d2a1: sub r8, r11
    r8 = v7342;

    // 0x14090d2a4: sub r8, rcx
    r8 = v7408;

    // 0x14090d2a7: add rcx, r14
    rcx = v7396;

    // 0x14090d2ae: sub r14, r10
    r14 = v7396;

    // 0x14090d2b1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3311;

    // 0x14090d2b9: add r14, r10
    r14 = v7054;

    // 0x14090d2d3: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3617;

    // 0x14090d2da: imul rdx, rdi
    rdx = t128;

    // 0x14090d2de: sub rdi, r14
    rdi = v7476;

    // 0x14090d2eb: imul r15, rcx
    r15 = v7490;

    // 0x14090d304: mov r9, r13
    r9 = v6486;

    // 0x14090d30b: sub rax, r14
    rax = v7467;

    // 0x14090d30e: sub rax, r9
    rax = v7527;

    // 0x14090d31e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4773;

    // 0x14090d326: sub r15, rcx
    r15 = v7492;

    // 0x14090d33a: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3578;

    // 0x14090d361: add r12, rsi
    r12 = v7581;

    // 0x14090d380: add rbx, rax
    rbx = v7595;

    // 0x14090d388: add r12, rbx
    r12 = v7627;

    // 0x14090d38b: sub rax, rbx
    rax = v7595;

    // 0x14090d38e: add rcx, rax
    rcx = v7639;

    // 0x14090d396: add r12, rcx
    r12 = v7655;

    // 0x14090d399: sub rax, rcx
    rax = v7639;

    // 0x14090d3a1: add rax, r12
    rax = v7659;

    // 0x14090d3a4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x14090d3af: mov rax, qword ptr [rbp - 0x10]
    rax = v7424;

    // 0x14090d3b3: add rax, r11
    rax = v7404;

    // 0x14090d3b6: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5888;

    // 0x14090d3c1: add rax, r8
    rax = v7712;

    // 0x14090d3d5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4582;

    // 0x14090d3dc: mov r8, rsi
    r8 = v7737;

    // 0x14090d3df: xor r8, rax
    r8 = v7735;

    // 0x14090d3e6: mov rcx, r8
    rcx = v7748;

    // 0x14090d3ed: mov r11, r8
    r11 = v7748;

    // 0x14090d404: xor rsi, r8
    rsi = v7784;

    // 0x14090d40b: mov rcx, rsi
    rcx = v7793;

    // 0x14090d412: mov rbx, rsi
    rbx = v7793;

    // 0x14090d445: sub rcx, r14
    rcx = v7855;

    // 0x14090d448: sub rcx, r9
    rcx = v7859;

    // 0x14090d44b: sub rcx, r10
    rcx = v7867;

    // 0x14090d45b: sub rdx, r14
    rdx = v7478;

    // 0x14090d45e: sub rdx, r9
    rdx = v7893;

    // 0x14090d465: sub rdx, r10
    rdx = v7901;

    // 0x14090d46c: sub rdi, rcx
    rdi = v7482;

    // 0x14090d46f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4929;

    // 0x14090d477: add rsi, rax
    rsi = v7931;

    // 0x14090d47a: sub rdx, rax
    rdx = v7911;

    // 0x14090d47d: sub rdi, rax
    rdi = v7921;

    // 0x14090d480: mov r8, qword ptr [rbp - 0x38]
    r8 = v5376;

    // 0x14090d488: add rsi, rdx
    rsi = v7961;

    // 0x14090d48b: sub rdi, rdx
    rdi = v7951;

    // 0x14090d493: add rdi, rsi
    rdi = v7965;

    // 0x14090d496: mov r10, qword ptr [rbp - 0x60]
    r10 = v2673;

    // 0x14090d4b6: mov rsi, rcx
    rsi = v7929;

    // 0x14090d4b9: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5447;

    // 0x14090d4c0: sub rdx, rax
    rdx = v8022;

    // 0x14090d4d4: mov rdi, r8
    rdi = v7959;

    // 0x14090d4d7: add rcx, rax
    rcx = v8016;

    // 0x14090d4e4: sub rax, rcx
    rax = v8056;

    // 0x14090d4e7: mov r9, qword ptr [rbp - 0x40]
    r9 = v5731;

    // 0x14090d4ef: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5906;

    // 0x14090d4f6: sub rdx, rcx
    rdx = v8072;

    // 0x14090d4f9: sub rdx, rax
    rdx = v8074;

    // 0x14090d4fc: mov r8, rdx
    r8 = v8082;

    // 0x14090d509: add rdx, r8
    rdx = t129;

    // 0x14090d50c: add rcx, qword ptr [rbp - 0x90]
    rcx = v3474;

    // 0x14090d513: add rcx, rax
    rcx = v8102;

    // 0x14090d523: mov r8, r12
    r8 = v7710;

    // 0x14090d52a: add rax, rdx
    rax = v8120;

    // 0x14090d534: mov r12, r10
    r12 = v7993;

    // 0x14090d541: imul rax, qword ptr [rbp - 0x58]
    rax = v8155;

    // 0x14090d546: sub r15, r13
    r15 = v7559;

    // 0x14090d55a: sub r15, rcx
    r15 = v8161;

    // 0x14090d56e: sub r15, rdx
    r15 = v8183;

    // 0x14090d582: sub r15, rsi
    r15 = v8205;

    // 0x14090d59d: add rax, qword ptr [rbp - 0x20]
    rax = v8249;

    // 0x14090d5a1: add rax, r13
    rax = v8257;

    // 0x14090d5a4: add rax, rcx
    rax = v8265;

    // 0x14090d5a7: add rax, rdx
    rax = v8273;

    // 0x14090d5aa: add rax, rsi
    rax = v8281;

    // 0x14090d5ad: add rax, rdi
    rax = v8289;

    // 0x14090d5c8: pop rbp
    rbp = v2057;

    // 0x14040827e: mov rsp, r12
    rsp = v8153;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6692;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7188;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6946;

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
    r9 = v6936;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7044;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7102;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7298;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7679;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7716;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7985;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401bf0a0: mov r15d, edx
    r15 = 0x0;

    // 0x1401bf0a3: mov r12, rcx
    r12 = v8349;

    // 0x1401bf0a6: movabs rbx, 0xf9535b3d8c601ced
    rbx = 0xf9535b3d8c601ced;

    // 0x1401bf0b0: movabs r13, 0xd978e6844a3067d2
    r13 = 0xd978e6844a3067d2;

    // 0x1401bf0ce: movabs rsi, 0x6ef42737eb89cd2a
    rsi = 0x6ef42737eb89cd2a;

    // 0x1401bf0e2: mov rdx, rcx
    rdx = v8349;

    // 0x1401bf0e5: imul rdx, rax
    rdx = t130;

    // 0x1401bf0e9: mov rdi, rdx
    rdi = v8549;

    // 0x1401bf0ec: shr rdi, 0x20
    rdi = t131;

    // 0x1401bf0f0: mov rcx, rdx
    rcx = v8549;

    // 0x1401bf0f3: shr rcx, 0x3c
    rcx = t132;

    // 0x1401bf0f7: movabs r11, 0xffffffffffff
    r11 = 0xffffffffffff;

    // 0x1401bf101: shr rdi, cl
    rdi = t133;

    // 0x1401bf104: xor rdi, rdx
    rdi = t134;

    // 0x1401bf107: imul rdi, rax
    rdi = t135;

    // 0x1401bf10b: xor rdi, r12
    rdi = t136;

    // 0x1401bf10e: imul r8d, edi, 0xbac15e98
    r8 = t137;

    // 0x1401bf115: xor r8d, 0x76e754a9
    r8 = t138;

    // 0x1401bf126: imul rcx, rdi
    rcx = t139;

    // 0x1401bf12a: neg rcx
    rcx = t140;

    // 0x1401bf136: mov ebp, r8d
    rbp = t138;

    // 0x1401bf139: lock cmpxchg dword ptr [rdx + rcx], r8d
    rax = v8627;

    // 0x1401bf14f: imul rax, rdi
    rax = t141;

    // 0x1401bf15a: sub rcx, rax
    rcx = t142;

    // 0x1401bf167: imul rdx, rdi
    rdx = t143;

    // 0x1401bf172: neg rdx
    rdx = t144;

    // 0x1401bf180: sub rcx, rax
    rcx = t145;

    // 0x1401bf18a: sub rdx, rax
    rdx = t146;

    // 0x1401bf19a: imul rax, rdi
    rax = t147;

    // 0x1401bf1a5: neg rax
    rax = t148;

    // 0x1401bf1b5: imul rax, rdi
    rax = t149;

    // 0x1401bf1c0: neg rax
    rax = t150;

    // 0x1401bf1d5: imul rax, rdi
    rax = t151;

    // 0x1401bf1e0: neg rax
    rax = t152;

    // 0x1401bf1ea: mov rax, rdi
    rax = v8591;

    // 0x1401bf1ed: imul rax, r13
    rax = t153;

    // 0x1401bf1f8: neg rax
    rax = t154;

    // 0x1401bf1ff: mov rax, rdi
    rax = v8591;

    // 0x1401bf202: imul rax, r9
    rax = t155;

    // 0x1401bf20d: neg rax
    rax = t156;

    // 0x1401bf210: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401bf214: mov rax, rdi
    rax = v8591;

    // 0x1401bf221: imul rax, r8
    rax = t157;

    // 0x1401bf225: mov r8, r12
    r8 = v8533;

    // 0x1401bf232: xor r8, r9
    r8 = t158;

    // 0x1401bf235: xor r8, rax
    r8 = t159;

    // 0x1401bf238: mov r9, rcx
    r9 = v8819;

    // 0x1401bf23b: and r9, r11
    r9 = 0x0;

    // 0x1401bf23e: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401bf242: mov rax, rdi
    rax = v8591;

    // 0x1401bf245: imul rax, r10
    rax = t160;

    // 0x1401bf250: sub r10, rax
    r10 = t161;

    // 0x1401bf253: call r10
    rsp = 0x7fff001feee8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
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
    *(uint8_t*)0x7fff001fee77 = t169;
    *(uint8_t*)0x7fff001fee76 = t170;
    *(uint8_t*)0x7fff001fee75 = t171;
    *(uint8_t*)0x7fff001fee74 = t172;
    *(uint8_t*)0x7fff001fee73 = t173;
    *(uint8_t*)0x7fff001fee72 = t174;
    *(uint8_t*)0x7fff001fee71 = t175;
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
    *(uint8_t*)0x7fff001fee97 = t176;
    *(uint8_t*)0x7fff001fee96 = t177;
    *(uint8_t*)0x7fff001fee95 = t178;
    *(uint8_t*)0x7fff001fee94 = t179;
    *(uint8_t*)0x7fff001fee93 = t180;
    *(uint8_t*)0x7fff001fee92 = t181;
    *(uint8_t*)0x7fff001fee91 = t182;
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
    *(uint8_t*)0x7fff001feecf = t183;
    *(uint8_t*)0x7fff001feece = t184;
    *(uint8_t*)0x7fff001feecd = t185;
    *(uint8_t*)0x7fff001feecc = t186;
    *(uint8_t*)0x7fff001feecb = t187;
    *(uint8_t*)0x7fff001feeca = t188;
    *(uint8_t*)0x7fff001feec9 = t189;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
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
    *(uint8_t*)0x7fff001fef2f = t197;
    *(uint8_t*)0x7fff001fef2e = t198;
    *(uint8_t*)0x7fff001fef2d = t199;
    *(uint8_t*)0x7fff001fef2c = t200;
    *(uint8_t*)0x7fff001fef2b = t201;
    *(uint8_t*)0x7fff001fef2a = t202;
    *(uint8_t*)0x7fff001fef29 = t203;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t204;
    *(uint8_t*)0x7fff001fef3e = t205;
    *(uint8_t*)0x7fff001fef3d = t206;
    *(uint8_t*)0x7fff001fef3c = t207;
    *(uint8_t*)0x7fff001fef3b = t208;
    *(uint8_t*)0x7fff001fef3a = t209;
    *(uint8_t*)0x7fff001fef39 = t210;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t211;
    *(uint8_t*)0x7fff001fef46 = t212;
    *(uint8_t*)0x7fff001fef45 = t213;
    *(uint8_t*)0x7fff001fef44 = t214;
    *(uint8_t*)0x7fff001fef43 = t215;
    *(uint8_t*)0x7fff001fef42 = t216;
    *(uint8_t*)0x7fff001fef41 = t217;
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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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
    *(uint8_t*)0x7fff001fef97 = t225;
    *(uint8_t*)0x7fff001fef96 = t226;
    *(uint8_t*)0x7fff001fef95 = t227;
    *(uint8_t*)0x7fff001fef94 = t228;
    *(uint8_t*)0x7fff001fef93 = t229;
    *(uint8_t*)0x7fff001fef92 = t230;
    *(uint8_t*)0x7fff001fef91 = t231;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t232;
    *(uint8_t*)0x7fff001fef9e = t233;
    *(uint8_t*)0x7fff001fef9d = t234;
    *(uint8_t*)0x7fff001fef9c = t235;
    *(uint8_t*)0x7fff001fef9b = t236;
    *(uint8_t*)0x7fff001fef9a = t237;
    *(uint8_t*)0x7fff001fef99 = t238;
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
    *(uint8_t*)0x7fff001fefb7 = t239;
    *(uint8_t*)0x7fff001fefb6 = t240;
    *(uint8_t*)0x7fff001fefb5 = t241;
    *(uint8_t*)0x7fff001fefb4 = t242;
    *(uint8_t*)0x7fff001fefb3 = t243;
    *(uint8_t*)0x7fff001fefb2 = t244;
    *(uint8_t*)0x7fff001fefb1 = t245;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140407116: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140134ca3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140134cb4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14090c3ea: push rbp
    *(uint8_t*)0x7fff001fee37 = t218;
    *(uint8_t*)0x7fff001fee36 = t219;
    *(uint8_t*)0x7fff001fee35 = t220;
    *(uint8_t*)0x7fff001fee34 = t221;
    *(uint8_t*)0x7fff001fee33 = t222;
    *(uint8_t*)0x7fff001fee32 = t223;
    *(uint8_t*)0x7fff001fee31 = t224;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14090c418: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14090c435: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14090c4c4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3049;

    // 0x14090c509: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3136;

    // 0x14090c553: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14090c562: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3244;

    // 0x14090c5b2: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xbb643c1c563e8c8b;

    // 0x14090c5b5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14090c5c6: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xbb643c1c563e8c8c;

    // 0x14090c5fd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x58966be6768499fe;

    // 0x14090c607: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3410;

    // 0x14090c63b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xd0;
    *(uint8_t*)0x7fff001feda6 = 0x67;
    *(uint8_t*)0x7fff001feda5 = 0x13;
    *(uint8_t*)0x7fff001feda4 = 0xc5;
    *(uint8_t*)0x7fff001feda3 = 0x5d;
    *(uint8_t*)0x7fff001feda2 = 0xd5;
    *(uint8_t*)0x7fff001feda1 = 0x21;
    *(uint64_t*)0x7fff001feda0 = v3474;

    // 0x14090c647: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t246;
    *(uint8_t*)0x7fff001fed16 = t247;
    *(uint8_t*)0x7fff001fed15 = t248;
    *(uint8_t*)0x7fff001fed14 = t249;
    *(uint8_t*)0x7fff001fed13 = t250;
    *(uint8_t*)0x7fff001fed12 = t251;
    *(uint8_t*)0x7fff001fed11 = t252;
    *(uint64_t*)0x7fff001fed10 = v3487;

    // 0x14090c653: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t253;
    *(uint8_t*)0x7fff001fee16 = t254;
    *(uint8_t*)0x7fff001fee15 = t255;
    *(uint8_t*)0x7fff001fee14 = t256;
    *(uint8_t*)0x7fff001fee13 = t257;
    *(uint8_t*)0x7fff001fee12 = t258;
    *(uint8_t*)0x7fff001fee11 = t259;
    *(uint64_t*)0x7fff001fee10 = v3500;

    // 0x14090c65c: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3513;

    // 0x14090c66b: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v3526;

    // 0x14090c67a: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t260;
    *(uint8_t*)0x7fff001fed1e = t261;
    *(uint8_t*)0x7fff001fed1d = t262;
    *(uint8_t*)0x7fff001fed1c = t263;
    *(uint8_t*)0x7fff001fed1b = t264;
    *(uint8_t*)0x7fff001fed1a = t265;
    *(uint8_t*)0x7fff001fed19 = t266;
    *(uint64_t*)0x7fff001fed18 = v3539;

    // 0x14090c689: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t267;
    *(uint8_t*)0x7fff001fedb6 = t268;
    *(uint8_t*)0x7fff001fedb5 = t269;
    *(uint8_t*)0x7fff001fedb4 = t270;
    *(uint8_t*)0x7fff001fedb3 = t271;
    *(uint8_t*)0x7fff001fedb2 = t272;
    *(uint8_t*)0x7fff001fedb1 = t273;
    *(uint64_t*)0x7fff001fedb0 = v3552;

    // 0x14090c695: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3565;

    // 0x14090c6a4: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3578;

    // 0x14090c6b3: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t274;
    *(uint8_t*)0x7fff001fecfe = t275;
    *(uint8_t*)0x7fff001fecfd = t276;
    *(uint8_t*)0x7fff001fecfc = t277;
    *(uint8_t*)0x7fff001fecfb = t278;
    *(uint8_t*)0x7fff001fecfa = t279;
    *(uint8_t*)0x7fff001fecf9 = t280;
    *(uint64_t*)0x7fff001fecf8 = v3591;

    // 0x14090c6c2: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t281;
    *(uint8_t*)0x7fff001fedc6 = t282;
    *(uint8_t*)0x7fff001fedc5 = t283;
    *(uint8_t*)0x7fff001fedc4 = t284;
    *(uint8_t*)0x7fff001fedc3 = t285;
    *(uint8_t*)0x7fff001fedc2 = t286;
    *(uint8_t*)0x7fff001fedc1 = t287;
    *(uint64_t*)0x7fff001fedc0 = v3604;

    // 0x14090c6ce: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t288;
    *(uint8_t*)0x7fff001fecde = t289;
    *(uint8_t*)0x7fff001fecdd = t290;
    *(uint8_t*)0x7fff001fecdc = t291;
    *(uint8_t*)0x7fff001fecdb = t292;
    *(uint8_t*)0x7fff001fecda = t293;
    *(uint8_t*)0x7fff001fecd9 = t294;
    *(uint64_t*)0x7fff001fecd8 = v3617;

    // 0x14090c6d5: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x14090c6f4: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xa3;
    *(uint8_t*)0x7fff001fed3e = 0xdf;
    *(uint8_t*)0x7fff001fed3d = 0x18;
    *(uint8_t*)0x7fff001fed3c = 0x91;
    *(uint8_t*)0x7fff001fed3b = 0x82;
    *(uint8_t*)0x7fff001fed3a = 0xbf;
    *(uint8_t*)0x7fff001fed39 = 0x9;
    *(uint64_t*)0x7fff001fed38 = v3665;

    // 0x14090c705: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x29;
    *(uint8_t*)0x7fff001fede6 = 0x7f;
    *(uint8_t*)0x7fff001fede5 = 0x3c;
    *(uint8_t*)0x7fff001fede4 = 0xe5;
    *(uint8_t*)0x7fff001fede3 = 0x96;
    *(uint8_t*)0x7fff001fede2 = 0xca;
    *(uint8_t*)0x7fff001fede1 = 0xa6;
    *(uint64_t*)0x7fff001fede0 = v3242;

    // 0x14090c74c: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3169;

    // 0x14090c76b: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3311;

    // 0x14090c776: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3819;

    // 0x14090c87d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9460ac4a3c729f18;

    // 0x14090c88d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4143;

    // 0x14090c949: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t295;
    *(uint8_t*)0x7fff001fed46 = t296;
    *(uint8_t*)0x7fff001fed45 = t297;
    *(uint8_t*)0x7fff001fed44 = t298;
    *(uint8_t*)0x7fff001fed43 = t299;
    *(uint8_t*)0x7fff001fed42 = t300;
    *(uint8_t*)0x7fff001fed41 = t301;
    *(uint64_t*)0x7fff001fed40 = v4241;

    // 0x14090c978: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t302;
    *(uint8_t*)0x7fff001fed2e = t303;
    *(uint8_t*)0x7fff001fed2d = t304;
    *(uint8_t*)0x7fff001fed2c = t305;
    *(uint8_t*)0x7fff001fed2b = t306;
    *(uint8_t*)0x7fff001fed2a = t307;
    *(uint8_t*)0x7fff001fed29 = t308;
    *(uint64_t*)0x7fff001fed28 = v4407;

    // 0x14090c999: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t309;
    *(uint8_t*)0x7fff001fed26 = t310;
    *(uint8_t*)0x7fff001fed25 = t311;
    *(uint8_t*)0x7fff001fed24 = t312;
    *(uint8_t*)0x7fff001fed23 = t313;
    *(uint8_t*)0x7fff001fed22 = t314;
    *(uint8_t*)0x7fff001fed21 = t315;
    *(uint64_t*)0x7fff001fed20 = v4447;

    // 0x14090c9d9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t316;
    *(uint8_t*)0x7fff001fed36 = t317;
    *(uint8_t*)0x7fff001fed35 = t318;
    *(uint8_t*)0x7fff001fed34 = t319;
    *(uint8_t*)0x7fff001fed33 = t320;
    *(uint8_t*)0x7fff001fed32 = t321;
    *(uint8_t*)0x7fff001fed31 = t322;
    *(uint64_t*)0x7fff001fed30 = v4525;

    // 0x14090caaf: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4773;

    // 0x14090cac7: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4805;

    // 0x14090cade: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4582;

    // 0x14090cb1a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4905;

    // 0x14090cb32: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4929;

    // 0x14090cb65: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x30;
    *(uint8_t*)0x7fff001fecf6 = 0xfc;
    *(uint8_t*)0x7fff001fecf5 = 0x65;
    *(uint8_t*)0x7fff001fecf4 = 0x53;
    *(uint8_t*)0x7fff001fecf3 = 0x1;
    *(uint8_t*)0x7fff001fecf2 = 0x84;
    *(uint8_t*)0x7fff001fecf1 = 0x5;
    *(uint64_t*)0x7fff001fecf0 = v5000;

    // 0x14090cbf3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5161;

    // 0x14090cc36: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5241;

    // 0x14090cc57: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5092;

    // 0x14090cc8d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5352;

    // 0x14090cca4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5376;

    // 0x14090ccd7: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x96;
    *(uint8_t*)0x7fff001fed0e = 0xf5;
    *(uint8_t*)0x7fff001fed0d = 0x10;
    *(uint8_t*)0x7fff001fed0c = 0xc4;
    *(uint8_t*)0x7fff001fed0b = 0x64;
    *(uint8_t*)0x7fff001fed0a = 0xc3;
    *(uint8_t*)0x7fff001fed09 = 0x34;
    *(uint64_t*)0x7fff001fed08 = v5447;

    // 0x14090ccff: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5505;

    // 0x14090cdcc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5731;

    // 0x14090ce1b: cmp r14, rax
    *(bytes<0>*)<sym> = t323;

    // 0x14090ce54: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t324;
    *(uint8_t*)0x7fff001fed4e = t325;
    *(uint8_t*)0x7fff001fed4d = t326;
    *(uint8_t*)0x7fff001fed4c = t327;
    *(uint8_t*)0x7fff001fed4b = t328;
    *(uint8_t*)0x7fff001fed4a = t329;
    *(uint8_t*)0x7fff001fed49 = t330;
    *(uint64_t*)0x7fff001fed48 = v5906;

    // 0x14090ce9f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x62;
    *(uint8_t*)0x7fff001fee0e = 0x27;
    *(uint8_t*)0x7fff001fee0d = 0x8f;
    *(uint8_t*)0x7fff001fee0c = 0xd9;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0x9b;
    *(uint8_t*)0x7fff001fee09 = 0xcd;
    *(uint64_t*)0x7fff001fee08 = v6022;

    // 0x14090ceb0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xea;
    *(uint8_t*)0x7fff001fed9e = 0xf6;
    *(uint8_t*)0x7fff001fed9d = 0x2e;
    *(uint8_t*)0x7fff001fed9c = 0x7c;
    *(uint8_t*)0x7fff001fed9b = 0x96;
    *(uint8_t*)0x7fff001fed9a = 0x5c;
    *(uint8_t*)0x7fff001fed99 = 0x58;
    *(uint64_t*)0x7fff001fed98 = v6043;

    // 0x14090cec4: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x1;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v6063;

    // 0x14090cf21: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14090cf28: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x26d5d6;

    // 0x14090cf65: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14090cf74: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14090cf80: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x3419567;

    // 0x14090cf9f: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xf0;
    *(uint64_t*)0x7fff001ff008 = v6395;

    // 0x14090d02b: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5888;

    // 0x14090d03b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6595;

    // 0x14090d056: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6644;

    // 0x14090d088: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t331;
    *(uint8_t*)0x7fff001fee16 = t332;
    *(uint8_t*)0x7fff001fee15 = t333;
    *(uint8_t*)0x7fff001fee14 = t334;
    *(uint8_t*)0x7fff001fee13 = t335;
    *(uint8_t*)0x7fff001fee12 = t336;
    *(uint8_t*)0x7fff001fee11 = t337;
    *(uint64_t*)0x7fff001fee10 = v6730;

    // 0x14090d1df: mov qword ptr [r8], rdx
    *(uint8_t*)0x7fff001fee47 = 0x62;
    *(uint8_t*)0x7fff001fee46 = 0x27;
    *(uint8_t*)0x7fff001fee45 = 0x8f;
    *(uint8_t*)0x7fff001fee44 = 0xd9;
    *(uint8_t*)0x7fff001fee43 = 0x7f;
    *(uint8_t*)0x7fff001fee42 = 0x9b;
    *(uint8_t*)0x7fff001fee41 = 0xcd;
    *(uint64_t*)0x7fff001fee40 = v7164;

    // 0x14090d1e2: mov qword ptr [r8 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
    *(uint64_t*)0x7fff001fee48 = v6692;

    // 0x14090d1ea: mov qword ptr [r8 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
    *(uint64_t*)0x7fff001fee70 = v7188;

    // 0x14090d1ee: mov qword ptr [r8 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6946;

    // 0x14090d1f2: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t352;
    *(uint8_t*)0x7fff001fef2e = t353;
    *(uint8_t*)0x7fff001fef2d = t354;
    *(uint8_t*)0x7fff001fef2c = t355;
    *(uint8_t*)0x7fff001fef2b = t356;
    *(uint8_t*)0x7fff001fef2a = t357;
    *(uint8_t*)0x7fff001fef29 = t358;
    *(uint64_t*)0x7fff001fef28 = v6936;

    // 0x14090d1f9: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7044;

    // 0x14090d200: mov qword ptr [r8 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7102;

    // 0x14090d213: movzx eax, al
    *(bytes<0>*)<sym> = t359;
    *(bytes<0>*)<sym> = t360;

    // 0x14090d216: and eax, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x14090d23e: mov qword ptr [r8 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7298;

    // 0x14090d2aa: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7424;

    // 0x14090d300: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7506;

    // 0x14090d3a8: mov qword ptr [rcx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7679;

    // 0x14090d3c4: mov qword ptr [rcx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7716;

    // 0x14090d49a: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7985;

    // 0x14090d52d: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8134;

    // 0x140408281: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x140408286;

    // 0x14040828e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x140408292;

    // 0x1401bf08d: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8385;

    // 0x1401bf08f: push r14
    *(uint8_t*)0x7fff001fefef = t362;
    *(uint8_t*)0x7fff001fefee = t363;
    *(uint8_t*)0x7fff001fefed = t364;
    *(uint8_t*)0x7fff001fefec = t365;
    *(uint8_t*)0x7fff001fefeb = t366;
    *(uint8_t*)0x7fff001fefea = t367;
    *(uint8_t*)0x7fff001fefe9 = t368;
    *(uint64_t*)0x7fff001fefe8 = v8361;

    // 0x1401bf091: push r13
    *(uint8_t*)0x7fff001fefe7 = t369;
    *(uint8_t*)0x7fff001fefe6 = t370;
    *(uint8_t*)0x7fff001fefe5 = t371;
    *(uint8_t*)0x7fff001fefe4 = t372;
    *(uint8_t*)0x7fff001fefe3 = t373;
    *(uint8_t*)0x7fff001fefe2 = t374;
    *(uint8_t*)0x7fff001fefe1 = t375;
    *(uint64_t*)0x7fff001fefe0 = v8383;

    // 0x1401bf093: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8359;

    // 0x1401bf095: push rsi
    *(uint8_t*)0x7fff001fefd7 = t376;
    *(uint8_t*)0x7fff001fefd6 = t377;
    *(uint8_t*)0x7fff001fefd5 = t378;
    *(uint8_t*)0x7fff001fefd4 = t379;
    *(uint8_t*)0x7fff001fefd3 = t380;
    *(uint8_t*)0x7fff001fefd2 = t381;
    *(uint8_t*)0x7fff001fefd1 = t382;
    *(uint64_t*)0x7fff001fefd0 = v8369;

    // 0x1401bf096: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8401;

    // 0x1401bf097: push rbp
    *(uint8_t*)0x7fff001fefc7 = t383;
    *(uint8_t*)0x7fff001fefc6 = t384;
    *(uint8_t*)0x7fff001fefc5 = t385;
    *(uint8_t*)0x7fff001fefc4 = t386;
    *(uint8_t*)0x7fff001fefc3 = t387;
    *(uint8_t*)0x7fff001fefc2 = t388;
    *(uint8_t*)0x7fff001fefc1 = t389;
    *(uint64_t*)0x7fff001fefc0 = v8391;

    // 0x1401bf098: push rbx
    *(uint8_t*)0x7fff001fefbf = t390;
    *(uint8_t*)0x7fff001fefbe = t391;
    *(uint8_t*)0x7fff001fefbd = t392;
    *(uint8_t*)0x7fff001fefbc = t393;
    *(uint8_t*)0x7fff001fefbb = t394;
    *(uint8_t*)0x7fff001fefba = t395;
    *(uint8_t*)0x7fff001fefb9 = t396;
    *(uint64_t*)0x7fff001fefb8 = v8399;

    // 0x1401bf10e: imul r8d, edi, 0xbac15e98
    *(bytes<0>*)<sym> = t397;

    // 0x1401bf115: xor r8d, 0x76e754a9
    *(bytes<0>*)<sym> = t398;

    // 0x1401bf139: lock cmpxchg dword ptr [rdx + rcx], r8d
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = v8603;
    *(bytes<0>*)<sym> = v8627;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = v8627;
    *(uint8_t*)0x21fc6a8d5b5d11eb = t399;
    *(uint8_t*)0x21fc6a8d5b5d11ea = t400;
    *(uint8_t*)0x21fc6a8d5b5d11e9 = t401;
    *(uint8_t*)0x21fc6a8d5b5d11e8 = t402;
    *(uint32_t*)0x21fc6a8d5b5d11e8 = v8603;

    // 0x1401bf175: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x8878125a5619c02b = t403;
    *(uint8_t*)0x8878125a5619c02a = t404;
    *(uint8_t*)0x8878125a5619c029 = t405;
    *(uint8_t*)0x8878125a5619c028 = t406;
    *(uint8_t*)0x8878125a5619c027 = t407;
    *(uint8_t*)0x8878125a5619c026 = t408;
    *(uint8_t*)0x8878125a5619c025 = t409;
    *(uint64_t*)0x8878125a5619c024 = v8664;

    // 0x1401bf18d: mov qword ptr [rdx], rcx
    *(uint8_t*)0xf10379410666d8c3 = t410;
    *(uint8_t*)0xf10379410666d8c2 = t411;
    *(uint8_t*)0xf10379410666d8c1 = t412;
    *(uint8_t*)0xf10379410666d8c0 = t413;
    *(uint8_t*)0xf10379410666d8bf = t414;
    *(uint8_t*)0xf10379410666d8be = t415;
    *(uint8_t*)0xf10379410666d8bd = t416;
    *(uint64_t*)0xf10379410666d8bc = v8701;

    // 0x1401bf1a8: mov dword ptr [rcx + rax], ebp
    *(uint8_t*)0xa08dce267bc9db1d = t399;
    *(uint8_t*)0xa08dce267bc9db1c = t400;
    *(uint8_t*)0xa08dce267bc9db1b = t401;
    *(uint8_t*)0xa08dce267bc9db1a = t402;
    *(uint32_t*)0xa08dce267bc9db1a = v8603;

    // 0x1401bf1c3: mov qword ptr [rcx + rax], 0
    *(uint8_t*)0x9d8e537d1934cff = 0x0;
    *(uint8_t*)0x9d8e537d1934cfe = 0x0;
    *(uint8_t*)0x9d8e537d1934cfd = 0x0;
    *(uint8_t*)0x9d8e537d1934cfc = 0x0;
    *(uint8_t*)0x9d8e537d1934cfb = 0x0;
    *(uint8_t*)0x9d8e537d1934cfa = 0x0;
    *(uint8_t*)0x9d8e537d1934cf9 = 0x0;
    *(uint64_t*)0x9d8e537d1934cf8 = 0x0;

    // 0x1401bf1e3: mov dword ptr [rcx + rax], 0
    *(uint8_t*)0xb965448364221c63 = 0x0;
    *(uint8_t*)0xb965448364221c62 = 0x0;
    *(uint8_t*)0xb965448364221c61 = 0x0;
    *(uint8_t*)0xb965448364221c60 = 0x0;
    *(uint32_t*)0xb965448364221c60 = 0x0;

    // 0x1401bf253: call r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x40;
    *(uint8_t*)0x7fff001feeea = 0x1b;
    *(uint8_t*)0x7fff001feee9 = 0xf2;
    *(uint64_t*)0x7fff001feee8 = 0x1401bf256;

    // 0xdbe8050b5d42371b: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t417;
    *(uint8_t*)0xb2216ab97035a70e = t417;

    // 0xdbe8050b5d42371d: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t418;
    *(uint8_t*)0xb2216ab97035a70e = t418;

    // 0xdbe8050b5d42371f: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t419;
    *(uint8_t*)0xb2216ab97035a70e = t419;

    // 0xdbe8050b5d423721: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t420;
    *(uint8_t*)0xb2216ab97035a70e = t420;

    // 0xdbe8050b5d423723: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t421;
    *(uint8_t*)0xb2216ab97035a70e = t421;

    // 0xdbe8050b5d423725: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t422;
    *(uint8_t*)0xb2216ab97035a70e = t422;

    // 0xdbe8050b5d423727: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t423;
    *(uint8_t*)0xb2216ab97035a70e = t423;

    // 0xdbe8050b5d423729: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t424;
    *(uint8_t*)0xb2216ab97035a70e = t424;

    // 0xdbe8050b5d42372b: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t425;
    *(uint8_t*)0xb2216ab97035a70e = t425;

    // 0xdbe8050b5d42372d: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t426;
    *(uint8_t*)0xb2216ab97035a70e = t426;

    // 0xdbe8050b5d42372f: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t427;
    *(uint8_t*)0xb2216ab97035a70e = t427;

    // 0xdbe8050b5d423731: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t428;
    *(uint8_t*)0xb2216ab97035a70e = t428;

    // 0xdbe8050b5d423733: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t429;
    *(uint8_t*)0xb2216ab97035a70e = t429;

    // 0xdbe8050b5d423735: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t430;
    *(uint8_t*)0xb2216ab97035a70e = t430;

    // 0xdbe8050b5d423737: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t431;
    *(uint8_t*)0xb2216ab97035a70e = t431;

    // 0xdbe8050b5d423739: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t432;
    *(uint8_t*)0xb2216ab97035a70e = t432;

    // 0xdbe8050b5d42373b: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t433;
    *(uint8_t*)0xb2216ab97035a70e = t433;

    // 0xdbe8050b5d42373d: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t434;
    *(uint8_t*)0xb2216ab97035a70e = t434;

    // 0xdbe8050b5d42373f: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t435;
    *(uint8_t*)0xb2216ab97035a70e = t435;

    // 0xdbe8050b5d423741: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t436;
    *(uint8_t*)0xb2216ab97035a70e = t436;

    // 0xdbe8050b5d423743: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t437;
    *(uint8_t*)0xb2216ab97035a70e = t437;

    // 0xdbe8050b5d423745: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t438;
    *(uint8_t*)0xb2216ab97035a70e = t438;

    // 0xdbe8050b5d423747: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t439;
    *(uint8_t*)0xb2216ab97035a70e = t439;

    // 0xdbe8050b5d423749: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t440;
    *(uint8_t*)0xb2216ab97035a70e = t440;

    // 0xdbe8050b5d42374b: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t441;
    *(uint8_t*)0xb2216ab97035a70e = t441;

    // 0xdbe8050b5d42374d: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t442;
    *(uint8_t*)0xb2216ab97035a70e = t442;

    // 0xdbe8050b5d42374f: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t443;
    *(uint8_t*)0xb2216ab97035a70e = t443;

    // 0xdbe8050b5d423751: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t444;
    *(uint8_t*)0xb2216ab97035a70e = t444;

    // 0xdbe8050b5d423753: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t445;
    *(uint8_t*)0xb2216ab97035a70e = t445;

    // 0xdbe8050b5d423755: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t446;
    *(uint8_t*)0xb2216ab97035a70e = t446;

    // 0xdbe8050b5d423757: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t447;
    *(uint8_t*)0xb2216ab97035a70e = t447;

    // 0xdbe8050b5d423759: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t448;
    *(uint8_t*)0xb2216ab97035a70e = t448;

    // 0xdbe8050b5d42375b: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t449;
    *(uint8_t*)0xb2216ab97035a70e = t449;

    // 0xdbe8050b5d42375d: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t450;
    *(uint8_t*)0xb2216ab97035a70e = t450;

    // 0xdbe8050b5d42375f: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t451;
    *(uint8_t*)0xb2216ab97035a70e = t451;

    // 0xdbe8050b5d423761: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t452;
    *(uint8_t*)0xb2216ab97035a70e = t452;

    // 0xdbe8050b5d423763: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t453;
    *(uint8_t*)0xb2216ab97035a70e = t453;

    // 0xdbe8050b5d423765: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t454;
    *(uint8_t*)0xb2216ab97035a70e = t454;

    // 0xdbe8050b5d423767: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t455;
    *(uint8_t*)0xb2216ab97035a70e = t455;

    // 0xdbe8050b5d423769: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t456;
    *(uint8_t*)0xb2216ab97035a70e = t456;

    // 0xdbe8050b5d42376b: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t457;
    *(uint8_t*)0xb2216ab97035a70e = t457;

    // 0xdbe8050b5d42376d: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t458;
    *(uint8_t*)0xb2216ab97035a70e = t458;

    // 0xdbe8050b5d42376f: add byte ptr [rax], al
    *(uint8_t*)0xb2216ab97035a70e = t459;
    *(uint8_t*)0xb2216ab97035a70e = t459;
```
