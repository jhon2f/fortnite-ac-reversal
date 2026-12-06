# Devirtualized pseudocode — chain driver_1403971ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403971ff` |
| seed | `0x82a8a41190c20329` |
| insns_emulated | `10000` |
| expected_insns | `1292` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046f2342` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1200 |
| raw mem_writes | 18608 |
| stmts after lifting | 19808 |
| constant-only writes before fold | 18865 |
| constant-only writes after fold  | 18865 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 18176 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.51 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046f2344
```

## CSE common sub-expressions

```
    t1 = (v3655 - v3590)
    t2 = (v3657 + v3350)
    t3 = (v3676 - v3648)
    t4 = (v3657 + v3460)
    t5 = (v3701 - v3648)
    t6 = (v3709 - v3697)
    t7 = (v3648 + v3590)
    t8 = (v3725 + v3697)
    t9 = (v3733 + v3741)
   t10 = (v5474 ^ v5470)
   t11 = (v5476 * v5470)
   t12 = (v5487 >> 0x3c)
   t13 = (v5496 >> 0x20)
   t14 = (v5498 >> (zext<64>(extract<7:0>(v5489)) & 0x3f))
   t15 = (v5505 ^ v5483)
   t16 = (v5518 * v5470)
   t17 = (v5531 ^ v5529)
   t18 = (v5533 * v5529)
   t19 = (v5544 >> 0x3c)
   t20 = (v5553 >> 0x20)
   t21 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
   t22 = (v5562 ^ v5540)
   t23 = (v5569 * v5529)
   t24 = (v5576 ^ v5525)
   t25 = (v5589 ^ v5587)
   t26 = (v5591 * v5587)
   t27 = (v5602 >> 0x3c)
   t28 = (v5611 >> 0x20)
   t29 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t30 = (v5627 + v5580)
   t31 = (v5620 ^ v5598)
   t32 = (v5637 * v5587)
   t33 = (v5644 ^ v5525)
   t34 = (v5657 ^ v5655)
   t35 = (v5659 * v5655)
   t36 = (v5670 >> 0x3c)
   t37 = (v5679 >> 0x20)
   t38 = (v5681 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
   t39 = (v5695 ^ v5648)
   t40 = (v5688 ^ v5666)
   t41 = (v5704 * v5655)
   t42 = (v5711 ^ v5525)
   t43 = (v5722 ^ v5715)
   t44 = (v5762 - v5755)
   t45 = (v5764 + v5794)
   t46 = (v5724 | v5697)
   t47 = concat(0x0, ((v5882 == 1) ? 0x1 : 0x0))
   t48 = (v5888 ^ v5886)
   t49 = (v5890 * v5886)
   t50 = (v5901 >> 0x3c)
   t51 = (v5910 >> 0x20)
   t52 = (v5912 >> (zext<64>(extract<7:0>(v5903)) & 0x3f))
   t53 = (v5919 ^ v5897)
   t54 = (v5926 * v5886)
   t55 = (v5933 ^ v5525)
   t56 = concat(0x0, ((v5959 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v5963)
   t58 = (v5964 * v5629)
   t59 = (v5975 - v5971)
   t60 = (v5977 + 0x1aa8a)
   t61 = (v6050 - v6057)
   t62 = (v6073 + v6065)
   t63 = (v6384 - v6129)
   t64 = (v6518 - v6129)
   t65 = (v6536 + v6528)
   t66 = (v6760 - v6752)
   t67 = (v6960 - v6129)
   t68 = (v6994 + v6986)
   t69 = (v6752 + v3510)
   t70 = (v7020 + v7012)
   t71 = (v7053 - v7055)
   t72 = -(v7055)
   t73 = (v7243 - v7245)
   t74 = (v7280 + v7245)
   t75 = zext<?>(v7340)
   t76 = zext<?>(v7348)
   t77 = zext<?>(v7374)
   t78 = (v7391 >> 0x15)
   t79 = zext<?>(v7420)
   t80 = zext<?>(v7423)
   t81 = concat(0x0, (((~(v7440) & ~(v7444)) == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, (((~(v7457) & ~(v7461)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v7465)
   t84 = zext<?>(v7474)
   t85 = zext<?>(v7479)
   t86 = zext<?>(v7488)
   t87 = (v7489 << 0x15)
   t88 = zext<?>(v7515)
   t89 = zext<?>(v7523)
   t90 = (v7556 >> 0x2a)
   t91 = zext<?>(v7578)
   t92 = zext<?>(v7581)
   t93 = concat(0x0, (((~(v7598) & ~(v7602)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v7615)
   t95 = concat(0x0, ((v7636 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v7640)
   t97 = zext<?>(v7643)
   t98 = zext<?>(v7651)
   t99 = concat(0x0, (((~(v7668) & ~(v7672)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v7683)
  t101 = zext<?>(v7692)
  t102 = concat(0x0, ((v7713 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v7717)
  t104 = zext<?>(v7720)
  t105 = zext<?>(v7728)
  t106 = zext<?>(v7736)
  t107 = zext<?>(v7747)
  t108 = zext<?>(v7756)
  t109 = (v7757 << 0x2a)
  t110 = (v7506 & v7774)
  t111 = (v7776 | v7767)
  t112 = (v7797 >> 0x3f)
  t113 = zext<?>(v7806)
  t114 = concat(extract<63:8>(v7807), extract<7:0>(v7799))
  t115 = concat(extract<63:8>(v7816), (extract<7:0>(v7816) ^ extract<7:0>(v7799)))
  t116 = zext<?>(v7832)
  t117 = zext<?>(v7840)
  t118 = concat(0x0, (((v7636 == 1) ? 0x1 : 0x0) & v7612))
  t119 = concat(0x0, ((((~(v7598) & ~(v7602)) == 1) ? 0x1 : 0x0) | (((v7636 == 1) ? 0x1 : 0x0) & v7612)))
  t120 = zext<?>(v7891)
  t121 = concat(0xccd2ab707b1133, ((v7905 == 1) ? 0x1 : 0x0))
  t122 = concat(0xccd2ab707b1133, (((v7905 == 1) ? 0x1 : 0x0) & ((((~(v7598) & ~(v7602)) == 1) ? 0x1 : 0x0) | (((v7636 == 1) ? 0x1 : 0x0) & v7612))))
  t123 = concat(0xccd2ab707b1133, ((((v7905 == 1) ? 0x1 : 0x0) & ((((~(v7598) & ~(v7602)) == 1) ? 0x1 : 0x0) | (((v7636 == 1) ? 0x1 : 0x0) & v7612))) | (((~(v7850) & ~(v7854)) == 1) ? 0x1 : 0x0)))
  t124 = concat(0xccd2ab707b1133, (((((v7905 == 1) ? 0x1 : 0x0) & ((((~(v7598) & ~(v7602)) == 1) ? 0x1 : 0x0) | (((v7636 == 1) ? 0x1 : 0x0) & v7612))) | (((~(v7850) & ~(v7854)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7816) ^ extract<7:0>(v7799))))
  t125 = concat(extract<63:8>(v7816), (((~(v7932) & ~(v7936)) == 1) ? 0x1 : 0x0))
  t126 = concat(0x0, (((v7713 == 1) ? 0x1 : 0x0) & v7680))
  t127 = concat(0x0, ((((~(v7668) & ~(v7672)) == 1) ? 0x1 : 0x0) | (((v7713 == 1) ? 0x1 : 0x0) & v7680)))
  t128 = zext<?>(v7954)
  t129 = zext<?>(v7963)
  t130 = concat(extract<63:8>(v7892), ((v7977 == 1) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v7892), (((v7977 == 1) ? 0x1 : 0x0) & ((((~(v7668) & ~(v7672)) == 1) ? 0x1 : 0x0) | (((v7713 == 1) ? 0x1 : 0x0) & v7680))))
  t132 = concat(extract<63:8>(v7892), ((((v7977 == 1) ? 0x1 : 0x0) & ((((~(v7668) & ~(v7672)) == 1) ? 0x1 : 0x0) | (((v7713 == 1) ? 0x1 : 0x0) & v7680))) | (((~(v7932) & ~(v7936)) == 1) ? 0x1 : 0x0)))
  t133 = concat(extract<63:8>(v7892), (((((v7977 == 1) ? 0x1 : 0x0) & ((((~(v7668) & ~(v7672)) == 1) ? 0x1 : 0x0) | (((v7713 == 1) ? 0x1 : 0x0) & v7680))) | (((~(v7932) & ~(v7936)) == 1) ? 0x1 : 0x0)) ^ (((((v7905 == 1) ? 0x1 : 0x0) & ((((~(v7598) & ~(v7602)) == 1) ? 0x1 : 0x0) | (((v7636 == 1) ? 0x1 : 0x0) & v7612))) | (((~(v7850) & ~(v7854)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7816) ^ extract<7:0>(v7799)))))
  t134 = zext<?>(v8003)
  t135 = (v8004 << 0x3f)
  t136 = ((extract<0:0>((v7783 >> 0x3f)) == 0) ? v7783 : (v7783 & (v7783 - 0x8000000000000000)))
  t137 = (v8014 | v8006)
  t138 = (v8341 - v8058)
  t139 = (v8353 + v8058)
  t140 = (v8378 - v8380)
  t141 = (v8448 * v8376)
  t142 = (v8450 - v8380)
  t143 = (v8454 - v8444)
  t144 = (v8474 + v8380)
  t145 = (v8490 - v8058)
  t146 = (v8500 + v8058)
  t147 = (v8556 * v3618)
  t148 = (v8558 + v5832)
  t149 = (v8570 + v5764)
  t150 = concat(extract<63:8>(v9043), 0x0)
  t151 = (v9448 + v8941)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v3523)
  t237 = extract<55:48>(v3523)
  t238 = extract<47:40>(v3523)
  t239 = extract<39:32>(v3523)
  t240 = extract<31:24>(v3523)
  t241 = extract<23:16>(v3523)
  t242 = extract<15:8>(v3523)
  t243 = extract<63:56>(v3536)
  t244 = extract<55:48>(v3536)
  t245 = extract<47:40>(v3536)
  t246 = extract<39:32>(v3536)
  t247 = extract<31:24>(v3536)
  t248 = extract<23:16>(v3536)
  t249 = extract<15:8>(v3536)
  t250 = extract<63:56>(v3549)
  t251 = extract<55:48>(v3549)
  t252 = extract<47:40>(v3549)
  t253 = extract<39:32>(v3549)
  t254 = extract<31:24>(v3549)
  t255 = extract<23:16>(v3549)
  t256 = extract<15:8>(v3549)
  t257 = extract<63:56>(v3577)
  t258 = extract<55:48>(v3577)
  t259 = extract<47:40>(v3577)
  t260 = extract<39:32>(v3577)
  t261 = extract<31:24>(v3577)
  t262 = extract<23:16>(v3577)
  t263 = extract<15:8>(v3577)
  t264 = extract<63:56>(v3592)
  t265 = extract<55:48>(v3592)
  t266 = extract<47:40>(v3592)
  t267 = extract<39:32>(v3592)
  t268 = extract<31:24>(v3592)
  t269 = extract<23:16>(v3592)
  t270 = extract<15:8>(v3592)
  t271 = extract<63:56>(v3605)
  t272 = extract<55:48>(v3605)
  t273 = extract<47:40>(v3605)
  t274 = extract<39:32>(v3605)
  t275 = extract<31:24>(v3605)
  t276 = extract<23:16>(v3605)
  t277 = extract<15:8>(v3605)
  t278 = extract<63:56>(v3618)
  t279 = extract<55:48>(v3618)
  t280 = extract<47:40>(v3618)
  t281 = extract<39:32>(v3618)
  t282 = extract<31:24>(v3618)
  t283 = extract<23:16>(v3618)
  t284 = extract<15:8>(v3618)
  t285 = extract<63:56>(v3590)
  t286 = extract<55:48>(v3590)
  t287 = extract<47:40>(v3590)
  t288 = extract<39:32>(v3590)
  t289 = extract<31:24>(v3590)
  t290 = extract<23:16>(v3590)
  t291 = extract<15:8>(v3590)
  t292 = extract<63:56>(v5764)
  t293 = extract<55:48>(v5764)
  t294 = extract<47:40>(v5764)
  t295 = extract<39:32>(v5764)
  t296 = extract<31:24>(v5764)
  t297 = extract<23:16>(v5764)
  t298 = extract<15:8>(v5764)
  t299 = (v5937 - v5944)
  t300 = (extract<31:0>(v5961) & extract<31:0>(v5884))
  t301 = extract<63:56>(v7034)
  t302 = extract<55:48>(v7034)
  t303 = extract<47:40>(v7034)
  t304 = extract<39:32>(v7034)
  t305 = extract<31:24>(v7034)
  t306 = extract<23:16>(v7034)
  t307 = extract<15:8>(v7034)
  t308 = extract<63:56>(v7197)
  t309 = extract<55:48>(v7197)
  t310 = extract<47:40>(v7197)
  t311 = extract<39:32>(v7197)
  t312 = extract<31:24>(v7197)
  t313 = extract<23:16>(v7197)
  t314 = extract<15:8>(v7197)
  t315 = extract<63:56>(v7284)
  t316 = extract<55:48>(v7284)
  t317 = extract<47:40>(v7284)
  t318 = extract<39:32>(v7284)
  t319 = extract<31:24>(v7284)
  t320 = extract<23:16>(v7284)
  t321 = extract<15:8>(v7284)
  t322 = extract<31:0>(v7338)
  t323 = (v7348 & 0x1fffff)
  t324 = extract<31:0>(v7395)
  t325 = -(v7374)
  t326 = (v7420 + extract<31:0>(v7446))
  t327 = extract<31:0>(v7446)
  t328 = (v7465 - v7423)
  t329 = (v7479 - extract<31:0>(v7463))
  t330 = (v7465 & 0x1fffff)
  t331 = (v7488 & 0x1fffff)
  t332 = extract<63:56>(v7560)
  t333 = extract<55:48>(v7560)
  t334 = extract<47:40>(v7560)
  t335 = extract<39:32>(v7560)
  t336 = extract<31:24>(v7560)
  t337 = extract<23:16>(v7560)
  t338 = extract<15:8>(v7560)
  t339 = extract<31:0>(v7560)
  t340 = -(v7515)
  t341 = (((~(v7440) & ~(v7444)) == 1) ? 0x1 : 0x0)
  t342 = (extract<31:0>(v7395) + v7474)
  t343 = (v7615 & 0x1fffff)
  t344 = extract<31:0>(v7638)
  t345 = (v7640 & v7474)
  t346 = (v7643 | extract<31:0>(v7604))
  t347 = (v7523 - v7515)
  t348 = (((~(v7457) & ~(v7461)) == 1) ? 0x1 : 0x0)
  t349 = extract<31:0>(v7463)
  t350 = (v7423 + extract<31:0>(v7463))
  t351 = -(v7683)
  t352 = (v7692 & 0x1fffff)
  t353 = extract<31:0>(v7715)
  t354 = (v7717 & extract<31:0>(v7463))
  t355 = (v7720 | extract<31:0>(v7674))
  t356 = (v7578 + v7651)
  t357 = (v7736 - v7581)
  t358 = (v7747 - v7728)
  t359 = extract<31:0>(v7799)
  t360 = (v7736 & 0x1fffff)
  t361 = (v7756 & 0x1fffff)
  t362 = -(v7832)
  t363 = (v7651 + extract<31:0>(v7560))
  t364 = (v7891 & 0x1fffff)
  t365 = (v7840 - v7832)
  t366 = (v7728 + v7581)
  t367 = -(v7954)
  t368 = (v7963 & 0x1fffff)
  t369 = (((((v7977 == 1) ? 0x1 : 0x0) & ((((~(v7668) & ~(v7672)) == 1) ? 0x1 : 0x0) | (((v7713 == 1) ? 0x1 : 0x0) & v7680))) | (((~(v7932) & ~(v7936)) == 1) ? 0x1 : 0x0)) ^ (((((v7905 == 1) ? 0x1 : 0x0) & ((((~(v7598) & ~(v7602)) == 1) ? 0x1 : 0x0) | (((v7636 == 1) ? 0x1 : 0x0) & v7612))) | (((~(v7850) & ~(v7854)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7816) ^ extract<7:0>(v7799))))
  t370 = zext<?>(v8002)
  t371 = extract<63:56>(v8357)
  t372 = extract<55:48>(v8357)
  t373 = extract<47:40>(v8357)
  t374 = extract<39:32>(v8357)
  t375 = extract<31:24>(v8357)
  t376 = extract<23:16>(v8357)
  t377 = extract<15:8>(v8357)
  t378 = extract<63:56>(v8504)
  t379 = extract<55:48>(v8504)
  t380 = extract<47:40>(v8504)
  t381 = extract<39:32>(v8504)
  t382 = extract<31:24>(v8504)
  t383 = extract<23:16>(v8504)
  t384 = extract<15:8>(v8504)
  t385 = extract<63:56>(v8537)
  t386 = extract<55:48>(v8537)
  t387 = extract<47:40>(v8537)
  t388 = extract<39:32>(v8537)
  t389 = extract<31:24>(v8537)
  t390 = extract<23:16>(v8537)
  t391 = extract<15:8>(v8537)
  t392 = extract<63:56>(v8941)
  t393 = extract<55:48>(v8941)
  t394 = extract<47:40>(v8941)
  t395 = extract<39:32>(v8941)
  t396 = extract<31:24>(v8941)
  t397 = extract<23:16>(v8941)
  t398 = extract<15:8>(v8941)
  t399 = extract<63:56>(v8954)
  t400 = extract<55:48>(v8954)
  t401 = extract<47:40>(v8954)
  t402 = extract<39:32>(v8954)
  t403 = extract<31:24>(v8954)
  t404 = extract<23:16>(v8954)
  t405 = extract<15:8>(v8954)
  t406 = extract<63:56>(v8967)
  t407 = extract<55:48>(v8967)
  t408 = extract<47:40>(v8967)
  t409 = extract<39:32>(v8967)
  t410 = extract<31:24>(v8967)
  t411 = extract<23:16>(v8967)
  t412 = extract<15:8>(v8967)
  t413 = extract<63:56>(v8993)
  t414 = extract<55:48>(v8993)
  t415 = extract<47:40>(v8993)
  t416 = extract<39:32>(v8993)
  t417 = extract<31:24>(v8993)
  t418 = extract<23:16>(v8993)
  t419 = extract<15:8>(v8993)
  t420 = extract<63:56>(v8482)
  t421 = extract<55:48>(v8482)
  t422 = extract<47:40>(v8482)
  t423 = extract<39:32>(v8482)
  t424 = extract<31:24>(v8482)
  t425 = extract<23:16>(v8482)
  t426 = extract<15:8>(v8482)
  t427 = extract<63:56>(v9030)
  t428 = extract<55:48>(v9030)
  t429 = extract<47:40>(v9030)
  t430 = extract<39:32>(v9030)
  t431 = extract<31:24>(v9030)
  t432 = extract<23:16>(v9030)
  t433 = extract<15:8>(v9030)
  t434 = extract<63:56>(v9043)
  t435 = extract<55:48>(v9043)
  t436 = extract<47:40>(v9043)
  t437 = extract<39:32>(v9043)
  t438 = extract<31:24>(v9043)
  t439 = extract<23:16>(v9043)
  t440 = extract<15:8>(v9043)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423b398c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410acdce: mov rbp, rsp
    rbp = v2783;

    // 0x1410acdd8: mov r15, r12
    r15 = v2673;

    // 0x1410acddb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1410acdf4: mov rdx, rcx
    rdx = v2807;

    // 0x1410acdf7: mov rsi, rcx
    rsi = v2807;

    // 0x1410ace1b: or rdi, rax
    rdi = v2822;

    // 0x1410ace1e: mov r8, rsi
    r8 = v2831;

    // 0x1410ace55: or rdi, rax
    rdi = v2977;

    // 0x1410ace58: mov rax, rsi
    rax = v2831;

    // 0x1410ace5b: mov r9, rsi
    r9 = v2831;

    // 0x1410ace70: btr rdi, 0x3f
    rdi = v2984;

    // 0x1410ace7f: mov r8, r9
    r8 = v2993;

    // 0x1410ace82: xor r8, rsi
    r8 = v3031;

    // 0x1410ace89: mov rcx, r8
    rcx = v3042;

    // 0x1410ace90: mov rax, r8
    rax = v3042;

    // 0x1410ace9a: or rdi, rdx
    rdi = v3029;

    // 0x1410aceae: mov rsi, r9
    rsi = v2993;

    // 0x1410aceb1: mov r10, r9
    r10 = v2993;

    // 0x1410aceb4: xor rsi, rdx
    rsi = v3089;

    // 0x1410acebb: mov rcx, rsi
    rcx = v3102;

    // 0x1410acec2: mov r8, rsi
    r8 = v3102;

    // 0x1410aced6: mov r9, r8
    r9 = v3138;

    // 0x1410acef0: mov rsi, r10
    rsi = v3093;

    // 0x1410acef7: xor rsi, rax
    rsi = v3160;

    // 0x1410acefe: mov rcx, rsi
    rcx = v3182;

    // 0x1410acf05: mov r8, rsi
    r8 = v3182;

    // 0x1410acf2c: or rcx, rdx
    rcx = v3153;

    // 0x1410acf3c: mov rsi, r10
    rsi = v3093;

    // 0x1410acf3f: xor rsi, rdx
    rsi = v3265;

    // 0x1410acf46: mov rcx, rsi
    rcx = v3276;

    // 0x1410acf4d: mov r8, rsi
    r8 = v3276;

    // 0x1410acf6e: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x1410acf87: mov rcx, rax
    rcx = v3346;

    // 0x1410acf8a: mov rbx, rax
    rbx = v3346;

    // 0x1410acf90: imul rcx, rdx
    rcx = v3352;

    // 0x1410acf94: mov r13, rdx
    r13 = v3339;

    // 0x1410acfa9: mov r8, rdx
    r8 = v3383;

    // 0x1410acfd8: mov r14, rdx
    r14 = v3445;

    // 0x1410acfe9: mov rsi, r12
    rsi = v3460;

    // 0x1410acff5: or r14, r8
    r14 = v3447;

    // 0x1410acff8: imul rsi, r14
    rsi = v3480;

    // 0x1410ad003: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x1410ad00d: mov rax, qword ptr [r15 + 8]
    rax = v2048;

    // 0x1410ad018: mov rax, qword ptr [r15 + 0x30]
    rax = v2050;

    // 0x1410ad023: mov rax, qword ptr [r15 + 0x88]
    rax = v2058;

    // 0x1410ad031: mov rax, qword ptr [r15 + 0xa8]
    rax = v2315;

    // 0x1410ad03c: mov r9, qword ptr [r15 + 0xc0]
    r9 = v2390;

    // 0x1410ad043: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x1410ad051: mov r10, qword ptr [r15 + 0x120]
    r10 = v2057;

    // 0x1410ad058: mov rax, qword ptr [r15 + 0x150]
    rax = v2403;

    // 0x1410ad063: mov rax, qword ptr [r15 + 0x158]
    rax = v2059;

    // 0x1410ad06e: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x1410ad07c: mov rcx, qword ptr [r15 + 0x198]
    rcx = v2729;

    // 0x1410ad0a4: sub rdi, r10
    rdi = t1;

    // 0x1410ad0ae: lea r8, [rdi + rbx]
    r8 = t2;

    // 0x1410ad0b2: sub r8, rsi
    r8 = t3;

    // 0x1410ad0b9: imul r8, r13
    r8 = v3678;

    // 0x1410ad0bd: add rdi, r12
    rdi = t4;

    // 0x1410ad0c0: sub rdi, rsi
    rdi = t5;

    // 0x1410ad0c3: sub rdi, r8
    rdi = t6;

    // 0x1410ad0c6: add rsi, r10
    rsi = t7;

    // 0x1410ad0c9: add rsi, r8
    rsi = t8;

    // 0x1410ad0cc: imul rdi, r14
    rdi = v3717;

    // 0x1410ad0d0: add rsi, rdi
    rsi = t9;

    // 0x1410ad0f0: mov r10, r9
    r10 = v3575;

    // 0x1410ad107: imul rdi, r13
    rdi = v3793;

    // 0x1410ad10b: mov r13, r12
    r13 = v3460;

    // 0x1410ad11d: imul rsi, r14
    rsi = v3817;

    // 0x1410ad1a4: mov rax, qword ptr [rbp - 0x20]
    rax = v3364;

    // 0x1410ad1a8: imul rsi, rax
    rsi = v4057;

    // 0x1410ad1bf: imul rcx, r14
    rcx = v4073;

    // 0x1410ad1ed: imul rbx, rax
    rbx = v4150;

    // 0x1410ad1f1: mov r13, rax
    r13 = v4059;

    // 0x1410ad1f7: imul rcx, r14
    rcx = v4172;

    // 0x1410ad23c: mov rdi, rax
    rdi = v4270;

    // 0x1410ad246: mov r9, qword ptr [rbp - 0x50]
    r9 = v3562;

    // 0x1410ad284: mov rdx, rcx
    rdx = v4305;

    // 0x1410ad28e: sub rax, rdx
    rax = v4356;

    // 0x1410ad29e: imul rsi, r13
    rsi = v4342;

    // 0x1410ad2a5: sub rcx, rdx
    rcx = v4305;

    // 0x1410ad2ab: add r8, rdx
    r8 = v4402;

    // 0x1410ad2b3: sub rcx, rdi
    rcx = v4394;

    // 0x1410ad2b6: add r8, rdi
    r8 = v4410;

    // 0x1410ad2be: add r8, rcx
    r8 = v4430;

    // 0x1410ad2cd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3093;

    // 0x1410ad2d4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2833;

    // 0x1410ad2e6: mov rax, rdi
    rax = v4492;

    // 0x1410ad2f4: mov rdx, r9
    rdx = v4505;

    // 0x1410ad302: add rdx, r14
    rdx = v4518;

    // 0x1410ad305: mov r12, rdx
    r12 = v4522;

    // 0x1410ad308: add rdx, rax
    rdx = v4498;

    // 0x1410ad34c: mov rax, rdx
    rax = v4588;

    // 0x1410ad362: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2905;

    // 0x1410ad3b2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4020;

    // 0x1410ad42e: mov r9, qword ptr [rbp - 0x88]
    r9 = v4112;

    // 0x1410ad473: mov r14, qword ptr [rbp - 0x40]
    r14 = v3333;

    // 0x1410ad484: mov rbx, rdx
    rbx = v5065;

    // 0x1410ad4a5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3093;

    // 0x1410ad4a9: mov rsi, r9
    rsi = v5124;

    // 0x1410ad4ac: xor rsi, rdx
    rsi = v5122;

    // 0x1410ad4b3: mov rcx, rsi
    rcx = v5135;

    // 0x1410ad4ba: mov r10, rsi
    r10 = v5135;

    // 0x1410ad4ce: mov r8, r9
    r8 = v5124;

    // 0x1410ad4d1: mov rax, r9
    rax = v5124;

    // 0x1410ad4d4: xor r8, rdi
    r8 = v5164;

    // 0x1410ad4db: mov rcx, r8
    rcx = v5177;

    // 0x1410ad4e2: mov r9, r8
    r9 = v5177;

    // 0x1410ad514: mov r9, rax
    r9 = v5168;

    // 0x1410ad517: mov rdi, rax
    rdi = v5168;

    // 0x1410ad51a: xor rdi, rdx
    rdi = v5244;

    // 0x1410ad521: mov rcx, rdi
    rcx = v5257;

    // 0x1410ad528: mov r8, rdi
    r8 = v5257;

    // 0x1410ad52f: shr r8, cl
    r8 = v5272;

    // 0x1410ad54e: add r11, rbx
    r11 = v5099;

    // 0x1410ad558: mov rax, qword ptr [rbp - 0x90]
    rax = v4270;

    // 0x1410ad57d: mov rdi, r9
    rdi = v5246;

    // 0x1410ad580: xor rdi, rsi
    rdi = v5374;

    // 0x1410ad587: mov rcx, rdi
    rcx = v5385;

    // 0x1410ad58e: mov r8, rdi
    r8 = v5385;

    // 0x1410ad5cd: mov r15, qword ptr [rbp - 0x38]
    r15 = v3605;

    // 0x1410ad5d1: mov r8, r15
    r8 = v5472;

    // 0x1410ad5d4: xor r8, rdi
    r8 = t10;

    // 0x1410ad5d7: imul r8, rdi
    r8 = t11;

    // 0x1410ad5db: mov rcx, r8
    rcx = v5483;

    // 0x1410ad5de: shr rcx, 0x3c
    rcx = t12;

    // 0x1410ad5e2: mov rsi, r8
    rsi = v5483;

    // 0x1410ad5e5: shr rsi, 0x20
    rsi = t13;

    // 0x1410ad5e9: shr rsi, cl
    rsi = t14;

    // 0x1410ad5f6: mov rax, qword ptr [rbp - 0x80]
    rax = v4200;

    // 0x1410ad5fe: xor rsi, r8
    rsi = t15;

    // 0x1410ad601: imul rsi, rdi
    rsi = t16;

    // 0x1410ad60f: mov r8, r15
    r8 = v5472;

    // 0x1410ad612: xor r8, rdi
    r8 = t17;

    // 0x1410ad615: imul r8, rdi
    r8 = t18;

    // 0x1410ad619: mov rcx, r8
    rcx = v5540;

    // 0x1410ad61c: shr rcx, 0x3c
    rcx = t19;

    // 0x1410ad620: mov r9, r8
    r9 = v5540;

    // 0x1410ad623: shr r9, 0x20
    r9 = t20;

    // 0x1410ad627: shr r9, cl
    r9 = t21;

    // 0x1410ad62a: xor r9, r8
    r9 = t22;

    // 0x1410ad62d: imul r9, rdi
    r9 = t23;

    // 0x1410ad631: xor r9, rsi
    r9 = t24;

    // 0x1410ad63e: mov rbx, r15
    rbx = v5472;

    // 0x1410ad641: xor rbx, r11
    rbx = t25;

    // 0x1410ad644: imul rbx, r11
    rbx = t26;

    // 0x1410ad648: mov rcx, rbx
    rcx = v5598;

    // 0x1410ad64b: shr rcx, 0x3c
    rcx = t27;

    // 0x1410ad64f: mov r8, rbx
    r8 = v5598;

    // 0x1410ad652: shr r8, 0x20
    r8 = t28;

    // 0x1410ad656: shr r8, cl
    r8 = t29;

    // 0x1410ad663: add r14, r9
    r14 = t30;

    // 0x1410ad666: xor r8, rbx
    r8 = t31;

    // 0x1410ad669: imul r8, r11
    r8 = t32;

    // 0x1410ad66d: xor r8, rsi
    r8 = t33;

    // 0x1410ad67a: mov r11, r15
    r11 = v5472;

    // 0x1410ad67d: xor r11, r9
    r11 = t34;

    // 0x1410ad680: imul r11, r9
    r11 = t35;

    // 0x1410ad684: mov rcx, r11
    rcx = v5666;

    // 0x1410ad687: shr rcx, 0x3c
    rcx = t36;

    // 0x1410ad68b: mov rbx, r11
    rbx = v5666;

    // 0x1410ad68e: shr rbx, 0x20
    rbx = t37;

    // 0x1410ad692: shr rbx, cl
    rbx = t38;

    // 0x1410ad69f: xor rdi, r8
    rdi = t39;

    // 0x1410ad6a2: xor rbx, r11
    rbx = t40;

    // 0x1410ad6a5: imul rbx, r9
    rbx = t41;

    // 0x1410ad6a9: xor rbx, rsi
    rbx = t42;

    // 0x1410ad6b6: xor r9, rbx
    r9 = t43;

    // 0x1410ad6bd: mov rdx, r13
    rdx = v5463;

    // 0x1410ad6c0: or rdx, r8
    rdx = v5731;

    // 0x1410ad6d5: mov rax, qword ptr [rbp - 0xe0]
    rax = v3618;

    // 0x1410ad6dc: sub rax, rcx
    rax = t44;

    // 0x1410ad6f7: lea rbx, [rax + r11]
    rbx = t45;

    // 0x1410ad703: sub r11, rbx
    r11 = v5794;

    // 0x1410ad717: add r12, r11
    r12 = v5832;

    // 0x1410ad723: or r9, rdi
    r9 = t46;

    // 0x1410ad726: sete dl
    rdx = t47;

    // 0x1410ad733: mov r11, r15
    r11 = v5472;

    // 0x1410ad736: xor r11, r9
    r11 = t48;

    // 0x1410ad739: imul r11, r9
    r11 = t49;

    // 0x1410ad73d: mov rcx, r11
    rcx = v5897;

    // 0x1410ad740: shr rcx, 0x3c
    rcx = t50;

    // 0x1410ad744: mov rbx, r11
    rbx = v5897;

    // 0x1410ad747: shr rbx, 0x20
    rbx = t51;

    // 0x1410ad74b: shr rbx, cl
    rbx = t52;

    // 0x1410ad74e: xor rbx, r11
    rbx = t53;

    // 0x1410ad751: imul rbx, r9
    rbx = t54;

    // 0x1410ad755: xor rbx, rsi
    rbx = t55;

    // 0x1410ad767: sete sil
    rsi = t56;

    // 0x1410ad76b: and esi, edx
    rsi = t57;

    // 0x1410ad76d: imul rsi, r14
    rsi = t58;

    // 0x1410ad77b: sub rdx, rsi
    rdx = t59;

    // 0x1410ad77e: add rdx, 0x1aa8a
    rdx = t60;

    // 0x1410ad793: mov r11, qword ptr [rbp - 0x60]
    r11 = v3093;

    // 0x1410ad797: mov r8, r11
    r8 = v5999;

    // 0x1410ad79a: xor r8, rdi
    r8 = v5997;

    // 0x1410ad7a1: mov rcx, r8
    rcx = v6010;

    // 0x1410ad7a8: mov r9, r8
    r9 = v6010;

    // 0x1410ad7bc: add rdx, rsi
    rdx = v5971;

    // 0x1410ad7bf: sub r9, rdx
    r9 = t61;

    // 0x1410ad7cc: add rsi, r9
    rsi = t62;

    // 0x1410ad7dd: mov r13, r11
    r13 = v5999;

    // 0x1410ad7e0: mov r8, r11
    r8 = v5999;

    // 0x1410ad7e3: xor r8, rax
    r8 = v6087;

    // 0x1410ad7ea: mov rcx, r8
    rcx = v6100;

    // 0x1410ad7f1: mov rdi, r8
    rdi = v6100;

    // 0x1410ad7fb: add rsi, rdx
    rsi = v6057;

    // 0x1410ad80f: mov r8, r11
    r8 = v5999;

    // 0x1410ad812: xor r8, rdx
    r8 = v6148;

    // 0x1410ad819: mov rcx, r8
    rcx = v6159;

    // 0x1410ad820: mov rax, r8
    rax = v6159;

    // 0x1410ad84b: mov r9, r11
    r9 = v5999;

    // 0x1410ad84e: xor r9, r8
    r9 = v6215;

    // 0x1410ad855: mov rcx, r9
    rcx = v6226;

    // 0x1410ad85c: mov rdi, r9
    rdi = v6226;

    // 0x1410ad87a: mov r9, r11
    r9 = v5999;

    // 0x1410ad87d: xor r9, r8
    r9 = v6273;

    // 0x1410ad884: mov rcx, r9
    rcx = v6284;

    // 0x1410ad88b: mov r10, r9
    r10 = v6284;

    // 0x1410ad8bc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3333;

    // 0x1410ad8c8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3415;

    // 0x1410ad8d0: mov r14, rdx
    r14 = v6356;

    // 0x1410ad8dd: sub rdx, rsi
    rdx = t63;

    // 0x1410ad8fc: mov r15, rax
    r15 = v6429;

    // 0x1410ad90d: mov rdi, r11
    rdi = v5999;

    // 0x1410ad910: xor rdi, rax
    rdi = v6449;

    // 0x1410ad917: mov rcx, rdi
    rcx = v6460;

    // 0x1410ad91e: mov r8, rdi
    r8 = v6460;

    // 0x1410ad93a: mov rax, r8
    rax = v6500;

    // 0x1410ad93d: sub rax, rsi
    rax = t64;

    // 0x1410ad940: sub rax, rdx
    rax = v6520;

    // 0x1410ad94d: add rbx, rax
    rbx = t65;

    // 0x1410ad95a: mov r8, r11
    r8 = v5999;

    // 0x1410ad95d: xor r8, rdi
    r8 = v6546;

    // 0x1410ad964: mov rcx, r8
    rcx = v6557;

    // 0x1410ad96b: mov rax, r8
    rax = v6557;

    // 0x1410ad97f: mov r10, r11
    r10 = v5999;

    // 0x1410ad982: xor r10, r9
    r10 = v6586;

    // 0x1410ad989: mov rcx, r10
    rcx = v6597;

    // 0x1410ad990: mov r11, r10
    r11 = v6597;

    // 0x1410ad9c2: mov r8, r13
    r8 = v6089;

    // 0x1410ad9c5: mov r12, r13
    r12 = v6089;

    // 0x1410ad9c8: xor r8, rdi
    r8 = v6664;

    // 0x1410ad9cf: mov rcx, r8
    rcx = v6677;

    // 0x1410ad9d6: mov r10, r8
    r10 = v6677;

    // 0x1410ad9fe: mov r15, r14
    r15 = v6382;

    // 0x1410ada01: mov r11, qword ptr [rbp - 0x28]
    r11 = v3383;

    // 0x1410ada0c: add rdi, rsi
    rdi = v6129;

    // 0x1410ada19: sub r8, rdi
    r8 = t66;

    // 0x1410ada3c: mov r11, r12
    r11 = v6668;

    // 0x1410ada3f: xor r11, r10
    r11 = v6803;

    // 0x1410ada46: mov rcx, r11
    rcx = v6814;

    // 0x1410ada4d: mov r14, r11
    r14 = v6814;

    // 0x1410ada75: mov r14, r10
    r14 = v6878;

    // 0x1410ada82: mov r11, r12
    r11 = v6668;

    // 0x1410ada85: xor r11, r10
    r11 = v6882;

    // 0x1410ada8c: mov rcx, r11
    rcx = v6893;

    // 0x1410ada93: mov r12, r11
    r12 = v6893;

    // 0x1410adab5: mov rax, r12
    rax = v6942;

    // 0x1410adab8: sub rax, rsi
    rax = t67;

    // 0x1410adabb: sub rax, rdx
    rax = v6962;

    // 0x1410adabe: sub rax, rbx
    rax = v6970;

    // 0x1410adac1: sub rax, r8
    rax = v6978;

    // 0x1410adace: add rcx, rax
    rcx = t68;

    // 0x1410adad1: add rdi, qword ptr [rbp - 0xe8]
    rdi = t69;

    // 0x1410adad8: add rdi, r8
    rdi = v7004;

    // 0x1410adae5: add rax, rdi
    rax = t70;

    // 0x1410adaec: add rax, rcx
    rax = v7022;

    // 0x1410adaf6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3523;

    // 0x1410adafd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3605;

    // 0x1410adb01: sub rcx, rsi
    rcx = t71;

    // 0x1410adb04: mov rax, qword ptr [rbp - 0x10]
    rax = v5735;

    // 0x1410adb0c: mov r8, rcx
    r8 = v7057;

    // 0x1410adb18: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4973;

    // 0x1410adb1c: mov rdx, rdi
    rdx = v7090;

    // 0x1410adb22: sub rdx, rsi
    rdx = t72;

    // 0x1410adb25: sub rdx, rax
    rdx = v7101;

    // 0x1410adb28: sub r8, rax
    r8 = v7071;

    // 0x1410adb2b: add rax, rsi
    rax = v7055;

    // 0x1410adb33: add rax, rdx
    rax = v7125;

    // 0x1410adb36: sub r8, rdx
    r8 = v7117;

    // 0x1410adb39: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6429;

    // 0x1410adb3d: or rdx, r13
    rdx = v6770;

    // 0x1410adb40: mov rcx, rdx
    rcx = v7155;

    // 0x1410adb4b: or rcx, r14
    rcx = v6924;

    // 0x1410adb52: add r8, rax
    r8 = v7137;

    // 0x1410adb67: or rsi, qword ptr [rbp - 0xa8]
    rsi = v3445;

    // 0x1410adb6e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3536;

    // 0x1410adb75: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3549;

    // 0x1410adb7c: sub rax, rcx
    rax = t73;

    // 0x1410adb7f: or rsi, r14
    rsi = v7236;

    // 0x1410adb82: or rsi, rdx
    rsi = v7255;

    // 0x1410adb8c: imul rax, rsi
    rax = v7247;

    // 0x1410adb90: add rax, rcx
    rax = t74;

    // 0x1410adba4: mov rax, qword ptr [rbp - 0x50]
    rax = v3562;

    // 0x1410adbb0: add rcx, rax
    rcx = v7305;

    // 0x1410adbb7: mov r13, rdi
    r13 = v7090;

    // 0x1410adbbd: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3592;

    // 0x1410adbc1: or eax, ecx
    rax = t75;

    // 0x1410adbc3: lea r14d, [rdi + rcx]
    r14 = t76;

    // 0x1410adbc7: mov rdx, rcx
    rdx = v7338;

    // 0x1410adbca: mov edi, r14d
    rdi = t76;

    // 0x1410adbda: and edi, ecx
    rdi = t77;

    // 0x1410adbe4: mov rcx, rdx
    rcx = v7351;

    // 0x1410adbe7: mov r10, rdx
    r10 = v7351;

    // 0x1410adbea: shr rcx, 0x15
    rcx = t78;

    // 0x1410adbee: mov rsi, r13
    rsi = v7334;

    // 0x1410adbf9: lea r8d, [rsi + rcx]
    r8 = t79;

    // 0x1410adbfd: or esi, ecx
    rsi = t80;

    // 0x1410adc03: seta bl
    rbx = t81;

    // 0x1410adc0c: seta r15b
    r15 = t82;

    // 0x1410adc10: add r8d, ebx
    r8 = t83;

    // 0x1410adc13: mov edi, ebx
    rdi = t84;

    // 0x1410adc15: mov r9d, r8d
    r9 = t83;

    // 0x1410adc18: sub r8d, esi
    r8 = t85;

    // 0x1410adc1b: sub r8d, r15d
    r8 = t86;

    // 0x1410adc1e: mov ebx, r8d
    rbx = t86;

    // 0x1410adc21: shl r8, 0x15
    r8 = t87;

    // 0x1410adc25: or r14, r8
    r14 = v7499;

    // 0x1410adc2d: and r9d, eax
    r9 = t88;

    // 0x1410adc30: and ebx, eax
    rbx = t89;

    // 0x1410adc32: mov r8, r13
    r8 = v7334;

    // 0x1410adc46: mov r11, r10
    r11 = v7393;

    // 0x1410adc49: mov r12, r10
    r12 = v7393;

    // 0x1410adc4c: shr r11, 0x2a
    r11 = t90;

    // 0x1410adc57: lea eax, [r8 + r11]
    rax = t91;

    // 0x1410adc5b: or r8d, r11d
    r8 = t92;

    // 0x1410adc64: seta r10b
    r10 = t93;

    // 0x1410adc68: mov r11d, edi
    r11 = t84;

    // 0x1410adc71: add ecx, edi
    rcx = t94;

    // 0x1410adc7b: sete dil
    rdi = t95;

    // 0x1410adc7f: mov edx, edi
    rdx = t96;

    // 0x1410adc81: and edx, r11d
    rdx = t97;

    // 0x1410adc84: or edx, r10d
    rdx = t98;

    // 0x1410adc8d: seta r11b
    r11 = t99;

    // 0x1410adc98: add esi, r15d
    rsi = t100;

    // 0x1410adc9b: neg esi
    rsi = t101;

    // 0x1410adca5: sete bl
    rbx = t102;

    // 0x1410adca8: mov esi, ebx
    rsi = t103;

    // 0x1410adcaa: and esi, r15d
    rsi = t104;

    // 0x1410adcad: or esi, r11d
    rsi = t105;

    // 0x1410adcb0: add eax, edx
    rax = t106;

    // 0x1410adcb2: mov r9d, eax
    r9 = t106;

    // 0x1410adcb5: sub eax, r8d
    rax = t107;

    // 0x1410adcb8: sub eax, esi
    rax = t108;

    // 0x1410adcba: mov r15d, eax
    r15 = t108;

    // 0x1410adcbd: shl rax, 0x2a
    rax = t109;

    // 0x1410adccb: and r14, rcx
    r14 = t110;

    // 0x1410adcce: or r14, rax
    r14 = t111;

    // 0x1410adcd5: mov rax, r12
    rax = v7558;

    // 0x1410adcd8: shr rax, 0x3f
    rax = t112;

    // 0x1410adcdc: mov ecx, eax
    rcx = t113;

    // 0x1410adcde: xor cl, r13b
    rcx = t114;

    // 0x1410adce1: or al, r13b
    rax = v7799;

    // 0x1410adce4: xor al, cl
    rax = t115;

    // 0x1410adceb: and r9d, ecx
    r9 = t116;

    // 0x1410adcee: and r15d, ecx
    r15 = t117;

    // 0x1410add06: mov r13, qword ptr [rbp - 0x138]
    r13 = v4442;

    // 0x1410add0d: mov r12, qword ptr [rbp - 0x100]
    r12 = v5317;

    // 0x1410add18: and dil, byte ptr [rbp - 0xc4]
    rdi = t118;

    // 0x1410add1f: or r10b, dil
    r10 = t119;

    // 0x1410add22: add edx, dword ptr [rbp - 0xa0]
    rdx = t120;

    // 0x1410add2e: sete cl
    rcx = t121;

    // 0x1410add31: and cl, r10b
    rcx = t122;

    // 0x1410add34: or cl, byte ptr [rbp - 0x78]
    rcx = t123;

    // 0x1410add37: xor cl, al
    rcx = t124;

    // 0x1410add3c: seta al
    rax = t125;

    // 0x1410add3f: and bl, byte ptr [rbp - 0xc8]
    rbx = t126;

    // 0x1410add45: or r11b, bl
    r11 = t127;

    // 0x1410add48: add esi, r8d
    rsi = t128;

    // 0x1410add4b: neg esi
    rsi = t129;

    // 0x1410add53: sete dl
    rdx = t130;

    // 0x1410add56: and dl, r11b
    rdx = t131;

    // 0x1410add59: or dl, al
    rdx = t132;

    // 0x1410add5b: xor dl, cl
    rdx = t133;

    // 0x1410add5d: movzx eax, dl
    rax = t134;

    // 0x1410add60: shl rax, 0x3f
    rax = t135;

    // 0x1410add64: btr r14, 0x3f
    r14 = t136;

    // 0x1410add73: mov r10, qword ptr [rbp - 0x60]
    r10 = v3093;

    // 0x1410add77: mov rdi, r10
    rdi = v8018;

    // 0x1410add7a: xor rdi, rsi
    rdi = v8016;

    // 0x1410add81: mov rcx, rdi
    rcx = v8029;

    // 0x1410add88: mov rdx, rdi
    rdx = v8029;

    // 0x1410add92: or r14, rax
    r14 = t137;

    // 0x1410adda6: mov rdi, r10
    rdi = v8018;

    // 0x1410adda9: xor rdi, rsi
    rdi = v8076;

    // 0x1410addb0: mov rcx, rdi
    rcx = v8087;

    // 0x1410addb7: mov rax, rdi
    rax = v8087;

    // 0x1410addbe: shr rax, cl
    rax = v8102;

    // 0x1410addcb: mov rcx, r10
    rcx = v8018;

    // 0x1410addce: mov r8, qword ptr [rbp - 0x88]
    r8 = v5065;

    // 0x1410addd8: mov rdx, rcx
    rdx = v8138;

    // 0x1410adde0: add r8, rdx
    r8 = v8136;

    // 0x1410adde3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4020;

    // 0x1410addea: mov r15, qword ptr [rbp - 0x30]
    r15 = v6394;

    // 0x1410ade02: mov r11, r8
    r11 = v8152;

    // 0x1410ade05: sub rdi, rsi
    rdi = v8185;

    // 0x1410ade08: mov r9, rsi
    r9 = v8172;

    // 0x1410ade2e: sub rdi, r9
    rdi = v8228;

    // 0x1410ade31: sub rdi, rsi
    rdi = v8236;

    // 0x1410ade41: lea rdi, [r11 + r9]
    rdi = v8193;

    // 0x1410ade45: add r9, rdx
    r9 = v8148;

    // 0x1410ade48: sub rcx, r9
    rcx = v8138;

    // 0x1410ade4b: add rdi, rsi
    rdi = v8262;

    // 0x1410ade4e: sub rcx, rsi
    rcx = v8272;

    // 0x1410ade56: add rdi, r8
    rdi = v8280;

    // 0x1410ade59: sub rcx, r8
    rcx = v8288;

    // 0x1410ade5c: mov r12, qword ptr [rbp - 0x48]
    r12 = v6924;

    // 0x1410ade64: add rcx, rdi
    rcx = v8300;

    // 0x1410ade6b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3577;

    // 0x1410ade72: sub rcx, r14
    rcx = t138;

    // 0x1410ade75: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7262;

    // 0x1410ade7c: imul rcx, r13
    rcx = v8343;

    // 0x1410ade80: add rcx, r14
    rcx = t139;

    // 0x1410ade8a: mov r9, qword ptr [rbp - 0x148]
    r9 = v3590;

    // 0x1410ade91: mov rdx, r9
    rdx = v8376;

    // 0x1410ade94: mov r8, qword ptr [rbp - 0x150]
    r8 = v3631;

    // 0x1410ade9b: sub rdx, r8
    rdx = t140;

    // 0x1410adea2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7216;

    // 0x1410adea9: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5441;

    // 0x1410adec2: or rsi, r15
    rsi = v8426;

    // 0x1410adec5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7155;

    // 0x1410adec9: or rsi, rcx
    rsi = v8428;

    // 0x1410adecc: imul rsi, rdx
    rsi = v8382;

    // 0x1410adeda: imul rdi, r9
    rdi = t141;

    // 0x1410adede: sub rdi, r8
    rdi = t142;

    // 0x1410adee1: sub rdi, rsi
    rdi = t143;

    // 0x1410adee8: add rdi, rsi
    rdi = v8444;

    // 0x1410adeeb: add rdi, r8
    rdi = t144;

    // 0x1410adeee: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3592;

    // 0x1410adef2: sub rdx, r14
    rdx = t145;

    // 0x1410adef5: imul rdx, r13
    rdx = v8492;

    // 0x1410adef9: add rdx, r14
    rdx = t146;

    // 0x1410adf00: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3605;

    // 0x1410adf04: sub rsi, r10
    rsi = v8523;

    // 0x1410adf07: imul rsi, r13
    rsi = v8525;

    // 0x1410adf0b: add rsi, r10
    rsi = v8533;

    // 0x1410adf1c: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t147;

    // 0x1410adf24: add rdx, qword ptr [rbp - 0x110]
    rdx = t148;

    // 0x1410adf2b: mov r8, qword ptr [rbp - 0x118]
    r8 = v5813;

    // 0x1410adf32: add r8, qword ptr [rbp - 0x120]
    r8 = t149;

    // 0x1410adf39: mov r9, qword ptr [rbp - 0x80]
    r9 = v5798;

    // 0x1410adf3d: add r9, qword ptr [rbp - 0x130]
    r9 = v5755;

    // 0x1410adf44: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5851;

    // 0x1410adf4f: sub rdx, rsi
    rdx = v8562;

    // 0x1410adf52: sub r8, rsi
    r8 = v8572;

    // 0x1410adf55: add r9, rsi
    r9 = v8582;

    // 0x1410adf5c: sub r8, rdx
    r8 = v8604;

    // 0x1410adf5f: add r9, rdx
    r9 = v8612;

    // 0x1410adf73: add rdx, r8
    rdx = v8642;

    // 0x1410adf90: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3773;

    // 0x1410adfa8: mov r11, r13
    r11 = v8681;

    // 0x1410adfb5: mov r10, rsi
    r10 = v8673;

    // 0x1410adfd7: mov r14, r13
    r14 = v8681;

    // 0x1410adfe4: mov r12, rsi
    r12 = v8673;

    // 0x1410ae026: or rax, r14
    rax = v8872;

    // 0x1410ae029: mov r14, r13
    r14 = v8681;

    // 0x1410ae03a: mov r12, qword ptr [rbp - 0x140]
    r12 = v2805;

    // 0x1410ae041: mov r11, qword ptr [rbp - 0xf0]
    r11 = v7034;

    // 0x1410ae04c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7197;

    // 0x1410ae058: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7284;

    // 0x1410ae064: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7315;

    // 0x1410ae070: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8357;

    // 0x1410ae07f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8322;

    // 0x1410ae093: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8504;

    // 0x1410ae09f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8537;

    // 0x1410ae0b3: seta cl
    rcx = t150;

    // 0x1410ae0d5: btr rax, 0x3f
    rax = v8901;

    // 0x1410ae0da: or rax, rcx
    rax = v9123;

    // 0x1410ae0fe: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6770;

    // 0x1410ae106: add rdx, rax
    rdx = v9125;

    // 0x1410ae116: mov r8, qword ptr [rbp - 0x48]
    r8 = v6924;

    // 0x1410ae11e: add rax, rdx
    rax = v9173;

    // 0x1410ae133: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6500;

    // 0x1410ae141: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3510;

    // 0x1410ae148: lea rcx, [rax + rsi]
    rcx = v9232;

    // 0x1410ae162: add rdi, rax
    rdi = v9262;

    // 0x1410ae176: add rax, rdx
    rax = v9280;

    // 0x1410ae1a7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5735;

    // 0x1410ae1c7: add rcx, rsi
    rcx = v9354;

    // 0x1410ae1cf: sub rsi, rcx
    rsi = v9350;

    // 0x1410ae1dc: add rdx, rsi
    rdx = v9376;

    // 0x1410ae1e4: sub rsi, rdx
    rsi = v9368;

    // 0x1410ae1e7: mov rdi, rsi
    rdi = v9390;

    // 0x1410ae1f4: add rsi, rdi
    rsi = v9400;

    // 0x1410ae1fb: add rax, r13
    rax = v8681;

    // 0x1410ae1fe: add rax, rcx
    rax = v9414;

    // 0x1410ae201: add rax, rdx
    rax = v9422;

    // 0x1410ae204: add rax, rsi
    rax = v9430;

    // 0x1410ae214: add rcx, r11
    rcx = t151;

    // 0x1410ae21e: pop rbp
    rbp = v2057;

    // 0x140468908: mov rsp, r12
    rsp = v8939;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8954;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8967;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v8993;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9006;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8482;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9030;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9043;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8654;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140468918: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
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
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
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

    // 0x140397216: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423b399d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423b39ab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1423b39c0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1410acdcd: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410acdfe: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x1410ace06: cmp edi, eax
    *(bytes<0>*)<sym> = 0xf0;

    // 0x1410ace25: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v2905;

    // 0x1410ace34: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1410ace37: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ace62: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410acef3: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3093;

    // 0x1410acf19: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3149;

    // 0x1410acf6b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410acfa3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x102f744f72376fee;

    // 0x1410acfac: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3383;

    // 0x1410acfbc: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa6eb13fd829885c0;

    // 0x1410acfc2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3415;

    // 0x1410acfd2: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa6eb13fd829885bf;

    // 0x1410acfdb: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3445;

    // 0x1410acffc: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x1410ad006: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x30;
    *(uint8_t*)0x7fff001fed4e = 0xd0;
    *(uint8_t*)0x7fff001fed4d = 0xea;
    *(uint8_t*)0x7fff001fed4c = 0x3d;
    *(uint8_t*)0x7fff001fed4b = 0xa2;
    *(uint8_t*)0x7fff001fed4a = 0x72;
    *(uint8_t*)0x7fff001fed49 = 0x88;
    *(uint64_t*)0x7fff001fed48 = v3510;

    // 0x1410ad011: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t236;
    *(uint8_t*)0x7fff001fed86 = t237;
    *(uint8_t*)0x7fff001fed85 = t238;
    *(uint8_t*)0x7fff001fed84 = t239;
    *(uint8_t*)0x7fff001fed83 = t240;
    *(uint8_t*)0x7fff001fed82 = t241;
    *(uint8_t*)0x7fff001fed81 = t242;
    *(uint64_t*)0x7fff001fed80 = v3523;

    // 0x1410ad01c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t243;
    *(uint8_t*)0x7fff001fed7e = t244;
    *(uint8_t*)0x7fff001fed7d = t245;
    *(uint8_t*)0x7fff001fed7c = t246;
    *(uint8_t*)0x7fff001fed7b = t247;
    *(uint8_t*)0x7fff001fed7a = t248;
    *(uint8_t*)0x7fff001fed79 = t249;
    *(uint64_t*)0x7fff001fed78 = v3536;

    // 0x1410ad02a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t250;
    *(uint8_t*)0x7fff001fed96 = t251;
    *(uint8_t*)0x7fff001fed95 = t252;
    *(uint8_t*)0x7fff001fed94 = t253;
    *(uint8_t*)0x7fff001fed93 = t254;
    *(uint8_t*)0x7fff001fed92 = t255;
    *(uint8_t*)0x7fff001fed91 = t256;
    *(uint64_t*)0x7fff001fed90 = v3549;

    // 0x1410ad038: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3562;

    // 0x1410ad04a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t257;
    *(uint8_t*)0x7fff001fed76 = t258;
    *(uint8_t*)0x7fff001fed75 = t259;
    *(uint8_t*)0x7fff001fed74 = t260;
    *(uint8_t*)0x7fff001fed73 = t261;
    *(uint8_t*)0x7fff001fed72 = t262;
    *(uint8_t*)0x7fff001fed71 = t263;
    *(uint64_t*)0x7fff001fed70 = v3577;

    // 0x1410ad05f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t264;
    *(uint8_t*)0x7fff001fedce = t265;
    *(uint8_t*)0x7fff001fedcd = t266;
    *(uint8_t*)0x7fff001fedcc = t267;
    *(uint8_t*)0x7fff001fedcb = t268;
    *(uint8_t*)0x7fff001fedca = t269;
    *(uint8_t*)0x7fff001fedc9 = t270;
    *(uint64_t*)0x7fff001fedc8 = v3592;

    // 0x1410ad06a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t271;
    *(uint8_t*)0x7fff001fedfe = t272;
    *(uint8_t*)0x7fff001fedfd = t273;
    *(uint8_t*)0x7fff001fedfc = t274;
    *(uint8_t*)0x7fff001fedfb = t275;
    *(uint8_t*)0x7fff001fedfa = t276;
    *(uint8_t*)0x7fff001fedf9 = t277;
    *(uint64_t*)0x7fff001fedf8 = v3605;

    // 0x1410ad075: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t278;
    *(uint8_t*)0x7fff001fed56 = t279;
    *(uint8_t*)0x7fff001fed55 = t280;
    *(uint8_t*)0x7fff001fed54 = t281;
    *(uint8_t*)0x7fff001fed53 = t282;
    *(uint8_t*)0x7fff001fed52 = t283;
    *(uint8_t*)0x7fff001fed51 = t284;
    *(uint64_t*)0x7fff001fed50 = v3618;

    // 0x1410ad083: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x6a;
    *(uint8_t*)0x7fff001fece6 = 0xfe;
    *(uint8_t*)0x7fff001fece5 = 0xc6;
    *(uint8_t*)0x7fff001fece4 = 0xb9;
    *(uint8_t*)0x7fff001fece3 = 0x6f;
    *(uint8_t*)0x7fff001fece2 = 0x37;
    *(uint8_t*)0x7fff001fece1 = 0x5a;
    *(uint64_t*)0x7fff001fece0 = v3631;

    // 0x1410ad0a7: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t285;
    *(uint8_t*)0x7fff001fecee = t286;
    *(uint8_t*)0x7fff001feced = t287;
    *(uint8_t*)0x7fff001fecec = t288;
    *(uint8_t*)0x7fff001feceb = t289;
    *(uint8_t*)0x7fff001fecea = t290;
    *(uint8_t*)0x7fff001fece9 = t291;
    *(uint64_t*)0x7fff001fece8 = v3590;

    // 0x1410ad0b5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3364;

    // 0x1410ad16c: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x1ffffb;

    // 0x1410ad172: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x1ffffb;

    // 0x1410ad178: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ad182: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4020;

    // 0x1410ad1b2: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3773;

    // 0x1410ad1c6: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4112;

    // 0x1410ad204: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4200;

    // 0x1410ad21f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe9e4f224798d3b89;

    // 0x1410ad222: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1410ad232: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe9e4f224798d3b8a;

    // 0x1410ad235: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xb;
    *(uint8_t*)0x7fff001fedf6 = 0x2a;
    *(uint8_t*)0x7fff001fedf5 = 0x59;
    *(uint8_t*)0x7fff001fedf4 = 0x13;
    *(uint8_t*)0x7fff001fedf3 = 0x96;
    *(uint8_t*)0x7fff001fedf2 = 0xfa;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v3333;

    // 0x1410ad23f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4270;

    // 0x1410ad2c1: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x33;
    *(uint8_t*)0x7fff001fecfe = 0x2d;
    *(uint8_t*)0x7fff001fecfd = 0xd4;
    *(uint8_t*)0x7fff001fecfc = 0x8e;
    *(uint8_t*)0x7fff001fecfb = 0x85;
    *(uint8_t*)0x7fff001fecfa = 0xe;
    *(uint8_t*)0x7fff001fecf9 = 0xbc;
    *(uint64_t*)0x7fff001fecf8 = v4442;

    // 0x1410ad2db: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4474;

    // 0x1410ad346: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ad375: cmp r14, r12
    *(bytes<0>*)<sym> = v4518;

    // 0x1410ad398: cmp rdx, r12
    *(bytes<0>*)<sym> = v4588;

    // 0x1410ad3ab: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ad3c0: mov dword ptr [rsi + r15], ecx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1410ad405: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ad40e: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ad41e: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ad439: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4973;

    // 0x1410ad487: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x45;
    *(uint8_t*)0x7fff001fedae = 0x8b;
    *(uint8_t*)0x7fff001fedad = 0x65;
    *(uint8_t*)0x7fff001fedac = 0xc3;
    *(uint8_t*)0x7fff001fedab = 0x4;
    *(uint8_t*)0x7fff001fedaa = 0x6e;
    *(uint8_t*)0x7fff001feda9 = 0xdf;
    *(uint64_t*)0x7fff001feda8 = v5065;

    // 0x1410ad551: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x45;
    *(uint8_t*)0x7fff001fed36 = 0x8b;
    *(uint8_t*)0x7fff001fed35 = 0x65;
    *(uint8_t*)0x7fff001fed34 = 0xc3;
    *(uint8_t*)0x7fff001fed33 = 0x4;
    *(uint8_t*)0x7fff001fed32 = 0x6e;
    *(uint8_t*)0x7fff001fed31 = 0xdf;
    *(uint64_t*)0x7fff001fed30 = v5317;

    // 0x1410ad567: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xf7;
    *(uint8_t*)0x7fff001fed9e = 0xe5;
    *(uint8_t*)0x7fff001fed9d = 0x3e;
    *(uint8_t*)0x7fff001fed9c = 0xbb;
    *(uint8_t*)0x7fff001fed9b = 0xef;
    *(uint8_t*)0x7fff001fed9a = 0x77;
    *(uint8_t*)0x7fff001fed99 = 0xbd;
    *(uint64_t*)0x7fff001fed98 = v5347;

    // 0x1410ad5b2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x74;
    *(uint8_t*)0x7fff001feda6 = 0xc3;
    *(uint8_t*)0x7fff001feda5 = 0x55;
    *(uint8_t*)0x7fff001feda4 = 0xe6;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x4e;
    *(uint8_t*)0x7fff001feda1 = 0x75;
    *(uint64_t*)0x7fff001feda0 = v5441;

    // 0x1410ad6c3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5735;

    // 0x1410ad6df: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t292;
    *(uint8_t*)0x7fff001fed16 = t293;
    *(uint8_t*)0x7fff001fed15 = t294;
    *(uint8_t*)0x7fff001fed14 = t295;
    *(uint8_t*)0x7fff001fed13 = t296;
    *(uint8_t*)0x7fff001fed12 = t297;
    *(uint8_t*)0x7fff001fed11 = t298;
    *(uint64_t*)0x7fff001fed10 = v5764;

    // 0x1410ad6e6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x5;
    *(uint8_t*)0x7fff001fed06 = 0xc5;
    *(uint8_t*)0x7fff001fed05 = 0x76;
    *(uint8_t*)0x7fff001fed04 = 0xc;
    *(uint8_t*)0x7fff001fed03 = 0x55;
    *(uint8_t*)0x7fff001fed02 = 0x4d;
    *(uint8_t*)0x7fff001fed01 = 0x30;
    *(uint64_t*)0x7fff001fed00 = v5755;

    // 0x1410ad6ff: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5798;

    // 0x1410ad706: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x5;
    *(uint8_t*)0x7fff001fed1e = 0xc5;
    *(uint8_t*)0x7fff001fed1d = 0x76;
    *(uint8_t*)0x7fff001fed1c = 0xc;
    *(uint8_t*)0x7fff001fed1b = 0x55;
    *(uint8_t*)0x7fff001fed1a = 0x4d;
    *(uint8_t*)0x7fff001fed19 = 0x20;
    *(uint64_t*)0x7fff001fed18 = v5813;

    // 0x1410ad710: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v5832;

    // 0x1410ad71a: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v5851;

    // 0x1410ad764: cmp rbx, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x1410ad76b: and esi, edx
    *(bytes<0>*)<sym> = t300;

    // 0x1410ad8e4: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6394;

    // 0x1410ad8ff: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6429;

    // 0x1410ad933: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x8d;
    *(uint8_t*)0x7fff001fed2e = 0xb7;
    *(uint8_t*)0x7fff001fed2d = 0x3a;
    *(uint8_t*)0x7fff001fed2c = 0xd3;
    *(uint8_t*)0x7fff001fed2b = 0x9a;
    *(uint8_t*)0x7fff001fed2a = 0x7a;
    *(uint8_t*)0x7fff001fed29 = 0x7b;
    *(uint64_t*)0x7fff001fed28 = v6500;

    // 0x1410ada24: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6770;

    // 0x1410ada6e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf4dfa3a45305b8e;

    // 0x1410adaae: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x6a;
    *(uint8_t*)0x7fff001fed3e = 0x53;
    *(uint8_t*)0x7fff001fed3d = 0xb6;
    *(uint8_t*)0x7fff001fed3c = 0x8c;
    *(uint8_t*)0x7fff001fed3b = 0x87;
    *(uint8_t*)0x7fff001fed3a = 0x8f;
    *(uint8_t*)0x7fff001fed39 = 0x25;
    *(uint64_t*)0x7fff001fed38 = v6942;

    // 0x1410adaef: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t301;
    *(uint8_t*)0x7fff001fed46 = t302;
    *(uint8_t*)0x7fff001fed45 = t303;
    *(uint8_t*)0x7fff001fed44 = t304;
    *(uint8_t*)0x7fff001fed43 = t305;
    *(uint8_t*)0x7fff001fed42 = t306;
    *(uint8_t*)0x7fff001fed41 = t307;
    *(uint64_t*)0x7fff001fed40 = v7034;

    // 0x1410adb43: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7155;

    // 0x1410adb47: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6924;

    // 0x1410adb55: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t308;
    *(uint8_t*)0x7fff001fed86 = t309;
    *(uint8_t*)0x7fff001fed85 = t310;
    *(uint8_t*)0x7fff001fed84 = t311;
    *(uint8_t*)0x7fff001fed83 = t312;
    *(uint8_t*)0x7fff001fed82 = t313;
    *(uint8_t*)0x7fff001fed81 = t314;
    *(uint64_t*)0x7fff001fed80 = v7197;

    // 0x1410adb60: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7216;

    // 0x1410adb85: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7262;

    // 0x1410adb93: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t315;
    *(uint8_t*)0x7fff001fed7e = t316;
    *(uint8_t*)0x7fff001fed7d = t317;
    *(uint8_t*)0x7fff001fed7c = t318;
    *(uint8_t*)0x7fff001fed7b = t319;
    *(uint8_t*)0x7fff001fed7a = t320;
    *(uint8_t*)0x7fff001fed79 = t321;
    *(uint64_t*)0x7fff001fed78 = v7284;

    // 0x1410adbb3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v7315;

    // 0x1410adbc1: or eax, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x1410adbc3: lea r14d, [rdi + rcx]
    *(bytes<0>*)<sym> = t322;

    // 0x1410adbda: and edi, ecx
    *(bytes<0>*)<sym> = t323;

    // 0x1410adbf9: lea r8d, [rsi + rcx]
    *(bytes<0>*)<sym> = t324;

    // 0x1410adbfd: or esi, ecx
    *(bytes<0>*)<sym> = t324;

    // 0x1410adc01: cmp eax, edi
    *(bytes<0>*)<sym> = t325;

    // 0x1410adc09: cmp r14d, edi
    *(bytes<0>*)<sym> = t325;

    // 0x1410adc10: add r8d, ebx
    *(bytes<0>*)<sym> = t326;

    // 0x1410adc13: mov edi, ebx
    *(bytes<0>*)<sym> = t327;

    // 0x1410adc18: sub r8d, esi
    *(bytes<0>*)<sym> = t328;

    // 0x1410adc1b: sub r8d, r15d
    *(bytes<0>*)<sym> = t329;

    // 0x1410adc2d: and r9d, eax
    *(bytes<0>*)<sym> = t330;

    // 0x1410adc30: and ebx, eax
    *(bytes<0>*)<sym> = t331;

    // 0x1410adc3f: mov dword ptr [rbp - 0xcc], r11d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1410adc50: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t332;
    *(uint8_t*)0x7fff001fed96 = t333;
    *(uint8_t*)0x7fff001fed95 = t334;
    *(uint8_t*)0x7fff001fed94 = t335;
    *(uint8_t*)0x7fff001fed93 = t336;
    *(uint8_t*)0x7fff001fed92 = t337;
    *(uint8_t*)0x7fff001fed91 = t338;
    *(uint64_t*)0x7fff001fed90 = v7560;

    // 0x1410adc57: lea eax, [r8 + r11]
    *(bytes<0>*)<sym> = t339;

    // 0x1410adc5b: or r8d, r11d
    *(bytes<0>*)<sym> = t339;

    // 0x1410adc61: cmp edx, r9d
    *(bytes<0>*)<sym> = t340;

    // 0x1410adc6b: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t341;
    *(uint32_t*)0x7fff001fed6c = v7474;

    // 0x1410adc71: add ecx, edi
    *(bytes<0>*)<sym> = t342;

    // 0x1410adc75: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t343;

    // 0x1410adc7f: mov edx, edi
    *(bytes<0>*)<sym> = t344;

    // 0x1410adc81: and edx, r11d
    *(bytes<0>*)<sym> = t345;

    // 0x1410adc84: or edx, r10d
    *(bytes<0>*)<sym> = t346;

    // 0x1410adc8a: cmp ebx, r9d
    *(bytes<0>*)<sym> = t347;

    // 0x1410adc91: mov dword ptr [rbp - 0xc8], r15d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = t348;
    *(uint32_t*)0x7fff001fed68 = t349;

    // 0x1410adc98: add esi, r15d
    *(bytes<0>*)<sym> = t350;

    // 0x1410adc9b: neg esi
    *(bytes<0>*)<sym> = t351;

    // 0x1410adc9f: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t352;

    // 0x1410adca8: mov esi, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x1410adcaa: and esi, r15d
    *(bytes<0>*)<sym> = t354;

    // 0x1410adcad: or esi, r11d
    *(bytes<0>*)<sym> = t355;

    // 0x1410adcb0: add eax, edx
    *(bytes<0>*)<sym> = t356;

    // 0x1410adcb5: sub eax, r8d
    *(bytes<0>*)<sym> = t357;

    // 0x1410adcb8: sub eax, esi
    *(bytes<0>*)<sym> = t358;

    // 0x1410adcdc: mov ecx, eax
    *(bytes<0>*)<sym> = t359;

    // 0x1410adceb: and r9d, ecx
    *(bytes<0>*)<sym> = t360;

    // 0x1410adcee: and r15d, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x1410adcf1: cmp dword ptr [rbp - 0xcc], r9d
    *(bytes<0>*)<sym> = t362;

    // 0x1410add14: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v7864;

    // 0x1410add22: add edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t363;

    // 0x1410add28: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t364;

    // 0x1410add39: cmp r15d, r9d
    *(bytes<0>*)<sym> = t365;

    // 0x1410add48: add esi, r8d
    *(bytes<0>*)<sym> = t366;

    // 0x1410add4b: neg esi
    *(bytes<0>*)<sym> = t367;

    // 0x1410add4d: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t368;

    // 0x1410add5d: movzx eax, dl
    *(bytes<0>*)<sym> = t369;
    *(bytes<0>*)<sym> = t370;

    // 0x1410ade67: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x45;
    *(uint8_t*)0x7fff001fedde = 0x8b;
    *(uint8_t*)0x7fff001feddd = 0x65;
    *(uint8_t*)0x7fff001feddc = 0xc3;
    *(uint8_t*)0x7fff001feddb = 0x4;
    *(uint8_t*)0x7fff001fedda = 0x6e;
    *(uint8_t*)0x7fff001fedd9 = 0xdf;
    *(uint64_t*)0x7fff001fedd8 = v8322;

    // 0x1410ade83: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t371;
    *(uint8_t*)0x7fff001fed76 = t372;
    *(uint8_t*)0x7fff001fed75 = t373;
    *(uint8_t*)0x7fff001fed74 = t374;
    *(uint8_t*)0x7fff001fed73 = t375;
    *(uint8_t*)0x7fff001fed72 = t376;
    *(uint8_t*)0x7fff001fed71 = t377;
    *(uint64_t*)0x7fff001fed70 = v8357;

    // 0x1410adefc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t378;
    *(uint8_t*)0x7fff001fedce = t379;
    *(uint8_t*)0x7fff001fedcd = t380;
    *(uint8_t*)0x7fff001fedcc = t381;
    *(uint8_t*)0x7fff001fedcb = t382;
    *(uint8_t*)0x7fff001fedca = t383;
    *(uint8_t*)0x7fff001fedc9 = t384;
    *(uint64_t*)0x7fff001fedc8 = v8504;

    // 0x1410adf0e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t385;
    *(uint8_t*)0x7fff001fedfe = t386;
    *(uint8_t*)0x7fff001fedfd = t387;
    *(uint8_t*)0x7fff001fedfc = t388;
    *(uint8_t*)0x7fff001fedfb = t389;
    *(uint8_t*)0x7fff001fedfa = t390;
    *(uint8_t*)0x7fff001fedf9 = t391;
    *(uint64_t*)0x7fff001fedf8 = v8537;

    // 0x1410adfbe: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xffed6aeb;

    // 0x1410adfee: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1410adff8: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410ae037: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ae048: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t392;
    *(uint8_t*)0x7fff001fee46 = t393;
    *(uint8_t*)0x7fff001fee45 = t394;
    *(uint8_t*)0x7fff001fee44 = t395;
    *(uint8_t*)0x7fff001fee43 = t396;
    *(uint8_t*)0x7fff001fee42 = t397;
    *(uint8_t*)0x7fff001fee41 = t398;
    *(uint64_t*)0x7fff001fee40 = v8941;

    // 0x1410ae053: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
    *(uint64_t*)0x7fff001fee48 = v8954;

    // 0x1410ae05f: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
    *(uint64_t*)0x7fff001fee70 = v8967;

    // 0x1410ae068: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8980;

    // 0x1410ae077: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v8993;

    // 0x1410ae083: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x45;
    *(uint8_t*)0x7fff001fef36 = 0x8b;
    *(uint8_t*)0x7fff001fef35 = 0x65;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x4;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0xdf;
    *(uint64_t*)0x7fff001fef30 = v9006;

    // 0x1410ae08b: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
    *(uint64_t*)0x7fff001fef60 = v8482;

    // 0x1410ae097: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t427;
    *(uint8_t*)0x7fff001fef96 = t428;
    *(uint8_t*)0x7fff001fef95 = t429;
    *(uint8_t*)0x7fff001fef94 = t430;
    *(uint8_t*)0x7fff001fef93 = t431;
    *(uint8_t*)0x7fff001fef92 = t432;
    *(uint8_t*)0x7fff001fef91 = t433;
    *(uint64_t*)0x7fff001fef90 = v9030;

    // 0x1410ae0a3: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t434;
    *(uint8_t*)0x7fff001fef9e = t435;
    *(uint8_t*)0x7fff001fef9d = t436;
    *(uint8_t*)0x7fff001fef9c = t437;
    *(uint8_t*)0x7fff001fef9b = t438;
    *(uint8_t*)0x7fff001fef9a = t439;
    *(uint8_t*)0x7fff001fef99 = t440;
    *(uint64_t*)0x7fff001fef98 = v9043;

    // 0x1410ae0ab: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x10;
    *(uint64_t*)0x7fff001fefb0 = v8654;

    // 0x1410ae0bc: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ae121: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x32;
    *(uint8_t*)0x7fff001fefd9 = 0xd2;
    *(uint64_t*)0x7fff001fefd8 = v9197;

    // 0x1410ae179: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0xac;
    *(uint64_t*)0x7fff001fefe0 = v9292;

    // 0x1410ae195: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x4c;
    *(uint8_t*)0x7fff001fefee = 0x33;
    *(uint8_t*)0x7fff001fefed = 0x78;
    *(uint8_t*)0x7fff001fefec = 0x42;
    *(uint8_t*)0x7fff001fefeb = 0x2;
    *(uint8_t*)0x7fff001fefea = 0x9;
    *(uint8_t*)0x7fff001fefe9 = 0xc7;
    *(uint64_t*)0x7fff001fefe8 = v9321;

    // 0x14046890b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x140468910;

    // 0x140468918: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x14046891c;

    // 0x458b65c3046f2342: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = 0x7a;
```
