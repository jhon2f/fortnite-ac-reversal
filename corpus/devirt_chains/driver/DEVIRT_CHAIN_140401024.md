# Devirtualized pseudocode — chain driver_140401024

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140401024` |
| seed | `0xa9c356184a9e8168` |
| insns_emulated | `3659` |
| expected_insns | `987` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a2c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 971 |
| raw mem_writes | 6364 |
| stmts after lifting | 2273 |
| constant-only writes before fold | 1223 |
| constant-only writes after fold  | 1223 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 639 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a2e
```

## CSE common sub-expressions

```
    t1 = (v3767 ^ v3765)
    t2 = (v3771 * v3765)
    t3 = (v3782 >> 0x3c)
    t4 = (v3791 >> 0x20)
    t5 = (v3793 >> (zext<64>(extract<7:0>(v3784)) & 0x3f))
    t6 = (v3800 ^ v3778)
    t7 = (v3827 * v3765)
    t8 = (v3840 ^ v3838)
    t9 = (v3842 * v3838)
   t10 = (v3853 >> 0x3c)
   t11 = (v3862 >> 0x20)
   t12 = (v3864 >> (zext<64>(extract<7:0>(v3855)) & 0x3f))
   t13 = (v3871 ^ v3849)
   t14 = (v3878 * v3838)
   t15 = (v3885 ^ v3834)
   t16 = (v3896 ^ v3889)
   t17 = (v3907 ^ v3905)
   t18 = (v3920 * v3905)
   t19 = (v3931 >> 0x3c)
   t20 = (v3940 >> 0x20)
   t21 = (v3942 >> (zext<64>(extract<7:0>(v3933)) & 0x3f))
   t22 = (v3949 ^ v3927)
   t23 = (v3956 * v3905)
   t24 = (v3963 ^ v3834)
   t25 = (v3985 ^ v3967)
   t26 = (v3987 | v3898)
   t27 = concat(extract<63:8>(v3898), ((v4021 == 1) ? 0x1 : 0x0))
   t28 = (v4027 ^ v4025)
   t29 = (v4029 * v4025)
   t30 = (v4040 >> 0x3c)
   t31 = (v4049 >> 0x20)
   t32 = (v4051 >> (zext<64>(extract<7:0>(v4042)) & 0x3f))
   t33 = (v4058 ^ v4036)
   t34 = (v4065 * v4025)
   t35 = concat(extract<63:8>(v3898), 0x0)
   t36 = (v4072 ^ v3834)
   t37 = concat(0x0, ((v4098 == 1) ? 0x1 : 0x0))
   t38 = (v4392 + v4779)
   t39 = (v5370 ^ v5366)
   t40 = (v5372 * v5366)
   t41 = (v5383 >> 0x3c)
   t42 = (v5392 >> 0x20)
   t43 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
   t44 = (v5410 ^ v5408)
   t45 = (v5414 * v5408)
   t46 = (v5425 >> 0x3c)
   t47 = (v5434 >> 0x20)
   t48 = (v5436 >> (zext<64>(extract<7:0>(v5427)) & 0x3f))
   t49 = (v5401 ^ v5379)
   t50 = (v5450 * v5366)
   t51 = (v5443 ^ v5421)
   t52 = (v5461 * v5408)
   t53 = (v5474 ^ v5472)
   t54 = (v5476 * v5472)
   t55 = (v5487 >> 0x3c)
   t56 = (v5496 >> 0x20)
   t57 = (v5498 >> (zext<64>(extract<7:0>(v5489)) & 0x3f))
   t58 = (v5505 ^ v5483)
   t59 = (v5512 * v5472)
   t60 = (v5519 ^ v5457)
   t61 = (v5532 ^ v5530)
   t62 = (v5534 * v5530)
   t63 = (v5545 >> 0x3c)
   t64 = (v5554 >> 0x20)
   t65 = (v5556 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
   t66 = (v5570 ^ v5523)
   t67 = (v5563 ^ v5541)
   t68 = (v5579 * v5530)
   t69 = (v5586 ^ v5457)
   t70 = (v5597 ^ v5590)
   t71 = (v5468 ^ v5457)
   t72 = (v5624 + v5606)
   t73 = (v5599 | v5572)
   t74 = concat(0x0, ((v5646 == 1) ? 0x1 : 0x0))
   t75 = (v5652 ^ v5650)
   t76 = (v5654 * v5650)
   t77 = (v5665 >> 0x3c)
   t78 = (v5674 >> 0x20)
   t79 = (v5676 >> (zext<64>(extract<7:0>(v5667)) & 0x3f))
   t80 = (v5683 ^ v5661)
   t81 = (v5690 * v5650)
   t82 = (v5697 ^ v5457)
   t83 = concat(0x0, ((v5716 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5722)
   t85 = (v5626 * v5730)
   t86 = (v5829 - v5803)
   t87 = (v5839 + v5803)
   t88 = (v5796 - v5843)
   t89 = (v5859 + v5851)
   t90 = (v5941 - v5875)
   t91 = (v5934 - v5875)
   t92 = (v5957 - v5953)
   t93 = (v5975 ^ v5973)
   t94 = (v5977 * v5973)
   t95 = (v5988 >> 0x3c)
   t96 = (v5997 >> 0x20)
   t97 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
   t98 = (v6013 + v5965)
   t99 = (v6006 ^ v5984)
  t100 = (v6023 * v5973)
  t101 = (v6030 ^ v3834)
  t102 = (v6058 + v5875)
  t103 = (v6068 - v5875)
  t104 = (v6070 - v5953)
  t105 = (v6094 - v6060)
  t106 = (v6116 + v6108)
  t107 = (v6060 + v4286)
  t108 = (v6142 + v6134)
  t109 = (v6226 + v6224)
  t110 = (v6236 | v5723)
  t111 = (v6245 * v6228)
  t112 = (v6216 - v6252)
  t113 = (v6256 + v6224)
  t114 = (v6252 + v6272)
  t115 = (v6252 + v4770)
  t116 = (v6286 - v6278)
  t117 = (v6288 - v6272)
  t118 = (v6228 - v6276)
  t119 = (v6328 + v6320)
  t120 = (v6340 + v6276)
  t121 = (v6394 + v6386)
  t122 = (v6427 - v6338)
  t123 = (v6429 - v6158)
  t124 = (v6445 + v6437)
  t125 = (v6503 + v6489)
  t126 = (v6530 - v4984)
  t127 = (v6540 + v6532)
  t128 = (v6561 - v6559)
  t129 = (v6610 - v6559)
  t130 = (v6704 + v5004)
  t131 = (v6729 & v6739)
  t132 = (v6718 >> 0x24)
  t133 = zext<?>(v6773)
  t134 = zext<?>(v6789)
  t135 = zext<?>(v6813)
  t136 = (v6814 << 0x24)
  t137 = (v6836 - v6829)
  t138 = (v6885 * v5723)
  t139 = (v6891 - v6887)
  t140 = (v6907 + v6887)
  t141 = (v4964 + v6911)
  t142 = (v6877 - v6911)
  t143 = (v5315 - v6911)
  t144 = (v6919 + v6950)
  t145 = (v6935 - v6950)
  t146 = (v6927 - v6950)
  t147 = (v7402 & 0xffffffffffffff00)
  t148 = (v7400 | v7404)
  t149 = (v6559 - v7411)
  t150 = (v7484 - v7486)
  t151 = (v7496 + v7488)
  t152 = (v7488 + v6034)
  t153 = (v7506 - v7516)
  t154 = (v7528 + v7520)
  t155 = (v7542 + v7486)
  t156 = (v7550 + v7516)
  t157 = (v7566 + v7558)
  t158 = (v7599 * v7601)
  t159 = (v7607 * v7601)
  t160 = (v7613 + v7609)
  t161 = (v7609 - v7623)
  t162 = (v7635 + v7627)
  t163 = (v7657 + v7649)
  t164 = (v7649 - v7667)
  t165 = (v7679 + v7671)
  t166 = (v7701 + v7693)
  t167 = (v7723 + v7715)
  t168 = (v7603 + v7540)
  t169 = (v7737 + v7623)
  t170 = (v7753 + v7667)
  t171 = (v7793 + v7785)
  t172 = (v7795 + v7287)
  t173 = (v7977 * v7975)
  t174 = (v7983 >> 0x20)
  t175 = (v7992 >> 0x3c)
  t176 = (v7985 >> (zext<64>(extract<7:0>(v7994)) & 0x3f))
  t177 = (v8001 ^ v7979)
  t178 = (v8010 * v7975)
  t179 = (v8017 ^ v7971)
  t180 = (v7973 << 0x30)
  t181 = (v8028 | v7867)
  t182 = (v8042 * v8021)
  t183 = -(v8044)
  t184 = (v8060 * v8021)
  t185 = (v8066 ^ v7971)
  t186 = (v8068 ^ v8062)
  t187 = (v8082 * v8021)
  t188 = (v8088 - v8084)
  t189 = extract<63:56>(v2048)
  t190 = extract<55:48>(v2048)
  t191 = extract<47:40>(v2048)
  t192 = extract<39:32>(v2048)
  t193 = extract<31:24>(v2048)
  t194 = extract<23:16>(v2048)
  t195 = extract<15:8>(v2048)
  t196 = extract<63:56>(v2050)
  t197 = extract<55:48>(v2050)
  t198 = extract<47:40>(v2050)
  t199 = extract<39:32>(v2050)
  t200 = extract<31:24>(v2050)
  t201 = extract<23:16>(v2050)
  t202 = extract<15:8>(v2050)
  t203 = extract<63:56>(v2054)
  t204 = extract<55:48>(v2054)
  t205 = extract<47:40>(v2054)
  t206 = extract<39:32>(v2054)
  t207 = extract<31:24>(v2054)
  t208 = extract<23:16>(v2054)
  t209 = extract<15:8>(v2054)
  t210 = extract<63:56>(v2058)
  t211 = extract<55:48>(v2058)
  t212 = extract<47:40>(v2058)
  t213 = extract<39:32>(v2058)
  t214 = extract<31:24>(v2058)
  t215 = extract<23:16>(v2058)
  t216 = extract<15:8>(v2058)
  t217 = extract<63:56>(v2056)
  t218 = extract<55:48>(v2056)
  t219 = extract<47:40>(v2056)
  t220 = extract<39:32>(v2056)
  t221 = extract<31:24>(v2056)
  t222 = extract<23:16>(v2056)
  t223 = extract<15:8>(v2056)
  t224 = extract<63:56>(v2051)
  t225 = extract<55:48>(v2051)
  t226 = extract<47:40>(v2051)
  t227 = extract<39:32>(v2051)
  t228 = extract<31:24>(v2051)
  t229 = extract<23:16>(v2051)
  t230 = extract<15:8>(v2051)
  t231 = extract<63:56>(v2053)
  t232 = extract<55:48>(v2053)
  t233 = extract<47:40>(v2053)
  t234 = extract<39:32>(v2053)
  t235 = extract<31:24>(v2053)
  t236 = extract<23:16>(v2053)
  t237 = extract<15:8>(v2053)
  t238 = extract<63:56>(v2055)
  t239 = extract<55:48>(v2055)
  t240 = extract<47:40>(v2055)
  t241 = extract<39:32>(v2055)
  t242 = extract<31:24>(v2055)
  t243 = extract<23:16>(v2055)
  t244 = extract<15:8>(v2055)
  t245 = extract<63:56>(v2057)
  t246 = extract<55:48>(v2057)
  t247 = extract<47:40>(v2057)
  t248 = extract<39:32>(v2057)
  t249 = extract<31:24>(v2057)
  t250 = extract<23:16>(v2057)
  t251 = extract<15:8>(v2057)
  t252 = extract<63:56>(v2403)
  t253 = extract<55:48>(v2403)
  t254 = extract<47:40>(v2403)
  t255 = extract<39:32>(v2403)
  t256 = extract<31:24>(v2403)
  t257 = extract<23:16>(v2403)
  t258 = extract<15:8>(v2403)
  t259 = extract<63:56>(v2059)
  t260 = extract<55:48>(v2059)
  t261 = extract<47:40>(v2059)
  t262 = extract<39:32>(v2059)
  t263 = extract<31:24>(v2059)
  t264 = extract<23:16>(v2059)
  t265 = extract<15:8>(v2059)
  t266 = extract<63:56>(v2049)
  t267 = extract<55:48>(v2049)
  t268 = extract<47:40>(v2049)
  t269 = extract<39:32>(v2049)
  t270 = extract<31:24>(v2049)
  t271 = extract<23:16>(v2049)
  t272 = extract<15:8>(v2049)
  t273 = extract<63:56>(v3769)
  t274 = extract<55:48>(v3769)
  t275 = extract<47:40>(v3769)
  t276 = extract<39:32>(v3769)
  t277 = extract<31:24>(v3769)
  t278 = extract<23:16>(v3769)
  t279 = extract<15:8>(v3769)
  t280 = extract<63:56>(v3834)
  t281 = extract<55:48>(v3834)
  t282 = extract<47:40>(v3834)
  t283 = extract<39:32>(v3834)
  t284 = extract<31:24>(v3834)
  t285 = extract<23:16>(v3834)
  t286 = extract<15:8>(v3834)
  t287 = (v4083 - v4090)
  t288 = extract<63:56>(v4254)
  t289 = extract<55:48>(v4254)
  t290 = extract<47:40>(v4254)
  t291 = extract<39:32>(v4254)
  t292 = extract<31:24>(v4254)
  t293 = extract<23:16>(v4254)
  t294 = extract<15:8>(v4254)
  t295 = extract<63:56>(v4299)
  t296 = extract<55:48>(v4299)
  t297 = extract<47:40>(v4299)
  t298 = extract<39:32>(v4299)
  t299 = extract<31:24>(v4299)
  t300 = extract<23:16>(v4299)
  t301 = extract<15:8>(v4299)
  t302 = extract<63:56>(v4325)
  t303 = extract<55:48>(v4325)
  t304 = extract<47:40>(v4325)
  t305 = extract<39:32>(v4325)
  t306 = extract<31:24>(v4325)
  t307 = extract<23:16>(v4325)
  t308 = extract<15:8>(v4325)
  t309 = extract<63:56>(v4338)
  t310 = extract<55:48>(v4338)
  t311 = extract<47:40>(v4338)
  t312 = extract<39:32>(v4338)
  t313 = extract<31:24>(v4338)
  t314 = extract<23:16>(v4338)
  t315 = extract<15:8>(v4338)
  t316 = extract<63:56>(v4353)
  t317 = extract<55:48>(v4353)
  t318 = extract<47:40>(v4353)
  t319 = extract<39:32>(v4353)
  t320 = extract<31:24>(v4353)
  t321 = extract<23:16>(v4353)
  t322 = extract<15:8>(v4353)
  t323 = extract<63:56>(v4366)
  t324 = extract<55:48>(v4366)
  t325 = extract<47:40>(v4366)
  t326 = extract<39:32>(v4366)
  t327 = extract<31:24>(v4366)
  t328 = extract<23:16>(v4366)
  t329 = extract<15:8>(v4366)
  t330 = extract<63:56>(v4379)
  t331 = extract<55:48>(v4379)
  t332 = extract<47:40>(v4379)
  t333 = extract<39:32>(v4379)
  t334 = extract<31:24>(v4379)
  t335 = extract<23:16>(v4379)
  t336 = extract<15:8>(v4379)
  t337 = extract<63:56>(v4798)
  t338 = extract<55:48>(v4798)
  t339 = extract<47:40>(v4798)
  t340 = extract<39:32>(v4798)
  t341 = extract<31:24>(v4798)
  t342 = extract<23:16>(v4798)
  t343 = extract<15:8>(v4798)
  t344 = extract<63:56>(v5606)
  t345 = extract<55:48>(v5606)
  t346 = extract<47:40>(v5606)
  t347 = extract<39:32>(v5606)
  t348 = extract<31:24>(v5606)
  t349 = extract<23:16>(v5606)
  t350 = extract<15:8>(v5606)
  t351 = (v5701 - v5708)
  t352 = (extract<31:0>(v5720) & extract<31:0>(v5648))
  t353 = extract<63:56>(v5723)
  t354 = extract<55:48>(v5723)
  t355 = extract<47:40>(v5723)
  t356 = extract<39:32>(v5723)
  t357 = extract<31:24>(v5722)
  t358 = extract<23:16>(v5722)
  t359 = extract<15:8>(v5722)
  t360 = extract<63:56>(v6034)
  t361 = extract<55:48>(v6034)
  t362 = extract<47:40>(v6034)
  t363 = extract<39:32>(v6034)
  t364 = extract<31:24>(v6034)
  t365 = extract<23:16>(v6034)
  t366 = extract<15:8>(v6034)
  t367 = extract<63:56>(v6197)
  t368 = extract<55:48>(v6197)
  t369 = extract<47:40>(v6197)
  t370 = extract<39:32>(v6197)
  t371 = extract<31:24>(v6197)
  t372 = extract<23:16>(v6197)
  t373 = extract<15:8>(v6197)
  t374 = extract<63:56>(v6408)
  t375 = extract<55:48>(v6408)
  t376 = extract<47:40>(v6408)
  t377 = extract<39:32>(v6408)
  t378 = extract<31:24>(v6408)
  t379 = extract<23:16>(v6408)
  t380 = extract<15:8>(v6408)
  t381 = extract<63:56>(v6511)
  t382 = extract<55:48>(v6511)
  t383 = extract<47:40>(v6511)
  t384 = extract<39:32>(v6511)
  t385 = extract<31:24>(v6511)
  t386 = extract<23:16>(v6511)
  t387 = extract<15:8>(v6511)
  t388 = extract<63:56>(v6591)
  t389 = extract<55:48>(v6591)
  t390 = extract<47:40>(v6591)
  t391 = extract<39:32>(v6591)
  t392 = extract<31:24>(v6591)
  t393 = extract<23:16>(v6591)
  t394 = extract<15:8>(v6591)
  t395 = extract<63:56>(v6624)
  t396 = extract<55:48>(v6624)
  t397 = extract<47:40>(v6624)
  t398 = extract<39:32>(v6624)
  t399 = extract<31:24>(v6624)
  t400 = extract<23:16>(v6624)
  t401 = extract<15:8>(v6624)
  t402 = extract<31:0>(v6757)
  t403 = (extract<31:0>(v6757) + zext<?>(v6783))
  t404 = (v6789 - (v6773 + zext<?>(v6807)))
  t405 = extract<63:56>(v6850)
  t406 = extract<55:48>(v6850)
  t407 = extract<47:40>(v6850)
  t408 = extract<39:32>(v6850)
  t409 = extract<31:24>(v6850)
  t410 = extract<23:16>(v6850)
  t411 = extract<15:8>(v6850)
  t412 = extract<63:56>(v7287)
  t413 = extract<55:48>(v7287)
  t414 = extract<47:40>(v7287)
  t415 = extract<39:32>(v7287)
  t416 = extract<31:24>(v7287)
  t417 = extract<23:16>(v7287)
  t418 = extract<15:8>(v7287)
  t419 = extract<63:56>(v7300)
  t420 = extract<55:48>(v7300)
  t421 = extract<47:40>(v7300)
  t422 = extract<39:32>(v7300)
  t423 = extract<31:24>(v7300)
  t424 = extract<23:16>(v7300)
  t425 = extract<15:8>(v7300)
  t426 = extract<63:56>(v7313)
  t427 = extract<55:48>(v7313)
  t428 = extract<47:40>(v7313)
  t429 = extract<39:32>(v7313)
  t430 = extract<31:24>(v7313)
  t431 = extract<23:16>(v7313)
  t432 = extract<15:8>(v7313)
  t433 = extract<63:56>(v7326)
  t434 = extract<55:48>(v7326)
  t435 = extract<47:40>(v7326)
  t436 = extract<39:32>(v7326)
  t437 = extract<31:24>(v7326)
  t438 = extract<23:16>(v7326)
  t439 = extract<15:8>(v7326)
  t440 = extract<63:56>(v7339)
  t441 = extract<55:48>(v7339)
  t442 = extract<47:40>(v7339)
  t443 = extract<39:32>(v7339)
  t444 = extract<31:24>(v7339)
  t445 = extract<23:16>(v7339)
  t446 = extract<15:8>(v7339)
  t447 = extract<63:56>(v6708)
  t448 = extract<55:48>(v6708)
  t449 = extract<47:40>(v6708)
  t450 = extract<39:32>(v6708)
  t451 = extract<31:24>(v6708)
  t452 = extract<23:16>(v6708)
  t453 = extract<15:8>(v6708)
  t454 = extract<63:56>(v7363)
  t455 = extract<55:48>(v7363)
  t456 = extract<47:40>(v7363)
  t457 = extract<39:32>(v7363)
  t458 = extract<31:24>(v7363)
  t459 = extract<23:16>(v7363)
  t460 = extract<15:8>(v7363)
  t461 = extract<63:56>(v7046)
  t462 = extract<55:48>(v7046)
  t463 = extract<47:40>(v7046)
  t464 = extract<39:32>(v7046)
  t465 = extract<31:24>(v7046)
  t466 = extract<23:16>(v7046)
  t467 = extract<15:8>(v7046)
  t468 = extract<63:56>(v7387)
  t469 = extract<55:48>(v7387)
  t470 = extract<47:40>(v7387)
  t471 = extract<39:32>(v7387)
  t472 = extract<31:24>(v7387)
  t473 = extract<23:16>(v7387)
  t474 = extract<15:8>(v7387)
  t475 = extract<63:56>(v7430)
  t476 = extract<55:48>(v7430)
  t477 = extract<47:40>(v7430)
  t478 = extract<39:32>(v7430)
  t479 = extract<31:24>(v7430)
  t480 = extract<23:16>(v7430)
  t481 = extract<15:8>(v7430)
  t482 = extract<63:56>(v7580)
  t483 = extract<55:48>(v7580)
  t484 = extract<47:40>(v7580)
  t485 = extract<39:32>(v7580)
  t486 = extract<31:24>(v7580)
  t487 = extract<23:16>(v7580)
  t488 = extract<15:8>(v7580)
  t489 = extract<63:56>(v7849)
  t490 = extract<55:48>(v7849)
  t491 = extract<47:40>(v7849)
  t492 = extract<39:32>(v7849)
  t493 = extract<31:24>(v7849)
  t494 = extract<23:16>(v7849)
  t495 = extract<15:8>(v7849)
  t496 = extract<63:56>(v7857)
  t497 = extract<55:48>(v7857)
  t498 = extract<47:40>(v7857)
  t499 = extract<39:32>(v7857)
  t500 = extract<31:24>(v7857)
  t501 = extract<23:16>(v7857)
  t502 = extract<15:8>(v7857)
  t503 = extract<63:56>(v7889)
  t504 = extract<55:48>(v7889)
  t505 = extract<47:40>(v7889)
  t506 = extract<39:32>(v7889)
  t507 = extract<31:24>(v7889)
  t508 = extract<23:16>(v7889)
  t509 = extract<15:8>(v7889)
  t510 = extract<63:56>(v7887)
  t511 = extract<55:48>(v7887)
  t512 = extract<47:40>(v7887)
  t513 = extract<39:32>(v7887)
  t514 = extract<31:24>(v7887)
  t515 = extract<23:16>(v7887)
  t516 = extract<15:8>(v7887)
  t517 = extract<7:0>(v8035)
  t518 = (0x2 * extract<7:0>(v8035))
  t519 = (0x3 * extract<7:0>(v8035))
  t520 = (0x4 * extract<7:0>(v8035))
  t521 = (0x5 * extract<7:0>(v8035))
  t522 = (0x6 * extract<7:0>(v8035))
  t523 = (0x7 * extract<7:0>(v8035))
  t524 = (0x8 * extract<7:0>(v8035))
  t525 = (0x9 * extract<7:0>(v8035))
  t526 = (0xa * extract<7:0>(v8035))
  t527 = (0xb * extract<7:0>(v8035))
  t528 = (0xc * extract<7:0>(v8035))
  t529 = (0xd * extract<7:0>(v8035))
  t530 = (0xe * extract<7:0>(v8035))
  t531 = (0xf * extract<7:0>(v8035))
  t532 = (0x10 * extract<7:0>(v8035))
  t533 = (0x11 * extract<7:0>(v8035))
  t534 = (0x12 * extract<7:0>(v8035))
  t535 = (0x13 * extract<7:0>(v8035))
  t536 = (0x14 * extract<7:0>(v8035))
  t537 = (0x15 * extract<7:0>(v8035))
  t538 = (0x16 * extract<7:0>(v8035))
  t539 = (0x17 * extract<7:0>(v8035))
  t540 = (0x18 * extract<7:0>(v8035))
  t541 = (0x19 * extract<7:0>(v8035))
  t542 = (0x1a * extract<7:0>(v8035))
  t543 = (0x1b * extract<7:0>(v8035))
  t544 = (0x1c * extract<7:0>(v8035))
  t545 = (0x1d * extract<7:0>(v8035))
  t546 = (0x1e * extract<7:0>(v8035))
  t547 = (0x1f * extract<7:0>(v8035))
  t548 = (0x20 * extract<7:0>(v8035))
  t549 = (0x21 * extract<7:0>(v8035))
  t550 = (0x22 * extract<7:0>(v8035))
  t551 = (0x23 * extract<7:0>(v8035))
  t552 = (0x24 * extract<7:0>(v8035))
  t553 = (0x25 * extract<7:0>(v8035))
  t554 = (0x26 * extract<7:0>(v8035))
  t555 = (0x27 * extract<7:0>(v8035))
  t556 = (0x28 * extract<7:0>(v8035))
  t557 = (0x29 * extract<7:0>(v8035))
  t558 = (0x2a * extract<7:0>(v8035))
  t559 = (0x2b * extract<7:0>(v8035))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14236a0ae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b15978: mov rbp, rsp
    rbp = v2770;

    // 0x142b15982: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142b1598a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142b1599f: mov rax, rcx
    rax = v2792;

    // 0x142b159ba: mov r9, rcx
    r9 = v2792;

    // 0x142b159fe: mov r8, rdi
    r8 = v2925;

    // 0x142b15a17: mov rdx, rax
    rdx = v2957;

    // 0x142b15a34: or rdi, r8
    rdi = v2927;

    // 0x142b15a42: add r13, rcx
    r13 = v3013;

    // 0x142b15a72: mov r11, rdi
    r11 = v3076;

    // 0x142b15a79: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142b15a8b: mov r9, rax
    r9 = v3091;

    // 0x142b15a8e: mov rsi, rax
    rsi = v3091;

    // 0x142b15a91: xor r9, r8
    r9 = v3093;

    // 0x142b15a98: mov rcx, r9
    rcx = v3106;

    // 0x142b15a9f: mov rdi, r9
    rdi = v3106;

    // 0x142b15aba: mov r9, rax
    r9 = v3091;

    // 0x142b15abd: xor r9, r8
    r9 = v3146;

    // 0x142b15ac4: mov rcx, r9
    rcx = v3157;

    // 0x142b15acb: mov r10, r9
    r10 = v3157;

    // 0x142b15adf: mov rbx, r10
    rbx = v3193;

    // 0x142b15aef: mov r10, rcx
    r10 = v3208;

    // 0x142b15b03: mov r8, rax
    r8 = v3091;

    // 0x142b15b06: xor r8, rdi
    r8 = v3228;

    // 0x142b15b0d: mov rcx, r8
    rcx = v3239;

    // 0x142b15b14: mov r9, r8
    r9 = v3239;

    // 0x142b15b28: mov r15, rbx
    r15 = v3204;

    // 0x142b15b43: mov rcx, r10
    rcx = v3215;

    // 0x142b15b56: mov r8, rax
    r8 = v3091;

    // 0x142b15b59: xor r8, rdi
    r8 = v3330;

    // 0x142b15b60: mov rcx, r8
    rcx = v3341;

    // 0x142b15b67: mov r9, r8
    r9 = v3341;

    // 0x142b15bad: mov r9, rsi
    r9 = v3097;

    // 0x142b15bb0: xor r9, r8
    r9 = v3439;

    // 0x142b15bb7: mov rcx, r9
    rcx = v3450;

    // 0x142b15bbe: mov rdi, r9
    rdi = v3450;

    // 0x142b15bd2: mov r11, rsi
    r11 = v3097;

    // 0x142b15bd5: xor r11, r10
    r11 = v3479;

    // 0x142b15bdc: mov rcx, r11
    rcx = v3490;

    // 0x142b15be3: mov rbx, r11
    rbx = v3490;

    // 0x142b15c19: mov r9, rsi
    r9 = v3097;

    // 0x142b15c1c: xor r9, rdi
    r9 = v3557;

    // 0x142b15c23: mov rcx, r9
    rcx = v3579;

    // 0x142b15c2a: mov r10, r9
    r10 = v3579;

    // 0x142b15c6c: mov r10, rsi
    r10 = v3097;

    // 0x142b15c6f: xor r10, r9
    r10 = v3679;

    // 0x142b15c76: mov rcx, r10
    rcx = v3690;

    // 0x142b15c7d: mov r11, r10
    r11 = v3690;

    // 0x142b15ca7: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142b15cb9: mov r10, rcx
    r10 = v3763;

    // 0x142b15cbc: mov rbx, rcx
    rbx = v3763;

    // 0x142b15cbf: xor r10, r9
    r10 = t1;

    // 0x142b15cc2: imul r10, r9
    r10 = t2;

    // 0x142b15cc6: mov rcx, r10
    rcx = v3778;

    // 0x142b15cc9: shr rcx, 0x3c
    rcx = t3;

    // 0x142b15ccd: mov rdx, r10
    rdx = v3778;

    // 0x142b15cd0: shr rdx, 0x20
    rdx = t4;

    // 0x142b15cd4: shr rdx, cl
    rdx = t5;

    // 0x142b15ce4: xor rdx, r10
    rdx = t6;

    // 0x142b15ce7: imul rdx, r9
    rdx = t7;

    // 0x142b15cf5: mov r9, rbx
    r9 = v3769;

    // 0x142b15cf8: xor r9, r8
    r9 = t8;

    // 0x142b15cfb: imul r9, r8
    r9 = t9;

    // 0x142b15cff: mov rcx, r9
    rcx = v3849;

    // 0x142b15d02: shr rcx, 0x3c
    rcx = t10;

    // 0x142b15d06: mov r11, r9
    r11 = v3849;

    // 0x142b15d09: shr r11, 0x20
    r11 = t11;

    // 0x142b15d0d: shr r11, cl
    r11 = t12;

    // 0x142b15d10: xor r11, r9
    r11 = t13;

    // 0x142b15d13: imul r11, r8
    r11 = t14;

    // 0x142b15d17: xor r11, rdx
    r11 = t15;

    // 0x142b15d24: xor r10, r11
    r10 = t16;

    // 0x142b15d31: mov r9, rbx
    r9 = v3769;

    // 0x142b15d3b: xor r9, r8
    r9 = t17;

    // 0x142b15d3e: imul r9, r8
    r9 = t18;

    // 0x142b15d42: mov rcx, r9
    rcx = v3927;

    // 0x142b15d45: shr rcx, 0x3c
    rcx = t19;

    // 0x142b15d49: mov r11, r9
    r11 = v3927;

    // 0x142b15d4c: shr r11, 0x20
    r11 = t20;

    // 0x142b15d50: shr r11, cl
    r11 = t21;

    // 0x142b15d53: xor r11, r9
    r11 = t22;

    // 0x142b15d56: imul r11, r8
    r11 = t23;

    // 0x142b15d5a: xor r11, rdx
    r11 = t24;

    // 0x142b15d6e: xor rcx, r11
    rcx = t25;

    // 0x142b15d71: mov rsi, r14
    rsi = v2794;

    // 0x142b15d7e: mov rax, qword ptr [rbp - 8]
    rax = v2925;

    // 0x142b15d85: or rcx, r10
    rcx = t26;

    // 0x142b15d88: sete r10b
    r10 = t27;

    // 0x142b15d96: mov r14, rbx
    r14 = v3769;

    // 0x142b15d99: xor r14, r11
    r14 = t28;

    // 0x142b15d9c: imul r14, r11
    r14 = t29;

    // 0x142b15da0: mov rcx, r14
    rcx = v4036;

    // 0x142b15da3: shr rcx, 0x3c
    rcx = t30;

    // 0x142b15da7: mov r15, r14
    r15 = v4036;

    // 0x142b15daa: shr r15, 0x20
    r15 = t31;

    // 0x142b15dae: shr r15, cl
    r15 = t32;

    // 0x142b15db1: xor r15, r14
    r15 = t33;

    // 0x142b15db4: imul r15, r11
    r15 = t34;

    // 0x142b15db8: and r10b, al
    r10 = t35;

    // 0x142b15dbb: xor r15, rdx
    r15 = t36;

    // 0x142b15dd1: sete r11b
    r11 = t37;

    // 0x142b15e07: or rdi, rax
    rdi = v4157;

    // 0x142b15e11: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3046;

    // 0x142b15e18: or rcx, r10
    rcx = v4139;

    // 0x142b15e23: or rcx, rax
    rcx = v4197;

    // 0x142b15e26: or rcx, qword ptr [rbp - 0x40]
    rcx = v3421;

    // 0x142b15e2a: or rcx, rdi
    rcx = v4170;

    // 0x142b15e2d: or rcx, r11
    rcx = v4224;

    // 0x142b15e3a: imul rdi, rcx
    rdi = v4238;

    // 0x142b15e4b: imul rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142b15e69: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142b15e74: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142b15e86: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142b15e8f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142b15e9e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142b15ea6: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x142b15eb2: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x142b15ec1: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142b15ed0: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x142b15ef8: mov r10, rsi
    r10 = v3994;

    // 0x142b15efe: mov rax, qword ptr [rbp - 0x50]
    rax = v2828;

    // 0x142b15f02: mov rdx, rax
    rdx = v4427;

    // 0x142b15f15: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2991;

    // 0x142b15f1d: mov r13, qword ptr [rbp - 0x38]
    r13 = v2792;

    // 0x142b15f24: add r11, rdi
    r11 = v4457;

    // 0x142b15f52: add r12, rdx
    r12 = v4515;

    // 0x142b15f62: mov rdx, r13
    rdx = v4455;

    // 0x142b15f88: mov r14, qword ptr [rbp - 0x10]
    r14 = v3076;

    // 0x142b15f8c: imul r8, r14
    r8 = v4577;

    // 0x142b15fb0: imul rdx, qword ptr [rbp - 0x20]
    rdx = v4618;

    // 0x142b15fe0: add r8, rsi
    r8 = v4673;

    // 0x142b15fe3: mov r15, qword ptr [rbp - 0x68]
    r15 = v3097;

    // 0x142b15fe7: mov rsi, r15
    rsi = v4693;

    // 0x142b15ff8: mov rax, rsi
    rax = v4697;

    // 0x142b15ffe: mov rcx, rax
    rcx = v4708;

    // 0x142b1603b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2807;

    // 0x142b1604c: add rbx, rdi
    rbx = t38;

    // 0x142b16056: add rax, rcx
    rax = v4713;

    // 0x142b16063: add rsi, rsi
    rsi = v4835;

    // 0x142b16070: lea rcx, [rax + rdi]
    rcx = v4850;

    // 0x142b16074: mov r9, rcx
    r9 = v4852;

    // 0x142b16077: sub rcx, rsi
    rcx = v4852;

    // 0x142b1607d: mov rbx, rax
    rbx = v4817;

    // 0x142b160e3: imul rsi, r14
    rsi = v5023;

    // 0x142b1610b: imul rdi, qword ptr [rbp - 0x20]
    rdi = v5070;

    // 0x142b16110: mov rcx, r15
    rcx = v4693;

    // 0x142b16121: mov rax, rcx
    rax = v5084;

    // 0x142b16127: mov r14, rax
    r14 = v5095;

    // 0x142b16153: mov r9, rdx
    r9 = v5136;

    // 0x142b16156: add rax, r14
    rax = v5100;

    // 0x142b16177: add rcx, rcx
    rcx = v5164;

    // 0x142b16184: lea r11, [rax + r14]
    r11 = v5179;

    // 0x142b16188: mov rdx, r11
    rdx = v5181;

    // 0x142b1618b: sub r11, rcx
    r11 = v5181;

    // 0x142b1618e: mov rcx, rax
    rcx = v5142;

    // 0x142b161e5: mov rax, r9
    rax = v5315;

    // 0x142b161f3: add rax, r10
    rax = v5116;

    // 0x142b1620e: mov r10, qword ptr [rbp - 0x28]
    r10 = v4325;

    // 0x142b16212: mov r8, r10
    r8 = v5368;

    // 0x142b16215: xor r8, rdi
    r8 = t39;

    // 0x142b16218: imul r8, rdi
    r8 = t40;

    // 0x142b1621c: mov rcx, r8
    rcx = v5379;

    // 0x142b1621f: shr rcx, 0x3c
    rcx = t41;

    // 0x142b16223: mov rsi, r8
    rsi = v5379;

    // 0x142b16226: shr rsi, 0x20
    rsi = t42;

    // 0x142b1622a: shr rsi, cl
    rsi = t43;

    // 0x142b16237: mov rdx, r10
    rdx = v5368;

    // 0x142b1623a: mov r11, r10
    r11 = v5368;

    // 0x142b1623d: xor rdx, rax
    rdx = t44;

    // 0x142b16240: imul rdx, rax
    rdx = t45;

    // 0x142b16244: mov rcx, rdx
    rcx = v5421;

    // 0x142b16247: shr rcx, 0x3c
    rcx = t46;

    // 0x142b1624b: mov r10, rdx
    r10 = v5421;

    // 0x142b1624e: shr r10, 0x20
    r10 = t47;

    // 0x142b16252: shr r10, cl
    r10 = t48;

    // 0x142b16255: xor rsi, r8
    rsi = t49;

    // 0x142b16258: imul rsi, rdi
    rsi = t50;

    // 0x142b1625c: xor r10, rdx
    r10 = t51;

    // 0x142b1625f: imul r10, rax
    r10 = t52;

    // 0x142b1626d: mov rdx, r11
    rdx = v5412;

    // 0x142b16270: xor rdx, rax
    rdx = t53;

    // 0x142b16273: imul rdx, rax
    rdx = t54;

    // 0x142b16277: mov rcx, rdx
    rcx = v5483;

    // 0x142b1627a: shr rcx, 0x3c
    rcx = t55;

    // 0x142b1627e: mov rdi, rdx
    rdi = v5483;

    // 0x142b16281: shr rdi, 0x20
    rdi = t56;

    // 0x142b16285: shr rdi, cl
    rdi = t57;

    // 0x142b16288: xor rdi, rdx
    rdi = t58;

    // 0x142b1628b: imul rdi, rax
    rdi = t59;

    // 0x142b1628f: xor rdi, rsi
    rdi = t60;

    // 0x142b1629c: mov rdx, r11
    rdx = v5412;

    // 0x142b1629f: xor rdx, rax
    rdx = t61;

    // 0x142b162a2: imul rdx, rax
    rdx = t62;

    // 0x142b162a6: mov rcx, rdx
    rcx = v5541;

    // 0x142b162a9: shr rcx, 0x3c
    rcx = t63;

    // 0x142b162ad: mov r8, rdx
    r8 = v5541;

    // 0x142b162b0: shr r8, 0x20
    r8 = t64;

    // 0x142b162b4: shr r8, cl
    r8 = t65;

    // 0x142b162c1: xor rcx, rdi
    rcx = t66;

    // 0x142b162c4: xor r8, rdx
    r8 = t67;

    // 0x142b162c7: imul r8, rax
    r8 = t68;

    // 0x142b162cb: xor r8, rsi
    r8 = t69;

    // 0x142b162d8: xor rax, r8
    rax = t70;

    // 0x142b162db: xor r10, rsi
    r10 = t71;

    // 0x142b162ec: add r8, r10
    r8 = t72;

    // 0x142b162f1: or rax, rcx
    rax = t73;

    // 0x142b162f4: sete dil
    rdi = t74;

    // 0x142b16302: mov rdx, r11
    rdx = v5412;

    // 0x142b16305: xor rdx, rax
    rdx = t75;

    // 0x142b16308: imul rdx, rax
    rdx = t76;

    // 0x142b1630c: mov rcx, rdx
    rcx = v5661;

    // 0x142b1630f: shr rcx, 0x3c
    rcx = t77;

    // 0x142b16313: mov r10, rdx
    r10 = v5661;

    // 0x142b16316: shr r10, 0x20
    r10 = t78;

    // 0x142b1631a: shr r10, cl
    r10 = t79;

    // 0x142b1631d: xor r10, rdx
    r10 = t80;

    // 0x142b16320: imul r10, rax
    r10 = t81;

    // 0x142b16324: xor r10, rsi
    r10 = t82;

    // 0x142b16339: sete al
    rax = t83;

    // 0x142b1633c: and eax, edi
    rax = t84;

    // 0x142b1633e: mov rsi, rax
    rsi = v5723;

    // 0x142b1634f: mov r11, qword ptr [rbp - 0x68]
    r11 = v3097;

    // 0x142b16353: mov rdx, r11
    rdx = v5745;

    // 0x142b16356: xor rdx, rax
    rdx = v5743;

    // 0x142b1635d: mov rcx, rdx
    rcx = v5756;

    // 0x142b16364: mov rdi, rdx
    rdi = v5756;

    // 0x142b16379: imul r8, rsi
    r8 = t85;

    // 0x142b1637d: mov rax, qword ptr [rbp - 0x10]
    rax = v3076;

    // 0x142b16395: sub rax, r8
    rax = t86;

    // 0x142b16398: imul rax, rcx
    rax = v5831;

    // 0x142b1639c: add rax, r8
    rax = t87;

    // 0x142b1639f: sub rdi, rax
    rdi = t88;

    // 0x142b163ac: add rsi, rdi
    rsi = t89;

    // 0x142b163af: mov r10, qword ptr [rbp - 0x40]
    r10 = v3421;

    // 0x142b163b7: add rsi, rax
    rsi = v5843;

    // 0x142b163c4: mov rdx, r11
    rdx = v5745;

    // 0x142b163c7: xor rdx, rax
    rdx = v5883;

    // 0x142b163ce: mov rcx, rdx
    rcx = v5894;

    // 0x142b163d5: mov r11, rdx
    r11 = v5894;

    // 0x142b163f4: sub r8, rsi
    r8 = t90;

    // 0x142b163f7: mov r12, qword ptr [rbp - 0x88]
    r12 = v4157;

    // 0x142b163fe: imul r8, r12
    r8 = v5943;

    // 0x142b16402: sub r11, rsi
    r11 = t91;

    // 0x142b16405: sub r11, r8
    r11 = t92;

    // 0x142b16412: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3769;

    // 0x142b16419: xor rdi, rdx
    rdi = t93;

    // 0x142b1641c: imul rdi, rdx
    rdi = t94;

    // 0x142b16420: mov rcx, rdi
    rcx = v5984;

    // 0x142b16423: shr rcx, 0x3c
    rcx = t95;

    // 0x142b16427: mov rax, rdi
    rax = v5984;

    // 0x142b1642a: shr rax, 0x20
    rax = t96;

    // 0x142b1642e: shr rax, cl
    rax = t97;

    // 0x142b1643b: add rcx, r11
    rcx = t98;

    // 0x142b1643e: xor rax, rdi
    rax = t99;

    // 0x142b16441: imul rax, rdx
    rax = t100;

    // 0x142b16445: xor rax, qword ptr [rbp - 0xd8]
    rax = t101;

    // 0x142b16450: mov r14, qword ptr [rbp - 0x90]
    r14 = v3809;

    // 0x142b1645b: lea rdx, [r8 + rcx]
    rdx = v5953;

    // 0x142b1645f: add rdx, rsi
    rdx = t102;

    // 0x142b16462: mov rdi, rax
    rdi = v6034;

    // 0x142b16465: sub rdi, rsi
    rdi = t103;

    // 0x142b16468: sub rdi, r8
    rdi = t104;

    // 0x142b1646b: sub rdi, rcx
    rdi = v6078;

    // 0x142b16478: sub rcx, rdx
    rcx = t105;

    // 0x142b16480: sub rdi, rcx
    rdi = v6086;

    // 0x142b1648d: add r11, rdi
    r11 = t106;

    // 0x142b16490: add rdx, qword ptr [rbp - 0xa8]
    rdx = t107;

    // 0x142b16497: add rdx, rcx
    rdx = v6126;

    // 0x142b164a4: add rax, rdx
    rax = t108;

    // 0x142b164a7: mov rdi, rax
    rdi = v6144;

    // 0x142b164b4: mov rax, qword ptr [rbp - 0x30]
    rax = v4418;

    // 0x142b164bd: mov r8, qword ptr [rbp - 0x98]
    r8 = v4106;

    // 0x142b164ce: mov rdx, r15
    rdx = v5160;

    // 0x142b164d4: add rdi, r11
    rdi = v6152;

    // 0x142b164db: add rdx, qword ptr [rbp - 0xc0]
    rdx = v4779;

    // 0x142b164ec: mov rax, qword ptr [rbp - 0xc8]
    rax = v4798;

    // 0x142b164f3: add rax, rcx
    rax = t109;

    // 0x142b164f6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5816;

    // 0x142b164fa: or rdi, qword ptr [rbp - 8]
    rdi = t110;

    // 0x142b164fe: or rdi, r10
    rdi = v6238;

    // 0x142b16501: imul rdi, rax
    rdi = t111;

    // 0x142b16505: sub rdx, rdi
    rdx = t112;

    // 0x142b16508: add rdx, rcx
    rdx = t113;

    // 0x142b1650b: imul rdx, r12
    rdx = v6264;

    // 0x142b1650f: lea rcx, [rdi + rdx]
    rcx = t114;

    // 0x142b16513: add rdi, r13
    rdi = t115;

    // 0x142b16516: mov r10, rsi
    r10 = v6158;

    // 0x142b16519: sub r10, rdi
    r10 = t116;

    // 0x142b1651c: sub r10, rdx
    r10 = t117;

    // 0x142b1651f: sub rax, rcx
    rax = t118;

    // 0x142b16522: mov rdx, rax
    rdx = v6304;

    // 0x142b16529: mov r11, r14
    r11 = v6052;

    // 0x142b1652c: sub r10, rdx
    r10 = v6296;

    // 0x142b16539: add rdi, r10
    rdi = t119;

    // 0x142b1653c: mov r10, qword ptr [rbp - 0x38]
    r10 = v2792;

    // 0x142b16543: add r13, rcx
    r13 = t120;

    // 0x142b16546: sub rax, rdx
    rax = v6304;

    // 0x142b16549: add r13, rdx
    r13 = v6348;

    // 0x142b1654c: mov r14, qword ptr [rbp - 0x70]
    r14 = v4197;

    // 0x142b16554: sub rax, rdi
    rax = v6356;

    // 0x142b16557: add r13, rdi
    r13 = v6364;

    // 0x142b16564: add rcx, r13
    rcx = t121;

    // 0x142b1656b: add rcx, rax
    rcx = v6396;

    // 0x142b16572: mov rax, qword ptr [rbp - 0x28]
    rax = v4325;

    // 0x142b16576: sub rax, r10
    rax = t122;

    // 0x142b16579: sub rax, rsi
    rax = t123;

    // 0x142b16586: add rcx, rax
    rcx = t124;

    // 0x142b16589: mov r13, qword ptr [rbp - 0x140]
    r13 = v2978;

    // 0x142b16590: or r13, r14
    r13 = v6372;

    // 0x142b16593: mov rax, qword ptr [rbp - 0xf0]
    rax = v4139;

    // 0x142b1659a: or r13, rax
    r13 = v6464;

    // 0x142b1659d: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2895;

    // 0x142b165a4: or rdx, rax
    rdx = v6473;

    // 0x142b165a7: or rdx, r8
    rdx = v6475;

    // 0x142b165aa: imul rdx, rcx
    rdx = v6447;

    // 0x142b165be: add rax, rdx
    rax = t125;

    // 0x142b165c5: mov rax, qword ptr [rbp - 0xe0]
    rax = v4338;

    // 0x142b165cc: sub rax, qword ptr [rbp - 0xd0]
    rax = t126;

    // 0x142b165dd: add rcx, rax
    rcx = t127;

    // 0x142b165e0: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3397;

    // 0x142b165ee: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4366;

    // 0x142b165f5: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4299;

    // 0x142b165f9: sub rsi, rdi
    rsi = t128;

    // 0x142b165fc: or r13, r11
    r13 = v6318;

    // 0x142b165ff: mov r10, r8
    r10 = v6167;

    // 0x142b16602: or r13, r8
    r13 = v6167;

    // 0x142b16609: add rsi, rdi
    rsi = v6559;

    // 0x142b16610: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4312;

    // 0x142b16614: sub rsi, rdi
    rsi = t129;

    // 0x142b1661b: add rsi, rdi
    rsi = v6559;

    // 0x142b16622: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3046;

    // 0x142b16629: mov rax, qword ptr [rbp - 0x100]
    rax = v4124;

    // 0x142b16642: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4170;

    // 0x142b16649: mov rsi, r8
    rsi = v6677;

    // 0x142b1664c: or rsi, r14
    rsi = v6679;

    // 0x142b16653: or r11, r10
    r11 = v6578;

    // 0x142b16656: or r11, rsi
    r11 = v6681;

    // 0x142b16659: imul r11, rcx
    r11 = v6542;

    // 0x142b1665d: add r11, qword ptr [rbp - 0x48]
    r11 = t130;

    // 0x142b16661: mov rcx, r15
    rcx = v5160;

    // 0x142b16664: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3769;

    // 0x142b1666b: or rcx, rsi
    rcx = v6718;

    // 0x142b1666e: lea rdx, [r15 + rsi]
    rdx = v6718;

    // 0x142b16672: mov rax, rdx
    rax = v6727;

    // 0x142b16682: mov r10, r15
    r10 = v5160;

    // 0x142b16688: and rax, rcx
    rax = t131;

    // 0x142b1668b: shr rsi, 0x24
    rsi = t132;

    // 0x142b16696: or r12d, esi
    r12 = t133;

    // 0x142b1669c: adc r15d, esi
    r15 = t134;

    // 0x142b166a5: sbb r15d, r12d
    r15 = t135;

    // 0x142b166a8: shl r15, 0x24
    r15 = t136;

    // 0x142b166ac: or r15, rdx
    r15 = v6822;

    // 0x142b166af: mov rax, qword ptr [rbp - 0x18]
    rax = v4353;

    // 0x142b166b3: sub rax, r15
    rax = t137;

    // 0x142b166ba: add rax, r15
    rax = v6829;

    // 0x142b166cb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3097;

    // 0x142b166d6: mov rdx, rsi
    rdx = v6877;

    // 0x142b166d9: imul rdx, qword ptr [rbp - 8]
    rdx = t138;

    // 0x142b166e1: sub rcx, rdx
    rcx = t139;

    // 0x142b166e4: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6899;

    // 0x142b166e9: add rcx, rdx
    rcx = t140;

    // 0x142b166ec: add rbx, rcx
    rbx = t141;

    // 0x142b166ef: sub rsi, rcx
    rsi = t142;

    // 0x142b166f2: sub r9, rcx
    r9 = t143;

    // 0x142b166f5: or r8, qword ptr [rbp - 0x40]
    r8 = v6677;

    // 0x142b166f9: imul r8, rsi
    r8 = v6927;

    // 0x142b166fd: add rbx, r8
    rbx = t144;

    // 0x142b16700: sub r9, r8
    r9 = t145;

    // 0x142b16703: sub rsi, r8
    rsi = t146;

    // 0x142b1670a: add rbx, r9
    rbx = v6954;

    // 0x142b1670d: sub rsi, r9
    rsi = v6970;

    // 0x142b1671a: mov rax, qword ptr [rbp - 0x108]
    rax = v4396;

    // 0x142b16721: mov r10, rax
    r10 = v7000;

    // 0x142b16724: xor r10, rdx
    r10 = v6998;

    // 0x142b1672b: mov rcx, r10
    rcx = v7011;

    // 0x142b16732: mov r9, r10
    r9 = v7011;

    // 0x142b1673c: mov r14, qword ptr [rbp - 0x98]
    r14 = v4106;

    // 0x142b16747: add rsi, rbx
    rsi = v6982;

    // 0x142b1675b: mov rbx, rax
    rbx = v7000;

    // 0x142b1675e: xor rbx, r10
    rbx = v7065;

    // 0x142b16765: mov rcx, rbx
    rcx = v7076;

    // 0x142b1676c: mov rdx, rbx
    rdx = v7076;

    // 0x142b1678a: mov r15, rax
    r15 = v7000;

    // 0x142b1678d: xor r15, rbx
    r15 = v7123;

    // 0x142b16794: mov rcx, r15
    rcx = v7134;

    // 0x142b1679b: mov r10, r15
    r10 = v7134;

    // 0x142b167c6: xor rax, r9
    rax = v7190;

    // 0x142b167cd: mov rcx, rax
    rcx = v7199;

    // 0x142b167d4: mov rbx, rax
    rbx = v7199;

    // 0x142b1680b: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x142b16812: mov r8, qword ptr [rbp - 0x30]
    r8 = v6197;

    // 0x142b1681a: mov rax, qword ptr [rbp - 0x58]
    rax = v6408;

    // 0x142b16823: mov rax, qword ptr [rbp - 0x78]
    rax = v6591;

    // 0x142b1682c: mov rax, qword ptr [rbp - 0x80]
    rax = v6624;

    // 0x142b16835: mov rax, qword ptr [rbp - 0x28]
    rax = v6511;

    // 0x142b16846: mov rax, qword ptr [rbp - 0x18]
    rax = v6850;

    // 0x142b1685a: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4254;

    // 0x142b1686d: mov rcx, rdi
    rcx = v6559;

    // 0x142b16870: and rcx, 0xffffffffffffff00
    rcx = t147;

    // 0x142b16877: or r9, rcx
    r9 = t148;

    // 0x142b1687a: sub rdi, r9
    rdi = t149;

    // 0x142b16881: add rdi, r9
    rdi = v7411;

    // 0x142b1688c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4379;

    // 0x142b16893: mov rax, qword ptr [rbp - 0x20]
    rax = v5280;

    // 0x142b16897: sub rcx, rax
    rcx = v7449;

    // 0x142b1689e: add rcx, rax
    rcx = v7451;

    // 0x142b168a9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2807;

    // 0x142b168b0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5606;

    // 0x142b168b4: sub rdx, rsi
    rdx = t150;

    // 0x142b168c1: add rcx, rdx
    rcx = t151;

    // 0x142b168c4: add rdx, qword ptr [rbp - 0x60]
    rdx = t152;

    // 0x142b168c8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5816;

    // 0x142b168cc: imul rcx, rdi
    rcx = v7498;

    // 0x142b168d0: sub rdx, rcx
    rdx = t153;

    // 0x142b168dd: add rax, rdx
    rax = t154;

    // 0x142b168e0: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4286;

    // 0x142b168e7: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2792;

    // 0x142b168ee: add rdx, rsi
    rdx = t155;

    // 0x142b168f1: add rdx, rcx
    rdx = t156;

    // 0x142b168fe: add rcx, rdx
    rcx = t157;

    // 0x142b16905: add rcx, rax
    rcx = v7568;

    // 0x142b1691a: mov rcx, qword ptr [rbp - 8]
    rcx = v5723;

    // 0x142b1691e: imul rax, rcx
    rax = t158;

    // 0x142b1692c: imul rdx, rcx
    rdx = t159;

    // 0x142b1693a: add rcx, rdx
    rcx = t160;

    // 0x142b1693d: imul rcx, rdi
    rcx = v7615;

    // 0x142b16941: sub rdx, rcx
    rdx = t161;

    // 0x142b1694e: add rsi, rdx
    rsi = t162;

    // 0x142b16956: sub rdx, rsi
    rdx = v7627;

    // 0x142b16963: add rdi, rdx
    rdi = t163;

    // 0x142b16966: imul rdi, qword ptr [rbp - 0x88]
    rdi = v7659;

    // 0x142b1696e: sub rdx, rdi
    rdx = t164;

    // 0x142b1697b: add r9, rdx
    r9 = t165;

    // 0x142b16986: sub rdx, r9
    rdx = v7671;

    // 0x142b16993: add r10, rdx
    r10 = t166;

    // 0x142b1699b: sub rdx, r10
    rdx = v7693;

    // 0x142b169a8: add r11, rdx
    r11 = t167;

    // 0x142b169af: add rax, rbx
    rax = t168;

    // 0x142b169b2: add rax, rcx
    rax = t169;

    // 0x142b169b5: add rax, rsi
    rax = v7745;

    // 0x142b169b8: add rax, rdi
    rax = t170;

    // 0x142b169bb: add rax, r9
    rax = v7761;

    // 0x142b169be: add rax, r10
    rax = v7769;

    // 0x142b169c1: add rax, r11
    rax = v7777;

    // 0x142b169ce: add rcx, rax
    rcx = t171;

    // 0x142b169d1: add rcx, r8
    rcx = t172;

    // 0x142b169db: pop rbp
    rbp = v2057;

    // 0x1403ab2fa: mov rsp, r12
    rsp = v7285;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7300;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7313;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7326;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7339;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6708;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7363;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7046;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7387;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7430;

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
    rdx = v7465;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7843;

    // 0x14014ff7b: mov rax, rcx
    rax = v7837;

    // 0x14014ff88: mov r10, rsi
    r10 = v7971;

    // 0x14014ff8b: imul r10, r8
    r10 = t173;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7979;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t174;

    // 0x14014ff96: mov rcx, r10
    rcx = v7979;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t175;

    // 0x14014ff9d: shr rbx, cl
    rbx = t176;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7893;

    // 0x14014ffa3: xor rbx, r10
    rbx = t177;

    // 0x14014ffa6: imul rbx, r8
    rbx = t178;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t179;

    // 0x14014ffad: shl rax, 0x30
    rax = t180;

    // 0x14014ffb1: or rax, r9
    rax = t181;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t182;

    // 0x14014ffc9: neg rcx
    rcx = t183;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t184;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t185;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t186;

    // 0x14014fff8: imul rdx, rbx
    rdx = t187;

    // 0x140150003: sub r9, rdx
    r9 = t188;

    // 0x140150006: mov rdx, rax
    rdx = v8035;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t189;
    *(uint8_t*)0x7fff001fee4e = t190;
    *(uint8_t*)0x7fff001fee4d = t191;
    *(uint8_t*)0x7fff001fee4c = t192;
    *(uint8_t*)0x7fff001fee4b = t193;
    *(uint8_t*)0x7fff001fee4a = t194;
    *(uint8_t*)0x7fff001fee49 = t195;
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
    *(uint8_t*)0x7fff001fee77 = t196;
    *(uint8_t*)0x7fff001fee76 = t197;
    *(uint8_t*)0x7fff001fee75 = t198;
    *(uint8_t*)0x7fff001fee74 = t199;
    *(uint8_t*)0x7fff001fee73 = t200;
    *(uint8_t*)0x7fff001fee72 = t201;
    *(uint8_t*)0x7fff001fee71 = t202;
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
    *(uint8_t*)0x7fff001fee97 = t203;
    *(uint8_t*)0x7fff001fee96 = t204;
    *(uint8_t*)0x7fff001fee95 = t205;
    *(uint8_t*)0x7fff001fee94 = t206;
    *(uint8_t*)0x7fff001fee93 = t207;
    *(uint8_t*)0x7fff001fee92 = t208;
    *(uint8_t*)0x7fff001fee91 = t209;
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
    *(uint8_t*)0x7fff001feecf = t210;
    *(uint8_t*)0x7fff001feece = t211;
    *(uint8_t*)0x7fff001feecd = t212;
    *(uint8_t*)0x7fff001feecc = t213;
    *(uint8_t*)0x7fff001feecb = t214;
    *(uint8_t*)0x7fff001feeca = t215;
    *(uint8_t*)0x7fff001feec9 = t216;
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
    *(uint8_t*)0x7fff001fee27 = t217;
    *(uint8_t*)0x7fff001fee26 = t218;
    *(uint8_t*)0x7fff001fee25 = t219;
    *(uint8_t*)0x7fff001fee24 = t220;
    *(uint8_t*)0x7fff001fee23 = t221;
    *(uint8_t*)0x7fff001fee22 = t222;
    *(uint8_t*)0x7fff001fee21 = t223;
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
    *(uint8_t*)0x7fff001fef2f = t224;
    *(uint8_t*)0x7fff001fef2e = t225;
    *(uint8_t*)0x7fff001fef2d = t226;
    *(uint8_t*)0x7fff001fef2c = t227;
    *(uint8_t*)0x7fff001fef2b = t228;
    *(uint8_t*)0x7fff001fef2a = t229;
    *(uint8_t*)0x7fff001fef29 = t230;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t231;
    *(uint8_t*)0x7fff001fef3e = t232;
    *(uint8_t*)0x7fff001fef3d = t233;
    *(uint8_t*)0x7fff001fef3c = t234;
    *(uint8_t*)0x7fff001fef3b = t235;
    *(uint8_t*)0x7fff001fef3a = t236;
    *(uint8_t*)0x7fff001fef39 = t237;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t238;
    *(uint8_t*)0x7fff001fef46 = t239;
    *(uint8_t*)0x7fff001fef45 = t240;
    *(uint8_t*)0x7fff001fef44 = t241;
    *(uint8_t*)0x7fff001fef43 = t242;
    *(uint8_t*)0x7fff001fef42 = t243;
    *(uint8_t*)0x7fff001fef41 = t244;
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
    *(uint8_t*)0x7fff001fef67 = t245;
    *(uint8_t*)0x7fff001fef66 = t246;
    *(uint8_t*)0x7fff001fef65 = t247;
    *(uint8_t*)0x7fff001fef64 = t248;
    *(uint8_t*)0x7fff001fef63 = t249;
    *(uint8_t*)0x7fff001fef62 = t250;
    *(uint8_t*)0x7fff001fef61 = t251;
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
    *(uint8_t*)0x7fff001fef97 = t252;
    *(uint8_t*)0x7fff001fef96 = t253;
    *(uint8_t*)0x7fff001fef95 = t254;
    *(uint8_t*)0x7fff001fef94 = t255;
    *(uint8_t*)0x7fff001fef93 = t256;
    *(uint8_t*)0x7fff001fef92 = t257;
    *(uint8_t*)0x7fff001fef91 = t258;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t259;
    *(uint8_t*)0x7fff001fef9e = t260;
    *(uint8_t*)0x7fff001fef9d = t261;
    *(uint8_t*)0x7fff001fef9c = t262;
    *(uint8_t*)0x7fff001fef9b = t263;
    *(uint8_t*)0x7fff001fef9a = t264;
    *(uint8_t*)0x7fff001fef99 = t265;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t266;
    *(uint8_t*)0x7fff001fefb6 = t267;
    *(uint8_t*)0x7fff001fefb5 = t268;
    *(uint8_t*)0x7fff001fefb4 = t269;
    *(uint8_t*)0x7fff001fefb3 = t270;
    *(uint8_t*)0x7fff001fefb2 = t271;
    *(uint8_t*)0x7fff001fefb1 = t272;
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

    // 0x14040103b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14236a0bf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14236a0d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b15977: push rbp
    *(uint8_t*)0x7fff001fee37 = t245;
    *(uint8_t*)0x7fff001fee36 = t246;
    *(uint8_t*)0x7fff001fee35 = t247;
    *(uint8_t*)0x7fff001fee34 = t248;
    *(uint8_t*)0x7fff001fee33 = t249;
    *(uint8_t*)0x7fff001fee32 = t250;
    *(uint8_t*)0x7fff001fee31 = t251;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b159a5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xfe;
    *(uint8_t*)0x7fff001fed7b = 0xbf;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xc2;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x142b159b6: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2828;

    // 0x142b159bd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x142b159dd: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xdc0bc0542d050daf;

    // 0x142b159e4: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2895;

    // 0x142b159f7: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xdc0bc0542d050db0;

    // 0x142b15a01: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2925;

    // 0x142b15a11: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x1390d41d66133a08;

    // 0x142b15a26: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x1390d41d66133a07;

    // 0x142b15a2d: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2978;

    // 0x142b15a37: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2991;

    // 0x142b15a51: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3ccc893d3d6a91c3;

    // 0x142b15a58: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3046;

    // 0x142b15a6b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3ccc893d3d6a91c4;

    // 0x142b15a75: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3076;

    // 0x142b15af2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x25;
    *(uint8_t*)0x7fff001fecfe = 0xc1;
    *(uint8_t*)0x7fff001fecfd = 0x1b;
    *(uint8_t*)0x7fff001fecfc = 0x68;
    *(uint8_t*)0x7fff001fecfb = 0x8c;
    *(uint8_t*)0x7fff001fecfa = 0xb5;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3208;

    // 0x142b15b2b: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3204;

    // 0x142b15b3c: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x3;
    *(uint8_t*)0x7fff001fed06 = 0x11;
    *(uint8_t*)0x7fff001fed05 = 0xf8;
    *(uint8_t*)0x7fff001fed04 = 0xc1;
    *(uint8_t*)0x7fff001fed03 = 0x49;
    *(uint8_t*)0x7fff001fed02 = 0xaa;
    *(uint8_t*)0x7fff001fed01 = 0x95;
    *(uint64_t*)0x7fff001fed00 = v3301;

    // 0x142b15b8b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x4f;
    *(uint8_t*)0x7fff001fed0e = 0xe7;
    *(uint8_t*)0x7fff001fed0d = 0xae;
    *(uint8_t*)0x7fff001fed0c = 0x51;
    *(uint8_t*)0x7fff001fed0b = 0x11;
    *(uint8_t*)0x7fff001fed0a = 0x4d;
    *(uint8_t*)0x7fff001fed09 = 0x53;
    *(uint64_t*)0x7fff001fed08 = v3397;

    // 0x142b15b9f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3421;

    // 0x142b15c15: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3097;

    // 0x142b15c3e: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3537;

    // 0x142b15c4f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2959;

    // 0x142b15ca0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x651e980dd236dbc9;

    // 0x142b15cdd: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3809;

    // 0x142b15d34: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t273;
    *(uint8_t*)0x7fff001fed96 = t274;
    *(uint8_t*)0x7fff001fed95 = t275;
    *(uint8_t*)0x7fff001fed94 = t276;
    *(uint8_t*)0x7fff001fed93 = t277;
    *(uint8_t*)0x7fff001fed92 = t278;
    *(uint8_t*)0x7fff001fed91 = t279;
    *(uint64_t*)0x7fff001fed90 = v3769;

    // 0x142b15d5d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t280;
    *(uint8_t*)0x7fff001fed5e = t281;
    *(uint8_t*)0x7fff001fed5d = t282;
    *(uint8_t*)0x7fff001fed5c = t283;
    *(uint8_t*)0x7fff001fed5b = t284;
    *(uint8_t*)0x7fff001fed5a = t285;
    *(uint8_t*)0x7fff001fed59 = t286;
    *(uint64_t*)0x7fff001fed58 = v3834;

    // 0x142b15dc8: cmp r15, rcx
    *(bytes<0>*)<sym> = t287;

    // 0x142b15ddc: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4106;

    // 0x142b15de7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4124;

    // 0x142b15df5: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4139;

    // 0x142b15e00: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4157;

    // 0x142b15e0a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4170;

    // 0x142b15e1f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4197;

    // 0x142b15e54: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t288;
    *(uint8_t*)0x7fff001fed1e = t289;
    *(uint8_t*)0x7fff001fed1d = t290;
    *(uint8_t*)0x7fff001fed1c = t291;
    *(uint8_t*)0x7fff001fed1b = t292;
    *(uint8_t*)0x7fff001fed1a = t293;
    *(uint8_t*)0x7fff001fed19 = t294;
    *(uint64_t*)0x7fff001fed18 = v4254;

    // 0x142b15e6d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xc3;
    *(uint8_t*)0x7fff001fed8e = 0x55;
    *(uint8_t*)0x7fff001fed8d = 0x5a;
    *(uint8_t*)0x7fff001fed8c = 0xa0;
    *(uint8_t*)0x7fff001fed8b = 0x8f;
    *(uint8_t*)0x7fff001fed8a = 0xe9;
    *(uint8_t*)0x7fff001fed89 = 0x87;
    *(uint64_t*)0x7fff001fed88 = v4286;

    // 0x142b15e79: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t295;
    *(uint8_t*)0x7fff001fedbe = t296;
    *(uint8_t*)0x7fff001fedbd = t297;
    *(uint8_t*)0x7fff001fedbc = t298;
    *(uint8_t*)0x7fff001fedbb = t299;
    *(uint8_t*)0x7fff001fedba = t300;
    *(uint8_t*)0x7fff001fedb9 = t301;
    *(uint64_t*)0x7fff001fedb8 = v4299;

    // 0x142b15e82: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4312;

    // 0x142b15e8b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t302;
    *(uint8_t*)0x7fff001fee0e = t303;
    *(uint8_t*)0x7fff001fee0d = t304;
    *(uint8_t*)0x7fff001fee0c = t305;
    *(uint8_t*)0x7fff001fee0b = t306;
    *(uint8_t*)0x7fff001fee0a = t307;
    *(uint8_t*)0x7fff001fee09 = t308;
    *(uint64_t*)0x7fff001fee08 = v4325;

    // 0x142b15e97: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t309;
    *(uint8_t*)0x7fff001fed56 = t310;
    *(uint8_t*)0x7fff001fed55 = t311;
    *(uint8_t*)0x7fff001fed54 = t312;
    *(uint8_t*)0x7fff001fed53 = t313;
    *(uint8_t*)0x7fff001fed52 = t314;
    *(uint8_t*)0x7fff001fed51 = t315;
    *(uint64_t*)0x7fff001fed50 = v4338;

    // 0x142b15eae: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t316;
    *(uint8_t*)0x7fff001fee1e = t317;
    *(uint8_t*)0x7fff001fee1d = t318;
    *(uint8_t*)0x7fff001fee1c = t319;
    *(uint8_t*)0x7fff001fee1b = t320;
    *(uint8_t*)0x7fff001fee1a = t321;
    *(uint8_t*)0x7fff001fee19 = t322;
    *(uint64_t*)0x7fff001fee18 = v4353;

    // 0x142b15eba: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t323;
    *(uint8_t*)0x7fff001fed4e = t324;
    *(uint8_t*)0x7fff001fed4d = t325;
    *(uint8_t*)0x7fff001fed4c = t326;
    *(uint8_t*)0x7fff001fed4b = t327;
    *(uint8_t*)0x7fff001fed4a = t328;
    *(uint8_t*)0x7fff001fed49 = t329;
    *(uint64_t*)0x7fff001fed48 = v4366;

    // 0x142b15ec9: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t330;
    *(uint8_t*)0x7fff001fed16 = t331;
    *(uint8_t*)0x7fff001fed15 = t332;
    *(uint8_t*)0x7fff001fed14 = t333;
    *(uint8_t*)0x7fff001fed13 = t334;
    *(uint8_t*)0x7fff001fed12 = t335;
    *(uint8_t*)0x7fff001fed11 = t336;
    *(uint64_t*)0x7fff001fed10 = v4379;

    // 0x142b15ee3: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4396;

    // 0x142b15eea: mov dword ptr [r8 + r13], edi
    *(uint8_t*)0x14033569b = 0x0;
    *(uint8_t*)0x14033569a = 0x0;
    *(uint8_t*)0x140335699 = 0x0;
    *(uint8_t*)0x140335698 = 0x2;
    *(uint32_t*)0x140335698 = 0x2;

    // 0x142b15f27: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x142b16045: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x2c;
    *(uint8_t*)0x7fff001fed76 = 0x60;
    *(uint8_t*)0x7fff001fed75 = 0x29;
    *(uint8_t*)0x7fff001fed74 = 0x13;
    *(uint8_t*)0x7fff001fed73 = 0x9c;
    *(uint8_t*)0x7fff001fed72 = 0x30;
    *(uint8_t*)0x7fff001fed71 = 0xc9;
    *(uint64_t*)0x7fff001fed70 = v4779;

    // 0x142b1604f: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t337;
    *(uint8_t*)0x7fff001fed6e = t338;
    *(uint8_t*)0x7fff001fed6d = t339;
    *(uint8_t*)0x7fff001fed6c = t340;
    *(uint8_t*)0x7fff001fed6b = t341;
    *(uint8_t*)0x7fff001fed6a = t342;
    *(uint8_t*)0x7fff001fed69 = t343;
    *(uint64_t*)0x7fff001fed68 = v4798;

    // 0x142b1609c: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b160a5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b160c1: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4418;

    // 0x142b160c8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x3a;
    *(uint8_t*)0x7fff001fed66 = 0xbb;
    *(uint8_t*)0x7fff001fed65 = 0x19;
    *(uint8_t*)0x7fff001fed64 = 0x1b;
    *(uint8_t*)0x7fff001fed63 = 0xda;
    *(uint8_t*)0x7fff001fed62 = 0xab;
    *(uint8_t*)0x7fff001fed61 = 0xbb;
    *(uint64_t*)0x7fff001fed60 = v4984;

    // 0x142b160dc: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x28;
    *(uint8_t*)0x7fff001fedee = 0x1;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0x61;
    *(uint8_t*)0x7fff001fedeb = 0xec;
    *(uint8_t*)0x7fff001fedea = 0x72;
    *(uint8_t*)0x7fff001fede9 = 0xd6;
    *(uint64_t*)0x7fff001fede8 = v5004;

    // 0x142b161b2: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b161bc: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b161d0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5280;

    // 0x142b16200: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5345;

    // 0x142b162de: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t344;
    *(uint8_t*)0x7fff001fede6 = t345;
    *(uint8_t*)0x7fff001fede5 = t346;
    *(uint8_t*)0x7fff001fede4 = t347;
    *(uint8_t*)0x7fff001fede3 = t348;
    *(uint8_t*)0x7fff001fede2 = t349;
    *(uint8_t*)0x7fff001fede1 = t350;
    *(uint64_t*)0x7fff001fede0 = v5606;

    // 0x142b16331: cmp r10, rax
    *(bytes<0>*)<sym> = t351;

    // 0x142b1633c: and eax, edi
    *(bytes<0>*)<sym> = t352;

    // 0x142b16341: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t353;
    *(uint8_t*)0x7fff001fee2e = t354;
    *(uint8_t*)0x7fff001fee2d = t355;
    *(uint8_t*)0x7fff001fee2c = t356;
    *(uint8_t*)0x7fff001fee2b = t357;
    *(uint8_t*)0x7fff001fee2a = t358;
    *(uint8_t*)0x7fff001fee29 = t359;
    *(uint64_t*)0x7fff001fee28 = v5723;

    // 0x142b16387: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5816;

    // 0x142b1644c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t360;
    *(uint8_t*)0x7fff001fedd6 = t361;
    *(uint8_t*)0x7fff001fedd5 = t362;
    *(uint8_t*)0x7fff001fedd4 = t363;
    *(uint8_t*)0x7fff001fedd3 = t364;
    *(uint8_t*)0x7fff001fedd2 = t365;
    *(uint8_t*)0x7fff001fedd1 = t366;
    *(uint64_t*)0x7fff001fedd0 = v6034;

    // 0x142b164d7: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t367;
    *(uint8_t*)0x7fff001fee06 = t368;
    *(uint8_t*)0x7fff001fee05 = t369;
    *(uint8_t*)0x7fff001fee04 = t370;
    *(uint8_t*)0x7fff001fee03 = t371;
    *(uint8_t*)0x7fff001fee02 = t372;
    *(uint8_t*)0x7fff001fee01 = t373;
    *(uint64_t*)0x7fff001fee00 = v6197;

    // 0x142b1656e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t374;
    *(uint8_t*)0x7fff001fedde = t375;
    *(uint8_t*)0x7fff001feddd = t376;
    *(uint8_t*)0x7fff001feddc = t377;
    *(uint8_t*)0x7fff001feddb = t378;
    *(uint8_t*)0x7fff001fedda = t379;
    *(uint8_t*)0x7fff001fedd9 = t380;
    *(uint64_t*)0x7fff001fedd8 = v6408;

    // 0x142b165c1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t381;
    *(uint8_t*)0x7fff001fee0e = t382;
    *(uint8_t*)0x7fff001fee0d = t383;
    *(uint8_t*)0x7fff001fee0c = t384;
    *(uint8_t*)0x7fff001fee0b = t385;
    *(uint8_t*)0x7fff001fee0a = t386;
    *(uint8_t*)0x7fff001fee09 = t387;
    *(uint64_t*)0x7fff001fee08 = v6511;

    // 0x142b1660c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t388;
    *(uint8_t*)0x7fff001fedbe = t389;
    *(uint8_t*)0x7fff001fedbd = t390;
    *(uint8_t*)0x7fff001fedbc = t391;
    *(uint8_t*)0x7fff001fedbb = t392;
    *(uint8_t*)0x7fff001fedba = t393;
    *(uint8_t*)0x7fff001fedb9 = t394;
    *(uint64_t*)0x7fff001fedb8 = v6591;

    // 0x142b1661e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t395;
    *(uint8_t*)0x7fff001fedb6 = t396;
    *(uint8_t*)0x7fff001fedb5 = t397;
    *(uint8_t*)0x7fff001fedb4 = t398;
    *(uint8_t*)0x7fff001fedb3 = t399;
    *(uint8_t*)0x7fff001fedb2 = t400;
    *(uint8_t*)0x7fff001fedb1 = t401;
    *(uint64_t*)0x7fff001fedb0 = v6624;

    // 0x142b16696: or r12d, esi
    *(bytes<0>*)<sym> = t402;

    // 0x142b16699: cmp rax, r10
    *(bytes<0>*)<sym> = v6750;

    // 0x142b1669c: adc r15d, esi
    *(bytes<0>*)<sym> = t403;

    // 0x142b166a2: cmp rax, rdx
    *(bytes<0>*)<sym> = v6750;

    // 0x142b166a5: sbb r15d, r12d
    *(bytes<0>*)<sym> = t404;

    // 0x142b166bd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t405;
    *(uint8_t*)0x7fff001fee1e = t406;
    *(uint8_t*)0x7fff001fee1d = t407;
    *(uint8_t*)0x7fff001fee1c = t408;
    *(uint8_t*)0x7fff001fee1b = t409;
    *(uint8_t*)0x7fff001fee1a = t410;
    *(uint8_t*)0x7fff001fee19 = t411;
    *(uint64_t*)0x7fff001fee18 = v6850;

    // 0x142b16816: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t412;
    *(uint8_t*)0x7fff001fee46 = t413;
    *(uint8_t*)0x7fff001fee45 = t414;
    *(uint8_t*)0x7fff001fee44 = t415;
    *(uint8_t*)0x7fff001fee43 = t416;
    *(uint8_t*)0x7fff001fee42 = t417;
    *(uint8_t*)0x7fff001fee41 = t418;
    *(uint64_t*)0x7fff001fee40 = v7287;

    // 0x142b1681e: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t419;
    *(uint8_t*)0x7fff001fee4e = t420;
    *(uint8_t*)0x7fff001fee4d = t421;
    *(uint8_t*)0x7fff001fee4c = t422;
    *(uint8_t*)0x7fff001fee4b = t423;
    *(uint8_t*)0x7fff001fee4a = t424;
    *(uint8_t*)0x7fff001fee49 = t425;
    *(uint64_t*)0x7fff001fee48 = v7300;

    // 0x142b16827: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t426;
    *(uint8_t*)0x7fff001fee76 = t427;
    *(uint8_t*)0x7fff001fee75 = t428;
    *(uint8_t*)0x7fff001fee74 = t429;
    *(uint8_t*)0x7fff001fee73 = t430;
    *(uint8_t*)0x7fff001fee72 = t431;
    *(uint8_t*)0x7fff001fee71 = t432;
    *(uint64_t*)0x7fff001fee70 = v7313;

    // 0x142b16830: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t433;
    *(uint8_t*)0x7fff001fee8e = t434;
    *(uint8_t*)0x7fff001fee8d = t435;
    *(uint8_t*)0x7fff001fee8c = t436;
    *(uint8_t*)0x7fff001fee8b = t437;
    *(uint8_t*)0x7fff001fee8a = t438;
    *(uint8_t*)0x7fff001fee89 = t439;
    *(uint64_t*)0x7fff001fee88 = v7326;

    // 0x142b16839: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t440;
    *(uint8_t*)0x7fff001fee96 = t441;
    *(uint8_t*)0x7fff001fee95 = t442;
    *(uint8_t*)0x7fff001fee94 = t443;
    *(uint8_t*)0x7fff001fee93 = t444;
    *(uint8_t*)0x7fff001fee92 = t445;
    *(uint8_t*)0x7fff001fee91 = t446;
    *(uint64_t*)0x7fff001fee90 = v7339;

    // 0x142b1683e: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t447;
    *(uint8_t*)0x7fff001feece = t448;
    *(uint8_t*)0x7fff001feecd = t449;
    *(uint8_t*)0x7fff001feecc = t450;
    *(uint8_t*)0x7fff001feecb = t451;
    *(uint8_t*)0x7fff001feeca = t452;
    *(uint8_t*)0x7fff001feec9 = t453;
    *(uint64_t*)0x7fff001feec8 = v6708;

    // 0x142b1684a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t454;
    *(uint8_t*)0x7fff001fef2e = t455;
    *(uint8_t*)0x7fff001fef2d = t456;
    *(uint8_t*)0x7fff001fef2c = t457;
    *(uint8_t*)0x7fff001fef2b = t458;
    *(uint8_t*)0x7fff001fef2a = t459;
    *(uint8_t*)0x7fff001fef29 = t460;
    *(uint64_t*)0x7fff001fef28 = v7363;

    // 0x142b16852: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t461;
    *(uint8_t*)0x7fff001fef36 = t462;
    *(uint8_t*)0x7fff001fef35 = t463;
    *(uint8_t*)0x7fff001fef34 = t464;
    *(uint8_t*)0x7fff001fef33 = t465;
    *(uint8_t*)0x7fff001fef32 = t466;
    *(uint8_t*)0x7fff001fef31 = t467;
    *(uint64_t*)0x7fff001fef30 = v7046;

    // 0x142b16861: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t468;
    *(uint8_t*)0x7fff001fef46 = t469;
    *(uint8_t*)0x7fff001fef45 = t470;
    *(uint8_t*)0x7fff001fef44 = t471;
    *(uint8_t*)0x7fff001fef43 = t472;
    *(uint8_t*)0x7fff001fef42 = t473;
    *(uint8_t*)0x7fff001fef41 = t474;
    *(uint64_t*)0x7fff001fef40 = v7387;

    // 0x142b16884: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t475;
    *(uint8_t*)0x7fff001fef66 = t476;
    *(uint8_t*)0x7fff001fef65 = t477;
    *(uint8_t*)0x7fff001fef64 = t478;
    *(uint8_t*)0x7fff001fef63 = t479;
    *(uint8_t*)0x7fff001fef62 = t480;
    *(uint8_t*)0x7fff001fef61 = t481;
    *(uint64_t*)0x7fff001fef60 = v7430;

    // 0x142b168a1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7465;

    // 0x142b16908: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t482;
    *(uint8_t*)0x7fff001fefde = t483;
    *(uint8_t*)0x7fff001fefdd = t484;
    *(uint8_t*)0x7fff001fefdc = t485;
    *(uint8_t*)0x7fff001fefdb = t486;
    *(uint8_t*)0x7fff001fefda = t487;
    *(uint8_t*)0x7fff001fefd9 = t488;
    *(uint64_t*)0x7fff001fefd8 = v7580;

    // 0x1403ab2fd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x1403ab302;

    // 0x1403ab30a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x1403ab30e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t489;
    *(uint8_t*)0x7fff001feff6 = t490;
    *(uint8_t*)0x7fff001feff5 = t491;
    *(uint8_t*)0x7fff001feff4 = t492;
    *(uint8_t*)0x7fff001feff3 = t493;
    *(uint8_t*)0x7fff001feff2 = t494;
    *(uint8_t*)0x7fff001feff1 = t495;
    *(uint64_t*)0x7fff001feff0 = v7849;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t496;
    *(uint8_t*)0x7fff001fefee = t497;
    *(uint8_t*)0x7fff001fefed = t498;
    *(uint8_t*)0x7fff001fefec = t499;
    *(uint8_t*)0x7fff001fefeb = t500;
    *(uint8_t*)0x7fff001fefea = t501;
    *(uint8_t*)0x7fff001fefe9 = t502;
    *(uint64_t*)0x7fff001fefe8 = v7857;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t503;
    *(uint8_t*)0x7fff001fefe6 = t504;
    *(uint8_t*)0x7fff001fefe5 = t505;
    *(uint8_t*)0x7fff001fefe4 = t506;
    *(uint8_t*)0x7fff001fefe3 = t507;
    *(uint8_t*)0x7fff001fefe2 = t508;
    *(uint8_t*)0x7fff001fefe1 = t509;
    *(uint64_t*)0x7fff001fefe0 = v7889;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t510;
    *(uint8_t*)0x7fff001fefde = t511;
    *(uint8_t*)0x7fff001fefdd = t512;
    *(uint8_t*)0x7fff001fefdc = t513;
    *(uint8_t*)0x7fff001fefdb = t514;
    *(uint8_t*)0x7fff001fefda = t515;
    *(uint8_t*)0x7fff001fefd9 = t516;
    *(uint64_t*)0x7fff001fefd8 = v7887;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;
```
