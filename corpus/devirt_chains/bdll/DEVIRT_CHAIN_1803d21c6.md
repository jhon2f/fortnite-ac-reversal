# Devirtualized pseudocode — chain bdll_1803d21c6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d21c6` |
| seed | `0x3aca3029c5907080` |
| insns_emulated | `3943` |
| expected_insns | `1299` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed39488c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1285 |
| raw mem_writes | 6407 |
| stmts after lifting | 2742 |
| constant-only writes before fold | 1703 |
| constant-only writes after fold  | 1703 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 1014 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.80 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x8a4e753cbffe7114
   r13 = 0x90ee114c7adda13d
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed39488ca
```

## CSE common sub-expressions

```
    t1 = zext<?>(v5436)
    t2 = (v5441 ^ v5439)
    t3 = (v5443 * v5439)
    t4 = (v5471 >> 0x1a)
    t5 = (v5492 >> 0x20)
    t6 = zext<?>(v5501)
    t7 = (v5494 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
    t8 = (v5513 ^ v5511)
    t9 = (v5515 * v5511)
   t10 = (v5526 >> 0x1a)
   t11 = (v5547 >> 0x20)
   t12 = zext<?>(v5556)
   t13 = (v5549 >> (zext<64>(extract<7:0>(v5530)) & 0x3f))
   t14 = (v5504 ^ v5450)
   t15 = (v5566 * v5439)
   t16 = (v5559 ^ v5522)
   t17 = (v5601 ^ v5586)
   t18 = (v5603 * v5586)
   t19 = (v5614 >> 0x1a)
   t20 = (v5584 * v5511)
   t21 = (v5573 ^ v5625)
   t22 = (v5636 >> 0x20)
   t23 = zext<?>(v5645)
   t24 = (v5638 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
   t25 = (v5655 ^ v5629)
   t26 = (v5648 ^ v5610)
   t27 = (v5664 * v5586)
   t28 = (v5671 ^ v5625)
   t29 = (v5695 ^ v5675)
   t30 = (v5697 | v5657)
   t31 = concat(0x0, ((v5728 == 1) ? 0x1 : 0x0))
   t32 = (v5588 ^ v5732)
   t33 = (v5734 * v5732)
   t34 = (v5745 >> 0x1a)
   t35 = (v5756 >> 0x20)
   t36 = zext<?>(v5765)
   t37 = (v5758 >> (zext<64>(extract<7:0>(v5749)) & 0x3f))
   t38 = (v5768 ^ v5741)
   t39 = (v5775 * v5732)
   t40 = (v5782 ^ v5682)
   t41 = concat(0x0, ((v5801 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v5807)
   t43 = (v5539 * v5808)
   t44 = (v5826 + v5708)
   t45 = (v5981 * v3334)
   t46 = (v5989 ^ v5987)
   t47 = (v5991 * v5987)
   t48 = (v6002 >> 0x1a)
   t49 = (v6028 >> 0x20)
   t50 = zext<?>(v6037)
   t51 = (v6030 >> (zext<64>(extract<7:0>(v6006)) & 0x3f))
   t52 = (v6060 ^ v6058)
   t53 = (v6062 * v6058)
   t54 = (v6073 >> 0x1a)
   t55 = (v6040 ^ v5998)
   t56 = (v6101 >> 0x20)
   t57 = zext<?>(v6110)
   t58 = (v6103 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t59 = (v6094 * v5987)
   t60 = (v6113 ^ v6069)
   t61 = (v6124 * v6058)
   t62 = (v6137 ^ v6135)
   t63 = (v6139 * v6135)
   t64 = (v6150 >> 0x1a)
   t65 = (v6120 ^ v6131)
   t66 = (v6168 >> 0x20)
   t67 = zext<?>(v6177)
   t68 = (v6170 >> (zext<64>(extract<7:0>(v6154)) & 0x3f))
   t69 = (v6187 ^ v6161)
   t70 = (v6180 ^ v6146)
   t71 = (v6196 * v6135)
   t72 = (v6203 ^ v6131)
   t73 = (v6214 ^ v6207)
   t74 = (v6216 | v6189)
   t75 = concat(extract<63:8>(v6161), ((v6285 == 1) ? 0x1 : 0x0))
   t76 = (v6291 ^ v6289)
   t77 = (v6293 * v6289)
   t78 = (v6304 >> 0x1a)
   t79 = (v6315 >> 0x20)
   t80 = zext<?>(v6324)
   t81 = (v6317 >> (zext<64>(extract<7:0>(v6308)) & 0x3f))
   t82 = (v6327 ^ v6300)
   t83 = (v6334 * v6289)
   t84 = (v6341 ^ v6131)
   t85 = concat(0x0, ((v6376 == 1) ? 0x1 : 0x0))
   t86 = (v5983 ^ v6382)
   t87 = (v6384 * v6382)
   t88 = (v6395 >> 0x1a)
   t89 = (v6406 >> 0x20)
   t90 = zext<?>(v6415)
   t91 = (v6408 >> (zext<64>(extract<7:0>(v6399)) & 0x3f))
   t92 = (v6418 ^ v6391)
   t93 = (v6434 * v6382)
   t94 = (v6441 ^ v6131)
   t95 = (v6470 ^ v6468)
   t96 = (v6472 * v6468)
   t97 = (v6483 >> 0x1a)
   t98 = (v6494 + v6460)
   t99 = (v6513 >> 0x20)
  t100 = zext<?>(v6522)
  t101 = (v6515 >> (zext<64>(extract<7:0>(v6487)) & 0x3f))
  t102 = (v6525 ^ v6479)
  t103 = (v6532 * v6468)
  t104 = (v6539 ^ v5625)
  t105 = (v6613 + v6575)
  t106 = (v7100 * v7082)
  t107 = (v7131 * v7082)
  t108 = -(v7082)
  t109 = (v7274 + v7281)
  t110 = (v7393 + v7281)
  t111 = (v7481 - v7483)
  t112 = zext<?>(v7585)
  t113 = zext<?>(v7588)
  t114 = zext<?>(v7596)
  t115 = zext<?>(v7601)
  t116 = zext<?>(v7609)
  t117 = zext<?>(v7618)
  t118 = zext<?>(v7621)
  t119 = zext<?>(v7630)
  t120 = concat(0x0, ((v7647 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (((~(v7664) & ~(v7668)) == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v7672)
  t123 = zext<?>(v7675)
  t124 = (v7676 << 0x1c)
  t125 = (v7631 | v7686)
  t126 = zext<?>(v7700)
  t127 = (v7708 >> 0x1c)
  t128 = zext<?>(v7717)
  t129 = zext<?>(v7720)
  t130 = concat(0xfffff, ((v7726 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((v7647 == 1) ? 0x1 : 0x0) & ((v7726 == 1) ? 0x1 : 0x0)))
  t132 = concat(0x17d4b5a33f80a8, (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v7801)
  t134 = zext<?>(v7810)
  t135 = concat(extract<63:8>(v7811), ((v7824 == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, ((((~(v7664) & ~(v7668)) == 1) ? 0x1 : 0x0) & ((v7824 == 1) ? 0x1 : 0x0)))
  t137 = concat(0x0, (((((~(v7664) & ~(v7668)) == 1) ? 0x1 : 0x0) & ((v7824 == 1) ? 0x1 : 0x0)) | (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)))
  t138 = concat(0x17391dac5295, (0x9d * zext<16>((((((~(v7664) & ~(v7668)) == 1) ? 0x1 : 0x0) & ((v7824 == 1) ? 0x1 : 0x0)) | (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)))))
  t139 = concat(extract<63:8>(v7842), (extract<7:0>((0x9d * zext<16>((((((~(v7664) & ~(v7668)) == 1) ? 0x1 : 0x0) & ((v7824 == 1) ? 0x1 : 0x0)) | (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0))))) + (((v7647 == 1) ? 0x1 : 0x0) & ((v7726 == 1) ? 0x1 : 0x0))))
  t140 = (v7854 & v7693)
  t141 = zext<?>(v7864)
  t142 = (v7865 << 0x38)
  t143 = (v7856 | v7867)
  t144 = (v7881 * v7874)
  t145 = (v7883 - v7887)
  t146 = (v7583 - v7903)
  t147 = (v7960 - v7958)
  t148 = -(v7958)
  t149 = (v8047 + v8030)
  t150 = (v8030 + v8015)
  t151 = (v8319 * v8293)
  t152 = -(v8293)
  t153 = (v7391 + v8355)
  t154 = (v8406 + v8355)
  t155 = (v8391 + v8355)
  t156 = (v8539 * v8541)
  t157 = (v8553 * v8551)
  t158 = (v8555 + v8543)
  t159 = (v8547 * v8537)
  t160 = (v8571 * v8541)
  t161 = (v8541 * v8551)
  t162 = (v8573 + v8567)
  t163 = (v8577 + v8567)
  t164 = (v9051 + v6543)
  t165 = (v9508 * v9506)
  t166 = (v9514 >> 0x20)
  t167 = (v9523 >> 0x3c)
  t168 = (v9516 >> (zext<64>(extract<7:0>(v9525)) & 0x3f))
  t169 = (v9532 ^ v9510)
  t170 = (v9543 * v9506)
  t171 = (v9552 ^ v9490)
  t172 = (v9582 * v9504)
  t173 = -(v9584)
  t174 = (v9611 * v9556)
  t175 = -(v9613)
  t176 = (v9629 * v9556)
  t177 = -(v9631)
  t178 = (v9658 * v9502)
  t179 = -(v9660)
  t180 = (v9550 * v9556)
  t181 = (v9541 ^ v9490)
  t182 = (v9680 ^ v9676)
  t183 = (v9694 * v9500)
  t184 = (v9700 - v9696)
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2247)
  t242 = extract<55:48>(v2247)
  t243 = extract<47:40>(v2247)
  t244 = extract<39:32>(v2247)
  t245 = extract<31:24>(v2247)
  t246 = extract<23:16>(v2247)
  t247 = extract<15:8>(v2247)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v3334)
  t270 = extract<55:48>(v3334)
  t271 = extract<47:40>(v3334)
  t272 = extract<39:32>(v3334)
  t273 = extract<31:24>(v3334)
  t274 = extract<23:16>(v3334)
  t275 = extract<15:8>(v3334)
  t276 = extract<63:56>(v3347)
  t277 = extract<55:48>(v3347)
  t278 = extract<47:40>(v3347)
  t279 = extract<39:32>(v3347)
  t280 = extract<31:24>(v3347)
  t281 = extract<23:16>(v3347)
  t282 = extract<15:8>(v3347)
  t283 = extract<63:56>(v3360)
  t284 = extract<55:48>(v3360)
  t285 = extract<47:40>(v3360)
  t286 = extract<39:32>(v3360)
  t287 = extract<31:24>(v3360)
  t288 = extract<23:16>(v3360)
  t289 = extract<15:8>(v3360)
  t290 = extract<63:56>(v3386)
  t291 = extract<55:48>(v3386)
  t292 = extract<47:40>(v3386)
  t293 = extract<39:32>(v3386)
  t294 = extract<31:24>(v3386)
  t295 = extract<23:16>(v3386)
  t296 = extract<15:8>(v3386)
  t297 = extract<63:56>(v3412)
  t298 = extract<55:48>(v3412)
  t299 = extract<47:40>(v3412)
  t300 = extract<39:32>(v3412)
  t301 = extract<31:24>(v3412)
  t302 = extract<23:16>(v3412)
  t303 = extract<15:8>(v3412)
  t304 = extract<63:56>(v3451)
  t305 = extract<55:48>(v3451)
  t306 = extract<47:40>(v3451)
  t307 = extract<39:32>(v3451)
  t308 = extract<31:24>(v3451)
  t309 = extract<23:16>(v3451)
  t310 = extract<15:8>(v3451)
  t311 = zext<?>(v3370)
  t312 = extract<31:0>(v5475)
  t313 = extract<31:0>(v5530)
  t314 = extract<63:56>(v5437)
  t315 = extract<55:48>(v5437)
  t316 = extract<47:40>(v5437)
  t317 = extract<39:32>(v5437)
  t318 = extract<31:24>(v5436)
  t319 = extract<23:16>(v5436)
  t320 = extract<15:8>(v5436)
  t321 = extract<31:0>(v5618)
  t322 = extract<63:56>(v5625)
  t323 = extract<55:48>(v5625)
  t324 = extract<47:40>(v5625)
  t325 = extract<39:32>(v5625)
  t326 = extract<31:24>(v5625)
  t327 = extract<23:16>(v5625)
  t328 = extract<15:8>(v5625)
  t329 = extract<31:0>(v5749)
  t330 = (v5786 - v5793)
  t331 = (extract<31:0>(v5805) & extract<31:0>(v5730))
  t332 = extract<63:56>(v5808)
  t333 = extract<55:48>(v5808)
  t334 = extract<47:40>(v5808)
  t335 = extract<39:32>(v5808)
  t336 = extract<31:24>(v5807)
  t337 = extract<23:16>(v5807)
  t338 = extract<15:8>(v5807)
  t339 = extract<31:0>(v6006)
  t340 = extract<31:0>(v6077)
  t341 = extract<31:0>(v6154)
  t342 = extract<31:0>(v6308)
  t343 = (v6354 - v6361)
  t344 = extract<31:0>(v6399)
  t345 = extract<31:0>(v6487)
  t346 = extract<63:56>(v6543)
  t347 = extract<55:48>(v6543)
  t348 = extract<47:40>(v6543)
  t349 = extract<39:32>(v6543)
  t350 = extract<31:24>(v6543)
  t351 = extract<23:16>(v6543)
  t352 = extract<15:8>(v6543)
  t353 = extract<31:0>(v7583)
  t354 = (v7585 | 0xff)
  t355 = extract<31:0>((v7583 + v7581))
  t356 = (v7596 & 0xfffffff)
  t357 = -(v7588)
  t358 = extract<31:0>((v7583 + v7610))
  t359 = (v7618 + 0xff)
  t360 = (v7621 & 0xfffffff)
  t361 = (v7601 - 0xff)
  t362 = (v7630 - v7601)
  t363 = extract<31:0>(v7653)
  t364 = (v7672 - extract<31:0>(v7670))
  t365 = (v7675 & 0xfffffff)
  t366 = extract<31:0>((v7653 + v7710))
  t367 = (v7717 & 0xfffffff)
  t368 = (v7700 - v7720)
  t369 = extract<63:56>(v7473)
  t370 = extract<55:48>(v7473)
  t371 = extract<47:40>(v7473)
  t372 = extract<39:32>(v7473)
  t373 = extract<31:24>(v7473)
  t374 = extract<23:16>(v7473)
  t375 = extract<15:8>(v7473)
  t376 = (extract<31:0>(v7710) + extract<31:0>(v7670))
  t377 = -(v7801)
  t378 = (v7810 & 0xfffffff)
  t379 = (extract<7:0>((0x9d * zext<16>((((((~(v7664) & ~(v7668)) == 1) ? 0x1 : 0x0) & ((v7824 == 1) ? 0x1 : 0x0)) | (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0))))) + (((v7647 == 1) ? 0x1 : 0x0) & ((v7726 == 1) ? 0x1 : 0x0)))
  t380 = zext<?>(v7863)
  t381 = extract<63:56>(v8129)
  t382 = extract<55:48>(v8129)
  t383 = extract<47:40>(v8129)
  t384 = extract<39:32>(v8129)
  t385 = extract<31:24>(v8129)
  t386 = extract<23:16>(v8129)
  t387 = extract<15:8>(v8129)
  t388 = extract<63:56>(v8518)
  t389 = extract<55:48>(v8518)
  t390 = extract<47:40>(v8518)
  t391 = extract<39:32>(v8518)
  t392 = extract<31:24>(v8518)
  t393 = extract<23:16>(v8518)
  t394 = extract<15:8>(v8518)
  t395 = extract<63:56>(v8621)
  t396 = extract<55:48>(v8621)
  t397 = extract<47:40>(v8621)
  t398 = extract<39:32>(v8621)
  t399 = extract<31:24>(v8621)
  t400 = extract<23:16>(v8621)
  t401 = extract<15:8>(v8621)
  t402 = extract<63:56>(v9330)
  t403 = extract<55:48>(v9330)
  t404 = extract<47:40>(v9330)
  t405 = extract<39:32>(v9330)
  t406 = extract<31:24>(v9330)
  t407 = extract<23:16>(v9330)
  t408 = extract<15:8>(v9330)
  t409 = extract<63:56>(v9334)
  t410 = extract<55:48>(v9334)
  t411 = extract<47:40>(v9334)
  t412 = extract<39:32>(v9334)
  t413 = extract<31:24>(v9334)
  t414 = extract<23:16>(v9334)
  t415 = extract<15:8>(v9334)
  t416 = extract<63:56>(v9354)
  t417 = extract<55:48>(v9354)
  t418 = extract<47:40>(v9354)
  t419 = extract<39:32>(v9354)
  t420 = extract<31:24>(v9354)
  t421 = extract<23:16>(v9354)
  t422 = extract<15:8>(v9354)
  t423 = extract<63:56>(v9350)
  t424 = extract<55:48>(v9350)
  t425 = extract<47:40>(v9350)
  t426 = extract<39:32>(v9350)
  t427 = extract<31:24>(v9350)
  t428 = extract<23:16>(v9350)
  t429 = extract<15:8>(v9350)
  t430 = extract<63:56>(v9308)
  t431 = extract<55:48>(v9308)
  t432 = extract<47:40>(v9308)
  t433 = extract<39:32>(v9308)
  t434 = extract<31:24>(v9308)
  t435 = extract<23:16>(v9308)
  t436 = extract<15:8>(v9308)
  t437 = extract<63:56>(v9364)
  t438 = extract<55:48>(v9364)
  t439 = extract<47:40>(v9364)
  t440 = extract<39:32>(v9364)
  t441 = extract<31:24>(v9364)
  t442 = extract<23:16>(v9364)
  t443 = extract<15:8>(v9364)
  t444 = extract<63:56>(v9342)
  t445 = extract<55:48>(v9342)
  t446 = extract<47:40>(v9342)
  t447 = extract<39:32>(v9342)
  t448 = extract<31:24>(v9342)
  t449 = extract<23:16>(v9342)
  t450 = extract<15:8>(v9342)
  t451 = extract<7:0>(v9696)
  t452 = (0x2 * extract<7:0>(v9696))
  t453 = (0x3 * extract<7:0>(v9696))
  t454 = (0x4 * extract<7:0>(v9696))
  t455 = (0x5 * extract<7:0>(v9696))
  t456 = (0x6 * extract<7:0>(v9696))
  t457 = (0x7 * extract<7:0>(v9696))
  t458 = (0x8 * extract<7:0>(v9696))
  t459 = (0x9 * extract<7:0>(v9696))
  t460 = (0xa * extract<7:0>(v9696))
  t461 = (0xb * extract<7:0>(v9696))
  t462 = (0xc * extract<7:0>(v9696))
  t463 = (0xd * extract<7:0>(v9696))
  t464 = (0xe * extract<7:0>(v9696))
  t465 = (0xf * extract<7:0>(v9696))
  t466 = (0x10 * extract<7:0>(v9696))
  t467 = (0x11 * extract<7:0>(v9696))
  t468 = (0x12 * extract<7:0>(v9696))
  t469 = (0x13 * extract<7:0>(v9696))
  t470 = (0x14 * extract<7:0>(v9696))
  t471 = (0x15 * extract<7:0>(v9696))
  t472 = (0x16 * extract<7:0>(v9696))
  t473 = (0x17 * extract<7:0>(v9696))
  t474 = (0x18 * extract<7:0>(v9696))
  t475 = (0x19 * extract<7:0>(v9696))
  t476 = (0x1a * extract<7:0>(v9696))
  t477 = (0x1b * extract<7:0>(v9696))
  t478 = (0x1c * extract<7:0>(v9696))
  t479 = (0x1d * extract<7:0>(v9696))
  t480 = (0x1e * extract<7:0>(v9696))
  t481 = (0x1f * extract<7:0>(v9696))
  t482 = (0x20 * extract<7:0>(v9696))
  t483 = (0x21 * extract<7:0>(v9696))
  t484 = (0x22 * extract<7:0>(v9696))
  t485 = (0x23 * extract<7:0>(v9696))
  t486 = (0x24 * extract<7:0>(v9696))
  t487 = (0x25 * extract<7:0>(v9696))
  t488 = (0x26 * extract<7:0>(v9696))
  t489 = (0x27 * extract<7:0>(v9696))
  t490 = (0x28 * extract<7:0>(v9696))
  t491 = (0x29 * extract<7:0>(v9696))
  t492 = (0x2a * extract<7:0>(v9696))
  t493 = (0x2b * extract<7:0>(v9696))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181504119: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181682a4b: mov rbp, rsp
    rbp = v2770;

    // 0x181682a55: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x181682a61: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x181682a69: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x181682a8f: mov rax, rcx
    rax = v2792;

    // 0x181682a95: mov r13, rax
    r13 = v2843;

    // 0x181682aaf: mov r8, r14
    r8 = v2805;

    // 0x181682ab2: xor r8, rdx
    r8 = v2862;

    // 0x181682ac4: mov rax, r8
    rax = v2873;

    // 0x181682ad0: mov r15, r8
    r15 = v2873;

    // 0x181682ae6: mov r10, r14
    r10 = v2805;

    // 0x181682ae9: xor r10, r11
    r10 = v2931;

    // 0x181682af0: mov rax, r10
    rax = v2942;

    // 0x181682b06: mov rdi, r10
    rdi = v2942;

    // 0x181682b2a: mov r8, r14
    r8 = v2805;

    // 0x181682b2d: xor r8, rdx
    r8 = v3003;

    // 0x181682b34: mov rax, r8
    rax = v3025;

    // 0x181682b4b: mov r9, r8
    r9 = v3025;

    // 0x181682b67: mov r11, qword ptr [rbp - 0x48]
    r11 = v2826;

    // 0x181682b99: mov r8, r14
    r8 = v2805;

    // 0x181682b9c: xor r8, rdi
    r8 = v3144;

    // 0x181682ba3: mov rax, r8
    rax = v3155;

    // 0x181682bac: mov r9, r8
    r9 = v3155;

    // 0x181682bd9: mov rdi, rax
    rdi = v3220;

    // 0x181682c0d: mov r8, rbx
    r8 = v2807;

    // 0x181682c2e: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181682c3a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181682c45: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181682c51: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181682c5d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181682c7b: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181682c99: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181682cc6: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x181682ddf: mov r9, r8
    r9 = v3276;

    // 0x181682e0e: mov rax, r11
    rax = v3823;

    // 0x181682e15: mov r8, rax
    r8 = v3827;

    // 0x181682e29: mov rax, r11
    rax = v3823;

    // 0x181682e67: mov r14, r11
    r14 = v3823;

    // 0x181682e7a: mov rsi, r14
    rsi = v3945;

    // 0x181682e8a: mov rax, r14
    rax = v3945;

    // 0x181682e96: mov r10, r11
    r10 = v3823;

    // 0x181682ea7: mov r15, r11
    r15 = v3823;

    // 0x181682eb1: mov rsi, r15
    rsi = v4029;

    // 0x181682ec9: mov r13, r15
    r13 = v4029;

    // 0x181682ed5: xor rax, r14
    rax = v3945;

    // 0x181682edc: xor r13, r15
    r13 = v4029;

    // 0x181682ee9: mov r14, r11
    r14 = v3823;

    // 0x181682ef3: mov rsi, r14
    rsi = v4118;

    // 0x181682f12: mov r15, r14
    r15 = v4118;

    // 0x181682f4c: mov r14, r11
    r14 = v3823;

    // 0x181682f56: mov rsi, r14
    rsi = v4217;

    // 0x181682f62: mov rbx, r14
    rbx = v4217;

    // 0x181682f6e: xor rbx, r14
    rbx = v4217;

    // 0x181682f92: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3276;

    // 0x181682fa1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3738;

    // 0x181682fbf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3800;

    // 0x181682fc7: add rdx, rcx
    rdx = v4346;

    // 0x181682fe1: mov r9, rcx
    r9 = v4394;

    // 0x18168301c: mov rdx, r11
    rdx = v3823;

    // 0x181683022: mov r14, rdx
    r14 = v4480;

    // 0x181683029: mov r15, rdx
    r15 = v4480;

    // 0x18168302c: mov rbx, r14
    rbx = v4489;

    // 0x181683035: mov rsi, rdi
    rsi = v3849;

    // 0x18168303c: mov rax, rdi
    rax = v3849;

    // 0x181683045: mov r10, qword ptr [rbp - 0x30]
    r10 = v3827;

    // 0x18168304c: mov r8, rcx
    r8 = v4545;

    // 0x181683066: mov r10, r14
    r10 = v4595;

    // 0x181683073: mov r10, rax
    r10 = v4535;

    // 0x18168308b: sub rdi, r11
    rdi = v4645;

    // 0x1816830cb: adc rdi, 0
    rdi = v4667;

    // 0x1816830f1: mov r10, rsi
    r10 = v4518;

    // 0x181683159: mov rdx, rdi
    rdx = v4981;

    // 0x181683163: mov rsi, rdx
    rsi = v5015;

    // 0x181683174: mov r14, rdx
    r14 = v5015;

    // 0x18168318a: mov r15, rdi
    r15 = v4981;

    // 0x181683194: mov rsi, r15
    rsi = v5070;

    // 0x1816831a2: mov rdx, r15
    rdx = v5070;

    // 0x1816831c3: mov r12, rdi
    r12 = v4981;

    // 0x1816831cd: mov rsi, r12
    rsi = v5143;

    // 0x1816831db: mov r10, r12
    r10 = v5143;

    // 0x1816831f4: xor r10, r12
    r10 = v5143;

    // 0x18168320f: mov rsi, rdi
    rsi = v5221;

    // 0x181683225: mov r10, rdi
    r10 = v5221;

    // 0x18168326f: add rbx, r9
    rbx = v4685;

    // 0x181683281: mov r12, qword ptr [rbp - 0x40]
    r12 = v3276;

    // 0x1816832af: mov r9, qword ptr [rbp - 0x18]
    r9 = v2792;

    // 0x1816832ba: movzx r10d, byte ptr [rbp - 0xa0]
    r10 = t1;

    // 0x1816832cc: mov rdx, r10
    rdx = v5437;

    // 0x1816832cf: xor rdx, rax
    rdx = t2;

    // 0x1816832d2: imul rdx, rax
    rdx = t3;

    // 0x1816832e1: mov rsi, rdx
    rsi = v5450;

    // 0x1816832e7: shr rsi, cl
    rsi = t4;

    // 0x1816832ed: mov r11, r9
    r11 = v5482;

    // 0x1816832f0: mov r9, rdx
    r9 = v5450;

    // 0x1816832f3: shr r9, 0x20
    r9 = t5;

    // 0x1816832f7: mov ecx, esi
    rcx = t6;

    // 0x1816832f9: shr r9, cl
    r9 = t7;

    // 0x181683306: mov r14, r10
    r14 = v5437;

    // 0x181683309: xor r14, r15
    r14 = t8;

    // 0x18168330c: imul r14, r15
    r14 = t9;

    // 0x181683310: mov rsi, r14
    rsi = v5522;

    // 0x181683316: shr rsi, cl
    rsi = t10;

    // 0x181683326: mov rdi, r14
    rdi = v5522;

    // 0x181683329: shr rdi, 0x20
    rdi = t11;

    // 0x18168332d: mov ecx, esi
    rcx = t12;

    // 0x18168332f: shr rdi, cl
    rdi = t13;

    // 0x181683332: xor r9, rdx
    r9 = t14;

    // 0x181683335: imul r9, rax
    r9 = t15;

    // 0x181683339: xor rdi, r14
    rdi = t16;

    // 0x18168333c: mov r11, rdi
    r11 = v5577;

    // 0x181683349: mov rdi, r10
    rdi = v5437;

    // 0x181683350: mov rdx, r10
    rdx = v5437;

    // 0x181683353: xor rdx, rax
    rdx = t17;

    // 0x181683356: imul rdx, rax
    rdx = t18;

    // 0x18168335a: mov rsi, rdx
    rsi = v5610;

    // 0x181683360: shr rsi, cl
    rsi = t19;

    // 0x181683363: imul r11, r15
    r11 = t20;

    // 0x181683367: xor r9, r11
    r9 = t21;

    // 0x18168336a: mov r10, rdx
    r10 = v5610;

    // 0x18168336d: shr r10, 0x20
    r10 = t22;

    // 0x181683371: mov ecx, esi
    rcx = t23;

    // 0x181683373: shr r10, cl
    r10 = t24;

    // 0x181683380: xor rcx, r9
    rcx = t25;

    // 0x181683383: xor r10, rdx
    r10 = t26;

    // 0x181683386: imul r10, rax
    r10 = t27;

    // 0x18168338a: xor r10, r11
    r10 = t28;

    // 0x18168338d: mov r15, r11
    r15 = v5625;

    // 0x18168339e: xor rdx, r10
    rdx = t29;

    // 0x1816833b1: or rdx, rcx
    rdx = t30;

    // 0x1816833b4: sete al
    rax = t31;

    // 0x1816833c1: xor rdi, rdx
    rdi = t32;

    // 0x1816833c4: imul rdi, rdx
    rdi = t33;

    // 0x1816833c8: mov rsi, rdi
    rsi = v5741;

    // 0x1816833ce: shr rsi, cl
    rsi = t34;

    // 0x1816833d1: mov r10, rdi
    r10 = v5741;

    // 0x1816833d4: shr r10, 0x20
    r10 = t35;

    // 0x1816833d8: mov ecx, esi
    rcx = t36;

    // 0x1816833da: shr r10, cl
    r10 = t37;

    // 0x1816833dd: xor r10, rdi
    r10 = t38;

    // 0x1816833e0: imul r10, rdx
    r10 = t39;

    // 0x1816833e4: xor r10, r15
    r10 = t40;

    // 0x1816833f9: sete cl
    rcx = t41;

    // 0x1816833fc: and ecx, eax
    rcx = t42;

    // 0x181683402: imul r8, rcx
    r8 = t43;

    // 0x181683406: add r8, r14
    r8 = t44;

    // 0x181683416: mov rax, qword ptr [rbp - 0x60]
    rax = v3771;

    // 0x18168342e: mov rax, r11
    rax = v5706;

    // 0x18168343e: add rax, r8
    rax = v5875;

    // 0x181683448: sub rdx, r8
    rdx = v5867;

    // 0x181683455: mov rax, qword ptr [rbp - 0x78]
    rax = v2805;

    // 0x181683459: xor rax, r15
    rax = v5921;

    // 0x181683460: mov rsi, rax
    rsi = v5932;

    // 0x18168347b: mov r12, rax
    r12 = v5932;

    // 0x181683495: imul r9, qword ptr [rbp - 0x98]
    r9 = t45;

    // 0x1816834a7: mov rdx, r9
    rdx = v5983;

    // 0x1816834aa: xor rdx, r10
    rdx = t46;

    // 0x1816834ad: imul rdx, r10
    rdx = t47;

    // 0x1816834b1: mov r8, rdx
    r8 = v5998;

    // 0x1816834b7: shr r8, cl
    r8 = t48;

    // 0x1816834ba: add r11, r14
    r11 = v5949;

    // 0x1816834c0: mov rsi, rdx
    rsi = v5998;

    // 0x1816834c3: shr rsi, 0x20
    rsi = t49;

    // 0x1816834c7: mov ecx, r8d
    rcx = t50;

    // 0x1816834ca: shr rsi, cl
    rsi = t51;

    // 0x1816834df: mov rax, r9
    rax = v5983;

    // 0x1816834e2: xor rax, r15
    rax = t52;

    // 0x1816834e5: imul rax, r15
    rax = t53;

    // 0x1816834e9: mov rdi, rax
    rdi = v6069;

    // 0x1816834ef: shr rdi, cl
    rdi = t54;

    // 0x1816834ff: xor rsi, rdx
    rsi = t55;

    // 0x181683502: mov r14, rax
    r14 = v6069;

    // 0x181683505: shr r14, 0x20
    r14 = t56;

    // 0x181683509: mov ecx, edi
    rcx = t57;

    // 0x18168350b: shr r14, cl
    r14 = t58;

    // 0x18168350e: imul rsi, r10
    rsi = t59;

    // 0x181683512: xor r14, rax
    r14 = t60;

    // 0x181683515: imul r14, r15
    r14 = t61;

    // 0x181683523: mov rdi, r9
    rdi = v5983;

    // 0x181683526: xor rdi, rax
    rdi = t62;

    // 0x181683529: imul rdi, rax
    rdi = t63;

    // 0x18168352d: mov rdx, rdi
    rdx = v6146;

    // 0x181683533: shr rdx, cl
    rdx = t64;

    // 0x181683536: xor rsi, r14
    rsi = t65;

    // 0x181683539: mov r10, rdi
    r10 = v6146;

    // 0x18168353c: shr r10, 0x20
    r10 = t66;

    // 0x181683540: mov ecx, edx
    rcx = t67;

    // 0x181683542: shr r10, cl
    r10 = t68;

    // 0x18168354f: xor rcx, rsi
    rcx = t69;

    // 0x181683552: xor r10, rdi
    r10 = t70;

    // 0x181683555: imul r10, rax
    r10 = t71;

    // 0x181683559: xor r10, r14
    r10 = t72;

    // 0x181683566: xor rax, r10
    rax = t73;

    // 0x181683569: mov r15, qword ptr [rbp - 0x48]
    r15 = v2826;

    // 0x181683580: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3276;

    // 0x181683584: mov r11, qword ptr [rbp - 0x10]
    r11 = v5402;

    // 0x181683599: sub r12, r8
    r12 = v6266;

    // 0x1816835a0: or rax, rcx
    rax = t74;

    // 0x1816835a3: sete sil
    rsi = t75;

    // 0x1816835b1: mov rdi, r9
    rdi = v5983;

    // 0x1816835b4: xor rdi, rax
    rdi = t76;

    // 0x1816835b7: imul rdi, rax
    rdi = t77;

    // 0x1816835bb: mov rdx, rdi
    rdx = v6300;

    // 0x1816835c1: shr rdx, cl
    rdx = t78;

    // 0x1816835c4: mov r10, rdi
    r10 = v6300;

    // 0x1816835c7: shr r10, 0x20
    r10 = t79;

    // 0x1816835cb: mov ecx, edx
    rcx = t80;

    // 0x1816835cd: shr r10, cl
    r10 = t81;

    // 0x1816835d0: xor r10, rdi
    r10 = t82;

    // 0x1816835d3: imul r10, rax
    r10 = t83;

    // 0x1816835dd: xor r10, r14
    r10 = t84;

    // 0x1816835ef: sete dl
    rdx = t85;

    // 0x1816835f2: mov rsi, rdx
    rsi = v6378;

    // 0x1816835ff: xor r9, r10
    r9 = t86;

    // 0x181683602: imul r9, r10
    r9 = t87;

    // 0x181683606: mov rdx, r9
    rdx = v6391;

    // 0x18168360c: shr rdx, cl
    rdx = t88;

    // 0x18168360f: mov rdi, r9
    rdi = v6391;

    // 0x181683612: shr rdi, 0x20
    rdi = t89;

    // 0x181683616: mov ecx, edx
    rcx = t90;

    // 0x181683618: shr rdi, cl
    rdi = t91;

    // 0x181683620: xor rdi, r9
    rdi = t92;

    // 0x181683623: imul rdi, r10
    rdi = t93;

    // 0x181683627: xor rdi, r14
    rdi = t94;

    // 0x18168362a: add r12, r8
    r12 = v6240;

    // 0x18168362d: sub rdi, r12
    rdi = v6445;

    // 0x18168363a: mov r10, qword ptr [rbp - 0x70]
    r10 = v5437;

    // 0x18168363e: xor r10, r8
    r10 = t95;

    // 0x181683641: imul r10, r8
    r10 = t96;

    // 0x181683645: mov rdx, r10
    rdx = v6479;

    // 0x18168364b: shr rdx, cl
    rdx = t97;

    // 0x181683658: add rax, rdi
    rax = t98;

    // 0x18168365b: mov r14, qword ptr [rbp - 0x30]
    r14 = v5808;

    // 0x181683662: mov r9, r10
    r9 = v6479;

    // 0x181683665: shr r9, 0x20
    r9 = t99;

    // 0x181683669: mov ecx, edx
    rcx = t100;

    // 0x18168366b: shr r9, cl
    r9 = t101;

    // 0x18168366e: xor r9, r10
    r9 = t102;

    // 0x181683671: imul r9, r8
    r9 = t103;

    // 0x181683675: xor r9, qword ptr [rbp - 0x68]
    r9 = t104;

    // 0x181683681: mov r13, rsi
    r13 = v6427;

    // 0x181683684: add rax, r12
    rax = v6452;

    // 0x181683687: sub r9, rax
    r9 = v6543;

    // 0x181683694: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2805;

    // 0x181683698: mov r10, rsi
    r10 = v6585;

    // 0x18168369b: xor r10, rdi
    r10 = v6583;

    // 0x1816836a2: mov rdx, r10
    rdx = v6596;

    // 0x1816836b7: add r8, r9
    r8 = t105;

    // 0x1816836ba: mov r9, r10
    r9 = v6596;

    // 0x1816836ca: mov r12, r14
    r12 = v6506;

    // 0x1816836d1: add r8, rax
    r8 = v6567;

    // 0x1816836d4: xor r9, r10
    r9 = v6596;

    // 0x1816836e1: mov r10, rsi
    r10 = v6585;

    // 0x1816836e4: xor r10, rax
    r10 = v6673;

    // 0x1816836eb: mov rdx, r10
    rdx = v6684;

    // 0x1816836f7: mov rdi, r10
    rdi = v6684;

    // 0x181683703: xor rdi, r10
    rdi = v6684;

    // 0x181683717: mov r11, rsi
    r11 = v6585;

    // 0x18168371a: xor r11, r10
    r11 = v6739;

    // 0x181683721: mov rdx, r11
    rdx = v6750;

    // 0x181683736: mov rdi, r11
    rdi = v6750;

    // 0x181683742: xor rdi, r11
    rdi = v6750;

    // 0x181683756: mov r11, rsi
    r11 = v6585;

    // 0x181683759: xor r11, r10
    r11 = v6810;

    // 0x181683760: mov rdx, r11
    rdx = v6821;

    // 0x181683778: mov rax, r11
    rax = v6821;

    // 0x1816837a5: sub rax, r8
    rax = v6897;

    // 0x1816837b9: mov rdx, r15
    rdx = v6223;

    // 0x1816837cb: or rcx, r11
    rcx = v6929;

    // 0x1816837e4: sub rdi, r8
    rdi = v6991;

    // 0x1816837e7: sub rdi, rax
    rdi = v6993;

    // 0x1816837ea: add r8, qword ptr [rbp - 0xb0]
    r8 = v3321;

    // 0x1816837f1: add r8, rax
    r8 = v7009;

    // 0x181683801: mov rax, qword ptr [rbp - 0x38]
    rax = v4361;

    // 0x181683812: add rcx, rdi
    rcx = v7027;

    // 0x181683819: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6248;

    // 0x18168381d: mov rax, qword ptr [rbp - 0x98]
    rax = v3334;

    // 0x18168384e: imul rcx, rax
    rcx = t106;

    // 0x181683852: add rcx, rsi
    rcx = v7102;

    // 0x181683855: mov rbx, r13
    rbx = v6565;

    // 0x18168386d: imul rdi, rax
    rdi = t107;

    // 0x181683871: mov r8, rsi
    r8 = v7096;

    // 0x181683874: sub r8, rcx
    r8 = v7137;

    // 0x181683877: add r8, rdi
    r8 = v7133;

    // 0x18168387e: add r8, rcx
    r8 = v7127;

    // 0x181683881: add rdx, rax
    rdx = v7082;

    // 0x181683884: mov r10, rsi
    r10 = v7096;

    // 0x181683887: sub r10, rax
    r10 = t108;

    // 0x18168388a: add rdx, r8
    rdx = v7167;

    // 0x181683896: mov r14, rdi
    r14 = v7193;

    // 0x1816838cc: sub r10, r8
    r10 = v7177;

    // 0x1816838cf: add r14, r10
    r14 = t109;

    // 0x1816838d2: add r14, rax
    r14 = v7289;

    // 0x1816838d9: add rdx, r14
    rdx = v7185;

    // 0x1816838e2: mov rdi, rcx
    rdi = v7317;

    // 0x181683907: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5894;

    // 0x18168390e: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6225;

    // 0x18168391c: add r12, r10
    r12 = t110;

    // 0x181683923: add r12, rax
    r12 = v7400;

    // 0x181683926: sub rsi, r8
    rsi = v7096;

    // 0x181683929: sub r12, r14
    r12 = v7415;

    // 0x18168392c: sub rsi, r14
    rsi = v7423;

    // 0x181683934: add rdx, r12
    rdx = v7309;

    // 0x181683937: sub rsi, r12
    rsi = v7439;

    // 0x18168393a: mov r8, qword ptr [rbp - 0x10]
    r8 = v7044;

    // 0x181683942: add rsi, rdx
    rsi = v7451;

    // 0x181683945: mov r11, qword ptr [rbp - 0x120]
    r11 = v3347;

    // 0x18168394c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3399;

    // 0x181683953: sub r11, rdx
    r11 = t111;

    // 0x181683956: mov rax, qword ptr [rbp - 0x18]
    rax = v6248;

    // 0x18168395a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6506;

    // 0x18168395e: or rax, rdi
    rax = v7495;

    // 0x181683961: or rax, rbx
    rax = v7114;

    // 0x181683968: mov rcx, r13
    rcx = v7391;

    // 0x18168396e: add rdx, rax
    rdx = v7483;

    // 0x181683971: sub rcx, rax
    rcx = v7517;

    // 0x181683974: sub r11, rax
    r11 = v7485;

    // 0x18168397c: add rdx, rcx
    rdx = v7525;

    // 0x18168397f: sub r11, rcx
    r11 = v7541;

    // 0x181683986: add r11, rdx
    r11 = v7553;

    // 0x18168398e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3360;

    // 0x181683995: mov edx, r9d
    rdx = t112;

    // 0x181683998: or edx, ecx
    rdx = t113;

    // 0x18168399a: lea r15d, [r9 + rcx]
    r15 = t114;

    // 0x1816839a3: and r15d, eax
    r15 = t115;

    // 0x1816839a6: neg edx
    rdx = t116;

    // 0x1816839a8: lea r8d, [r9 + rdx]
    r8 = t117;

    // 0x1816839ac: add r8d, 0xff
    r8 = t118;

    // 0x1816839b3: and r8d, eax
    r8 = t119;

    // 0x1816839bc: setb r10b
    r10 = t120;

    // 0x1816839c6: seta r14b
    r14 = t121;

    // 0x1816839ca: mov ecx, r10d
    rcx = t122;

    // 0x1816839cd: sub ecx, r14d
    rcx = t123;

    // 0x1816839d0: mov edx, ecx
    rdx = t123;

    // 0x1816839d2: shl rcx, 0x1c
    rcx = t124;

    // 0x1816839d6: or r8, rcx
    r8 = t125;

    // 0x1816839d9: and edx, eax
    rdx = t126;

    // 0x1816839db: mov rcx, r9
    rcx = v7583;

    // 0x1816839de: shr rcx, 0x1c
    rcx = t127;

    // 0x1816839e2: lea r15d, [r10 + rcx]
    r15 = t128;

    // 0x1816839e6: and r15d, eax
    r15 = t129;

    // 0x1816839e9: sete al
    rax = t130;

    // 0x1816839ec: and r10b, al
    r10 = t131;

    // 0x1816839ef: mov rax, qword ptr [rbp - 0x40]
    rax = v3276;

    // 0x1816839fa: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x181683a01: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7061;

    // 0x181683a13: seta dl
    rdx = t132;

    // 0x181683a16: add ecx, r14d
    rcx = t133;

    // 0x181683a19: neg ecx
    rcx = t134;

    // 0x181683a21: sete cl
    rcx = t135;

    // 0x181683a24: and r14b, cl
    r14 = t136;

    // 0x181683a27: or r14b, dl
    r14 = t137;

    // 0x181683a2a: mul r14b
    rax = t138;

    // 0x181683a2d: add al, r10b
    rax = t139;

    // 0x181683a3a: and rcx, r8
    rcx = t140;

    // 0x181683a3d: movzx eax, al
    rax = t141;

    // 0x181683a40: shl rax, 0x38
    rax = t142;

    // 0x181683a44: or rcx, rax
    rcx = t143;

    // 0x181683a51: imul rax, rcx
    rax = t144;

    // 0x181683a55: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3451;

    // 0x181683a5c: sub rax, rcx
    rax = t145;

    // 0x181683a5f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6248;

    // 0x181683a67: add rax, rcx
    rax = v7887;

    // 0x181683a6a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4848;

    // 0x181683a71: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4827;

    // 0x181683a8c: sub r9, rax
    r9 = t146;

    // 0x181683a8f: mov r11, qword ptr [rbp - 0x90]
    r11 = v6565;

    // 0x181683a96: mov rcx, r11
    rcx = v7948;

    // 0x181683a9d: mov r10, r9
    r10 = v7940;

    // 0x181683aa0: lea r8, [rax + rcx]
    r8 = v7903;

    // 0x181683aa4: mov rsi, r13
    rsi = v7391;

    // 0x181683aa7: sub rsi, r8
    rsi = t147;

    // 0x181683aae: add rcx, rsi
    rcx = v7970;

    // 0x181683ab1: add rax, rcx
    rax = v7903;

    // 0x181683ab8: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4934;

    // 0x181683acd: neg r8
    r8 = t148;

    // 0x181683ad0: sub r8, rsi
    r8 = v8022;

    // 0x181683ad3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4955;

    // 0x181683ae5: sub r10, rcx
    r10 = v7956;

    // 0x181683ae8: add rsi, r8
    rsi = t149;

    // 0x181683aeb: lea rcx, [r8 + r9]
    rcx = t150;

    // 0x181683af4: add rax, rcx
    rax = v7982;

    // 0x181683af7: sub rsi, rcx
    rsi = v8063;

    // 0x181683afa: mov rdx, r10
    rdx = v8055;

    // 0x181683afd: sub rdx, rcx
    rdx = v8093;

    // 0x181683b05: add rax, rsi
    rax = v8077;

    // 0x181683b08: sub rdx, rsi
    rdx = v8095;

    // 0x181683b0b: mov r15, qword ptr [rbp - 0x10]
    r15 = v7044;

    // 0x181683b13: add rdx, rax
    rdx = v8107;

    // 0x181683b32: mov r14, qword ptr [rbp - 0x138]
    r14 = v3373;

    // 0x181683b45: or r8, r11
    r8 = v8169;

    // 0x181683b48: mov rdi, r11
    rdi = v7948;

    // 0x181683b4b: mov rsi, r8
    rsi = v8176;

    // 0x181683b5c: mov rcx, rsi
    rcx = v8187;

    // 0x181683b63: add rcx, rdx
    rcx = v8163;

    // 0x181683b7c: add rax, rsi
    rax = v8207;

    // 0x181683b7f: add r14, rsi
    r14 = v8207;

    // 0x181683b82: mov rdx, r14
    rdx = v8229;

    // 0x181683b85: mov r11, qword ptr [rbp - 0x30]
    r11 = v6506;

    // 0x181683b8d: add rcx, rax
    rcx = v8241;

    // 0x181683b90: sub rdx, rax
    rdx = v8237;

    // 0x181683b93: mov rax, qword ptr [rbp - 0x28]
    rax = v6958;

    // 0x181683b97: or rax, r15
    rax = v8123;

    // 0x181683b9e: add rdx, rcx
    rdx = v8245;

    // 0x181683ba9: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3386;

    // 0x181683bd0: add r10, rdx
    r10 = v8293;

    // 0x181683bdd: imul rcx, rdx
    rcx = t151;

    // 0x181683be1: add rcx, r14
    rcx = v8321;

    // 0x181683be8: add r10, rcx
    r10 = v8311;

    // 0x181683beb: sub r14, rcx
    r14 = v8307;

    // 0x181683bee: mov r15, r14
    r15 = v8345;

    // 0x181683bf1: sub r15, rdx
    r15 = t152;

    // 0x181683bf4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3276;

    // 0x181683bfe: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5877;

    // 0x181683c05: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4394;

    // 0x181683c0f: add r13, r15
    r13 = t153;

    // 0x181683c12: mov rcx, rsi
    rcx = v8382;

    // 0x181683c15: add rcx, r15
    rcx = t154;

    // 0x181683c18: add rdx, r15
    rdx = t155;

    // 0x181683c1f: add r10, r13
    r10 = v8337;

    // 0x181683c22: sub rcx, r13
    rcx = v8408;

    // 0x181683c25: sub rdx, r13
    rdx = v8416;

    // 0x181683c28: sub r14, r13
    r14 = v8345;

    // 0x181683c2b: mov r15, qword ptr [rbp - 0x50]
    r15 = v6929;

    // 0x181683c33: add r10, rcx
    r10 = v8428;

    // 0x181683c36: sub rdx, rcx
    rdx = v8444;

    // 0x181683c39: sub r14, rcx
    r14 = v8452;

    // 0x181683c3c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6945;

    // 0x181683c44: add r10, rdx
    r10 = v8466;

    // 0x181683c47: sub r14, rdx
    r14 = v8482;

    // 0x181683c4a: mov r13, qword ptr [rbp - 0x10]
    r13 = v7044;

    // 0x181683c52: add r14, r10
    r14 = v8496;

    // 0x181683c6b: mov r10, qword ptr [rbp - 0x148]
    r10 = v3412;

    // 0x181683c72: imul rsi, r10
    rsi = t156;

    // 0x181683c76: imul r8, r10
    r8 = v8541;

    // 0x181683c84: mov rcx, r8
    rcx = v8547;

    // 0x181683c87: imul rcx, rdi
    rcx = t157;

    // 0x181683c8b: add rcx, rsi
    rcx = t158;

    // 0x181683c8e: imul r8, rdx
    r8 = t159;

    // 0x181683c9c: imul rdx, r10
    rdx = t160;

    // 0x181683ca0: imul r10, rdi
    r10 = t161;

    // 0x181683ca4: add rdx, r8
    rdx = t162;

    // 0x181683ca7: add r10, r8
    r10 = t163;

    // 0x181683cae: add rcx, rdx
    rcx = v8559;

    // 0x181683cb1: sub r10, rdx
    r10 = v8589;

    // 0x181683cb8: add r10, rcx
    r10 = v8601;

    // 0x181683cc5: mov r8, qword ptr [rbp - 0x150]
    r8 = v3438;

    // 0x181683ccc: sub rdx, r8
    rdx = v8631;

    // 0x181683cd4: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3425;

    // 0x181683cdb: sbb rsi, rdi
    rsi = v8643;

    // 0x181683cf5: add rdx, r8
    rdx = v8633;

    // 0x181683d13: mov rdx, r11
    rdx = v8239;

    // 0x181683d16: mov r10, r11
    r10 = v8239;

    // 0x181683d19: mov r8, qword ptr [rbp - 0x78]
    r8 = v2805;

    // 0x181683d3d: add rsi, r8
    rsi = v8741;

    // 0x181683d40: sub rdi, r8
    rdi = v8755;

    // 0x181683d43: add r9, rdi
    r9 = v8015;

    // 0x181683d4a: add rdi, qword ptr [rbp - 0x128]
    rdi = v3823;

    // 0x181683d51: add rsi, r9
    rsi = v8783;

    // 0x181683d54: sub rdi, r9
    rdi = v8787;

    // 0x181683d57: mov rdx, rbx
    rdx = v8490;

    // 0x181683d5a: or rdx, r13
    rdx = v8512;

    // 0x181683d61: add rdx, rsi
    rdx = v8795;

    // 0x181683d76: mov r8, qword ptr [rbp - 0x160]
    r8 = v3477;

    // 0x181683d7d: sub rdx, r8
    rdx = v8845;

    // 0x181683d85: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3464;

    // 0x181683d8c: sbb rsi, rdi
    rsi = v8857;

    // 0x181683d97: add rdx, r8
    rdx = v8847;

    // 0x181683dbb: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3490;

    // 0x181683dc2: sub rcx, rsi
    rcx = v8917;

    // 0x181683dd2: mov r8, qword ptr [rbp - 0x18]
    r8 = v6248;

    // 0x181683de8: sub rcx, rdx
    rcx = v8952;

    // 0x181683deb: mov r9, qword ptr [rbp - 0x90]
    r9 = v6565;

    // 0x181683df6: add rcx, rdx
    rcx = v8946;

    // 0x181683e07: add rsi, rcx
    rsi = v8970;

    // 0x181683e0a: sub rdx, rcx
    rdx = v8980;

    // 0x181683e11: add rsi, rdx
    rsi = v9000;

    // 0x181683e14: add rdx, rcx
    rdx = v8970;

    // 0x181683e1e: add rdx, rsi
    rdx = v9004;

    // 0x181683e33: add rax, qword ptr [rbp - 0x70]
    rax = t164;

    // 0x181683e45: sub rcx, rax
    rcx = v9065;

    // 0x181683e48: add rax, qword ptr [rbp - 0xb0]
    rax = v3321;

    // 0x181683e60: add rdx, rcx
    rdx = v9085;

    // 0x181683e87: add rax, rcx
    rax = v9122;

    // 0x181683e8e: sub rcx, rax
    rcx = v9118;

    // 0x181683e9b: add rdi, rcx
    rdi = v9144;

    // 0x181683ea2: sub rcx, rdi
    rcx = v9136;

    // 0x181683eaf: add rdx, rcx
    rdx = v9166;

    // 0x181683eb6: sub rcx, rdx
    rcx = v9158;

    // 0x181683ec3: add rsi, rcx
    rsi = v9188;

    // 0x181683ecb: sub rcx, rsi
    rcx = v9180;

    // 0x181683ed8: add r8, rcx
    r8 = v9210;

    // 0x181683edf: add rax, qword ptr [rbp - 0x178]
    rax = v3302;

    // 0x181683ee6: add rax, rdi
    rax = v9224;

    // 0x181683ee9: add rax, rdx
    rax = v9232;

    // 0x181683eec: add rax, rsi
    rax = v9240;

    // 0x181683eef: add rax, r8
    rax = v9248;

    // 0x181683f0a: pop rbp
    rbp = v2057;

    // 0x1803a50b6: mov rsp, r12
    rsp = v7762;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7473;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7573;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8129;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8274;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8518;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8621;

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
    rax = v8824;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9032;

    // 0x180185c29: mov r15, rdx
    r15 = v9324;

    // 0x180185c2c: mov r8, rcx
    r8 = v9322;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c39: movabs rdi, 0xda8aa3bc54ba75a2
    rdi = 0xda8aa3bc54ba75a2;

    // 0x180185c43: movabs rbx, 0xb38b666b71c4bab4
    rbx = 0xb38b666b71c4bab4;

    // 0x180185c57: movabs r13, 0x90ee114c7adda13d
    r13 = 0x90ee114c7adda13d;

    // 0x180185c61: movabs r12, 0x8a4e753cbffe7114
    r12 = 0x8a4e753cbffe7114;

    // 0x180185c75: mov rax, r15
    rax = v9490;

    // 0x180185c78: imul rax, rdx
    rax = t165;

    // 0x180185c7c: mov rbp, rax
    rbp = v9510;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t166;

    // 0x180185c83: mov rcx, rax
    rcx = v9510;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t167;

    // 0x180185c8a: shr rbp, cl
    rbp = t168;

    // 0x180185c8d: movabs rsi, 0x8a11b9ae6918ccfd
    rsi = 0x8a11b9ae6918ccfd;

    // 0x180185ca1: xor rbp, rax
    rbp = t169;

    // 0x180185cae: imul rbp, rdx
    rbp = t170;

    // 0x180185cb2: xor rbp, r15
    rbp = t171;

    // 0x180185cc3: mov rcx, rbp
    rcx = v9556;

    // 0x180185cc6: imul rcx, r12
    rcx = t172;

    // 0x180185cd1: neg rcx
    rcx = t173;

    // 0x180185ce7: imul rcx, rbp
    rcx = t174;

    // 0x180185cf2: neg rcx
    rcx = t175;

    // 0x180185cf5: mov rcx, qword ptr [rdx + rcx]
    rcx = 0x0;

    // 0x180185d03: imul rdx, rbp
    rdx = t176;

    // 0x180185d0e: neg rdx
    rdx = t177;

    // 0x180185d1a: mov rdx, rbp
    rdx = v9556;

    // 0x180185d1d: imul rdx, r13
    rdx = t178;

    // 0x180185d28: neg rdx
    rdx = t179;

    // 0x180185d2b: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x180185d2f: imul rax, rbp
    rax = t180;

    // 0x180185d33: xor r14, r15
    r14 = t181;

    // 0x180185d36: xor r14, rax
    r14 = t182;

    // 0x180185d39: mov rax, rbp
    rax = v9556;

    // 0x180185d3c: imul rax, r9
    rax = t183;

    // 0x180185d47: sub r9, rax
    r9 = t184;

    // 0x180185d4a: mov r8, r14
    r8 = v9687;

    // 0x180185d4d: call r9
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee7f = t192;
    *(uint8_t*)0x7fff001fee7e = t193;
    *(uint8_t*)0x7fff001fee7d = t194;
    *(uint8_t*)0x7fff001fee7c = t195;
    *(uint8_t*)0x7fff001fee7b = t196;
    *(uint8_t*)0x7fff001fee7a = t197;
    *(uint8_t*)0x7fff001fee79 = t198;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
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
    *(uint8_t*)0x7fff001feebf = t206;
    *(uint8_t*)0x7fff001feebe = t207;
    *(uint8_t*)0x7fff001feebd = t208;
    *(uint8_t*)0x7fff001feebc = t209;
    *(uint8_t*)0x7fff001feebb = t210;
    *(uint8_t*)0x7fff001feeba = t211;
    *(uint8_t*)0x7fff001feeb9 = t212;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t213;
    *(uint8_t*)0x7fff001feec6 = t214;
    *(uint8_t*)0x7fff001feec5 = t215;
    *(uint8_t*)0x7fff001feec4 = t216;
    *(uint8_t*)0x7fff001feec3 = t217;
    *(uint8_t*)0x7fff001feec2 = t218;
    *(uint8_t*)0x7fff001feec1 = t219;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t220;
    *(uint8_t*)0x7fff001feee6 = t221;
    *(uint8_t*)0x7fff001feee5 = t222;
    *(uint8_t*)0x7fff001feee4 = t223;
    *(uint8_t*)0x7fff001feee3 = t224;
    *(uint8_t*)0x7fff001feee2 = t225;
    *(uint8_t*)0x7fff001feee1 = t226;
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
    *(uint8_t*)0x7fff001feeff = t227;
    *(uint8_t*)0x7fff001feefe = t228;
    *(uint8_t*)0x7fff001feefd = t229;
    *(uint8_t*)0x7fff001feefc = t230;
    *(uint8_t*)0x7fff001feefb = t231;
    *(uint8_t*)0x7fff001feefa = t232;
    *(uint8_t*)0x7fff001feef9 = t233;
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
    *(uint8_t*)0x7fff001fef0f = t234;
    *(uint8_t*)0x7fff001fef0e = t235;
    *(uint8_t*)0x7fff001fef0d = t236;
    *(uint8_t*)0x7fff001fef0c = t237;
    *(uint8_t*)0x7fff001fef0b = t238;
    *(uint8_t*)0x7fff001fef0a = t239;
    *(uint8_t*)0x7fff001fef09 = t240;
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
    *(uint8_t*)0x7fff001fef37 = t241;
    *(uint8_t*)0x7fff001fef36 = t242;
    *(uint8_t*)0x7fff001fef35 = t243;
    *(uint8_t*)0x7fff001fef34 = t244;
    *(uint8_t*)0x7fff001fef33 = t245;
    *(uint8_t*)0x7fff001fef32 = t246;
    *(uint8_t*)0x7fff001fef31 = t247;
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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef7f = t255;
    *(uint8_t*)0x7fff001fef7e = t256;
    *(uint8_t*)0x7fff001fef7d = t257;
    *(uint8_t*)0x7fff001fef7c = t258;
    *(uint8_t*)0x7fff001fef7b = t259;
    *(uint8_t*)0x7fff001fef7a = t260;
    *(uint8_t*)0x7fff001fef79 = t261;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t262;
    *(uint8_t*)0x7fff001fefbe = t263;
    *(uint8_t*)0x7fff001fefbd = t264;
    *(uint8_t*)0x7fff001fefbc = t265;
    *(uint8_t*)0x7fff001fefbb = t266;
    *(uint8_t*)0x7fff001fefba = t267;
    *(uint8_t*)0x7fff001fefb9 = t268;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d21dd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18150412a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18150413b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181682a4a: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181682a5d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x181682a7d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4f2416a96c19774a;

    // 0x181682a84: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2826;

    // 0x181682b26: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x181682b76: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2992;

    // 0x181682bcc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x447888c25a175b28;

    // 0x181682bdc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3220;

    // 0x181682c33: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v3302;

    // 0x181682c3e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xad;
    *(uint8_t*)0x7fff001fed86 = 0xde;
    *(uint8_t*)0x7fff001fed85 = 0x4a;
    *(uint8_t*)0x7fff001fed84 = 0x6a;
    *(uint8_t*)0x7fff001fed83 = 0x65;
    *(uint8_t*)0x7fff001fed82 = 0xae;
    *(uint8_t*)0x7fff001fed81 = 0xd0;
    *(uint64_t*)0x7fff001fed80 = v3321;

    // 0x181682c4a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t269;
    *(uint8_t*)0x7fff001fed9e = t270;
    *(uint8_t*)0x7fff001fed9d = t271;
    *(uint8_t*)0x7fff001fed9c = t272;
    *(uint8_t*)0x7fff001fed9b = t273;
    *(uint8_t*)0x7fff001fed9a = t274;
    *(uint8_t*)0x7fff001fed99 = t275;
    *(uint64_t*)0x7fff001fed98 = v3334;

    // 0x181682c56: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t276;
    *(uint8_t*)0x7fff001fed16 = t277;
    *(uint8_t*)0x7fff001fed15 = t278;
    *(uint8_t*)0x7fff001fed14 = t279;
    *(uint8_t*)0x7fff001fed13 = t280;
    *(uint8_t*)0x7fff001fed12 = t281;
    *(uint8_t*)0x7fff001fed11 = t282;
    *(uint64_t*)0x7fff001fed10 = v3347;

    // 0x181682c65: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t283;
    *(uint8_t*)0x7fff001fed96 = t284;
    *(uint8_t*)0x7fff001fed95 = t285;
    *(uint8_t*)0x7fff001fed94 = t286;
    *(uint8_t*)0x7fff001fed93 = t287;
    *(uint8_t*)0x7fff001fed92 = t288;
    *(uint8_t*)0x7fff001fed91 = t289;
    *(uint64_t*)0x7fff001fed90 = v3360;

    // 0x181682c74: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3373;

    // 0x181682c83: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t290;
    *(uint8_t*)0x7fff001fecf6 = t291;
    *(uint8_t*)0x7fff001fecf5 = t292;
    *(uint8_t*)0x7fff001fecf4 = t293;
    *(uint8_t*)0x7fff001fecf3 = t294;
    *(uint8_t*)0x7fff001fecf2 = t295;
    *(uint8_t*)0x7fff001fecf1 = t296;
    *(uint64_t*)0x7fff001fecf0 = v3386;

    // 0x181682c92: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3399;

    // 0x181682ca1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t297;
    *(uint8_t*)0x7fff001fecee = t298;
    *(uint8_t*)0x7fff001feced = t299;
    *(uint8_t*)0x7fff001fecec = t300;
    *(uint8_t*)0x7fff001feceb = t301;
    *(uint8_t*)0x7fff001fecea = t302;
    *(uint8_t*)0x7fff001fece9 = t303;
    *(uint64_t*)0x7fff001fece8 = v3412;

    // 0x181682cb0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3425;

    // 0x181682cbf: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3438;

    // 0x181682cce: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t304;
    *(uint8_t*)0x7fff001fed06 = t305;
    *(uint8_t*)0x7fff001fed05 = t306;
    *(uint8_t*)0x7fff001fed04 = t307;
    *(uint8_t*)0x7fff001fed03 = t308;
    *(uint8_t*)0x7fff001fed02 = t309;
    *(uint8_t*)0x7fff001fed01 = t310;
    *(uint64_t*)0x7fff001fed00 = v3451;

    // 0x181682cdd: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3464;

    // 0x181682cec: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3477;

    // 0x181682cfb: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3490;

    // 0x181682d41: movdqu xmmword ptr [rdx + rbx], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x181682d60: mov qword ptr [rax + rbx], rdx
    *(uint64_t*)0x7fff001fed60 = v3597;

    // 0x181682d74: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x181682da3: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001fed67 = 0x61;
    *(uint8_t*)0x7fff001fed66 = 0x9a;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0xc3;
    *(uint8_t*)0x7fff001fed63 = 0x92;
    *(uint8_t*)0x7fff001fed62 = 0xea;
    *(uint8_t*)0x7fff001fed61 = 0x61;
    *(uint64_t*)0x7fff001fed60 = v3665;

    // 0x181682ddb: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3738;

    // 0x181682de2: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x17;
    *(uint8_t*)0x7fff001fedf6 = 0x39;
    *(uint8_t*)0x7fff001fedf5 = 0x1d;
    *(uint8_t*)0x7fff001fedf4 = 0xac;
    *(uint8_t*)0x7fff001fedf3 = 0x52;
    *(uint8_t*)0x7fff001fedf2 = 0x95;
    *(uint8_t*)0x7fff001fedf1 = 0x6f;
    *(uint64_t*)0x7fff001fedf0 = v3276;

    // 0x181682dee: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3771;

    // 0x181682e02: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3800;

    // 0x181682e18: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3827;

    // 0x181682e47: cmp rax, 1
    *(bytes<0>*)<sym> = 0x33c6d159e9d;

    // 0x181682e52: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x33c6d159e9e;

    // 0x181682eb9: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x181682f99: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xde;

    // 0x181682fbb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4361;

    // 0x181682fda: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x61;
    *(uint8_t*)0x7fff001fed8e = 0x9a;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0xc3;
    *(uint8_t*)0x7fff001fed8b = 0x92;
    *(uint8_t*)0x7fff001fed8a = 0xea;
    *(uint8_t*)0x7fff001fed89 = 0x61;
    *(uint64_t*)0x7fff001fed88 = v4394;

    // 0x181683002: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffcc392ea6162;

    // 0x181683015: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x61;
    *(uint8_t*)0x7fff001fed0e = 0x9a;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0xc3;
    *(uint8_t*)0x7fff001fed0b = 0x92;
    *(uint8_t*)0x7fff001fed0a = 0xea;
    *(uint8_t*)0x7fff001fed09 = 0x61;
    *(uint64_t*)0x7fff001fed08 = v3823;

    // 0x1816830c8: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x2b3d3c00000;

    // 0x1816830cf: cmp r8, r14
    *(bytes<0>*)<sym> = 0xfffffe78da400000;

    // 0x1816830d5: cmp r10, r8
    *(bytes<0>*)<sym> = 0xffe;

    // 0x1816830ea: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xc2;
    *(uint64_t*)0x7fff001fed48 = v4827;

    // 0x1816830fc: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x1;
    *(uint8_t*)0x7fff001fed44 = 0x87;
    *(uint8_t*)0x7fff001fed43 = 0x25;
    *(uint8_t*)0x7fff001fed42 = 0xc0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4848;

    // 0x18168310b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfffffe78da400000;

    // 0x181683111: mov dword ptr [rbp - 0x84], ebx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x181683122: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x1;
    *(uint8_t*)0x7fff001fed2c = 0x87;
    *(uint8_t*)0x7fff001fed2b = 0x25;
    *(uint8_t*)0x7fff001fed2a = 0xd4;
    *(uint8_t*)0x7fff001fed29 = 0xc2;
    *(uint64_t*)0x7fff001fed28 = v4916;

    // 0x18168312c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x30;
    *(uint8_t*)0x7fff001fed39 = 0xcd;
    *(uint64_t*)0x7fff001fed38 = v4934;

    // 0x181683133: cmp rdx, 2
    *(bytes<0>*)<sym> = 0x18725d4c2c4;

    // 0x181683139: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x30;
    *(uint8_t*)0x7fff001fed31 = 0xcd;
    *(uint64_t*)0x7fff001fed30 = v4955;

    // 0x181683260: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181683285: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf22d7c4ace463e63;

    // 0x181683288: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181683298: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf22d7c4ace463e64;

    // 0x18168329e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5402;

    // 0x1816832ba: movzx r10d, byte ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t311;

    // 0x1816832f7: mov ecx, esi
    *(bytes<0>*)<sym> = t312;

    // 0x18168332d: mov ecx, esi
    *(bytes<0>*)<sym> = t313;

    // 0x18168334c: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t314;
    *(uint8_t*)0x7fff001fedc6 = t315;
    *(uint8_t*)0x7fff001fedc5 = t316;
    *(uint8_t*)0x7fff001fedc4 = t317;
    *(uint8_t*)0x7fff001fedc3 = t318;
    *(uint8_t*)0x7fff001fedc2 = t319;
    *(uint8_t*)0x7fff001fedc1 = t320;
    *(uint64_t*)0x7fff001fedc0 = v5437;

    // 0x181683371: mov ecx, esi
    *(bytes<0>*)<sym> = t321;

    // 0x181683390: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t322;
    *(uint8_t*)0x7fff001fedce = t323;
    *(uint8_t*)0x7fff001fedcd = t324;
    *(uint8_t*)0x7fff001fedcc = t325;
    *(uint8_t*)0x7fff001fedcb = t326;
    *(uint8_t*)0x7fff001fedca = t327;
    *(uint8_t*)0x7fff001fedc9 = t328;
    *(uint64_t*)0x7fff001fedc8 = v5625;

    // 0x1816833d8: mov ecx, esi
    *(bytes<0>*)<sym> = t329;

    // 0x1816833f1: cmp r10, rcx
    *(bytes<0>*)<sym> = t330;

    // 0x1816833fc: and ecx, eax
    *(bytes<0>*)<sym> = t331;

    // 0x1816833fe: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t332;
    *(uint8_t*)0x7fff001fee06 = t333;
    *(uint8_t*)0x7fff001fee05 = t334;
    *(uint8_t*)0x7fff001fee04 = t335;
    *(uint8_t*)0x7fff001fee03 = t336;
    *(uint8_t*)0x7fff001fee02 = t337;
    *(uint8_t*)0x7fff001fee01 = t338;
    *(uint64_t*)0x7fff001fee00 = v5808;

    // 0x181683435: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x61;
    *(uint8_t*)0x7fff001fedd6 = 0x9a;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0xc3;
    *(uint8_t*)0x7fff001fedd3 = 0x92;
    *(uint8_t*)0x7fff001fedd2 = 0xea;
    *(uint8_t*)0x7fff001fedd1 = 0x61;
    *(uint64_t*)0x7fff001fedd0 = v5877;

    // 0x181683441: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xed;
    *(uint64_t*)0x7fff001fed50 = v5894;

    // 0x1816834c7: mov ecx, r8d
    *(bytes<0>*)<sym> = t339;

    // 0x181683509: mov ecx, edi
    *(bytes<0>*)<sym> = t340;

    // 0x181683540: mov ecx, edx
    *(bytes<0>*)<sym> = t341;

    // 0x181683571: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6225;

    // 0x18168358b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6248;

    // 0x1816835cb: mov ecx, edx
    *(bytes<0>*)<sym> = t342;

    // 0x1816835ec: cmp r10, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x181683616: mov ecx, edx
    *(bytes<0>*)<sym> = t344;

    // 0x181683669: mov ecx, edx
    *(bytes<0>*)<sym> = t345;

    // 0x181683679: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t346;
    *(uint8_t*)0x7fff001fedc6 = t347;
    *(uint8_t*)0x7fff001fedc5 = t348;
    *(uint8_t*)0x7fff001fedc4 = t349;
    *(uint8_t*)0x7fff001fedc3 = t350;
    *(uint8_t*)0x7fff001fedc2 = t351;
    *(uint8_t*)0x7fff001fedc1 = t352;
    *(uint64_t*)0x7fff001fedc0 = v6543;

    // 0x1816836cd: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6506;

    // 0x1816837b3: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1816837c7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6945;

    // 0x1816837ce: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6929;

    // 0x1816837d2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6958;

    // 0x18168380a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7044;

    // 0x181683815: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x17;
    *(uint8_t*)0x7fff001fedde = 0xd4;
    *(uint8_t*)0x7fff001feddd = 0xb5;
    *(uint8_t*)0x7fff001feddc = 0xa3;
    *(uint8_t*)0x7fff001feddb = 0x3f;
    *(uint8_t*)0x7fff001fedda = 0x80;
    *(uint8_t*)0x7fff001fedd9 = 0xa8;
    *(uint64_t*)0x7fff001fedd8 = v7061;

    // 0x181683858: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6565;

    // 0x1816838a5: cmp rdi, r12
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1816838b5: cmp r12, r14
    *(bytes<0>*)<sym> = 0x92ea61ff;

    // 0x1816838fb: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x92ea6162;

    // 0x181683901: cmp rcx, r12
    *(bytes<0>*)<sym> = 0x92ea61ff;

    // 0x181683995: mov edx, r9d
    *(bytes<0>*)<sym> = t353;

    // 0x181683998: or edx, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x18168399a: lea r15d, [r9 + rcx]
    *(bytes<0>*)<sym> = t355;

    // 0x1816839a3: and r15d, eax
    *(bytes<0>*)<sym> = t356;

    // 0x1816839a6: neg edx
    *(bytes<0>*)<sym> = t357;

    // 0x1816839a8: lea r8d, [r9 + rdx]
    *(bytes<0>*)<sym> = t358;

    // 0x1816839ac: add r8d, 0xff
    *(bytes<0>*)<sym> = t359;

    // 0x1816839b3: and r8d, eax
    *(bytes<0>*)<sym> = t360;

    // 0x1816839b9: cmp r15d, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x1816839c3: cmp r8d, r15d
    *(bytes<0>*)<sym> = t362;

    // 0x1816839ca: mov ecx, r10d
    *(bytes<0>*)<sym> = t363;

    // 0x1816839cd: sub ecx, r14d
    *(bytes<0>*)<sym> = t364;

    // 0x1816839d9: and edx, eax
    *(bytes<0>*)<sym> = t365;

    // 0x1816839e2: lea r15d, [r10 + rcx]
    *(bytes<0>*)<sym> = t366;

    // 0x1816839e6: and r15d, eax
    *(bytes<0>*)<sym> = t367;

    // 0x1816839f7: cmp edx, r15d
    *(bytes<0>*)<sym> = t368;

    // 0x181683a05: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x17;
    *(uint8_t*)0x7fff001fee46 = 0xd4;
    *(uint8_t*)0x7fff001fee45 = 0xb5;
    *(uint8_t*)0x7fff001fee44 = 0xa3;
    *(uint8_t*)0x7fff001fee43 = 0x3f;
    *(uint8_t*)0x7fff001fee42 = 0x80;
    *(uint8_t*)0x7fff001fee41 = 0xa8;
    *(uint64_t*)0x7fff001fee40 = v7764;

    // 0x181683a09: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t369;
    *(uint8_t*)0x7fff001fee7e = t370;
    *(uint8_t*)0x7fff001fee7d = t371;
    *(uint8_t*)0x7fff001fee7c = t372;
    *(uint8_t*)0x7fff001fee7b = t373;
    *(uint8_t*)0x7fff001fee7a = t374;
    *(uint8_t*)0x7fff001fee79 = t375;
    *(uint64_t*)0x7fff001fee78 = v7473;

    // 0x181683a0e: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v7573;

    // 0x181683a16: add ecx, r14d
    *(bytes<0>*)<sym> = t376;

    // 0x181683a19: neg ecx
    *(bytes<0>*)<sym> = t377;

    // 0x181683a1b: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t378;

    // 0x181683a3d: movzx eax, al
    *(bytes<0>*)<sym> = t379;
    *(bytes<0>*)<sym> = t380;

    // 0x181683ab4: cmp rdx, 0x29
    *(bytes<0>*)<sym> = 0x18725d4c2c4;

    // 0x181683b16: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t381;
    *(uint8_t*)0x7fff001feec6 = t382;
    *(uint8_t*)0x7fff001feec5 = t383;
    *(uint8_t*)0x7fff001feec4 = t384;
    *(uint8_t*)0x7fff001feec3 = t385;
    *(uint8_t*)0x7fff001feec2 = t386;
    *(uint8_t*)0x7fff001feec1 = t387;
    *(uint64_t*)0x7fff001feec0 = v8129;

    // 0x181683ba1: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8274;

    // 0x181683c55: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t388;
    *(uint8_t*)0x7fff001fef0e = t389;
    *(uint8_t*)0x7fff001fef0d = t390;
    *(uint8_t*)0x7fff001fef0c = t391;
    *(uint8_t*)0x7fff001fef0b = t392;
    *(uint8_t*)0x7fff001fef0a = t393;
    *(uint8_t*)0x7fff001fef09 = t394;
    *(uint64_t*)0x7fff001fef08 = v8518;

    // 0x181683cfb: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t395;
    *(uint8_t*)0x7fff001fef66 = t396;
    *(uint8_t*)0x7fff001fef65 = t397;
    *(uint8_t*)0x7fff001fef64 = t398;
    *(uint8_t*)0x7fff001fef63 = t399;
    *(uint8_t*)0x7fff001fef62 = t400;
    *(uint8_t*)0x7fff001fef61 = t401;
    *(uint64_t*)0x7fff001fef60 = v8621;

    // 0x181683d03: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v8696;

    // 0x181683d0b: mov qword ptr [r12 + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8688;

    // 0x181683d64: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8824;

    // 0x181683d9d: mov qword ptr [r12 + 0x188], rsi
    *(uint64_t*)0x7fff001fefc8 = v8885;

    // 0x181683da5: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8877;

    // 0x181683e21: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v9032;

    // 0x181683e63: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9097;

    // 0x1803a50b9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1803a50be;

    // 0x1803a50c6: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1803a50cb;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t402;
    *(uint8_t*)0x7fff001feff6 = t403;
    *(uint8_t*)0x7fff001feff5 = t404;
    *(uint8_t*)0x7fff001feff4 = t405;
    *(uint8_t*)0x7fff001feff3 = t406;
    *(uint8_t*)0x7fff001feff2 = t407;
    *(uint8_t*)0x7fff001feff1 = t408;
    *(uint64_t*)0x7fff001feff0 = v9330;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t409;
    *(uint8_t*)0x7fff001fefee = t410;
    *(uint8_t*)0x7fff001fefed = t411;
    *(uint8_t*)0x7fff001fefec = t412;
    *(uint8_t*)0x7fff001fefeb = t413;
    *(uint8_t*)0x7fff001fefea = t414;
    *(uint8_t*)0x7fff001fefe9 = t415;
    *(uint64_t*)0x7fff001fefe8 = v9334;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t416;
    *(uint8_t*)0x7fff001fefe6 = t417;
    *(uint8_t*)0x7fff001fefe5 = t418;
    *(uint8_t*)0x7fff001fefe4 = t419;
    *(uint8_t*)0x7fff001fefe3 = t420;
    *(uint8_t*)0x7fff001fefe2 = t421;
    *(uint8_t*)0x7fff001fefe1 = t422;
    *(uint64_t*)0x7fff001fefe0 = v9354;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9344;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t423;
    *(uint8_t*)0x7fff001fefd6 = t424;
    *(uint8_t*)0x7fff001fefd5 = t425;
    *(uint8_t*)0x7fff001fefd4 = t426;
    *(uint8_t*)0x7fff001fefd3 = t427;
    *(uint8_t*)0x7fff001fefd2 = t428;
    *(uint8_t*)0x7fff001fefd1 = t429;
    *(uint64_t*)0x7fff001fefd0 = v9350;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t430;
    *(uint8_t*)0x7fff001fefce = t431;
    *(uint8_t*)0x7fff001fefcd = t432;
    *(uint8_t*)0x7fff001fefcc = t433;
    *(uint8_t*)0x7fff001fefcb = t434;
    *(uint8_t*)0x7fff001fefca = t435;
    *(uint8_t*)0x7fff001fefc9 = t436;
    *(uint64_t*)0x7fff001fefc8 = v9308;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t437;
    *(uint8_t*)0x7fff001fefc6 = t438;
    *(uint8_t*)0x7fff001fefc5 = t439;
    *(uint8_t*)0x7fff001fefc4 = t440;
    *(uint8_t*)0x7fff001fefc3 = t441;
    *(uint8_t*)0x7fff001fefc2 = t442;
    *(uint8_t*)0x7fff001fefc1 = t443;
    *(uint64_t*)0x7fff001fefc0 = v9364;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t444;
    *(uint8_t*)0x7fff001fefbe = t445;
    *(uint8_t*)0x7fff001fefbd = t446;
    *(uint8_t*)0x7fff001fefbc = t447;
    *(uint8_t*)0x7fff001fefbb = t448;
    *(uint8_t*)0x7fff001fefba = t449;
    *(uint8_t*)0x7fff001fefb9 = t450;
    *(uint64_t*)0x7fff001fefb8 = v9342;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v9492;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v9492;

    // 0x180185cd8: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9598;

    // 0x180185d15: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9645;

    // 0x180185d4d: call r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5d;
    *(uint64_t*)0x7fff001fef68 = 0x180185d50;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0xa7a9e26ed3947570: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0xa7a9e26ed3947572: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;
```
