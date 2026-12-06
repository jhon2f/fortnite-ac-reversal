# Devirtualized pseudocode — chain bdll_1803a8437

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a8437` |
| seed | `0xaa4e25bcfa30824f` |
| insns_emulated | `3383` |
| expected_insns | `1053` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x49928cb77b97a0b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1024 |
| raw mem_writes | 5877 |
| stmts after lifting | 2557 |
| constant-only writes before fold | 1429 |
| constant-only writes after fold  | 1429 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 716 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.81 |

## Final register state (meta.final_regs)

```
   rax = 0x49928cb77b978f6c
   rcx = 0xa5bfa7c889b14869
   rdx = 0x22fc0d41b74b3aa0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x49928cb77b97a0ba
```

## CSE common sub-expressions

```
    t1 = (v3383 - v2820)
    t2 = (v3427 - v3396)
    t3 = (v3533 + v3437)
    t4 = (v3545 - v3537)
    t5 = (v3525 + v3547)
    t6 = (v3425 & v3576)
    t7 = (0x8 + v3578)
    t8 = (v3598 & v3576)
    t9 = (v3624 >> 0x21)
   t10 = zext<?>(v3641)
   t11 = (v3642 << 0x21)
   t12 = (v3600 - v3555)
   t13 = (v3657 + v3650)
   t14 = (v4190 + v3398)
   t15 = (v4205 + v4197)
   t16 = (v4236 - v4244)
   t17 = (v4256 + v4248)
   t18 = (v4270 + v2795)
   t19 = (v4635 + 0xffffffffffffff00)
   t20 = -(v4270)
   t21 = concat(extract<63:8>(v5027), 0x0)
   t22 = (v5305 ^ v5301)
   t23 = (v5307 * v5301)
   t24 = (v5318 >> 0x3c)
   t25 = (v5327 >> 0x20)
   t26 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t27 = (v5336 ^ v5314)
   t28 = (v5355 * v5301)
   t29 = (v5368 ^ v5366)
   t30 = (v5372 * v5366)
   t31 = (v5383 >> 0x3c)
   t32 = (v5392 >> 0x20)
   t33 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
   t34 = (v5401 ^ v5379)
   t35 = (v5408 * v5366)
   t36 = (v5415 ^ v5362)
   t37 = concat(0x852e0538ca9f14, ((v5470 == 1) ? 0x1 : 0x0))
   t38 = (v5482 ^ v5478)
   t39 = (v5484 * v5478)
   t40 = (v5495 >> 0x3c)
   t41 = (v5504 >> 0x20)
   t42 = (v5506 >> (zext<64>(extract<7:0>(v5497)) & 0x3f))
   t43 = (v5513 ^ v5491)
   t44 = (v5537 * v5478)
   t45 = (v5544 ^ v5362)
   t46 = concat(extract<63:8>(v5522), ((v5563 == 1) ? 0x1 : 0x0))
   t47 = (v5573 ^ v5571)
   t48 = (v5577 * v5571)
   t49 = (v5588 >> 0x3c)
   t50 = (v5597 >> 0x20)
   t51 = (v5599 >> (zext<64>(extract<7:0>(v5590)) & 0x3f))
   t52 = zext<?>(v5617)
   t53 = (v5606 ^ v5584)
   t54 = (v5640 * v5571)
   t55 = (v5647 ^ v5362)
   t56 = concat(0x0, ((v5666 == 1) ? 0x1 : 0x0))
   t57 = (v5676 ^ v5674)
   t58 = (v5678 * v5674)
   t59 = (v5689 >> 0x3c)
   t60 = (v5698 >> 0x20)
   t61 = (v5700 >> (zext<64>(extract<7:0>(v5691)) & 0x3f))
   t62 = (v5707 ^ v5685)
   t63 = (v5714 * v5674)
   t64 = (v5721 ^ v5362)
   t65 = (v5743 - v5347)
   t66 = (v5761 + v5753)
   t67 = (v5775 ^ v5771)
   t68 = (v5777 * v5771)
   t69 = (v5788 >> 0x3c)
   t70 = (v5797 >> 0x20)
   t71 = (v5799 >> (zext<64>(extract<7:0>(v5790)) & 0x3f))
   t72 = (v5118 ^ v5813)
   t73 = (v5815 * v5813)
   t74 = (v5826 >> 0x3c)
   t75 = (v5835 >> 0x20)
   t76 = (v5837 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
   t77 = (v5806 ^ v5784)
   t78 = (v5851 * v5771)
   t79 = (v5844 ^ v5822)
   t80 = (v5862 * v5813)
   t81 = zext<?>(v5873)
   t82 = concat(extract<63:8>(v5874), (((v5563 == 1) ? 0x1 : 0x0) & ((v5470 == 1) ? 0x1 : 0x0)))
   t83 = concat(extract<63:8>(v5874), ((((v5563 == 1) ? 0x1 : 0x0) & ((v5470 == 1) ? 0x1 : 0x0)) & ((v5666 == 1) ? 0x1 : 0x0)))
   t84 = zext<?>(v5891)
   t85 = (v5869 ^ v5858)
   t86 = (v6014 ^ v6010)
   t87 = (v6016 * v6010)
   t88 = (v6027 >> 0x3c)
   t89 = (v6036 >> 0x20)
   t90 = (v6038 >> (zext<64>(extract<7:0>(v6029)) & 0x3f))
   t91 = (v6045 ^ v6023)
   t92 = (v6073 * v6010)
   t93 = (v6080 ^ v5858)
   t94 = concat(extract<63:8>(v5773), ((v6099 == 1) ? 0x1 : 0x0))
   t95 = (v6109 ^ v6107)
   t96 = (v6111 * v6107)
   t97 = (v6122 >> 0x3c)
   t98 = (v6131 >> 0x20)
   t99 = (v6133 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
  t100 = (v6140 ^ v6118)
  t101 = (v6181 * v6107)
  t102 = (v6188 ^ v5858)
  t103 = concat(extract<63:8>(v6192), ((v6207 == 1) ? 0x1 : 0x0))
  t104 = (v6012 ^ v6215)
  t105 = (v6217 * v6215)
  t106 = (v6228 >> 0x3c)
  t107 = (v6237 >> 0x20)
  t108 = (v6239 >> (zext<64>(extract<7:0>(v6230)) & 0x3f))
  t109 = (v6246 ^ v6224)
  t110 = (v6253 * v6215)
  t111 = (v6260 ^ v5858)
  t112 = (v6264 - v5347)
  t113 = (v6303 + v6295)
  t114 = concat(extract<63:8>(v5773), (((v6099 == 1) ? 0x1 : 0x0) & ((v5992 == 1) ? 0x1 : 0x0)))
  t115 = concat(extract<63:8>(v5773), ((((v6099 == 1) ? 0x1 : 0x0) & ((v5992 == 1) ? 0x1 : 0x0)) & ((v6207 == 1) ? 0x1 : 0x0)))
  t116 = zext<?>(v6354)
  t117 = zext<?>(v6404)
  t118 = zext<?>(v6407)
  t119 = zext<?>(v6415)
  t120 = (v6424 & 0xfffffffffff00000)
  t121 = (v6416 + (v6426 * 0x2))
  t122 = (v6435 & v6433)
  t123 = (v6433 + v6444)
  t124 = (v6433 & v6444)
  t125 = (v6446 - v6448)
  t126 = (v6465 >> 0x28)
  t127 = zext<?>(v6474)
  t128 = (v6402 >> 0x27)
  t129 = zext<?>(v6489)
  t130 = zext<?>(v6492)
  t131 = zext<?>(v6500)
  t132 = zext<?>(v6503)
  t133 = zext<?>(v6511)
  t134 = (v6523 & v6519)
  t135 = (v6455 & v6519)
  t136 = (v6521 >> 0x28)
  t137 = zext<?>(v6554)
  t138 = zext<?>(v6565)
  t139 = zext<?>(v6581)
  t140 = (v6457 & v6519)
  t141 = zext<?>(v6605)
  t142 = (v6606 << 0x28)
  t143 = (v6614 | v6590)
  t144 = (v6684 - v6621)
  t145 = (v6694 + v6621)
  t146 = (v6730 & v6732)
  t147 = (v6734 + v6734)
  t148 = (v6749 + v6732)
  t149 = (v6751 - v6741)
  t150 = (v6769 - v6682)
  t151 = (v6812 & v6519)
  t152 = (v6759 & v6519)
  t153 = (v6828 >> 0x28)
  t154 = (v6732 >> 0x27)
  t155 = zext<?>(v6844)
  t156 = zext<?>(v6860)
  t157 = (v6761 & v6519)
  t158 = zext<?>(v6884)
  t159 = zext<?>(v6893)
  t160 = (v6894 << 0x28)
  t161 = (v6869 - v6911)
  t162 = (v6919 + v6902)
  t163 = (v6972 ^ v6980)
  t164 = (v6982 - v6927)
  t165 = (v7098 ^ v6980)
  t166 = (v7124 - v7117)
  t167 = (v7140 - v7117)
  t168 = (v7184 - v7164)
  t169 = (v7237 + v7229)
  t170 = (v7270 - v7272)
  t171 = (v7312 + v7272)
  t172 = (v7079 - v7335)
  t173 = (v7353 - v7335)
  t174 = (v7375 + v7367)
  t175 = (v7436 - v7117)
  t176 = (v7463 - v7117)
  t177 = concat(0xebd9b8022a3dd9, ((v6207 == 1) ? 0x1 : 0x0))
  t178 = concat(0xebd9b8022a3dd9, (((v6207 == 1) ? 0x1 : 0x0) & ((v6099 == 1) ? 0x1 : 0x0)))
  t179 = concat(0xebd9b8022a3dd9, ((((v6207 == 1) ? 0x1 : 0x0) & ((v6099 == 1) ? 0x1 : 0x0)) & ((v5992 == 1) ? 0x1 : 0x0)))
  t180 = zext<?>(v7605)
  t181 = zext<?>(v7608)
  t182 = (v7757 - v7731)
  t183 = (v7773 + v7679)
  t184 = concat(0x0, (((v5666 == 1) ? 0x1 : 0x0) & ((v5563 == 1) ? 0x1 : 0x0)))
  t185 = concat(0x0, ((((v5666 == 1) ? 0x1 : 0x0) & ((v5563 == 1) ? 0x1 : 0x0)) & ((v5470 == 1) ? 0x1 : 0x0)))
  t186 = zext<?>(v7854)
  t187 = zext<?>(v7867)
  t188 = (v8000 + v5725)
  t189 = (v8390 * v8388)
  t190 = (v8396 >> 0x20)
  t191 = (v8405 >> 0x3c)
  t192 = (v8398 >> (zext<64>(extract<7:0>(v8407)) & 0x3f))
  t193 = (v8414 ^ v8392)
  t194 = (v8421 * v8388)
  t195 = (v8428 ^ v8230)
  t196 = (v8456 * v8432)
  t197 = (v8462 ^ v8230)
  t198 = (v8464 ^ v8458)
  t199 = (v8478 * v8432)
  t200 = (v8484 ^ v8480)
  t201 = (v8432 * v8386)
  t202 = (v8523 - v8519)
  t203 = extract<63:56>(v2059)
  t204 = extract<55:48>(v2059)
  t205 = extract<47:40>(v2059)
  t206 = extract<39:32>(v2059)
  t207 = extract<31:24>(v2059)
  t208 = extract<23:16>(v2059)
  t209 = extract<15:8>(v2059)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2056)
  t218 = extract<55:48>(v2056)
  t219 = extract<47:40>(v2056)
  t220 = extract<39:32>(v2056)
  t221 = extract<31:24>(v2056)
  t222 = extract<23:16>(v2056)
  t223 = extract<15:8>(v2056)
  t224 = extract<63:56>(v2048)
  t225 = extract<55:48>(v2048)
  t226 = extract<47:40>(v2048)
  t227 = extract<39:32>(v2048)
  t228 = extract<31:24>(v2048)
  t229 = extract<23:16>(v2048)
  t230 = extract<15:8>(v2048)
  t231 = extract<63:56>(v2049)
  t232 = extract<55:48>(v2049)
  t233 = extract<47:40>(v2049)
  t234 = extract<39:32>(v2049)
  t235 = extract<31:24>(v2049)
  t236 = extract<23:16>(v2049)
  t237 = extract<15:8>(v2049)
  t238 = extract<63:56>(v2055)
  t239 = extract<55:48>(v2055)
  t240 = extract<47:40>(v2055)
  t241 = extract<39:32>(v2055)
  t242 = extract<31:24>(v2055)
  t243 = extract<23:16>(v2055)
  t244 = extract<15:8>(v2055)
  t245 = extract<63:56>(v2054)
  t246 = extract<55:48>(v2054)
  t247 = extract<47:40>(v2054)
  t248 = extract<39:32>(v2054)
  t249 = extract<31:24>(v2054)
  t250 = extract<23:16>(v2054)
  t251 = extract<15:8>(v2054)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2247)
  t260 = extract<55:48>(v2247)
  t261 = extract<47:40>(v2247)
  t262 = extract<39:32>(v2247)
  t263 = extract<31:24>(v2247)
  t264 = extract<23:16>(v2247)
  t265 = extract<15:8>(v2247)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2053)
  t274 = extract<55:48>(v2053)
  t275 = extract<47:40>(v2053)
  t276 = extract<39:32>(v2053)
  t277 = extract<31:24>(v2053)
  t278 = extract<23:16>(v2053)
  t279 = extract<15:8>(v2053)
  t280 = extract<63:56>(v2057)
  t281 = extract<55:48>(v2057)
  t282 = extract<47:40>(v2057)
  t283 = extract<39:32>(v2057)
  t284 = extract<31:24>(v2057)
  t285 = extract<23:16>(v2057)
  t286 = extract<15:8>(v2057)
  t287 = extract<63:56>(v3383)
  t288 = extract<55:48>(v3383)
  t289 = extract<47:40>(v3383)
  t290 = extract<39:32>(v3383)
  t291 = extract<31:24>(v3383)
  t292 = extract<23:16>(v3383)
  t293 = extract<15:8>(v3383)
  t294 = extract<63:56>(v3537)
  t295 = extract<55:48>(v3537)
  t296 = extract<47:40>(v3537)
  t297 = extract<39:32>(v3537)
  t298 = extract<31:24>(v3537)
  t299 = extract<23:16>(v3537)
  t300 = extract<15:8>(v3537)
  t301 = extract<63:56>(v3425)
  t302 = extract<55:48>(v3425)
  t303 = extract<47:40>(v3425)
  t304 = extract<39:32>(v3425)
  t305 = extract<31:24>(v3425)
  t306 = extract<23:16>(v3425)
  t307 = extract<15:8>(v3425)
  t308 = (v3600 - v3591)
  t309 = (extract<31:0>(v3626) + zext<?>(v3635))
  t310 = extract<63:56>(v3764)
  t311 = extract<55:48>(v3764)
  t312 = extract<47:40>(v3764)
  t313 = extract<39:32>(v3764)
  t314 = extract<31:24>(v3764)
  t315 = extract<23:16>(v3764)
  t316 = extract<15:8>(v3764)
  t317 = extract<63:56>(v3790)
  t318 = extract<55:48>(v3790)
  t319 = extract<47:40>(v3790)
  t320 = extract<39:32>(v3790)
  t321 = extract<31:24>(v3790)
  t322 = extract<23:16>(v3790)
  t323 = extract<15:8>(v3790)
  t324 = extract<63:56>(v3803)
  t325 = extract<55:48>(v3803)
  t326 = extract<47:40>(v3803)
  t327 = extract<39:32>(v3803)
  t328 = extract<31:24>(v3803)
  t329 = extract<23:16>(v3803)
  t330 = extract<15:8>(v3803)
  t331 = extract<63:56>(v3816)
  t332 = extract<55:48>(v3816)
  t333 = extract<47:40>(v3816)
  t334 = extract<39:32>(v3816)
  t335 = extract<31:24>(v3816)
  t336 = extract<23:16>(v3816)
  t337 = extract<15:8>(v3816)
  t338 = extract<63:56>(v3833)
  t339 = extract<55:48>(v3833)
  t340 = extract<47:40>(v3833)
  t341 = extract<39:32>(v3833)
  t342 = extract<31:24>(v3833)
  t343 = extract<23:16>(v3833)
  t344 = extract<15:8>(v3833)
  t345 = extract<63:56>(v3829)
  t346 = extract<55:48>(v3829)
  t347 = extract<47:40>(v3829)
  t348 = extract<39:32>(v3829)
  t349 = extract<31:24>(v3829)
  t350 = extract<23:16>(v3829)
  t351 = extract<15:8>(v3829)
  t352 = extract<63:56>(v4637)
  t353 = extract<55:48>(v4637)
  t354 = extract<47:40>(v4637)
  t355 = extract<39:32>(v4637)
  t356 = extract<31:24>(v4637)
  t357 = extract<23:16>(v4637)
  t358 = extract<15:8>(v4637)
  t359 = extract<63:56>(v5027)
  t360 = extract<55:48>(v5027)
  t361 = extract<47:40>(v5027)
  t362 = extract<39:32>(v5027)
  t363 = extract<31:24>(v5027)
  t364 = extract<23:16>(v5027)
  t365 = extract<15:8>(v5027)
  t366 = extract<63:56>(v5118)
  t367 = extract<55:48>(v5118)
  t368 = extract<47:40>(v5118)
  t369 = extract<39:32>(v5118)
  t370 = extract<31:24>(v5118)
  t371 = extract<23:16>(v5118)
  t372 = extract<15:8>(v5118)
  t373 = (v5455 - v5462)
  t374 = ((v5470 == 1) ? 0x1 : 0x0)
  t375 = extract<63:56>(v5522)
  t376 = extract<55:48>(v5522)
  t377 = extract<47:40>(v5522)
  t378 = extract<39:32>(v5522)
  t379 = extract<31:24>(v5522)
  t380 = extract<23:16>(v5522)
  t381 = extract<15:8>(v5522)
  t382 = (v5548 - v5555)
  t383 = ((v5563 == 1) ? 0x1 : 0x0)
  t384 = extract<31:0>(v5522)
  t385 = extract<63:56>(v5618)
  t386 = extract<55:48>(v5618)
  t387 = extract<47:40>(v5618)
  t388 = extract<39:32>(v5618)
  t389 = (v5651 - v5658)
  t390 = ((v5666 == 1) ? 0x1 : 0x0)
  t391 = extract<63:56>(v5725)
  t392 = extract<55:48>(v5725)
  t393 = extract<47:40>(v5725)
  t394 = extract<39:32>(v5725)
  t395 = extract<31:24>(v5725)
  t396 = extract<23:16>(v5725)
  t397 = extract<15:8>(v5725)
  t398 = extract<31:0>(v5565)
  t399 = ((((v5563 == 1) ? 0x1 : 0x0) & ((v5470 == 1) ? 0x1 : 0x0)) & ((v5666 == 1) ? 0x1 : 0x0))
  t400 = zext<?>(v5890)
  t401 = (v5977 - v5984)
  t402 = (v6084 - v6091)
  t403 = (v6192 - v6199)
  t404 = ((((v6099 == 1) ? 0x1 : 0x0) & ((v5992 == 1) ? 0x1 : 0x0)) & ((v6207 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v6353)
  t406 = extract<31:0>(v6402)
  t407 = (v6404 & 0xfffff)
  t408 = (v6407 + v6407)
  t409 = (extract<31:0>(v6467) & 0xfffff)
  t410 = extract<31:0>(v6482)
  t411 = (v6489 & 0x1)
  t412 = extract<31:0>((v6493 + (v6475 * 0x2)))
  t413 = (extract<31:0>(v6482) & 0x1e00000)
  t414 = (v6503 | v6500)
  t415 = (v6437 - v6416)
  t416 = (v6511 + zext<?>(v6548))
  t417 = (v6554 & extract<31:0>(v6539))
  t418 = (v6532 - v6525)
  t419 = ((v6554 + extract<31:0>(v6539)) + zext<?>(v6575))
  t420 = (v6532 - v6590)
  t421 = (v6581 - (v6565 + zext<?>(v6599)))
  t422 = extract<63:56>(v6698)
  t423 = extract<55:48>(v6698)
  t424 = extract<47:40>(v6698)
  t425 = extract<39:32>(v6698)
  t426 = extract<31:24>(v6698)
  t427 = extract<23:16>(v6698)
  t428 = extract<15:8>(v6698)
  t429 = (extract<31:0>(v6837) & 0x78e38d)
  t430 = (v6821 - v6814)
  t431 = (extract<31:0>(v6830) + zext<?>(v6854))
  t432 = (v6821 - v6869)
  t433 = (v6860 - (v6844 + zext<?>(v6878)))
  t434 = (v6884 + 0xffbc71c6)
  t435 = extract<63:56>(v7037)
  t436 = extract<55:48>(v7037)
  t437 = extract<47:40>(v7037)
  t438 = extract<39:32>(v7037)
  t439 = extract<31:24>(v7037)
  t440 = extract<23:16>(v7037)
  t441 = extract<15:8>(v7037)
  t442 = extract<63:56>(v7251)
  t443 = extract<55:48>(v7251)
  t444 = extract<47:40>(v7251)
  t445 = extract<39:32>(v7251)
  t446 = extract<31:24>(v7251)
  t447 = extract<23:16>(v7251)
  t448 = extract<15:8>(v7251)
  t449 = extract<63:56>(v7316)
  t450 = extract<55:48>(v7316)
  t451 = extract<47:40>(v7316)
  t452 = extract<39:32>(v7316)
  t453 = extract<31:24>(v7316)
  t454 = extract<23:16>(v7316)
  t455 = extract<15:8>(v7316)
  t456 = extract<63:56>(v7417)
  t457 = extract<55:48>(v7417)
  t458 = extract<47:40>(v7417)
  t459 = extract<39:32>(v7417)
  t460 = extract<31:24>(v7417)
  t461 = extract<23:16>(v7417)
  t462 = extract<15:8>(v7417)
  t463 = extract<63:56>(v7531)
  t464 = extract<55:48>(v7531)
  t465 = extract<47:40>(v7531)
  t466 = extract<39:32>(v7531)
  t467 = extract<31:24>(v7531)
  t468 = extract<23:16>(v7531)
  t469 = extract<15:8>(v7531)
  t470 = ((((v6207 == 1) ? 0x1 : 0x0) & ((v6099 == 1) ? 0x1 : 0x0)) & ((v5992 == 1) ? 0x1 : 0x0))
  t471 = zext<?>(v7604)
  t472 = (v7605 | 0xab8a91c1)
  t473 = extract<31:0>(v7847)
  t474 = ((((v5666 == 1) ? 0x1 : 0x0) & ((v5563 == 1) ? 0x1 : 0x0)) & ((v5470 == 1) ? 0x1 : 0x0))
  t475 = zext<?>(v7866)
  t476 = extract<63:56>(v8008)
  t477 = extract<55:48>(v8008)
  t478 = extract<47:40>(v8008)
  t479 = extract<39:32>(v8008)
  t480 = extract<31:24>(v8008)
  t481 = extract<23:16>(v8008)
  t482 = extract<15:8>(v8008)
  t483 = extract<63:56>(v8236)
  t484 = extract<55:48>(v8236)
  t485 = extract<47:40>(v8236)
  t486 = extract<39:32>(v8236)
  t487 = extract<31:24>(v8236)
  t488 = extract<23:16>(v8236)
  t489 = extract<15:8>(v8236)
  t490 = extract<63:56>(v8240)
  t491 = extract<55:48>(v8240)
  t492 = extract<47:40>(v8240)
  t493 = extract<39:32>(v8240)
  t494 = extract<31:24>(v8240)
  t495 = extract<23:16>(v8240)
  t496 = extract<15:8>(v8240)
  t497 = extract<63:56>(v8260)
  t498 = extract<55:48>(v8260)
  t499 = extract<47:40>(v8260)
  t500 = extract<39:32>(v8260)
  t501 = extract<31:24>(v8260)
  t502 = extract<23:16>(v8260)
  t503 = extract<15:8>(v8260)
  t504 = extract<63:56>(v8256)
  t505 = extract<55:48>(v8256)
  t506 = extract<47:40>(v8256)
  t507 = extract<39:32>(v8256)
  t508 = extract<31:24>(v8256)
  t509 = extract<23:16>(v8256)
  t510 = extract<15:8>(v8256)
  t511 = extract<63:56>(v8214)
  t512 = extract<55:48>(v8214)
  t513 = extract<47:40>(v8214)
  t514 = extract<39:32>(v8214)
  t515 = extract<31:24>(v8214)
  t516 = extract<23:16>(v8214)
  t517 = extract<15:8>(v8214)
  t518 = extract<63:56>(v8248)
  t519 = extract<55:48>(v8248)
  t520 = extract<47:40>(v8248)
  t521 = extract<39:32>(v8248)
  t522 = extract<31:24>(v8248)
  t523 = extract<23:16>(v8248)
  t524 = extract<15:8>(v8248)
  t525 = extract<7:0>(v8525)
  t526 = (0x2 * extract<7:0>(v8525))
  t527 = (0x3 * extract<7:0>(v8525))
  t528 = (0x4 * extract<7:0>(v8525))
  t529 = (0x5 * extract<7:0>(v8525))
  t530 = (0x6 * extract<7:0>(v8525))
  t531 = (0x7 * extract<7:0>(v8525))
  t532 = (0x8 * extract<7:0>(v8525))
  t533 = (0x9 * extract<7:0>(v8525))
  t534 = (0xa * extract<7:0>(v8525))
  t535 = (0xb * extract<7:0>(v8525))
  t536 = (0xc * extract<7:0>(v8525))
  t537 = (0xd * extract<7:0>(v8525))
  t538 = (0xe * extract<7:0>(v8525))
  t539 = (0xf * extract<7:0>(v8525))
  t540 = (0x10 * extract<7:0>(v8525))
  t541 = (0x11 * extract<7:0>(v8525))
  t542 = (0x12 * extract<7:0>(v8525))
  t543 = (0x13 * extract<7:0>(v8525))
  t544 = (0x14 * extract<7:0>(v8525))
  t545 = (0x15 * extract<7:0>(v8525))
  t546 = (0x16 * extract<7:0>(v8525))
  t547 = (0x17 * extract<7:0>(v8525))
  t548 = (0x18 * extract<7:0>(v8525))
  t549 = (0x19 * extract<7:0>(v8525))
  t550 = (0x1a * extract<7:0>(v8525))
  t551 = (0x1b * extract<7:0>(v8525))
  t552 = (0x1c * extract<7:0>(v8525))
  t553 = (0x1d * extract<7:0>(v8525))
  t554 = (0x1e * extract<7:0>(v8525))
  t555 = (0x1f * extract<7:0>(v8525))
  t556 = (0x20 * extract<7:0>(v8525))
  t557 = (0x21 * extract<7:0>(v8525))
  t558 = (0x22 * extract<7:0>(v8525))
  t559 = (0x23 * extract<7:0>(v8525))
  t560 = (0x24 * extract<7:0>(v8525))
  t561 = (0x25 * extract<7:0>(v8525))
  t562 = (0x26 * extract<7:0>(v8525))
  t563 = (0x27 * extract<7:0>(v8525))
  t564 = (0x28 * extract<7:0>(v8525))
  t565 = (0x29 * extract<7:0>(v8525))
  t566 = (0x2a * extract<7:0>(v8525))
  t567 = (0x2b * extract<7:0>(v8525))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18009d59a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18178af89: mov rbp, rsp
    rbp = v2783;

    // 0x18178af93: mov r9, r12
    r9 = v2673;

    // 0x18178af96: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18178af9e: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x18178afba: mov rcx, r11
    rcx = v2820;

    // 0x18178afc0: mov rax, rcx
    rax = v2824;

    // 0x18178afc3: mov rsi, rcx
    rsi = v2824;

    // 0x18178b01d: or r10, r13
    r10 = v2920;

    // 0x18178b020: imul rcx, r10
    rcx = v2846;

    // 0x18178b024: mov rbx, r10
    rbx = v2933;

    // 0x18178b05f: add rax, r8
    rax = v2984;

    // 0x18178b087: mov rdx, rsi
    rdx = v2834;

    // 0x18178b08a: mov rcx, rsi
    rcx = v2834;

    // 0x18178b09d: imul rsi, rbx
    rsi = v3067;

    // 0x18178b0a1: mov rax, rdi
    rax = v2807;

    // 0x18178b0be: mov rsi, rdx
    rsi = v3053;

    // 0x18178b0d1: imul rdi, rbx
    rdi = v3129;

    // 0x18178b0ef: mov rsi, rdx
    rsi = v3053;

    // 0x18178b102: imul rdi, rbx
    rdi = v3189;

    // 0x18178b121: mov rsi, rdx
    rsi = v3053;

    // 0x18178b134: imul rdi, rbx
    rdi = v3260;

    // 0x18178b156: mov rsi, rdx
    rsi = v3053;

    // 0x18178b169: imul rdi, rbx
    rdi = v3331;

    // 0x18178b170: mov rdx, rax
    rdx = v3079;

    // 0x18178b181: mov rsi, qword ptr [r9 + 0xf0]
    rsi = v2247;

    // 0x18178b18f: mov rax, r11
    rax = v2820;

    // 0x18178b192: sub rsi, r11
    rsi = t1;

    // 0x18178b195: mov r15, r13
    r15 = v2871;

    // 0x18178b198: mov rcx, r13
    rcx = v2871;

    // 0x18178b1a3: mov r11, qword ptr [r9 + 8]
    r11 = v2059;

    // 0x18178b1a7: mov rcx, r11
    rcx = v3425;

    // 0x18178b1aa: sub rcx, rax
    rcx = t2;

    // 0x18178b1ad: mov r13, rax
    r13 = v3396;

    // 0x18178b204: imul rax, rsi
    rax = v3398;

    // 0x18178b208: add rax, r13
    rax = t3;

    // 0x18178b20b: mov rdi, rdx
    rdi = v3351;

    // 0x18178b20e: sub rdi, rax
    rdi = t4;

    // 0x18178b211: mov rdx, rax
    rdx = v3537;

    // 0x18178b218: add rbx, rdi
    rbx = t5;

    // 0x18178b225: mov rax, r11
    rax = v3425;

    // 0x18178b22c: and r11, rdi
    r11 = t6;

    // 0x18178b22f: lea rcx, [rax + 8]
    rcx = t7;

    // 0x18178b233: and rcx, rdi
    rcx = t8;

    // 0x18178b236: mov r13, qword ptr [rbp - 0x40]
    r13 = v2890;

    // 0x18178b242: mov rdi, rax
    rdi = v3578;

    // 0x18178b245: shr rdi, 0x21
    rdi = t9;

    // 0x18178b24c: adc edi, 0
    rdi = t10;

    // 0x18178b24f: shl rdi, 0x21
    rdi = t11;

    // 0x18178b253: sub rcx, rdx
    rcx = t12;

    // 0x18178b256: add rcx, rdi
    rcx = t13;

    // 0x18178b259: sub rcx, rbx
    rcx = v3665;

    // 0x18178b272: add r8, rax
    r8 = v3696;

    // 0x18178b286: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x18178b290: mov rax, r9
    rax = v2805;

    // 0x18178b29a: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x18178b2a2: mov r11, qword ptr [r9 + 0x50]
    r11 = v2234;

    // 0x18178b2ad: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x18178b2b8: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x18178b2c6: mov rcx, qword ptr [r9 + 0xa0]
    rcx = v2055;

    // 0x18178b2d4: mov rbx, qword ptr [r9 + 0xb8]
    rbx = v2054;

    // 0x18178b2e2: mov r9, qword ptr [r9 + 0x120]
    r9 = v2058;

    // 0x18178b2f0: mov rdx, qword ptr [rax + 0x170]
    rdx = v2411;

    // 0x18178b2fe: mov r9, qword ptr [rax + 0x198]
    r9 = v2729;

    // 0x18178b336: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2964;

    // 0x18178b354: sub r9, r8
    r9 = v3915;

    // 0x18178b357: sbb r14, r10
    r14 = v3927;

    // 0x18178b37e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3089;

    // 0x18178b3b9: add r8, rbx
    r8 = v4014;

    // 0x18178b3c9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3149;

    // 0x18178b3d4: add r8, rax
    r8 = v3990;

    // 0x18178b3f2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3053;

    // 0x18178b3f9: mov r9, rax
    r9 = v4123;

    // 0x18178b409: imul rax, qword ptr [rbp - 0x88]
    rax = v4144;

    // 0x18178b411: mov rbx, rax
    rbx = v4152;

    // 0x18178b43f: add rax, rsi
    rax = t14;

    // 0x18178b44c: add rcx, rax
    rcx = t15;

    // 0x18178b45c: mov rdx, r11
    rdx = v3777;

    // 0x18178b46c: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v4207;

    // 0x18178b474: sub rdx, rcx
    rdx = t16;

    // 0x18178b481: add r14, rdx
    r14 = t17;

    // 0x18178b488: add r14, rcx
    r14 = v4244;

    // 0x18178b49f: mov rcx, r9
    rcx = v4278;

    // 0x18178b4a2: mov r11, r9
    r11 = v4278;

    // 0x18178b4c9: mov r9, rcx
    r9 = v4330;

    // 0x18178b4da: mov r8, rdi
    r8 = v3831;

    // 0x18178b4e4: mov rcx, r8
    rcx = v4355;

    // 0x18178b4eb: mov rax, r8
    rax = v4355;

    // 0x18178b4f2: shr rax, cl
    rax = v4370;

    // 0x18178b4f5: add r9, rdx
    r9 = v4340;

    // 0x18178b510: mov rsi, rdi
    rsi = v3831;

    // 0x18178b51a: mov rcx, rsi
    rcx = v4425;

    // 0x18178b521: mov r8, rsi
    r8 = v4425;

    // 0x18178b54c: mov r9, rdi
    r9 = v3831;

    // 0x18178b556: mov rcx, r9
    rcx = v4493;

    // 0x18178b55d: mov rsi, r9
    rsi = v4493;

    // 0x18178b57b: mov r9, rdi
    r9 = v3831;

    // 0x18178b585: mov rcx, r9
    rcx = v4551;

    // 0x18178b58c: mov r10, r9
    r10 = v4551;

    // 0x18178b5c4: lea rsi, [r14 + rbp]
    rsi = t18;

    // 0x18178b5c8: add rsi, -0x100
    rsi = t19;

    // 0x18178b5d6: neg r14
    r14 = t20;

    // 0x18178b5fe: mov rcx, rdi
    rcx = v4704;

    // 0x18178b605: mov r9, rdi
    r9 = v4704;

    // 0x18178b63b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3846;

    // 0x18178b642: mov rdi, r9
    rdi = v4783;

    // 0x18178b645: xor rdi, rdx
    rdi = v4781;

    // 0x18178b64c: mov rcx, rdi
    rcx = v4794;

    // 0x18178b653: mov rsi, rdi
    rsi = v4794;

    // 0x18178b66a: mov r8, r9
    r8 = v4783;

    // 0x18178b66d: mov r11, r9
    r11 = v4783;

    // 0x18178b670: xor r8, rdi
    r8 = v4830;

    // 0x18178b677: mov rcx, r8
    rcx = v4843;

    // 0x18178b67e: mov r9, r8
    r9 = v4843;

    // 0x18178b693: mov rbx, r12
    rbx = v2809;

    // 0x18178b69f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3501;

    // 0x18178b6b7: sub rdx, rax
    rdx = v4922;

    // 0x18178b6c1: imul rdx, rcx
    rdx = v4932;

    // 0x18178b6db: mov r14, rdi
    r14 = v4968;

    // 0x18178b6ef: mov r8, r11
    r8 = v4834;

    // 0x18178b6f2: mov r15, r11
    r15 = v4834;

    // 0x18178b6f5: xor r8, rdi
    r8 = v4983;

    // 0x18178b6fc: mov rcx, r8
    rcx = v4996;

    // 0x18178b703: mov r9, r8
    r9 = v4996;

    // 0x18178b717: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3833;

    // 0x18178b71e: mov r12, qword ptr [rbp - 0x80]
    r12 = v3209;

    // 0x18178b73d: sete r11b
    r11 = t21;

    // 0x18178b74f: mov r8, r15
    r8 = v4987;

    // 0x18178b752: xor r8, rdi
    r8 = v5076;

    // 0x18178b759: mov rcx, r8
    rcx = v5087;

    // 0x18178b760: mov r9, r8
    r9 = v5087;

    // 0x18178b774: mov r13, qword ptr [rbp - 0x20]
    r13 = v3425;

    // 0x18178b778: mov r12, qword ptr [rbp - 0x10]
    r12 = v3291;

    // 0x18178b7b6: mov r9, r15
    r9 = v4987;

    // 0x18178b7b9: xor r9, rdi
    r9 = v5195;

    // 0x18178b7c0: mov rcx, r9
    rcx = v5206;

    // 0x18178b7c7: mov r10, r9
    r10 = v5206;

    // 0x18178b7db: add rdx, rax
    rdx = v4940;

    // 0x18178b7f5: mov r8, rax
    r8 = v5281;

    // 0x18178b806: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3803;

    // 0x18178b80d: mov rdi, r12
    rdi = v5303;

    // 0x18178b810: xor rdi, rsi
    rdi = t22;

    // 0x18178b813: imul rdi, rsi
    rdi = t23;

    // 0x18178b817: mov rcx, rdi
    rcx = v5314;

    // 0x18178b81a: shr rcx, 0x3c
    rcx = t24;

    // 0x18178b81e: mov rax, rdi
    rax = v5314;

    // 0x18178b821: shr rax, 0x20
    rax = t25;

    // 0x18178b825: shr rax, cl
    rax = t26;

    // 0x18178b82c: add r14, rdx
    r14 = v5253;

    // 0x18178b82f: xor rax, rdi
    rax = t27;

    // 0x18178b832: imul rax, rsi
    rax = t28;

    // 0x18178b840: mov rsi, r12
    rsi = v5303;

    // 0x18178b843: mov r8, r12
    r8 = v5303;

    // 0x18178b846: xor rsi, rdx
    rsi = t29;

    // 0x18178b849: imul rsi, rdx
    rsi = t30;

    // 0x18178b84d: mov rcx, rsi
    rcx = v5379;

    // 0x18178b850: shr rcx, 0x3c
    rcx = t31;

    // 0x18178b854: mov rdi, rsi
    rdi = v5379;

    // 0x18178b857: shr rdi, 0x20
    rdi = t32;

    // 0x18178b85b: shr rdi, cl
    rdi = t33;

    // 0x18178b85e: xor rdi, rsi
    rdi = t34;

    // 0x18178b861: imul rdi, rdx
    rdi = t35;

    // 0x18178b865: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2890;

    // 0x18178b886: xor rdi, rax
    rdi = t36;

    // 0x18178b896: sete r9b
    r9 = t37;

    // 0x18178b8a8: mov rbx, r8
    rbx = v5370;

    // 0x18178b8ab: mov rsi, r8
    rsi = v5370;

    // 0x18178b8ae: xor rsi, rdx
    rsi = t38;

    // 0x18178b8b1: imul rsi, rdx
    rsi = t39;

    // 0x18178b8b5: mov rcx, rsi
    rcx = v5491;

    // 0x18178b8b8: shr rcx, 0x3c
    rcx = t40;

    // 0x18178b8bc: mov rdi, rsi
    rdi = v5491;

    // 0x18178b8bf: shr rdi, 0x20
    rdi = t41;

    // 0x18178b8c3: shr rdi, cl
    rdi = t42;

    // 0x18178b8d0: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3383;

    // 0x18178b8d7: mov r10, qword ptr [rbp - 0x60]
    r10 = v3364;

    // 0x18178b8df: xor rdi, rsi
    rdi = t43;

    // 0x18178b8e2: imul rdi, rdx
    rdi = t44;

    // 0x18178b8e6: xor rdi, rax
    rdi = t45;

    // 0x18178b8f6: sete r8b
    r8 = t46;

    // 0x18178b908: mov rsi, rbx
    rsi = v5480;

    // 0x18178b90b: mov r11, rbx
    r11 = v5480;

    // 0x18178b90e: xor rsi, rdx
    rsi = t47;

    // 0x18178b911: imul rsi, rdx
    rsi = t48;

    // 0x18178b915: mov rcx, rsi
    rcx = v5584;

    // 0x18178b918: shr rcx, 0x3c
    rcx = t49;

    // 0x18178b91c: mov rdi, rsi
    rdi = v5584;

    // 0x18178b91f: shr rdi, 0x20
    rdi = t50;

    // 0x18178b923: shr rdi, cl
    rdi = t51;

    // 0x18178b926: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3410;

    // 0x18178b931: mov ecx, dword ptr [rcx + r10]
    rcx = t52;

    // 0x18178b93c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3439;

    // 0x18178b944: xor rdi, rsi
    rdi = t53;

    // 0x18178b947: imul rdi, rdx
    rdi = t54;

    // 0x18178b94b: xor rdi, rax
    rdi = t55;

    // 0x18178b95b: sete bl
    rbx = t56;

    // 0x18178b96b: mov rsi, r11
    rsi = v5575;

    // 0x18178b96e: xor rsi, rdx
    rsi = t57;

    // 0x18178b971: imul rsi, rdx
    rsi = t58;

    // 0x18178b975: mov rcx, rsi
    rcx = v5685;

    // 0x18178b978: shr rcx, 0x3c
    rcx = t59;

    // 0x18178b97c: mov rdi, rsi
    rdi = v5685;

    // 0x18178b97f: shr rdi, 0x20
    rdi = t60;

    // 0x18178b983: shr rdi, cl
    rdi = t61;

    // 0x18178b986: xor rdi, rsi
    rdi = t62;

    // 0x18178b989: imul rdi, rdx
    rdi = t63;

    // 0x18178b98d: xor rdi, rax
    rdi = t64;

    // 0x18178b994: mov rax, rdi
    rax = v5725;

    // 0x18178b997: sub rax, r14
    rax = t65;

    // 0x18178b99a: sub rax, r12
    rax = v5745;

    // 0x18178b9a7: add r10, rax
    r10 = t66;

    // 0x18178b9b4: mov r11, r13
    r11 = v5118;

    // 0x18178b9b7: mov rdi, r13
    rdi = v5118;

    // 0x18178b9ba: xor rdi, rsi
    rdi = t67;

    // 0x18178b9bd: imul rdi, rsi
    rdi = t68;

    // 0x18178b9c1: mov rcx, rdi
    rcx = v5784;

    // 0x18178b9c4: shr rcx, 0x3c
    rcx = t69;

    // 0x18178b9c8: mov rdx, rdi
    rdx = v5784;

    // 0x18178b9cb: shr rdx, 0x20
    rdx = t70;

    // 0x18178b9cf: shr rdx, cl
    rdx = t71;

    // 0x18178b9dc: xor r13, r15
    r13 = t72;

    // 0x18178b9df: imul r13, r15
    r13 = t73;

    // 0x18178b9e3: mov rcx, r13
    rcx = v5822;

    // 0x18178b9e6: shr rcx, 0x3c
    rcx = t74;

    // 0x18178b9ea: mov rax, r13
    rax = v5822;

    // 0x18178b9ed: shr rax, 0x20
    rax = t75;

    // 0x18178b9f1: shr rax, cl
    rax = t76;

    // 0x18178b9f4: xor rdx, rdi
    rdx = t77;

    // 0x18178b9f7: imul rdx, rsi
    rdx = t78;

    // 0x18178b9fb: xor rax, r13
    rax = t79;

    // 0x18178b9fe: imul rax, r15
    rax = t80;

    // 0x18178ba02: mov ecx, r8d
    rcx = t81;

    // 0x18178ba05: and cl, r9b
    rcx = t82;

    // 0x18178ba08: and cl, bl
    rcx = t83;

    // 0x18178ba0a: movzx ecx, cl
    rcx = t84;

    // 0x18178ba18: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2809;

    // 0x18178ba27: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3406;

    // 0x18178ba35: add rsi, r14
    rsi = v5347;

    // 0x18178ba50: xor rax, rdx
    rax = t85;

    // 0x18178ba60: mov rax, qword ptr [rbp - 0x28]
    rax = v3537;

    // 0x18178ba64: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3609;

    // 0x18178ba68: lea r8, [rax + rcx]
    r8 = v5994;

    // 0x18178ba8a: mov r9, r11
    r9 = v5773;

    // 0x18178ba8d: mov rax, r11
    rax = v5773;

    // 0x18178ba90: xor rax, r15
    rax = t86;

    // 0x18178ba93: imul rax, r15
    rax = t87;

    // 0x18178ba97: mov rcx, rax
    rcx = v6023;

    // 0x18178ba9a: shr rcx, 0x3c
    rcx = t88;

    // 0x18178ba9e: mov r13, rax
    r13 = v6023;

    // 0x18178baa1: shr r13, 0x20
    r13 = t89;

    // 0x18178baa5: shr r13, cl
    r13 = t90;

    // 0x18178baa8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3681;

    // 0x18178bab1: xor r13, rax
    r13 = t91;

    // 0x18178bab4: imul r13, r15
    r13 = t92;

    // 0x18178bab8: xor r13, rdx
    r13 = t93;

    // 0x18178bac8: sete r11b
    r11 = t94;

    // 0x18178bada: mov r8, r9
    r8 = v6012;

    // 0x18178badd: xor r8, rax
    r8 = t95;

    // 0x18178bae0: imul r8, rax
    r8 = t96;

    // 0x18178bae4: mov rcx, r8
    rcx = v6118;

    // 0x18178bae7: shr rcx, 0x3c
    rcx = t97;

    // 0x18178baeb: mov r15, r8
    r15 = v6118;

    // 0x18178baee: shr r15, 0x20
    r15 = t98;

    // 0x18178baf2: shr r15, cl
    r15 = t99;

    // 0x18178baff: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4169;

    // 0x18178bb03: mov r13, qword ptr [rbp - 0x118]
    r13 = v4616;

    // 0x18178bb0e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4384;

    // 0x18178bb15: mov rbx, qword ptr [rbp - 0x120]
    rbx = v4637;

    // 0x18178bb1c: mov r13, qword ptr [rbp - 0x110]
    r13 = v4664;

    // 0x18178bb28: xor r15, r8
    r15 = t100;

    // 0x18178bb2b: imul r15, rax
    r15 = t101;

    // 0x18178bb2f: xor r15, rdx
    r15 = t102;

    // 0x18178bb3f: sete r15b
    r15 = t103;

    // 0x18178bb51: xor r9, rax
    r9 = t104;

    // 0x18178bb54: imul r9, rax
    r9 = t105;

    // 0x18178bb58: mov rcx, r9
    rcx = v6224;

    // 0x18178bb5b: shr rcx, 0x3c
    rcx = t106;

    // 0x18178bb5f: mov rbx, r9
    rbx = v6224;

    // 0x18178bb62: shr rbx, 0x20
    rbx = t107;

    // 0x18178bb66: shr rbx, cl
    rbx = t108;

    // 0x18178bb69: xor rbx, r9
    rbx = t109;

    // 0x18178bb6c: imul rbx, rax
    rbx = t110;

    // 0x18178bb70: xor rbx, rdx
    rbx = t111;

    // 0x18178bb73: sub rbx, r14
    rbx = t112;

    // 0x18178bb76: sub rbx, r12
    rbx = v6271;

    // 0x18178bb79: sub rbx, r10
    rbx = v6279;

    // 0x18178bb7c: sub rbx, rdi
    rbx = v6287;

    // 0x18178bb89: add rax, rbx
    rax = t113;

    // 0x18178bb93: add rsi, rdi
    rsi = v6313;

    // 0x18178bba3: and r11b, byte ptr [rbp - 0x28]
    r11 = t114;

    // 0x18178bba7: and r11b, r15b
    r11 = t115;

    // 0x18178bbaa: movzx r14d, r11b
    r14 = t116;

    // 0x18178bbbd: add rdx, rax
    rdx = v6331;

    // 0x18178bbc0: mov r11, rdx
    r11 = v6379;

    // 0x18178bbcc: mov r10, qword ptr [rbp - 0x70]
    r10 = v3764;

    // 0x18178bbd0: mov ecx, r10d
    rcx = t117;

    // 0x18178bbd3: and ecx, edx
    rcx = t118;

    // 0x18178bbd5: add ecx, ecx
    rcx = t119;

    // 0x18178bbd7: mov rax, r10
    rax = v6402;

    // 0x18178bbda: and rax, 0xfffffffffff00000
    rax = t120;

    // 0x18178bbe0: lea r8, [rcx + rax*2]
    r8 = t121;

    // 0x18178bbee: and rdi, r8
    rdi = t122;

    // 0x18178bbf1: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3803;

    // 0x18178bbf8: lea rax, [r8 + rbx]
    rax = t123;

    // 0x18178bbfc: and r8, rbx
    r8 = t124;

    // 0x18178bbff: mov rsi, rax
    rsi = v6446;

    // 0x18178bc02: sub rax, r8
    rax = t125;

    // 0x18178bc05: mov r8, r10
    r8 = v6402;

    // 0x18178bc08: shr r8, 0x28
    r8 = t126;

    // 0x18178bc0c: and r8d, edx
    r8 = t127;

    // 0x18178bc0f: shr r10, 0x27
    r10 = t128;

    // 0x18178bc13: mov edx, r10d
    rdx = t129;

    // 0x18178bc16: and edx, 1
    rdx = t130;

    // 0x18178bc19: lea edx, [rdx + r8*2]
    rdx = t131;

    // 0x18178bc1d: and r10d, 0x1e00000
    r10 = t132;

    // 0x18178bc24: or r10d, edx
    r10 = t133;

    // 0x18178bc31: mov r9, rbx
    r9 = v6444;

    // 0x18178bc34: mov r8, rbx
    r8 = v6444;

    // 0x18178bc37: and r8, rdx
    r8 = t134;

    // 0x18178bc3a: and rsi, rdx
    rsi = t135;

    // 0x18178bc3d: shr r9, 0x28
    r9 = t136;

    // 0x18178bc44: adc r10d, 0
    r10 = t137;

    // 0x18178bc48: mov ecx, r10d
    rcx = t137;

    // 0x18178bc4b: and ecx, r9d
    rcx = t138;

    // 0x18178bc51: adc r10d, r9d
    r10 = t139;

    // 0x18178bc54: and rax, rdx
    rax = t140;

    // 0x18178bc5a: sbb r10d, ecx
    r10 = t141;

    // 0x18178bc5d: shl r10, 0x28
    r10 = t142;

    // 0x18178bc61: or r10, rax
    r10 = t143;

    // 0x18178bc71: or r14, qword ptr [rbp - 0x30]
    r14 = v5960;

    // 0x18178bc75: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2920;

    // 0x18178bc7c: or rcx, rsi
    rcx = v6657;

    // 0x18178bc7f: mov r13, qword ptr [rbp - 0x18]
    r13 = v5894;

    // 0x18178bc83: or rcx, r13
    rcx = v6659;

    // 0x18178bc86: or rcx, r14
    rcx = v6668;

    // 0x18178bc89: mov r8, qword ptr [rbp - 0x20]
    r8 = v3425;

    // 0x18178bc8d: mov rsi, r8
    rsi = v6682;

    // 0x18178bc90: sub rsi, r10
    rsi = t144;

    // 0x18178bc93: imul rsi, rcx
    rsi = v6686;

    // 0x18178bc97: add rsi, r10
    rsi = t145;

    // 0x18178bc9a: mov r12, qword ptr [rbp - 0x140]
    r12 = v2805;

    // 0x18178bcb4: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3790;

    // 0x18178bcbb: and rdi, r15
    rdi = t146;

    // 0x18178bcbe: add rdi, rdi
    rdi = t147;

    // 0x18178bccb: add rsi, r15
    rsi = t148;

    // 0x18178bcce: mov r9, rsi
    r9 = v6751;

    // 0x18178bcd1: sub rsi, rdi
    rsi = t149;

    // 0x18178bcd4: mov rdi, r15
    rdi = v6732;

    // 0x18178bcd7: sub rdi, r8
    rdi = t150;

    // 0x18178bcda: mov rcx, r8
    rcx = v6682;

    // 0x18178bce9: mov rax, qword ptr [rbp - 0x10]
    rax = v5281;

    // 0x18178bced: or rbx, rax
    rbx = v6797;

    // 0x18178bcf0: mov r8, rbx
    r8 = v6799;

    // 0x18178bcf7: mov rax, r15
    rax = v6732;

    // 0x18178bcfa: and rax, rdx
    rax = t151;

    // 0x18178bcfd: and r9, rdx
    r9 = t152;

    // 0x18178bd00: mov r11, r15
    r11 = v6732;

    // 0x18178bd03: shr r11, 0x28
    r11 = t153;

    // 0x18178bd07: shr r15, 0x27
    r15 = t154;

    // 0x18178bd0b: and r15d, 0x78e38d
    r15 = t155;

    // 0x18178bd15: adc r11d, 0
    r11 = t156;

    // 0x18178bd19: and rsi, rdx
    rsi = t157;

    // 0x18178bd1f: sbb r11d, r15d
    r11 = t158;

    // 0x18178bd22: add r11d, 0xffbc71c6
    r11 = t159;

    // 0x18178bd29: shl r11, 0x28
    r11 = t160;

    // 0x18178bd2d: mov rax, rcx
    rax = v6779;

    // 0x18178bd30: add rax, r8
    rax = v6909;

    // 0x18178bd33: sub rsi, rax
    rsi = t161;

    // 0x18178bd36: mov r9, rax
    r9 = v6911;

    // 0x18178bd39: add rsi, r11
    rsi = t162;

    // 0x18178bd3c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5438;

    // 0x18178bd47: add r8, rsi
    r8 = v6939;

    // 0x18178bd4a: sub rdi, r8
    rdi = v6771;

    // 0x18178bd57: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2809;

    // 0x18178bd6e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3833;

    // 0x18178bd75: xor r8, rax
    r8 = t163;

    // 0x18178bd78: sub r8, r9
    r8 = t164;

    // 0x18178bd7b: sub r8, rsi
    r8 = v6989;

    // 0x18178bd7e: add rsi, r9
    rsi = v6927;

    // 0x18178bd85: sub r8, rdi
    r8 = v6997;

    // 0x18178bd88: add rsi, rdi
    rsi = v7005;

    // 0x18178bd8f: add rsi, r8
    rsi = v7025;

    // 0x18178bda1: mov r13, r10
    r13 = v6961;

    // 0x18178bdb1: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3079;

    // 0x18178bddc: xor rdi, rax
    rdi = t165;

    // 0x18178bddf: mov rax, qword ptr [rbp - 0xa8]
    rax = v3803;

    // 0x18178bde6: sub rax, rdi
    rax = t166;

    // 0x18178bde9: mov r9, rbx
    r9 = v6799;

    // 0x18178bdf0: mov r10, r8
    r10 = v7079;

    // 0x18178bdf3: sub r10, rdi
    r10 = t167;

    // 0x18178bdf6: sub r10, r9
    r10 = v7142;

    // 0x18178bdfd: mov rdx, rcx
    rdx = v6937;

    // 0x18178be00: lea r11, [r9 + rdi]
    r11 = v7117;

    // 0x18178be04: add r9, r10
    r9 = v7158;

    // 0x18178be07: sub rax, r9
    rax = v7126;

    // 0x18178be17: sub r9, r11
    r9 = t168;

    // 0x18178be1a: add r11, r10
    r11 = v7164;

    // 0x18178be1d: sub r9, r10
    r9 = v7191;

    // 0x18178be20: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5894;

    // 0x18178be28: add r11, rax
    r11 = v7199;

    // 0x18178be2b: sub r9, rax
    r9 = v7207;

    // 0x18178be38: add r10, r9
    r10 = t169;

    // 0x18178be3f: add r10, r11
    r10 = v7221;

    // 0x18178be4a: mov r10, qword ptr [rbp - 0x148]
    r10 = v3816;

    // 0x18178be51: mov r11, qword ptr [rbp - 0x150]
    r11 = v3859;

    // 0x18178be58: sub r10, r11
    r10 = t170;

    // 0x18178be5b: mov r9, qword ptr [rbp - 0x38]
    r9 = v4904;

    // 0x18178be5f: or r9, rdx
    r9 = v7282;

    // 0x18178be62: or r9, rcx
    r9 = v7284;

    // 0x18178be65: or r9, r14
    r9 = v7291;

    // 0x18178be68: or r9, qword ptr [rbp - 0x10]
    r9 = v7298;

    // 0x18178be6c: imul r9, r10
    r9 = v7274;

    // 0x18178be70: add r9, r11
    r9 = t171;

    // 0x18178be7b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3383;

    // 0x18178be82: sub r8, r10
    r8 = t172;

    // 0x18178be89: mov r11, rdx
    r11 = v7162;

    // 0x18178be9a: sub r9, r10
    r9 = t173;

    // 0x18178be9d: mov r15, r10
    r15 = v7335;

    // 0x18178bea0: sub r9, r8
    r9 = v7357;

    // 0x18178bead: add r10, r9
    r10 = t174;

    // 0x18178beb4: add r10, r8
    r10 = v7345;

    // 0x18178beb7: add r15, r10
    r15 = v7365;

    // 0x18178bec1: add r10, r15
    r10 = v7397;

    // 0x18178becc: mov rax, qword ptr [rbp - 0xb8]
    rax = v3833;

    // 0x18178bed3: sub rax, rdi
    rax = t175;

    // 0x18178bed6: mov r8, rbx
    r8 = v6799;

    // 0x18178bedd: mov r9, rcx
    r9 = v7215;

    // 0x18178bee0: mov rdx, rcx
    rdx = v7215;

    // 0x18178bee3: or r9, r11
    r9 = v7349;

    // 0x18178bee6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3790;

    // 0x18178beed: sub r10, rdi
    r10 = t176;

    // 0x18178bef0: sub r10, r8
    r10 = v7465;

    // 0x18178bef7: add rdi, r8
    rdi = v7117;

    // 0x18178befa: mov r9, rax
    r9 = v7438;

    // 0x18178befd: sub r9, r8
    r9 = v7493;

    // 0x18178bf00: add rdi, r10
    rdi = v7485;

    // 0x18178bf03: sub r9, r10
    r9 = v7495;

    // 0x18178bf0a: add r9, rdi
    r9 = v7503;

    // 0x18178bf0d: mov rdi, r9
    rdi = v7523;

    // 0x18178bf10: mov r10, qword ptr [rbp - 0x170]
    r10 = v3696;

    // 0x18178bf17: mov r9, qword ptr [rbp - 0x160]
    r9 = v3895;

    // 0x18178bf1e: sub r9, r10
    r9 = v7535;

    // 0x18178bf21: mov r15, qword ptr [rbp - 0x168]
    r15 = v3717;

    // 0x18178bf32: sbb rax, r15
    rax = v7547;

    // 0x18178bf57: mov al, byte ptr [rbp - 0x50]
    rax = t177;

    // 0x18178bf5a: and al, byte ptr [rbp - 0x48]
    rax = t178;

    // 0x18178bf5d: and al, byte ptr [rbp - 0x28]
    rax = t179;

    // 0x18178bf60: movzx edi, al
    rdi = t180;

    // 0x18178bf63: or edi, r13d
    rdi = t181;

    // 0x18178bf74: add r8, r10
    r8 = v7533;

    // 0x18178bf8a: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3846;

    // 0x18178bfa5: add rsi, r15
    rsi = v7089;

    // 0x18178bfa8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4278;

    // 0x18178bfd5: add rsi, rax
    rsi = v7693;

    // 0x18178bfe8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5618;

    // 0x18178bfef: sub rcx, rsi
    rcx = t182;

    // 0x18178bff6: mov r9, rdx
    r9 = v7454;

    // 0x18178bff9: sub rcx, r10
    rcx = v7759;

    // 0x18178bffc: add rcx, r8
    rcx = t183;

    // 0x18178c003: mov rsi, r15
    rsi = v7689;

    // 0x18178c006: add rsi, qword ptr [rbp - 0x20]
    rsi = v7098;

    // 0x18178c00a: add rsi, rax
    rsi = v7795;

    // 0x18178c00d: add rsi, r10
    rsi = v7803;

    // 0x18178c010: add rsi, rcx
    rsi = v7811;

    // 0x18178c01b: mov al, byte ptr [rbp - 2]
    rax = t56;

    // 0x18178c01e: and al, byte ptr [rbp - 3]
    rax = t184;

    // 0x18178c021: and al, byte ptr [rbp - 4]
    rax = t185;

    // 0x18178c024: mov ecx, eax
    rcx = t186;

    // 0x18178c026: mov rax, qword ptr [rbp - 0x40]
    rax = v2890;

    // 0x18178c02d: movzx esi, cl
    rsi = t187;

    // 0x18178c041: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4968;

    // 0x18178c04a: mov rax, qword ptr [rbp - 0xe0]
    rax = v3471;

    // 0x18178c051: or rax, qword ptr [rbp - 0x70]
    rax = v6632;

    // 0x18178c055: or rax, r13
    rax = v7859;

    // 0x18178c058: or rax, rsi
    rax = v7870;

    // 0x18178c05b: or rax, rdi
    rax = v7616;

    // 0x18178c05e: or rax, rcx
    rax = v7897;

    // 0x18178c061: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3025;

    // 0x18178c073: add rdx, rcx
    rdx = v7943;

    // 0x18178c076: add rax, qword ptr [rbp - 0x180]
    rax = v4014;

    // 0x18178c0a5: add rax, qword ptr [rbp - 0x60]
    rax = t188;

    // 0x18178c0b1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5281;

    // 0x18178c0b5: or rdi, qword ptr [rbp - 0x38]
    rdi = v4904;

    // 0x18178c0c3: imul rax, rdi
    rax = v8036;

    // 0x18178c0d1: imul rdi, rcx
    rdi = v8042;

    // 0x18178c0e6: sub rdi, rcx
    rdi = v8044;

    // 0x18178c0fa: sub rdi, rdx
    rdi = v8062;

    // 0x18178c10f: sub rdi, rsi
    rdi = v8084;

    // 0x18178c112: mov r8, rdi
    r8 = v8106;

    // 0x18178c12e: add rax, rcx
    rax = v8130;

    // 0x18178c131: add rax, rdx
    rax = v8138;

    // 0x18178c134: add rax, rsi
    rax = v8146;

    // 0x18178c137: add rax, rdi
    rax = v8154;

    // 0x18178c152: pop rbp
    rbp = v2057;

    // 0x1803ec9c5: mov rsp, r12
    rsp = v6706;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6698;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7037;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7251;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7316;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7417;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7531;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7819;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v8228;

    // 0x18006d796: mov r8, rdx
    r8 = v8230;

    // 0x18006d799: imul r8, rax
    r8 = t189;

    // 0x18006d79d: mov r15, r8
    r15 = v8392;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t190;

    // 0x18006d7a4: mov rcx, r8
    rcx = v8392;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t191;

    // 0x18006d7ab: shr r15, cl
    r15 = t192;

    // 0x18006d7ae: xor r15, r8
    r15 = t193;

    // 0x18006d7b1: imul r15, rax
    r15 = t194;

    // 0x18006d7b5: xor r15, rdx
    r15 = t195;

    // 0x18006d7d3: imul rax, r15
    rax = t196;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t197;

    // 0x18006d7e4: xor rdi, rax
    rdi = t198;

    // 0x18006d7f1: imul rax, r15
    rax = t199;

    // 0x18006d7ff: xor rbx, rax
    rbx = t200;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t201;

    // 0x18006d855: sub rax, r15
    rax = t202;

    // 0x18006d858: mov rcx, rdi
    rcx = v8471;

    // 0x18006d85b: mov rdx, rbx
    rdx = v8486;

    // 0x18006d862: pop rbx
    rbx = v8248;

    // 0x18006d863: pop rdi
    rdi = v8214;

    // 0x18006d864: pop rsi
    rsi = v8256;

    // 0x18006d865: pop r12
    r12 = v8250;

    // 0x18006d867: pop r13
    r13 = v8260;

    // 0x18006d869: pop r14
    r14 = v8240;

    // 0x18006d86b: pop r15
    r15 = v8236;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t210;
    *(uint8_t*)0x7fff001fee7e = t211;
    *(uint8_t*)0x7fff001fee7d = t212;
    *(uint8_t*)0x7fff001fee7c = t213;
    *(uint8_t*)0x7fff001fee7b = t214;
    *(uint8_t*)0x7fff001fee7a = t215;
    *(uint8_t*)0x7fff001fee79 = t216;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t217;
    *(uint8_t*)0x7fff001fee26 = t218;
    *(uint8_t*)0x7fff001fee25 = t219;
    *(uint8_t*)0x7fff001fee24 = t220;
    *(uint8_t*)0x7fff001fee23 = t221;
    *(uint8_t*)0x7fff001fee22 = t222;
    *(uint8_t*)0x7fff001fee21 = t223;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t224;
    *(uint8_t*)0x7fff001feebe = t225;
    *(uint8_t*)0x7fff001feebd = t226;
    *(uint8_t*)0x7fff001feebc = t227;
    *(uint8_t*)0x7fff001feebb = t228;
    *(uint8_t*)0x7fff001feeba = t229;
    *(uint8_t*)0x7fff001feeb9 = t230;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t231;
    *(uint8_t*)0x7fff001feec6 = t232;
    *(uint8_t*)0x7fff001feec5 = t233;
    *(uint8_t*)0x7fff001feec4 = t234;
    *(uint8_t*)0x7fff001feec3 = t235;
    *(uint8_t*)0x7fff001feec2 = t236;
    *(uint8_t*)0x7fff001feec1 = t237;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t238;
    *(uint8_t*)0x7fff001feee6 = t239;
    *(uint8_t*)0x7fff001feee5 = t240;
    *(uint8_t*)0x7fff001feee4 = t241;
    *(uint8_t*)0x7fff001feee3 = t242;
    *(uint8_t*)0x7fff001feee2 = t243;
    *(uint8_t*)0x7fff001feee1 = t244;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t245;
    *(uint8_t*)0x7fff001feefe = t246;
    *(uint8_t*)0x7fff001feefd = t247;
    *(uint8_t*)0x7fff001feefc = t248;
    *(uint8_t*)0x7fff001feefb = t249;
    *(uint8_t*)0x7fff001feefa = t250;
    *(uint8_t*)0x7fff001feef9 = t251;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t252;
    *(uint8_t*)0x7fff001fef0e = t253;
    *(uint8_t*)0x7fff001fef0d = t254;
    *(uint8_t*)0x7fff001fef0c = t255;
    *(uint8_t*)0x7fff001fef0b = t256;
    *(uint8_t*)0x7fff001fef0a = t257;
    *(uint8_t*)0x7fff001fef09 = t258;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t259;
    *(uint8_t*)0x7fff001fef36 = t260;
    *(uint8_t*)0x7fff001fef35 = t261;
    *(uint8_t*)0x7fff001fef34 = t262;
    *(uint8_t*)0x7fff001fef33 = t263;
    *(uint8_t*)0x7fff001fef32 = t264;
    *(uint8_t*)0x7fff001fef31 = t265;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t273;
    *(uint8_t*)0x7fff001fef7e = t274;
    *(uint8_t*)0x7fff001fef7d = t275;
    *(uint8_t*)0x7fff001fef7c = t276;
    *(uint8_t*)0x7fff001fef7b = t277;
    *(uint8_t*)0x7fff001fef7a = t278;
    *(uint8_t*)0x7fff001fef79 = t279;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t280;
    *(uint8_t*)0x7fff001fefbe = t281;
    *(uint8_t*)0x7fff001fefbd = t282;
    *(uint8_t*)0x7fff001fefbc = t283;
    *(uint8_t*)0x7fff001fefbb = t284;
    *(uint8_t*)0x7fff001fefba = t285;
    *(uint8_t*)0x7fff001fefb9 = t286;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a844e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18009d5ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18009d5b9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18009d5ce: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18178af88: push rbp
    *(uint8_t*)0x7fff001fee37 = t280;
    *(uint8_t*)0x7fff001fee36 = t281;
    *(uint8_t*)0x7fff001fee35 = t282;
    *(uint8_t*)0x7fff001fee34 = t283;
    *(uint8_t*)0x7fff001fee33 = t284;
    *(uint8_t*)0x7fff001fee32 = t285;
    *(uint8_t*)0x7fff001fee31 = t286;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18178afe3: cmp r12, rax
    *(bytes<0>*)<sym> = 0xaf31579ff1500402;

    // 0x18178aff7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf584e39723fd7690;

    // 0x18178affe: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2890;

    // 0x18178b00f: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf584e39723fd768f;

    // 0x18178b016: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2920;

    // 0x18178b03a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2964;

    // 0x18178b062: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3004;

    // 0x18178b073: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3025;

    // 0x18178b0aa: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3089;

    // 0x18178b0db: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3149;

    // 0x18178b10c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb4;
    *(uint8_t*)0x7fff001fedb6 = 0xd;
    *(uint8_t*)0x7fff001fedb5 = 0x48;
    *(uint8_t*)0x7fff001fedb4 = 0xa9;
    *(uint8_t*)0x7fff001fedb3 = 0x39;
    *(uint8_t*)0x7fff001fedb2 = 0x5e;
    *(uint8_t*)0x7fff001fedb1 = 0x2b;
    *(uint64_t*)0x7fff001fedb0 = v3209;

    // 0x18178b11d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v3053;

    // 0x18178b138: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v2944;

    // 0x18178b145: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3291;

    // 0x18178b173: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3079;

    // 0x18178b17d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3364;

    // 0x18178b188: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t287;
    *(uint8_t*)0x7fff001fed4e = t288;
    *(uint8_t*)0x7fff001fed4d = t289;
    *(uint8_t*)0x7fff001fed4c = t290;
    *(uint8_t*)0x7fff001fed4b = t291;
    *(uint8_t*)0x7fff001fed4a = t292;
    *(uint8_t*)0x7fff001fed49 = t293;
    *(uint64_t*)0x7fff001fed48 = v3383;

    // 0x18178b19f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3410;

    // 0x18178b1b4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3439;

    // 0x18178b1c4: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x126c9354a30609bd;

    // 0x18178b1ca: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3471;

    // 0x18178b1dd: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x126c9354a30609be;

    // 0x18178b1e3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3501;

    // 0x18178b214: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t294;
    *(uint8_t*)0x7fff001fee0e = t295;
    *(uint8_t*)0x7fff001fee0d = t296;
    *(uint8_t*)0x7fff001fee0c = t297;
    *(uint8_t*)0x7fff001fee0b = t298;
    *(uint8_t*)0x7fff001fee0a = t299;
    *(uint8_t*)0x7fff001fee09 = t300;
    *(uint64_t*)0x7fff001fee08 = v3537;

    // 0x18178b228: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t301;
    *(uint8_t*)0x7fff001fee16 = t302;
    *(uint8_t*)0x7fff001fee15 = t303;
    *(uint8_t*)0x7fff001fee14 = t304;
    *(uint8_t*)0x7fff001fee13 = t305;
    *(uint8_t*)0x7fff001fee12 = t306;
    *(uint8_t*)0x7fff001fee11 = t307;
    *(uint64_t*)0x7fff001fee10 = v3425;

    // 0x18178b23e: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3609;

    // 0x18178b249: cmp rcx, r11
    *(bytes<0>*)<sym> = t308;

    // 0x18178b24c: adc edi, 0
    *(bytes<0>*)<sym> = t309;

    // 0x18178b260: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3681;

    // 0x18178b26b: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3696;

    // 0x18178b27c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3717;

    // 0x18178b289: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xcf;
    *(uint8_t*)0x7fff001fed46 = 0xc8;
    *(uint8_t*)0x7fff001fed45 = 0x82;
    *(uint8_t*)0x7fff001fed44 = 0x43;
    *(uint8_t*)0x7fff001fed43 = 0x5f;
    *(uint8_t*)0x7fff001fed42 = 0xdc;
    *(uint8_t*)0x7fff001fed41 = 0x7d;
    *(uint64_t*)0x7fff001fed40 = v3738;

    // 0x18178b293: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x18178b29e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t310;
    *(uint8_t*)0x7fff001fedc6 = t311;
    *(uint8_t*)0x7fff001fedc5 = t312;
    *(uint8_t*)0x7fff001fedc4 = t313;
    *(uint8_t*)0x7fff001fedc3 = t314;
    *(uint8_t*)0x7fff001fedc2 = t315;
    *(uint8_t*)0x7fff001fedc1 = t316;
    *(uint64_t*)0x7fff001fedc0 = v3764;

    // 0x18178b2a6: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v3777;

    // 0x18178b2b1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t317;
    *(uint8_t*)0x7fff001fed5e = t318;
    *(uint8_t*)0x7fff001fed5d = t319;
    *(uint8_t*)0x7fff001fed5c = t320;
    *(uint8_t*)0x7fff001fed5b = t321;
    *(uint8_t*)0x7fff001fed5a = t322;
    *(uint8_t*)0x7fff001fed59 = t323;
    *(uint64_t*)0x7fff001fed58 = v3790;

    // 0x18178b2bf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t324;
    *(uint8_t*)0x7fff001fed8e = t325;
    *(uint8_t*)0x7fff001fed8d = t326;
    *(uint8_t*)0x7fff001fed8c = t327;
    *(uint8_t*)0x7fff001fed8b = t328;
    *(uint8_t*)0x7fff001fed8a = t329;
    *(uint8_t*)0x7fff001fed89 = t330;
    *(uint64_t*)0x7fff001fed88 = v3803;

    // 0x18178b2cd: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t331;
    *(uint8_t*)0x7fff001fecee = t332;
    *(uint8_t*)0x7fff001feced = t333;
    *(uint8_t*)0x7fff001fecec = t334;
    *(uint8_t*)0x7fff001feceb = t335;
    *(uint8_t*)0x7fff001fecea = t336;
    *(uint8_t*)0x7fff001fece9 = t337;
    *(uint64_t*)0x7fff001fece8 = v3816;

    // 0x18178b2e9: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t338;
    *(uint8_t*)0x7fff001fed7e = t339;
    *(uint8_t*)0x7fff001fed7d = t340;
    *(uint8_t*)0x7fff001fed7c = t341;
    *(uint8_t*)0x7fff001fed7b = t342;
    *(uint8_t*)0x7fff001fed7a = t343;
    *(uint8_t*)0x7fff001fed79 = t344;
    *(uint64_t*)0x7fff001fed78 = v3833;

    // 0x18178b2f7: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3846;

    // 0x18178b305: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xfc;
    *(uint8_t*)0x7fff001fece6 = 0x55;
    *(uint8_t*)0x7fff001fece5 = 0x92;
    *(uint8_t*)0x7fff001fece4 = 0xb7;
    *(uint8_t*)0x7fff001fece3 = 0xe2;
    *(uint8_t*)0x7fff001fece2 = 0x46;
    *(uint8_t*)0x7fff001fece1 = 0xdf;
    *(uint64_t*)0x7fff001fece0 = v3859;

    // 0x18178b316: mov qword ptr [r9 + r14], rcx
    *(uint8_t*)0x7fff001fed37 = t331;
    *(uint8_t*)0x7fff001fed36 = t332;
    *(uint8_t*)0x7fff001fed35 = t333;
    *(uint8_t*)0x7fff001fed34 = t334;
    *(uint8_t*)0x7fff001fed33 = t335;
    *(uint8_t*)0x7fff001fed32 = t336;
    *(uint8_t*)0x7fff001fed31 = t337;
    *(uint64_t*)0x7fff001fed30 = v3816;

    // 0x18178b32f: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0xfc;
    *(uint8_t*)0x7fff001fecd6 = 0x63;
    *(uint8_t*)0x7fff001fecd5 = 0x8;
    *(uint8_t*)0x7fff001fecd4 = 0x28;
    *(uint8_t*)0x7fff001fecd3 = 0x45;
    *(uint8_t*)0x7fff001fecd2 = 0x61;
    *(uint8_t*)0x7fff001fecd1 = 0x57;
    *(uint64_t*)0x7fff001fecd0 = v3895;

    // 0x18178b385: mov qword ptr [r14 + rdx], rbx
    *(uint8_t*)0x7fff001fed37 = t345;
    *(uint8_t*)0x7fff001fed36 = t346;
    *(uint8_t*)0x7fff001fed35 = t347;
    *(uint8_t*)0x7fff001fed34 = t348;
    *(uint8_t*)0x7fff001fed33 = t349;
    *(uint8_t*)0x7fff001fed32 = t350;
    *(uint8_t*)0x7fff001fed31 = t351;
    *(uint64_t*)0x7fff001fed30 = v3829;

    // 0x18178b391: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3406;

    // 0x18178b3a7: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4014;

    // 0x18178b3b2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4033;

    // 0x18178b3d0: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fed30 = v3831;

    // 0x18178b3d7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4083;

    // 0x18178b3de: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4102;

    // 0x18178b42e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xeb;
    *(uint8_t*)0x7fff001fede6 = 0xb6;
    *(uint8_t*)0x7fff001fede5 = 0x1e;
    *(uint8_t*)0x7fff001fede4 = 0x6b;
    *(uint8_t*)0x7fff001fede3 = 0xd7;
    *(uint8_t*)0x7fff001fede2 = 0x24;
    *(uint8_t*)0x7fff001fede1 = 0xa8;
    *(uint64_t*)0x7fff001fede0 = v4169;

    // 0x18178b4a5: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xc3;
    *(uint8_t*)0x7fff001feda6 = 0x1e;
    *(uint8_t*)0x7fff001feda5 = 0x2;
    *(uint8_t*)0x7fff001feda4 = 0x31;
    *(uint8_t*)0x7fff001feda3 = 0x14;
    *(uint8_t*)0x7fff001feda2 = 0x18;
    *(uint8_t*)0x7fff001feda1 = 0xed;
    *(uint64_t*)0x7fff001feda0 = v4278;

    // 0x18178b4f8: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4384;

    // 0x18178b5bd: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xf8;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x21;
    *(uint8_t*)0x7fff001fed1c = 0x85;
    *(uint8_t*)0x7fff001fed1b = 0xc4;
    *(uint8_t*)0x7fff001fed1a = 0x81;
    *(uint8_t*)0x7fff001fed19 = 0x6b;
    *(uint64_t*)0x7fff001fed18 = v4616;

    // 0x18178b5cf: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t352;
    *(uint8_t*)0x7fff001fed16 = t353;
    *(uint8_t*)0x7fff001fed15 = t354;
    *(uint8_t*)0x7fff001fed14 = t355;
    *(uint8_t*)0x7fff001fed13 = t356;
    *(uint8_t*)0x7fff001fed12 = t357;
    *(uint8_t*)0x7fff001fed11 = t358;
    *(uint64_t*)0x7fff001fed10 = v4637;

    // 0x18178b5dd: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4664;

    // 0x18178b625: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf277674054cd56bf;

    // 0x18178b696: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x87;
    *(uint8_t*)0x7fff001fed6e = 0xf;
    *(uint8_t*)0x7fff001fed6d = 0xb5;
    *(uint8_t*)0x7fff001fed6c = 0xe5;
    *(uint8_t*)0x7fff001fed6b = 0xab;
    *(uint8_t*)0x7fff001fed6a = 0x8a;
    *(uint8_t*)0x7fff001fed69 = 0x91;
    *(uint64_t*)0x7fff001fed68 = v2809;

    // 0x18178b6a9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4904;

    // 0x18178b6d4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1438eef446360a54;

    // 0x18178b6de: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4968;

    // 0x18178b722: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001fed37 = t359;
    *(uint8_t*)0x7fff001fed36 = t360;
    *(uint8_t*)0x7fff001fed35 = t361;
    *(uint8_t*)0x7fff001fed34 = t362;
    *(uint8_t*)0x7fff001fed33 = t363;
    *(uint8_t*)0x7fff001fed32 = t364;
    *(uint8_t*)0x7fff001fed31 = t365;
    *(uint64_t*)0x7fff001fed30 = v5027;

    // 0x18178b73a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa8d55cef4c13ef52;

    // 0x18178b77c: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001fed37 = t366;
    *(uint8_t*)0x7fff001fed36 = t367;
    *(uint8_t*)0x7fff001fed35 = t368;
    *(uint8_t*)0x7fff001fed34 = t369;
    *(uint8_t*)0x7fff001fed33 = t370;
    *(uint8_t*)0x7fff001fed32 = t371;
    *(uint8_t*)0x7fff001fed31 = t372;
    *(uint64_t*)0x7fff001fed30 = v5118;

    // 0x18178b79f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2c8bf52a899aa84f;

    // 0x18178b7a9: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18178b7f8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5281;

    // 0x18178b87b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5438;

    // 0x18178b893: cmp rdi, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x18178b89a: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = t374;
    *(uint8_t*)0x7fff001fee2c = t374;

    // 0x18178b8db: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x7fff001fed37 = t375;
    *(uint8_t*)0x7fff001fed36 = t376;
    *(uint8_t*)0x7fff001fed35 = t377;
    *(uint8_t*)0x7fff001fed34 = t378;
    *(uint8_t*)0x7fff001fed33 = t379;
    *(uint8_t*)0x7fff001fed32 = t380;
    *(uint8_t*)0x7fff001fed31 = t381;
    *(uint64_t*)0x7fff001fed30 = v5522;

    // 0x18178b8f3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x18178b8fa: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t383;
    *(uint8_t*)0x7fff001fee2d = t383;

    // 0x18178b931: mov ecx, dword ptr [rcx + r10]
    *(bytes<0>*)<sym> = t384;

    // 0x18178b935: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t385;
    *(uint8_t*)0x7fff001fecfe = t386;
    *(uint8_t*)0x7fff001fecfd = t387;
    *(uint8_t*)0x7fff001fecfc = t388;
    *(uint8_t*)0x7fff001fecfb = t379;
    *(uint8_t*)0x7fff001fecfa = t380;
    *(uint8_t*)0x7fff001fecf9 = t381;
    *(uint64_t*)0x7fff001fecf8 = v5618;

    // 0x18178b940: mov dword ptr [rbx + r10], ecx
    *(uint8_t*)0x7fff001fed33 = t379;
    *(uint8_t*)0x7fff001fed32 = t380;
    *(uint8_t*)0x7fff001fed31 = t381;
    *(uint32_t*)0x7fff001fed30 = v5617;

    // 0x18178b958: cmp rdi, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x18178b95e: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t390;
    *(uint8_t*)0x7fff001fee2e = t390;

    // 0x18178b990: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t391;
    *(uint8_t*)0x7fff001fedd6 = t392;
    *(uint8_t*)0x7fff001fedd5 = t393;
    *(uint8_t*)0x7fff001fedd4 = t394;
    *(uint8_t*)0x7fff001fedd3 = t395;
    *(uint8_t*)0x7fff001fedd2 = t396;
    *(uint8_t*)0x7fff001fedd1 = t397;
    *(uint64_t*)0x7fff001fedd0 = v5725;

    // 0x18178ba02: mov ecx, r8d
    *(bytes<0>*)<sym> = t398;

    // 0x18178ba0a: movzx ecx, cl
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x18178ba10: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5894;

    // 0x18178ba24: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xc0;

    // 0x18178ba48: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5960;

    // 0x18178ba5d: cmp rax, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x18178baac: movups xmmword ptr [rcx + r8], xmm1
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x18178bac5: cmp r13, rax
    *(bytes<0>*)<sym> = t402;

    // 0x18178bb0a: mov qword ptr [rcx + r13], rbx
    *(uint8_t*)0x7fff001fed37 = 0xeb;
    *(uint8_t*)0x7fff001fed36 = 0xb6;
    *(uint8_t*)0x7fff001fed35 = 0x1e;
    *(uint8_t*)0x7fff001fed34 = 0x6b;
    *(uint8_t*)0x7fff001fed33 = 0xd7;
    *(uint8_t*)0x7fff001fed32 = 0x24;
    *(uint8_t*)0x7fff001fed31 = 0xa8;
    *(uint64_t*)0x7fff001fed30 = v6149;

    // 0x18178bb23: mov qword ptr [r13 + rbx], rcx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v6164;

    // 0x18178bb3c: cmp r15, rax
    *(bytes<0>*)<sym> = t403;

    // 0x18178bbaa: movzx r14d, r11b
    *(bytes<0>*)<sym> = t404;
    *(bytes<0>*)<sym> = t405;

    // 0x18178bbb9: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6357;

    // 0x18178bbc3: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xa4;
    *(uint8_t*)0x7fff001fedce = 0x86;
    *(uint8_t*)0x7fff001fedcd = 0x1f;
    *(uint8_t*)0x7fff001fedcc = 0x28;
    *(uint8_t*)0x7fff001fedcb = 0xa0;
    *(uint8_t*)0x7fff001fedca = 0xe3;
    *(uint8_t*)0x7fff001fedc9 = 0xb2;
    *(uint64_t*)0x7fff001fedc8 = v6379;

    // 0x18178bbd0: mov ecx, r10d
    *(bytes<0>*)<sym> = t406;

    // 0x18178bbd3: and ecx, edx
    *(bytes<0>*)<sym> = t407;

    // 0x18178bbd5: add ecx, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x18178bc0c: and r8d, edx
    *(bytes<0>*)<sym> = t409;

    // 0x18178bc13: mov edx, r10d
    *(bytes<0>*)<sym> = t410;

    // 0x18178bc16: and edx, 1
    *(bytes<0>*)<sym> = t411;

    // 0x18178bc19: lea edx, [rdx + r8*2]
    *(bytes<0>*)<sym> = t412;

    // 0x18178bc1d: and r10d, 0x1e00000
    *(bytes<0>*)<sym> = t413;

    // 0x18178bc24: or r10d, edx
    *(bytes<0>*)<sym> = t414;

    // 0x18178bc41: cmp rdi, rcx
    *(bytes<0>*)<sym> = t415;

    // 0x18178bc44: adc r10d, 0
    *(bytes<0>*)<sym> = t416;

    // 0x18178bc4b: and ecx, r9d
    *(bytes<0>*)<sym> = t417;

    // 0x18178bc4e: cmp rsi, r8
    *(bytes<0>*)<sym> = t418;

    // 0x18178bc51: adc r10d, r9d
    *(bytes<0>*)<sym> = t419;

    // 0x18178bc57: cmp rsi, rax
    *(bytes<0>*)<sym> = t420;

    // 0x18178bc5a: sbb r10d, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x18178bc6d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6632;

    // 0x18178bca1: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0x86;
    *(uint8_t*)0x7fff001fee45 = 0x1f;
    *(uint8_t*)0x7fff001fee44 = 0x28;
    *(uint8_t*)0x7fff001fee43 = 0xa0;
    *(uint8_t*)0x7fff001fee42 = 0xe3;
    *(uint8_t*)0x7fff001fee41 = 0xb2;
    *(uint64_t*)0x7fff001fee40 = v6387;

    // 0x18178bca5: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t422;
    *(uint8_t*)0x7fff001fee4e = t423;
    *(uint8_t*)0x7fff001fee4d = t424;
    *(uint8_t*)0x7fff001fee4c = t425;
    *(uint8_t*)0x7fff001fee4b = t426;
    *(uint8_t*)0x7fff001fee4a = t427;
    *(uint8_t*)0x7fff001fee49 = t428;
    *(uint64_t*)0x7fff001fee48 = v6698;

    // 0x18178bd0b: and r15d, 0x78e38d
    *(bytes<0>*)<sym> = t429;

    // 0x18178bd12: cmp r9, rax
    *(bytes<0>*)<sym> = t430;

    // 0x18178bd15: adc r11d, 0
    *(bytes<0>*)<sym> = t431;

    // 0x18178bd1c: cmp r9, rsi
    *(bytes<0>*)<sym> = t432;

    // 0x18178bd1f: sbb r11d, r15d
    *(bytes<0>*)<sym> = t433;

    // 0x18178bd22: add r11d, 0xffbc71c6
    *(bytes<0>*)<sym> = t434;

    // 0x18178bd92: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t435;
    *(uint8_t*)0x7fff001feebe = t436;
    *(uint8_t*)0x7fff001feebd = t437;
    *(uint8_t*)0x7fff001feebc = t438;
    *(uint8_t*)0x7fff001feebb = t439;
    *(uint8_t*)0x7fff001feeba = t440;
    *(uint8_t*)0x7fff001feeb9 = t441;
    *(uint64_t*)0x7fff001feeb8 = v7037;

    // 0x18178bdd8: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x1d;
    *(uint8_t*)0x7fff001fee16 = 0x77;
    *(uint8_t*)0x7fff001fee15 = 0x45;
    *(uint8_t*)0x7fff001fee14 = 0xb7;
    *(uint8_t*)0x7fff001fee13 = 0xc;
    *(uint8_t*)0x7fff001fee12 = 0xe1;
    *(uint8_t*)0x7fff001fee11 = 0x94;
    *(uint64_t*)0x7fff001fee10 = v7098;

    // 0x18178be42: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t442;
    *(uint8_t*)0x7fff001feec6 = t443;
    *(uint8_t*)0x7fff001feec5 = t444;
    *(uint8_t*)0x7fff001feec4 = t445;
    *(uint8_t*)0x7fff001feec3 = t446;
    *(uint8_t*)0x7fff001feec2 = t447;
    *(uint8_t*)0x7fff001feec1 = t448;
    *(uint64_t*)0x7fff001feec0 = v7251;

    // 0x18178be73: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t449;
    *(uint8_t*)0x7fff001feee6 = t450;
    *(uint8_t*)0x7fff001feee5 = t451;
    *(uint8_t*)0x7fff001feee4 = t452;
    *(uint8_t*)0x7fff001feee3 = t453;
    *(uint8_t*)0x7fff001feee2 = t454;
    *(uint8_t*)0x7fff001feee1 = t455;
    *(uint64_t*)0x7fff001feee0 = v7316;

    // 0x18178bec4: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t456;
    *(uint8_t*)0x7fff001fef36 = t457;
    *(uint8_t*)0x7fff001fef35 = t458;
    *(uint8_t*)0x7fff001fef34 = t459;
    *(uint8_t*)0x7fff001fef33 = t460;
    *(uint8_t*)0x7fff001fef32 = t461;
    *(uint8_t*)0x7fff001fef31 = t462;
    *(uint64_t*)0x7fff001fef30 = v7417;

    // 0x18178bf4f: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t463;
    *(uint8_t*)0x7fff001fef66 = t464;
    *(uint8_t*)0x7fff001fef65 = t465;
    *(uint8_t*)0x7fff001fef64 = t466;
    *(uint8_t*)0x7fff001fef63 = t467;
    *(uint8_t*)0x7fff001fef62 = t468;
    *(uint8_t*)0x7fff001fef61 = t469;
    *(uint64_t*)0x7fff001fef60 = v7531;

    // 0x18178bf60: movzx edi, al
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x18178bf63: or edi, r13d
    *(bytes<0>*)<sym> = t472;

    // 0x18178bf7a: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7639;

    // 0x18178bf82: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7631;

    // 0x18178c013: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x1d;
    *(uint8_t*)0x7fff001fefb6 = 0x77;
    *(uint8_t*)0x7fff001fefb5 = 0x45;
    *(uint8_t*)0x7fff001fefb4 = 0xb7;
    *(uint8_t*)0x7fff001fefb3 = 0xc;
    *(uint8_t*)0x7fff001fefb2 = 0xe1;
    *(uint8_t*)0x7fff001fefb1 = 0x94;
    *(uint64_t*)0x7fff001fefb0 = v7819;

    // 0x18178c024: mov ecx, eax
    *(bytes<0>*)<sym> = t473;

    // 0x18178c02d: movzx esi, cl
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x18178c084: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7960;

    // 0x18178c08c: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7968;

    // 0x18178c0a9: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t476;
    *(uint8_t*)0x7fff001fefde = t477;
    *(uint8_t*)0x7fff001fefdd = t478;
    *(uint8_t*)0x7fff001fefdc = t479;
    *(uint8_t*)0x7fff001fefdb = t480;
    *(uint8_t*)0x7fff001fefda = t481;
    *(uint8_t*)0x7fff001fefd9 = t482;
    *(uint64_t*)0x7fff001fefd8 = v8008;

    // 0x1803ec9c8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec9cd;

    // 0x1803ec9d5: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ec9da;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t483;
    *(uint8_t*)0x7fff001feff6 = t484;
    *(uint8_t*)0x7fff001feff5 = t485;
    *(uint8_t*)0x7fff001feff4 = t486;
    *(uint8_t*)0x7fff001feff3 = t487;
    *(uint8_t*)0x7fff001feff2 = t488;
    *(uint8_t*)0x7fff001feff1 = t489;
    *(uint64_t*)0x7fff001feff0 = v8236;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t490;
    *(uint8_t*)0x7fff001fefee = t491;
    *(uint8_t*)0x7fff001fefed = t492;
    *(uint8_t*)0x7fff001fefec = t493;
    *(uint8_t*)0x7fff001fefeb = t494;
    *(uint8_t*)0x7fff001fefea = t495;
    *(uint8_t*)0x7fff001fefe9 = t496;
    *(uint64_t*)0x7fff001fefe8 = v8240;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t497;
    *(uint8_t*)0x7fff001fefe6 = t498;
    *(uint8_t*)0x7fff001fefe5 = t499;
    *(uint8_t*)0x7fff001fefe4 = t500;
    *(uint8_t*)0x7fff001fefe3 = t501;
    *(uint8_t*)0x7fff001fefe2 = t502;
    *(uint8_t*)0x7fff001fefe1 = t503;
    *(uint64_t*)0x7fff001fefe0 = v8260;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8250;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t504;
    *(uint8_t*)0x7fff001fefd6 = t505;
    *(uint8_t*)0x7fff001fefd5 = t506;
    *(uint8_t*)0x7fff001fefd4 = t507;
    *(uint8_t*)0x7fff001fefd3 = t508;
    *(uint8_t*)0x7fff001fefd2 = t509;
    *(uint8_t*)0x7fff001fefd1 = t510;
    *(uint64_t*)0x7fff001fefd0 = v8256;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t511;
    *(uint8_t*)0x7fff001fefce = t512;
    *(uint8_t*)0x7fff001fefcd = t513;
    *(uint8_t*)0x7fff001fefcc = t514;
    *(uint8_t*)0x7fff001fefcb = t515;
    *(uint8_t*)0x7fff001fefca = t516;
    *(uint8_t*)0x7fff001fefc9 = t517;
    *(uint64_t*)0x7fff001fefc8 = v8214;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t518;
    *(uint8_t*)0x7fff001fefc6 = t519;
    *(uint8_t*)0x7fff001fefc5 = t520;
    *(uint8_t*)0x7fff001fefc4 = t521;
    *(uint8_t*)0x7fff001fefc3 = t522;
    *(uint8_t*)0x7fff001fefc2 = t523;
    *(uint8_t*)0x7fff001fefc1 = t524;
    *(uint64_t*)0x7fff001fefc0 = v8248;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x49928cb77b978f6c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t525;
    *(uint8_t*)0x49928cb77b978f6c = t525;

    // 0x49928cb77b978f6e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t526;
    *(uint8_t*)0x49928cb77b978f6c = t526;

    // 0x49928cb77b978f70: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t527;
    *(uint8_t*)0x49928cb77b978f6c = t527;

    // 0x49928cb77b978f72: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t528;
    *(uint8_t*)0x49928cb77b978f6c = t528;

    // 0x49928cb77b978f74: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t529;
    *(uint8_t*)0x49928cb77b978f6c = t529;

    // 0x49928cb77b978f76: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t530;
    *(uint8_t*)0x49928cb77b978f6c = t530;

    // 0x49928cb77b978f78: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t531;
    *(uint8_t*)0x49928cb77b978f6c = t531;

    // 0x49928cb77b978f7a: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t532;
    *(uint8_t*)0x49928cb77b978f6c = t532;

    // 0x49928cb77b978f7c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t533;
    *(uint8_t*)0x49928cb77b978f6c = t533;

    // 0x49928cb77b978f7e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t534;
    *(uint8_t*)0x49928cb77b978f6c = t534;

    // 0x49928cb77b978f80: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t535;
    *(uint8_t*)0x49928cb77b978f6c = t535;

    // 0x49928cb77b978f82: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t536;
    *(uint8_t*)0x49928cb77b978f6c = t536;

    // 0x49928cb77b978f84: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t537;
    *(uint8_t*)0x49928cb77b978f6c = t537;

    // 0x49928cb77b978f86: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t538;
    *(uint8_t*)0x49928cb77b978f6c = t538;

    // 0x49928cb77b978f88: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t539;
    *(uint8_t*)0x49928cb77b978f6c = t539;

    // 0x49928cb77b978f8a: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t540;
    *(uint8_t*)0x49928cb77b978f6c = t540;

    // 0x49928cb77b978f8c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t541;
    *(uint8_t*)0x49928cb77b978f6c = t541;

    // 0x49928cb77b978f8e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t542;
    *(uint8_t*)0x49928cb77b978f6c = t542;

    // 0x49928cb77b978f90: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t543;
    *(uint8_t*)0x49928cb77b978f6c = t543;

    // 0x49928cb77b978f92: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t544;
    *(uint8_t*)0x49928cb77b978f6c = t544;

    // 0x49928cb77b978f94: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t545;
    *(uint8_t*)0x49928cb77b978f6c = t545;

    // 0x49928cb77b978f96: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t546;
    *(uint8_t*)0x49928cb77b978f6c = t546;

    // 0x49928cb77b978f98: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t547;
    *(uint8_t*)0x49928cb77b978f6c = t547;

    // 0x49928cb77b978f9a: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t548;
    *(uint8_t*)0x49928cb77b978f6c = t548;

    // 0x49928cb77b978f9c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t549;
    *(uint8_t*)0x49928cb77b978f6c = t549;

    // 0x49928cb77b978f9e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t550;
    *(uint8_t*)0x49928cb77b978f6c = t550;

    // 0x49928cb77b978fa0: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t551;
    *(uint8_t*)0x49928cb77b978f6c = t551;

    // 0x49928cb77b978fa2: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t552;
    *(uint8_t*)0x49928cb77b978f6c = t552;

    // 0x49928cb77b978fa4: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t553;
    *(uint8_t*)0x49928cb77b978f6c = t553;

    // 0x49928cb77b978fa6: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t554;
    *(uint8_t*)0x49928cb77b978f6c = t554;

    // 0x49928cb77b978fa8: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t555;
    *(uint8_t*)0x49928cb77b978f6c = t555;

    // 0x49928cb77b978faa: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t556;
    *(uint8_t*)0x49928cb77b978f6c = t556;

    // 0x49928cb77b978fac: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t557;
    *(uint8_t*)0x49928cb77b978f6c = t557;

    // 0x49928cb77b978fae: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t558;
    *(uint8_t*)0x49928cb77b978f6c = t558;

    // 0x49928cb77b978fb0: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t559;
    *(uint8_t*)0x49928cb77b978f6c = t559;

    // 0x49928cb77b978fb2: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t560;
    *(uint8_t*)0x49928cb77b978f6c = t560;

    // 0x49928cb77b978fb4: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t561;
    *(uint8_t*)0x49928cb77b978f6c = t561;

    // 0x49928cb77b978fb6: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t562;
    *(uint8_t*)0x49928cb77b978f6c = t562;

    // 0x49928cb77b978fb8: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t563;
    *(uint8_t*)0x49928cb77b978f6c = t563;

    // 0x49928cb77b978fba: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t564;
    *(uint8_t*)0x49928cb77b978f6c = t564;

    // 0x49928cb77b978fbc: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t565;
    *(uint8_t*)0x49928cb77b978f6c = t565;

    // 0x49928cb77b978fbe: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t566;
    *(uint8_t*)0x49928cb77b978f6c = t566;

    // 0x49928cb77b978fc0: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t567;
    *(uint8_t*)0x49928cb77b978f6c = t567;
```
