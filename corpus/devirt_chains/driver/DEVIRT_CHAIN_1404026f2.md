# Devirtualized pseudocode — chain driver_1404026f2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404026f2` |
| seed | `0xa1b5f43fbd62774b` |
| insns_emulated | `3469` |
| expected_insns | `837` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cea7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 781 |
| raw mem_writes | 6269 |
| stmts after lifting | 1994 |
| constant-only writes before fold | 1067 |
| constant-only writes after fold  | 1067 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 503 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cea9
```

## CSE common sub-expressions

```
    t1 = (v2798 + v2057)
    t2 = (v2815 - v2805)
    t3 = (v2825 + v2817)
    t4 = (v2923 + v2805)
    t5 = (v3296 ^ v3294)
    t6 = (v3298 * v3294)
    t7 = (v3309 >> 0x3c)
    t8 = (v3318 >> 0x20)
    t9 = (v3320 >> (zext<64>(extract<7:0>(v3311)) & 0x3f))
   t10 = (v3327 ^ v3305)
   t11 = (v3334 * v3294)
   t12 = (v3347 ^ v3345)
   t13 = (v3349 * v3345)
   t14 = (v3360 >> 0x3c)
   t15 = (v3369 >> 0x20)
   t16 = (v3371 >> (zext<64>(extract<7:0>(v3362)) & 0x3f))
   t17 = (v3378 ^ v3356)
   t18 = (v3385 * v3345)
   t19 = (v3341 ^ v3392)
   t20 = (v3407 ^ v3405)
   t21 = (v3420 * v3405)
   t22 = (v3431 >> 0x3c)
   t23 = (v3440 >> 0x20)
   t24 = (v3442 >> (zext<64>(extract<7:0>(v3433)) & 0x3f))
   t25 = (v3456 ^ v3396)
   t26 = (v3449 ^ v3427)
   t27 = (v3465 * v3405)
   t28 = (v3472 ^ v3403)
   t29 = (v3494 ^ v3476)
   t30 = (v3496 | v3458)
   t31 = (v3292 ^ v3510)
   t32 = (v3512 * v3510)
   t33 = (v3523 >> 0x3c)
   t34 = (v3532 >> 0x20)
   t35 = (v3534 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
   t36 = (v3541 ^ v3519)
   t37 = (v3548 * v3510)
   t38 = (v3555 ^ v3403)
   t39 = (v3566 ^ v3559)
   t40 = (v3568 | v3503)
   t41 = concat(0x0, ((v3596 == 1) ? 0x1 : 0x0))
   t42 = (v4515 ^ v4513)
   t43 = (v4519 * v4513)
   t44 = (v4530 >> 0x3c)
   t45 = (v4539 >> 0x20)
   t46 = (v4541 >> (zext<64>(extract<7:0>(v4532)) & 0x3f))
   t47 = (v4548 ^ v4526)
   t48 = (v4565 * v4513)
   t49 = (v4578 ^ v4576)
   t50 = (v4582 * v4576)
   t51 = (v4593 >> 0x3c)
   t52 = (v4602 >> 0x20)
   t53 = (v4604 >> (zext<64>(extract<7:0>(v4595)) & 0x3f))
   t54 = (v4611 ^ v4589)
   t55 = (v4618 * v4576)
   t56 = (v4625 ^ v4572)
   t57 = (v4638 ^ v4636)
   t58 = (v4640 * v4636)
   t59 = (v4651 >> 0x3c)
   t60 = (v4660 >> 0x20)
   t61 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
   t62 = (v4676 + v4629)
   t63 = (v4669 ^ v4647)
   t64 = (v4686 * v4636)
   t65 = (v4693 ^ v4572)
   t66 = (v4706 ^ v4704)
   t67 = (v4719 * v4704)
   t68 = (v4730 >> 0x3c)
   t69 = (v4739 >> 0x20)
   t70 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t71 = (v4755 ^ v4697)
   t72 = (v4748 ^ v4726)
   t73 = (v4764 * v4704)
   t74 = (v4771 ^ v4572)
   t75 = (v4782 ^ v4775)
   t76 = (v4784 | v4757)
   t77 = concat(0x0, ((v4815 == 1) ? 0x1 : 0x0))
   t78 = (v4821 ^ v4819)
   t79 = (v4823 * v4819)
   t80 = (v4834 >> 0x3c)
   t81 = (v4843 >> 0x20)
   t82 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
   t83 = (v4852 ^ v4830)
   t84 = (v4859 * v4819)
   t85 = (v4866 ^ v4572)
   t86 = concat(0x0, ((v4892 == 1) ? 0x1 : 0x0))
   t87 = (v4969 ^ v4967)
   t88 = (v4971 * v4967)
   t89 = (v4982 >> 0x3c)
   t90 = (v4991 >> 0x20)
   t91 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
   t92 = zext<?>(v5020)
   t93 = (v5000 ^ v4978)
   t94 = (v5028 * v4967)
   t95 = (v5041 ^ v5039)
   t96 = (v5043 * v5039)
   t97 = (v5054 >> 0x3c)
   t98 = (v5063 >> 0x20)
   t99 = (v5065 >> (zext<64>(extract<7:0>(v5056)) & 0x3f))
  t100 = (v5072 ^ v5050)
  t101 = (v5079 * v5039)
  t102 = (v4678 * v5021)
  t103 = (v5118 - v5090)
  t104 = (v5086 ^ v5035)
  t105 = (v5139 ^ v5132)
  t106 = (v5154 ^ v5152)
  t107 = (v5156 * v5152)
  t108 = (v5167 >> 0x3c)
  t109 = (v5176 >> 0x20)
  t110 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
  t111 = (v5185 ^ v5163)
  t112 = (v5192 * v5152)
  t113 = (v5199 ^ v5035)
  t114 = (v5210 ^ v5203)
  t115 = (v5212 | v5141)
  t116 = concat(0x0, ((v5228 == 1) ? 0x1 : 0x0))
  t117 = (v5234 ^ v5232)
  t118 = (v5236 * v5232)
  t119 = (v5247 >> 0x3c)
  t120 = (v5256 >> 0x20)
  t121 = (v5258 >> (zext<64>(extract<7:0>(v5249)) & 0x3f))
  t122 = (v5265 ^ v5243)
  t123 = (v5272 * v5232)
  t124 = (v5279 ^ v5035)
  t125 = concat(0x0, ((v5314 == 1) ? 0x1 : 0x0))
  t126 = (v4933 ^ v5322)
  t127 = (v5324 * v5322)
  t128 = (v5335 >> 0x3c)
  t129 = (v5344 >> 0x20)
  t130 = (v5346 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
  t131 = (v5353 ^ v5331)
  t132 = (v5369 * v5322)
  t133 = (v5376 ^ v5035)
  t134 = (v5406 - v5398)
  t135 = (v5416 + v5408)
  t136 = (v5462 - v5430)
  t137 = (v5632 - v5630)
  t138 = (v5650 - v5648)
  t139 = (v5671 * v5021)
  t140 = (v5688 + v5684)
  t141 = (v5735 * v5652)
  t142 = -(v5648)
  t143 = (v5748 - v5742)
  t144 = (v5805 + v5797)
  t145 = (v5838 + v5830)
  t146 = concat(0x0, (0x1 | ((v5217 == 0) ? 0x1 : 0x0)))
  t147 = concat(0x0, ((v5314 == 0) ? 0x1 : 0x0))
  t148 = concat(0x0, (((v5314 == 0) ? 0x1 : 0x0) | ((v5146 == 0) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((((v5314 == 0) ? 0x1 : 0x0) | ((v5146 == 0) ? 0x1 : 0x0)) | (0x1 | ((v5217 == 0) ? 0x1 : 0x0))))
  t150 = (v5895 - v5430)
  t151 = (v5917 * v5630)
  t152 = zext<?>(v5940)
  t153 = (v5943 * v5630)
  t154 = (v5951 * v5949)
  t155 = (v5968 * v5630)
  t156 = (v5949 * v5630)
  t157 = (v5646 + v5630)
  t158 = (v5630 ^ v5997)
  t159 = (v5999 * v5997)
  t160 = (v6010 >> 0x3c)
  t161 = (v6019 >> 0x20)
  t162 = (v6021 >> (zext<64>(extract<7:0>(v6012)) & 0x3f))
  t163 = (v6035 + v5907)
  t164 = (v6028 ^ v6006)
  t165 = (v6045 * v5997)
  t166 = (v6052 ^ v3403)
  t167 = (v6087 + v6056)
  t168 = (v6056 - v6073)
  t169 = (v6138 - v6075)
  t170 = (v6162 + v6154)
  t171 = (v6075 + v6085)
  t172 = (v6188 + v6180)
  t173 = (v6309 + v6301)
  t174 = (v6342 + v6334)
  t175 = (v6366 + v6358)
  t176 = (v6448 + v5742)
  t177 = (v6452 - v5742)
  t178 = (v5945 * v6491)
  t179 = (v5970 + v6493)
  t180 = (v5974 + v6493)
  t181 = (v5941 * v6513)
  t182 = (v6515 * v6519)
  t183 = (v6527 * v6513)
  t184 = (v6533 * v6513)
  t185 = (v6535 + v6523)
  t186 = (v6513 * v6547)
  t187 = (v6549 + v6523)
  t188 = (v6653 + v5924)
  t189 = (v6710 * v6699)
  t190 = (v6718 + v6708)
  t191 = (v6521 * v6754)
  t192 = (v6756 + v6529)
  t193 = (v6881 + v5380)
  t194 = (v6910 * v5021)
  t195 = (v6912 + v4469)
  t196 = (v6972 + v6964)
  t197 = (v6974 + v6629)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2050)
  t206 = extract<55:48>(v2050)
  t207 = extract<47:40>(v2050)
  t208 = extract<39:32>(v2050)
  t209 = extract<31:24>(v2050)
  t210 = extract<23:16>(v2050)
  t211 = extract<15:8>(v2050)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2403)
  t262 = extract<55:48>(v2403)
  t263 = extract<47:40>(v2403)
  t264 = extract<39:32>(v2403)
  t265 = extract<31:24>(v2403)
  t266 = extract<23:16>(v2403)
  t267 = extract<15:8>(v2403)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v2927)
  t283 = extract<55:48>(v2927)
  t284 = extract<47:40>(v2927)
  t285 = extract<39:32>(v2927)
  t286 = extract<31:24>(v2927)
  t287 = extract<23:16>(v2927)
  t288 = extract<15:8>(v2927)
  t289 = extract<63:56>(v3292)
  t290 = extract<55:48>(v3292)
  t291 = extract<47:40>(v3292)
  t292 = extract<39:32>(v3292)
  t293 = extract<31:24>(v3292)
  t294 = extract<23:16>(v3292)
  t295 = extract<15:8>(v3292)
  t296 = extract<63:56>(v3403)
  t297 = extract<55:48>(v3403)
  t298 = extract<47:40>(v3403)
  t299 = extract<39:32>(v3403)
  t300 = extract<31:24>(v3403)
  t301 = extract<23:16>(v3403)
  t302 = extract<15:8>(v3403)
  t303 = extract<63:56>(v3695)
  t304 = extract<55:48>(v3695)
  t305 = extract<47:40>(v3695)
  t306 = extract<39:32>(v3695)
  t307 = extract<31:24>(v3695)
  t308 = extract<23:16>(v3695)
  t309 = extract<15:8>(v3695)
  t310 = extract<63:56>(v4580)
  t311 = extract<55:48>(v4580)
  t312 = extract<47:40>(v4580)
  t313 = extract<39:32>(v4580)
  t314 = extract<31:24>(v4580)
  t315 = extract<23:16>(v4580)
  t316 = extract<15:8>(v4580)
  t317 = (v4870 - v4877)
  t318 = extract<63:56>(v4907)
  t319 = extract<55:48>(v4907)
  t320 = extract<47:40>(v4907)
  t321 = extract<39:32>(v4907)
  t322 = extract<31:24>(v4907)
  t323 = extract<23:16>(v4907)
  t324 = extract<15:8>(v4907)
  t325 = extract<63:56>(v4920)
  t326 = extract<55:48>(v4920)
  t327 = extract<47:40>(v4920)
  t328 = extract<39:32>(v4920)
  t329 = extract<31:24>(v4920)
  t330 = extract<23:16>(v4920)
  t331 = extract<15:8>(v4920)
  t332 = extract<63:56>(v4935)
  t333 = extract<55:48>(v4935)
  t334 = extract<47:40>(v4935)
  t335 = extract<39:32>(v4935)
  t336 = extract<31:24>(v4935)
  t337 = extract<23:16>(v4935)
  t338 = extract<15:8>(v4935)
  t339 = (extract<31:0>(v4965) & extract<31:0>(v4817))
  t340 = (v5292 - v5299)
  t341 = ((v5314 == 0) ? 0x1 : 0x0)
  t342 = extract<63:56>(v5380)
  t343 = extract<55:48>(v5380)
  t344 = extract<47:40>(v5380)
  t345 = extract<39:32>(v5380)
  t346 = extract<31:24>(v5380)
  t347 = extract<23:16>(v5380)
  t348 = extract<15:8>(v5380)
  t349 = extract<63:56>(v5430)
  t350 = extract<55:48>(v5430)
  t351 = extract<47:40>(v5430)
  t352 = extract<39:32>(v5430)
  t353 = extract<31:24>(v5430)
  t354 = extract<23:16>(v5430)
  t355 = extract<15:8>(v5430)
  t356 = extract<63:56>(v5652)
  t357 = extract<55:48>(v5652)
  t358 = extract<47:40>(v5652)
  t359 = extract<39:32>(v5652)
  t360 = extract<31:24>(v5652)
  t361 = extract<23:16>(v5652)
  t362 = extract<15:8>(v5652)
  t363 = extract<63:56>(v5021)
  t364 = extract<55:48>(v5021)
  t365 = extract<47:40>(v5021)
  t366 = extract<39:32>(v5021)
  t367 = extract<31:24>(v5020)
  t368 = extract<23:16>(v5020)
  t369 = extract<15:8>(v5020)
  t370 = extract<63:56>(v5779)
  t371 = extract<55:48>(v5779)
  t372 = extract<47:40>(v5779)
  t373 = extract<39:32>(v5779)
  t374 = extract<63:56>(v5924)
  t375 = extract<55:48>(v5924)
  t376 = extract<47:40>(v5924)
  t377 = extract<39:32>(v5924)
  t378 = extract<31:24>(v5924)
  t379 = extract<23:16>(v5924)
  t380 = extract<15:8>(v5924)
  t381 = ((((v5314 == 0) ? 0x1 : 0x0) | ((v5146 == 0) ? 0x1 : 0x0)) | (0x1 | ((v5217 == 0) ? 0x1 : 0x0)))
  t382 = zext<?>(v5939)
  t383 = extract<63:56>(v5953)
  t384 = extract<55:48>(v5953)
  t385 = extract<47:40>(v5953)
  t386 = extract<39:32>(v5953)
  t387 = extract<31:24>(v5953)
  t388 = extract<23:16>(v5953)
  t389 = extract<15:8>(v5953)
  t390 = extract<63:56>(v5978)
  t391 = extract<55:48>(v5978)
  t392 = extract<47:40>(v5978)
  t393 = extract<39:32>(v5978)
  t394 = extract<31:24>(v5978)
  t395 = extract<23:16>(v5978)
  t396 = extract<15:8>(v5978)
  t397 = extract<63:56>(v6095)
  t398 = extract<55:48>(v6095)
  t399 = extract<47:40>(v6095)
  t400 = extract<39:32>(v6095)
  t401 = extract<31:24>(v6095)
  t402 = extract<23:16>(v6095)
  t403 = extract<15:8>(v6095)
  t404 = extract<63:56>(v6202)
  t405 = extract<55:48>(v6202)
  t406 = extract<47:40>(v6202)
  t407 = extract<39:32>(v6202)
  t408 = extract<31:24>(v6202)
  t409 = extract<23:16>(v6202)
  t410 = extract<15:8>(v6202)
  t411 = extract<63:56>(v6472)
  t412 = extract<55:48>(v6472)
  t413 = extract<47:40>(v6472)
  t414 = extract<39:32>(v6472)
  t415 = extract<31:24>(v6472)
  t416 = extract<23:16>(v6472)
  t417 = extract<15:8>(v6472)
  t418 = extract<63:56>(v6629)
  t419 = extract<55:48>(v6629)
  t420 = extract<47:40>(v6629)
  t421 = extract<39:32>(v6629)
  t422 = extract<31:24>(v6629)
  t423 = extract<23:16>(v6629)
  t424 = extract<15:8>(v6629)
  t425 = extract<63:56>(v6625)
  t426 = extract<55:48>(v6625)
  t427 = extract<47:40>(v6625)
  t428 = extract<39:32>(v6625)
  t429 = extract<31:24>(v6625)
  t430 = extract<23:16>(v6625)
  t431 = extract<15:8>(v6625)
  t432 = extract<63:56>(v6671)
  t433 = extract<55:48>(v6671)
  t434 = extract<47:40>(v6671)
  t435 = extract<39:32>(v6671)
  t436 = extract<31:24>(v6671)
  t437 = extract<23:16>(v6671)
  t438 = extract<15:8>(v6671)
  t439 = extract<63:56>(v6722)
  t440 = extract<55:48>(v6722)
  t441 = extract<47:40>(v6722)
  t442 = extract<39:32>(v6722)
  t443 = extract<31:24>(v6722)
  t444 = extract<23:16>(v6722)
  t445 = extract<15:8>(v6722)
  t446 = extract<63:56>(v6741)
  t447 = extract<55:48>(v6741)
  t448 = extract<47:40>(v6741)
  t449 = extract<39:32>(v6741)
  t450 = extract<31:24>(v6741)
  t451 = extract<23:16>(v6741)
  t452 = extract<15:8>(v6741)
  t453 = extract<63:56>(v6776)
  t454 = extract<55:48>(v6776)
  t455 = extract<47:40>(v6776)
  t456 = extract<39:32>(v6776)
  t457 = extract<31:24>(v6776)
  t458 = extract<23:16>(v6776)
  t459 = extract<15:8>(v6776)
  t460 = extract<63:56>(v6795)
  t461 = extract<55:48>(v6795)
  t462 = extract<47:40>(v6795)
  t463 = extract<39:32>(v6795)
  t464 = extract<31:24>(v6795)
  t465 = extract<23:16>(v6795)
  t466 = extract<15:8>(v6795)
  t467 = extract<63:56>(v6889)
  t468 = extract<55:48>(v6889)
  t469 = extract<47:40>(v6889)
  t470 = extract<39:32>(v6889)
  t471 = extract<31:24>(v6889)
  t472 = extract<23:16>(v6889)
  t473 = extract<15:8>(v6889)
  t474 = extract<7:0>(v7048)
  t475 = (0x2 * extract<7:0>(v7048))
  t476 = (0x3 * extract<7:0>(v7048))
  t477 = (0x4 * extract<7:0>(v7048))
  t478 = (0x5 * extract<7:0>(v7048))
  t479 = (0x6 * extract<7:0>(v7048))
  t480 = (0x7 * extract<7:0>(v7048))
  t481 = (0x8 * extract<7:0>(v7048))
  t482 = (0x9 * extract<7:0>(v7048))
  t483 = (0xa * extract<7:0>(v7048))
  t484 = (0xb * extract<7:0>(v7048))
  t485 = (0xc * extract<7:0>(v7048))
  t486 = (0xd * extract<7:0>(v7048))
  t487 = (0xe * extract<7:0>(v7048))
  t488 = (0xf * extract<7:0>(v7048))
  t489 = (0x10 * extract<7:0>(v7048))
  t490 = (0x11 * extract<7:0>(v7048))
  t491 = (0x12 * extract<7:0>(v7048))
  t492 = (0x13 * extract<7:0>(v7048))
  t493 = (0x14 * extract<7:0>(v7048))
  t494 = (0x15 * extract<7:0>(v7048))
  t495 = (0x16 * extract<7:0>(v7048))
  t496 = (0x17 * extract<7:0>(v7048))
  t497 = (0x18 * extract<7:0>(v7048))
  t498 = (0x19 * extract<7:0>(v7048))
  t499 = (0x1a * extract<7:0>(v7048))
  t500 = (0x1b * extract<7:0>(v7048))
  t501 = (0x1c * extract<7:0>(v7048))
  t502 = (0x1d * extract<7:0>(v7048))
  t503 = (0x1e * extract<7:0>(v7048))
  t504 = (0x1f * extract<7:0>(v7048))
  t505 = (0x20 * extract<7:0>(v7048))
  t506 = (0x21 * extract<7:0>(v7048))
  t507 = (0x22 * extract<7:0>(v7048))
  t508 = (0x23 * extract<7:0>(v7048))
  t509 = (0x24 * extract<7:0>(v7048))
  t510 = (0x25 * extract<7:0>(v7048))
  t511 = (0x26 * extract<7:0>(v7048))
  t512 = (0x27 * extract<7:0>(v7048))
  t513 = (0x28 * extract<7:0>(v7048))
  t514 = (0x29 * extract<7:0>(v7048))
  t515 = (0x2a * extract<7:0>(v7048))
  t516 = (0x2b * extract<7:0>(v7048))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f36263: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b47e3f: mov rbp, rsp
    rbp = v2770;

    // 0x142b47e49: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142b47e51: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142b47e66: add rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x142b47e75: mov rcx, rsi
    rcx = v2813;

    // 0x142b47e78: sub rcx, rax
    rcx = t2;

    // 0x142b47e85: add rdi, rcx
    rdi = t3;

    // 0x142b47ec8: mov rcx, rdx
    rcx = v2901;

    // 0x142b47ecb: or rcx, r11
    rcx = v2914;

    // 0x142b47ece: imul rcx, rdi
    rcx = v2827;

    // 0x142b47ed2: add rcx, rax
    rcx = t4;

    // 0x142b47ee3: mov rdi, r9
    rdi = v2792;

    // 0x142b47ee6: xor rdi, rax
    rdi = v2946;

    // 0x142b47eed: mov rcx, rdi
    rcx = v2957;

    // 0x142b47ef4: mov rdx, rdi
    rdx = v2957;

    // 0x142b47f0b: mov r8, r9
    r8 = v2792;

    // 0x142b47f0e: mov r10, r9
    r10 = v2792;

    // 0x142b47f11: xor r8, rdi
    r8 = v2993;

    // 0x142b47f18: mov rcx, r8
    rcx = v3006;

    // 0x142b47f1f: mov r9, r8
    r9 = v3006;

    // 0x142b47f26: shr r9, cl
    r9 = v3021;

    // 0x142b47f58: mov r8, r10
    r8 = v2997;

    // 0x142b47f62: xor r8, rax
    r8 = v3086;

    // 0x142b47f69: mov rcx, r8
    rcx = v3108;

    // 0x142b47f70: mov r9, r8
    r9 = v3108;

    // 0x142b47faa: mov r9, r10
    r9 = v2997;

    // 0x142b47fad: xor r9, rax
    r9 = v3195;

    // 0x142b47fb4: mov rcx, r9
    rcx = v3206;

    // 0x142b47fbb: mov r10, r9
    r10 = v3206;

    // 0x142b47fec: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142b47ffe: mov rbx, rdx
    rbx = v3292;

    // 0x142b48001: xor rbx, r10
    rbx = t5;

    // 0x142b48004: imul rbx, r10
    rbx = t6;

    // 0x142b48008: mov rcx, rbx
    rcx = v3305;

    // 0x142b4800b: shr rcx, 0x3c
    rcx = t7;

    // 0x142b4800f: mov rax, rbx
    rax = v3305;

    // 0x142b48012: shr rax, 0x20
    rax = t8;

    // 0x142b48016: shr rax, cl
    rax = t9;

    // 0x142b48019: xor rax, rbx
    rax = t10;

    // 0x142b4801c: imul rax, r10
    rax = t11;

    // 0x142b4802a: mov rbx, rdx
    rbx = v3292;

    // 0x142b4802d: xor rbx, r10
    rbx = t12;

    // 0x142b48030: imul rbx, r10
    rbx = t13;

    // 0x142b48034: mov rcx, rbx
    rcx = v3356;

    // 0x142b48037: shr rcx, 0x3c
    rcx = t14;

    // 0x142b4803b: mov r14, rbx
    r14 = v3356;

    // 0x142b4803e: shr r14, 0x20
    r14 = t15;

    // 0x142b48042: shr r14, cl
    r14 = t16;

    // 0x142b48045: xor r14, rbx
    r14 = t17;

    // 0x142b48048: imul r14, r10
    r14 = t18;

    // 0x142b4804c: xor rax, r14
    rax = t19;

    // 0x142b4804f: mov r15, r14
    r15 = v3392;

    // 0x142b4805c: mov rbx, rdx
    rbx = v3292;

    // 0x142b48063: xor rbx, r10
    rbx = t20;

    // 0x142b48066: imul rbx, r10
    rbx = t21;

    // 0x142b4806a: mov rcx, rbx
    rcx = v3427;

    // 0x142b4806d: shr rcx, 0x3c
    rcx = t22;

    // 0x142b48071: mov r14, rbx
    r14 = v3427;

    // 0x142b48074: shr r14, 0x20
    r14 = t23;

    // 0x142b48078: shr r14, cl
    r14 = t24;

    // 0x142b48085: xor rcx, rax
    rcx = t25;

    // 0x142b48088: xor r14, rbx
    r14 = t26;

    // 0x142b4808b: imul r14, r10
    r14 = t27;

    // 0x142b4808f: xor r14, r15
    r14 = t28;

    // 0x142b480a3: xor rax, r14
    rax = t29;

    // 0x142b480a6: or rax, rcx
    rax = t30;

    // 0x142b480b3: xor rdx, r10
    rdx = t31;

    // 0x142b480b6: imul rdx, r10
    rdx = t32;

    // 0x142b480ba: mov rcx, rdx
    rcx = v3519;

    // 0x142b480bd: shr rcx, 0x3c
    rcx = t33;

    // 0x142b480c1: mov r14, rdx
    r14 = v3519;

    // 0x142b480c4: shr r14, 0x20
    r14 = t34;

    // 0x142b480c8: shr r14, cl
    r14 = t35;

    // 0x142b480cb: xor r14, rdx
    r14 = t36;

    // 0x142b480ce: imul r14, r10
    r14 = t37;

    // 0x142b480d2: xor r14, r15
    r14 = t38;

    // 0x142b480df: xor rcx, r14
    rcx = t39;

    // 0x142b480eb: or rcx, rax
    rcx = t40;

    // 0x142b480ee: sete r10b
    r10 = t41;

    // 0x142b480fc: mov rax, qword ptr [rbp - 0x10]
    rax = v2901;

    // 0x142b48100: or rax, rcx
    rax = v3613;

    // 0x142b4810a: or r8, rdi
    r8 = v3633;

    // 0x142b4811a: or r8, r10
    r8 = v3647;

    // 0x142b48127: imul rax, r8
    rax = v3679;

    // 0x142b48138: imul rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142b4817c: mov rdx, rcx
    rdx = v3761;

    // 0x142b48183: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142b4819e: mov rsi, rcx
    rsi = v3796;

    // 0x142b481b5: sub rdi, rsi
    rdi = v3819;

    // 0x142b481ca: sub rcx, rsi
    rcx = v3796;

    // 0x142b481cd: sub rcx, r8
    rcx = v3849;

    // 0x142b481d7: add r10, rsi
    r10 = v3869;

    // 0x142b481da: add r10, r8
    r10 = v3877;

    // 0x142b481dd: add r10, rcx
    r10 = v3885;

    // 0x142b481e5: mov r11, qword ptr [rbp - 0x90]
    r11 = v2997;

    // 0x142b481ec: mov rax, r11
    rax = v3903;

    // 0x142b481f9: mov r12, r11
    r12 = v3903;

    // 0x142b4820a: mov r15, r14
    r15 = v3941;

    // 0x142b48218: add r15, rbx
    r15 = v3954;

    // 0x142b48222: mov rcx, r8
    rcx = v3966;

    // 0x142b48229: add rcx, r15
    rcx = v3958;

    // 0x142b48239: mov rsi, rcx
    rsi = v3979;

    // 0x142b4829a: mov r12, rsi
    r12 = v3998;

    // 0x142b4835c: mov r12, qword ptr [rbp - 0x40]
    r12 = v2794;

    // 0x142b48363: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2673;

    // 0x142b4836a: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x142b4837e: mov rbx, rdx
    rbx = v4449;

    // 0x142b48388: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x142b48396: mov r8, rcx
    r8 = v4511;

    // 0x142b48399: mov r9, rcx
    r9 = v4511;

    // 0x142b4839c: xor r8, rdi
    r8 = t42;

    // 0x142b4839f: imul r8, rdi
    r8 = t43;

    // 0x142b483a3: mov rcx, r8
    rcx = v4526;

    // 0x142b483a6: shr rcx, 0x3c
    rcx = t44;

    // 0x142b483aa: mov rdx, r8
    rdx = v4526;

    // 0x142b483ad: shr rdx, 0x20
    rdx = t45;

    // 0x142b483b1: shr rdx, cl
    rdx = t46;

    // 0x142b483c1: xor rdx, r8
    rdx = t47;

    // 0x142b483c4: imul rdx, rdi
    rdx = t48;

    // 0x142b483d2: mov rdi, r9
    rdi = v4517;

    // 0x142b483d5: mov r14, r9
    r14 = v4517;

    // 0x142b483d8: xor rdi, rax
    rdi = t49;

    // 0x142b483db: imul rdi, rax
    rdi = t50;

    // 0x142b483df: mov rcx, rdi
    rcx = v4589;

    // 0x142b483e2: shr rcx, 0x3c
    rcx = t51;

    // 0x142b483e6: mov r8, rdi
    r8 = v4589;

    // 0x142b483e9: shr r8, 0x20
    r8 = t52;

    // 0x142b483ed: shr r8, cl
    r8 = t53;

    // 0x142b483f0: xor r8, rdi
    r8 = t54;

    // 0x142b483f3: imul r8, rax
    r8 = t55;

    // 0x142b483f7: xor r8, rdx
    r8 = t56;

    // 0x142b48404: mov r11, r14
    r11 = v4580;

    // 0x142b48407: xor r11, r9
    r11 = t57;

    // 0x142b4840a: imul r11, r9
    r11 = t58;

    // 0x142b4840e: mov rcx, r11
    rcx = v4647;

    // 0x142b48411: shr rcx, 0x3c
    rcx = t59;

    // 0x142b48415: mov rax, r11
    rax = v4647;

    // 0x142b48418: shr rax, 0x20
    rax = t60;

    // 0x142b4841c: shr rax, cl
    rax = t61;

    // 0x142b48429: add rdi, r8
    rdi = t62;

    // 0x142b4842c: xor rax, r11
    rax = t63;

    // 0x142b4842f: imul rax, r9
    rax = t64;

    // 0x142b48433: xor rax, rdx
    rax = t65;

    // 0x142b48440: mov r9, r14
    r9 = v4580;

    // 0x142b4844a: xor r9, r8
    r9 = t66;

    // 0x142b4844d: imul r9, r8
    r9 = t67;

    // 0x142b48451: mov rcx, r9
    rcx = v4726;

    // 0x142b48454: shr rcx, 0x3c
    rcx = t68;

    // 0x142b48458: mov r11, r9
    r11 = v4726;

    // 0x142b4845b: shr r11, 0x20
    r11 = t69;

    // 0x142b4845f: shr r11, cl
    r11 = t70;

    // 0x142b4846c: xor rcx, rax
    rcx = t71;

    // 0x142b4846f: xor r11, r9
    r11 = t72;

    // 0x142b48472: imul r11, r8
    r11 = t73;

    // 0x142b48476: xor r11, rdx
    r11 = t74;

    // 0x142b48483: xor rax, r11
    rax = t75;

    // 0x142b4848b: add rsi, rbx
    rsi = v4498;

    // 0x142b48490: or rax, rcx
    rax = t76;

    // 0x142b48493: sete bl
    rbx = t77;

    // 0x142b484a0: mov r8, r14
    r8 = v4580;

    // 0x142b484a3: xor r8, rax
    r8 = t78;

    // 0x142b484a6: imul r8, rax
    r8 = t79;

    // 0x142b484aa: mov rcx, r8
    rcx = v4830;

    // 0x142b484ad: shr rcx, 0x3c
    rcx = t80;

    // 0x142b484b1: mov r9, r8
    r9 = v4830;

    // 0x142b484b4: shr r9, 0x20
    r9 = t81;

    // 0x142b484b8: shr r9, cl
    r9 = t82;

    // 0x142b484bb: xor r9, r8
    r9 = t83;

    // 0x142b484be: imul r9, rax
    r9 = t84;

    // 0x142b484c2: xor r9, rdx
    r9 = t85;

    // 0x142b484d5: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x142b484e0: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x142b484e8: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x142b484f6: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x142b484fd: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x142b48515: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2927;

    // 0x142b48521: sete r15b
    r15 = t86;

    // 0x142b4852f: mov r9, rdx
    r9 = v4933;

    // 0x142b48532: xor r9, r8
    r9 = t87;

    // 0x142b48535: imul r9, r8
    r9 = t88;

    // 0x142b48539: mov rcx, r9
    rcx = v4978;

    // 0x142b4853c: shr rcx, 0x3c
    rcx = t89;

    // 0x142b48540: mov rax, r9
    rax = v4978;

    // 0x142b48543: shr rax, 0x20
    rax = t90;

    // 0x142b48547: shr rax, cl
    rax = t91;

    // 0x142b48558: and r15d, ebx
    r15 = t92;

    // 0x142b4855b: xor rax, r9
    rax = t93;

    // 0x142b4855e: imul rax, r8
    rax = t94;

    // 0x142b4856c: mov r8, rdx
    r8 = v4933;

    // 0x142b4856f: xor r8, rsi
    r8 = t95;

    // 0x142b48572: imul r8, rsi
    r8 = t96;

    // 0x142b48576: mov rcx, r8
    rcx = v5050;

    // 0x142b48579: shr rcx, 0x3c
    rcx = t97;

    // 0x142b4857d: mov r9, r8
    r9 = v5050;

    // 0x142b48580: shr r9, 0x20
    r9 = t98;

    // 0x142b48584: shr r9, cl
    r9 = t99;

    // 0x142b48587: xor r9, r8
    r9 = t100;

    // 0x142b4858a: imul r9, rsi
    r9 = t101;

    // 0x142b4858e: imul rdi, r15
    rdi = t102;

    // 0x142b48595: mov r14, r12
    r14 = v4458;

    // 0x142b48598: mov r12, qword ptr [rbp - 0x18]
    r12 = v3761;

    // 0x142b485ad: sub rsi, rdi
    rsi = t103;

    // 0x142b485b4: xor r9, rax
    r9 = t104;

    // 0x142b485c1: xor r8, r9
    r8 = t105;

    // 0x142b485d2: mov r10, rdx
    r10 = v4933;

    // 0x142b485d5: xor r10, r9
    r10 = t106;

    // 0x142b485d8: imul r10, r9
    r10 = t107;

    // 0x142b485dc: mov rcx, r10
    rcx = v5163;

    // 0x142b485df: shr rcx, 0x3c
    rcx = t108;

    // 0x142b485e3: mov r11, r10
    r11 = v5163;

    // 0x142b485e6: shr r11, 0x20
    r11 = t109;

    // 0x142b485ea: shr r11, cl
    r11 = t110;

    // 0x142b485ed: xor r11, r10
    r11 = t111;

    // 0x142b485f0: imul r11, r9
    r11 = t112;

    // 0x142b485f4: xor r11, rax
    r11 = t113;

    // 0x142b48601: xor rcx, r11
    rcx = t114;

    // 0x142b48608: or rcx, r8
    rcx = t115;

    // 0x142b4860b: sete bl
    rbx = t116;

    // 0x142b48618: mov r9, rdx
    r9 = v4933;

    // 0x142b4861b: xor r9, r8
    r9 = t117;

    // 0x142b4861e: imul r9, r8
    r9 = t118;

    // 0x142b48622: mov rcx, r9
    rcx = v5243;

    // 0x142b48625: shr rcx, 0x3c
    rcx = t119;

    // 0x142b48629: mov r10, r9
    r10 = v5243;

    // 0x142b4862c: shr r10, 0x20
    r10 = t120;

    // 0x142b48630: shr r10, cl
    r10 = t121;

    // 0x142b48633: xor r10, r9
    r10 = t122;

    // 0x142b48636: imul r10, r8
    r10 = t123;

    // 0x142b4863a: mov r11, r12
    r11 = v5098;

    // 0x142b48640: xor r10, rax
    r10 = t124;

    // 0x142b48652: sete bl
    rbx = t125;

    // 0x142b48663: xor rdx, r8
    rdx = t126;

    // 0x142b48666: imul rdx, r8
    rdx = t127;

    // 0x142b4866a: mov rcx, rdx
    rcx = v5331;

    // 0x142b4866d: shr rcx, 0x3c
    rcx = t128;

    // 0x142b48671: mov r9, rdx
    r9 = v5331;

    // 0x142b48674: shr r9, 0x20
    r9 = t129;

    // 0x142b48678: shr r9, cl
    r9 = t130;

    // 0x142b48681: xor r9, rdx
    r9 = t131;

    // 0x142b48684: imul r9, r8
    r9 = t132;

    // 0x142b48688: xor r9, rax
    r9 = t133;

    // 0x142b48692: add rsi, rdi
    rsi = v5090;

    // 0x142b48695: mov rax, r9
    rax = v5380;

    // 0x142b48698: sub rax, rsi
    rax = t134;

    // 0x142b486a5: add rdi, rax
    rdi = t135;

    // 0x142b486ac: add rdi, rsi
    rdi = v5398;

    // 0x142b486b6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2871;

    // 0x142b486cb: sub rax, rdi
    rax = t136;

    // 0x142b486d6: mov rax, qword ptr [rbp - 0x60]
    rax = v3175;

    // 0x142b486e6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3277;

    // 0x142b486fa: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2997;

    // 0x142b48701: xor rdi, rax
    rdi = v5527;

    // 0x142b48708: mov rcx, rdi
    rcx = v5538;

    // 0x142b4870f: mov r9, rdi
    r9 = v5538;

    // 0x142b48716: shr r9, cl
    r9 = v5553;

    // 0x142b48733: or rcx, qword ptr [rbp - 0x10]
    rcx = v3615;

    // 0x142b48737: mov rax, rsi
    rax = v5509;

    // 0x142b4873a: or rax, qword ptr [rbp - 0x98]
    rax = v3654;

    // 0x142b48741: or rcx, rax
    rcx = v5607;

    // 0x142b48744: mov r11, qword ptr [rbp - 0x78]
    r11 = v3292;

    // 0x142b48748: mov rax, qword ptr [rbp - 0xd0]
    rax = v4935;

    // 0x142b4874f: sub rax, r11
    rax = t137;

    // 0x142b48752: imul rcx, rax
    rcx = v5634;

    // 0x142b48756: mov rsi, rcx
    rsi = v5642;

    // 0x142b48759: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4580;

    // 0x142b48760: mov rax, qword ptr [rbp - 0x30]
    rax = v4907;

    // 0x142b48764: sub rax, r14
    rax = t138;

    // 0x142b4877c: imul r8, r15
    r8 = t139;

    // 0x142b4878a: add rdi, r8
    rdi = t140;

    // 0x142b4878d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5100;

    // 0x142b48799: or rdx, r15
    rdx = v5021;

    // 0x142b4879c: mov r13, rdx
    r13 = v5715;

    // 0x142b487a6: or r13, rbx
    r13 = v5722;

    // 0x142b487a9: imul r13, rax
    r13 = t141;

    // 0x142b487ad: mov rax, qword ptr [rbp - 0x28]
    rax = v4952;

    // 0x142b487b1: sub rax, r14
    rax = t142;

    // 0x142b487b4: sub rax, r13
    rax = t143;

    // 0x142b487bf: or rdx, r10
    rdx = v5715;

    // 0x142b487c6: sub r8, rdi
    r8 = v5684;

    // 0x142b487d3: add rcx, r8
    rcx = t144;

    // 0x142b487de: sub r8, rcx
    r8 = v5797;

    // 0x142b487eb: add rcx, r8
    rcx = t145;

    // 0x142b487fc: or cl, byte ptr [rbp - 0x48]
    rcx = t146;

    // 0x142b487ff: mov al, byte ptr [rbp - 1]
    rax = t147;

    // 0x142b48802: or al, byte ptr [rbp - 0x58]
    rax = t148;

    // 0x142b48805: or al, cl
    rax = t149;

    // 0x142b48807: mov rdi, r9
    rdi = v5578;

    // 0x142b4880a: sub rdi, qword ptr [rbp - 0x18]
    rdi = t150;

    // 0x142b4880e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5472;

    // 0x142b48812: sub rdi, rdx
    rdi = v5897;

    // 0x142b48822: imul rcx, r11
    rcx = t151;

    // 0x142b4882a: movzx r10d, al
    r10 = t152;

    // 0x142b4882e: mov rbx, r10
    rbx = v5941;

    // 0x142b48831: imul rbx, r11
    rbx = t153;

    // 0x142b4883f: mov rax, rbx
    rax = v5945;

    // 0x142b48842: imul rax, r9
    rax = t154;

    // 0x142b48854: imul r12, r11
    r12 = t155;

    // 0x142b48858: imul r9, r11
    r9 = t156;

    // 0x142b4885c: add rsi, r11
    rsi = t157;

    // 0x142b4886d: xor r11, rax
    r11 = t158;

    // 0x142b48870: imul r11, rax
    r11 = t159;

    // 0x142b48874: mov rcx, r11
    rcx = v6006;

    // 0x142b48877: shr rcx, 0x3c
    rcx = t160;

    // 0x142b4887b: mov r15, r11
    r15 = v6006;

    // 0x142b4887e: shr r15, 0x20
    r15 = t161;

    // 0x142b48882: shr r15, cl
    r15 = t162;

    // 0x142b4888f: add rcx, rdi
    rcx = t163;

    // 0x142b48892: xor r15, r11
    r15 = t164;

    // 0x142b48895: imul r15, rax
    r15 = t165;

    // 0x142b48899: xor r15, qword ptr [rbp - 0x88]
    r15 = t166;

    // 0x142b488a0: mov r14, qword ptr [rbp - 0x38]
    r14 = v5509;

    // 0x142b488ac: mov rsi, rdx
    rsi = v5905;

    // 0x142b488af: mov r11, qword ptr [rbp - 0x18]
    r11 = v5430;

    // 0x142b488b3: add rdi, r11
    rdi = v6073;

    // 0x142b488c0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4894;

    // 0x142b488ca: add rax, r15
    rax = t167;

    // 0x142b488d1: sub r15, r11
    r15 = t168;

    // 0x142b488d4: sub r15, rsi
    r15 = v6114;

    // 0x142b488d7: sub r15, rcx
    r15 = v6122;

    // 0x142b488e4: sub rcx, rdi
    rcx = t169;

    // 0x142b488e7: mov rax, qword ptr [rbp - 0xf8]
    rax = v3600;

    // 0x142b488f2: sub r15, rcx
    r15 = v6130;

    // 0x142b488ff: add r11, r15
    r11 = t170;

    // 0x142b48902: add rdi, rdx
    rdi = t171;

    // 0x142b48905: add rdi, rcx
    rdi = v6172;

    // 0x142b48912: add rcx, rdi
    rcx = t172;

    // 0x142b4891d: add rcx, r11
    rcx = v6190;

    // 0x142b48931: mov r11, rdx
    r11 = v6085;

    // 0x142b4893c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5578;

    // 0x142b48943: sub rcx, rdi
    rcx = v6237;

    // 0x142b48957: add rdx, rdi
    rdx = v6233;

    // 0x142b48964: sub rsi, rdx
    rsi = v6269;

    // 0x142b48967: mov rdi, rax
    rdi = v6148;

    // 0x142b4896e: add rdx, r11
    rdx = v6231;

    // 0x142b48971: add rdx, rsi
    rdx = v6285;

    // 0x142b48974: sub r8, qword ptr [rbp - 0x20]
    r8 = v5830;

    // 0x142b48982: add rax, r8
    rax = t173;

    // 0x142b4898d: sub r8, rax
    r8 = v6301;

    // 0x142b4899a: add r15, r8
    r15 = t174;

    // 0x142b489a1: mov rsi, rdi
    rsi = v6279;

    // 0x142b489a4: sub r8, r15
    r8 = v6334;

    // 0x142b489b1: add rdi, r8
    rdi = t175;

    // 0x142b489c1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3654;

    // 0x142b489de: mov rax, qword ptr [rbp - 0x10]
    rax = v6095;

    // 0x142b489f5: or rcx, rsi
    rcx = v6356;

    // 0x142b489f8: mov rax, qword ptr [rbp - 0xa8]
    rax = v4580;

    // 0x142b489ff: lea r11, [rax + r13]
    r11 = t176;

    // 0x142b48a03: mov rax, qword ptr [rbp - 0x30]
    rax = v5652;

    // 0x142b48a07: sub rax, r13
    rax = t177;

    // 0x142b48a0a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5764;

    // 0x142b48a0e: add r11, rsi
    r11 = v6450;

    // 0x142b48a11: sub rax, rsi
    rax = v6454;

    // 0x142b48a22: imul rbx, rax
    rbx = t178;

    // 0x142b48a26: add r12, rbx
    r12 = t179;

    // 0x142b48a29: add r9, rbx
    r9 = t180;

    // 0x142b48a2c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4920;

    // 0x142b48a33: imul r10, rdi
    r10 = t181;

    // 0x142b48a41: mov r8, r10
    r8 = v6515;

    // 0x142b48a44: imul r10, rax
    r10 = t182;

    // 0x142b48a4c: imul r13, rdi
    r13 = t183;

    // 0x142b48a5a: imul rax, rdi
    rax = t184;

    // 0x142b48a5e: add rax, r10
    rax = t185;

    // 0x142b48a6b: imul rdi, rsi
    rdi = t186;

    // 0x142b48a6f: add rdi, r10
    rdi = t187;

    // 0x142b48a72: mov r10, qword ptr [rbp - 0x38]
    r10 = v5509;

    // 0x142b48a7a: sub r9, r12
    r9 = v6505;

    // 0x142b48a81: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5779;

    // 0x142b48a85: or rsi, rcx
    rsi = v6579;

    // 0x142b48a8c: sub rdi, rax
    rdi = v6553;

    // 0x142b48a93: or rcx, r10
    rcx = v6561;

    // 0x142b48a96: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6472;

    // 0x142b48a9e: add rbx, r11
    rbx = v6464;

    // 0x142b48aa1: mov rcx, rbx
    rcx = v6617;

    // 0x142b48aa4: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2673;

    // 0x142b48aab: mov r11, qword ptr [rbp - 0x78]
    r11 = v6202;

    // 0x142b48ab6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5953;

    // 0x142b48aba: add rcx, qword ptr [rbp - 0x58]
    rcx = t188;

    // 0x142b48abe: add rcx, r12
    rcx = v6655;

    // 0x142b48ac1: add r9, rcx
    r9 = v6663;

    // 0x142b48acb: mov rcx, r10
    rcx = v6561;

    // 0x142b48ace: or rcx, qword ptr [rbp - 0xa0]
    rcx = v5362;

    // 0x142b48ad5: or rcx, rsi
    rcx = v6581;

    // 0x142b48ad8: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2997;

    // 0x142b48adf: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4449;

    // 0x142b48ae9: imul rsi, rcx
    rsi = t189;

    // 0x142b48aed: add rsi, r9
    rsi = t190;

    // 0x142b48af7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3695;

    // 0x142b48b0f: imul r8, rcx
    r8 = t191;

    // 0x142b48b13: add r8, r13
    r8 = t192;

    // 0x142b48b16: add r8, rax
    r8 = v6760;

    // 0x142b48b19: add rdi, r8
    rdi = v6768;

    // 0x142b48b23: mov rax, qword ptr [rbp - 0x80]
    rax = v5978;

    // 0x142b48b3b: add rax, r14
    rax = v6810;

    // 0x142b48b4f: add rax, qword ptr [rbp - 0x48]
    rax = v6837;

    // 0x142b48b64: add rax, qword ptr [rbp - 0x10]
    rax = v6858;

    // 0x142b48b80: add rax, qword ptr [rbp - 0xd8]
    rax = t193;

    // 0x142b48b8e: mov r12, rbx
    r12 = v6627;

    // 0x142b48b9b: imul rax, qword ptr [rbp - 0xc8]
    rax = t194;

    // 0x142b48ba3: add rax, qword ptr [rbp - 0xf0]
    rax = t195;

    // 0x142b48baa: add rax, qword ptr [rbp - 0x70]
    rax = v6916;

    // 0x142b48bae: add rax, qword ptr [rbp - 0x68]
    rax = v6924;

    // 0x142b48bb2: add rax, qword ptr [rbp - 0x20]
    rax = v6932;

    // 0x142b48bb6: add rax, qword ptr [rbp - 0x18]
    rax = v6940;

    // 0x142b48bba: add rax, r15
    rax = v6948;

    // 0x142b48bbd: add rax, qword ptr [rbp - 0x88]
    rax = v6956;

    // 0x142b48bce: add rcx, rax
    rcx = t196;

    // 0x142b48bd1: add rcx, r11
    rcx = t197;

    // 0x142b48bdb: pop rbp
    rbp = v2057;

    // 0x140490efa: mov rsp, r12
    rsp = v6908;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6625;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v6671;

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
    rax = v6722;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6741;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6776;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6795;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140490f0a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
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
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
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
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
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
    *(uint8_t*)0x7fff001feecf = t219;
    *(uint8_t*)0x7fff001feece = t220;
    *(uint8_t*)0x7fff001feecd = t221;
    *(uint8_t*)0x7fff001feecc = t222;
    *(uint8_t*)0x7fff001feecb = t223;
    *(uint8_t*)0x7fff001feeca = t224;
    *(uint8_t*)0x7fff001feec9 = t225;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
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
    *(uint8_t*)0x7fff001fef2f = t233;
    *(uint8_t*)0x7fff001fef2e = t234;
    *(uint8_t*)0x7fff001fef2d = t235;
    *(uint8_t*)0x7fff001fef2c = t236;
    *(uint8_t*)0x7fff001fef2b = t237;
    *(uint8_t*)0x7fff001fef2a = t238;
    *(uint8_t*)0x7fff001fef29 = t239;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t240;
    *(uint8_t*)0x7fff001fef3e = t241;
    *(uint8_t*)0x7fff001fef3d = t242;
    *(uint8_t*)0x7fff001fef3c = t243;
    *(uint8_t*)0x7fff001fef3b = t244;
    *(uint8_t*)0x7fff001fef3a = t245;
    *(uint8_t*)0x7fff001fef39 = t246;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t247;
    *(uint8_t*)0x7fff001fef46 = t248;
    *(uint8_t*)0x7fff001fef45 = t249;
    *(uint8_t*)0x7fff001fef44 = t250;
    *(uint8_t*)0x7fff001fef43 = t251;
    *(uint8_t*)0x7fff001fef42 = t252;
    *(uint8_t*)0x7fff001fef41 = t253;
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
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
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
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t268;
    *(uint8_t*)0x7fff001fef9e = t269;
    *(uint8_t*)0x7fff001fef9d = t270;
    *(uint8_t*)0x7fff001fef9c = t271;
    *(uint8_t*)0x7fff001fef9b = t272;
    *(uint8_t*)0x7fff001fef9a = t273;
    *(uint8_t*)0x7fff001fef99 = t274;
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
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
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

    // 0x140402709: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f36274: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f36285: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b47e3e: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b47e95: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x75e43316a7ea55be;

    // 0x142b47ea8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xad4b635acea01368;

    // 0x142b47eae: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2871;

    // 0x142b47ebe: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xad4b635acea01367;

    // 0x142b47ec4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2901;

    // 0x142b47ed5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t282;
    *(uint8_t*)0x7fff001fee0e = t283;
    *(uint8_t*)0x7fff001fee0d = t284;
    *(uint8_t*)0x7fff001fee0c = t285;
    *(uint8_t*)0x7fff001fee0b = t286;
    *(uint8_t*)0x7fff001fee0a = t287;
    *(uint8_t*)0x7fff001fee09 = t288;
    *(uint64_t*)0x7fff001fee08 = v2927;

    // 0x142b47f46: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3066;

    // 0x142b47f5b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2997;

    // 0x142b47f84: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3035;

    // 0x142b47f98: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3175;

    // 0x142b47fde: cmp r10, rax
    *(bytes<0>*)<sym> = 0x96152ea42466b092;

    // 0x142b47fe4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3277;

    // 0x142b4805f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t289;
    *(uint8_t*)0x7fff001fedbe = t290;
    *(uint8_t*)0x7fff001fedbd = t291;
    *(uint8_t*)0x7fff001fedbc = t292;
    *(uint8_t*)0x7fff001fedbb = t293;
    *(uint8_t*)0x7fff001fedba = t294;
    *(uint8_t*)0x7fff001fedb9 = t295;
    *(uint64_t*)0x7fff001fedb8 = v3292;

    // 0x142b48092: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t296;
    *(uint8_t*)0x7fff001fedae = t297;
    *(uint8_t*)0x7fff001fedad = t298;
    *(uint8_t*)0x7fff001fedac = t299;
    *(uint8_t*)0x7fff001fedab = t300;
    *(uint8_t*)0x7fff001fedaa = t301;
    *(uint8_t*)0x7fff001feda9 = t302;
    *(uint64_t*)0x7fff001feda8 = v3403;

    // 0x142b480f5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3600;

    // 0x142b48103: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3615;

    // 0x142b48113: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3654;

    // 0x142b48141: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t303;
    *(uint8_t*)0x7fff001fed36 = t304;
    *(uint8_t*)0x7fff001fed35 = t305;
    *(uint8_t*)0x7fff001fed34 = t306;
    *(uint8_t*)0x7fff001fed33 = t307;
    *(uint8_t*)0x7fff001fed32 = t308;
    *(uint8_t*)0x7fff001fed31 = t309;
    *(uint64_t*)0x7fff001fed30 = v3695;

    // 0x142b4815f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfbdead850700b14d;

    // 0x142b48172: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfbdead850700b14e;

    // 0x142b48175: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x142b4817f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3761;

    // 0x142b481f2: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x142b4826b: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b482a4: cmp rbx, r15
    *(bytes<0>*)<sym> = v3954;

    // 0x142b482ab: cmp rsi, r15
    *(bytes<0>*)<sym> = v3998;

    // 0x142b482c0: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b48300: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b4830c: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b48313: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b4831e: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b48371: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v4469;

    // 0x142b48381: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xb4;
    *(uint8_t*)0x7fff001fed4e = 0x73;
    *(uint8_t*)0x7fff001fed4d = 0xee;
    *(uint8_t*)0x7fff001fed4c = 0x7a;
    *(uint8_t*)0x7fff001fed4b = 0xc7;
    *(uint8_t*)0x7fff001fed4a = 0xc8;
    *(uint8_t*)0x7fff001fed49 = 0xba;
    *(uint64_t*)0x7fff001fed48 = v4449;

    // 0x142b48443: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t310;
    *(uint8_t*)0x7fff001fed8e = t311;
    *(uint8_t*)0x7fff001fed8d = t312;
    *(uint8_t*)0x7fff001fed8c = t313;
    *(uint8_t*)0x7fff001fed8b = t314;
    *(uint8_t*)0x7fff001fed8a = t315;
    *(uint8_t*)0x7fff001fed89 = t316;
    *(uint64_t*)0x7fff001fed88 = v4580;

    // 0x142b484d2: cmp r9, rax
    *(bytes<0>*)<sym> = t317;

    // 0x142b484d9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe7;
    *(uint8_t*)0x7fff001fed86 = 0xb4;
    *(uint8_t*)0x7fff001fed85 = 0xba;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0x3;
    *(uint8_t*)0x7fff001fed82 = 0x9;
    *(uint8_t*)0x7fff001fed81 = 0x70;
    *(uint64_t*)0x7fff001fed80 = v4894;

    // 0x142b484e4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t318;
    *(uint8_t*)0x7fff001fee06 = t319;
    *(uint8_t*)0x7fff001fee05 = t320;
    *(uint8_t*)0x7fff001fee04 = t321;
    *(uint8_t*)0x7fff001fee03 = t322;
    *(uint8_t*)0x7fff001fee02 = t323;
    *(uint8_t*)0x7fff001fee01 = t324;
    *(uint64_t*)0x7fff001fee00 = v4907;

    // 0x142b484ef: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t325;
    *(uint8_t*)0x7fff001fed56 = t326;
    *(uint8_t*)0x7fff001fed55 = t327;
    *(uint8_t*)0x7fff001fed54 = t328;
    *(uint8_t*)0x7fff001fed53 = t329;
    *(uint8_t*)0x7fff001fed52 = t330;
    *(uint8_t*)0x7fff001fed51 = t331;
    *(uint64_t*)0x7fff001fed50 = v4920;

    // 0x142b48504: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t332;
    *(uint8_t*)0x7fff001fed66 = t333;
    *(uint8_t*)0x7fff001fed65 = t334;
    *(uint8_t*)0x7fff001fed64 = t335;
    *(uint8_t*)0x7fff001fed63 = t336;
    *(uint8_t*)0x7fff001fed62 = t337;
    *(uint8_t*)0x7fff001fed61 = t338;
    *(uint64_t*)0x7fff001fed60 = v4935;

    // 0x142b4851d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4952;

    // 0x142b48554: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4795;

    // 0x142b48558: and r15d, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x142b4859f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5100;

    // 0x142b4864f: cmp r10, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x142b48655: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t341;
    *(uint8_t*)0x7fff001fee2f = t341;

    // 0x142b4868b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t342;
    *(uint8_t*)0x7fff001fed5e = t343;
    *(uint8_t*)0x7fff001fed5d = t344;
    *(uint8_t*)0x7fff001fed5c = t345;
    *(uint8_t*)0x7fff001fed5b = t346;
    *(uint8_t*)0x7fff001fed5a = t347;
    *(uint8_t*)0x7fff001fed59 = t348;
    *(uint64_t*)0x7fff001fed58 = v5380;

    // 0x142b486af: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t349;
    *(uint8_t*)0x7fff001fee1e = t350;
    *(uint8_t*)0x7fff001fee1d = t351;
    *(uint8_t*)0x7fff001fee1c = t352;
    *(uint8_t*)0x7fff001fee1b = t353;
    *(uint8_t*)0x7fff001fee1a = t354;
    *(uint8_t*)0x7fff001fee19 = t355;
    *(uint64_t*)0x7fff001fee18 = v5430;

    // 0x142b486d2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5472;

    // 0x142b486ec: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5509;

    // 0x142b48724: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xda;
    *(uint8_t*)0x7fff001fed76 = 0xbe;
    *(uint8_t*)0x7fff001fed75 = 0x2e;
    *(uint8_t*)0x7fff001fed74 = 0x7f;
    *(uint8_t*)0x7fff001fed73 = 0xa2;
    *(uint8_t*)0x7fff001fed72 = 0xe6;
    *(uint8_t*)0x7fff001fed71 = 0x8c;
    *(uint64_t*)0x7fff001fed70 = v5578;

    // 0x142b48767: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t356;
    *(uint8_t*)0x7fff001fee06 = t357;
    *(uint8_t*)0x7fff001fee05 = t358;
    *(uint8_t*)0x7fff001fee04 = t359;
    *(uint8_t*)0x7fff001fee03 = t360;
    *(uint8_t*)0x7fff001fee02 = t361;
    *(uint8_t*)0x7fff001fee01 = t362;
    *(uint64_t*)0x7fff001fee00 = v5652;

    // 0x142b48775: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t363;
    *(uint8_t*)0x7fff001fed6e = t364;
    *(uint8_t*)0x7fff001fed6d = t365;
    *(uint8_t*)0x7fff001fed6c = t366;
    *(uint8_t*)0x7fff001fed6b = t367;
    *(uint8_t*)0x7fff001fed6a = t368;
    *(uint8_t*)0x7fff001fed69 = t369;
    *(uint64_t*)0x7fff001fed68 = v5021;

    // 0x142b48795: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5700;

    // 0x142b4879f: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5362;

    // 0x142b487bb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5764;

    // 0x142b487c2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t370;
    *(uint8_t*)0x7fff001fedd6 = t371;
    *(uint8_t*)0x7fff001fedd5 = t372;
    *(uint8_t*)0x7fff001fedd4 = t373;
    *(uint8_t*)0x7fff001fedd3 = t367;
    *(uint8_t*)0x7fff001fedd2 = t368;
    *(uint8_t*)0x7fff001fedd1 = t369;
    *(uint64_t*)0x7fff001fedd0 = v5779;

    // 0x142b487da: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5815;

    // 0x142b487f2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5848;

    // 0x142b48826: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t374;
    *(uint8_t*)0x7fff001fedde = t375;
    *(uint8_t*)0x7fff001feddd = t376;
    *(uint8_t*)0x7fff001feddc = t377;
    *(uint8_t*)0x7fff001feddb = t378;
    *(uint8_t*)0x7fff001fedda = t379;
    *(uint8_t*)0x7fff001fedd9 = t380;
    *(uint64_t*)0x7fff001fedd8 = v5924;

    // 0x142b4882a: movzx r10d, al
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x142b48846: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t383;
    *(uint8_t*)0x7fff001fede6 = t384;
    *(uint8_t*)0x7fff001fede5 = t385;
    *(uint8_t*)0x7fff001fede4 = t386;
    *(uint8_t*)0x7fff001fede3 = t387;
    *(uint8_t*)0x7fff001fede2 = t388;
    *(uint8_t*)0x7fff001fede1 = t389;
    *(uint64_t*)0x7fff001fede0 = v5953;

    // 0x142b4885f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t390;
    *(uint8_t*)0x7fff001fedb6 = t391;
    *(uint8_t*)0x7fff001fedb5 = t392;
    *(uint8_t*)0x7fff001fedb4 = t393;
    *(uint8_t*)0x7fff001fedb3 = t394;
    *(uint8_t*)0x7fff001fedb2 = t395;
    *(uint8_t*)0x7fff001fedb1 = t396;
    *(uint64_t*)0x7fff001fedb0 = v5978;

    // 0x142b488cd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
    *(uint64_t*)0x7fff001fee20 = v6095;

    // 0x142b48920: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t404;
    *(uint8_t*)0x7fff001fedbe = t405;
    *(uint8_t*)0x7fff001fedbd = t406;
    *(uint8_t*)0x7fff001fedbc = t407;
    *(uint8_t*)0x7fff001fedbb = t408;
    *(uint8_t*)0x7fff001fedba = t409;
    *(uint8_t*)0x7fff001fedb9 = t410;
    *(uint64_t*)0x7fff001fedb8 = v6202;

    // 0x142b48989: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6319;

    // 0x142b489da: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6394;

    // 0x142b489e6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6411;

    // 0x142b489ee: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6426;

    // 0x142b48a14: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t411;
    *(uint8_t*)0x7fff001fee06 = t412;
    *(uint8_t*)0x7fff001fee05 = t413;
    *(uint8_t*)0x7fff001fee04 = t414;
    *(uint8_t*)0x7fff001fee03 = t415;
    *(uint8_t*)0x7fff001fee02 = t416;
    *(uint8_t*)0x7fff001fee01 = t417;
    *(uint64_t*)0x7fff001fee00 = v6472;

    // 0x142b48aaf: mov qword ptr [rbx], r11
    *(uint8_t*)0x7fff001fee47 = t418;
    *(uint8_t*)0x7fff001fee46 = t419;
    *(uint8_t*)0x7fff001fee45 = t420;
    *(uint8_t*)0x7fff001fee44 = t421;
    *(uint8_t*)0x7fff001fee43 = t422;
    *(uint8_t*)0x7fff001fee42 = t423;
    *(uint8_t*)0x7fff001fee41 = t424;
    *(uint64_t*)0x7fff001fee40 = v6629;

    // 0x142b48ab2: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
    *(uint64_t*)0x7fff001fee48 = v6625;

    // 0x142b48ac4: mov qword ptr [rbx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t432;
    *(uint8_t*)0x7fff001feece = t433;
    *(uint8_t*)0x7fff001feecd = t434;
    *(uint8_t*)0x7fff001feecc = t435;
    *(uint8_t*)0x7fff001feecb = t436;
    *(uint8_t*)0x7fff001feeca = t437;
    *(uint8_t*)0x7fff001feec9 = t438;
    *(uint64_t*)0x7fff001feec8 = v6671;

    // 0x142b48af0: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t439;
    *(uint8_t*)0x7fff001fef36 = t440;
    *(uint8_t*)0x7fff001fef35 = t441;
    *(uint8_t*)0x7fff001fef34 = t442;
    *(uint8_t*)0x7fff001fef33 = t443;
    *(uint8_t*)0x7fff001fef32 = t444;
    *(uint8_t*)0x7fff001fef31 = t445;
    *(uint64_t*)0x7fff001fef30 = v6722;

    // 0x142b48afe: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t446;
    *(uint8_t*)0x7fff001fef46 = t447;
    *(uint8_t*)0x7fff001fef45 = t448;
    *(uint8_t*)0x7fff001fef44 = t449;
    *(uint8_t*)0x7fff001fef43 = t450;
    *(uint8_t*)0x7fff001fef42 = t451;
    *(uint8_t*)0x7fff001fef41 = t452;
    *(uint64_t*)0x7fff001fef40 = v6741;

    // 0x142b48b1c: mov qword ptr [rbx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t453;
    *(uint8_t*)0x7fff001fef96 = t454;
    *(uint8_t*)0x7fff001fef95 = t455;
    *(uint8_t*)0x7fff001fef94 = t456;
    *(uint8_t*)0x7fff001fef93 = t457;
    *(uint8_t*)0x7fff001fef92 = t458;
    *(uint8_t*)0x7fff001fef91 = t459;
    *(uint64_t*)0x7fff001fef90 = v6776;

    // 0x142b48b27: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t460;
    *(uint8_t*)0x7fff001fefb6 = t461;
    *(uint8_t*)0x7fff001fefb5 = t462;
    *(uint8_t*)0x7fff001fefb4 = t463;
    *(uint8_t*)0x7fff001fefb3 = t464;
    *(uint8_t*)0x7fff001fefb2 = t465;
    *(uint8_t*)0x7fff001fefb1 = t466;
    *(uint64_t*)0x7fff001fefb0 = v6795;

    // 0x142b48b3e: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xfb;
    *(uint8_t*)0x7fff001fefde = 0x39;
    *(uint8_t*)0x7fff001fefdd = 0x1b;
    *(uint8_t*)0x7fff001fefdc = 0x72;
    *(uint8_t*)0x7fff001fefdb = 0x2a;
    *(uint8_t*)0x7fff001fefda = 0xde;
    *(uint8_t*)0x7fff001fefd9 = 0xb8;
    *(uint64_t*)0x7fff001fefd8 = v6818;

    // 0x142b48b53: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd0;
    *(uint8_t*)0x7fff001fefe6 = 0xf6;
    *(uint8_t*)0x7fff001fefe5 = 0xcf;
    *(uint8_t*)0x7fff001fefe4 = 0x6b;
    *(uint8_t*)0x7fff001fefe3 = 0x82;
    *(uint8_t*)0x7fff001fefe2 = 0x9;
    *(uint8_t*)0x7fff001fefe1 = 0x66;
    *(uint64_t*)0x7fff001fefe0 = v6839;

    // 0x142b48b68: mov qword ptr [rbx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x2;
    *(uint8_t*)0x7fff001fefee = 0xe4;
    *(uint8_t*)0x7fff001fefed = 0xe0;
    *(uint8_t*)0x7fff001fefec = 0xb9;
    *(uint8_t*)0x7fff001fefeb = 0x26;
    *(uint8_t*)0x7fff001fefea = 0xb1;
    *(uint8_t*)0x7fff001fefe9 = 0x65;
    *(uint64_t*)0x7fff001fefe8 = v6860;

    // 0x142b48b87: mov qword ptr [rbx + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t467;
    *(uint8_t*)0x7fff001feff6 = t468;
    *(uint8_t*)0x7fff001feff5 = t469;
    *(uint8_t*)0x7fff001feff4 = t470;
    *(uint8_t*)0x7fff001feff3 = t471;
    *(uint8_t*)0x7fff001feff2 = t472;
    *(uint8_t*)0x7fff001feff1 = t473;
    *(uint64_t*)0x7fff001feff0 = v6889;

    // 0x140490efd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x140490f02;

    // 0x140490f0a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x140490f0e;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t491;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t491;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t492;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t492;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t493;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t493;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t494;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t494;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t495;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t495;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t496;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t496;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t497;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t497;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t498;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t498;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t499;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t499;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t500;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t500;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t501;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t501;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t502;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t502;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t503;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t503;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t504;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t504;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t505;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t505;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t506;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t506;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t507;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t507;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t508;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t508;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t509;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t509;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t510;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t510;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t512;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t512;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t513;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t513;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t514;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t514;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t515;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t515;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t516;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t516;
```
