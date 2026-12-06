# Devirtualized pseudocode — chain driver_1403f90fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f90fd` |
| seed | `0xb73895a59f39ba05` |
| insns_emulated | `4000` |
| expected_insns | `977` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4749e42421f7074` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 906 |
| raw mem_writes | 7220 |
| stmts after lifting | 8126 |
| constant-only writes before fold | 7203 |
| constant-only writes after fold  | 7203 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 6573 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x4749e42421f5952
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4749e42421f7076
```

## CSE common sub-expressions

```
    t1 = (0x20 + v2792)
    t2 = (v2796 >> 0x2a)
    t3 = (v2794 & v2818)
    t4 = zext<?>(v2835)
    t5 = zext<?>(v2838)
    t6 = (v2839 << 0x2a)
    t7 = (v2860 | v2820)
    t8 = (v3001 - v2867)
    t9 = (0x28 + v2798)
   t10 = (v3136 & v2818)
   t11 = zext<?>(v3155)
   t12 = (v3156 << 0x2a)
   t13 = (v3164 | v3138)
   t14 = (v3410 - v3213)
   t15 = (v3690 - v3213)
   t16 = (v3692 - v3675)
   t17 = (v4978 - v4438)
   t18 = (v5148 + v5146)
   t19 = (v5269 ^ v5265)
   t20 = (v5271 * v5265)
   t21 = (v5282 >> 0x3c)
   t22 = (v5291 >> 0x20)
   t23 = (v5293 >> (zext<64>(extract<7:0>(v5284)) & 0x3f))
   t24 = (v5300 ^ v5278)
   t25 = (v5327 * v5265)
   t26 = (v5340 ^ v5338)
   t27 = (v5342 * v5338)
   t28 = (v5353 >> 0x3c)
   t29 = (v5362 >> 0x20)
   t30 = (v5364 >> (zext<64>(extract<7:0>(v5355)) & 0x3f))
   t31 = (v5371 ^ v5349)
   t32 = (v5378 * v5338)
   t33 = (v5334 ^ v5385)
   t34 = (v5436 ^ v5429)
   t35 = concat(0x0, ((v5450 == 1) ? 0x1 : 0x0))
   t36 = (v5467 ^ v5465)
   t37 = (v5469 * v5465)
   t38 = (v5480 >> 0x3c)
   t39 = (v5489 >> 0x20)
   t40 = (v5491 >> (zext<64>(extract<7:0>(v5482)) & 0x3f))
   t41 = (v5498 ^ v5476)
   t42 = (v5505 * v5465)
   t43 = (v5512 ^ v5385)
   t44 = (v5530 ^ v5523)
   t45 = concat(0x0, ((v5544 == 1) ? 0x1 : 0x0))
   t46 = (v5561 ^ v5559)
   t47 = (v5563 * v5559)
   t48 = (v5574 >> 0x3c)
   t49 = (v5583 >> 0x20)
   t50 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
   t51 = (v5592 ^ v5570)
   t52 = (v5614 * v5559)
   t53 = (v5621 ^ v5385)
   t54 = (v5632 ^ v5625)
   t55 = concat(0x0, ((v5646 == 1) ? 0x1 : 0x0))
   t56 = (v5663 ^ v5661)
   t57 = (v5665 * v5661)
   t58 = (v5676 >> 0x3c)
   t59 = (v5685 >> 0x20)
   t60 = (v5687 >> (zext<64>(extract<7:0>(v5678)) & 0x3f))
   t61 = zext<?>(v5701)
   t62 = (v5694 ^ v5672)
   t63 = (v5727 * v5661)
   t64 = (v5734 ^ v5385)
   t65 = (v5812 + v5764)
   t66 = (v5907 ^ v5903)
   t67 = (v5909 * v5903)
   t68 = (v5920 >> 0x3c)
   t69 = (v5929 >> 0x20)
   t70 = (v5931 >> (zext<64>(extract<7:0>(v5922)) & 0x3f))
   t71 = (v5938 ^ v5916)
   t72 = (v4976 ^ v5952)
   t73 = (v5954 * v5952)
   t74 = (v5965 >> 0x3c)
   t75 = (v5974 >> 0x20)
   t76 = (v5976 >> (zext<64>(extract<7:0>(v5967)) & 0x3f))
   t77 = (v5945 * v5903)
   t78 = (v5983 ^ v5961)
   t79 = (v5994 * v5952)
   t80 = (v6001 ^ v5990)
   t81 = (v6014 ^ v6012)
   t82 = (v6018 * v6012)
   t83 = (v6029 >> 0x3c)
   t84 = (v6038 >> 0x20)
   t85 = (v6040 >> (zext<64>(extract<7:0>(v6031)) & 0x3f))
   t86 = (v6054 ^ v6005)
   t87 = (v6047 ^ v6025)
   t88 = (v6063 * v6012)
   t89 = (v6070 ^ v5990)
   t90 = (v6081 ^ v6074)
   t91 = (v6083 | v6056)
   t92 = concat(extract<63:8>(v6149), ((v6154 == 1) ? 0x1 : 0x0))
   t93 = (v6160 ^ v6158)
   t94 = (v6164 * v6158)
   t95 = (v6175 >> 0x3c)
   t96 = (v6184 >> 0x20)
   t97 = (v6186 >> (zext<64>(extract<7:0>(v6177)) & 0x3f))
   t98 = concat(extract<63:8>(v6149), 0x0)
   t99 = (v6193 ^ v6171)
  t100 = (v6224 * v6158)
  t101 = (v6231 ^ v5990)
  t102 = concat(0x0, ((v6257 == 1) ? 0x1 : 0x0))
  t103 = (v6162 ^ v6287)
  t104 = (v6289 * v6287)
  t105 = (v6300 >> 0x3c)
  t106 = (v6309 >> 0x20)
  t107 = (v6311 >> (zext<64>(extract<7:0>(v6302)) & 0x3f))
  t108 = (v6318 ^ v6296)
  t109 = (v6334 * v6287)
  t110 = (v6341 ^ v5990)
  t111 = (v6378 + v6370)
  t112 = (v6427 - v6429)
  t113 = -(v6429)
  t114 = (v6577 & v6579)
  t115 = (v6581 + v6581)
  t116 = (v6579 + v6596)
  t117 = (v6598 - v6588)
  t118 = (v6600 & v6610)
  t119 = (v6619 >> 0x2a)
  t120 = (v6628 >> 0x29)
  t121 = zext<?>(v6637)
  t122 = zext<?>(v6653)
  t123 = (v6602 & v6610)
  t124 = zext<?>(v6677)
  t125 = zext<?>(v6686)
  t126 = (v6687 << 0x2a)
  t127 = (v6695 | v6662)
  t128 = (v6709 - v6702)
  t129 = concat(extract<63:8>(v6579), 0x18)
  t130 = zext<?>(v6721)
  t131 = concat(extract<63:8>(v6722), 0x19)
  t132 = (v6765 + v6702)
  t133 = zext<?>(v6855)
  t134 = concat(extract<63:8>(v6856), 0x19)
  t135 = (v6960 - v6962)
  t136 = (v6972 + v6962)
  t137 = (v7146 | v5445)
  t138 = (v7148 | v5539)
  t139 = concat(extract<63:8>(v7155), ((v7160 == 0) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v7155), (((v7160 == 0) ? 0x1 : 0x0) | 0x1))
  t141 = concat(0x0, (0x19 & (((v7160 == 0) ? 0x1 : 0x0) | 0x1)))
  t142 = zext<?>(v7303)
  t143 = zext<?>(v7308)
  t144 = (v7323 * v7316)
  t145 = (v7329 + v7325)
  t146 = (v7331 * v3095)
  t147 = (v7356 - v7354)
  t148 = (v7366 + v7354)
  t149 = (v7426 - v7424)
  t150 = (v7436 + v7428)
  t151 = (v6345 - v7452)
  t152 = (v7532 + v7524)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2792)
  t238 = extract<55:48>(v2792)
  t239 = extract<47:40>(v2792)
  t240 = extract<39:32>(v2792)
  t241 = extract<31:24>(v2792)
  t242 = extract<23:16>(v2792)
  t243 = extract<15:8>(v2792)
  t244 = (v2820 - 0x20)
  t245 = extract<31:0>(v2811)
  t246 = (v2835 + zext<?>(v2829))
  t247 = extract<63:56>(v3015)
  t248 = extract<55:48>(v3015)
  t249 = extract<47:40>(v3015)
  t250 = extract<39:32>(v3015)
  t251 = extract<31:24>(v3015)
  t252 = extract<23:16>(v3015)
  t253 = extract<15:8>(v3015)
  t254 = extract<63:56>(v3028)
  t255 = extract<55:48>(v3028)
  t256 = extract<47:40>(v3028)
  t257 = extract<39:32>(v3028)
  t258 = extract<31:24>(v3028)
  t259 = extract<23:16>(v3028)
  t260 = extract<15:8>(v3028)
  t261 = extract<63:56>(v3041)
  t262 = extract<55:48>(v3041)
  t263 = extract<47:40>(v3041)
  t264 = extract<39:32>(v3041)
  t265 = extract<31:24>(v3041)
  t266 = extract<23:16>(v3041)
  t267 = extract<15:8>(v3041)
  t268 = extract<63:56>(v3069)
  t269 = extract<55:48>(v3069)
  t270 = extract<47:40>(v3069)
  t271 = extract<39:32>(v3069)
  t272 = extract<31:24>(v3069)
  t273 = extract<23:16>(v3069)
  t274 = extract<15:8>(v3069)
  t275 = extract<63:56>(v3095)
  t276 = extract<55:48>(v3095)
  t277 = extract<47:40>(v3095)
  t278 = extract<39:32>(v3095)
  t279 = extract<31:24>(v3095)
  t280 = extract<23:16>(v3095)
  t281 = extract<15:8>(v3095)
  t282 = extract<63:56>(v3108)
  t283 = extract<55:48>(v3108)
  t284 = extract<47:40>(v3108)
  t285 = extract<39:32>(v3108)
  t286 = extract<31:24>(v3108)
  t287 = extract<23:16>(v3108)
  t288 = extract<15:8>(v3108)
  t289 = extract<63:56>(v3121)
  t290 = extract<55:48>(v3121)
  t291 = extract<47:40>(v3121)
  t292 = extract<39:32>(v3121)
  t293 = extract<31:24>(v3121)
  t294 = extract<23:16>(v3121)
  t295 = extract<15:8>(v3121)
  t296 = (v3138 - 0x28)
  t297 = (extract<31:0>(v3153) + zext<?>(v3147))
  t298 = extract<63:56>(v3213)
  t299 = extract<55:48>(v3213)
  t300 = extract<47:40>(v3213)
  t301 = extract<39:32>(v3213)
  t302 = extract<31:24>(v3213)
  t303 = extract<23:16>(v3213)
  t304 = extract<15:8>(v3213)
  t305 = extract<63:56>(v3675)
  t306 = extract<55:48>(v3675)
  t307 = extract<47:40>(v3675)
  t308 = extract<39:32>(v3675)
  t309 = extract<31:24>(v3675)
  t310 = extract<23:16>(v3675)
  t311 = extract<15:8>(v3675)
  t312 = extract<63:56>(v3708)
  t313 = extract<55:48>(v3708)
  t314 = extract<47:40>(v3708)
  t315 = extract<39:32>(v3708)
  t316 = extract<31:24>(v3708)
  t317 = extract<23:16>(v3708)
  t318 = extract<15:8>(v3708)
  t319 = extract<63:56>(v5201)
  t320 = extract<55:48>(v5201)
  t321 = extract<47:40>(v5201)
  t322 = extract<39:32>(v5201)
  t323 = extract<31:24>(v5201)
  t324 = extract<23:16>(v5201)
  t325 = extract<15:8>(v5201)
  t326 = extract<63:56>(v5216)
  t327 = extract<55:48>(v5216)
  t328 = extract<47:40>(v5216)
  t329 = extract<39:32>(v5216)
  t330 = extract<31:24>(v5216)
  t331 = extract<23:16>(v5216)
  t332 = extract<15:8>(v5216)
  t333 = extract<63:56>(v5231)
  t334 = extract<55:48>(v5231)
  t335 = extract<47:40>(v5231)
  t336 = extract<39:32>(v5231)
  t337 = extract<31:24>(v5231)
  t338 = extract<23:16>(v5231)
  t339 = extract<15:8>(v5231)
  t340 = extract<63:56>(v5246)
  t341 = extract<55:48>(v5246)
  t342 = extract<47:40>(v5246)
  t343 = extract<39:32>(v5246)
  t344 = extract<31:24>(v5246)
  t345 = extract<23:16>(v5246)
  t346 = extract<15:8>(v5246)
  t347 = extract<63:56>(v5445)
  t348 = extract<55:48>(v5445)
  t349 = extract<47:40>(v5445)
  t350 = extract<39:32>(v5445)
  t351 = extract<31:24>(v5445)
  t352 = extract<23:16>(v5445)
  t353 = extract<15:8>(v5445)
  t354 = extract<63:56>(v5539)
  t355 = extract<55:48>(v5539)
  t356 = extract<47:40>(v5539)
  t357 = extract<39:32>(v5539)
  t358 = extract<31:24>(v5539)
  t359 = extract<23:16>(v5539)
  t360 = extract<15:8>(v5539)
  t361 = extract<63:56>(v5641)
  t362 = extract<55:48>(v5641)
  t363 = extract<47:40>(v5641)
  t364 = extract<39:32>(v5641)
  t365 = extract<31:24>(v5641)
  t366 = extract<23:16>(v5641)
  t367 = extract<15:8>(v5641)
  t368 = (extract<31:0>(v5659) & extract<31:0>(v5557))
  t369 = extract<63:56>(v5738)
  t370 = extract<55:48>(v5738)
  t371 = extract<47:40>(v5738)
  t372 = extract<39:32>(v5738)
  t373 = extract<31:24>(v5738)
  t374 = extract<23:16>(v5738)
  t375 = extract<15:8>(v5738)
  t376 = (v6235 - v6242)
  t377 = (extract<31:0>(v6630) & 0x3c88c7)
  t378 = (v6612 - v6596)
  t379 = (extract<31:0>(v6621) + zext<?>(v6647))
  t380 = (v6612 - v6662)
  t381 = (v6653 - (v6637 + zext<?>(v6671)))
  t382 = (v6677 + 0x1e4463)
  t383 = extract<31:0>(v6719)
  t384 = extract<63:56>(v6769)
  t385 = extract<55:48>(v6769)
  t386 = extract<47:40>(v6769)
  t387 = extract<39:32>(v6769)
  t388 = extract<31:24>(v6769)
  t389 = extract<23:16>(v6769)
  t390 = extract<15:8>(v6769)
  t391 = extract<63:56>(v6802)
  t392 = extract<55:48>(v6802)
  t393 = extract<47:40>(v6802)
  t394 = extract<39:32>(v6802)
  t395 = extract<31:24>(v6802)
  t396 = extract<23:16>(v6802)
  t397 = extract<15:8>(v6802)
  t398 = extract<63:56>(v6976)
  t399 = extract<55:48>(v6976)
  t400 = extract<47:40>(v6976)
  t401 = extract<39:32>(v6976)
  t402 = extract<31:24>(v6976)
  t403 = extract<23:16>(v6976)
  t404 = extract<15:8>(v6976)
  t405 = extract<63:56>(v6569)
  t406 = extract<55:48>(v6569)
  t407 = extract<47:40>(v6569)
  t408 = extract<39:32>(v6569)
  t409 = extract<31:24>(v6569)
  t410 = extract<23:16>(v6569)
  t411 = extract<15:8>(v6569)
  t412 = extract<63:56>(v7219)
  t413 = extract<55:48>(v7219)
  t414 = extract<47:40>(v7219)
  t415 = extract<39:32>(v7219)
  t416 = extract<31:24>(v7219)
  t417 = extract<23:16>(v7219)
  t418 = extract<15:8>(v7219)
  t419 = extract<63:56>(v7232)
  t420 = extract<55:48>(v7232)
  t421 = extract<47:40>(v7232)
  t422 = extract<39:32>(v7232)
  t423 = extract<31:24>(v7232)
  t424 = extract<23:16>(v7232)
  t425 = extract<15:8>(v7232)
  t426 = extract<63:56>(v7245)
  t427 = extract<55:48>(v7245)
  t428 = extract<47:40>(v7245)
  t429 = extract<39:32>(v7245)
  t430 = extract<31:24>(v7245)
  t431 = extract<23:16>(v7245)
  t432 = extract<15:8>(v7245)
  t433 = extract<63:56>(v7007)
  t434 = extract<55:48>(v7007)
  t435 = extract<47:40>(v7007)
  t436 = extract<39:32>(v7007)
  t437 = extract<31:24>(v7007)
  t438 = extract<23:16>(v7007)
  t439 = extract<15:8>(v7007)
  t440 = (0x19 & (((v7160 == 0) ? 0x1 : 0x0) | 0x1))
  t441 = zext<?>(v7302)
  t442 = (0x1 & v7303)
  t443 = extract<63:56>(v7339)
  t444 = extract<55:48>(v7339)
  t445 = extract<47:40>(v7339)
  t446 = extract<39:32>(v7339)
  t447 = extract<31:24>(v7339)
  t448 = extract<23:16>(v7339)
  t449 = extract<15:8>(v7339)
  t450 = extract<63:56>(v7370)
  t451 = extract<55:48>(v7370)
  t452 = extract<47:40>(v7370)
  t453 = extract<39:32>(v7370)
  t454 = extract<31:24>(v7370)
  t455 = extract<23:16>(v7370)
  t456 = extract<15:8>(v7370)
  t457 = extract<63:56>(v7405)
  t458 = extract<55:48>(v7405)
  t459 = extract<47:40>(v7405)
  t460 = extract<39:32>(v7405)
  t461 = extract<31:24>(v7405)
  t462 = extract<23:16>(v7405)
  t463 = extract<15:8>(v7405)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425ba003: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411eb825: mov rbp, rsp
    rbp = v2770;

    // 0x1411eb82f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1411eb837: lea rax, [rcx + 0x20]
    rax = t1;

    // 0x1411eb83b: mov r9, rcx
    r9 = v2792;

    // 0x1411eb83e: mov rdi, rcx
    rdi = v2792;

    // 0x1411eb845: shr r9, 0x2a
    r9 = t2;

    // 0x1411eb853: and rax, r8
    rax = t3;

    // 0x1411eb85a: mov ecx, r9d
    rcx = t4;

    // 0x1411eb85d: adc ecx, 0
    rcx = t5;

    // 0x1411eb860: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1411eb86c: shl rcx, 0x2a
    rcx = t6;

    // 0x1411eb870: or rcx, rax
    rcx = t7;

    // 0x1411eb896: mov r10, rdx
    r10 = v2905;

    // 0x1411eb8b3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411eb8e2: mov rdx, r13
    rdx = v2999;

    // 0x1411eb8e5: sub rdx, rcx
    rdx = t8;

    // 0x1411eb8e8: imul rdx, rax
    rdx = v3003;

    // 0x1411eb8ec: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1411eb8f8: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1411eb904: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1411eb90d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1411eb91c: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1411eb924: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1411eb933: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1411eb942: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1411eb951: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1411eb960: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1411eb973: lea rdx, [rdi + 0x28]
    rdx = t9;

    // 0x1411eb977: and rdx, r8
    rdx = t10;

    // 0x1411eb97e: mov rax, r9
    rax = v2811;

    // 0x1411eb981: adc eax, 0
    rax = t11;

    // 0x1411eb984: shl rax, 0x2a
    rax = t12;

    // 0x1411eb992: mov rdi, rcx
    rdi = v3134;

    // 0x1411eb995: mov r9, rcx
    r9 = v3134;

    // 0x1411eb998: xor rdi, rsi
    rdi = v3171;

    // 0x1411eb99f: mov rcx, rdi
    rcx = v3184;

    // 0x1411eb9a6: mov r8, rdi
    r8 = v3184;

    // 0x1411eb9b0: or rax, rdx
    rax = t13;

    // 0x1411eb9be: mov rdi, r8
    rdi = v3238;

    // 0x1411eb9cb: mov rsi, r9
    rsi = v3175;

    // 0x1411eb9ce: mov r11, r9
    r11 = v3175;

    // 0x1411eb9d1: xor rsi, rdx
    rsi = v3244;

    // 0x1411eb9d8: mov rcx, rsi
    rcx = v3257;

    // 0x1411eb9df: mov r8, rsi
    r8 = v3257;

    // 0x1411eb9f3: mov r9, rdi
    r9 = v3242;

    // 0x1411eba0d: mov rsi, r11
    rsi = v3248;

    // 0x1411eba10: mov rbx, r11
    rbx = v3248;

    // 0x1411eba1a: xor rsi, rdx
    rsi = v3315;

    // 0x1411eba21: mov rcx, rsi
    rcx = v3339;

    // 0x1411eba28: mov r8, rsi
    r8 = v3339;

    // 0x1411eba3c: mov r11, r9
    r11 = v3304;

    // 0x1411eba5a: mov r14, r15
    r14 = v3408;

    // 0x1411eba5d: sub r14, rax
    r14 = t14;

    // 0x1411eba62: or rcx, rdi
    rcx = v3308;

    // 0x1411eba7a: mov r8, rbx
    r8 = v3319;

    // 0x1411eba7d: xor r8, rdi
    r8 = v3447;

    // 0x1411eba84: mov rcx, r8
    rcx = v3458;

    // 0x1411eba8b: mov r9, r8
    r9 = v3458;

    // 0x1411ebac7: mov r9, qword ptr [rbp - 0x30]
    r9 = v2847;

    // 0x1411ebace: mov rcx, r15
    rcx = v3408;

    // 0x1411ebae5: imul rdi, rbx
    rdi = v3567;

    // 0x1411ebae9: mov r8, r13
    r8 = v2999;

    // 0x1411ebafb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2986;

    // 0x1411ebaff: imul rsi, rdx
    rsi = v3591;

    // 0x1411ebb2d: imul r14, rbx
    r14 = v3412;

    // 0x1411ebb35: mov r8, r13
    r8 = v2999;

    // 0x1411ebb38: sub r8, qword ptr [rbp - 0x40]
    r8 = t15;

    // 0x1411ebb3c: sub r8, r14
    r8 = t16;

    // 0x1411ebb3f: imul r8, rdx
    r8 = v3700;

    // 0x1411ebb47: imul rcx, rbx
    rcx = v3659;

    // 0x1411ebb52: imul rsi, rdx
    rsi = v3738;

    // 0x1411ebb6d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3054;

    // 0x1411ebb74: mov rax, r8
    rax = v3796;

    // 0x1411ebb97: mov r14, rsi
    r14 = v3827;

    // 0x1411ebc75: imul rcx, rbx
    rcx = v4035;

    // 0x1411ebc89: mov rcx, r10
    rcx = v3067;

    // 0x1411ebc9a: sub rcx, rdx
    rcx = v4113;

    // 0x1411ebcad: add rsi, rdx
    rsi = v4139;

    // 0x1411ebcb0: mov r10, qword ptr [rbp - 0x38]
    r10 = v2905;

    // 0x1411ebcb8: add rsi, rax
    rsi = v4147;

    // 0x1411ebcc7: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3082;

    // 0x1411ebcce: mov r9, rbx
    r9 = v4182;

    // 0x1411ebcd4: mov rax, rbx
    rax = v4182;

    // 0x1411ebce5: mov rsi, rdx
    rsi = v4209;

    // 0x1411ebcf3: add rsi, r15
    rsi = v4222;

    // 0x1411ebd04: mov r12, r13
    r12 = v4234;

    // 0x1411ebd0b: add r12, rsi
    r12 = v4226;

    // 0x1411ebd23: add rdi, r12
    rdi = v4283;

    // 0x1411ebd26: mov r8, rdi
    r8 = v4285;

    // 0x1411ebd29: sub rdi, rcx
    rdi = v4285;

    // 0x1411ebd45: mov rax, rbx
    rax = v4182;

    // 0x1411ebd5f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3856;

    // 0x1411ebd6b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3894;

    // 0x1411ebd77: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3932;

    // 0x1411ebd83: mov rdx, r11
    rdx = v3970;

    // 0x1411ebd98: mov rdx, r10
    rdx = v4155;

    // 0x1411ebd9b: mov r13, rsi
    r13 = v4226;

    // 0x1411ebdbe: mov r10, r9
    r10 = v4476;

    // 0x1411ebe0f: mov r13, qword ptr [rbp - 0x30]
    r13 = v2847;

    // 0x1411ebe3c: sub r11, rax
    r11 = v4691;

    // 0x1411ebe3f: add rax, r10
    rax = v4632;

    // 0x1411ebe50: mov rdi, rbx
    rdi = v4182;

    // 0x1411ebe53: xor rdi, rsi
    rdi = v4719;

    // 0x1411ebe5a: mov rcx, rdi
    rcx = v4730;

    // 0x1411ebe61: mov r12, rdi
    r12 = v4730;

    // 0x1411ebe6b: add r11, rax
    r11 = v4707;

    // 0x1411ebe86: mov rsi, rbx
    rsi = v4182;

    // 0x1411ebe89: xor rsi, rax
    rsi = v4789;

    // 0x1411ebe90: mov rcx, rsi
    rcx = v4800;

    // 0x1411ebe97: mov rdi, rsi
    rdi = v4800;

    // 0x1411ebea4: mov r9, rdi
    r9 = v4829;

    // 0x1411ebeb1: mov r8, rbx
    r8 = v4182;

    // 0x1411ebeb4: xor r8, rdi
    r8 = v4838;

    // 0x1411ebebb: mov rcx, r8
    rcx = v4849;

    // 0x1411ebec2: mov rsi, r8
    rsi = v4849;

    // 0x1411ebee4: mov rdi, rbx
    rdi = v4182;

    // 0x1411ebee7: xor rdi, rax
    rdi = v4900;

    // 0x1411ebeee: mov rcx, rdi
    rcx = v4911;

    // 0x1411ebef5: mov r8, rdi
    r8 = v4911;

    // 0x1411ebf23: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3069;

    // 0x1411ebf2a: mov rax, r15
    rax = v4976;

    // 0x1411ebf2d: sub rax, r14
    rax = t17;

    // 0x1411ebf3b: mov rdx, r13
    rdx = v4641;

    // 0x1411ebf7b: xor rbx, rsi
    rbx = v5073;

    // 0x1411ebf82: mov rcx, rbx
    rcx = v5082;

    // 0x1411ebf89: mov r8, rbx
    r8 = v5082;

    // 0x1411ebfac: mov rax, qword ptr [rbp - 0x40]
    rax = v3213;

    // 0x1411ebfb0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3675;

    // 0x1411ebfb4: lea rcx, [rcx + rax]
    rcx = t18;

    // 0x1411ebfb8: mov rax, qword ptr [rbp - 0x70]
    rax = v3708;

    // 0x1411ebfce: mov rax, qword ptr [rbp - 0x88]
    rax = v3621;

    // 0x1411ebfea: mov rax, qword ptr [rbp - 0x100]
    rax = v3777;

    // 0x1411ebff9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3041;

    // 0x1411ebffd: mov rax, qword ptr [rbp - 0x60]
    rax = v4370;

    // 0x1411ec005: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2792;

    // 0x1411ec009: mov rax, qword ptr [rbp - 0x10]
    rax = v4387;

    // 0x1411ec011: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3108;

    // 0x1411ec018: mov rax, qword ptr [rbp - 0x18]
    rax = v4404;

    // 0x1411ec020: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3095;

    // 0x1411ec027: mov rax, qword ptr [rbp - 0x28]
    rax = v4421;

    // 0x1411ec033: mov r11, rdi
    r11 = v5261;

    // 0x1411ec040: mov rax, qword ptr [rbp - 0xc8]
    rax = v3121;

    // 0x1411ec047: mov r8, rax
    r8 = v5267;

    // 0x1411ec04a: xor r8, rdi
    r8 = t19;

    // 0x1411ec04d: imul r8, rdi
    r8 = t20;

    // 0x1411ec051: mov rcx, r8
    rcx = v5278;

    // 0x1411ec054: shr rcx, 0x3c
    rcx = t21;

    // 0x1411ec058: mov rsi, r8
    rsi = v5278;

    // 0x1411ec05b: shr rsi, 0x20
    rsi = t22;

    // 0x1411ec05f: shr rsi, cl
    rsi = t23;

    // 0x1411ec065: mov rbx, r11
    rbx = v5307;

    // 0x1411ec06c: xor rsi, r8
    rsi = t24;

    // 0x1411ec06f: imul rsi, rdi
    rsi = t25;

    // 0x1411ec07d: mov r8, rax
    r8 = v5267;

    // 0x1411ec080: xor r8, rdi
    r8 = t26;

    // 0x1411ec083: imul r8, rdi
    r8 = t27;

    // 0x1411ec087: mov rcx, r8
    rcx = v5349;

    // 0x1411ec08a: shr rcx, 0x3c
    rcx = t28;

    // 0x1411ec08e: mov r11, r8
    r11 = v5349;

    // 0x1411ec091: shr r11, 0x20
    r11 = t29;

    // 0x1411ec095: shr r11, cl
    r11 = t30;

    // 0x1411ec098: xor r11, r8
    r11 = t31;

    // 0x1411ec09b: imul r11, rdi
    r11 = t32;

    // 0x1411ec0a5: mov r13, qword ptr [rbp - 0x20]
    r13 = v2937;

    // 0x1411ec0ba: sub rdi, r10
    rdi = v5415;

    // 0x1411ec0c1: xor rsi, r11
    rsi = t33;

    // 0x1411ec0d0: xor rcx, rsi
    rcx = t34;

    // 0x1411ec0da: sete bl
    rbx = t35;

    // 0x1411ec0e7: mov r8, rax
    r8 = v5267;

    // 0x1411ec0ea: xor r8, rsi
    r8 = t36;

    // 0x1411ec0ed: imul r8, rsi
    r8 = t37;

    // 0x1411ec0f1: mov rcx, r8
    rcx = v5476;

    // 0x1411ec0f4: shr rcx, 0x3c
    rcx = t38;

    // 0x1411ec0f8: mov r9, r8
    r9 = v5476;

    // 0x1411ec0fb: shr r9, 0x20
    r9 = t39;

    // 0x1411ec0ff: shr r9, cl
    r9 = t40;

    // 0x1411ec102: xor r9, r8
    r9 = t41;

    // 0x1411ec105: imul r9, rsi
    r9 = t42;

    // 0x1411ec10c: xor r9, r11
    r9 = t43;

    // 0x1411ec11c: xor rcx, r9
    rcx = t44;

    // 0x1411ec123: sete r12b
    r12 = t45;

    // 0x1411ec131: mov r8, rax
    r8 = v5267;

    // 0x1411ec134: xor r8, rsi
    r8 = t46;

    // 0x1411ec137: imul r8, rsi
    r8 = t47;

    // 0x1411ec13b: mov rcx, r8
    rcx = v5570;

    // 0x1411ec13e: shr rcx, 0x3c
    rcx = t48;

    // 0x1411ec142: mov r9, r8
    r9 = v5570;

    // 0x1411ec145: shr r9, 0x20
    r9 = t49;

    // 0x1411ec149: shr r9, cl
    r9 = t50;

    // 0x1411ec14c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3989;

    // 0x1411ec150: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4448;

    // 0x1411ec158: xor r9, r8
    r9 = t51;

    // 0x1411ec15b: imul r9, rsi
    r9 = t52;

    // 0x1411ec15f: xor r9, r11
    r9 = t53;

    // 0x1411ec16f: xor rcx, r9
    rcx = t54;

    // 0x1411ec176: sete r8b
    r8 = t55;

    // 0x1411ec184: mov rsi, rax
    rsi = v5267;

    // 0x1411ec187: xor rsi, rdx
    rsi = t56;

    // 0x1411ec18a: imul rsi, rdx
    rsi = t57;

    // 0x1411ec18e: mov rcx, rsi
    rcx = v5672;

    // 0x1411ec191: shr rcx, 0x3c
    rcx = t58;

    // 0x1411ec195: mov rax, rsi
    rax = v5672;

    // 0x1411ec198: shr rax, 0x20
    rax = t59;

    // 0x1411ec19c: shr rax, cl
    rax = t60;

    // 0x1411ec19f: and r8d, r12d
    r8 = t61;

    // 0x1411ec1a9: xor rax, rsi
    rax = t62;

    // 0x1411ec1ac: imul rax, rdx
    rax = t63;

    // 0x1411ec1b0: xor rax, r11
    rax = t64;

    // 0x1411ec1b7: add rdi, r10
    rdi = v5389;

    // 0x1411ec1ba: sub rax, rdi
    rax = v5738;

    // 0x1411ec1c7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3248;

    // 0x1411ec1ce: xor rsi, rdx
    rsi = v5772;

    // 0x1411ec1d5: mov rcx, rsi
    rcx = v5783;

    // 0x1411ec1dc: mov r10, rsi
    r10 = v5783;

    // 0x1411ec1f0: add r9, rax
    r9 = t65;

    // 0x1411ec1f3: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3529;

    // 0x1411ec217: add r9, rdi
    r9 = v5756;

    // 0x1411ec21a: mov rax, r10
    rax = v5853;

    // 0x1411ec21d: sub rax, r9
    rax = v5883;

    // 0x1411ec237: mov rax, r15
    rax = v4976;

    // 0x1411ec23a: mov rdi, r15
    rdi = v4976;

    // 0x1411ec23d: xor rdi, rdx
    rdi = t66;

    // 0x1411ec240: imul rdi, rdx
    rdi = t67;

    // 0x1411ec244: mov rcx, rdi
    rcx = v5916;

    // 0x1411ec247: shr rcx, 0x3c
    rcx = t68;

    // 0x1411ec24b: mov rsi, rdi
    rsi = v5916;

    // 0x1411ec24e: shr rsi, 0x20
    rsi = t69;

    // 0x1411ec252: shr rsi, cl
    rsi = t70;

    // 0x1411ec255: xor rsi, rdi
    rsi = t71;

    // 0x1411ec262: xor r15, r8
    r15 = t72;

    // 0x1411ec265: imul r15, r8
    r15 = t73;

    // 0x1411ec269: mov rcx, r15
    rcx = v5961;

    // 0x1411ec26c: shr rcx, 0x3c
    rcx = t74;

    // 0x1411ec270: mov rdi, r15
    rdi = v5961;

    // 0x1411ec273: shr rdi, 0x20
    rdi = t75;

    // 0x1411ec277: shr rdi, cl
    rdi = t76;

    // 0x1411ec27a: imul rsi, rdx
    rsi = t77;

    // 0x1411ec27e: xor rdi, r15
    rdi = t78;

    // 0x1411ec281: imul rdi, r8
    rdi = t79;

    // 0x1411ec285: xor rdi, rsi
    rdi = t80;

    // 0x1411ec292: mov r8, rax
    r8 = v5905;

    // 0x1411ec295: mov r10, rax
    r10 = v5905;

    // 0x1411ec298: xor r8, rdx
    r8 = t81;

    // 0x1411ec29b: imul r8, rdx
    r8 = t82;

    // 0x1411ec29f: mov rcx, r8
    rcx = v6025;

    // 0x1411ec2a2: shr rcx, 0x3c
    rcx = t83;

    // 0x1411ec2a6: mov r15, r8
    r15 = v6025;

    // 0x1411ec2a9: shr r15, 0x20
    r15 = t84;

    // 0x1411ec2ad: shr r15, cl
    r15 = t85;

    // 0x1411ec2ba: xor rcx, rdi
    rcx = t86;

    // 0x1411ec2bd: xor r15, r8
    r15 = t87;

    // 0x1411ec2c0: imul r15, rdx
    r15 = t88;

    // 0x1411ec2c4: xor r15, rsi
    r15 = t89;

    // 0x1411ec2d1: xor rdx, r15
    rdx = t90;

    // 0x1411ec2d8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2847;

    // 0x1411ec2e6: mov r12, qword ptr [rbp - 0x38]
    r12 = v2905;

    // 0x1411ec2fb: sub r13, rbx
    r13 = v6122;

    // 0x1411ec30a: or rdx, rcx
    rdx = t91;

    // 0x1411ec30d: sete dl
    rdx = t92;

    // 0x1411ec31a: mov rax, r10
    rax = v6016;

    // 0x1411ec31d: mov rdi, r10
    rdi = v6016;

    // 0x1411ec320: xor rax, r8
    rax = t93;

    // 0x1411ec323: imul rax, r8
    rax = t94;

    // 0x1411ec327: mov rcx, rax
    rcx = v6171;

    // 0x1411ec32a: shr rcx, 0x3c
    rcx = t95;

    // 0x1411ec32e: mov r15, rax
    r15 = v6171;

    // 0x1411ec331: shr r15, 0x20
    r15 = t96;

    // 0x1411ec335: shr r15, cl
    r15 = t97;

    // 0x1411ec342: mov r10, qword ptr [rbp - 0x120]
    r10 = v4161;

    // 0x1411ec349: mov r14, qword ptr [rbp - 0x118]
    r14 = v4759;

    // 0x1411ec354: and dl, r12b
    rdx = t98;

    // 0x1411ec357: xor r15, rax
    r15 = t99;

    // 0x1411ec35a: imul r15, r8
    r15 = t100;

    // 0x1411ec35e: xor r15, rsi
    r15 = t101;

    // 0x1411ec371: mov rax, qword ptr [rbp - 0x108]
    rax = v4988;

    // 0x1411ec391: sete r12b
    r12 = t102;

    // 0x1411ec39f: xor rdi, rax
    rdi = t103;

    // 0x1411ec3a2: imul rdi, rax
    rdi = t104;

    // 0x1411ec3a6: mov rcx, rdi
    rcx = v6296;

    // 0x1411ec3a9: shr rcx, 0x3c
    rcx = t105;

    // 0x1411ec3ad: mov r8, rdi
    r8 = v6296;

    // 0x1411ec3b0: shr r8, 0x20
    r8 = t106;

    // 0x1411ec3b4: shr r8, cl
    r8 = t107;

    // 0x1411ec3bd: xor r8, rdi
    r8 = t108;

    // 0x1411ec3c0: imul r8, rax
    r8 = t109;

    // 0x1411ec3c4: xor r8, rsi
    r8 = t110;

    // 0x1411ec3c7: mov rax, r8
    rax = v6345;

    // 0x1411ec3ca: sub rax, r9
    rax = v6352;

    // 0x1411ec3cd: sub rax, r11
    rax = v6354;

    // 0x1411ec3d0: sub rax, r13
    rax = v6362;

    // 0x1411ec3dd: add rcx, rax
    rcx = t111;

    // 0x1411ec3e0: add rbx, qword ptr [rbp - 0xf0]
    rbx = v2950;

    // 0x1411ec3e7: add rbx, r13
    rbx = v6388;

    // 0x1411ec3ee: add rbx, rcx
    rbx = v6396;

    // 0x1411ec3f8: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3015;

    // 0x1411ec3ff: mov r10, qword ptr [rbp - 0x50]
    r10 = v3041;

    // 0x1411ec403: sub rsi, r10
    rsi = t112;

    // 0x1411ec406: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2847;

    // 0x1411ec410: mov r15, qword ptr [rbp - 0x110]
    r15 = v5171;

    // 0x1411ec417: mov rax, r15
    rax = v6456;

    // 0x1411ec41d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5307;

    // 0x1411ec425: sub rax, r10
    rax = t113;

    // 0x1411ec428: sub rax, rcx
    rax = v6473;

    // 0x1411ec42b: sub rsi, rcx
    rsi = v6431;

    // 0x1411ec42e: add rcx, r10
    rcx = v6429;

    // 0x1411ec436: add rcx, rax
    rcx = v6497;

    // 0x1411ec439: sub rsi, rax
    rsi = v6489;

    // 0x1411ec43c: mov rdi, r12
    rdi = v6327;

    // 0x1411ec43f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6132;

    // 0x1411ec443: or rdi, rdx
    rdi = v6527;

    // 0x1411ec44a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5824;

    // 0x1411ec44e: or rbx, qword ptr [rbp - 0x28]
    rbx = v5709;

    // 0x1411ec452: mov rax, rbx
    rax = v6549;

    // 0x1411ec455: or rax, rdi
    rax = v6529;

    // 0x1411ec45c: add rsi, rcx
    rsi = v6509;

    // 0x1411ec469: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3108;

    // 0x1411ec470: and rax, rdi
    rax = t114;

    // 0x1411ec473: add rax, rax
    rax = t115;

    // 0x1411ec480: lea r11, [rdi + r9]
    r11 = t116;

    // 0x1411ec484: mov r14, r11
    r14 = v6598;

    // 0x1411ec487: sub r11, rax
    r11 = t117;

    // 0x1411ec494: and r14, r13
    r14 = t118;

    // 0x1411ec497: mov rcx, rdi
    rcx = v6579;

    // 0x1411ec49a: shr rcx, 0x2a
    rcx = t119;

    // 0x1411ec49e: mov rax, rdi
    rax = v6579;

    // 0x1411ec4a1: shr rax, 0x29
    rax = t120;

    // 0x1411ec4a5: and eax, 0x3c88c7
    rax = t121;

    // 0x1411ec4ad: adc ecx, 0
    rcx = t122;

    // 0x1411ec4b0: and r11, r13
    r11 = t123;

    // 0x1411ec4b6: sbb ecx, eax
    rcx = t124;

    // 0x1411ec4b8: add ecx, 0x1e4463
    rcx = t125;

    // 0x1411ec4be: shl rcx, 0x2a
    rcx = t126;

    // 0x1411ec4c2: or rcx, r11
    rcx = t127;

    // 0x1411ec4c5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3028;

    // 0x1411ec4cc: sub r9, rcx
    r9 = t128;

    // 0x1411ec4cf: mov dil, byte ptr [rbp - 0x60]
    rdi = t129;

    // 0x1411ec4d3: mov eax, edi
    rax = t130;

    // 0x1411ec4d5: or al, byte ptr [rbp - 1]
    rax = t131;

    // 0x1411ec4e3: or r14, rdx
    r14 = v6735;

    // 0x1411ec4e6: or r14, r12
    r14 = v6742;

    // 0x1411ec4e9: or r14, rbx
    r14 = v6749;

    // 0x1411ec4ec: mov rax, r9
    rax = v6711;

    // 0x1411ec4ef: imul rax, r14
    rax = v6763;

    // 0x1411ec4f3: add rax, rcx
    rax = t132;

    // 0x1411ec4fd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5154;

    // 0x1411ec501: sub r10, rcx
    r10 = v6429;

    // 0x1411ec504: imul r10, r14
    r10 = v6790;

    // 0x1411ec508: add r10, rcx
    r10 = v6798;

    // 0x1411ec519: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3054;

    // 0x1411ec54c: mov eax, edi
    rax = t133;

    // 0x1411ec54e: or al, byte ptr [rbp - 2]
    rax = t134;

    // 0x1411ec557: or rdi, r12
    rdi = v6867;

    // 0x1411ec55a: imul r9, rdi
    r9 = v6837;

    // 0x1411ec561: mov rax, r15
    rax = v6456;

    // 0x1411ec574: mov rcx, r15
    rcx = v6456;

    // 0x1411ec588: or rcx, rax
    rcx = v6946;

    // 0x1411ec58b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x1411ec58f: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3069;

    // 0x1411ec596: sub rdx, r15
    rdx = t135;

    // 0x1411ec599: imul rdx, rdi
    rdx = v6964;

    // 0x1411ec59d: add rdx, r15
    rdx = t136;

    // 0x1411ec5a4: sub r15, rcx
    r15 = v6962;

    // 0x1411ec5a7: imul r15, r14
    r15 = v6995;

    // 0x1411ec5ab: add r15, rcx
    r15 = v7003;

    // 0x1411ec5b8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3082;

    // 0x1411ec5c3: mov r10, qword ptr [rbp - 0x128]
    r10 = v4632;

    // 0x1411ec5cd: mov r9, rcx
    r9 = v7025;

    // 0x1411ec5d5: add r10, r9
    r10 = v7023;

    // 0x1411ec5d8: or rbx, qword ptr [rbp - 0x10]
    rbx = v5397;

    // 0x1411ec5f5: add r10, rax
    r10 = v7039;

    // 0x1411ec5f8: sub rdx, rax
    rdx = v7072;

    // 0x1411ec5fb: add rax, r9
    rax = v7035;

    // 0x1411ec5fe: sub rcx, rax
    rcx = v7025;

    // 0x1411ec601: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6132;

    // 0x1411ec609: add r10, rdx
    r10 = v7080;

    // 0x1411ec60c: sub rcx, rdx
    rcx = v7104;

    // 0x1411ec613: add rcx, r10
    rcx = v7118;

    // 0x1411ec616: mov rax, qword ptr [rbp - 0x68]
    rax = v5641;

    // 0x1411ec61a: or rax, qword ptr [rbp - 0x88]
    rax = t137;

    // 0x1411ec621: or rax, qword ptr [rbp - 0x80]
    rax = t138;

    // 0x1411ec625: setne al
    rax = t139;

    // 0x1411ec62c: or al, r9b
    rax = t140;

    // 0x1411ec62f: and r11b, al
    r11 = t141;

    // 0x1411ec632: mov rax, qword ptr [rbp - 0x140]
    rax = v3507;

    // 0x1411ec639: or rax, qword ptr [rbp - 0x148]
    rax = v3427;

    // 0x1411ec64a: mov rax, qword ptr [rbp - 0x90]
    rax = v6408;

    // 0x1411ec659: mov rax, qword ptr [rbp - 0x138]
    rax = v2673;

    // 0x1411ec667: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6769;

    // 0x1411ec672: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6802;

    // 0x1411ec67a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6976;

    // 0x1411ec69a: mov r15, rax
    r15 = v7195;

    // 0x1411ec6a3: movzx ecx, r11b
    rcx = t142;

    // 0x1411ec6aa: and eax, ecx
    rax = t143;

    // 0x1411ec6ac: or rax, qword ptr [rbp - 0x30]
    rax = v7309;

    // 0x1411ec6ba: imul rcx, rax
    rcx = t144;

    // 0x1411ec6c8: add rax, rcx
    rax = t145;

    // 0x1411ec6cb: imul rax, qword ptr [rbp - 0xe0]
    rax = t146;

    // 0x1411ec6da: mov rax, qword ptr [rbp - 0xe8]
    rax = v3015;

    // 0x1411ec6e1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3108;

    // 0x1411ec6e8: sub rcx, rax
    rcx = t147;

    // 0x1411ec6eb: imul rcx, rdi
    rcx = v7358;

    // 0x1411ec6ef: add rcx, rax
    rcx = t148;

    // 0x1411ec6f9: mov rax, qword ptr [rbp - 0xc8]
    rax = v3121;

    // 0x1411ec700: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5188;

    // 0x1411ec704: sub rax, rcx
    rax = v7389;

    // 0x1411ec707: imul rax, r14
    rax = v7393;

    // 0x1411ec70b: add rax, rcx
    rax = v7401;

    // 0x1411ec715: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5029;

    // 0x1411ec71c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5738;

    // 0x1411ec720: sub rsi, rcx
    rsi = t149;

    // 0x1411ec72d: add rax, rsi
    rax = t150;

    // 0x1411ec730: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5709;

    // 0x1411ec738: add rax, rcx
    rax = v7424;

    // 0x1411ec73b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5853;

    // 0x1411ec752: mov r9, qword ptr [rbp - 0x48]
    r9 = v5824;

    // 0x1411ec75a: sub r8, rax
    r8 = t151;

    // 0x1411ec75d: add rax, rcx
    rax = v7452;

    // 0x1411ec760: sub r8, rcx
    r8 = v7486;

    // 0x1411ec774: sub r8, rcx
    r8 = v7502;

    // 0x1411ec781: add rsi, r8
    rsi = t152;

    // 0x1411ec78b: add rax, rcx
    rax = v7542;

    // 0x1411ec79f: add rcx, rsi
    rcx = v7560;

    // 0x1411ec7b3: mov r11, qword ptr [rbp - 0x18]
    r11 = v5307;

    // 0x1411ec7c5: add rcx, rax
    rcx = v7599;

    // 0x1411ec7d7: sub rax, rcx
    rax = v7595;

    // 0x1411ec7da: add rdx, rax
    rdx = v7189;

    // 0x1411ec7e1: sub rax, rdx
    rax = v7615;

    // 0x1411ec7e4: lea rdi, [rax + rsi]
    rdi = v7613;

    // 0x1411ec7ec: sub rax, rdi
    rax = v7635;

    // 0x1411ec7f9: add r8, rax
    r8 = v7657;

    // 0x1411ec800: mov r9, r11
    r9 = v7593;

    // 0x1411ec807: sub rax, r8
    rax = v7649;

    // 0x1411ec80a: add rax, rsi
    rax = v7613;

    // 0x1411ec811: add r9, qword ptr [rbp - 0xd8]
    r9 = v3067;

    // 0x1411ec818: add r9, rcx
    r9 = v7697;

    // 0x1411ec81b: add r9, rdx
    r9 = v7705;

    // 0x1411ec81e: add r9, rdi
    r9 = v7713;

    // 0x1411ec821: add r9, r8
    r9 = v7721;

    // 0x1411ec824: add r9, rax
    r9 = v7729;

    // 0x1411ec837: mov r12, r15
    r12 = v7291;

    // 0x1411ec841: pop rbp
    rbp = v2057;

    // 0x140485858: mov rsp, r12
    rsp = v7763;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6569;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7219;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7232;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7245;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7007;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7138;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v7339;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7370;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7405;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140485868: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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

    // 0x1403f9114: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425ba014: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425ba025: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411eb824: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411eb841: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t237;
    *(uint8_t*)0x7fff001fedde = t238;
    *(uint8_t*)0x7fff001feddd = t239;
    *(uint8_t*)0x7fff001feddc = t240;
    *(uint8_t*)0x7fff001feddb = t241;
    *(uint8_t*)0x7fff001fedda = t242;
    *(uint8_t*)0x7fff001fedd9 = t243;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1411eb856: cmp rax, 0x20
    *(bytes<0>*)<sym> = t244;

    // 0x1411eb85a: mov ecx, r9d
    *(bytes<0>*)<sym> = t245;

    // 0x1411eb85d: adc ecx, 0
    *(bytes<0>*)<sym> = t246;

    // 0x1411eb868: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2847;

    // 0x1411eb87d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa44f600aea52527d;

    // 0x1411eb880: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1411eb890: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa44f600aea52527e;

    // 0x1411eb899: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2905;

    // 0x1411eb8a9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xefb913a5edee2aa0;

    // 0x1411eb8af: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x1411eb8b7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa7;
    *(uint8_t*)0x7fff001fed46 = 0xf2;
    *(uint8_t*)0x7fff001fed45 = 0xdf;
    *(uint8_t*)0x7fff001fed44 = 0x55;
    *(uint8_t*)0x7fff001fed43 = 0x32;
    *(uint8_t*)0x7fff001fed42 = 0xe7;
    *(uint8_t*)0x7fff001fed41 = 0xd5;
    *(uint64_t*)0x7fff001fed40 = v2950;

    // 0x1411eb8c8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xefb913a5edee2a9f;

    // 0x1411eb8ce: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1411eb8d7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2986;

    // 0x1411eb8f1: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t247;
    *(uint8_t*)0x7fff001fed4e = t248;
    *(uint8_t*)0x7fff001fed4d = t249;
    *(uint8_t*)0x7fff001fed4c = t250;
    *(uint8_t*)0x7fff001fed4b = t251;
    *(uint8_t*)0x7fff001fed4a = t252;
    *(uint8_t*)0x7fff001fed49 = t253;
    *(uint64_t*)0x7fff001fed48 = v3015;

    // 0x1411eb8fd: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t254;
    *(uint8_t*)0x7fff001fed8e = t255;
    *(uint8_t*)0x7fff001fed8d = t256;
    *(uint8_t*)0x7fff001fed8c = t257;
    *(uint8_t*)0x7fff001fed8b = t258;
    *(uint8_t*)0x7fff001fed8a = t259;
    *(uint8_t*)0x7fff001fed89 = t260;
    *(uint64_t*)0x7fff001fed88 = v3028;

    // 0x1411eb909: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t261;
    *(uint8_t*)0x7fff001fede6 = t262;
    *(uint8_t*)0x7fff001fede5 = t263;
    *(uint8_t*)0x7fff001fede4 = t264;
    *(uint8_t*)0x7fff001fede3 = t265;
    *(uint8_t*)0x7fff001fede2 = t266;
    *(uint8_t*)0x7fff001fede1 = t267;
    *(uint64_t*)0x7fff001fede0 = v3041;

    // 0x1411eb915: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3054;

    // 0x1411eb92c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t268;
    *(uint8_t*)0x7fff001fed7e = t269;
    *(uint8_t*)0x7fff001fed7d = t270;
    *(uint8_t*)0x7fff001fed7c = t271;
    *(uint8_t*)0x7fff001fed7b = t272;
    *(uint8_t*)0x7fff001fed7a = t273;
    *(uint8_t*)0x7fff001fed79 = t274;
    *(uint64_t*)0x7fff001fed78 = v3069;

    // 0x1411eb93b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3082;

    // 0x1411eb94a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t275;
    *(uint8_t*)0x7fff001fed56 = t276;
    *(uint8_t*)0x7fff001fed55 = t277;
    *(uint8_t*)0x7fff001fed54 = t278;
    *(uint8_t*)0x7fff001fed53 = t279;
    *(uint8_t*)0x7fff001fed52 = t280;
    *(uint8_t*)0x7fff001fed51 = t281;
    *(uint64_t*)0x7fff001fed50 = v3095;

    // 0x1411eb959: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t282;
    *(uint8_t*)0x7fff001fed96 = t283;
    *(uint8_t*)0x7fff001fed95 = t284;
    *(uint8_t*)0x7fff001fed94 = t285;
    *(uint8_t*)0x7fff001fed93 = t286;
    *(uint8_t*)0x7fff001fed92 = t287;
    *(uint8_t*)0x7fff001fed91 = t288;
    *(uint64_t*)0x7fff001fed90 = v3108;

    // 0x1411eb968: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t289;
    *(uint8_t*)0x7fff001fed6e = t290;
    *(uint8_t*)0x7fff001fed6d = t291;
    *(uint8_t*)0x7fff001fed6c = t292;
    *(uint8_t*)0x7fff001fed6b = t293;
    *(uint8_t*)0x7fff001fed6a = t294;
    *(uint8_t*)0x7fff001fed69 = t295;
    *(uint64_t*)0x7fff001fed68 = v3121;

    // 0x1411eb97a: cmp rdx, 0x28
    *(bytes<0>*)<sym> = t296;

    // 0x1411eb981: adc eax, 0
    *(bytes<0>*)<sym> = t297;

    // 0x1411eb9b3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t298;
    *(uint8_t*)0x7fff001fedf6 = t299;
    *(uint8_t*)0x7fff001fedf5 = t300;
    *(uint8_t*)0x7fff001fedf4 = t301;
    *(uint8_t*)0x7fff001fedf3 = t302;
    *(uint8_t*)0x7fff001fedf2 = t303;
    *(uint8_t*)0x7fff001fedf1 = t304;
    *(uint64_t*)0x7fff001fedf0 = v3213;

    // 0x1411eba13: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3248;

    // 0x1411eba3f: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3304;

    // 0x1411eba65: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3427;

    // 0x1411ebaac: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3507;

    // 0x1411ebb06: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3621;

    // 0x1411ebb31: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t305;
    *(uint8_t*)0x7fff001fedb6 = t306;
    *(uint8_t*)0x7fff001fedb5 = t307;
    *(uint8_t*)0x7fff001fedb4 = t308;
    *(uint8_t*)0x7fff001fedb3 = t309;
    *(uint8_t*)0x7fff001fedb2 = t310;
    *(uint8_t*)0x7fff001fedb1 = t311;
    *(uint64_t*)0x7fff001fedb0 = v3675;

    // 0x1411ebb43: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t312;
    *(uint8_t*)0x7fff001fedc6 = t313;
    *(uint8_t*)0x7fff001fedc5 = t314;
    *(uint8_t*)0x7fff001fedc4 = t315;
    *(uint8_t*)0x7fff001fedc3 = t316;
    *(uint8_t*)0x7fff001fedc2 = t317;
    *(uint8_t*)0x7fff001fedc1 = t318;
    *(uint64_t*)0x7fff001fedc0 = v3708;

    // 0x1411ebb4b: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3529;

    // 0x1411ebb59: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3067;

    // 0x1411ebb66: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x3b;
    *(uint8_t*)0x7fff001fed36 = 0x33;
    *(uint8_t*)0x7fff001fed35 = 0x4e;
    *(uint8_t*)0x7fff001fed34 = 0xf6;
    *(uint8_t*)0x7fff001fed33 = 0x68;
    *(uint8_t*)0x7fff001fed32 = 0x3b;
    *(uint8_t*)0x7fff001fed31 = 0x71;
    *(uint64_t*)0x7fff001fed30 = v3777;

    // 0x1411ebbb7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3856;

    // 0x1411ebbd8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3894;

    // 0x1411ebbf9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3932;

    // 0x1411ebc34: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3989;

    // 0x1411ebcbb: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x28;
    *(uint8_t*)0x7fff001fed16 = 0x46;
    *(uint8_t*)0x7fff001fed15 = 0xc6;
    *(uint8_t*)0x7fff001fed14 = 0xb8;
    *(uint8_t*)0x7fff001fed13 = 0x50;
    *(uint8_t*)0x7fff001fed12 = 0xe6;
    *(uint8_t*)0x7fff001fed11 = 0xcb;
    *(uint64_t*)0x7fff001fed10 = v4161;

    // 0x1411ebcfd: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x1411ebd5b: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4370;

    // 0x1411ebd67: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4387;

    // 0x1411ebd73: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4404;

    // 0x1411ebd7f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4421;

    // 0x1411ebd94: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4448;

    // 0x1411ebdc7: cmp r15, r13
    *(bytes<0>*)<sym> = v4222;

    // 0x1411ebdcd: cmp r9, r13
    *(bytes<0>*)<sym> = v4476;

    // 0x1411ebde8: cmp r8, r12
    *(bytes<0>*)<sym> = v4492;

    // 0x1411ebdf1: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ebe32: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x4;
    *(uint8_t*)0x7fff001fed0e = 0x74;
    *(uint8_t*)0x7fff001fed0d = 0x9e;
    *(uint8_t*)0x7fff001fed0c = 0x42;
    *(uint8_t*)0x7fff001fed0b = 0x42;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0x59;
    *(uint64_t*)0x7fff001fed08 = v4632;

    // 0x1411ebe6e: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x4;
    *(uint8_t*)0x7fff001fed1e = 0x74;
    *(uint8_t*)0x7fff001fed1d = 0x9e;
    *(uint8_t*)0x7fff001fed1c = 0x42;
    *(uint8_t*)0x7fff001fed1b = 0x42;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0x59;
    *(uint64_t*)0x7fff001fed18 = v4759;

    // 0x1411ebf34: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4988;

    // 0x1411ebf4a: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0xfe;
    *(uint8_t*)0x7fff001fed86 = 0xe3;
    *(uint8_t*)0x7fff001fed85 = 0x4;
    *(uint8_t*)0x7fff001fed84 = 0xfc;
    *(uint32_t*)0x7fff001fed84 = 0xfee304fc;

    // 0x1411ebf53: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x2b;
    *(uint8_t*)0x7fff001fed06 = 0xa0;
    *(uint8_t*)0x7fff001fed05 = 0x94;
    *(uint8_t*)0x7fff001fed04 = 0x86;
    *(uint8_t*)0x7fff001fed03 = 0x9c;
    *(uint8_t*)0x7fff001fed02 = 0x6b;
    *(uint8_t*)0x7fff001fed01 = 0x3f;
    *(uint64_t*)0x7fff001fed00 = v5029;

    // 0x1411ebfa9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6b5074ca32e02499;

    // 0x1411ebfc0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5154;

    // 0x1411ebfd9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5171;

    // 0x1411ebff5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5188;

    // 0x1411ec001: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7fff001fed3f = t319;
    *(uint8_t*)0x7fff001fed3e = t320;
    *(uint8_t*)0x7fff001fed3d = t321;
    *(uint8_t*)0x7fff001fed3c = t322;
    *(uint8_t*)0x7fff001fed3b = t323;
    *(uint8_t*)0x7fff001fed3a = t324;
    *(uint8_t*)0x7fff001fed39 = t325;
    *(uint64_t*)0x7fff001fed38 = v5201;

    // 0x1411ec00d: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7fff001fed3f = t326;
    *(uint8_t*)0x7fff001fed3e = t327;
    *(uint8_t*)0x7fff001fed3d = t328;
    *(uint8_t*)0x7fff001fed3c = t329;
    *(uint8_t*)0x7fff001fed3b = t330;
    *(uint8_t*)0x7fff001fed3a = t331;
    *(uint8_t*)0x7fff001fed39 = t332;
    *(uint64_t*)0x7fff001fed38 = v5216;

    // 0x1411ec01c: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7fff001fed3f = t333;
    *(uint8_t*)0x7fff001fed3e = t334;
    *(uint8_t*)0x7fff001fed3d = t335;
    *(uint8_t*)0x7fff001fed3c = t336;
    *(uint8_t*)0x7fff001fed3b = t337;
    *(uint8_t*)0x7fff001fed3a = t338;
    *(uint8_t*)0x7fff001fed39 = t339;
    *(uint64_t*)0x7fff001fed38 = v5231;

    // 0x1411ec02b: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7fff001fed3f = t340;
    *(uint8_t*)0x7fff001fed3e = t341;
    *(uint8_t*)0x7fff001fed3d = t342;
    *(uint8_t*)0x7fff001fed3c = t343;
    *(uint8_t*)0x7fff001fed3b = t344;
    *(uint8_t*)0x7fff001fed3a = t345;
    *(uint8_t*)0x7fff001fed39 = t346;
    *(uint64_t*)0x7fff001fed38 = v5246;

    // 0x1411ec068: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5307;

    // 0x1411ec0ac: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5397;

    // 0x1411ec0d3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t347;
    *(uint8_t*)0x7fff001fedae = t348;
    *(uint8_t*)0x7fff001fedad = t349;
    *(uint8_t*)0x7fff001fedac = t350;
    *(uint8_t*)0x7fff001fedab = t351;
    *(uint8_t*)0x7fff001fedaa = t352;
    *(uint8_t*)0x7fff001feda9 = t353;
    *(uint64_t*)0x7fff001feda8 = v5445;

    // 0x1411ec11f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t354;
    *(uint8_t*)0x7fff001fedb6 = t355;
    *(uint8_t*)0x7fff001fedb5 = t356;
    *(uint8_t*)0x7fff001fedb4 = t357;
    *(uint8_t*)0x7fff001fedb3 = t358;
    *(uint8_t*)0x7fff001fedb2 = t359;
    *(uint8_t*)0x7fff001fedb1 = t360;
    *(uint64_t*)0x7fff001fedb0 = v5539;

    // 0x1411ec154: mov qword ptr [rdx + r14], rcx
    *(uint8_t*)0x7fff001fed3f = 0x9c;
    *(uint8_t*)0x7fff001fed3e = 0xf5;
    *(uint8_t*)0x7fff001fed3d = 0x85;
    *(uint8_t*)0x7fff001fed3c = 0x95;
    *(uint64_t*)0x7fff001fed38 = v5599;

    // 0x1411ec172: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t361;
    *(uint8_t*)0x7fff001fedce = t362;
    *(uint8_t*)0x7fff001fedcd = t363;
    *(uint8_t*)0x7fff001fedcc = t364;
    *(uint8_t*)0x7fff001fedcb = t365;
    *(uint8_t*)0x7fff001fedca = t366;
    *(uint8_t*)0x7fff001fedc9 = t367;
    *(uint64_t*)0x7fff001fedc8 = v5641;

    // 0x1411ec19f: and r8d, r12d
    *(bytes<0>*)<sym> = t368;

    // 0x1411ec1a5: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5709;

    // 0x1411ec1b3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t369;
    *(uint8_t*)0x7fff001fedbe = t370;
    *(uint8_t*)0x7fff001fedbd = t371;
    *(uint8_t*)0x7fff001fedbc = t372;
    *(uint8_t*)0x7fff001fedbb = t373;
    *(uint8_t*)0x7fff001fedba = t374;
    *(uint8_t*)0x7fff001fedb9 = t375;
    *(uint64_t*)0x7fff001fedb8 = v5738;

    // 0x1411ec1fa: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5824;

    // 0x1411ec20c: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xdc;
    *(uint8_t*)0x7fff001fed9e = 0xe3;
    *(uint8_t*)0x7fff001fed9d = 0x81;
    *(uint8_t*)0x7fff001fed9c = 0xb2;
    *(uint8_t*)0x7fff001fed9b = 0x96;
    *(uint8_t*)0x7fff001fed9a = 0x90;
    *(uint8_t*)0x7fff001fed99 = 0xd5;
    *(uint64_t*)0x7fff001fed98 = v5853;

    // 0x1411ec302: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6132;

    // 0x1411ec350: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff00f = 0x4;
    *(uint8_t*)0x7fff001ff00e = 0x74;
    *(uint8_t*)0x7fff001ff00d = 0x9e;
    *(uint8_t*)0x7fff001ff00c = 0x42;
    *(uint8_t*)0x7fff001ff00b = 0x42;
    *(uint8_t*)0x7fff001ff00a = 0x1f;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v6204;

    // 0x1411ec36e: cmp r15, rax
    *(bytes<0>*)<sym> = t376;

    // 0x1411ec385: mov dword ptr [rax + r8], ecx
    *(uint8_t*)0x7fff001fed3b = 0xfe;
    *(uint8_t*)0x7fff001fed3a = 0xe3;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint32_t*)0x7fff001fed38 = 0xfee304fc;

    // 0x1411ec38d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0xfe;
    *(uint8_t*)0x7fff001fedfa = 0xe3;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v6272;

    // 0x1411ec3f1: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0xa7;
    *(uint8_t*)0x7fff001feda6 = 0xf2;
    *(uint8_t*)0x7fff001feda5 = 0xdf;
    *(uint8_t*)0x7fff001feda4 = 0x55;
    *(uint8_t*)0x7fff001feda3 = 0x32;
    *(uint8_t*)0x7fff001feda2 = 0xe7;
    *(uint8_t*)0x7fff001feda1 = 0xd5;
    *(uint64_t*)0x7fff001feda0 = v6408;

    // 0x1411ec446: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6529;

    // 0x1411ec4a5: and eax, 0x3c88c7
    *(bytes<0>*)<sym> = t377;

    // 0x1411ec4aa: cmp r14, r9
    *(bytes<0>*)<sym> = t378;

    // 0x1411ec4ad: adc ecx, 0
    *(bytes<0>*)<sym> = t379;

    // 0x1411ec4b3: cmp r14, r11
    *(bytes<0>*)<sym> = t380;

    // 0x1411ec4b6: sbb ecx, eax
    *(bytes<0>*)<sym> = t381;

    // 0x1411ec4b8: add ecx, 0x1e4463
    *(bytes<0>*)<sym> = t382;

    // 0x1411ec4d3: mov eax, edi
    *(bytes<0>*)<sym> = t383;

    // 0x1411ec4f6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t384;
    *(uint8_t*)0x7fff001fed8e = t385;
    *(uint8_t*)0x7fff001fed8d = t386;
    *(uint8_t*)0x7fff001fed8c = t387;
    *(uint8_t*)0x7fff001fed8b = t388;
    *(uint8_t*)0x7fff001fed8a = t389;
    *(uint8_t*)0x7fff001fed89 = t390;
    *(uint64_t*)0x7fff001fed88 = v6769;

    // 0x1411ec50b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t391;
    *(uint8_t*)0x7fff001fede6 = t392;
    *(uint8_t*)0x7fff001fede5 = t393;
    *(uint8_t*)0x7fff001fede4 = t394;
    *(uint8_t*)0x7fff001fede3 = t395;
    *(uint8_t*)0x7fff001fede2 = t396;
    *(uint8_t*)0x7fff001fede1 = t397;
    *(uint64_t*)0x7fff001fede0 = v6802;

    // 0x1411ec54c: mov eax, edi
    *(bytes<0>*)<sym> = t383;

    // 0x1411ec5a0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t398;
    *(uint8_t*)0x7fff001fedde = t399;
    *(uint8_t*)0x7fff001feddd = t400;
    *(uint8_t*)0x7fff001feddc = t401;
    *(uint8_t*)0x7fff001feddb = t402;
    *(uint8_t*)0x7fff001fedda = t403;
    *(uint8_t*)0x7fff001fedd9 = t404;
    *(uint64_t*)0x7fff001fedd8 = v6976;

    // 0x1411ec660: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = 0xb5;
    *(uint8_t*)0x7fff001fee46 = 0x10;
    *(uint8_t*)0x7fff001fee45 = 0x72;
    *(uint8_t*)0x7fff001fee44 = 0x3d;
    *(uint8_t*)0x7fff001fee43 = 0x80;
    *(uint8_t*)0x7fff001fee42 = 0x7a;
    *(uint8_t*)0x7fff001fee41 = 0xdb;
    *(uint64_t*)0x7fff001fee40 = v7193;

    // 0x1411ec663: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
    *(uint64_t*)0x7fff001fee48 = v6569;

    // 0x1411ec66e: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t412;
    *(uint8_t*)0x7fff001fee76 = t413;
    *(uint8_t*)0x7fff001fee75 = t414;
    *(uint8_t*)0x7fff001fee74 = t415;
    *(uint8_t*)0x7fff001fee73 = t416;
    *(uint8_t*)0x7fff001fee72 = t417;
    *(uint8_t*)0x7fff001fee71 = t418;
    *(uint64_t*)0x7fff001fee70 = v7219;

    // 0x1411ec676: mov qword ptr [rax + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t419;
    *(uint8_t*)0x7fff001fee96 = t420;
    *(uint8_t*)0x7fff001fee95 = t421;
    *(uint8_t*)0x7fff001fee94 = t422;
    *(uint8_t*)0x7fff001fee93 = t423;
    *(uint8_t*)0x7fff001fee92 = t424;
    *(uint8_t*)0x7fff001fee91 = t425;
    *(uint64_t*)0x7fff001fee90 = v7232;

    // 0x1411ec67e: mov qword ptr [rax + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t426;
    *(uint8_t*)0x7fff001feece = t427;
    *(uint8_t*)0x7fff001feecd = t428;
    *(uint8_t*)0x7fff001feecc = t429;
    *(uint8_t*)0x7fff001feecb = t430;
    *(uint8_t*)0x7fff001feeca = t431;
    *(uint8_t*)0x7fff001feec9 = t432;
    *(uint64_t*)0x7fff001feec8 = v7245;

    // 0x1411ec685: mov qword ptr [rax + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6885;

    // 0x1411ec68c: mov qword ptr [rax + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t433;
    *(uint8_t*)0x7fff001fef2e = t434;
    *(uint8_t*)0x7fff001fef2d = t435;
    *(uint8_t*)0x7fff001fef2c = t436;
    *(uint8_t*)0x7fff001fef2b = t437;
    *(uint8_t*)0x7fff001fef2a = t438;
    *(uint8_t*)0x7fff001fef29 = t439;
    *(uint64_t*)0x7fff001fef28 = v7007;

    // 0x1411ec693: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x4;
    *(uint8_t*)0x7fff001fef36 = 0x74;
    *(uint8_t*)0x7fff001fef35 = 0x9e;
    *(uint8_t*)0x7fff001fef34 = 0x42;
    *(uint8_t*)0x7fff001fef33 = 0x42;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0x59;
    *(uint64_t*)0x7fff001fef30 = v7138;

    // 0x1411ec6a3: movzx ecx, r11b
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x1411ec6aa: and eax, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x1411ec6d3: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t443;
    *(uint8_t*)0x7fff001fef96 = t444;
    *(uint8_t*)0x7fff001fef95 = t445;
    *(uint8_t*)0x7fff001fef94 = t446;
    *(uint8_t*)0x7fff001fef93 = t447;
    *(uint8_t*)0x7fff001fef92 = t448;
    *(uint8_t*)0x7fff001fef91 = t449;
    *(uint64_t*)0x7fff001fef90 = v7339;

    // 0x1411ec6f2: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t450;
    *(uint8_t*)0x7fff001fef9e = t451;
    *(uint8_t*)0x7fff001fef9d = t452;
    *(uint8_t*)0x7fff001fef9c = t453;
    *(uint8_t*)0x7fff001fef9b = t454;
    *(uint8_t*)0x7fff001fef9a = t455;
    *(uint8_t*)0x7fff001fef99 = t456;
    *(uint64_t*)0x7fff001fef98 = v7370;

    // 0x1411ec70e: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
    *(uint64_t*)0x7fff001fefb0 = v7405;

    // 0x1411ec7a2: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x29;
    *(uint8_t*)0x7fff001fefde = 0xa8;
    *(uint8_t*)0x7fff001fefdd = 0x52;
    *(uint8_t*)0x7fff001fefdc = 0x84;
    *(uint8_t*)0x7fff001fefdb = 0x7d;
    *(uint8_t*)0x7fff001fefda = 0xb7;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v7572;

    // 0x14048585b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x140485860;

    // 0x140485868: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x14048586c;

    // 0x4749e42421f7074: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = 0xc4;
```
