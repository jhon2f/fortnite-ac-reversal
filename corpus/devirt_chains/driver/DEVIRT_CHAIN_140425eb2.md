# Devirtualized pseudocode — chain driver_140425eb2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140425eb2` |
| seed | `0xfbc14881ffb7fee9` |
| insns_emulated | `3976` |
| expected_insns | `1326` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1438` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1230 |
| raw mem_writes | 6610 |
| stmts after lifting | 2748 |
| constant-only writes before fold | 1510 |
| constant-only writes after fold  | 1510 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 888 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1400c65bf
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x143a
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2805)
    t2 = (v2828 - v2811)
    t3 = (v2838 + v2830)
    t4 = (v2811 + v2805)
    t5 = (v2965 + v2961)
    t6 = (v3137 + v3402)
    t7 = (v3472 - v2805)
    t8 = (v3451 + v2820)
    t9 = (v3602 - v3610)
   t10 = (v3442 + v3474)
   t11 = (v3624 + v3610)
   t12 = (v3632 + v3640)
   t13 = concat(extract<63:8>(v3644), 0x0)
   t14 = (v4795 & v4791)
   t15 = (v4793 >> 0x18)
   t16 = (v4815 & v4791)
   t17 = zext<?>(v4947)
   t18 = (v4945 >> 0x17)
   t19 = zext<?>(v5078)
   t20 = zext<?>(v5086)
   t21 = (v5094 >> 0x18)
   t22 = concat(0x0, (((~(v5123) & ~(v5127)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v5148)
   t24 = zext<?>(v5151)
   t25 = zext<?>(v5162)
   t26 = zext<?>(v5186)
   t27 = (v5178 << 0x18)
   t28 = (v5087 | v5194)
   t29 = (v5096 >> 0x30)
   t30 = concat(0x0, (((~(v5235) & ~(v5239)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v5243)
   t32 = concat(0x0, ((v5264 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v5268)
   t34 = zext<?>(v5276)
   t35 = (v5301 >> 0x30)
   t36 = (v5395 >> 0x2f)
   t37 = zext<?>(v5512)
   t38 = zext<?>(v5521)
   t39 = (v5201 & v5538)
   t40 = (v5530 << 0x30)
   t41 = (v5540 | v5547)
   t42 = (v5554 - v5582)
   t43 = (v5600 + v5590)
   t44 = (v5612 + v5622)
   t45 = (v7012 ^ v7008)
   t46 = (v7014 * v7008)
   t47 = (v7025 >> 0x3c)
   t48 = (v7034 >> 0x20)
   t49 = (v7036 >> (zext<64>(extract<7:0>(v7027)) & 0x3f))
   t50 = (v7043 ^ v7021)
   t51 = (v7060 * v7008)
   t52 = (v7073 ^ v7071)
   t53 = (v7075 * v7071)
   t54 = (v7086 >> 0x3c)
   t55 = (v7095 >> 0x20)
   t56 = (v7097 >> (zext<64>(extract<7:0>(v7088)) & 0x3f))
   t57 = (v7104 ^ v7082)
   t58 = (v7111 * v7071)
   t59 = (v7118 ^ v7067)
   t60 = (v7131 ^ v7129)
   t61 = (v7135 * v7129)
   t62 = (v7146 >> 0x3c)
   t63 = (v7155 >> 0x20)
   t64 = (v7157 >> (zext<64>(extract<7:0>(v7148)) & 0x3f))
   t65 = (v7171 ^ v7122)
   t66 = (v7164 ^ v7142)
   t67 = (v7180 * v7129)
   t68 = (v7187 ^ v7067)
   t69 = (v7198 ^ v7191)
   t70 = (v7200 | v7173)
   t71 = concat(extract<63:8>(v7268), ((v7273 == 1) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v7268), (((v7273 == 1) ? 0x1 : 0x0) & 0x1))
   t73 = (v7288 ^ v7284)
   t74 = (v7290 * v7284)
   t75 = (v7301 >> 0x3c)
   t76 = (v7310 >> 0x20)
   t77 = (v7312 >> (zext<64>(extract<7:0>(v7303)) & 0x3f))
   t78 = (v7319 ^ v7297)
   t79 = (v7326 * v7284)
   t80 = (v7333 ^ v7067)
   t81 = concat(0x0, ((v7359 == 1) ? 0x1 : 0x0))
   t82 = (v7367 ^ v7365)
   t83 = (v7369 * v7365)
   t84 = (v7380 >> 0x3c)
   t85 = (v7389 >> 0x20)
   t86 = (v7391 >> (zext<64>(extract<7:0>(v7382)) & 0x3f))
   t87 = zext<?>(v7406)
   t88 = zext<?>(v7409)
   t89 = (v7398 ^ v7376)
   t90 = (v7417 * v7365)
   t91 = (v7424 ^ v7067)
   t92 = (v7446 - v6578)
   t93 = (v7448 - v6791)
   t94 = (v7464 - v7264)
   t95 = (v7480 + v7472)
   t96 = (v7482 * v7410)
   t97 = (v7525 + v7506)
   t98 = (v7554 - v7552)
   t99 = (v7564 + v7552)
  t100 = (v7587 - v7568)
  t101 = (v7589 + v7580)
  t102 = (v7605 - v7568)
  t103 = (v7638 - v7568)
  t104 = (v7669 - v7615)
  t105 = (v7597 - v7615)
  t106 = (v7689 - v7685)
  t107 = (v7705 + v7697)
  t108 = (v7615 + v7568)
  t109 = (v7715 + v7685)
  t110 = (v7510 | v7251)
  t111 = (v7707 * v7731)
  t112 = (v7723 + v7738)
  t113 = (v7768 - v7770)
  t114 = concat(extract<63:8>(v7697), 0x0)
  t115 = (v7854 * v7836)
  t116 = (v7856 + v7770)
  t117 = (v8022 + v3020)
  t118 = (v8024 + v8018)
  t119 = (v8099 | v7731)
  t120 = (v8120 * v8032)
  t121 = (v8133 + v8127)
  t122 = (v8160 * v8162)
  t123 = (v8168 * v8162)
  t124 = zext<?>(v8176)
  t125 = zext<?>(v8184)
  t126 = zext<?>(v8189)
  t127 = (v8170 * v7860)
  t128 = (v8198 + v8164)
  t129 = zext<?>(v8223)
  t130 = zext<?>(v8226)
  t131 = zext<?>(v8234)
  t132 = zext<?>(v8242)
  t133 = (v8259 >> 0x15)
  t134 = zext<?>(v8268)
  t135 = zext<?>(v8271)
  t136 = zext<?>(v8279)
  t137 = zext<?>(v8282)
  t138 = concat(0x0, (((~(v8299) & ~(v8303)) == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, (((~(v8316) & ~(v8320)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v8331)
  t141 = zext<?>(v8340)
  t142 = zext<?>(v8345)
  t143 = zext<?>(v8354)
  t144 = (v8355 << 0x15)
  t145 = (v8243 | v8365)
  t146 = zext<?>(v8379)
  t147 = zext<?>(v8387)
  t148 = (v8404 >> 0x2a)
  t149 = zext<?>(v8413)
  t150 = zext<?>(v8416)
  t151 = zext<?>(v8431)
  t152 = zext<?>(v8434)
  t153 = concat(0x0, (((~(v8451) & ~(v8455)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v8466)
  t155 = concat(0x0, ((v8487 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v8491)
  t157 = zext<?>(v8494)
  t158 = zext<?>(v8502)
  t159 = concat(0x0, (((~(v8519) & ~(v8523)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v8527)
  t161 = zext<?>(v8530)
  t162 = zext<?>(v8539)
  t163 = concat(0x0, ((v8560 == 1) ? 0x1 : 0x0))
  t164 = (v8564 & v8372)
  t165 = zext<?>(v8573)
  t166 = zext<?>(v8576)
  t167 = zext<?>(v8584)
  t168 = zext<?>(v8592)
  t169 = zext<?>(v8603)
  t170 = zext<?>(v8611)
  t171 = zext<?>(v8620)
  t172 = zext<?>(v8629)
  t173 = (v8621 << 0x2a)
  t174 = (v8566 | v8637)
  t175 = (v8164 >> 0x3f)
  t176 = zext<?>(v8665)
  t177 = concat(extract<63:8>(v8666), (extract<7:0>(v8658) ^ 0x1))
  t178 = concat(extract<63:8>(v8658), (extract<7:0>(v8658) | 0x1))
  t179 = concat(extract<63:8>(v8658), ((extract<7:0>(v8658) | 0x1) ^ (extract<7:0>(v8658) ^ 0x1)))
  t180 = concat(0x0, (((~(v8691) & ~(v8695)) == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, (((v8487 == 1) ? 0x1 : 0x0) & v8463))
  t182 = concat(0x0, ((((~(v8451) & ~(v8455)) == 1) ? 0x1 : 0x0) | (((v8487 == 1) ? 0x1 : 0x0) & v8463)))
  t183 = zext<?>(v8713)
  t184 = concat(extract<63:8>(v8666), ((v8727 == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v8666), (((v8727 == 1) ? 0x1 : 0x0) & ((((~(v8451) & ~(v8455)) == 1) ? 0x1 : 0x0) | (((v8487 == 1) ? 0x1 : 0x0) & v8463))))
  t186 = concat(extract<63:8>(v8666), ((((v8727 == 1) ? 0x1 : 0x0) & ((((~(v8451) & ~(v8455)) == 1) ? 0x1 : 0x0) | (((v8487 == 1) ? 0x1 : 0x0) & v8463))) | (((~(v8691) & ~(v8695)) == 1) ? 0x1 : 0x0)))
  t187 = concat(extract<63:8>(v8666), (((((v8727 == 1) ? 0x1 : 0x0) & ((((~(v8451) & ~(v8455)) == 1) ? 0x1 : 0x0) | (((v8487 == 1) ? 0x1 : 0x0) & v8463))) | (((~(v8691) & ~(v8695)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8658) | 0x1) ^ (extract<7:0>(v8658) ^ 0x1))))
  t188 = concat(extract<63:8>(v8814), (((~(v8754) & ~(v8758)) == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v8560 == 1) ? 0x1 : 0x0) & v8328))
  t190 = concat(0x0, ((((~(v8519) & ~(v8523)) == 1) ? 0x1 : 0x0) | (((v8560 == 1) ? 0x1 : 0x0) & v8328)))
  t191 = zext<?>(v8843)
  t192 = zext<?>(v8852)
  t193 = concat(extract<63:8>(v8853), ((v8866 == 1) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v8853), (((v8866 == 1) ? 0x1 : 0x0) & ((((~(v8519) & ~(v8523)) == 1) ? 0x1 : 0x0) | (((v8560 == 1) ? 0x1 : 0x0) & v8328))))
  t195 = concat(extract<63:8>(v8853), ((((v8866 == 1) ? 0x1 : 0x0) & ((((~(v8519) & ~(v8523)) == 1) ? 0x1 : 0x0) | (((v8560 == 1) ? 0x1 : 0x0) & v8328))) | (((~(v8754) & ~(v8758)) == 1) ? 0x1 : 0x0)))
  t196 = concat(extract<63:8>(v8853), (((((v8866 == 1) ? 0x1 : 0x0) & ((((~(v8519) & ~(v8523)) == 1) ? 0x1 : 0x0) | (((v8560 == 1) ? 0x1 : 0x0) & v8328))) | (((~(v8754) & ~(v8758)) == 1) ? 0x1 : 0x0)) ^ (((((v8727 == 1) ? 0x1 : 0x0) & ((((~(v8451) & ~(v8455)) == 1) ? 0x1 : 0x0) | (((v8487 == 1) ? 0x1 : 0x0) & v8463))) | (((~(v8691) & ~(v8695)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8658) | 0x1) ^ (extract<7:0>(v8658) ^ 0x1)))))
  t197 = zext<?>(v8892)
  t198 = (v8893 << 0x3f)
  t199 = ((extract<0:0>((v8644 >> 0x3f)) == 0) ? v8644 : (v8644 & (v8644 - 0x8000000000000000)))
  t200 = (v8903 | v8895)
  t201 = (v8912 - v8905)
  t202 = (v8914 * v7836)
  t203 = (v8922 + v8905)
  t204 = (v8965 + v5554)
  t205 = (v9086 - v9082)
  t206 = (v9094 * v9120)
  t207 = concat(extract<63:8>(v9122), 0x0)
  t208 = concat(extract<63:8>(v9147), 0x0)
  t209 = (v9153 * v9145)
  t210 = (v9145 - v9151)
  t211 = (v9155 - v9151)
  t212 = (v9151 + v9174)
  t213 = (v9178 - v9174)
  t214 = (v9159 - v9174)
  t215 = (v9186 + v9212)
  t216 = (v9202 - v9212)
  t217 = (v9224 * v9120)
  t218 = (v9232 + v9216)
  t219 = (v9057 | v9120)
  t220 = (v9274 | v9027)
  t221 = (v9281 * v9259)
  t222 = (v9311 + v9313)
  t223 = (v9327 - v9323)
  t224 = (v9343 - v9323)
  t225 = (v9351 - v9337)
  t226 = (v9313 + v3020)
  t227 = (v9371 - v9323)
  t228 = (v9379 - v9337)
  t229 = (v9387 - v9367)
  t230 = (v9395 * v9120)
  t231 = (v9323 + v3382)
  t232 = (v9407 + v9337)
  t233 = (v9415 + v9367)
  t234 = (v9433 + v9431)
  t235 = (v9435 + v9403)
  t236 = (v9488 - v9462)
  t237 = (v9490 - v9484)
  t238 = (v9508 + v9506)
  t239 = (v9510 * v9544)
  t240 = (v9536 + v9546)
  t241 = (v9631 * v9544)
  t242 = (v9683 + v9639)
  t243 = (v9699 + v9691)
  t244 = (v9701 + v7533)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2981)
  t330 = extract<55:48>(v2981)
  t331 = extract<47:40>(v2981)
  t332 = extract<39:32>(v2981)
  t333 = extract<31:24>(v2981)
  t334 = extract<23:16>(v2981)
  t335 = extract<15:8>(v2981)
  t336 = extract<63:56>(v2994)
  t337 = extract<55:48>(v2994)
  t338 = extract<47:40>(v2994)
  t339 = extract<39:32>(v2994)
  t340 = extract<31:24>(v2994)
  t341 = extract<23:16>(v2994)
  t342 = extract<15:8>(v2994)
  t343 = extract<63:56>(v3020)
  t344 = extract<55:48>(v3020)
  t345 = extract<47:40>(v3020)
  t346 = extract<39:32>(v3020)
  t347 = extract<31:24>(v3020)
  t348 = extract<23:16>(v3020)
  t349 = extract<15:8>(v3020)
  t350 = extract<63:56>(v3033)
  t351 = extract<55:48>(v3033)
  t352 = extract<47:40>(v3033)
  t353 = extract<39:32>(v3033)
  t354 = extract<31:24>(v3033)
  t355 = extract<23:16>(v3033)
  t356 = extract<15:8>(v3033)
  t357 = extract<63:56>(v3072)
  t358 = extract<55:48>(v3072)
  t359 = extract<47:40>(v3072)
  t360 = extract<39:32>(v3072)
  t361 = extract<31:24>(v3072)
  t362 = extract<23:16>(v3072)
  t363 = extract<15:8>(v3072)
  t364 = extract<63:56>(v3098)
  t365 = extract<55:48>(v3098)
  t366 = extract<47:40>(v3098)
  t367 = extract<39:32>(v3098)
  t368 = extract<31:24>(v3098)
  t369 = extract<23:16>(v3098)
  t370 = extract<15:8>(v3098)
  t371 = extract<63:56>(v3111)
  t372 = extract<55:48>(v3111)
  t373 = extract<47:40>(v3111)
  t374 = extract<39:32>(v3111)
  t375 = extract<31:24>(v3111)
  t376 = extract<23:16>(v3111)
  t377 = extract<15:8>(v3111)
  t378 = extract<63:56>(v3124)
  t379 = extract<55:48>(v3124)
  t380 = extract<47:40>(v3124)
  t381 = extract<39:32>(v3124)
  t382 = extract<31:24>(v3124)
  t383 = extract<23:16>(v3124)
  t384 = extract<15:8>(v3124)
  t385 = extract<63:56>(v3421)
  t386 = extract<55:48>(v3421)
  t387 = extract<47:40>(v3421)
  t388 = extract<39:32>(v3421)
  t389 = extract<31:24>(v3421)
  t390 = extract<23:16>(v3421)
  t391 = extract<15:8>(v3421)
  t392 = extract<63:56>(v2805)
  t393 = extract<55:48>(v2805)
  t394 = extract<47:40>(v2805)
  t395 = extract<39:32>(v2805)
  t396 = extract<31:24>(v2805)
  t397 = extract<23:16>(v2805)
  t398 = extract<15:8>(v2805)
  t399 = extract<63:56>(v4822)
  t400 = extract<55:48>(v4822)
  t401 = extract<47:40>(v4822)
  t402 = extract<39:32>(v4822)
  t403 = extract<31:24>(v4822)
  t404 = extract<23:16>(v4822)
  t405 = extract<15:8>(v4822)
  t406 = extract<63:56>(v4797)
  t407 = extract<55:48>(v4797)
  t408 = extract<47:40>(v4797)
  t409 = extract<39:32>(v4797)
  t410 = extract<31:24>(v4797)
  t411 = extract<23:16>(v4797)
  t412 = extract<15:8>(v4797)
  t413 = extract<31:0>(v4945)
  t414 = (v4947 & 0xffffff)
  t415 = -(v5078)
  t416 = extract<31:0>(v5098)
  t417 = (v5148 + extract<31:0>(v5129))
  t418 = (v5151 & 0xffffff)
  t419 = (0xffffff & v5151)
  t420 = extract<63:56>(v5208)
  t421 = extract<55:48>(v5208)
  t422 = extract<47:40>(v5208)
  t423 = extract<39:32>(v5208)
  t424 = extract<31:24>(v5208)
  t425 = extract<23:16>(v5208)
  t426 = extract<15:8>(v5208)
  t427 = -(v5162)
  t428 = (extract<31:0>(v5098) + extract<31:0>(v5129))
  t429 = (v5243 & 0xffffff)
  t430 = (extract<31:0>(v5266) & extract<31:0>(v5129))
  t431 = (v5268 | extract<31:0>(v5241))
  t432 = extract<31:0>(v5208)
  t433 = (v5512 + v5276)
  t434 = extract<63:56>(v5554)
  t435 = extract<55:48>(v5554)
  t436 = extract<47:40>(v5554)
  t437 = extract<39:32>(v5554)
  t438 = extract<31:24>(v5554)
  t439 = extract<23:16>(v5554)
  t440 = extract<15:8>(v5554)
  t441 = extract<63:56>(v5626)
  t442 = extract<55:48>(v5626)
  t443 = extract<47:40>(v5626)
  t444 = extract<39:32>(v5626)
  t445 = extract<31:24>(v5626)
  t446 = extract<23:16>(v5626)
  t447 = extract<15:8>(v5626)
  t448 = (v7337 - v7344)
  t449 = (((v7273 == 1) ? 0x1 : 0x0) & 0x1)
  t450 = zext<?>(v7405)
  t451 = (extract<31:0>(v7363) & v7406)
  t452 = extract<63:56>(v7428)
  t453 = extract<55:48>(v7428)
  t454 = extract<47:40>(v7428)
  t455 = extract<39:32>(v7428)
  t456 = extract<31:24>(v7428)
  t457 = extract<23:16>(v7428)
  t458 = extract<15:8>(v7428)
  t459 = extract<63:56>(v7410)
  t460 = extract<55:48>(v7410)
  t461 = extract<47:40>(v7410)
  t462 = extract<39:32>(v7410)
  t463 = extract<31:24>(v7409)
  t464 = extract<23:16>(v7409)
  t465 = extract<15:8>(v7409)
  t466 = extract<63:56>(v7533)
  t467 = extract<55:48>(v7533)
  t468 = extract<47:40>(v7533)
  t469 = extract<39:32>(v7533)
  t470 = extract<31:24>(v7533)
  t471 = extract<23:16>(v7533)
  t472 = extract<15:8>(v7533)
  t473 = extract<63:56>(v7742)
  t474 = extract<55:48>(v7742)
  t475 = extract<47:40>(v7742)
  t476 = extract<39:32>(v7742)
  t477 = extract<31:24>(v7742)
  t478 = extract<23:16>(v7742)
  t479 = extract<15:8>(v7742)
  t480 = extract<63:56>(v7731)
  t481 = extract<55:48>(v7731)
  t482 = extract<47:40>(v7731)
  t483 = extract<39:32>(v7731)
  t484 = extract<31:24>(v7731)
  t485 = extract<23:16>(v7731)
  t486 = extract<15:8>(v7731)
  t487 = extract<63:56>(v7836)
  t488 = extract<55:48>(v7836)
  t489 = extract<47:40>(v7836)
  t490 = extract<39:32>(v7836)
  t491 = extract<31:24>(v7836)
  t492 = extract<23:16>(v7836)
  t493 = extract<15:8>(v7836)
  t494 = extract<63:56>(v7873)
  t495 = extract<55:48>(v7873)
  t496 = extract<47:40>(v7873)
  t497 = extract<39:32>(v7873)
  t498 = extract<31:24>(v7873)
  t499 = extract<23:16>(v7873)
  t500 = extract<15:8>(v7873)
  t501 = extract<63:56>(v8141)
  t502 = extract<55:48>(v8141)
  t503 = extract<47:40>(v8141)
  t504 = extract<39:32>(v8141)
  t505 = extract<31:24>(v8141)
  t506 = extract<23:16>(v8141)
  t507 = extract<15:8>(v8141)
  t508 = (0x81118d28 | extract<31:0>(v8164))
  t509 = extract<31:0>((v7634 + v8164))
  t510 = (v8184 - v8176)
  t511 = extract<63:56>(v8202)
  t512 = extract<55:48>(v8202)
  t513 = extract<47:40>(v8202)
  t514 = extract<39:32>(v8202)
  t515 = extract<31:24>(v8202)
  t516 = extract<23:16>(v8202)
  t517 = extract<15:8>(v8202)
  t518 = extract<31:0>(v8164)
  t519 = (v8223 & 0x1fffff)
  t520 = (v8184 & 0x1fffff)
  t521 = (v8189 & 0x1fffff)
  t522 = extract<31:0>(v8261)
  t523 = (v8268 & 0x1fffff)
  t524 = extract<31:0>((v8252 + v8261))
  t525 = (extract<31:0>(v8261) | 0x8b3dc08)
  t526 = (v8226 - v8234)
  t527 = (v8242 - v8234)
  t528 = extract<31:0>(v8322)
  t529 = (v8279 + extract<31:0>(v8305))
  t530 = extract<31:0>(v8305)
  t531 = (v8331 - v8282)
  t532 = (v8345 - extract<31:0>(v8322))
  t533 = (v8331 & 0x1fffff)
  t534 = (v8354 & 0x1fffff)
  t535 = extract<31:0>(v8406)
  t536 = (v8413 & 0x1fffff)
  t537 = extract<31:24>(v8416)
  t538 = extract<23:16>(v8416)
  t539 = extract<15:8>(v8416)
  t540 = extract<31:0>((v8406 + v8397))
  t541 = (extract<31:0>(v8406) | 0x207845)
  t542 = (v8271 - v8379)
  t543 = (0x8b3dc08 + v8340)
  t544 = (v8466 & 0x1fffff)
  t545 = extract<31:0>(v8489)
  t546 = (v8491 & v8340)
  t547 = (v8494 | extract<31:0>(v8457))
  t548 = (v8387 - v8379)
  t549 = (v8282 + v8527)
  t550 = -(v8530)
  t551 = (v8539 & 0x1fffff)
  t552 = extract<31:0>(v8562)
  t553 = (v8573 & v8527)
  t554 = (v8576 | extract<31:0>(v8525))
  t555 = (v8431 + v8502)
  t556 = (v8592 & 0x1fffff)
  t557 = (v8592 - v8434)
  t558 = (v8611 - v8584)
  t559 = (0x1fffff & v8620)
  t560 = extract<31:0>(v8658)
  t561 = (v8416 - v8603)
  t562 = (v8502 + 0x207845)
  t563 = (v8713 & 0x1fffff)
  t564 = (v8629 - v8603)
  t565 = extract<63:56>(v8762)
  t566 = extract<55:48>(v8762)
  t567 = extract<47:40>(v8762)
  t568 = extract<39:32>(v8762)
  t569 = extract<31:24>(v8762)
  t570 = extract<23:16>(v8762)
  t571 = extract<15:8>(v8762)
  t572 = extract<63:56>(v8775)
  t573 = extract<55:48>(v8775)
  t574 = extract<47:40>(v8775)
  t575 = extract<39:32>(v8775)
  t576 = extract<31:24>(v8775)
  t577 = extract<23:16>(v8775)
  t578 = extract<15:8>(v8775)
  t579 = extract<63:56>(v8788)
  t580 = extract<55:48>(v8788)
  t581 = extract<47:40>(v8788)
  t582 = extract<39:32>(v8788)
  t583 = extract<31:24>(v8788)
  t584 = extract<23:16>(v8788)
  t585 = extract<15:8>(v8788)
  t586 = extract<63:56>(v8801)
  t587 = extract<55:48>(v8801)
  t588 = extract<47:40>(v8801)
  t589 = extract<39:32>(v8801)
  t590 = extract<31:24>(v8801)
  t591 = extract<23:16>(v8801)
  t592 = extract<15:8>(v8801)
  t593 = extract<63:56>(v8814)
  t594 = extract<55:48>(v8814)
  t595 = extract<47:40>(v8814)
  t596 = extract<39:32>(v8814)
  t597 = extract<31:24>(v8814)
  t598 = extract<23:16>(v8814)
  t599 = extract<15:8>(v8814)
  t600 = (v8584 + v8434)
  t601 = -(v8843)
  t602 = (v8852 & 0x1fffff)
  t603 = (((((v8866 == 1) ? 0x1 : 0x0) & ((((~(v8519) & ~(v8523)) == 1) ? 0x1 : 0x0) | (((v8560 == 1) ? 0x1 : 0x0) & v8328))) | (((~(v8754) & ~(v8758)) == 1) ? 0x1 : 0x0)) ^ (((((v8727 == 1) ? 0x1 : 0x0) & ((((~(v8451) & ~(v8455)) == 1) ? 0x1 : 0x0) | (((v8487 == 1) ? 0x1 : 0x0) & v8463))) | (((~(v8691) & ~(v8695)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8658) | 0x1) ^ (extract<7:0>(v8658) ^ 0x1))))
  t604 = zext<?>(v8891)
  t605 = extract<63:56>(v8926)
  t606 = extract<55:48>(v8926)
  t607 = extract<47:40>(v8926)
  t608 = extract<39:32>(v8926)
  t609 = extract<31:24>(v8926)
  t610 = extract<23:16>(v8926)
  t611 = extract<15:8>(v8926)
  t612 = extract<63:56>(v9126)
  t613 = extract<55:48>(v9126)
  t614 = extract<47:40>(v9126)
  t615 = extract<39:32>(v9126)
  t616 = extract<31:24>(v9126)
  t617 = extract<23:16>(v9126)
  t618 = extract<15:8>(v9126)
  t619 = extract<63:56>(v9236)
  t620 = extract<55:48>(v9236)
  t621 = extract<47:40>(v9236)
  t622 = extract<39:32>(v9236)
  t623 = extract<31:24>(v9236)
  t624 = extract<23:16>(v9236)
  t625 = extract<15:8>(v9236)
  t626 = extract<63:56>(v9292)
  t627 = extract<55:48>(v9292)
  t628 = extract<47:40>(v9292)
  t629 = extract<39:32>(v9292)
  t630 = extract<31:24>(v9292)
  t631 = extract<23:16>(v9292)
  t632 = extract<15:8>(v9292)
  t633 = extract<63:56>(v9443)
  t634 = extract<55:48>(v9443)
  t635 = extract<47:40>(v9443)
  t636 = extract<39:32>(v9443)
  t637 = extract<31:24>(v9443)
  t638 = extract<23:16>(v9443)
  t639 = extract<15:8>(v9443)
  t640 = extract<63:56>(v9550)
  t641 = extract<55:48>(v9550)
  t642 = extract<47:40>(v9550)
  t643 = extract<39:32>(v9550)
  t644 = extract<31:24>(v9550)
  t645 = extract<23:16>(v9550)
  t646 = extract<15:8>(v9550)
  t647 = extract<7:0>(v9775)
  t648 = (0x2 * extract<7:0>(v9775))
  t649 = (0x3 * extract<7:0>(v9775))
  t650 = (0x4 * extract<7:0>(v9775))
  t651 = (0x5 * extract<7:0>(v9775))
  t652 = (0x6 * extract<7:0>(v9775))
  t653 = (0x7 * extract<7:0>(v9775))
  t654 = (0x8 * extract<7:0>(v9775))
  t655 = (0x9 * extract<7:0>(v9775))
  t656 = (0xa * extract<7:0>(v9775))
  t657 = (0xb * extract<7:0>(v9775))
  t658 = (0xc * extract<7:0>(v9775))
  t659 = (0xd * extract<7:0>(v9775))
  t660 = (0xe * extract<7:0>(v9775))
  t661 = (0xf * extract<7:0>(v9775))
  t662 = (0x10 * extract<7:0>(v9775))
  t663 = (0x11 * extract<7:0>(v9775))
  t664 = (0x12 * extract<7:0>(v9775))
  t665 = (0x13 * extract<7:0>(v9775))
  t666 = (0x14 * extract<7:0>(v9775))
  t667 = (0x15 * extract<7:0>(v9775))
  t668 = (0x16 * extract<7:0>(v9775))
  t669 = (0x17 * extract<7:0>(v9775))
  t670 = (0x18 * extract<7:0>(v9775))
  t671 = (0x19 * extract<7:0>(v9775))
  t672 = (0x1a * extract<7:0>(v9775))
  t673 = (0x1b * extract<7:0>(v9775))
  t674 = (0x1c * extract<7:0>(v9775))
  t675 = (0x1d * extract<7:0>(v9775))
  t676 = (0x1e * extract<7:0>(v9775))
  t677 = (0x1f * extract<7:0>(v9775))
  t678 = (0x20 * extract<7:0>(v9775))
  t679 = (0x21 * extract<7:0>(v9775))
  t680 = (0x22 * extract<7:0>(v9775))
  t681 = (0x23 * extract<7:0>(v9775))
  t682 = (0x24 * extract<7:0>(v9775))
  t683 = (0x25 * extract<7:0>(v9775))
  t684 = (0x26 * extract<7:0>(v9775))
  t685 = (0x27 * extract<7:0>(v9775))
  t686 = (0x28 * extract<7:0>(v9775))
  t687 = (0x29 * extract<7:0>(v9775))
  t688 = (0x2a * extract<7:0>(v9775))
  t689 = (0x2b * extract<7:0>(v9775))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f6d95a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427e9c3c: mov rbp, rsp
    rbp = v2770;

    // 0x1427e9c46: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1427e9c51: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x1427e9c59: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1427e9c75: sub r10, rbx
    r10 = t1;

    // 0x1427e9c78: mov rdx, r10
    rdx = v2820;

    // 0x1427e9c7b: sub rdx, rax
    rdx = t2;

    // 0x1427e9c88: add rcx, rdx
    rcx = t3;

    // 0x1427e9caf: mov r9, rsi
    r9 = v2879;

    // 0x1427e9ce8: or r8, r9
    r8 = v2881;

    // 0x1427e9ceb: imul rcx, r8
    rcx = v2840;

    // 0x1427e9cef: add rax, rbx
    rax = t4;

    // 0x1427e9cf2: add rax, rcx
    rax = t5;

    // 0x1427e9cf5: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1427e9d01: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1427e9d16: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1427e9d22: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1427e9d2e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1427e9d3a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1427e9d46: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1427e9d55: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1427e9d64: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1427e9d73: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1427e9d82: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1427e9d8e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1427e9dae: mov r9, rax
    r9 = v3141;

    // 0x1427e9db1: mov r14, rax
    r14 = v3141;

    // 0x1427e9db4: xor r9, rdx
    r9 = v3143;

    // 0x1427e9dbb: mov rcx, r9
    rcx = v3156;

    // 0x1427e9dc2: mov rax, r9
    rax = v3156;

    // 0x1427e9dc9: shr rax, cl
    rax = v3171;

    // 0x1427e9dd9: mov r11, r14
    r11 = v3147;

    // 0x1427e9ddc: xor r11, r9
    r11 = v3192;

    // 0x1427e9de3: mov rcx, r11
    rcx = v3203;

    // 0x1427e9dea: mov rdi, r11
    rdi = v3203;

    // 0x1427e9e0c: mov r9, r14
    r9 = v3147;

    // 0x1427e9e0f: mov r15, r14
    r15 = v3147;

    // 0x1427e9e16: xor r9, rdx
    r9 = v3254;

    // 0x1427e9e1d: mov rcx, r9
    rcx = v3278;

    // 0x1427e9e24: mov r11, r9
    r11 = v3278;

    // 0x1427e9e3b: mov r14, rcx
    r14 = v3309;

    // 0x1427e9e60: mov r11, rax
    r11 = v3360;

    // 0x1427e9e92: add rsi, rcx
    rsi = t6;

    // 0x1427e9ec8: mov rsi, rbx
    rsi = v2805;

    // 0x1427e9ed2: sub r9, rbx
    r9 = t7;

    // 0x1427e9ed7: mov rcx, r11
    rcx = v3367;

    // 0x1427e9eda: or rcx, r14
    rcx = v3316;

    // 0x1427e9eea: mov r14, r15
    r14 = v3258;

    // 0x1427e9eed: xor r14, r11
    r14 = v3513;

    // 0x1427e9ef4: mov rcx, r14
    rcx = v3524;

    // 0x1427e9efb: mov r15, r14
    r15 = v3524;

    // 0x1427e9f2d: add rdx, r10
    rdx = t8;

    // 0x1427e9f30: imul r9, rcx
    r9 = v3487;

    // 0x1427e9f34: mov rdi, rcx
    rdi = v3595;

    // 0x1427e9f37: sub rdx, r9
    rdx = t9;

    // 0x1427e9f3a: add rax, rsi
    rax = t10;

    // 0x1427e9f3d: add rax, r9
    rax = t11;

    // 0x1427e9f40: imul rdx, r8
    rdx = v3616;

    // 0x1427e9f44: add rax, rdx
    rax = t12;

    // 0x1427e9f51: mov al, byte ptr [rcx + rax]
    rax = t13;

    // 0x1427e9f64: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3046;

    // 0x1427e9f80: imul rdx, rdi
    rdx = v3689;

    // 0x1427e9f94: imul rcx, r8
    rcx = v3724;

    // 0x1427e9fbc: mov rcx, r12
    rcx = v3671;

    // 0x1427e9fcf: mov rcx, rsi
    rcx = v3669;

    // 0x1427e9fe5: imul rdx, rdi
    rdx = v3785;

    // 0x1427e9ffc: imul rsi, qword ptr [rbp - 0x28]
    rsi = v3825;

    // 0x1427ea011: imul rdx, qword ptr [rbp - 0x20]
    rdx = v3864;

    // 0x1427ea040: imul rdx, rdi
    rdx = v3924;

    // 0x1427ea04b: mov rsi, r8
    rsi = v3762;

    // 0x1427ea074: mov r10, r8
    r10 = v3762;

    // 0x1427ea07b: mov rsi, r10
    rsi = v4010;

    // 0x1427ea0bb: mov r15, r10
    r15 = v4010;

    // 0x1427ea0c5: mov r9, r10
    r9 = v4010;

    // 0x1427ea15a: mov r11, r13
    r11 = v2807;

    // 0x1427ea15d: mov r13, qword ptr [rbp - 0x78]
    r13 = v3059;

    // 0x1427ea16b: mov rax, rcx
    rax = v4366;

    // 0x1427ea16e: mov rsi, rcx
    rsi = v4366;

    // 0x1427ea191: imul rcx, rax
    rcx = v4388;

    // 0x1427ea1bf: imul rcx, rax
    rcx = v4468;

    // 0x1427ea20a: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4526;

    // 0x1427ea212: mov r8, qword ptr [rbp - 0x28]
    r8 = v2911;

    // 0x1427ea216: imul rax, r8
    rax = v4565;

    // 0x1427ea24b: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4600;

    // 0x1427ea26a: imul rdx, rdi
    rdx = v4639;

    // 0x1427ea2a6: imul rsi, r8
    rsi = v4733;

    // 0x1427ea2d6: mov r9, qword ptr [rbp - 0x30]
    r9 = v3033;

    // 0x1427ea2da: mov rdx, r9
    rdx = v4793;

    // 0x1427ea2dd: and rdx, rax
    rdx = t14;

    // 0x1427ea2e0: mov r8, qword ptr [rbp - 0x88]
    r8 = v3085;

    // 0x1427ea2e7: mov r13, r8
    r13 = v4804;

    // 0x1427ea2ed: shr r9, 0x18
    r9 = t15;

    // 0x1427ea2f1: and r9, rax
    r9 = t16;

    // 0x1427ea309: mov rax, r13
    rax = v4808;

    // 0x1427ea317: mov rsi, rax
    rsi = v4878;

    // 0x1427ea325: mov rax, r13
    rax = v4895;

    // 0x1427ea32c: mov rdi, r8
    rdi = v4847;

    // 0x1427ea333: mov rcx, rdi
    rcx = v4910;

    // 0x1427ea33a: add rcx, rsi
    rcx = v4882;

    // 0x1427ea33d: mov rdx, rcx
    rdx = v4923;

    // 0x1427ea340: add rcx, rax
    rcx = v4901;

    // 0x1427ea343: mov r14, rcx
    r14 = v4933;

    // 0x1427ea348: mov rax, qword ptr [rbp - 0x80]
    rax = v3124;

    // 0x1427ea34c: lea r15d, [rcx + rax]
    r15 = t17;

    // 0x1427ea354: mov r11d, r15d
    r11 = t17;

    // 0x1427ea357: sub r15d, ecx
    r15 = t17;

    // 0x1427ea367: mov rcx, rax
    rcx = v4945;

    // 0x1427ea36a: shr rax, 0x17
    rax = t18;

    // 0x1427ea36e: mov r12, r14
    r12 = v4977;

    // 0x1427ea378: mov rax, qword ptr [rbp - 0x20]
    rax = v2879;

    // 0x1427ea37c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4332;

    // 0x1427ea380: imul rsi, rax
    rsi = v5011;

    // 0x1427ea38c: imul r10, rax
    r10 = v4783;

    // 0x1427ea3a2: and r11d, esi
    r11 = t19;

    // 0x1427ea3a5: and r15d, esi
    r15 = t20;

    // 0x1427ea3a8: mov rax, rcx
    rax = v4984;

    // 0x1427ea3ab: mov r9, rcx
    r9 = v4984;

    // 0x1427ea3ae: shr rax, 0x18
    rax = t21;

    // 0x1427ea3b2: mov r10, r14
    r10 = v4977;

    // 0x1427ea3be: seta cl
    rcx = t22;

    // 0x1427ea3c9: lea edx, [r10 + rax]
    rdx = t23;

    // 0x1427ea3cd: add edx, ecx
    rdx = t24;

    // 0x1427ea3cf: mov r11d, edx
    r11 = t24;

    // 0x1427ea3d2: and r11d, esi
    r11 = t25;

    // 0x1427ea3d5: sub edx, r12d
    rdx = t24;

    // 0x1427ea3d8: sub edx, ebx
    rdx = t24;

    // 0x1427ea3da: and esi, edx
    rsi = t26;

    // 0x1427ea3dc: shl rdx, 0x18
    rdx = t27;

    // 0x1427ea3e0: or r15, rdx
    r15 = t28;

    // 0x1427ea3e3: shr r9, 0x30
    r9 = t29;

    // 0x1427ea3f3: seta dl
    rdx = t30;

    // 0x1427ea3f6: add eax, ecx
    rax = t31;

    // 0x1427ea400: sete r10b
    r10 = t32;

    // 0x1427ea404: and r10d, ecx
    r10 = t33;

    // 0x1427ea407: or r10d, edx
    r10 = t34;

    // 0x1427ea412: mov rax, qword ptr [rbp - 0x88]
    rax = v3085;

    // 0x1427ea424: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3033;

    // 0x1427ea428: shr rcx, 0x30
    rcx = t35;

    // 0x1427ea43e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5051;

    // 0x1427ea45e: mov rax, qword ptr [rbp - 0x80]
    rax = v3124;

    // 0x1427ea462: shr rax, 0x2f
    rax = t36;

    // 0x1427ea470: mov rax, qword ptr [rbp - 0x70]
    rax = v4360;

    // 0x1427ea4a2: add r9d, dword ptr [rbp - 0x90]
    r9 = t37;

    // 0x1427ea4a9: add r9d, r10d
    r9 = t38;

    // 0x1427ea4ac: add r9d, esi
    r9 = t38;

    // 0x1427ea4b9: and r15, rax
    r15 = t39;

    // 0x1427ea4bc: shl r9, 0x30
    r9 = t40;

    // 0x1427ea4c0: or r15, r9
    r15 = t41;

    // 0x1427ea4ca: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4745;

    // 0x1427ea4d9: sub r15, rcx
    r15 = t42;

    // 0x1427ea4dc: mov rdx, rcx
    rdx = v5582;

    // 0x1427ea4e9: add rcx, r15
    rcx = t43;

    // 0x1427ea4f9: mov r15, qword ptr [rbp - 0x130]
    r15 = v3901;

    // 0x1427ea500: imul rcx, r15
    rcx = v5602;

    // 0x1427ea504: add rsi, rcx
    rsi = t44;

    // 0x1427ea511: mov r13, qword ptr [rbp - 0x50]
    r13 = v3007;

    // 0x1427ea515: mov rdi, r13
    rdi = v5636;

    // 0x1427ea51f: mov rcx, rdi
    rcx = v5647;

    // 0x1427ea526: mov rax, rdi
    rax = v5647;

    // 0x1427ea53a: mov r9, r13
    r9 = v5636;

    // 0x1427ea544: mov rcx, r9
    rcx = v5687;

    // 0x1427ea54b: mov r10, r9
    r10 = v5687;

    // 0x1427ea56d: mov r8, r13
    r8 = v5636;

    // 0x1427ea577: mov rcx, r8
    rcx = v5749;

    // 0x1427ea57e: mov rdx, r8
    rdx = v5749;

    // 0x1427ea59c: mov r8, r13
    r8 = v5636;

    // 0x1427ea5a6: mov rcx, r8
    rcx = v5807;

    // 0x1427ea5ad: mov r9, r8
    r9 = v5807;

    // 0x1427ea604: mov r8, r13
    r8 = v5636;

    // 0x1427ea60e: mov rcx, r8
    rcx = v5927;

    // 0x1427ea615: mov r9, r8
    r9 = v5927;

    // 0x1427ea61f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3905;

    // 0x1427ea626: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3932;

    // 0x1427ea62d: mov r11, qword ptr [rbp - 0x18]
    r11 = v5017;

    // 0x1427ea658: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4430;

    // 0x1427ea65f: mov rax, qword ptr [rax + rdi]
    rax = v5960;

    // 0x1427ea66d: mov r11, rcx
    r11 = v6025;

    // 0x1427ea67a: mov r9, qword ptr [rbp - 0x88]
    r9 = v3085;

    // 0x1427ea681: mov r8, r9
    r8 = v6031;

    // 0x1427ea684: xor r8, rax
    r8 = v6029;

    // 0x1427ea68b: mov rcx, r8
    rcx = v6042;

    // 0x1427ea692: mov rdi, r8
    rdi = v6042;

    // 0x1427ea6a6: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4488;

    // 0x1427ea6ad: mov r10, qword ptr [rcx + r10]
    r10 = v5960;

    // 0x1427ea6b4: mov rbx, r11
    rbx = v6077;

    // 0x1427ea6cf: mov r8, r9
    r8 = v6031;

    // 0x1427ea6d2: mov r11, r9
    r11 = v6031;

    // 0x1427ea6d5: xor r8, rdx
    r8 = v6108;

    // 0x1427ea6dc: mov rcx, r8
    rcx = v6121;

    // 0x1427ea6e3: mov rax, r8
    rax = v6121;

    // 0x1427ea701: xor r9, r8
    r9 = v6168;

    // 0x1427ea708: mov rcx, r9
    rcx = v6177;

    // 0x1427ea70f: mov rdx, r9
    rdx = v6177;

    // 0x1427ea726: mov r14, rcx
    r14 = v6208;

    // 0x1427ea744: mov r8, r11
    r8 = v6112;

    // 0x1427ea747: xor r8, rdi
    r8 = v6246;

    // 0x1427ea74e: mov rcx, r8
    rcx = v6257;

    // 0x1427ea755: mov r9, r8
    r9 = v6257;

    // 0x1427ea76c: mov r11, rcx
    r11 = v6288;

    // 0x1427ea78d: mov rdi, rax
    rdi = v6328;

    // 0x1427ea79b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4360;

    // 0x1427ea7a1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2911;

    // 0x1427ea7b5: sub rdx, r12
    rdx = v6376;

    // 0x1427ea7b8: imul rdx, rax
    rdx = v6378;

    // 0x1427ea7bc: mov rax, r11
    rax = v6295;

    // 0x1427ea7d2: mov r11, rax
    r11 = v6417;

    // 0x1427ea7e3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3147;

    // 0x1427ea7e7: xor rdi, rax
    rdi = v6437;

    // 0x1427ea7ee: mov rcx, rdi
    rcx = v6448;

    // 0x1427ea7f5: mov r8, rdi
    r8 = v6448;

    // 0x1427ea811: add rdx, r12
    rdx = v6386;

    // 0x1427ea814: mov rcx, r8
    rcx = v6488;

    // 0x1427ea831: mov r9, r10
    r9 = v6075;

    // 0x1427ea83b: mov rcx, r9
    rcx = v6545;

    // 0x1427ea842: mov rdi, r9
    rdi = v6545;

    // 0x1427ea84c: imul r13, r11
    r13 = v6526;

    // 0x1427ea864: mov r9, r10
    r9 = v6075;

    // 0x1427ea86e: mov rcx, r9
    rcx = v6608;

    // 0x1427ea875: mov r8, r9
    r8 = v6608;

    // 0x1427ea893: mov r9, r10
    r9 = v6075;

    // 0x1427ea896: mov r11, r10
    r11 = v6075;

    // 0x1427ea8a0: mov rcx, r9
    rcx = v6668;

    // 0x1427ea8a7: mov r10, r9
    r10 = v6668;

    // 0x1427ea8e2: mov rdx, rbx
    rdx = v6352;

    // 0x1427ea8e5: mov r12, qword ptr [rbp - 0x20]
    r12 = v2879;

    // 0x1427ea900: imul r9, rcx
    r9 = v6770;

    // 0x1427ea904: mov rcx, rax
    rcx = v6699;

    // 0x1427ea917: mov r14, r11
    r14 = v6659;

    // 0x1427ea921: mov r10, r11
    r10 = v6659;

    // 0x1427ea92b: mov rcx, r10
    rcx = v6830;

    // 0x1427ea932: mov r11, r10
    r11 = v6830;

    // 0x1427ea946: mov rax, qword ptr [rbp - 0xb8]
    rax = v4675;

    // 0x1427ea979: mov rax, rsi
    rax = v6914;

    // 0x1427ea98a: mov r11, r14
    r11 = v6808;

    // 0x1427ea994: mov rcx, r11
    rcx = v6945;

    // 0x1427ea99b: mov rsi, r11
    rsi = v6945;

    // 0x1427ea9a2: shr rsi, cl
    rsi = v6960;

    // 0x1427ea9bf: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3124;

    // 0x1427ea9c3: mov r11, rbx
    r11 = v7010;

    // 0x1427ea9c6: xor r11, r10
    r11 = t45;

    // 0x1427ea9c9: imul r11, r10
    r11 = t46;

    // 0x1427ea9cd: mov rcx, r11
    rcx = v7021;

    // 0x1427ea9d0: shr rcx, 0x3c
    rcx = t47;

    // 0x1427ea9d4: mov r14, r11
    r14 = v7021;

    // 0x1427ea9d7: shr r14, 0x20
    r14 = t48;

    // 0x1427ea9db: shr r14, cl
    r14 = t49;

    // 0x1427ea9eb: xor r14, r11
    r14 = t50;

    // 0x1427ea9ee: imul r14, r10
    r14 = t51;

    // 0x1427ea9fc: mov r11, rbx
    r11 = v7010;

    // 0x1427ea9ff: xor r11, r10
    r11 = t52;

    // 0x1427eaa02: imul r11, r10
    r11 = t53;

    // 0x1427eaa06: mov rcx, r11
    rcx = v7082;

    // 0x1427eaa09: shr rcx, 0x3c
    rcx = t54;

    // 0x1427eaa0d: mov rsi, r11
    rsi = v7082;

    // 0x1427eaa10: shr rsi, 0x20
    rsi = t55;

    // 0x1427eaa14: shr rsi, cl
    rsi = t56;

    // 0x1427eaa17: xor rsi, r11
    rsi = t57;

    // 0x1427eaa1a: imul rsi, r10
    rsi = t58;

    // 0x1427eaa1e: xor rsi, r14
    rsi = t59;

    // 0x1427eaa2b: mov r11, rbx
    r11 = v7010;

    // 0x1427eaa2e: mov r12, rbx
    r12 = v7010;

    // 0x1427eaa31: xor r11, r10
    r11 = t60;

    // 0x1427eaa34: imul r11, r10
    r11 = t61;

    // 0x1427eaa38: mov rcx, r11
    rcx = v7142;

    // 0x1427eaa3b: shr rcx, 0x3c
    rcx = t62;

    // 0x1427eaa3f: mov rbx, r11
    rbx = v7142;

    // 0x1427eaa42: shr rbx, 0x20
    rbx = t63;

    // 0x1427eaa46: shr rbx, cl
    rbx = t64;

    // 0x1427eaa53: xor rcx, rsi
    rcx = t65;

    // 0x1427eaa56: xor rbx, r11
    rbx = t66;

    // 0x1427eaa59: imul rbx, r10
    rbx = t67;

    // 0x1427eaa5d: xor rbx, r14
    rbx = t68;

    // 0x1427eaa6a: xor r10, rbx
    r10 = t69;

    // 0x1427eaa71: mov rax, rdx
    rax = v6757;

    // 0x1427eaa7f: lea rdx, [r9 + r8]
    rdx = v6791;

    // 0x1427eaa9b: imul rsi, r11
    rsi = v7243;

    // 0x1427eaa9f: or r10, rcx
    r10 = t70;

    // 0x1427eaaa2: sete r10b
    r10 = t71;

    // 0x1427eaaa6: and r10b, r15b
    r10 = t72;

    // 0x1427eaab3: mov rax, r12
    rax = v7133;

    // 0x1427eaab6: mov r15, r12
    r15 = v7133;

    // 0x1427eaab9: xor r15, r11
    r15 = t73;

    // 0x1427eaabc: imul r15, r11
    r15 = t74;

    // 0x1427eaac0: mov rcx, r15
    rcx = v7297;

    // 0x1427eaac3: shr rcx, 0x3c
    rcx = t75;

    // 0x1427eaac7: mov r12, r15
    r12 = v7297;

    // 0x1427eaaca: shr r12, 0x20
    r12 = t76;

    // 0x1427eaace: shr r12, cl
    r12 = t77;

    // 0x1427eaad1: xor r12, r15
    r12 = t78;

    // 0x1427eaad4: imul r12, r11
    r12 = t79;

    // 0x1427eaad8: xor r12, r14
    r12 = t80;

    // 0x1427eaaeb: sete r11b
    r11 = t81;

    // 0x1427eaaef: mov r12, r11
    r12 = v7361;

    // 0x1427eaafc: mov r15, rax
    r15 = v7286;

    // 0x1427eaaff: xor r15, r11
    r15 = t82;

    // 0x1427eab02: imul r15, r11
    r15 = t83;

    // 0x1427eab06: mov rcx, r15
    rcx = v7376;

    // 0x1427eab09: shr rcx, 0x3c
    rcx = t84;

    // 0x1427eab0d: mov rax, r15
    rax = v7376;

    // 0x1427eab10: shr rax, 0x20
    rax = t85;

    // 0x1427eab14: shr rax, cl
    rax = t86;

    // 0x1427eab17: movzx ecx, r10b
    rcx = t87;

    // 0x1427eab1b: and r12d, ecx
    r12 = t88;

    // 0x1427eab1e: xor rax, r15
    rax = t89;

    // 0x1427eab21: imul rax, r11
    rax = t90;

    // 0x1427eab25: xor rax, r14
    rax = t91;

    // 0x1427eab2f: mov rcx, rax
    rcx = v7428;

    // 0x1427eab32: sub rcx, r13
    rcx = t92;

    // 0x1427eab35: sub rcx, r9
    rcx = t93;

    // 0x1427eab38: sub rcx, r8
    rcx = v7456;

    // 0x1427eab3b: sub rcx, rsi
    rcx = t94;

    // 0x1427eab48: add rax, rcx
    rax = t95;

    // 0x1427eab55: imul rax, r12
    rax = t96;

    // 0x1427eab59: mov r9, r12
    r9 = v7410;

    // 0x1427eab70: add rdx, rax
    rdx = t97;

    // 0x1427eab77: mov rax, qword ptr [rbp - 0xe8]
    rax = v3098;

    // 0x1427eab7e: mov r8, qword ptr [rbp - 0x58]
    r8 = v4295;

    // 0x1427eab82: sub r8, rax
    r8 = t98;

    // 0x1427eab85: imul r8, qword ptr [rbp - 0x18]
    r8 = v7556;

    // 0x1427eab8a: add r8, rax
    r8 = t99;

    // 0x1427eab97: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4360;

    // 0x1427eab9e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3059;

    // 0x1427eaba2: sub rdx, r8
    rdx = t100;

    // 0x1427eaba5: add rdx, rax
    rdx = t101;

    // 0x1427eaba8: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2981;

    // 0x1427eabaf: sub rsi, r8
    rsi = t102;

    // 0x1427eabb2: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7607;

    // 0x1427eabbd: mov r12, qword ptr [rbp - 0xa8]
    r12 = v6012;

    // 0x1427eabc4: mov rax, r12
    rax = v7634;

    // 0x1427eabca: mov r11, qword ptr [rbp - 0x48]
    r11 = v6914;

    // 0x1427eabce: mov rcx, r11
    rcx = v7645;

    // 0x1427eabd1: mov r10, qword ptr [rbp - 0x10]
    r10 = v6778;

    // 0x1427eabd5: or rcx, r10
    rcx = v7649;

    // 0x1427eabdc: sub rax, r8
    rax = t103;

    // 0x1427eabdf: sub rax, rsi
    rax = t104;

    // 0x1427eabe2: imul rax, rcx
    rax = v7677;

    // 0x1427eabe6: sub rdx, rsi
    rdx = t105;

    // 0x1427eabe9: sub rdx, rax
    rdx = t106;

    // 0x1427eabf6: add rcx, rdx
    rcx = t107;

    // 0x1427eabf9: add rsi, r8
    rsi = t108;

    // 0x1427eabfc: add rsi, rax
    rsi = t109;

    // 0x1427eabff: or r9, qword ptr [rbp - 0x20]
    r9 = t110;

    // 0x1427eac03: imul rcx, r9
    rcx = t111;

    // 0x1427eac07: add rsi, rcx
    rsi = t112;

    // 0x1427eac15: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2994;

    // 0x1427eac1c: mov r8, qword ptr [rbp - 0x50]
    r8 = v3007;

    // 0x1427eac20: sub rsi, r8
    rsi = t113;

    // 0x1427eac2f: mov dl, byte ptr [rbp - 0x68]
    rdx = t114;

    // 0x1427eac45: or rcx, r9
    rcx = v7731;

    // 0x1427eac4f: mov rax, rsi
    rax = v7772;

    // 0x1427eac52: imul rax, rcx
    rax = t115;

    // 0x1427eac56: mov rbx, rcx
    rbx = v7836;

    // 0x1427eac5d: add rax, r8
    rax = t116;

    // 0x1427eac71: mov r8, qword ptr [rbp - 0x60]
    r8 = v3147;

    // 0x1427eac75: mov rsi, r8
    rsi = v7894;

    // 0x1427eac78: xor rsi, rax
    rsi = v7892;

    // 0x1427eac7f: mov rcx, rsi
    rcx = v7905;

    // 0x1427eac86: mov rdx, rsi
    rdx = v7905;

    // 0x1427eac9d: xor r8, rsi
    r8 = v7941;

    // 0x1427eaca4: mov rcx, r8
    rcx = v7950;

    // 0x1427eacab: mov rdi, r8
    rdi = v7950;

    // 0x1427eacf6: add rcx, qword ptr [rbp - 0x120]
    rcx = t117;

    // 0x1427eacfd: add rcx, rdx
    rcx = t118;

    // 0x1427ead00: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6328;

    // 0x1427ead1a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3573;

    // 0x1427ead21: or rdi, qword ptr [rbp - 0xf0]
    rdi = v3309;

    // 0x1427ead2a: or rdi, qword ptr [rbp - 0xf8]
    rdi = v3360;

    // 0x1427ead37: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2941;

    // 0x1427ead3e: or rsi, r10
    rsi = v7649;

    // 0x1427ead41: or rsi, r9
    rsi = t119;

    // 0x1427ead44: or rsi, rdx
    rsi = v8106;

    // 0x1427ead47: or rsi, r11
    rsi = v8113;

    // 0x1427ead4a: imul rsi, rcx
    rsi = t120;

    // 0x1427ead5b: add rcx, rsi
    rcx = t121;

    // 0x1427ead6c: mov rax, qword ptr [rbp - 0x30]
    rax = v3033;

    // 0x1427ead70: imul r9, rax
    r9 = t122;

    // 0x1427ead7e: imul rsi, rax
    rsi = t123;

    // 0x1427ead85: or edx, r9d
    rdx = t124;

    // 0x1427ead88: lea ecx, [r12 + r9]
    rcx = t125;

    // 0x1427ead8c: mov eax, ecx
    rax = t125;

    // 0x1427ead8e: sub ecx, edx
    rcx = t126;

    // 0x1427ead90: imul rsi, rbx
    rsi = t127;

    // 0x1427ead94: add rsi, r9
    rsi = t128;

    // 0x1427eada0: mov r8d, r9d
    r8 = t129;

    // 0x1427eada3: and r8d, ebx
    r8 = t130;

    // 0x1427eada6: and eax, ebx
    rax = t131;

    // 0x1427eada8: and ecx, ebx
    rcx = t132;

    // 0x1427eadaa: mov rdx, r12
    rdx = v7634;

    // 0x1427eadb1: mov rdi, r9
    rdi = v8164;

    // 0x1427eadb4: shr rdi, 0x15
    rdi = t133;

    // 0x1427eadb8: mov esi, edi
    rsi = t134;

    // 0x1427eadba: and esi, ebx
    rsi = t135;

    // 0x1427eadbc: lea r10d, [rdx + rdi]
    r10 = t136;

    // 0x1427eadc0: or edi, edx
    rdi = t137;

    // 0x1427eadc8: seta r14b
    r14 = t138;

    // 0x1427eadd1: seta r11b
    r11 = t139;

    // 0x1427eadd9: add r10d, r14d
    r10 = t140;

    // 0x1427eaddc: mov r15d, r14d
    r15 = t141;

    // 0x1427eaddf: mov r8d, r10d
    r8 = t140;

    // 0x1427eade2: sub r10d, edi
    r10 = t142;

    // 0x1427eade5: sub r10d, r11d
    r10 = t143;

    // 0x1427eade8: mov r11d, r10d
    r11 = t143;

    // 0x1427eadeb: shl r10, 0x15
    r10 = t144;

    // 0x1427eadef: or rcx, r10
    rcx = t145;

    // 0x1427eadf2: and r8d, ebx
    r8 = t146;

    // 0x1427eadf5: and r11d, ebx
    r11 = t147;

    // 0x1427eadf8: mov r13, r12
    r13 = v7634;

    // 0x1427eadff: mov r10, r9
    r10 = v8164;

    // 0x1427eae02: shr r10, 0x2a
    r10 = t148;

    // 0x1427eae06: mov eax, r10d
    rax = t149;

    // 0x1427eae09: and eax, ebx
    rax = t150;

    // 0x1427eae11: lea eax, [r10 + r13]
    rax = t151;

    // 0x1427eae15: or r10d, r13d
    r10 = t152;

    // 0x1427eae1e: seta r14b
    r14 = t153;

    // 0x1427eae29: add edx, r15d
    rdx = t154;

    // 0x1427eae34: sete sil
    rsi = t155;

    // 0x1427eae38: mov edx, esi
    rdx = t156;

    // 0x1427eae3a: and edx, r15d
    rdx = t157;

    // 0x1427eae3d: or edx, r14d
    rdx = t158;

    // 0x1427eae46: seta r15b
    r15 = t159;

    // 0x1427eae4a: mov r11d, dword ptr [rbp - 0x30]
    r11 = t160;

    // 0x1427eae4e: add edi, r11d
    rdi = t161;

    // 0x1427eae51: neg edi
    rdi = t162;

    // 0x1427eae5c: sete r8b
    r8 = t163;

    // 0x1427eae6a: and rdi, rcx
    rdi = t164;

    // 0x1427eae6d: mov ecx, r8d
    rcx = t165;

    // 0x1427eae70: and ecx, r11d
    rcx = t166;

    // 0x1427eae73: or ecx, r15d
    rcx = t167;

    // 0x1427eae76: add eax, edx
    rax = t168;

    // 0x1427eae78: mov r11d, eax
    r11 = t168;

    // 0x1427eae7b: and r11d, ebx
    r11 = t169;

    // 0x1427eae7e: sub eax, r10d
    rax = t170;

    // 0x1427eae81: sub eax, ecx
    rax = t171;

    // 0x1427eae83: and ebx, eax
    rbx = t172;

    // 0x1427eae85: shl rax, 0x2a
    rax = t173;

    // 0x1427eae89: or rdi, rax
    rdi = t174;

    // 0x1427eae90: shr r9, 0x3f
    r9 = t175;

    // 0x1427eae94: mov eax, r9d
    rax = t176;

    // 0x1427eae97: xor al, r12b
    rax = t177;

    // 0x1427eae9a: or r9b, r12b
    r9 = t178;

    // 0x1427eae9d: xor r9b, al
    r9 = t179;

    // 0x1427eaea7: seta r12b
    r12 = t180;

    // 0x1427eaeab: and sil, byte ptr [rbp - 0xf0]
    rsi = t181;

    // 0x1427eaeb2: or r14b, sil
    r14 = t182;

    // 0x1427eaeb5: add edx, r13d
    rdx = t183;

    // 0x1427eaebe: sete al
    rax = t184;

    // 0x1427eaec1: and al, r14b
    rax = t185;

    // 0x1427eaec4: or al, r12b
    rax = t186;

    // 0x1427eaec7: xor al, r9b
    rax = t187;

    // 0x1427eaecd: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x1427eaed4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7533;

    // 0x1427eaedc: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7742;

    // 0x1427eaee8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7873;

    // 0x1427eaef4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8141;

    // 0x1427eaefd: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8202;

    // 0x1427eaf09: seta dl
    rdx = t188;

    // 0x1427eaf0c: and r8b, byte ptr [rbp - 0x30]
    r8 = t189;

    // 0x1427eaf10: or r15b, r8b
    r15 = t190;

    // 0x1427eaf13: add ecx, r10d
    rcx = t191;

    // 0x1427eaf16: neg ecx
    rcx = t192;

    // 0x1427eaf1e: sete cl
    rcx = t193;

    // 0x1427eaf21: and cl, r15b
    rcx = t194;

    // 0x1427eaf24: or cl, dl
    rcx = t195;

    // 0x1427eaf26: xor cl, al
    rcx = t196;

    // 0x1427eaf28: movzx eax, cl
    rax = t197;

    // 0x1427eaf2b: shl rax, 0x3f
    rax = t198;

    // 0x1427eaf2f: btr rdi, 0x3f
    rdi = t199;

    // 0x1427eaf34: or rdi, rax
    rdi = t200;

    // 0x1427eaf37: mov rax, qword ptr [rbp - 0x158]
    rax = v3072;

    // 0x1427eaf3e: sub rax, rdi
    rax = t201;

    // 0x1427eaf41: imul rax, qword ptr [rbp - 0x68]
    rax = t202;

    // 0x1427eaf46: add rax, rdi
    rax = t203;

    // 0x1427eaf5f: mov r14, qword ptr [rbp - 0x38]
    r14 = v7784;

    // 0x1427eaf63: or r14, qword ptr [rbp - 0x118]
    r14 = v2941;

    // 0x1427eaf77: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3085;

    // 0x1427eaf7e: add rsi, rdx
    rsi = v8965;

    // 0x1427eaf8b: mov rax, qword ptr [rbp - 0xc8]
    rax = v6077;

    // 0x1427eafae: add r11, r8
    r11 = v8997;

    // 0x1427eafb1: imul r11, qword ptr [rbp - 0x18]
    r11 = v8999;

    // 0x1427eafbc: mov r15, qword ptr [rbp - 0x28]
    r15 = v6417;

    // 0x1427eafc0: imul rdi, r15
    rdi = v9019;

    // 0x1427eafd4: mov r9, qword ptr [rbp - 0x10]
    r9 = v6778;

    // 0x1427eafd8: imul rbx, r9
    rbx = v9043;

    // 0x1427eafdc: or r9, r14
    r9 = v9051;

    // 0x1427eafdf: mov r10, r9
    r10 = v9057;

    // 0x1427eafe2: mov r13, qword ptr [rbp - 0x48]
    r13 = v6914;

    // 0x1427eafe6: or r10, r13
    r10 = v9064;

    // 0x1427eafec: imul r10, rsi
    r10 = v8975;

    // 0x1427eaff0: add rdx, qword ptr [rbp - 0xe0]
    rdx = t204;

    // 0x1427eaff7: sub rdx, r10
    rdx = t205;

    // 0x1427eb00a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7731;

    // 0x1427eb011: imul rdx, rsi
    rdx = t206;

    // 0x1427eb015: add rcx, rdx
    rcx = v9122;

    // 0x1427eb020: mov r10, qword ptr [rbp - 0x180]
    r10 = v3111;

    // 0x1427eb027: mov rcx, r10
    rcx = v9145;

    // 0x1427eb02a: mov dl, byte ptr [rbp - 1]
    rdx = t207;

    // 0x1427eb02d: mov cl, dl
    rcx = t208;

    // 0x1427eb039: imul rdx, r10
    rdx = t209;

    // 0x1427eb03d: sub r10, rcx
    r10 = t210;

    // 0x1427eb040: or r14, r15
    r14 = v9027;

    // 0x1427eb043: imul r14, r10
    r14 = v9159;

    // 0x1427eb047: sub rdx, rcx
    rdx = t211;

    // 0x1427eb04a: add rcx, r14
    rcx = t212;

    // 0x1427eb04d: sub rdx, r14
    rdx = t213;

    // 0x1427eb050: sub r10, r14
    r10 = t214;

    // 0x1427eb053: mov r14, qword ptr [rbp - 0x58]
    r14 = v7651;

    // 0x1427eb057: imul rdx, r14
    rdx = v9194;

    // 0x1427eb05b: add rcx, rdx
    rcx = t215;

    // 0x1427eb05e: sub r10, rdx
    r10 = t216;

    // 0x1427eb061: imul r10, rsi
    r10 = t217;

    // 0x1427eb065: add r10, rcx
    r10 = t218;

    // 0x1427eb070: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4010;

    // 0x1427eb077: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3124;

    // 0x1427eb07b: sub rdx, rcx
    rdx = v9257;

    // 0x1427eb07e: or r9, rsi
    r9 = t219;

    // 0x1427eb081: or r9, r13
    r9 = v9267;

    // 0x1427eb084: or r9, r15
    r9 = t220;

    // 0x1427eb087: imul r9, rdx
    r9 = t221;

    // 0x1427eb08b: add r9, rcx
    r9 = v9288;

    // 0x1427eb096: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2805;

    // 0x1427eb09d: mov r9, qword ptr [rbp - 0x168]
    r9 = v3402;

    // 0x1427eb0a4: add rcx, r9
    rcx = t222;

    // 0x1427eb0a7: imul rcx, qword ptr [rbp - 0x18]
    rcx = v9315;

    // 0x1427eb0ac: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3421;

    // 0x1427eb0b3: sub rdx, rcx
    rdx = t223;

    // 0x1427eb0b6: imul rdx, r15
    rdx = v9329;

    // 0x1427eb0ba: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6659;

    // 0x1427eb0c4: sub r10, rcx
    r10 = t224;

    // 0x1427eb0c7: sub r10, rdx
    r10 = t225;

    // 0x1427eb0ca: imul r10, r14
    r10 = v9359;

    // 0x1427eb0ce: add r9, qword ptr [rbp - 0x120]
    r9 = t226;

    // 0x1427eb0d5: sub r9, rcx
    r9 = t227;

    // 0x1427eb0d8: sub r9, rdx
    r9 = t228;

    // 0x1427eb0db: sub r9, r10
    r9 = t229;

    // 0x1427eb0de: imul r9, rsi
    r9 = t230;

    // 0x1427eb0e2: add rcx, qword ptr [rbp - 0x178]
    rcx = t231;

    // 0x1427eb0e9: add rcx, rdx
    rcx = t232;

    // 0x1427eb0ec: add rcx, r10
    rcx = t233;

    // 0x1427eb0ef: mov rdx, rcx
    rdx = v9423;

    // 0x1427eb0fc: add rcx, rdx
    rcx = t234;

    // 0x1427eb0ff: add rcx, r9
    rcx = t235;

    // 0x1427eb10a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5872;

    // 0x1427eb111: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6488;

    // 0x1427eb128: imul rcx, r15
    rcx = v9476;

    // 0x1427eb12c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7428;

    // 0x1427eb133: sub rdx, r9
    rdx = t236;

    // 0x1427eb136: sub rdx, rcx
    rdx = t237;

    // 0x1427eb139: mov r10, rdx
    r10 = v9498;

    // 0x1427eb146: add rdx, r10
    rdx = t238;

    // 0x1427eb160: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7410;

    // 0x1427eb167: imul rdx, r9
    rdx = t239;

    // 0x1427eb16b: add rcx, rdx
    rcx = t240;

    // 0x1427eb18a: sub r8, rcx
    r8 = v9569;

    // 0x1427eb19a: imul rdx, qword ptr [rbp - 0x20]
    rdx = v9601;

    // 0x1427eb1b6: imul r8, r9
    r8 = t241;

    // 0x1427eb1ba: add rax, qword ptr [rbp - 0x78]
    rax = v3059;

    // 0x1427eb1c7: add rax, rcx
    rax = v9667;

    // 0x1427eb1cd: add rax, r8
    rax = t242;

    // 0x1427eb1da: add rcx, rax
    rcx = t243;

    // 0x1427eb1dd: add rcx, qword ptr [rbp - 0x40]
    rcx = t244;

    // 0x1427eb1e8: pop rbp
    rbp = v2057;

    // 0x140464b2e: mov rsp, r12
    rsp = v8760;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8775;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8788;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8801;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8814;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8926;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9126;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9236;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9292;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9443;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140464b3e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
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
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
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

    // 0x140425ec9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f6d96b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f6d97c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427e9c3b: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427e9c4a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xa9;
    *(uint8_t*)0x7fff001fed0e = 0xc3;
    *(uint8_t*)0x7fff001fed0d = 0x72;
    *(uint8_t*)0x7fff001fed0c = 0x78;
    *(uint8_t*)0x7fff001fed0b = 0x2e;
    *(uint8_t*)0x7fff001fed0a = 0xee;
    *(uint8_t*)0x7fff001fed09 = 0x63;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x1427e9c95: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xa6ccedc351717875;

    // 0x1427e9ca8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xa6ccedc351717876;

    // 0x1427e9cb2: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2879;

    // 0x1427e9cc2: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xb9d3c26cb901fd64;

    // 0x1427e9cc9: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2911;

    // 0x1427e9cda: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xb9d3c26cb901fd63;

    // 0x1427e9ce1: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2941;

    // 0x1427e9cfa: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t329;
    *(uint8_t*)0x7fff001fed36 = t330;
    *(uint8_t*)0x7fff001fed35 = t331;
    *(uint8_t*)0x7fff001fed34 = t332;
    *(uint8_t*)0x7fff001fed33 = t333;
    *(uint8_t*)0x7fff001fed32 = t334;
    *(uint8_t*)0x7fff001fed31 = t335;
    *(uint64_t*)0x7fff001fed30 = v2981;

    // 0x1427e9d06: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t336;
    *(uint8_t*)0x7fff001fed2e = t337;
    *(uint8_t*)0x7fff001fed2d = t338;
    *(uint8_t*)0x7fff001fed2c = t339;
    *(uint8_t*)0x7fff001fed2b = t340;
    *(uint8_t*)0x7fff001fed2a = t341;
    *(uint8_t*)0x7fff001fed29 = t342;
    *(uint64_t*)0x7fff001fed28 = v2994;

    // 0x1427e9d12: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3007;

    // 0x1427e9d1b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t343;
    *(uint8_t*)0x7fff001fed16 = t344;
    *(uint8_t*)0x7fff001fed15 = t345;
    *(uint8_t*)0x7fff001fed14 = t346;
    *(uint8_t*)0x7fff001fed13 = t347;
    *(uint8_t*)0x7fff001fed12 = t348;
    *(uint8_t*)0x7fff001fed11 = t349;
    *(uint64_t*)0x7fff001fed10 = v3020;

    // 0x1427e9d2a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t350;
    *(uint8_t*)0x7fff001fee06 = t351;
    *(uint8_t*)0x7fff001fee05 = t352;
    *(uint8_t*)0x7fff001fee04 = t353;
    *(uint8_t*)0x7fff001fee03 = t354;
    *(uint8_t*)0x7fff001fee02 = t355;
    *(uint8_t*)0x7fff001fee01 = t356;
    *(uint64_t*)0x7fff001fee00 = v3033;

    // 0x1427e9d36: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3046;

    // 0x1427e9d42: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3059;

    // 0x1427e9d4e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t357;
    *(uint8_t*)0x7fff001fecde = t358;
    *(uint8_t*)0x7fff001fecdd = t359;
    *(uint8_t*)0x7fff001fecdc = t360;
    *(uint8_t*)0x7fff001fecdb = t361;
    *(uint8_t*)0x7fff001fecda = t362;
    *(uint8_t*)0x7fff001fecd9 = t363;
    *(uint64_t*)0x7fff001fecd8 = v3072;

    // 0x1427e9d5d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3085;

    // 0x1427e9d6c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t364;
    *(uint8_t*)0x7fff001fed4e = t365;
    *(uint8_t*)0x7fff001fed4d = t366;
    *(uint8_t*)0x7fff001fed4c = t367;
    *(uint8_t*)0x7fff001fed4b = t368;
    *(uint8_t*)0x7fff001fed4a = t369;
    *(uint8_t*)0x7fff001fed49 = t370;
    *(uint64_t*)0x7fff001fed48 = v3098;

    // 0x1427e9d7b: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t371;
    *(uint8_t*)0x7fff001fecb6 = t372;
    *(uint8_t*)0x7fff001fecb5 = t373;
    *(uint8_t*)0x7fff001fecb4 = t374;
    *(uint8_t*)0x7fff001fecb3 = t375;
    *(uint8_t*)0x7fff001fecb2 = t376;
    *(uint8_t*)0x7fff001fecb1 = t377;
    *(uint64_t*)0x7fff001fecb0 = v3111;

    // 0x1427e9d8a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t378;
    *(uint8_t*)0x7fff001fedb6 = t379;
    *(uint8_t*)0x7fff001fedb5 = t380;
    *(uint8_t*)0x7fff001fedb4 = t381;
    *(uint8_t*)0x7fff001fedb3 = t382;
    *(uint8_t*)0x7fff001fedb2 = t383;
    *(uint8_t*)0x7fff001fedb1 = t384;
    *(uint64_t*)0x7fff001fedb0 = v3124;

    // 0x1427e9e12: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3147;

    // 0x1427e9e3e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3309;

    // 0x1427e9e4f: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3243;

    // 0x1427e9e63: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3360;

    // 0x1427e9e77: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x5;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0x59;
    *(uint8_t*)0x7fff001fecbc = 0xd4;
    *(uint8_t*)0x7fff001fecbb = 0x5f;
    *(uint8_t*)0x7fff001fecba = 0x6;
    *(uint8_t*)0x7fff001fecb9 = 0x51;
    *(uint64_t*)0x7fff001fecb8 = v3382;

    // 0x1427e9e8b: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xb2;
    *(uint8_t*)0x7fff001fecce = 0xb4;
    *(uint8_t*)0x7fff001feccd = 0xb8;
    *(uint8_t*)0x7fff001feccc = 0xe;
    *(uint8_t*)0x7fff001feccb = 0x86;
    *(uint8_t*)0x7fff001fecca = 0x35;
    *(uint8_t*)0x7fff001fecc9 = 0x95;
    *(uint64_t*)0x7fff001fecc8 = v3402;

    // 0x1427e9e95: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t385;
    *(uint8_t*)0x7fff001fecc6 = t386;
    *(uint8_t*)0x7fff001fecc5 = t387;
    *(uint8_t*)0x7fff001fecc4 = t388;
    *(uint8_t*)0x7fff001fecc3 = t389;
    *(uint8_t*)0x7fff001fecc2 = t390;
    *(uint8_t*)0x7fff001fecc1 = t391;
    *(uint64_t*)0x7fff001fecc0 = v3421;

    // 0x1427e9eb6: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1427e9ecb: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t392;
    *(uint8_t*)0x7fff001fecd6 = t393;
    *(uint8_t*)0x7fff001fecd5 = t394;
    *(uint8_t*)0x7fff001fecd4 = t395;
    *(uint8_t*)0x7fff001fecd3 = t396;
    *(uint8_t*)0x7fff001fecd2 = t397;
    *(uint8_t*)0x7fff001fecd1 = t398;
    *(uint64_t*)0x7fff001fecd0 = v2805;

    // 0x1427e9f1c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3573;

    // 0x1427e9f54: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1427e9f7c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3614;

    // 0x1427ea025: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6aaa32e1fb33d98c;

    // 0x1427ea036: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3905;

    // 0x1427ea044: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3932;

    // 0x1427ea08a: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea092: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea0be: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4010;

    // 0x1427ea0d4: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea0e2: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea0ec: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea0f6: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea128: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4295;

    // 0x1427ea149: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4332;

    // 0x1427ea184: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3901;

    // 0x1427ea19b: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4430;

    // 0x1427ea1c9: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4488;

    // 0x1427ea271: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4675;

    // 0x1427ea292: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xfd;
    *(uint8_t*)0x7fff001fedc6 = 0x2;
    *(uint8_t*)0x7fff001fedc5 = 0x85;
    *(uint8_t*)0x7fff001fedc4 = 0x19;
    *(uint8_t*)0x7fff001fedc3 = 0xbf;
    *(uint8_t*)0x7fff001fedc2 = 0xa4;
    *(uint8_t*)0x7fff001fedc1 = 0xc;
    *(uint64_t*)0x7fff001fedc0 = v4360;

    // 0x1427ea2ad: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4745;

    // 0x1427ea2f4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t399;
    *(uint8_t*)0x7fff001fed9e = t400;
    *(uint8_t*)0x7fff001fed9d = t401;
    *(uint8_t*)0x7fff001fed9c = t402;
    *(uint8_t*)0x7fff001fed9b = t403;
    *(uint8_t*)0x7fff001fed9a = t404;
    *(uint8_t*)0x7fff001fed99 = t405;
    *(uint64_t*)0x7fff001fed98 = v4822;

    // 0x1427ea302: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v4808;

    // 0x1427ea30c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t406;
    *(uint8_t*)0x7fff001fed96 = t407;
    *(uint8_t*)0x7fff001fed95 = t408;
    *(uint8_t*)0x7fff001fed94 = t409;
    *(uint8_t*)0x7fff001fed93 = t410;
    *(uint8_t*)0x7fff001fed92 = t411;
    *(uint8_t*)0x7fff001fed91 = t412;
    *(uint64_t*)0x7fff001fed90 = v4797;

    // 0x1427ea31a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4878;

    // 0x1427ea34c: lea r15d, [rcx + rax]
    *(bytes<0>*)<sym> = t413;

    // 0x1427ea388: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5017;

    // 0x1427ea390: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5036;

    // 0x1427ea397: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5051;

    // 0x1427ea3a2: and r11d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x1427ea3a5: and r15d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x1427ea3bb: cmp ebx, r11d
    *(bytes<0>*)<sym> = t415;

    // 0x1427ea3c3: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea3c9: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t416;

    // 0x1427ea3cd: add edx, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x1427ea3d2: and r11d, esi
    *(bytes<0>*)<sym> = t418;

    // 0x1427ea3da: and esi, edx
    *(bytes<0>*)<sym> = t419;

    // 0x1427ea3e7: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t420;
    *(uint8_t*)0x7fff001feda6 = t421;
    *(uint8_t*)0x7fff001feda5 = t422;
    *(uint8_t*)0x7fff001feda4 = t423;
    *(uint8_t*)0x7fff001feda3 = t424;
    *(uint8_t*)0x7fff001feda2 = t425;
    *(uint8_t*)0x7fff001feda1 = t426;
    *(uint64_t*)0x7fff001feda0 = v5208;

    // 0x1427ea3f0: cmp r10d, r11d
    *(bytes<0>*)<sym> = t427;

    // 0x1427ea3f6: add eax, ecx
    *(bytes<0>*)<sym> = t428;

    // 0x1427ea3fb: test eax, 0xffffff
    *(bytes<0>*)<sym> = t429;

    // 0x1427ea404: and r10d, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x1427ea407: or r10d, edx
    *(bytes<0>*)<sym> = t431;

    // 0x1427ea442: cmp qword ptr [rbp - 0xd8], rdx
    *(bytes<0>*)<sym> = v4878;

    // 0x1427ea458: cmp r14, rdx
    *(bytes<0>*)<sym> = v4977;

    // 0x1427ea480: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea48e: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ea4a2: add r9d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t432;

    // 0x1427ea4a9: add r9d, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x1427ea4c3: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t434;
    *(uint8_t*)0x7fff001fed56 = t435;
    *(uint8_t*)0x7fff001fed55 = t436;
    *(uint8_t*)0x7fff001fed54 = t437;
    *(uint8_t*)0x7fff001fed53 = t438;
    *(uint8_t*)0x7fff001fed52 = t439;
    *(uint8_t*)0x7fff001fed51 = t440;
    *(uint64_t*)0x7fff001fed50 = v5554;

    // 0x1427ea5de: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x4;
    *(uint8_t*)0x7fff001fed5e = 0xbe;
    *(uint8_t*)0x7fff001fed5d = 0x5d;
    *(uint8_t*)0x7fff001fed5c = 0x1b;
    *(uint8_t*)0x7fff001fed5b = 0xee;
    *(uint8_t*)0x7fff001fed5a = 0x5b;
    *(uint8_t*)0x7fff001fed59 = 0xe4;
    *(uint64_t*)0x7fff001fed58 = v5872;

    // 0x1427ea631: mov qword ptr [r10 + rcx], r11
    *(uint8_t*)0x7fff001fed27 = 0x81;
    *(uint8_t*)0x7fff001fed26 = 0xe1;
    *(uint8_t*)0x7fff001fed25 = 0x16;
    *(uint8_t*)0x7fff001fed24 = 0x7b;
    *(uint8_t*)0x7fff001fed23 = 0x81;
    *(uint8_t*)0x7fff001fed22 = 0x11;
    *(uint8_t*)0x7fff001fed21 = 0x8d;
    *(uint64_t*)0x7fff001fed20 = v5960;

    // 0x1427ea64b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x204bcc5d2e72f673;

    // 0x1427ea663: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x81;
    *(uint8_t*)0x7fff001fed8e = 0xe1;
    *(uint8_t*)0x7fff001fed8d = 0x16;
    *(uint8_t*)0x7fff001fed8c = 0x7b;
    *(uint8_t*)0x7fff001fed8b = 0x81;
    *(uint8_t*)0x7fff001fed8a = 0x11;
    *(uint8_t*)0x7fff001fed89 = 0x8d;
    *(uint64_t*)0x7fff001fed88 = v6012;

    // 0x1427ea6b7: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6077;

    // 0x1427ea729: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x9;
    *(uint8_t*)0x7fff001fed9e = 0x96;
    *(uint8_t*)0x7fff001fed9d = 0x23;
    *(uint8_t*)0x7fff001fed9c = 0xd6;
    *(uint8_t*)0x7fff001fed9b = 0x2c;
    *(uint8_t*)0x7fff001fed9a = 0xec;
    *(uint8_t*)0x7fff001fed99 = 0xbe;
    *(uint64_t*)0x7fff001fed98 = v6208;

    // 0x1427ea76f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x4e;
    *(uint8_t*)0x7fff001fed96 = 0xec;
    *(uint8_t*)0x7fff001fed95 = 0xb9;
    *(uint8_t*)0x7fff001fed94 = 0xf5;
    *(uint8_t*)0x7fff001fed93 = 0xd7;
    *(uint8_t*)0x7fff001fed92 = 0xc6;
    *(uint8_t*)0x7fff001fed91 = 0xdc;
    *(uint64_t*)0x7fff001fed90 = v6288;

    // 0x1427ea790: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x3c;
    *(uint8_t*)0x7fff001feda6 = 0x68;
    *(uint8_t*)0x7fff001feda5 = 0x95;
    *(uint8_t*)0x7fff001feda4 = 0x5d;
    *(uint8_t*)0x7fff001feda3 = 0x3f;
    *(uint8_t*)0x7fff001feda2 = 0x83;
    *(uint8_t*)0x7fff001feda1 = 0x4a;
    *(uint64_t*)0x7fff001feda0 = v6328;

    // 0x1427ea7a7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6358;

    // 0x1427ea7d5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6417;

    // 0x1427ea80a: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xf9;
    *(uint8_t*)0x7fff001fed66 = 0xf8;
    *(uint8_t*)0x7fff001fed65 = 0xea;
    *(uint8_t*)0x7fff001fed64 = 0x23;
    *(uint8_t*)0x7fff001fed63 = 0xb5;
    *(uint8_t*)0x7fff001fed62 = 0xc7;
    *(uint8_t*)0x7fff001fed61 = 0x90;
    *(uint64_t*)0x7fff001fed60 = v6488;

    // 0x1427ea8be: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xec;
    *(uint8_t*)0x7fff001fecfe = 0x57;
    *(uint8_t*)0x7fff001fecfd = 0xb0;
    *(uint8_t*)0x7fff001fecfc = 0x50;
    *(uint8_t*)0x7fff001fecfb = 0x57;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x9;
    *(uint64_t*)0x7fff001fecf8 = v6699;

    // 0x1427ea8dc: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6737;

    // 0x1427ea8fc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6778;

    // 0x1427ea91a: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x81;
    *(uint8_t*)0x7fff001fed76 = 0xe1;
    *(uint8_t*)0x7fff001fed75 = 0x16;
    *(uint8_t*)0x7fff001fed74 = 0x7b;
    *(uint8_t*)0x7fff001fed73 = 0x81;
    *(uint8_t*)0x7fff001fed72 = 0x11;
    *(uint8_t*)0x7fff001fed71 = 0x8d;
    *(uint64_t*)0x7fff001fed70 = v6659;

    // 0x1427ea94d: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = t441;
    *(uint8_t*)0x7fff001ff00e = t442;
    *(uint8_t*)0x7fff001ff00d = t443;
    *(uint8_t*)0x7fff001ff00c = t444;
    *(uint8_t*)0x7fff001ff00b = t445;
    *(uint8_t*)0x7fff001ff00a = t446;
    *(uint8_t*)0x7fff001ff009 = t447;
    *(uint64_t*)0x7fff001ff008 = v5626;

    // 0x1427ea97c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6914;

    // 0x1427eaa97: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7251;

    // 0x1427eaae8: cmp r12, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x1427eab17: movzx ecx, r10b
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x1427eab1b: and r12d, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x1427eab28: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t452;
    *(uint8_t*)0x7fff001fed7e = t453;
    *(uint8_t*)0x7fff001fed7d = t454;
    *(uint8_t*)0x7fff001fed7c = t455;
    *(uint8_t*)0x7fff001fed7b = t456;
    *(uint8_t*)0x7fff001fed7a = t457;
    *(uint8_t*)0x7fff001fed79 = t458;
    *(uint64_t*)0x7fff001fed78 = v7428;

    // 0x1427eab5c: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t459;
    *(uint8_t*)0x7fff001fed86 = t460;
    *(uint8_t*)0x7fff001fed85 = t461;
    *(uint8_t*)0x7fff001fed84 = t462;
    *(uint8_t*)0x7fff001fed83 = t463;
    *(uint8_t*)0x7fff001fed82 = t464;
    *(uint8_t*)0x7fff001fed81 = t465;
    *(uint64_t*)0x7fff001fed80 = v7410;

    // 0x1427eab73: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t466;
    *(uint8_t*)0x7fff001fedf6 = t467;
    *(uint8_t*)0x7fff001fedf5 = t468;
    *(uint8_t*)0x7fff001fedf4 = t469;
    *(uint8_t*)0x7fff001fedf3 = t470;
    *(uint8_t*)0x7fff001fedf2 = t471;
    *(uint8_t*)0x7fff001fedf1 = t472;
    *(uint64_t*)0x7fff001fedf0 = v7533;

    // 0x1427eabd8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7651;

    // 0x1427eac0a: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t473;
    *(uint8_t*)0x7fff001fed36 = t474;
    *(uint8_t*)0x7fff001fed35 = t475;
    *(uint8_t*)0x7fff001fed34 = t476;
    *(uint8_t*)0x7fff001fed33 = t477;
    *(uint8_t*)0x7fff001fed32 = t478;
    *(uint8_t*)0x7fff001fed31 = t479;
    *(uint64_t*)0x7fff001fed30 = v7742;

    // 0x1427eac2b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7784;

    // 0x1427eac48: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t480;
    *(uint8_t*)0x7fff001fed4e = t481;
    *(uint8_t*)0x7fff001fed4d = t482;
    *(uint8_t*)0x7fff001fed4c = t483;
    *(uint8_t*)0x7fff001fed4b = t484;
    *(uint8_t*)0x7fff001fed4a = t485;
    *(uint8_t*)0x7fff001fed49 = t486;
    *(uint64_t*)0x7fff001fed48 = v7731;

    // 0x1427eac59: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t487;
    *(uint8_t*)0x7fff001fedce = t488;
    *(uint8_t*)0x7fff001fedcd = t489;
    *(uint8_t*)0x7fff001fedcc = t490;
    *(uint8_t*)0x7fff001fedcb = t491;
    *(uint8_t*)0x7fff001fedca = t492;
    *(uint8_t*)0x7fff001fedc9 = t493;
    *(uint64_t*)0x7fff001fedc8 = v7836;

    // 0x1427eac60: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t494;
    *(uint8_t*)0x7fff001fed2e = t495;
    *(uint8_t*)0x7fff001fed2d = t496;
    *(uint8_t*)0x7fff001fed2c = t497;
    *(uint8_t*)0x7fff001fed2b = t498;
    *(uint8_t*)0x7fff001fed2a = t499;
    *(uint8_t*)0x7fff001fed29 = t500;
    *(uint64_t*)0x7fff001fed28 = v7873;

    // 0x1427ead5e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t501;
    *(uint8_t*)0x7fff001fedd6 = t502;
    *(uint8_t*)0x7fff001fedd5 = t503;
    *(uint8_t*)0x7fff001fedd4 = t504;
    *(uint8_t*)0x7fff001fedd3 = t505;
    *(uint8_t*)0x7fff001fedd2 = t506;
    *(uint8_t*)0x7fff001fedd1 = t507;
    *(uint64_t*)0x7fff001fedd0 = v8141;

    // 0x1427ead85: or edx, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x1427ead88: lea ecx, [r12 + r9]
    *(bytes<0>*)<sym> = t509;

    // 0x1427ead8e: sub ecx, edx
    *(bytes<0>*)<sym> = t510;

    // 0x1427ead97: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t511;
    *(uint8_t*)0x7fff001fede6 = t512;
    *(uint8_t*)0x7fff001fede5 = t513;
    *(uint8_t*)0x7fff001fede4 = t514;
    *(uint8_t*)0x7fff001fede3 = t515;
    *(uint8_t*)0x7fff001fede2 = t516;
    *(uint8_t*)0x7fff001fede1 = t517;
    *(uint64_t*)0x7fff001fede0 = v8202;

    // 0x1427eada0: mov r8d, r9d
    *(bytes<0>*)<sym> = t518;

    // 0x1427eada3: and r8d, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1427eada6: and eax, ebx
    *(bytes<0>*)<sym> = t520;

    // 0x1427eada8: and ecx, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x1427eadb8: mov esi, edi
    *(bytes<0>*)<sym> = t522;

    // 0x1427eadba: and esi, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x1427eadbc: lea r10d, [rdx + rdi]
    *(bytes<0>*)<sym> = t524;

    // 0x1427eadc0: or edi, edx
    *(bytes<0>*)<sym> = t525;

    // 0x1427eadc5: cmp r8d, eax
    *(bytes<0>*)<sym> = t526;

    // 0x1427eadcf: cmp ecx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x1427eadd5: mov dword ptr [rbp - 0x30], r11d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t528;

    // 0x1427eadd9: add r10d, r14d
    *(bytes<0>*)<sym> = t529;

    // 0x1427eaddc: mov r15d, r14d
    *(bytes<0>*)<sym> = t530;

    // 0x1427eade2: sub r10d, edi
    *(bytes<0>*)<sym> = t531;

    // 0x1427eade5: sub r10d, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x1427eadf2: and r8d, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x1427eadf5: and r11d, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x1427eae06: mov eax, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x1427eae09: and eax, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x1427eae0b: mov dword ptr [rbp - 0xf8], eax
    *(uint8_t*)0x7fff001fed3b = t537;
    *(uint8_t*)0x7fff001fed3a = t538;
    *(uint8_t*)0x7fff001fed39 = t539;
    *(uint32_t*)0x7fff001fed38 = v8416;

    // 0x1427eae11: lea eax, [r10 + r13]
    *(bytes<0>*)<sym> = t540;

    // 0x1427eae15: or r10d, r13d
    *(bytes<0>*)<sym> = t541;

    // 0x1427eae1b: cmp esi, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x1427eae22: mov dword ptr [rbp - 0xf0], r15d
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = v8340;

    // 0x1427eae29: add edx, r15d
    *(bytes<0>*)<sym> = t543;

    // 0x1427eae2e: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t544;

    // 0x1427eae38: mov edx, esi
    *(bytes<0>*)<sym> = t545;

    // 0x1427eae3a: and edx, r15d
    *(bytes<0>*)<sym> = t546;

    // 0x1427eae3d: or edx, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x1427eae43: cmp r11d, r8d
    *(bytes<0>*)<sym> = t548;

    // 0x1427eae4a: mov r11d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t528;

    // 0x1427eae4e: add edi, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x1427eae51: neg edi
    *(bytes<0>*)<sym> = t550;

    // 0x1427eae56: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t551;

    // 0x1427eae6d: mov ecx, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x1427eae70: and ecx, r11d
    *(bytes<0>*)<sym> = t553;

    // 0x1427eae73: or ecx, r15d
    *(bytes<0>*)<sym> = t554;

    // 0x1427eae76: add eax, edx
    *(bytes<0>*)<sym> = t555;

    // 0x1427eae7b: and r11d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x1427eae7e: sub eax, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x1427eae81: sub eax, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x1427eae83: and ebx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x1427eae94: mov eax, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x1427eaea0: cmp dword ptr [rbp - 0xf8], r11d
    *(bytes<0>*)<sym> = t561;

    // 0x1427eaeb5: add edx, r13d
    *(bytes<0>*)<sym> = t562;

    // 0x1427eaeb8: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t563;

    // 0x1427eaeca: cmp ebx, r11d
    *(bytes<0>*)<sym> = t564;

    // 0x1427eaed8: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t565;
    *(uint8_t*)0x7fff001fee46 = t566;
    *(uint8_t*)0x7fff001fee45 = t567;
    *(uint8_t*)0x7fff001fee44 = t568;
    *(uint8_t*)0x7fff001fee43 = t569;
    *(uint8_t*)0x7fff001fee42 = t570;
    *(uint8_t*)0x7fff001fee41 = t571;
    *(uint64_t*)0x7fff001fee40 = v8762;

    // 0x1427eaee3: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t572;
    *(uint8_t*)0x7fff001fee4e = t573;
    *(uint8_t*)0x7fff001fee4d = t574;
    *(uint8_t*)0x7fff001fee4c = t575;
    *(uint8_t*)0x7fff001fee4b = t576;
    *(uint8_t*)0x7fff001fee4a = t577;
    *(uint8_t*)0x7fff001fee49 = t578;
    *(uint64_t*)0x7fff001fee48 = v8775;

    // 0x1427eaeef: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t579;
    *(uint8_t*)0x7fff001fee76 = t580;
    *(uint8_t*)0x7fff001fee75 = t581;
    *(uint8_t*)0x7fff001fee74 = t582;
    *(uint8_t*)0x7fff001fee73 = t583;
    *(uint8_t*)0x7fff001fee72 = t584;
    *(uint8_t*)0x7fff001fee71 = t585;
    *(uint64_t*)0x7fff001fee70 = v8788;

    // 0x1427eaef8: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t586;
    *(uint8_t*)0x7fff001fee96 = t587;
    *(uint8_t*)0x7fff001fee95 = t588;
    *(uint8_t*)0x7fff001fee94 = t589;
    *(uint8_t*)0x7fff001fee93 = t590;
    *(uint8_t*)0x7fff001fee92 = t591;
    *(uint8_t*)0x7fff001fee91 = t592;
    *(uint64_t*)0x7fff001fee90 = v8801;

    // 0x1427eaf01: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t593;
    *(uint8_t*)0x7fff001feece = t594;
    *(uint8_t*)0x7fff001feecd = t595;
    *(uint8_t*)0x7fff001feecc = t596;
    *(uint8_t*)0x7fff001feecb = t597;
    *(uint8_t*)0x7fff001feeca = t598;
    *(uint8_t*)0x7fff001feec9 = t599;
    *(uint64_t*)0x7fff001feec8 = v8814;

    // 0x1427eaf13: add ecx, r10d
    *(bytes<0>*)<sym> = t600;

    // 0x1427eaf16: neg ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1427eaf18: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t602;

    // 0x1427eaf28: movzx eax, cl
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x1427eaf49: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t605;
    *(uint8_t*)0x7fff001fef2e = t606;
    *(uint8_t*)0x7fff001fef2d = t607;
    *(uint8_t*)0x7fff001fef2c = t608;
    *(uint8_t*)0x7fff001fef2b = t609;
    *(uint8_t*)0x7fff001fef2a = t610;
    *(uint8_t*)0x7fff001fef29 = t611;
    *(uint64_t*)0x7fff001fef28 = v8926;

    // 0x1427eb018: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t612;
    *(uint8_t*)0x7fff001fef36 = t613;
    *(uint8_t*)0x7fff001fef35 = t614;
    *(uint8_t*)0x7fff001fef34 = t615;
    *(uint8_t*)0x7fff001fef33 = t616;
    *(uint8_t*)0x7fff001fef32 = t617;
    *(uint8_t*)0x7fff001fef31 = t618;
    *(uint64_t*)0x7fff001fef30 = v9126;

    // 0x1427eb068: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t619;
    *(uint8_t*)0x7fff001fef66 = t620;
    *(uint8_t*)0x7fff001fef65 = t621;
    *(uint8_t*)0x7fff001fef64 = t622;
    *(uint8_t*)0x7fff001fef63 = t623;
    *(uint8_t*)0x7fff001fef62 = t624;
    *(uint8_t*)0x7fff001fef61 = t625;
    *(uint64_t*)0x7fff001fef60 = v9236;

    // 0x1427eb08e: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t626;
    *(uint8_t*)0x7fff001fef9e = t627;
    *(uint8_t*)0x7fff001fef9d = t628;
    *(uint8_t*)0x7fff001fef9c = t629;
    *(uint8_t*)0x7fff001fef9b = t630;
    *(uint8_t*)0x7fff001fef9a = t631;
    *(uint8_t*)0x7fff001fef99 = t632;
    *(uint64_t*)0x7fff001fef98 = v9292;

    // 0x1427eb102: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t633;
    *(uint8_t*)0x7fff001fefb6 = t634;
    *(uint8_t*)0x7fff001fefb5 = t635;
    *(uint8_t*)0x7fff001fefb4 = t636;
    *(uint8_t*)0x7fff001fefb3 = t637;
    *(uint8_t*)0x7fff001fefb2 = t638;
    *(uint8_t*)0x7fff001fefb1 = t639;
    *(uint64_t*)0x7fff001fefb0 = v9443;

    // 0x1427eb16e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v9550;

    // 0x140464b31: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x140464b36;

    // 0x140464b3e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x140464b42;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;
```
