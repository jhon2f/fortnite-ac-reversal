# Devirtualized pseudocode — chain driver_1403fdd3d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fdd3d` |
| seed | `0x17ffc33ccd03b247` |
| insns_emulated | `3986` |
| expected_insns | `1466` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa5eeb1d428b710db` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1342 |
| raw mem_writes | 6598 |
| stmts after lifting | 3104 |
| constant-only writes before fold | 1727 |
| constant-only writes after fold  | 1727 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 978 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0xa5eeb1d428b6fda7
   rcx = 0x7fff001ff060
   rdx = 0x7fff001ff0a0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa5eeb1d428b710dd
```

## CSE common sub-expressions

```
    t1 = (v3157 - v2887)
    t2 = (v3244 & v3242)
    t3 = (0x2a4 + v2934)
    t4 = (v3253 & v3242)
    t5 = (v3262 >> 0x29)
    t6 = zext<?>(v3279)
    t7 = (v3280 << 0x29)
    t8 = (v3255 - v2887)
    t9 = (v3295 + v3288)
   t10 = (v3372 >> 0x23)
   t11 = (v3359 + v3381)
   t12 = (v3383 & v3391)
   t13 = zext<?>(v3408)
   t14 = (v3409 << 0x23)
   t15 = (v3393 - v2887)
   t16 = (v3426 + v3419)
   t17 = (v3033 - v2887)
   t18 = (v3853 + v3860)
   t19 = (v3876 + v3868)
   t20 = (v3860 + v3894)
   t21 = (v3917 + v3909)
   t22 = (v4014 - v3035)
   t23 = (v4050 - v3061)
   t24 = (v5668 ^ v5664)
   t25 = (v5670 * v5664)
   t26 = (v5681 >> 0x3c)
   t27 = (v5690 >> 0x20)
   t28 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
   t29 = (v5708 ^ v5706)
   t30 = (v5712 * v5706)
   t31 = (v5723 >> 0x3c)
   t32 = (v5732 >> 0x20)
   t33 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
   t34 = (v5699 ^ v5677)
   t35 = (v5748 * v5664)
   t36 = (v5741 ^ v5719)
   t37 = (v5759 * v5706)
   t38 = (v5772 ^ v5770)
   t39 = (v5774 * v5770)
   t40 = (v5785 >> 0x3c)
   t41 = (v5794 >> 0x20)
   t42 = (v5796 >> (zext<64>(extract<7:0>(v5787)) & 0x3f))
   t43 = (v5803 ^ v5781)
   t44 = (v5810 * v5770)
   t45 = (v5817 ^ v5755)
   t46 = (v5830 ^ v5828)
   t47 = (v5832 * v5828)
   t48 = (v5843 >> 0x3c)
   t49 = (v5852 >> 0x20)
   t50 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
   t51 = (v5868 ^ v5821)
   t52 = (v5861 ^ v5839)
   t53 = (v5877 * v5828)
   t54 = (v5884 ^ v5755)
   t55 = (v5895 ^ v5888)
   t56 = (v5766 ^ v5755)
   t57 = (v5922 + v5904)
   t58 = (v5897 | v5870)
   t59 = concat(0x0, ((v5944 == 1) ? 0x1 : 0x0))
   t60 = (v5950 ^ v5948)
   t61 = (v5952 * v5948)
   t62 = (v5963 >> 0x3c)
   t63 = (v5972 >> 0x20)
   t64 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
   t65 = (v5981 ^ v5959)
   t66 = (v5988 * v5948)
   t67 = (v5995 ^ v5755)
   t68 = concat(0x0, ((v6014 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v6020)
   t70 = (v6045 ^ v6041)
   t71 = (v6047 * v6041)
   t72 = (v6058 >> 0x3c)
   t73 = (v6067 >> 0x20)
   t74 = (v6069 >> (zext<64>(extract<7:0>(v6060)) & 0x3f))
   t75 = (v6085 ^ v6083)
   t76 = (v6087 * v6083)
   t77 = (v6098 >> 0x3c)
   t78 = (v6107 >> 0x20)
   t79 = (v6109 >> (zext<64>(extract<7:0>(v6100)) & 0x3f))
   t80 = (v6076 ^ v6054)
   t81 = (v6123 * v6041)
   t82 = (v6116 ^ v6094)
   t83 = (v6134 * v6083)
   t84 = (v5924 * v6028)
   t85 = (v6186 - v6145)
   t86 = (v6130 ^ v6141)
   t87 = (v6207 ^ v6200)
   t88 = concat(0x0, ((v6214 == 1) ? 0x1 : 0x0))
   t89 = (v6235 ^ v6233)
   t90 = (v6237 * v6233)
   t91 = (v6248 >> 0x3c)
   t92 = (v6257 >> 0x20)
   t93 = (v6259 >> (zext<64>(extract<7:0>(v6250)) & 0x3f))
   t94 = (v6266 ^ v6244)
   t95 = (v6313 * v6233)
   t96 = (v6320 ^ v6141)
   t97 = (v6331 ^ v6324)
   t98 = concat(0xa5eeb1d428b6fd, ((v6338 == 1) ? 0x1 : 0x0))
   t99 = (v6359 ^ v6357)
  t100 = (v6361 * v6357)
  t101 = (v6372 >> 0x3c)
  t102 = (v6381 >> 0x20)
  t103 = (v6383 >> (zext<64>(extract<7:0>(v6374)) & 0x3f))
  t104 = (v6390 ^ v6368)
  t105 = (v6418 * v6357)
  t106 = (v6425 ^ v6141)
  t107 = (v6436 ^ v6429)
  t108 = concat(extract<63:8>(v6368), ((v6443 == 1) ? 0x1 : 0x0))
  t109 = (v6043 ^ v6462)
  t110 = (v6464 * v6462)
  t111 = (v6475 >> 0x3c)
  t112 = (v6484 >> 0x20)
  t113 = (v6486 >> (zext<64>(extract<7:0>(v6477)) & 0x3f))
  t114 = (v6493 ^ v6471)
  t115 = (v6500 * v6462)
  t116 = (v6507 ^ v6141)
  t117 = (v6537 - v6529)
  t118 = (v6547 + v6539)
  t119 = zext<?>(v6557)
  t120 = concat(extract<63:8>(v6558), (((v6338 == 1) ? 0x1 : 0x0) & ((v6214 == 1) ? 0x1 : 0x0)))
  t121 = concat(extract<63:8>(v6558), ((((v6338 == 1) ? 0x1 : 0x0) & ((v6214 == 1) ? 0x1 : 0x0)) & ((v6443 == 1) ? 0x1 : 0x0)))
  t122 = zext<?>(v6575)
  t123 = -(v6725)
  t124 = (v6735 - v6600)
  t125 = (v7073 + v7063)
  t126 = (v7133 ^ v7129)
  t127 = (v7135 * v7129)
  t128 = (v7146 >> 0x3c)
  t129 = (v7155 >> 0x20)
  t130 = (v7157 >> (zext<64>(extract<7:0>(v7148)) & 0x3f))
  t131 = (v7171 + v7121)
  t132 = (v7164 ^ v7142)
  t133 = (v7181 * v7129)
  t134 = (v7194 ^ v7192)
  t135 = (v7196 * v7192)
  t136 = (v7207 >> 0x3c)
  t137 = (v7216 >> 0x20)
  t138 = (v7218 >> (zext<64>(extract<7:0>(v7209)) & 0x3f))
  t139 = (v7225 ^ v7203)
  t140 = (v7232 * v7192)
  t141 = (v7188 ^ v7239)
  t142 = (v7250 ^ v7243)
  t143 = (v7261 ^ v7259)
  t144 = (v7265 * v7259)
  t145 = (v7276 >> 0x3c)
  t146 = (v7285 >> 0x20)
  t147 = (v7287 >> (zext<64>(extract<7:0>(v7278)) & 0x3f))
  t148 = (v7294 ^ v7272)
  t149 = (v7301 * v7259)
  t150 = (v7308 ^ v7239)
  t151 = (v7319 ^ v7312)
  t152 = (v7321 | v7252)
  t153 = concat(0xe73e20, ((v7361 == 1) ? 0x1 : 0x0))
  t154 = (v7384 ^ v7382)
  t155 = (v7388 * v7382)
  t156 = (v7399 >> 0x3c)
  t157 = (v7408 >> 0x20)
  t158 = (v7410 >> (zext<64>(extract<7:0>(v7401)) & 0x3f))
  t159 = (v7417 ^ v7395)
  t160 = (v7441 * v7382)
  t161 = (v7448 ^ v7239)
  t162 = concat(0x0, ((v7474 == 1) ? 0x1 : 0x0))
  t163 = (v7386 ^ v7489)
  t164 = (v7491 * v7489)
  t165 = (v7502 >> 0x3c)
  t166 = (v7511 >> 0x20)
  t167 = (v7513 >> (zext<64>(extract<7:0>(v7504)) & 0x3f))
  t168 = (v7520 ^ v7498)
  t169 = (v7527 * v7489)
  t170 = (v7534 ^ v7239)
  t171 = (v7556 - v6600)
  t172 = (v7590 + v7582)
  t173 = (v6600 + v2792)
  t174 = (v7646 * v7648)
  t175 = (v7650 + v7654)
  t176 = (v7656 * v6021)
  t177 = (v7698 - v7664)
  t178 = (v7691 + v7700)
  t179 = (v7720 + v7648)
  t180 = (v7722 - v7664)
  t181 = (v7738 + v7746)
  t182 = (v7775 + v7700)
  t183 = (v7790 * v7648)
  t184 = (v7792 + v7654)
  t185 = (v7833 - v7664)
  t186 = (v7664 + v7806)
  t187 = (v7993 | v6333)
  t188 = (v8033 - v8031)
  t189 = (v7995 | v6209)
  t190 = (0xfffffffffffade63 + (v8072 + v7638))
  t191 = concat(0x562f8b7b38c449, ((v8070 == 0) ? 0x1 : 0x0))
  t192 = concat(0x562f8b7b38c449, (((v8070 == 0) ? 0x1 : 0x0) | 0x1))
  t193 = zext<?>(v8121)
  t194 = zext<?>(v8126)
  t195 = (v8134 * v8035)
  t196 = (v8141 + v8031)
  t197 = (v8210 - v8212)
  t198 = (v8236 - v8234)
  t199 = (v8399 | v8401)
  t200 = (v8397 + v8401)
  t201 = (v8412 - v8403)
  t202 = (v8422 & v8424)
  t203 = (v8433 & v8424)
  t204 = (v8451 >> 0x29)
  t205 = zext<?>(v8462)
  t206 = zext<?>(v8478)
  t207 = (v8487 & v8414)
  t208 = zext<?>(v8504)
  t209 = (v8505 << 0x29)
  t210 = (v8513 | v8489)
  t211 = (v8527 - v8529)
  t212 = (v8553 * v8520)
  t213 = (v8555 - v8545)
  t214 = (v8410 & v8573)
  t215 = (v8596 >> 0x23)
  t216 = zext<?>(v8607)
  t217 = zext<?>(v8623)
  t218 = (v8414 & v8573)
  t219 = zext<?>(v8647)
  t220 = (v8648 << 0x23)
  t221 = (v8632 - v8545)
  t222 = (v8676 + v8669)
  t223 = (v8773 * v8781)
  t224 = (v8783 + v8771)
  t225 = (v8797 - v8787)
  t226 = (v8815 - v8787)
  t227 = -(v8787)
  t228 = (v8979 * v8520)
  t229 = (v8520 - v8401)
  t230 = (v8981 - v8997)
  t231 = (v9050 - v8997)
  t232 = (v9138 + v3805)
  t233 = (v9140 * v9180)
  t234 = (v9191 - v9187)
  t235 = (v9187 + v9119)
  t236 = (v9234 - v9232)
  t237 = (v9267 + v3061)
  t238 = (v9269 * v9180)
  t239 = (v9281 - v9277)
  t240 = (v9277 + v7806)
  t241 = concat(0x44e7a28d9c593a, ((v6443 == 1) ? 0x1 : 0x0))
  t242 = concat(0x44e7a28d9c593a, (((v6443 == 1) ? 0x1 : 0x0) & ((v6338 == 1) ? 0x1 : 0x0)))
  t243 = concat(0x44e7a28d9c593a, ((((v6443 == 1) ? 0x1 : 0x0) & ((v6338 == 1) ? 0x1 : 0x0)) & ((v6214 == 1) ? 0x1 : 0x0)))
  t244 = zext<?>(v9542)
  t245 = (v10048 + v10050)
  t246 = (v10062 * v10052)
  t247 = (v10050 - v10064)
  t248 = (v10068 + v10076)
  t249 = (v10052 - v10064)
  t250 = (v10064 + v9119)
  t251 = (v10147 - v10145)
  t252 = (v10157 + v10149)
  t253 = (v10181 - v10173)
  t254 = (v10191 + v10183)
  t255 = (v10076 - v10173)
  t256 = (v10217 - v10215)
  t257 = (v10233 + v10225)
  t258 = (v10173 + v10215)
  t259 = (v10259 + v10251)
  t260 = (v10324 + v7538)
  t261 = (v10366 * v10060)
  t262 = (v10385 + v10370)
  t263 = (v10407 + v10399)
  t264 = (v10429 + v10421)
  t265 = (v10368 * v10443)
  t266 = (v10443 + v10449)
  t267 = (v10479 + v10469)
  t268 = (v10445 + v10338)
  t269 = (v10541 + v10533)
  t270 = (v10543 + v8074)
  t271 = extract<63:56>(v2048)
  t272 = extract<55:48>(v2048)
  t273 = extract<47:40>(v2048)
  t274 = extract<39:32>(v2048)
  t275 = extract<31:24>(v2048)
  t276 = extract<23:16>(v2048)
  t277 = extract<15:8>(v2048)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2054)
  t286 = extract<55:48>(v2054)
  t287 = extract<47:40>(v2054)
  t288 = extract<39:32>(v2054)
  t289 = extract<31:24>(v2054)
  t290 = extract<23:16>(v2054)
  t291 = extract<15:8>(v2054)
  t292 = extract<63:56>(v2058)
  t293 = extract<55:48>(v2058)
  t294 = extract<47:40>(v2058)
  t295 = extract<39:32>(v2058)
  t296 = extract<31:24>(v2058)
  t297 = extract<23:16>(v2058)
  t298 = extract<15:8>(v2058)
  t299 = extract<63:56>(v2056)
  t300 = extract<55:48>(v2056)
  t301 = extract<47:40>(v2056)
  t302 = extract<39:32>(v2056)
  t303 = extract<31:24>(v2056)
  t304 = extract<23:16>(v2056)
  t305 = extract<15:8>(v2056)
  t306 = extract<63:56>(v2051)
  t307 = extract<55:48>(v2051)
  t308 = extract<47:40>(v2051)
  t309 = extract<39:32>(v2051)
  t310 = extract<31:24>(v2051)
  t311 = extract<23:16>(v2051)
  t312 = extract<15:8>(v2051)
  t313 = extract<63:56>(v2053)
  t314 = extract<55:48>(v2053)
  t315 = extract<47:40>(v2053)
  t316 = extract<39:32>(v2053)
  t317 = extract<31:24>(v2053)
  t318 = extract<23:16>(v2053)
  t319 = extract<15:8>(v2053)
  t320 = extract<63:56>(v2055)
  t321 = extract<55:48>(v2055)
  t322 = extract<47:40>(v2055)
  t323 = extract<39:32>(v2055)
  t324 = extract<31:24>(v2055)
  t325 = extract<23:16>(v2055)
  t326 = extract<15:8>(v2055)
  t327 = extract<63:56>(v2057)
  t328 = extract<55:48>(v2057)
  t329 = extract<47:40>(v2057)
  t330 = extract<39:32>(v2057)
  t331 = extract<31:24>(v2057)
  t332 = extract<23:16>(v2057)
  t333 = extract<15:8>(v2057)
  t334 = extract<63:56>(v2403)
  t335 = extract<55:48>(v2403)
  t336 = extract<47:40>(v2403)
  t337 = extract<39:32>(v2403)
  t338 = extract<31:24>(v2403)
  t339 = extract<23:16>(v2403)
  t340 = extract<15:8>(v2403)
  t341 = extract<63:56>(v2059)
  t342 = extract<55:48>(v2059)
  t343 = extract<47:40>(v2059)
  t344 = extract<39:32>(v2059)
  t345 = extract<31:24>(v2059)
  t346 = extract<23:16>(v2059)
  t347 = extract<15:8>(v2059)
  t348 = extract<63:56>(v2049)
  t349 = extract<55:48>(v2049)
  t350 = extract<47:40>(v2049)
  t351 = extract<39:32>(v2049)
  t352 = extract<31:24>(v2049)
  t353 = extract<23:16>(v2049)
  t354 = extract<15:8>(v2049)
  t355 = extract<63:56>(v2805)
  t356 = extract<55:48>(v2805)
  t357 = extract<47:40>(v2805)
  t358 = extract<39:32>(v2805)
  t359 = extract<31:24>(v2805)
  t360 = extract<23:16>(v2805)
  t361 = extract<15:8>(v2805)
  t362 = extract<63:56>(v2818)
  t363 = extract<55:48>(v2818)
  t364 = extract<47:40>(v2818)
  t365 = extract<39:32>(v2818)
  t366 = extract<31:24>(v2818)
  t367 = extract<23:16>(v2818)
  t368 = extract<15:8>(v2818)
  t369 = extract<63:56>(v2942)
  t370 = extract<55:48>(v2942)
  t371 = extract<47:40>(v2942)
  t372 = extract<39:32>(v2942)
  t373 = extract<31:24>(v2942)
  t374 = extract<23:16>(v2942)
  t375 = extract<15:8>(v2942)
  t376 = extract<63:56>(v2994)
  t377 = extract<55:48>(v2994)
  t378 = extract<47:40>(v2994)
  t379 = extract<39:32>(v2994)
  t380 = extract<31:24>(v2994)
  t381 = extract<23:16>(v2994)
  t382 = extract<15:8>(v2994)
  t383 = extract<63:56>(v3020)
  t384 = extract<55:48>(v3020)
  t385 = extract<47:40>(v3020)
  t386 = extract<39:32>(v3020)
  t387 = extract<31:24>(v3020)
  t388 = extract<23:16>(v3020)
  t389 = extract<15:8>(v3020)
  t390 = extract<63:56>(v3035)
  t391 = extract<55:48>(v3035)
  t392 = extract<47:40>(v3035)
  t393 = extract<39:32>(v3035)
  t394 = extract<31:24>(v3035)
  t395 = extract<23:16>(v3035)
  t396 = extract<15:8>(v3035)
  t397 = extract<63:56>(v3048)
  t398 = extract<55:48>(v3048)
  t399 = extract<47:40>(v3048)
  t400 = extract<39:32>(v3048)
  t401 = extract<31:24>(v3048)
  t402 = extract<23:16>(v3048)
  t403 = extract<15:8>(v3048)
  t404 = extract<63:56>(v3061)
  t405 = extract<55:48>(v3061)
  t406 = extract<47:40>(v3061)
  t407 = extract<39:32>(v3061)
  t408 = extract<31:24>(v3061)
  t409 = extract<23:16>(v3061)
  t410 = extract<15:8>(v3061)
  t411 = extract<63:56>(v3100)
  t412 = extract<55:48>(v3100)
  t413 = extract<47:40>(v3100)
  t414 = extract<39:32>(v3100)
  t415 = extract<31:24>(v3100)
  t416 = extract<23:16>(v3100)
  t417 = extract<15:8>(v3100)
  t418 = (v3255 - v3246)
  t419 = (extract<31:0>(v3264) + zext<?>(v3273))
  t420 = extract<63:56>(v2934)
  t421 = extract<55:48>(v2934)
  t422 = extract<47:40>(v2934)
  t423 = extract<39:32>(v2934)
  t424 = extract<31:24>(v2934)
  t425 = extract<23:16>(v2934)
  t426 = extract<15:8>(v2934)
  t427 = (v3393 - v3381)
  t428 = (extract<31:0>(v3374) + zext<?>(v3402))
  t429 = extract<63:56>(v4035)
  t430 = extract<55:48>(v4035)
  t431 = extract<47:40>(v4035)
  t432 = extract<39:32>(v4035)
  t433 = extract<31:24>(v4035)
  t434 = extract<23:16>(v4035)
  t435 = extract<15:8>(v4035)
  t436 = extract<63:56>(v4060)
  t437 = extract<55:48>(v4060)
  t438 = extract<47:40>(v4060)
  t439 = extract<39:32>(v4060)
  t440 = extract<31:24>(v4060)
  t441 = extract<23:16>(v4060)
  t442 = extract<15:8>(v4060)
  t443 = extract<63:56>(v5904)
  t444 = extract<55:48>(v5904)
  t445 = extract<47:40>(v5904)
  t446 = extract<39:32>(v5904)
  t447 = extract<31:24>(v5904)
  t448 = extract<23:16>(v5904)
  t449 = extract<15:8>(v5904)
  t450 = (v5999 - v6006)
  t451 = (extract<31:0>(v6018) & extract<31:0>(v5946))
  t452 = extract<63:56>(v6021)
  t453 = extract<55:48>(v6021)
  t454 = extract<47:40>(v6021)
  t455 = extract<39:32>(v6021)
  t456 = extract<31:24>(v6020)
  t457 = extract<23:16>(v6020)
  t458 = extract<15:8>(v6020)
  t459 = extract<63:56>(v6209)
  t460 = extract<55:48>(v6209)
  t461 = extract<47:40>(v6209)
  t462 = extract<39:32>(v6209)
  t463 = extract<31:24>(v6209)
  t464 = extract<23:16>(v6209)
  t465 = extract<15:8>(v6209)
  t466 = ((v6214 == 1) ? 0x1 : 0x0)
  t467 = extract<63:56>(v6333)
  t468 = extract<55:48>(v6333)
  t469 = extract<47:40>(v6333)
  t470 = extract<39:32>(v6333)
  t471 = extract<31:24>(v6333)
  t472 = extract<23:16>(v6333)
  t473 = extract<15:8>(v6333)
  t474 = ((v6338 == 1) ? 0x1 : 0x0)
  t475 = extract<63:56>(v6438)
  t476 = extract<55:48>(v6438)
  t477 = extract<47:40>(v6438)
  t478 = extract<39:32>(v6438)
  t479 = extract<31:24>(v6438)
  t480 = extract<23:16>(v6438)
  t481 = extract<15:8>(v6438)
  t482 = ((v6443 == 1) ? 0x1 : 0x0)
  t483 = extract<63:56>(v6511)
  t484 = extract<55:48>(v6511)
  t485 = extract<47:40>(v6511)
  t486 = extract<39:32>(v6511)
  t487 = extract<31:24>(v6511)
  t488 = extract<23:16>(v6511)
  t489 = extract<15:8>(v6511)
  t490 = extract<31:0>(v6351)
  t491 = ((((v6338 == 1) ? 0x1 : 0x0) & ((v6214 == 1) ? 0x1 : 0x0)) & ((v6443 == 1) ? 0x1 : 0x0))
  t492 = zext<?>(v6574)
  t493 = (v7459 - v7466)
  t494 = extract<63:56>(v7538)
  t495 = extract<55:48>(v7538)
  t496 = extract<47:40>(v7538)
  t497 = extract<39:32>(v7538)
  t498 = extract<31:24>(v7538)
  t499 = extract<23:16>(v7538)
  t500 = extract<15:8>(v7538)
  t501 = extract<63:56>(v8074)
  t502 = extract<55:48>(v8074)
  t503 = extract<47:40>(v8074)
  t504 = extract<39:32>(v8074)
  t505 = extract<31:24>(v8074)
  t506 = extract<23:16>(v8074)
  t507 = extract<15:8>(v8074)
  t508 = extract<63:56>(v7985)
  t509 = extract<55:48>(v7985)
  t510 = extract<47:40>(v7985)
  t511 = extract<39:32>(v7985)
  t512 = extract<31:24>(v7985)
  t513 = extract<23:16>(v7985)
  t514 = extract<15:8>(v7985)
  t515 = (((v8070 == 0) ? 0x1 : 0x0) | 0x1)
  t516 = zext<?>(v8120)
  t517 = (0xbf & v8121)
  t518 = extract<63:56>(v8145)
  t519 = extract<55:48>(v8145)
  t520 = extract<47:40>(v8145)
  t521 = extract<39:32>(v8145)
  t522 = extract<31:24>(v8145)
  t523 = extract<23:16>(v8145)
  t524 = extract<15:8>(v8145)
  t525 = extract<63:56>(v8250)
  t526 = extract<55:48>(v8250)
  t527 = extract<47:40>(v8250)
  t528 = extract<39:32>(v8250)
  t529 = extract<31:24>(v8250)
  t530 = extract<23:16>(v8250)
  t531 = extract<15:8>(v8250)
  t532 = extract<63:56>(v8226)
  t533 = extract<55:48>(v8226)
  t534 = extract<47:40>(v8226)
  t535 = extract<39:32>(v8226)
  t536 = extract<31:24>(v8226)
  t537 = extract<23:16>(v8226)
  t538 = extract<15:8>(v8226)
  t539 = (0x7b3400 | extract<31:0>(v8453))
  t540 = (v8435 - v8426)
  t541 = ((0x7b3400 + extract<31:0>(v8453)) + zext<?>(v8472))
  t542 = (v8435 - v8489)
  t543 = (v8478 - (v8462 + zext<?>(v8498)))
  t544 = (0x1ecd0000 | extract<31:0>(v8598))
  t545 = (v8582 - v8575)
  t546 = ((0x1ecd0000 + extract<31:0>(v8598)) + zext<?>(v8617))
  t547 = (v8582 - v8632)
  t548 = (v8623 - (v8607 + zext<?>(v8641)))
  t549 = extract<63:56>(v8656)
  t550 = extract<55:48>(v8656)
  t551 = extract<47:40>(v8656)
  t552 = extract<39:32>(v8656)
  t553 = extract<31:24>(v8656)
  t554 = extract<23:16>(v8656)
  t555 = extract<15:8>(v8656)
  t556 = extract<63:56>(v8744)
  t557 = extract<55:48>(v8744)
  t558 = extract<47:40>(v8744)
  t559 = extract<39:32>(v8744)
  t560 = extract<31:24>(v8744)
  t561 = extract<23:16>(v8744)
  t562 = extract<15:8>(v8744)
  t563 = extract<63:56>(v9090)
  t564 = extract<55:48>(v9090)
  t565 = extract<47:40>(v9090)
  t566 = extract<39:32>(v9090)
  t567 = extract<31:24>(v9090)
  t568 = extract<23:16>(v9090)
  t569 = extract<15:8>(v9090)
  t570 = extract<63:56>(v9213)
  t571 = extract<55:48>(v9213)
  t572 = extract<47:40>(v9213)
  t573 = extract<39:32>(v9213)
  t574 = extract<31:24>(v9213)
  t575 = extract<23:16>(v9213)
  t576 = extract<15:8>(v9213)
  t577 = extract<63:56>(v9248)
  t578 = extract<55:48>(v9248)
  t579 = extract<47:40>(v9248)
  t580 = extract<39:32>(v9248)
  t581 = extract<31:24>(v9248)
  t582 = extract<23:16>(v9248)
  t583 = extract<15:8>(v9248)
  t584 = extract<63:56>(v9303)
  t585 = extract<55:48>(v9303)
  t586 = extract<47:40>(v9303)
  t587 = extract<39:32>(v9303)
  t588 = extract<31:24>(v9303)
  t589 = extract<23:16>(v9303)
  t590 = extract<15:8>(v9303)
  t591 = ((((v6443 == 1) ? 0x1 : 0x0) & ((v6338 == 1) ? 0x1 : 0x0)) & ((v6214 == 1) ? 0x1 : 0x0))
  t592 = zext<?>(v9541)
  t593 = extract<63:56>(v9621)
  t594 = extract<55:48>(v9621)
  t595 = extract<47:40>(v9621)
  t596 = extract<39:32>(v9621)
  t597 = extract<31:24>(v9621)
  t598 = extract<23:16>(v9621)
  t599 = extract<15:8>(v9621)
  t600 = extract<63:56>(v8971)
  t601 = extract<55:48>(v8971)
  t602 = extract<47:40>(v8971)
  t603 = extract<39:32>(v8971)
  t604 = extract<31:24>(v8971)
  t605 = extract<23:16>(v8971)
  t606 = extract<15:8>(v8971)
  t607 = extract<63:56>(v9758)
  t608 = extract<55:48>(v9758)
  t609 = extract<47:40>(v9758)
  t610 = extract<39:32>(v9758)
  t611 = extract<31:24>(v9758)
  t612 = extract<23:16>(v9758)
  t613 = extract<15:8>(v9758)
  t614 = extract<63:56>(v9816)
  t615 = extract<55:48>(v9816)
  t616 = extract<47:40>(v9816)
  t617 = extract<39:32>(v9816)
  t618 = extract<31:24>(v9816)
  t619 = extract<23:16>(v9816)
  t620 = extract<15:8>(v9816)
  t621 = extract<63:56>(v9847)
  t622 = extract<55:48>(v9847)
  t623 = extract<47:40>(v9847)
  t624 = extract<39:32>(v9847)
  t625 = extract<31:24>(v9847)
  t626 = extract<23:16>(v9847)
  t627 = extract<15:8>(v9847)
  t628 = extract<63:56>(v9937)
  t629 = extract<55:48>(v9937)
  t630 = extract<47:40>(v9937)
  t631 = extract<39:32>(v9937)
  t632 = extract<31:24>(v9937)
  t633 = extract<23:16>(v9937)
  t634 = extract<15:8>(v9937)
  t635 = extract<63:56>(v10126)
  t636 = extract<55:48>(v10126)
  t637 = extract<47:40>(v10126)
  t638 = extract<39:32>(v10126)
  t639 = extract<31:24>(v10126)
  t640 = extract<23:16>(v10126)
  t641 = extract<15:8>(v10126)
  t642 = extract<63:56>(v10275)
  t643 = extract<55:48>(v10275)
  t644 = extract<47:40>(v10275)
  t645 = extract<39:32>(v10275)
  t646 = extract<31:24>(v10275)
  t647 = extract<23:16>(v10275)
  t648 = extract<15:8>(v10275)
  t649 = extract<7:0>(v10617)
  t650 = (0x2 * extract<7:0>(v10617))
  t651 = (0x3 * extract<7:0>(v10617))
  t652 = (0x4 * extract<7:0>(v10617))
  t653 = (0x5 * extract<7:0>(v10617))
  t654 = (0x6 * extract<7:0>(v10617))
  t655 = (0x7 * extract<7:0>(v10617))
  t656 = (0x8 * extract<7:0>(v10617))
  t657 = (0x9 * extract<7:0>(v10617))
  t658 = (0xa * extract<7:0>(v10617))
  t659 = (0xb * extract<7:0>(v10617))
  t660 = (0xc * extract<7:0>(v10617))
  t661 = (0xd * extract<7:0>(v10617))
  t662 = (0xe * extract<7:0>(v10617))
  t663 = (0xf * extract<7:0>(v10617))
  t664 = (0x10 * extract<7:0>(v10617))
  t665 = (0x11 * extract<7:0>(v10617))
  t666 = (0x12 * extract<7:0>(v10617))
  t667 = (0x13 * extract<7:0>(v10617))
  t668 = (0x14 * extract<7:0>(v10617))
  t669 = (0x15 * extract<7:0>(v10617))
  t670 = (0x16 * extract<7:0>(v10617))
  t671 = (0x17 * extract<7:0>(v10617))
  t672 = (0x18 * extract<7:0>(v10617))
  t673 = (0x19 * extract<7:0>(v10617))
  t674 = (0x1a * extract<7:0>(v10617))
  t675 = (0x1b * extract<7:0>(v10617))
  t676 = (0x1c * extract<7:0>(v10617))
  t677 = (0x1d * extract<7:0>(v10617))
  t678 = (0x1e * extract<7:0>(v10617))
  t679 = (0x1f * extract<7:0>(v10617))
  t680 = (0x20 * extract<7:0>(v10617))
  t681 = (0x21 * extract<7:0>(v10617))
  t682 = (0x22 * extract<7:0>(v10617))
  t683 = (0x23 * extract<7:0>(v10617))
  t684 = (0x24 * extract<7:0>(v10617))
  t685 = (0x25 * extract<7:0>(v10617))
  t686 = (0x26 * extract<7:0>(v10617))
  t687 = (0x27 * extract<7:0>(v10617))
  t688 = (0x28 * extract<7:0>(v10617))
  t689 = (0x29 * extract<7:0>(v10617))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f013bc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f18b68: mov rbp, rsp
    rbp = v2770;

    // 0x141f18b72: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f18b7d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f18b89: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141f18ba1: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141f18bad: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141f18c0a: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141f18c1c: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141f18c2b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141f18c58: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141f18c67: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141f18c73: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141f18c82: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x141f18c8a: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141f18c99: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141f18ca8: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141f18cd5: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141f18d0c: mov rdx, r8
    rdx = v3035;

    // 0x141f18d0f: sub rdx, rbx
    rdx = t1;

    // 0x141f18d16: mov rax, rsi
    rax = v3155;

    // 0x141f18d30: sub rsi, rdx
    rsi = v3193;

    // 0x141f18d40: add rdx, rbx
    rdx = v2887;

    // 0x141f18d55: mov rsi, r11
    rsi = v2934;

    // 0x141f18d58: and rsi, r9
    rsi = t2;

    // 0x141f18d5b: lea r8, [r11 + 0x2a4]
    r8 = t3;

    // 0x141f18d62: and r8, r9
    r8 = t4;

    // 0x141f18d65: mov r9, r11
    r9 = v2934;

    // 0x141f18d68: shr r9, 0x29
    r9 = t5;

    // 0x141f18d6f: adc r9d, 0
    r9 = t6;

    // 0x141f18d73: shl r9, 0x29
    r9 = t7;

    // 0x141f18d77: sub r8, rbx
    r8 = t8;

    // 0x141f18d7a: add r8, r9
    r8 = t9;

    // 0x141f18da8: mov rsi, r11
    rsi = v2934;

    // 0x141f18db2: mov r9, r11
    r9 = v2934;

    // 0x141f18db5: shr r9, 0x23
    r9 = t10;

    // 0x141f18dbf: add rsi, r11
    rsi = t11;

    // 0x141f18dcc: and rsi, r15
    rsi = t12;

    // 0x141f18dd2: adc r9d, 0
    r9 = t13;

    // 0x141f18ddb: shl r9, 0x23
    r9 = t14;

    // 0x141f18ddf: sub rsi, rbx
    rsi = t15;

    // 0x141f18de2: add rsi, r9
    rsi = t16;

    // 0x141f18de5: sub rsi, r8
    rsi = v3434;

    // 0x141f18dec: add rsi, r8
    rsi = v3311;

    // 0x141f18df9: mov rdx, rdi
    rdx = v3464;

    // 0x141f18dfc: mov r9, rdi
    r9 = v3464;

    // 0x141f18e1f: or rdx, rdi
    rdx = v3499;

    // 0x141f18e22: mov rdi, r8
    rdi = v3497;

    // 0x141f18e25: mov r11, r8
    r11 = v3497;

    // 0x141f18e4a: lea rdx, [rsi + rbp]
    rdx = v2782;

    // 0x141f18e5c: mov rdi, r9
    rdi = v3468;

    // 0x141f18efa: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2844;

    // 0x141f18f5a: sub r10, rbx
    r10 = t17;

    // 0x141f18f5d: add rdi, r10
    rdi = t18;

    // 0x141f18f6a: add r9, rdi
    r9 = t19;

    // 0x141f18f6d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3155;

    // 0x141f18f85: add r10, rdi
    r10 = t20;

    // 0x141f18f88: sub r10, r9
    r10 = v3901;

    // 0x141f18f95: add r11, r10
    r11 = t21;

    // 0x141f18fa8: sub rax, r9
    rax = v3936;

    // 0x141f18fab: add r9, rbx
    r9 = v2887;

    // 0x141f18fae: mov r8, qword ptr [rbp - 0x80]
    r8 = v3346;

    // 0x141f18fb6: add r9, r11
    r9 = v3952;

    // 0x141f18fbd: sub rax, r11
    rax = v3944;

    // 0x141f18fd1: mov r9, rbx
    r9 = v2887;

    // 0x141f18fd4: sub r9, qword ptr [rbp - 0x88]
    r9 = t22;

    // 0x141f18fe4: imul r9, rax
    r9 = v4016;

    // 0x141f18fec: mov r9, rbx
    r9 = v2887;

    // 0x141f18fef: sub r9, qword ptr [rbp - 0xf8]
    r9 = t23;

    // 0x141f18ff6: imul r9, rax
    r9 = v4052;

    // 0x141f1900b: mov rax, qword ptr [rbp - 0x100]
    rax = v2955;

    // 0x141f19029: mov r10, r14
    r10 = v3886;

    // 0x141f1903c: sub r9, r11
    r9 = v4127;

    // 0x141f1905c: sub r9, r11
    r9 = v4162;

    // 0x141f1905f: add r11, rbx
    r11 = v2887;

    // 0x141f19066: add r11, r14
    r11 = v4178;

    // 0x141f19070: sub r9, r14
    r9 = v4170;

    // 0x141f190b1: mov r14, r10
    r14 = v4116;

    // 0x141f190b8: sub r9, r11
    r9 = v4274;

    // 0x141f190d8: sub r9, r11
    r9 = v4315;

    // 0x141f190db: add r11, rbx
    r11 = v2887;

    // 0x141f190de: mov r10, r8
    r10 = v3960;

    // 0x141f190e5: add r11, rax
    r11 = v4331;

    // 0x141f190ef: sub r9, rax
    r9 = v4323;

    // 0x141f190ff: mov r11, rax
    r11 = v4374;

    // 0x141f1910c: mov r8, rcx
    r8 = v2857;

    // 0x141f1913a: add rcx, rax
    rcx = v4388;

    // 0x141f1914d: mov r13, qword ptr [rbp - 0x48]
    r13 = v2876;

    // 0x141f19151: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3643;

    // 0x141f19164: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3681;

    // 0x141f1919a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2844;

    // 0x141f191a1: sub rbx, rax
    rbx = v4546;

    // 0x141f191b4: add rcx, rax
    rcx = v4572;

    // 0x141f191bb: add rcx, rdx
    rcx = v4580;

    // 0x141f191ca: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3007;

    // 0x141f191ce: mov r15, rdx
    r15 = v4613;

    // 0x141f191ef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3756;

    // 0x141f19223: mov rax, qword ptr [rbp - 0x18]
    rax = v3995;

    // 0x141f1922f: mov rax, qword ptr [rbp - 0x10]
    rax = v4219;

    // 0x141f19254: mov r9, r12
    r9 = v4798;

    // 0x141f19266: add r9, rax
    r9 = v4811;

    // 0x141f19270: mov r8, rsi
    r8 = v4834;

    // 0x141f19277: add r8, r9
    r8 = v4826;

    // 0x141f192b7: mov rcx, r8
    rcx = v4847;

    // 0x141f19303: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3007;

    // 0x141f19326: mov rdx, rbx
    rdx = v4864;

    // 0x141f193cf: mov r11, qword ptr [rbp - 0x98]
    r11 = v2857;

    // 0x141f19421: btr r12, 0x3f
    r12 = v5377;

    // 0x141f19433: mov r15, r11
    r15 = v5391;

    // 0x141f19446: mov rax, qword ptr [rbp - 0x100]
    rax = v2955;

    // 0x141f1946a: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3155;

    // 0x141f19475: sub rdx, rcx
    rdx = v5601;

    // 0x141f1948a: add rsi, r12
    rsi = v5535;

    // 0x141f1948d: add rsi, rcx
    rsi = v5637;

    // 0x141f194a1: mov r10, qword ptr [rbp - 0x118]
    r10 = v3048;

    // 0x141f194a8: mov rsi, r10
    rsi = v5666;

    // 0x141f194ab: xor rsi, rax
    rsi = t24;

    // 0x141f194ae: imul rsi, rax
    rsi = t25;

    // 0x141f194b2: mov rcx, rsi
    rcx = v5677;

    // 0x141f194b5: shr rcx, 0x3c
    rcx = t26;

    // 0x141f194b9: mov rdx, rsi
    rdx = v5677;

    // 0x141f194bc: shr rdx, 0x20
    rdx = t27;

    // 0x141f194c0: shr rdx, cl
    rdx = t28;

    // 0x141f194cd: mov r9, r10
    r9 = v5666;

    // 0x141f194d0: mov rbx, r10
    rbx = v5666;

    // 0x141f194d3: xor r9, r8
    r9 = t29;

    // 0x141f194d6: imul r9, r8
    r9 = t30;

    // 0x141f194da: mov rcx, r9
    rcx = v5719;

    // 0x141f194dd: shr rcx, 0x3c
    rcx = t31;

    // 0x141f194e1: mov r10, r9
    r10 = v5719;

    // 0x141f194e4: shr r10, 0x20
    r10 = t32;

    // 0x141f194e8: shr r10, cl
    r10 = t33;

    // 0x141f194eb: xor rdx, rsi
    rdx = t34;

    // 0x141f194ee: imul rdx, rax
    rdx = t35;

    // 0x141f194f2: xor r10, r9
    r10 = t36;

    // 0x141f194f5: imul r10, r8
    r10 = t37;

    // 0x141f19503: mov r8, rbx
    r8 = v5710;

    // 0x141f19506: xor r8, rsi
    r8 = t38;

    // 0x141f19509: imul r8, rsi
    r8 = t39;

    // 0x141f1950d: mov rcx, r8
    rcx = v5781;

    // 0x141f19510: shr rcx, 0x3c
    rcx = t40;

    // 0x141f19514: mov rax, r8
    rax = v5781;

    // 0x141f19517: shr rax, 0x20
    rax = t41;

    // 0x141f1951b: shr rax, cl
    rax = t42;

    // 0x141f1951e: xor rax, r8
    rax = t43;

    // 0x141f19521: imul rax, rsi
    rax = t44;

    // 0x141f19525: xor rax, rdx
    rax = t45;

    // 0x141f19532: mov r8, rbx
    r8 = v5710;

    // 0x141f19535: xor r8, rsi
    r8 = t46;

    // 0x141f19538: imul r8, rsi
    r8 = t47;

    // 0x141f1953c: mov rcx, r8
    rcx = v5839;

    // 0x141f1953f: shr rcx, 0x3c
    rcx = t48;

    // 0x141f19543: mov r9, r8
    r9 = v5839;

    // 0x141f19546: shr r9, 0x20
    r9 = t49;

    // 0x141f1954a: shr r9, cl
    r9 = t50;

    // 0x141f19557: xor rcx, rax
    rcx = t51;

    // 0x141f1955a: xor r9, r8
    r9 = t52;

    // 0x141f1955d: imul r9, rsi
    r9 = t53;

    // 0x141f19561: xor r9, rdx
    r9 = t54;

    // 0x141f1956e: xor r8, r9
    r8 = t55;

    // 0x141f19571: xor r10, rdx
    r10 = t56;

    // 0x141f19585: add rsi, r10
    rsi = t57;

    // 0x141f1958a: or r8, rcx
    r8 = t58;

    // 0x141f1958d: sete al
    rax = t59;

    // 0x141f1959a: mov r9, rbx
    r9 = v5710;

    // 0x141f1959d: xor r9, r8
    r9 = t60;

    // 0x141f195a0: imul r9, r8
    r9 = t61;

    // 0x141f195a4: mov rcx, r9
    rcx = v5959;

    // 0x141f195a7: shr rcx, 0x3c
    rcx = t62;

    // 0x141f195ab: mov r10, r9
    r10 = v5959;

    // 0x141f195ae: shr r10, 0x20
    r10 = t63;

    // 0x141f195b2: shr r10, cl
    r10 = t64;

    // 0x141f195b5: xor r10, r9
    r10 = t65;

    // 0x141f195b8: imul r10, r8
    r10 = t66;

    // 0x141f195bc: xor r10, rdx
    r10 = t67;

    // 0x141f195d1: sete cl
    rcx = t68;

    // 0x141f195d4: and ecx, eax
    rcx = t69;

    // 0x141f195d6: mov rdi, rcx
    rdi = v6021;

    // 0x141f195e7: mov r13, qword ptr [rbp - 0x90]
    r13 = v2934;

    // 0x141f195ee: mov r8, r13
    r8 = v6043;

    // 0x141f195f1: xor r8, rdx
    r8 = t70;

    // 0x141f195f4: imul r8, rdx
    r8 = t71;

    // 0x141f195f8: mov rcx, r8
    rcx = v6054;

    // 0x141f195fb: shr rcx, 0x3c
    rcx = t72;

    // 0x141f195ff: mov rax, r8
    rax = v6054;

    // 0x141f19602: shr rax, 0x20
    rax = t73;

    // 0x141f19606: shr rax, cl
    rax = t74;

    // 0x141f19613: mov r10, r13
    r10 = v6043;

    // 0x141f19616: xor r10, r9
    r10 = t75;

    // 0x141f19619: imul r10, r9
    r10 = t76;

    // 0x141f1961d: mov rcx, r10
    rcx = v6094;

    // 0x141f19620: shr rcx, 0x3c
    rcx = t77;

    // 0x141f19624: mov r14, r10
    r14 = v6094;

    // 0x141f19627: shr r14, 0x20
    r14 = t78;

    // 0x141f1962b: shr r14, cl
    r14 = t79;

    // 0x141f1962e: xor rax, r8
    rax = t80;

    // 0x141f19631: imul rax, rdx
    rax = t81;

    // 0x141f19635: xor r14, r10
    r14 = t82;

    // 0x141f19638: imul r14, r9
    r14 = t83;

    // 0x141f1963c: imul rsi, rdi
    rsi = t84;

    // 0x141f19640: mov rcx, r15
    rcx = v5544;

    // 0x141f19654: mov rdi, r11
    rdi = v5609;

    // 0x141f19661: sub r8, rsi
    r8 = t85;

    // 0x141f19668: xor rax, r14
    rax = t86;

    // 0x141f19675: xor rcx, rax
    rcx = t87;

    // 0x141f1967f: sete r11b
    r11 = t88;

    // 0x141f19691: mov rdx, r13
    rdx = v6043;

    // 0x141f19694: xor rdx, rax
    rdx = t89;

    // 0x141f19697: imul rdx, rax
    rdx = t90;

    // 0x141f1969b: mov rcx, rdx
    rcx = v6244;

    // 0x141f1969e: shr rcx, 0x3c
    rcx = t91;

    // 0x141f196a2: mov r9, rdx
    r9 = v6244;

    // 0x141f196a5: shr r9, 0x20
    r9 = t92;

    // 0x141f196a9: shr r9, cl
    r9 = t93;

    // 0x141f196ac: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3966;

    // 0x141f196b0: mov r10, qword ptr [rbp - 0x18]
    r10 = v4740;

    // 0x141f196bc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3035;

    // 0x141f196c3: mov r10, qword ptr [rbp - 0x58]
    r10 = v4035;

    // 0x141f196cc: xor r9, rdx
    r9 = t94;

    // 0x141f196cf: imul r9, rax
    r9 = t95;

    // 0x141f196d3: xor r9, r14
    r9 = t96;

    // 0x141f196e0: xor rax, r9
    rax = t97;

    // 0x141f196ea: sete r12b
    r12 = t98;

    // 0x141f196fc: mov r9, r13
    r9 = v6043;

    // 0x141f196ff: xor r9, rax
    r9 = t99;

    // 0x141f19702: imul r9, rax
    r9 = t100;

    // 0x141f19706: mov rcx, r9
    rcx = v6368;

    // 0x141f19709: shr rcx, 0x3c
    rcx = t101;

    // 0x141f1970d: mov r10, r9
    r10 = v6368;

    // 0x141f19710: shr r10, 0x20
    r10 = t102;

    // 0x141f19714: shr r10, cl
    r10 = t103;

    // 0x141f19717: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3061;

    // 0x141f1971e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4060;

    // 0x141f19726: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4190;

    // 0x141f1972d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4757;

    // 0x141f19731: mov r15, qword ptr [rdx + rcx]
    r15 = v6277;

    // 0x141f19735: xor r10, r9
    r10 = t104;

    // 0x141f19738: imul r10, rax
    r10 = t105;

    // 0x141f1973c: xor r10, r14
    r10 = t106;

    // 0x141f19749: xor rax, r10
    rax = t107;

    // 0x141f19753: sete r9b
    r9 = t108;

    // 0x141f19765: xor r13, rax
    r13 = t109;

    // 0x141f19768: imul r13, rax
    r13 = t110;

    // 0x141f1976c: mov rcx, r13
    rcx = v6471;

    // 0x141f1976f: shr rcx, 0x3c
    rcx = t111;

    // 0x141f19773: mov rdx, r13
    rdx = v6471;

    // 0x141f19776: shr rdx, 0x20
    rdx = t112;

    // 0x141f1977a: shr rdx, cl
    rdx = t113;

    // 0x141f1977d: xor rdx, r13
    rdx = t114;

    // 0x141f19780: imul rdx, rax
    rdx = t115;

    // 0x141f19784: xor rdx, r14
    rdx = t116;

    // 0x141f1978e: add r8, rsi
    r8 = v6145;

    // 0x141f19791: mov rcx, rdx
    rcx = v6511;

    // 0x141f19794: sub rcx, r8
    rcx = t117;

    // 0x141f197a1: add rbx, rcx
    rbx = t118;

    // 0x141f197a4: mov ecx, r12d
    rcx = t119;

    // 0x141f197a7: and cl, r11b
    rcx = t120;

    // 0x141f197aa: and cl, r9b
    rcx = t121;

    // 0x141f197ad: movzx eax, cl
    rax = t122;

    // 0x141f197ba: add rbx, r8
    rbx = v6529;

    // 0x141f197c7: mov r8, r15
    r8 = v6416;

    // 0x141f197d1: mov rcx, r8
    rcx = v6619;

    // 0x141f197d8: mov r10, r8
    r10 = v6619;

    // 0x141f197ef: mov r14, r15
    r14 = v6416;

    // 0x141f197f2: mov rdi, r15
    rdi = v6416;

    // 0x141f197fc: mov rcx, r14
    rcx = v6668;

    // 0x141f19803: mov r8, r14
    r8 = v6668;

    // 0x141f1980a: shr r8, cl
    r8 = v6683;

    // 0x141f19818: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2857;

    // 0x141f19821: mov r9, qword ptr [rbp - 0x80]
    r9 = v3346;

    // 0x141f19828: mov r15, rbx
    r15 = v6600;

    // 0x141f1982b: neg r15
    r15 = t123;

    // 0x141f19838: sub rsi, rbx
    rsi = t124;

    // 0x141f19846: mov r12, rsi
    r12 = v6758;

    // 0x141f1986f: mov r11, rdi
    r11 = v6659;

    // 0x141f19872: mov rsi, rdi
    rsi = v6659;

    // 0x141f1987c: mov rcx, r11
    rcx = v6814;

    // 0x141f19883: mov r14, r11
    r14 = v6814;

    // 0x141f198b6: mov r11, rsi
    r11 = v6805;

    // 0x141f198c7: mov rcx, r11
    rcx = v6899;

    // 0x141f198ce: mov r14, r11
    r14 = v6899;

    // 0x141f198d5: shr r14, cl
    r14 = v6914;

    // 0x141f1990f: mov r14, rsi
    r14 = v6805;

    // 0x141f19919: mov rcx, r14
    rcx = v7001;

    // 0x141f19920: mov rax, r14
    rax = v7001;

    // 0x141f1993b: mov rcx, r15
    rcx = v6727;

    // 0x141f1993e: mov r9, r12
    r9 = v6762;

    // 0x141f19941: sub rcx, r12
    rcx = v7059;

    // 0x141f19951: add r8, rcx
    r8 = t125;

    // 0x141f19962: sub r15, r12
    r15 = v6727;

    // 0x141f19965: sub r15, r8
    r15 = v7113;

    // 0x141f19972: mov r13, qword ptr [rbp - 0x120]
    r13 = v3100;

    // 0x141f19979: mov r12, r13
    r12 = v7131;

    // 0x141f1997c: xor r12, r14
    r12 = t126;

    // 0x141f1997f: imul r12, r14
    r12 = t127;

    // 0x141f19983: mov rcx, r12
    rcx = v7142;

    // 0x141f19986: shr rcx, 0x3c
    rcx = t128;

    // 0x141f1998a: mov r10, r12
    r10 = v7142;

    // 0x141f1998d: shr r10, 0x20
    r10 = t129;

    // 0x141f19991: shr r10, cl
    r10 = t130;

    // 0x141f1999e: add r11, r15
    r11 = t131;

    // 0x141f199a1: xor r10, r12
    r10 = t132;

    // 0x141f199a4: imul r10, r14
    r10 = t133;

    // 0x141f199b2: mov r12, r13
    r12 = v7131;

    // 0x141f199b5: xor r12, r15
    r12 = t134;

    // 0x141f199b8: imul r12, r15
    r12 = t135;

    // 0x141f199bc: mov rcx, r12
    rcx = v7203;

    // 0x141f199bf: shr rcx, 0x3c
    rcx = t136;

    // 0x141f199c3: mov r14, r12
    r14 = v7203;

    // 0x141f199c6: shr r14, 0x20
    r14 = t137;

    // 0x141f199ca: shr r14, cl
    r14 = t138;

    // 0x141f199cd: xor r14, r12
    r14 = t139;

    // 0x141f199d0: imul r14, r15
    r14 = t140;

    // 0x141f199d4: xor r10, r14
    r10 = t141;

    // 0x141f199e1: xor rax, r10
    rax = t142;

    // 0x141f199ee: mov r12, r13
    r12 = v7131;

    // 0x141f199f1: mov rdi, r13
    rdi = v7131;

    // 0x141f199f4: xor r12, r10
    r12 = t143;

    // 0x141f199f7: imul r12, r10
    r12 = t144;

    // 0x141f199fb: mov rcx, r12
    rcx = v7272;

    // 0x141f199fe: shr rcx, 0x3c
    rcx = t145;

    // 0x141f19a02: mov r13, r12
    r13 = v7272;

    // 0x141f19a05: shr r13, 0x20
    r13 = t146;

    // 0x141f19a09: shr r13, cl
    r13 = t147;

    // 0x141f19a0c: xor r13, r12
    r13 = t148;

    // 0x141f19a0f: imul r13, r10
    r13 = t149;

    // 0x141f19a13: xor r13, r14
    r13 = t150;

    // 0x141f19a20: xor rcx, r13
    rcx = t151;

    // 0x141f19a26: mov r15, qword ptr [rbp - 0x48]
    r15 = v2876;

    // 0x141f19a39: or rcx, rax
    rcx = t152;

    // 0x141f19a3c: mov rax, qword ptr [rbp - 0xb0]
    rax = v4345;

    // 0x141f19a43: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4772;

    // 0x141f19a4a: mov rax, qword ptr [rcx + rax]
    rax = v6277;

    // 0x141f19a55: sete r10b
    r10 = t153;

    // 0x141f19a63: mov r12, rdi
    r12 = v7263;

    // 0x141f19a66: mov rdx, rdi
    rdx = v7263;

    // 0x141f19a69: xor r12, rax
    r12 = t154;

    // 0x141f19a6c: imul r12, rax
    r12 = t155;

    // 0x141f19a70: mov rcx, r12
    rcx = v7395;

    // 0x141f19a73: shr rcx, 0x3c
    rcx = t156;

    // 0x141f19a77: mov r13, r12
    r13 = v7395;

    // 0x141f19a7a: shr r13, 0x20
    r13 = t157;

    // 0x141f19a7e: shr r13, cl
    r13 = t158;

    // 0x141f19a8b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4592;

    // 0x141f19a92: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5645;

    // 0x141f19a9d: xor r13, r12
    r13 = t159;

    // 0x141f19aa0: imul r13, rax
    r13 = t160;

    // 0x141f19aa7: xor r13, r14
    r13 = t161;

    // 0x141f19abc: sete al
    rax = t162;

    // 0x141f19acf: xor rdx, rdi
    rdx = t163;

    // 0x141f19ad2: imul rdx, rdi
    rdx = t164;

    // 0x141f19ad6: mov rcx, rdx
    rcx = v7498;

    // 0x141f19ad9: shr rcx, 0x3c
    rcx = t165;

    // 0x141f19add: mov r12, rdx
    r12 = v7498;

    // 0x141f19ae0: shr r12, 0x20
    r12 = t166;

    // 0x141f19ae4: shr r12, cl
    r12 = t167;

    // 0x141f19ae7: xor r12, rdx
    r12 = t168;

    // 0x141f19aea: imul r12, rdi
    r12 = t169;

    // 0x141f19aee: xor r12, r14
    r12 = t170;

    // 0x141f19af8: mov rcx, r12
    rcx = v7538;

    // 0x141f19afb: sub rcx, rbx
    rcx = t171;

    // 0x141f19afe: sub rcx, r9
    rcx = v7558;

    // 0x141f19b01: sub rcx, r11
    rcx = v7566;

    // 0x141f19b04: sub rcx, r8
    rcx = v7574;

    // 0x141f19b11: add rdi, rcx
    rdi = t172;

    // 0x141f19b14: add rbx, qword ptr [rbp - 0x138]
    rbx = t173;

    // 0x141f19b1b: add rbx, r9
    rbx = v7600;

    // 0x141f19b1e: add rbx, r8
    rbx = v7608;

    // 0x141f19b21: add rbx, r11
    rbx = v7616;

    // 0x141f19b28: mov r12, rax
    r12 = v7482;

    // 0x141f19b2b: add rbx, rdi
    rbx = v7624;

    // 0x141f19b38: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2805;

    // 0x141f19b3f: imul rsi, r11
    rsi = t174;

    // 0x141f19b43: mov r13, qword ptr [rbp - 0x40]
    r13 = v4700;

    // 0x141f19b47: add rsi, r13
    rsi = t175;

    // 0x141f19b4a: imul rsi, qword ptr [rbp - 0x30]
    rsi = t176;

    // 0x141f19b4f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2857;

    // 0x141f19b5e: mov r15, qword ptr [rbp - 0x140]
    r15 = v6805;

    // 0x141f19b65: mov rdi, r15
    rdi = v7687;

    // 0x141f19b6b: mov r10, r13
    r10 = v7654;

    // 0x141f19b6e: sub r10, rsi
    r10 = t177;

    // 0x141f19b71: add rdi, r10
    rdi = t178;

    // 0x141f19b79: mov r14, qword ptr [rbp - 0x38]
    r14 = v4660;

    // 0x141f19b7d: add r14, r11
    r14 = t179;

    // 0x141f19b80: sub r14, rsi
    r14 = t180;

    // 0x141f19b83: sub r14, rdi
    r14 = v7730;

    // 0x141f19b90: add r14, rax
    r14 = t181;

    // 0x141f19b9b: mov r8, r15
    r8 = v7687;

    // 0x141f19ba1: add r8, r10
    r8 = t182;

    // 0x141f19bae: imul r10, r11
    r10 = t183;

    // 0x141f19bce: sub r8, rdi
    r8 = v7782;

    // 0x141f19bd1: add r10, r13
    r10 = t184;

    // 0x141f19bd4: sub r10, rsi
    r10 = t185;

    // 0x141f19bd7: sub r10, rdi
    r10 = v7841;

    // 0x141f19bda: add rsi, rax
    rsi = t186;

    // 0x141f19bdd: add rsi, rdi
    rsi = v7857;

    // 0x141f19be0: mov rdi, r14
    rdi = v7748;

    // 0x141f19be8: sub r8, rdi
    r8 = v7825;

    // 0x141f19beb: sub r14, rdi
    r14 = v7748;

    // 0x141f19bee: sub r10, rdi
    r10 = v7849;

    // 0x141f19bf1: add rsi, rdi
    rsi = v7865;

    // 0x141f19bf9: sub r14, r8
    r14 = v7887;

    // 0x141f19bfc: sub r10, r8
    r10 = v7895;

    // 0x141f19bff: add rsi, r8
    rsi = v7903;

    // 0x141f19c02: mov r11, qword ptr [rbp - 0x58]
    r11 = v7091;

    // 0x141f19c0a: sub r10, r14
    r10 = v7923;

    // 0x141f19c0d: add rsi, r14
    rsi = v7931;

    // 0x141f19c10: mov r9, qword ptr [rbp - 0x10]
    r9 = v7339;

    // 0x141f19c1b: or r9, r12
    r9 = v7636;

    // 0x141f19c22: add rsi, r10
    rsi = v7953;

    // 0x141f19c25: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6438;

    // 0x141f19c2c: or rcx, qword ptr [rbp - 0x150]
    rcx = t187;

    // 0x141f19c4a: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v2831;

    // 0x141f19c51: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2818;

    // 0x141f19c58: sub r8, rdi
    r8 = t188;

    // 0x141f19c5b: mov rax, r9
    rax = v7974;

    // 0x141f19c5e: or rax, r11
    rax = v7939;

    // 0x141f19c61: mov r13, rax
    r13 = v8045;

    // 0x141f19c68: or rcx, qword ptr [rbp - 0x160]
    rcx = t189;

    // 0x141f19c79: lea r11, [rax + rbx - 0x5219d]
    r11 = t190;

    // 0x141f19c88: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2673;

    // 0x141f19c96: setne al
    rax = t191;

    // 0x141f19c99: or al, r10b
    rax = t192;

    // 0x141f19c9c: movzx eax, al
    rax = t193;

    // 0x141f19ca3: and esi, eax
    rsi = t194;

    // 0x141f19ca5: or rsi, r13
    rsi = v8127;

    // 0x141f19ca8: imul rsi, r8
    rsi = t195;

    // 0x141f19cac: add rsi, rdi
    rsi = t196;

    // 0x141f19cb3: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4519;

    // 0x141f19cc5: add rsi, rdi
    rsi = v8031;

    // 0x141f19ccc: mov r8, rcx
    r8 = v8087;

    // 0x141f19ccf: mov rax, r15
    rax = v7687;

    // 0x141f19cd2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2934;

    // 0x141f19cd9: sub rax, rsi
    rax = t197;

    // 0x141f19ce0: add rax, rsi
    rax = v8212;

    // 0x141f19ce3: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v2942;

    // 0x141f19cea: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4502;

    // 0x141f19cee: sub rcx, rsi
    rcx = t198;

    // 0x141f19cf5: add rcx, rsi
    rcx = v8234;

    // 0x141f19cfc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3497;

    // 0x141f19d03: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v2968;

    // 0x141f19d0a: sub rsi, r10
    rsi = v8269;

    // 0x141f19d0d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3464;

    // 0x141f19d14: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v2981;

    // 0x141f19d1b: sbb rdi, r9
    rdi = v8281;

    // 0x141f19d25: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2876;

    // 0x141f19d3a: add rsi, r10
    rsi = v8271;

    // 0x141f19d52: mov rcx, r8
    rcx = v8208;

    // 0x141f19d55: mov rdx, r15
    rdx = v7687;

    // 0x141f19d58: mov rax, r15
    rax = v7687;

    // 0x141f19d5b: mov r15, qword ptr [rbp - 0x1c8]
    r15 = v3020;

    // 0x141f19d62: or rax, r15
    rax = t199;

    // 0x141f19d65: lea rdi, [rdx + r15]
    rdi = t200;

    // 0x141f19d69: mov rsi, rdi
    rsi = v8410;

    // 0x141f19d6c: sub rsi, rax
    rsi = t201;

    // 0x141f19d6f: mov r8, r15
    r8 = v8401;

    // 0x141f19d7c: and r8, r11
    r8 = t202;

    // 0x141f19d7f: mov r9, rdi
    r9 = v8410;

    // 0x141f19d82: and r9, r11
    r9 = t203;

    // 0x141f19d85: mov rax, rdx
    rax = v8397;

    // 0x141f19d8c: mov r10, r15
    r10 = v8401;

    // 0x141f19d8f: shr r10, 0x29
    r10 = t204;

    // 0x141f19d95: or ebx, r10d
    rbx = t205;

    // 0x141f19d9b: adc eax, r10d
    rax = t206;

    // 0x141f19d9e: mov r8, r11
    r8 = v8424;

    // 0x141f19da1: and r8, rsi
    r8 = t207;

    // 0x141f19da7: sbb eax, ebx
    rax = t208;

    // 0x141f19da9: shl rax, 0x29
    rax = t209;

    // 0x141f19dad: or rax, r8
    rax = t210;

    // 0x141f19db0: mov r8, rax
    r8 = v8520;

    // 0x141f19db3: mov r14, qword ptr [rbp - 0x1d8]
    r14 = v2994;

    // 0x141f19dba: sub r8, r14
    r8 = t211;

    // 0x141f19dbd: mov r13, qword ptr [rbp - 0x68]
    r13 = v6166;

    // 0x141f19dc5: add r14, r8
    r14 = v8529;

    // 0x141f19dd2: imul r9, rax
    r9 = t212;

    // 0x141f19dd6: sub r9, r14
    r9 = t213;

    // 0x141f19dde: mov r10, rdx
    r10 = v8397;

    // 0x141f19dee: and rdi, r12
    rdi = t214;

    // 0x141f19df5: mov r11, r15
    r11 = v8401;

    // 0x141f19df8: shr r11, 0x23
    r11 = t215;

    // 0x141f19dfe: or ebx, r11d
    rbx = t216;

    // 0x141f19e04: adc edx, r11d
    rdx = t217;

    // 0x141f19e07: and rsi, r12
    rsi = t218;

    // 0x141f19e0d: sbb edx, ebx
    rdx = t219;

    // 0x141f19e0f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8250;

    // 0x141f19e1a: shl rdx, 0x23
    rdx = t220;

    // 0x141f19e1e: sub rsi, r14
    rsi = t221;

    // 0x141f19e21: add rsi, rdx
    rsi = t222;

    // 0x141f19e24: lea rdx, [r14 + r9]
    rdx = v8545;

    // 0x141f19e28: sub rsi, r9
    rsi = v8684;

    // 0x141f19e2b: add r9, r8
    r9 = v8541;

    // 0x141f19e2e: mov r11, qword ptr [rbp - 0x60]
    r11 = v6745;

    // 0x141f19e36: add rdx, rsi
    rdx = v8692;

    // 0x141f19e39: add r9, rsi
    r9 = v8712;

    // 0x141f19e44: add r9, rdx
    r9 = v8716;

    // 0x141f19e55: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3007;

    // 0x141f19e5d: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5535;

    // 0x141f19e67: mov r12, qword ptr [rbp - 0x30]
    r12 = v6021;

    // 0x141f19e6b: imul rsi, r12
    rsi = t223;

    // 0x141f19e6f: add rsi, rdx
    rsi = t224;

    // 0x141f19e72: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6277;

    // 0x141f19e76: mov rdx, rcx
    rdx = v8795;

    // 0x141f19e79: sub rdx, rsi
    rdx = t225;

    // 0x141f19e7c: mov r10, rdx
    r10 = v8799;

    // 0x141f19e91: sub r8, rsi
    r8 = t226;

    // 0x141f19e94: sub r8, r10
    r8 = v8819;

    // 0x141f19e97: mov r9, qword ptr [rbp - 0x18]
    r9 = v6578;

    // 0x141f19ea3: sub rdx, rdi
    rdx = v8799;

    // 0x141f19ea6: add rdi, rsi
    rdi = v8787;

    // 0x141f19eb7: sub rbx, rsi
    rbx = t227;

    // 0x141f19eba: sub r14, rsi
    r14 = t227;

    // 0x141f19ebd: sub rbx, r10
    rbx = v8865;

    // 0x141f19ec0: sub r14, r10
    r14 = v8873;

    // 0x141f19ec3: sub rbx, r8
    rbx = v8881;

    // 0x141f19ec6: sub r14, r8
    r14 = v8889;

    // 0x141f19ec9: mov r10, r11
    r10 = v8710;

    // 0x141f19ed0: add rdi, rdx
    rdi = v8851;

    // 0x141f19ed3: sub rbx, rdx
    rbx = v8897;

    // 0x141f19ed6: sub r14, rdx
    r14 = v8905;

    // 0x141f19ed9: mov r11, qword ptr [rbp - 0x58]
    r11 = v7091;

    // 0x141f19ee1: add rdi, rbx
    rdi = v8919;

    // 0x141f19ee4: sub r14, rbx
    r14 = v8935;

    // 0x141f19ee7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7974;

    // 0x141f19eef: add r14, rdi
    r14 = v8949;

    // 0x141f19efc: imul rdx, rax
    rdx = t228;

    // 0x141f19f00: sub rax, r15
    rax = t229;

    // 0x141f19f07: add r15, rax
    r15 = v8401;

    // 0x141f19f0a: sub rdx, r15
    rdx = t230;

    // 0x141f19f0d: mov r8, r9
    r8 = v8835;

    // 0x141f19f14: mov rsi, r11
    rsi = v8943;

    // 0x141f19f17: or rsi, r10
    rsi = v8913;

    // 0x141f19f1a: mov r9, r10
    r9 = v8913;

    // 0x141f19f1d: add rax, rdx
    rax = v9015;

    // 0x141f19f27: mov r10, rcx
    r10 = v8795;

    // 0x141f19f2a: sub r10, r15
    r10 = t231;

    // 0x141f19f2d: lea rsi, [r15 + rdx]
    rsi = v8997;

    // 0x141f19f31: sub r10, rdx
    r10 = v9052;

    // 0x141f19f34: add rsi, rax
    rsi = v9060;

    // 0x141f19f37: sub r10, rax
    r10 = v9062;

    // 0x141f19f3e: add r10, rsi
    r10 = v9070;

    // 0x141f19f5e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3035;

    // 0x141f19f65: add rdx, qword ptr [rbp - 0x108]
    rdx = t232;

    // 0x141f19f6c: or r13, r9
    r13 = v9028;

    // 0x141f19f6f: or r13, r8
    r13 = v9013;

    // 0x141f19f79: or r13, r12
    r13 = v8781;

    // 0x141f19f7c: or r13, r11
    r13 = v9173;

    // 0x141f19f7f: imul rdx, r13
    rdx = t233;

    // 0x141f19f83: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4679;

    // 0x141f19f8a: sub rsi, rdx
    rsi = t234;

    // 0x141f19f91: add rdx, rax
    rdx = t235;

    // 0x141f19f94: add rdx, rsi
    rdx = v9205;

    // 0x141f19f9e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3048;

    // 0x141f19fa5: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4471;

    // 0x141f19fac: sub rsi, rdx
    rsi = t236;

    // 0x141f19fb3: add rsi, rdx
    rsi = v9232;

    // 0x141f19fbd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4700;

    // 0x141f19fc1: add rdx, qword ptr [rbp - 0xf8]
    rdx = t237;

    // 0x141f19fc8: imul rdx, r13
    rdx = t238;

    // 0x141f19fcc: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4719;

    // 0x141f19fd3: sub rax, rdx
    rax = t239;

    // 0x141f19fd6: add rdx, qword ptr [rbp - 0xc0]
    rdx = t240;

    // 0x141f19fe1: add rdx, rax
    rdx = v9291;

    // 0x141f19fe8: mov rdi, r12
    rdi = v8781;

    // 0x141f19feb: mov r11, r12
    r11 = v8781;

    // 0x141f19fee: mov r10, qword ptr [rbp - 0x128]
    r10 = v3074;

    // 0x141f1a011: mov rax, rdi
    rax = v9328;

    // 0x141f1a017: mov r15, rax
    r15 = v9342;

    // 0x141f1a01a: add rdx, rcx
    rdx = v9334;

    // 0x141f1a01d: mov r9, qword ptr [rbp - 0x130]
    r9 = v3087;

    // 0x141f1a02c: add r8, rdx
    r8 = v9349;

    // 0x141f1a02f: add r15, r10
    r15 = v9326;

    // 0x141f1a04d: mov rax, rdi
    rax = v9328;

    // 0x141f1a053: mov r12, rax
    r12 = v9401;

    // 0x141f1a05a: add rdx, rcx
    rdx = v9393;

    // 0x141f1a061: add r11, rdx
    r11 = v9419;

    // 0x141f1a064: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8293;

    // 0x141f1a068: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3155;

    // 0x141f1a071: sub r12, r10
    r12 = v9406;

    // 0x141f1a074: mov r13, r11
    r13 = v9431;

    // 0x141f1a077: sbb r13, r9
    r13 = v9458;

    // 0x141f1a07a: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x141f1a081: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8365;

    // 0x141f1a08f: add r12, qword ptr [rbp - 0x1e0]
    r12 = v3539;

    // 0x141f1a096: adc r13, qword ptr [rbp - 0x1e8]
    r13 = v3581;

    // 0x141f1a09d: mov rdx, r13
    rdx = v9491;

    // 0x141f1a0a8: add r15, rbx
    r15 = v9505;

    // 0x141f1a0ae: mov sil, byte ptr [rbp - 3]
    rsi = t241;

    // 0x141f1a0b2: and sil, byte ptr [rbp - 4]
    rsi = t242;

    // 0x141f1a0b6: and sil, byte ptr [rbp - 5]
    rsi = t243;

    // 0x141f1a0ba: movzx r10d, sil
    r10 = t244;

    // 0x141f1a0c3: mov rcx, rbx
    rcx = v9505;

    // 0x141f1a0ce: sbb rsi, rdx
    rsi = v9569;

    // 0x141f1a0d1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8346;

    // 0x141f1a0df: mov r9, qword ptr [rbp - 0x20]
    r9 = v9401;

    // 0x141f1a0e3: sub r9, rbx
    r9 = v9592;

    // 0x141f1a0ea: sbb r11, rdx
    r11 = v9431;

    // 0x141f1a0ed: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8744;

    // 0x141f1a0f8: mov rdx, rax
    rdx = v9468;

    // 0x141f1a0fb: mov rbx, r11
    rbx = v9613;

    // 0x141f1a106: add r15, r10
    r15 = v9642;

    // 0x141f1a10c: mov rax, qword ptr [rbp - 0x50]
    rax = v8293;

    // 0x141f1a113: mov r9, r10
    r9 = v9642;

    // 0x141f1a119: sbb rdi, rbx
    rdi = v9552;

    // 0x141f1a123: sub rcx, r10
    rcx = v9561;

    // 0x141f1a126: sbb rsi, rbx
    rsi = v9571;

    // 0x141f1a129: add rcx, r12
    rcx = v9483;

    // 0x141f1a12c: adc rsi, r13
    rsi = v9491;

    // 0x141f1a137: add r15, rcx
    r15 = v9736;

    // 0x141f1a13d: mov r14, rdx
    r14 = v9634;

    // 0x141f1a140: mov rax, qword ptr [rbp - 0x70]
    rax = v9090;

    // 0x141f1a15a: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6788;

    // 0x141f1a163: sub r9, rcx
    r9 = v9673;

    // 0x141f1a166: sbb rdi, rsi
    rdi = v9681;

    // 0x141f1a169: mov rax, r14
    rax = v9756;

    // 0x141f1a16c: mov r14, qword ptr [rbp - 0x88]
    r14 = v9213;

    // 0x141f1a17a: mov r12, qword ptr [rbp - 0x20]
    r12 = v9594;

    // 0x141f1a17e: add r9, r12
    r9 = v9829;

    // 0x141f1a184: mov r14, qword ptr [rbp - 0xf0]
    r14 = v9248;

    // 0x141f1a19a: add r15, r9
    r15 = v9864;

    // 0x141f1a1aa: mov rax, qword ptr [rbp - 0x128]
    rax = v3074;

    // 0x141f1a1c2: add rdx, r14
    rdx = v9888;

    // 0x141f1a1c5: mov r14, qword ptr [rbp - 0x130]
    r14 = v3087;

    // 0x141f1a1d0: add r14, rdx
    r14 = v9899;

    // 0x141f1a1d3: add rax, r12
    rax = v9829;

    // 0x141f1a1d9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9303;

    // 0x141f1a1dd: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x141f1a1ec: sub rax, r10
    rax = v9921;

    // 0x141f1a1ef: sbb r14, rbx
    r14 = v9929;

    // 0x141f1a1f2: sub rax, rcx
    rax = v9952;

    // 0x141f1a1f5: sbb r14, rsi
    r14 = v9960;

    // 0x141f1a1f8: sub rax, r9
    rax = v9968;

    // 0x141f1a1fb: sbb r14, rdi
    r14 = v9976;

    // 0x141f1a1fe: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8320;

    // 0x141f1a20a: add rax, r15
    rax = v9868;

    // 0x141f1a220: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3100;

    // 0x141f1a227: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3805;

    // 0x141f1a22e: add rcx, rdx
    rcx = t245;

    // 0x141f1a231: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6021;

    // 0x141f1a235: mov rax, rbx
    rax = v10060;

    // 0x141f1a238: imul rax, rcx
    rax = t246;

    // 0x141f1a23c: sub rdx, rax
    rdx = t247;

    // 0x141f1a23f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7367;

    // 0x141f1a246: add rdx, rdi
    rdx = t248;

    // 0x141f1a251: sub rcx, rax
    rcx = t249;

    // 0x141f1a254: sub rcx, rdx
    rcx = v10090;

    // 0x141f1a25c: add rax, qword ptr [rbp - 0x78]
    rax = t250;

    // 0x141f1a260: add rax, rdx
    rax = v10110;

    // 0x141f1a263: add rax, rcx
    rax = v10118;

    // 0x141f1a26e: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5904;

    // 0x141f1a275: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6511;

    // 0x141f1a27c: sub rdx, rcx
    rdx = t251;

    // 0x141f1a289: add rax, rdx
    rax = t252;

    // 0x141f1a28c: mov r8, qword ptr [rbp - 0x18]
    r8 = v6578;

    // 0x141f1a294: add rax, rcx
    rax = v10145;

    // 0x141f1a297: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7041;

    // 0x141f1a29e: sub rdx, rax
    rdx = t253;

    // 0x141f1a2ab: add rcx, rdx
    rcx = t254;

    // 0x141f1a2ae: mov r10, qword ptr [rbp - 0x58]
    r10 = v7091;

    // 0x141f1a2b6: sub rdi, rax
    rdi = t255;

    // 0x141f1a2b9: mov rsi, qword ptr [rbp - 0x138]
    rsi = v2792;

    // 0x141f1a2c0: sub rdi, rcx
    rdi = v10207;

    // 0x141f1a2c3: sub rdi, rsi
    rdi = t256;

    // 0x141f1a2d0: add rdx, rdi
    rdx = t257;

    // 0x141f1a2d3: add rax, rsi
    rax = t258;

    // 0x141f1a2d6: add rax, rcx
    rax = v10243;

    // 0x141f1a2e3: add rcx, rax
    rcx = t259;

    // 0x141f1a2e6: mov r11, qword ptr [rbp - 0x10]
    r11 = v7974;

    // 0x141f1a2ee: add rcx, rdx
    rcx = v10261;

    // 0x141f1a329: add rax, qword ptr [rbp - 0xb0]
    rax = t260;

    // 0x141f1a338: mov r9, qword ptr [rbp - 0x100]
    r9 = v2955;

    // 0x141f1a34f: add rdx, rax
    rdx = v10350;

    // 0x141f1a35c: mov rsi, rbx
    rsi = v10060;

    // 0x141f1a35f: imul rcx, rbx
    rcx = t261;

    // 0x141f1a375: add rax, rcx
    rax = t262;

    // 0x141f1a37d: sub rcx, rax
    rcx = v10370;

    // 0x141f1a38a: add rdx, rcx
    rdx = t263;

    // 0x141f1a391: sub rcx, rdx
    rcx = v10399;

    // 0x141f1a39e: add rdi, rcx
    rdi = t264;

    // 0x141f1a3b0: imul rsi, r8
    rsi = t265;

    // 0x141f1a3b4: sub rcx, rdi
    rcx = v10421;

    // 0x141f1a3b7: add r8, rcx
    r8 = t266;

    // 0x141f1a3be: sub rcx, r8
    rcx = v10449;

    // 0x141f1a3c1: mov r10, r8
    r10 = v10465;

    // 0x141f1a3ce: add r8, rcx
    r8 = t267;

    // 0x141f1a3d5: add rsi, r9
    rsi = t268;

    // 0x141f1a3d8: add rsi, rax
    rsi = v10493;

    // 0x141f1a3db: add rsi, rdx
    rsi = v10501;

    // 0x141f1a3de: add rsi, rdi
    rsi = v10509;

    // 0x141f1a3e1: add rsi, r10
    rsi = v10517;

    // 0x141f1a3e4: add rsi, r8
    rsi = v10525;

    // 0x141f1a3f1: add rax, rsi
    rax = t269;

    // 0x141f1a3f4: add rax, qword ptr [rbp - 0xc8]
    rax = t270;

    // 0x141f1a402: pop rbp
    rbp = v2057;

    // 0x1403f62e0: mov rsp, r12
    rsp = v9939;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7985;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8145;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8189;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8226;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8656;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9621;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8971;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9758;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9816;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9847;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9937;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10126;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f62f0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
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
    *(uint8_t*)0x7fff001fee77 = t278;
    *(uint8_t*)0x7fff001fee76 = t279;
    *(uint8_t*)0x7fff001fee75 = t280;
    *(uint8_t*)0x7fff001fee74 = t281;
    *(uint8_t*)0x7fff001fee73 = t282;
    *(uint8_t*)0x7fff001fee72 = t283;
    *(uint8_t*)0x7fff001fee71 = t284;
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
    *(uint8_t*)0x7fff001fee97 = t285;
    *(uint8_t*)0x7fff001fee96 = t286;
    *(uint8_t*)0x7fff001fee95 = t287;
    *(uint8_t*)0x7fff001fee94 = t288;
    *(uint8_t*)0x7fff001fee93 = t289;
    *(uint8_t*)0x7fff001fee92 = t290;
    *(uint8_t*)0x7fff001fee91 = t291;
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
    *(uint8_t*)0x7fff001feecf = t292;
    *(uint8_t*)0x7fff001feece = t293;
    *(uint8_t*)0x7fff001feecd = t294;
    *(uint8_t*)0x7fff001feecc = t295;
    *(uint8_t*)0x7fff001feecb = t296;
    *(uint8_t*)0x7fff001feeca = t297;
    *(uint8_t*)0x7fff001feec9 = t298;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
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
    *(uint8_t*)0x7fff001fef2f = t306;
    *(uint8_t*)0x7fff001fef2e = t307;
    *(uint8_t*)0x7fff001fef2d = t308;
    *(uint8_t*)0x7fff001fef2c = t309;
    *(uint8_t*)0x7fff001fef2b = t310;
    *(uint8_t*)0x7fff001fef2a = t311;
    *(uint8_t*)0x7fff001fef29 = t312;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t313;
    *(uint8_t*)0x7fff001fef3e = t314;
    *(uint8_t*)0x7fff001fef3d = t315;
    *(uint8_t*)0x7fff001fef3c = t316;
    *(uint8_t*)0x7fff001fef3b = t317;
    *(uint8_t*)0x7fff001fef3a = t318;
    *(uint8_t*)0x7fff001fef39 = t319;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t320;
    *(uint8_t*)0x7fff001fef46 = t321;
    *(uint8_t*)0x7fff001fef45 = t322;
    *(uint8_t*)0x7fff001fef44 = t323;
    *(uint8_t*)0x7fff001fef43 = t324;
    *(uint8_t*)0x7fff001fef42 = t325;
    *(uint8_t*)0x7fff001fef41 = t326;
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
    *(uint8_t*)0x7fff001fef67 = t327;
    *(uint8_t*)0x7fff001fef66 = t328;
    *(uint8_t*)0x7fff001fef65 = t329;
    *(uint8_t*)0x7fff001fef64 = t330;
    *(uint8_t*)0x7fff001fef63 = t331;
    *(uint8_t*)0x7fff001fef62 = t332;
    *(uint8_t*)0x7fff001fef61 = t333;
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
    *(uint8_t*)0x7fff001fef97 = t334;
    *(uint8_t*)0x7fff001fef96 = t335;
    *(uint8_t*)0x7fff001fef95 = t336;
    *(uint8_t*)0x7fff001fef94 = t337;
    *(uint8_t*)0x7fff001fef93 = t338;
    *(uint8_t*)0x7fff001fef92 = t339;
    *(uint8_t*)0x7fff001fef91 = t340;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t341;
    *(uint8_t*)0x7fff001fef9e = t342;
    *(uint8_t*)0x7fff001fef9d = t343;
    *(uint8_t*)0x7fff001fef9c = t344;
    *(uint8_t*)0x7fff001fef9b = t345;
    *(uint8_t*)0x7fff001fef9a = t346;
    *(uint8_t*)0x7fff001fef99 = t347;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t348;
    *(uint8_t*)0x7fff001fefb6 = t349;
    *(uint8_t*)0x7fff001fefb5 = t350;
    *(uint8_t*)0x7fff001fefb4 = t351;
    *(uint8_t*)0x7fff001fefb3 = t352;
    *(uint8_t*)0x7fff001fefb2 = t353;
    *(uint8_t*)0x7fff001fefb1 = t354;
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

    // 0x1403fdd54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f013cd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f013de: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f18b67: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f18b76: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x43;
    *(uint8_t*)0x7fff001fecfe = 0x41;
    *(uint8_t*)0x7fff001fecfd = 0x79;
    *(uint8_t*)0x7fff001fecfc = 0x27;
    *(uint8_t*)0x7fff001fecfb = 0x38;
    *(uint8_t*)0x7fff001fecfa = 0x53;
    *(uint8_t*)0x7fff001fecf9 = 0xe2;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x141f18b82: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t355;
    *(uint8_t*)0x7fff001fed76 = t356;
    *(uint8_t*)0x7fff001fed75 = t357;
    *(uint8_t*)0x7fff001fed74 = t358;
    *(uint8_t*)0x7fff001fed73 = t359;
    *(uint8_t*)0x7fff001fed72 = t360;
    *(uint8_t*)0x7fff001fed71 = t361;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x141f18b8e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t362;
    *(uint8_t*)0x7fff001fed6e = t363;
    *(uint8_t*)0x7fff001fed6d = t364;
    *(uint8_t*)0x7fff001fed6c = t365;
    *(uint8_t*)0x7fff001fed6b = t366;
    *(uint8_t*)0x7fff001fed6a = t367;
    *(uint8_t*)0x7fff001fed69 = t368;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x141f18b9a: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v2831;

    // 0x141f18ba9: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2844;

    // 0x141f18bc2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x402e19a93464e9e8;

    // 0x141f18c24: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t369;
    *(uint8_t*)0x7fff001fec8e = t370;
    *(uint8_t*)0x7fff001fec8d = t371;
    *(uint8_t*)0x7fff001fec8c = t372;
    *(uint8_t*)0x7fff001fec8b = t373;
    *(uint8_t*)0x7fff001fec8a = t374;
    *(uint8_t*)0x7fff001fec89 = t375;
    *(uint64_t*)0x7fff001fec88 = v2942;

    // 0x141f18c33: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2955;

    // 0x141f18c42: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v2968;

    // 0x141f18c51: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2981;

    // 0x141f18c60: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t376;
    *(uint8_t*)0x7fff001fec5e = t377;
    *(uint8_t*)0x7fff001fec5d = t378;
    *(uint8_t*)0x7fff001fec5c = t379;
    *(uint8_t*)0x7fff001fec5b = t380;
    *(uint8_t*)0x7fff001fec5a = t381;
    *(uint8_t*)0x7fff001fec59 = t382;
    *(uint64_t*)0x7fff001fec58 = v2994;

    // 0x141f18c6f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3007;

    // 0x141f18c7b: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t383;
    *(uint8_t*)0x7fff001fec6e = t384;
    *(uint8_t*)0x7fff001fec6d = t385;
    *(uint8_t*)0x7fff001fec6c = t386;
    *(uint8_t*)0x7fff001fec6b = t387;
    *(uint8_t*)0x7fff001fec6a = t388;
    *(uint8_t*)0x7fff001fec69 = t389;
    *(uint64_t*)0x7fff001fec68 = v3020;

    // 0x141f18c92: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t390;
    *(uint8_t*)0x7fff001fedae = t391;
    *(uint8_t*)0x7fff001fedad = t392;
    *(uint8_t*)0x7fff001fedac = t393;
    *(uint8_t*)0x7fff001fedab = t394;
    *(uint8_t*)0x7fff001fedaa = t395;
    *(uint8_t*)0x7fff001feda9 = t396;
    *(uint64_t*)0x7fff001feda8 = v3035;

    // 0x141f18ca1: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t397;
    *(uint8_t*)0x7fff001fed1e = t398;
    *(uint8_t*)0x7fff001fed1d = t399;
    *(uint8_t*)0x7fff001fed1c = t400;
    *(uint8_t*)0x7fff001fed1b = t401;
    *(uint8_t*)0x7fff001fed1a = t402;
    *(uint8_t*)0x7fff001fed19 = t403;
    *(uint64_t*)0x7fff001fed18 = v3048;

    // 0x141f18cb0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t404;
    *(uint8_t*)0x7fff001fed3e = t405;
    *(uint8_t*)0x7fff001fed3d = t406;
    *(uint8_t*)0x7fff001fed3c = t407;
    *(uint8_t*)0x7fff001fed3b = t408;
    *(uint8_t*)0x7fff001fed3a = t409;
    *(uint8_t*)0x7fff001fed39 = t410;
    *(uint64_t*)0x7fff001fed38 = v3061;

    // 0x141f18cbf: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3074;

    // 0x141f18cce: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3087;

    // 0x141f18cdd: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t411;
    *(uint8_t*)0x7fff001fed16 = t412;
    *(uint8_t*)0x7fff001fed15 = t413;
    *(uint8_t*)0x7fff001fed14 = t414;
    *(uint8_t*)0x7fff001fed13 = t415;
    *(uint8_t*)0x7fff001fed12 = t416;
    *(uint8_t*)0x7fff001fed11 = t417;
    *(uint64_t*)0x7fff001fed10 = v3100;

    // 0x141f18ce4: mov qword ptr [rdx + rbx], rsi
    *(uint64_t*)0x7fff001fec30 = v2926;

    // 0x141f18cf2: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xddfcfdd5dc418b47;

    // 0x141f18d05: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xddfcfdd5dc418b48;

    // 0x141f18d19: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3155;

    // 0x141f18d47: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2876;

    // 0x141f18d6c: cmp r8, rsi
    *(bytes<0>*)<sym> = t418;

    // 0x141f18d6f: adc r9d, 0
    *(bytes<0>*)<sym> = t419;

    // 0x141f18d8b: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x72d770ab650fe4d5;

    // 0x141f18d8e: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x141f18d9e: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x72d770ab650fe4d6;

    // 0x141f18da4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3346;

    // 0x141f18dab: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t420;
    *(uint8_t*)0x7fff001feda6 = t421;
    *(uint8_t*)0x7fff001feda5 = t422;
    *(uint8_t*)0x7fff001feda4 = t423;
    *(uint8_t*)0x7fff001feda3 = t424;
    *(uint8_t*)0x7fff001feda2 = t425;
    *(uint8_t*)0x7fff001feda1 = t426;
    *(uint64_t*)0x7fff001feda0 = v2934;

    // 0x141f18dcf: cmp rsi, r11
    *(bytes<0>*)<sym> = t427;

    // 0x141f18dd2: adc r9d, 0
    *(bytes<0>*)<sym> = t428;

    // 0x141f18dff: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3464;

    // 0x141f18e28: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v3497;

    // 0x141f18e43: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0xf6;
    *(uint8_t*)0x7fff001fec56 = 0x68;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x95;
    *(uint8_t*)0x7fff001fec52 = 0x89;
    *(uint8_t*)0x7fff001fec51 = 0x2a;
    *(uint64_t*)0x7fff001fec50 = v3539;

    // 0x141f18e64: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0xcb;
    *(uint64_t*)0x7fff001fec48 = v3581;

    // 0x141f18e9b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3643;

    // 0x141f18ebc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3681;

    // 0x141f18f0e: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0xd1;
    *(uint8_t*)0x7fff001fec66 = 0x22;
    *(uint8_t*)0x7fff001fec65 = 0x16;
    *(uint8_t*)0x7fff001fec64 = 0xe2;
    *(uint8_t*)0x7fff001fec63 = 0x28;
    *(uint8_t*)0x7fff001fec62 = 0xd1;
    *(uint8_t*)0x7fff001fec61 = 0x40;
    *(uint64_t*)0x7fff001fec60 = v3766;

    // 0x141f18f15: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3756;

    // 0x141f18f29: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0x80;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xe0;
    *(uint8_t*)0x7fff001fed29 = 0xf;
    *(uint64_t*)0x7fff001fed28 = v3805;

    // 0x141f18fb9: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3966;

    // 0x141f18fcd: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3995;

    // 0x141f18fe8: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t429;
    *(uint8_t*)0x7fff001fedde = t430;
    *(uint8_t*)0x7fff001feddd = t431;
    *(uint8_t*)0x7fff001feddc = t432;
    *(uint8_t*)0x7fff001feddb = t433;
    *(uint8_t*)0x7fff001fedda = t434;
    *(uint8_t*)0x7fff001fedd9 = t435;
    *(uint64_t*)0x7fff001fedd8 = v4035;

    // 0x141f18ffa: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v4060;

    // 0x141f19069: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v4190;

    // 0x141f19080: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4219;

    // 0x141f190e8: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v4345;

    // 0x141f1911f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xd;
    *(uint8_t*)0x7fff001fed9e = 0x7f;
    *(uint8_t*)0x7fff001fed9d = 0xec;
    *(uint8_t*)0x7fff001fed9c = 0xa;
    *(uint8_t*)0x7fff001fed9b = 0xe7;
    *(uint8_t*)0x7fff001fed9a = 0x3e;
    *(uint8_t*)0x7fff001fed99 = 0x20;
    *(uint64_t*)0x7fff001fed98 = v2857;

    // 0x141f1915d: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v4471;

    // 0x141f19180: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4502;

    // 0x141f1918c: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0xf6;
    *(uint8_t*)0x7fff001fecae = 0x68;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x95;
    *(uint8_t*)0x7fff001fecaa = 0x89;
    *(uint8_t*)0x7fff001feca9 = 0x2a;
    *(uint64_t*)0x7fff001feca8 = v4519;

    // 0x141f191be: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4592;

    // 0x141f191e8: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xad;
    *(uint8_t*)0x7fff001fecb6 = 0xf3;
    *(uint8_t*)0x7fff001fecb5 = 0x9a;
    *(uint8_t*)0x7fff001fecb4 = 0x7d;
    *(uint8_t*)0x7fff001fecb3 = 0xa3;
    *(uint8_t*)0x7fff001fecb2 = 0xf8;
    *(uint8_t*)0x7fff001fecb1 = 0xa8;
    *(uint64_t*)0x7fff001fecb0 = v4640;

    // 0x141f191f6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4660;

    // 0x141f19201: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0xf6;
    *(uint8_t*)0x7fff001fec9e = 0x67;
    *(uint8_t*)0x7fff001fec9d = 0x80;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x95;
    *(uint8_t*)0x7fff001fec9a = 0x69;
    *(uint8_t*)0x7fff001fec99 = 0x39;
    *(uint64_t*)0x7fff001fec98 = v4679;

    // 0x141f19215: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4700;

    // 0x141f1921c: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0xf6;
    *(uint8_t*)0x7fff001fec96 = 0x67;
    *(uint8_t*)0x7fff001fec95 = 0x80;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x95;
    *(uint8_t*)0x7fff001fec92 = 0x69;
    *(uint8_t*)0x7fff001fec91 = 0x39;
    *(uint64_t*)0x7fff001fec90 = v4719;

    // 0x141f1922b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4740;

    // 0x141f19237: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4757;

    // 0x141f1923f: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4772;

    // 0x141f19246: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141f19262: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4811;

    // 0x141f192cb: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f192d1: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141f192d7: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f19330: cmp qword ptr [rbp - 0x68], r9
    *(bytes<0>*)<sym> = v4811;

    // 0x141f19338: cmp rbx, r9
    *(bytes<0>*)<sym> = v4864;

    // 0x141f1934d: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f19355: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1937d: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1938b: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f193d9: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f193e7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f193f8: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1940a: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f19450: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0xa5;
    *(uint8_t*)0x7fff001fecbe = 0xee;
    *(uint8_t*)0x7fff001fecbd = 0xb1;
    *(uint8_t*)0x7fff001fecbc = 0xd4;
    *(uint8_t*)0x7fff001fecbb = 0x28;
    *(uint8_t*)0x7fff001fecba = 0xb6;
    *(uint8_t*)0x7fff001fecb9 = 0xfd;
    *(uint64_t*)0x7fff001fecb8 = v5535;

    // 0x141f19490: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xa5;
    *(uint8_t*)0x7fff001fecde = 0xee;
    *(uint8_t*)0x7fff001fecdd = 0xb1;
    *(uint8_t*)0x7fff001fecdc = 0xd4;
    *(uint8_t*)0x7fff001fecdb = 0x28;
    *(uint8_t*)0x7fff001fecda = 0xb6;
    *(uint8_t*)0x7fff001fecd9 = 0xfd;
    *(uint64_t*)0x7fff001fecd8 = v5645;

    // 0x141f19574: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t443;
    *(uint8_t*)0x7fff001feca6 = t444;
    *(uint8_t*)0x7fff001feca5 = t445;
    *(uint8_t*)0x7fff001feca4 = t446;
    *(uint8_t*)0x7fff001feca3 = t447;
    *(uint8_t*)0x7fff001feca2 = t448;
    *(uint8_t*)0x7fff001feca1 = t449;
    *(uint64_t*)0x7fff001feca0 = v5904;

    // 0x141f195c9: cmp r10, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x141f195d4: and ecx, eax
    *(bytes<0>*)<sym> = t451;

    // 0x141f195d9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t452;
    *(uint8_t*)0x7fff001fee06 = t453;
    *(uint8_t*)0x7fff001fee05 = t454;
    *(uint8_t*)0x7fff001fee04 = t455;
    *(uint8_t*)0x7fff001fee03 = t456;
    *(uint8_t*)0x7fff001fee02 = t457;
    *(uint8_t*)0x7fff001fee01 = t458;
    *(uint64_t*)0x7fff001fee00 = v6021;

    // 0x141f19648: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xbe;

    // 0x141f19650: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6166;

    // 0x141f19678: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t459;
    *(uint8_t*)0x7fff001fecd6 = t460;
    *(uint8_t*)0x7fff001fecd5 = t461;
    *(uint8_t*)0x7fff001fecd4 = t462;
    *(uint8_t*)0x7fff001fecd3 = t463;
    *(uint8_t*)0x7fff001fecd2 = t464;
    *(uint8_t*)0x7fff001fecd1 = t465;
    *(uint64_t*)0x7fff001fecd0 = v6209;

    // 0x141f19683: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = t466;
    *(uint8_t*)0x7fff001fee2b = t466;

    // 0x141f196b8: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v6277;

    // 0x141f196c7: movups xmmword ptr [r10 + rcx], xmm0
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint128_t*)0x7fff001fec30 = 0x0;

    // 0x141f196e3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t467;
    *(uint8_t*)0x7fff001fece6 = t468;
    *(uint8_t*)0x7fff001fece5 = t469;
    *(uint8_t*)0x7fff001fece4 = t470;
    *(uint8_t*)0x7fff001fece3 = t471;
    *(uint8_t*)0x7fff001fece2 = t472;
    *(uint8_t*)0x7fff001fece1 = t473;
    *(uint64_t*)0x7fff001fece0 = v6333;

    // 0x141f196ee: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t474;
    *(uint8_t*)0x7fff001fee2c = t474;

    // 0x141f19722: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fec37 = 0xf6;
    *(uint8_t*)0x7fff001fec36 = 0x68;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x95;
    *(uint8_t*)0x7fff001fec32 = 0x89;
    *(uint8_t*)0x7fff001fec31 = 0x2a;
    *(uint64_t*)0x7fff001fec30 = v6277;

    // 0x141f1974c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t475;
    *(uint8_t*)0x7fff001fecee = t476;
    *(uint8_t*)0x7fff001feced = t477;
    *(uint8_t*)0x7fff001fecec = t478;
    *(uint8_t*)0x7fff001feceb = t479;
    *(uint8_t*)0x7fff001fecea = t480;
    *(uint8_t*)0x7fff001fece9 = t481;
    *(uint64_t*)0x7fff001fece8 = v6438;

    // 0x141f19757: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = t482;
    *(uint8_t*)0x7fff001fee2d = t482;

    // 0x141f19787: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t483;
    *(uint8_t*)0x7fff001fed7e = t484;
    *(uint8_t*)0x7fff001fed7d = t485;
    *(uint8_t*)0x7fff001fed7c = t486;
    *(uint8_t*)0x7fff001fed7b = t487;
    *(uint8_t*)0x7fff001fed7a = t488;
    *(uint8_t*)0x7fff001fed79 = t489;
    *(uint64_t*)0x7fff001fed78 = v6511;

    // 0x141f197a4: mov ecx, r12d
    *(bytes<0>*)<sym> = t490;

    // 0x141f197ad: movzx eax, cl
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x141f197b2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6578;

    // 0x141f1983e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6745;

    // 0x141f19858: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x485c69a8b52ed04f;

    // 0x141f1985e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6788;

    // 0x141f198a1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xba3ae771ee8a2821;

    // 0x141f198a8: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f198b9: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xf6;
    *(uint8_t*)0x7fff001fecf6 = 0x68;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x95;
    *(uint8_t*)0x7fff001fecf2 = 0x89;
    *(uint8_t*)0x7fff001fecf1 = 0x2a;
    *(uint64_t*)0x7fff001fecf0 = v6805;

    // 0x141f198f7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x538ef134e99f14da;

    // 0x141f198ff: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x141f19934: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x17;
    *(uint8_t*)0x7fff001fecc6 = 0xf5;
    *(uint8_t*)0x7fff001fecc5 = 0x53;
    *(uint8_t*)0x7fff001fecc4 = 0xcb;
    *(uint8_t*)0x7fff001fecc3 = 0x6d;
    *(uint8_t*)0x7fff001fecc2 = 0x65;
    *(uint8_t*)0x7fff001fecc1 = 0x6e;
    *(uint64_t*)0x7fff001fecc0 = v7041;

    // 0x141f1995a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7091;

    // 0x141f19a31: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7339;

    // 0x141f19a4e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xf6;
    *(uint8_t*)0x7fff001fed96 = 0x68;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x95;
    *(uint8_t*)0x7fff001fed92 = 0x89;
    *(uint8_t*)0x7fff001fed91 = 0x2a;
    *(uint64_t*)0x7fff001fed90 = v7367;

    // 0x141f19a99: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0xa5;
    *(uint8_t*)0x7fff001ff00e = 0xee;
    *(uint8_t*)0x7fff001ff00d = 0xb1;
    *(uint8_t*)0x7fff001ff00c = 0xd4;
    *(uint8_t*)0x7fff001ff00b = 0x28;
    *(uint8_t*)0x7fff001ff00a = 0xb6;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v7428;

    // 0x141f19ab4: cmp r13, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x141f19af1: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t494;
    *(uint8_t*)0x7fff001fed86 = t495;
    *(uint8_t*)0x7fff001fed85 = t496;
    *(uint8_t*)0x7fff001fed84 = t497;
    *(uint8_t*)0x7fff001fed83 = t498;
    *(uint8_t*)0x7fff001fed82 = t499;
    *(uint8_t*)0x7fff001fed81 = t500;
    *(uint64_t*)0x7fff001fed80 = v7538;

    // 0x141f19bc7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v7806;

    // 0x141f19c14: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7636;

    // 0x141f19c64: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8045;

    // 0x141f19c81: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t501;
    *(uint8_t*)0x7fff001fed6e = t502;
    *(uint8_t*)0x7fff001fed6d = t503;
    *(uint8_t*)0x7fff001fed6c = t504;
    *(uint8_t*)0x7fff001fed6b = t505;
    *(uint8_t*)0x7fff001fed6a = t506;
    *(uint8_t*)0x7fff001fed69 = t507;
    *(uint64_t*)0x7fff001fed68 = v8074;

    // 0x141f19c8f: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v8074;

    // 0x141f19c92: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v7985;

    // 0x141f19c9c: movzx eax, al
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x141f19ca3: and esi, eax
    *(bytes<0>*)<sym> = t517;

    // 0x141f19caf: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v8145;

    // 0x141f19cbd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7974;

    // 0x141f19cc8: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8189;

    // 0x141f19cf8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t525;
    *(uint8_t*)0x7fff001fee0e = t526;
    *(uint8_t*)0x7fff001fee0d = t527;
    *(uint8_t*)0x7fff001fee0c = t528;
    *(uint8_t*)0x7fff001fee0b = t529;
    *(uint8_t*)0x7fff001fee0a = t530;
    *(uint8_t*)0x7fff001fee09 = t531;
    *(uint64_t*)0x7fff001fee08 = v8250;

    // 0x141f19d21: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8293;

    // 0x141f19d2e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8320;

    // 0x141f19d3d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8346;

    // 0x141f19d47: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8365;

    // 0x141f19d4e: mov qword ptr [r8 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t532;
    *(uint8_t*)0x7fff001fee96 = t533;
    *(uint8_t*)0x7fff001fee95 = t534;
    *(uint8_t*)0x7fff001fee94 = t535;
    *(uint8_t*)0x7fff001fee93 = t536;
    *(uint8_t*)0x7fff001fee92 = t537;
    *(uint8_t*)0x7fff001fee91 = t538;
    *(uint64_t*)0x7fff001fee90 = v8226;

    // 0x141f19d95: or ebx, r10d
    *(bytes<0>*)<sym> = t539;

    // 0x141f19d98: cmp r9, r8
    *(bytes<0>*)<sym> = t540;

    // 0x141f19d9b: adc eax, r10d
    *(bytes<0>*)<sym> = t541;

    // 0x141f19da4: cmp r9, r8
    *(bytes<0>*)<sym> = t542;

    // 0x141f19da7: sbb eax, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x141f19dfe: or ebx, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x141f19e01: cmp rdi, r10
    *(bytes<0>*)<sym> = t545;

    // 0x141f19e04: adc edx, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x141f19e0a: cmp rdi, rsi
    *(bytes<0>*)<sym> = t547;

    // 0x141f19e0d: sbb edx, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x141f19e13: mov qword ptr [rcx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t549;
    *(uint8_t*)0x7fff001feece = t550;
    *(uint8_t*)0x7fff001feecd = t551;
    *(uint8_t*)0x7fff001feecc = t552;
    *(uint8_t*)0x7fff001feecb = t553;
    *(uint8_t*)0x7fff001feeca = t554;
    *(uint8_t*)0x7fff001feec9 = t555;
    *(uint64_t*)0x7fff001feec8 = v8656;

    // 0x141f19e47: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t556;
    *(uint8_t*)0x7fff001fee0e = t557;
    *(uint8_t*)0x7fff001fee0d = t558;
    *(uint8_t*)0x7fff001fee0c = t559;
    *(uint8_t*)0x7fff001fee0b = t560;
    *(uint8_t*)0x7fff001fee0a = t561;
    *(uint8_t*)0x7fff001fee09 = t562;
    *(uint64_t*)0x7fff001fee08 = v8744;

    // 0x141f19f41: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t563;
    *(uint8_t*)0x7fff001fedc6 = t564;
    *(uint8_t*)0x7fff001fedc5 = t565;
    *(uint8_t*)0x7fff001fedc4 = t566;
    *(uint8_t*)0x7fff001fedc3 = t567;
    *(uint8_t*)0x7fff001fedc2 = t568;
    *(uint8_t*)0x7fff001fedc1 = t569;
    *(uint64_t*)0x7fff001fedc0 = v9090;

    // 0x141f19f5a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v9119;

    // 0x141f19f72: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9155;

    // 0x141f19f97: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t570;
    *(uint8_t*)0x7fff001fedae = t571;
    *(uint8_t*)0x7fff001fedad = t572;
    *(uint8_t*)0x7fff001fedac = t573;
    *(uint8_t*)0x7fff001fedab = t574;
    *(uint8_t*)0x7fff001fedaa = t575;
    *(uint8_t*)0x7fff001feda9 = t576;
    *(uint64_t*)0x7fff001feda8 = v9213;

    // 0x141f19fb6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t577;
    *(uint8_t*)0x7fff001fed46 = t578;
    *(uint8_t*)0x7fff001fed45 = t579;
    *(uint8_t*)0x7fff001fed44 = t580;
    *(uint8_t*)0x7fff001fed43 = t581;
    *(uint8_t*)0x7fff001fed42 = t582;
    *(uint8_t*)0x7fff001fed41 = t583;
    *(uint64_t*)0x7fff001fed40 = v9248;

    // 0x141f19fe4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t584;
    *(uint8_t*)0x7fff001fedf6 = t585;
    *(uint8_t*)0x7fff001fedf5 = t586;
    *(uint8_t*)0x7fff001fedf4 = t587;
    *(uint8_t*)0x7fff001fedf3 = t588;
    *(uint8_t*)0x7fff001fedf2 = t589;
    *(uint8_t*)0x7fff001fedf1 = t590;
    *(uint64_t*)0x7fff001fedf0 = v9303;

    // 0x141f1a056: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9401;

    // 0x141f1a088: mov qword ptr [rax + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9470;

    // 0x141f1a0ba: movzx r10d, sil
    *(bytes<0>*)<sym> = t591;
    *(bytes<0>*)<sym> = t592;

    // 0x141f1a0d8: mov qword ptr [rax + 0xd8], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v9579;

    // 0x141f1a0e6: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9594;

    // 0x141f1a0f1: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t593;
    *(uint8_t*)0x7fff001fef2e = t594;
    *(uint8_t*)0x7fff001fef2d = t595;
    *(uint8_t*)0x7fff001fef2c = t596;
    *(uint8_t*)0x7fff001fef2b = t597;
    *(uint8_t*)0x7fff001fef2a = t598;
    *(uint8_t*)0x7fff001fef29 = t599;
    *(uint64_t*)0x7fff001fef28 = v9621;

    // 0x141f1a11c: mov qword ptr [rdx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t600;
    *(uint8_t*)0x7fff001fef36 = t601;
    *(uint8_t*)0x7fff001fef35 = t602;
    *(uint8_t*)0x7fff001fef34 = t603;
    *(uint8_t*)0x7fff001fef33 = t604;
    *(uint8_t*)0x7fff001fef32 = t605;
    *(uint8_t*)0x7fff001fef31 = t606;
    *(uint64_t*)0x7fff001fef30 = v8971;

    // 0x141f1a144: mov qword ptr [rdx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t607;
    *(uint8_t*)0x7fff001fef3e = t608;
    *(uint8_t*)0x7fff001fef3d = t609;
    *(uint8_t*)0x7fff001fef3c = t610;
    *(uint8_t*)0x7fff001fef3b = t611;
    *(uint8_t*)0x7fff001fef3a = t612;
    *(uint8_t*)0x7fff001fef39 = t613;
    *(uint64_t*)0x7fff001fef38 = v9758;

    // 0x141f1a173: mov qword ptr [rax + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t614;
    *(uint8_t*)0x7fff001fef66 = t615;
    *(uint8_t*)0x7fff001fef65 = t616;
    *(uint8_t*)0x7fff001fef64 = t617;
    *(uint8_t*)0x7fff001fef63 = t618;
    *(uint8_t*)0x7fff001fef62 = t619;
    *(uint8_t*)0x7fff001fef61 = t620;
    *(uint64_t*)0x7fff001fef60 = v9816;

    // 0x141f1a18b: mov qword ptr [rax + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t621;
    *(uint8_t*)0x7fff001fef96 = t622;
    *(uint8_t*)0x7fff001fef95 = t623;
    *(uint8_t*)0x7fff001fef94 = t624;
    *(uint8_t*)0x7fff001fef93 = t625;
    *(uint8_t*)0x7fff001fef92 = t626;
    *(uint8_t*)0x7fff001fef91 = t627;
    *(uint64_t*)0x7fff001fef90 = v9847;

    // 0x141f1a1e4: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t628;
    *(uint8_t*)0x7fff001fef9e = t629;
    *(uint8_t*)0x7fff001fef9d = t630;
    *(uint8_t*)0x7fff001fef9c = t631;
    *(uint8_t*)0x7fff001fef9b = t632;
    *(uint8_t*)0x7fff001fef9a = t633;
    *(uint8_t*)0x7fff001fef99 = t634;
    *(uint64_t*)0x7fff001fef98 = v9937;

    // 0x141f1a210: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10010;

    // 0x141f1a218: mov qword ptr [r12 + 0x168], r14
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10018;

    // 0x141f1a266: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t635;
    *(uint8_t*)0x7fff001fefb6 = t636;
    *(uint8_t*)0x7fff001fefb5 = t637;
    *(uint8_t*)0x7fff001fefb4 = t638;
    *(uint8_t*)0x7fff001fefb3 = t639;
    *(uint8_t*)0x7fff001fefb2 = t640;
    *(uint8_t*)0x7fff001fefb1 = t641;
    *(uint64_t*)0x7fff001fefb0 = v10126;

    // 0x141f1a2f1: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t642;
    *(uint8_t*)0x7fff001fefde = t643;
    *(uint8_t*)0x7fff001fefdd = t644;
    *(uint8_t*)0x7fff001fefdc = t645;
    *(uint8_t*)0x7fff001fefdb = t646;
    *(uint8_t*)0x7fff001fefda = t647;
    *(uint8_t*)0x7fff001fefd9 = t648;
    *(uint64_t*)0x7fff001fefd8 = v10275;

    // 0x141f1a317: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xd4;
    *(uint8_t*)0x7fff001fefe6 = 0x43;
    *(uint8_t*)0x7fff001fefe5 = 0x9;
    *(uint8_t*)0x7fff001fefe4 = 0xd6;
    *(uint8_t*)0x7fff001fefe3 = 0xa4;
    *(uint8_t*)0x7fff001fefe2 = 0x6d;
    *(uint8_t*)0x7fff001fefe1 = 0xaf;
    *(uint64_t*)0x7fff001fefe0 = v10305;

    // 0x141f1a363: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0x50;
    *(uint64_t*)0x7fff001fefe8 = v10358;

    // 0x1403f62e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x62;
    *(uint64_t*)0x7fff001fee38 = 0x1403f62e8;

    // 0x1403f62f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x62;
    *(uint64_t*)0x7fff001feff8 = 0x1403f62f4;

    // 0xa5eeb1d428b6fda7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t649;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t649;

    // 0xa5eeb1d428b6fda9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t650;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t650;

    // 0xa5eeb1d428b6fdab: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t651;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t651;

    // 0xa5eeb1d428b6fdad: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t652;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t652;

    // 0xa5eeb1d428b6fdaf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t653;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t653;

    // 0xa5eeb1d428b6fdb1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t654;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t654;

    // 0xa5eeb1d428b6fdb3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t655;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t655;

    // 0xa5eeb1d428b6fdb5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t656;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t656;

    // 0xa5eeb1d428b6fdb7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t657;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t657;

    // 0xa5eeb1d428b6fdb9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t658;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t658;

    // 0xa5eeb1d428b6fdbb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t659;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t659;

    // 0xa5eeb1d428b6fdbd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t660;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t660;

    // 0xa5eeb1d428b6fdbf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t661;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t661;

    // 0xa5eeb1d428b6fdc1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t662;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t662;

    // 0xa5eeb1d428b6fdc3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t663;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t663;

    // 0xa5eeb1d428b6fdc5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t664;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t664;

    // 0xa5eeb1d428b6fdc7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t665;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t665;

    // 0xa5eeb1d428b6fdc9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t666;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t666;

    // 0xa5eeb1d428b6fdcb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t667;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t667;

    // 0xa5eeb1d428b6fdcd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t668;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t668;

    // 0xa5eeb1d428b6fdcf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t669;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t669;

    // 0xa5eeb1d428b6fdd1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t670;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t670;

    // 0xa5eeb1d428b6fdd3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t671;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t671;

    // 0xa5eeb1d428b6fdd5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t672;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t672;

    // 0xa5eeb1d428b6fdd7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t673;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t673;

    // 0xa5eeb1d428b6fdd9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t674;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t674;

    // 0xa5eeb1d428b6fddb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t675;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t675;

    // 0xa5eeb1d428b6fddd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t676;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t676;

    // 0xa5eeb1d428b6fddf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t677;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t677;

    // 0xa5eeb1d428b6fde1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t678;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t678;

    // 0xa5eeb1d428b6fde3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t679;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t679;

    // 0xa5eeb1d428b6fde5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t680;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t680;

    // 0xa5eeb1d428b6fde7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t681;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t681;

    // 0xa5eeb1d428b6fde9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t682;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t682;

    // 0xa5eeb1d428b6fdeb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t683;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t683;

    // 0xa5eeb1d428b6fded: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t684;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t684;

    // 0xa5eeb1d428b6fdef: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t685;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t685;

    // 0xa5eeb1d428b6fdf1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t686;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t686;

    // 0xa5eeb1d428b6fdf3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t687;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t687;

    // 0xa5eeb1d428b6fdf5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t688;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t688;

    // 0xa5eeb1d428b6fdf7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t689;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t689;
```
