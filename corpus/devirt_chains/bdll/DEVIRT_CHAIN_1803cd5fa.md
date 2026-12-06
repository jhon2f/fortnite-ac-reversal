# Devirtualized pseudocode — chain bdll_1803cd5fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cd5fa` |
| seed | `0x761e8d6612e893c2` |
| insns_emulated | `3936` |
| expected_insns | `1230` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa500c2618844bc7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1213 |
| raw mem_writes | 6511 |
| stmts after lifting | 2640 |
| constant-only writes before fold | 1578 |
| constant-only writes after fold  | 1578 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 919 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0xae1b5d0789280d55
   rcx = 0x7860505c3b9f8799
   rdx = 0xd067000de66845d5
   r12 = 0x360eafe3aeb92b01
   r13 = 0x7fff001ff0a0
   rsp = 0x7fff001fef68
   rip = 0xa500c2618844bc9
```

## CSE common sub-expressions

```
    t1 = (v2800 - v2792)
    t2 = (v3230 + v3202)
    t3 = (v3245 - v3237)
    t4 = (v3255 + v3247)
    t5 = (v3478 + v3237)
    t6 = (v3515 + v3413)
    t7 = (v3202 - v3522)
    t8 = (v3505 + v3530)
    t9 = (v3550 - v3522)
   t10 = (v3568 + v3560)
   t11 = (v4398 - v4400)
   t12 = (v4402 + v3615)
   t13 = (v4410 - v3674)
   t14 = (v4426 + v4418)
   t15 = (v4428 + v4436)
   t16 = (v3674 + v4400)
   t17 = (v6130 ^ v6126)
   t18 = (v6132 * v6126)
   t19 = (v6143 >> 0x3c)
   t20 = (v6152 >> 0x20)
   t21 = (v6154 >> (zext<64>(extract<7:0>(v6145)) & 0x3f))
   t22 = (v6161 ^ v6139)
   t23 = (v6178 * v6126)
   t24 = (v6191 ^ v6189)
   t25 = (v6193 * v6189)
   t26 = (v6204 >> 0x3c)
   t27 = (v6213 >> 0x20)
   t28 = (v6215 >> (zext<64>(extract<7:0>(v6206)) & 0x3f))
   t29 = (v6222 ^ v6200)
   t30 = (v6229 * v6189)
   t31 = (v6185 ^ v6236)
   t32 = (v6247 ^ v6240)
   t33 = (v6258 ^ v6256)
   t34 = (v6260 * v6256)
   t35 = (v6271 >> 0x3c)
   t36 = (v6280 >> 0x20)
   t37 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
   t38 = (v6289 ^ v6267)
   t39 = (v6296 * v6256)
   t40 = (v6303 ^ v6236)
   t41 = (v6316 ^ v6314)
   t42 = (v6318 * v6314)
   t43 = (v6329 >> 0x3c)
   t44 = (v6338 >> 0x20)
   t45 = (v6340 >> (zext<64>(extract<7:0>(v6331)) & 0x3f))
   t46 = (v6354 ^ v6307)
   t47 = (v6356 | v6249)
   t48 = (v6347 ^ v6325)
   t49 = (v6370 * v6314)
   t50 = (v6377 ^ v6236)
   t51 = (v6388 ^ v6381)
   t52 = (v6390 | v6363)
   t53 = concat(0x0, ((v6435 == 1) ? 0x1 : 0x0))
   t54 = (v6443 ^ v6441)
   t55 = (v6445 * v6441)
   t56 = (v6456 >> 0x3c)
   t57 = (v6465 >> 0x20)
   t58 = (v6467 >> (zext<64>(extract<7:0>(v6458)) & 0x3f))
   t59 = (v6474 ^ v6452)
   t60 = (v6501 * v6441)
   t61 = (v6508 ^ v6236)
   t62 = (v6530 - v5997)
   t63 = (v6558 ^ v6556)
   t64 = (v6560 * v6556)
   t65 = (v6571 >> 0x3c)
   t66 = (v6580 >> 0x20)
   t67 = (v6582 >> (zext<64>(extract<7:0>(v6573)) & 0x3f))
   t68 = (v6596 + v6548)
   t69 = (v6589 ^ v6567)
   t70 = (v6606 * v6556)
   t71 = (v6619 ^ v6617)
   t72 = (v6621 * v6617)
   t73 = (v6632 >> 0x3c)
   t74 = (v6641 >> 0x20)
   t75 = (v6643 >> (zext<64>(extract<7:0>(v6634)) & 0x3f))
   t76 = (v6650 ^ v6628)
   t77 = (v6657 * v6617)
   t78 = (v6613 ^ v6664)
   t79 = (v6677 ^ v6675)
   t80 = (v6679 * v6675)
   t81 = (v6690 >> 0x3c)
   t82 = (v6699 >> 0x20)
   t83 = (v6701 >> (zext<64>(extract<7:0>(v6692)) & 0x3f))
   t84 = (v6715 ^ v6668)
   t85 = (v6708 ^ v6686)
   t86 = (v6724 * v6675)
   t87 = (v6731 ^ v6664)
   t88 = (v6742 ^ v6735)
   t89 = (v6744 | v6717)
   t90 = (v6760 ^ v6758)
   t91 = (v6762 * v6758)
   t92 = (v6773 >> 0x3c)
   t93 = (v6782 >> 0x20)
   t94 = (v6784 >> (zext<64>(extract<7:0>(v6775)) & 0x3f))
   t95 = (v6791 ^ v6769)
   t96 = (v6798 * v6758)
   t97 = (v6805 ^ v6664)
   t98 = (v6816 ^ v6809)
   t99 = (v6818 | v6751)
  t100 = concat(0x0, ((v6889 == 1) ? 0x1 : 0x0))
  t101 = (v6897 ^ v6895)
  t102 = (v6899 * v6895)
  t103 = (v6910 >> 0x3c)
  t104 = (v6919 >> 0x20)
  t105 = (v6921 >> (zext<64>(extract<7:0>(v6912)) & 0x3f))
  t106 = (v6928 ^ v6906)
  t107 = (v6942 * v6895)
  t108 = (v6949 ^ v6664)
  t109 = (v6971 - v5997)
  t110 = (v7013 + v7005)
  t111 = (v7345 - v7305)
  t112 = (v7448 & v6128)
  t113 = (v7450 + v7450)
  t114 = (v7446 + v6128)
  t115 = (v7465 - v7457)
  t116 = (v7488 >> 0x25)
  t117 = zext<?>(v7497)
  t118 = (v7469 & v7507)
  t119 = (v7530 >> 0x26)
  t120 = zext<?>(v7547)
  t121 = (v7471 & v7507)
  t122 = zext<?>(v7571)
  t123 = (v7572 << 0x26)
  t124 = (v7580 | v7556)
  t125 = (v7594 - v7587)
  t126 = (v7647 * v7649)
  t127 = (v7587 - v7467)
  t128 = (v7802 - v7467)
  t129 = (v7806 - v7794)
  t130 = (v7822 + v7814)
  t131 = (v7467 + v7838)
  t132 = -(v7838)
  t133 = (v8050 - v8043)
  t134 = (v7305 - v8195)
  t135 = (v8117 - v8195)
  t136 = (v8209 - v8205)
  t137 = (v8225 + v8217)
  t138 = (v8195 + v8241)
  t139 = -(v8241)
  t140 = -(v8304)
  t141 = (v8761 + v6512)
  t142 = (v8825 + v8815)
  t143 = (v9331 * v9329)
  t144 = (v9337 >> 0x20)
  t145 = (v9346 >> 0x3c)
  t146 = (v9339 >> (zext<64>(extract<7:0>(v9348)) & 0x3f))
  t147 = (v9355 ^ v9333)
  t148 = (v9362 * v9329)
  t149 = (v9369 ^ v9327)
  t150 = (v9411 * v9373)
  t151 = (v9417 ^ v9413)
  t152 = (v9453 * v9373)
  t153 = (v9459 ^ v9455)
  t154 = (((v9487 | v9491) == 1) ? v9426 : v9477)
  t155 = (((~(v9497) & ~(v9501)) == 1) ? v9461 : v9493)
  t156 = (v9505 * v9373)
  t157 = (v9511 ^ v9327)
  t158 = (v9513 ^ v9507)
  t159 = (v9527 * v9373)
  t160 = (v9533 - v9529)
  t161 = extract<63:56>(v2059)
  t162 = extract<55:48>(v2059)
  t163 = extract<47:40>(v2059)
  t164 = extract<39:32>(v2059)
  t165 = extract<31:24>(v2059)
  t166 = extract<23:16>(v2059)
  t167 = extract<15:8>(v2059)
  t168 = extract<63:56>(v2050)
  t169 = extract<55:48>(v2050)
  t170 = extract<47:40>(v2050)
  t171 = extract<39:32>(v2050)
  t172 = extract<31:24>(v2050)
  t173 = extract<23:16>(v2050)
  t174 = extract<15:8>(v2050)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2049)
  t190 = extract<55:48>(v2049)
  t191 = extract<47:40>(v2049)
  t192 = extract<39:32>(v2049)
  t193 = extract<31:24>(v2049)
  t194 = extract<23:16>(v2049)
  t195 = extract<15:8>(v2049)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2054)
  t204 = extract<55:48>(v2054)
  t205 = extract<47:40>(v2054)
  t206 = extract<39:32>(v2054)
  t207 = extract<31:24>(v2054)
  t208 = extract<23:16>(v2054)
  t209 = extract<15:8>(v2054)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2247)
  t218 = extract<55:48>(v2247)
  t219 = extract<47:40>(v2247)
  t220 = extract<39:32>(v2247)
  t221 = extract<31:24>(v2247)
  t222 = extract<23:16>(v2247)
  t223 = extract<15:8>(v2247)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2053)
  t232 = extract<55:48>(v2053)
  t233 = extract<47:40>(v2053)
  t234 = extract<39:32>(v2053)
  t235 = extract<31:24>(v2053)
  t236 = extract<23:16>(v2053)
  t237 = extract<15:8>(v2053)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v3322)
  t246 = extract<55:48>(v3322)
  t247 = extract<47:40>(v3322)
  t248 = extract<39:32>(v3322)
  t249 = extract<31:24>(v3322)
  t250 = extract<23:16>(v3322)
  t251 = extract<15:8>(v3322)
  t252 = extract<63:56>(v3335)
  t253 = extract<55:48>(v3335)
  t254 = extract<47:40>(v3335)
  t255 = extract<39:32>(v3335)
  t256 = extract<31:24>(v3335)
  t257 = extract<23:16>(v3335)
  t258 = extract<15:8>(v3335)
  t259 = extract<63:56>(v3348)
  t260 = extract<55:48>(v3348)
  t261 = extract<47:40>(v3348)
  t262 = extract<39:32>(v3348)
  t263 = extract<31:24>(v3348)
  t264 = extract<23:16>(v3348)
  t265 = extract<15:8>(v3348)
  t266 = extract<63:56>(v3361)
  t267 = extract<55:48>(v3361)
  t268 = extract<47:40>(v3361)
  t269 = extract<39:32>(v3361)
  t270 = extract<31:24>(v3361)
  t271 = extract<23:16>(v3361)
  t272 = extract<15:8>(v3361)
  t273 = extract<63:56>(v3387)
  t274 = extract<55:48>(v3387)
  t275 = extract<47:40>(v3387)
  t276 = extract<39:32>(v3387)
  t277 = extract<31:24>(v3387)
  t278 = extract<23:16>(v3387)
  t279 = extract<15:8>(v3387)
  t280 = extract<63:56>(v3413)
  t281 = extract<55:48>(v3413)
  t282 = extract<47:40>(v3413)
  t283 = extract<39:32>(v3413)
  t284 = extract<31:24>(v3413)
  t285 = extract<23:16>(v3413)
  t286 = extract<15:8>(v3413)
  t287 = extract<63:56>(v3426)
  t288 = extract<55:48>(v3426)
  t289 = extract<47:40>(v3426)
  t290 = extract<39:32>(v3426)
  t291 = extract<31:24>(v3426)
  t292 = extract<23:16>(v3426)
  t293 = extract<15:8>(v3426)
  t294 = extract<63:56>(v3439)
  t295 = extract<55:48>(v3439)
  t296 = extract<47:40>(v3439)
  t297 = extract<39:32>(v3439)
  t298 = extract<31:24>(v3439)
  t299 = extract<23:16>(v3439)
  t300 = extract<15:8>(v3439)
  t301 = extract<63:56>(v4982)
  t302 = extract<55:48>(v4982)
  t303 = extract<47:40>(v4982)
  t304 = extract<39:32>(v4982)
  t305 = extract<31:24>(v4982)
  t306 = extract<23:16>(v4982)
  t307 = extract<15:8>(v4982)
  t308 = extract<63:56>(v6512)
  t309 = extract<55:48>(v6512)
  t310 = extract<47:40>(v6512)
  t311 = extract<39:32>(v6512)
  t312 = extract<31:24>(v6512)
  t313 = extract<23:16>(v6512)
  t314 = extract<15:8>(v6512)
  t315 = extract<63:56>(v6953)
  t316 = extract<55:48>(v6953)
  t317 = extract<47:40>(v6953)
  t318 = extract<39:32>(v6953)
  t319 = extract<31:24>(v6953)
  t320 = extract<23:16>(v6953)
  t321 = extract<15:8>(v6953)
  t322 = (0x300 & extract<31:0>(v7490))
  t323 = (v7516 - v7509)
  t324 = ((extract<31:0>(v7532) + 0x180) + zext<?>(v7541))
  t325 = (v7516 - v7556)
  t326 = (v7547 - (v7497 + zext<?>(v7565)))
  t327 = extract<63:56>(v7608)
  t328 = extract<55:48>(v7608)
  t329 = extract<47:40>(v7608)
  t330 = extract<39:32>(v7608)
  t331 = extract<31:24>(v7608)
  t332 = extract<23:16>(v7608)
  t333 = extract<15:8>(v7608)
  t334 = extract<63:56>(v7877)
  t335 = extract<55:48>(v7877)
  t336 = extract<47:40>(v7877)
  t337 = extract<39:32>(v7877)
  t338 = extract<31:24>(v7877)
  t339 = extract<23:16>(v7877)
  t340 = extract<15:8>(v7877)
  t341 = extract<63:56>(v8269)
  t342 = extract<55:48>(v8269)
  t343 = extract<47:40>(v8269)
  t344 = extract<39:32>(v8269)
  t345 = extract<31:24>(v8269)
  t346 = extract<23:16>(v8269)
  t347 = extract<15:8>(v8269)
  t348 = extract<63:56>(v8368)
  t349 = extract<55:48>(v8368)
  t350 = extract<47:40>(v8368)
  t351 = extract<39:32>(v8368)
  t352 = extract<31:24>(v8368)
  t353 = extract<23:16>(v8368)
  t354 = extract<15:8>(v8368)
  t355 = extract<63:56>(v8670)
  t356 = extract<55:48>(v8670)
  t357 = extract<47:40>(v8670)
  t358 = extract<39:32>(v8670)
  t359 = extract<31:24>(v8670)
  t360 = extract<23:16>(v8670)
  t361 = extract<15:8>(v8670)
  t362 = extract<63:56>(v9161)
  t363 = extract<55:48>(v9161)
  t364 = extract<47:40>(v9161)
  t365 = extract<39:32>(v9161)
  t366 = extract<31:24>(v9161)
  t367 = extract<23:16>(v9161)
  t368 = extract<15:8>(v9161)
  t369 = extract<63:56>(v9165)
  t370 = extract<55:48>(v9165)
  t371 = extract<47:40>(v9165)
  t372 = extract<39:32>(v9165)
  t373 = extract<31:24>(v9165)
  t374 = extract<23:16>(v9165)
  t375 = extract<15:8>(v9165)
  t376 = extract<63:56>(v9185)
  t377 = extract<55:48>(v9185)
  t378 = extract<47:40>(v9185)
  t379 = extract<39:32>(v9185)
  t380 = extract<31:24>(v9185)
  t381 = extract<23:16>(v9185)
  t382 = extract<15:8>(v9185)
  t383 = extract<63:56>(v9181)
  t384 = extract<55:48>(v9181)
  t385 = extract<47:40>(v9181)
  t386 = extract<39:32>(v9181)
  t387 = extract<31:24>(v9181)
  t388 = extract<23:16>(v9181)
  t389 = extract<15:8>(v9181)
  t390 = extract<63:56>(v9139)
  t391 = extract<55:48>(v9139)
  t392 = extract<47:40>(v9139)
  t393 = extract<39:32>(v9139)
  t394 = extract<31:24>(v9139)
  t395 = extract<23:16>(v9139)
  t396 = extract<15:8>(v9139)
  t397 = extract<63:56>(v9195)
  t398 = extract<55:48>(v9195)
  t399 = extract<47:40>(v9195)
  t400 = extract<39:32>(v9195)
  t401 = extract<31:24>(v9195)
  t402 = extract<23:16>(v9195)
  t403 = extract<15:8>(v9195)
  t404 = extract<63:56>(v9173)
  t405 = extract<55:48>(v9173)
  t406 = extract<47:40>(v9173)
  t407 = extract<39:32>(v9173)
  t408 = extract<31:24>(v9173)
  t409 = extract<23:16>(v9173)
  t410 = extract<15:8>(v9173)
  t411 = -(v9426)
  t412 = -(v9470)
  t413 = extract<7:0>(v9529)
  t414 = (0x2 * extract<7:0>(v9529))
  t415 = (0x3 * extract<7:0>(v9529))
  t416 = (0x4 * extract<7:0>(v9529))
  t417 = (0x5 * extract<7:0>(v9529))
  t418 = (0x6 * extract<7:0>(v9529))
  t419 = (0x7 * extract<7:0>(v9529))
  t420 = (0x8 * extract<7:0>(v9529))
  t421 = (0x9 * extract<7:0>(v9529))
  t422 = (0xa * extract<7:0>(v9529))
  t423 = (0xb * extract<7:0>(v9529))
  t424 = (0xc * extract<7:0>(v9529))
  t425 = (0xd * extract<7:0>(v9529))
  t426 = (0xe * extract<7:0>(v9529))
  t427 = (0xf * extract<7:0>(v9529))
  t428 = (0x10 * extract<7:0>(v9529))
  t429 = (0x11 * extract<7:0>(v9529))
  t430 = (0x12 * extract<7:0>(v9529))
  t431 = (0x13 * extract<7:0>(v9529))
  t432 = (0x14 * extract<7:0>(v9529))
  t433 = (0x15 * extract<7:0>(v9529))
  t434 = (0x16 * extract<7:0>(v9529))
  t435 = (0x17 * extract<7:0>(v9529))
  t436 = (0x18 * extract<7:0>(v9529))
  t437 = (0x19 * extract<7:0>(v9529))
  t438 = (0x1a * extract<7:0>(v9529))
  t439 = (0x1b * extract<7:0>(v9529))
  t440 = (0x1c * extract<7:0>(v9529))
  t441 = (0x1d * extract<7:0>(v9529))
  t442 = (0x1e * extract<7:0>(v9529))
  t443 = (0x1f * extract<7:0>(v9529))
  t444 = (0x20 * extract<7:0>(v9529))
  t445 = (0x21 * extract<7:0>(v9529))
  t446 = (0x22 * extract<7:0>(v9529))
  t447 = (0x23 * extract<7:0>(v9529))
  t448 = (0x24 * extract<7:0>(v9529))
  t449 = (0x25 * extract<7:0>(v9529))
  t450 = (0x26 * extract<7:0>(v9529))
  t451 = (0x27 * extract<7:0>(v9529))
  t452 = (0x28 * extract<7:0>(v9529))
  t453 = (0x29 * extract<7:0>(v9529))
  t454 = (0x2a * extract<7:0>(v9529))
  t455 = (0x2b * extract<7:0>(v9529))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181402e66: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181151227: mov rbp, rsp
    rbp = v2770;

    // 0x181151231: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181151236: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x18115123e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18115124d: mov rdx, rcx
    rdx = v2798;

    // 0x181151250: mov r15, rcx
    r15 = v2798;

    // 0x181151253: sub rdx, rax
    rdx = t1;

    // 0x181151269: mov r11, rdi
    r11 = v2829;

    // 0x181151286: mov r10, rdi
    r10 = v2861;

    // 0x181151297: mov rdi, r8
    rdi = v2794;

    // 0x18115129a: xor rdi, rsi
    rdi = v2876;

    // 0x1811512a1: mov rcx, rdi
    rcx = v2887;

    // 0x1811512a8: mov r9, rdi
    r9 = v2887;

    // 0x1811512bd: mov r10, r9
    r10 = v2927;

    // 0x1811512ca: mov rdi, r8
    rdi = v2794;

    // 0x1811512cd: mov r9, r8
    r9 = v2794;

    // 0x1811512d0: xor rdi, rsi
    rdi = v2933;

    // 0x1811512d7: mov rcx, rdi
    rcx = v2946;

    // 0x1811512de: mov r8, rdi
    r8 = v2946;

    // 0x1811512f2: mov rbx, r10
    rbx = v2931;

    // 0x18115130c: mov r8, r9
    r8 = v2937;

    // 0x18115130f: mov r10, r9
    r10 = v2937;

    // 0x181151319: xor r8, rsi
    r8 = v3004;

    // 0x181151320: mov rcx, r8
    rcx = v3028;

    // 0x181151327: mov r9, r8
    r9 = v3028;

    // 0x18115136e: mov r8, r10
    r8 = v3008;

    // 0x181151371: xor r8, rdi
    r8 = v3134;

    // 0x181151378: mov rcx, r8
    rcx = v3145;

    // 0x18115137f: mov r9, r8
    r9 = v3145;

    // 0x1811513a0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1811513b3: mov r9, rdi
    r9 = v3208;

    // 0x1811513ca: add rsi, rcx
    rsi = t2;

    // 0x1811513cd: mov r8, r15
    r8 = v2802;

    // 0x1811513d0: sub r8, rsi
    r8 = t3;

    // 0x1811513dd: add rdi, r8
    rdi = t4;

    // 0x1811513ee: add r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18115140e: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x181151419: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x181151425: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x181151431: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x181151440: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x18115144f: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x18115145b: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x181151479: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x181151488: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x181151497: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1811514aa: mov rax, r11
    rax = v2831;

    // 0x1811514ad: or rax, r9
    rax = v3456;

    // 0x1811514b0: mov r8, r9
    r8 = v3307;

    // 0x1811514b7: imul rax, rdi
    rax = v3257;

    // 0x1811514bb: add rax, rsi
    rax = t5;

    // 0x1811514f3: add rax, rbx
    rax = t6;

    // 0x1811514f6: sub rcx, rax
    rcx = t7;

    // 0x1811514f9: add rdx, rcx
    rdx = t8;

    // 0x181151501: mov rcx, r15
    rcx = v2802;

    // 0x181151504: sub rcx, rax
    rcx = t9;

    // 0x181151507: sub rcx, rdx
    rcx = v3552;

    // 0x181151514: add rsi, rcx
    rsi = t10;

    // 0x181151517: add rdx, rax
    rdx = v3522;

    // 0x18115151e: add rdx, rsi
    rdx = v3578;

    // 0x18115156f: mov rcx, r9
    rcx = v3492;

    // 0x18115157b: mov r14, rsi
    r14 = v3600;

    // 0x181151591: mov r10, rcx
    r10 = v3681;

    // 0x181151594: mov rbx, rcx
    rbx = v3681;

    // 0x1811515a2: mov rsi, r14
    rsi = v3695;

    // 0x1811515d9: or r11, r9
    r11 = v3837;

    // 0x1811515df: mov r9, rbx
    r9 = v3725;

    // 0x18115163e: or r11, r10
    r11 = v4007;

    // 0x18115164b: mov r9, r11
    r9 = v4023;

    // 0x18115164e: xor r9, rsi
    r9 = v4030;

    // 0x181151655: mov rcx, r9
    rcx = v4041;

    // 0x18115165c: mov r10, r9
    r10 = v4041;

    // 0x181151669: mov rbx, r10
    rbx = v4070;

    // 0x181151676: mov r10, r11
    r10 = v4023;

    // 0x181151679: xor r10, r9
    r10 = v4079;

    // 0x181151680: mov rcx, r10
    rcx = v4090;

    // 0x181151687: mov r14, r10
    r14 = v4090;

    // 0x1811516c2: mov r10, r11
    r10 = v4023;

    // 0x1811516c5: xor r10, rsi
    r10 = v4170;

    // 0x1811516cc: mov rcx, r10
    rcx = v4181;

    // 0x1811516d3: mov r14, r10
    r14 = v4181;

    // 0x181151707: or rcx, r9
    rcx = v4150;

    // 0x181151718: mov r10, r11
    r10 = v4023;

    // 0x18115171b: xor r10, r9
    r10 = v4284;

    // 0x181151722: mov rcx, r10
    rcx = v4295;

    // 0x181151729: mov r14, r10
    r14 = v4295;

    // 0x181151762: mov rsi, rcx
    rsi = v4376;

    // 0x181151769: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3374;

    // 0x18115176d: mov rcx, rbx
    rcx = v4396;

    // 0x181151770: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3413;

    // 0x181151777: sub rcx, r9
    rcx = t11;

    // 0x18115177a: add rcx, rdx
    rcx = t12;

    // 0x18115177d: sub rcx, rax
    rcx = t13;

    // 0x18115178a: add rdx, rcx
    rdx = t14;

    // 0x18115178d: imul r8, rsi
    r8 = v3664;

    // 0x181151791: add rdx, r8
    rdx = t15;

    // 0x181151794: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2861;

    // 0x1811517a6: mov r10, qword ptr [rbp - 0x50]
    r10 = v2796;

    // 0x1811517b0: sub rcx, rdx
    rcx = v4465;

    // 0x1811517c0: add rax, r9
    rax = t16;

    // 0x1811517c3: add rax, rdx
    rax = v4491;

    // 0x1811517c6: mov r13, qword ptr [rbp - 0x38]
    r13 = v3307;

    // 0x1811517ce: add rax, rsi
    rax = v4499;

    // 0x1811517f6: mov rax, r15
    rax = v4536;

    // 0x181151810: add r8, rcx
    r8 = v4568;

    // 0x181151820: mov rax, r15
    rax = v4536;

    // 0x18115183a: add rdx, rcx
    rdx = v4617;

    // 0x181151841: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3695;

    // 0x181151853: mov rsi, rdx
    rsi = v4644;

    // 0x181151860: mov rax, r9
    rax = v4523;

    // 0x181151869: mov rcx, rdx
    rcx = v4644;

    // 0x18115186c: sub rcx, r9
    rcx = v4702;

    // 0x18115186f: mov rbx, rdx
    rbx = v4644;

    // 0x181151893: or rdx, rcx
    rdx = v4728;

    // 0x1811518a0: mov r10, rdx
    r10 = v4784;

    // 0x1811518a3: xor r10, r9
    r10 = v4791;

    // 0x1811518aa: mov rcx, r10
    rcx = v4802;

    // 0x1811518b1: mov rax, r10
    rax = v4802;

    // 0x1811518cc: mov r14, rdx
    r14 = v4784;

    // 0x1811518cf: xor r14, r9
    r14 = v4842;

    // 0x1811518d6: mov rcx, r14
    rcx = v4853;

    // 0x1811518dd: mov r10, r14
    r10 = v4853;

    // 0x181151911: mov r12, rdx
    r12 = v4784;

    // 0x181151918: xor r12, rax
    r12 = v4929;

    // 0x18115191f: mov rcx, r12
    rcx = v4951;

    // 0x181151926: mov r14, r12
    r14 = v4951;

    // 0x18115193a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3361;

    // 0x18115196a: or rcx, r9
    rcx = v4909;

    // 0x18115197a: xor rdx, r8
    rdx = v5058;

    // 0x181151981: mov rcx, rdx
    rcx = v5067;

    // 0x181151988: mov r14, rdx
    r14 = v5067;

    // 0x1811519bd: mov r12, rcx
    r12 = v5148;

    // 0x1811519ca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2796;

    // 0x1811519eb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3635;

    // 0x181151a03: imul r14, qword ptr [rbp - 0x18]
    r14 = v5201;

    // 0x181151a1c: imul r9, r12
    r9 = v5189;

    // 0x181151a2f: mov rax, qword ptr [rbp - 0x10]
    rax = v2861;

    // 0x181151a37: sub r8, rdi
    r8 = v5270;

    // 0x181151a3e: add rcx, rdi
    rcx = v5292;

    // 0x181151a45: add rcx, r8
    rcx = v5300;

    // 0x181151a48: mov rdx, qword ptr [rbp - 8]
    rdx = v3622;

    // 0x181151a4c: imul rdx, r12
    rdx = v5320;

    // 0x181151a50: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3695;

    // 0x181151a5b: sub r8, rdi
    r8 = v5328;

    // 0x181151a61: add rdx, rdi
    rdx = v5322;

    // 0x181151a8b: or rbx, rax
    rbx = v5384;

    // 0x181151a92: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4523;

    // 0x181151ac5: mov rdi, r13
    rdi = v5432;

    // 0x181151ad2: mov r9, r13
    r9 = v5432;

    // 0x181151af4: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3400;

    // 0x181151afb: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4625;

    // 0x181151b26: mov rdx, r13
    rdx = v5432;

    // 0x181151b67: mov rdi, qword ptr [rbp - 8]
    rdi = v5346;

    // 0x181151b6b: mov r8, qword ptr [rbp - 0x70]
    r8 = v5365;

    // 0x181151b8d: mov rax, qword ptr [rbp - 0x48]
    rax = v5414;

    // 0x181151b97: mov r14, qword ptr [rbp - 0x10]
    r14 = v2861;

    // 0x181151b9f: add rsi, rax
    rsi = v5787;

    // 0x181151bba: mov rax, qword ptr [rbp - 0xc0]
    rax = v2937;

    // 0x181151bc1: xor rax, rdx
    rax = v5832;

    // 0x181151bc8: mov rcx, rax
    rcx = v5843;

    // 0x181151bcf: mov rsi, rax
    rsi = v5843;

    // 0x181151bdc: mov r8, rsi
    r8 = v5872;

    // 0x181151be9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4784;

    // 0x181151bed: xor rsi, rax
    rsi = v5881;

    // 0x181151bf4: mov rcx, rsi
    rcx = v5892;

    // 0x181151bfb: mov rdi, rsi
    rdi = v5892;

    // 0x181151c30: sub rdi, rcx
    rdi = v5954;

    // 0x181151c40: imul rax, qword ptr [rbp - 0x90]
    rax = v5985;

    // 0x181151c48: add rax, rcx
    rax = v5993;

    // 0x181151c55: xor r11, rdx
    r11 = v6005;

    // 0x181151c5c: mov rcx, r11
    rcx = v6014;

    // 0x181151c63: mov rdi, r11
    rdi = v6014;

    // 0x181151c7c: mov r15, qword ptr [rbp - 0x50]
    r15 = v2796;

    // 0x181151c9b: mov rdx, rdi
    rdx = v6054;

    // 0x181151ca1: sub rdx, rsi
    rdx = v6110;

    // 0x181151cae: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3361;

    // 0x181151cb5: mov r10, r12
    r10 = v6128;

    // 0x181151cb8: xor r10, rdi
    r10 = t17;

    // 0x181151cbb: imul r10, rdi
    r10 = t18;

    // 0x181151cbf: mov rcx, r10
    rcx = v6139;

    // 0x181151cc2: shr rcx, 0x3c
    rcx = t19;

    // 0x181151cc6: mov r8, r10
    r8 = v6139;

    // 0x181151cc9: shr r8, 0x20
    r8 = t20;

    // 0x181151ccd: shr r8, cl
    r8 = t21;

    // 0x181151cdd: xor r8, r10
    r8 = t22;

    // 0x181151ce0: imul r8, rdi
    r8 = t23;

    // 0x181151cee: mov r10, r12
    r10 = v6128;

    // 0x181151cf1: xor r10, rdx
    r10 = t24;

    // 0x181151cf4: imul r10, rdx
    r10 = t25;

    // 0x181151cf8: mov rcx, r10
    rcx = v6200;

    // 0x181151cfb: shr rcx, 0x3c
    rcx = t26;

    // 0x181151cff: mov rdi, r10
    rdi = v6200;

    // 0x181151d02: shr rdi, 0x20
    rdi = t27;

    // 0x181151d06: shr rdi, cl
    rdi = t28;

    // 0x181151d09: xor rdi, r10
    rdi = t29;

    // 0x181151d0c: imul rdi, rdx
    rdi = t30;

    // 0x181151d10: xor r8, rdi
    r8 = t31;

    // 0x181151d1d: xor rdx, r8
    rdx = t32;

    // 0x181151d2a: mov r11, r12
    r11 = v6128;

    // 0x181151d2d: xor r11, r10
    r11 = t33;

    // 0x181151d30: imul r11, r10
    r11 = t34;

    // 0x181151d34: mov rcx, r11
    rcx = v6267;

    // 0x181151d37: shr rcx, 0x3c
    rcx = t35;

    // 0x181151d3b: mov r8, r11
    r8 = v6267;

    // 0x181151d3e: shr r8, 0x20
    r8 = t36;

    // 0x181151d42: shr r8, cl
    r8 = t37;

    // 0x181151d45: xor r8, r11
    r8 = t38;

    // 0x181151d48: imul r8, r10
    r8 = t39;

    // 0x181151d4c: xor r8, rdi
    r8 = t40;

    // 0x181151d59: mov r11, r12
    r11 = v6128;

    // 0x181151d5c: xor r11, r10
    r11 = t41;

    // 0x181151d5f: imul r11, r10
    r11 = t42;

    // 0x181151d63: mov rcx, r11
    rcx = v6325;

    // 0x181151d66: shr rcx, 0x3c
    rcx = t43;

    // 0x181151d6a: mov rbx, r11
    rbx = v6325;

    // 0x181151d6d: shr rbx, 0x20
    rbx = t44;

    // 0x181151d71: shr rbx, cl
    rbx = t45;

    // 0x181151d7e: xor rcx, r8
    rcx = t46;

    // 0x181151d81: or rcx, rdx
    rcx = t47;

    // 0x181151d84: xor rbx, r11
    rbx = t48;

    // 0x181151d87: imul rbx, r10
    rbx = t49;

    // 0x181151d8b: xor rbx, rdi
    rbx = t50;

    // 0x181151d98: xor rdx, rbx
    rdx = t51;

    // 0x181151d9b: mov r8, qword ptr [rbp - 0x18]
    r8 = v4376;

    // 0x181151d9f: mov rbx, r14
    rbx = v5805;

    // 0x181151db0: or rdx, rcx
    rdx = t52;

    // 0x181151db3: sete r8b
    r8 = t53;

    // 0x181151db7: mov r10, r8
    r10 = v6437;

    // 0x181151dc4: mov r8, r12
    r8 = v6128;

    // 0x181151dc7: xor r8, rdx
    r8 = t54;

    // 0x181151dca: imul r8, rdx
    r8 = t55;

    // 0x181151dce: mov rcx, r8
    rcx = v6452;

    // 0x181151dd1: shr rcx, 0x3c
    rcx = t56;

    // 0x181151dd5: mov r11, r8
    r11 = v6452;

    // 0x181151dd8: shr r11, 0x20
    r11 = t57;

    // 0x181151ddc: shr r11, cl
    r11 = t58;

    // 0x181151de2: mov r13, r10
    r13 = v6481;

    // 0x181151de9: xor r11, r8
    r11 = t59;

    // 0x181151dec: imul r11, rdx
    r11 = t60;

    // 0x181151df0: xor r11, rdi
    r11 = t61;

    // 0x181151df7: mov rdi, r11
    rdi = v6512;

    // 0x181151dfa: sub rdi, rax
    rdi = t62;

    // 0x181151dfd: sub rdi, rsi
    rdi = v6532;

    // 0x181151e00: sub rdi, r9
    rdi = v6540;

    // 0x181151e0d: mov rbx, r12
    rbx = v6128;

    // 0x181151e10: xor rbx, r10
    rbx = t63;

    // 0x181151e13: imul rbx, r10
    rbx = t64;

    // 0x181151e17: mov rcx, rbx
    rcx = v6567;

    // 0x181151e1a: shr rcx, 0x3c
    rcx = t65;

    // 0x181151e1e: mov rdx, rbx
    rdx = v6567;

    // 0x181151e21: shr rdx, 0x20
    rdx = t66;

    // 0x181151e25: shr rdx, cl
    rdx = t67;

    // 0x181151e32: add r8, rdi
    r8 = t68;

    // 0x181151e35: xor rdx, rbx
    rdx = t69;

    // 0x181151e38: imul rdx, r10
    rdx = t70;

    // 0x181151e46: mov r10, r12
    r10 = v6128;

    // 0x181151e49: xor r10, rdi
    r10 = t71;

    // 0x181151e4c: imul r10, rdi
    r10 = t72;

    // 0x181151e50: mov rcx, r10
    rcx = v6628;

    // 0x181151e53: shr rcx, 0x3c
    rcx = t73;

    // 0x181151e57: mov rbx, r10
    rbx = v6628;

    // 0x181151e5a: shr rbx, 0x20
    rbx = t74;

    // 0x181151e5e: shr rbx, cl
    rbx = t75;

    // 0x181151e61: xor rbx, r10
    rbx = t76;

    // 0x181151e64: imul rbx, rdi
    rbx = t77;

    // 0x181151e68: xor rdx, rbx
    rdx = t78;

    // 0x181151e75: mov r10, r12
    r10 = v6128;

    // 0x181151e78: xor r10, rdi
    r10 = t79;

    // 0x181151e7b: imul r10, rdi
    r10 = t80;

    // 0x181151e7f: mov rcx, r10
    rcx = v6686;

    // 0x181151e82: shr rcx, 0x3c
    rcx = t81;

    // 0x181151e86: mov r14, r10
    r14 = v6686;

    // 0x181151e89: shr r14, 0x20
    r14 = t82;

    // 0x181151e8d: shr r14, cl
    r14 = t83;

    // 0x181151e9a: xor rcx, rdx
    rcx = t84;

    // 0x181151e9d: xor r14, r10
    r14 = t85;

    // 0x181151ea0: imul r14, rdi
    r14 = t86;

    // 0x181151ea4: xor r14, rbx
    r14 = t87;

    // 0x181151eb1: xor rdi, r14
    rdi = t88;

    // 0x181151eb4: or rdi, rcx
    rdi = t89;

    // 0x181151ec1: mov r10, r12
    r10 = v6128;

    // 0x181151ec4: xor r10, rdx
    r10 = t90;

    // 0x181151ec7: imul r10, rdx
    r10 = t91;

    // 0x181151ecb: mov rcx, r10
    rcx = v6769;

    // 0x181151ece: shr rcx, 0x3c
    rcx = t92;

    // 0x181151ed2: mov r14, r10
    r14 = v6769;

    // 0x181151ed5: shr r14, 0x20
    r14 = t93;

    // 0x181151ed9: shr r14, cl
    r14 = t94;

    // 0x181151edc: xor r14, r10
    r14 = t95;

    // 0x181151edf: imul r14, rdx
    r14 = t96;

    // 0x181151ee3: xor r14, rbx
    r14 = t97;

    // 0x181151ef0: xor rcx, r14
    rcx = t98;

    // 0x181151ef7: mov r11, qword ptr [rbp - 0x38]
    r11 = v3307;

    // 0x181151f05: lea r15, [rdx + rax]
    r15 = v5997;

    // 0x181151f09: add r15, r8
    r15 = v6842;

    // 0x181151f1e: or rcx, rdi
    rcx = t99;

    // 0x181151f21: sete r10b
    r10 = t100;

    // 0x181151f25: mov rdi, r10
    rdi = v6891;

    // 0x181151f32: mov r14, r12
    r14 = v6128;

    // 0x181151f35: xor r14, r10
    r14 = t101;

    // 0x181151f38: imul r14, r10
    r14 = t102;

    // 0x181151f3c: mov rcx, r14
    rcx = v6906;

    // 0x181151f3f: shr rcx, 0x3c
    rcx = t103;

    // 0x181151f43: mov r13, r14
    r13 = v6906;

    // 0x181151f46: shr r13, 0x20
    r13 = t104;

    // 0x181151f4a: shr r13, cl
    r13 = t105;

    // 0x181151f50: xor r13, r14
    r13 = t106;

    // 0x181151f53: imul r13, r10
    r13 = t107;

    // 0x181151f57: xor r13, rbx
    r13 = t108;

    // 0x181151f5e: mov rcx, r13
    rcx = v6953;

    // 0x181151f61: sub rcx, rax
    rcx = t109;

    // 0x181151f64: sub rcx, rsi
    rcx = v6973;

    // 0x181151f67: sub rcx, r9
    rcx = v6981;

    // 0x181151f6a: sub rcx, r8
    rcx = v6989;

    // 0x181151f6d: sub rcx, r15
    rcx = v6997;

    // 0x181151f7a: add rsi, rcx
    rsi = t110;

    // 0x181151f84: add rax, rdx
    rax = v7023;

    // 0x181151f87: add rax, r8
    rax = v7031;

    // 0x181151f8a: add rax, r15
    rax = v7039;

    // 0x181151f9e: mov rbx, rdi
    rbx = v6935;

    // 0x181151fa5: add rcx, rsi
    rcx = v7057;

    // 0x181151fa8: mov r9, rcx
    r9 = v7082;

    // 0x181151fbc: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4784;

    // 0x181151fc0: mov rdx, rdi
    rdx = v7105;

    // 0x181151fc3: xor rdx, rax
    rdx = v7103;

    // 0x181151fca: mov rcx, rdx
    rcx = v7116;

    // 0x181151fd1: mov rsi, rdx
    rsi = v7116;

    // 0x181151fe8: mov rdx, rdi
    rdx = v7105;

    // 0x181151feb: xor rdx, r10
    rdx = v7152;

    // 0x181151ff2: mov rcx, rdx
    rcx = v7163;

    // 0x181151ff9: mov r8, rdx
    r8 = v7163;

    // 0x18115202b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3374;

    // 0x18115202f: mov rax, rsi
    rax = v7233;

    // 0x181152046: mov rdx, rsi
    rdx = v7233;

    // 0x181152062: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4916;

    // 0x181152066: or rcx, qword ptr [rbp - 0x68]
    rcx = v5131;

    // 0x18115206e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2673;

    // 0x181152078: mov rax, qword ptr [rbp - 0x88]
    rax = v3322;

    // 0x18115207f: sub rax, r14
    rax = t111;

    // 0x181152082: mov r15, qword ptr [rbp - 0x28]
    r15 = v6481;

    // 0x181152086: or rbx, r15
    rbx = v7355;

    // 0x181152090: or rbx, qword ptr [rbp - 8]
    rbx = v6860;

    // 0x181152098: or rbx, qword ptr [rbp - 0x30]
    rbx = v6076;

    // 0x18115209c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5029;

    // 0x1811520a3: or rbx, rdi
    rbx = v7400;

    // 0x1811520a6: or rbx, rcx
    rbx = v7314;

    // 0x1811520a9: or rbx, qword ptr [rbp - 0x18]
    rbx = v6401;

    // 0x1811520b1: add rax, r14
    rax = v7305;

    // 0x1811520b8: mov rax, qword ptr [rbp - 0x98]
    rax = v3400;

    // 0x1811520bf: mov rcx, rax
    rcx = v7446;

    // 0x1811520c2: and rcx, r12
    rcx = t112;

    // 0x1811520c5: add rcx, rcx
    rcx = t113;

    // 0x1811520c8: lea rsi, [rax + r12]
    rsi = t114;

    // 0x1811520cc: mov rdx, r12
    rdx = v6128;

    // 0x1811520cf: mov r9, rsi
    r9 = v7465;

    // 0x1811520d2: sub rsi, rcx
    rsi = t115;

    // 0x1811520d5: mov r10, rax
    r10 = v7446;

    // 0x1811520dc: mov rcx, r12
    rcx = v6128;

    // 0x1811520df: shr rcx, 0x25
    rcx = t116;

    // 0x1811520e3: and r10d, ecx
    r10 = t117;

    // 0x1811520e6: mov r13, rax
    r13 = v7446;

    // 0x1811520f6: and r9, r12
    r9 = t118;

    // 0x1811520fd: mov rcx, rdx
    rcx = v7467;

    // 0x181152100: shr rcx, 0x26
    rcx = t119;

    // 0x181152107: adc ecx, eax
    rcx = t120;

    // 0x181152109: and rsi, r12
    rsi = t121;

    // 0x18115210f: sbb ecx, r10d
    rcx = t122;

    // 0x181152112: shl rcx, 0x26
    rcx = t123;

    // 0x181152116: or rcx, rsi
    rcx = t124;

    // 0x181152119: mov rax, qword ptr [rbp - 0x108]
    rax = v3335;

    // 0x181152120: sub rax, rcx
    rax = t125;

    // 0x181152127: add rax, rcx
    rax = v7587;

    // 0x18115212a: mov r12, r11
    r12 = v7332;

    // 0x181152131: mov r9, rdi
    r9 = v7400;

    // 0x181152134: mov r11, qword ptr [rbp - 0x30]
    r11 = v6076;

    // 0x181152138: or r9, r11
    r9 = v7631;

    // 0x18115213b: or r9, qword ptr [rbp - 0x20]
    r9 = v7314;

    // 0x181152149: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3348;

    // 0x181152150: imul rax, rsi
    rax = t126;

    // 0x181152154: mov r13, qword ptr [rbp - 0x58]
    r13 = v3695;

    // 0x181152158: sub rsi, r13
    rsi = v7649;

    // 0x18115215b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6401;

    // 0x18115215f: or r9, rdi
    r9 = v7665;

    // 0x181152166: sub rax, r13
    rax = v7651;

    // 0x181152169: sub rax, r9
    rax = v7678;

    // 0x18115216c: sub rsi, r9
    rsi = v7657;

    // 0x18115216f: add r9, r13
    r9 = v7655;

    // 0x181152176: add r9, rax
    r9 = v7710;

    // 0x181152179: sub rsi, rax
    rsi = v7694;

    // 0x18115217c: mov rax, qword ptr [rbp - 0x10]
    rax = v6935;

    // 0x181152180: mov r10, qword ptr [rbp - 8]
    r10 = v6860;

    // 0x181152184: or rax, r10
    rax = v7732;

    // 0x18115218f: add rsi, r9
    rsi = v7714;

    // 0x181152192: mov r15, r12
    r15 = v7616;

    // 0x18115219d: sub rcx, rdx
    rcx = t127;

    // 0x1811521a0: mov r12, qword ptr [rbp - 0x90]
    r12 = v5155;

    // 0x1811521a7: or r12, qword ptr [rbp - 0xa0]
    r12 = v7785;

    // 0x1811521ae: imul rcx, r12
    rcx = v7777;

    // 0x1811521bc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3374;

    // 0x1811521c4: sub rax, rdx
    rax = t128;

    // 0x1811521c7: sub rax, rcx
    rax = t129;

    // 0x1811521d4: add r9, rax
    r9 = t130;

    // 0x1811521db: mov r13, r11
    r13 = v7631;

    // 0x1811521de: add r9, rcx
    r9 = v7794;

    // 0x1811521e1: add rdx, r9
    rdx = t131;

    // 0x1811521e4: mov rcx, rdi
    rcx = v7665;

    // 0x1811521e7: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7375;

    // 0x1811521eb: or rcx, rdi
    rcx = v7856;

    // 0x1811521ee: neg r9
    r9 = t132;

    // 0x1811521f5: add r9, rdx
    r9 = v7846;

    // 0x1811521ff: mov r11, r15
    r11 = v7764;

    // 0x181152202: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4359;

    // 0x181152209: or r9, qword ptr [rbp - 0xf8]
    r9 = v4255;

    // 0x181152210: mov rax, qword ptr [rbp - 0x118]
    rax = v2829;

    // 0x181152217: or rax, r10
    rax = v7907;

    // 0x18115221a: or rax, qword ptr [rbp - 0x88]
    rax = v7909;

    // 0x181152221: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4157;

    // 0x181152228: or rdx, rax
    rdx = v7916;

    // 0x18115222b: mov r15, rax
    r15 = v7916;

    // 0x18115222e: or rdx, r9
    rdx = v7925;

    // 0x18115223b: imul rax, rdx
    rax = v7941;

    // 0x18115224c: mov r10, rsi
    r10 = v7800;

    // 0x18115224f: imul r9, rsi
    r9 = v7800;

    // 0x181152274: mov rax, rdx
    rax = v7985;

    // 0x18115229c: mov rax, qword ptr [rbp - 0x120]
    rax = v3387;

    // 0x1811522a3: sub rax, rdx
    rax = t133;

    // 0x1811522aa: add rax, rdx
    rax = v8043;

    // 0x1811522ee: mov rax, qword ptr [rbp - 0x50]
    rax = v2796;

    // 0x18115230a: or rax, r15
    rax = v7932;

    // 0x18115231a: mov r15, qword ptr [rbp - 0x18]
    r15 = v6401;

    // 0x18115231e: or rax, r15
    rax = v8144;

    // 0x181152321: imul r8, rax
    r8 = v8105;

    // 0x181152328: mov r8, r11
    r8 = v7896;

    // 0x181152332: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3413;

    // 0x181152339: sub r14, rbx
    r14 = t134;

    // 0x18115233c: imul r14, r12
    r14 = v8197;

    // 0x181152340: sub r10, rbx
    r10 = t135;

    // 0x181152343: sub r10, r14
    r10 = t136;

    // 0x181152350: add rdx, r10
    rdx = t137;

    // 0x181152353: mov r11, r13
    r11 = v7836;

    // 0x18115235a: add rdx, r14
    rdx = v8205;

    // 0x18115235d: add rbx, rdx
    rbx = t138;

    // 0x181152360: neg rdx
    rdx = t139;

    // 0x181152367: add rdx, rbx
    rdx = v8249;

    // 0x181152371: mov r13, r8
    r13 = v8182;

    // 0x18115237e: mov r8, qword ptr [rbp - 0x128]
    r8 = v3681;

    // 0x181152397: mov r8, qword ptr [rbp - 0x130]
    r8 = v3426;

    // 0x18115239e: sub rcx, r8
    rcx = t140;

    // 0x1811523a5: mov r14, r11
    r14 = v8235;

    // 0x1811523a8: sub rdx, r8
    rdx = t140;

    // 0x1811523ab: sub rdx, rcx
    rdx = v8320;

    // 0x1811523b2: add rdx, rcx
    rdx = v8314;

    // 0x1811523b5: add r8, rdx
    r8 = v8304;

    // 0x1811523bf: add rdx, r8
    rdx = v8348;

    // 0x1811523d3: mov r8, qword ptr [rbp - 0x48]
    r8 = v5414;

    // 0x1811523d7: imul rcx, r8
    rcx = v8387;

    // 0x1811523db: mov r11, qword ptr [rbp - 0x58]
    r11 = v3695;

    // 0x1811523df: lea rdx, [rcx + r11]
    rdx = v8391;

    // 0x1811523e3: imul rdx, r12
    rdx = v8397;

    // 0x1811523fe: imul r8, r9
    r8 = v8413;

    // 0x181152402: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4523;

    // 0x181152410: add rsi, rcx
    rsi = v8405;

    // 0x18115241d: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2937;

    // 0x181152428: add r10, rcx
    r10 = v8425;

    // 0x181152439: add r9, rcx
    r9 = v8425;

    // 0x18115243c: add rdi, rcx
    rdi = v8425;

    // 0x18115243f: add rcx, rbx
    rcx = v8443;

    // 0x181152445: mov rbx, r14
    rbx = v8318;

    // 0x18115244c: sub r10, rsi
    r10 = v8449;

    // 0x18115244f: sub r9, rsi
    r9 = v8463;

    // 0x181152452: sub rdi, rsi
    rdi = v8471;

    // 0x181152455: sub rcx, rsi
    rcx = v8479;

    // 0x181152458: add rdx, rsi
    rdx = v8497;

    // 0x18115245f: sub r9, r10
    r9 = v8509;

    // 0x181152462: mov rsi, rdi
    rsi = v8517;

    // 0x181152465: sub rsi, r10
    rsi = v8553;

    // 0x181152468: sub rcx, r10
    rcx = v8525;

    // 0x18115246b: add rdx, r10
    rdx = v8541;

    // 0x18115246e: mov r10, qword ptr [rbp - 0x28]
    r10 = v6481;

    // 0x181152476: sub rsi, r9
    rsi = v8555;

    // 0x181152479: sub rcx, r9
    rcx = v8563;

    // 0x18115247c: add rdx, r9
    rdx = v8581;

    // 0x18115247f: mov rdi, qword ptr [rbp - 8]
    rdi = v6860;

    // 0x181152487: sub rcx, rsi
    rcx = v8593;

    // 0x18115248a: add rdx, rsi
    rdx = v8611;

    // 0x18115248d: mov r14, qword ptr [rbp - 0x10]
    r14 = v6935;

    // 0x181152495: add rdx, rcx
    rdx = v8633;

    // 0x18115249f: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3439;

    // 0x1811524a6: sub rcx, r11
    rcx = v8656;

    // 0x1811524a9: imul rcx, rax
    rcx = v8658;

    // 0x1811524ad: add rcx, r11
    rcx = v8666;

    // 0x1811524c5: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3208;

    // 0x1811524da: sub rax, rcx
    rax = v8705;

    // 0x1811524e1: mov r11, rbx
    r11 = v8495;

    // 0x1811524e4: add rax, rcx
    rax = v8701;

    // 0x1811524e7: mov rdx, rax
    rdx = v8721;

    // 0x1811524ed: mov rsi, rdx
    rsi = v8731;

    // 0x1811524f0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3309;

    // 0x181152511: add rsi, qword ptr [rbp - 0x70]
    rsi = t141;

    // 0x181152519: sub rdx, rcx
    rdx = v8731;

    // 0x18115251c: add rsi, rdx
    rsi = v8763;

    // 0x181152523: sub rdx, rsi
    rdx = v8775;

    // 0x18115252a: add rdx, qword ptr [rbp - 0x38]
    rdx = v6953;

    // 0x18115252e: sub rdx, rdi
    rdx = v8807;

    // 0x181152531: mov rbx, rdi
    rbx = v8803;

    // 0x18115253e: add rdi, rdx
    rdi = t142;

    // 0x181152545: add rax, r9
    rax = v8741;

    // 0x181152548: add rax, rcx
    rax = v8839;

    // 0x18115254b: add rax, rsi
    rax = v8847;

    // 0x18115254e: add rax, rbx
    rax = v8855;

    // 0x18115255e: add rcx, rdi
    rcx = v8873;

    // 0x1811525ba: add rax, rcx
    rax = v8961;

    // 0x1811525bd: imul rax, qword ptr [rbp - 0x90]
    rax = v8963;

    // 0x1811525d9: sub rcx, rdx
    rcx = v8975;

    // 0x1811525ed: sub rcx, rsi
    rcx = v8997;

    // 0x181152601: sub rcx, rdi
    rcx = v9019;

    // 0x181152610: add rax, rdx
    rax = v9053;

    // 0x181152613: add rax, rsi
    rax = v9061;

    // 0x181152616: add rax, rdi
    rax = v9069;

    // 0x181152619: add rax, rcx
    rax = v9077;

    // 0x181152630: mov r12, r13
    r12 = v8288;

    // 0x18115263a: pop rbp
    rbp = v2057;

    // 0x1804099ab: mov rsp, r12
    rsp = v9111;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7427;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7608;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7756;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7877;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8064;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8174;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8269;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8368;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8637;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8670;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18000e5ca: mov r13, r9
    r13 = v9167;

    // 0x18000e5cd: mov rsi, r8
    rsi = v9145;

    // 0x18000e5d0: mov r14, rdx
    r14 = v9155;

    // 0x18000e5d3: mov rdi, rcx
    rdi = v9153;

    // 0x18000e5e0: mov rdx, rcx
    rdx = v9153;

    // 0x18000e5e3: imul rdx, rax
    rdx = t143;

    // 0x18000e5e7: mov r12, rdx
    r12 = v9333;

    // 0x18000e5ea: shr r12, 0x20
    r12 = t144;

    // 0x18000e5ee: mov rcx, rdx
    rcx = v9333;

    // 0x18000e5f1: shr rcx, 0x3c
    rcx = t145;

    // 0x18000e5f5: shr r12, cl
    r12 = t146;

    // 0x18000e5f8: xor r12, rdx
    r12 = t147;

    // 0x18000e5fb: imul r12, rax
    r12 = t148;

    // 0x18000e5ff: xor r12, rdi
    r12 = t149;

    // 0x18000e60e: sub r14, rax
    r14 = v9325;

    // 0x18000e611: sub rbx, rax
    rbx = v9382;

    // 0x18000e61e: imul rdx, r12
    rdx = t150;

    // 0x18000e62c: xor rcx, rdx
    rcx = t151;

    // 0x18000e62f: add rbx, rcx
    rbx = v9419;

    // 0x18000e636: sub rdx, rax
    rdx = v9434;

    // 0x18000e639: mov r15, rdx
    r15 = v9436;

    // 0x18000e649: imul rax, r12
    rax = t152;

    // 0x18000e657: xor rcx, rax
    rcx = t153;

    // 0x18000e65a: mov rax, rcx
    rax = v9461;

    // 0x18000e65d: xor rax, r15
    rax = v9468;

    // 0x18000e660: add r15, rdx
    r15 = v9436;

    // 0x18000e666: cmovbe r15, rbx
    r15 = t154;

    // 0x18000e66d: cmova r15, rcx
    r15 = t155;

    // 0x18000e67b: imul rax, r12
    rax = t156;

    // 0x18000e689: xor rcx, rdi
    rcx = t157;

    // 0x18000e68c: xor rcx, rax
    rcx = t158;

    // 0x18000e699: imul rax, r12
    rax = t159;

    // 0x18000e6a4: sub r8, rax
    r8 = t160;

    // 0x18000e6a7: mov rdx, r15
    rdx = v9503;

    // 0x18000e6aa: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t161;
    *(uint8_t*)0x7fff001fee4e = t162;
    *(uint8_t*)0x7fff001fee4d = t163;
    *(uint8_t*)0x7fff001fee4c = t164;
    *(uint8_t*)0x7fff001fee4b = t165;
    *(uint8_t*)0x7fff001fee4a = t166;
    *(uint8_t*)0x7fff001fee49 = t167;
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
    *(uint8_t*)0x7fff001fee7f = t168;
    *(uint8_t*)0x7fff001fee7e = t169;
    *(uint8_t*)0x7fff001fee7d = t170;
    *(uint8_t*)0x7fff001fee7c = t171;
    *(uint8_t*)0x7fff001fee7b = t172;
    *(uint8_t*)0x7fff001fee7a = t173;
    *(uint8_t*)0x7fff001fee79 = t174;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001feebf = t182;
    *(uint8_t*)0x7fff001feebe = t183;
    *(uint8_t*)0x7fff001feebd = t184;
    *(uint8_t*)0x7fff001feebc = t185;
    *(uint8_t*)0x7fff001feebb = t186;
    *(uint8_t*)0x7fff001feeba = t187;
    *(uint8_t*)0x7fff001feeb9 = t188;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t189;
    *(uint8_t*)0x7fff001feec6 = t190;
    *(uint8_t*)0x7fff001feec5 = t191;
    *(uint8_t*)0x7fff001feec4 = t192;
    *(uint8_t*)0x7fff001feec3 = t193;
    *(uint8_t*)0x7fff001feec2 = t194;
    *(uint8_t*)0x7fff001feec1 = t195;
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
    *(uint8_t*)0x7fff001feee7 = t196;
    *(uint8_t*)0x7fff001feee6 = t197;
    *(uint8_t*)0x7fff001feee5 = t198;
    *(uint8_t*)0x7fff001feee4 = t199;
    *(uint8_t*)0x7fff001feee3 = t200;
    *(uint8_t*)0x7fff001feee2 = t201;
    *(uint8_t*)0x7fff001feee1 = t202;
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
    *(uint8_t*)0x7fff001feeff = t203;
    *(uint8_t*)0x7fff001feefe = t204;
    *(uint8_t*)0x7fff001feefd = t205;
    *(uint8_t*)0x7fff001feefc = t206;
    *(uint8_t*)0x7fff001feefb = t207;
    *(uint8_t*)0x7fff001feefa = t208;
    *(uint8_t*)0x7fff001feef9 = t209;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t210;
    *(uint8_t*)0x7fff001fef0e = t211;
    *(uint8_t*)0x7fff001fef0d = t212;
    *(uint8_t*)0x7fff001fef0c = t213;
    *(uint8_t*)0x7fff001fef0b = t214;
    *(uint8_t*)0x7fff001fef0a = t215;
    *(uint8_t*)0x7fff001fef09 = t216;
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
    *(uint8_t*)0x7fff001fef37 = t217;
    *(uint8_t*)0x7fff001fef36 = t218;
    *(uint8_t*)0x7fff001fef35 = t219;
    *(uint8_t*)0x7fff001fef34 = t220;
    *(uint8_t*)0x7fff001fef33 = t221;
    *(uint8_t*)0x7fff001fef32 = t222;
    *(uint8_t*)0x7fff001fef31 = t223;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t224;
    *(uint8_t*)0x7fff001fef66 = t225;
    *(uint8_t*)0x7fff001fef65 = t226;
    *(uint8_t*)0x7fff001fef64 = t227;
    *(uint8_t*)0x7fff001fef63 = t228;
    *(uint8_t*)0x7fff001fef62 = t229;
    *(uint8_t*)0x7fff001fef61 = t230;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t231;
    *(uint8_t*)0x7fff001fef7e = t232;
    *(uint8_t*)0x7fff001fef7d = t233;
    *(uint8_t*)0x7fff001fef7c = t234;
    *(uint8_t*)0x7fff001fef7b = t235;
    *(uint8_t*)0x7fff001fef7a = t236;
    *(uint8_t*)0x7fff001fef79 = t237;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t238;
    *(uint8_t*)0x7fff001fefbe = t239;
    *(uint8_t*)0x7fff001fefbd = t240;
    *(uint8_t*)0x7fff001fefbc = t241;
    *(uint8_t*)0x7fff001fefbb = t242;
    *(uint8_t*)0x7fff001fefba = t243;
    *(uint8_t*)0x7fff001fefb9 = t244;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cd611: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181402e77: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181402e88: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181151226: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181151262: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe7e7d13f180bc687;

    // 0x18115126c: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2829;

    // 0x18115127f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe7e7d13f180bc688;

    // 0x181151289: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2861;

    // 0x181151312: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2937;

    // 0x18115134a: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2993;

    // 0x18115139d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6318259a2b69bd97;

    // 0x1811513b6: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3208;

    // 0x1811513f3: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v3271;

    // 0x181151407: cmp r13, r8
    *(bytes<0>*)<sym> = 0xbd5bd4fbf43b2f54;

    // 0x181151412: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x11;
    *(uint8_t*)0x7fff001fed6e = 0x23;
    *(uint8_t*)0x7fff001fed6d = 0x38;
    *(uint8_t*)0x7fff001fed6c = 0x99;
    *(uint8_t*)0x7fff001fed6b = 0xab;
    *(uint8_t*)0x7fff001fed6a = 0x59;
    *(uint8_t*)0x7fff001fed69 = 0xda;
    *(uint64_t*)0x7fff001fed68 = v3309;

    // 0x18115141e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t245;
    *(uint8_t*)0x7fff001fedae = t246;
    *(uint8_t*)0x7fff001fedad = t247;
    *(uint8_t*)0x7fff001fedac = t248;
    *(uint8_t*)0x7fff001fedab = t249;
    *(uint8_t*)0x7fff001fedaa = t250;
    *(uint8_t*)0x7fff001feda9 = t251;
    *(uint64_t*)0x7fff001feda8 = v3322;

    // 0x18115142a: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t252;
    *(uint8_t*)0x7fff001fed2e = t253;
    *(uint8_t*)0x7fff001fed2d = t254;
    *(uint8_t*)0x7fff001fed2c = t255;
    *(uint8_t*)0x7fff001fed2b = t256;
    *(uint8_t*)0x7fff001fed2a = t257;
    *(uint8_t*)0x7fff001fed29 = t258;
    *(uint64_t*)0x7fff001fed28 = v3335;

    // 0x181151439: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t259;
    *(uint8_t*)0x7fff001fed26 = t260;
    *(uint8_t*)0x7fff001fed25 = t261;
    *(uint8_t*)0x7fff001fed24 = t262;
    *(uint8_t*)0x7fff001fed23 = t263;
    *(uint8_t*)0x7fff001fed22 = t264;
    *(uint8_t*)0x7fff001fed21 = t265;
    *(uint64_t*)0x7fff001fed20 = v3348;

    // 0x181151448: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t266;
    *(uint8_t*)0x7fff001fed8e = t267;
    *(uint8_t*)0x7fff001fed8d = t268;
    *(uint8_t*)0x7fff001fed8c = t269;
    *(uint8_t*)0x7fff001fed8b = t270;
    *(uint8_t*)0x7fff001fed8a = t271;
    *(uint8_t*)0x7fff001fed89 = t272;
    *(uint64_t*)0x7fff001fed88 = v3361;

    // 0x181151457: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3374;

    // 0x181151463: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t273;
    *(uint8_t*)0x7fff001fed16 = t274;
    *(uint8_t*)0x7fff001fed15 = t275;
    *(uint8_t*)0x7fff001fed14 = t276;
    *(uint8_t*)0x7fff001fed13 = t277;
    *(uint8_t*)0x7fff001fed12 = t278;
    *(uint8_t*)0x7fff001fed11 = t279;
    *(uint64_t*)0x7fff001fed10 = v3387;

    // 0x181151472: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3400;

    // 0x181151481: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t280;
    *(uint8_t*)0x7fff001fed7e = t281;
    *(uint8_t*)0x7fff001fed7d = t282;
    *(uint8_t*)0x7fff001fed7c = t283;
    *(uint8_t*)0x7fff001fed7b = t284;
    *(uint8_t*)0x7fff001fed7a = t285;
    *(uint8_t*)0x7fff001fed79 = t286;
    *(uint64_t*)0x7fff001fed78 = v3413;

    // 0x181151490: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t287;
    *(uint8_t*)0x7fff001fed06 = t288;
    *(uint8_t*)0x7fff001fed05 = t289;
    *(uint8_t*)0x7fff001fed04 = t290;
    *(uint8_t*)0x7fff001fed03 = t291;
    *(uint8_t*)0x7fff001fed02 = t292;
    *(uint8_t*)0x7fff001fed01 = t293;
    *(uint64_t*)0x7fff001fed00 = v3426;

    // 0x18115149f: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t294;
    *(uint8_t*)0x7fff001fecfe = t295;
    *(uint8_t*)0x7fff001fecfd = t296;
    *(uint8_t*)0x7fff001fecfc = t297;
    *(uint8_t*)0x7fff001fecfb = t298;
    *(uint8_t*)0x7fff001fecfa = t299;
    *(uint8_t*)0x7fff001fecf9 = t300;
    *(uint64_t*)0x7fff001fecf8 = v3439;

    // 0x1811514a6: mov byte ptr [rdx + rax], r14b
    *(uint8_t*)0x0 = 0x1;

    // 0x1811514b3: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3307;

    // 0x181151539: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x6d;
    *(uint8_t*)0x7fff001fede6 = 0xba;
    *(uint8_t*)0x7fff001fede5 = 0x25;
    *(uint8_t*)0x7fff001fede4 = 0x93;
    *(uint8_t*)0x7fff001fede3 = 0xa3;
    *(uint8_t*)0x7fff001fede2 = 0x4c;
    *(uint8_t*)0x7fff001fede1 = 0x78;
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x181151547: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3622;

    // 0x18115154e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3635;

    // 0x181151597: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3681;

    // 0x1811515a5: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3695;

    // 0x1811515af: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811515b8: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811515cb: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1811515ed: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181151604: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181151614: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811516b1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4157;

    // 0x1811516e7: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4119;

    // 0x1811516fe: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4255;

    // 0x18115174a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181151751: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4359;

    // 0x181151765: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4376;

    // 0x18115183d: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4625;

    // 0x181151845: sub qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3622;

    // 0x181151859: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4523;

    // 0x18115187d: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4728;

    // 0x181151885: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181151903: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4916;

    // 0x181151914: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4784;

    // 0x181151941: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff05f = t301;
    *(uint8_t*)0x7fff001ff05e = t302;
    *(uint8_t*)0x7fff001ff05d = t303;
    *(uint8_t*)0x7fff001ff05c = t304;
    *(uint8_t*)0x7fff001ff05b = t305;
    *(uint8_t*)0x7fff001ff05a = t306;
    *(uint8_t*)0x7fff001ff059 = t307;
    *(uint64_t*)0x7fff001ff058 = v4982;

    // 0x181151961: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5029;

    // 0x1811519a8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811519af: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5131;

    // 0x181151a15: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5155;

    // 0x181151a64: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5346;

    // 0x181151a6c: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5365;

    // 0x181151a81: cmp rax, rsi
    *(bytes<0>*)<sym> = v5384;

    // 0x181151a8e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5414;

    // 0x181151ae3: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181151aff: mov qword ptr [r12 + rdx], rbx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x60;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x4;
    *(uint64_t*)0x7fff001ff060 = v5555;

    // 0x181151b03: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x3f9423;

    // 0x181151b41: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181151b52: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181151b5e: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x101506;

    // 0x181151bac: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5811;

    // 0x181151c0d: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x6;
    *(uint8_t*)0x7fff001fedbe = 0x72;
    *(uint8_t*)0x7fff001fedbd = 0x8a;
    *(uint8_t*)0x7fff001fedbc = 0x53;
    *(uint8_t*)0x7fff001fedbb = 0xa1;
    *(uint8_t*)0x7fff001fedba = 0xb3;
    *(uint8_t*)0x7fff001fedb9 = 0x92;
    *(uint64_t*)0x7fff001fedb8 = v5925;

    // 0x181151c78: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x56;
    *(uint8_t*)0x7fff001fedb6 = 0xa5;
    *(uint8_t*)0x7fff001fedb5 = 0xe;
    *(uint8_t*)0x7fff001fedb4 = 0x3a;
    *(uint8_t*)0x7fff001fedb3 = 0xba;
    *(uint8_t*)0x7fff001fedb2 = 0x2a;
    *(uint8_t*)0x7fff001fedb1 = 0xb3;
    *(uint64_t*)0x7fff001fedb0 = v6054;

    // 0x181151c86: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6076;

    // 0x181151da5: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6401;

    // 0x181151de5: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6481;

    // 0x181151df3: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t308;
    *(uint8_t*)0x7fff001fedc6 = t309;
    *(uint8_t*)0x7fff001fedc5 = t310;
    *(uint8_t*)0x7fff001fedc4 = t311;
    *(uint8_t*)0x7fff001fedc3 = t312;
    *(uint8_t*)0x7fff001fedc2 = t313;
    *(uint8_t*)0x7fff001fedc1 = t314;
    *(uint64_t*)0x7fff001fedc0 = v6512;

    // 0x181151f13: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6860;

    // 0x181151f5a: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t315;
    *(uint8_t*)0x7fff001fedfe = t316;
    *(uint8_t*)0x7fff001fedfd = t317;
    *(uint8_t*)0x7fff001fedfc = t318;
    *(uint8_t*)0x7fff001fedfb = t319;
    *(uint8_t*)0x7fff001fedfa = t320;
    *(uint8_t*)0x7fff001fedf9 = t321;
    *(uint64_t*)0x7fff001fedf8 = v6953;

    // 0x181151fa1: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6935;

    // 0x181151fab: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x41;
    *(uint8_t*)0x7fff001fed5e = 0x5;
    *(uint8_t*)0x7fff001fed5d = 0x72;
    *(uint8_t*)0x7fff001fed5c = 0x82;
    *(uint8_t*)0x7fff001fed5b = 0x6a;
    *(uint8_t*)0x7fff001fed5a = 0xaf;
    *(uint8_t*)0x7fff001fed59 = 0x93;
    *(uint64_t*)0x7fff001fed58 = v7082;

    // 0x18115204d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x1;
    *(uint64_t*)0x7fff001fedf0 = v7257;

    // 0x181152055: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x30;

    // 0x18115206a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7314;

    // 0x181152075: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = 0x41;
    *(uint8_t*)0x7fff001fee46 = 0x5;
    *(uint8_t*)0x7fff001fee45 = 0x72;
    *(uint8_t*)0x7fff001fee44 = 0x82;
    *(uint8_t*)0x7fff001fee43 = 0x6a;
    *(uint8_t*)0x7fff001fee42 = 0xaf;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v7090;

    // 0x181152089: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7357;

    // 0x181152094: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7375;

    // 0x1811520b4: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf0;
    *(uint64_t*)0x7fff001fee78 = v7427;

    // 0x1811520e3: and r10d, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x181152104: cmp r9, r13
    *(bytes<0>*)<sym> = t323;

    // 0x181152107: adc ecx, eax
    *(bytes<0>*)<sym> = t324;

    // 0x18115210c: cmp r9, rsi
    *(bytes<0>*)<sym> = t325;

    // 0x18115210f: sbb ecx, r10d
    *(bytes<0>*)<sym> = t326;

    // 0x18115212d: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t327;
    *(uint8_t*)0x7fff001feebe = t328;
    *(uint8_t*)0x7fff001feebd = t329;
    *(uint8_t*)0x7fff001feebc = t330;
    *(uint8_t*)0x7fff001feebb = t331;
    *(uint8_t*)0x7fff001feeba = t332;
    *(uint8_t*)0x7fff001feeb9 = t333;
    *(uint64_t*)0x7fff001feeb8 = v7608;

    // 0x181152187: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7734;

    // 0x181152195: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7756;

    // 0x1811521f8: mov qword ptr [r15 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t334;
    *(uint8_t*)0x7fff001feefe = t335;
    *(uint8_t*)0x7fff001feefd = t336;
    *(uint8_t*)0x7fff001feefc = t337;
    *(uint8_t*)0x7fff001feefb = t338;
    *(uint8_t*)0x7fff001feefa = t339;
    *(uint8_t*)0x7fff001feef9 = t340;
    *(uint64_t*)0x7fff001feef8 = v7877;

    // 0x181152253: mov qword ptr [r11 + 0xc0], r9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7959;

    // 0x18115228f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3f001ff000;

    // 0x1811522ad: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf0;
    *(uint64_t*)0x7fff001fef08 = v8064;

    // 0x18115232b: mov qword ptr [r11 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8174;

    // 0x18115236a: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
    *(uint64_t*)0x7fff001fef60 = v8269;

    // 0x1811523c2: mov qword ptr [r13 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t348;
    *(uint8_t*)0x7fff001fef7e = t349;
    *(uint8_t*)0x7fff001fef7d = t350;
    *(uint8_t*)0x7fff001fef7c = t351;
    *(uint8_t*)0x7fff001fef7b = t352;
    *(uint8_t*)0x7fff001fef7a = t353;
    *(uint8_t*)0x7fff001fef79 = t354;
    *(uint64_t*)0x7fff001fef78 = v8368;

    // 0x181152498: mov qword ptr [r13 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8637;

    // 0x1811524b0: mov qword ptr [r13 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t355;
    *(uint8_t*)0x7fff001fefbe = t356;
    *(uint8_t*)0x7fff001fefbd = t357;
    *(uint8_t*)0x7fff001fefbc = t358;
    *(uint8_t*)0x7fff001fefbb = t359;
    *(uint8_t*)0x7fff001fefba = t360;
    *(uint8_t*)0x7fff001fefb9 = t361;
    *(uint64_t*)0x7fff001fefb8 = v8670;

    // 0x181152561: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8881;

    // 0x181152572: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8900;

    // 0x181152583: mov qword ptr [r13 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8913;

    // 0x18115259b: mov qword ptr [r13 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8936;

    // 0x1804099ae: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x1804099b3;

    // 0x1804099bb: call 0x18000e5ba
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x99;
    *(uint64_t*)0x7fff001feff8 = 0x1804099c0;

    // 0x18000e5ba: push r15
    *(uint8_t*)0x7fff001feff7 = t362;
    *(uint8_t*)0x7fff001feff6 = t363;
    *(uint8_t*)0x7fff001feff5 = t364;
    *(uint8_t*)0x7fff001feff4 = t365;
    *(uint8_t*)0x7fff001feff3 = t366;
    *(uint8_t*)0x7fff001feff2 = t367;
    *(uint8_t*)0x7fff001feff1 = t368;
    *(uint64_t*)0x7fff001feff0 = v9161;

    // 0x18000e5bc: push r14
    *(uint8_t*)0x7fff001fefef = t369;
    *(uint8_t*)0x7fff001fefee = t370;
    *(uint8_t*)0x7fff001fefed = t371;
    *(uint8_t*)0x7fff001fefec = t372;
    *(uint8_t*)0x7fff001fefeb = t373;
    *(uint8_t*)0x7fff001fefea = t374;
    *(uint8_t*)0x7fff001fefe9 = t375;
    *(uint64_t*)0x7fff001fefe8 = v9165;

    // 0x18000e5be: push r13
    *(uint8_t*)0x7fff001fefe7 = t376;
    *(uint8_t*)0x7fff001fefe6 = t377;
    *(uint8_t*)0x7fff001fefe5 = t378;
    *(uint8_t*)0x7fff001fefe4 = t379;
    *(uint8_t*)0x7fff001fefe3 = t380;
    *(uint8_t*)0x7fff001fefe2 = t381;
    *(uint8_t*)0x7fff001fefe1 = t382;
    *(uint64_t*)0x7fff001fefe0 = v9185;

    // 0x18000e5c0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9175;

    // 0x18000e5c2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t383;
    *(uint8_t*)0x7fff001fefd6 = t384;
    *(uint8_t*)0x7fff001fefd5 = t385;
    *(uint8_t*)0x7fff001fefd4 = t386;
    *(uint8_t*)0x7fff001fefd3 = t387;
    *(uint8_t*)0x7fff001fefd2 = t388;
    *(uint8_t*)0x7fff001fefd1 = t389;
    *(uint64_t*)0x7fff001fefd0 = v9181;

    // 0x18000e5c3: push rdi
    *(uint8_t*)0x7fff001fefcf = t390;
    *(uint8_t*)0x7fff001fefce = t391;
    *(uint8_t*)0x7fff001fefcd = t392;
    *(uint8_t*)0x7fff001fefcc = t393;
    *(uint8_t*)0x7fff001fefcb = t394;
    *(uint8_t*)0x7fff001fefca = t395;
    *(uint8_t*)0x7fff001fefc9 = t396;
    *(uint64_t*)0x7fff001fefc8 = v9139;

    // 0x18000e5c4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t397;
    *(uint8_t*)0x7fff001fefc6 = t398;
    *(uint8_t*)0x7fff001fefc5 = t399;
    *(uint8_t*)0x7fff001fefc4 = t400;
    *(uint8_t*)0x7fff001fefc3 = t401;
    *(uint8_t*)0x7fff001fefc2 = t402;
    *(uint8_t*)0x7fff001fefc1 = t403;
    *(uint64_t*)0x7fff001fefc0 = v9195;

    // 0x18000e5c5: push rbx
    *(uint8_t*)0x7fff001fefbf = t404;
    *(uint8_t*)0x7fff001fefbe = t405;
    *(uint8_t*)0x7fff001fefbd = t406;
    *(uint8_t*)0x7fff001fefbc = t407;
    *(uint8_t*)0x7fff001fefbb = t408;
    *(uint8_t*)0x7fff001fefba = t409;
    *(uint8_t*)0x7fff001fefb9 = t410;
    *(uint64_t*)0x7fff001fefb8 = v9173;

    // 0x18000e609: mov qword ptr [rsp + 0x40], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9325;

    // 0x18000e663: cmp r15, rbx
    *(bytes<0>*)<sym> = t411;

    // 0x18000e66a: cmp rdx, rax
    *(bytes<0>*)<sym> = t412;

    // 0x18000e6aa: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0xe6;
    *(uint64_t*)0x7fff001fef68 = 0x18000e6ad;

    // 0xa500c2618843797: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t413;
    *(uint8_t*)0xae1b5d0789280d55 = t413;

    // 0xa500c2618843799: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t414;
    *(uint8_t*)0xae1b5d0789280d55 = t414;

    // 0xa500c261884379b: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t415;
    *(uint8_t*)0xae1b5d0789280d55 = t415;

    // 0xa500c261884379d: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t416;
    *(uint8_t*)0xae1b5d0789280d55 = t416;

    // 0xa500c261884379f: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t417;
    *(uint8_t*)0xae1b5d0789280d55 = t417;

    // 0xa500c26188437a1: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t418;
    *(uint8_t*)0xae1b5d0789280d55 = t418;

    // 0xa500c26188437a3: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t419;
    *(uint8_t*)0xae1b5d0789280d55 = t419;

    // 0xa500c26188437a5: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t420;
    *(uint8_t*)0xae1b5d0789280d55 = t420;

    // 0xa500c26188437a7: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t421;
    *(uint8_t*)0xae1b5d0789280d55 = t421;

    // 0xa500c26188437a9: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t422;
    *(uint8_t*)0xae1b5d0789280d55 = t422;

    // 0xa500c26188437ab: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t423;
    *(uint8_t*)0xae1b5d0789280d55 = t423;

    // 0xa500c26188437ad: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t424;
    *(uint8_t*)0xae1b5d0789280d55 = t424;

    // 0xa500c26188437af: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t425;
    *(uint8_t*)0xae1b5d0789280d55 = t425;

    // 0xa500c26188437b1: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t426;
    *(uint8_t*)0xae1b5d0789280d55 = t426;

    // 0xa500c26188437b3: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t427;
    *(uint8_t*)0xae1b5d0789280d55 = t427;

    // 0xa500c26188437b5: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t428;
    *(uint8_t*)0xae1b5d0789280d55 = t428;

    // 0xa500c26188437b7: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t429;
    *(uint8_t*)0xae1b5d0789280d55 = t429;

    // 0xa500c26188437b9: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t430;
    *(uint8_t*)0xae1b5d0789280d55 = t430;

    // 0xa500c26188437bb: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t431;
    *(uint8_t*)0xae1b5d0789280d55 = t431;

    // 0xa500c26188437bd: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t432;
    *(uint8_t*)0xae1b5d0789280d55 = t432;

    // 0xa500c26188437bf: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t433;
    *(uint8_t*)0xae1b5d0789280d55 = t433;

    // 0xa500c26188437c1: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t434;
    *(uint8_t*)0xae1b5d0789280d55 = t434;

    // 0xa500c26188437c3: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t435;
    *(uint8_t*)0xae1b5d0789280d55 = t435;

    // 0xa500c26188437c5: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t436;
    *(uint8_t*)0xae1b5d0789280d55 = t436;

    // 0xa500c26188437c7: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t437;
    *(uint8_t*)0xae1b5d0789280d55 = t437;

    // 0xa500c26188437c9: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t438;
    *(uint8_t*)0xae1b5d0789280d55 = t438;

    // 0xa500c26188437cb: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t439;
    *(uint8_t*)0xae1b5d0789280d55 = t439;

    // 0xa500c26188437cd: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t440;
    *(uint8_t*)0xae1b5d0789280d55 = t440;

    // 0xa500c26188437cf: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t441;
    *(uint8_t*)0xae1b5d0789280d55 = t441;

    // 0xa500c26188437d1: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t442;
    *(uint8_t*)0xae1b5d0789280d55 = t442;

    // 0xa500c26188437d3: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t443;
    *(uint8_t*)0xae1b5d0789280d55 = t443;

    // 0xa500c26188437d5: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t444;
    *(uint8_t*)0xae1b5d0789280d55 = t444;

    // 0xa500c26188437d7: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t445;
    *(uint8_t*)0xae1b5d0789280d55 = t445;

    // 0xa500c26188437d9: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t446;
    *(uint8_t*)0xae1b5d0789280d55 = t446;

    // 0xa500c26188437db: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t447;
    *(uint8_t*)0xae1b5d0789280d55 = t447;

    // 0xa500c26188437dd: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t448;
    *(uint8_t*)0xae1b5d0789280d55 = t448;

    // 0xa500c26188437df: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t449;
    *(uint8_t*)0xae1b5d0789280d55 = t449;

    // 0xa500c26188437e1: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t450;
    *(uint8_t*)0xae1b5d0789280d55 = t450;

    // 0xa500c26188437e3: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t451;
    *(uint8_t*)0xae1b5d0789280d55 = t451;

    // 0xa500c26188437e5: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t452;
    *(uint8_t*)0xae1b5d0789280d55 = t452;

    // 0xa500c26188437e7: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t453;
    *(uint8_t*)0xae1b5d0789280d55 = t453;

    // 0xa500c26188437e9: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t454;
    *(uint8_t*)0xae1b5d0789280d55 = t454;

    // 0xa500c26188437eb: add byte ptr [rax], al
    *(uint8_t*)0xae1b5d0789280d55 = t455;
    *(uint8_t*)0xae1b5d0789280d55 = t455;
```
