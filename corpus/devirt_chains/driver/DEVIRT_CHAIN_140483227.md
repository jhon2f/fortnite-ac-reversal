# Devirtualized pseudocode — chain driver_140483227

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140483227` |
| seed | `0x501e2f2052afa39d` |
| insns_emulated | `3830` |
| expected_insns | `1114` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a84` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1069 |
| raw mem_writes | 6616 |
| stmts after lifting | 2535 |
| constant-only writes before fold | 1524 |
| constant-only writes after fold  | 1524 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 803 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x607c6123328aa035
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a86
```

## CSE common sub-expressions

```
    t1 = (v3824 - v3442)
    t2 = (v3826 - v3817)
    t3 = (v3842 + v3834)
    t4 = (v3985 - v3987)
    t5 = (v5318 ^ v5314)
    t6 = (v5320 * v5314)
    t7 = (v5331 >> 0x3c)
    t8 = (v5340 >> 0x20)
    t9 = (v5342 >> (zext<64>(extract<7:0>(v5333)) & 0x3f))
   t10 = (v5349 ^ v5327)
   t11 = (v5375 * v5314)
   t12 = (v5388 ^ v5386)
   t13 = (v5392 * v5386)
   t14 = (v5403 >> 0x3c)
   t15 = (v5412 >> 0x20)
   t16 = (v5414 >> (zext<64>(extract<7:0>(v5405)) & 0x3f))
   t17 = (v5421 ^ v5399)
   t18 = (v5428 * v5386)
   t19 = (v5382 ^ v5435)
   t20 = (v5517 + v5508)
   t21 = (v5550 ^ v5548)
   t22 = (v5554 * v5548)
   t23 = (v5565 >> 0x3c)
   t24 = (v5574 >> 0x20)
   t25 = (v5576 >> (zext<64>(extract<7:0>(v5567)) & 0x3f))
   t26 = (v5583 ^ v5561)
   t27 = (v5590 * v5548)
   t28 = (v5597 ^ v5435)
   t29 = (v5608 ^ v5601)
   t30 = (v5390 ^ v5617)
   t31 = (v5619 * v5617)
   t32 = (v5630 >> 0x3c)
   t33 = (v5639 >> 0x20)
   t34 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t35 = (v5648 ^ v5626)
   t36 = (v5655 * v5617)
   t37 = (v5662 ^ v5435)
   t38 = (v5675 ^ v5673)
   t39 = (v5677 * v5673)
   t40 = (v5688 >> 0x3c)
   t41 = (v5697 >> 0x20)
   t42 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
   t43 = (v5713 ^ v5666)
   t44 = (v5715 | v5610)
   t45 = (v5706 ^ v5684)
   t46 = (v5729 * v5673)
   t47 = (v5736 ^ v5435)
   t48 = (v5747 ^ v5740)
   t49 = (v5749 | v5722)
   t50 = concat(0x0, ((v5787 == 1) ? 0x1 : 0x0))
   t51 = (v6305 ^ v6301)
   t52 = (v6307 * v6301)
   t53 = (v6318 >> 0x3c)
   t54 = (v6327 >> 0x20)
   t55 = (v6329 >> (zext<64>(extract<7:0>(v6320)) & 0x3f))
   t56 = (v6336 ^ v6314)
   t57 = (v6353 * v6301)
   t58 = (v6366 ^ v6364)
   t59 = (v6368 * v6364)
   t60 = (v6379 >> 0x3c)
   t61 = (v6388 >> 0x20)
   t62 = (v6390 >> (zext<64>(extract<7:0>(v6381)) & 0x3f))
   t63 = (v6397 ^ v6375)
   t64 = (v6404 * v6364)
   t65 = (v6411 ^ v6360)
   t66 = (v6424 ^ v6422)
   t67 = (v6426 * v6422)
   t68 = (v6437 >> 0x3c)
   t69 = (v6446 >> 0x20)
   t70 = (v6448 >> (zext<64>(extract<7:0>(v6439)) & 0x3f))
   t71 = (v6462 ^ v6415)
   t72 = (v6455 ^ v6433)
   t73 = (v6471 * v6422)
   t74 = (v6478 ^ v6360)
   t75 = (v6489 ^ v6482)
   t76 = (v6491 | v6464)
   t77 = (v6507 ^ v6505)
   t78 = (v6511 * v6505)
   t79 = (v6522 >> 0x3c)
   t80 = (v6531 >> 0x20)
   t81 = (v6533 >> (zext<64>(extract<7:0>(v6524)) & 0x3f))
   t82 = (v6540 ^ v6518)
   t83 = (v6547 * v6505)
   t84 = (v6554 ^ v6360)
   t85 = (v6565 ^ v6558)
   t86 = (v6567 | v6498)
   t87 = concat(0x0, ((v6616 == 1) ? 0x1 : 0x0))
   t88 = (v6622 ^ v6620)
   t89 = (v6624 * v6620)
   t90 = (v6635 >> 0x3c)
   t91 = (v6644 >> 0x20)
   t92 = (v6646 >> (zext<64>(extract<7:0>(v6637)) & 0x3f))
   t93 = (v6653 ^ v6631)
   t94 = (v6686 * v6620)
   t95 = (v6693 ^ v6360)
   t96 = (v6746 + v6738)
   t97 = (v6859 * v6861)
   t98 = (v7043 - v7045)
   t99 = (v7083 - v7045)
  t100 = concat(extract<63:8>(v7121), 0x1)
  t101 = concat(extract<63:8>(v7121), 0xaf)
  t102 = zext<?>(v7327)
  t103 = zext<?>(v7335)
  t104 = zext<?>(v7350)
  t105 = zext<?>(v7353)
  t106 = zext<?>(v7361)
  t107 = (v7376 >> 0x1d)
  t108 = zext<?>(v7385)
  t109 = zext<?>(v7388)
  t110 = zext<?>(v7405)
  t111 = zext<?>(v7408)
  t112 = concat(0x0, (((~(v7442) & ~(v7446)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v7460)
  t114 = zext<?>(v7476)
  t115 = zext<?>(v7487)
  t116 = (v7477 << 0x1d)
  t117 = (v7325 >> 0x3a)
  t118 = concat(0x0, extract<7:0>(v7516))
  t119 = concat(extract<63:8>(v7389), 0x0)
  t120 = concat(0x0, (((~(v7575) & ~(v7579)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v7648)
  t122 = zext<?>(v7657)
  t123 = concat(0x0, ((v7671 == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, ((((~(v7442) & ~(v7446)) == 1) ? 0x1 : 0x0) & ((v7671 == 1) ? 0x1 : 0x0)))
  t125 = concat(0x0, (((((~(v7442) & ~(v7446)) == 1) ? 0x1 : 0x0) & ((v7671 == 1) ? 0x1 : 0x0)) | (((~(v7575) & ~(v7579)) == 1) ? 0x1 : 0x0)))
  t126 = concat(0x0, ((((((~(v7442) & ~(v7446)) == 1) ? 0x1 : 0x0) & ((v7671 == 1) ? 0x1 : 0x0)) | (((~(v7575) & ~(v7579)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7516)))
  t127 = concat(0x0, (extract<7:0>(v7516) - ((((((~(v7442) & ~(v7446)) == 1) ? 0x1 : 0x0) & ((v7671 == 1) ? 0x1 : 0x0)) | (((~(v7575) & ~(v7579)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7516))))
  t128 = (v7721 & v7502)
  t129 = zext<?>(v7731)
  t130 = (v7732 << 0x3a)
  t131 = (v7723 | v7734)
  t132 = (v7748 - v7741)
  t133 = (v7766 - v7741)
  t134 = (v8020 - v8013)
  t135 = (v8030 + v8022)
  t136 = concat(extract<63:8>(v7516), ((v5787 == 0) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v7516), (((v5787 == 0) ? 0x1 : 0x0) | 0x1))
  t138 = concat(extract<63:8>(v7516), ((((v5787 == 0) ? 0x1 : 0x0) | 0x1) & 0xaf))
  t139 = zext<?>(v8171)
  t140 = (v8183 - v8181)
  t141 = (v8174 * v8185)
  t142 = (v8193 + v8181)
  t143 = (v8225 - v8218)
  t144 = (v8235 + v8227)
  t145 = (v8746 * v8744)
  t146 = (v8752 >> 0x20)
  t147 = (v8761 >> 0x3c)
  t148 = (v8754 >> (zext<64>(extract<7:0>(v8763)) & 0x3f))
  t149 = (v8770 ^ v8748)
  t150 = (v8779 * v8744)
  t151 = (v8786 ^ v8740)
  t152 = (v8811 * v8790)
  t153 = -(v8813)
  t154 = (v8829 * v8790)
  t155 = (v8835 ^ v8740)
  t156 = (v8837 ^ v8831)
  t157 = (v8851 * v8790)
  t158 = (v8857 - v8853)
  t159 = extract<63:56>(v2048)
  t160 = extract<55:48>(v2048)
  t161 = extract<47:40>(v2048)
  t162 = extract<39:32>(v2048)
  t163 = extract<31:24>(v2048)
  t164 = extract<23:16>(v2048)
  t165 = extract<15:8>(v2048)
  t166 = extract<63:56>(v2050)
  t167 = extract<55:48>(v2050)
  t168 = extract<47:40>(v2050)
  t169 = extract<39:32>(v2050)
  t170 = extract<31:24>(v2050)
  t171 = extract<23:16>(v2050)
  t172 = extract<15:8>(v2050)
  t173 = extract<63:56>(v2054)
  t174 = extract<55:48>(v2054)
  t175 = extract<47:40>(v2054)
  t176 = extract<39:32>(v2054)
  t177 = extract<31:24>(v2054)
  t178 = extract<23:16>(v2054)
  t179 = extract<15:8>(v2054)
  t180 = extract<63:56>(v2058)
  t181 = extract<55:48>(v2058)
  t182 = extract<47:40>(v2058)
  t183 = extract<39:32>(v2058)
  t184 = extract<31:24>(v2058)
  t185 = extract<23:16>(v2058)
  t186 = extract<15:8>(v2058)
  t187 = extract<63:56>(v2056)
  t188 = extract<55:48>(v2056)
  t189 = extract<47:40>(v2056)
  t190 = extract<39:32>(v2056)
  t191 = extract<31:24>(v2056)
  t192 = extract<23:16>(v2056)
  t193 = extract<15:8>(v2056)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2053)
  t202 = extract<55:48>(v2053)
  t203 = extract<47:40>(v2053)
  t204 = extract<39:32>(v2053)
  t205 = extract<31:24>(v2053)
  t206 = extract<23:16>(v2053)
  t207 = extract<15:8>(v2053)
  t208 = extract<63:56>(v2055)
  t209 = extract<55:48>(v2055)
  t210 = extract<47:40>(v2055)
  t211 = extract<39:32>(v2055)
  t212 = extract<31:24>(v2055)
  t213 = extract<23:16>(v2055)
  t214 = extract<15:8>(v2055)
  t215 = extract<63:56>(v2057)
  t216 = extract<55:48>(v2057)
  t217 = extract<47:40>(v2057)
  t218 = extract<39:32>(v2057)
  t219 = extract<31:24>(v2057)
  t220 = extract<23:16>(v2057)
  t221 = extract<15:8>(v2057)
  t222 = extract<63:56>(v2403)
  t223 = extract<55:48>(v2403)
  t224 = extract<47:40>(v2403)
  t225 = extract<39:32>(v2403)
  t226 = extract<31:24>(v2403)
  t227 = extract<23:16>(v2403)
  t228 = extract<15:8>(v2403)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v2996)
  t244 = extract<55:48>(v2996)
  t245 = extract<47:40>(v2996)
  t246 = extract<39:32>(v2996)
  t247 = extract<31:24>(v2996)
  t248 = extract<23:16>(v2996)
  t249 = extract<15:8>(v2996)
  t250 = extract<63:56>(v3009)
  t251 = extract<55:48>(v3009)
  t252 = extract<47:40>(v3009)
  t253 = extract<39:32>(v3009)
  t254 = extract<31:24>(v3009)
  t255 = extract<23:16>(v3009)
  t256 = extract<15:8>(v3009)
  t257 = extract<63:56>(v3035)
  t258 = extract<55:48>(v3035)
  t259 = extract<47:40>(v3035)
  t260 = extract<39:32>(v3035)
  t261 = extract<31:24>(v3035)
  t262 = extract<23:16>(v3035)
  t263 = extract<15:8>(v3035)
  t264 = extract<63:56>(v3048)
  t265 = extract<55:48>(v3048)
  t266 = extract<47:40>(v3048)
  t267 = extract<39:32>(v3048)
  t268 = extract<31:24>(v3048)
  t269 = extract<23:16>(v3048)
  t270 = extract<15:8>(v3048)
  t271 = extract<63:56>(v3063)
  t272 = extract<55:48>(v3063)
  t273 = extract<47:40>(v3063)
  t274 = extract<39:32>(v3063)
  t275 = extract<31:24>(v3063)
  t276 = extract<23:16>(v3063)
  t277 = extract<15:8>(v3063)
  t278 = extract<63:56>(v3076)
  t279 = extract<55:48>(v3076)
  t280 = extract<47:40>(v3076)
  t281 = extract<39:32>(v3076)
  t282 = extract<31:24>(v3076)
  t283 = extract<23:16>(v3076)
  t284 = extract<15:8>(v3076)
  t285 = extract<63:56>(v3089)
  t286 = extract<55:48>(v3089)
  t287 = extract<47:40>(v3089)
  t288 = extract<39:32>(v3089)
  t289 = extract<31:24>(v3089)
  t290 = extract<23:16>(v3089)
  t291 = extract<15:8>(v3089)
  t292 = extract<63:56>(v3102)
  t293 = extract<55:48>(v3102)
  t294 = extract<47:40>(v3102)
  t295 = extract<39:32>(v3102)
  t296 = extract<31:24>(v3102)
  t297 = extract<23:16>(v3102)
  t298 = extract<15:8>(v3102)
  t299 = extract<63:56>(v3115)
  t300 = extract<55:48>(v3115)
  t301 = extract<47:40>(v3115)
  t302 = extract<39:32>(v3115)
  t303 = extract<31:24>(v3115)
  t304 = extract<23:16>(v3115)
  t305 = extract<15:8>(v3115)
  t306 = extract<63:56>(v3128)
  t307 = extract<55:48>(v3128)
  t308 = extract<47:40>(v3128)
  t309 = extract<39:32>(v3128)
  t310 = extract<31:24>(v3128)
  t311 = extract<23:16>(v3128)
  t312 = extract<15:8>(v3128)
  t313 = extract<63:56>(v3141)
  t314 = extract<55:48>(v3141)
  t315 = extract<47:40>(v3141)
  t316 = extract<39:32>(v3141)
  t317 = extract<31:24>(v3141)
  t318 = extract<23:16>(v3141)
  t319 = extract<15:8>(v3141)
  t320 = extract<63:56>(v3659)
  t321 = extract<55:48>(v3659)
  t322 = extract<47:40>(v3659)
  t323 = extract<39:32>(v3659)
  t324 = extract<31:24>(v3659)
  t325 = extract<23:16>(v3659)
  t326 = extract<15:8>(v3659)
  t327 = extract<63:56>(v3703)
  t328 = extract<55:48>(v3703)
  t329 = extract<47:40>(v3703)
  t330 = extract<39:32>(v3703)
  t331 = extract<31:24>(v3703)
  t332 = extract<23:16>(v3703)
  t333 = extract<15:8>(v3703)
  t334 = extract<63:56>(v4001)
  t335 = extract<55:48>(v4001)
  t336 = extract<47:40>(v4001)
  t337 = extract<39:32>(v4001)
  t338 = extract<31:24>(v4001)
  t339 = extract<23:16>(v4001)
  t340 = extract<15:8>(v4001)
  t341 = extract<63:56>(v7143)
  t342 = extract<55:48>(v7143)
  t343 = extract<47:40>(v7143)
  t344 = extract<39:32>(v7143)
  t345 = extract<31:24>(v7143)
  t346 = extract<23:16>(v7143)
  t347 = extract<15:8>(v7143)
  t348 = extract<31:0>(v7325)
  t349 = (v7350 & 0x1fffffff)
  t350 = (v7335 & 0x1fffffff)
  t351 = extract<31:0>(v7378)
  t352 = (v7385 & 0x1fffffff)
  t353 = -(v7361)
  t354 = (v7405 & 0x1fffffff)
  t355 = -(extract<31:0>(v7448))
  t356 = (v7476 & 0x1fffffff)
  t357 = (v7487 - v7460)
  t358 = extract<63:56>(v7609)
  t359 = extract<55:48>(v7609)
  t360 = extract<47:40>(v7609)
  t361 = extract<39:32>(v7609)
  t362 = extract<31:24>(v7609)
  t363 = extract<23:16>(v7609)
  t364 = extract<15:8>(v7609)
  t365 = (v7408 + extract<31:0>(v7448))
  t366 = -(v7648)
  t367 = (v7657 & 0x1fffffff)
  t368 = (extract<7:0>(v7516) - ((((((~(v7442) & ~(v7446)) == 1) ? 0x1 : 0x0) & ((v7671 == 1) ? 0x1 : 0x0)) | (((~(v7575) & ~(v7579)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7516)))
  t369 = zext<?>(v7730)
  t370 = extract<63:56>(v7826)
  t371 = extract<55:48>(v7826)
  t372 = extract<47:40>(v7826)
  t373 = extract<39:32>(v7826)
  t374 = extract<31:24>(v7826)
  t375 = extract<23:16>(v7826)
  t376 = extract<15:8>(v7826)
  t377 = ((((v5787 == 0) ? 0x1 : 0x0) | 0x1) & 0xaf)
  t378 = zext<?>(v8170)
  t379 = extract<63:56>(v8197)
  t380 = extract<55:48>(v8197)
  t381 = extract<47:40>(v8197)
  t382 = extract<39:32>(v8197)
  t383 = extract<31:24>(v8197)
  t384 = extract<23:16>(v8197)
  t385 = extract<15:8>(v8197)
  t386 = extract<63:56>(v8626)
  t387 = extract<55:48>(v8626)
  t388 = extract<47:40>(v8626)
  t389 = extract<39:32>(v8626)
  t390 = extract<31:24>(v8626)
  t391 = extract<23:16>(v8626)
  t392 = extract<15:8>(v8626)
  t393 = extract<63:56>(v8658)
  t394 = extract<55:48>(v8658)
  t395 = extract<47:40>(v8658)
  t396 = extract<39:32>(v8658)
  t397 = extract<31:24>(v8658)
  t398 = extract<23:16>(v8658)
  t399 = extract<15:8>(v8658)
  t400 = extract<63:56>(v8656)
  t401 = extract<55:48>(v8656)
  t402 = extract<47:40>(v8656)
  t403 = extract<39:32>(v8656)
  t404 = extract<31:24>(v8656)
  t405 = extract<23:16>(v8656)
  t406 = extract<15:8>(v8656)
  t407 = extract<7:0>(v8804)
  t408 = (0x2 * extract<7:0>(v8804))
  t409 = (0x3 * extract<7:0>(v8804))
  t410 = (0x4 * extract<7:0>(v8804))
  t411 = (0x5 * extract<7:0>(v8804))
  t412 = (0x6 * extract<7:0>(v8804))
  t413 = (0x7 * extract<7:0>(v8804))
  t414 = (0x8 * extract<7:0>(v8804))
  t415 = (0x9 * extract<7:0>(v8804))
  t416 = (0xa * extract<7:0>(v8804))
  t417 = (0xb * extract<7:0>(v8804))
  t418 = (0xc * extract<7:0>(v8804))
  t419 = (0xd * extract<7:0>(v8804))
  t420 = (0xe * extract<7:0>(v8804))
  t421 = (0xf * extract<7:0>(v8804))
  t422 = (0x10 * extract<7:0>(v8804))
  t423 = (0x11 * extract<7:0>(v8804))
  t424 = (0x12 * extract<7:0>(v8804))
  t425 = (0x13 * extract<7:0>(v8804))
  t426 = (0x14 * extract<7:0>(v8804))
  t427 = (0x15 * extract<7:0>(v8804))
  t428 = (0x16 * extract<7:0>(v8804))
  t429 = (0x17 * extract<7:0>(v8804))
  t430 = (0x18 * extract<7:0>(v8804))
  t431 = (0x19 * extract<7:0>(v8804))
  t432 = (0x1a * extract<7:0>(v8804))
  t433 = (0x1b * extract<7:0>(v8804))
  t434 = (0x1c * extract<7:0>(v8804))
  t435 = (0x1d * extract<7:0>(v8804))
  t436 = (0x1e * extract<7:0>(v8804))
  t437 = (0x1f * extract<7:0>(v8804))
  t438 = (0x20 * extract<7:0>(v8804))
  t439 = (0x21 * extract<7:0>(v8804))
  t440 = (0x22 * extract<7:0>(v8804))
  t441 = (0x23 * extract<7:0>(v8804))
  t442 = (0x24 * extract<7:0>(v8804))
  t443 = (0x25 * extract<7:0>(v8804))
  t444 = (0x26 * extract<7:0>(v8804))
  t445 = (0x27 * extract<7:0>(v8804))
  t446 = (0x28 * extract<7:0>(v8804))
  t447 = (0x29 * extract<7:0>(v8804))
  t448 = (0x2a * extract<7:0>(v8804))
  t449 = (0x2b * extract<7:0>(v8804))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426e497a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14076be15: mov rbp, rsp
    rbp = v2783;

    // 0x14076be1f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14076be27: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14076be33: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x14076be52: mov rsi, rdi
    rsi = v2838;

    // 0x14076be70: mov r10, rax
    r10 = v2831;

    // 0x14076beac: sub rcx, rsi
    rcx = v2939;

    // 0x14076beb2: add rdx, rsi
    rdx = v2955;

    // 0x14076beb9: add rdx, rcx
    rdx = v2963;

    // 0x14076bebc: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14076bec7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14076bed3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14076bee5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14076bef1: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14076befd: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14076bf05: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14076bf14: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x14076bf23: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14076bf32: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14076bf41: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14076bf4d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14076bf5c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14076bf6b: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x14076bfb0: mov rax, r10
    rax = v2883;

    // 0x14076bfc8: sub r8, r9
    r8 = v3238;

    // 0x14076bfd5: add rdx, r9
    rdx = v3254;

    // 0x14076bfe0: add rdx, r8
    rdx = v3273;

    // 0x14076c01c: sub r8, rdi
    r8 = v3346;

    // 0x14076c022: add rdx, rdi
    rdx = v3366;

    // 0x14076c029: add rdx, r8
    rdx = v3374;

    // 0x14076c066: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2805;

    // 0x14076c06d: mov rdi, r14
    rdi = v3442;

    // 0x14076c10a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3022;

    // 0x14076c133: mov r8, rax
    r8 = v3446;

    // 0x14076c136: mov rax, qword ptr [rbp - 0x40]
    rax = v3048;

    // 0x14076c15f: mov rax, qword ptr [rbp - 0xc8]
    rax = v3128;

    // 0x14076c16a: mov r13, r8
    r13 = v3657;

    // 0x14076c1c1: sub rdx, rcx
    rdx = v3789;

    // 0x14076c1de: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3102;

    // 0x14076c1e5: sub r9, r14
    r9 = t1;

    // 0x14076c1e8: sub r9, rdx
    r9 = t2;

    // 0x14076c1f5: add r10, r9
    r10 = t3;

    // 0x14076c20c: add r9, r10
    r9 = v3862;

    // 0x14076c20f: add rcx, r13
    rcx = v3716;

    // 0x14076c24b: sub rcx, rdx
    rcx = v3945;

    // 0x14076c25b: mov r9, r13
    r9 = v3716;

    // 0x14076c25e: add rdx, r13
    rdx = v3716;

    // 0x14076c265: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3115;

    // 0x14076c269: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3089;

    // 0x14076c270: sub rcx, r13
    rcx = t4;

    // 0x14076c277: add rcx, r13
    rcx = v3987;

    // 0x14076c29f: mov r8, rax
    r8 = v3747;

    // 0x14076c2a6: add r9, rdx
    r9 = v3971;

    // 0x14076c2c4: sub rdi, rdx
    rdi = v4103;

    // 0x14076c320: mov rcx, r15
    rcx = v2931;

    // 0x14076c33a: imul rdx, rcx
    rdx = v4218;

    // 0x14076c355: mov rax, qword ptr [rbp - 0x20]
    rax = v2842;

    // 0x14076c36e: add rax, rcx
    rax = v4268;

    // 0x14076c38c: sub rdx, r15
    rdx = v4336;

    // 0x14076c3a9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3061;

    // 0x14076c3bd: sub rsi, r15
    rsi = v4389;

    // 0x14076c3c0: sub rsi, rcx
    rsi = v4401;

    // 0x14076c3d3: add rax, r15
    rax = v4427;

    // 0x14076c3d6: add rax, rcx
    rax = v4435;

    // 0x14076c3dd: add rax, rdx
    rax = v4443;

    // 0x14076c3e9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2807;

    // 0x14076c3ed: mov r13, rsi
    r13 = v4476;

    // 0x14076c401: mov rcx, rdx
    rcx = v4501;

    // 0x14076c40f: mov rdi, r8
    rdi = v4514;

    // 0x14076c421: add rdi, rax
    rdi = v4527;

    // 0x14076c424: mov r10, rdi
    r10 = v4542;

    // 0x14076c427: add rdi, rcx
    rdi = v4507;

    // 0x14076c42e: mov rax, qword ptr [rbp - 0x10]
    rax = v4121;

    // 0x14076c43e: add r9, qword ptr [rbp - 0x40]
    r9 = v4178;

    // 0x14076c4bc: mov rcx, r9
    rcx = v4672;

    // 0x14076c4ce: mov r13, qword ptr [rbp - 0x78]
    r13 = v2807;

    // 0x14076c517: mov rax, qword ptr [rbp - 0x90]
    rax = v4064;

    // 0x14076c51e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4573;

    // 0x14076c522: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4592;

    // 0x14076c5ea: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2805;

    // 0x14076c5f8: mov r15, qword ptr [rbp - 0x80]
    r15 = v3747;

    // 0x14076c600: sub rdx, rcx
    rdx = v5258;

    // 0x14076c610: add rcx, r12
    rcx = v5222;

    // 0x14076c620: mov r8, rdx
    r8 = v5300;

    // 0x14076c632: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3009;

    // 0x14076c636: mov rdi, rbx
    rdi = v5316;

    // 0x14076c639: xor rdi, rsi
    rdi = t5;

    // 0x14076c63c: imul rdi, rsi
    rdi = t6;

    // 0x14076c640: mov rcx, rdi
    rcx = v5327;

    // 0x14076c643: shr rcx, 0x3c
    rcx = t7;

    // 0x14076c647: mov rdx, rdi
    rdx = v5327;

    // 0x14076c64a: shr rdx, 0x20
    rdx = t8;

    // 0x14076c64e: shr rdx, cl
    rdx = t9;

    // 0x14076c651: add r8, rax
    r8 = v5308;

    // 0x14076c658: xor rdx, rdi
    rdx = t10;

    // 0x14076c65b: imul rdx, rsi
    rdx = t11;

    // 0x14076c669: mov rdi, rbx
    rdi = v5316;

    // 0x14076c66c: mov r9, rbx
    r9 = v5316;

    // 0x14076c66f: xor rdi, rsi
    rdi = t12;

    // 0x14076c672: imul rdi, rsi
    rdi = t13;

    // 0x14076c676: mov rcx, rdi
    rcx = v5399;

    // 0x14076c679: shr rcx, 0x3c
    rcx = t14;

    // 0x14076c67d: mov rax, rdi
    rax = v5399;

    // 0x14076c680: shr rax, 0x20
    rax = t15;

    // 0x14076c684: shr rax, cl
    rax = t16;

    // 0x14076c687: xor rax, rdi
    rax = t17;

    // 0x14076c68a: imul rax, rsi
    rax = t18;

    // 0x14076c6a1: mov r8, qword ptr [rbp - 0x70]
    r8 = v2883;

    // 0x14076c6b3: add rsi, rdi
    rsi = v5451;

    // 0x14076c6b6: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2820;

    // 0x14076c6bf: mov r14, qword ptr [rbp - 0x38]
    r14 = v2916;

    // 0x14076c6d5: sub rdi, rsi
    rdi = v5447;

    // 0x14076c6d8: xor rdx, rax
    rdx = t19;

    // 0x14076c6e5: add rcx, rdi
    rcx = v5515;

    // 0x14076c6e8: mov r13, rdi
    r13 = v5500;

    // 0x14076c6f2: add rcx, rdx
    rcx = t20;

    // 0x14076c6f5: mov r10, rcx
    r10 = v5538;

    // 0x14076c702: mov rsi, r9
    rsi = v5390;

    // 0x14076c705: mov r11, r9
    r11 = v5390;

    // 0x14076c708: xor rsi, rdx
    rsi = t21;

    // 0x14076c70b: imul rsi, rdx
    rsi = t22;

    // 0x14076c70f: mov rcx, rsi
    rcx = v5561;

    // 0x14076c712: shr rcx, 0x3c
    rcx = t23;

    // 0x14076c716: mov rdi, rsi
    rdi = v5561;

    // 0x14076c719: shr rdi, 0x20
    rdi = t24;

    // 0x14076c71d: shr rdi, cl
    rdi = t25;

    // 0x14076c720: xor rdi, rsi
    rdi = t26;

    // 0x14076c723: imul rdi, rdx
    rdi = t27;

    // 0x14076c727: xor rdi, rax
    rdi = t28;

    // 0x14076c734: xor rdx, rdi
    rdx = t29;

    // 0x14076c741: xor r9, rdi
    r9 = t30;

    // 0x14076c744: imul r9, rdi
    r9 = t31;

    // 0x14076c748: mov rcx, r9
    rcx = v5626;

    // 0x14076c74b: shr rcx, 0x3c
    rcx = t32;

    // 0x14076c74f: mov rsi, r9
    rsi = v5626;

    // 0x14076c752: shr rsi, 0x20
    rsi = t33;

    // 0x14076c756: shr rsi, cl
    rsi = t34;

    // 0x14076c759: xor rsi, r9
    rsi = t35;

    // 0x14076c75c: imul rsi, rdi
    rsi = t36;

    // 0x14076c760: xor rsi, rax
    rsi = t37;

    // 0x14076c76d: mov r9, r11
    r9 = v5552;

    // 0x14076c770: xor r9, rdi
    r9 = t38;

    // 0x14076c773: imul r9, rdi
    r9 = t39;

    // 0x14076c777: mov rcx, r9
    rcx = v5684;

    // 0x14076c77a: shr rcx, 0x3c
    rcx = t40;

    // 0x14076c77e: mov r11, r9
    r11 = v5684;

    // 0x14076c781: shr r11, 0x20
    r11 = t41;

    // 0x14076c785: shr r11, cl
    r11 = t42;

    // 0x14076c792: xor rcx, rsi
    rcx = t43;

    // 0x14076c795: or rcx, rdx
    rcx = t44;

    // 0x14076c798: xor r11, r9
    r11 = t45;

    // 0x14076c79b: imul r11, rdi
    r11 = t46;

    // 0x14076c79f: xor r11, rax
    r11 = t47;

    // 0x14076c7ac: xor rax, r11
    rax = t48;

    // 0x14076c7c7: or rax, rcx
    rax = t49;

    // 0x14076c7ca: sete dl
    rdx = t50;

    // 0x14076c7cd: mov rsi, rdx
    rsi = v5789;

    // 0x14076c7e1: mov r11, qword ptr [rbp - 0x78]
    r11 = v2807;

    // 0x14076c7e5: mov rdx, r11
    rdx = v5799;

    // 0x14076c7e8: xor rdx, rax
    rdx = v5797;

    // 0x14076c7ef: mov rcx, rdx
    rcx = v5810;

    // 0x14076c7f6: mov rdi, rdx
    rdi = v5810;

    // 0x14076c7fd: shr rdi, cl
    rdi = v5825;

    // 0x14076c803: mov r12, rsi
    r12 = v5839;

    // 0x14076c81b: mov r9, r11
    r9 = v5799;

    // 0x14076c81e: mov r14, r11
    r14 = v5799;

    // 0x14076c821: xor r9, rdx
    r9 = v5870;

    // 0x14076c828: mov rcx, r9
    rcx = v5883;

    // 0x14076c82f: mov rax, r9
    rax = v5883;

    // 0x14076c85a: xor r11, r9
    r11 = v5939;

    // 0x14076c861: mov rcx, r11
    rcx = v5948;

    // 0x14076c868: mov rdi, r11
    rdi = v5948;

    // 0x14076c886: mov r11, r14
    r11 = v5874;

    // 0x14076c889: mov rsi, r14
    rsi = v5874;

    // 0x14076c88c: xor r11, r9
    r11 = v5995;

    // 0x14076c893: mov rcx, r11
    rcx = v6008;

    // 0x14076c89a: mov r14, r11
    r14 = v6008;

    // 0x14076c8dc: mov r11, r13
    r11 = v5525;

    // 0x14076c8df: sub r11, r10
    r11 = v6104;

    // 0x14076c8ec: add r12, r11
    r12 = v6114;

    // 0x14076c905: mov r14, r9
    r14 = v6155;

    // 0x14076c912: mov r9, rsi
    r9 = v5999;

    // 0x14076c915: xor r9, rdx
    r9 = v6159;

    // 0x14076c91c: mov rcx, r9
    rcx = v6170;

    // 0x14076c923: mov rbx, r9
    rbx = v6170;

    // 0x14076c937: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4247;

    // 0x14076c958: lea rax, [r11 + rbx]
    rax = v6238;

    // 0x14076c95c: sub rax, r12
    rax = v6256;

    // 0x14076c97b: sub r11, rax
    r11 = v6106;

    // 0x14076c988: mov rax, qword ptr [rbp - 0x18]
    rax = v3009;

    // 0x14076c98c: mov r14, rax
    r14 = v6303;

    // 0x14076c98f: xor r14, r9
    r14 = t51;

    // 0x14076c992: imul r14, r9
    r14 = t52;

    // 0x14076c996: mov rcx, r14
    rcx = v6314;

    // 0x14076c999: shr rcx, 0x3c
    rcx = t53;

    // 0x14076c99d: mov r13, r14
    r13 = v6314;

    // 0x14076c9a0: shr r13, 0x20
    r13 = t54;

    // 0x14076c9a4: shr r13, cl
    r13 = t55;

    // 0x14076c9b1: add rsi, r11
    rsi = v6343;

    // 0x14076c9b4: xor r13, r14
    r13 = t56;

    // 0x14076c9b7: imul r13, r9
    r13 = t57;

    // 0x14076c9c5: mov r11, rax
    r11 = v6303;

    // 0x14076c9c8: xor r11, r9
    r11 = t58;

    // 0x14076c9cb: imul r11, r9
    r11 = t59;

    // 0x14076c9cf: mov rcx, r11
    rcx = v6375;

    // 0x14076c9d2: shr rcx, 0x3c
    rcx = t60;

    // 0x14076c9d6: mov r14, r11
    r14 = v6375;

    // 0x14076c9d9: shr r14, 0x20
    r14 = t61;

    // 0x14076c9dd: shr r14, cl
    r14 = t62;

    // 0x14076c9e0: xor r14, r11
    r14 = t63;

    // 0x14076c9e3: imul r14, r9
    r14 = t64;

    // 0x14076c9e7: xor r14, r13
    r14 = t65;

    // 0x14076c9f4: mov r11, rax
    r11 = v6303;

    // 0x14076c9f7: xor r11, r9
    r11 = t66;

    // 0x14076c9fa: imul r11, r9
    r11 = t67;

    // 0x14076c9fe: mov rcx, r11
    rcx = v6433;

    // 0x14076ca01: shr rcx, 0x3c
    rcx = t68;

    // 0x14076ca05: mov r15, r11
    r15 = v6433;

    // 0x14076ca08: shr r15, 0x20
    r15 = t69;

    // 0x14076ca0c: shr r15, cl
    r15 = t70;

    // 0x14076ca19: xor rcx, r14
    rcx = t71;

    // 0x14076ca1c: xor r15, r11
    r15 = t72;

    // 0x14076ca1f: imul r15, r9
    r15 = t73;

    // 0x14076ca23: xor r15, r13
    r15 = t74;

    // 0x14076ca30: xor r9, r15
    r9 = t75;

    // 0x14076ca33: or r9, rcx
    r9 = t76;

    // 0x14076ca40: mov r14, rax
    r14 = v6303;

    // 0x14076ca43: mov r10, rax
    r10 = v6303;

    // 0x14076ca46: xor r14, r11
    r14 = t77;

    // 0x14076ca49: imul r14, r11
    r14 = t78;

    // 0x14076ca4d: mov rcx, r14
    rcx = v6518;

    // 0x14076ca50: shr rcx, 0x3c
    rcx = t79;

    // 0x14076ca54: mov r15, r14
    r15 = v6518;

    // 0x14076ca57: shr r15, 0x20
    r15 = t80;

    // 0x14076ca5b: shr r15, cl
    r15 = t81;

    // 0x14076ca5e: xor r15, r14
    r15 = t82;

    // 0x14076ca61: imul r15, r11
    r15 = t83;

    // 0x14076ca65: xor r15, r13
    r15 = t84;

    // 0x14076ca72: xor rcx, r15
    rcx = t85;

    // 0x14076ca75: mov r15, qword ptr [rbp - 0x98]
    r15 = v2820;

    // 0x14076ca7f: mov rax, qword ptr [rbp - 0x58]
    rax = v3440;

    // 0x14076ca94: or rcx, r9
    rcx = t86;

    // 0x14076ca97: sete dl
    rdx = t87;

    // 0x14076caa4: mov r11, r10
    r11 = v6509;

    // 0x14076caa7: xor r11, r9
    r11 = t88;

    // 0x14076caaa: imul r11, r9
    r11 = t89;

    // 0x14076caae: mov rcx, r11
    rcx = v6631;

    // 0x14076cab1: shr rcx, 0x3c
    rcx = t90;

    // 0x14076cab5: mov r14, r11
    r14 = v6631;

    // 0x14076cab8: shr r14, 0x20
    r14 = t91;

    // 0x14076cabc: shr r14, cl
    r14 = t92;

    // 0x14076cac9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4455;

    // 0x14076cacd: mov r10, qword ptr [rbp - 0x28]
    r10 = v5356;

    // 0x14076cad5: mov rcx, rdx
    rcx = v6618;

    // 0x14076cada: xor r14, r11
    r14 = t93;

    // 0x14076cadd: imul r14, r9
    r14 = t94;

    // 0x14076cae1: xor r14, r13
    r14 = t95;

    // 0x14076cae4: add r14, qword ptr [rbp - 0xf8]
    r14 = v6697;

    // 0x14076caeb: mov rax, qword ptr [rbp - 0x100]
    rax = v6080;

    // 0x14076caf2: sub r14, rax
    r14 = v6704;

    // 0x14076caf5: sub r14, r12
    r14 = v6714;

    // 0x14076caf8: sub r14, rdi
    r14 = v6722;

    // 0x14076cafb: sub r14, rsi
    r14 = v6730;

    // 0x14076cb08: add rdx, r14
    rdx = t96;

    // 0x14076cb0b: add r8, qword ptr [rbp - 0xe0]
    r8 = v2983;

    // 0x14076cb12: add r8, qword ptr [rbp - 0x108]
    r8 = v6756;

    // 0x14076cb19: add r8, rax
    r8 = v6764;

    // 0x14076cb1c: add r8, qword ptr [rbp - 0xf0]
    r8 = v6772;

    // 0x14076cb23: add r8, rsi
    r8 = v6780;

    // 0x14076cb37: mov r8, rcx
    r8 = v6679;

    // 0x14076cb3d: mov rbx, r15
    rbx = v6574;

    // 0x14076cb46: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3306;

    // 0x14076cb50: add rax, rdx
    rax = v6798;

    // 0x14076cb61: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2996;

    // 0x14076cb68: imul rax, rdx
    rax = t97;

    // 0x14076cb6c: sub rax, rsi
    rax = v6863;

    // 0x14076cb6f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2883;

    // 0x14076cb77: add rax, rsi
    rax = v6833;

    // 0x14076cb7a: mov r12, qword ptr [rbp - 0x10]
    r12 = v5839;

    // 0x14076cb7e: or r12, qword ptr [rbp - 0x30]
    r12 = v5467;

    // 0x14076cb82: sub rdx, rax
    rdx = v6861;

    // 0x14076cb85: mov rcx, rdx
    rcx = v6898;

    // 0x14076cb88: mov r9, rdx
    r9 = v6898;

    // 0x14076cb93: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3035;

    // 0x14076cb9a: mov rdx, rsi
    rdx = v6925;

    // 0x14076cb9d: sub rdx, rax
    rdx = v6927;

    // 0x14076cba0: add rax, rcx
    rax = v6910;

    // 0x14076cba3: sub rdx, rcx
    rdx = v6929;

    // 0x14076cba6: sub r9, rcx
    r9 = v6908;

    // 0x14076cba9: mov r11, qword ptr [rbp - 0x48]
    r11 = v6209;

    // 0x14076cbad: mov r15, r11
    r15 = v6961;

    // 0x14076cbb0: mov r10, qword ptr [rbp - 0x38]
    r10 = v6124;

    // 0x14076cbb4: or r15, r10
    r15 = v6965;

    // 0x14076cbbb: add rax, rdx
    rax = v6974;

    // 0x14076cbbe: mov rcx, r9
    rcx = v6953;

    // 0x14076cbc1: sub rcx, rdx
    rcx = v6986;

    // 0x14076cbc4: mov rdx, r8
    rdx = v6810;

    // 0x14076cbc7: mov r9, qword ptr [rbp - 0x50]
    r9 = v6587;

    // 0x14076cbcb: or rdx, r9
    rdx = v6998;

    // 0x14076cbd2: mov r13, rdx
    r13 = v7000;

    // 0x14076cbd9: add rcx, rax
    rcx = v6978;

    // 0x14076cbe3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3009;

    // 0x14076cbe7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3115;

    // 0x14076cbeb: sub rcx, rdx
    rcx = t98;

    // 0x14076cbee: mov r14, r12
    r14 = v6891;

    // 0x14076cbf1: or r14, rdi
    r14 = v6875;

    // 0x14076cbf4: mov rax, r14
    rax = v7057;

    // 0x14076cbff: mov rdi, rcx
    rdi = v7047;

    // 0x14076cc02: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4178;

    // 0x14076cc06: sub rcx, rdx
    rcx = t99;

    // 0x14076cc09: add rdx, rax
    rdx = v7045;

    // 0x14076cc0c: sub rcx, rax
    rcx = v7085;

    // 0x14076cc0f: sub rdi, rax
    rdi = v7081;

    // 0x14076cc16: add rdx, rcx
    rdx = v7093;

    // 0x14076cc19: mov rax, rdi
    rax = v7109;

    // 0x14076cc1c: sub rax, rcx
    rax = v7129;

    // 0x14076cc23: add rax, rdx
    rax = v7121;

    // 0x14076cc2a: mov rax, rsi
    rax = v6925;

    // 0x14076cc2d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3169;

    // 0x14076cc34: sub rax, rcx
    rax = v7162;

    // 0x14076cc37: or r10, r9
    r10 = v6998;

    // 0x14076cc3e: or r10, r8
    r10 = v6810;

    // 0x14076cc41: or r10, r11
    r10 = v6961;

    // 0x14076cc44: or r10, r14
    r10 = v7057;

    // 0x14076cc4f: add rax, rcx
    rax = v7164;

    // 0x14076cc73: mov dl, byte ptr [rbp - 1]
    rdx = t100;

    // 0x14076cc76: or dl, byte ptr [rbp - 0x60]
    rdx = t101;

    // 0x14076cc7f: or rdx, r8
    rdx = v7277;

    // 0x14076cc82: imul rdx, rcx
    rdx = v7258;

    // 0x14076cc9d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3306;

    // 0x14076cca7: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3128;

    // 0x14076ccae: or eax, ebx
    rax = t102;

    // 0x14076ccb0: lea r13d, [r8 + rbx]
    r13 = t103;

    // 0x14076ccb4: mov ecx, r13d
    rcx = t103;

    // 0x14076ccbf: mov r12d, ebx
    r12 = t104;

    // 0x14076ccc2: and r12d, edi
    r12 = t105;

    // 0x14076ccc5: and ecx, edi
    rcx = t106;

    // 0x14076ccca: mov r11, rbx
    r11 = v7325;

    // 0x14076cccd: shr r11, 0x1d
    r11 = t107;

    // 0x14076ccd1: mov esi, r11d
    rsi = t108;

    // 0x14076ccd4: and esi, edi
    rsi = t109;

    // 0x14076ccd6: mov rax, r8
    rax = v7321;

    // 0x14076ccdd: lea r10d, [rax + r11]
    r10 = t110;

    // 0x14076cce1: or r11d, eax
    r11 = t111;

    // 0x14076ccf4: seta r12b
    r12 = t112;

    // 0x14076ccf8: add r10d, r14d
    r10 = t110;

    // 0x14076ccfb: mov ecx, r10d
    rcx = t110;

    // 0x14076ccfe: and ecx, edi
    rcx = t113;

    // 0x14076cd03: sub r10d, r12d
    r10 = t114;

    // 0x14076cd06: mov edx, r10d
    rdx = t114;

    // 0x14076cd09: and edx, edi
    rdx = t115;

    // 0x14076cd0b: shl r10, 0x1d
    r10 = t116;

    // 0x14076cd0f: or r10, r13
    r10 = v7495;

    // 0x14076cd16: shr rbx, 0x3a
    rbx = t117;

    // 0x14076cd1d: or dil, bl
    rdi = t118;

    // 0x14076cd22: seta sil
    rsi = t119;

    // 0x14076cd39: mov r13, qword ptr [rbp - 0x110]
    r13 = v2673;

    // 0x14076cd40: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6840;

    // 0x14076cd48: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7024;

    // 0x14076cd53: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7143;

    // 0x14076cd5b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7228;

    // 0x14076cd6d: seta al
    rax = t120;

    // 0x14076cd70: add r11d, r12d
    r11 = t121;

    // 0x14076cd73: neg r11d
    r11 = t122;

    // 0x14076cd7d: sete cl
    rcx = t123;

    // 0x14076cd80: add r8b, bl
    r8 = t118;

    // 0x14076cd83: add r8b, r14b
    r8 = t118;

    // 0x14076cd86: and r12b, cl
    r12 = t124;

    // 0x14076cd89: or r12b, al
    r12 = t125;

    // 0x14076cd8c: add r12b, dil
    r12 = t126;

    // 0x14076cd8f: sub r8b, r12b
    r8 = t127;

    // 0x14076cd9c: and rax, r10
    rax = t128;

    // 0x14076cd9f: movzx ecx, r8b
    rcx = t129;

    // 0x14076cda3: shl rcx, 0x3a
    rcx = t130;

    // 0x14076cda7: or rax, rcx
    rax = t131;

    // 0x14076cdaa: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3063;

    // 0x14076cdb1: sub rdx, rax
    rdx = t132;

    // 0x14076cdb4: mov rcx, rdx
    rcx = v7750;

    // 0x14076cdb7: mov r9, qword ptr [rbp - 0x28]
    r9 = v7057;

    // 0x14076cdbf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4178;

    // 0x14076cdc3: sub rsi, rax
    rsi = t133;

    // 0x14076cdc6: add rax, rcx
    rax = v7741;

    // 0x14076cdc9: sub rsi, rcx
    rsi = v7768;

    // 0x14076cdcc: sub rdx, rcx
    rdx = v7750;

    // 0x14076cdd3: add rax, rsi
    rax = v7776;

    // 0x14076cdd6: sub rdx, rsi
    rdx = v7792;

    // 0x14076cdd9: mov r12, qword ptr [rbp - 0x30]
    r12 = v7000;

    // 0x14076cde1: add rdx, rax
    rdx = v7804;

    // 0x14076cdfd: mov rax, qword ptr [rbp - 0x70]
    rax = v2883;

    // 0x14076ce25: mov r8, qword ptr [rbp - 0x78]
    r8 = v2807;

    // 0x14076ce32: mov r11, qword ptr [rbp - 0x10]
    r11 = v6891;

    // 0x14076ce36: or rax, r11
    rax = v7897;

    // 0x14076ce47: mov rdi, rax
    rdi = v7908;

    // 0x14076ce4e: add rdi, rdx
    rdi = v7886;

    // 0x14076ce5d: add rcx, rax
    rcx = v7928;

    // 0x14076ce60: add rcx, qword ptr [rbp - 0x90]
    rcx = v5204;

    // 0x14076ce6b: add r8, rax
    r8 = v7928;

    // 0x14076ce72: add rdi, rcx
    rdi = v7966;

    // 0x14076ce75: sub r8, rcx
    r8 = v7958;

    // 0x14076ce7c: add r8, rdi
    r8 = v7970;

    // 0x14076ce90: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2820;

    // 0x14076ce9a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3076;

    // 0x14076cea1: sub rdx, rax
    rdx = t134;

    // 0x14076ceae: add rcx, rdx
    rcx = t135;

    // 0x14076cebe: mov r8, qword ptr [rbp - 0x68]
    r8 = v7206;

    // 0x14076cec6: add rdx, rcx
    rdx = v8042;

    // 0x14076ced0: mov r10, qword ptr [rbp - 0x138]
    r10 = v3141;

    // 0x14076ced7: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3396;

    // 0x14076cede: sub r10, rcx
    r10 = v8075;

    // 0x14076cee1: mov rdx, r9
    rdx = v7760;

    // 0x14076cef5: sub rax, rcx
    rax = v8095;

    // 0x14076cef8: mov r9, rcx
    r9 = v8077;

    // 0x14076cefb: sub rax, rdx
    rax = v8102;

    // 0x14076cefe: mov rdi, rdx
    rdi = v8089;

    // 0x14076cf16: mov bl, byte ptr [rbp - 0x88]
    rbx = t136;

    // 0x14076cf1c: or bl, al
    rbx = t137;

    // 0x14076cf1e: and bl, dl
    rbx = t138;

    // 0x14076cf24: or r15, r12
    r15 = v7820;

    // 0x14076cf27: movzx eax, bl
    rax = t139;

    // 0x14076cf2a: or r15, rax
    r15 = v8172;

    // 0x14076cf2d: mov rax, qword ptr [rbp - 0x140]
    rax = v3154;

    // 0x14076cf34: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3089;

    // 0x14076cf3b: sub rdx, rax
    rdx = t140;

    // 0x14076cf3e: imul r15, rdx
    r15 = t141;

    // 0x14076cf42: add r15, rax
    r15 = t142;

    // 0x14076cf59: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3102;

    // 0x14076cf60: sub rsi, rax
    rsi = t143;

    // 0x14076cf6d: add rdx, rsi
    rdx = t144;

    // 0x14076cf81: add rsi, rdx
    rsi = v8251;

    // 0x14076cf8f: sub r10, rdi
    r10 = v8079;

    // 0x14076cf92: add rax, rcx
    rax = v8159;

    // 0x14076cf95: sub r10, rcx
    r10 = v8280;

    // 0x14076cf9c: add r10, rax
    r10 = v8288;

    // 0x14076cfb4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6209;

    // 0x14076cfbc: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3061;

    // 0x14076cfc3: add r14, rcx
    r14 = v8343;

    // 0x14076cfc6: sub rcx, rax
    rcx = v8343;

    // 0x14076cfd6: add rax, qword ptr [rbp - 0xe0]
    rax = v2983;

    // 0x14076cfea: mov r10, qword ptr [rbp - 0x50]
    r10 = v6587;

    // 0x14076cff2: add rcx, rdx
    rcx = v8381;

    // 0x14076d006: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7865;

    // 0x14076d00a: add rax, rdi
    rax = v8414;

    // 0x14076d011: sub rdi, rax
    rdi = v8416;

    // 0x14076d01e: add rcx, rdi
    rcx = v8438;

    // 0x14076d026: sub rdi, rcx
    rdi = v8430;

    // 0x14076d033: add rdx, rdi
    rdx = v8460;

    // 0x14076d03a: sub rdi, rdx
    rdi = v8452;

    // 0x14076d047: add rsi, rdi
    rsi = v8482;

    // 0x14076d04e: sub rdi, rsi
    rdi = v8474;

    // 0x14076d051: mov r10, rdi
    r10 = v8496;

    // 0x14076d05e: add rdi, r10
    rdi = v8506;

    // 0x14076d066: add r14, rax
    r14 = v8345;

    // 0x14076d069: add r14, rcx
    r14 = v8520;

    // 0x14076d06c: add r14, rdx
    r14 = v8528;

    // 0x14076d06f: add r14, rsi
    r14 = v8536;

    // 0x14076d072: add r14, rdi
    r14 = v8544;

    // 0x14076d086: mov r12, r13
    r12 = v7581;

    // 0x14076d090: pop rbp
    rbp = v2057;

    // 0x1404021ae: mov rsp, r12
    rsp = v8578;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7596;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7609;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7622;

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
    r9 = v7826;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7990;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8056;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8197;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8259;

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
    rdx = v8308;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8612;

    // 0x14014ff7b: mov rax, rcx
    rax = v8606;

    // 0x14014ff88: mov r10, rsi
    r10 = v8740;

    // 0x14014ff8b: imul r10, r8
    r10 = t145;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8748;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t146;

    // 0x14014ff96: mov rcx, r10
    rcx = v8748;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t147;

    // 0x14014ff9d: shr rbx, cl
    rbx = t148;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8662;

    // 0x14014ffa3: xor rbx, r10
    rbx = t149;

    // 0x14014ffa6: imul rbx, r8
    rbx = t150;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t151;

    // 0x14014ffb1: or rax, r9
    rax = v8636;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t152;

    // 0x14014ffc9: neg rcx
    rcx = t153;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t154;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t155;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t156;

    // 0x14014fff8: imul rdx, rbx
    rdx = t157;

    // 0x140150003: sub r9, rdx
    r9 = t158;

    // 0x140150006: mov rdx, rax
    rdx = v8804;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t159;
    *(uint8_t*)0x7fff001fee4e = t160;
    *(uint8_t*)0x7fff001fee4d = t161;
    *(uint8_t*)0x7fff001fee4c = t162;
    *(uint8_t*)0x7fff001fee4b = t163;
    *(uint8_t*)0x7fff001fee4a = t164;
    *(uint8_t*)0x7fff001fee49 = t165;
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
    *(uint8_t*)0x7fff001fee77 = t166;
    *(uint8_t*)0x7fff001fee76 = t167;
    *(uint8_t*)0x7fff001fee75 = t168;
    *(uint8_t*)0x7fff001fee74 = t169;
    *(uint8_t*)0x7fff001fee73 = t170;
    *(uint8_t*)0x7fff001fee72 = t171;
    *(uint8_t*)0x7fff001fee71 = t172;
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
    *(uint8_t*)0x7fff001fee97 = t173;
    *(uint8_t*)0x7fff001fee96 = t174;
    *(uint8_t*)0x7fff001fee95 = t175;
    *(uint8_t*)0x7fff001fee94 = t176;
    *(uint8_t*)0x7fff001fee93 = t177;
    *(uint8_t*)0x7fff001fee92 = t178;
    *(uint8_t*)0x7fff001fee91 = t179;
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
    *(uint8_t*)0x7fff001feecf = t180;
    *(uint8_t*)0x7fff001feece = t181;
    *(uint8_t*)0x7fff001feecd = t182;
    *(uint8_t*)0x7fff001feecc = t183;
    *(uint8_t*)0x7fff001feecb = t184;
    *(uint8_t*)0x7fff001feeca = t185;
    *(uint8_t*)0x7fff001feec9 = t186;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t187;
    *(uint8_t*)0x7fff001fee26 = t188;
    *(uint8_t*)0x7fff001fee25 = t189;
    *(uint8_t*)0x7fff001fee24 = t190;
    *(uint8_t*)0x7fff001fee23 = t191;
    *(uint8_t*)0x7fff001fee22 = t192;
    *(uint8_t*)0x7fff001fee21 = t193;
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
    *(uint8_t*)0x7fff001fef2f = t194;
    *(uint8_t*)0x7fff001fef2e = t195;
    *(uint8_t*)0x7fff001fef2d = t196;
    *(uint8_t*)0x7fff001fef2c = t197;
    *(uint8_t*)0x7fff001fef2b = t198;
    *(uint8_t*)0x7fff001fef2a = t199;
    *(uint8_t*)0x7fff001fef29 = t200;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t201;
    *(uint8_t*)0x7fff001fef3e = t202;
    *(uint8_t*)0x7fff001fef3d = t203;
    *(uint8_t*)0x7fff001fef3c = t204;
    *(uint8_t*)0x7fff001fef3b = t205;
    *(uint8_t*)0x7fff001fef3a = t206;
    *(uint8_t*)0x7fff001fef39 = t207;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t208;
    *(uint8_t*)0x7fff001fef46 = t209;
    *(uint8_t*)0x7fff001fef45 = t210;
    *(uint8_t*)0x7fff001fef44 = t211;
    *(uint8_t*)0x7fff001fef43 = t212;
    *(uint8_t*)0x7fff001fef42 = t213;
    *(uint8_t*)0x7fff001fef41 = t214;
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
    *(uint8_t*)0x7fff001fef67 = t215;
    *(uint8_t*)0x7fff001fef66 = t216;
    *(uint8_t*)0x7fff001fef65 = t217;
    *(uint8_t*)0x7fff001fef64 = t218;
    *(uint8_t*)0x7fff001fef63 = t219;
    *(uint8_t*)0x7fff001fef62 = t220;
    *(uint8_t*)0x7fff001fef61 = t221;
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
    *(uint8_t*)0x7fff001fef97 = t222;
    *(uint8_t*)0x7fff001fef96 = t223;
    *(uint8_t*)0x7fff001fef95 = t224;
    *(uint8_t*)0x7fff001fef94 = t225;
    *(uint8_t*)0x7fff001fef93 = t226;
    *(uint8_t*)0x7fff001fef92 = t227;
    *(uint8_t*)0x7fff001fef91 = t228;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t229;
    *(uint8_t*)0x7fff001fef9e = t230;
    *(uint8_t*)0x7fff001fef9d = t231;
    *(uint8_t*)0x7fff001fef9c = t232;
    *(uint8_t*)0x7fff001fef9b = t233;
    *(uint8_t*)0x7fff001fef9a = t234;
    *(uint8_t*)0x7fff001fef99 = t235;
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
    *(uint8_t*)0x7fff001fefb7 = t236;
    *(uint8_t*)0x7fff001fefb6 = t237;
    *(uint8_t*)0x7fff001fefb5 = t238;
    *(uint8_t*)0x7fff001fefb4 = t239;
    *(uint8_t*)0x7fff001fefb3 = t240;
    *(uint8_t*)0x7fff001fefb2 = t241;
    *(uint8_t*)0x7fff001fefb1 = t242;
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

    // 0x14048323e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426e498b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426e4999: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1426e49ae: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14076be14: push rbp
    *(uint8_t*)0x7fff001fee37 = t215;
    *(uint8_t*)0x7fff001fee36 = t216;
    *(uint8_t*)0x7fff001fee35 = t217;
    *(uint8_t*)0x7fff001fee34 = t218;
    *(uint8_t*)0x7fff001fee33 = t219;
    *(uint8_t*)0x7fff001fee32 = t220;
    *(uint8_t*)0x7fff001fee31 = t221;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14076be2f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x14076be58: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2842;

    // 0x14076be7d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xef9befae66812fa7;

    // 0x14076be80: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14076be91: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xef9befae66812fa8;

    // 0x14076be9f: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x14076bec0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x2e;
    *(uint8_t*)0x7fff001fed56 = 0xef;
    *(uint8_t*)0x7fff001fed55 = 0xf0;
    *(uint8_t*)0x7fff001fed54 = 0x57;
    *(uint8_t*)0x7fff001fed53 = 0xbf;
    *(uint8_t*)0x7fff001fed52 = 0x26;
    *(uint8_t*)0x7fff001fed51 = 0x54;
    *(uint64_t*)0x7fff001fed50 = v2983;

    // 0x14076becc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t243;
    *(uint8_t*)0x7fff001fed86 = t244;
    *(uint8_t*)0x7fff001fed85 = t245;
    *(uint8_t*)0x7fff001fed84 = t246;
    *(uint8_t*)0x7fff001fed83 = t247;
    *(uint8_t*)0x7fff001fed82 = t248;
    *(uint8_t*)0x7fff001fed81 = t249;
    *(uint64_t*)0x7fff001fed80 = v2996;

    // 0x14076bed8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t250;
    *(uint8_t*)0x7fff001fee1e = t251;
    *(uint8_t*)0x7fff001fee1d = t252;
    *(uint8_t*)0x7fff001fee1c = t253;
    *(uint8_t*)0x7fff001fee1b = t254;
    *(uint8_t*)0x7fff001fee1a = t255;
    *(uint8_t*)0x7fff001fee19 = t256;
    *(uint64_t*)0x7fff001fee18 = v3009;

    // 0x14076bee1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3022;

    // 0x14076beea: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t257;
    *(uint8_t*)0x7fff001fed8e = t258;
    *(uint8_t*)0x7fff001fed8d = t259;
    *(uint8_t*)0x7fff001fed8c = t260;
    *(uint8_t*)0x7fff001fed8b = t261;
    *(uint8_t*)0x7fff001fed8a = t262;
    *(uint8_t*)0x7fff001fed89 = t263;
    *(uint64_t*)0x7fff001fed88 = v3035;

    // 0x14076bef9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t264;
    *(uint8_t*)0x7fff001fedf6 = t265;
    *(uint8_t*)0x7fff001fedf5 = t266;
    *(uint8_t*)0x7fff001fedf4 = t267;
    *(uint8_t*)0x7fff001fedf3 = t268;
    *(uint8_t*)0x7fff001fedf2 = t269;
    *(uint8_t*)0x7fff001fedf1 = t270;
    *(uint64_t*)0x7fff001fedf0 = v3048;

    // 0x14076bf0d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t271;
    *(uint8_t*)0x7fff001fed16 = t272;
    *(uint8_t*)0x7fff001fed15 = t273;
    *(uint8_t*)0x7fff001fed14 = t274;
    *(uint8_t*)0x7fff001fed13 = t275;
    *(uint8_t*)0x7fff001fed12 = t276;
    *(uint8_t*)0x7fff001fed11 = t277;
    *(uint64_t*)0x7fff001fed10 = v3063;

    // 0x14076bf1c: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = t278;
    *(uint8_t*)0x7fff001fed0e = t279;
    *(uint8_t*)0x7fff001fed0d = t280;
    *(uint8_t*)0x7fff001fed0c = t281;
    *(uint8_t*)0x7fff001fed0b = t282;
    *(uint8_t*)0x7fff001fed0a = t283;
    *(uint8_t*)0x7fff001fed09 = t284;
    *(uint64_t*)0x7fff001fed08 = v3076;

    // 0x14076bf2b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t285;
    *(uint8_t*)0x7fff001fed66 = t286;
    *(uint8_t*)0x7fff001fed65 = t287;
    *(uint8_t*)0x7fff001fed64 = t288;
    *(uint8_t*)0x7fff001fed63 = t289;
    *(uint8_t*)0x7fff001fed62 = t290;
    *(uint8_t*)0x7fff001fed61 = t291;
    *(uint64_t*)0x7fff001fed60 = v3089;

    // 0x14076bf3a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t292;
    *(uint8_t*)0x7fff001fed5e = t293;
    *(uint8_t*)0x7fff001fed5d = t294;
    *(uint8_t*)0x7fff001fed5c = t295;
    *(uint8_t*)0x7fff001fed5b = t296;
    *(uint8_t*)0x7fff001fed5a = t297;
    *(uint8_t*)0x7fff001fed59 = t298;
    *(uint64_t*)0x7fff001fed58 = v3102;

    // 0x14076bf49: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t299;
    *(uint8_t*)0x7fff001fedce = t300;
    *(uint8_t*)0x7fff001fedcd = t301;
    *(uint8_t*)0x7fff001fedcc = t302;
    *(uint8_t*)0x7fff001fedcb = t303;
    *(uint8_t*)0x7fff001fedca = t304;
    *(uint8_t*)0x7fff001fedc9 = t305;
    *(uint64_t*)0x7fff001fedc8 = v3115;

    // 0x14076bf55: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t306;
    *(uint8_t*)0x7fff001fed6e = t307;
    *(uint8_t*)0x7fff001fed6d = t308;
    *(uint8_t*)0x7fff001fed6c = t309;
    *(uint8_t*)0x7fff001fed6b = t310;
    *(uint8_t*)0x7fff001fed6a = t311;
    *(uint8_t*)0x7fff001fed69 = t312;
    *(uint64_t*)0x7fff001fed68 = v3128;

    // 0x14076bf64: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t313;
    *(uint8_t*)0x7fff001fecfe = t314;
    *(uint8_t*)0x7fff001fecfd = t315;
    *(uint8_t*)0x7fff001fecfc = t316;
    *(uint8_t*)0x7fff001fecfb = t317;
    *(uint8_t*)0x7fff001fecfa = t318;
    *(uint8_t*)0x7fff001fecf9 = t319;
    *(uint64_t*)0x7fff001fecf8 = v3141;

    // 0x14076bf73: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x64;
    *(uint8_t*)0x7fff001fecf6 = 0x95;
    *(uint8_t*)0x7fff001fecf5 = 0x8f;
    *(uint8_t*)0x7fff001fecf4 = 0x16;
    *(uint8_t*)0x7fff001fecf3 = 0x6f;
    *(uint8_t*)0x7fff001fecf2 = 0xe1;
    *(uint8_t*)0x7fff001fecf1 = 0x7;
    *(uint64_t*)0x7fff001fecf0 = v3154;

    // 0x14076bf88: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3169;

    // 0x14076bfb3: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2883;

    // 0x14076bfce: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3061;

    // 0x14076bfd8: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2916;

    // 0x14076bff1: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3306;

    // 0x14076c03a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3396;

    // 0x14076c04b: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x58096fff6200f069;

    // 0x14076c04e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14076c05f: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x58096fff6200f06a;

    // 0x14076c09b: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x7fff001fed4f = t285;
    *(uint8_t*)0x7fff001fed4e = t286;
    *(uint8_t*)0x7fff001fed4d = t287;
    *(uint8_t*)0x7fff001fed4c = t288;
    *(uint8_t*)0x7fff001fed4b = t289;
    *(uint8_t*)0x7fff001fed4a = t290;
    *(uint8_t*)0x7fff001fed49 = t291;
    *(uint64_t*)0x7fff001fed48 = v3089;

    // 0x14076c0c0: mov qword ptr [r8 + rax], rsi
    *(uint8_t*)0x7fff001fed4f = t257;
    *(uint8_t*)0x7fff001fed4e = t258;
    *(uint8_t*)0x7fff001fed4d = t259;
    *(uint8_t*)0x7fff001fed4c = t260;
    *(uint8_t*)0x7fff001fed4b = t261;
    *(uint8_t*)0x7fff001fed4a = t262;
    *(uint8_t*)0x7fff001fed49 = t263;
    *(uint64_t*)0x7fff001fed48 = v3035;

    // 0x14076c0e5: mov qword ptr [r8 + rax], r13
    *(uint8_t*)0x7fff001fed4f = t278;
    *(uint8_t*)0x7fff001fed4e = t279;
    *(uint8_t*)0x7fff001fed4d = t280;
    *(uint8_t*)0x7fff001fed4c = t281;
    *(uint8_t*)0x7fff001fed4b = t282;
    *(uint8_t*)0x7fff001fed4a = t283;
    *(uint8_t*)0x7fff001fed49 = t284;
    *(uint64_t*)0x7fff001fed48 = v3076;

    // 0x14076c10e: mov qword ptr [r8 + rax], rcx
    *(uint64_t*)0x7fff001fed48 = v3613;

    // 0x14076c13a: mov qword ptr [rsi + r8], rax
    *(uint8_t*)0x7fff001fed4f = t320;
    *(uint8_t*)0x7fff001fed4e = t321;
    *(uint8_t*)0x7fff001fed4d = t322;
    *(uint8_t*)0x7fff001fed4c = t323;
    *(uint8_t*)0x7fff001fed4b = t324;
    *(uint8_t*)0x7fff001fed4a = t325;
    *(uint8_t*)0x7fff001fed49 = t326;
    *(uint64_t*)0x7fff001fed48 = v3659;

    // 0x14076c166: mov qword ptr [rdx + r8], rax
    *(uint8_t*)0x7fff001fed4f = t327;
    *(uint8_t*)0x7fff001fed4e = t328;
    *(uint8_t*)0x7fff001fed4d = t329;
    *(uint8_t*)0x7fff001fed4c = t330;
    *(uint8_t*)0x7fff001fed4b = t331;
    *(uint8_t*)0x7fff001fed4a = t332;
    *(uint8_t*)0x7fff001fed49 = t333;
    *(uint64_t*)0x7fff001fed48 = v3703;

    // 0x14076c177: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb3af15b3b7993f0b;

    // 0x14076c18a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb3af15b3b7993f0c;

    // 0x14076c216: mov qword ptr [r8 + rcx], r9
    *(uint64_t*)0x7fff001fed48 = v3874;

    // 0x14076c27a: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fed4f = t334;
    *(uint8_t*)0x7fff001fed4e = t335;
    *(uint8_t*)0x7fff001fed4d = t336;
    *(uint8_t*)0x7fff001fed4c = t337;
    *(uint8_t*)0x7fff001fed4b = t338;
    *(uint8_t*)0x7fff001fed4a = t339;
    *(uint8_t*)0x7fff001fed49 = t340;
    *(uint64_t*)0x7fff001fed48 = v4001;

    // 0x14076c2a2: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3747;

    // 0x14076c2a9: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4064;

    // 0x14076c2bd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x85;
    *(uint8_t*)0x7fff001fedd6 = 0x8;
    *(uint8_t*)0x7fff001fedd5 = 0x3c;
    *(uint8_t*)0x7fff001fedd4 = 0x5e;
    *(uint8_t*)0x7fff001fedd3 = 0x76;
    *(uint8_t*)0x7fff001fedd2 = 0xdc;
    *(uint8_t*)0x7fff001fedd1 = 0x6c;
    *(uint64_t*)0x7fff001fedd0 = v4085;

    // 0x14076c2d4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4121;

    // 0x14076c30f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x65;
    *(uint8_t*)0x7fff001fedf6 = 0xe8;
    *(uint8_t*)0x7fff001fedf5 = 0x59;
    *(uint8_t*)0x7fff001fedf4 = 0x4c;
    *(uint8_t*)0x7fff001fedf3 = 0x43;
    *(uint8_t*)0x7fff001fedf2 = 0xd0;
    *(uint8_t*)0x7fff001fedf1 = 0xe6;
    *(uint64_t*)0x7fff001fedf0 = v4178;

    // 0x14076c344: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4247;

    // 0x14076c3e0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4455;

    // 0x14076c41d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4527;

    // 0x14076c42a: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3440;

    // 0x14076c436: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4573;

    // 0x14076c442: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x65;
    *(uint8_t*)0x7fff001fedae = 0xe8;
    *(uint8_t*)0x7fff001fedad = 0x59;
    *(uint8_t*)0x7fff001fedac = 0x4c;
    *(uint8_t*)0x7fff001fedab = 0x43;
    *(uint8_t*)0x7fff001fedaa = 0xd0;
    *(uint8_t*)0x7fff001feda9 = 0xe6;
    *(uint64_t*)0x7fff001feda8 = v4592;

    // 0x14076c449: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x20;
    *(uint8_t*)0x7fff001fed9e = 0x39;
    *(uint8_t*)0x7fff001fed9d = 0xc1;
    *(uint8_t*)0x7fff001fed9c = 0x24;
    *(uint8_t*)0x7fff001fed9b = 0x91;
    *(uint8_t*)0x7fff001fed9a = 0xc6;
    *(uint8_t*)0x7fff001fed99 = 0x30;
    *(uint64_t*)0x7fff001fed98 = v2820;

    // 0x14076c459: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14076c4ab: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c4b3: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c4b9: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14076c4f0: cmp qword ptr [rbp - 0x30], r10
    *(bytes<0>*)<sym> = v4527;

    // 0x14076c511: cmp r9, r10
    *(bytes<0>*)<sym> = v4672;

    // 0x14076c529: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed4f = 0x65;
    *(uint8_t*)0x7fff001fed4e = 0xe8;
    *(uint8_t*)0x7fff001fed4d = 0x59;
    *(uint8_t*)0x7fff001fed4c = 0x4c;
    *(uint8_t*)0x7fff001fed4b = 0x43;
    *(uint8_t*)0x7fff001fed4a = 0xd0;
    *(uint8_t*)0x7fff001fed49 = 0xe6;
    *(uint64_t*)0x7fff001fed48 = v4916;

    // 0x14076c580: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c588: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c598: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c5a2: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c5cc: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x9d;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0xf9;
    *(uint8_t*)0x7fff001feda4 = 0x15;
    *(uint8_t*)0x7fff001feda3 = 0x47;
    *(uint8_t*)0x7fff001feda2 = 0x23;
    *(uint8_t*)0x7fff001feda1 = 0xc6;
    *(uint64_t*)0x7fff001feda0 = v5204;

    // 0x14076c654: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5356;

    // 0x14076c6c6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5467;

    // 0x14076c6ce: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5485;

    // 0x14076c6eb: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5500;

    // 0x14076c806: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5839;

    // 0x14076c8cf: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6080;

    // 0x14076c8f3: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6124;

    // 0x14076c946: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6209;

    // 0x14076c954: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0xd0;
    *(uint8_t*)0x7fff001fedb6 = 0x98;
    *(uint8_t*)0x7fff001fedb5 = 0xa2;
    *(uint8_t*)0x7fff001fedb4 = 0x19;
    *(uint8_t*)0x7fff001fedb3 = 0x55;
    *(uint8_t*)0x7fff001fedb2 = 0x55;
    *(uint8_t*)0x7fff001fedb1 = 0x4d;
    *(uint64_t*)0x7fff001fedb0 = v6238;

    // 0x14076c974: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6280;

    // 0x14076ca8a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6587;

    // 0x14076cad1: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6664;

    // 0x14076cb53: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x44;
    *(uint8_t*)0x7fff001fee16 = 0x65;
    *(uint8_t*)0x7fff001fee15 = 0xa7;
    *(uint8_t*)0x7fff001fee14 = 0xc9;
    *(uint8_t*)0x7fff001fee13 = 0x15;
    *(uint8_t*)0x7fff001fee12 = 0xa;
    *(uint8_t*)0x7fff001fee11 = 0x49;
    *(uint64_t*)0x7fff001fee10 = v6840;

    // 0x14076cb8f: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6891;

    // 0x14076cbd5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7000;

    // 0x14076cbdc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7024;

    // 0x14076cbf7: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7057;

    // 0x14076cc26: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t341;
    *(uint8_t*)0x7fff001fee1e = t342;
    *(uint8_t*)0x7fff001fee1d = t343;
    *(uint8_t*)0x7fff001fee1c = t344;
    *(uint8_t*)0x7fff001fee1b = t345;
    *(uint8_t*)0x7fff001fee1a = t346;
    *(uint8_t*)0x7fff001fee19 = t347;
    *(uint64_t*)0x7fff001fee18 = v7143;

    // 0x14076cc3a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6810;

    // 0x14076cc47: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7206;

    // 0x14076cc52: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7228;

    // 0x14076ccae: or eax, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x14076ccb0: lea r13d, [r8 + rbx]
    *(bytes<0>*)<sym> = t348;

    // 0x14076ccbf: mov r12d, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x14076ccc2: and r12d, edi
    *(bytes<0>*)<sym> = t349;

    // 0x14076ccc5: and ecx, edi
    *(bytes<0>*)<sym> = t350;

    // 0x14076ccd1: mov esi, r11d
    *(bytes<0>*)<sym> = t351;

    // 0x14076ccd4: and esi, edi
    *(bytes<0>*)<sym> = t352;

    // 0x14076ccdd: lea r10d, [rax + r11]
    *(bytes<0>*)<sym> = t351;

    // 0x14076cce1: or r11d, eax
    *(bytes<0>*)<sym> = t351;

    // 0x14076cce7: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076ccf1: cmp r13d, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x14076ccfe: and ecx, edi
    *(bytes<0>*)<sym> = t354;

    // 0x14076cd03: sub r10d, r12d
    *(bytes<0>*)<sym> = t355;

    // 0x14076cd09: and edx, edi
    *(bytes<0>*)<sym> = t356;

    // 0x14076cd20: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076cd29: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076cd37: cmp edx, ecx
    *(bytes<0>*)<sym> = t357;

    // 0x14076cd44: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = 0x44;
    *(uint8_t*)0x7fff001fee46 = 0x65;
    *(uint8_t*)0x7fff001fee45 = 0xa7;
    *(uint8_t*)0x7fff001fee44 = 0xc9;
    *(uint8_t*)0x7fff001fee43 = 0x15;
    *(uint8_t*)0x7fff001fee42 = 0xa;
    *(uint8_t*)0x7fff001fee41 = 0x49;
    *(uint64_t*)0x7fff001fee40 = v7583;

    // 0x14076cd4f: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7596;

    // 0x14076cd57: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t358;
    *(uint8_t*)0x7fff001fee76 = t359;
    *(uint8_t*)0x7fff001fee75 = t360;
    *(uint8_t*)0x7fff001fee74 = t361;
    *(uint8_t*)0x7fff001fee73 = t362;
    *(uint8_t*)0x7fff001fee72 = t363;
    *(uint8_t*)0x7fff001fee71 = t364;
    *(uint64_t*)0x7fff001fee70 = v7609;

    // 0x14076cd62: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7622;

    // 0x14076cd66: mov qword ptr [r13 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7313;

    // 0x14076cd70: add r11d, r12d
    *(bytes<0>*)<sym> = t365;

    // 0x14076cd73: neg r11d
    *(bytes<0>*)<sym> = t366;

    // 0x14076cd76: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t367;

    // 0x14076cd9f: movzx ecx, r8b
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x14076cde4: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t370;
    *(uint8_t*)0x7fff001fef2e = t371;
    *(uint8_t*)0x7fff001fef2d = t372;
    *(uint8_t*)0x7fff001fef2c = t373;
    *(uint8_t*)0x7fff001fef2b = t374;
    *(uint8_t*)0x7fff001fef2a = t375;
    *(uint8_t*)0x7fff001fef29 = t376;
    *(uint64_t*)0x7fff001fef28 = v7826;

    // 0x14076ce13: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7865;

    // 0x14076ce7f: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7990;

    // 0x14076cec9: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x60;
    *(uint8_t*)0x7fff001fef3e = 0x7c;
    *(uint8_t*)0x7fff001fef3d = 0x61;
    *(uint8_t*)0x7fff001fef3c = 0x23;
    *(uint8_t*)0x7fff001fef3b = 0x32;
    *(uint8_t*)0x7fff001fef3a = 0x8a;
    *(uint8_t*)0x7fff001fef39 = 0xa0;
    *(uint64_t*)0x7fff001fef38 = v8056;

    // 0x14076cf27: movzx eax, bl
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x14076cf45: mov qword ptr [r13 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t379;
    *(uint8_t*)0x7fff001fef46 = t380;
    *(uint8_t*)0x7fff001fef45 = t381;
    *(uint8_t*)0x7fff001fef44 = t382;
    *(uint8_t*)0x7fff001fef43 = t383;
    *(uint8_t*)0x7fff001fef42 = t384;
    *(uint8_t*)0x7fff001fef41 = t385;
    *(uint64_t*)0x7fff001fef40 = v8197;

    // 0x14076cf84: mov qword ptr [r13 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = 0x2c;
    *(uint8_t*)0x7fff001fef66 = 0x52;
    *(uint8_t*)0x7fff001fef65 = 0x43;
    *(uint8_t*)0x7fff001fef64 = 0xc9;
    *(uint8_t*)0x7fff001fef63 = 0xac;
    *(uint8_t*)0x7fff001fef62 = 0xf7;
    *(uint8_t*)0x7fff001fef61 = 0x36;
    *(uint64_t*)0x7fff001fef60 = v8259;

    // 0x14076cf9f: mov qword ptr [r13 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8308;

    // 0x14076cff5: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8395;

    // 0x1404021b1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x1404021b6;

    // 0x1404021be: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x21;
    *(uint64_t*)0x7fff001feff8 = 0x1404021c2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8618;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t386;
    *(uint8_t*)0x7fff001fefee = t387;
    *(uint8_t*)0x7fff001fefed = t388;
    *(uint8_t*)0x7fff001fefec = t389;
    *(uint8_t*)0x7fff001fefeb = t390;
    *(uint8_t*)0x7fff001fefea = t391;
    *(uint8_t*)0x7fff001fefe9 = t392;
    *(uint64_t*)0x7fff001fefe8 = v8626;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t393;
    *(uint8_t*)0x7fff001fefe6 = t394;
    *(uint8_t*)0x7fff001fefe5 = t395;
    *(uint8_t*)0x7fff001fefe4 = t396;
    *(uint8_t*)0x7fff001fefe3 = t397;
    *(uint8_t*)0x7fff001fefe2 = t398;
    *(uint8_t*)0x7fff001fefe1 = t399;
    *(uint64_t*)0x7fff001fefe0 = v8658;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t400;
    *(uint8_t*)0x7fff001fefde = t401;
    *(uint8_t*)0x7fff001fefdd = t402;
    *(uint8_t*)0x7fff001fefdc = t403;
    *(uint8_t*)0x7fff001fefdb = t404;
    *(uint8_t*)0x7fff001fefda = t405;
    *(uint8_t*)0x7fff001fefd9 = t406;
    *(uint64_t*)0x7fff001fefd8 = v8656;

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
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;
```
