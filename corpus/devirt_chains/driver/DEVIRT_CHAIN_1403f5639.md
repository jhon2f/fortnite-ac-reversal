# Devirtualized pseudocode — chain driver_1403f5639

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f5639` |
| seed | `0xe4947484e6331710` |
| insns_emulated | `3825` |
| expected_insns | `1178` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9a11ff36f999ae29` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1148 |
| raw mem_writes | 6470 |
| stmts after lifting | 2632 |
| constant-only writes before fold | 1634 |
| constant-only writes after fold  | 1634 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 852 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff2f0
   rcx = 0x37e1831aeefc181b
   rdx = 0xdb1d61ed198bc933
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x9a11ff36f999ae2b
```

## CSE common sub-expressions

```
    t1 = (v3100 + v3188)
    t2 = (v3102 + v3248)
    t3 = (v3847 - v3022)
    t4 = (v3849 + v3829)
    t5 = (v3865 + v3857)
    t6 = (v3901 - v3022)
    t7 = (v3881 + v3903)
    t8 = (v3911 - v3875)
    t9 = (v3927 + v3919)
   t10 = (v3939 + v3903)
   t11 = (v3022 + v3875)
   t12 = (v3946 - v3875)
   t13 = (v3954 + v3970)
   t14 = (v3962 - v3970)
   t15 = (v3990 + v3982)
   t16 = (v6247 - v6249)
   t17 = (v6354 - v6263)
   t18 = (v6366 + v6263)
   t19 = (v6350 - v6370)
   t20 = (v6483 - v6263)
   t21 = (v6485 + v6495)
   t22 = (v6513 - v6366)
   t23 = (v6474 - v6370)
   t24 = (v6531 - v6370)
   t25 = (v6565 - v6553)
   t26 = (v6587 - v6553)
   t27 = (v6603 + v6611)
   t28 = (v6629 - v6370)
   t29 = (v6641 - v6553)
   t30 = (v6657 - v6623)
   t31 = (v6673 + v6665)
   t32 = (v6685 + v6553)
   t33 = (v6701 + v6623)
   t34 = (v6744 - v6742)
   t35 = (v6782 - v6778)
   t36 = (v6746 - v6796)
   t37 = -(v6778)
   t38 = (v6778 + v6792)
   t39 = (v6814 - v6792)
   t40 = (v6828 - v6792)
   t41 = (v6836 + v6869)
   t42 = (v6844 - v6869)
   t43 = (v6852 - v6869)
   t44 = (v6886 + v6910)
   t45 = (v6902 - v6910)
   t46 = (v7092 * v7088)
   t47 = (v7098 * v7088)
   t48 = (v7106 - v7086)
   t49 = (v7112 + v6495)
   t50 = (v7120 + v7128)
   t51 = (v7094 + v7086)
   t52 = (v7130 + v7100)
   t53 = (v7100 - v7086)
   t54 = (v7154 + v7108)
   t55 = (v7138 + v7170)
   t56 = (v7162 - v7170)
   t57 = (v7190 + v7182)
   t58 = zext<?>(v7218)
   t59 = zext<?>(v7226)
   t60 = zext<?>(v7231)
   t61 = zext<?>(v7242)
   t62 = zext<?>(v7245)
   t63 = zext<?>(v7253)
   t64 = zext<?>(v7261)
   t65 = (v7269 >> 0x1e)
   t66 = zext<?>(v7280)
   t67 = zext<?>(v7283)
   t68 = zext<?>(v7302)
   t69 = zext<?>(v7305)
   t70 = concat(0x0, (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, (((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v7347)
   t73 = zext<?>(v7358)
   t74 = zext<?>(v7366)
   t75 = zext<?>(v7375)
   t76 = zext<?>(v7384)
   t77 = (v7376 << 0x1e)
   t78 = (v7262 | v7392)
   t79 = (v7271 >> 0x3c)
   t80 = concat(0x0, (0x3 | extract<7:0>(v7406)))
   t81 = zext<?>(v7471)
   t82 = concat(extract<63:8>(v7472), ((v7485 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, ((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7485 == 1) ? 0x1 : 0x0)))
   t84 = concat(0x0, (((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7485 == 1) ? 0x1 : 0x0)) | (((~(v7444) & ~(v7448)) == 1) ? 0x1 : 0x0)))
   t85 = concat(0x6000000004, (((~(v7505) & ~(v7509)) == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v7576)
   t87 = zext<?>(v7585)
   t88 = concat(extract<63:8>(v7359), ((v7599 == 1) ? 0x1 : 0x0))
   t89 = concat(0x0, (0x3 + v7421))
   t90 = concat(0x0, ((0x3 + v7421) + (((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7485 == 1) ? 0x1 : 0x0)) | (((~(v7444) & ~(v7448)) == 1) ? 0x1 : 0x0))))
   t91 = concat(0x0, ((((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0) & ((v7599 == 1) ? 0x1 : 0x0)))
   t92 = concat(0x0, (((((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0) & ((v7599 == 1) ? 0x1 : 0x0)) | (((~(v7505) & ~(v7509)) == 1) ? 0x1 : 0x0)))
   t93 = concat(0x0, ((((((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0) & ((v7599 == 1) ? 0x1 : 0x0)) | (((~(v7505) & ~(v7509)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v7406))))
   t94 = concat(0x0, (((0x3 + v7421) + (((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7485 == 1) ? 0x1 : 0x0)) | (((~(v7444) & ~(v7448)) == 1) ? 0x1 : 0x0))) - ((((((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0) & ((v7599 == 1) ? 0x1 : 0x0)) | (((~(v7505) & ~(v7509)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v7406)))))
   t95 = (v7649 & v7399)
   t96 = zext<?>(v7659)
   t97 = (v7660 << 0x3c)
   t98 = (v7651 | v7662)
   t99 = (v7676 * v7669)
  t100 = (v7669 + v7682)
  t101 = (v7678 + v7682)
  t102 = (v7692 - v7769)
  t103 = (v7829 - v7769)
  t104 = (v7769 + v3168)
  t105 = (v7867 + v7859)
  t106 = (v7869 + v7847)
  t107 = (v7941 * v7937)
  t108 = (v7947 * v7937)
  t109 = (v7953 * v7935)
  t110 = (v7955 + v7949)
  t111 = (v7943 + v7935)
  t112 = (v7971 + v7967)
  t113 = (v7949 - v7967)
  t114 = (v7995 * v7935)
  t115 = (v7997 + v7987)
  t116 = (v7979 + v8011)
  t117 = (v8001 - v8011)
  t118 = (v8056 * v8058)
  t119 = (v8944 * v9118)
  t120 = (v9124 >> 0x20)
  t121 = (v9133 >> 0x3c)
  t122 = (v9126 >> (zext<64>(extract<7:0>(v9135)) & 0x3f))
  t123 = (v9142 ^ v9120)
  t124 = (v9149 * v9118)
  t125 = (v9156 ^ v9108)
  t126 = (v9184 * v9160)
  t127 = (v9190 ^ v9108)
  t128 = (v9192 ^ v9186)
  t129 = (v9214 * v9160)
  t130 = (v9220 ^ v9216)
  t131 = zext<?>(v9229)
  t132 = zext<?>(v9234)
  t133 = (v9116 & v9112)
  t134 = (v9112 >> 0x3a)
  t135 = zext<?>(v9256)
  t136 = zext<?>(v9259)
  t137 = (v9199 >> 0x2)
  t138 = (v9114 * v9160)
  t139 = (v9278 - v9274)
  t140 = extract<63:56>(v2048)
  t141 = extract<55:48>(v2048)
  t142 = extract<47:40>(v2048)
  t143 = extract<39:32>(v2048)
  t144 = extract<31:24>(v2048)
  t145 = extract<23:16>(v2048)
  t146 = extract<15:8>(v2048)
  t147 = extract<63:56>(v2050)
  t148 = extract<55:48>(v2050)
  t149 = extract<47:40>(v2050)
  t150 = extract<39:32>(v2050)
  t151 = extract<31:24>(v2050)
  t152 = extract<23:16>(v2050)
  t153 = extract<15:8>(v2050)
  t154 = extract<63:56>(v2054)
  t155 = extract<55:48>(v2054)
  t156 = extract<47:40>(v2054)
  t157 = extract<39:32>(v2054)
  t158 = extract<31:24>(v2054)
  t159 = extract<23:16>(v2054)
  t160 = extract<15:8>(v2054)
  t161 = extract<63:56>(v2058)
  t162 = extract<55:48>(v2058)
  t163 = extract<47:40>(v2058)
  t164 = extract<39:32>(v2058)
  t165 = extract<31:24>(v2058)
  t166 = extract<23:16>(v2058)
  t167 = extract<15:8>(v2058)
  t168 = extract<63:56>(v2056)
  t169 = extract<55:48>(v2056)
  t170 = extract<47:40>(v2056)
  t171 = extract<39:32>(v2056)
  t172 = extract<31:24>(v2056)
  t173 = extract<23:16>(v2056)
  t174 = extract<15:8>(v2056)
  t175 = extract<63:56>(v2051)
  t176 = extract<55:48>(v2051)
  t177 = extract<47:40>(v2051)
  t178 = extract<39:32>(v2051)
  t179 = extract<31:24>(v2051)
  t180 = extract<23:16>(v2051)
  t181 = extract<15:8>(v2051)
  t182 = extract<63:56>(v2053)
  t183 = extract<55:48>(v2053)
  t184 = extract<47:40>(v2053)
  t185 = extract<39:32>(v2053)
  t186 = extract<31:24>(v2053)
  t187 = extract<23:16>(v2053)
  t188 = extract<15:8>(v2053)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2057)
  t197 = extract<55:48>(v2057)
  t198 = extract<47:40>(v2057)
  t199 = extract<39:32>(v2057)
  t200 = extract<31:24>(v2057)
  t201 = extract<23:16>(v2057)
  t202 = extract<15:8>(v2057)
  t203 = extract<63:56>(v2403)
  t204 = extract<55:48>(v2403)
  t205 = extract<47:40>(v2403)
  t206 = extract<39:32>(v2403)
  t207 = extract<31:24>(v2403)
  t208 = extract<23:16>(v2403)
  t209 = extract<15:8>(v2403)
  t210 = extract<63:56>(v2059)
  t211 = extract<55:48>(v2059)
  t212 = extract<47:40>(v2059)
  t213 = extract<39:32>(v2059)
  t214 = extract<31:24>(v2059)
  t215 = extract<23:16>(v2059)
  t216 = extract<15:8>(v2059)
  t217 = extract<63:56>(v2049)
  t218 = extract<55:48>(v2049)
  t219 = extract<47:40>(v2049)
  t220 = extract<39:32>(v2049)
  t221 = extract<31:24>(v2049)
  t222 = extract<23:16>(v2049)
  t223 = extract<15:8>(v2049)
  t224 = extract<63:56>(v2805)
  t225 = extract<55:48>(v2805)
  t226 = extract<47:40>(v2805)
  t227 = extract<39:32>(v2805)
  t228 = extract<31:24>(v2805)
  t229 = extract<23:16>(v2805)
  t230 = extract<15:8>(v2805)
  t231 = extract<63:56>(v2818)
  t232 = extract<55:48>(v2818)
  t233 = extract<47:40>(v2818)
  t234 = extract<39:32>(v2818)
  t235 = extract<31:24>(v2818)
  t236 = extract<23:16>(v2818)
  t237 = extract<15:8>(v2818)
  t238 = extract<63:56>(v2981)
  t239 = extract<55:48>(v2981)
  t240 = extract<47:40>(v2981)
  t241 = extract<39:32>(v2981)
  t242 = extract<31:24>(v2981)
  t243 = extract<23:16>(v2981)
  t244 = extract<15:8>(v2981)
  t245 = extract<63:56>(v2994)
  t246 = extract<55:48>(v2994)
  t247 = extract<47:40>(v2994)
  t248 = extract<39:32>(v2994)
  t249 = extract<31:24>(v2994)
  t250 = extract<23:16>(v2994)
  t251 = extract<15:8>(v2994)
  t252 = extract<63:56>(v3024)
  t253 = extract<55:48>(v3024)
  t254 = extract<47:40>(v3024)
  t255 = extract<39:32>(v3024)
  t256 = extract<31:24>(v3024)
  t257 = extract<23:16>(v3024)
  t258 = extract<15:8>(v3024)
  t259 = extract<63:56>(v3037)
  t260 = extract<55:48>(v3037)
  t261 = extract<47:40>(v3037)
  t262 = extract<39:32>(v3037)
  t263 = extract<31:24>(v3037)
  t264 = extract<23:16>(v3037)
  t265 = extract<15:8>(v3037)
  t266 = extract<63:56>(v3050)
  t267 = extract<55:48>(v3050)
  t268 = extract<47:40>(v3050)
  t269 = extract<39:32>(v3050)
  t270 = extract<31:24>(v3050)
  t271 = extract<23:16>(v3050)
  t272 = extract<15:8>(v3050)
  t273 = extract<63:56>(v3207)
  t274 = extract<55:48>(v3207)
  t275 = extract<47:40>(v3207)
  t276 = extract<39:32>(v3207)
  t277 = extract<31:24>(v3207)
  t278 = extract<23:16>(v3207)
  t279 = extract<15:8>(v3207)
  t280 = extract<63:56>(v3267)
  t281 = extract<55:48>(v3267)
  t282 = extract<47:40>(v3267)
  t283 = extract<39:32>(v3267)
  t284 = extract<31:24>(v3267)
  t285 = extract<23:16>(v3267)
  t286 = extract<15:8>(v3267)
  t287 = extract<63:56>(v6723)
  t288 = extract<55:48>(v6723)
  t289 = extract<47:40>(v6723)
  t290 = extract<39:32>(v6723)
  t291 = extract<31:24>(v6723)
  t292 = extract<23:16>(v6723)
  t293 = extract<15:8>(v6723)
  t294 = (0x27faed2d | extract<31:0>(v7216))
  t295 = extract<31:0>((v7216 + v7212))
  t296 = (v7226 - v7218)
  t297 = extract<31:0>(v7216)
  t298 = (v7242 & 0x3fffffff)
  t299 = (v7226 & 0x3fffffff)
  t300 = (v7231 & 0x3fffffff)
  t301 = extract<31:0>(v7273)
  t302 = (v7280 & 0x3fffffff)
  t303 = extract<31:0>((v7295 + v7273))
  t304 = (extract<31:0>(v7273) | 0xfd820824)
  t305 = (v7245 - v7253)
  t306 = (v7261 - v7253)
  t307 = (v7302 + extract<31:0>(v7328))
  t308 = (v7347 & 0x3fffffff)
  t309 = (v7347 - v7305)
  t310 = (v7366 - extract<31:0>(v7345))
  t311 = (0x3fffffff & v7375)
  t312 = extract<63:56>(v7406)
  t313 = extract<55:48>(v7406)
  t314 = extract<47:40>(v7406)
  t315 = extract<39:32>(v7406)
  t316 = extract<31:24>(v7406)
  t317 = extract<23:16>(v7406)
  t318 = extract<15:8>(v7406)
  t319 = (v7283 - v7358)
  t320 = (0xfd820824 + extract<31:0>(v7328))
  t321 = (v7471 & 0x3fffffff)
  t322 = (v7384 - v7358)
  t323 = extract<63:56>(v7526)
  t324 = extract<55:48>(v7526)
  t325 = extract<47:40>(v7526)
  t326 = extract<39:32>(v7526)
  t327 = extract<31:24>(v7526)
  t328 = extract<23:16>(v7526)
  t329 = extract<15:8>(v7526)
  t330 = extract<63:56>(v6934)
  t331 = extract<55:48>(v6934)
  t332 = extract<47:40>(v6934)
  t333 = extract<39:32>(v6934)
  t334 = extract<31:24>(v6934)
  t335 = extract<23:16>(v6934)
  t336 = extract<15:8>(v6934)
  t337 = extract<63:56>(v7204)
  t338 = extract<55:48>(v7204)
  t339 = extract<47:40>(v7204)
  t340 = extract<39:32>(v7204)
  t341 = extract<31:24>(v7204)
  t342 = extract<23:16>(v7204)
  t343 = extract<15:8>(v7204)
  t344 = (v7305 + extract<31:0>(v7345))
  t345 = -(v7576)
  t346 = (v7585 & 0x3fffffff)
  t347 = (((0x3 + v7421) + (((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7485 == 1) ? 0x1 : 0x0)) | (((~(v7444) & ~(v7448)) == 1) ? 0x1 : 0x0))) - ((((((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0) & ((v7599 == 1) ? 0x1 : 0x0)) | (((~(v7505) & ~(v7509)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v7406))))
  t348 = zext<?>(v7658)
  t349 = extract<63:56>(v7877)
  t350 = extract<55:48>(v7877)
  t351 = extract<47:40>(v7877)
  t352 = extract<39:32>(v7877)
  t353 = extract<31:24>(v7877)
  t354 = extract<23:16>(v7877)
  t355 = extract<15:8>(v7877)
  t356 = extract<63:56>(v8037)
  t357 = extract<55:48>(v8037)
  t358 = extract<47:40>(v8037)
  t359 = extract<39:32>(v8037)
  t360 = extract<31:24>(v8037)
  t361 = extract<23:16>(v8037)
  t362 = extract<15:8>(v8037)
  t363 = extract<63:56>(v8068)
  t364 = extract<55:48>(v8068)
  t365 = extract<47:40>(v8068)
  t366 = extract<39:32>(v8068)
  t367 = extract<31:24>(v8068)
  t368 = extract<23:16>(v8068)
  t369 = extract<15:8>(v8068)
  t370 = extract<63:56>(v8974)
  t371 = extract<55:48>(v8974)
  t372 = extract<47:40>(v8974)
  t373 = extract<39:32>(v8974)
  t374 = extract<31:24>(v8974)
  t375 = extract<23:16>(v8974)
  t376 = extract<15:8>(v8974)
  t377 = extract<63:56>(v8950)
  t378 = extract<55:48>(v8950)
  t379 = extract<47:40>(v8950)
  t380 = extract<39:32>(v8950)
  t381 = extract<31:24>(v8950)
  t382 = extract<23:16>(v8950)
  t383 = extract<15:8>(v8950)
  t384 = extract<63:56>(v8958)
  t385 = extract<55:48>(v8958)
  t386 = extract<47:40>(v8958)
  t387 = extract<39:32>(v8958)
  t388 = extract<31:24>(v8958)
  t389 = extract<23:16>(v8958)
  t390 = extract<15:8>(v8958)
  t391 = extract<63:56>(v8990)
  t392 = extract<55:48>(v8990)
  t393 = extract<47:40>(v8990)
  t394 = extract<39:32>(v8990)
  t395 = extract<31:24>(v8990)
  t396 = extract<23:16>(v8990)
  t397 = extract<15:8>(v8990)
  t398 = extract<63:56>(v8980)
  t399 = extract<55:48>(v8980)
  t400 = extract<47:40>(v8980)
  t401 = extract<39:32>(v8980)
  t402 = extract<31:24>(v8980)
  t403 = extract<23:16>(v8980)
  t404 = extract<15:8>(v8980)
  t405 = extract<63:56>(v8988)
  t406 = extract<55:48>(v8988)
  t407 = extract<47:40>(v8988)
  t408 = extract<39:32>(v8988)
  t409 = extract<31:24>(v8988)
  t410 = extract<23:16>(v8988)
  t411 = extract<15:8>(v8988)
  t412 = (extract<31:0>(v9160) * 0x6efe)
  t413 = (v9229 ^ 0x611e)
  t414 = extract<31:0>(v9199)
  t415 = (v9256 & 0x3)
  t416 = extract<63:56>(v9242)
  t417 = extract<55:48>(v9242)
  t418 = extract<47:40>(v9242)
  t419 = extract<39:32>(v9242)
  t420 = extract<31:24>(v9242)
  t421 = extract<23:16>(v9242)
  t422 = extract<15:8>(v9242)
  t423 = extract<63:56>(v9249)
  t424 = extract<55:48>(v9249)
  t425 = extract<47:40>(v9249)
  t426 = extract<39:32>(v9249)
  t427 = extract<31:24>(v9249)
  t428 = extract<23:16>(v9249)
  t429 = extract<15:8>(v9249)
  t430 = extract<7:0>(v9242)
  t431 = (0x2 * extract<7:0>(v9242))
  t432 = (0x3 * extract<7:0>(v9242))
  t433 = (0x4 * extract<7:0>(v9242))
  t434 = (0x5 * extract<7:0>(v9242))
  t435 = (0x6 * extract<7:0>(v9242))
  t436 = (0x7 * extract<7:0>(v9242))
  t437 = (0x8 * extract<7:0>(v9242))
  t438 = (0x9 * extract<7:0>(v9242))
  t439 = (0xa * extract<7:0>(v9242))
  t440 = (0xb * extract<7:0>(v9242))
  t441 = (0xc * extract<7:0>(v9242))
  t442 = (0xd * extract<7:0>(v9242))
  t443 = (0xe * extract<7:0>(v9242))
  t444 = (0xf * extract<7:0>(v9242))
  t445 = (0x10 * extract<7:0>(v9242))
  t446 = (0x11 * extract<7:0>(v9242))
  t447 = (0x12 * extract<7:0>(v9242))
  t448 = (0x13 * extract<7:0>(v9242))
  t449 = (0x14 * extract<7:0>(v9242))
  t450 = (0x15 * extract<7:0>(v9242))
  t451 = (0x16 * extract<7:0>(v9242))
  t452 = (0x17 * extract<7:0>(v9242))
  t453 = (0x18 * extract<7:0>(v9242))
  t454 = (0x19 * extract<7:0>(v9242))
  t455 = (0x1a * extract<7:0>(v9242))
  t456 = (0x1b * extract<7:0>(v9242))
  t457 = (0x1c * extract<7:0>(v9242))
  t458 = (0x1d * extract<7:0>(v9242))
  t459 = (0x1e * extract<7:0>(v9242))
  t460 = (0x1f * extract<7:0>(v9242))
  t461 = (0x20 * extract<7:0>(v9242))
  t462 = (0x21 * extract<7:0>(v9242))
  t463 = (0x22 * extract<7:0>(v9242))
  t464 = (0x23 * extract<7:0>(v9242))
  t465 = (0x24 * extract<7:0>(v9242))
  t466 = (0x25 * extract<7:0>(v9242))
  t467 = (0x26 * extract<7:0>(v9242))
  t468 = (0x27 * extract<7:0>(v9242))
  t469 = (0x28 * extract<7:0>(v9242))
  t470 = (0x29 * extract<7:0>(v9242))
  t471 = (0x2a * extract<7:0>(v9242))
  t472 = (0x2b * extract<7:0>(v9242))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fc130b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b24b4e: mov rbp, rsp
    rbp = v2770;

    // 0x141b24b58: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b24b63: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b24b6c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b24b7e: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141b24b86: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141b24bad: mov r11, rcx
    r11 = v2874;

    // 0x141b24bb7: mov rsi, rcx
    rsi = v2878;

    // 0x141b24bbd: mov rax, rsi
    rax = v2882;

    // 0x141b24bd0: imul rdi, r11
    rdi = v2902;

    // 0x141b24bfe: mov r8, rax
    r8 = v2960;

    // 0x141b24c08: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141b24c11: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141b24c1d: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141b24c25: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141b24c34: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141b24c3c: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141b24c4b: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141b24c5a: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141b24c8b: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x141b24c93: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x141b24cb6: mov rdi, rsi
    rdi = v2882;

    // 0x141b24cc9: imul r8, r11
    r8 = v3138;

    // 0x141b24cfb: add r14, r8
    r14 = t1;

    // 0x141b24d2d: add rbx, r8
    rbx = t2;

    // 0x141b24d96: mov rdi, rsi
    rdi = v2882;

    // 0x141b24da9: imul r8, r11
    r8 = v3401;

    // 0x141b24ddd: mov rdi, rsi
    rdi = v2882;

    // 0x141b24df0: imul r8, r11
    r8 = v3476;

    // 0x141b24e34: imul rdi, r11
    rdi = v3549;

    // 0x141b24e67: mov rdi, r9
    rdi = v3007;

    // 0x141b24e7d: imul rsi, r11
    rsi = v3632;

    // 0x141b24e81: mov rbx, r11
    rbx = v2876;

    // 0x141b24ea8: mov r11, rdi
    r11 = v3677;

    // 0x141b24eab: mov rdx, r13
    rdx = v2844;

    // 0x141b24ed1: imul r8, r11
    r8 = v3718;

    // 0x141b24ef9: imul r8, rdi
    r8 = v3767;

    // 0x141b24f1e: imul rdx, rdi
    rdx = v3800;

    // 0x141b24f22: mov r15, rdi
    r15 = v3755;

    // 0x141b24f43: mov rdx, r9
    rdx = v3007;

    // 0x141b24f46: sub rdx, rax
    rdx = t3;

    // 0x141b24f49: add rdx, rcx
    rdx = t4;

    // 0x141b24f56: add rcx, rdx
    rcx = t5;

    // 0x141b24f59: imul rcx, rbx
    rcx = v3867;

    // 0x141b24f6a: mov r8, r13
    r8 = v2844;

    // 0x141b24f74: mov rsi, r13
    rsi = v2844;

    // 0x141b24f77: sub rsi, rax
    rsi = t6;

    // 0x141b24f7a: add rdx, rsi
    rdx = t7;

    // 0x141b24f7d: sub rdx, rcx
    rdx = t8;

    // 0x141b24f8a: add rdi, rdx
    rdi = t9;

    // 0x141b24f9a: add rdx, rsi
    rdx = t10;

    // 0x141b24f9d: add rax, rcx
    rax = t11;

    // 0x141b24fa0: sub rdx, rcx
    rdx = t12;

    // 0x141b24fa3: imul rdi, r11
    rdi = v3929;

    // 0x141b24fa7: add rax, rdi
    rax = t13;

    // 0x141b24faa: sub rdx, rdi
    rdx = t14;

    // 0x141b24fb7: add rcx, rdx
    rcx = t15;

    // 0x141b24fba: imul rcx, r15
    rcx = v3992;

    // 0x141b24fcc: mov r13, r10
    r13 = v2846;

    // 0x141b24fef: imul rsi, rbx
    rsi = v4036;

    // 0x141b25013: imul rcx, r11
    rcx = v4075;

    // 0x141b25044: mov r8, r15
    r8 = v3812;

    // 0x141b2504e: imul rdx, r15
    rdx = v4125;

    // 0x141b25090: mov rcx, r9
    rcx = v3007;

    // 0x141b25093: mov r15, rdi
    r15 = v4004;

    // 0x141b25096: sub rcx, rdi
    rcx = v4223;

    // 0x141b2509c: imul rax, rbx
    rax = v4235;

    // 0x141b250b6: add rax, rdi
    rax = v4243;

    // 0x141b250b9: imul rdx, r11
    rdx = v4255;

    // 0x141b250d0: imul rcx, r8
    rcx = v4310;

    // 0x141b250e8: mov rdx, rdi
    rdx = v4004;

    // 0x141b250eb: xor rdx, rax
    rdx = v4341;

    // 0x141b250f2: mov rcx, rdx
    rcx = v4352;

    // 0x141b250f9: mov rsi, rdx
    rsi = v4352;

    // 0x141b2510d: mov r8, r15
    r8 = v4225;

    // 0x141b25110: xor r8, rdi
    r8 = v4381;

    // 0x141b25117: mov rcx, r8
    rcx = v4392;

    // 0x141b2511e: mov r9, r8
    r9 = v4392;

    // 0x141b25140: mov rdi, r15
    rdi = v4225;

    // 0x141b25143: xor rdi, rdx
    rdi = v4443;

    // 0x141b2514a: mov rcx, rdi
    rcx = v4454;

    // 0x141b25151: mov rax, rdi
    rax = v4454;

    // 0x141b2516f: mov rdi, r15
    rdi = v4225;

    // 0x141b25172: xor rdi, rdx
    rdi = v4501;

    // 0x141b25179: mov rcx, rdi
    rcx = v4512;

    // 0x141b25180: mov r8, rdi
    r8 = v4512;

    // 0x141b251d7: mov r8, r15
    r8 = v4225;

    // 0x141b251da: xor r8, rdi
    r8 = v4621;

    // 0x141b251e1: mov rcx, r8
    rcx = v4632;

    // 0x141b251e8: mov r9, r8
    r9 = v4632;

    // 0x141b251ef: shr r9, cl
    r9 = v4647;

    // 0x141b2520f: mov r9, rsi
    r9 = v4696;

    // 0x141b2521c: mov r8, r14
    r8 = v3779;

    // 0x141b25226: mov rcx, r8
    rcx = v4711;

    // 0x141b2522d: mov rdi, r8
    rdi = v4711;

    // 0x141b2524f: mov rsi, r14
    rsi = v3779;

    // 0x141b25259: mov rcx, rsi
    rcx = v4780;

    // 0x141b25260: mov r8, rsi
    r8 = v4780;

    // 0x141b25293: sub rsi, r11
    rsi = v4866;

    // 0x141b25296: imul rsi, rax
    rsi = v4868;

    // 0x141b252bf: mov rdi, r14
    rdi = v3779;

    // 0x141b252c2: mov rax, r14
    rax = v3779;

    // 0x141b252cc: mov rcx, rdi
    rcx = v4928;

    // 0x141b252d3: mov r9, rdi
    r9 = v4928;

    // 0x141b25306: mov rdi, rax
    rdi = v4919;

    // 0x141b25314: mov rcx, rdi
    rcx = v5013;

    // 0x141b2531b: mov r9, rdi
    r9 = v5013;

    // 0x141b25360: mov rcx, rax
    rcx = v5113;

    // 0x141b25367: mov r10, rax
    r10 = v5113;

    // 0x141b25382: add rsi, r11
    rsi = v4876;

    // 0x141b25385: mov rax, r10
    rax = v5153;

    // 0x141b253b2: mov r8, r15
    r8 = v4225;

    // 0x141b253b5: xor r8, rdx
    r8 = v5223;

    // 0x141b253bc: mov rcx, r8
    rcx = v5234;

    // 0x141b253c3: mov rax, r8
    rax = v5234;

    // 0x141b253cd: add r12, rsi
    r12 = v5171;

    // 0x141b253e1: mov r8, r15
    r8 = v4225;

    // 0x141b253e4: xor r8, rdx
    r8 = v5282;

    // 0x141b253eb: mov rcx, r8
    rcx = v5293;

    // 0x141b253f2: mov rsi, r8
    rsi = v5293;

    // 0x141b25403: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3679;

    // 0x141b25424: imul r8, rcx
    r8 = v5346;

    // 0x141b25453: mov rdx, r15
    rdx = v4225;

    // 0x141b25456: xor rdx, rax
    rdx = v5416;

    // 0x141b2545d: mov rcx, rdx
    rcx = v5427;

    // 0x141b25464: mov r9, rdx
    r9 = v5427;

    // 0x141b2549e: mov rdx, r15
    rdx = v4225;

    // 0x141b254a8: xor rdx, rax
    rdx = v5500;

    // 0x141b254af: mov rcx, rdx
    rcx = v5522;

    // 0x141b254b6: mov r10, rdx
    r10 = v5522;

    // 0x141b254f9: xor r15, rax
    r15 = v5621;

    // 0x141b25500: mov rcx, r15
    rcx = v5630;

    // 0x141b25507: mov r10, r15
    r10 = v5630;

    // 0x141b25522: mov rax, r10
    rax = v5670;

    // 0x141b25542: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3009;

    // 0x141b25549: mov rdx, r14
    rdx = v5718;

    // 0x141b2554c: xor rdx, rax
    rdx = v5716;

    // 0x141b25553: mov rcx, rdx
    rcx = v5729;

    // 0x141b2555a: mov r15, rdx
    r15 = v5729;

    // 0x141b25561: shr r15, cl
    r15 = v5744;

    // 0x141b25571: mov r11, r14
    r11 = v5718;

    // 0x141b25574: xor r11, r10
    r11 = v5765;

    // 0x141b2557b: mov rcx, r11
    rcx = v5776;

    // 0x141b25582: mov rdx, r11
    rdx = v5776;

    // 0x141b255a4: mov r10, r14
    r10 = v5718;

    // 0x141b255a7: xor r10, rax
    r10 = v5827;

    // 0x141b255ae: mov rcx, r10
    rcx = v5838;

    // 0x141b255b5: mov r11, r10
    r11 = v5838;

    // 0x141b255f4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3812;

    // 0x141b255fe: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2846;

    // 0x141b25605: lea rdx, [r8 + rdi]
    rdx = v5367;

    // 0x141b25624: imul rax, rsi
    rax = v5952;

    // 0x141b25639: mov r11, r14
    r11 = v5718;

    // 0x141b2563c: mov rsi, r14
    rsi = v5718;

    // 0x141b2563f: xor r11, r10
    r11 = v5986;

    // 0x141b25646: mov rcx, r11
    rcx = v5999;

    // 0x141b2564d: mov r14, r11
    r14 = v5999;

    // 0x141b25690: xor rsi, r9
    rsi = v6087;

    // 0x141b25697: mov rcx, rsi
    rcx = v6096;

    // 0x141b2569e: mov r11, rsi
    r11 = v6096;

    // 0x141b256b9: mov rcx, r11
    rcx = v6136;

    // 0x141b256c2: sub rcx, rdi
    rcx = v6164;

    // 0x141b256f0: add rax, rsi
    rax = v6216;

    // 0x141b256fa: mov r13, qword ptr [rbp - 0x18]
    r13 = v2805;

    // 0x141b256fe: mov rax, qword ptr [rbp - 0x10]
    rax = v2981;

    // 0x141b25702: sub r13, rax
    r13 = t16;

    // 0x141b2570a: add r13, rax
    r13 = v6249;

    // 0x141b2570d: mov r11, rbx
    r11 = v5931;

    // 0x141b25719: mov rax, qword ptr [rbp - 0x60]
    rax = v4919;

    // 0x141b2571d: shr rax, cl
    rax = v6290;

    // 0x141b2572a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4225;

    // 0x141b25731: mov rcx, r15
    rcx = v6301;

    // 0x141b25737: add rcx, rcx
    rcx = v6305;

    // 0x141b2573a: lea rsi, [r15 + rdi]
    rsi = v6299;

    // 0x141b2573e: mov r8, rsi
    r8 = v6320;

    // 0x141b25741: sub rsi, rcx
    rsi = v6320;

    // 0x141b25762: mov rcx, rax
    rcx = v6292;

    // 0x141b25765: sub rcx, r13
    rcx = t17;

    // 0x141b25768: mov r14, qword ptr [rbp - 0x58]
    r14 = v4848;

    // 0x141b2576c: imul rcx, r14
    rcx = v6356;

    // 0x141b25770: lea rax, [rcx + r13]
    rax = t18;

    // 0x141b25774: sub rbx, rax
    rbx = t19;

    // 0x141b25777: mov r12, qword ptr [rbp - 0x98]
    r12 = v5201;

    // 0x141b25782: mov rdx, r15
    rdx = v6301;

    // 0x141b25789: mov r9, r15
    r9 = v6301;

    // 0x141b257ba: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2844;

    // 0x141b257c1: mov rdi, r10
    rdi = v6481;

    // 0x141b257c4: sub rdi, r13
    rdi = t20;

    // 0x141b257db: add rdi, rsi
    rdi = t21;

    // 0x141b257de: sub rdi, rcx
    rdi = t22;

    // 0x141b257ef: sub rdx, rax
    rdx = t23;

    // 0x141b257f2: sub rdx, rbx
    rdx = v6535;

    // 0x141b257f5: mov r11, qword ptr [rbp - 0x48]
    r11 = v5354;

    // 0x141b257f9: imul rdx, r11
    rdx = v6543;

    // 0x141b257fd: sub rcx, rax
    rcx = t24;

    // 0x141b25800: sub rcx, rbx
    rcx = v6557;

    // 0x141b25803: sub rcx, rdx
    rcx = t25;

    // 0x141b25806: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5905;

    // 0x141b25811: sub rdi, rbx
    rdi = v6521;

    // 0x141b25814: sub rdi, rdx
    rdi = t26;

    // 0x141b25817: sub rdi, rcx
    rdi = v6595;

    // 0x141b25824: add rdi, r8
    rdi = t27;

    // 0x141b25827: mov r13, qword ptr [rbp - 0x88]
    r13 = v5960;

    // 0x141b2582e: imul rdi, r13
    rdi = v6613;

    // 0x141b25840: sub r8, rax
    r8 = t28;

    // 0x141b25843: sub r8, rbx
    r8 = v6633;

    // 0x141b25846: sub r8, rdx
    r8 = t29;

    // 0x141b25849: sub r8, rcx
    r8 = v6649;

    // 0x141b2584c: sub r8, rdi
    r8 = t30;

    // 0x141b25859: add r9, r8
    r9 = t31;

    // 0x141b2585c: mov r8, rbx
    r8 = v6382;

    // 0x141b2585f: add r8, rax
    r8 = v6370;

    // 0x141b25862: add r8, rdx
    r8 = t32;

    // 0x141b25865: add r8, rcx
    r8 = v6693;

    // 0x141b25868: add r8, rdi
    r8 = t33;

    // 0x141b2586b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6069;

    // 0x141b25873: add r8, r9
    r8 = v6709;

    // 0x141b2587a: mov rax, qword ptr [rbp - 0xc8]
    rax = v3037;

    // 0x141b25881: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2818;

    // 0x141b25885: sub rdi, rax
    rdi = t34;

    // 0x141b25888: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4740;

    // 0x141b25890: or r12, r14
    r12 = v6364;

    // 0x141b25897: lea rcx, [rdx + rax]
    rcx = v6742;

    // 0x141b2589b: mov r8, qword ptr [rbp - 0x30]
    r8 = v2831;

    // 0x141b2589f: mov rax, r8
    rax = v6780;

    // 0x141b258a2: sub rax, rcx
    rax = t35;

    // 0x141b258a5: imul rax, r12
    rax = v6784;

    // 0x141b258a9: add rdx, rax
    rdx = v6792;

    // 0x141b258ac: sub rdi, rdx
    rdi = t36;

    // 0x141b258af: mov rdx, r15
    rdx = v6301;

    // 0x141b258b2: sub rdx, rcx
    rdx = t37;

    // 0x141b258c3: sub r9, rcx
    r9 = t37;

    // 0x141b258c6: add rcx, rax
    rcx = t38;

    // 0x141b258c9: sub rdx, rax
    rdx = t39;

    // 0x141b258cc: sub r9, rax
    r9 = t40;

    // 0x141b258cf: or rsi, r11
    rsi = v6551;

    // 0x141b258d2: mov rax, rdi
    rax = v6804;

    // 0x141b258d5: imul rax, rsi
    rax = v6867;

    // 0x141b258d9: mov r14, rsi
    r14 = v6860;

    // 0x141b258e0: add rcx, rax
    rcx = t41;

    // 0x141b258e3: sub rdx, rax
    rdx = t42;

    // 0x141b258e6: sub r9, rax
    r9 = t43;

    // 0x141b258e9: imul rdx, r13
    rdx = v6894;

    // 0x141b258ed: add rcx, rdx
    rcx = t44;

    // 0x141b258f0: sub r9, rdx
    r9 = t45;

    // 0x141b258f7: add r9, rcx
    r9 = v6914;

    // 0x141b25904: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2846;

    // 0x141b2590b: mov rdx, r8
    rdx = v6780;

    // 0x141b2591e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5594;

    // 0x141b25930: mov rdi, rbx
    rdi = v6717;

    // 0x141b25933: mov r15, rbx
    r15 = v6717;

    // 0x141b25936: or rdi, r13
    rdi = v6621;

    // 0x141b25939: mov r8, rdi
    r8 = v6990;

    // 0x141b25959: or rdx, r8
    rdx = v6997;

    // 0x141b2595c: imul rdx, rcx
    rdx = v6965;

    // 0x141b25974: mov rdx, r14
    rdx = v6873;

    // 0x141b25977: mov r8, qword ptr [rbp - 0x38]
    r8 = v2994;

    // 0x141b2597b: imul rdx, r8
    rdx = v7086;

    // 0x141b25989: imul rax, rdx
    rax = t46;

    // 0x141b25997: imul rcx, rdx
    rcx = t47;

    // 0x141b259a5: mov rdi, r10
    rdi = v6481;

    // 0x141b259ac: sub rdi, r8
    rdi = t48;

    // 0x141b259af: add rdi, qword ptr [rbp - 0xd8]
    rdi = t49;

    // 0x141b259c0: add rdi, rsi
    rdi = t50;

    // 0x141b259c3: add rax, r8
    rax = t51;

    // 0x141b259c6: add rdi, rcx
    rdi = t52;

    // 0x141b259c9: sub rcx, r8
    rcx = t53;

    // 0x141b259cc: add rcx, rdx
    rcx = t54;

    // 0x141b259cf: imul rdi, r13
    rdi = v7146;

    // 0x141b259d3: add rax, rdi
    rax = t55;

    // 0x141b259d6: sub rcx, rdi
    rcx = t56;

    // 0x141b259e3: add r10, rcx
    r10 = t57;

    // 0x141b259ea: add r10, rax
    r10 = v7174;

    // 0x141b259ed: mov r13, qword ptr [rbp - 0x60]
    r13 = v4919;

    // 0x141b259f4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3050;

    // 0x141b259f8: or eax, ecx
    rax = t58;

    // 0x141b259fa: lea r8d, [rcx + r13]
    r8 = t59;

    // 0x141b259fe: mov ebx, r8d
    rbx = t59;

    // 0x141b25a01: sub r8d, eax
    r8 = t60;

    // 0x141b25a09: mov eax, ecx
    rax = t61;

    // 0x141b25a0b: and eax, esi
    rax = t62;

    // 0x141b25a0d: and ebx, esi
    rbx = t63;

    // 0x141b25a0f: and r8d, esi
    r8 = t64;

    // 0x141b25a12: mov rdi, rcx
    rdi = v7216;

    // 0x141b25a15: mov r12, rcx
    r12 = v7216;

    // 0x141b25a18: shr rdi, 0x1e
    rdi = t65;

    // 0x141b25a1c: mov r15d, edi
    r15 = t66;

    // 0x141b25a1f: and r15d, esi
    r15 = t67;

    // 0x141b25a22: mov rcx, r13
    rcx = v7212;

    // 0x141b25a25: mov r11, r13
    r11 = v7212;

    // 0x141b25a2c: lea r14d, [rcx + rdi]
    r14 = t68;

    // 0x141b25a30: or edi, ecx
    rdi = t69;

    // 0x141b25a36: seta dl
    rdx = t70;

    // 0x141b25a3f: seta r13b
    r13 = t71;

    // 0x141b25a43: add r14d, edx
    r14 = t72;

    // 0x141b25a46: mov ebx, r14d
    rbx = t72;

    // 0x141b25a49: and ebx, esi
    rbx = t73;

    // 0x141b25a4b: sub r14d, edi
    r14 = t74;

    // 0x141b25a4e: sub r14d, r13d
    r14 = t75;

    // 0x141b25a51: and esi, r14d
    rsi = t76;

    // 0x141b25a54: shl r14, 0x1e
    r14 = t77;

    // 0x141b25a58: or r8, r14
    r8 = t78;

    // 0x141b25a5b: shr r12, 0x3c
    r12 = t79;

    // 0x141b25a63: mov rax, r11
    rax = v7293;

    // 0x141b25a6d: or r14b, r12b
    r14 = t80;

    // 0x141b25a81: mov r15, qword ptr [rbp - 0x120]
    r15 = v4166;

    // 0x141b25a88: mov r11, qword ptr [rbp - 0x118]
    r11 = v4322;

    // 0x141b25a93: add ecx, edx
    rcx = t81;

    // 0x141b25a9b: sete cl
    rcx = t82;

    // 0x141b25a9e: and dl, cl
    rdx = t83;

    // 0x141b25aa0: or dl, byte ptr [rbp - 0x38]
    rdx = t84;

    // 0x141b25aa5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6228;

    // 0x141b25aac: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x141b25ab7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6723;

    // 0x141b25ac5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7065;

    // 0x141b25ad6: seta cl
    rcx = t85;

    // 0x141b25ad9: add edi, r13d
    rdi = t86;

    // 0x141b25adc: neg edi
    rdi = t87;

    // 0x141b25ae4: sete bl
    rbx = t88;

    // 0x141b25ae7: add al, byte ptr [rbp - 0x68]
    rax = t89;

    // 0x141b25aea: add al, dl
    rax = t90;

    // 0x141b25aec: and r13b, bl
    r13 = t91;

    // 0x141b25aef: or r13b, cl
    r13 = t92;

    // 0x141b25af2: add r13b, r14b
    r13 = t93;

    // 0x141b25af5: sub al, r13b
    rax = t94;

    // 0x141b25b02: and rcx, r8
    rcx = t95;

    // 0x141b25b05: movzx eax, al
    rax = t96;

    // 0x141b25b08: shl rax, 0x3c
    rax = t97;

    // 0x141b25b0c: or rcx, rax
    rcx = t98;

    // 0x141b25b19: imul rax, rcx
    rax = t99;

    // 0x141b25b1d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3188;

    // 0x141b25b24: add rcx, rdx
    rcx = t100;

    // 0x141b25b27: add rax, rdx
    rax = t101;

    // 0x141b25b34: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3009;

    // 0x141b25b3f: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2939;

    // 0x141b25b59: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6760;

    // 0x141b25b5d: mov rdi, rbx
    rdi = v7736;

    // 0x141b25b60: mov r9, qword ptr [rbp - 0x48]
    r9 = v5354;

    // 0x141b25b67: imul rdi, rsi
    rdi = v7728;

    // 0x141b25b71: imul rcx, qword ptr [rbp - 0x58]
    rcx = v7684;

    // 0x141b25b76: sub rax, rcx
    rax = t102;

    // 0x141b25b79: mov r13, qword ptr [rbp - 0x98]
    r13 = v5201;

    // 0x141b25b84: mov r15, qword ptr [rbp - 0x90]
    r15 = v5905;

    // 0x141b25b92: sub rsi, rdx
    rsi = v7793;

    // 0x141b25b95: mov r8, qword ptr [rbp - 0x30]
    r8 = v6990;

    // 0x141b25ba0: or r8, r15
    r8 = v7815;

    // 0x141b25ba3: mov r9, qword ptr [rbp - 0x148]
    r9 = v3207;

    // 0x141b25baa: sub r9, rcx
    r9 = t103;

    // 0x141b25bad: sub r9, rax
    r9 = v7831;

    // 0x141b25bb0: imul r9, r8
    r9 = v7839;

    // 0x141b25bb4: add rcx, qword ptr [rbp - 0x150]
    rcx = t104;

    // 0x141b25bbb: add rcx, rax
    rcx = v7851;

    // 0x141b25bc8: add rax, rcx
    rax = t105;

    // 0x141b25bcb: add rax, r9
    rax = t106;

    // 0x141b25bdd: add rdi, rdx
    rdi = v7789;

    // 0x141b25be0: add rdi, rsi
    rdi = v7811;

    // 0x141b25beb: mov rcx, rbx
    rcx = v7736;

    // 0x141b25bee: mov r11, rbx
    r11 = v7736;

    // 0x141b25bf1: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3024;

    // 0x141b25bf8: imul rcx, rsi
    rcx = v7935;

    // 0x141b25c06: imul rax, rcx
    rax = t107;

    // 0x141b25c14: imul rdx, rcx
    rdx = t108;

    // 0x141b25c22: imul rcx, rsi
    rcx = t109;

    // 0x141b25c26: add rcx, rdx
    rcx = t110;

    // 0x141b25c29: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7959;

    // 0x141b25c2e: add rax, rsi
    rax = t111;

    // 0x141b25c31: add rax, rcx
    rax = t112;

    // 0x141b25c34: sub rdx, rcx
    rdx = t113;

    // 0x141b25c41: imul rcx, rsi
    rcx = t114;

    // 0x141b25c45: add rcx, rdx
    rcx = t115;

    // 0x141b25c48: mov r10, qword ptr [rbp - 0x88]
    r10 = v5960;

    // 0x141b25c4f: imul rdx, r10
    rdx = v7987;

    // 0x141b25c53: add rax, rdx
    rax = t116;

    // 0x141b25c56: sub rcx, rdx
    rcx = t117;

    // 0x141b25c59: mov r14, qword ptr [rbp - 0x80]
    r14 = v6069;

    // 0x141b25c61: add rcx, rax
    rcx = v8015;

    // 0x141b25c76: mov rax, qword ptr [rbp - 0xc8]
    rax = v3037;

    // 0x141b25c7d: imul rcx, rax
    rcx = t118;

    // 0x141b25c85: add rcx, rax
    rcx = v8058;

    // 0x141b25c88: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3076;

    // 0x141b25ca0: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3063;

    // 0x141b25cba: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3679;

    // 0x141b25cc1: mov rax, qword ptr [rbp - 0xb0]
    rax = v3812;

    // 0x141b25ccb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3644;

    // 0x141b25d0d: mul rdx
    rax = v8100;

    // 0x141b25d10: add rdx, rdi
    rdx = v8220;

    // 0x141b25d39: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3267;

    // 0x141b25d40: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4740;

    // 0x141b25d48: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3248;

    // 0x141b25d4f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4225;

    // 0x141b25d56: add r9, r8
    r9 = v8294;

    // 0x141b25d59: sub r9, rdi
    r9 = v8298;

    // 0x141b25d5c: imul r9, r11
    r9 = v8306;

    // 0x141b25d6a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4919;

    // 0x141b25d82: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3814;

    // 0x141b25d8d: add rsi, r8
    rsi = v8294;

    // 0x141b25d90: add rdx, r8
    rdx = v8294;

    // 0x141b25d93: sub rcx, rdi
    rcx = v8326;

    // 0x141b25d96: sub rax, rdi
    rax = v8334;

    // 0x141b25d99: sub rsi, rdi
    rsi = v8350;

    // 0x141b25d9c: sub rdx, rdi
    rdx = v8358;

    // 0x141b25d9f: add rdi, qword ptr [rbp - 0x1b8]
    rdi = v3228;

    // 0x141b25db5: mov r8, qword ptr [rbp - 0x48]
    r8 = v5354;

    // 0x141b25db9: imul rcx, r8
    rcx = v8406;

    // 0x141b25dcd: sub rsi, rax
    rsi = v8460;

    // 0x141b25dd0: sub rdx, rax
    rdx = v8468;

    // 0x141b25dd3: add rdi, rax
    rdi = v8476;

    // 0x141b25dd6: imul rsi, r10
    rsi = v8488;

    // 0x141b25df1: add rax, rdx
    rax = v8542;

    // 0x141b25dfc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4577;

    // 0x141b25e03: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5153;

    // 0x141b25e1e: add rax, rcx
    rax = v8565;

    // 0x141b25e21: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5670;

    // 0x141b25e3c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6136;

    // 0x141b25e46: sub rdx, rcx
    rdx = v8625;

    // 0x141b25e49: mov rsi, rdx
    rsi = v8633;

    // 0x141b25e60: add rax, rcx
    rax = v8653;

    // 0x141b25e74: add rcx, rdx
    rcx = v8671;

    // 0x141b25ea5: add rcx, rdx
    rcx = v8714;

    // 0x141b25ea8: imul rcx, qword ptr [rbp - 0x58]
    rcx = v8716;

    // 0x141b25ec1: sub rdx, rsi
    rdx = v8728;

    // 0x141b25ed1: imul rdi, r8
    rdi = v8760;

    // 0x141b25ee9: sub rdx, r8
    rdx = v8772;

    // 0x141b25ef9: imul r9, r10
    r9 = v8804;

    // 0x141b25f11: add rax, qword ptr [rbp - 0x170]
    rax = v3007;

    // 0x141b25f1b: add rax, rsi
    rax = v8846;

    // 0x141b25f21: add rax, r8
    rax = v8862;

    // 0x141b25f27: add rax, r10
    rax = v8878;

    // 0x141b25f45: pop rbp
    rbp = v2057;

    // 0x14046427a: mov rsp, r12
    rsp = v7513;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7526;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6934;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7550;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7204;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7877;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7912;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8037;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8068;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8546;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014646b: mov rdi, r8
    rdi = v8944;

    // 0x14014646e: mov ebx, edx
    rbx = 0x0;

    // 0x140146470: mov rsi, rcx
    rsi = v8938;

    // 0x140146491: imul r8, rdx
    r8 = t119;

    // 0x140146495: mov r14, r8
    r14 = v9120;

    // 0x140146498: shr r14, 0x20
    r14 = t120;

    // 0x14014649c: mov rcx, r8
    rcx = v9120;

    // 0x14014649f: shr rcx, 0x3c
    rcx = t121;

    // 0x1401464a3: shr r14, cl
    r14 = t122;

    // 0x1401464a6: xor r14, r8
    r14 = t123;

    // 0x1401464a9: imul r14, rdx
    r14 = t124;

    // 0x1401464ad: xor r14, rdi
    r14 = t125;

    // 0x1401464c3: imul rdx, r14
    rdx = t126;

    // 0x1401464d1: xor rcx, rdi
    rcx = t127;

    // 0x1401464d4: xor rcx, rdx
    rcx = t128;

    // 0x140146551: imul r8, r14
    r8 = t129;

    // 0x14014655f: xor rdx, r8
    rdx = t130;

    // 0x140146562: imul r9d, r14d, 0x6efe
    r9 = t131;

    // 0x140146569: xor r9d, 0x611e
    r9 = t132;

    // 0x140146570: and rax, rsi
    rax = t133;

    // 0x140146573: shr rsi, 0x3a
    rsi = t134;

    // 0x140146577: mov r8d, ecx
    r8 = t135;

    // 0x14014657a: and r8d, 3
    r8 = t136;

    // 0x14014657e: shr rcx, 2
    rcx = t137;

    // 0x140146582: imul r10, r14
    r10 = t138;

    // 0x14014658d: sub r11, r10
    r11 = t139;

    // 0x14014659a: call r11
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t140;
    *(uint8_t*)0x7fff001fee4e = t141;
    *(uint8_t*)0x7fff001fee4d = t142;
    *(uint8_t*)0x7fff001fee4c = t143;
    *(uint8_t*)0x7fff001fee4b = t144;
    *(uint8_t*)0x7fff001fee4a = t145;
    *(uint8_t*)0x7fff001fee49 = t146;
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
    *(uint8_t*)0x7fff001fee77 = t147;
    *(uint8_t*)0x7fff001fee76 = t148;
    *(uint8_t*)0x7fff001fee75 = t149;
    *(uint8_t*)0x7fff001fee74 = t150;
    *(uint8_t*)0x7fff001fee73 = t151;
    *(uint8_t*)0x7fff001fee72 = t152;
    *(uint8_t*)0x7fff001fee71 = t153;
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
    *(uint8_t*)0x7fff001fee97 = t154;
    *(uint8_t*)0x7fff001fee96 = t155;
    *(uint8_t*)0x7fff001fee95 = t156;
    *(uint8_t*)0x7fff001fee94 = t157;
    *(uint8_t*)0x7fff001fee93 = t158;
    *(uint8_t*)0x7fff001fee92 = t159;
    *(uint8_t*)0x7fff001fee91 = t160;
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
    *(uint8_t*)0x7fff001feecf = t161;
    *(uint8_t*)0x7fff001feece = t162;
    *(uint8_t*)0x7fff001feecd = t163;
    *(uint8_t*)0x7fff001feecc = t164;
    *(uint8_t*)0x7fff001feecb = t165;
    *(uint8_t*)0x7fff001feeca = t166;
    *(uint8_t*)0x7fff001feec9 = t167;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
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
    *(uint8_t*)0x7fff001fef2f = t175;
    *(uint8_t*)0x7fff001fef2e = t176;
    *(uint8_t*)0x7fff001fef2d = t177;
    *(uint8_t*)0x7fff001fef2c = t178;
    *(uint8_t*)0x7fff001fef2b = t179;
    *(uint8_t*)0x7fff001fef2a = t180;
    *(uint8_t*)0x7fff001fef29 = t181;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t182;
    *(uint8_t*)0x7fff001fef3e = t183;
    *(uint8_t*)0x7fff001fef3d = t184;
    *(uint8_t*)0x7fff001fef3c = t185;
    *(uint8_t*)0x7fff001fef3b = t186;
    *(uint8_t*)0x7fff001fef3a = t187;
    *(uint8_t*)0x7fff001fef39 = t188;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t189;
    *(uint8_t*)0x7fff001fef46 = t190;
    *(uint8_t*)0x7fff001fef45 = t191;
    *(uint8_t*)0x7fff001fef44 = t192;
    *(uint8_t*)0x7fff001fef43 = t193;
    *(uint8_t*)0x7fff001fef42 = t194;
    *(uint8_t*)0x7fff001fef41 = t195;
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
    *(uint8_t*)0x7fff001fef67 = t196;
    *(uint8_t*)0x7fff001fef66 = t197;
    *(uint8_t*)0x7fff001fef65 = t198;
    *(uint8_t*)0x7fff001fef64 = t199;
    *(uint8_t*)0x7fff001fef63 = t200;
    *(uint8_t*)0x7fff001fef62 = t201;
    *(uint8_t*)0x7fff001fef61 = t202;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t203;
    *(uint8_t*)0x7fff001fef96 = t204;
    *(uint8_t*)0x7fff001fef95 = t205;
    *(uint8_t*)0x7fff001fef94 = t206;
    *(uint8_t*)0x7fff001fef93 = t207;
    *(uint8_t*)0x7fff001fef92 = t208;
    *(uint8_t*)0x7fff001fef91 = t209;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t210;
    *(uint8_t*)0x7fff001fef9e = t211;
    *(uint8_t*)0x7fff001fef9d = t212;
    *(uint8_t*)0x7fff001fef9c = t213;
    *(uint8_t*)0x7fff001fef9b = t214;
    *(uint8_t*)0x7fff001fef9a = t215;
    *(uint8_t*)0x7fff001fef99 = t216;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t217;
    *(uint8_t*)0x7fff001fefb6 = t218;
    *(uint8_t*)0x7fff001fefb5 = t219;
    *(uint8_t*)0x7fff001fefb4 = t220;
    *(uint8_t*)0x7fff001fefb3 = t221;
    *(uint8_t*)0x7fff001fefb2 = t222;
    *(uint8_t*)0x7fff001fefb1 = t223;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f5650: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fc131c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fc132d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b24b4d: push rbp
    *(uint8_t*)0x7fff001fee37 = t196;
    *(uint8_t*)0x7fff001fee36 = t197;
    *(uint8_t*)0x7fff001fee35 = t198;
    *(uint8_t*)0x7fff001fee34 = t199;
    *(uint8_t*)0x7fff001fee33 = t200;
    *(uint8_t*)0x7fff001fee32 = t201;
    *(uint8_t*)0x7fff001fee31 = t202;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b24b5c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x1e;
    *(uint8_t*)0x7fff001fed66 = 0xd7;
    *(uint8_t*)0x7fff001fed65 = 0x71;
    *(uint8_t*)0x7fff001fed64 = 0x48;
    *(uint8_t*)0x7fff001fed63 = 0xe2;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141b24b68: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t224;
    *(uint8_t*)0x7fff001fee1e = t225;
    *(uint8_t*)0x7fff001fee1d = t226;
    *(uint8_t*)0x7fff001fee1c = t227;
    *(uint8_t*)0x7fff001fee1b = t228;
    *(uint8_t*)0x7fff001fee1a = t229;
    *(uint8_t*)0x7fff001fee19 = t230;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x141b24b71: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t231;
    *(uint8_t*)0x7fff001fee0e = t232;
    *(uint8_t*)0x7fff001fee0d = t233;
    *(uint8_t*)0x7fff001fee0c = t234;
    *(uint8_t*)0x7fff001fee0b = t235;
    *(uint8_t*)0x7fff001fee0a = t236;
    *(uint8_t*)0x7fff001fee09 = t237;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x141b24b7a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x141b24ba7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x72d0edc963e6bfda;

    // 0x141b24bea: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x57;
    *(uint8_t*)0x7fff001fecde = 0x4;
    *(uint8_t*)0x7fff001fecdd = 0xa7;
    *(uint8_t*)0x7fff001fecdc = 0x63;
    *(uint8_t*)0x7fff001fecdb = 0x96;
    *(uint8_t*)0x7fff001fecda = 0x4;
    *(uint8_t*)0x7fff001fecd9 = 0x76;
    *(uint64_t*)0x7fff001fecd8 = v2939;

    // 0x141b24c01: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xbf;
    *(uint8_t*)0x7fff001fecce = 0x1f;
    *(uint8_t*)0x7fff001feccd = 0x6;
    *(uint8_t*)0x7fff001feccc = 0x10;
    *(uint8_t*)0x7fff001feccb = 0xc8;
    *(uint8_t*)0x7fff001fecca = 0x6a;
    *(uint8_t*)0x7fff001fecc9 = 0xe7;
    *(uint64_t*)0x7fff001fecc8 = v2960;

    // 0x141b24c0d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
    *(uint64_t*)0x7fff001fee20 = v2981;

    // 0x141b24c19: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t245;
    *(uint8_t*)0x7fff001fedfe = t246;
    *(uint8_t*)0x7fff001fedfd = t247;
    *(uint8_t*)0x7fff001fedfc = t248;
    *(uint8_t*)0x7fff001fedfb = t249;
    *(uint8_t*)0x7fff001fedfa = t250;
    *(uint8_t*)0x7fff001fedf9 = t251;
    *(uint64_t*)0x7fff001fedf8 = v2994;

    // 0x141b24c2d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3009;

    // 0x141b24c44: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t252;
    *(uint8_t*)0x7fff001fecb6 = t253;
    *(uint8_t*)0x7fff001fecb5 = t254;
    *(uint8_t*)0x7fff001fecb4 = t255;
    *(uint8_t*)0x7fff001fecb3 = t256;
    *(uint8_t*)0x7fff001fecb2 = t257;
    *(uint8_t*)0x7fff001fecb1 = t258;
    *(uint64_t*)0x7fff001fecb0 = v3024;

    // 0x141b24c53: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t259;
    *(uint8_t*)0x7fff001fed6e = t260;
    *(uint8_t*)0x7fff001fed6d = t261;
    *(uint8_t*)0x7fff001fed6c = t262;
    *(uint8_t*)0x7fff001fed6b = t263;
    *(uint8_t*)0x7fff001fed6a = t264;
    *(uint8_t*)0x7fff001fed69 = t265;
    *(uint64_t*)0x7fff001fed68 = v3037;

    // 0x141b24c62: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t266;
    *(uint8_t*)0x7fff001fedce = t267;
    *(uint8_t*)0x7fff001fedcd = t268;
    *(uint8_t*)0x7fff001fedcc = t269;
    *(uint8_t*)0x7fff001fedcb = t270;
    *(uint8_t*)0x7fff001fedca = t271;
    *(uint8_t*)0x7fff001fedc9 = t272;
    *(uint64_t*)0x7fff001fedc8 = v3050;

    // 0x141b24c6e: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3063;

    // 0x141b24c7d: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3076;

    // 0x141b24c84: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x141b24ca5: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fec60 = v2968;

    // 0x141b24ce0: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x95;
    *(uint8_t*)0x7fff001fece6 = 0xad;
    *(uint8_t*)0x7fff001fece5 = 0xb4;
    *(uint8_t*)0x7fff001fece4 = 0x6e;
    *(uint8_t*)0x7fff001fece3 = 0xc7;
    *(uint8_t*)0x7fff001fece2 = 0xe8;
    *(uint8_t*)0x7fff001fece1 = 0xbf;
    *(uint64_t*)0x7fff001fece0 = v3168;

    // 0x141b24cf4: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xbf;
    *(uint8_t*)0x7fff001fecf6 = 0x9e;
    *(uint8_t*)0x7fff001fecf5 = 0x7d;
    *(uint8_t*)0x7fff001fecf4 = 0xe9;
    *(uint8_t*)0x7fff001fecf3 = 0xd7;
    *(uint8_t*)0x7fff001fecf2 = 0xac;
    *(uint8_t*)0x7fff001fecf1 = 0xe9;
    *(uint64_t*)0x7fff001fecf0 = v3188;

    // 0x141b24cfe: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t273;
    *(uint8_t*)0x7fff001fecee = t274;
    *(uint8_t*)0x7fff001feced = t275;
    *(uint8_t*)0x7fff001fecec = t276;
    *(uint8_t*)0x7fff001feceb = t277;
    *(uint8_t*)0x7fff001fecea = t278;
    *(uint8_t*)0x7fff001fece9 = t279;
    *(uint64_t*)0x7fff001fece8 = v3207;

    // 0x141b24d12: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x96;
    *(uint8_t*)0x7fff001fec7e = 0xd8;
    *(uint8_t*)0x7fff001fec7d = 0x68;
    *(uint8_t*)0x7fff001fec7c = 0x1b;
    *(uint8_t*)0x7fff001fec7b = 0x5f;
    *(uint8_t*)0x7fff001fec7a = 0x41;
    *(uint8_t*)0x7fff001fec79 = 0xac;
    *(uint64_t*)0x7fff001fec78 = v3228;

    // 0x141b24d26: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0xbf;
    *(uint8_t*)0x7fff001fec86 = 0x61;
    *(uint8_t*)0x7fff001fec85 = 0x86;
    *(uint8_t*)0x7fff001fec84 = 0x11;
    *(uint8_t*)0x7fff001fec83 = 0xa7;
    *(uint8_t*)0x7fff001fec82 = 0xfb;
    *(uint8_t*)0x7fff001fec81 = 0xf;
    *(uint64_t*)0x7fff001fec80 = v3248;

    // 0x141b24d30: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t280;
    *(uint8_t*)0x7fff001fec8e = t281;
    *(uint8_t*)0x7fff001fec8d = t282;
    *(uint8_t*)0x7fff001fec8c = t283;
    *(uint8_t*)0x7fff001fec8b = t284;
    *(uint8_t*)0x7fff001fec8a = t285;
    *(uint8_t*)0x7fff001fec89 = t286;
    *(uint64_t*)0x7fff001fec88 = v3267;

    // 0x141b24d44: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x10;
    *(uint8_t*)0x7fff001fecbe = 0x29;
    *(uint8_t*)0x7fff001fecbd = 0x5;
    *(uint8_t*)0x7fff001fecbc = 0xa9;
    *(uint8_t*)0x7fff001fecbb = 0x31;
    *(uint8_t*)0x7fff001fecba = 0x31;
    *(uint8_t*)0x7fff001fecb9 = 0x3a;
    *(uint64_t*)0x7fff001fecb8 = v3288;

    // 0x141b24d5a: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x3f;
    *(uint8_t*)0x7fff001feca6 = 0x60;
    *(uint8_t*)0x7fff001feca5 = 0x82;
    *(uint8_t*)0x7fff001feca4 = 0x9;
    *(uint8_t*)0x7fff001feca3 = 0xc7;
    *(uint8_t*)0x7fff001feca2 = 0xe5;
    *(uint8_t*)0x7fff001feca1 = 0xc;
    *(uint64_t*)0x7fff001feca0 = v3315;

    // 0x141b24d65: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint64_t*)0x7fff001fec98 = v3334;

    // 0x141b24d84: movdqu xmmword ptr [rdi + rdx], xmm0
    *(uint8_t*)0x7fff001fec6f = 0xff;
    *(uint8_t*)0x7fff001fec6e = 0xff;
    *(uint8_t*)0x7fff001fec6d = 0xff;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint8_t*)0x7fff001fec68 = 0xff;
    *(uint8_t*)0x7fff001fec67 = 0x3f;
    *(uint8_t*)0x7fff001fec66 = 0x60;
    *(uint8_t*)0x7fff001fec65 = 0x82;
    *(uint8_t*)0x7fff001fec64 = 0x9;
    *(uint128_t*)0x7fff001fec60 = 0xffffffffffffffff3f608209c7e50cd4;

    // 0x141b24e57: mov dword ptr [rdi + rdx], esi
    *(uint8_t*)0x7fff001fec63 = 0x27;
    *(uint8_t*)0x7fff001fec62 = 0xfa;
    *(uint8_t*)0x7fff001fec61 = 0xed;
    *(uint32_t*)0x7fff001fec60 = 0x27faed2d;

    // 0x141b24e8e: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x3171b34617946f79;

    // 0x141b24ea1: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x3171b34617946f7a;

    // 0x141b24ee4: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x28b84544061365b2;

    // 0x141b24f28: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3814;

    // 0x141b24f3c: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v3007;

    // 0x141b24f6d: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2844;

    // 0x141b25017: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3679;

    // 0x141b25047: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3812;

    // 0x141b25055: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x60;
    *(uint8_t*)0x7fff001fed16 = 0x9b;
    *(uint8_t*)0x7fff001fed15 = 0xca;
    *(uint8_t*)0x7fff001fed14 = 0xc9;
    *(uint8_t*)0x7fff001fed13 = 0x6;
    *(uint8_t*)0x7fff001fed12 = 0x2;
    *(uint8_t*)0x7fff001fed11 = 0x1;
    *(uint64_t*)0x7fff001fed10 = v4166;

    // 0x141b250d7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0x64;
    *(uint64_t*)0x7fff001fed18 = v4322;

    // 0x141b251b1: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xb2;
    *(uint8_t*)0x7fff001fed06 = 0x55;
    *(uint8_t*)0x7fff001fed05 = 0xac;
    *(uint8_t*)0x7fff001fed04 = 0x71;
    *(uint8_t*)0x7fff001fed03 = 0xc0;
    *(uint8_t*)0x7fff001fed02 = 0x10;
    *(uint8_t*)0x7fff001fed01 = 0xf3;
    *(uint64_t*)0x7fff001fed00 = v4577;

    // 0x141b25208: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3b00aed63fd0b25d;

    // 0x141b2523a: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4740;

    // 0x141b25278: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xd1;
    *(uint8_t*)0x7fff001fedf6 = 0x39;
    *(uint8_t*)0x7fff001fedf5 = 0xfa;
    *(uint8_t*)0x7fff001fedf4 = 0xed;
    *(uint8_t*)0x7fff001fedf3 = 0xc1;
    *(uint8_t*)0x7fff001fedf2 = 0x7a;
    *(uint8_t*)0x7fff001fedf1 = 0x5e;
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x141b2527c: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3644;

    // 0x141b25285: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4848;

    // 0x141b252a9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa739a393e96bce51;

    // 0x141b252b2: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141b252f1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x843fe317e90cbbfd;

    // 0x141b252f8: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141b25309: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x3f;
    *(uint8_t*)0x7fff001fedd6 = 0x60;
    *(uint8_t*)0x7fff001fedd5 = 0x82;
    *(uint8_t*)0x7fff001fedd4 = 0x9;
    *(uint8_t*)0x7fff001fedd3 = 0x27;
    *(uint8_t*)0x7fff001fedd2 = 0xfa;
    *(uint8_t*)0x7fff001fedd1 = 0xed;
    *(uint64_t*)0x7fff001fedd0 = v4919;

    // 0x141b25343: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x73644941d722ee84;

    // 0x141b2534c: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141b2537b: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x22;
    *(uint8_t*)0x7fff001fed0e = 0x8e;
    *(uint8_t*)0x7fff001fed0d = 0x53;
    *(uint8_t*)0x7fff001fed0c = 0xe;
    *(uint8_t*)0x7fff001fed0b = 0x71;
    *(uint8_t*)0x7fff001fed0a = 0x29;
    *(uint8_t*)0x7fff001fed09 = 0xf6;
    *(uint64_t*)0x7fff001fed08 = v5153;

    // 0x141b2539d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5201;

    // 0x141b25420: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5354;

    // 0x141b2543a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xe0;
    *(uint8_t*)0x7fff001fed46 = 0xb1;
    *(uint8_t*)0x7fff001fed45 = 0x7e;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0xa5;
    *(uint8_t*)0x7fff001fed42 = 0x88;
    *(uint8_t*)0x7fff001fed41 = 0x2d;
    *(uint64_t*)0x7fff001fed40 = v5387;

    // 0x141b25446: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141b25485: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x9d;
    *(uint8_t*)0x7fff001fed4e = 0xfb;
    *(uint8_t*)0x7fff001fed4d = 0xcc;
    *(uint8_t*)0x7fff001fed4c = 0xea;
    *(uint8_t*)0x7fff001fed4b = 0xe0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v5476;

    // 0x141b25490: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141b254a1: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4225;

    // 0x141b254e2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x57;
    *(uint8_t*)0x7fff001fed56 = 0x55;
    *(uint8_t*)0x7fff001fed55 = 0xcd;
    *(uint8_t*)0x7fff001fed54 = 0xfd;
    *(uint8_t*)0x7fff001fed53 = 0xc7;
    *(uint8_t*)0x7fff001fed52 = 0x48;
    *(uint8_t*)0x7fff001fed51 = 0x49;
    *(uint64_t*)0x7fff001fed50 = v5594;

    // 0x141b254ec: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x141b2551b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xbe;
    *(uint8_t*)0x7fff001fed2e = 0xf6;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x5f;
    *(uint8_t*)0x7fff001fed2b = 0x1;
    *(uint8_t*)0x7fff001fed2a = 0xfb;
    *(uint8_t*)0x7fff001fed29 = 0xdf;
    *(uint64_t*)0x7fff001fed28 = v5670;

    // 0x141b255e9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5905;

    // 0x141b2561d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5960;

    // 0x141b2566e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc81432330652914f;

    // 0x141b25682: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6069;

    // 0x141b256b2: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x14;
    *(uint8_t*)0x7fff001fed36 = 0xa5;
    *(uint8_t*)0x7fff001fed35 = 0xcc;
    *(uint8_t*)0x7fff001fed34 = 0xae;
    *(uint8_t*)0x7fff001fed33 = 0xfc;
    *(uint8_t*)0x7fff001fed32 = 0xd4;
    *(uint8_t*)0x7fff001fed31 = 0xdb;
    *(uint64_t*)0x7fff001fed30 = v6136;

    // 0x141b256f3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x89;
    *(uint8_t*)0x7fff001fed8d = 0xef;
    *(uint8_t*)0x7fff001fed8c = 0x82;
    *(uint8_t*)0x7fff001fed8b = 0x38;
    *(uint8_t*)0x7fff001fed8a = 0xe3;
    *(uint8_t*)0x7fff001fed89 = 0x31;
    *(uint64_t*)0x7fff001fed88 = v6228;

    // 0x141b2579a: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b257a4: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b257d4: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x71;
    *(uint8_t*)0x7fff001fed5e = 0x85;
    *(uint8_t*)0x7fff001fed5d = 0xaf;
    *(uint8_t*)0x7fff001fed5c = 0xb8;
    *(uint8_t*)0x7fff001fed5b = 0xac;
    *(uint8_t*)0x7fff001fed5a = 0x4d;
    *(uint8_t*)0x7fff001fed59 = 0xc3;
    *(uint64_t*)0x7fff001fed58 = v6495;

    // 0x141b25876: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
    *(uint64_t*)0x7fff001fee20 = v6723;

    // 0x141b25893: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6760;

    // 0x141b258dc: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6860;

    // 0x141b2593c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6990;

    // 0x141b25970: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v7065;

    // 0x141b259f8: or eax, ecx
    *(bytes<0>*)<sym> = t294;

    // 0x141b259fa: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t295;

    // 0x141b25a01: sub r8d, eax
    *(bytes<0>*)<sym> = t296;

    // 0x141b25a09: mov eax, ecx
    *(bytes<0>*)<sym> = t297;

    // 0x141b25a0b: and eax, esi
    *(bytes<0>*)<sym> = t298;

    // 0x141b25a0d: and ebx, esi
    *(bytes<0>*)<sym> = t299;

    // 0x141b25a0f: and r8d, esi
    *(bytes<0>*)<sym> = t300;

    // 0x141b25a1c: mov r15d, edi
    *(bytes<0>*)<sym> = t301;

    // 0x141b25a1f: and r15d, esi
    *(bytes<0>*)<sym> = t302;

    // 0x141b25a2c: lea r14d, [rcx + rdi]
    *(bytes<0>*)<sym> = t303;

    // 0x141b25a30: or edi, ecx
    *(bytes<0>*)<sym> = t304;

    // 0x141b25a34: cmp eax, ebx
    *(bytes<0>*)<sym> = t305;

    // 0x141b25a3c: cmp r8d, ebx
    *(bytes<0>*)<sym> = t306;

    // 0x141b25a43: add r14d, edx
    *(bytes<0>*)<sym> = t307;

    // 0x141b25a49: and ebx, esi
    *(bytes<0>*)<sym> = t308;

    // 0x141b25a4b: sub r14d, edi
    *(bytes<0>*)<sym> = t309;

    // 0x141b25a4e: sub r14d, r13d
    *(bytes<0>*)<sym> = t310;

    // 0x141b25a51: and esi, r14d
    *(bytes<0>*)<sym> = t311;

    // 0x141b25a5f: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t312;
    *(uint8_t*)0x7fff001fedce = t313;
    *(uint8_t*)0x7fff001fedcd = t314;
    *(uint8_t*)0x7fff001fedcc = t315;
    *(uint8_t*)0x7fff001fedcb = t316;
    *(uint8_t*)0x7fff001fedca = t317;
    *(uint8_t*)0x7fff001fedc9 = t318;
    *(uint64_t*)0x7fff001fedc8 = v7406;

    // 0x141b25a70: cmp r15d, ebx
    *(bytes<0>*)<sym> = t319;

    // 0x141b25a8f: mov qword ptr [r12 + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x64;
    *(uint64_t*)0x7fff001ff008 = v7458;

    // 0x141b25a93: add ecx, edx
    *(bytes<0>*)<sym> = t320;

    // 0x141b25a95: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t321;

    // 0x141b25aa3: cmp esi, ebx
    *(bytes<0>*)<sym> = t322;

    // 0x141b25ab3: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x89;
    *(uint8_t*)0x7fff001fee45 = 0xef;
    *(uint8_t*)0x7fff001fee44 = 0x82;
    *(uint8_t*)0x7fff001fee43 = 0x38;
    *(uint8_t*)0x7fff001fee42 = 0xe3;
    *(uint8_t*)0x7fff001fee41 = 0x31;
    *(uint64_t*)0x7fff001fee40 = v7511;

    // 0x141b25abb: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
    *(uint64_t*)0x7fff001fee48 = v7526;

    // 0x141b25ac0: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
    *(uint64_t*)0x7fff001fee70 = v6934;

    // 0x141b25ac9: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7550;

    // 0x141b25ace: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t337;
    *(uint8_t*)0x7fff001feece = t338;
    *(uint8_t*)0x7fff001feecd = t339;
    *(uint8_t*)0x7fff001feecc = t340;
    *(uint8_t*)0x7fff001feecb = t341;
    *(uint8_t*)0x7fff001feeca = t342;
    *(uint8_t*)0x7fff001feec9 = t343;
    *(uint64_t*)0x7fff001feec8 = v7204;

    // 0x141b25ad9: add edi, r13d
    *(bytes<0>*)<sym> = t344;

    // 0x141b25adc: neg edi
    *(bytes<0>*)<sym> = t345;

    // 0x141b25ade: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t346;

    // 0x141b25b05: movzx eax, al
    *(bytes<0>*)<sym> = t347;
    *(bytes<0>*)<sym> = t348;

    // 0x141b25bce: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v7877;

    // 0x141b25be3: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7912;

    // 0x141b25c64: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
    *(uint64_t*)0x7fff001fef60 = v8037;

    // 0x141b25d21: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t363;
    *(uint8_t*)0x7fff001fef96 = t364;
    *(uint8_t*)0x7fff001fef95 = t365;
    *(uint8_t*)0x7fff001fef94 = t366;
    *(uint8_t*)0x7fff001fef93 = t367;
    *(uint8_t*)0x7fff001fef92 = t368;
    *(uint8_t*)0x7fff001fef91 = t369;
    *(uint64_t*)0x7fff001fef90 = v8068;

    // 0x141b25d29: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8237;

    // 0x141b25d31: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8245;

    // 0x141b25df4: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8546;

    // 0x141b25e77: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8683;

    // 0x14046427d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x140464282;

    // 0x14046428a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x14046428e;

    // 0x14014645d: push r15
    *(uint8_t*)0x7fff001feff7 = t370;
    *(uint8_t*)0x7fff001feff6 = t371;
    *(uint8_t*)0x7fff001feff5 = t372;
    *(uint8_t*)0x7fff001feff4 = t373;
    *(uint8_t*)0x7fff001feff3 = t374;
    *(uint8_t*)0x7fff001feff2 = t375;
    *(uint8_t*)0x7fff001feff1 = t376;
    *(uint64_t*)0x7fff001feff0 = v8974;

    // 0x14014645f: push r14
    *(uint8_t*)0x7fff001fefef = t377;
    *(uint8_t*)0x7fff001fefee = t378;
    *(uint8_t*)0x7fff001fefed = t379;
    *(uint8_t*)0x7fff001fefec = t380;
    *(uint8_t*)0x7fff001fefeb = t381;
    *(uint8_t*)0x7fff001fefea = t382;
    *(uint8_t*)0x7fff001fefe9 = t383;
    *(uint64_t*)0x7fff001fefe8 = v8950;

    // 0x140146461: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8948;

    // 0x140146463: push rsi
    *(uint8_t*)0x7fff001fefdf = t384;
    *(uint8_t*)0x7fff001fefde = t385;
    *(uint8_t*)0x7fff001fefdd = t386;
    *(uint8_t*)0x7fff001fefdc = t387;
    *(uint8_t*)0x7fff001fefdb = t388;
    *(uint8_t*)0x7fff001fefda = t389;
    *(uint8_t*)0x7fff001fefd9 = t390;
    *(uint64_t*)0x7fff001fefd8 = v8958;

    // 0x140146464: push rdi
    *(uint8_t*)0x7fff001fefd7 = t391;
    *(uint8_t*)0x7fff001fefd6 = t392;
    *(uint8_t*)0x7fff001fefd5 = t393;
    *(uint8_t*)0x7fff001fefd4 = t394;
    *(uint8_t*)0x7fff001fefd3 = t395;
    *(uint8_t*)0x7fff001fefd2 = t396;
    *(uint8_t*)0x7fff001fefd1 = t397;
    *(uint64_t*)0x7fff001fefd0 = v8990;

    // 0x140146465: push rbp
    *(uint8_t*)0x7fff001fefcf = t398;
    *(uint8_t*)0x7fff001fefce = t399;
    *(uint8_t*)0x7fff001fefcd = t400;
    *(uint8_t*)0x7fff001fefcc = t401;
    *(uint8_t*)0x7fff001fefcb = t402;
    *(uint8_t*)0x7fff001fefca = t403;
    *(uint8_t*)0x7fff001fefc9 = t404;
    *(uint64_t*)0x7fff001fefc8 = v8980;

    // 0x140146466: push rbx
    *(uint8_t*)0x7fff001fefc7 = t405;
    *(uint8_t*)0x7fff001fefc6 = t406;
    *(uint8_t*)0x7fff001fefc5 = t407;
    *(uint8_t*)0x7fff001fefc4 = t408;
    *(uint8_t*)0x7fff001fefc3 = t409;
    *(uint8_t*)0x7fff001fefc2 = t410;
    *(uint8_t*)0x7fff001fefc1 = t411;
    *(uint64_t*)0x7fff001fefc0 = v8988;

    // 0x1401464b2: mov word ptr [rsi], cx
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint16_t*)0x7fff001ff2f0 = 0x0;

    // 0x1401464b5: mov word ptr [rsi + 0x3e], cx
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint16_t*)0x7fff001ff32e = 0x0;

    // 0x1401464d7: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140146562: imul r9d, r14d, 0x6efe
    *(bytes<0>*)<sym> = t412;

    // 0x140146569: xor r9d, 0x611e
    *(bytes<0>*)<sym> = t413;

    // 0x140146577: mov r8d, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x14014657a: and r8d, 3
    *(bytes<0>*)<sym> = t415;

    // 0x140146590: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fefbf = t416;
    *(uint8_t*)0x7fff001fefbe = t417;
    *(uint8_t*)0x7fff001fefbd = t418;
    *(uint8_t*)0x7fff001fefbc = t419;
    *(uint8_t*)0x7fff001fefbb = t420;
    *(uint8_t*)0x7fff001fefba = t421;
    *(uint8_t*)0x7fff001fefb9 = t422;
    *(uint64_t*)0x7fff001fefb8 = v9242;

    // 0x140146595: mov qword ptr [rsp + 0x20], rsi
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
    *(uint64_t*)0x7fff001fefb0 = v9249;

    // 0x14014659a: call r11
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x65;
    *(uint64_t*)0x7fff001fef88 = 0x14014659d;

    // 0x9a11ff36f9999a5b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t430;
    *(uint8_t*)0x7fff001ff2f0 = t430;

    // 0x9a11ff36f9999a5d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t431;
    *(uint8_t*)0x7fff001ff2f0 = t431;

    // 0x9a11ff36f9999a5f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t432;
    *(uint8_t*)0x7fff001ff2f0 = t432;

    // 0x9a11ff36f9999a61: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t433;
    *(uint8_t*)0x7fff001ff2f0 = t433;

    // 0x9a11ff36f9999a63: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t434;
    *(uint8_t*)0x7fff001ff2f0 = t434;

    // 0x9a11ff36f9999a65: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t435;
    *(uint8_t*)0x7fff001ff2f0 = t435;

    // 0x9a11ff36f9999a67: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t436;
    *(uint8_t*)0x7fff001ff2f0 = t436;

    // 0x9a11ff36f9999a69: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t437;
    *(uint8_t*)0x7fff001ff2f0 = t437;

    // 0x9a11ff36f9999a6b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t438;
    *(uint8_t*)0x7fff001ff2f0 = t438;

    // 0x9a11ff36f9999a6d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t439;
    *(uint8_t*)0x7fff001ff2f0 = t439;

    // 0x9a11ff36f9999a6f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t440;
    *(uint8_t*)0x7fff001ff2f0 = t440;

    // 0x9a11ff36f9999a71: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t441;
    *(uint8_t*)0x7fff001ff2f0 = t441;

    // 0x9a11ff36f9999a73: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t442;
    *(uint8_t*)0x7fff001ff2f0 = t442;

    // 0x9a11ff36f9999a75: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t443;
    *(uint8_t*)0x7fff001ff2f0 = t443;

    // 0x9a11ff36f9999a77: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t444;
    *(uint8_t*)0x7fff001ff2f0 = t444;

    // 0x9a11ff36f9999a79: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t445;
    *(uint8_t*)0x7fff001ff2f0 = t445;

    // 0x9a11ff36f9999a7b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t446;
    *(uint8_t*)0x7fff001ff2f0 = t446;

    // 0x9a11ff36f9999a7d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t447;
    *(uint8_t*)0x7fff001ff2f0 = t447;

    // 0x9a11ff36f9999a7f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t448;
    *(uint8_t*)0x7fff001ff2f0 = t448;

    // 0x9a11ff36f9999a81: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t449;
    *(uint8_t*)0x7fff001ff2f0 = t449;

    // 0x9a11ff36f9999a83: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t450;
    *(uint8_t*)0x7fff001ff2f0 = t450;

    // 0x9a11ff36f9999a85: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t451;
    *(uint8_t*)0x7fff001ff2f0 = t451;

    // 0x9a11ff36f9999a87: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t452;
    *(uint8_t*)0x7fff001ff2f0 = t452;

    // 0x9a11ff36f9999a89: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t453;
    *(uint8_t*)0x7fff001ff2f0 = t453;

    // 0x9a11ff36f9999a8b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t454;
    *(uint8_t*)0x7fff001ff2f0 = t454;

    // 0x9a11ff36f9999a8d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t455;
    *(uint8_t*)0x7fff001ff2f0 = t455;

    // 0x9a11ff36f9999a8f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t456;
    *(uint8_t*)0x7fff001ff2f0 = t456;

    // 0x9a11ff36f9999a91: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t457;
    *(uint8_t*)0x7fff001ff2f0 = t457;

    // 0x9a11ff36f9999a93: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t458;
    *(uint8_t*)0x7fff001ff2f0 = t458;

    // 0x9a11ff36f9999a95: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t459;
    *(uint8_t*)0x7fff001ff2f0 = t459;

    // 0x9a11ff36f9999a97: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t460;
    *(uint8_t*)0x7fff001ff2f0 = t460;

    // 0x9a11ff36f9999a99: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t461;
    *(uint8_t*)0x7fff001ff2f0 = t461;

    // 0x9a11ff36f9999a9b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t462;
    *(uint8_t*)0x7fff001ff2f0 = t462;

    // 0x9a11ff36f9999a9d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t463;
    *(uint8_t*)0x7fff001ff2f0 = t463;

    // 0x9a11ff36f9999a9f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t464;
    *(uint8_t*)0x7fff001ff2f0 = t464;

    // 0x9a11ff36f9999aa1: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t465;
    *(uint8_t*)0x7fff001ff2f0 = t465;

    // 0x9a11ff36f9999aa3: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t466;
    *(uint8_t*)0x7fff001ff2f0 = t466;

    // 0x9a11ff36f9999aa5: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t467;
    *(uint8_t*)0x7fff001ff2f0 = t467;

    // 0x9a11ff36f9999aa7: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t468;
    *(uint8_t*)0x7fff001ff2f0 = t468;

    // 0x9a11ff36f9999aa9: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t469;
    *(uint8_t*)0x7fff001ff2f0 = t469;

    // 0x9a11ff36f9999aab: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t470;
    *(uint8_t*)0x7fff001ff2f0 = t470;

    // 0x9a11ff36f9999aad: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t471;
    *(uint8_t*)0x7fff001ff2f0 = t471;

    // 0x9a11ff36f9999aaf: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t472;
    *(uint8_t*)0x7fff001ff2f0 = t472;
```
