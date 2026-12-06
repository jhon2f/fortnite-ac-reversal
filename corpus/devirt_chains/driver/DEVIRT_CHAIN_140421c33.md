# Devirtualized pseudocode — chain driver_140421c33

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140421c33` |
| seed | `0x1a0ea14cadd30c3a` |
| insns_emulated | `4000` |
| expected_insns | `1340` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5717fa01526bf0e5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1275 |
| raw mem_writes | 6556 |
| stmts after lifting | 2773 |
| constant-only writes before fold | 1630 |
| constant-only writes after fold  | 1630 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 910 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x76aa288b8ac41d91
   rcx = 0x73929c66bb40d9e6
   rdx = 0x5717fa01526bdccf
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x5717fa01526bf0e7
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v2928 - v2828)
    t3 = (v2921 + v2930)
    t4 = (v2938 - v2878)
    t5 = (v2954 + v2946)
    t6 = (v3332 + v2794)
    t7 = (v3347 - v3339)
    t8 = (v3357 + v3349)
    t9 = zext<?>(v3367)
   t10 = concat(extract<63:8>(v3368), 0x1)
   t11 = (v3390 + v3339)
   t12 = (v3776 + v2930)
   t13 = (v3805 + v3797)
   t14 = (v5771 ^ v5767)
   t15 = (v5773 * v5767)
   t16 = (v5784 >> 0x3c)
   t17 = (v5810 >> 0xc)
   t18 = zext<?>(v5821)
   t19 = (v5814 >> (zext<64>(extract<7:0>(v5786)) & 0x3f))
   t20 = (v5824 ^ v5780)
   t21 = (v5840 ^ v5838)
   t22 = (v5844 * v5838)
   t23 = (v5855 >> 0x3c)
   t24 = (v5864 >> 0xc)
   t25 = zext<?>(v5875)
   t26 = (v5868 >> (zext<64>(extract<7:0>(v5857)) & 0x3f))
   t27 = (v5831 * v5767)
   t28 = (v5878 ^ v5851)
   t29 = (v5889 * v5838)
   t30 = (v5885 ^ v5896)
   t31 = (v5956 ^ v5949)
   t32 = (v5971 ^ v5969)
   t33 = (v5973 * v5969)
   t34 = (v5984 >> 0x3c)
   t35 = (v5993 >> 0xc)
   t36 = zext<?>(v6004)
   t37 = (v5997 >> (zext<64>(extract<7:0>(v5986)) & 0x3f))
   t38 = (v6007 ^ v5980)
   t39 = (v6014 * v5969)
   t40 = (v6021 ^ v5896)
   t41 = (v6032 ^ v6025)
   t42 = (v6034 | v5958)
   t43 = concat(0x391c9b291a8ec5, ((v6050 == 1) ? 0x1 : 0x0))
   t44 = (v6056 ^ v6054)
   t45 = (v6058 * v6054)
   t46 = (v6069 >> 0x3c)
   t47 = (v6078 >> 0xc)
   t48 = zext<?>(v6089)
   t49 = (v6082 >> (zext<64>(extract<7:0>(v6071)) & 0x3f))
   t50 = (v6092 ^ v6065)
   t51 = (v6106 * v6054)
   t52 = (v6113 ^ v5896)
   t53 = concat(0x0, ((v6139 == 1) ? 0x1 : 0x0))
   t54 = (v6159 ^ v6157)
   t55 = (v6161 * v6157)
   t56 = (v6172 >> 0x3c)
   t57 = (v6181 >> 0xc)
   t58 = zext<?>(v6192)
   t59 = (v6185 >> (zext<64>(extract<7:0>(v6174)) & 0x3f))
   t60 = (v6195 ^ v6168)
   t61 = (v6222 * v6157)
   t62 = (v6229 ^ v5896)
   t63 = (v6251 - v5759)
   t64 = (v6271 + v6263)
   t65 = concat(extract<63:8>(v5842), 0xbe)
   t66 = zext<?>(v6311)
   t67 = zext<?>(v6363)
   t68 = zext<?>(v6507)
   t69 = zext<?>(v6584)
   t70 = -(v6761)
   t71 = zext<?>(v6832)
   t72 = zext<?>(v6835)
   t73 = zext<?>(v6845)
   t74 = zext<?>(v6848)
   t75 = zext<?>(v6856)
   t76 = zext<?>(v6865)
   t77 = zext<?>(v6874)
   t78 = zext<?>(v6882)
   t79 = zext<?>(v6891)
   t80 = zext<?>(v6894)
   t81 = zext<?>(v6903)
   t82 = (v6911 >> 0x15)
   t83 = zext<?>(v6920)
   t84 = zext<?>(v6923)
   t85 = (v6931 >> 0x14)
   t86 = zext<?>(v6940)
   t87 = concat(0x0, (((~(v6957) & ~(v6961)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v6973)
   t89 = zext<?>(v6984)
   t90 = zext<?>(v6993)
   t91 = (v6994 << 0x15)
   t92 = (v6904 | v7004)
   t93 = zext<?>(v7020)
   t94 = (v7028 >> 0x2a)
   t95 = zext<?>(v7037)
   t96 = zext<?>(v7040)
   t97 = (v6830 >> 0x29)
   t98 = zext<?>(v7055)
   t99 = zext<?>(v7063)
  t100 = concat(0x0, (((~(v7080) & ~(v7084)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7088)
  t102 = zext<?>(v7096)
  t103 = concat(0x0, ((v7117 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7121)
  t105 = zext<?>(v7124)
  t106 = zext<?>(v7132)
  t107 = zext<?>(v7165)
  t108 = (v7191 & v7011)
  t109 = zext<?>(v7202)
  t110 = zext<?>(v7211)
  t111 = (v7212 << 0x2a)
  t112 = (v7193 | v7222)
  t113 = (v7238 >> 0x3e)
  t114 = (v7236 >> 0x3f)
  t115 = zext<?>(v7254)
  t116 = zext<?>(v7264)
  t117 = zext<?>(v7272)
  t118 = concat(extract<63:8>(v7222), (((~(v7282) & ~(v7286)) == 1) ? 0x1 : 0x0))
  t119 = concat(extract<63:8>(v7222), ((((~(v7282) & ~(v7286)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7254)))
  t120 = concat(0x0, (((v7117 == 1) ? 0x1 : 0x0) & (((~(v6957) & ~(v6961)) == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, ((((~(v7080) & ~(v7084)) == 1) ? 0x1 : 0x0) | (((v7117 == 1) ? 0x1 : 0x0) & (((~(v6957) & ~(v6961)) == 1) ? 0x1 : 0x0))))
  t122 = zext<?>(v7311)
  t123 = zext<?>(v7319)
  t124 = concat(extract<63:8>(v7320), ((v7333 == 1) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v7320), (((v7333 == 1) ? 0x1 : 0x0) & ((((~(v7080) & ~(v7084)) == 1) ? 0x1 : 0x0) | (((v7117 == 1) ? 0x1 : 0x0) & (((~(v6957) & ~(v6961)) == 1) ? 0x1 : 0x0)))))
  t126 = concat(0x1fff, (((~(v7346) & ~(v7350)) == 1) ? 0x1 : 0x0))
  t127 = concat(0x1fff, ((((~(v7346) & ~(v7350)) == 1) ? 0x1 : 0x0) | (((v7333 == 1) ? 0x1 : 0x0) & ((((~(v7080) & ~(v7084)) == 1) ? 0x1 : 0x0) | (((v7117 == 1) ? 0x1 : 0x0) & (((~(v6957) & ~(v6961)) == 1) ? 0x1 : 0x0))))))
  t128 = concat(0x1fff, (((((~(v7346) & ~(v7350)) == 1) ? 0x1 : 0x0) | (((v7333 == 1) ? 0x1 : 0x0) & ((((~(v7080) & ~(v7084)) == 1) ? 0x1 : 0x0) | (((v7117 == 1) ? 0x1 : 0x0) & (((~(v6957) & ~(v6961)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7282) & ~(v7286)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7254))))
  t129 = zext<?>(v7369)
  t130 = (v7370 << 0x3f)
  t131 = ((extract<0:0>((v7229 >> 0x3f)) == 0) ? v7229 : (v7229 & (v7229 - 0x8000000000000000)))
  t132 = (v7380 + v7372)
  t133 = (v7382 + v7418)
  t134 = (v6779 + v7438)
  t135 = -(v7438)
  t136 = (v7428 - v7438)
  t137 = (v7565 * v7567)
  t138 = (v7615 * v7613)
  t139 = (v7617 + v7569)
  t140 = (v7609 * v7563)
  t141 = (v7633 * v7567)
  t142 = (v7567 * v7613)
  t143 = (v7635 + v3293)
  t144 = (v7643 + v7629)
  t145 = (v7639 + v7629)
  t146 = concat(0x6000000004, ((v6039 == 0) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v7543), ((v5963 == 0) ? 0x1 : 0x0))
  t148 = concat(0x6000000004, (((v6039 == 0) ? 0x1 : 0x0) | ((v5963 == 0) ? 0x1 : 0x0)))
  t149 = concat(0x0, (0x1 | ((v6139 == 0) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((0x1 | ((v6139 == 0) ? 0x1 : 0x0)) | (((v6039 == 0) ? 0x1 : 0x0) | ((v5963 == 0) ? 0x1 : 0x0))))
  t151 = concat(0x0, (((0x1 | ((v6139 == 0) ? 0x1 : 0x0)) | (((v6039 == 0) ? 0x1 : 0x0) | ((v5963 == 0) ? 0x1 : 0x0))) & 0x4d))
  t152 = zext<?>(v8258)
  t153 = (v8279 * v8261)
  t154 = (v8310 * v8261)
  t155 = concat(extract<63:8>(v8261), 0x1)
  t156 = concat(extract<63:8>(v8261), 0x0)
  t157 = concat(extract<63:8>(v8261), ((v6139 == 0) ? 0x1 : 0x0))
  t158 = concat(extract<63:8>(v8261), (((v6139 == 0) ? 0x1 : 0x0) | ((v5963 == 0) ? 0x1 : 0x0)))
  t159 = concat(0x0, (0x1 | ((v6039 == 0) ? 0x1 : 0x0)))
  t160 = concat(0x0, ((0x1 | ((v6039 == 0) ? 0x1 : 0x0)) | (((v6139 == 0) ? 0x1 : 0x0) | ((v5963 == 0) ? 0x1 : 0x0))))
  t161 = concat(0x0, (((0x1 | ((v6039 == 0) ? 0x1 : 0x0)) | (((v6139 == 0) ? 0x1 : 0x0) | ((v5963 == 0) ? 0x1 : 0x0))) & 0x4d))
  t162 = zext<?>(v8439)
  t163 = (v8666 * v8674)
  t164 = -(v8699)
  t165 = -(v8766)
  t166 = (v8784 - v8778)
  t167 = (v8766 + v8804)
  t168 = -(v8804)
  t169 = (v8855 * v8674)
  t170 = -(v8916)
  t171 = (v8699 + v8944)
  t172 = (v8934 + v8960)
  t173 = -(v8960)
  t174 = (v8982 - v8960)
  t175 = (v9250 + v6233)
  t176 = (v9288 + v9280)
  t177 = (v9641 * v9639)
  t178 = (v9647 >> 0x20)
  t179 = (v9656 >> 0x3c)
  t180 = (v9649 >> (zext<64>(extract<7:0>(v9658)) & 0x3f))
  t181 = (v9665 ^ v9643)
  t182 = (v9672 * v9639)
  t183 = (v9679 ^ v9637)
  t184 = concat(extract<63:8>(v9577), 0x0)
  t185 = (v9694 * v9683)
  t186 = (v9700 ^ v9637)
  t187 = (v9702 ^ v9696)
  t188 = (v9716 * v9683)
  t189 = (v9722 - v9718)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v3137)
  t275 = extract<55:48>(v3137)
  t276 = extract<47:40>(v3137)
  t277 = extract<39:32>(v3137)
  t278 = extract<31:24>(v3137)
  t279 = extract<23:16>(v3137)
  t280 = extract<15:8>(v3137)
  t281 = extract<63:56>(v3150)
  t282 = extract<55:48>(v3150)
  t283 = extract<47:40>(v3150)
  t284 = extract<39:32>(v3150)
  t285 = extract<31:24>(v3150)
  t286 = extract<23:16>(v3150)
  t287 = extract<15:8>(v3150)
  t288 = extract<63:56>(v3176)
  t289 = extract<55:48>(v3176)
  t290 = extract<47:40>(v3176)
  t291 = extract<39:32>(v3176)
  t292 = extract<31:24>(v3176)
  t293 = extract<23:16>(v3176)
  t294 = extract<15:8>(v3176)
  t295 = extract<63:56>(v3189)
  t296 = extract<55:48>(v3189)
  t297 = extract<47:40>(v3189)
  t298 = extract<39:32>(v3189)
  t299 = extract<31:24>(v3189)
  t300 = extract<23:16>(v3189)
  t301 = extract<15:8>(v3189)
  t302 = extract<63:56>(v3228)
  t303 = extract<55:48>(v3228)
  t304 = extract<47:40>(v3228)
  t305 = extract<39:32>(v3228)
  t306 = extract<31:24>(v3228)
  t307 = extract<23:16>(v3228)
  t308 = extract<15:8>(v3228)
  t309 = extract<63:56>(v3254)
  t310 = extract<55:48>(v3254)
  t311 = extract<47:40>(v3254)
  t312 = extract<39:32>(v3254)
  t313 = extract<31:24>(v3254)
  t314 = extract<23:16>(v3254)
  t315 = extract<15:8>(v3254)
  t316 = extract<63:56>(v3267)
  t317 = extract<55:48>(v3267)
  t318 = extract<47:40>(v3267)
  t319 = extract<39:32>(v3267)
  t320 = extract<31:24>(v3267)
  t321 = extract<23:16>(v3267)
  t322 = extract<15:8>(v3267)
  t323 = extract<63:56>(v3280)
  t324 = extract<55:48>(v3280)
  t325 = extract<47:40>(v3280)
  t326 = extract<39:32>(v3280)
  t327 = extract<31:24>(v3280)
  t328 = extract<23:16>(v3280)
  t329 = extract<15:8>(v3280)
  t330 = extract<63:56>(v3293)
  t331 = extract<55:48>(v3293)
  t332 = extract<47:40>(v3293)
  t333 = extract<39:32>(v3293)
  t334 = extract<31:24>(v3293)
  t335 = extract<23:16>(v3293)
  t336 = extract<15:8>(v3293)
  t337 = extract<63:56>(v3306)
  t338 = extract<55:48>(v3306)
  t339 = extract<47:40>(v3306)
  t340 = extract<39:32>(v3306)
  t341 = extract<31:24>(v3306)
  t342 = extract<23:16>(v3306)
  t343 = extract<15:8>(v3306)
  t344 = extract<31:0>(v2892)
  t345 = extract<31:0>(v5786)
  t346 = extract<31:0>(v5857)
  t347 = ((v5963 == 0) ? 0x1 : 0x0)
  t348 = extract<31:0>(v5986)
  t349 = ((v6039 == 0) ? 0x1 : 0x0)
  t350 = extract<31:0>(v6071)
  t351 = (v6117 - v6124)
  t352 = ((v6139 == 0) ? 0x1 : 0x0)
  t353 = extract<31:0>(v6174)
  t354 = extract<63:56>(v6233)
  t355 = extract<55:48>(v6233)
  t356 = extract<47:40>(v6233)
  t357 = extract<39:32>(v6233)
  t358 = extract<31:24>(v6233)
  t359 = extract<23:16>(v6233)
  t360 = extract<15:8>(v6233)
  t361 = extract<31:0>(v6309)
  t362 = extract<63:56>(v6789)
  t363 = extract<55:48>(v6789)
  t364 = extract<47:40>(v6789)
  t365 = extract<39:32>(v6789)
  t366 = extract<31:24>(v6789)
  t367 = extract<23:16>(v6789)
  t368 = extract<15:8>(v6789)
  t369 = extract<31:0>(v6830)
  t370 = (v6832 & 0x1fffff)
  t371 = (v6845 & 0x73382)
  t372 = (v6848 + v6848)
  t373 = (0x73382 + extract<31:0>(v6830))
  t374 = (v6865 & 0x1fffff)
  t375 = -(v6856)
  t376 = extract<31:0>((v6830 + v6883))
  t377 = (v6891 + 0x73382)
  t378 = (v6894 & 0x1fffff)
  t379 = extract<31:0>(v6913)
  t380 = (v6920 & 0x1fffff)
  t381 = (extract<31:0>(v6933) & 0x116530)
  t382 = (v6903 - v6874)
  t383 = (v6874 - v6835)
  t384 = ((extract<31:0>(v6913) + 0x8b298) + zext<?>(v6967))
  t385 = (v6973 - v6940)
  t386 = (v6984 - extract<31:0>(v6963))
  t387 = (v6993 & 0x1fffff)
  t388 = extract<31:0>(v7030)
  t389 = (v7037 & 0x1fffff)
  t390 = (extract<31:0>(v7048) & 0x1f4b3a)
  t391 = (v6973 & 0x1fffff)
  t392 = (v7020 - v7063)
  t393 = (v6940 | extract<31:0>(v6963))
  t394 = -(v7088)
  t395 = (v7096 & 0x1fffff)
  t396 = extract<31:0>(v7119)
  t397 = (v7121 & extract<31:0>(v6963))
  t398 = (v7124 | extract<31:0>(v7086))
  t399 = (v7063 - v6923)
  t400 = ((extract<31:0>(v7030) + 0x1fa59d) + zext<?>(v7142))
  t401 = (v7165 - v7055)
  t402 = (v7202 - v7132)
  t403 = (extract<31:0>(v7247) ^ extract<31:0>(v7240))
  t404 = (v7211 & 0x1fffff)
  t405 = (v7165 & 0x1fffff)
  t406 = (v7040 - v7272)
  t407 = (v7132 | v7055)
  t408 = -(v7311)
  t409 = (v7319 & 0x1fffff)
  t410 = (v7264 - v7272)
  t411 = (((((~(v7346) & ~(v7350)) == 1) ? 0x1 : 0x0) | (((v7333 == 1) ? 0x1 : 0x0) & ((((~(v7080) & ~(v7084)) == 1) ? 0x1 : 0x0) | (((v7117 == 1) ? 0x1 : 0x0) & (((~(v6957) & ~(v6961)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7282) & ~(v7286)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7254)))
  t412 = zext<?>(v7368)
  t413 = extract<63:56>(v7691)
  t414 = extract<55:48>(v7691)
  t415 = extract<47:40>(v7691)
  t416 = extract<39:32>(v7691)
  t417 = extract<31:24>(v7691)
  t418 = extract<23:16>(v7691)
  t419 = extract<15:8>(v7691)
  t420 = extract<63:56>(v7543)
  t421 = extract<55:48>(v7543)
  t422 = extract<47:40>(v7543)
  t423 = extract<39:32>(v7543)
  t424 = extract<31:24>(v7543)
  t425 = extract<23:16>(v7543)
  t426 = extract<15:8>(v7543)
  t427 = extract<63:56>(v8004)
  t428 = extract<55:48>(v8004)
  t429 = extract<47:40>(v8004)
  t430 = extract<39:32>(v8004)
  t431 = extract<31:24>(v8004)
  t432 = extract<23:16>(v8004)
  t433 = extract<15:8>(v8004)
  t434 = (((0x1 | ((v6139 == 0) ? 0x1 : 0x0)) | (((v6039 == 0) ? 0x1 : 0x0) | ((v5963 == 0) ? 0x1 : 0x0))) & 0x4d)
  t435 = zext<?>(v8257)
  t436 = extract<63:56>(v8261)
  t437 = extract<55:48>(v8261)
  t438 = extract<47:40>(v8261)
  t439 = extract<39:32>(v8261)
  t440 = extract<31:24>(v8258)
  t441 = extract<23:16>(v8258)
  t442 = extract<15:8>(v8258)
  t443 = extract<63:56>(v8285)
  t444 = extract<55:48>(v8285)
  t445 = extract<47:40>(v8285)
  t446 = extract<39:32>(v8285)
  t447 = extract<31:24>(v8285)
  t448 = extract<23:16>(v8285)
  t449 = extract<15:8>(v8285)
  t450 = extract<63:56>(v8322)
  t451 = extract<55:48>(v8322)
  t452 = extract<47:40>(v8322)
  t453 = extract<39:32>(v8322)
  t454 = extract<31:24>(v8322)
  t455 = extract<23:16>(v8322)
  t456 = extract<15:8>(v8322)
  t457 = (((0x1 | ((v6039 == 0) ? 0x1 : 0x0)) | (((v6139 == 0) ? 0x1 : 0x0) | ((v5963 == 0) ? 0x1 : 0x0))) & 0x4d)
  t458 = zext<?>(v8438)
  t459 = extract<63:56>(v8536)
  t460 = extract<55:48>(v8536)
  t461 = extract<47:40>(v8536)
  t462 = extract<39:32>(v8536)
  t463 = extract<31:24>(v8536)
  t464 = extract<23:16>(v8536)
  t465 = extract<15:8>(v8536)
  t466 = extract<63:56>(v8680)
  t467 = extract<55:48>(v8680)
  t468 = extract<47:40>(v8680)
  t469 = extract<39:32>(v8680)
  t470 = extract<31:24>(v8680)
  t471 = extract<23:16>(v8680)
  t472 = extract<15:8>(v8680)
  t473 = extract<63:56>(v8745)
  t474 = extract<55:48>(v8745)
  t475 = extract<47:40>(v8745)
  t476 = extract<39:32>(v8745)
  t477 = extract<31:24>(v8745)
  t478 = extract<23:16>(v8745)
  t479 = extract<15:8>(v8745)
  t480 = extract<63:56>(v8832)
  t481 = extract<55:48>(v8832)
  t482 = extract<47:40>(v8832)
  t483 = extract<39:32>(v8832)
  t484 = extract<31:24>(v8832)
  t485 = extract<23:16>(v8832)
  t486 = extract<15:8>(v8832)
  t487 = extract<63:56>(v8867)
  t488 = extract<55:48>(v8867)
  t489 = extract<47:40>(v8867)
  t490 = extract<39:32>(v8867)
  t491 = extract<31:24>(v8867)
  t492 = extract<23:16>(v8867)
  t493 = extract<15:8>(v8867)
  t494 = extract<63:56>(v9056)
  t495 = extract<55:48>(v9056)
  t496 = extract<47:40>(v9056)
  t497 = extract<39:32>(v9056)
  t498 = extract<31:24>(v9056)
  t499 = extract<23:16>(v9056)
  t500 = extract<15:8>(v9056)
  t501 = extract<63:56>(v9547)
  t502 = extract<55:48>(v9547)
  t503 = extract<47:40>(v9547)
  t504 = extract<39:32>(v9547)
  t505 = extract<31:24>(v9547)
  t506 = extract<23:16>(v9547)
  t507 = extract<15:8>(v9547)
  t508 = extract<63:56>(v9577)
  t509 = extract<55:48>(v9577)
  t510 = extract<47:40>(v9577)
  t511 = extract<39:32>(v9577)
  t512 = extract<31:24>(v9577)
  t513 = extract<23:16>(v9577)
  t514 = extract<15:8>(v9577)
  t515 = extract<7:0>(v9718)
  t516 = (0x2 * extract<7:0>(v9718))
  t517 = (0x3 * extract<7:0>(v9718))
  t518 = (0x4 * extract<7:0>(v9718))
  t519 = (0x5 * extract<7:0>(v9718))
  t520 = (0x6 * extract<7:0>(v9718))
  t521 = (0x7 * extract<7:0>(v9718))
  t522 = (0x8 * extract<7:0>(v9718))
  t523 = (0x9 * extract<7:0>(v9718))
  t524 = (0xa * extract<7:0>(v9718))
  t525 = (0xb * extract<7:0>(v9718))
  t526 = (0xc * extract<7:0>(v9718))
  t527 = (0xd * extract<7:0>(v9718))
  t528 = (0xe * extract<7:0>(v9718))
  t529 = (0xf * extract<7:0>(v9718))
  t530 = (0x10 * extract<7:0>(v9718))
  t531 = (0x11 * extract<7:0>(v9718))
  t532 = (0x12 * extract<7:0>(v9718))
  t533 = (0x13 * extract<7:0>(v9718))
  t534 = (0x14 * extract<7:0>(v9718))
  t535 = (0x15 * extract<7:0>(v9718))
  t536 = (0x16 * extract<7:0>(v9718))
  t537 = (0x17 * extract<7:0>(v9718))
  t538 = (0x18 * extract<7:0>(v9718))
  t539 = (0x19 * extract<7:0>(v9718))
  t540 = (0x1a * extract<7:0>(v9718))
  t541 = (0x1b * extract<7:0>(v9718))
  t542 = (0x1c * extract<7:0>(v9718))
  t543 = (0x1d * extract<7:0>(v9718))
  t544 = (0x1e * extract<7:0>(v9718))
  t545 = (0x1f * extract<7:0>(v9718))
  t546 = (0x20 * extract<7:0>(v9718))
  t547 = (0x21 * extract<7:0>(v9718))
  t548 = (0x22 * extract<7:0>(v9718))
  t549 = (0x23 * extract<7:0>(v9718))
  t550 = (0x24 * extract<7:0>(v9718))
  t551 = (0x25 * extract<7:0>(v9718))
  t552 = (0x26 * extract<7:0>(v9718))
  t553 = (0x27 * extract<7:0>(v9718))
  t554 = (0x28 * extract<7:0>(v9718))
  t555 = (0x29 * extract<7:0>(v9718))
  t556 = (0x2a * extract<7:0>(v9718))
  t557 = (0x2b * extract<7:0>(v9718))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412d2b9b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412156b5: mov rbp, rsp
    rbp = v2770;

    // 0x1412156bf: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1412156c7: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1412156cf: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1412156f4: mov rdi, r13
    rdi = v2792;

    // 0x14121571b: imul rdi, rdx
    rdi = v2870;

    // 0x14121572c: setb bl
    rbx = t1;

    // 0x141215744: mov r8, rdx
    r8 = v2915;

    // 0x141215754: mov rcx, rax
    rcx = v2794;

    // 0x141215757: sub rcx, r11
    rcx = t2;

    // 0x14121575a: add r9, rcx
    r9 = t3;

    // 0x14121575d: sub r9, rdi
    r9 = t4;

    // 0x14121576a: add rdx, r9
    rdx = t5;

    // 0x141215771: mov r14, r8
    r14 = v2917;

    // 0x141215774: add rdx, rdi
    rdx = v2878;

    // 0x141215781: mov r8, rsi
    r8 = v2796;

    // 0x14121579f: mov r15, r9
    r15 = v3011;

    // 0x1412157bc: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1412157ef: add r9, r10
    r9 = v3082;

    // 0x141215804: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14121580f: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141215818: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14121582d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141215839: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141215863: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141215872: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141215881: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141215890: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14121589f: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1412158ae: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1412158bd: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1412158dd: add rdx, rax
    rdx = t6;

    // 0x1412158e0: mov rax, r11
    rax = v2828;

    // 0x1412158e3: sub rax, rdx
    rax = t7;

    // 0x1412158f0: add rdi, rax
    rdi = t8;

    // 0x1412158f3: mov eax, ebx
    rax = t9;

    // 0x1412158f5: or al, r15b
    rax = t10;

    // 0x1412158ff: imul rdi, rax
    rdi = v3359;

    // 0x141215903: add rdi, rdx
    rdi = t11;

    // 0x141215922: mov rdx, r11
    rdx = v2828;

    // 0x141215928: mov r9, rdx
    r9 = v3417;

    // 0x14121593b: imul r10, rax
    r10 = v3437;

    // 0x141215967: mov r9, rdx
    r9 = v3417;

    // 0x14121597a: imul r10, rax
    r10 = v3501;

    // 0x1412159a6: mov r9, rdx
    r9 = v3417;

    // 0x1412159b9: imul r10, rax
    r10 = v3565;

    // 0x1412159e5: mov r9, rdx
    r9 = v3417;

    // 0x1412159f8: imul r10, rax
    r10 = v3629;

    // 0x141215a38: imul r9, rax
    r9 = v3702;

    // 0x141215a64: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2832;

    // 0x141215a85: add rax, rcx
    rax = t12;

    // 0x141215a8c: mov r10, r14
    r10 = v2968;

    // 0x141215a8f: sub rax, rdx
    rax = v3783;

    // 0x141215a9c: add rcx, rax
    rcx = t13;

    // 0x141215a9f: add rdx, r11
    rdx = v2828;

    // 0x141215ae3: mov rcx, r13
    rcx = v3878;

    // 0x141215b04: mov rbx, rsi
    rbx = v3827;

    // 0x141215b07: xor rbx, r11
    rbx = v3917;

    // 0x141215b0e: mov rdx, rbx
    rdx = v3928;

    // 0x141215b20: mov rdi, rbx
    rdi = v3928;

    // 0x141215b2e: xor rdi, rbx
    rdi = v3928;

    // 0x141215b42: mov r12, rsi
    r12 = v3827;

    // 0x141215b45: xor r12, r14
    r12 = v3985;

    // 0x141215b4c: mov rdx, r12
    rdx = v4007;

    // 0x141215b53: mov rbx, r12
    rbx = v4007;

    // 0x141215b65: xor rbx, r12
    rbx = v4007;

    // 0x141215b79: mov rdx, rsi
    rdx = v3827;

    // 0x141215b7c: xor rdx, r12
    rdx = v4062;

    // 0x141215b83: mov r14, rdx
    r14 = v4073;

    // 0x141215b8a: mov r11, rdx
    r11 = v4073;

    // 0x141215baa: xor r11, rdx
    r11 = v4073;

    // 0x141215bbe: mov rdx, rsi
    rdx = v3827;

    // 0x141215bc1: xor rdx, rbx
    rdx = v4137;

    // 0x141215bc8: mov rax, rdx
    rax = v4148;

    // 0x141215bcf: mov r12, rdx
    r12 = v4148;

    // 0x141215bed: xor r12, rdx
    r12 = v4148;

    // 0x141215c04: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3848;

    // 0x141215c14: mov r12, qword ptr [rbp - 0x80]
    r12 = v3033;

    // 0x141215c18: mov r9, r12
    r9 = v4252;

    // 0x141215c2b: mov rax, rsi
    rax = v3827;

    // 0x141215c32: mov rdi, rsi
    rdi = v3827;

    // 0x141215c89: sub r15, rcx
    r15 = v4417;

    // 0x141215cad: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3898;

    // 0x141215cb5: mov rsi, rax
    rsi = v4478;

    // 0x141215cb8: add rcx, rdx
    rcx = v4435;

    // 0x141215ccc: mov r11, qword ptr [rbp - 0x20]
    r11 = v2832;

    // 0x141215d04: sub rax, rdi
    rax = v4563;

    // 0x141215d07: mov r13, rdi
    r13 = v4571;

    // 0x141215d22: add r15, rdx
    r15 = v4587;

    // 0x141215d40: mov rdx, rcx
    rdx = v4637;

    // 0x141215d64: add r14, rcx
    r14 = v4667;

    // 0x141215d96: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3241;

    // 0x141215d9d: mov rdi, r12
    rdi = v4738;

    // 0x141215da0: xor rdi, r10
    rdi = v4736;

    // 0x141215da7: mov rsi, rdi
    rsi = v4749;

    // 0x141215db7: mov rax, rdi
    rax = v4749;

    // 0x141215dd1: mov r8, r12
    r8 = v4738;

    // 0x141215dd4: xor r8, rdi
    r8 = v4806;

    // 0x141215ddb: mov rsi, r8
    rsi = v4817;

    // 0x141215de2: mov r9, r8
    r9 = v4817;

    // 0x141215dfd: mov r11, r12
    r11 = v4738;

    // 0x141215e00: xor r11, r10
    r11 = v4854;

    // 0x141215e07: mov rsi, r11
    rsi = v4865;

    // 0x141215e0e: mov rbx, r11
    rbx = v4865;

    // 0x141215e29: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3013;

    // 0x141215e2d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4488;

    // 0x141215e40: add r13, rsi
    r13 = v4939;

    // 0x141215e9a: mov r10, r12
    r10 = v4738;

    // 0x141215e9d: xor r10, rdi
    r10 = v5054;

    // 0x141215ea4: mov rsi, r10
    rsi = v5065;

    // 0x141215eab: mov r11, r10
    r11 = v5065;

    // 0x141215eef: mov r10, r12
    r10 = v4738;

    // 0x141215ef2: xor r10, r8
    r10 = v5161;

    // 0x141215ef9: mov rsi, r10
    rsi = v5172;

    // 0x141215f00: mov r11, r10
    r11 = v5172;

    // 0x141215f35: mov rax, rcx
    rax = v5260;

    // 0x141215f42: mov r11, r12
    r11 = v4738;

    // 0x141215f45: xor r11, r10
    r11 = v5264;

    // 0x141215f4c: mov rsi, r11
    rsi = v5275;

    // 0x141215f53: mov r15, qword ptr [rbp - 0x38]
    r15 = v2980;

    // 0x141215f60: mov r8, r11
    r8 = v5275;

    // 0x141215f6f: mov r9, rax
    r9 = v5327;

    // 0x141215f83: mov rbx, r12
    rbx = v4738;

    // 0x141215f86: xor rbx, rdi
    rbx = v5347;

    // 0x141215f8d: mov rsi, rbx
    rsi = v5358;

    // 0x141215f94: mov rax, rbx
    rax = v5358;

    // 0x141215fbc: mov r10, r12
    r10 = v4738;

    // 0x141215fbf: xor r10, rdi
    r10 = v5420;

    // 0x141215fc6: mov rsi, r10
    rsi = v5431;

    // 0x141215fcd: mov r11, r10
    r11 = v5431;

    // 0x141216002: mov r9, qword ptr [rbp - 0x50]
    r9 = v2815;

    // 0x141216016: sub rdi, r13
    rdi = v5515;

    // 0x141216021: imul rdi, r8
    rdi = v5517;

    // 0x141216038: mov r10, r12
    r10 = v4738;

    // 0x14121603b: xor r10, r8
    r10 = v5558;

    // 0x141216042: mov rsi, r10
    rsi = v5569;

    // 0x141216049: mov r11, r10
    r11 = v5569;

    // 0x14121607b: mov r9, rsi
    r9 = v5636;

    // 0x14121608f: xor r12, r8
    r12 = v5656;

    // 0x141216096: mov rsi, r12
    rsi = v5665;

    // 0x14121609d: mov rbx, r12
    rbx = v5665;

    // 0x1412160a7: shr rbx, cl
    rbx = v5682;

    // 0x1412160bb: add rdi, r13
    rdi = v5538;

    // 0x1412160be: mov rcx, rbx
    rcx = v5709;

    // 0x1412160d5: add rax, rdi
    rax = v5727;

    // 0x1412160e2: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3228;

    // 0x1412160e9: mov r10, rbx
    r10 = v5769;

    // 0x1412160ec: xor r10, rdi
    r10 = t14;

    // 0x1412160ef: imul r10, rdi
    r10 = t15;

    // 0x1412160f3: mov rsi, r10
    rsi = v5780;

    // 0x1412160f6: shr rsi, 0x3c
    rsi = t16;

    // 0x141216103: mov r8, r10
    r8 = v5780;

    // 0x141216108: shr r8, cl
    r8 = t17;

    // 0x14121610b: mov ecx, esi
    rcx = t18;

    // 0x14121610d: shr r8, cl
    r8 = t19;

    // 0x141216110: xor r8, r10
    r8 = t20;

    // 0x14121611d: mov r11, rbx
    r11 = v5769;

    // 0x141216120: mov r12, rbx
    r12 = v5769;

    // 0x141216123: xor r11, r10
    r11 = t21;

    // 0x141216126: imul r11, r10
    r11 = t22;

    // 0x14121612a: mov rsi, r11
    rsi = v5851;

    // 0x14121612d: shr rsi, 0x3c
    rsi = t23;

    // 0x141216131: mov rbx, r11
    rbx = v5851;

    // 0x141216136: shr rbx, cl
    rbx = t24;

    // 0x141216139: mov ecx, esi
    rcx = t25;

    // 0x14121613b: shr rbx, cl
    rbx = t26;

    // 0x14121613e: imul r8, rdi
    r8 = t27;

    // 0x141216142: xor rbx, r11
    rbx = t28;

    // 0x141216145: imul rbx, r10
    rbx = t29;

    // 0x141216149: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3795;

    // 0x14121616e: xor r8, rbx
    r8 = t30;

    // 0x14121617b: xor r10, r8
    r10 = t31;

    // 0x14121618c: mov r11, r12
    r11 = v5842;

    // 0x14121618f: xor r11, r8
    r11 = t32;

    // 0x141216192: imul r11, r8
    r11 = t33;

    // 0x141216196: mov rsi, r11
    rsi = v5980;

    // 0x141216199: shr rsi, 0x3c
    rsi = t34;

    // 0x14121619d: mov r15, r11
    r15 = v5980;

    // 0x1412161a2: shr r15, cl
    r15 = t35;

    // 0x1412161a5: mov ecx, esi
    rcx = t36;

    // 0x1412161a7: shr r15, cl
    r15 = t37;

    // 0x1412161aa: xor r15, r11
    r15 = t38;

    // 0x1412161ad: imul r15, r8
    r15 = t39;

    // 0x1412161b1: xor r15, rbx
    r15 = t40;

    // 0x1412161be: xor rcx, r15
    rcx = t41;

    // 0x1412161c5: or rcx, r10
    rcx = t42;

    // 0x1412161c8: sete r8b
    r8 = t43;

    // 0x1412161d6: mov r11, r12
    r11 = v5842;

    // 0x1412161d9: xor r11, r10
    r11 = t44;

    // 0x1412161dc: imul r11, r10
    r11 = t45;

    // 0x1412161e0: mov rsi, r11
    rsi = v6065;

    // 0x1412161e3: shr rsi, 0x3c
    rsi = t46;

    // 0x1412161e7: mov r15, r11
    r15 = v6065;

    // 0x1412161ec: shr r15, cl
    r15 = t47;

    // 0x1412161ef: mov ecx, esi
    rcx = t48;

    // 0x1412161f1: shr r15, cl
    r15 = t49;

    // 0x1412161f7: xor r15, r11
    r15 = t50;

    // 0x1412161fa: imul r15, r10
    r15 = t51;

    // 0x1412161fe: xor r15, rbx
    r15 = t52;

    // 0x141216218: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4237;

    // 0x14121621c: lea rcx, [rdi + rcx]
    rcx = v6141;

    // 0x141216220: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4924;

    // 0x141216228: sete r13b
    r13 = t53;

    // 0x14121623a: mov r11, r12
    r11 = v5842;

    // 0x14121623d: xor r11, r10
    r11 = t54;

    // 0x141216240: imul r11, r10
    r11 = t55;

    // 0x141216244: mov rsi, r11
    rsi = v6168;

    // 0x141216247: shr rsi, 0x3c
    rsi = t56;

    // 0x14121624b: mov r15, r11
    r15 = v6168;

    // 0x141216250: shr r15, cl
    r15 = t57;

    // 0x141216253: mov ecx, esi
    rcx = t58;

    // 0x141216255: shr r15, cl
    r15 = t59;

    // 0x141216263: xor r15, r11
    r15 = t60;

    // 0x141216266: imul r15, r10
    r15 = t61;

    // 0x14121626a: xor r15, rbx
    r15 = t62;

    // 0x141216274: mov rcx, r15
    rcx = v6233;

    // 0x141216277: sub rcx, rax
    rcx = t63;

    // 0x14121627a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5934;

    // 0x14121627e: sub rcx, rdi
    rcx = v6253;

    // 0x14121628b: add r15, rcx
    r15 = t64;

    // 0x141216298: mov rsi, r9
    rsi = v6149;

    // 0x14121629b: mov r10, r9
    r10 = v6149;

    // 0x14121629e: xor r10, r8
    r10 = v6281;

    // 0x1412162a5: mov rdx, r10
    rdx = v6294;

    // 0x1412162ac: mov r14, r10
    r14 = v6294;

    // 0x1412162af: mov r12b, byte ptr [rbp - 0x68]
    r12 = t65;

    // 0x1412162b3: mov ecx, r12d
    rcx = t66;

    // 0x1412162be: xor r14, r10
    r14 = v6294;

    // 0x1412162cb: mov r11, r9
    r11 = v6149;

    // 0x1412162ce: xor r11, r10
    r11 = v6337;

    // 0x1412162d5: mov rdx, r11
    rdx = v6348;

    // 0x1412162dc: mov rbx, r11
    rbx = v6348;

    // 0x1412162df: mov ecx, r12d
    rcx = t67;

    // 0x1412162ee: xor rbx, r11
    rbx = v6348;

    // 0x1412162f9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3013;

    // 0x141216300: lea r13, [rax + rdi]
    r13 = v5759;

    // 0x141216304: add r13, r15
    r13 = v6410;

    // 0x141216348: mov r11, rsi
    r11 = v6283;

    // 0x14121634b: xor r11, r8
    r11 = v6470;

    // 0x141216352: mov rdx, r11
    rdx = v6492;

    // 0x141216359: mov rbx, r11
    rbx = v6492;

    // 0x14121635c: mov ecx, r12d
    rcx = t68;

    // 0x141216367: xor rbx, r11
    rbx = v6492;

    // 0x141216390: xor rsi, rdi
    rsi = v6560;

    // 0x141216397: mov rdx, rsi
    rdx = v6569;

    // 0x14121639e: mov rbx, rsi
    rbx = v6569;

    // 0x1412163a1: mov ecx, r12d
    rcx = t69;

    // 0x1412163ac: xor rbx, rsi
    rbx = v6569;

    // 0x1412163d3: add rax, qword ptr [rbp - 0x28]
    rax = v6644;

    // 0x1412163d7: add rax, r15
    rax = v6652;

    // 0x1412163da: add r13, r10
    r13 = v6412;

    // 0x1412163dd: add rax, r10
    rax = v6660;

    // 0x141216409: add rdx, r13
    rdx = v6686;

    // 0x141216410: mov rax, qword ptr [rbp - 0xb0]
    rax = v5327;

    // 0x141216417: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3137;

    // 0x14121643b: add r15, rcx
    r15 = v6761;

    // 0x14121643e: mov rax, r13
    rax = v6775;

    // 0x141216441: sub rax, rcx
    rax = t70;

    // 0x14121644b: mov rax, qword ptr [rbp - 0xb8]
    rax = v5636;

    // 0x141216452: or rax, qword ptr [rbp - 0x58]
    rax = v5525;

    // 0x14121645f: mov r8, qword ptr [rbp - 0x78]
    r8 = v3189;

    // 0x141216463: mov edx, r8d
    rdx = t71;

    // 0x141216466: and edx, ecx
    rdx = t72;

    // 0x14121646d: mov eax, r8d
    rax = t73;

    // 0x141216470: and eax, esi
    rax = t74;

    // 0x141216472: add eax, eax
    rax = t75;

    // 0x141216474: add esi, r8d
    rsi = t76;

    // 0x141216477: and esi, ecx
    rsi = t77;

    // 0x141216479: neg eax
    rax = t78;

    // 0x14121647b: lea r9d, [r8 + rax]
    r9 = t79;

    // 0x14121647f: add r9d, 0x73382
    r9 = t80;

    // 0x141216486: and r9d, ecx
    r9 = t81;

    // 0x141216489: mov rax, r8
    rax = v6830;

    // 0x14121648c: shr rax, 0x15
    rax = t82;

    // 0x141216490: mov r11d, eax
    r11 = t83;

    // 0x141216493: and r11d, ecx
    r11 = t84;

    // 0x141216496: mov rcx, r8
    rcx = v6830;

    // 0x141216499: shr rcx, 0x14
    rcx = t85;

    // 0x14121649d: and ecx, 0x116530
    rcx = t86;

    // 0x1412164a9: seta r10b
    r10 = t87;

    // 0x1412164af: adc eax, 0x8b298
    rax = t88;

    // 0x1412164b4: mov edx, eax
    rdx = t88;

    // 0x1412164b6: sub edx, ecx
    rdx = t89;

    // 0x1412164b8: sub edx, r10d
    rdx = t90;

    // 0x1412164bb: mov esi, edx
    rsi = t90;

    // 0x1412164bd: shl rdx, 0x15
    rdx = t91;

    // 0x1412164c1: or r9, rdx
    r9 = t92;

    // 0x1412164c9: and esi, edx
    rsi = t93;

    // 0x1412164cb: mov r14, r8
    r14 = v6830;

    // 0x1412164ce: shr r14, 0x2a
    r14 = t94;

    // 0x1412164d2: mov r12d, r14d
    r12 = t95;

    // 0x1412164d5: and r12d, edx
    r12 = t96;

    // 0x1412164d8: shr r8, 0x29
    r8 = t97;

    // 0x1412164dc: and r8d, 0x1f4b3a
    r8 = t98;

    // 0x1412164e3: and eax, edx
    rax = t99;

    // 0x1412164e9: seta bl
    rbx = t100;

    // 0x1412164ec: or ecx, r10d
    rcx = t101;

    // 0x1412164ef: neg ecx
    rcx = t102;

    // 0x1412164f9: sete dil
    rdi = t103;

    // 0x1412164fd: mov ecx, edi
    rcx = t104;

    // 0x1412164ff: and ecx, r10d
    rcx = t105;

    // 0x141216502: or ecx, ebx
    rcx = t106;

    // 0x141216507: mov rax, qword ptr [rbp - 0xf0]
    rax = v4941;

    // 0x14121650e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4960;

    // 0x14121651d: adc r14d, 0x1fa59d
    r14 = t107;

    // 0x14121652b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4717;

    // 0x14121652f: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4975;

    // 0x141216544: and rax, r9
    rax = t108;

    // 0x141216547: mov r9d, r14d
    r9 = t107;

    // 0x14121654a: sub r9d, r8d
    r9 = t109;

    // 0x14121654d: sub r9d, ecx
    r9 = t110;

    // 0x141216550: mov esi, r9d
    rsi = t110;

    // 0x141216553: shl r9, 0x2a
    r9 = t111;

    // 0x141216557: or rax, r9
    rax = t112;

    // 0x14121655a: mov r11, qword ptr [rbp - 0x78]
    r11 = v3189;

    // 0x14121655e: mov rdx, r11
    rdx = v7236;

    // 0x141216561: shr rdx, 0x3e
    rdx = t113;

    // 0x141216565: shr r11, 0x3f
    r11 = t114;

    // 0x141216569: xor r11d, edx
    r11 = t115;

    // 0x141216571: and esi, edx
    rsi = t116;

    // 0x141216573: and r14d, edx
    r14 = t117;

    // 0x141216579: seta r9b
    r9 = t118;

    // 0x14121657d: xor r9b, r11b
    r9 = t119;

    // 0x141216580: and dil, r10b
    rdi = t120;

    // 0x141216583: or bl, dil
    rbx = t121;

    // 0x141216586: or ecx, r8d
    rcx = t122;

    // 0x141216589: neg ecx
    rcx = t123;

    // 0x141216591: sete cl
    rcx = t124;

    // 0x141216594: and cl, bl
    rcx = t125;

    // 0x141216599: seta dl
    rdx = t126;

    // 0x14121659c: or dl, cl
    rdx = t127;

    // 0x14121659e: xor dl, r9b
    rdx = t128;

    // 0x1412165a1: movzx ecx, dl
    rcx = t129;

    // 0x1412165a4: shl rcx, 0x3f
    rcx = t130;

    // 0x1412165a8: btr rax, 0x3f
    rax = t131;

    // 0x1412165ad: add rax, rcx
    rax = t132;

    // 0x1412165b0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2980;

    // 0x1412165ba: mov r10, qword ptr [rbp - 0x98]
    r10 = v6283;

    // 0x1412165c1: mov rdx, r10
    rdx = v7407;

    // 0x1412165c7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6789;

    // 0x1412165ce: add rax, rcx
    rax = t133;

    // 0x1412165d1: add rdx, rcx
    rdx = v7418;

    // 0x1412165d4: mov r8, qword ptr [rbp - 0x40]
    r8 = v6810;

    // 0x1412165d8: imul rax, r8
    rax = v7420;

    // 0x1412165dc: add r15, rax
    r15 = t134;

    // 0x1412165df: sub r13, rax
    r13 = t135;

    // 0x1412165e2: sub rdx, rax
    rdx = t136;

    // 0x1412165e5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6204;

    // 0x1412165e9: or rcx, qword ptr [rbp - 0x50]
    rcx = v5921;

    // 0x1412165ed: mov rax, r13
    rax = v7450;

    // 0x1412165f4: mov rbx, rcx
    rbx = v7468;

    // 0x1412165f7: add r15, rax
    r15 = v7442;

    // 0x1412165fa: sub rdx, rax
    rdx = v7458;

    // 0x1412165fd: sub r13, rax
    r13 = v7450;

    // 0x141216600: mov r9, qword ptr [rbp - 0x10]
    r9 = v6430;

    // 0x141216608: add r15, rdx
    r15 = v7483;

    // 0x14121660b: sub r13, rdx
    r13 = v7499;

    // 0x14121660e: mov r11, qword ptr [rbp - 0x18]
    r11 = v6710;

    // 0x141216616: add r13, r15
    r13 = v7513;

    // 0x141216619: mov r12, r13
    r12 = v7535;

    // 0x14121661c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5132;

    // 0x14121662a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5041;

    // 0x14121663f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3150;

    // 0x141216643: imul rdi, rcx
    rdi = t137;

    // 0x141216652: or rdx, rbx
    rdx = v7573;

    // 0x141216655: imul rdx, rcx
    rdx = v7567;

    // 0x141216663: mov rax, rdx
    rax = v7609;

    // 0x141216666: imul rax, r8
    rax = t138;

    // 0x14121666a: add rax, rdi
    rax = t139;

    // 0x14121666d: imul rdx, rsi
    rdx = t140;

    // 0x141216675: imul rsi, rcx
    rsi = t141;

    // 0x141216679: imul rcx, r8
    rcx = t142;

    // 0x14121667d: add rsi, qword ptr [rbp - 0xd0]
    rsi = t143;

    // 0x141216684: add rsi, rdx
    rsi = t144;

    // 0x141216687: add rcx, rdx
    rcx = t145;

    // 0x14121668e: add rax, rsi
    rax = v7621;

    // 0x141216691: sub rcx, rsi
    rcx = v7659;

    // 0x141216698: add rcx, rax
    rcx = v7671;

    // 0x14121669f: mov r8, r10
    r8 = v7407;

    // 0x1412166a5: mov r9, qword ptr [rbp - 0x130]
    r9 = v3163;

    // 0x1412166b7: mov r15, qword ptr [rbp - 0x128]
    r15 = v3670;

    // 0x1412166d3: mov r8, r9
    r8 = v7714;

    // 0x1412166d6: mov r13, r9
    r13 = v7714;

    // 0x1412166dd: mov r9, r10
    r9 = v7407;

    // 0x1412166e0: mov r11, r10
    r11 = v7407;

    // 0x141216719: or rdx, r10
    rdx = v7888;

    // 0x14121671c: lea rax, [r15 + r13]
    rax = v7776;

    // 0x141216724: mov r10, r11
    r10 = v7787;

    // 0x14121674e: mov r14, qword ptr [rbp - 0x120]
    r14 = v2673;

    // 0x141216755: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6740;

    // 0x141216760: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7691;

    // 0x1412167a3: or r9, rdx
    r9 = v8101;

    // 0x1412167a6: mov rdx, r9
    rdx = v8108;

    // 0x1412167ac: mov r10, qword ptr [rbp - 0x10]
    r10 = v6430;

    // 0x1412167b4: add rax, rdx
    rax = v7902;

    // 0x1412167b7: add rdx, r15
    rdx = v7745;

    // 0x1412167bd: mov r15, qword ptr [rbp - 0x18]
    r15 = v6710;

    // 0x1412167c5: add rdx, rax
    rdx = v8131;

    // 0x1412167cc: mov al, byte ptr [rbp - 2]
    rax = t146;

    // 0x1412167cf: mov r12b, byte ptr [rbp - 6]
    r12 = t147;

    // 0x1412167d3: or al, r12b
    rax = t148;

    // 0x1412167dd: or dil, byte ptr [rbp - 1]
    rdi = t149;

    // 0x1412167e1: or dil, al
    rdi = t150;

    // 0x1412167e4: mov r8, qword ptr [rbp - 0x148]
    r8 = v3176;

    // 0x1412167eb: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3827;

    // 0x1412167f2: sub r8, rcx
    r8 = v8209;

    // 0x1412167f5: mov rax, qword ptr [rbp - 0x38]
    rax = v2980;

    // 0x141216804: and dil, bl
    rdi = t151;

    // 0x141216807: or r15, r10
    r15 = v8125;

    // 0x14121680a: mov rdx, r10
    rdx = v8125;

    // 0x14121680d: movzx eax, dil
    rax = t152;

    // 0x141216811: or rax, r15
    rax = v8259;

    // 0x141216818: mov rdi, r8
    rdi = v8213;

    // 0x14121681b: imul rdi, rax
    rdi = t153;

    // 0x14121681f: add rdi, rcx
    rdi = v8281;

    // 0x141216822: mov rcx, r14
    rcx = v7978;

    // 0x141216829: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3189;

    // 0x14121682d: mov r8, qword ptr [rbp - 0x140]
    r8 = v3595;

    // 0x141216834: sub rdi, r8
    rdi = v8306;

    // 0x141216837: imul rdi, rax
    rdi = t154;

    // 0x14121683b: add rdi, r8
    rdi = v8318;

    // 0x14121684f: mov r14, qword ptr [rbp - 0x158]
    r14 = v3215;

    // 0x141216856: sub r14, rdi
    r14 = v8345;

    // 0x14121685e: mov r13, qword ptr [rbp - 0x160]
    r13 = v3202;

    // 0x141216865: sbb r13, r8
    r13 = v8357;

    // 0x141216868: mov al, byte ptr [rbp - 4]
    rax = t155;

    // 0x14121686b: or al, byte ptr [rbp - 3]
    rax = t155;

    // 0x14121686e: or al, byte ptr [rbp - 5]
    rax = t155;

    // 0x141216871: and al, byte ptr [rbp - 0x60]
    rax = t156;

    // 0x14121687f: mov al, byte ptr [rbp - 1]
    rax = t157;

    // 0x141216882: or al, r12b
    rax = t158;

    // 0x141216885: or r11b, byte ptr [rbp - 2]
    r11 = t159;

    // 0x141216889: or r11b, al
    r11 = t160;

    // 0x14121688c: and r11b, bl
    r11 = t161;

    // 0x141216891: or bl, r11b
    rbx = t161;

    // 0x141216894: movzx r11d, bl
    r11 = t162;

    // 0x141216898: or r10, r11
    r10 = v8440;

    // 0x14121689b: mov r11, r13
    r11 = v8359;

    // 0x1412168a6: add r10, rdi
    r10 = v8343;

    // 0x1412168ba: mov r12, rcx
    r12 = v8293;

    // 0x1412168c1: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3228;

    // 0x1412168c8: sub rdi, r9
    rdi = v8506;

    // 0x1412168d2: or rsi, qword ptr [rbp - 0x18]
    rsi = v8518;

    // 0x1412168d6: imul rsi, rdi
    rsi = v8508;

    // 0x1412168da: add rsi, r9
    rsi = v8532;

    // 0x1412168f2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3241;

    // 0x1412168fd: mov rax, qword ptr [rbp - 0x20]
    rax = v7573;

    // 0x14121690f: mov r9, rax
    r9 = v8567;

    // 0x141216916: add r9, r8
    r9 = v8561;

    // 0x14121692b: add rdi, rax
    rdi = v8587;

    // 0x141216932: add rsi, rax
    rsi = v8587;

    // 0x141216935: mov r14, qword ptr [rbp - 0x70]
    r14 = v7481;

    // 0x14121693d: add r9, rdi
    r9 = v8619;

    // 0x141216940: sub rsi, rdi
    rsi = v8609;

    // 0x141216947: add rsi, r9
    rsi = v8623;

    // 0x141216951: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3254;

    // 0x141216958: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3732;

    // 0x14121695f: sub rsi, rdi
    rsi = v8662;

    // 0x141216962: mov rax, qword ptr [rbp - 0x30]
    rax = v8261;

    // 0x141216966: imul rsi, rax
    rsi = t163;

    // 0x14121696a: add rsi, rdi
    rsi = v8676;

    // 0x141216974: mov r10, qword ptr [rbp - 0x180]
    r10 = v3267;

    // 0x14121697b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6283;

    // 0x141216982: sub rdi, r10
    rdi = t164;

    // 0x141216989: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3827;

    // 0x141216990: sub rsi, r10
    rsi = t164;

    // 0x141216993: sub rsi, rdi
    rsi = v8717;

    // 0x141216996: add rdi, r10
    rdi = v8699;

    // 0x14121699d: add rsi, rdi
    rsi = v8733;

    // 0x1412169aa: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3280;

    // 0x1412169b1: sub rsi, rdi
    rsi = t165;

    // 0x1412169b4: mov r13, qword ptr [rbp - 0x40]
    r13 = v6810;

    // 0x1412169b8: imul rsi, r13
    rsi = v8768;

    // 0x1412169bc: mov r8, qword ptr [rbp - 0x168]
    r8 = v3467;

    // 0x1412169c3: sub r8, rdi
    r8 = t165;

    // 0x1412169c6: sub r8, rsi
    r8 = t166;

    // 0x1412169cd: add r8, rsi
    r8 = v8778;

    // 0x1412169d0: add rdi, r8
    rdi = t167;

    // 0x1412169d3: neg r8
    r8 = t168;

    // 0x1412169da: add r8, rdi
    r8 = v8812;

    // 0x1412169e4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3293;

    // 0x1412169eb: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3531;

    // 0x1412169f2: sub rdx, rsi
    rdx = v8851;

    // 0x1412169f5: imul rdx, rax
    rdx = t169;

    // 0x1412169f9: add rdx, rsi
    rdx = v8863;

    // 0x141216a0d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3124;

    // 0x141216a17: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5327;

    // 0x141216a3e: mov rbx, qword ptr [rbp - 0x190]
    rbx = v3306;

    // 0x141216a65: add rdi, rbx
    rdi = v8916;

    // 0x141216a68: mov rsi, r9
    rsi = v8930;

    // 0x141216a6b: sub rsi, rbx
    rsi = t170;

    // 0x141216a6e: add r10, rsi
    r10 = t171;

    // 0x141216a71: imul r10, r13
    r10 = v8952;

    // 0x141216a75: add rdi, r10
    rdi = t172;

    // 0x141216a78: sub r9, r10
    r9 = t173;

    // 0x141216a7b: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7152;

    // 0x141216a7f: add rsi, rbx
    rsi = v8944;

    // 0x141216a82: sub rsi, r10
    rsi = t174;

    // 0x141216a85: mov r10, r9
    r10 = v8972;

    // 0x141216a8c: add rdi, r10
    rdi = v8964;

    // 0x141216a8f: sub rsi, r10
    rsi = v8990;

    // 0x141216a92: sub r9, r10
    r9 = v8972;

    // 0x141216a95: mov r15, qword ptr [rbp - 0x10]
    r15 = v6430;

    // 0x141216a9d: add rdi, rsi
    rdi = v9004;

    // 0x141216aa0: sub r9, rsi
    r9 = v9020;

    // 0x141216aa3: mov r10, qword ptr [rbp - 0x18]
    r10 = v6710;

    // 0x141216aab: add r9, rdi
    r9 = v9034;

    // 0x141216ab5: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5709;

    // 0x141216abc: sub rcx, r8
    rcx = v9075;

    // 0x141216acc: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5636;

    // 0x141216ad7: add rsi, r8
    rsi = v8900;

    // 0x141216ada: mov r9, r11
    r9 = v8888;

    // 0x141216add: lea rdi, [r11 + rsi]
    rdi = v8888;

    // 0x141216af5: add rsi, r8
    rsi = v9131;

    // 0x141216af8: add r8, rdi
    r8 = v9111;

    // 0x141216b0f: mov r11, r10
    r11 = v9050;

    // 0x141216b12: add rdi, rsi
    rdi = v9153;

    // 0x141216b46: add rsi, rdi
    rsi = v9217;

    // 0x141216b51: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3033;

    // 0x141216b55: add rax, rsi
    rax = v9238;

    // 0x141216b58: mov r10, qword ptr [rbp - 0x138]
    r10 = v4990;

    // 0x141216b74: add rsi, qword ptr [rbp - 0x110]
    rsi = t175;

    // 0x141216b7b: sub rsi, rdi
    rsi = v9272;

    // 0x141216b88: add r8, rsi
    r8 = t176;

    // 0x141216b90: mov rsi, r10
    rsi = v9248;

    // 0x141216b96: add rsi, rdi
    rsi = v9304;

    // 0x141216b99: mov rdi, rsi
    rdi = v9312;

    // 0x141216ba9: add rsi, r8
    rsi = v9324;

    // 0x141216bbe: add rsi, rdx
    rsi = v9351;

    // 0x141216bc1: imul rsi, qword ptr [rbp - 0x58]
    rsi = v9353;

    // 0x141216bda: sub rdx, rdi
    rdx = v9365;

    // 0x141216bee: sub rdx, r8
    rdx = v9387;

    // 0x141216c02: sub rdx, rcx
    rdx = v9409;

    // 0x141216c0c: add rax, rdi
    rax = v9443;

    // 0x141216c0f: add rax, r8
    rax = v9451;

    // 0x141216c12: add rax, rcx
    rax = v9459;

    // 0x141216c15: add rax, rdx
    rax = v9467;

    // 0x141216c30: pop rbp
    rbp = v2057;

    // 0x14046a81a: mov rsp, r12
    rsp = v8497;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7543;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8004;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8161;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8285;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8322;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8536;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8643;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8680;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8745;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8832;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8867;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9056;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400558f4: mov rax, rcx
    rax = v9527;

    // 0x1400558f7: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140055901: mov r9, rcx
    r9 = v9527;

    // 0x140055904: imul r9, r8
    r9 = t177;

    // 0x140055908: mov r10, r9
    r10 = v9643;

    // 0x14005590b: shr r10, 0x20
    r10 = t178;

    // 0x14005590f: mov rcx, r9
    rcx = v9643;

    // 0x140055912: shr rcx, 0x3c
    rcx = t179;

    // 0x140055916: shr r10, cl
    r10 = t180;

    // 0x140055919: xor r10, r9
    r10 = t181;

    // 0x14005591c: imul r10, r8
    r10 = t182;

    // 0x140055920: xor r10, rax
    r10 = t183;

    // 0x140055923: mov bl, byte ptr [rdx + 8]
    rbx = t184;

    // 0x140055926: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140055939: imul rdx, r10
    rdx = t185;

    // 0x140055947: xor rcx, rax
    rcx = t186;

    // 0x14005594a: xor rcx, rdx
    rcx = t187;

    // 0x140055957: imul rax, r10
    rax = t188;

    // 0x140055962: sub rdx, rax
    rdx = t189;

    // 0x140055965: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x140421c4a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412d2bac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412d2bbd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412156b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412156e3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4ccbd79edd5a43e;

    // 0x1412156e9: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2815;

    // 0x1412156fa: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2832;

    // 0x141215729: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe7e3ab97e8d94559;

    // 0x14121572f: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x14121573e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe7e3ab97e8d9455a;

    // 0x141215784: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xbc633b785c1d921b;

    // 0x141215798: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xbc633b785c1d921c;

    // 0x1412157c4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3033;

    // 0x141215808: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x13;
    *(uint8_t*)0x7fff001fed5e = 0xab;
    *(uint8_t*)0x7fff001fed5d = 0x2b;
    *(uint8_t*)0x7fff001fed5c = 0xb9;
    *(uint8_t*)0x7fff001fed5b = 0x9d;
    *(uint8_t*)0x7fff001fed5a = 0x69;
    *(uint8_t*)0x7fff001fed59 = 0xe;
    *(uint64_t*)0x7fff001fed58 = v3124;

    // 0x141215814: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t274;
    *(uint8_t*)0x7fff001fedf6 = t275;
    *(uint8_t*)0x7fff001fedf5 = t276;
    *(uint8_t*)0x7fff001fedf4 = t277;
    *(uint8_t*)0x7fff001fedf3 = t278;
    *(uint8_t*)0x7fff001fedf2 = t279;
    *(uint8_t*)0x7fff001fedf1 = t280;
    *(uint64_t*)0x7fff001fedf0 = v3137;

    // 0x14121581d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t281;
    *(uint8_t*)0x7fff001fee06 = t282;
    *(uint8_t*)0x7fff001fee05 = t283;
    *(uint8_t*)0x7fff001fee04 = t284;
    *(uint8_t*)0x7fff001fee03 = t285;
    *(uint8_t*)0x7fff001fee02 = t286;
    *(uint8_t*)0x7fff001fee01 = t287;
    *(uint64_t*)0x7fff001fee00 = v3150;

    // 0x141215826: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3163;

    // 0x141215832: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t288;
    *(uint8_t*)0x7fff001fecee = t289;
    *(uint8_t*)0x7fff001feced = t290;
    *(uint8_t*)0x7fff001fecec = t291;
    *(uint8_t*)0x7fff001feceb = t292;
    *(uint8_t*)0x7fff001fecea = t293;
    *(uint8_t*)0x7fff001fece9 = t294;
    *(uint64_t*)0x7fff001fece8 = v3176;

    // 0x141215841: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t295;
    *(uint8_t*)0x7fff001fedbe = t296;
    *(uint8_t*)0x7fff001fedbd = t297;
    *(uint8_t*)0x7fff001fedbc = t298;
    *(uint8_t*)0x7fff001fedbb = t299;
    *(uint8_t*)0x7fff001fedba = t300;
    *(uint8_t*)0x7fff001fedb9 = t301;
    *(uint64_t*)0x7fff001fedb8 = v3189;

    // 0x14121584d: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3202;

    // 0x14121585c: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3215;

    // 0x14121586b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t302;
    *(uint8_t*)0x7fff001fed96 = t303;
    *(uint8_t*)0x7fff001fed95 = t304;
    *(uint8_t*)0x7fff001fed94 = t305;
    *(uint8_t*)0x7fff001fed93 = t306;
    *(uint8_t*)0x7fff001fed92 = t307;
    *(uint8_t*)0x7fff001fed91 = t308;
    *(uint64_t*)0x7fff001fed90 = v3228;

    // 0x14121587a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3241;

    // 0x141215889: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t309;
    *(uint8_t*)0x7fff001fecbe = t310;
    *(uint8_t*)0x7fff001fecbd = t311;
    *(uint8_t*)0x7fff001fecbc = t312;
    *(uint8_t*)0x7fff001fecbb = t313;
    *(uint8_t*)0x7fff001fecba = t314;
    *(uint8_t*)0x7fff001fecb9 = t315;
    *(uint64_t*)0x7fff001fecb8 = v3254;

    // 0x141215898: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t316;
    *(uint8_t*)0x7fff001fecb6 = t317;
    *(uint8_t*)0x7fff001fecb5 = t318;
    *(uint8_t*)0x7fff001fecb4 = t319;
    *(uint8_t*)0x7fff001fecb3 = t320;
    *(uint8_t*)0x7fff001fecb2 = t321;
    *(uint8_t*)0x7fff001fecb1 = t322;
    *(uint64_t*)0x7fff001fecb0 = v3267;

    // 0x1412158a7: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t323;
    *(uint8_t*)0x7fff001fecae = t324;
    *(uint8_t*)0x7fff001fecad = t325;
    *(uint8_t*)0x7fff001fecac = t326;
    *(uint8_t*)0x7fff001fecab = t327;
    *(uint8_t*)0x7fff001fecaa = t328;
    *(uint8_t*)0x7fff001feca9 = t329;
    *(uint64_t*)0x7fff001feca8 = v3280;

    // 0x1412158b6: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t330;
    *(uint8_t*)0x7fff001fed66 = t331;
    *(uint8_t*)0x7fff001fed65 = t332;
    *(uint8_t*)0x7fff001fed64 = t333;
    *(uint8_t*)0x7fff001fed63 = t334;
    *(uint8_t*)0x7fff001fed62 = t335;
    *(uint8_t*)0x7fff001fed61 = t336;
    *(uint64_t*)0x7fff001fed60 = v3293;

    // 0x1412158c5: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t337;
    *(uint8_t*)0x7fff001feca6 = t338;
    *(uint8_t*)0x7fff001feca5 = t339;
    *(uint8_t*)0x7fff001feca4 = t340;
    *(uint8_t*)0x7fff001feca3 = t341;
    *(uint8_t*)0x7fff001feca2 = t342;
    *(uint8_t*)0x7fff001feca1 = t343;
    *(uint64_t*)0x7fff001feca0 = v3306;

    // 0x1412158cc: mov qword ptr [rdx + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x58;
    *(uint64_t*)0x7fff001ff008 = v3094;

    // 0x1412158f3: mov eax, ebx
    *(bytes<0>*)<sym> = t344;

    // 0x1412158f8: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3013;

    // 0x141215953: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3467;

    // 0x141215992: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3531;

    // 0x1412159d1: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3595;

    // 0x1412159ff: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141215a14: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3670;

    // 0x141215a50: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3732;

    // 0x141215ac7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3848;

    // 0x141215af6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3898;

    // 0x141215b3b: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141215c08: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3795;

    // 0x141215c10: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4237;

    // 0x141215c3c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3827;

    // 0x141215c4f: cmp ebx, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x141215c59: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141215cbb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4488;

    // 0x141215d1b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4486;

    // 0x141215d71: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xa1;
    *(uint8_t*)0x7fff001fedfe = 0x4a;
    *(uint8_t*)0x7fff001fedfd = 0x3e;
    *(uint8_t*)0x7fff001fedfc = 0xb4;
    *(uint8_t*)0x7fff001fedfb = 0xfa;
    *(uint8_t*)0x7fff001fedfa = 0x5;
    *(uint8_t*)0x7fff001fedf9 = 0x73;
    *(uint64_t*)0x7fff001fedf8 = v2980;

    // 0x141215d88: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4717;

    // 0x141215e35: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4924;

    // 0x141215e43: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xed;
    *(uint64_t*)0x7fff001fed40 = v4941;

    // 0x141215e4e: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4960;

    // 0x141215e59: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4975;

    // 0x141215e63: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x2f;
    *(uint8_t*)0x7fff001fecfe = 0x50;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0x34;
    *(uint8_t*)0x7fff001fecfb = 0x3;
    *(uint8_t*)0x7fff001fecfa = 0x6d;
    *(uint8_t*)0x7fff001fecf9 = 0xfa;
    *(uint64_t*)0x7fff001fecf8 = v4990;

    // 0x141215e8c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5041;

    // 0x141215ed5: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5132;

    // 0x141215f25: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcc9e3276f2214e3d;

    // 0x141215f2b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5247;

    // 0x141215f72: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5327;

    // 0x14121601d: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5525;

    // 0x14121606a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcbe16579a6e3db5e;

    // 0x14121607e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5636;

    // 0x1412160b4: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x32;
    *(uint8_t*)0x7fff001fed1e = 0x85;
    *(uint8_t*)0x7fff001fed1d = 0x3e;
    *(uint8_t*)0x7fff001fed1c = 0xaf;
    *(uint8_t*)0x7fff001fed1b = 0x4f;
    *(uint8_t*)0x7fff001fed1a = 0xf7;
    *(uint8_t*)0x7fff001fed19 = 0x7f;
    *(uint64_t*)0x7fff001fed18 = v5709;

    // 0x14121610b: mov ecx, esi
    *(bytes<0>*)<sym> = t345;

    // 0x141216139: mov ecx, esi
    *(bytes<0>*)<sym> = t346;

    // 0x141216162: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5921;

    // 0x14121616a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5934;

    // 0x14121617e: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = t347;
    *(uint8_t*)0x7fff001fee2a = t347;

    // 0x1412161a5: mov ecx, esi
    *(bytes<0>*)<sym> = t348;

    // 0x1412161c1: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t349;
    *(uint8_t*)0x7fff001fee2e = t349;

    // 0x1412161ef: mov ecx, esi
    *(bytes<0>*)<sym> = t350;

    // 0x14121620e: cmp r15, rcx
    *(bytes<0>*)<sym> = t351;

    // 0x14121622c: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t352;
    *(uint8_t*)0x7fff001fee2f = t352;

    // 0x141216253: mov ecx, esi
    *(bytes<0>*)<sym> = t353;

    // 0x14121625f: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6204;

    // 0x14121626d: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t354;
    *(uint8_t*)0x7fff001fed26 = t355;
    *(uint8_t*)0x7fff001fed25 = t356;
    *(uint8_t*)0x7fff001fed24 = t357;
    *(uint8_t*)0x7fff001fed23 = t358;
    *(uint8_t*)0x7fff001fed22 = t359;
    *(uint8_t*)0x7fff001fed21 = t360;
    *(uint64_t*)0x7fff001fed20 = v6233;

    // 0x1412162b3: mov ecx, r12d
    *(bytes<0>*)<sym> = t361;

    // 0x1412162df: mov ecx, r12d
    *(bytes<0>*)<sym> = t361;

    // 0x141216317: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6430;

    // 0x14121632c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9badaede27548d50;

    // 0x141216333: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x141216341: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6283;

    // 0x14121635c: mov ecx, r12d
    *(bytes<0>*)<sym> = t361;

    // 0x14121637b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb6cccf2cf352e1d4;

    // 0x141216382: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1412163a1: mov ecx, r12d
    *(bytes<0>*)<sym> = t361;

    // 0x1412163c3: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x6dd1705a669a9f45;

    // 0x1412163c9: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1412163fe: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6710;

    // 0x14121640c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xfa;
    *(uint8_t*)0x7fff001fee0e = 0x2;
    *(uint8_t*)0x7fff001fee0d = 0xc;
    *(uint8_t*)0x7fff001fee0c = 0x49;
    *(uint8_t*)0x7fff001fee0b = 0x47;
    *(uint8_t*)0x7fff001fee0a = 0xaa;
    *(uint8_t*)0x7fff001fee09 = 0x1e;
    *(uint64_t*)0x7fff001fee08 = v6740;

    // 0x141216444: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t362;
    *(uint8_t*)0x7fff001fed56 = t363;
    *(uint8_t*)0x7fff001fed55 = t364;
    *(uint8_t*)0x7fff001fed54 = t365;
    *(uint8_t*)0x7fff001fed53 = t366;
    *(uint8_t*)0x7fff001fed52 = t367;
    *(uint8_t*)0x7fff001fed51 = t368;
    *(uint64_t*)0x7fff001fed50 = v6789;

    // 0x141216456: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6810;

    // 0x141216463: mov edx, r8d
    *(bytes<0>*)<sym> = t369;

    // 0x141216466: and edx, ecx
    *(bytes<0>*)<sym> = t370;

    // 0x14121646d: mov eax, r8d
    *(bytes<0>*)<sym> = t369;

    // 0x141216470: and eax, esi
    *(bytes<0>*)<sym> = t371;

    // 0x141216472: add eax, eax
    *(bytes<0>*)<sym> = t372;

    // 0x141216474: add esi, r8d
    *(bytes<0>*)<sym> = t373;

    // 0x141216477: and esi, ecx
    *(bytes<0>*)<sym> = t374;

    // 0x141216479: neg eax
    *(bytes<0>*)<sym> = t375;

    // 0x14121647b: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t376;

    // 0x14121647f: add r9d, 0x73382
    *(bytes<0>*)<sym> = t377;

    // 0x141216486: and r9d, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x141216490: mov r11d, eax
    *(bytes<0>*)<sym> = t379;

    // 0x141216493: and r11d, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x14121649d: and ecx, 0x116530
    *(bytes<0>*)<sym> = t381;

    // 0x1412164a6: cmp r9d, esi
    *(bytes<0>*)<sym> = t382;

    // 0x1412164ad: cmp esi, edx
    *(bytes<0>*)<sym> = t383;

    // 0x1412164af: adc eax, 0x8b298
    *(bytes<0>*)<sym> = t384;

    // 0x1412164b6: sub edx, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x1412164b8: sub edx, r10d
    *(bytes<0>*)<sym> = t386;

    // 0x1412164c9: and esi, edx
    *(bytes<0>*)<sym> = t387;

    // 0x1412164d2: mov r12d, r14d
    *(bytes<0>*)<sym> = t388;

    // 0x1412164d5: and r12d, edx
    *(bytes<0>*)<sym> = t389;

    // 0x1412164dc: and r8d, 0x1f4b3a
    *(bytes<0>*)<sym> = t390;

    // 0x1412164e3: and eax, edx
    *(bytes<0>*)<sym> = t391;

    // 0x1412164e7: cmp esi, eax
    *(bytes<0>*)<sym> = t392;

    // 0x1412164ec: or ecx, r10d
    *(bytes<0>*)<sym> = t393;

    // 0x1412164ef: neg ecx
    *(bytes<0>*)<sym> = t394;

    // 0x1412164f3: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t395;

    // 0x1412164fd: mov ecx, edi
    *(bytes<0>*)<sym> = t396;

    // 0x1412164ff: and ecx, r10d
    *(bytes<0>*)<sym> = t397;

    // 0x141216502: or ecx, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x141216504: cmp eax, r11d
    *(bytes<0>*)<sym> = t399;

    // 0x141216519: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7152;

    // 0x14121651d: adc r14d, 0x1fa59d
    *(bytes<0>*)<sym> = t400;

    // 0x141216536: mov qword ptr [r11 + rax], rsi
    *(uint8_t*)0x7fff001feda7 = 0x4f;
    *(uint8_t*)0x7fff001feda6 = 0xb0;
    *(uint8_t*)0x7fff001feda5 = 0x12;
    *(uint8_t*)0x7fff001feda4 = 0x8c;
    *(uint8_t*)0x7fff001feda3 = 0x5c;
    *(uint8_t*)0x7fff001feda2 = 0xab;
    *(uint8_t*)0x7fff001feda1 = 0x7;
    *(uint64_t*)0x7fff001feda0 = v7176;

    // 0x14121654a: sub r9d, r8d
    *(bytes<0>*)<sym> = t401;

    // 0x14121654d: sub r9d, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x141216569: xor r11d, edx
    *(bytes<0>*)<sym> = t403;

    // 0x141216571: and esi, edx
    *(bytes<0>*)<sym> = t404;

    // 0x141216573: and r14d, edx
    *(bytes<0>*)<sym> = t405;

    // 0x141216576: cmp r12d, r14d
    *(bytes<0>*)<sym> = t406;

    // 0x141216586: or ecx, r8d
    *(bytes<0>*)<sym> = t407;

    // 0x141216589: neg ecx
    *(bytes<0>*)<sym> = t408;

    // 0x14121658b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t409;

    // 0x141216596: cmp esi, r14d
    *(bytes<0>*)<sym> = t410;

    // 0x1412165a1: movzx ecx, dl
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x14121664a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7573;

    // 0x14121664e: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7481;

    // 0x14121669b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t413;
    *(uint8_t*)0x7fff001fee06 = t414;
    *(uint8_t*)0x7fff001fee05 = t415;
    *(uint8_t*)0x7fff001fee04 = t416;
    *(uint8_t*)0x7fff001fee03 = t417;
    *(uint8_t*)0x7fff001fee02 = t418;
    *(uint8_t*)0x7fff001fee01 = t419;
    *(uint64_t*)0x7fff001fee00 = v7691;

    // 0x1412166f5: cmp edi, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1412166fd: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141216731: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xfffd0000;

    // 0x14121673a: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x14121674b: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xfffd0000;

    // 0x141216759: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = 0xfa;
    *(uint8_t*)0x7fff001fee46 = 0x2;
    *(uint8_t*)0x7fff001fee45 = 0xc;
    *(uint8_t*)0x7fff001fee44 = 0x49;
    *(uint8_t*)0x7fff001fee43 = 0x47;
    *(uint8_t*)0x7fff001fee42 = 0xaa;
    *(uint8_t*)0x7fff001fee41 = 0x1e;
    *(uint64_t*)0x7fff001fee40 = v7980;

    // 0x14121675c: mov qword ptr [r14 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t420;
    *(uint8_t*)0x7fff001fee4e = t421;
    *(uint8_t*)0x7fff001fee4d = t422;
    *(uint8_t*)0x7fff001fee4c = t423;
    *(uint8_t*)0x7fff001fee4b = t424;
    *(uint8_t*)0x7fff001fee4a = t425;
    *(uint8_t*)0x7fff001fee49 = t426;
    *(uint64_t*)0x7fff001fee48 = v7543;

    // 0x141216764: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t427;
    *(uint8_t*)0x7fff001fee76 = t428;
    *(uint8_t*)0x7fff001fee75 = t429;
    *(uint8_t*)0x7fff001fee74 = t430;
    *(uint8_t*)0x7fff001fee73 = t431;
    *(uint8_t*)0x7fff001fee72 = t432;
    *(uint8_t*)0x7fff001fee71 = t433;
    *(uint64_t*)0x7fff001fee70 = v8004;

    // 0x141216771: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ffd0000;

    // 0x1412167c8: mov qword ptr [r14 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8161;

    // 0x14121680d: movzx eax, dil
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x141216814: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t436;
    *(uint8_t*)0x7fff001fee06 = t437;
    *(uint8_t*)0x7fff001fee05 = t438;
    *(uint8_t*)0x7fff001fee04 = t439;
    *(uint8_t*)0x7fff001fee03 = t440;
    *(uint8_t*)0x7fff001fee02 = t441;
    *(uint8_t*)0x7fff001fee01 = t442;
    *(uint64_t*)0x7fff001fee00 = v8261;

    // 0x141216825: mov qword ptr [r14 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t443;
    *(uint8_t*)0x7fff001fee96 = t444;
    *(uint8_t*)0x7fff001fee95 = t445;
    *(uint8_t*)0x7fff001fee94 = t446;
    *(uint8_t*)0x7fff001fee93 = t447;
    *(uint8_t*)0x7fff001fee92 = t448;
    *(uint8_t*)0x7fff001fee91 = t449;
    *(uint64_t*)0x7fff001fee90 = v8285;

    // 0x14121683e: mov qword ptr [r14 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t450;
    *(uint8_t*)0x7fff001feece = t451;
    *(uint8_t*)0x7fff001feecd = t452;
    *(uint8_t*)0x7fff001feecc = t453;
    *(uint8_t*)0x7fff001feecb = t454;
    *(uint8_t*)0x7fff001feeca = t455;
    *(uint8_t*)0x7fff001feec9 = t456;
    *(uint64_t*)0x7fff001feec8 = v8322;

    // 0x141216894: movzx r11d, bl
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x1412168ac: mov qword ptr [rcx + 0xd8], r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8459;

    // 0x1412168b3: mov qword ptr [rcx + 0xe0], r11
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8467;

    // 0x1412168dd: mov qword ptr [rcx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t459;
    *(uint8_t*)0x7fff001fef2e = t460;
    *(uint8_t*)0x7fff001fef2d = t461;
    *(uint8_t*)0x7fff001fef2c = t462;
    *(uint8_t*)0x7fff001fef2b = t463;
    *(uint8_t*)0x7fff001fef2a = t464;
    *(uint8_t*)0x7fff001fef29 = t465;
    *(uint64_t*)0x7fff001fef28 = v8536;

    // 0x14121694a: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8643;

    // 0x14121696d: mov qword ptr [rcx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t466;
    *(uint8_t*)0x7fff001fef3e = t467;
    *(uint8_t*)0x7fff001fef3d = t468;
    *(uint8_t*)0x7fff001fef3c = t469;
    *(uint8_t*)0x7fff001fef3b = t470;
    *(uint8_t*)0x7fff001fef3a = t471;
    *(uint8_t*)0x7fff001fef39 = t472;
    *(uint64_t*)0x7fff001fef38 = v8680;

    // 0x1412169a0: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t473;
    *(uint8_t*)0x7fff001fef46 = t474;
    *(uint8_t*)0x7fff001fef45 = t475;
    *(uint8_t*)0x7fff001fef44 = t476;
    *(uint8_t*)0x7fff001fef43 = t477;
    *(uint8_t*)0x7fff001fef42 = t478;
    *(uint8_t*)0x7fff001fef41 = t479;
    *(uint64_t*)0x7fff001fef40 = v8745;

    // 0x1412169dd: mov qword ptr [rcx + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t480;
    *(uint8_t*)0x7fff001fef96 = t481;
    *(uint8_t*)0x7fff001fef95 = t482;
    *(uint8_t*)0x7fff001fef94 = t483;
    *(uint8_t*)0x7fff001fef93 = t484;
    *(uint8_t*)0x7fff001fef92 = t485;
    *(uint8_t*)0x7fff001fef91 = t486;
    *(uint64_t*)0x7fff001fef90 = v8832;

    // 0x1412169fc: mov qword ptr [rcx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t487;
    *(uint8_t*)0x7fff001fef9e = t488;
    *(uint8_t*)0x7fff001fef9d = t489;
    *(uint8_t*)0x7fff001fef9c = t490;
    *(uint8_t*)0x7fff001fef9b = t491;
    *(uint8_t*)0x7fff001fef9a = t492;
    *(uint8_t*)0x7fff001fef99 = t493;
    *(uint64_t*)0x7fff001fef98 = v8867;

    // 0x141216aae: mov qword ptr [rcx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v9056;

    // 0x141216b15: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x4e;
    *(uint8_t*)0x7fff001fefde = 0x85;
    *(uint8_t*)0x7fff001fefdd = 0x81;
    *(uint8_t*)0x7fff001fefdc = 0xcf;
    *(uint8_t*)0x7fff001fefdb = 0xf6;
    *(uint8_t*)0x7fff001fefda = 0xa2;
    *(uint8_t*)0x7fff001fefd9 = 0x6a;
    *(uint64_t*)0x7fff001fefd8 = v9175;

    // 0x141216b49: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xa7;
    *(uint8_t*)0x7fff001fefe6 = 0xc7;
    *(uint8_t*)0x7fff001fefe5 = 0xb3;
    *(uint8_t*)0x7fff001fefe4 = 0xd1;
    *(uint8_t*)0x7fff001fefe3 = 0x61;
    *(uint8_t*)0x7fff001fefe2 = 0xe4;
    *(uint8_t*)0x7fff001fefe1 = 0xc0;
    *(uint64_t*)0x7fff001fefe0 = v9219;

    // 0x141216bac: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v9332;

    // 0x14046a81d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x14046a822;

    // 0x14046a82a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x14046a82e;

    // 0x1400558ee: push rsi
    *(uint8_t*)0x7fff001feff7 = t501;
    *(uint8_t*)0x7fff001feff6 = t502;
    *(uint8_t*)0x7fff001feff5 = t503;
    *(uint8_t*)0x7fff001feff4 = t504;
    *(uint8_t*)0x7fff001feff3 = t505;
    *(uint8_t*)0x7fff001feff2 = t506;
    *(uint8_t*)0x7fff001feff1 = t507;
    *(uint64_t*)0x7fff001feff0 = v9547;

    // 0x1400558ef: push rbx
    *(uint8_t*)0x7fff001fefef = t508;
    *(uint8_t*)0x7fff001fefee = t509;
    *(uint8_t*)0x7fff001fefed = t510;
    *(uint8_t*)0x7fff001fefec = t511;
    *(uint8_t*)0x7fff001fefeb = t512;
    *(uint8_t*)0x7fff001fefea = t513;
    *(uint8_t*)0x7fff001fefe9 = t514;
    *(uint64_t*)0x7fff001fefe8 = v9577;

    // 0x140055965: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x5;
    *(uint8_t*)0x7fff001fefb9 = 0x59;
    *(uint64_t*)0x7fff001fefb8 = 0x140055967;

    // 0x5717fa01526bdccf: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t515;
    *(uint8_t*)0x76aa288b8ac41d91 = t515;

    // 0x5717fa01526bdcd1: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t516;
    *(uint8_t*)0x76aa288b8ac41d91 = t516;

    // 0x5717fa01526bdcd3: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t517;
    *(uint8_t*)0x76aa288b8ac41d91 = t517;

    // 0x5717fa01526bdcd5: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t518;
    *(uint8_t*)0x76aa288b8ac41d91 = t518;

    // 0x5717fa01526bdcd7: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t519;
    *(uint8_t*)0x76aa288b8ac41d91 = t519;

    // 0x5717fa01526bdcd9: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t520;
    *(uint8_t*)0x76aa288b8ac41d91 = t520;

    // 0x5717fa01526bdcdb: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t521;
    *(uint8_t*)0x76aa288b8ac41d91 = t521;

    // 0x5717fa01526bdcdd: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t522;
    *(uint8_t*)0x76aa288b8ac41d91 = t522;

    // 0x5717fa01526bdcdf: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t523;
    *(uint8_t*)0x76aa288b8ac41d91 = t523;

    // 0x5717fa01526bdce1: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t524;
    *(uint8_t*)0x76aa288b8ac41d91 = t524;

    // 0x5717fa01526bdce3: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t525;
    *(uint8_t*)0x76aa288b8ac41d91 = t525;

    // 0x5717fa01526bdce5: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t526;
    *(uint8_t*)0x76aa288b8ac41d91 = t526;

    // 0x5717fa01526bdce7: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t527;
    *(uint8_t*)0x76aa288b8ac41d91 = t527;

    // 0x5717fa01526bdce9: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t528;
    *(uint8_t*)0x76aa288b8ac41d91 = t528;

    // 0x5717fa01526bdceb: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t529;
    *(uint8_t*)0x76aa288b8ac41d91 = t529;

    // 0x5717fa01526bdced: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t530;
    *(uint8_t*)0x76aa288b8ac41d91 = t530;

    // 0x5717fa01526bdcef: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t531;
    *(uint8_t*)0x76aa288b8ac41d91 = t531;

    // 0x5717fa01526bdcf1: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t532;
    *(uint8_t*)0x76aa288b8ac41d91 = t532;

    // 0x5717fa01526bdcf3: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t533;
    *(uint8_t*)0x76aa288b8ac41d91 = t533;

    // 0x5717fa01526bdcf5: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t534;
    *(uint8_t*)0x76aa288b8ac41d91 = t534;

    // 0x5717fa01526bdcf7: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t535;
    *(uint8_t*)0x76aa288b8ac41d91 = t535;

    // 0x5717fa01526bdcf9: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t536;
    *(uint8_t*)0x76aa288b8ac41d91 = t536;

    // 0x5717fa01526bdcfb: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t537;
    *(uint8_t*)0x76aa288b8ac41d91 = t537;

    // 0x5717fa01526bdcfd: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t538;
    *(uint8_t*)0x76aa288b8ac41d91 = t538;

    // 0x5717fa01526bdcff: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t539;
    *(uint8_t*)0x76aa288b8ac41d91 = t539;

    // 0x5717fa01526bdd01: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t540;
    *(uint8_t*)0x76aa288b8ac41d91 = t540;

    // 0x5717fa01526bdd03: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t541;
    *(uint8_t*)0x76aa288b8ac41d91 = t541;

    // 0x5717fa01526bdd05: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t542;
    *(uint8_t*)0x76aa288b8ac41d91 = t542;

    // 0x5717fa01526bdd07: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t543;
    *(uint8_t*)0x76aa288b8ac41d91 = t543;

    // 0x5717fa01526bdd09: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t544;
    *(uint8_t*)0x76aa288b8ac41d91 = t544;

    // 0x5717fa01526bdd0b: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t545;
    *(uint8_t*)0x76aa288b8ac41d91 = t545;

    // 0x5717fa01526bdd0d: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t546;
    *(uint8_t*)0x76aa288b8ac41d91 = t546;

    // 0x5717fa01526bdd0f: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t547;
    *(uint8_t*)0x76aa288b8ac41d91 = t547;

    // 0x5717fa01526bdd11: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t548;
    *(uint8_t*)0x76aa288b8ac41d91 = t548;

    // 0x5717fa01526bdd13: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t549;
    *(uint8_t*)0x76aa288b8ac41d91 = t549;

    // 0x5717fa01526bdd15: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t550;
    *(uint8_t*)0x76aa288b8ac41d91 = t550;

    // 0x5717fa01526bdd17: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t551;
    *(uint8_t*)0x76aa288b8ac41d91 = t551;

    // 0x5717fa01526bdd19: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t552;
    *(uint8_t*)0x76aa288b8ac41d91 = t552;

    // 0x5717fa01526bdd1b: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t553;
    *(uint8_t*)0x76aa288b8ac41d91 = t553;

    // 0x5717fa01526bdd1d: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t554;
    *(uint8_t*)0x76aa288b8ac41d91 = t554;

    // 0x5717fa01526bdd1f: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t555;
    *(uint8_t*)0x76aa288b8ac41d91 = t555;

    // 0x5717fa01526bdd21: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t556;
    *(uint8_t*)0x76aa288b8ac41d91 = t556;

    // 0x5717fa01526bdd23: add byte ptr [rax], al
    *(uint8_t*)0x76aa288b8ac41d91 = t557;
    *(uint8_t*)0x76aa288b8ac41d91 = t557;
```
