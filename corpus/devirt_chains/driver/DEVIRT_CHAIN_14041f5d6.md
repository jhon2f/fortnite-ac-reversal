# Devirtualized pseudocode — chain driver_14041f5d6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041f5d6` |
| seed | `0xc132e1759f07da90` |
| insns_emulated | `3690` |
| expected_insns | `995` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x438c3b04d907a044` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 980 |
| raw mem_writes | 6337 |
| stmts after lifting | 2199 |
| constant-only writes before fold | 1274 |
| constant-only writes after fold  | 1274 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 663 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x4be40953cd054f40
   rcx = 0xe92ec74f77d735f6
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x438c3b04d907a046
```

## CSE common sub-expressions

```
    t1 = (v2919 ^ v2055)
    t2 = zext<?>(v3080)
    t3 = zext<?>(v4398)
    t4 = (v4360 * v4399)
    t5 = (v4388 + v4417)
    t6 = (v4473 ^ v4469)
    t7 = (v4475 * v4469)
    t8 = (v4486 >> 0x3c)
    t9 = (v4495 >> 0x20)
   t10 = (v4497 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
   t11 = (v4504 ^ v4482)
   t12 = (v4520 ^ v4518)
   t13 = (v4522 * v4518)
   t14 = (v4533 >> 0x3c)
   t15 = (v4542 >> 0x20)
   t16 = (v4544 >> (zext<64>(extract<7:0>(v4535)) & 0x3f))
   t17 = (v4511 * v4469)
   t18 = (v4551 ^ v4529)
   t19 = (v4562 * v4518)
   t20 = (v4558 ^ v4569)
   t21 = (v4582 ^ v4580)
   t22 = (v4584 * v4580)
   t23 = (v4595 >> 0x3c)
   t24 = (v4615 >> 0x20)
   t25 = (v4617 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
   t26 = (v4631 + v4573)
   t27 = (v4624 ^ v4591)
   t28 = (v4641 * v4580)
   t29 = (v4648 ^ v4569)
   t30 = (v4659 ^ v4652)
   t31 = (v4670 ^ v4668)
   t32 = (v4672 * v4668)
   t33 = (v4683 >> 0x3c)
   t34 = (v4692 >> 0x20)
   t35 = (v4694 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
   t36 = (v4701 ^ v4679)
   t37 = (v4708 * v4668)
   t38 = (v4715 ^ v4569)
   t39 = (v4726 ^ v4719)
   t40 = (v4728 | v4661)
   t41 = concat(0x0, ((v4845 == 1) ? 0x1 : 0x0))
   t42 = (v4471 ^ v4849)
   t43 = (v4851 * v4849)
   t44 = (v4862 >> 0x3c)
   t45 = (v4871 >> 0x20)
   t46 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
   t47 = (v4880 ^ v4858)
   t48 = (v4887 * v4849)
   t49 = (v4894 ^ v4569)
   t50 = concat(0x0, ((v4920 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4972)
   t52 = (v4633 * v4973)
   t53 = (v5388 - v5053)
   t54 = (v5398 + v5390)
   t55 = -(v5609)
   t56 = (v5611 - v5632)
   t57 = (v5664 + v5656)
   t58 = (v5850 - v5412)
   t59 = (v5852 - v5632)
   t60 = (v5860 - v5674)
   t61 = (v5876 + v5868)
   t62 = concat(extract<63:8>(v5886), (extract<7:0>(v4398) & 0x1))
   t63 = (v5656 - v5674)
   t64 = (v5915 + v5907)
   t65 = (v5412 + v2974)
   t66 = (v5925 + v5632)
   t67 = (v5933 + v5674)
   t68 = zext<?>(v5958)
   t69 = (v5917 * v5959)
   t70 = (v5949 + v5961)
   t71 = (v5975 * v5977)
   t72 = (v5983 * v5977)
   t73 = (v5989 * v5985)
   t74 = (v5991 + v5979)
   t75 = (v6003 * v5985)
   t76 = (v6009 * v5977)
   t77 = (v6011 + v6005)
   t78 = (v6047 * v6045)
   t79 = (v6049 + v2956)
   t80 = (v6061 * v5977)
   t81 = (v6067 * v5977)
   t82 = (v6053 + v6037)
   t83 = (v6063 + v6037)
   t84 = (v6074 + v6037)
   t85 = (v6029 + v6080)
   t86 = (v6084 - v6080)
   t87 = (v6092 - v6080)
   t88 = (v6100 - v6080)
   t89 = (v6108 + v6142)
   t90 = (v6124 - v6142)
   t91 = (v6132 - v6142)
   t92 = (v6184 * v5965)
   t93 = (v6192 + v6176)
   t94 = (v6226 | v6140)
   t95 = (0x4308 + (v6289 + v5967))
   t96 = (v6388 * v6381)
   t97 = (v6394 + v6390)
   t98 = (v6396 * v3000)
   t99 = (v6520 * v6381)
  t100 = (v6526 + v6522)
  t101 = (v6528 * v3028)
  t102 = (v6840 + v3054)
  t103 = (v6842 + v6836)
  t104 = (v6880 | v5167)
  t105 = (v6887 | v6860)
  t106 = (v6905 | v6894)
  t107 = (v6912 * v6850)
  t108 = (v6925 + v6919)
  t109 = (v7005 * v4973)
  t110 = -(v7007)
  t111 = (v7047 * v7041)
  t112 = (v7049 - v7033)
  t113 = (v7003 - v7033)
  t114 = -(v7033)
  t115 = (v7069 + v7093)
  t116 = (v7061 - v7093)
  t117 = (v7077 - v7093)
  t118 = (v7097 + v7123)
  t119 = (v7113 - v7123)
  t120 = (v7135 * v6255)
  t121 = (v7143 + v7127)
  t122 = (v7285 + v7249)
  t123 = (v7295 - v7321)
  t124 = (v7333 + v7325)
  t125 = (v7243 + v7321)
  t126 = (v7343 + v7363)
  t127 = -(v7363)
  t128 = (v7375 * v6226)
  t129 = (v7383 + v7367)
  t130 = (v7442 * v7488)
  t131 = (v7480 + v7490)
  t132 = (v7513 * v7515)
  t133 = (v7521 * v7515)
  t134 = (v7527 + v7523)
  t135 = (v7541 - v7551)
  t136 = (v7565 + v7555)
  t137 = (v7555 - v7575)
  t138 = (v7587 + v7579)
  t139 = (v7611 + v7601)
  t140 = (v7613 * v7488)
  t141 = (v7517 + v3015)
  t142 = (v7633 + v7563)
  t143 = (v7641 + v7575)
  t144 = (v7657 + v7621)
  t145 = (v7673 + v7665)
  t146 = (v7675 + v6291)
  t147 = (v7845 * v7843)
  t148 = (v7851 >> 0x20)
  t149 = (v7860 >> 0x3c)
  t150 = (v7853 >> (zext<64>(extract<7:0>(v7862)) & 0x3f))
  t151 = (v7869 ^ v7847)
  t152 = (v7876 * v7843)
  t153 = (v7883 ^ v7841)
  t154 = (v7894 * v7887)
  t155 = (v7900 ^ v7841)
  t156 = (v7902 ^ v7896)
  t157 = (v7916 * v7887)
  t158 = (v7922 ^ v7918)
  t159 = (v7931 * v7887)
  t160 = (v7937 - v7933)
  t161 = extract<63:56>(v2048)
  t162 = extract<55:48>(v2048)
  t163 = extract<47:40>(v2048)
  t164 = extract<39:32>(v2048)
  t165 = extract<31:24>(v2048)
  t166 = extract<23:16>(v2048)
  t167 = extract<15:8>(v2048)
  t168 = extract<63:56>(v2050)
  t169 = extract<55:48>(v2050)
  t170 = extract<47:40>(v2050)
  t171 = extract<39:32>(v2050)
  t172 = extract<31:24>(v2050)
  t173 = extract<23:16>(v2050)
  t174 = extract<15:8>(v2050)
  t175 = extract<63:56>(v2054)
  t176 = extract<55:48>(v2054)
  t177 = extract<47:40>(v2054)
  t178 = extract<39:32>(v2054)
  t179 = extract<31:24>(v2054)
  t180 = extract<23:16>(v2054)
  t181 = extract<15:8>(v2054)
  t182 = extract<63:56>(v2058)
  t183 = extract<55:48>(v2058)
  t184 = extract<47:40>(v2058)
  t185 = extract<39:32>(v2058)
  t186 = extract<31:24>(v2058)
  t187 = extract<23:16>(v2058)
  t188 = extract<15:8>(v2058)
  t189 = extract<63:56>(v2056)
  t190 = extract<55:48>(v2056)
  t191 = extract<47:40>(v2056)
  t192 = extract<39:32>(v2056)
  t193 = extract<31:24>(v2056)
  t194 = extract<23:16>(v2056)
  t195 = extract<15:8>(v2056)
  t196 = extract<63:56>(v2051)
  t197 = extract<55:48>(v2051)
  t198 = extract<47:40>(v2051)
  t199 = extract<39:32>(v2051)
  t200 = extract<31:24>(v2051)
  t201 = extract<23:16>(v2051)
  t202 = extract<15:8>(v2051)
  t203 = extract<63:56>(v2053)
  t204 = extract<55:48>(v2053)
  t205 = extract<47:40>(v2053)
  t206 = extract<39:32>(v2053)
  t207 = extract<31:24>(v2053)
  t208 = extract<23:16>(v2053)
  t209 = extract<15:8>(v2053)
  t210 = extract<63:56>(v2055)
  t211 = extract<55:48>(v2055)
  t212 = extract<47:40>(v2055)
  t213 = extract<39:32>(v2055)
  t214 = extract<31:24>(v2055)
  t215 = extract<23:16>(v2055)
  t216 = extract<15:8>(v2055)
  t217 = extract<63:56>(v2057)
  t218 = extract<55:48>(v2057)
  t219 = extract<47:40>(v2057)
  t220 = extract<39:32>(v2057)
  t221 = extract<31:24>(v2057)
  t222 = extract<23:16>(v2057)
  t223 = extract<15:8>(v2057)
  t224 = extract<63:56>(v2403)
  t225 = extract<55:48>(v2403)
  t226 = extract<47:40>(v2403)
  t227 = extract<39:32>(v2403)
  t228 = extract<31:24>(v2403)
  t229 = extract<23:16>(v2403)
  t230 = extract<15:8>(v2403)
  t231 = extract<63:56>(v2059)
  t232 = extract<55:48>(v2059)
  t233 = extract<47:40>(v2059)
  t234 = extract<39:32>(v2059)
  t235 = extract<31:24>(v2059)
  t236 = extract<23:16>(v2059)
  t237 = extract<15:8>(v2059)
  t238 = extract<63:56>(v2049)
  t239 = extract<55:48>(v2049)
  t240 = extract<47:40>(v2049)
  t241 = extract<39:32>(v2049)
  t242 = extract<31:24>(v2049)
  t243 = extract<23:16>(v2049)
  t244 = extract<15:8>(v2049)
  t245 = extract<63:56>(v2956)
  t246 = extract<55:48>(v2956)
  t247 = extract<47:40>(v2956)
  t248 = extract<39:32>(v2956)
  t249 = extract<31:24>(v2956)
  t250 = extract<23:16>(v2956)
  t251 = extract<15:8>(v2956)
  t252 = extract<63:56>(v2987)
  t253 = extract<55:48>(v2987)
  t254 = extract<47:40>(v2987)
  t255 = extract<39:32>(v2987)
  t256 = extract<31:24>(v2987)
  t257 = extract<23:16>(v2987)
  t258 = extract<15:8>(v2987)
  t259 = extract<63:56>(v3000)
  t260 = extract<55:48>(v3000)
  t261 = extract<47:40>(v3000)
  t262 = extract<39:32>(v3000)
  t263 = extract<31:24>(v3000)
  t264 = extract<23:16>(v3000)
  t265 = extract<15:8>(v3000)
  t266 = extract<63:56>(v3028)
  t267 = extract<55:48>(v3028)
  t268 = extract<47:40>(v3028)
  t269 = extract<39:32>(v3028)
  t270 = extract<31:24>(v3028)
  t271 = extract<23:16>(v3028)
  t272 = extract<15:8>(v3028)
  t273 = extract<63:56>(v3054)
  t274 = extract<55:48>(v3054)
  t275 = extract<47:40>(v3054)
  t276 = extract<39:32>(v3054)
  t277 = extract<31:24>(v3054)
  t278 = extract<23:16>(v3054)
  t279 = extract<15:8>(v3054)
  t280 = extract<63:56>(v3067)
  t281 = extract<55:48>(v3067)
  t282 = extract<47:40>(v3067)
  t283 = extract<39:32>(v3067)
  t284 = extract<31:24>(v3067)
  t285 = extract<23:16>(v3067)
  t286 = extract<15:8>(v3067)
  t287 = extract<31:0>(v2059)
  t288 = extract<63:56>(v3081)
  t289 = extract<55:48>(v3081)
  t290 = extract<47:40>(v3081)
  t291 = extract<39:32>(v3081)
  t292 = extract<63:56>(v3094)
  t293 = extract<55:48>(v3094)
  t294 = extract<47:40>(v3094)
  t295 = extract<39:32>(v3094)
  t296 = extract<31:24>(v3094)
  t297 = extract<23:16>(v3094)
  t298 = extract<15:8>(v3094)
  t299 = (v3080 >> 0x1f)
  t300 = extract<63:56>(v4399)
  t301 = extract<55:48>(v4399)
  t302 = extract<47:40>(v4399)
  t303 = extract<39:32>(v4399)
  t304 = extract<31:24>(v4398)
  t305 = extract<23:16>(v4398)
  t306 = extract<15:8>(v4398)
  t307 = extract<63:56>(v4816)
  t308 = extract<55:48>(v4816)
  t309 = extract<47:40>(v4816)
  t310 = extract<39:32>(v4816)
  t311 = extract<31:24>(v4816)
  t312 = extract<23:16>(v4816)
  t313 = extract<15:8>(v4816)
  t314 = (v4898 - v4905)
  t315 = (extract<31:0>(v4928) & extract<31:0>(v4847))
  t316 = extract<63:56>(v4973)
  t317 = extract<55:48>(v4973)
  t318 = extract<47:40>(v4973)
  t319 = extract<39:32>(v4973)
  t320 = extract<31:24>(v4972)
  t321 = extract<23:16>(v4972)
  t322 = extract<15:8>(v4972)
  t323 = (extract<7:0>(v4398) & 0x1)
  t324 = zext<?>(v5957)
  t325 = extract<63:56>(v6226)
  t326 = extract<55:48>(v6226)
  t327 = extract<47:40>(v6226)
  t328 = extract<39:32>(v6226)
  t329 = extract<31:24>(v5958)
  t330 = extract<23:16>(v5958)
  t331 = extract<15:8>(v5958)
  t332 = extract<63:56>(v5965)
  t333 = extract<55:48>(v5965)
  t334 = extract<47:40>(v5965)
  t335 = extract<39:32>(v5965)
  t336 = extract<63:56>(v6255)
  t337 = extract<55:48>(v6255)
  t338 = extract<47:40>(v6255)
  t339 = extract<39:32>(v6255)
  t340 = extract<31:24>(v6255)
  t341 = extract<23:16>(v6255)
  t342 = extract<15:8>(v6255)
  t343 = extract<63:56>(v6291)
  t344 = extract<55:48>(v6291)
  t345 = extract<47:40>(v6291)
  t346 = extract<39:32>(v6291)
  t347 = extract<31:24>(v6291)
  t348 = extract<23:16>(v6291)
  t349 = extract<15:8>(v6291)
  t350 = extract<63:56>(v6196)
  t351 = extract<55:48>(v6196)
  t352 = extract<47:40>(v6196)
  t353 = extract<39:32>(v6196)
  t354 = extract<31:24>(v6196)
  t355 = extract<23:16>(v6196)
  t356 = extract<15:8>(v6196)
  t357 = extract<63:56>(v6404)
  t358 = extract<55:48>(v6404)
  t359 = extract<47:40>(v6404)
  t360 = extract<39:32>(v6404)
  t361 = extract<31:24>(v6404)
  t362 = extract<23:16>(v6404)
  t363 = extract<15:8>(v6404)
  t364 = extract<63:56>(v6536)
  t365 = extract<55:48>(v6536)
  t366 = extract<47:40>(v6536)
  t367 = extract<39:32>(v6536)
  t368 = extract<31:24>(v6536)
  t369 = extract<23:16>(v6536)
  t370 = extract<15:8>(v6536)
  t371 = extract<63:56>(v6976)
  t372 = extract<55:48>(v6976)
  t373 = extract<47:40>(v6976)
  t374 = extract<39:32>(v6976)
  t375 = extract<31:24>(v6976)
  t376 = extract<23:16>(v6976)
  t377 = extract<15:8>(v6976)
  t378 = extract<63:56>(v7147)
  t379 = extract<55:48>(v7147)
  t380 = extract<47:40>(v7147)
  t381 = extract<39:32>(v7147)
  t382 = extract<31:24>(v7147)
  t383 = extract<23:16>(v7147)
  t384 = extract<15:8>(v7147)
  t385 = extract<63:56>(v7387)
  t386 = extract<55:48>(v7387)
  t387 = extract<47:40>(v7387)
  t388 = extract<39:32>(v7387)
  t389 = extract<31:24>(v7387)
  t390 = extract<23:16>(v7387)
  t391 = extract<15:8>(v7387)
  t392 = extract<63:56>(v7494)
  t393 = extract<55:48>(v7494)
  t394 = extract<47:40>(v7494)
  t395 = extract<39:32>(v7494)
  t396 = extract<31:24>(v7494)
  t397 = extract<23:16>(v7494)
  t398 = extract<15:8>(v7494)
  t399 = extract<63:56>(v7737)
  t400 = extract<55:48>(v7737)
  t401 = extract<47:40>(v7737)
  t402 = extract<39:32>(v7737)
  t403 = extract<31:24>(v7737)
  t404 = extract<23:16>(v7737)
  t405 = extract<15:8>(v7737)
  t406 = extract<63:56>(v7769)
  t407 = extract<55:48>(v7769)
  t408 = extract<47:40>(v7769)
  t409 = extract<39:32>(v7769)
  t410 = extract<31:24>(v7769)
  t411 = extract<23:16>(v7769)
  t412 = extract<15:8>(v7769)
  t413 = extract<63:56>(v7767)
  t414 = extract<55:48>(v7767)
  t415 = extract<47:40>(v7767)
  t416 = extract<39:32>(v7767)
  t417 = extract<31:24>(v7767)
  t418 = extract<23:16>(v7767)
  t419 = extract<15:8>(v7767)
  t420 = extract<7:0>(v7933)
  t421 = (0x2 * extract<7:0>(v7933))
  t422 = (0x3 * extract<7:0>(v7933))
  t423 = (0x4 * extract<7:0>(v7933))
  t424 = (0x5 * extract<7:0>(v7933))
  t425 = (0x6 * extract<7:0>(v7933))
  t426 = (0x7 * extract<7:0>(v7933))
  t427 = (0x8 * extract<7:0>(v7933))
  t428 = (0x9 * extract<7:0>(v7933))
  t429 = (0xa * extract<7:0>(v7933))
  t430 = (0xb * extract<7:0>(v7933))
  t431 = (0xc * extract<7:0>(v7933))
  t432 = (0xd * extract<7:0>(v7933))
  t433 = (0xe * extract<7:0>(v7933))
  t434 = (0xf * extract<7:0>(v7933))
  t435 = (0x10 * extract<7:0>(v7933))
  t436 = (0x11 * extract<7:0>(v7933))
  t437 = (0x12 * extract<7:0>(v7933))
  t438 = (0x13 * extract<7:0>(v7933))
  t439 = (0x14 * extract<7:0>(v7933))
  t440 = (0x15 * extract<7:0>(v7933))
  t441 = (0x16 * extract<7:0>(v7933))
  t442 = (0x17 * extract<7:0>(v7933))
  t443 = (0x18 * extract<7:0>(v7933))
  t444 = (0x19 * extract<7:0>(v7933))
  t445 = (0x1a * extract<7:0>(v7933))
  t446 = (0x1b * extract<7:0>(v7933))
  t447 = (0x1c * extract<7:0>(v7933))
  t448 = (0x1d * extract<7:0>(v7933))
  t449 = (0x1e * extract<7:0>(v7933))
  t450 = (0x1f * extract<7:0>(v7933))
  t451 = (0x20 * extract<7:0>(v7933))
  t452 = (0x21 * extract<7:0>(v7933))
  t453 = (0x22 * extract<7:0>(v7933))
  t454 = (0x23 * extract<7:0>(v7933))
  t455 = (0x24 * extract<7:0>(v7933))
  t456 = (0x25 * extract<7:0>(v7933))
  t457 = (0x26 * extract<7:0>(v7933))
  t458 = (0x27 * extract<7:0>(v7933))
  t459 = (0x28 * extract<7:0>(v7933))
  t460 = (0x29 * extract<7:0>(v7933))
  t461 = (0x2a * extract<7:0>(v7933))
  t462 = (0x2b * extract<7:0>(v7933))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410e76c7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416379b7: mov rbp, rsp
    rbp = v2770;

    // 0x1416379cd: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1416379f0: mov rcx, rax
    rcx = v2816;

    // 0x1416379fa: mov rsi, rax
    rsi = v2816;

    // 0x1416379fd: mov r8, rax
    r8 = v2816;

    // 0x141637a0d: mov rdi, rsi
    rdi = v2837;

    // 0x141637a2d: mov r11, rsi
    r11 = v2902;

    // 0x141637a4e: mov rdx, r10
    rdx = v2906;

    // 0x141637a51: mov rbx, r10
    rbx = v2906;

    // 0x141637a57: imul rdx, r11
    rdx = v2931;

    // 0x141637a5b: mov r14, r11
    r14 = v2904;

    // 0x141637a62: xor rsi, qword ptr [r12 + 0x100]
    rsi = t1;

    // 0x141637a6e: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141637a79: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141637a82: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141637a8e: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141637a96: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141637aa5: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x141637ab1: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141637abd: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x141637acc: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x141637adb: mov r10d, dword ptr [r12 + 0x158]
    r10 = t2;

    // 0x141637ae7: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x141637af9: mov r10, r8
    r10 = v2835;

    // 0x141637b07: mov r11, r9
    r11 = v2820;

    // 0x141637b10: mov r9, rdi
    r9 = v2861;

    // 0x141637b40: mov rdx, rax
    rdx = v3205;

    // 0x141637b51: mov r8, rbx
    r8 = v2929;

    // 0x141637b57: add rdi, rdx
    rdi = v3169;

    // 0x141637b5a: sub r8, rdx
    r8 = v3234;

    // 0x141637b5d: imul r8, r14
    r8 = v3250;

    // 0x141637b8a: mov rdi, r8
    rdi = v3262;

    // 0x141637b8d: sub rcx, r8
    rcx = v3333;

    // 0x141637baa: mov r9, rdi
    r9 = v3335;

    // 0x141637bad: mov rbx, rdi
    rbx = v3335;

    // 0x141637bb0: xor r9, r8
    r9 = v3378;

    // 0x141637bb7: mov rcx, r9
    rcx = v3391;

    // 0x141637bbe: mov rdi, r9
    rdi = v3391;

    // 0x141637bc5: shr rdi, cl
    rdi = v3406;

    // 0x141637bd5: mov r11, rbx
    r11 = v3382;

    // 0x141637bd8: xor r11, r10
    r11 = v3427;

    // 0x141637bdf: mov rcx, r11
    rcx = v3438;

    // 0x141637be6: mov r9, r11
    r9 = v3438;

    // 0x141637c08: mov r10, rbx
    r10 = v3382;

    // 0x141637c0b: xor r10, r8
    r10 = v3489;

    // 0x141637c12: mov rcx, r10
    rcx = v3500;

    // 0x141637c19: mov r11, r10
    r11 = v3500;

    // 0x141637c30: mov r14, rcx
    r14 = v3531;

    // 0x141637c62: mov r11, rbx
    r11 = v3382;

    // 0x141637c6c: mov r9, rbx
    r9 = v3382;

    // 0x141637c6f: xor r9, r8
    r9 = v3589;

    // 0x141637c76: mov rcx, r9
    rcx = v3613;

    // 0x141637c7d: mov r10, r9
    r10 = v3613;

    // 0x141637cc7: add rdi, r11
    rdi = v3726;

    // 0x141637cd7: mov r14, r8
    r14 = v3736;

    // 0x141637ce1: mov rcx, r14
    rcx = v3749;

    // 0x141637ce8: mov r9, r14
    r9 = v3749;

    // 0x141637d10: mov r11, r8
    r11 = v3736;

    // 0x141637d1a: mov rcx, r11
    rcx = v3820;

    // 0x141637d21: mov rbx, r11
    rbx = v3820;

    // 0x141637d4c: mov rbx, r8
    rbx = v3736;

    // 0x141637d56: mov rcx, rbx
    rcx = v3887;

    // 0x141637d5d: mov r14, rbx
    r14 = v3887;

    // 0x141637d8f: mov rcx, r8
    rcx = v3952;

    // 0x141637d96: mov r14, r8
    r14 = v3952;

    // 0x141637dba: or rax, r15
    rax = v3780;

    // 0x141637eab: mov rcx, qword ptr [rbp - 8]
    rcx = v3081;

    // 0x141637eaf: shr ecx, 0x1f
    rcx = t3;

    // 0x141637eb6: imul r8, rcx
    r8 = t4;

    // 0x141637eba: add rdx, r8
    rdx = t5;

    // 0x141637ebd: mov r11, rdx
    r11 = v4421;

    // 0x141637eef: mov r13, qword ptr [rbp - 0x60]
    r13 = v3028;

    // 0x141637ef3: mov rdi, r13
    rdi = v4471;

    // 0x141637ef6: xor rdi, r8
    rdi = t6;

    // 0x141637ef9: imul rdi, r8
    rdi = t7;

    // 0x141637efd: mov rcx, rdi
    rcx = v4482;

    // 0x141637f00: shr rcx, 0x3c
    rcx = t8;

    // 0x141637f04: mov rsi, rdi
    rsi = v4482;

    // 0x141637f07: shr rsi, 0x20
    rsi = t9;

    // 0x141637f0b: shr rsi, cl
    rsi = t10;

    // 0x141637f0e: xor rsi, rdi
    rsi = t11;

    // 0x141637f1b: mov r14, r13
    r14 = v4471;

    // 0x141637f1e: xor r14, r9
    r14 = t12;

    // 0x141637f21: imul r14, r9
    r14 = t13;

    // 0x141637f25: mov rcx, r14
    rcx = v4529;

    // 0x141637f28: shr rcx, 0x3c
    rcx = t14;

    // 0x141637f2c: mov rdi, r14
    rdi = v4529;

    // 0x141637f2f: shr rdi, 0x20
    rdi = t15;

    // 0x141637f33: shr rdi, cl
    rdi = t16;

    // 0x141637f36: imul rsi, r8
    rsi = t17;

    // 0x141637f3a: xor rdi, r14
    rdi = t18;

    // 0x141637f3d: imul rdi, r9
    rdi = t19;

    // 0x141637f41: xor rsi, rdi
    rsi = t20;

    // 0x141637f4e: mov r14, r13
    r14 = v4471;

    // 0x141637f51: xor r14, r8
    r14 = t21;

    // 0x141637f54: imul r14, r8
    r14 = t22;

    // 0x141637f58: mov rcx, r14
    rcx = v4591;

    // 0x141637f5b: shr rcx, 0x3c
    rcx = t23;

    // 0x141637f66: mov r12, r14
    r12 = v4591;

    // 0x141637f69: shr r12, 0x20
    r12 = t24;

    // 0x141637f6d: shr r12, cl
    r12 = t25;

    // 0x141637f7a: add r9, rsi
    r9 = t26;

    // 0x141637f7d: xor r12, r14
    r12 = t27;

    // 0x141637f80: imul r12, r8
    r12 = t28;

    // 0x141637f84: xor r12, rdi
    r12 = t29;

    // 0x141637f91: xor r14, r12
    r14 = t30;

    // 0x141637f9e: mov r8, r13
    r8 = v4471;

    // 0x141637fa1: xor r8, rsi
    r8 = t31;

    // 0x141637fa4: imul r8, rsi
    r8 = t32;

    // 0x141637fa8: mov rcx, r8
    rcx = v4679;

    // 0x141637fab: shr rcx, 0x3c
    rcx = t33;

    // 0x141637faf: mov r12, r8
    r12 = v4679;

    // 0x141637fb2: shr r12, 0x20
    r12 = t34;

    // 0x141637fb6: shr r12, cl
    r12 = t35;

    // 0x141637fb9: xor r12, r8
    r12 = t36;

    // 0x141637fbc: imul r12, rsi
    r12 = t37;

    // 0x141637fc0: xor r12, rdi
    r12 = t38;

    // 0x141637fcd: xor rcx, r12
    rcx = t39;

    // 0x141637fec: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3314;

    // 0x141637ff0: imul rsi, rax
    rsi = v4780;

    // 0x141637ff4: mov r15, rax
    r15 = v4773;

    // 0x141637ffb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3296;

    // 0x141638005: mov r12, rsi
    r12 = v4782;

    // 0x141638008: mov rax, qword ptr [rbp - 0x28]
    rax = v2904;

    // 0x14163800c: imul r10, rax
    r10 = v4800;

    // 0x141638010: imul r11, rax
    r11 = v4429;

    // 0x14163801b: mov r11, rax
    r11 = v4810;

    // 0x141638020: or rcx, r14
    rcx = t40;

    // 0x141638023: sete sil
    rsi = t41;

    // 0x141638031: xor r13, r8
    r13 = t42;

    // 0x141638034: imul r13, r8
    r13 = t43;

    // 0x141638038: mov rcx, r13
    rcx = v4858;

    // 0x14163803b: shr rcx, 0x3c
    rcx = t44;

    // 0x14163803f: mov r14, r13
    r14 = v4858;

    // 0x141638042: shr r14, 0x20
    r14 = t45;

    // 0x141638046: shr r14, cl
    r14 = t46;

    // 0x141638049: xor r14, r13
    r14 = t47;

    // 0x14163804c: imul r14, r8
    r14 = t48;

    // 0x141638050: xor r14, rdi
    r14 = t49;

    // 0x14163806b: sete dil
    rdi = t50;

    // 0x14163806f: mov r8, rdi
    r8 = v4926;

    // 0x14163807c: mov rdi, rax
    rdi = v4924;

    // 0x14163807f: mov r10, rax
    r10 = v4924;

    // 0x141638082: xor rdi, rdx
    rdi = v4930;

    // 0x141638089: mov rcx, rdi
    rcx = v4943;

    // 0x141638090: mov rax, rdi
    rax = v4943;

    // 0x14163809a: and r8d, esi
    r8 = t51;

    // 0x1416380b2: mov rsi, r10
    rsi = v4934;

    // 0x1416380b5: xor rsi, rdx
    rsi = v5002;

    // 0x1416380bc: mov rcx, rsi
    rcx = v5013;

    // 0x1416380c3: mov rdi, rsi
    rdi = v5013;

    // 0x1416380d4: imul r9, r8
    r9 = t52;

    // 0x1416380fb: mov rdi, r10
    rdi = v4934;

    // 0x1416380fe: xor rdi, rdx
    rdi = v5093;

    // 0x141638105: mov rcx, rdi
    rcx = v5104;

    // 0x14163810c: mov r8, rdi
    r8 = v5104;

    // 0x141638148: mov rdi, r10
    rdi = v4934;

    // 0x141638152: xor rdi, rsi
    rdi = v5196;

    // 0x141638159: mov rcx, rdi
    rcx = v5218;

    // 0x141638160: mov r8, rdi
    r8 = v5218;

    // 0x141638198: mov rdi, rcx
    rdi = v5299;

    // 0x1416381ac: mov rsi, r10
    rsi = v4934;

    // 0x1416381af: xor rsi, rdx
    rsi = v5319;

    // 0x1416381b6: mov rcx, rsi
    rcx = v5330;

    // 0x1416381bd: mov r8, rsi
    r8 = v5330;

    // 0x1416381c4: shr r8, cl
    r8 = v5345;

    // 0x1416381d8: mov rax, r8
    rax = v5370;

    // 0x1416381db: sub rax, r9
    rax = t53;

    // 0x1416381e8: add rdx, rax
    rdx = t54;

    // 0x1416381ef: add rdx, r9
    rdx = v5053;

    // 0x1416381fc: mov r8, qword ptr [rbp - 0x70]
    r8 = v3041;

    // 0x141638200: mov rdi, r8
    rdi = v5422;

    // 0x141638203: xor rdi, rsi
    rdi = v5420;

    // 0x14163820a: mov rcx, rdi
    rcx = v5433;

    // 0x141638211: mov rax, rdi
    rax = v5433;

    // 0x141638225: mov rbx, r8
    rbx = v5422;

    // 0x141638228: xor rbx, r9
    rbx = v5462;

    // 0x14163822f: mov rcx, rbx
    rcx = v5473;

    // 0x141638236: mov r10, rbx
    r10 = v5473;

    // 0x141638268: mov rsi, r8
    rsi = v5422;

    // 0x14163826b: mov rbx, r8
    rbx = v5422;

    // 0x14163826e: xor rsi, rax
    rsi = v5540;

    // 0x141638275: mov rcx, rsi
    rcx = v5553;

    // 0x14163827c: mov rdi, rsi
    rdi = v5553;

    // 0x14163829d: mov rax, rdx
    rax = v5412;

    // 0x1416382a0: neg rax
    rax = t55;

    // 0x1416382a3: mov r12, r15
    r12 = v4786;

    // 0x1416382aa: imul r12, rax
    r12 = v5611;

    // 0x1416382ae: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2805;

    // 0x1416382b9: sub rax, r12
    rax = t56;

    // 0x1416382c6: add r9, rax
    r9 = t57;

    // 0x1416382c9: imul r9, rsi
    r9 = v5666;

    // 0x1416382de: mov r13, r8
    r13 = v5422;

    // 0x1416382e1: xor r13, rdi
    r13 = v5687;

    // 0x1416382e8: mov rcx, r13
    rcx = v5698;

    // 0x1416382ef: mov r14, r13
    r14 = v5698;

    // 0x1416382f9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4450;

    // 0x141638301: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4816;

    // 0x141638335: mov r8, rdi
    r8 = v5785;

    // 0x141638342: xor rbx, rsi
    rbx = v5794;

    // 0x141638349: mov rcx, rbx
    rcx = v5803;

    // 0x141638350: mov r14, rbx
    r14 = v5803;

    // 0x141638364: mov rcx, r14
    rcx = v5843;

    // 0x141638367: sub rcx, rdx
    rcx = t58;

    // 0x14163836a: sub rcx, r12
    rcx = t59;

    // 0x14163836d: sub rcx, r9
    rcx = t60;

    // 0x14163837a: add rsi, rcx
    rsi = t61;

    // 0x14163837d: mov rdi, qword ptr [rbp - 8]
    rdi = v4399;

    // 0x141638381: and dil, r11b
    rdi = t62;

    // 0x141638388: sub rax, r9
    rax = t63;

    // 0x14163838b: sub rax, rsi
    rax = v5899;

    // 0x141638398: add rcx, rax
    rcx = t64;

    // 0x14163839b: add rdx, qword ptr [rbp - 0x98]
    rdx = t65;

    // 0x1416383a2: add rdx, r12
    rdx = t66;

    // 0x1416383a5: add rdx, r9
    rdx = t67;

    // 0x1416383a8: add rdx, rsi
    rdx = v5941;

    // 0x1416383ab: movzx eax, dil
    rax = t68;

    // 0x1416383af: imul rcx, rax
    rcx = t69;

    // 0x1416383b3: mov r13, rax
    r13 = v5959;

    // 0x1416383b6: add rdx, rcx
    rdx = t70;

    // 0x1416383c3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2987;

    // 0x1416383c7: imul rcx, rdi
    rcx = t71;

    // 0x1416383cb: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4973;

    // 0x1416383cf: imul rsi, rdi
    rsi = t72;

    // 0x1416383dd: imul rax, rsi
    rax = t73;

    // 0x1416383e1: add rax, rcx
    rax = t74;

    // 0x1416383ee: imul r9, rsi
    r9 = t75;

    // 0x1416383fc: imul rcx, rdi
    rcx = t76;

    // 0x141638400: add rcx, r9
    rcx = t77;

    // 0x141638403: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5299;

    // 0x14163840e: add rax, rcx
    rax = v5995;

    // 0x141638411: sub r9, rcx
    r9 = v6005;

    // 0x14163841e: mov r10, rdi
    r10 = v5977;

    // 0x141638421: imul r10, rcx
    r10 = t78;

    // 0x141638425: add r10, qword ptr [rbp - 0x38]
    r10 = t79;

    // 0x141638433: imul r11, rdi
    r11 = t80;

    // 0x14163843a: imul rcx, rdi
    rcx = t81;

    // 0x14163843e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4786;

    // 0x141638442: imul rsi, r9
    rsi = v6037;

    // 0x141638446: add r10, r9
    r10 = t82;

    // 0x141638449: add r11, r9
    r11 = t83;

    // 0x14163844c: add rcx, r9
    rcx = t84;

    // 0x14163844f: add rax, rsi
    rax = t85;

    // 0x141638452: sub r10, rsi
    r10 = t86;

    // 0x141638455: sub r11, rsi
    r11 = t87;

    // 0x141638458: sub rcx, rsi
    rcx = t88;

    // 0x14163845b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5638;

    // 0x14163845f: imul r10, rdi
    r10 = v6116;

    // 0x141638463: add rax, r10
    rax = t89;

    // 0x141638466: sub r11, r10
    r11 = t90;

    // 0x141638469: sub rcx, r10
    rcx = t91;

    // 0x14163846c: mov r15, r8
    r15 = v5792;

    // 0x141638473: add rax, r11
    rax = v6146;

    // 0x141638476: sub rcx, r11
    rcx = v6162;

    // 0x141638479: imul rcx, r13
    rcx = t92;

    // 0x14163847d: add rcx, rax
    rcx = t93;

    // 0x141638480: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3662;

    // 0x14163848e: mov rax, r8
    rax = v5792;

    // 0x141638495: or rax, r13
    rax = v5965;

    // 0x1416384a0: or rax, rdi
    rax = t94;

    // 0x1416384a3: mov r8, rax
    r8 = v6255;

    // 0x1416384bd: lea rsi, [rsi + rdx + 0x4308]
    rsi = t95;

    // 0x1416384c9: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1416384df: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3183;

    // 0x1416384ed: mov rax, qword ptr [rbp - 0xc0]
    rax = v4742;

    // 0x1416384fd: mov r9, qword ptr [rbp - 0x10]
    r9 = v4973;

    // 0x141638501: or ecx, r9d
    rcx = t51;

    // 0x141638506: or rax, r8
    rax = v6262;

    // 0x141638513: imul rcx, rax
    rcx = t96;

    // 0x141638521: add rdx, rcx
    rdx = t97;

    // 0x141638524: imul rdx, qword ptr [rbp - 0x110]
    rdx = t98;

    // 0x141638531: mov rdx, rdi
    rdx = v6140;

    // 0x141638534: mov r8, qword ptr [rbp - 0x118]
    r8 = v2792;

    // 0x14163853b: imul rdx, r8
    rdx = v6421;

    // 0x14163853f: mov rcx, rdx
    rcx = v6423;

    // 0x141638576: mov rdx, r8
    rdx = v6459;

    // 0x141638584: add rcx, rdi
    rcx = v6469;

    // 0x141638587: sub rdx, rdi
    rdx = v6467;

    // 0x14163858e: add rdx, rcx
    rdx = v6481;

    // 0x1416385a0: imul rcx, rax
    rcx = t99;

    // 0x1416385ae: add rax, rcx
    rax = t100;

    // 0x1416385b1: imul rax, qword ptr [rbp - 0x60]
    rax = t101;

    // 0x1416385cc: mov r8, qword ptr [rbp - 0x70]
    r8 = v3041;

    // 0x1416385d4: mov rdx, r9
    rdx = v6365;

    // 0x1416385e5: mov r9, rdx
    r9 = v6563;

    // 0x1416385f6: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4934;

    // 0x1416385fd: mov r15, r10
    r15 = v6577;

    // 0x141638600: xor r15, rdi
    r15 = v6575;

    // 0x141638607: mov rcx, r15
    rcx = v6588;

    // 0x14163860e: mov rax, r15
    rax = v6588;

    // 0x141638618: add r9, rsi
    r9 = v6557;

    // 0x141638625: mov rsi, r10
    rsi = v6577;

    // 0x141638628: xor rsi, r13
    rsi = v6625;

    // 0x14163862f: mov rcx, rsi
    rcx = v6636;

    // 0x141638636: mov r10, rsi
    r10 = v6636;

    // 0x141638667: add rax, rdx
    rax = v6696;

    // 0x141638674: add rcx, rax
    rcx = v6714;

    // 0x141638699: mov r13, rbx
    r13 = v6023;

    // 0x14163869c: add r9, rcx
    r9 = v6747;

    // 0x14163869f: sub rdx, rcx
    rdx = v6696;

    // 0x1416386a6: mov rax, qword ptr [rbp - 0x40]
    rax = v4786;

    // 0x1416386ae: add r8, rdx
    r8 = v6761;

    // 0x1416386b1: add r9, rax
    r9 = v6775;

    // 0x1416386b4: sub r8, rax
    r8 = v6779;

    // 0x1416386b7: mov rsi, qword ptr [rbp - 8]
    rsi = v6255;

    // 0x1416386bf: add r8, r9
    r8 = v6787;

    // 0x1416386f0: add rdx, qword ptr [rbp - 0x128]
    rdx = t102;

    // 0x1416386f7: add rdx, rax
    rdx = t103;

    // 0x1416386fa: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5080;

    // 0x141638709: mov rax, qword ptr [rbp - 0xf8]
    rax = v3198;

    // 0x141638710: or rax, rsi
    rax = v6803;

    // 0x141638713: or rax, qword ptr [rbp - 0x68]
    rax = t104;

    // 0x141638717: or rax, rdi
    rax = t105;

    // 0x14163871a: mov r8, qword ptr [rbp - 0x100]
    r8 = v3780;

    // 0x141638721: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4755;

    // 0x141638728: or r8, r15
    r8 = v6901;

    // 0x14163872b: or r8, rax
    r8 = t106;

    // 0x14163872e: imul r8, rdx
    r8 = t107;

    // 0x141638759: mov rax, qword ptr [rbp - 0x120]
    rax = v3382;

    // 0x14163876a: mov rsi, rax
    rsi = v6946;

    // 0x14163876f: add rdx, r8
    rdx = t108;

    // 0x141638788: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3067;

    // 0x14163878f: lea rax, [r9 + rbx]
    rax = v7001;

    // 0x141638793: mov rdx, rax
    rdx = v7003;

    // 0x141638796: imul rdx, qword ptr [rbp - 0x10]
    rdx = t109;

    // 0x14163879b: mov r11, r9
    r11 = v6948;

    // 0x14163879e: sub r11, rdx
    r11 = t110;

    // 0x1416387a1: add rcx, r11
    rcx = v7013;

    // 0x1416387a8: add rcx, rdx
    rcx = v7007;

    // 0x1416387b9: mov r11, rbx
    r11 = v7001;

    // 0x1416387bc: imul r11, rdx
    r11 = t111;

    // 0x1416387c0: sub r11, rcx
    r11 = t112;

    // 0x1416387c3: add r11, r9
    r11 = v7053;

    // 0x1416387c6: add rsi, rcx
    rsi = v7033;

    // 0x1416387c9: sub rax, rcx
    rax = t113;

    // 0x1416387cc: neg rcx
    rcx = t114;

    // 0x1416387cf: imul rcx, r15
    rcx = v7085;

    // 0x1416387d3: add rsi, rcx
    rsi = t115;

    // 0x1416387d6: sub r11, rcx
    r11 = t116;

    // 0x1416387d9: sub rax, rcx
    rax = t117;

    // 0x1416387dc: mov r8, qword ptr [rbp - 0x80]
    r8 = v4015;

    // 0x1416387e0: imul r11, r8
    r11 = v7105;

    // 0x1416387e4: add rsi, r11
    rsi = t118;

    // 0x1416387e7: sub rax, r11
    rax = t119;

    // 0x1416387ea: imul rax, qword ptr [rbp - 8]
    rax = t120;

    // 0x1416387ef: add rax, rsi
    rax = t121;

    // 0x1416387ff: mov rdx, rcx
    rdx = v7157;

    // 0x14163880f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2835;

    // 0x141638854: mov rdi, r8
    rdi = v7121;

    // 0x14163885b: or rdi, qword ptr [rbp - 0x18]
    rdi = v7255;

    // 0x14163885f: or rdi, r15
    rdi = v7262;

    // 0x141638870: mov r9, qword ptr [rbp - 0x140]
    r9 = v3094;

    // 0x141638877: add r9, rsi
    r9 = t122;

    // 0x141638887: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5370;

    // 0x141638891: imul rcx, rdi
    rcx = v7307;

    // 0x141638895: mov rsi, rdi
    rsi = v7269;

    // 0x141638898: imul rsi, r9
    rsi = v7287;

    // 0x14163889c: sub rdx, rsi
    rdx = t123;

    // 0x1416388a9: add rdi, rdx
    rdi = t124;

    // 0x1416388ac: add rax, rsi
    rax = t125;

    // 0x1416388af: mov rdx, r9
    rdx = v7287;

    // 0x1416388b5: mov r11, qword ptr [rbp - 0x58]
    r11 = v5638;

    // 0x1416388b9: imul rdi, r11
    rdi = v7335;

    // 0x1416388bd: add rax, rdi
    rax = t126;

    // 0x1416388c0: sub rdx, rdi
    rdx = t127;

    // 0x1416388c3: imul rdx, qword ptr [rbp - 0x30]
    rdx = t128;

    // 0x1416388c8: add rdx, rax
    rdx = t129;

    // 0x1416388e7: mov r9, qword ptr [rbp - 0x20]
    r9 = v5792;

    // 0x1416388ef: add rax, rdx
    rax = v7406;

    // 0x1416388ff: mov rax, r8
    rax = v7305;

    // 0x14163890c: add rax, rdx
    rax = v7460;

    // 0x14163890f: mov rcx, rax
    rcx = v7468;

    // 0x14163891f: mov r10, qword ptr [rbp - 0x28]
    r10 = v5965;

    // 0x141638923: imul rsi, r10
    rsi = t130;

    // 0x141638927: add rax, rsi
    rax = t131;

    // 0x14163893c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4973;

    // 0x141638940: imul rax, rcx
    rax = t132;

    // 0x14163894e: imul rdx, rcx
    rdx = t133;

    // 0x14163895c: add rcx, rdx
    rcx = t134;

    // 0x141638963: sub rdx, rcx
    rdx = v7523;

    // 0x141638966: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4786;

    // 0x14163896a: imul rsi, rdx
    rsi = v7541;

    // 0x14163896e: sub rdx, rsi
    rdx = t135;

    // 0x141638971: mov r8, rsi
    r8 = v7551;

    // 0x14163897e: add rsi, rdx
    rsi = t136;

    // 0x141638981: imul rsi, r11
    rsi = v7567;

    // 0x141638985: sub rdx, rsi
    rdx = t137;

    // 0x141638992: add rdi, rdx
    rdi = t138;

    // 0x141638999: sub rdx, rdi
    rdx = v7579;

    // 0x14163899c: mov r9, rdi
    r9 = v7597;

    // 0x1416389a9: add rdi, rdx
    rdi = t139;

    // 0x1416389ac: imul rdi, r10
    rdi = t140;

    // 0x1416389b0: add rax, qword ptr [rbp - 0x88]
    rax = t141;

    // 0x1416389b7: add rax, rcx
    rax = v7625;

    // 0x1416389ba: add rax, r8
    rax = t142;

    // 0x1416389bd: add rax, rsi
    rax = t143;

    // 0x1416389c0: add rax, r9
    rax = v7649;

    // 0x1416389c3: add rax, rdi
    rax = t144;

    // 0x1416389d0: add rcx, rax
    rcx = t145;

    // 0x1416389d3: add rcx, qword ptr [rbp - 0x38]
    rcx = t146;

    // 0x1416389de: pop rbp
    rbp = v2057;

    // 0x1403d2850: mov rsp, r12
    rsp = v6304;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6196;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6404;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6501;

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
    r9 = v6536;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6809;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6976;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7147;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7387;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7773;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7717;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7717;

    // 0x1401b0898: imul rdx, rax
    rdx = t147;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7847;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t148;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7847;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t149;

    // 0x1401b08aa: shr rbx, cl
    rbx = t150;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t151;

    // 0x1401b08b0: imul rbx, rax
    rbx = t152;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t153;

    // 0x1401b08c1: imul rax, rbx
    rax = t154;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t155;

    // 0x1401b08d2: xor rcx, rax
    rcx = t156;

    // 0x1401b08df: imul rax, rbx
    rax = t157;

    // 0x1401b08ed: xor r8, rax
    r8 = t158;

    // 0x1401b08fa: imul rax, rbx
    rax = t159;

    // 0x1401b0905: sub r9, rax
    r9 = t160;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t161;
    *(uint8_t*)0x7fff001fee4e = t162;
    *(uint8_t*)0x7fff001fee4d = t163;
    *(uint8_t*)0x7fff001fee4c = t164;
    *(uint8_t*)0x7fff001fee4b = t165;
    *(uint8_t*)0x7fff001fee4a = t166;
    *(uint8_t*)0x7fff001fee49 = t167;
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
    *(uint8_t*)0x7fff001fee77 = t168;
    *(uint8_t*)0x7fff001fee76 = t169;
    *(uint8_t*)0x7fff001fee75 = t170;
    *(uint8_t*)0x7fff001fee74 = t171;
    *(uint8_t*)0x7fff001fee73 = t172;
    *(uint8_t*)0x7fff001fee72 = t173;
    *(uint8_t*)0x7fff001fee71 = t174;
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
    *(uint8_t*)0x7fff001fee97 = t175;
    *(uint8_t*)0x7fff001fee96 = t176;
    *(uint8_t*)0x7fff001fee95 = t177;
    *(uint8_t*)0x7fff001fee94 = t178;
    *(uint8_t*)0x7fff001fee93 = t179;
    *(uint8_t*)0x7fff001fee92 = t180;
    *(uint8_t*)0x7fff001fee91 = t181;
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
    *(uint8_t*)0x7fff001feecf = t182;
    *(uint8_t*)0x7fff001feece = t183;
    *(uint8_t*)0x7fff001feecd = t184;
    *(uint8_t*)0x7fff001feecc = t185;
    *(uint8_t*)0x7fff001feecb = t186;
    *(uint8_t*)0x7fff001feeca = t187;
    *(uint8_t*)0x7fff001feec9 = t188;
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
    *(uint8_t*)0x7fff001fee27 = t189;
    *(uint8_t*)0x7fff001fee26 = t190;
    *(uint8_t*)0x7fff001fee25 = t191;
    *(uint8_t*)0x7fff001fee24 = t192;
    *(uint8_t*)0x7fff001fee23 = t193;
    *(uint8_t*)0x7fff001fee22 = t194;
    *(uint8_t*)0x7fff001fee21 = t195;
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
    *(uint8_t*)0x7fff001fef2f = t196;
    *(uint8_t*)0x7fff001fef2e = t197;
    *(uint8_t*)0x7fff001fef2d = t198;
    *(uint8_t*)0x7fff001fef2c = t199;
    *(uint8_t*)0x7fff001fef2b = t200;
    *(uint8_t*)0x7fff001fef2a = t201;
    *(uint8_t*)0x7fff001fef29 = t202;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t203;
    *(uint8_t*)0x7fff001fef3e = t204;
    *(uint8_t*)0x7fff001fef3d = t205;
    *(uint8_t*)0x7fff001fef3c = t206;
    *(uint8_t*)0x7fff001fef3b = t207;
    *(uint8_t*)0x7fff001fef3a = t208;
    *(uint8_t*)0x7fff001fef39 = t209;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t210;
    *(uint8_t*)0x7fff001fef46 = t211;
    *(uint8_t*)0x7fff001fef45 = t212;
    *(uint8_t*)0x7fff001fef44 = t213;
    *(uint8_t*)0x7fff001fef43 = t214;
    *(uint8_t*)0x7fff001fef42 = t215;
    *(uint8_t*)0x7fff001fef41 = t216;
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
    *(uint8_t*)0x7fff001fef67 = t217;
    *(uint8_t*)0x7fff001fef66 = t218;
    *(uint8_t*)0x7fff001fef65 = t219;
    *(uint8_t*)0x7fff001fef64 = t220;
    *(uint8_t*)0x7fff001fef63 = t221;
    *(uint8_t*)0x7fff001fef62 = t222;
    *(uint8_t*)0x7fff001fef61 = t223;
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
    *(uint8_t*)0x7fff001fef97 = t224;
    *(uint8_t*)0x7fff001fef96 = t225;
    *(uint8_t*)0x7fff001fef95 = t226;
    *(uint8_t*)0x7fff001fef94 = t227;
    *(uint8_t*)0x7fff001fef93 = t228;
    *(uint8_t*)0x7fff001fef92 = t229;
    *(uint8_t*)0x7fff001fef91 = t230;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t231;
    *(uint8_t*)0x7fff001fef9e = t232;
    *(uint8_t*)0x7fff001fef9d = t233;
    *(uint8_t*)0x7fff001fef9c = t234;
    *(uint8_t*)0x7fff001fef9b = t235;
    *(uint8_t*)0x7fff001fef9a = t236;
    *(uint8_t*)0x7fff001fef99 = t237;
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
    *(uint8_t*)0x7fff001fefb7 = t238;
    *(uint8_t*)0x7fff001fefb6 = t239;
    *(uint8_t*)0x7fff001fefb5 = t240;
    *(uint8_t*)0x7fff001fefb4 = t241;
    *(uint8_t*)0x7fff001fefb3 = t242;
    *(uint8_t*)0x7fff001fefb2 = t243;
    *(uint8_t*)0x7fff001fefb1 = t244;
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

    // 0x14041f5ed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410e76d8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410e76e9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416379b6: push rbp
    *(uint8_t*)0x7fff001fee37 = t217;
    *(uint8_t*)0x7fff001fee36 = t218;
    *(uint8_t*)0x7fff001fee35 = t219;
    *(uint8_t*)0x7fff001fee34 = t220;
    *(uint8_t*)0x7fff001fee33 = t221;
    *(uint8_t*)0x7fff001fee32 = t222;
    *(uint8_t*)0x7fff001fee31 = t223;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416379c6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x141637a07: cmp rdx, 0x38
    *(bytes<0>*)<sym> = 0x3bb60efc00;

    // 0x141637a26: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1691910f324ce9c4;

    // 0x141637a5e: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x141637a6a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t245;
    *(uint8_t*)0x7fff001fedfe = t246;
    *(uint8_t*)0x7fff001fedfd = t247;
    *(uint8_t*)0x7fff001fedfc = t248;
    *(uint8_t*)0x7fff001fedfb = t249;
    *(uint8_t*)0x7fff001fedfa = t250;
    *(uint8_t*)0x7fff001fedf9 = t251;
    *(uint64_t*)0x7fff001fedf8 = v2956;

    // 0x141637a72: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xd8;
    *(uint8_t*)0x7fff001fed9e = 0x54;
    *(uint8_t*)0x7fff001fed9d = 0x22;
    *(uint8_t*)0x7fff001fed9c = 0x5a;
    *(uint8_t*)0x7fff001fed9b = 0x7a;
    *(uint8_t*)0x7fff001fed9a = 0xe8;
    *(uint8_t*)0x7fff001fed99 = 0x51;
    *(uint64_t*)0x7fff001fed98 = v2974;

    // 0x141637a7e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t252;
    *(uint8_t*)0x7fff001fee06 = t253;
    *(uint8_t*)0x7fff001fee05 = t254;
    *(uint8_t*)0x7fff001fee04 = t255;
    *(uint8_t*)0x7fff001fee03 = t256;
    *(uint8_t*)0x7fff001fee02 = t257;
    *(uint8_t*)0x7fff001fee01 = t258;
    *(uint64_t*)0x7fff001fee00 = v2987;

    // 0x141637a87: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t259;
    *(uint8_t*)0x7fff001fed26 = t260;
    *(uint8_t*)0x7fff001fed25 = t261;
    *(uint8_t*)0x7fff001fed24 = t262;
    *(uint8_t*)0x7fff001fed23 = t263;
    *(uint8_t*)0x7fff001fed22 = t264;
    *(uint8_t*)0x7fff001fed21 = t265;
    *(uint64_t*)0x7fff001fed20 = v3000;

    // 0x141637a9e: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3015;

    // 0x141637aad: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t266;
    *(uint8_t*)0x7fff001fedd6 = t267;
    *(uint8_t*)0x7fff001fedd5 = t268;
    *(uint8_t*)0x7fff001fedd4 = t269;
    *(uint8_t*)0x7fff001fedd3 = t270;
    *(uint8_t*)0x7fff001fedd2 = t271;
    *(uint8_t*)0x7fff001fedd1 = t272;
    *(uint64_t*)0x7fff001fedd0 = v3028;

    // 0x141637ab9: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3041;

    // 0x141637ac5: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t273;
    *(uint8_t*)0x7fff001fed0e = t274;
    *(uint8_t*)0x7fff001fed0d = t275;
    *(uint8_t*)0x7fff001fed0c = t276;
    *(uint8_t*)0x7fff001fed0b = t277;
    *(uint8_t*)0x7fff001fed0a = t278;
    *(uint8_t*)0x7fff001fed09 = t279;
    *(uint64_t*)0x7fff001fed08 = v3054;

    // 0x141637ad4: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t280;
    *(uint8_t*)0x7fff001fecfe = t281;
    *(uint8_t*)0x7fff001fecfd = t282;
    *(uint8_t*)0x7fff001fecfc = t283;
    *(uint8_t*)0x7fff001fecfb = t284;
    *(uint8_t*)0x7fff001fecfa = t285;
    *(uint8_t*)0x7fff001fecf9 = t286;
    *(uint64_t*)0x7fff001fecf8 = v3067;

    // 0x141637adb: mov r10d, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t287;

    // 0x141637ae3: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t288;
    *(uint8_t*)0x7fff001fee2e = t289;
    *(uint8_t*)0x7fff001fee2d = t290;
    *(uint8_t*)0x7fff001fee2c = t291;
    *(uint8_t*)0x7fff001fee2b = t235;
    *(uint8_t*)0x7fff001fee2a = t236;
    *(uint8_t*)0x7fff001fee29 = t237;
    *(uint64_t*)0x7fff001fee28 = v3081;

    // 0x141637aef: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t292;
    *(uint8_t*)0x7fff001fecf6 = t293;
    *(uint8_t*)0x7fff001fecf5 = t294;
    *(uint8_t*)0x7fff001fecf4 = t295;
    *(uint8_t*)0x7fff001fecf3 = t296;
    *(uint8_t*)0x7fff001fecf2 = t297;
    *(uint8_t*)0x7fff001fecf1 = t298;
    *(uint64_t*)0x7fff001fecf0 = v3094;

    // 0x141637afc: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x18;
    *(uint8_t*)0x7fff001feda6 = 0xba;
    *(uint8_t*)0x7fff001feda5 = 0xe1;
    *(uint8_t*)0x7fff001feda4 = 0xbb;
    *(uint8_t*)0x7fff001feda3 = 0xb6;
    *(uint8_t*)0x7fff001feda2 = 0xe;
    *(uint8_t*)0x7fff001feda1 = 0xfc;
    *(uint64_t*)0x7fff001feda0 = v2835;

    // 0x141637b0d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3c;

    // 0x141637b13: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x62;
    *(uint8_t*)0x7fff001fed01 = 0xeb;
    *(uint64_t*)0x7fff001fed00 = v2861;

    // 0x141637b2b: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3183;

    // 0x141637b4a: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3198;

    // 0x141637b6c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x54;

    // 0x141637b7a: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3296;

    // 0x141637b81: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3314;

    // 0x141637b92: cmp rcx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141637b99: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141637c33: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5e;
    *(uint8_t*)0x7fff001fed46 = 0x80;
    *(uint8_t*)0x7fff001fed45 = 0x28;
    *(uint8_t*)0x7fff001fed44 = 0x36;
    *(uint8_t*)0x7fff001fed43 = 0xaf;
    *(uint8_t*)0x7fff001fed42 = 0xe7;
    *(uint8_t*)0x7fff001fed41 = 0x5d;
    *(uint64_t*)0x7fff001fed40 = v3531;

    // 0x141637c51: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xfe;
    *(uint8_t*)0x7fff001fed4e = 0xe3;
    *(uint8_t*)0x7fff001fed4d = 0x21;
    *(uint8_t*)0x7fff001fed4c = 0xcf;
    *(uint8_t*)0x7fff001fed4b = 0x5b;
    *(uint8_t*)0x7fff001fed4a = 0x34;
    *(uint8_t*)0x7fff001fed49 = 0x8c;
    *(uint64_t*)0x7fff001fed48 = v3571;

    // 0x141637c65: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3382;

    // 0x141637c9e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x86;
    *(uint8_t*)0x7fff001fed56 = 0xb6;
    *(uint8_t*)0x7fff001fed55 = 0x24;
    *(uint8_t*)0x7fff001fed54 = 0xdb;
    *(uint8_t*)0x7fff001fed53 = 0x4b;
    *(uint8_t*)0x7fff001fed52 = 0x19;
    *(uint8_t*)0x7fff001fed51 = 0x97;
    *(uint64_t*)0x7fff001fed50 = v3662;

    // 0x141637ca8: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x141637cf8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3780;

    // 0x141637dbd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4015;

    // 0x141637dea: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x16;

    // 0x141637dfc: test r11d, r11d
    *(bytes<0>*)<sym> = 0x40;

    // 0x141637e18: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141637e23: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141637e72: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0xfc;
    *(uint8_t*)0x7fff001fedbe = 0x4b;
    *(uint8_t*)0x7fff001fedbd = 0xa0;
    *(uint8_t*)0x7fff001fedbc = 0x28;
    *(uint8_t*)0x7fff001fedbb = 0x8e;
    *(uint8_t*)0x7fff001fedba = 0xf3;
    *(uint8_t*)0x7fff001fedb9 = 0xbf;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141637eaf: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t299;

    // 0x141637eb2: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t300;
    *(uint8_t*)0x7fff001fee2e = t301;
    *(uint8_t*)0x7fff001fee2d = t302;
    *(uint8_t*)0x7fff001fee2c = t303;
    *(uint8_t*)0x7fff001fee2b = t304;
    *(uint8_t*)0x7fff001fee2a = t305;
    *(uint8_t*)0x7fff001fee29 = t306;
    *(uint64_t*)0x7fff001fee28 = v4399;

    // 0x141637ee1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4450;

    // 0x141637f5f: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x141637fd7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4742;

    // 0x141637fe1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4755;

    // 0x141638014: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t307;
    *(uint8_t*)0x7fff001fed86 = t308;
    *(uint8_t*)0x7fff001fed85 = t309;
    *(uint8_t*)0x7fff001fed84 = t310;
    *(uint8_t*)0x7fff001fed83 = t311;
    *(uint8_t*)0x7fff001fed82 = t312;
    *(uint8_t*)0x7fff001fed81 = t313;
    *(uint64_t*)0x7fff001fed80 = v4816;

    // 0x14163805f: cmp r14, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x14163809a: and r8d, esi
    *(bytes<0>*)<sym> = t315;

    // 0x14163809d: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
    *(uint64_t*)0x7fff001fee20 = v4973;

    // 0x1416380ed: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5080;

    // 0x141638132: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5167;

    // 0x14163814b: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4934;

    // 0x141638180: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xceadc4b50496b685;

    // 0x141638187: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5282;

    // 0x14163819b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5299;

    // 0x1416381d1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xb2;
    *(uint8_t*)0x7fff001fed8e = 0x5;
    *(uint8_t*)0x7fff001fed8d = 0xfc;
    *(uint8_t*)0x7fff001fed8c = 0x9e;
    *(uint8_t*)0x7fff001fed8b = 0xd2;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0xd8;
    *(uint64_t*)0x7fff001fed88 = v5370;

    // 0x1416382a6: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4786;

    // 0x1416382b5: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5638;

    // 0x141638308: mov qword ptr [r15 + r8], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5727;

    // 0x141638323: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf2f92c2715381553;

    // 0x1416383ab: movzx eax, dil
    *(bytes<0>*)<sym> = t323;
    *(bytes<0>*)<sym> = t324;

    // 0x141638491: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5792;

    // 0x141638498: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t325;
    *(uint8_t*)0x7fff001fee06 = t326;
    *(uint8_t*)0x7fff001fee05 = t327;
    *(uint8_t*)0x7fff001fee04 = t328;
    *(uint8_t*)0x7fff001fee03 = t329;
    *(uint8_t*)0x7fff001fee02 = t330;
    *(uint8_t*)0x7fff001fee01 = t331;
    *(uint64_t*)0x7fff001fee00 = v6226;

    // 0x14163849c: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t332;
    *(uint8_t*)0x7fff001fee0e = t333;
    *(uint8_t*)0x7fff001fee0d = t334;
    *(uint8_t*)0x7fff001fee0c = t335;
    *(uint8_t*)0x7fff001fee0b = t329;
    *(uint8_t*)0x7fff001fee0a = t330;
    *(uint8_t*)0x7fff001fee09 = t331;
    *(uint64_t*)0x7fff001fee08 = v5965;

    // 0x1416384a6: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t336;
    *(uint8_t*)0x7fff001fee2e = t337;
    *(uint8_t*)0x7fff001fee2d = t338;
    *(uint8_t*)0x7fff001fee2c = t339;
    *(uint8_t*)0x7fff001fee2b = t340;
    *(uint8_t*)0x7fff001fee2a = t341;
    *(uint8_t*)0x7fff001fee29 = t342;
    *(uint64_t*)0x7fff001fee28 = v6255;

    // 0x1416384c5: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t343;
    *(uint8_t*)0x7fff001fedfe = t344;
    *(uint8_t*)0x7fff001fedfd = t345;
    *(uint8_t*)0x7fff001fedfc = t346;
    *(uint8_t*)0x7fff001fedfb = t347;
    *(uint8_t*)0x7fff001fedfa = t348;
    *(uint8_t*)0x7fff001fedf9 = t349;
    *(uint64_t*)0x7fff001fedf8 = v6291;

    // 0x1416384d0: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t343;
    *(uint8_t*)0x7fff001fee46 = t344;
    *(uint8_t*)0x7fff001fee45 = t345;
    *(uint8_t*)0x7fff001fee44 = t346;
    *(uint8_t*)0x7fff001fee43 = t347;
    *(uint8_t*)0x7fff001fee42 = t348;
    *(uint8_t*)0x7fff001fee41 = t349;
    *(uint64_t*)0x7fff001fee40 = v6291;

    // 0x1416384d4: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v6196;

    // 0x14163852c: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t357;
    *(uint8_t*)0x7fff001fee76 = t358;
    *(uint8_t*)0x7fff001fee75 = t359;
    *(uint8_t*)0x7fff001fee74 = t360;
    *(uint8_t*)0x7fff001fee73 = t361;
    *(uint8_t*)0x7fff001fee72 = t362;
    *(uint8_t*)0x7fff001fee71 = t363;
    *(uint64_t*)0x7fff001fee70 = v6404;

    // 0x141638591: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6501;

    // 0x1416385b6: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t364;
    *(uint8_t*)0x7fff001fef2e = t365;
    *(uint8_t*)0x7fff001fef2d = t366;
    *(uint8_t*)0x7fff001fef2c = t367;
    *(uint8_t*)0x7fff001fef2b = t368;
    *(uint8_t*)0x7fff001fef2a = t369;
    *(uint8_t*)0x7fff001fef29 = t370;
    *(uint64_t*)0x7fff001fef28 = v6536;

    // 0x1416386c2: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6809;

    // 0x141638705: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6860;

    // 0x141638772: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t371;
    *(uint8_t*)0x7fff001fef3e = t372;
    *(uint8_t*)0x7fff001fef3d = t373;
    *(uint8_t*)0x7fff001fef3c = t374;
    *(uint8_t*)0x7fff001fef3b = t375;
    *(uint8_t*)0x7fff001fef3a = t376;
    *(uint8_t*)0x7fff001fef39 = t377;
    *(uint64_t*)0x7fff001fef38 = v6976;

    // 0x141638820: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xfffffffbb60efc00;

    // 0x141638829: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t378;
    *(uint8_t*)0x7fff001fef66 = t379;
    *(uint8_t*)0x7fff001fef65 = t380;
    *(uint8_t*)0x7fff001fef64 = t381;
    *(uint8_t*)0x7fff001fef63 = t382;
    *(uint8_t*)0x7fff001fef62 = t383;
    *(uint8_t*)0x7fff001fef61 = t384;
    *(uint64_t*)0x7fff001fef60 = v7147;

    // 0x1416388cb: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
    *(uint64_t*)0x7fff001fefb0 = v7387;

    // 0x14163892a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t392;
    *(uint8_t*)0x7fff001fefde = t393;
    *(uint8_t*)0x7fff001fefdd = t394;
    *(uint8_t*)0x7fff001fefdc = t395;
    *(uint8_t*)0x7fff001fefdb = t396;
    *(uint8_t*)0x7fff001fefda = t397;
    *(uint8_t*)0x7fff001fefd9 = t398;
    *(uint64_t*)0x7fff001fefd8 = v7494;

    // 0x1403d2853: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1403d2858;

    // 0x1403d2860: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1403d2864;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t399;
    *(uint8_t*)0x7fff001feff6 = t400;
    *(uint8_t*)0x7fff001feff5 = t401;
    *(uint8_t*)0x7fff001feff4 = t402;
    *(uint8_t*)0x7fff001feff3 = t403;
    *(uint8_t*)0x7fff001feff2 = t404;
    *(uint8_t*)0x7fff001feff1 = t405;
    *(uint64_t*)0x7fff001feff0 = v7737;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t406;
    *(uint8_t*)0x7fff001fefee = t407;
    *(uint8_t*)0x7fff001fefed = t408;
    *(uint8_t*)0x7fff001fefec = t409;
    *(uint8_t*)0x7fff001fefeb = t410;
    *(uint8_t*)0x7fff001fefea = t411;
    *(uint8_t*)0x7fff001fefe9 = t412;
    *(uint64_t*)0x7fff001fefe8 = v7769;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t413;
    *(uint8_t*)0x7fff001fefe6 = t414;
    *(uint8_t*)0x7fff001fefe5 = t415;
    *(uint8_t*)0x7fff001fefe4 = t416;
    *(uint8_t*)0x7fff001fefe3 = t417;
    *(uint8_t*)0x7fff001fefe2 = t418;
    *(uint8_t*)0x7fff001fefe1 = t419;
    *(uint64_t*)0x7fff001fefe0 = v7767;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x438c3b04d9078bf2: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t420;
    *(uint8_t*)0x4be40953cd054f40 = t420;

    // 0x438c3b04d9078bf4: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t421;
    *(uint8_t*)0x4be40953cd054f40 = t421;

    // 0x438c3b04d9078bf6: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t422;
    *(uint8_t*)0x4be40953cd054f40 = t422;

    // 0x438c3b04d9078bf8: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t423;
    *(uint8_t*)0x4be40953cd054f40 = t423;

    // 0x438c3b04d9078bfa: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t424;
    *(uint8_t*)0x4be40953cd054f40 = t424;

    // 0x438c3b04d9078bfc: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t425;
    *(uint8_t*)0x4be40953cd054f40 = t425;

    // 0x438c3b04d9078bfe: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t426;
    *(uint8_t*)0x4be40953cd054f40 = t426;

    // 0x438c3b04d9078c00: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t427;
    *(uint8_t*)0x4be40953cd054f40 = t427;

    // 0x438c3b04d9078c02: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t428;
    *(uint8_t*)0x4be40953cd054f40 = t428;

    // 0x438c3b04d9078c04: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t429;
    *(uint8_t*)0x4be40953cd054f40 = t429;

    // 0x438c3b04d9078c06: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t430;
    *(uint8_t*)0x4be40953cd054f40 = t430;

    // 0x438c3b04d9078c08: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t431;
    *(uint8_t*)0x4be40953cd054f40 = t431;

    // 0x438c3b04d9078c0a: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t432;
    *(uint8_t*)0x4be40953cd054f40 = t432;

    // 0x438c3b04d9078c0c: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t433;
    *(uint8_t*)0x4be40953cd054f40 = t433;

    // 0x438c3b04d9078c0e: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t434;
    *(uint8_t*)0x4be40953cd054f40 = t434;

    // 0x438c3b04d9078c10: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t435;
    *(uint8_t*)0x4be40953cd054f40 = t435;

    // 0x438c3b04d9078c12: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t436;
    *(uint8_t*)0x4be40953cd054f40 = t436;

    // 0x438c3b04d9078c14: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t437;
    *(uint8_t*)0x4be40953cd054f40 = t437;

    // 0x438c3b04d9078c16: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t438;
    *(uint8_t*)0x4be40953cd054f40 = t438;

    // 0x438c3b04d9078c18: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t439;
    *(uint8_t*)0x4be40953cd054f40 = t439;

    // 0x438c3b04d9078c1a: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t440;
    *(uint8_t*)0x4be40953cd054f40 = t440;

    // 0x438c3b04d9078c1c: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t441;
    *(uint8_t*)0x4be40953cd054f40 = t441;

    // 0x438c3b04d9078c1e: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t442;
    *(uint8_t*)0x4be40953cd054f40 = t442;

    // 0x438c3b04d9078c20: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t443;
    *(uint8_t*)0x4be40953cd054f40 = t443;

    // 0x438c3b04d9078c22: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t444;
    *(uint8_t*)0x4be40953cd054f40 = t444;

    // 0x438c3b04d9078c24: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t445;
    *(uint8_t*)0x4be40953cd054f40 = t445;

    // 0x438c3b04d9078c26: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t446;
    *(uint8_t*)0x4be40953cd054f40 = t446;

    // 0x438c3b04d9078c28: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t447;
    *(uint8_t*)0x4be40953cd054f40 = t447;

    // 0x438c3b04d9078c2a: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t448;
    *(uint8_t*)0x4be40953cd054f40 = t448;

    // 0x438c3b04d9078c2c: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t449;
    *(uint8_t*)0x4be40953cd054f40 = t449;

    // 0x438c3b04d9078c2e: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t450;
    *(uint8_t*)0x4be40953cd054f40 = t450;

    // 0x438c3b04d9078c30: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t451;
    *(uint8_t*)0x4be40953cd054f40 = t451;

    // 0x438c3b04d9078c32: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t452;
    *(uint8_t*)0x4be40953cd054f40 = t452;

    // 0x438c3b04d9078c34: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t453;
    *(uint8_t*)0x4be40953cd054f40 = t453;

    // 0x438c3b04d9078c36: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t454;
    *(uint8_t*)0x4be40953cd054f40 = t454;

    // 0x438c3b04d9078c38: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t455;
    *(uint8_t*)0x4be40953cd054f40 = t455;

    // 0x438c3b04d9078c3a: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t456;
    *(uint8_t*)0x4be40953cd054f40 = t456;

    // 0x438c3b04d9078c3c: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t457;
    *(uint8_t*)0x4be40953cd054f40 = t457;

    // 0x438c3b04d9078c3e: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t458;
    *(uint8_t*)0x4be40953cd054f40 = t458;

    // 0x438c3b04d9078c40: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t459;
    *(uint8_t*)0x4be40953cd054f40 = t459;

    // 0x438c3b04d9078c42: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t460;
    *(uint8_t*)0x4be40953cd054f40 = t460;

    // 0x438c3b04d9078c44: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t461;
    *(uint8_t*)0x4be40953cd054f40 = t461;

    // 0x438c3b04d9078c46: add byte ptr [rax], al
    *(uint8_t*)0x4be40953cd054f40 = t462;
    *(uint8_t*)0x4be40953cd054f40 = t462;
```
