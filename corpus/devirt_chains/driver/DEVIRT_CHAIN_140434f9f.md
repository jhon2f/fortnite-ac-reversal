# Devirtualized pseudocode — chain driver_140434f9f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434f9f` |
| seed | `0xbd6029a412272171` |
| insns_emulated | `3878` |
| expected_insns | `1214` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a1c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1169 |
| raw mem_writes | 6472 |
| stmts after lifting | 2595 |
| constant-only writes before fold | 1351 |
| constant-only writes after fold  | 1351 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 728 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a1e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2801)
    t3 = (v2809 >> 0x1b)
    t4 = concat(0x0, ((v2829 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2837)
    t6 = (v2846 << 0x1b)
    t7 = (v2802 | v2848)
    t8 = (v2862 >> 0x36)
    t9 = concat(0x0, ((v2896 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2900)
   t11 = zext<?>(v2908)
   t12 = (v2909 << 0x36)
   t13 = (v2855 & v2924)
   t14 = (v2926 | v2917)
   t15 = (v2993 + v2864)
   t16 = (v3000 - v2933)
   t17 = (v3016 + v3008)
   t18 = (v3077 - v2933)
   t19 = (v2933 + v3026)
   t20 = (v3079 - v3026)
   t21 = zext<?>(v3920)
   t22 = zext<?>(v3925)
   t23 = (v3933 >> 0x1e)
   t24 = concat(0x0, ((v3951 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v3959)
   t26 = (v3968 << 0x1e)
   t27 = (v3926 | v3970)
   t28 = (v3918 >> 0x3c)
   t29 = concat(extract<63:8>(v3970), ((v3996 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, (((v3951 == 1) ? 0x1 : 0x0) & ((v3996 == 1) ? 0x1 : 0x0)))
   t31 = concat(0x0, ((((v3951 == 1) ? 0x1 : 0x0) & ((v3996 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3984)))
   t32 = zext<?>(v4016)
   t33 = (v4017 << 0x3c)
   t34 = (v3977 & v4026)
   t35 = (v4028 | v4019)
   t36 = (v4061 + v4035)
   t37 = (v4069 - v3785)
   t38 = (v5557 ^ v5553)
   t39 = (v5559 * v5553)
   t40 = (v5570 >> 0x3c)
   t41 = (v5579 >> 0x20)
   t42 = (v5581 >> (zext<64>(extract<7:0>(v5572)) & 0x3f))
   t43 = (v5588 ^ v5566)
   t44 = (v5605 * v5553)
   t45 = (v5618 ^ v5616)
   t46 = (v5620 * v5616)
   t47 = (v5631 >> 0x3c)
   t48 = (v5640 >> 0x20)
   t49 = (v5642 >> (zext<64>(extract<7:0>(v5633)) & 0x3f))
   t50 = (v5649 ^ v5627)
   t51 = (v5656 * v5616)
   t52 = (v5663 ^ v5612)
   t53 = (v5676 ^ v5674)
   t54 = (v5680 * v5674)
   t55 = (v5691 >> 0x3c)
   t56 = (v5700 >> 0x20)
   t57 = (v5702 >> (zext<64>(extract<7:0>(v5693)) & 0x3f))
   t58 = (v5716 ^ v5667)
   t59 = (v5709 ^ v5687)
   t60 = (v5725 * v5674)
   t61 = (v5732 ^ v5612)
   t62 = (v5743 ^ v5736)
   t63 = (v5745 | v5718)
   t64 = concat(extract<63:8>(v5812), ((v5817 == 1) ? 0x1 : 0x0))
   t65 = concat(extract<63:8>(v5812), 0x0)
   t66 = (v5830 ^ v5828)
   t67 = (v5834 * v5828)
   t68 = (v5845 >> 0x3c)
   t69 = (v5854 >> 0x20)
   t70 = (v5856 >> (zext<64>(extract<7:0>(v5847)) & 0x3f))
   t71 = (v5863 ^ v5841)
   t72 = (v5870 * v5828)
   t73 = (v5877 ^ v5612)
   t74 = concat(0x0, ((v5896 == 1) ? 0x1 : 0x0))
   t75 = (v5832 ^ v5917)
   t76 = (v5919 * v5917)
   t77 = (v5930 >> 0x3c)
   t78 = (v5939 >> 0x20)
   t79 = (v5941 >> (zext<64>(extract<7:0>(v5932)) & 0x3f))
   t80 = (v5948 ^ v5926)
   t81 = (v5955 * v5917)
   t82 = (v5962 ^ v5612)
   t83 = (v5984 - v5145)
   t84 = (v6018 + v6010)
   t85 = -(v6180)
   t86 = (v6176 + v6196)
   t87 = (v6142 - v6200)
   t88 = (v6216 - v6180)
   t89 = (v6218 - v6196)
   t90 = (v6196 + v6180)
   t91 = (v6357 * v3159)
   t92 = zext<?>(v6363)
   t93 = zext<?>(v6368)
   t94 = zext<?>(v6376)
   t95 = zext<?>(v6385)
   t96 = zext<?>(v6390)
   t97 = (v6399 >> 0x1a)
   t98 = (v6408 >> 0x1a)
   t99 = zext<?>(v6417)
  t100 = zext<?>(v6425)
  t101 = zext<?>(v6430)
  t102 = zext<?>(v6438)
  t103 = zext<?>(v6446)
  t104 = (v6454 >> 0x1b)
  t105 = (v6463 >> 0x1b)
  t106 = zext<?>(v6472)
  t107 = zext<?>(v6475)
  t108 = zext<?>(v6483)
  t109 = concat(0x0, (((~(v6501) & ~(v6505)) == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, (((~(v6518) & ~(v6522)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v6526)
  t112 = zext<?>(v6537)
  t113 = zext<?>(v6546)
  t114 = (v6547 << 0x1b)
  t115 = (v6447 | v6557)
  t116 = (v6571 >> 0x35)
  t117 = (v6580 >> 0x35)
  t118 = zext<?>(v6589)
  t119 = zext<?>(v6597)
  t120 = zext<?>(v6605)
  t121 = (v6613 >> 0x36)
  t122 = (v6622 >> 0x36)
  t123 = concat(0x0, (((~(v6640) & ~(v6644)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6648)
  t125 = concat(0x0, ((v6669 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v6673)
  t127 = zext<?>(v6681)
  t128 = concat(0x0, (((~(v6698) & ~(v6702)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v6706)
  t130 = zext<?>(v6715)
  t131 = concat(0x0, ((v6736 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v6740)
  t133 = zext<?>(v6748)
  t134 = zext<?>(v6756)
  t135 = zext<?>(v6765)
  t136 = zext<?>(v6774)
  t137 = zext<?>(v6783)
  t138 = (v6784 << 0x36)
  t139 = (v6564 & v6799)
  t140 = (v6801 | v6792)
  t141 = (v6815 - v6808)
  t142 = (v6833 - v6808)
  t143 = (v6829 + v6808)
  t144 = (v6835 - v6829)
  t145 = (v6827 - v6829)
  t146 = (v6843 + v6863)
  t147 = (v6875 - v6863)
  t148 = zext<?>(v7033)
  t149 = zext<?>(v7038)
  t150 = zext<?>(v7046)
  t151 = zext<?>(v7049)
  t152 = zext<?>(v7057)
  t153 = zext<?>(v7066)
  t154 = zext<?>(v7069)
  t155 = zext<?>(v7077)
  t156 = zext<?>(v7086)
  t157 = zext<?>(v7095)
  t158 = zext<?>(v7104)
  t159 = (v7112 >> 0x1e)
  t160 = zext<?>(v7121)
  t161 = zext<?>(v7124)
  t162 = (v7134 >> 0x1d)
  t163 = zext<?>(v7143)
  t164 = concat(0x0, (((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7176)
  t166 = zext<?>(v7187)
  t167 = zext<?>(v7196)
  t168 = (v7197 << 0x1e)
  t169 = (v7105 | v7207)
  t170 = zext<?>(v7221)
  t171 = zext<?>(v7229)
  t172 = (v7237 >> 0x3c)
  t173 = (v7246 >> 0x3b)
  t174 = concat(extract<63:8>(v7222), (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v7265)
  t176 = zext<?>(v7274)
  t177 = concat(extract<63:8>(v7275), ((v7288 == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, ((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7288 == 1) ? 0x1 : 0x0)))
  t179 = concat(0x0, (((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7288 == 1) ? 0x1 : 0x0)) | (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0)))
  t180 = concat(0x0, ((((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7288 == 1) ? 0x1 : 0x0)) | (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7248)))
  t181 = concat(extract<63:8>(v7239), (extract<7:0>(v7239) + zext<?>(v7316)))
  t182 = concat(extract<63:8>(v7239), ((extract<7:0>(v7239) + zext<?>(v7316)) - ((((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7288 == 1) ? 0x1 : 0x0)) | (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7248))))
  t183 = (v7214 & v7372)
  t184 = concat(extract<63:8>(v7239), (((extract<7:0>(v7239) + zext<?>(v7316)) - ((((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7288 == 1) ? 0x1 : 0x0)) | (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7248))) + 0x7))
  t185 = zext<?>(v7390)
  t186 = (v7391 << 0x3c)
  t187 = (v7374 | v7393)
  t188 = (v7416 * v7400)
  t189 = (v7422 * v7400)
  t190 = (v7424 + v6366)
  t191 = (v7456 + v7418)
  t192 = (v7503 * v7501)
  t193 = (v7505 + v6359)
  t194 = (v7517 * v4035)
  t195 = (v7523 * v7495)
  t196 = (v7519 + v7525)
  t197 = (v7497 * v7537)
  t198 = (v7543 * v7501)
  t199 = (v7529 + v7539)
  t200 = (v7545 + v7539)
  t201 = zext<?>(v7614)
  t202 = zext<?>(v7622)
  t203 = zext<?>(v7653)
  t204 = zext<?>(v7656)
  t205 = zext<?>(v7664)
  t206 = (v7688 >> 0x1b)
  t207 = zext<?>(v7697)
  t208 = zext<?>(v7700)
  t209 = zext<?>(v7735)
  t210 = zext<?>(v7743)
  t211 = concat(0x0, (((~(v7782) & ~(v7786)) == 1) ? 0x1 : 0x0))
  t212 = (v7612 >> 0x36)
  t213 = zext<?>(v7804)
  t214 = zext<?>(v7807)
  t215 = zext<?>(v7823)
  t216 = zext<?>(v7838)
  t217 = (v7832 << 0x1b)
  t218 = zext<?>(v7862)
  t219 = concat(0x0, (((~(v7942) & ~(v7946)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7950)
  t221 = zext<?>(v7959)
  t222 = concat(0x0, ((v7980 == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v7984)
  t224 = zext<?>(v7992)
  t225 = zext<?>(v8000)
  t226 = (v8001 << 0x36)
  t227 = (v7853 & v8016)
  t228 = (v8018 | v8009)
  t229 = (v8032 - v8025)
  t230 = concat(0x0, (((~(v8061) & ~(v8065)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v8069)
  t232 = (v8070 << 0x1b)
  t233 = zext<?>(v8096)
  t234 = zext<?>(v8104)
  t235 = zext<?>(v8113)
  t236 = concat(0x0, (((~(v8130) & ~(v8134)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v8138)
  t238 = concat(0x0, ((v8159 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v8163)
  t240 = zext<?>(v8171)
  t241 = concat(0x0, (((~(v8196) & ~(v8200)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v8284)
  t243 = zext<?>(v8292)
  t244 = (v8087 & v8301)
  t245 = (v8293 << 0x36)
  t246 = (v8303 | v8310)
  t247 = (v8317 - v8025)
  t248 = (v8046 + v8025)
  t249 = (v8324 - v8046)
  t250 = (v8034 - v8046)
  t251 = (v8332 + v8352)
  t252 = (v8342 - v8352)
  t253 = (v8512 & v8514)
  t254 = (v8516 + v8516)
  t255 = (v8514 + v8531)
  t256 = (v8533 - v8523)
  t257 = (v8535 & v8581)
  t258 = (v8590 >> 0x25)
  t259 = (v8514 >> 0x24)
  t260 = zext<?>(v8606)
  t261 = zext<?>(v8622)
  t262 = (v8537 & v8581)
  t263 = zext<?>(v8646)
  t264 = zext<?>(v8655)
  t265 = (v8656 << 0x25)
  t266 = (v8664 | v8631)
  t267 = (v8934 + v5966)
  t268 = (v9329 * v9327)
  t269 = (v9335 >> 0x20)
  t270 = (v9344 >> 0x3c)
  t271 = (v9337 >> (zext<64>(extract<7:0>(v9346)) & 0x3f))
  t272 = (v9353 ^ v9331)
  t273 = (v9362 * v9327)
  t274 = (v9369 ^ v9323)
  t275 = (v9325 << 0x30)
  t276 = (v9380 | v9219)
  t277 = (v9394 * v9373)
  t278 = -(v9396)
  t279 = (v9412 * v9373)
  t280 = (v9418 ^ v9323)
  t281 = (v9420 ^ v9414)
  t282 = (v9434 * v9373)
  t283 = (v9440 - v9436)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2050)
  t292 = extract<55:48>(v2050)
  t293 = extract<47:40>(v2050)
  t294 = extract<39:32>(v2050)
  t295 = extract<31:24>(v2050)
  t296 = extract<23:16>(v2050)
  t297 = extract<15:8>(v2050)
  t298 = extract<63:56>(v2054)
  t299 = extract<55:48>(v2054)
  t300 = extract<47:40>(v2054)
  t301 = extract<39:32>(v2054)
  t302 = extract<31:24>(v2054)
  t303 = extract<23:16>(v2054)
  t304 = extract<15:8>(v2054)
  t305 = extract<63:56>(v2058)
  t306 = extract<55:48>(v2058)
  t307 = extract<47:40>(v2058)
  t308 = extract<39:32>(v2058)
  t309 = extract<31:24>(v2058)
  t310 = extract<23:16>(v2058)
  t311 = extract<15:8>(v2058)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2051)
  t320 = extract<55:48>(v2051)
  t321 = extract<47:40>(v2051)
  t322 = extract<39:32>(v2051)
  t323 = extract<31:24>(v2051)
  t324 = extract<23:16>(v2051)
  t325 = extract<15:8>(v2051)
  t326 = extract<63:56>(v2053)
  t327 = extract<55:48>(v2053)
  t328 = extract<47:40>(v2053)
  t329 = extract<39:32>(v2053)
  t330 = extract<31:24>(v2053)
  t331 = extract<23:16>(v2053)
  t332 = extract<15:8>(v2053)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2057)
  t341 = extract<55:48>(v2057)
  t342 = extract<47:40>(v2057)
  t343 = extract<39:32>(v2057)
  t344 = extract<31:24>(v2057)
  t345 = extract<23:16>(v2057)
  t346 = extract<15:8>(v2057)
  t347 = extract<63:56>(v2403)
  t348 = extract<55:48>(v2403)
  t349 = extract<47:40>(v2403)
  t350 = extract<39:32>(v2403)
  t351 = extract<31:24>(v2403)
  t352 = extract<23:16>(v2403)
  t353 = extract<15:8>(v2403)
  t354 = extract<63:56>(v2059)
  t355 = extract<55:48>(v2059)
  t356 = extract<47:40>(v2059)
  t357 = extract<39:32>(v2059)
  t358 = extract<31:24>(v2059)
  t359 = extract<23:16>(v2059)
  t360 = extract<15:8>(v2059)
  t361 = extract<63:56>(v2049)
  t362 = extract<55:48>(v2049)
  t363 = extract<47:40>(v2049)
  t364 = extract<39:32>(v2049)
  t365 = extract<31:24>(v2049)
  t366 = extract<23:16>(v2049)
  t367 = extract<15:8>(v2049)
  t368 = extract<31:0>((0x58 + v2792))
  t369 = (v2796 & 0x7ffffff)
  t370 = (v2801 - 0x58)
  t371 = (extract<31:0>(v2813) + extract<31:0>(v2835))
  t372 = extract<63:56>(v2811)
  t373 = extract<55:48>(v2811)
  t374 = extract<47:40>(v2811)
  t375 = extract<39:32>(v2811)
  t376 = extract<31:24>(v2811)
  t377 = extract<23:16>(v2811)
  t378 = extract<15:8>(v2811)
  t379 = (v2837 & 0x7ffffff)
  t380 = (extract<31:0>(v2898) & extract<31:0>(v2835))
  t381 = (v2900 + extract<31:0>(v2877))
  t382 = extract<63:56>(v3103)
  t383 = extract<55:48>(v3103)
  t384 = extract<47:40>(v3103)
  t385 = extract<39:32>(v3103)
  t386 = extract<31:24>(v3103)
  t387 = extract<23:16>(v3103)
  t388 = extract<15:8>(v3103)
  t389 = extract<63:56>(v3120)
  t390 = extract<55:48>(v3120)
  t391 = extract<47:40>(v3120)
  t392 = extract<39:32>(v3120)
  t393 = extract<31:24>(v3120)
  t394 = extract<23:16>(v3120)
  t395 = extract<15:8>(v3120)
  t396 = extract<63:56>(v3146)
  t397 = extract<55:48>(v3146)
  t398 = extract<47:40>(v3146)
  t399 = extract<39:32>(v3146)
  t400 = extract<31:24>(v3146)
  t401 = extract<23:16>(v3146)
  t402 = extract<15:8>(v3146)
  t403 = extract<63:56>(v3159)
  t404 = extract<55:48>(v3159)
  t405 = extract<47:40>(v3159)
  t406 = extract<39:32>(v3159)
  t407 = extract<31:24>(v3159)
  t408 = extract<23:16>(v3159)
  t409 = extract<15:8>(v3159)
  t410 = extract<63:56>(v3187)
  t411 = extract<55:48>(v3187)
  t412 = extract<47:40>(v3187)
  t413 = extract<39:32>(v3187)
  t414 = extract<31:24>(v3187)
  t415 = extract<23:16>(v3187)
  t416 = extract<15:8>(v3187)
  t417 = extract<63:56>(v3213)
  t418 = extract<55:48>(v3213)
  t419 = extract<47:40>(v3213)
  t420 = extract<39:32>(v3213)
  t421 = extract<31:24>(v3213)
  t422 = extract<23:16>(v3213)
  t423 = extract<15:8>(v3213)
  t424 = extract<63:56>(v3226)
  t425 = extract<55:48>(v3226)
  t426 = extract<47:40>(v3226)
  t427 = extract<39:32>(v3226)
  t428 = extract<31:24>(v3226)
  t429 = extract<23:16>(v3226)
  t430 = extract<15:8>(v3226)
  t431 = extract<63:56>(v3239)
  t432 = extract<55:48>(v3239)
  t433 = extract<47:40>(v3239)
  t434 = extract<39:32>(v3239)
  t435 = extract<31:24>(v3239)
  t436 = extract<23:16>(v3239)
  t437 = extract<15:8>(v3239)
  t438 = extract<31:0>((v3918 + v3916))
  t439 = (v3920 & 0x3fffffff)
  t440 = (v3925 - 0xf0)
  t441 = (extract<31:0>(v3935) + extract<31:0>(v3957))
  t442 = (v3959 & 0x3fffffff)
  t443 = ((((v3951 == 1) ? 0x1 : 0x0) & ((v3996 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3984))
  t444 = zext<?>(v4015)
  t445 = extract<63:56>(v4035)
  t446 = extract<55:48>(v4035)
  t447 = extract<47:40>(v4035)
  t448 = extract<39:32>(v4035)
  t449 = extract<31:24>(v4035)
  t450 = extract<23:16>(v4035)
  t451 = extract<15:8>(v4035)
  t452 = (v5881 - v5888)
  t453 = extract<63:56>(v5966)
  t454 = extract<55:48>(v5966)
  t455 = extract<47:40>(v5966)
  t456 = extract<39:32>(v5966)
  t457 = extract<31:24>(v5966)
  t458 = extract<23:16>(v5966)
  t459 = extract<15:8>(v5966)
  t460 = extract<63:56>(v6336)
  t461 = extract<55:48>(v6336)
  t462 = extract<47:40>(v6336)
  t463 = extract<39:32>(v6336)
  t464 = extract<31:24>(v6336)
  t465 = extract<23:16>(v6336)
  t466 = extract<15:8>(v6336)
  t467 = extract<31:0>(v6359)
  t468 = (v6363 & extract<31:0>(v6366))
  t469 = (v6368 + v6368)
  t470 = extract<31:0>((v6359 + v6366))
  t471 = (v6385 - v6376)
  t472 = (extract<31:0>(v6401) & extract<31:0>(v6410))
  t473 = (v6425 & 0x7ffffff)
  t474 = (v6385 & 0x7ffffff)
  t475 = (v6390 & 0x7ffffff)
  t476 = extract<31:0>(v6465)
  t477 = (v6472 & 0x7ffffff)
  t478 = (extract<31:0>(v6465) + extract<31:0>(v6456))
  t479 = (v6430 - v6438)
  t480 = (v6446 - v6438)
  t481 = (v6483 + extract<31:0>(v6507))
  t482 = (v6526 - v6417)
  t483 = (v6537 - extract<31:0>(v6524))
  t484 = (extract<31:0>(v6573) & extract<31:0>(v6582))
  t485 = (v6526 & 0x7ffffff)
  t486 = (v6546 & 0x7ffffff)
  t487 = (v6475 - v6597)
  t488 = (extract<31:0>(v6456) + extract<31:0>(v6507))
  t489 = (v6648 & 0x7ffffff)
  t490 = (extract<31:0>(v6671) & extract<31:0>(v6507))
  t491 = (v6673 | extract<31:0>(v6646))
  t492 = (v6605 - v6597)
  t493 = (v6417 + extract<31:0>(v6524))
  t494 = -(v6706)
  t495 = (v6715 & 0x7ffffff)
  t496 = (extract<31:0>(v6738) & extract<31:0>(v6524))
  t497 = (v6740 | extract<31:0>(v6704))
  t498 = (v6748 + v6589)
  t499 = (extract<31:0>(v6624) + extract<31:0>(v6615))
  t500 = (v6765 + v6681)
  t501 = (v6774 - v6756)
  t502 = extract<63:56>(v6920)
  t503 = extract<55:48>(v6920)
  t504 = extract<47:40>(v6920)
  t505 = extract<39:32>(v6920)
  t506 = extract<31:24>(v6920)
  t507 = extract<23:16>(v6920)
  t508 = extract<15:8>(v6920)
  t509 = extract<31:0>(v6366)
  t510 = (v7033 & 0x3fffffff)
  t511 = (v7046 & 0x176a96b3)
  t512 = (v7049 + v7049)
  t513 = extract<31:0>((0x376a96b3 + v6366))
  t514 = (v7066 & 0x3fffffff)
  t515 = -(v7057)
  t516 = (v7077 + extract<31:0>(v6366))
  t517 = (v7086 + 0x376a96b3)
  t518 = (v7095 & 0x3fffffff)
  t519 = extract<31:0>(v7114)
  t520 = (v7121 & 0x3fffffff)
  t521 = (extract<31:0>(v7136) & 0x2d1db409)
  t522 = (v7104 - v7069)
  t523 = (v7069 - v7038)
  t524 = ((extract<31:0>(v7114) + 0x368eda04) + zext<?>(v7170))
  t525 = (v7176 - v7143)
  t526 = (v7187 - extract<31:0>(v7166))
  t527 = (v7196 & 0x3fffffff)
  t528 = (v7176 & 0x3fffffff)
  t529 = (v7221 - v7229)
  t530 = (v7143 + extract<31:0>(v7166))
  t531 = -(v7265)
  t532 = (v7274 & 0x3fffffff)
  t533 = (v7229 - v7124)
  t534 = (((extract<7:0>(v7239) + zext<?>(v7316)) - ((((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7288 == 1) ? 0x1 : 0x0)) | (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7248))) + 0x7)
  t535 = zext<?>(v7389)
  t536 = extract<63:56>(v7460)
  t537 = extract<55:48>(v7460)
  t538 = extract<47:40>(v7460)
  t539 = extract<39:32>(v7460)
  t540 = extract<31:24>(v7460)
  t541 = extract<23:16>(v7460)
  t542 = extract<15:8>(v7460)
  t543 = extract<63:56>(v7589)
  t544 = extract<55:48>(v7589)
  t545 = extract<47:40>(v7589)
  t546 = extract<39:32>(v7589)
  t547 = extract<31:24>(v7589)
  t548 = extract<23:16>(v7589)
  t549 = extract<15:8>(v7589)
  t550 = extract<31:0>(v7612)
  t551 = (v7653 & 0x7ffffff)
  t552 = (v7622 & 0x7ffffff)
  t553 = extract<31:24>(v7664)
  t554 = extract<23:16>(v7664)
  t555 = extract<15:8>(v7664)
  t556 = extract<31:0>(v7690)
  t557 = (v7697 & 0x7ffffff)
  t558 = -(v7664)
  t559 = extract<31:0>(v7797)
  t560 = -(extract<31:0>(v7788))
  t561 = (v7823 & 0x7ffffff)
  t562 = (v7743 & 0x7ffffff)
  t563 = (v7838 - v7862)
  t564 = (v7735 + extract<31:0>(v7788))
  t565 = -(v7950)
  t566 = (v7959 & 0x7ffffff)
  t567 = (extract<31:0>(v7982) & extract<31:0>(v7788))
  t568 = (extract<31:0>(v7948) | v7984)
  t569 = -(v7992)
  t570 = (v7823 + extract<31:0>(v8067))
  t571 = (v8069 & 0x7ffffff)
  t572 = (v7743 + extract<31:0>(v8067))
  t573 = (v8104 & 0x7ffffff)
  t574 = -(v8113)
  t575 = (extract<31:0>(v7690) + extract<31:0>(v8067))
  t576 = (v8138 & 0x7ffffff)
  t577 = (extract<31:0>(v8161) & extract<31:0>(v8067))
  t578 = (v8163 | extract<31:0>(v8136))
  t579 = (v8096 - v8113)
  t580 = extract<63:56>(v8217)
  t581 = extract<55:48>(v8217)
  t582 = extract<47:40>(v8217)
  t583 = extract<39:32>(v8217)
  t584 = extract<31:24>(v8217)
  t585 = extract<23:16>(v8217)
  t586 = extract<15:8>(v8217)
  t587 = extract<63:56>(v8230)
  t588 = extract<55:48>(v8230)
  t589 = extract<47:40>(v8230)
  t590 = extract<39:32>(v8230)
  t591 = extract<31:24>(v8230)
  t592 = extract<23:16>(v8230)
  t593 = extract<15:8>(v8230)
  t594 = extract<63:56>(v8256)
  t595 = extract<55:48>(v8256)
  t596 = extract<47:40>(v8256)
  t597 = extract<39:32>(v8256)
  t598 = extract<31:24>(v8256)
  t599 = extract<23:16>(v8256)
  t600 = extract<15:8>(v8256)
  t601 = extract<63:56>(v8269)
  t602 = extract<55:48>(v8269)
  t603 = extract<47:40>(v8269)
  t604 = extract<39:32>(v8269)
  t605 = extract<31:24>(v8269)
  t606 = extract<23:16>(v8269)
  t607 = extract<15:8>(v8269)
  t608 = (extract<31:0>(v8282) | v7984)
  t609 = (v8171 - v8284)
  t610 = extract<63:56>(v8378)
  t611 = extract<55:48>(v8378)
  t612 = extract<47:40>(v8378)
  t613 = extract<39:32>(v8378)
  t614 = extract<31:24>(v8378)
  t615 = extract<23:16>(v8378)
  t616 = extract<15:8>(v8378)
  t617 = extract<63:56>(v8484)
  t618 = extract<55:48>(v8484)
  t619 = extract<47:40>(v8484)
  t620 = extract<39:32>(v8484)
  t621 = extract<31:24>(v8484)
  t622 = extract<23:16>(v8484)
  t623 = extract<15:8>(v8484)
  t624 = (extract<31:0>(v8599) & 0x11fc979)
  t625 = (v8583 - v8531)
  t626 = (extract<31:0>(v8592) + zext<?>(v8616))
  t627 = (v8583 - v8631)
  t628 = (v8622 - (v8606 + zext<?>(v8640)))
  t629 = (v8646 + 0x48fe4bc)
  t630 = extract<63:56>(v8942)
  t631 = extract<55:48>(v8942)
  t632 = extract<47:40>(v8942)
  t633 = extract<39:32>(v8942)
  t634 = extract<31:24>(v8942)
  t635 = extract<23:16>(v8942)
  t636 = extract<15:8>(v8942)
  t637 = extract<63:56>(v9201)
  t638 = extract<55:48>(v9201)
  t639 = extract<47:40>(v9201)
  t640 = extract<39:32>(v9201)
  t641 = extract<31:24>(v9201)
  t642 = extract<23:16>(v9201)
  t643 = extract<15:8>(v9201)
  t644 = extract<63:56>(v9209)
  t645 = extract<55:48>(v9209)
  t646 = extract<47:40>(v9209)
  t647 = extract<39:32>(v9209)
  t648 = extract<31:24>(v9209)
  t649 = extract<23:16>(v9209)
  t650 = extract<15:8>(v9209)
  t651 = extract<63:56>(v9241)
  t652 = extract<55:48>(v9241)
  t653 = extract<47:40>(v9241)
  t654 = extract<39:32>(v9241)
  t655 = extract<31:24>(v9241)
  t656 = extract<23:16>(v9241)
  t657 = extract<15:8>(v9241)
  t658 = extract<63:56>(v9239)
  t659 = extract<55:48>(v9239)
  t660 = extract<47:40>(v9239)
  t661 = extract<39:32>(v9239)
  t662 = extract<31:24>(v9239)
  t663 = extract<23:16>(v9239)
  t664 = extract<15:8>(v9239)
  t665 = extract<7:0>(v9387)
  t666 = (0x2 * extract<7:0>(v9387))
  t667 = (0x3 * extract<7:0>(v9387))
  t668 = (0x4 * extract<7:0>(v9387))
  t669 = (0x5 * extract<7:0>(v9387))
  t670 = (0x6 * extract<7:0>(v9387))
  t671 = (0x7 * extract<7:0>(v9387))
  t672 = (0x8 * extract<7:0>(v9387))
  t673 = (0x9 * extract<7:0>(v9387))
  t674 = (0xa * extract<7:0>(v9387))
  t675 = (0xb * extract<7:0>(v9387))
  t676 = (0xc * extract<7:0>(v9387))
  t677 = (0xd * extract<7:0>(v9387))
  t678 = (0xe * extract<7:0>(v9387))
  t679 = (0xf * extract<7:0>(v9387))
  t680 = (0x10 * extract<7:0>(v9387))
  t681 = (0x11 * extract<7:0>(v9387))
  t682 = (0x12 * extract<7:0>(v9387))
  t683 = (0x13 * extract<7:0>(v9387))
  t684 = (0x14 * extract<7:0>(v9387))
  t685 = (0x15 * extract<7:0>(v9387))
  t686 = (0x16 * extract<7:0>(v9387))
  t687 = (0x17 * extract<7:0>(v9387))
  t688 = (0x18 * extract<7:0>(v9387))
  t689 = (0x19 * extract<7:0>(v9387))
  t690 = (0x1a * extract<7:0>(v9387))
  t691 = (0x1b * extract<7:0>(v9387))
  t692 = (0x1c * extract<7:0>(v9387))
  t693 = (0x1d * extract<7:0>(v9387))
  t694 = (0x1e * extract<7:0>(v9387))
  t695 = (0x1f * extract<7:0>(v9387))
  t696 = (0x20 * extract<7:0>(v9387))
  t697 = (0x21 * extract<7:0>(v9387))
  t698 = (0x22 * extract<7:0>(v9387))
  t699 = (0x23 * extract<7:0>(v9387))
  t700 = (0x24 * extract<7:0>(v9387))
  t701 = (0x25 * extract<7:0>(v9387))
  t702 = (0x26 * extract<7:0>(v9387))
  t703 = (0x27 * extract<7:0>(v9387))
  t704 = (0x28 * extract<7:0>(v9387))
  t705 = (0x29 * extract<7:0>(v9387))
  t706 = (0x2a * extract<7:0>(v9387))
  t707 = (0x2b * extract<7:0>(v9387))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425d89ec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429158a6: mov rbp, rsp
    rbp = v2770;

    // 0x1429158b0: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1429158b8: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1429158c0: lea eax, [rdx + 0x58]
    rax = t1;

    // 0x1429158c8: and eax, ecx
    rax = t2;

    // 0x1429158ca: mov rcx, rdx
    rcx = v2792;

    // 0x1429158cd: mov rdi, rdx
    rdi = v2792;

    // 0x1429158d0: shr rcx, 0x1b
    rcx = t3;

    // 0x1429158d9: setb dl
    rdx = t4;

    // 0x1429158dc: add ecx, edx
    rcx = t5;

    // 0x1429158de: mov rsi, rcx
    rsi = v2838;

    // 0x1429158e1: shl rsi, 0x1b
    rsi = t6;

    // 0x1429158e5: or rax, rsi
    rax = t7;

    // 0x1429158e8: mov rsi, rdi
    rsi = v2811;

    // 0x1429158eb: mov r9, rdi
    r9 = v2811;

    // 0x1429158f2: shr rsi, 0x36
    rsi = t8;

    // 0x1429158fe: sete dil
    rdi = t9;

    // 0x142915902: and edi, edx
    rdi = t10;

    // 0x142915904: add edi, esi
    rdi = t11;

    // 0x142915906: shl rdi, 0x36
    rdi = t12;

    // 0x142915914: and rax, rcx
    rax = t13;

    // 0x142915917: or rax, rdi
    rax = t14;

    // 0x142915945: mov rsi, rdx
    rsi = v2987;

    // 0x142915955: add rcx, r9
    rcx = t15;

    // 0x142915958: sub rcx, rax
    rcx = t16;

    // 0x142915965: add rdx, rcx
    rdx = t17;

    // 0x142915968: imul rdx, rsi
    rdx = v3018;

    // 0x14291596c: mov r10, rsi
    r10 = v2989;

    // 0x14291597e: mov r9, r8
    r9 = v2794;

    // 0x142915989: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14291599b: sub rcx, rax
    rcx = t18;

    // 0x14291599e: add rax, rdx
    rax = t19;

    // 0x1429159a1: sub rcx, rdx
    rcx = t20;

    // 0x1429159a4: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1429159b1: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1429159c9: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1429159d5: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1429159e1: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1429159ed: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1429159f5: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142915a04: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142915a13: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x142915a22: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142915a31: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142915a4e: mov rdx, rcx
    rdx = v3252;

    // 0x142915a51: mov rsi, rcx
    rsi = v3252;

    // 0x142915a54: xor rdx, rax
    rdx = v3254;

    // 0x142915a5b: mov rcx, rdx
    rcx = v3267;

    // 0x142915a62: mov rdi, rdx
    rdi = v3267;

    // 0x142915a7d: mov r11, rsi
    r11 = v3258;

    // 0x142915a80: xor r11, rdx
    r11 = v3307;

    // 0x142915a87: mov rcx, r11
    rcx = v3318;

    // 0x142915a8e: mov rax, r11
    rax = v3318;

    // 0x142915aac: mov r11, rsi
    r11 = v3258;

    // 0x142915ab6: xor r11, rdx
    r11 = v3365;

    // 0x142915abd: mov rcx, r11
    rcx = v3387;

    // 0x142915ac4: mov rbx, r11
    rbx = v3387;

    // 0x142915ae2: mov rdx, rdi
    rdx = v3303;

    // 0x142915b14: mov r11, r15
    r11 = v3485;

    // 0x142915b2a: or r12, rcx
    r12 = v3418;

    // 0x142915b3b: mov rax, rsi
    rax = v3258;

    // 0x142915b3e: xor rax, r12
    rax = v3523;

    // 0x142915b45: mov rcx, rax
    rcx = v3534;

    // 0x142915b4c: mov r13, rax
    r13 = v3534;

    // 0x142915b7c: imul rax, rcx
    rax = v3602;

    // 0x142915b80: mov rdx, rcx
    rdx = v3595;

    // 0x142915b91: mov r12, r9
    r12 = v3049;

    // 0x142915bae: imul r14, r10
    r14 = v3650;

    // 0x142915bce: mov rcx, qword ptr [rbp - 8]
    rcx = v3051;

    // 0x142915bd6: add rdi, rbx
    rdi = v3723;

    // 0x142915be7: mov rbx, r12
    rbx = v3623;

    // 0x142915bfd: imul r11, rdx
    r11 = v3777;

    // 0x142915c21: imul r12, r10
    r12 = v3816;

    // 0x142915c68: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2811;

    // 0x142915c6c: lea esi, [rcx + rdx]
    rsi = t21;

    // 0x142915c74: and esi, eax
    rsi = t22;

    // 0x142915c76: mov r13, rcx
    r13 = v3918;

    // 0x142915c79: shr r13, 0x1e
    r13 = t23;

    // 0x142915c81: setb al
    rax = t24;

    // 0x142915c84: add r13d, eax
    r13 = t25;

    // 0x142915c87: mov rdx, r13
    rdx = v3960;

    // 0x142915c8a: shl rdx, 0x1e
    rdx = t26;

    // 0x142915c8e: or rsi, rdx
    rsi = t27;

    // 0x142915c91: shr rcx, 0x3c
    rcx = t28;

    // 0x142915c9c: sete dl
    rdx = t29;

    // 0x142915c9f: and al, dl
    rax = t30;

    // 0x142915ca1: add al, cl
    rax = t31;

    // 0x142915ca3: movzx eax, al
    rax = t32;

    // 0x142915ca6: shl rax, 0x3c
    rax = t33;

    // 0x142915cb4: and rsi, rdx
    rsi = t34;

    // 0x142915cb7: or rsi, rax
    rsi = t35;

    // 0x142915cc4: add r14, rsi
    r14 = t36;

    // 0x142915cc7: sub r14, r11
    r14 = t37;

    // 0x142915cda: sub r14, r9
    r14 = v4077;

    // 0x142915cdd: add rdi, r9
    rdi = v4112;

    // 0x142915ce4: add rdi, r14
    rdi = v4128;

    // 0x142915ceb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3172;

    // 0x142915cfd: mov rdx, rdi
    rdx = v4159;

    // 0x142915d1a: mov rdx, rdi
    rdx = v4159;

    // 0x142915d3c: or rax, rcx
    rax = v4274;

    // 0x142915d42: imul r15, qword ptr [rbp - 0x38]
    r15 = v4288;

    // 0x142915d54: mov r12, rbx
    r12 = v3758;

    // 0x142915d7d: mov r13, qword ptr [rbp - 0x40]
    r13 = v3030;

    // 0x142915d81: imul rdx, r13
    rdx = v4337;

    // 0x142915da5: mov rbx, qword ptr [rbp - 8]
    rbx = v3051;

    // 0x142915dad: sub rax, rcx
    rax = v4396;

    // 0x142915db0: mov r11, rax
    r11 = v4418;

    // 0x142915db3: add rdx, rcx
    rdx = v4404;

    // 0x142915de4: imul rdx, r13
    rdx = v4475;

    // 0x142915e1f: add rcx, rsi
    rcx = v4540;

    // 0x142915e30: mov rax, qword ptr [rbp - 0x90]
    rax = v3258;

    // 0x142915e37: xor rax, rdi
    rax = v4571;

    // 0x142915e3e: mov rcx, rax
    rcx = v4582;

    // 0x142915e45: mov rdx, rax
    rdx = v4582;

    // 0x142915e52: mov r10, rdx
    r10 = v4611;

    // 0x142915e5f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3200;

    // 0x142915e66: mov rsi, r8
    rsi = v4622;

    // 0x142915e69: xor rsi, rdx
    rsi = v4620;

    // 0x142915e70: mov rcx, rsi
    rcx = v4633;

    // 0x142915e77: mov rax, rsi
    rax = v4633;

    // 0x142915ea1: mov rsi, r8
    rsi = v4622;

    // 0x142915ea4: mov r14, r8
    r14 = v4622;

    // 0x142915ea7: xor rsi, rdx
    rsi = v4695;

    // 0x142915eae: mov rcx, rsi
    rcx = v4708;

    // 0x142915eb5: mov rdi, rsi
    rdi = v4708;

    // 0x142915ed3: mov rsi, r8
    rsi = v4622;

    // 0x142915ed6: xor rsi, rdx
    rsi = v4755;

    // 0x142915edd: mov rcx, rsi
    rcx = v4766;

    // 0x142915ee4: mov r9, rsi
    r9 = v4766;

    // 0x142915f28: imul r9, qword ptr [rbp - 0x38]
    r9 = v4848;

    // 0x142915f48: imul rdi, rsi
    rdi = v4871;

    // 0x142915f5f: xor r8, rsi
    r8 = v4912;

    // 0x142915f66: mov rcx, r8
    rcx = v4921;

    // 0x142915f6d: mov r10, r8
    r10 = v4921;

    // 0x142915f9c: mov r10, rsi
    r10 = v4984;

    // 0x142915fad: mov rsi, r14
    rsi = v4699;

    // 0x142915fb0: xor rsi, rdx
    rsi = v5004;

    // 0x142915fb7: mov rcx, rsi
    rcx = v5015;

    // 0x142915fbe: mov r8, rsi
    r8 = v5015;

    // 0x142915fdc: mov rax, r8
    rax = v5055;

    // 0x142915ff9: mov rsi, r14
    rsi = v4699;

    // 0x142915ffc: xor rsi, rdx
    rsi = v5101;

    // 0x142916003: mov rcx, rsi
    rcx = v5112;

    // 0x14291600a: mov rax, rsi
    rax = v5112;

    // 0x142916018: add r11, rdi
    r11 = v5073;

    // 0x14291602c: mov rdi, r14
    rdi = v4699;

    // 0x14291602f: xor rdi, rdx
    rdi = v5164;

    // 0x142916036: mov rcx, rdi
    rcx = v5175;

    // 0x14291603d: mov rsi, rdi
    rsi = v5175;

    // 0x14291605b: mov rdi, r14
    rdi = v4699;

    // 0x14291605e: xor rdi, rdx
    rdi = v5222;

    // 0x142916065: mov rcx, rdi
    rcx = v5233;

    // 0x14291606c: mov r8, rdi
    r8 = v5233;

    // 0x1429160a5: mov r10, rbx
    r10 = v4412;

    // 0x1429160d5: mov r8, r14
    r8 = v4699;

    // 0x1429160d8: xor r8, rdx
    r8 = v5358;

    // 0x1429160df: mov rcx, r8
    rcx = v5369;

    // 0x1429160e6: mov r9, r8
    r9 = v5369;

    // 0x14291610f: mov r9, rdx
    r9 = v5440;

    // 0x14291611c: mov r8, r14
    r8 = v4699;

    // 0x14291611f: xor r8, rdx
    r8 = v5444;

    // 0x142916126: mov rcx, r8
    rcx = v5455;

    // 0x14291612d: mov r10, r8
    r10 = v5455;

    // 0x14291613e: mov rax, r9
    rax = v5486;

    // 0x142916159: mov r8, r10
    r8 = v5517;

    // 0x14291615f: sub r8, rbx
    r8 = v5537;

    // 0x14291616c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3187;

    // 0x142916173: mov r9, r10
    r9 = v5555;

    // 0x142916176: xor r9, rdx
    r9 = t38;

    // 0x142916179: imul r9, rdx
    r9 = t39;

    // 0x14291617d: mov rcx, r9
    rcx = v5566;

    // 0x142916180: shr rcx, 0x3c
    rcx = t40;

    // 0x142916184: mov rdi, r9
    rdi = v5566;

    // 0x142916187: shr rdi, 0x20
    rdi = t41;

    // 0x14291618b: shr rdi, cl
    rdi = t42;

    // 0x14291619b: xor rdi, r9
    rdi = t43;

    // 0x14291619e: imul rdi, rdx
    rdi = t44;

    // 0x1429161ac: mov r9, r10
    r9 = v5555;

    // 0x1429161af: xor r9, rdx
    r9 = t45;

    // 0x1429161b2: imul r9, rdx
    r9 = t46;

    // 0x1429161b6: mov rcx, r9
    rcx = v5627;

    // 0x1429161b9: shr rcx, 0x3c
    rcx = t47;

    // 0x1429161bd: mov r8, r9
    r8 = v5627;

    // 0x1429161c0: shr r8, 0x20
    r8 = t48;

    // 0x1429161c4: shr r8, cl
    r8 = t49;

    // 0x1429161c7: xor r8, r9
    r8 = t50;

    // 0x1429161ca: imul r8, rdx
    r8 = t51;

    // 0x1429161ce: xor r8, rdi
    r8 = t52;

    // 0x1429161db: mov r9, r10
    r9 = v5555;

    // 0x1429161de: mov r13, r10
    r13 = v5555;

    // 0x1429161e1: xor r9, rdx
    r9 = t53;

    // 0x1429161e4: imul r9, rdx
    r9 = t54;

    // 0x1429161e8: mov rcx, r9
    rcx = v5687;

    // 0x1429161eb: shr rcx, 0x3c
    rcx = t55;

    // 0x1429161ef: mov r10, r9
    r10 = v5687;

    // 0x1429161f2: shr r10, 0x20
    r10 = t56;

    // 0x1429161f6: shr r10, cl
    r10 = t57;

    // 0x142916203: xor rcx, r8
    rcx = t58;

    // 0x142916206: xor r10, r9
    r10 = t59;

    // 0x142916209: imul r10, rdx
    r10 = t60;

    // 0x14291620d: xor r10, rdi
    r10 = t61;

    // 0x14291621a: xor rdx, r10
    rdx = t62;

    // 0x142916224: mov rax, qword ptr [rbp - 0x10]
    rax = v3903;

    // 0x14291622f: add r8, r11
    r8 = v5145;

    // 0x142916252: or rdx, rcx
    rdx = t63;

    // 0x142916255: sete dl
    rdx = t64;

    // 0x142916258: and dl, al
    rdx = t65;

    // 0x142916264: mov r10, r13
    r10 = v5678;

    // 0x142916267: mov rax, r13
    rax = v5678;

    // 0x14291626a: xor r10, r9
    r10 = t66;

    // 0x14291626d: imul r10, r9
    r10 = t67;

    // 0x142916271: mov rcx, r10
    rcx = v5841;

    // 0x142916274: shr rcx, 0x3c
    rcx = t68;

    // 0x142916278: mov r13, r10
    r13 = v5841;

    // 0x14291627b: shr r13, 0x20
    r13 = t69;

    // 0x14291627f: shr r13, cl
    r13 = t70;

    // 0x142916282: xor r13, r10
    r13 = t71;

    // 0x142916285: imul r13, r9
    r13 = t72;

    // 0x142916289: xor r13, rdi
    r13 = t73;

    // 0x1429162a3: mov r9, qword ptr [rbp - 0x20]
    r9 = v3737;

    // 0x1429162b1: sete r15b
    r15 = t74;

    // 0x1429162c5: xor rax, rdx
    rax = t75;

    // 0x1429162c8: imul rax, rdx
    rax = t76;

    // 0x1429162cc: mov rcx, rax
    rcx = v5926;

    // 0x1429162cf: shr rcx, 0x3c
    rcx = t77;

    // 0x1429162d3: mov r10, rax
    r10 = v5926;

    // 0x1429162d6: shr r10, 0x20
    r10 = t78;

    // 0x1429162da: shr r10, cl
    r10 = t79;

    // 0x1429162dd: xor r10, rax
    r10 = t80;

    // 0x1429162e0: imul r10, rdx
    r10 = t81;

    // 0x1429162e4: xor r10, rdi
    r10 = t82;

    // 0x1429162ee: mov rcx, r10
    rcx = v5966;

    // 0x1429162f1: sub rcx, r11
    rcx = t83;

    // 0x1429162f4: sub rcx, rbx
    rcx = v5986;

    // 0x1429162f7: sub rcx, rsi
    rcx = v5994;

    // 0x1429162fa: sub rcx, r14
    rcx = v6002;

    // 0x142916307: add rax, rcx
    rax = t84;

    // 0x142916311: add r8, r14
    r8 = v6028;

    // 0x142916321: mov rdi, r15
    rdi = v5910;

    // 0x14291632c: add rcx, rax
    rcx = v6046;

    // 0x142916346: mov rsi, r13
    rsi = v5902;

    // 0x142916350: mov rax, r13
    rax = v5902;

    // 0x142916356: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3103;

    // 0x14291635a: sub rdx, rax
    rdx = v6140;

    // 0x142916369: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3595;

    // 0x14291636d: imul rcx, rdx
    rcx = v6142;

    // 0x142916371: add rax, rcx
    rax = v6176;

    // 0x142916374: sub rsi, rax
    rsi = t85;

    // 0x142916377: imul rsi, qword ptr [rbp - 0x30]
    rsi = v6188;

    // 0x14291637c: add rcx, rsi
    rcx = t86;

    // 0x14291637f: sub rdx, rcx
    rdx = t87;

    // 0x142916382: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3226;

    // 0x142916389: sub rcx, rax
    rcx = t88;

    // 0x14291638c: sub rcx, rsi
    rcx = t89;

    // 0x14291638f: add rsi, rax
    rsi = t90;

    // 0x142916392: mov rax, rdx
    rax = v6208;

    // 0x14291639a: sub rcx, rax
    rcx = v6226;

    // 0x14291639d: sub rdx, rax
    rdx = v6208;

    // 0x1429163a0: add rsi, rax
    rsi = v6234;

    // 0x1429163a3: mov rax, qword ptr [rbp - 0xb0]
    rax = v5486;

    // 0x1429163aa: or rax, qword ptr [rbp - 0x40]
    rax = v5332;

    // 0x1429163b6: mov rax, rdx
    rax = v6256;

    // 0x1429163b9: sub rax, rcx
    rax = v6296;

    // 0x1429163bc: add rsi, rcx
    rsi = v6264;

    // 0x1429163bf: or rdi, qword ptr [rbp - 0x28]
    rdi = v5795;

    // 0x1429163cb: add rsi, rax
    rsi = v6306;

    // 0x1429163e0: imul r9, qword ptr [rbp - 0x48]
    r9 = t91;

    // 0x1429163e5: mov edx, r9d
    rdx = t92;

    // 0x1429163e8: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3146;

    // 0x1429163ef: and edx, r12d
    rdx = t93;

    // 0x1429163f2: add edx, edx
    rdx = t94;

    // 0x1429163f4: lea edi, [r9 + r12]
    rdi = t95;

    // 0x1429163f8: mov ecx, edi
    rcx = t95;

    // 0x1429163fa: sub edi, edx
    rdi = t96;

    // 0x1429163fc: mov rdx, r12
    rdx = v6366;

    // 0x1429163ff: shr rdx, 0x1a
    rdx = t97;

    // 0x142916403: mov rsi, r9
    rsi = v6359;

    // 0x142916406: shr rsi, 0x1a
    rsi = t98;

    // 0x14291640a: and edx, esi
    rdx = t99;

    // 0x14291640c: mov esi, r9d
    rsi = t100;

    // 0x142916414: and esi, eax
    rsi = t101;

    // 0x142916416: and ecx, eax
    rcx = t102;

    // 0x142916418: and edi, eax
    rdi = t103;

    // 0x14291641a: mov r8, r12
    r8 = v6366;

    // 0x14291641d: shr r8, 0x1b
    r8 = t104;

    // 0x142916421: mov r14, r9
    r14 = v6359;

    // 0x142916424: shr r14, 0x1b
    r14 = t105;

    // 0x142916428: mov r11d, r14d
    r11 = t106;

    // 0x14291642b: and r11d, eax
    r11 = t107;

    // 0x14291642e: add r14d, r8d
    r14 = t108;

    // 0x142916435: seta bl
    rbx = t109;

    // 0x14291643c: seta sil
    rsi = t110;

    // 0x142916440: add r14d, ebx
    r14 = t111;

    // 0x142916443: mov r10d, r14d
    r10 = t111;

    // 0x142916446: sub r14d, edx
    r14 = t112;

    // 0x142916449: sub r14d, esi
    r14 = t113;

    // 0x14291644c: mov r13d, r14d
    r13 = t113;

    // 0x14291644f: shl r14, 0x1b
    r14 = t114;

    // 0x142916453: or rdi, r14
    rdi = t115;

    // 0x142916456: mov r15, r12
    r15 = v6366;

    // 0x142916459: shr r15, 0x35
    r15 = t116;

    // 0x14291645d: mov rcx, r9
    rcx = v6359;

    // 0x142916460: shr rcx, 0x35
    rcx = t117;

    // 0x142916464: and r15d, ecx
    r15 = t118;

    // 0x142916467: and r10d, eax
    r10 = t119;

    // 0x14291646a: and r13d, eax
    r13 = t120;

    // 0x14291646d: mov rcx, r12
    rcx = v6366;

    // 0x142916470: shr rcx, 0x36
    rcx = t121;

    // 0x142916474: mov r14, r9
    r14 = v6359;

    // 0x142916477: shr r14, 0x36
    r14 = t122;

    // 0x142916480: seta al
    rax = t123;

    // 0x142916483: add r8d, ebx
    r8 = t124;

    // 0x142916490: sete r11b
    r11 = t125;

    // 0x142916494: and r11d, ebx
    r11 = t126;

    // 0x142916497: or r11d, eax
    r11 = t127;

    // 0x14291649f: seta al
    rax = t128;

    // 0x1429164a2: add edx, esi
    rdx = t129;

    // 0x1429164a4: neg edx
    rdx = t130;

    // 0x1429164ae: sete bl
    rbx = t131;

    // 0x1429164b1: and ebx, esi
    rbx = t132;

    // 0x1429164b3: or ebx, eax
    rbx = t133;

    // 0x1429164b5: add ebx, r15d
    rbx = t134;

    // 0x1429164b8: add r14d, ecx
    r14 = t135;

    // 0x1429164bb: add r14d, r11d
    r14 = t136;

    // 0x1429164be: sub r14d, ebx
    r14 = t137;

    // 0x1429164c1: shl r14, 0x36
    r14 = t138;

    // 0x1429164cf: and rdi, rax
    rdi = t139;

    // 0x1429164d2: or rdi, r14
    rdi = t140;

    // 0x1429164d5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3120;

    // 0x1429164dc: sub rcx, rdi
    rcx = t141;

    // 0x1429164df: mov rax, rcx
    rax = v6817;

    // 0x1429164e2: mov rsi, rcx
    rsi = v6817;

    // 0x1429164e5: imul rax, qword ptr [rbp - 0x38]
    rax = v6825;

    // 0x1429164ea: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3213;

    // 0x1429164f1: sub rcx, rdi
    rcx = t142;

    // 0x1429164f4: lea rdx, [rax + rdi]
    rdx = t143;

    // 0x1429164f8: sub rcx, rax
    rcx = t144;

    // 0x1429164fb: sub rsi, rax
    rsi = t145;

    // 0x1429164fe: mov r11, qword ptr [rbp - 0x30]
    r11 = v4879;

    // 0x142916502: imul rcx, r11
    rcx = v6845;

    // 0x142916506: add rdx, rcx
    rdx = t146;

    // 0x142916509: mov rax, rsi
    rax = v6853;

    // 0x14291650c: sub rax, rcx
    rax = t147;

    // 0x14291650f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6274;

    // 0x142916513: mov rcx, qword ptr [rbp - 8]
    rcx = v6314;

    // 0x142916517: or rcx, rdi
    rcx = v6885;

    // 0x14291651a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4984;

    // 0x14291651e: or rcx, rsi
    rcx = v6896;

    // 0x142916529: add rax, rdx
    rax = v6867;

    // 0x142916533: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3258;

    // 0x14291653a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3133;

    // 0x142916541: sub rdx, rcx
    rdx = v6941;

    // 0x142916552: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2957;

    // 0x142916559: or r13, rax
    r13 = v6964;

    // 0x14291655c: mov r15, qword ptr [rbp - 0x28]
    r15 = v5795;

    // 0x142916560: or r13, r15
    r13 = v6980;

    // 0x142916563: or r13, qword ptr [rbp - 0x20]
    r13 = v5910;

    // 0x142916567: or r13, rdi
    r13 = v6885;

    // 0x14291656a: or r13, rsi
    r13 = v6896;

    // 0x142916571: add r13, rcx
    r13 = v6939;

    // 0x142916578: mov ecx, r12d
    rcx = t148;

    // 0x142916581: and ecx, r10d
    rcx = t149;

    // 0x142916584: mov edx, r12d
    rdx = t150;

    // 0x142916587: and edx, 0x176a96b3
    rdx = t151;

    // 0x14291658d: add edx, edx
    rdx = t152;

    // 0x14291658f: lea ebx, [r12 + 0x376a96b3]
    rbx = t153;

    // 0x142916597: and ebx, r10d
    rbx = t154;

    // 0x14291659a: neg edx
    rdx = t155;

    // 0x14291659c: add edx, r12d
    rdx = t156;

    // 0x14291659f: add edx, 0x376a96b3
    rdx = t157;

    // 0x1429165a5: and edx, r10d
    rdx = t158;

    // 0x1429165a8: mov rsi, r12
    rsi = v6366;

    // 0x1429165ab: shr rsi, 0x1e
    rsi = t159;

    // 0x1429165af: mov edi, esi
    rdi = t160;

    // 0x1429165b1: and edi, r10d
    rdi = t161;

    // 0x1429165ba: mov r10, r12
    r10 = v6366;

    // 0x1429165bd: shr r10, 0x1d
    r10 = t162;

    // 0x1429165c1: and r10d, 0x2d1db409
    r10 = t163;

    // 0x1429165cd: seta r8b
    r8 = t164;

    // 0x1429165d3: adc esi, 0x368eda04
    rsi = t165;

    // 0x1429165d9: mov ecx, esi
    rcx = t165;

    // 0x1429165db: sub ecx, r10d
    rcx = t166;

    // 0x1429165de: sub ecx, r8d
    rcx = t167;

    // 0x1429165e1: mov ebx, ecx
    rbx = t167;

    // 0x1429165e3: shl rcx, 0x1e
    rcx = t168;

    // 0x1429165e7: or rdx, rcx
    rdx = t169;

    // 0x1429165ea: and ebx, r14d
    rbx = t170;

    // 0x1429165ed: and esi, r14d
    rsi = t171;

    // 0x1429165f0: mov rcx, r12
    rcx = v6366;

    // 0x1429165f3: shr rcx, 0x3c
    rcx = t172;

    // 0x1429165f7: mov r14, r12
    r14 = v6366;

    // 0x1429165fa: shr r14, 0x3b
    r14 = t173;

    // 0x142916600: seta bl
    rbx = t174;

    // 0x142916603: add r10d, r8d
    r10 = t175;

    // 0x142916606: neg r10d
    r10 = t176;

    // 0x142916610: sete r10b
    r10 = t177;

    // 0x142916614: and r8b, r10b
    r8 = t178;

    // 0x142916617: or r8b, bl
    r8 = t179;

    // 0x14291661a: add r8b, r14b
    r8 = t180;

    // 0x142916629: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4140;

    // 0x142916635: adc cl, 0
    rcx = t181;

    // 0x142916638: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4428;

    // 0x14291663c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4552;

    // 0x142916640: mov r10, qword ptr [rbp - 0x58]
    r10 = v4831;

    // 0x142916648: sub cl, r8b
    rcx = t182;

    // 0x142916655: and rdx, rsi
    rdx = t183;

    // 0x142916658: add cl, 7
    rcx = t184;

    // 0x14291665b: movzx ecx, cl
    rcx = t185;

    // 0x14291665e: shl rcx, 0x3c
    rcx = t186;

    // 0x142916662: or rdx, rcx
    rdx = t187;

    // 0x142916665: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3873;

    // 0x14291666c: or rcx, rax
    rcx = v7407;

    // 0x142916679: imul rax, rdx
    rax = t188;

    // 0x142916687: imul rsi, rdx
    rsi = t189;

    // 0x14291668b: mov r10, qword ptr [rbp - 0x20]
    r10 = v5910;

    // 0x14291668f: or rcx, r10
    rcx = v7409;

    // 0x142916699: add rsi, r12
    rsi = t190;

    // 0x14291669c: imul rsi, rcx
    rsi = v7448;

    // 0x1429166a0: add rsi, rax
    rsi = t191;

    // 0x1429166a7: mov rcx, r11
    rcx = v6861;

    // 0x1429166aa: or rcx, qword ptr [rbp - 0x18]
    rcx = v7479;

    // 0x1429166ae: or rcx, qword ptr [rbp - 0x10]
    rcx = v7481;

    // 0x1429166b2: mov r8, qword ptr [rbp - 0x48]
    r8 = v3159;

    // 0x1429166b6: imul rcx, r8
    rcx = v7495;

    // 0x1429166c4: mov rax, rcx
    rax = v7497;

    // 0x1429166c7: imul rax, rdx
    rax = t192;

    // 0x1429166cb: add rax, r9
    rax = t193;

    // 0x1429166d8: imul rsi, qword ptr [rbp - 0x80]
    rsi = t194;

    // 0x1429166e1: imul rdi, r8
    rdi = t195;

    // 0x1429166e5: add rsi, rdi
    rsi = t196;

    // 0x1429166f2: imul rcx, rdi
    rcx = t197;

    // 0x1429166f6: mov rdi, r8
    rdi = v7495;

    // 0x1429166f9: imul rdi, rdx
    rdi = t198;

    // 0x1429166fd: add rsi, rcx
    rsi = t199;

    // 0x142916700: add rdi, rcx
    rdi = t200;

    // 0x142916707: add rax, rsi
    rax = v7509;

    // 0x14291670a: sub rdi, rsi
    rdi = v7557;

    // 0x142916711: add rdi, rax
    rdi = v7569;

    // 0x142916718: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5902;

    // 0x142916722: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3226;

    // 0x142916729: or eax, edx
    rax = t201;

    // 0x14291672b: lea r12d, [r9 + rdx]
    r12 = t202;

    // 0x14291672f: mov esi, r12d
    rsi = t202;

    // 0x142916742: mov eax, edx
    rax = t203;

    // 0x142916744: and eax, ecx
    rax = t204;

    // 0x142916746: and esi, ecx
    rsi = t205;

    // 0x142916748: mov r10d, esi
    r10 = t205;

    // 0x142916751: mov r13, rdx
    r13 = v7612;

    // 0x142916754: shr r13, 0x1b
    r13 = t206;

    // 0x142916758: mov ebx, r13d
    rbx = t207;

    // 0x14291675b: and ebx, ecx
    rbx = t208;

    // 0x14291675d: mov rsi, r9
    rsi = v7608;

    // 0x14291676d: or edi, r13d
    rdi = t209;

    // 0x142916770: lea r15d, [rsi + r13]
    r15 = t210;

    // 0x142916774: mov ecx, r15d
    rcx = t210;

    // 0x142916789: seta r11b
    r11 = t211;

    // 0x142916791: shr rdx, 0x36
    rdx = t212;

    // 0x142916795: lea r14d, [r9 + rdx]
    r14 = t213;

    // 0x142916799: or r9d, edx
    r9 = t214;

    // 0x14291679f: sub ecx, r11d
    rcx = t215;

    // 0x1429167a2: lea r9d, [rcx + r8]
    r9 = t215;

    // 0x1429167a6: mov r10d, r9d
    r10 = t215;

    // 0x1429167ae: and r10d, edx
    r10 = t216;

    // 0x1429167b1: shl r9, 0x1b
    r9 = t217;

    // 0x1429167b5: or r9, r12
    r9 = v7846;

    // 0x1429167b8: lea eax, [r8 + r15]
    rax = t210;

    // 0x1429167bc: and eax, edx
    rax = t218;

    // 0x1429167e0: seta sil
    rsi = t219;

    // 0x1429167e4: add edi, r11d
    rdi = t220;

    // 0x1429167e7: neg edi
    rdi = t221;

    // 0x1429167f1: sete dl
    rdx = t222;

    // 0x1429167f4: and edx, r11d
    rdx = t223;

    // 0x1429167f7: or esi, edx
    rsi = t224;

    // 0x1429167f9: sub ebx, esi
    rbx = t225;

    // 0x1429167fb: shl rbx, 0x36
    rbx = t226;

    // 0x142916809: and r9, rax
    r9 = t227;

    // 0x14291680c: or r9, rbx
    r9 = t228;

    // 0x14291680f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3187;

    // 0x142916816: sub r10, r9
    r10 = t229;

    // 0x142916819: mov rax, r10
    rax = v8034;

    // 0x14291681c: mov r11, qword ptr [rbp - 0x38]
    r11 = v3595;

    // 0x142916820: imul rax, r11
    rax = v8042;

    // 0x142916826: mov esi, dword ptr [rbp - 0x58]
    rsi = t205;

    // 0x14291682c: seta dil
    rdi = t230;

    // 0x142916830: add ecx, edi
    rcx = t231;

    // 0x142916832: mov ebx, ecx
    rbx = t231;

    // 0x142916834: shl rcx, 0x1b
    rcx = t232;

    // 0x142916838: or rcx, r12
    rcx = v8080;

    // 0x142916840: and ebx, esi
    rbx = t233;

    // 0x142916842: add r15d, edi
    r15 = t234;

    // 0x142916845: and r15d, esi
    r15 = t235;

    // 0x14291684f: seta r8b
    r8 = t236;

    // 0x142916853: add r13d, edi
    r13 = t237;

    // 0x14291685f: sete sil
    rsi = t238;

    // 0x142916863: and esi, edi
    rsi = t239;

    // 0x142916865: or esi, r8d
    rsi = t240;

    // 0x142916868: add esi, r14d
    rsi = t240;

    // 0x142916870: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x142916877: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6071;

    // 0x142916882: mov r8, qword ptr [rbp - 0x70]
    r8 = v6336;

    // 0x14291688b: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6920;

    // 0x142916897: mov r8, qword ptr [rbp - 0x50]
    r8 = v7014;

    // 0x1429168a0: mov r8, qword ptr [rbp - 0x68]
    r8 = v7460;

    // 0x1429168a9: mov r8, qword ptr [rbp - 0x48]
    r8 = v7589;

    // 0x1429168b5: seta dil
    rdi = t241;

    // 0x1429168b9: or edi, edx
    rdi = t242;

    // 0x1429168bb: sub esi, edi
    rsi = t243;

    // 0x1429168c7: and rcx, rdx
    rcx = t244;

    // 0x1429168ca: shl rsi, 0x36
    rsi = t245;

    // 0x1429168ce: or rcx, rsi
    rcx = t246;

    // 0x1429168d1: sub rcx, r9
    rcx = t247;

    // 0x1429168d4: lea rdx, [rax + r9]
    rdx = t248;

    // 0x1429168d8: sub rcx, rax
    rcx = t249;

    // 0x1429168db: sub r10, rax
    r10 = t250;

    // 0x1429168de: mov r15, qword ptr [rbp - 0x30]
    r15 = v4879;

    // 0x1429168e2: imul rcx, r15
    rcx = v8334;

    // 0x1429168e6: add rdx, rcx
    rdx = t251;

    // 0x1429168e9: sub r10, rcx
    r10 = t252;

    // 0x1429168ec: mov rdi, qword ptr [rbp - 8]
    rdi = v6898;

    // 0x1429168f4: add r10, rdx
    r10 = v8356;

    // 0x142916910: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3200;

    // 0x142916927: imul rcx, qword ptr [rbp - 0x98]
    rcx = v8418;

    // 0x142916947: mov rax, qword ptr [rbp - 0xd8]
    rax = v3213;

    // 0x14291694e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3258;

    // 0x142916955: sub rax, rcx
    rax = v8459;

    // 0x142916958: mov rdx, rdi
    rdx = v8372;

    // 0x14291695b: or rdx, r15
    rdx = v8350;

    // 0x14291695e: imul rdx, rax
    rdx = v8463;

    // 0x142916962: add rdx, rcx
    rdx = v8480;

    // 0x14291696d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6951;

    // 0x142916984: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3146;

    // 0x14291698b: and rax, r14
    rax = t253;

    // 0x14291698e: add rax, rax
    rax = t254;

    // 0x14291699b: lea rdx, [r14 + r10]
    rdx = t255;

    // 0x14291699f: mov rdi, rdx
    rdi = v8533;

    // 0x1429169a2: sub rdx, rax
    rdx = t256;

    // 0x1429169a5: mov r9, qword ptr [rbp - 0x138]
    r9 = v3239;

    // 0x1429169ac: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7326;

    // 0x1429169b0: sub r9, rsi
    r9 = v8545;

    // 0x1429169b9: mov rbx, r11
    rbx = v8044;

    // 0x1429169bc: mov r13, qword ptr [rbp - 0x18]
    r13 = v4984;

    // 0x1429169d1: and rdi, r8
    rdi = t257;

    // 0x1429169d4: mov rax, r14
    rax = v8514;

    // 0x1429169d7: shr rax, 0x25
    rax = t258;

    // 0x1429169db: shr r14, 0x24
    r14 = t259;

    // 0x1429169df: and r14d, 0x11fc979
    r14 = t260;

    // 0x1429169e9: adc eax, 0
    rax = t261;

    // 0x1429169ec: and rdx, r8
    rdx = t262;

    // 0x1429169f2: sbb eax, r14d
    rax = t263;

    // 0x1429169f5: add eax, 0x48fe4bc
    rax = t264;

    // 0x1429169fa: shl rax, 0x25
    rax = t265;

    // 0x1429169fe: or rax, rdx
    rax = t266;

    // 0x142916a01: sub rax, rsi
    rax = v8671;

    // 0x142916a04: sub rax, rcx
    rax = v8678;

    // 0x142916a0c: add rax, rcx
    rax = v8577;

    // 0x142916a0f: add rsi, rax
    rsi = v8698;

    // 0x142916a12: mov rcx, r9
    rcx = v8549;

    // 0x142916a15: sub rcx, rax
    rcx = v8714;

    // 0x142916a1b: mov r11, qword ptr [rbp - 0x28]
    r11 = v5795;

    // 0x142916a23: add rsi, rax
    rsi = v8734;

    // 0x142916a26: sub rcx, rax
    rcx = v8716;

    // 0x142916a29: mov r14, qword ptr [rbp - 0x20]
    r14 = v5910;

    // 0x142916a31: add rcx, rsi
    rcx = v8738;

    // 0x142916a3c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4666;

    // 0x142916a43: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5055;

    // 0x142916a5e: add rax, rcx
    rax = v8779;

    // 0x142916a61: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5517;

    // 0x142916a78: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5486;

    // 0x142916a83: add rcx, rax
    rcx = v8805;

    // 0x142916a97: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3064;

    // 0x142916a9e: lea rdx, [rax + rdi]
    rdx = v8861;

    // 0x142916ab5: add rcx, rax
    rcx = v8883;

    // 0x142916ac9: add rax, rsi
    rax = v8901;

    // 0x142916ae1: add rax, qword ptr [rbp - 0x108]
    rax = t267;

    // 0x142916afa: imul r9, rbx
    r9 = v8961;

    // 0x142916b0b: imul rax, r15
    rax = v8969;

    // 0x142916b24: sub r9, rdx
    r9 = v8981;

    // 0x142916b39: sub r9, rsi
    r9 = v8997;

    // 0x142916b4d: imul rbx, r8
    rbx = v9039;

    // 0x142916b51: sub r9, rcx
    r9 = v9019;

    // 0x142916b5b: sub r9, r8
    r9 = v9045;

    // 0x142916b5e: mov r10, r9
    r10 = v9065;

    // 0x142916b7c: add rbx, rdx
    rbx = v9097;

    // 0x142916b7f: add rbx, rsi
    rbx = v9105;

    // 0x142916b82: add rbx, rcx
    rbx = v9113;

    // 0x142916b85: add rbx, r8
    rbx = v9121;

    // 0x142916b88: add rbx, r9
    rbx = v9129;

    // 0x142916ba6: pop rbp
    rbp = v2057;

    // 0x1403c8dd7: mov rsp, r12
    rsp = v8202;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8217;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8230;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8243;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8256;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8269;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8378;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8440;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8484;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8760;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9195;

    // 0x14014ff7b: mov rax, rcx
    rax = v9189;

    // 0x14014ff88: mov r10, rsi
    r10 = v9323;

    // 0x14014ff8b: imul r10, r8
    r10 = t268;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9331;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t269;

    // 0x14014ff96: mov rcx, r10
    rcx = v9331;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t270;

    // 0x14014ff9d: shr rbx, cl
    rbx = t271;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9245;

    // 0x14014ffa3: xor rbx, r10
    rbx = t272;

    // 0x14014ffa6: imul rbx, r8
    rbx = t273;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t274;

    // 0x14014ffad: shl rax, 0x30
    rax = t275;

    // 0x14014ffb1: or rax, r9
    rax = t276;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t277;

    // 0x14014ffc9: neg rcx
    rcx = t278;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t279;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t280;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t281;

    // 0x14014fff8: imul rdx, rbx
    rdx = t282;

    // 0x140150003: sub r9, rdx
    r9 = t283;

    // 0x140150006: mov rdx, rax
    rdx = v9387;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t284;
    *(uint8_t*)0x7fff001fee4e = t285;
    *(uint8_t*)0x7fff001fee4d = t286;
    *(uint8_t*)0x7fff001fee4c = t287;
    *(uint8_t*)0x7fff001fee4b = t288;
    *(uint8_t*)0x7fff001fee4a = t289;
    *(uint8_t*)0x7fff001fee49 = t290;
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
    *(uint8_t*)0x7fff001fee77 = t291;
    *(uint8_t*)0x7fff001fee76 = t292;
    *(uint8_t*)0x7fff001fee75 = t293;
    *(uint8_t*)0x7fff001fee74 = t294;
    *(uint8_t*)0x7fff001fee73 = t295;
    *(uint8_t*)0x7fff001fee72 = t296;
    *(uint8_t*)0x7fff001fee71 = t297;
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
    *(uint8_t*)0x7fff001fee97 = t298;
    *(uint8_t*)0x7fff001fee96 = t299;
    *(uint8_t*)0x7fff001fee95 = t300;
    *(uint8_t*)0x7fff001fee94 = t301;
    *(uint8_t*)0x7fff001fee93 = t302;
    *(uint8_t*)0x7fff001fee92 = t303;
    *(uint8_t*)0x7fff001fee91 = t304;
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
    *(uint8_t*)0x7fff001feecf = t305;
    *(uint8_t*)0x7fff001feece = t306;
    *(uint8_t*)0x7fff001feecd = t307;
    *(uint8_t*)0x7fff001feecc = t308;
    *(uint8_t*)0x7fff001feecb = t309;
    *(uint8_t*)0x7fff001feeca = t310;
    *(uint8_t*)0x7fff001feec9 = t311;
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
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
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
    *(uint8_t*)0x7fff001fef2f = t319;
    *(uint8_t*)0x7fff001fef2e = t320;
    *(uint8_t*)0x7fff001fef2d = t321;
    *(uint8_t*)0x7fff001fef2c = t322;
    *(uint8_t*)0x7fff001fef2b = t323;
    *(uint8_t*)0x7fff001fef2a = t324;
    *(uint8_t*)0x7fff001fef29 = t325;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t326;
    *(uint8_t*)0x7fff001fef3e = t327;
    *(uint8_t*)0x7fff001fef3d = t328;
    *(uint8_t*)0x7fff001fef3c = t329;
    *(uint8_t*)0x7fff001fef3b = t330;
    *(uint8_t*)0x7fff001fef3a = t331;
    *(uint8_t*)0x7fff001fef39 = t332;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t333;
    *(uint8_t*)0x7fff001fef46 = t334;
    *(uint8_t*)0x7fff001fef45 = t335;
    *(uint8_t*)0x7fff001fef44 = t336;
    *(uint8_t*)0x7fff001fef43 = t337;
    *(uint8_t*)0x7fff001fef42 = t338;
    *(uint8_t*)0x7fff001fef41 = t339;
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
    *(uint8_t*)0x7fff001fef67 = t340;
    *(uint8_t*)0x7fff001fef66 = t341;
    *(uint8_t*)0x7fff001fef65 = t342;
    *(uint8_t*)0x7fff001fef64 = t343;
    *(uint8_t*)0x7fff001fef63 = t344;
    *(uint8_t*)0x7fff001fef62 = t345;
    *(uint8_t*)0x7fff001fef61 = t346;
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
    *(uint8_t*)0x7fff001fef97 = t347;
    *(uint8_t*)0x7fff001fef96 = t348;
    *(uint8_t*)0x7fff001fef95 = t349;
    *(uint8_t*)0x7fff001fef94 = t350;
    *(uint8_t*)0x7fff001fef93 = t351;
    *(uint8_t*)0x7fff001fef92 = t352;
    *(uint8_t*)0x7fff001fef91 = t353;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t354;
    *(uint8_t*)0x7fff001fef9e = t355;
    *(uint8_t*)0x7fff001fef9d = t356;
    *(uint8_t*)0x7fff001fef9c = t357;
    *(uint8_t*)0x7fff001fef9b = t358;
    *(uint8_t*)0x7fff001fef9a = t359;
    *(uint8_t*)0x7fff001fef99 = t360;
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
    *(uint8_t*)0x7fff001fefb7 = t361;
    *(uint8_t*)0x7fff001fefb6 = t362;
    *(uint8_t*)0x7fff001fefb5 = t363;
    *(uint8_t*)0x7fff001fefb4 = t364;
    *(uint8_t*)0x7fff001fefb3 = t365;
    *(uint8_t*)0x7fff001fefb2 = t366;
    *(uint8_t*)0x7fff001fefb1 = t367;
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

    // 0x140434fb6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425d89fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425d8a0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429158a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t340;
    *(uint8_t*)0x7fff001fee36 = t341;
    *(uint8_t*)0x7fff001fee35 = t342;
    *(uint8_t*)0x7fff001fee34 = t343;
    *(uint8_t*)0x7fff001fee33 = t344;
    *(uint8_t*)0x7fff001fee32 = t345;
    *(uint8_t*)0x7fff001fee31 = t346;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429158c0: lea eax, [rdx + 0x58]
    *(bytes<0>*)<sym> = t368;

    // 0x1429158c8: and eax, ecx
    *(bytes<0>*)<sym> = t369;

    // 0x1429158d6: cmp eax, 0x58
    *(bytes<0>*)<sym> = t370;

    // 0x1429158dc: add ecx, edx
    *(bytes<0>*)<sym> = t371;

    // 0x1429158ee: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t372;
    *(uint8_t*)0x7fff001fee0e = t373;
    *(uint8_t*)0x7fff001fee0d = t374;
    *(uint8_t*)0x7fff001fee0c = t375;
    *(uint8_t*)0x7fff001fee0b = t376;
    *(uint8_t*)0x7fff001fee0a = t377;
    *(uint8_t*)0x7fff001fee09 = t378;
    *(uint64_t*)0x7fff001fee08 = v2811;

    // 0x1429158f8: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t379;

    // 0x142915902: and edi, edx
    *(bytes<0>*)<sym> = t380;

    // 0x142915904: add edi, esi
    *(bytes<0>*)<sym> = t381;

    // 0x142915926: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3544e0b859c1cc11;

    // 0x14291592c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2957;

    // 0x14291593f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3544e0b859c1cc12;

    // 0x14291597b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc64a16559dadf200;

    // 0x142915985: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3051;

    // 0x14291598d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xc1;
    *(uint8_t*)0x7fff001fed4e = 0x74;
    *(uint8_t*)0x7fff001fed4d = 0x82;
    *(uint8_t*)0x7fff001fed4c = 0x94;
    *(uint8_t*)0x7fff001fed4b = 0xae;
    *(uint8_t*)0x7fff001fed4a = 0xb9;
    *(uint8_t*)0x7fff001fed49 = 0x6c;
    *(uint64_t*)0x7fff001fed48 = v3064;

    // 0x1429159a9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t382;
    *(uint8_t*)0x7fff001fedc6 = t383;
    *(uint8_t*)0x7fff001fedc5 = t384;
    *(uint8_t*)0x7fff001fedc4 = t385;
    *(uint8_t*)0x7fff001fedc3 = t386;
    *(uint8_t*)0x7fff001fedc2 = t387;
    *(uint8_t*)0x7fff001fedc1 = t388;
    *(uint64_t*)0x7fff001fedc0 = v3103;

    // 0x1429159b6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t389;
    *(uint8_t*)0x7fff001fed96 = t390;
    *(uint8_t*)0x7fff001fed95 = t391;
    *(uint8_t*)0x7fff001fed94 = t392;
    *(uint8_t*)0x7fff001fed93 = t393;
    *(uint8_t*)0x7fff001fed92 = t394;
    *(uint8_t*)0x7fff001fed91 = t395;
    *(uint64_t*)0x7fff001fed90 = v3120;

    // 0x1429159c2: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3133;

    // 0x1429159ce: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t396;
    *(uint8_t*)0x7fff001fed6e = t397;
    *(uint8_t*)0x7fff001fed6d = t398;
    *(uint8_t*)0x7fff001fed6c = t399;
    *(uint8_t*)0x7fff001fed6b = t400;
    *(uint8_t*)0x7fff001fed6a = t401;
    *(uint8_t*)0x7fff001fed69 = t402;
    *(uint64_t*)0x7fff001fed68 = v3146;

    // 0x1429159dd: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t403;
    *(uint8_t*)0x7fff001fedee = t404;
    *(uint8_t*)0x7fff001feded = t405;
    *(uint8_t*)0x7fff001fedec = t406;
    *(uint8_t*)0x7fff001fedeb = t407;
    *(uint8_t*)0x7fff001fedea = t408;
    *(uint8_t*)0x7fff001fede9 = t409;
    *(uint64_t*)0x7fff001fede8 = v3159;

    // 0x1429159e9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3172;

    // 0x1429159fd: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t410;
    *(uint8_t*)0x7fff001fed7e = t411;
    *(uint8_t*)0x7fff001fed7d = t412;
    *(uint8_t*)0x7fff001fed7c = t413;
    *(uint8_t*)0x7fff001fed7b = t414;
    *(uint8_t*)0x7fff001fed7a = t415;
    *(uint8_t*)0x7fff001fed79 = t416;
    *(uint64_t*)0x7fff001fed78 = v3187;

    // 0x142915a0c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3200;

    // 0x142915a1b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t417;
    *(uint8_t*)0x7fff001fed5e = t418;
    *(uint8_t*)0x7fff001fed5d = t419;
    *(uint8_t*)0x7fff001fed5c = t420;
    *(uint8_t*)0x7fff001fed5b = t421;
    *(uint8_t*)0x7fff001fed5a = t422;
    *(uint8_t*)0x7fff001fed59 = t423;
    *(uint64_t*)0x7fff001fed58 = v3213;

    // 0x142915a2a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t424;
    *(uint8_t*)0x7fff001fed66 = t425;
    *(uint8_t*)0x7fff001fed65 = t426;
    *(uint8_t*)0x7fff001fed64 = t427;
    *(uint8_t*)0x7fff001fed63 = t428;
    *(uint8_t*)0x7fff001fed62 = t429;
    *(uint8_t*)0x7fff001fed61 = t430;
    *(uint64_t*)0x7fff001fed60 = v3226;

    // 0x142915a39: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t431;
    *(uint8_t*)0x7fff001fecfe = t432;
    *(uint8_t*)0x7fff001fecfd = t433;
    *(uint8_t*)0x7fff001fecfc = t434;
    *(uint8_t*)0x7fff001fecfb = t435;
    *(uint8_t*)0x7fff001fecfa = t436;
    *(uint8_t*)0x7fff001fecf9 = t437;
    *(uint64_t*)0x7fff001fecf8 = v3239;

    // 0x142915aaf: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3258;

    // 0x142915ae5: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3303;

    // 0x142915aec: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x142915b6a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142915b83: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3595;

    // 0x142915baa: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3030;

    // 0x142915bd9: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3737;

    // 0x142915c3e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xac7f8703d9596321;

    // 0x142915c44: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3873;

    // 0x142915c58: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xac7f8703d9596322;

    // 0x142915c5f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3903;

    // 0x142915c6c: lea esi, [rcx + rdx]
    *(bytes<0>*)<sym> = t438;

    // 0x142915c74: and esi, eax
    *(bytes<0>*)<sym> = t439;

    // 0x142915c7f: cmp esi, edx
    *(bytes<0>*)<sym> = t440;

    // 0x142915c84: add r13d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x142915c95: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t442;

    // 0x142915ca3: movzx eax, al
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x142915cba: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t445;
    *(uint8_t*)0x7fff001fedb6 = t446;
    *(uint8_t*)0x7fff001fedb5 = t447;
    *(uint8_t*)0x7fff001fedb4 = t448;
    *(uint8_t*)0x7fff001fedb3 = t449;
    *(uint8_t*)0x7fff001fedb2 = t450;
    *(uint8_t*)0x7fff001fedb1 = t451;
    *(uint64_t*)0x7fff001fedb0 = v4035;

    // 0x142915ccd: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3185;

    // 0x142915ce7: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4140;

    // 0x142915d0a: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x142915d21: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142915db6: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4428;

    // 0x142915e22: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint64_t*)0x7fff001fedd0 = v4552;

    // 0x142915e89: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xc9;
    *(uint8_t*)0x7fff001fed16 = 0x9a;
    *(uint8_t*)0x7fff001fed15 = 0x80;
    *(uint8_t*)0x7fff001fed14 = 0x25;
    *(uint8_t*)0x7fff001fed13 = 0x9d;
    *(uint8_t*)0x7fff001fed12 = 0x96;
    *(uint8_t*)0x7fff001fed11 = 0xe7;
    *(uint64_t*)0x7fff001fed10 = v4666;

    // 0x142915f17: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4831;

    // 0x142915f44: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4879;

    // 0x142915f8b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb2209910ffa70b7;

    // 0x142915f9f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4984;

    // 0x142915fd2: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x18;
    *(uint8_t*)0x7fff001fed1e = 0x17;
    *(uint8_t*)0x7fff001fed1d = 0xba;
    *(uint8_t*)0x7fff001fed1c = 0xc4;
    *(uint8_t*)0x7fff001fed1b = 0x81;
    *(uint8_t*)0x7fff001fed1a = 0x4a;
    *(uint8_t*)0x7fff001fed19 = 0x13;
    *(uint64_t*)0x7fff001fed18 = v5055;

    // 0x1429160bc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5332;

    // 0x142916109: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x69d1fda67fda934;

    // 0x142916141: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5486;

    // 0x142916152: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x8b;
    *(uint8_t*)0x7fff001fed26 = 0xf5;
    *(uint8_t*)0x7fff001fed25 = 0x6e;
    *(uint8_t*)0x7fff001fed24 = 0x2e;
    *(uint8_t*)0x7fff001fed23 = 0xc2;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0x93;
    *(uint64_t*)0x7fff001fed20 = v5517;

    // 0x14291624a: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5795;

    // 0x142916296: cmp r13, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x1429162e7: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t453;
    *(uint8_t*)0x7fff001fed2e = t454;
    *(uint8_t*)0x7fff001fed2d = t455;
    *(uint8_t*)0x7fff001fed2c = t456;
    *(uint8_t*)0x7fff001fed2b = t457;
    *(uint8_t*)0x7fff001fed2a = t458;
    *(uint8_t*)0x7fff001fed29 = t459;
    *(uint64_t*)0x7fff001fed28 = v5966;

    // 0x142916324: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5910;

    // 0x14291632f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x69;
    *(uint8_t*)0x7fff001fed8e = 0xd6;
    *(uint8_t*)0x7fff001fed8d = 0x8c;
    *(uint8_t*)0x7fff001fed8c = 0xe;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0x5e;
    *(uint8_t*)0x7fff001fed89 = 0x51;
    *(uint64_t*)0x7fff001fed88 = v6071;

    // 0x142916336: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0xa2;
    *(uint8_t*)0x7fff001fed36 = 0x64;
    *(uint8_t*)0x7fff001fed35 = 0xd7;
    *(uint8_t*)0x7fff001fed34 = 0x72;
    *(uint8_t*)0x7fff001fed33 = 0xd4;
    *(uint8_t*)0x7fff001fed32 = 0x27;
    *(uint8_t*)0x7fff001fed31 = 0xc5;
    *(uint64_t*)0x7fff001fed30 = v4310;

    // 0x142916349: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5902;

    // 0x1429163ae: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6274;

    // 0x1429163c3: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6314;

    // 0x1429163ce: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t460;
    *(uint8_t*)0x7fff001fedc6 = t461;
    *(uint8_t*)0x7fff001fedc5 = t462;
    *(uint8_t*)0x7fff001fedc4 = t463;
    *(uint8_t*)0x7fff001fedc3 = t464;
    *(uint8_t*)0x7fff001fedc2 = t465;
    *(uint8_t*)0x7fff001fedc1 = t466;
    *(uint64_t*)0x7fff001fedc0 = v6336;

    // 0x1429163e5: mov edx, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x1429163ef: and edx, r12d
    *(bytes<0>*)<sym> = t468;

    // 0x1429163f2: add edx, edx
    *(bytes<0>*)<sym> = t469;

    // 0x1429163f4: lea edi, [r9 + r12]
    *(bytes<0>*)<sym> = t470;

    // 0x1429163fa: sub edi, edx
    *(bytes<0>*)<sym> = t471;

    // 0x14291640a: and edx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x14291640c: mov esi, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x142916414: and esi, eax
    *(bytes<0>*)<sym> = t473;

    // 0x142916416: and ecx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x142916418: and edi, eax
    *(bytes<0>*)<sym> = t475;

    // 0x142916428: mov r11d, r14d
    *(bytes<0>*)<sym> = t476;

    // 0x14291642b: and r11d, eax
    *(bytes<0>*)<sym> = t477;

    // 0x14291642e: add r14d, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x142916433: cmp esi, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x14291643a: cmp edi, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x142916440: add r14d, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x142916446: sub r14d, edx
    *(bytes<0>*)<sym> = t482;

    // 0x142916449: sub r14d, esi
    *(bytes<0>*)<sym> = t483;

    // 0x142916464: and r15d, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x142916467: and r10d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x14291646a: and r13d, eax
    *(bytes<0>*)<sym> = t486;

    // 0x14291647d: cmp r11d, r10d
    *(bytes<0>*)<sym> = t487;

    // 0x142916483: add r8d, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x142916489: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t489;

    // 0x142916494: and r11d, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x142916497: or r11d, eax
    *(bytes<0>*)<sym> = t491;

    // 0x14291649c: cmp r13d, r10d
    *(bytes<0>*)<sym> = t492;

    // 0x1429164a2: add edx, esi
    *(bytes<0>*)<sym> = t493;

    // 0x1429164a4: neg edx
    *(bytes<0>*)<sym> = t494;

    // 0x1429164a8: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t495;

    // 0x1429164b1: and ebx, esi
    *(bytes<0>*)<sym> = t496;

    // 0x1429164b3: or ebx, eax
    *(bytes<0>*)<sym> = t497;

    // 0x1429164b5: add ebx, r15d
    *(bytes<0>*)<sym> = t498;

    // 0x1429164b8: add r14d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x1429164bb: add r14d, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x1429164be: sub r14d, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x142916521: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6898;

    // 0x14291652c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t502;
    *(uint8_t*)0x7fff001fed96 = t503;
    *(uint8_t*)0x7fff001fed95 = t504;
    *(uint8_t*)0x7fff001fed94 = t505;
    *(uint8_t*)0x7fff001fed93 = t506;
    *(uint8_t*)0x7fff001fed92 = t507;
    *(uint8_t*)0x7fff001fed91 = t508;
    *(uint64_t*)0x7fff001fed90 = v6920;

    // 0x142916548: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6951;

    // 0x142916574: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7014;

    // 0x142916578: mov ecx, r12d
    *(bytes<0>*)<sym> = t509;

    // 0x142916581: and ecx, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x142916584: mov edx, r12d
    *(bytes<0>*)<sym> = t509;

    // 0x142916587: and edx, 0x176a96b3
    *(bytes<0>*)<sym> = t511;

    // 0x14291658d: add edx, edx
    *(bytes<0>*)<sym> = t512;

    // 0x14291658f: lea ebx, [r12 + 0x376a96b3]
    *(bytes<0>*)<sym> = t513;

    // 0x142916597: and ebx, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x14291659a: neg edx
    *(bytes<0>*)<sym> = t515;

    // 0x14291659c: add edx, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x14291659f: add edx, 0x376a96b3
    *(bytes<0>*)<sym> = t517;

    // 0x1429165a5: and edx, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x1429165af: mov edi, esi
    *(bytes<0>*)<sym> = t519;

    // 0x1429165b1: and edi, r10d
    *(bytes<0>*)<sym> = t520;

    // 0x1429165c1: and r10d, 0x2d1db409
    *(bytes<0>*)<sym> = t521;

    // 0x1429165cb: cmp edx, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x1429165d1: cmp ebx, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1429165d3: adc esi, 0x368eda04
    *(bytes<0>*)<sym> = t524;

    // 0x1429165db: sub ecx, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x1429165de: sub ecx, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x1429165ea: and ebx, r14d
    *(bytes<0>*)<sym> = t527;

    // 0x1429165ed: and esi, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x1429165fe: cmp ebx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x142916603: add r10d, r8d
    *(bytes<0>*)<sym> = t530;

    // 0x142916606: neg r10d
    *(bytes<0>*)<sym> = t531;

    // 0x142916609: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t532;

    // 0x14291661d: cmp esi, edi
    *(bytes<0>*)<sym> = t533;

    // 0x142916631: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7326;

    // 0x142916644: mov qword ptr [r10 + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7349;

    // 0x14291665b: movzx ecx, cl
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x142916692: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7430;

    // 0x1429166a3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t536;
    *(uint8_t*)0x7fff001fedce = t537;
    *(uint8_t*)0x7fff001fedcd = t538;
    *(uint8_t*)0x7fff001fedcc = t539;
    *(uint8_t*)0x7fff001fedcb = t540;
    *(uint8_t*)0x7fff001fedca = t541;
    *(uint8_t*)0x7fff001fedc9 = t542;
    *(uint64_t*)0x7fff001fedc8 = v7460;

    // 0x142916714: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t543;
    *(uint8_t*)0x7fff001fedee = t544;
    *(uint8_t*)0x7fff001feded = t545;
    *(uint8_t*)0x7fff001fedec = t546;
    *(uint8_t*)0x7fff001fedeb = t547;
    *(uint8_t*)0x7fff001fedea = t548;
    *(uint8_t*)0x7fff001fede9 = t549;
    *(uint64_t*)0x7fff001fede8 = v7589;

    // 0x142916729: or eax, edx
    *(bytes<0>*)<sym> = t550;

    // 0x14291672b: lea r12d, [r9 + rdx]
    *(bytes<0>*)<sym> = t550;

    // 0x14291673f: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142916742: mov eax, edx
    *(bytes<0>*)<sym> = t550;

    // 0x142916744: and eax, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x142916746: and esi, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x14291674b: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = t553;
    *(uint8_t*)0x7fff001fedda = t554;
    *(uint8_t*)0x7fff001fedd9 = t555;
    *(uint32_t*)0x7fff001fedd8 = v7664;

    // 0x142916758: mov ebx, r13d
    *(bytes<0>*)<sym> = t556;

    // 0x14291675b: and ebx, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x142916768: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14291676d: or edi, r13d
    *(bytes<0>*)<sym> = t556;

    // 0x142916770: lea r15d, [rsi + r13]
    *(bytes<0>*)<sym> = t556;

    // 0x14291677c: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142916786: cmp r12d, r10d
    *(bytes<0>*)<sym> = t558;

    // 0x142916795: lea r14d, [r9 + rdx]
    *(bytes<0>*)<sym> = t559;

    // 0x142916799: or r9d, edx
    *(bytes<0>*)<sym> = t559;

    // 0x14291679f: sub ecx, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x1429167ae: and r10d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x1429167bc: and eax, edx
    *(bytes<0>*)<sym> = t562;

    // 0x1429167c0: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429167ca: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429167dd: cmp r10d, eax
    *(bytes<0>*)<sym> = t563;

    // 0x1429167e4: add edi, r11d
    *(bytes<0>*)<sym> = t564;

    // 0x1429167e7: neg edi
    *(bytes<0>*)<sym> = t565;

    // 0x1429167eb: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t566;

    // 0x1429167f4: and edx, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x1429167f7: or esi, edx
    *(bytes<0>*)<sym> = t568;

    // 0x1429167f9: sub ebx, esi
    *(bytes<0>*)<sym> = t569;

    // 0x142916829: cmp dword ptr [rbp - 0x60], esi
    *(bytes<0>*)<sym> = t558;

    // 0x142916830: add ecx, edi
    *(bytes<0>*)<sym> = t570;

    // 0x142916840: and ebx, esi
    *(bytes<0>*)<sym> = t571;

    // 0x142916842: add r15d, edi
    *(bytes<0>*)<sym> = t572;

    // 0x142916845: and r15d, esi
    *(bytes<0>*)<sym> = t573;

    // 0x14291684b: cmp dword ptr [rbp - 0x80], r15d
    *(bytes<0>*)<sym> = t574;

    // 0x142916853: add r13d, edi
    *(bytes<0>*)<sym> = t575;

    // 0x142916858: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t576;

    // 0x142916863: and esi, edi
    *(bytes<0>*)<sym> = t577;

    // 0x142916865: or esi, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x14291686d: cmp ebx, r15d
    *(bytes<0>*)<sym> = t579;

    // 0x14291687e: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0x69;
    *(uint8_t*)0x7fff001fee46 = 0xd6;
    *(uint8_t*)0x7fff001fee45 = 0x8c;
    *(uint8_t*)0x7fff001fee44 = 0xe;
    *(uint8_t*)0x7fff001fee43 = 0x7f;
    *(uint8_t*)0x7fff001fee42 = 0x5e;
    *(uint8_t*)0x7fff001fee41 = 0x51;
    *(uint64_t*)0x7fff001fee40 = v8204;

    // 0x142916886: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v8217;

    // 0x142916892: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t587;
    *(uint8_t*)0x7fff001fee76 = t588;
    *(uint8_t*)0x7fff001fee75 = t589;
    *(uint8_t*)0x7fff001fee74 = t590;
    *(uint8_t*)0x7fff001fee73 = t591;
    *(uint8_t*)0x7fff001fee72 = t592;
    *(uint8_t*)0x7fff001fee71 = t593;
    *(uint64_t*)0x7fff001fee70 = v8230;

    // 0x14291689b: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v8243;

    // 0x1429168a4: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t594;
    *(uint8_t*)0x7fff001fee96 = t595;
    *(uint8_t*)0x7fff001fee95 = t596;
    *(uint8_t*)0x7fff001fee94 = t597;
    *(uint8_t*)0x7fff001fee93 = t598;
    *(uint8_t*)0x7fff001fee92 = t599;
    *(uint8_t*)0x7fff001fee91 = t600;
    *(uint64_t*)0x7fff001fee90 = v8256;

    // 0x1429168ad: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t601;
    *(uint8_t*)0x7fff001feece = t602;
    *(uint8_t*)0x7fff001feecd = t603;
    *(uint8_t*)0x7fff001feecc = t604;
    *(uint8_t*)0x7fff001feecb = t605;
    *(uint8_t*)0x7fff001feeca = t606;
    *(uint8_t*)0x7fff001feec9 = t607;
    *(uint64_t*)0x7fff001feec8 = v8269;

    // 0x1429168b9: or edi, edx
    *(bytes<0>*)<sym> = t608;

    // 0x1429168bb: sub esi, edi
    *(bytes<0>*)<sym> = t609;

    // 0x1429168f7: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t610;
    *(uint8_t*)0x7fff001fef2e = t611;
    *(uint8_t*)0x7fff001fef2d = t612;
    *(uint8_t*)0x7fff001fef2c = t613;
    *(uint8_t*)0x7fff001fef2b = t614;
    *(uint8_t*)0x7fff001fef2a = t615;
    *(uint8_t*)0x7fff001fef29 = t616;
    *(uint64_t*)0x7fff001fef28 = v8378;

    // 0x14291693f: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8440;

    // 0x142916965: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t617;
    *(uint8_t*)0x7fff001fef46 = t618;
    *(uint8_t*)0x7fff001fef45 = t619;
    *(uint8_t*)0x7fff001fef44 = t620;
    *(uint8_t*)0x7fff001fef43 = t621;
    *(uint8_t*)0x7fff001fef42 = t622;
    *(uint8_t*)0x7fff001fef41 = t623;
    *(uint64_t*)0x7fff001fef40 = v8484;

    // 0x1429169df: and r14d, 0x11fc979
    *(bytes<0>*)<sym> = t624;

    // 0x1429169e6: cmp rdi, r10
    *(bytes<0>*)<sym> = t625;

    // 0x1429169e9: adc eax, 0
    *(bytes<0>*)<sym> = t626;

    // 0x1429169ef: cmp rdi, rdx
    *(bytes<0>*)<sym> = t627;

    // 0x1429169f2: sbb eax, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x1429169f5: add eax, 0x48fe4bc
    *(bytes<0>*)<sym> = t629;

    // 0x142916a34: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8760;

    // 0x142916acc: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8913;

    // 0x142916ae8: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t630;
    *(uint8_t*)0x7fff001fefe6 = t631;
    *(uint8_t*)0x7fff001fefe5 = t632;
    *(uint8_t*)0x7fff001fefe4 = t633;
    *(uint8_t*)0x7fff001fefe3 = t634;
    *(uint8_t*)0x7fff001fefe2 = t635;
    *(uint8_t*)0x7fff001fefe1 = t636;
    *(uint64_t*)0x7fff001fefe0 = v8942;

    // 0x1403c8dda: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x1403c8ddf;

    // 0x1403c8de7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x1403c8deb;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t637;
    *(uint8_t*)0x7fff001feff6 = t638;
    *(uint8_t*)0x7fff001feff5 = t639;
    *(uint8_t*)0x7fff001feff4 = t640;
    *(uint8_t*)0x7fff001feff3 = t641;
    *(uint8_t*)0x7fff001feff2 = t642;
    *(uint8_t*)0x7fff001feff1 = t643;
    *(uint64_t*)0x7fff001feff0 = v9201;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t644;
    *(uint8_t*)0x7fff001fefee = t645;
    *(uint8_t*)0x7fff001fefed = t646;
    *(uint8_t*)0x7fff001fefec = t647;
    *(uint8_t*)0x7fff001fefeb = t648;
    *(uint8_t*)0x7fff001fefea = t649;
    *(uint8_t*)0x7fff001fefe9 = t650;
    *(uint64_t*)0x7fff001fefe8 = v9209;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t651;
    *(uint8_t*)0x7fff001fefe6 = t652;
    *(uint8_t*)0x7fff001fefe5 = t653;
    *(uint8_t*)0x7fff001fefe4 = t654;
    *(uint8_t*)0x7fff001fefe3 = t655;
    *(uint8_t*)0x7fff001fefe2 = t656;
    *(uint8_t*)0x7fff001fefe1 = t657;
    *(uint64_t*)0x7fff001fefe0 = v9241;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t658;
    *(uint8_t*)0x7fff001fefde = t659;
    *(uint8_t*)0x7fff001fefdd = t660;
    *(uint8_t*)0x7fff001fefdc = t661;
    *(uint8_t*)0x7fff001fefdb = t662;
    *(uint8_t*)0x7fff001fefda = t663;
    *(uint8_t*)0x7fff001fefd9 = t664;
    *(uint64_t*)0x7fff001fefd8 = v9239;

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
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;
```
