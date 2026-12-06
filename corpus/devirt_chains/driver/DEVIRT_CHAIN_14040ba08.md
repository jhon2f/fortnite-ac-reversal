# Devirtualized pseudocode — chain driver_14040ba08

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040ba08` |
| seed | `0x92c1e210960068da` |
| insns_emulated | `4000` |
| expected_insns | `2107` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25416` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1984 |
| raw mem_writes | 5540 |
| stmts after lifting | 4016 |
| constant-only writes before fold | 2383 |
| constant-only writes after fold  | 2383 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1717 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x1
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25418
```

## CSE common sub-expressions

```
    t1 = (v3395 + v3387)
    t2 = (v3327 ^ v2403)
    t3 = (v3387 + v2049)
    t4 = (v6557 - v6555)
    t5 = (v6583 + v6575)
    t6 = (v6675 - v6677)
    t7 = (v6687 + v6677)
    t8 = (v6843 - v6836)
    t9 = (v6853 + v6857)
   t10 = zext<?>(v6897)
   t11 = concat(extract<63:8>(v6898), (extract<7:0>(v6895) & 0x7))
   t12 = concat(extract<63:8>(v7323), 0x1)
   t13 = concat(extract<63:8>(v7323), (0x1 + extract<7:0>(v7349)))
   t14 = concat(extract<63:8>(v7323), ((0x1 + extract<7:0>(v7349)) & 0x7))
   t15 = zext<?>(v7366)
   t16 = zext<?>(v7369)
   t17 = concat(extract<63:8>(v7377), (extract<7:0>(v7369) & 0x7))
   t18 = concat(extract<63:8>(v7370), (extract<7:0>(v7369) + zext<?>(v7388)))
   t19 = zext<?>(v7402)
   t20 = concat(extract<63:8>(v7370), ((extract<7:0>(v7369) + zext<?>(v7388)) << 0x3))
   t21 = concat(extract<63:8>(v7370), (((extract<7:0>(v7369) + zext<?>(v7388)) << 0x3) | ((0x1 + extract<7:0>(v7349)) & 0x7)))
   t22 = concat(extract<63:8>(v7403), ((extract<7:0>(v7369) + zext<?>(v7388)) & 0x7))
   t23 = zext<?>(v7426)
   t24 = concat(extract<63:8>(v7427), (extract<7:0>(v7349) >> 0x6))
   t25 = concat(extract<63:8>(v7427), ((extract<7:0>(v7349) >> 0x6) + zext<?>(v7438)))
   t26 = concat(extract<63:8>(v7427), (((extract<7:0>(v7349) >> 0x6) + zext<?>(v7438)) << 0x6))
   t27 = concat(extract<63:8>(v7370), ((((extract<7:0>(v7369) + zext<?>(v7388)) << 0x3) | ((0x1 + extract<7:0>(v7349)) & 0x7)) & 0x3f))
   t28 = concat(extract<63:8>(v7370), (((((extract<7:0>(v7369) + zext<?>(v7388)) << 0x3) | ((0x1 + extract<7:0>(v7349)) & 0x7)) & 0x3f) | (((extract<7:0>(v7349) >> 0x6) + zext<?>(v7438)) << 0x6)))
   t29 = (v7473 & 0xffffffffffffff00)
   t30 = zext<?>(v7483)
   t31 = (v7484 | v7475)
   t32 = (v7493 * v7486)
   t33 = (v7499 * v7486)
   t34 = (v7501 + v7349)
   t35 = (v7635 - v6836)
   t36 = (v7645 + v6857)
   t37 = (v9378 ^ v9374)
   t38 = (v9380 * v9374)
   t39 = (v9391 >> 0x3c)
   t40 = (v9400 >> 0x20)
   t41 = (v9402 >> (zext<64>(extract<7:0>(v9393)) & 0x3f))
   t42 = (v9409 ^ v9387)
   t43 = (v9441 * v9374)
   t44 = (v9454 ^ v9452)
   t45 = (v9456 * v9452)
   t46 = (v9467 >> 0x3c)
   t47 = (v9476 >> 0x20)
   t48 = (v9478 >> (zext<64>(extract<7:0>(v9469)) & 0x3f))
   t49 = (v9485 ^ v9463)
   t50 = (v9492 * v9452)
   t51 = (v9499 ^ v9448)
   t52 = (v9512 ^ v9510)
   t53 = (v9514 * v9510)
   t54 = (v9525 >> 0x3c)
   t55 = (v9534 >> 0x20)
   t56 = (v9536 >> (zext<64>(extract<7:0>(v9527)) & 0x3f))
   t57 = (v9550 + v9503)
   t58 = (v9543 ^ v9521)
   t59 = (v9560 * v9510)
   t60 = (v9567 ^ v9448)
   t61 = (v9580 ^ v9578)
   t62 = (v9582 * v9578)
   t63 = (v9593 >> 0x3c)
   t64 = (v9602 >> 0x20)
   t65 = (v9604 >> (zext<64>(extract<7:0>(v9595)) & 0x3f))
   t66 = (v9618 ^ v9571)
   t67 = (v9611 ^ v9589)
   t68 = (v9627 * v9578)
   t69 = (v9634 ^ v9448)
   t70 = (v9645 ^ v9638)
   t71 = (v9647 | v9620)
   t72 = concat(0x0, ((v9691 == 1) ? 0x1 : 0x0))
   t73 = (v9697 ^ v9695)
   t74 = (v9699 * v9695)
   t75 = (v9710 >> 0x3c)
   t76 = (v9719 >> 0x20)
   t77 = (v9721 >> (zext<64>(extract<7:0>(v9712)) & 0x3f))
   t78 = (v9728 ^ v9706)
   t79 = (v9735 * v9695)
   t80 = (v9742 ^ v9448)
   t81 = concat(0x0, ((v9768 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v9772)
   t83 = (v9773 * v9552)
   t84 = (v10067 - v9780)
   t85 = (v10077 + v9780)
   t86 = (v10223 - v10215)
   t87 = (v10233 + v10225)
   t88 = (v10619 - v10569)
   t89 = (v10569 + v10629)
   t90 = (v10635 - v10633)
   t91 = (v10657 - v10649)
   t92 = (v11062 - v10569)
   t93 = (v11064 - v10629)
   t94 = (v11080 - v10889)
   t95 = (v11096 + v11088)
   t96 = (v10569 + v8114)
   t97 = (v11106 + v10629)
   t98 = (v11122 + v10889)
   t99 = (v11138 + v11130)
  t100 = concat(extract<63:8>(v11152), 0x0)
  t101 = concat(extract<63:8>(v11152), 0xd8)
  t102 = (v11443 - v11445)
  t103 = (v11572 - v11563)
  t104 = (v11584 & v11582)
  t105 = (v11593 & v11582)
  t106 = (v11602 >> 0x26)
  t107 = zext<?>(v11622)
  t108 = zext<?>(v11638)
  t109 = (v11582 & v11574)
  t110 = zext<?>(v11662)
  t111 = (v11663 << 0x26)
  t112 = (v11671 | v11647)
  t113 = (v11687 - v11678)
  t114 = (v11570 & v11709)
  t115 = (v11727 >> 0x25)
  t116 = zext<?>(v11747)
  t117 = zext<?>(v11763)
  t118 = (v11574 & v11709)
  t119 = zext<?>(v11787)
  t120 = (v11788 << 0x25)
  t121 = (v11772 - v11701)
  t122 = (v11803 + v11796)
  t123 = (v11819 + v11701)
  t124 = (v11844 * v11685)
  t125 = zext<?>(v11854)
  t126 = zext<?>(v11862)
  t127 = (v11846 - v11831)
  t128 = zext<?>(v11922)
  t129 = (v11939 >> 0x15)
  t130 = zext<?>(v11966)
  t131 = zext<?>(v11969)
  t132 = concat(0x0, (((~(v11986) & ~(v11990)) == 1) ? 0x1 : 0x0))
  t133 = concat(0x0, (((~(v12003) & ~(v12007)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v12011)
  t135 = zext<?>(v12020)
  t136 = zext<?>(v12025)
  t137 = zext<?>(v12034)
  t138 = (v12035 << 0x15)
  t139 = zext<?>(v12061)
  t140 = zext<?>(v12069)
  t141 = (v12079 >> 0x2a)
  t142 = zext<?>(v12124)
  t143 = zext<?>(v12127)
  t144 = concat(0x0, (((~(v12144) & ~(v12148)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v12161)
  t146 = concat(0x0, ((v12182 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v12186)
  t148 = zext<?>(v12189)
  t149 = zext<?>(v12197)
  t150 = concat(0x0, (((~(v12214) & ~(v12218)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v12229)
  t152 = zext<?>(v12238)
  t153 = concat(0x0, ((v12259 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v12263)
  t155 = zext<?>(v12266)
  t156 = zext<?>(v12274)
  t157 = zext<?>(v12282)
  t158 = zext<?>(v12293)
  t159 = zext<?>(v12302)
  t160 = (v12303 << 0x2a)
  t161 = (v12052 & v12320)
  t162 = (v12322 | v12313)
  t163 = (v11865 >> 0x3f)
  t164 = zext<?>(v12350)
  t165 = concat(extract<63:8>(v12351), extract<7:0>(v12336))
  t166 = concat(extract<63:8>(v12360), (extract<7:0>(v12360) ^ extract<7:0>(v12336)))
  t167 = zext<?>(v12376)
  t168 = zext<?>(v12384)
  t169 = concat(0x0, (((v12182 == 1) ? 0x1 : 0x0) & v12158))
  t170 = concat(0x0, ((((~(v12144) & ~(v12148)) == 1) ? 0x1 : 0x0) | (((v12182 == 1) ? 0x1 : 0x0) & v12158)))
  t171 = zext<?>(v12435)
  t172 = concat(extract<63:8>(v12436), ((v12449 == 1) ? 0x1 : 0x0))
  t173 = concat(extract<63:8>(v12436), (((v12449 == 1) ? 0x1 : 0x0) & ((((~(v12144) & ~(v12148)) == 1) ? 0x1 : 0x0) | (((v12182 == 1) ? 0x1 : 0x0) & v12158))))
  t174 = concat(extract<63:8>(v12436), ((((v12449 == 1) ? 0x1 : 0x0) & ((((~(v12144) & ~(v12148)) == 1) ? 0x1 : 0x0) | (((v12182 == 1) ? 0x1 : 0x0) & v12158))) | (((~(v12394) & ~(v12398)) == 1) ? 0x1 : 0x0)))
  t175 = concat(extract<63:8>(v12436), (((((v12449 == 1) ? 0x1 : 0x0) & ((((~(v12144) & ~(v12148)) == 1) ? 0x1 : 0x0) | (((v12182 == 1) ? 0x1 : 0x0) & v12158))) | (((~(v12394) & ~(v12398)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v12360) ^ extract<7:0>(v12336))))
  t176 = concat(0x3253b9c4f21b4c, (((~(v12476) & ~(v12480)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, (((v12259 == 1) ? 0x1 : 0x0) & v12226))
  t178 = concat(0x0, ((((~(v12214) & ~(v12218)) == 1) ? 0x1 : 0x0) | (((v12259 == 1) ? 0x1 : 0x0) & v12226)))
  t179 = zext<?>(v12498)
  t180 = zext<?>(v12507)
  t181 = concat(0x0, ((v12521 == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, (((v12521 == 1) ? 0x1 : 0x0) & ((((~(v12214) & ~(v12218)) == 1) ? 0x1 : 0x0) | (((v12259 == 1) ? 0x1 : 0x0) & v12226))))
  t183 = concat(0x0, ((((v12521 == 1) ? 0x1 : 0x0) & ((((~(v12214) & ~(v12218)) == 1) ? 0x1 : 0x0) | (((v12259 == 1) ? 0x1 : 0x0) & v12226))) | (((~(v12476) & ~(v12480)) == 1) ? 0x1 : 0x0)))
  t184 = concat(0x0, (((((v12521 == 1) ? 0x1 : 0x0) & ((((~(v12214) & ~(v12218)) == 1) ? 0x1 : 0x0) | (((v12259 == 1) ? 0x1 : 0x0) & v12226))) | (((~(v12476) & ~(v12480)) == 1) ? 0x1 : 0x0)) ^ (((((v12449 == 1) ? 0x1 : 0x0) & ((((~(v12144) & ~(v12148)) == 1) ? 0x1 : 0x0) | (((v12182 == 1) ? 0x1 : 0x0) & v12158))) | (((~(v12394) & ~(v12398)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v12360) ^ extract<7:0>(v12336)))))
  t185 = zext<?>(v12547)
  t186 = (v12548 << 0x3f)
  t187 = ((extract<0:0>((v12329 >> 0x3f)) == 0) ? v12329 : (v12329 & (v12329 - 0x8000000000000000)))
  t188 = (v12558 - v12560)
  t189 = (v12562 + v12550)
  t190 = (v12580 + v12602)
  t191 = (v12592 - v12602)
  t192 = (v12658 * v12660)
  t193 = (v12666 + v12660)
  t194 = concat(extract<63:8>(v13179), 0x0)
  t195 = (v13660 + v13116)
  t196 = (v13676 + v13668)
  t197 = (v13852 * v13850)
  t198 = (v13858 >> 0x20)
  t199 = (v13867 >> 0x3c)
  t200 = (v13860 >> (zext<64>(extract<7:0>(v13869)) & 0x3f))
  t201 = (v13876 ^ v13854)
  t202 = (v13885 * v13850)
  t203 = (v13892 ^ v13846)
  t204 = (v13917 * v13896)
  t205 = -(v13919)
  t206 = (v13935 * v13896)
  t207 = (v13941 ^ v13846)
  t208 = (v13943 ^ v13937)
  t209 = (v13957 * v13896)
  t210 = (v13963 - v13959)
  t211 = extract<63:56>(v2048)
  t212 = extract<55:48>(v2048)
  t213 = extract<47:40>(v2048)
  t214 = extract<39:32>(v2048)
  t215 = extract<31:24>(v2048)
  t216 = extract<23:16>(v2048)
  t217 = extract<15:8>(v2048)
  t218 = extract<63:56>(v2050)
  t219 = extract<55:48>(v2050)
  t220 = extract<47:40>(v2050)
  t221 = extract<39:32>(v2050)
  t222 = extract<31:24>(v2050)
  t223 = extract<23:16>(v2050)
  t224 = extract<15:8>(v2050)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2058)
  t233 = extract<55:48>(v2058)
  t234 = extract<47:40>(v2058)
  t235 = extract<39:32>(v2058)
  t236 = extract<31:24>(v2058)
  t237 = extract<23:16>(v2058)
  t238 = extract<15:8>(v2058)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2051)
  t247 = extract<55:48>(v2051)
  t248 = extract<47:40>(v2051)
  t249 = extract<39:32>(v2051)
  t250 = extract<31:24>(v2051)
  t251 = extract<23:16>(v2051)
  t252 = extract<15:8>(v2051)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2057)
  t268 = extract<55:48>(v2057)
  t269 = extract<47:40>(v2057)
  t270 = extract<39:32>(v2057)
  t271 = extract<31:24>(v2057)
  t272 = extract<23:16>(v2057)
  t273 = extract<15:8>(v2057)
  t274 = extract<63:56>(v2403)
  t275 = extract<55:48>(v2403)
  t276 = extract<47:40>(v2403)
  t277 = extract<39:32>(v2403)
  t278 = extract<31:24>(v2403)
  t279 = extract<23:16>(v2403)
  t280 = extract<15:8>(v2403)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2049)
  t289 = extract<55:48>(v2049)
  t290 = extract<47:40>(v2049)
  t291 = extract<39:32>(v2049)
  t292 = extract<31:24>(v2049)
  t293 = extract<23:16>(v2049)
  t294 = extract<15:8>(v2049)
  t295 = extract<63:56>(v3397)
  t296 = extract<55:48>(v3397)
  t297 = extract<47:40>(v3397)
  t298 = extract<39:32>(v3397)
  t299 = extract<31:24>(v3397)
  t300 = extract<23:16>(v3397)
  t301 = extract<15:8>(v3397)
  t302 = extract<63:56>(v3416)
  t303 = extract<55:48>(v3416)
  t304 = extract<47:40>(v3416)
  t305 = extract<39:32>(v3416)
  t306 = extract<31:24>(v3416)
  t307 = extract<23:16>(v3416)
  t308 = extract<15:8>(v3416)
  t309 = extract<63:56>(v3434)
  t310 = extract<55:48>(v3434)
  t311 = extract<47:40>(v3434)
  t312 = extract<39:32>(v3434)
  t313 = extract<31:24>(v3434)
  t314 = extract<23:16>(v3434)
  t315 = extract<15:8>(v3434)
  t316 = extract<63:56>(v3525)
  t317 = extract<55:48>(v3525)
  t318 = extract<47:40>(v3525)
  t319 = extract<39:32>(v3525)
  t320 = extract<31:24>(v3525)
  t321 = extract<23:16>(v3525)
  t322 = extract<15:8>(v3525)
  t323 = extract<63:56>(v3538)
  t324 = extract<55:48>(v3538)
  t325 = extract<47:40>(v3538)
  t326 = extract<39:32>(v3538)
  t327 = extract<31:24>(v3538)
  t328 = extract<23:16>(v3538)
  t329 = extract<15:8>(v3538)
  t330 = extract<63:56>(v3564)
  t331 = extract<55:48>(v3564)
  t332 = extract<47:40>(v3564)
  t333 = extract<39:32>(v3564)
  t334 = extract<31:24>(v3564)
  t335 = extract<23:16>(v3564)
  t336 = extract<15:8>(v3564)
  t337 = extract<63:56>(v3577)
  t338 = extract<55:48>(v3577)
  t339 = extract<47:40>(v3577)
  t340 = extract<39:32>(v3577)
  t341 = extract<31:24>(v3577)
  t342 = extract<23:16>(v3577)
  t343 = extract<15:8>(v3577)
  t344 = extract<63:56>(v3590)
  t345 = extract<55:48>(v3590)
  t346 = extract<47:40>(v3590)
  t347 = extract<39:32>(v3590)
  t348 = extract<31:24>(v3590)
  t349 = extract<23:16>(v3590)
  t350 = extract<15:8>(v3590)
  t351 = extract<63:56>(v3603)
  t352 = extract<55:48>(v3603)
  t353 = extract<47:40>(v3603)
  t354 = extract<39:32>(v3603)
  t355 = extract<31:24>(v3603)
  t356 = extract<23:16>(v3603)
  t357 = extract<15:8>(v3603)
  t358 = extract<63:56>(v6486)
  t359 = extract<55:48>(v6486)
  t360 = extract<47:40>(v6486)
  t361 = extract<39:32>(v6486)
  t362 = extract<31:24>(v6486)
  t363 = extract<23:16>(v6486)
  t364 = extract<15:8>(v6486)
  t365 = extract<63:56>(v6587)
  t366 = extract<55:48>(v6587)
  t367 = extract<47:40>(v6587)
  t368 = extract<39:32>(v6587)
  t369 = extract<31:24>(v6587)
  t370 = extract<23:16>(v6587)
  t371 = extract<15:8>(v6587)
  t372 = extract<63:56>(v6691)
  t373 = extract<55:48>(v6691)
  t374 = extract<47:40>(v6691)
  t375 = extract<39:32>(v6691)
  t376 = extract<31:24>(v6691)
  t377 = extract<23:16>(v6691)
  t378 = extract<15:8>(v6691)
  t379 = extract<63:56>(v6876)
  t380 = extract<55:48>(v6876)
  t381 = extract<47:40>(v6876)
  t382 = extract<39:32>(v6876)
  t383 = extract<31:24>(v6876)
  t384 = extract<23:16>(v6876)
  t385 = extract<15:8>(v6876)
  t386 = extract<31:0>(v6895)
  t387 = extract<63:56>(v7273)
  t388 = extract<55:48>(v7273)
  t389 = extract<47:40>(v7273)
  t390 = extract<39:32>(v7273)
  t391 = extract<31:24>(v7273)
  t392 = extract<23:16>(v7273)
  t393 = extract<15:8>(v7273)
  t394 = extract<63:56>(v7286)
  t395 = extract<55:48>(v7286)
  t396 = extract<47:40>(v7286)
  t397 = extract<39:32>(v7286)
  t398 = extract<31:24>(v7286)
  t399 = extract<23:16>(v7286)
  t400 = extract<15:8>(v7286)
  t401 = extract<63:56>(v7310)
  t402 = extract<55:48>(v7310)
  t403 = extract<47:40>(v7310)
  t404 = extract<39:32>(v7310)
  t405 = extract<31:24>(v7310)
  t406 = extract<23:16>(v7310)
  t407 = extract<15:8>(v7310)
  t408 = extract<63:56>(v7323)
  t409 = extract<55:48>(v7323)
  t410 = extract<47:40>(v7323)
  t411 = extract<39:32>(v7323)
  t412 = extract<31:24>(v7323)
  t413 = extract<23:16>(v7323)
  t414 = extract<15:8>(v7323)
  t415 = extract<31:0>(v7349)
  t416 = (v7366 >> 0x3)
  t417 = (((0x1 + extract<7:0>(v7349)) & 0x7) - (extract<7:0>(v6895) & 0x7))
  t418 = extract<31:0>(v7394)
  t419 = (((extract<7:0>(v7369) + zext<?>(v7388)) & 0x7) - (extract<7:0>(v7369) & 0x7))
  t420 = (((((extract<7:0>(v7369) + zext<?>(v7388)) << 0x3) | ((0x1 + extract<7:0>(v7349)) & 0x7)) & 0x3f) | (((extract<7:0>(v7349) >> 0x6) + zext<?>(v7438)) << 0x6))
  t421 = zext<?>(v7482)
  t422 = extract<63:56>(v7546)
  t423 = extract<55:48>(v7546)
  t424 = extract<47:40>(v7546)
  t425 = extract<39:32>(v7546)
  t426 = extract<31:24>(v7546)
  t427 = extract<23:16>(v7546)
  t428 = extract<15:8>(v7546)
  t429 = extract<63:56>(v7616)
  t430 = extract<55:48>(v7616)
  t431 = extract<47:40>(v7616)
  t432 = extract<39:32>(v7616)
  t433 = extract<31:24>(v7616)
  t434 = extract<23:16>(v7616)
  t435 = extract<15:8>(v7616)
  t436 = extract<63:56>(v7649)
  t437 = extract<55:48>(v7649)
  t438 = extract<47:40>(v7649)
  t439 = extract<39:32>(v7649)
  t440 = extract<31:24>(v7649)
  t441 = extract<23:16>(v7649)
  t442 = extract<15:8>(v7649)
  t443 = extract<63:56>(v7860)
  t444 = extract<55:48>(v7860)
  t445 = extract<47:40>(v7860)
  t446 = extract<39:32>(v7860)
  t447 = extract<31:24>(v7860)
  t448 = extract<23:16>(v7860)
  t449 = extract<15:8>(v7860)
  t450 = extract<63:56>(v8127)
  t451 = extract<55:48>(v8127)
  t452 = extract<47:40>(v8127)
  t453 = extract<39:32>(v8127)
  t454 = extract<31:24>(v8127)
  t455 = extract<23:16>(v8127)
  t456 = extract<15:8>(v8127)
  t457 = extract<63:56>(v8140)
  t458 = extract<55:48>(v8140)
  t459 = extract<47:40>(v8140)
  t460 = extract<39:32>(v8140)
  t461 = extract<31:24>(v8140)
  t462 = extract<23:16>(v8140)
  t463 = extract<15:8>(v8140)
  t464 = extract<63:56>(v8153)
  t465 = extract<55:48>(v8153)
  t466 = extract<47:40>(v8153)
  t467 = extract<39:32>(v8153)
  t468 = extract<31:24>(v8153)
  t469 = extract<23:16>(v8153)
  t470 = extract<15:8>(v8153)
  t471 = extract<63:56>(v8179)
  t472 = extract<55:48>(v8179)
  t473 = extract<47:40>(v8179)
  t474 = extract<39:32>(v8179)
  t475 = extract<31:24>(v8179)
  t476 = extract<23:16>(v8179)
  t477 = extract<15:8>(v8179)
  t478 = extract<63:56>(v8205)
  t479 = extract<55:48>(v8205)
  t480 = extract<47:40>(v8205)
  t481 = extract<39:32>(v8205)
  t482 = extract<31:24>(v8205)
  t483 = extract<23:16>(v8205)
  t484 = extract<15:8>(v8205)
  t485 = extract<63:56>(v8231)
  t486 = extract<55:48>(v8231)
  t487 = extract<47:40>(v8231)
  t488 = extract<39:32>(v8231)
  t489 = extract<31:24>(v8231)
  t490 = extract<23:16>(v8231)
  t491 = extract<15:8>(v8231)
  t492 = extract<63:56>(v8244)
  t493 = extract<55:48>(v8244)
  t494 = extract<47:40>(v8244)
  t495 = extract<39:32>(v8244)
  t496 = extract<31:24>(v8244)
  t497 = extract<23:16>(v8244)
  t498 = extract<15:8>(v8244)
  t499 = extract<63:56>(v8257)
  t500 = extract<55:48>(v8257)
  t501 = extract<47:40>(v8257)
  t502 = extract<39:32>(v8257)
  t503 = extract<31:24>(v8257)
  t504 = extract<23:16>(v8257)
  t505 = extract<15:8>(v8257)
  t506 = (v9746 - v9753)
  t507 = (extract<31:0>(v9770) & extract<31:0>(v9693))
  t508 = extract<63:56>(v11152)
  t509 = extract<55:48>(v11152)
  t510 = extract<47:40>(v11152)
  t511 = extract<39:32>(v11152)
  t512 = extract<31:24>(v11152)
  t513 = extract<23:16>(v11152)
  t514 = extract<15:8>(v11152)
  t515 = extract<63:56>(v11540)
  t516 = extract<55:48>(v11540)
  t517 = extract<47:40>(v11540)
  t518 = extract<39:32>(v11540)
  t519 = extract<31:24>(v11540)
  t520 = extract<23:16>(v11540)
  t521 = extract<15:8>(v11540)
  t522 = extract<31:0>(v11604)
  t523 = (v11595 - v11586)
  t524 = (extract<31:0>(v11604) + zext<?>(v11632))
  t525 = (v11595 - v11647)
  t526 = (v11638 - (v11622 + zext<?>(v11656)))
  t527 = extract<31:0>(v11729)
  t528 = (extract<31:0>(v11729) + zext<?>(v11757))
  t529 = (v11720 - v11772)
  t530 = (v11763 - (v11747 + zext<?>(v11781)))
  t531 = extract<63:56>(v11823)
  t532 = extract<55:48>(v11823)
  t533 = extract<47:40>(v11823)
  t534 = extract<39:32>(v11823)
  t535 = extract<31:24>(v11823)
  t536 = extract<23:16>(v11823)
  t537 = extract<15:8>(v11823)
  t538 = extract<31:0>(v11561)
  t539 = extract<63:56>(v11877)
  t540 = extract<55:48>(v11877)
  t541 = extract<47:40>(v11877)
  t542 = extract<39:32>(v11877)
  t543 = extract<31:24>(v11877)
  t544 = extract<23:16>(v11877)
  t545 = extract<15:8>(v11877)
  t546 = (v11862 & 0x1fffff)
  t547 = extract<31:0>(v11941)
  t548 = -(v11922)
  t549 = (v11966 + extract<31:0>(v11992))
  t550 = extract<31:0>(v11992)
  t551 = (v12011 - v11969)
  t552 = (v12025 - extract<31:0>(v12009))
  t553 = (v12011 & 0x1fffff)
  t554 = (v12034 & 0x1fffff)
  t555 = extract<63:56>(v12081)
  t556 = extract<55:48>(v12081)
  t557 = extract<47:40>(v12081)
  t558 = extract<39:32>(v12081)
  t559 = extract<31:24>(v12081)
  t560 = extract<23:16>(v12081)
  t561 = extract<15:8>(v12081)
  t562 = extract<31:0>(v12081)
  t563 = -(v12061)
  t564 = (extract<31:0>(v11941) + v12020)
  t565 = (v12161 & 0x1fffff)
  t566 = extract<31:0>(v12184)
  t567 = (v12186 & v12020)
  t568 = (v12189 | extract<31:0>(v12150))
  t569 = (v12069 - v12061)
  t570 = extract<31:0>(v12009)
  t571 = (v11969 + extract<31:0>(v12009))
  t572 = -(v12229)
  t573 = (v12238 & 0x1fffff)
  t574 = extract<31:0>(v12261)
  t575 = (v12263 & extract<31:0>(v12009))
  t576 = (v12266 | extract<31:0>(v12220))
  t577 = (v12124 + v12197)
  t578 = (v12282 - v12127)
  t579 = (v12293 - v12274)
  t580 = extract<31:0>(v12336)
  t581 = (v12282 & 0x1fffff)
  t582 = (v12302 & 0x1fffff)
  t583 = -(v12376)
  t584 = (v12197 + extract<31:0>(v12081))
  t585 = (v12435 & 0x1fffff)
  t586 = (v12384 - v12376)
  t587 = (v12274 + v12127)
  t588 = -(v12498)
  t589 = (v12507 & 0x1fffff)
  t590 = (((((v12521 == 1) ? 0x1 : 0x0) & ((((~(v12214) & ~(v12218)) == 1) ? 0x1 : 0x0) | (((v12259 == 1) ? 0x1 : 0x0) & v12226))) | (((~(v12476) & ~(v12480)) == 1) ? 0x1 : 0x0)) ^ (((((v12449 == 1) ? 0x1 : 0x0) & ((((~(v12144) & ~(v12148)) == 1) ? 0x1 : 0x0) | (((v12182 == 1) ? 0x1 : 0x0) & v12158))) | (((~(v12394) & ~(v12398)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v12360) ^ extract<7:0>(v12336))))
  t591 = zext<?>(v12546)
  t592 = extract<63:56>(v12628)
  t593 = extract<55:48>(v12628)
  t594 = extract<47:40>(v12628)
  t595 = extract<39:32>(v12628)
  t596 = extract<31:24>(v12628)
  t597 = extract<23:16>(v12628)
  t598 = extract<15:8>(v12628)
  t599 = extract<63:56>(v12670)
  t600 = extract<55:48>(v12670)
  t601 = extract<47:40>(v12670)
  t602 = extract<39:32>(v12670)
  t603 = extract<31:24>(v12670)
  t604 = extract<23:16>(v12670)
  t605 = extract<15:8>(v12670)
  t606 = extract<63:56>(v13116)
  t607 = extract<55:48>(v13116)
  t608 = extract<47:40>(v13116)
  t609 = extract<39:32>(v13116)
  t610 = extract<31:24>(v13116)
  t611 = extract<23:16>(v13116)
  t612 = extract<15:8>(v13116)
  t613 = extract<63:56>(v13142)
  t614 = extract<55:48>(v13142)
  t615 = extract<47:40>(v13142)
  t616 = extract<39:32>(v13142)
  t617 = extract<31:24>(v13142)
  t618 = extract<23:16>(v13142)
  t619 = extract<15:8>(v13142)
  t620 = extract<63:56>(v13155)
  t621 = extract<55:48>(v13155)
  t622 = extract<47:40>(v13155)
  t623 = extract<39:32>(v13155)
  t624 = extract<31:24>(v13155)
  t625 = extract<23:16>(v13155)
  t626 = extract<15:8>(v13155)
  t627 = extract<63:56>(v13179)
  t628 = extract<55:48>(v13179)
  t629 = extract<47:40>(v13179)
  t630 = extract<39:32>(v13179)
  t631 = extract<31:24>(v13179)
  t632 = extract<23:16>(v13179)
  t633 = extract<15:8>(v13179)
  t634 = extract<63:56>(v13724)
  t635 = extract<55:48>(v13724)
  t636 = extract<47:40>(v13724)
  t637 = extract<39:32>(v13724)
  t638 = extract<31:24>(v13724)
  t639 = extract<23:16>(v13724)
  t640 = extract<15:8>(v13724)
  t641 = extract<63:56>(v13732)
  t642 = extract<55:48>(v13732)
  t643 = extract<47:40>(v13732)
  t644 = extract<39:32>(v13732)
  t645 = extract<31:24>(v13732)
  t646 = extract<23:16>(v13732)
  t647 = extract<15:8>(v13732)
  t648 = extract<63:56>(v13764)
  t649 = extract<55:48>(v13764)
  t650 = extract<47:40>(v13764)
  t651 = extract<39:32>(v13764)
  t652 = extract<31:24>(v13764)
  t653 = extract<23:16>(v13764)
  t654 = extract<15:8>(v13764)
  t655 = extract<63:56>(v13762)
  t656 = extract<55:48>(v13762)
  t657 = extract<47:40>(v13762)
  t658 = extract<39:32>(v13762)
  t659 = extract<31:24>(v13762)
  t660 = extract<23:16>(v13762)
  t661 = extract<15:8>(v13762)
  t662 = extract<7:0>(v13910)
  t663 = (0x2 * extract<7:0>(v13910))
  t664 = (0x3 * extract<7:0>(v13910))
  t665 = (0x4 * extract<7:0>(v13910))
  t666 = (0x5 * extract<7:0>(v13910))
  t667 = (0x6 * extract<7:0>(v13910))
  t668 = (0x7 * extract<7:0>(v13910))
  t669 = (0x8 * extract<7:0>(v13910))
  t670 = (0x9 * extract<7:0>(v13910))
  t671 = (0xa * extract<7:0>(v13910))
  t672 = (0xb * extract<7:0>(v13910))
  t673 = (0xc * extract<7:0>(v13910))
  t674 = (0xd * extract<7:0>(v13910))
  t675 = (0xe * extract<7:0>(v13910))
  t676 = (0xf * extract<7:0>(v13910))
  t677 = (0x10 * extract<7:0>(v13910))
  t678 = (0x11 * extract<7:0>(v13910))
  t679 = (0x12 * extract<7:0>(v13910))
  t680 = (0x13 * extract<7:0>(v13910))
  t681 = (0x14 * extract<7:0>(v13910))
  t682 = (0x15 * extract<7:0>(v13910))
  t683 = (0x16 * extract<7:0>(v13910))
  t684 = (0x17 * extract<7:0>(v13910))
  t685 = (0x18 * extract<7:0>(v13910))
  t686 = (0x19 * extract<7:0>(v13910))
  t687 = (0x1a * extract<7:0>(v13910))
  t688 = (0x1b * extract<7:0>(v13910))
  t689 = (0x1c * extract<7:0>(v13910))
  t690 = (0x1d * extract<7:0>(v13910))
  t691 = (0x1e * extract<7:0>(v13910))
  t692 = (0x1f * extract<7:0>(v13910))
  t693 = (0x20 * extract<7:0>(v13910))
  t694 = (0x21 * extract<7:0>(v13910))
  t695 = (0x22 * extract<7:0>(v13910))
  t696 = (0x23 * extract<7:0>(v13910))
  t697 = (0x24 * extract<7:0>(v13910))
  t698 = (0x25 * extract<7:0>(v13910))
  t699 = (0x26 * extract<7:0>(v13910))
  t700 = (0x27 * extract<7:0>(v13910))
  t701 = (0x28 * extract<7:0>(v13910))
  t702 = (0x29 * extract<7:0>(v13910))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427a5b25: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409b0d1d: mov rbp, rsp
    rbp = v2770;

    // 0x1409b0d2c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1409b0d45: mov rdx, rax
    rdx = v2792;

    // 0x1409b0d4b: mov r11, rdx
    r11 = v2811;

    // 0x1409b0d56: mov rdx, rax
    rdx = v2792;

    // 0x1409b0d59: mov r15, rax
    r15 = v2792;

    // 0x1409b0d70: mov rbx, rdx
    rbx = v2848;

    // 0x1409b0d86: mov r9, rcx
    r9 = v2893;

    // 0x1409b0d89: mov r8, rcx
    r8 = v2893;

    // 0x1409b0d8c: xor r9, rdi
    r9 = v2895;

    // 0x1409b0d93: mov rcx, r9
    rcx = v2908;

    // 0x1409b0d9a: mov rdx, r9
    rdx = v2908;

    // 0x1409b0dbc: mov r9, r8
    r9 = v2899;

    // 0x1409b0dbf: xor r9, rsi
    r9 = v2962;

    // 0x1409b0dc6: mov rcx, r9
    rcx = v2973;

    // 0x1409b0dcd: mov rdi, r9
    rdi = v2973;

    // 0x1409b0deb: mov r9, r8
    r9 = v2899;

    // 0x1409b0df5: xor r9, rsi
    r9 = v3020;

    // 0x1409b0dfc: mov rcx, r9
    rcx = v3042;

    // 0x1409b0e03: mov r10, r9
    r10 = v3042;

    // 0x1409b0e3c: mov rdx, r13
    rdx = v3087;

    // 0x1409b0e44: or r9, rcx
    r9 = v3073;

    // 0x1409b0e55: mov r10, r8
    r10 = v2899;

    // 0x1409b0e58: xor r10, r9
    r10 = v3146;

    // 0x1409b0e5f: mov rcx, r10
    rcx = v3157;

    // 0x1409b0e66: mov r14, r10
    r14 = v3157;

    // 0x1409b0e95: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1409b0e9d: imul rdx, rcx
    rdx = v3122;

    // 0x1409b0ecd: mov rcx, rdi
    rcx = v3275;

    // 0x1409b0ed0: mov r10, rdi
    r10 = v3275;

    // 0x1409b0f07: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1409b0f16: mov rsi, r8
    rsi = v3344;

    // 0x1409b0f39: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1409b0f3e: add rsi, rdx
    rsi = t1;

    // 0x1409b0f48: xor rdi, qword ptr [r12 + 0x150]
    rdi = t2;

    // 0x1409b0f57: add rdx, qword ptr [r12 + 0x170]
    rdx = t3;

    // 0x1409b0f6d: imul rcx, r9
    rcx = v3297;

    // 0x1409b0f71: imul r10, r9
    r10 = v3377;

    // 0x1409b0f94: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1409b0f9f: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1409b0fa8: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1409b0fb1: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1409b0fc0: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1409b0fcc: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1409b0fdb: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1409b0fea: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1409b100e: mov rax, rbx
    rax = v3616;

    // 0x1409b1011: xor rax, rsi
    rax = v3632;

    // 0x1409b1018: mov rcx, rax
    rcx = v3643;

    // 0x1409b101f: mov rdx, rax
    rdx = v3643;

    // 0x1409b1036: mov r10, rbx
    r10 = v3616;

    // 0x1409b1039: xor r10, r9
    r10 = v3679;

    // 0x1409b1040: mov rcx, r10
    rcx = v3690;

    // 0x1409b1047: mov rdi, r10
    rdi = v3690;

    // 0x1409b1069: mov r10, rbx
    r10 = v3616;

    // 0x1409b106c: xor r10, rsi
    r10 = v3741;

    // 0x1409b1073: mov rcx, r10
    rcx = v3752;

    // 0x1409b107a: mov r14, r10
    r14 = v3752;

    // 0x1409b1098: mov r15, r13
    r15 = v3087;

    // 0x1409b10c5: mov r14, rbx
    r14 = v3616;

    // 0x1409b10c8: xor r14, rsi
    r14 = v3858;

    // 0x1409b10cf: mov rcx, r14
    rcx = v3869;

    // 0x1409b10dd: mov r12, r14
    r12 = v3869;

    // 0x1409b1118: mov r14, rbx
    r14 = v3616;

    // 0x1409b111b: xor r14, r12
    r14 = v3970;

    // 0x1409b1122: mov rcx, r14
    rcx = v3981;

    // 0x1409b1129: mov r9, r14
    r9 = v3981;

    // 0x1409b113d: mov r10, rbx
    r10 = v3616;

    // 0x1409b1140: xor r10, rdx
    r10 = v4010;

    // 0x1409b1147: mov rcx, r10
    rcx = v4021;

    // 0x1409b114e: mov rax, r10
    rax = v4021;

    // 0x1409b1180: mov r10, rbx
    r10 = v3616;

    // 0x1409b1183: xor r10, r9
    r10 = v4088;

    // 0x1409b118a: mov rcx, r10
    rcx = v4099;

    // 0x1409b1191: mov r14, r10
    r14 = v4099;

    // 0x1409b11cd: mov r10, rbx
    r10 = v3616;

    // 0x1409b11d0: xor r10, rdx
    r10 = v4182;

    // 0x1409b11d7: mov rcx, r10
    rcx = v4193;

    // 0x1409b11de: mov r14, r10
    r14 = v4193;

    // 0x1409b1215: or rcx, rsi
    rcx = v3968;

    // 0x1409b121c: mov r10, qword ptr [rbp - 0x40]
    r10 = v3218;

    // 0x1409b1220: or rcx, r10
    rcx = v4282;

    // 0x1409b1223: imul rcx, r15
    rcx = v3803;

    // 0x1409b1227: mov r9, rcx
    r9 = v4309;

    // 0x1409b1238: mov r12, qword ptr [rbp - 0x38]
    r12 = v3236;

    // 0x1409b123f: mov r14, qword ptr [rbp - 0x98]
    r14 = v3344;

    // 0x1409b1246: mov rdx, r14
    rdx = v4337;

    // 0x1409b125f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x1409b1277: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3273;

    // 0x1409b127e: imul r8, r11
    r8 = v4367;

    // 0x1409b128d: mov r15, qword ptr [rbp - 0x10]
    r15 = v2848;

    // 0x1409b129c: mov rcx, r13
    rcx = v3087;

    // 0x1409b12a9: imul rsi, rcx
    rsi = v4445;

    // 0x1409b12be: mov r8, r12
    r8 = v4328;

    // 0x1409b12c4: mov rdx, r14
    rdx = v4337;

    // 0x1409b12c7: mov r12, r14
    r12 = v4337;

    // 0x1409b12e0: mov r14, rcx
    r14 = v4527;

    // 0x1409b12fa: mov rdx, r12
    rdx = v4499;

    // 0x1409b1306: imul r13, r10
    r13 = v4566;

    // 0x1409b130a: mov r12, r10
    r12 = v4300;

    // 0x1409b1323: imul rcx, r11
    rcx = v4598;

    // 0x1409b1360: mov r8, rbx
    r8 = v3616;

    // 0x1409b1363: xor r8, rdx
    r8 = v4683;

    // 0x1409b136a: mov rcx, r8
    rcx = v4694;

    // 0x1409b1371: mov r9, r8
    r9 = v4694;

    // 0x1409b1392: imul r14, r11
    r14 = v4535;

    // 0x1409b139d: mov r13, r11
    r13 = v4394;

    // 0x1409b13b5: mov r8, rbx
    r8 = v3616;

    // 0x1409b13b8: xor r8, rsi
    r8 = v4785;

    // 0x1409b13bf: mov rcx, r8
    rcx = v4796;

    // 0x1409b13c6: mov r9, r8
    r9 = v4796;

    // 0x1409b13d0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3845;

    // 0x1409b13e8: sub r9, rdx
    r9 = v4856;

    // 0x1409b1410: mov r9, rsi
    r9 = v4905;

    // 0x1409b1413: xor r9, r8
    r9 = v4912;

    // 0x1409b141a: mov rcx, r9
    rcx = v4923;

    // 0x1409b1421: mov r11, r9
    r11 = v4923;

    // 0x1409b1435: mov r10, rsi
    r10 = v4905;

    // 0x1409b1438: xor r10, rdi
    r10 = v4952;

    // 0x1409b143f: mov rcx, r10
    rcx = v4963;

    // 0x1409b1446: mov r14, r10
    r14 = v4963;

    // 0x1409b1478: mov r9, rsi
    r9 = v4905;

    // 0x1409b147b: xor r9, r8
    r9 = v5030;

    // 0x1409b1482: mov rcx, r9
    rcx = v5041;

    // 0x1409b1489: mov r10, r9
    r10 = v5041;

    // 0x1409b14c7: mov r9, rsi
    r9 = v4905;

    // 0x1409b14ca: xor r9, rdi
    r9 = v5128;

    // 0x1409b14d1: mov rcx, r9
    rcx = v5139;

    // 0x1409b14d8: mov r10, r9
    r10 = v5139;

    // 0x1409b150b: mov r9, rcx
    r9 = v5210;

    // 0x1409b151f: xor rsi, rdi
    rsi = v5230;

    // 0x1409b1526: mov rcx, rsi
    rcx = v5239;

    // 0x1409b152d: mov r8, rsi
    r8 = v5239;

    // 0x1409b1541: add rax, rdx
    rax = v4863;

    // 0x1409b1544: sub r8, rax
    r8 = v5279;

    // 0x1409b155e: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2794;

    // 0x1409b1565: mov rdx, r15
    rdx = v5314;

    // 0x1409b1568: xor rdx, r8
    rdx = v5312;

    // 0x1409b156f: mov rcx, rdx
    rcx = v5325;

    // 0x1409b1576: mov rsi, rdx
    rsi = v5325;

    // 0x1409b158d: mov r10, r15
    r10 = v5314;

    // 0x1409b1590: xor r10, rdi
    r10 = v5361;

    // 0x1409b1597: mov rcx, r10
    rcx = v5372;

    // 0x1409b159e: mov rdx, r10
    rdx = v5372;

    // 0x1409b15c0: mov r8, r15
    r8 = v5314;

    // 0x1409b15c3: xor r8, rdi
    r8 = v5423;

    // 0x1409b15ca: mov rcx, r8
    rcx = v5434;

    // 0x1409b15d1: mov r10, r8
    r10 = v5434;

    // 0x1409b160c: mov r8, r15
    r8 = v5314;

    // 0x1409b160f: xor r8, rdi
    r8 = v5506;

    // 0x1409b1616: mov rcx, r8
    rcx = v5517;

    // 0x1409b161d: mov r10, r8
    r10 = v5517;

    // 0x1409b164c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3468;

    // 0x1409b165f: mov r14, rcx
    r14 = v5594;

    // 0x1409b1670: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2899;

    // 0x1409b1677: xor rsi, rdx
    rsi = v5614;

    // 0x1409b167e: mov rcx, rsi
    rcx = v5625;

    // 0x1409b1685: mov rdi, rsi
    rdi = v5625;

    // 0x1409b169e: add r11, rax
    r11 = v5286;

    // 0x1409b16a1: mov rax, rdi
    rax = v5665;

    // 0x1409b16a4: sub rax, r11
    rax = v5691;

    // 0x1409b16be: mov rax, r9
    rax = v5588;

    // 0x1409b16c1: xor rax, rsi
    rax = v5711;

    // 0x1409b16c8: mov rcx, rax
    rcx = v5722;

    // 0x1409b16cf: mov rdx, rax
    rdx = v5722;

    // 0x1409b16e6: mov r10, r9
    r10 = v5588;

    // 0x1409b16e9: xor r10, r8
    r10 = v5758;

    // 0x1409b16f0: mov rcx, r10
    rcx = v5769;

    // 0x1409b16f7: mov rax, r10
    rax = v5769;

    // 0x1409b1719: mov r8, r9
    r8 = v5588;

    // 0x1409b171c: mov rbx, r9
    rbx = v5588;

    // 0x1409b171f: xor r8, rsi
    r8 = v5820;

    // 0x1409b1726: mov rcx, r8
    rcx = v5833;

    // 0x1409b172d: mov r10, r8
    r10 = v5833;

    // 0x1409b175b: imul rdi, r14
    rdi = v5703;

    // 0x1409b175f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3236;

    // 0x1409b1766: mov r9, r13
    r9 = v4766;

    // 0x1409b1770: lea rsi, [r11 + rdi]
    rsi = v5898;

    // 0x1409b1781: imul rdx, r10
    rdx = v5930;

    // 0x1409b1796: mov r14, rbx
    r14 = v5824;

    // 0x1409b1799: mov r12, rbx
    r12 = v5824;

    // 0x1409b17a3: xor r14, r10
    r14 = v5951;

    // 0x1409b17aa: mov rcx, r14
    rcx = v5975;

    // 0x1409b17b1: mov r13, r14
    r13 = v5975;

    // 0x1409b17d8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3625;

    // 0x1409b17dc: mov r8, qword ptr [rbp - 0x50]
    r8 = v4309;

    // 0x1409b17e4: mov r8, qword ptr [rbp - 0x108]
    r8 = v4396;

    // 0x1409b17ef: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4436;

    // 0x1409b17f3: mov r10, qword ptr [rbp - 0x100]
    r10 = v4471;

    // 0x1409b17fe: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4751;

    // 0x1409b1811: mov r15, r14
    r15 = v6077;

    // 0x1409b181e: mov r13, r12
    r13 = v5955;

    // 0x1409b1821: xor r13, r14
    r13 = v6081;

    // 0x1409b1828: mov rcx, r13
    rcx = v6092;

    // 0x1409b182f: mov r12, r13
    r12 = v6092;

    // 0x1409b184a: mov rcx, r12
    rcx = v6141;

    // 0x1409b184d: sub rcx, r11
    rcx = v6148;

    // 0x1409b187a: mov r8, rcx
    r8 = v6202;

    // 0x1409b1881: mov r14, r15
    r14 = v6123;

    // 0x1409b188e: mov r11, qword ptr [rbp - 0x90]
    r11 = v3616;

    // 0x1409b1895: mov rdi, r11
    rdi = v6220;

    // 0x1409b1898: xor rdi, rsi
    rdi = v6218;

    // 0x1409b189f: mov rcx, rdi
    rcx = v6231;

    // 0x1409b18a6: mov rdx, rdi
    rdx = v6231;

    // 0x1409b18b0: add r8, rax
    r8 = v6210;

    // 0x1409b18c8: mov rsi, r11
    rsi = v6220;

    // 0x1409b18cb: xor rsi, rax
    rsi = v6290;

    // 0x1409b18d2: mov rcx, rsi
    rcx = v6301;

    // 0x1409b18d9: mov rdi, rsi
    rdi = v6301;

    // 0x1409b18fa: sub rbx, r11
    rbx = v6054;

    // 0x1409b18fd: mov r8, qword ptr [rbp - 0x68]
    r8 = v4827;

    // 0x1409b1901: mov rcx, r8
    rcx = v6365;

    // 0x1409b1908: add rcx, r11
    rcx = v6220;

    // 0x1409b190b: sub rax, rcx
    rax = v6350;

    // 0x1409b191b: mov rax, qword ptr [rbp - 0x30]
    rax = v4264;

    // 0x1409b191f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5210;

    // 0x1409b1926: or rax, rdi
    rax = v6401;

    // 0x1409b192d: mov rax, qword ptr [rbp - 0x70]
    rax = v3525;

    // 0x1409b1931: sub rax, rcx
    rax = v6414;

    // 0x1409b1934: add rcx, rdx
    rcx = v6410;

    // 0x1409b1937: sub rax, rdx
    rax = v6416;

    // 0x1409b193a: mov r13, r15
    r13 = v6123;

    // 0x1409b1941: mov r14, qword ptr [rbp - 0x20]
    r14 = v5908;

    // 0x1409b1945: or r13, r14
    r13 = v6453;

    // 0x1409b194c: mov r10, qword ptr [rbp - 0x28]
    r10 = v5594;

    // 0x1409b1953: imul rax, r13
    rax = v6432;

    // 0x1409b1957: add rax, rcx
    rax = v6482;

    // 0x1409b195e: mov r11, qword ptr [rbp - 0x10]
    r11 = v6064;

    // 0x1409b1962: mov rax, r11
    rax = v6505;

    // 0x1409b1965: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2792;

    // 0x1409b1971: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4242;

    // 0x1409b198b: mov rax, rdx
    rax = v6509;

    // 0x1409b198e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3538;

    // 0x1409b1992: sub rdx, rax
    rdx = t4;

    // 0x1409b1995: sub rdx, rcx
    rdx = v6559;

    // 0x1409b1998: add rcx, rax
    rcx = v6555;

    // 0x1409b199b: imul rdx, r13
    rdx = v6567;

    // 0x1409b199f: add rdx, rcx
    rdx = t5;

    // 0x1409b19a6: sub rax, r11
    rax = v6555;

    // 0x1409b19a9: mov rcx, rax
    rcx = v6606;

    // 0x1409b19ae: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5188;

    // 0x1409b19bc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4282;

    // 0x1409b19c2: or rdx, r13
    rdx = v6636;

    // 0x1409b19c5: imul rdx, rcx
    rdx = v6614;

    // 0x1409b19de: mov rax, qword ptr [rbp - 0x80]
    rax = v3564;

    // 0x1409b19e2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3416;

    // 0x1409b19e9: sub rax, rcx
    rax = t6;

    // 0x1409b19ec: imul rax, r13
    rax = v6679;

    // 0x1409b19f0: add rax, rcx
    rax = t7;

    // 0x1409b19f7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2794;

    // 0x1409b19fe: mov rdi, rdx
    rdi = v6710;

    // 0x1409b1a01: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3616;

    // 0x1409b1a08: sub rdi, rcx
    rdi = v6712;

    // 0x1409b1a0f: add rcx, r10
    rcx = v6724;

    // 0x1409b1a12: sub rbx, r10
    rbx = v6357;

    // 0x1409b1a15: sub rdi, r10
    rdi = v6716;

    // 0x1409b1a1c: add rcx, rbx
    rcx = v6752;

    // 0x1409b1a1f: sub rdi, rbx
    rdi = v6744;

    // 0x1409b1a26: add rdi, rcx
    rdi = v6756;

    // 0x1409b1a29: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5824;

    // 0x1409b1a30: mov rsi, r8
    rsi = v6784;

    // 0x1409b1a43: mov rcx, rdx
    rcx = v6710;

    // 0x1409b1a46: mov r15, rdx
    r15 = v6710;

    // 0x1409b1a49: sub rcx, r8
    rcx = v6805;

    // 0x1409b1a4f: mov r10, qword ptr [rbp - 0x18]
    r10 = v6650;

    // 0x1409b1a53: add r10, r11
    r10 = v6824;

    // 0x1409b1a64: mov rax, qword ptr [rbp - 0x88]
    rax = v3397;

    // 0x1409b1a6b: sub rax, rbx
    rax = t8;

    // 0x1409b1a6e: imul rax, r13
    rax = v6845;

    // 0x1409b1a79: add rax, r9
    rax = t9;

    // 0x1409b1a83: mov rax, qword ptr [rbp - 0xb0]
    rax = v3577;

    // 0x1409b1a8a: mov r14d, eax
    r14 = t10;

    // 0x1409b1a8d: and r14b, 7
    r14 = t11;

    // 0x1409b1ab2: mov rax, qword ptr [rbp - 0x60]
    rax = v4626;

    // 0x1409b1ab6: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4664;

    // 0x1409b1ac1: mov rdx, r15
    rdx = v6945;

    // 0x1409b1acb: or rdx, rcx
    rdx = v6817;

    // 0x1409b1ad8: mov r9, rdx
    r9 = v6987;

    // 0x1409b1adb: xor r9, r8
    r9 = v6994;

    // 0x1409b1ae2: mov rcx, r9
    rcx = v7005;

    // 0x1409b1ae9: mov rsi, r9
    rsi = v7005;

    // 0x1409b1afd: mov rax, rdx
    rax = v6987;

    // 0x1409b1b00: xor rax, r11
    rax = v7034;

    // 0x1409b1b07: mov rcx, rax
    rcx = v7045;

    // 0x1409b1b0e: mov r15, rax
    r15 = v7045;

    // 0x1409b1b40: mov r9, rdx
    r9 = v6987;

    // 0x1409b1b43: xor r9, r8
    r9 = v7112;

    // 0x1409b1b4a: mov rcx, r9
    rcx = v7123;

    // 0x1409b1b51: mov r11, r9
    r11 = v7123;

    // 0x1409b1b72: or r8, rax
    r8 = v7105;

    // 0x1409b1b7f: xor rdx, rax
    rdx = v7186;

    // 0x1409b1b86: mov rcx, rdx
    rcx = v7195;

    // 0x1409b1b8d: mov r9, rdx
    r9 = v7195;

    // 0x1409b1bae: or rax, r8
    rax = v7179;

    // 0x1409b1bb1: mov r8, qword ptr [rbp - 0x130]
    r8 = v2673;

    // 0x1409b1bb8: mov r9, qword ptr [rbp - 0x58]
    r9 = v6260;

    // 0x1409b1bbf: mov rax, qword ptr [rbp - 0x70]
    rax = v6486;

    // 0x1409b1bc7: mov rax, qword ptr [rbp - 0x78]
    rax = v6587;

    // 0x1409b1bd3: mov rax, qword ptr [rbp - 0x88]
    rax = v6876;

    // 0x1409b1bde: mov rax, qword ptr [rbp - 0x80]
    rax = v6691;

    // 0x1409b1bf0: sete al
    rax = t12;

    // 0x1409b1bf3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3577;

    // 0x1409b1bfa: add al, dl
    rax = t13;

    // 0x1409b1bfc: and al, 7
    rax = t14;

    // 0x1409b1bfe: mov ecx, edx
    rcx = t15;

    // 0x1409b1c00: shr ecx, 3
    rcx = t16;

    // 0x1409b1c03: mov esi, ecx
    rsi = t16;

    // 0x1409b1c05: and sil, 7
    rsi = t17;

    // 0x1409b1c0c: adc cl, 0
    rcx = t18;

    // 0x1409b1c0f: mov edi, ecx
    rdi = t19;

    // 0x1409b1c11: shl cl, 3
    rcx = t20;

    // 0x1409b1c14: or cl, al
    rcx = t21;

    // 0x1409b1c16: and dil, 7
    rdi = t22;

    // 0x1409b1c1a: mov eax, edx
    rax = t23;

    // 0x1409b1c1c: shr al, 6
    rax = t24;

    // 0x1409b1c22: adc al, 0
    rax = t25;

    // 0x1409b1c24: shl al, 6
    rax = t26;

    // 0x1409b1c27: and cl, 0x3f
    rcx = t27;

    // 0x1409b1c2a: or cl, al
    rcx = t28;

    // 0x1409b1c2c: mov rax, rdx
    rax = v7349;

    // 0x1409b1c2f: and rax, 0xffffffffffffff00
    rax = t29;

    // 0x1409b1c35: movzx ecx, cl
    rcx = t30;

    // 0x1409b1c38: or rcx, rax
    rcx = t31;

    // 0x1409b1c45: imul rax, rcx
    rax = t32;

    // 0x1409b1c53: imul rsi, rcx
    rsi = t33;

    // 0x1409b1c57: add rsi, rdx
    rsi = t34;

    // 0x1409b1c5a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3236;

    // 0x1409b1c69: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6216;

    // 0x1409b1c6d: or rcx, rdi
    rcx = v7533;

    // 0x1409b1c74: add rsi, rax
    rsi = v7495;

    // 0x1409b1c7e: mov rax, qword ptr [rbp - 0x138]
    rax = v3590;

    // 0x1409b1c85: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6064;

    // 0x1409b1c89: sub rax, rdx
    rax = v7565;

    // 0x1409b1c90: add rax, rdx
    rax = v7567;

    // 0x1409b1c9a: mov rax, qword ptr [rbp - 0xc8]
    rax = v2899;

    // 0x1409b1ca1: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3603;

    // 0x1409b1ca8: sub rcx, rax
    rcx = v7602;

    // 0x1409b1cab: imul rcx, r13
    rcx = v7604;

    // 0x1409b1caf: add rcx, rax
    rcx = v7612;

    // 0x1409b1cb9: mov rax, qword ptr [rbp - 0x148]
    rax = v3434;

    // 0x1409b1cc0: sub rax, rbx
    rax = t35;

    // 0x1409b1cc3: imul rax, r13
    rax = v7637;

    // 0x1409b1cc7: add rax, qword ptr [rbp - 0x18]
    rax = t36;

    // 0x1409b1cd2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3512;

    // 0x1409b1cd9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5665;

    // 0x1409b1ced: imul rax, qword ptr [rbp - 0x20]
    rax = v7682;

    // 0x1409b1d13: add rdx, rcx
    rdx = v7714;

    // 0x1409b1d3b: add rcx, rax
    rcx = v7761;

    // 0x1409b1d4f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5594;

    // 0x1409b1d53: imul rax, rdx
    rax = v7788;

    // 0x1409b1d61: imul rcx, rdx
    rcx = v7796;

    // 0x1409b1d72: imul rdx, qword ptr [rbp - 0x30]
    rdx = v7804;

    // 0x1409b1d91: mov r12, r8
    r12 = v7258;

    // 0x1409b1d9b: pop rbp
    rbp = v2057;

    // 0x1405c12fb: mov rbp, rsp
    rbp = v7865;

    // 0x1405c1305: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1405c130d: mov r10, qword ptr [r12 + 0x100]
    r10 = v7581;

    // 0x1405c1319: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v7769;

    // 0x1405c1339: mov rdx, r9
    rdx = v7920;

    // 0x1405c1382: mov r14, rsi
    r14 = v7990;

    // 0x1405c13c3: sub rcx, rdi
    rcx = v8061;

    // 0x1405c13c9: add rax, rdi
    rax = v8077;

    // 0x1405c13d2: imul rcx, rdi
    rcx = v8069;

    // 0x1405c13d9: mov rcx, qword ptr [r12]
    rcx = v7260;

    // 0x1405c13e4: mov rcx, qword ptr [r12 + 8]
    rcx = v7273;

    // 0x1405c13ed: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7286;

    // 0x1405c13f9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7310;

    // 0x1405c1402: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1405c1411: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7323;

    // 0x1405c141d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6776;

    // 0x1405c142c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7546;

    // 0x1405c144a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1405c1459: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1405c1465: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7649;

    // 0x1405c1474: mov rcx, qword ptr [r12 + 0x198]
    rcx = v7726;

    // 0x1405c148d: mov rdx, qword ptr [rcx + rax]
    rdx = v2673;

    // 0x1405c149b: mov r14, rdx
    r14 = v8285;

    // 0x1405c14a5: mov rcx, r14
    rcx = v8298;

    // 0x1405c14ac: mov rax, r14
    rax = v8298;

    // 0x1405c14c7: mov r14, rdx
    r14 = v8285;

    // 0x1405c14d1: mov rcx, r14
    rcx = v8349;

    // 0x1405c14df: mov r12, r14
    r12 = v8349;

    // 0x1405c150a: mov r14, rdx
    r14 = v8285;

    // 0x1405c1514: mov rcx, r14
    rcx = v8427;

    // 0x1405c151b: mov r13, r14
    r13 = v8427;

    // 0x1405c156f: mov rcx, rdx
    rcx = v8527;

    // 0x1405c1576: mov r15, rdx
    r15 = v8527;

    // 0x1405c15a4: mov r15, qword ptr [rbp - 0x88]
    r15 = v7924;

    // 0x1405c15b6: mov r12, rcx
    r12 = v8595;

    // 0x1405c15b9: sub r13, rax
    r13 = v8606;

    // 0x1405c15bc: imul r13, rdi
    r13 = v8620;

    // 0x1405c15c3: add r14, rax
    r14 = v8632;

    // 0x1405c15ec: mov rsi, rcx
    rsi = v8687;

    // 0x1405c15fc: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8166;

    // 0x1405c1603: mov rcx, rdx
    rcx = v8700;

    // 0x1405c1630: mov rdx, r9
    rdx = v8741;

    // 0x1405c1643: imul r10, rsi
    r10 = v8724;

    // 0x1405c165a: mov r13, r12
    r13 = v8618;

    // 0x1405c1661: add rdx, r8
    rdx = v8791;

    // 0x1405c167b: mov r12, qword ptr [rbp - 0x18]
    r12 = v8022;

    // 0x1405c167f: imul rdx, r12
    rdx = v8805;

    // 0x1405c16dc: imul r10, rsi
    r10 = v8913;

    // 0x1405c16fb: add r9, r8
    r9 = v8981;

    // 0x1405c1715: imul r9, r12
    r9 = v9004;

    // 0x1405c176d: imul rcx, rsi
    rcx = v9107;

    // 0x1405c1788: add r9, r8
    r9 = v9164;

    // 0x1405c17a1: imul r9, r12
    r9 = v9176;

    // 0x1405c17bf: mov r13, rcx
    r13 = v9250;

    // 0x1405c17ec: imul r9, r12
    r9 = v9288;

    // 0x1405c182e: mov r15, rdx
    r15 = v9364;

    // 0x1405c183b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8244;

    // 0x1405c183f: mov rbx, rdi
    rbx = v9376;

    // 0x1405c1842: xor rbx, r9
    rbx = t37;

    // 0x1405c1845: imul rbx, r9
    rbx = t38;

    // 0x1405c1849: mov rcx, rbx
    rcx = v9387;

    // 0x1405c184c: shr rcx, 0x3c
    rcx = t39;

    // 0x1405c1850: mov rdx, rbx
    rdx = v9387;

    // 0x1405c1853: shr rdx, 0x20
    rdx = t40;

    // 0x1405c1857: shr rdx, cl
    rdx = t41;

    // 0x1405c185a: mov rax, qword ptr [rbp - 0x10]
    rax = v7990;

    // 0x1405c185e: imul r8, rax
    r8 = v9338;

    // 0x1405c186c: xor rdx, rbx
    rdx = t42;

    // 0x1405c186f: imul rdx, r9
    rdx = t43;

    // 0x1405c187d: mov r9, rdi
    r9 = v9376;

    // 0x1405c1880: xor r9, r8
    r9 = t44;

    // 0x1405c1883: imul r9, r8
    r9 = t45;

    // 0x1405c1887: mov rcx, r9
    rcx = v9463;

    // 0x1405c188a: shr rcx, 0x3c
    rcx = t46;

    // 0x1405c188e: mov rbx, r9
    rbx = v9463;

    // 0x1405c1891: shr rbx, 0x20
    rbx = t47;

    // 0x1405c1895: shr rbx, cl
    rbx = t48;

    // 0x1405c1898: xor rbx, r9
    rbx = t49;

    // 0x1405c189b: imul rbx, r8
    rbx = t50;

    // 0x1405c189f: xor rbx, rdx
    rbx = t51;

    // 0x1405c18ac: mov r12, rdi
    r12 = v9376;

    // 0x1405c18af: xor r12, r15
    r12 = t52;

    // 0x1405c18b2: imul r12, r15
    r12 = t53;

    // 0x1405c18b6: mov rcx, r12
    rcx = v9521;

    // 0x1405c18b9: shr rcx, 0x3c
    rcx = t54;

    // 0x1405c18bd: mov r9, r12
    r9 = v9521;

    // 0x1405c18c0: shr r9, 0x20
    r9 = t55;

    // 0x1405c18c4: shr r9, cl
    r9 = t56;

    // 0x1405c18d1: add r8, rbx
    r8 = t57;

    // 0x1405c18d4: xor r9, r12
    r9 = t58;

    // 0x1405c18d7: imul r9, r15
    r9 = t59;

    // 0x1405c18db: xor r9, rdx
    r9 = t60;

    // 0x1405c18e8: mov r15, rdi
    r15 = v9376;

    // 0x1405c18eb: xor r15, rbx
    r15 = t61;

    // 0x1405c18ee: imul r15, rbx
    r15 = t62;

    // 0x1405c18f2: mov rcx, r15
    rcx = v9589;

    // 0x1405c18f5: shr rcx, 0x3c
    rcx = t63;

    // 0x1405c18f9: mov r12, r15
    r12 = v9589;

    // 0x1405c18fc: shr r12, 0x20
    r12 = t64;

    // 0x1405c1900: shr r12, cl
    r12 = t65;

    // 0x1405c190d: xor rcx, r9
    rcx = t66;

    // 0x1405c1910: xor r12, r15
    r12 = t67;

    // 0x1405c1913: imul r12, rbx
    r12 = t68;

    // 0x1405c1917: xor r12, rdx
    r12 = t69;

    // 0x1405c1924: xor rbx, r12
    rbx = t70;

    // 0x1405c1927: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8875;

    // 0x1405c192b: imul rsi, rax
    rsi = v9654;

    // 0x1405c192f: imul r10, rax
    r10 = v9072;

    // 0x1405c1933: imul r13, rax
    r13 = v9258;

    // 0x1405c1941: or rbx, rcx
    rbx = t71;

    // 0x1405c1944: sete r9b
    r9 = t72;

    // 0x1405c1952: mov rax, rdi
    rax = v9376;

    // 0x1405c1955: xor rax, rbx
    rax = t73;

    // 0x1405c1958: imul rax, rbx
    rax = t74;

    // 0x1405c195c: mov rcx, rax
    rcx = v9706;

    // 0x1405c195f: shr rcx, 0x3c
    rcx = t75;

    // 0x1405c1963: mov r15, rax
    r15 = v9706;

    // 0x1405c1966: shr r15, 0x20
    r15 = t76;

    // 0x1405c196a: shr r15, cl
    r15 = t77;

    // 0x1405c196d: xor r15, rax
    r15 = t78;

    // 0x1405c1970: imul r15, rbx
    r15 = t79;

    // 0x1405c1974: xor r15, rdx
    r15 = t80;

    // 0x1405c1986: sete dl
    rdx = t81;

    // 0x1405c1989: and edx, r9d
    rdx = t82;

    // 0x1405c198c: imul rdx, r8
    rdx = t83;

    // 0x1405c199a: mov r12, qword ptr [rbp - 0xc8]
    r12 = v8192;

    // 0x1405c19a1: mov r9, r12
    r9 = v9786;

    // 0x1405c19a4: xor r9, r8
    r9 = v9784;

    // 0x1405c19ab: mov rcx, r9
    rcx = v9797;

    // 0x1405c19b2: mov rdi, r9
    rdi = v9797;

    // 0x1405c19c9: mov r15, r12
    r15 = v9786;

    // 0x1405c19cc: xor r15, rbx
    r15 = v9833;

    // 0x1405c19d3: mov rcx, r15
    rcx = v9844;

    // 0x1405c19da: mov r9, r15
    r9 = v9844;

    // 0x1405c19fc: mov rbx, r12
    rbx = v9786;

    // 0x1405c19ff: xor rbx, r8
    rbx = v9895;

    // 0x1405c1a06: mov rcx, rbx
    rcx = v9906;

    // 0x1405c1a0d: mov r15, rbx
    r15 = v9906;

    // 0x1405c1a48: mov rbx, r12
    rbx = v9786;

    // 0x1405c1a4b: xor rbx, r9
    rbx = v9978;

    // 0x1405c1a52: mov rcx, rbx
    rcx = v9989;

    // 0x1405c1a59: mov r15, rbx
    r15 = v9989;

    // 0x1405c1a60: shr r15, cl
    r15 = v10004;

    // 0x1405c1a7d: mov r11, qword ptr [rbp - 0x50]
    r11 = v8689;

    // 0x1405c1a92: sub r9, rdx
    r9 = t84;

    // 0x1405c1a95: imul r9, rbx
    r9 = v10069;

    // 0x1405c1aa6: mov rcx, qword ptr [rcx + r14]
    rcx = v2673;

    // 0x1405c1aae: mov rax, qword ptr [rbp - 0x48]
    rax = v8846;

    // 0x1405c1abd: mov rax, qword ptr [rbp - 0x38]
    rax = v9043;

    // 0x1405c1ad0: mov r15, rax
    r15 = v10126;

    // 0x1405c1ae1: mov rsi, r12
    rsi = v9786;

    // 0x1405c1ae4: xor rsi, rax
    rsi = v10146;

    // 0x1405c1aeb: mov rcx, rsi
    rcx = v10157;

    // 0x1405c1af2: mov r8, rsi
    r8 = v10157;

    // 0x1405c1b0d: add r9, rdx
    r9 = t85;

    // 0x1405c1b10: mov rax, r8
    rax = v10197;

    // 0x1405c1b13: sub rax, r9
    rax = t86;

    // 0x1405c1b20: add rdx, rax
    rdx = t87;

    // 0x1405c1b2d: mov rax, rbx
    rax = v10120;

    // 0x1405c1b30: xor rax, r8
    rax = v10243;

    // 0x1405c1b37: mov rcx, rax
    rcx = v10254;

    // 0x1405c1b3e: mov rdi, rax
    rdi = v10254;

    // 0x1405c1b55: mov r10, rbx
    r10 = v10120;

    // 0x1405c1b58: xor r10, rsi
    r10 = v10290;

    // 0x1405c1b5f: mov rcx, r10
    rcx = v10301;

    // 0x1405c1b66: mov rax, r10
    rax = v10301;

    // 0x1405c1b88: mov r10, rbx
    r10 = v10120;

    // 0x1405c1b8b: mov rsi, rbx
    rsi = v10120;

    // 0x1405c1b95: xor r10, r8
    r10 = v10352;

    // 0x1405c1b9c: mov rcx, r10
    rcx = v10376;

    // 0x1405c1ba3: mov r14, r10
    r14 = v10376;

    // 0x1405c1bba: mov r11, rcx
    r11 = v10407;

    // 0x1405c1bd8: mov rbx, rcx
    rbx = v10447;

    // 0x1405c1be9: mov r8, rsi
    r8 = v10356;

    // 0x1405c1bec: xor r8, rdi
    r8 = v10467;

    // 0x1405c1bf3: mov rcx, r8
    rcx = v10478;

    // 0x1405c1bfa: mov r10, r8
    r10 = v10478;

    // 0x1405c1c23: mov rax, rbx
    rax = v10454;

    // 0x1405c1c34: add rdx, r9
    rdx = v10215;

    // 0x1405c1c37: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8022;

    // 0x1405c1c3d: mov rcx, rax
    rcx = v10579;

    // 0x1405c1c44: mov rax, qword ptr [rbp - 0x20]
    rax = v8799;

    // 0x1405c1c58: sub rsi, rdx
    rsi = t88;

    // 0x1405c1c5b: imul rsi, rcx
    rsi = v10621;

    // 0x1405c1c5f: lea rcx, [rdx + rsi]
    rcx = t89;

    // 0x1405c1c6d: sub r13, rcx
    r13 = t90;

    // 0x1405c1c74: add rcx, r13
    rcx = v10633;

    // 0x1405c1c81: sub r11, rcx
    r11 = t91;

    // 0x1405c1c8e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7889;

    // 0x1405c1c92: mov r9, rdi
    r9 = v10669;

    // 0x1405c1c95: xor r9, r14
    r9 = v10667;

    // 0x1405c1c9c: mov rcx, r9
    rcx = v10680;

    // 0x1405c1ca3: mov r8, r9
    r8 = v10680;

    // 0x1405c1cba: mov r12, rdi
    r12 = v10669;

    // 0x1405c1cbd: xor r12, r15
    r12 = v10716;

    // 0x1405c1cc4: mov rcx, r12
    rcx = v10727;

    // 0x1405c1ccb: mov r9, r12
    r9 = v10727;

    // 0x1405c1ced: mov r15, rdi
    r15 = v10669;

    // 0x1405c1cf0: xor r15, r14
    r15 = v10778;

    // 0x1405c1cf7: mov rcx, r15
    rcx = v10789;

    // 0x1405c1cfe: mov r12, r15
    r12 = v10789;

    // 0x1405c1d2c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7902;

    // 0x1405c1d3d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7990;

    // 0x1405c1d4c: imul r11, rax
    r11 = v10659;

    // 0x1405c1d64: mov rax, rdi
    rax = v10669;

    // 0x1405c1d67: xor rax, r15
    rax = v10909;

    // 0x1405c1d6e: mov rcx, rax
    rcx = v10920;

    // 0x1405c1d75: mov r12, rax
    r12 = v10920;

    // 0x1405c1da5: xor rdi, rax
    rdi = v10986;

    // 0x1405c1dac: mov rcx, rdi
    rcx = v10995;

    // 0x1405c1db3: mov r12, rdi
    r12 = v10995;

    // 0x1405c1dd4: mov rax, r12
    rax = v11044;

    // 0x1405c1dd7: sub rax, rdx
    rax = t92;

    // 0x1405c1dda: sub rax, rsi
    rax = t93;

    // 0x1405c1ddd: sub rax, r13
    rax = v11072;

    // 0x1405c1de0: sub rax, r11
    rax = t94;

    // 0x1405c1ded: add rcx, rax
    rcx = t95;

    // 0x1405c1df0: add rdx, qword ptr [rbp - 0xd0]
    rdx = t96;

    // 0x1405c1df7: add rdx, rsi
    rdx = t97;

    // 0x1405c1dfa: add rdx, r13
    rdx = v11114;

    // 0x1405c1dfd: add rdx, r11
    rdx = t98;

    // 0x1405c1e0a: add rax, rdx
    rax = t99;

    // 0x1405c1e11: add rax, rcx
    rax = v11140;

    // 0x1405c1e24: mov r15, qword ptr [rbp - 0xe0]
    r15 = v10105;

    // 0x1405c1e2b: mov rdx, r15
    rdx = v11188;

    // 0x1405c1e31: mov r8, qword ptr [rbp - 0x80]
    r8 = v8127;

    // 0x1405c1e35: sub r8, rdx
    r8 = v11199;

    // 0x1405c1e38: mov al, byte ptr [rbp - 4]
    rax = t100;

    // 0x1405c1e3b: or al, r14b
    rax = t101;

    // 0x1405c1e44: or rax, qword ptr [rbp - 0x48]
    rax = v10126;

    // 0x1405c1e48: mov rsi, r8
    rsi = v11201;

    // 0x1405c1e53: mov rdi, r15
    rdi = v11188;

    // 0x1405c1e59: add rdx, rsi
    rdx = v11236;

    // 0x1405c1e5c: sub rdi, rdx
    rdi = v11244;

    // 0x1405c1e5f: mov r13, qword ptr [rbp - 0x38]
    r13 = v10579;

    // 0x1405c1e67: add rsi, rdi
    rsi = v11269;

    // 0x1405c1e6a: sub r8, rsi
    r8 = v11201;

    // 0x1405c1e75: mov rsi, r15
    rsi = v11188;

    // 0x1405c1e7e: mov r9, qword ptr [rbp - 0x20]
    r9 = v10601;

    // 0x1405c1e82: mov rcx, r9
    rcx = v11315;

    // 0x1405c1e89: sub rsi, rdx
    rsi = v11308;

    // 0x1405c1e8c: sub rsi, rcx
    rsi = v11323;

    // 0x1405c1e8f: sub rsi, rdi
    rsi = v11331;

    // 0x1405c1e92: add rdi, rdx
    rdi = v11251;

    // 0x1405c1e95: mov rdx, r8
    rdx = v11281;

    // 0x1405c1e98: sub rdx, rcx
    rdx = v11355;

    // 0x1405c1e9b: add rdi, rcx
    rdi = v11319;

    // 0x1405c1ea3: sub rdx, rsi
    rdx = v11357;

    // 0x1405c1ea6: add rdi, rsi
    rdi = v11373;

    // 0x1405c1eb1: add rdi, rdx
    rdi = v11404;

    // 0x1405c1eb8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10527;

    // 0x1405c1ec7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8140;

    // 0x1405c1ece: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8231;

    // 0x1405c1ed5: sub rdx, rsi
    rdx = t102;

    // 0x1405c1f05: mov rcx, rdx
    rcx = v11447;

    // 0x1405c1f0c: add rcx, rsi
    rcx = v11445;

    // 0x1405c1f16: mov rdx, r15
    rdx = v11188;

    // 0x1405c1f19: mov r12, qword ptr [rbp - 0x28]
    r12 = v8153;

    // 0x1405c1f1d: or rdx, r12
    rdx = v11561;

    // 0x1405c1f20: lea rcx, [r15 + r12]
    rcx = v11561;

    // 0x1405c1f24: mov r14, rcx
    r14 = v11570;

    // 0x1405c1f27: sub r14, rdx
    r14 = t103;

    // 0x1405c1f34: mov rsi, r12
    rsi = v11561;

    // 0x1405c1f37: and rsi, rdx
    rsi = t104;

    // 0x1405c1f3a: mov rdi, rcx
    rdi = v11570;

    // 0x1405c1f3d: and rdi, rdx
    rdi = t105;

    // 0x1405c1f40: mov r8, r12
    r8 = v11561;

    // 0x1405c1f43: shr r8, 0x26
    r8 = t106;

    // 0x1405c1f47: mov r9, r15
    r9 = v11188;

    // 0x1405c1f51: or ebx, r8d
    rbx = t107;

    // 0x1405c1f57: adc r9d, r8d
    r9 = t108;

    // 0x1405c1f5a: and rdx, r14
    rdx = t109;

    // 0x1405c1f60: sbb r9d, ebx
    r9 = t110;

    // 0x1405c1f63: shl r9, 0x26
    r9 = t111;

    // 0x1405c1f67: or r9, rdx
    r9 = t112;

    // 0x1405c1f6a: mov r10, qword ptr [rbp - 0x30]
    r10 = v8179;

    // 0x1405c1f6e: mov rdx, r10
    rdx = v11685;

    // 0x1405c1f71: sub rdx, r9
    rdx = t113;

    // 0x1405c1f78: add rdx, r9
    rdx = v11678;

    // 0x1405c1f85: mov rsi, r15
    rsi = v11188;

    // 0x1405c1f8b: and rcx, rax
    rcx = t114;

    // 0x1405c1f8e: mov rdi, r12
    rdi = v11561;

    // 0x1405c1f91: shr rdi, 0x25
    rdi = t115;

    // 0x1405c1f95: mov r8, r15
    r8 = v11188;

    // 0x1405c1f9f: or ebx, edi
    rbx = t116;

    // 0x1405c1fa4: adc r8d, edi
    r8 = t117;

    // 0x1405c1fa7: and r14, rax
    r14 = t118;

    // 0x1405c1fad: sbb r8d, ebx
    r8 = t119;

    // 0x1405c1fb0: shl r8, 0x25
    r8 = t120;

    // 0x1405c1fb4: sub r14, rdx
    r14 = t121;

    // 0x1405c1fb7: add r14, r8
    r14 = t122;

    // 0x1405c1fba: imul r14, r13
    r14 = v11811;

    // 0x1405c1fbe: add r14, rdx
    r14 = t123;

    // 0x1405c1fc1: mov rdi, r14
    rdi = v11823;

    // 0x1405c1fd2: imul rsi, r10
    rsi = t124;

    // 0x1405c1fd6: mov r13, r15
    r13 = v11188;

    // 0x1405c1fdc: or edx, r12d
    rdx = t125;

    // 0x1405c1fdf: lea ecx, [r15 + r12]
    rcx = t126;

    // 0x1405c1fe3: mov r14, r12
    r14 = v11561;

    // 0x1405c1fe6: mov eax, ecx
    rax = t126;

    // 0x1405c1fea: sub rsi, rdi
    rsi = t127;

    // 0x1405c2007: and eax, edx
    rax = t128;

    // 0x1405c2010: mov rdx, r12
    rdx = v11561;

    // 0x1405c2013: shr rdx, 0x15
    rdx = t129;

    // 0x1405c2017: mov r12, r15
    r12 = v11188;

    // 0x1405c2024: lea r8d, [r12 + rdx]
    r8 = t130;

    // 0x1405c2028: or r12d, edx
    r12 = t131;

    // 0x1405c202f: seta bl
    rbx = t132;

    // 0x1405c2037: seta r15b
    r15 = t133;

    // 0x1405c203b: add r8d, ebx
    r8 = t134;

    // 0x1405c203e: mov edi, ebx
    rdi = t135;

    // 0x1405c2040: mov esi, r8d
    rsi = t134;

    // 0x1405c2043: sub r8d, r12d
    r8 = t136;

    // 0x1405c2046: sub r8d, r15d
    r8 = t137;

    // 0x1405c2049: mov ebx, r8d
    rbx = t137;

    // 0x1405c204c: shl r8, 0x15
    r8 = t138;

    // 0x1405c2050: or rcx, r8
    rcx = v12045;

    // 0x1405c2058: and esi, eax
    rsi = t139;

    // 0x1405c205a: and ebx, eax
    rbx = t140;

    // 0x1405c2062: mov r9, r14
    r9 = v11865;

    // 0x1405c2065: shr r9, 0x2a
    r9 = t141;

    // 0x1405c2070: mov r8, r13
    r8 = v11850;

    // 0x1405c2080: lea eax, [r8 + r9]
    rax = t142;

    // 0x1405c2084: or r8d, r9d
    r8 = t143;

    // 0x1405c208d: seta r11b
    r11 = t144;

    // 0x1405c2091: mov r10d, edi
    r10 = t135;

    // 0x1405c2097: add edx, edi
    rdx = t145;

    // 0x1405c20a1: sete dil
    rdi = t146;

    // 0x1405c20a5: mov edx, edi
    rdx = t147;

    // 0x1405c20a7: and edx, r10d
    rdx = t148;

    // 0x1405c20aa: or edx, r11d
    rdx = t149;

    // 0x1405c20b2: seta r10b
    r10 = t150;

    // 0x1405c20ba: add r12d, r15d
    r12 = t151;

    // 0x1405c20bd: neg r12d
    r12 = t152;

    // 0x1405c20c9: sete bl
    rbx = t153;

    // 0x1405c20cc: mov r12d, ebx
    r12 = t154;

    // 0x1405c20cf: and r12d, r15d
    r12 = t155;

    // 0x1405c20d2: or r12d, r10d
    r12 = t156;

    // 0x1405c20d5: add eax, edx
    rax = t157;

    // 0x1405c20d7: mov r9d, eax
    r9 = t157;

    // 0x1405c20da: sub eax, r8d
    rax = t158;

    // 0x1405c20dd: sub eax, r12d
    rax = t159;

    // 0x1405c20e0: mov esi, eax
    rsi = t159;

    // 0x1405c20e2: shl rax, 0x2a
    rax = t160;

    // 0x1405c20f0: and rcx, r15
    rcx = t161;

    // 0x1405c20f3: or rcx, rax
    rcx = t162;

    // 0x1405c20f6: shr r14, 0x3f
    r14 = t163;

    // 0x1405c20fe: mov eax, r14d
    rax = t164;

    // 0x1405c2101: xor al, r13b
    rax = t165;

    // 0x1405c2104: or r14b, r13b
    r14 = v12336;

    // 0x1405c2107: xor r14b, al
    r14 = t166;

    // 0x1405c210f: and r9d, eax
    r9 = t167;

    // 0x1405c2112: and esi, eax
    rsi = t168;

    // 0x1405c211c: mov rax, qword ptr [rbp - 0x88]
    rax = v9221;

    // 0x1405c2123: mov r13, qword ptr [rbp - 0x108]
    r13 = v9422;

    // 0x1405c212a: mov r15, qword ptr [rbp - 0xf8]
    r15 = v9664;

    // 0x1405c2135: and dil, byte ptr [rbp - 0x70]
    rdi = t169;

    // 0x1405c2139: or r11b, dil
    r11 = t170;

    // 0x1405c213c: add edx, dword ptr [rbp - 0x90]
    rdx = t171;

    // 0x1405c2148: sete dl
    rdx = t172;

    // 0x1405c214b: and dl, r11b
    rdx = t173;

    // 0x1405c214e: or dl, byte ptr [rbp - 0x28]
    rdx = t174;

    // 0x1405c2151: xor dl, r14b
    rdx = t175;

    // 0x1405c2157: seta al
    rax = t176;

    // 0x1405c215a: and bl, byte ptr [rbp - 0x78]
    rbx = t177;

    // 0x1405c215d: or r10b, bl
    r10 = t178;

    // 0x1405c2160: add r12d, r8d
    r12 = t179;

    // 0x1405c2163: neg r12d
    r12 = t180;

    // 0x1405c216d: sete bl
    rbx = t181;

    // 0x1405c2170: and bl, r10b
    rbx = t182;

    // 0x1405c2173: or bl, al
    rbx = t183;

    // 0x1405c2175: xor bl, dl
    rbx = t184;

    // 0x1405c2177: movzx eax, bl
    rax = t185;

    // 0x1405c217a: shl rax, 0x3f
    rax = t186;

    // 0x1405c217e: btr rcx, 0x3f
    rcx = t187;

    // 0x1405c2183: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11823;

    // 0x1405c2187: sub rcx, rsi
    rcx = t188;

    // 0x1405c218a: add rcx, rax
    rcx = t189;

    // 0x1405c218d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11896;

    // 0x1405c2194: lea rax, [rsi + rdx]
    rax = v12560;

    // 0x1405c2198: sub rcx, rdx
    rcx = v12570;

    // 0x1405c219b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11877;

    // 0x1405c219f: sub rsi, rdx
    rsi = v12590;

    // 0x1405c21a2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10876;

    // 0x1405c21a6: imul rcx, rdx
    rcx = v12582;

    // 0x1405c21aa: add rax, rcx
    rax = t190;

    // 0x1405c21ad: sub rsi, rcx
    rsi = t191;

    // 0x1405c21b0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11026;

    // 0x1405c21b8: add rsi, rax
    rsi = v12606;

    // 0x1405c21bf: mov rax, rcx
    rax = v12622;

    // 0x1405c21c2: mov rdi, rcx
    rdi = v12622;

    // 0x1405c21c5: or rax, rdx
    rax = v12600;

    // 0x1405c21d2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8205;

    // 0x1405c21d9: imul rdx, rcx
    rdx = t192;

    // 0x1405c21dd: imul rdx, rax
    rdx = v12662;

    // 0x1405c21e1: add rdx, rcx
    rdx = t193;

    // 0x1405c21eb: mov r10, qword ptr [rbp - 0x60]
    r10 = v7889;

    // 0x1405c21ef: mov rax, r10
    rax = v12689;

    // 0x1405c21f2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8270;

    // 0x1405c21fc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10126;

    // 0x1405c2200: or rsi, qword ptr [rbp - 0x58]
    rsi = v10049;

    // 0x1405c2204: imul rsi, rax
    rsi = v12695;

    // 0x1405c220b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10601;

    // 0x1405c220f: mov rax, qword ptr [rbp - 0x10]
    rax = v11491;

    // 0x1405c2226: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8192;

    // 0x1405c2235: add r8, rdx
    r8 = v12755;

    // 0x1405c2238: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10090;

    // 0x1405c223c: sub rcx, rsi
    rcx = v12773;

    // 0x1405c223f: imul rcx, qword ptr [rbp - 0x38]
    rcx = v12775;

    // 0x1405c2256: sub rax, rsi
    rax = v12800;

    // 0x1405c225c: mov r11, rax
    r11 = v12812;

    // 0x1405c2267: lea rdi, [rsi + rcx]
    rdi = v12783;

    // 0x1405c226b: add rdi, r11
    rdi = v12837;

    // 0x1405c2280: mov r14, r10
    r14 = v12689;

    // 0x1405c228a: mov r11, rdx
    r11 = v12755;

    // 0x1405c22b0: or r13, r11
    r13 = v12940;

    // 0x1405c22b6: mov r15, rdx
    r15 = v12755;

    // 0x1405c22c3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7889;

    // 0x1405c2306: or r13, r15
    r13 = v13069;

    // 0x1405c2309: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7889;

    // 0x1405c231a: mov r12, qword ptr [rbp - 0x118]
    r12 = v7850;

    // 0x1405c2321: mov r11, qword ptr [rbp - 0xe8]
    r11 = v11152;

    // 0x1405c232c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11408;

    // 0x1405c2335: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11540;

    // 0x1405c2341: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12628;

    // 0x1405c2355: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12670;

    // 0x1405c2364: seta cl
    rcx = t194;

    // 0x1405c237e: btr r13, 0x3f
    r13 = v13076;

    // 0x1405c2383: sub r13, rsi
    r13 = v13239;

    // 0x1405c238d: add r13, rcx
    r13 = v13251;

    // 0x1405c2394: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12822;

    // 0x1405c2398: sub r13, rcx
    r13 = v13266;

    // 0x1405c239b: sub rax, rcx
    rax = v12812;

    // 0x1405c239e: mov r10, qword ptr [rbp - 0x18]
    r10 = v10876;

    // 0x1405c23a2: imul r13, r10
    r13 = v13276;

    // 0x1405c23a6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12839;

    // 0x1405c23b3: mov rbx, qword ptr [rbp - 0x50]
    rbx = v11026;

    // 0x1405c23bb: add rax, rcx
    rax = v13300;

    // 0x1405c23d0: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8218;

    // 0x1405c23e0: add rax, rcx
    rax = v13343;

    // 0x1405c23eb: mov rax, qword ptr [rbp - 0x128]
    rax = v8257;

    // 0x1405c23f2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10120;

    // 0x1405c23f9: sub rax, rcx
    rax = v13372;

    // 0x1405c2404: add rax, rcx
    rax = v13374;

    // 0x1405c2419: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10197;

    // 0x1405c2423: mov r8, qword ptr [rbp - 0x20]
    r8 = v10601;

    // 0x1405c242b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11044;

    // 0x1405c2435: sub rcx, rax
    rcx = v13427;

    // 0x1405c2438: mov rsi, rcx
    rsi = v13435;

    // 0x1405c244f: add rdx, rax
    rdx = v13455;

    // 0x1405c2463: add rax, rcx
    rax = v13473;

    // 0x1405c2478: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10049;

    // 0x1405c247c: imul rax, rcx
    rax = v13504;

    // 0x1405c2491: imul r9, rcx
    r9 = v13514;

    // 0x1405c24a7: sub r9, rcx
    r9 = v13522;

    // 0x1405c24b7: imul rdx, qword ptr [rbp - 0x38]
    rdx = v13550;

    // 0x1405c24d1: sub r9, rdi
    r9 = v13562;

    // 0x1405c24e1: imul r8, r10
    r8 = v13588;

    // 0x1405c24f6: add rax, rcx
    rax = v13620;

    // 0x1405c24fc: add rax, rdi
    rax = v13636;

    // 0x1405c2502: add rax, r9
    rax = v13652;

    // 0x1405c2505: add rax, r11
    rax = t195;

    // 0x1405c2512: add rcx, rax
    rcx = t196;

    // 0x1405c251c: pop rbp
    rbp = v7860;

    // 0x1404910da: mov rsp, r12
    rsp = v13114;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13129;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13142;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6826;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7310;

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
    r9 = v13155;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12765;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13179;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13322;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13353;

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
    rdi = v7616;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13388;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13718;

    // 0x14014ff7b: mov rax, rcx
    rax = v13712;

    // 0x14014ff88: mov r10, rsi
    r10 = v13846;

    // 0x14014ff8b: imul r10, r8
    r10 = t197;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13854;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t198;

    // 0x14014ff96: mov rcx, r10
    rcx = v13854;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t199;

    // 0x14014ff9d: shr rbx, cl
    rbx = t200;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13768;

    // 0x14014ffa3: xor rbx, r10
    rbx = t201;

    // 0x14014ffa6: imul rbx, r8
    rbx = t202;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t203;

    // 0x14014ffb1: or rax, r9
    rax = v13742;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t204;

    // 0x14014ffc9: neg rcx
    rcx = t205;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t206;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t207;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t208;

    // 0x14014fff8: imul rdx, rbx
    rdx = t209;

    // 0x140150003: sub r9, rdx
    r9 = t210;

    // 0x140150006: mov rdx, rax
    rdx = v13910;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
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
    *(uint8_t*)0x7fff001fee77 = t218;
    *(uint8_t*)0x7fff001fee76 = t219;
    *(uint8_t*)0x7fff001fee75 = t220;
    *(uint8_t*)0x7fff001fee74 = t221;
    *(uint8_t*)0x7fff001fee73 = t222;
    *(uint8_t*)0x7fff001fee72 = t223;
    *(uint8_t*)0x7fff001fee71 = t224;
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
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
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
    *(uint8_t*)0x7fff001feecf = t232;
    *(uint8_t*)0x7fff001feece = t233;
    *(uint8_t*)0x7fff001feecd = t234;
    *(uint8_t*)0x7fff001feecc = t235;
    *(uint8_t*)0x7fff001feecb = t236;
    *(uint8_t*)0x7fff001feeca = t237;
    *(uint8_t*)0x7fff001feec9 = t238;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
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
    *(uint8_t*)0x7fff001fef2f = t246;
    *(uint8_t*)0x7fff001fef2e = t247;
    *(uint8_t*)0x7fff001fef2d = t248;
    *(uint8_t*)0x7fff001fef2c = t249;
    *(uint8_t*)0x7fff001fef2b = t250;
    *(uint8_t*)0x7fff001fef2a = t251;
    *(uint8_t*)0x7fff001fef29 = t252;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t253;
    *(uint8_t*)0x7fff001fef3e = t254;
    *(uint8_t*)0x7fff001fef3d = t255;
    *(uint8_t*)0x7fff001fef3c = t256;
    *(uint8_t*)0x7fff001fef3b = t257;
    *(uint8_t*)0x7fff001fef3a = t258;
    *(uint8_t*)0x7fff001fef39 = t259;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t260;
    *(uint8_t*)0x7fff001fef46 = t261;
    *(uint8_t*)0x7fff001fef45 = t262;
    *(uint8_t*)0x7fff001fef44 = t263;
    *(uint8_t*)0x7fff001fef43 = t264;
    *(uint8_t*)0x7fff001fef42 = t265;
    *(uint8_t*)0x7fff001fef41 = t266;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t267;
    *(uint8_t*)0x7fff001fef66 = t268;
    *(uint8_t*)0x7fff001fef65 = t269;
    *(uint8_t*)0x7fff001fef64 = t270;
    *(uint8_t*)0x7fff001fef63 = t271;
    *(uint8_t*)0x7fff001fef62 = t272;
    *(uint8_t*)0x7fff001fef61 = t273;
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
    *(uint8_t*)0x7fff001fef97 = t274;
    *(uint8_t*)0x7fff001fef96 = t275;
    *(uint8_t*)0x7fff001fef95 = t276;
    *(uint8_t*)0x7fff001fef94 = t277;
    *(uint8_t*)0x7fff001fef93 = t278;
    *(uint8_t*)0x7fff001fef92 = t279;
    *(uint8_t*)0x7fff001fef91 = t280;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t281;
    *(uint8_t*)0x7fff001fef9e = t282;
    *(uint8_t*)0x7fff001fef9d = t283;
    *(uint8_t*)0x7fff001fef9c = t284;
    *(uint8_t*)0x7fff001fef9b = t285;
    *(uint8_t*)0x7fff001fef9a = t286;
    *(uint8_t*)0x7fff001fef99 = t287;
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
    *(uint8_t*)0x7fff001fefb7 = t288;
    *(uint8_t*)0x7fff001fefb6 = t289;
    *(uint8_t*)0x7fff001fefb5 = t290;
    *(uint8_t*)0x7fff001fefb4 = t291;
    *(uint8_t*)0x7fff001fefb3 = t292;
    *(uint8_t*)0x7fff001fefb2 = t293;
    *(uint8_t*)0x7fff001fefb1 = t294;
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

    // 0x14040ba1f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427a5b36: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427a5b47: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409b0d1c: push rbp
    *(uint8_t*)0x7fff001fee37 = t267;
    *(uint8_t*)0x7fff001fee36 = t268;
    *(uint8_t*)0x7fff001fee35 = t269;
    *(uint8_t*)0x7fff001fee34 = t270;
    *(uint8_t*)0x7fff001fee33 = t271;
    *(uint8_t*)0x7fff001fee32 = t272;
    *(uint8_t*)0x7fff001fee31 = t273;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409b0d34: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x1409b0d4e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2811;

    // 0x1409b0d5c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1409b0d6a: cmp rsi, 0x3e
    *(bytes<0>*)<sym> = 0x400;

    // 0x1409b0d73: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2848;

    // 0x1409b0dee: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v2899;

    // 0x1409b0e2b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x1409b0e84: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b0e91: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3218;

    // 0x1409b0eab: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xed3190f4623ce93;

    // 0x1409b0ebf: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xed3190f4623ce94;

    // 0x1409b0ee6: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3236;

    // 0x1409b0f0f: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3344;

    // 0x1409b0f41: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t295;
    *(uint8_t*)0x7fff001fedae = t296;
    *(uint8_t*)0x7fff001fedad = t297;
    *(uint8_t*)0x7fff001fedac = t298;
    *(uint8_t*)0x7fff001fedab = t299;
    *(uint8_t*)0x7fff001fedaa = t300;
    *(uint8_t*)0x7fff001feda9 = t301;
    *(uint64_t*)0x7fff001feda8 = v3397;

    // 0x1409b0f50: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t302;
    *(uint8_t*)0x7fff001fed0e = t303;
    *(uint8_t*)0x7fff001fed0d = t304;
    *(uint8_t*)0x7fff001fed0c = t305;
    *(uint8_t*)0x7fff001fed0b = t306;
    *(uint8_t*)0x7fff001fed0a = t307;
    *(uint8_t*)0x7fff001fed09 = t308;
    *(uint64_t*)0x7fff001fed08 = v3416;

    // 0x1409b0f5f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t309;
    *(uint8_t*)0x7fff001fecee = t310;
    *(uint8_t*)0x7fff001feced = t311;
    *(uint8_t*)0x7fff001fecec = t312;
    *(uint8_t*)0x7fff001feceb = t313;
    *(uint8_t*)0x7fff001fecea = t314;
    *(uint8_t*)0x7fff001fece9 = t315;
    *(uint64_t*)0x7fff001fece8 = v3434;

    // 0x1409b0f66: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v3273;

    // 0x1409b0f75: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3468;

    // 0x1409b0f8a: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x8;

    // 0x1409b0f98: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3512;

    // 0x1409b0fa4: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t316;
    *(uint8_t*)0x7fff001fedc6 = t317;
    *(uint8_t*)0x7fff001fedc5 = t318;
    *(uint8_t*)0x7fff001fedc4 = t319;
    *(uint8_t*)0x7fff001fedc3 = t320;
    *(uint8_t*)0x7fff001fedc2 = t321;
    *(uint8_t*)0x7fff001fedc1 = t322;
    *(uint64_t*)0x7fff001fedc0 = v3525;

    // 0x1409b0fad: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t323;
    *(uint8_t*)0x7fff001fedbe = t324;
    *(uint8_t*)0x7fff001fedbd = t325;
    *(uint8_t*)0x7fff001fedbc = t326;
    *(uint8_t*)0x7fff001fedbb = t327;
    *(uint8_t*)0x7fff001fedba = t328;
    *(uint8_t*)0x7fff001fedb9 = t329;
    *(uint64_t*)0x7fff001fedb8 = v3538;

    // 0x1409b0fb9: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3551;

    // 0x1409b0fc8: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t330;
    *(uint8_t*)0x7fff001fedb6 = t331;
    *(uint8_t*)0x7fff001fedb5 = t332;
    *(uint8_t*)0x7fff001fedb4 = t333;
    *(uint8_t*)0x7fff001fedb3 = t334;
    *(uint8_t*)0x7fff001fedb2 = t335;
    *(uint8_t*)0x7fff001fedb1 = t336;
    *(uint64_t*)0x7fff001fedb0 = v3564;

    // 0x1409b0fd4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t337;
    *(uint8_t*)0x7fff001fed86 = t338;
    *(uint8_t*)0x7fff001fed85 = t339;
    *(uint8_t*)0x7fff001fed84 = t340;
    *(uint8_t*)0x7fff001fed83 = t341;
    *(uint8_t*)0x7fff001fed82 = t342;
    *(uint8_t*)0x7fff001fed81 = t343;
    *(uint64_t*)0x7fff001fed80 = v3577;

    // 0x1409b0fe3: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t344;
    *(uint8_t*)0x7fff001fecfe = t345;
    *(uint8_t*)0x7fff001fecfd = t346;
    *(uint8_t*)0x7fff001fecfc = t347;
    *(uint8_t*)0x7fff001fecfb = t348;
    *(uint8_t*)0x7fff001fecfa = t349;
    *(uint8_t*)0x7fff001fecf9 = t350;
    *(uint64_t*)0x7fff001fecf8 = v3590;

    // 0x1409b0ff2: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t351;
    *(uint8_t*)0x7fff001fecf6 = t352;
    *(uint8_t*)0x7fff001fecf5 = t353;
    *(uint8_t*)0x7fff001fecf4 = t354;
    *(uint8_t*)0x7fff001fecf3 = t355;
    *(uint8_t*)0x7fff001fecf2 = t356;
    *(uint8_t*)0x7fff001fecf1 = t357;
    *(uint64_t*)0x7fff001fecf0 = v3603;

    // 0x1409b109e: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3625;

    // 0x1409b10b7: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3845;

    // 0x1409b10d6: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1409b1101: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3936;

    // 0x1409b11b8: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4162;

    // 0x1409b11ff: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4242;

    // 0x1409b1211: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4264;

    // 0x1409b1218: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4282;

    // 0x1409b122a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4309;

    // 0x1409b1282: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v4396;

    // 0x1409b1289: cmp rcx, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x10;

    // 0x1409b12a2: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4436;

    // 0x1409b12ad: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v4471;

    // 0x1409b132a: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4626;

    // 0x1409b134f: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v4664;

    // 0x1409b1396: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v4751;

    // 0x1409b13a2: cmp qword ptr [rbp - 0x48], 0
    *(bytes<0>*)<sym> = v3936;

    // 0x1409b13d6: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4827;

    // 0x1409b13f8: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3616;

    // 0x1409b14b5: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5108;

    // 0x1409b14f9: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5188;

    // 0x1409b150e: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5210;

    // 0x1409b1662: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5594;

    // 0x1409b169a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5665;

    // 0x1409b176c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5908;

    // 0x1409b179c: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v5824;

    // 0x1409b17d5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x86c24a67d232f213;

    // 0x1409b1809: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6064;

    // 0x1409b18b3: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v6260;

    // 0x1409b193d: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6216;

    // 0x1409b1948: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v6455;

    // 0x1409b195a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t358;
    *(uint8_t*)0x7fff001fedc6 = t359;
    *(uint8_t*)0x7fff001fedc5 = t360;
    *(uint8_t*)0x7fff001fedc4 = t361;
    *(uint8_t*)0x7fff001fedc3 = t362;
    *(uint8_t*)0x7fff001fedc2 = t363;
    *(uint8_t*)0x7fff001fedc1 = t364;
    *(uint64_t*)0x7fff001fedc0 = v6486;

    // 0x1409b19a2: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t365;
    *(uint8_t*)0x7fff001fedbe = t366;
    *(uint8_t*)0x7fff001fedbd = t367;
    *(uint8_t*)0x7fff001fedbc = t368;
    *(uint8_t*)0x7fff001fedbb = t369;
    *(uint8_t*)0x7fff001fedba = t370;
    *(uint8_t*)0x7fff001fedb9 = t371;
    *(uint64_t*)0x7fff001fedb8 = v6587;

    // 0x1409b19c9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6650;

    // 0x1409b19f3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t372;
    *(uint8_t*)0x7fff001fedb6 = t373;
    *(uint8_t*)0x7fff001fedb5 = t374;
    *(uint8_t*)0x7fff001fedb4 = t375;
    *(uint8_t*)0x7fff001fedb3 = t376;
    *(uint8_t*)0x7fff001fedb2 = t377;
    *(uint8_t*)0x7fff001fedb1 = t378;
    *(uint64_t*)0x7fff001fedb0 = v6691;

    // 0x1409b1a75: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6857;

    // 0x1409b1a7c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t379;
    *(uint8_t*)0x7fff001fedae = t380;
    *(uint8_t*)0x7fff001fedad = t381;
    *(uint8_t*)0x7fff001fedac = t382;
    *(uint8_t*)0x7fff001fedab = t383;
    *(uint8_t*)0x7fff001fedaa = t384;
    *(uint8_t*)0x7fff001feda9 = t385;
    *(uint64_t*)0x7fff001feda8 = v6876;

    // 0x1409b1a8a: mov r14d, eax
    *(bytes<0>*)<sym> = t386;

    // 0x1409b1a99: cmp rcx, rsi
    *(bytes<0>*)<sym> = v6817;

    // 0x1409b1aa0: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1409b1abd: mov qword ptr [rsi + rax], rdx
    *(uint64_t*)0x7fff001fed60 = v6957;

    // 0x1409b1bbc: mov qword ptr [r8], r9
    *(uint64_t*)0x7fff001fee40 = v7260;

    // 0x1409b1bc3: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v7273;

    // 0x1409b1bcb: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
    *(uint64_t*)0x7fff001fee70 = v7286;

    // 0x1409b1bcf: mov qword ptr [r8 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6826;

    // 0x1409b1bda: mov qword ptr [r8 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t401;
    *(uint8_t*)0x7fff001fee96 = t402;
    *(uint8_t*)0x7fff001fee95 = t403;
    *(uint8_t*)0x7fff001fee94 = t404;
    *(uint8_t*)0x7fff001fee93 = t405;
    *(uint8_t*)0x7fff001fee92 = t406;
    *(uint8_t*)0x7fff001fee91 = t407;
    *(uint64_t*)0x7fff001fee90 = v7310;

    // 0x1409b1be2: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t408;
    *(uint8_t*)0x7fff001fef2e = t409;
    *(uint8_t*)0x7fff001fef2d = t410;
    *(uint8_t*)0x7fff001fef2c = t411;
    *(uint8_t*)0x7fff001fef2b = t412;
    *(uint8_t*)0x7fff001fef2a = t413;
    *(uint8_t*)0x7fff001fef29 = t414;
    *(uint64_t*)0x7fff001fef28 = v7323;

    // 0x1409b1be9: mov qword ptr [r8 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v6776;

    // 0x1409b1bfe: mov ecx, edx
    *(bytes<0>*)<sym> = t415;

    // 0x1409b1c00: shr ecx, 3
    *(bytes<0>*)<sym> = t416;

    // 0x1409b1c09: cmp al, r14b
    *(bytes<0>*)<sym> = t417;

    // 0x1409b1c0f: mov edi, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x1409b1c1a: mov eax, edx
    *(bytes<0>*)<sym> = t415;

    // 0x1409b1c1f: cmp dil, sil
    *(bytes<0>*)<sym> = t419;

    // 0x1409b1c35: movzx ecx, cl
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x1409b1c77: mov qword ptr [r8 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v7546;

    // 0x1409b1c93: mov qword ptr [r8 + 0x100], rax
    *(uint64_t*)0x7fff001fef40 = v7581;

    // 0x1409b1cb2: mov qword ptr [r8 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
    *(uint64_t*)0x7fff001fef98 = v7616;

    // 0x1409b1ccb: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
    *(uint64_t*)0x7fff001fefb0 = v7649;

    // 0x1409b1d16: mov qword ptr [r8 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7726;

    // 0x1409b1d3e: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7769;

    // 0x1405c12fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t443;
    *(uint8_t*)0x7fff001fee36 = t444;
    *(uint8_t*)0x7fff001fee35 = t445;
    *(uint8_t*)0x7fff001fee34 = t446;
    *(uint8_t*)0x7fff001fee33 = t447;
    *(uint8_t*)0x7fff001fee32 = t448;
    *(uint8_t*)0x7fff001fee31 = t449;
    *(uint64_t*)0x7fff001fee30 = v7860;

    // 0x1405c1315: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7889;

    // 0x1405c133f: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7924;

    // 0x1405c1365: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x4ad734d78eb76299;

    // 0x1405c137b: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x4ad734d78eb7629a;

    // 0x1405c1385: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7990;

    // 0x1405c1395: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x77bd360b838a8a76;

    // 0x1405c139c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8022;

    // 0x1405c13aa: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x77bd360b838a8a75;

    // 0x1405c13dd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xd1;
    *(uint8_t*)0x7fff001fed66 = 0x4c;
    *(uint8_t*)0x7fff001fed65 = 0x4a;
    *(uint8_t*)0x7fff001fed64 = 0xc0;
    *(uint8_t*)0x7fff001fed63 = 0x9a;
    *(uint8_t*)0x7fff001fed62 = 0xe5;
    *(uint8_t*)0x7fff001fed61 = 0x87;
    *(uint64_t*)0x7fff001fed60 = v8114;

    // 0x1405c13e9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t450;
    *(uint8_t*)0x7fff001fedb6 = t451;
    *(uint8_t*)0x7fff001fedb5 = t452;
    *(uint8_t*)0x7fff001fedb4 = t453;
    *(uint8_t*)0x7fff001fedb3 = t454;
    *(uint8_t*)0x7fff001fedb2 = t455;
    *(uint8_t*)0x7fff001fedb1 = t456;
    *(uint64_t*)0x7fff001fedb0 = v8127;

    // 0x1405c13f2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t457;
    *(uint8_t*)0x7fff001fed7e = t458;
    *(uint8_t*)0x7fff001fed7d = t459;
    *(uint8_t*)0x7fff001fed7c = t460;
    *(uint8_t*)0x7fff001fed7b = t461;
    *(uint8_t*)0x7fff001fed7a = t462;
    *(uint8_t*)0x7fff001fed79 = t463;
    *(uint64_t*)0x7fff001fed78 = v8140;

    // 0x1405c13fe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t464;
    *(uint8_t*)0x7fff001fee0e = t465;
    *(uint8_t*)0x7fff001fee0d = t466;
    *(uint8_t*)0x7fff001fee0c = t467;
    *(uint8_t*)0x7fff001fee0b = t468;
    *(uint8_t*)0x7fff001fee0a = t469;
    *(uint8_t*)0x7fff001fee09 = t470;
    *(uint64_t*)0x7fff001fee08 = v8153;

    // 0x1405c140a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v8166;

    // 0x1405c1419: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t471;
    *(uint8_t*)0x7fff001fee06 = t472;
    *(uint8_t*)0x7fff001fee05 = t473;
    *(uint8_t*)0x7fff001fee04 = t474;
    *(uint8_t*)0x7fff001fee03 = t475;
    *(uint8_t*)0x7fff001fee02 = t476;
    *(uint8_t*)0x7fff001fee01 = t477;
    *(uint64_t*)0x7fff001fee00 = v8179;

    // 0x1405c1425: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8192;

    // 0x1405c1434: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t478;
    *(uint8_t*)0x7fff001fed8e = t479;
    *(uint8_t*)0x7fff001fed8d = t480;
    *(uint8_t*)0x7fff001fed8c = t481;
    *(uint8_t*)0x7fff001fed8b = t482;
    *(uint8_t*)0x7fff001fed8a = t483;
    *(uint8_t*)0x7fff001fed89 = t484;
    *(uint64_t*)0x7fff001fed88 = v8205;

    // 0x1405c1443: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8218;

    // 0x1405c1452: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t485;
    *(uint8_t*)0x7fff001feda6 = t486;
    *(uint8_t*)0x7fff001feda5 = t487;
    *(uint8_t*)0x7fff001feda4 = t488;
    *(uint8_t*)0x7fff001feda3 = t489;
    *(uint8_t*)0x7fff001feda2 = t490;
    *(uint8_t*)0x7fff001feda1 = t491;
    *(uint64_t*)0x7fff001feda0 = v8231;

    // 0x1405c1461: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t492;
    *(uint8_t*)0x7fff001fedf6 = t493;
    *(uint8_t*)0x7fff001fedf5 = t494;
    *(uint8_t*)0x7fff001fedf4 = t495;
    *(uint8_t*)0x7fff001fedf3 = t496;
    *(uint8_t*)0x7fff001fedf2 = t497;
    *(uint8_t*)0x7fff001fedf1 = t498;
    *(uint64_t*)0x7fff001fedf0 = v8244;

    // 0x1405c146d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t499;
    *(uint8_t*)0x7fff001fed0e = t500;
    *(uint8_t*)0x7fff001fed0d = t501;
    *(uint8_t*)0x7fff001fed0c = t502;
    *(uint8_t*)0x7fff001fed0b = t503;
    *(uint8_t*)0x7fff001fed0a = t504;
    *(uint8_t*)0x7fff001fed09 = t505;
    *(uint64_t*)0x7fff001fed08 = v8257;

    // 0x1405c147c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8270;

    // 0x1405c14d8: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v7850;

    // 0x1405c1594: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd4c49d5ae995bccf;

    // 0x1405c15d3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbd1b4b31647bcb7d;

    // 0x1405c15e6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbd1b4b31647bcb7e;

    // 0x1405c1686: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8846;

    // 0x1405c169a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8875;

    // 0x1405c16d8: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8689;

    // 0x1405c16f7: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v8799;

    // 0x1405c171c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9043;

    // 0x1405c17a8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x32;
    *(uint8_t*)0x7fff001fedae = 0x53;
    *(uint8_t*)0x7fff001fedad = 0xb9;
    *(uint8_t*)0x7fff001fedac = 0xc4;
    *(uint8_t*)0x7fff001fedab = 0xf2;
    *(uint8_t*)0x7fff001fedaa = 0x1b;
    *(uint8_t*)0x7fff001feda9 = 0x4c;
    *(uint64_t*)0x7fff001feda8 = v9221;

    // 0x1405c17fd: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xf4;
    *(uint8_t*)0x7fff001fed5e = 0xf7;
    *(uint8_t*)0x7fff001fed5d = 0x9e;
    *(uint8_t*)0x7fff001fed5c = 0x40;
    *(uint8_t*)0x7fff001fed5b = 0x9;
    *(uint8_t*)0x7fff001fed5a = 0x32;
    *(uint8_t*)0x7fff001fed59 = 0xd2;
    *(uint64_t*)0x7fff001fed58 = v7902;

    // 0x1405c1865: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v9422;

    // 0x1405c1937: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0xcd;
    *(uint8_t*)0x7fff001fed3e = 0xac;
    *(uint8_t*)0x7fff001fed3d = 0xc6;
    *(uint8_t*)0x7fff001fed3c = 0x3a;
    *(uint8_t*)0x7fff001fed3b = 0xe;
    *(uint8_t*)0x7fff001fed3a = 0x4;
    *(uint8_t*)0x7fff001fed39 = 0xa3;
    *(uint64_t*)0x7fff001fed38 = v9664;

    // 0x1405c1983: cmp r15, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x1405c1989: and edx, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x1405c1a84: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10049;

    // 0x1405c1aaa: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10090;

    // 0x1405c1ab6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10105;

    // 0x1405c1ad3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10126;

    // 0x1405c1b06: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xdf;
    *(uint8_t*)0x7fff001fed26 = 0xd1;
    *(uint8_t*)0x7fff001fed25 = 0x43;
    *(uint8_t*)0x7fff001fed24 = 0xf1;
    *(uint8_t*)0x7fff001fed23 = 0x31;
    *(uint8_t*)0x7fff001fed22 = 0x16;
    *(uint8_t*)0x7fff001fed21 = 0x6b;
    *(uint64_t*)0x7fff001fed20 = v10197;

    // 0x1405c1b8e: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10120;

    // 0x1405c1bbd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x78;
    *(uint8_t*)0x7fff001fedbe = 0x62;
    *(uint8_t*)0x7fff001fedbd = 0x9e;
    *(uint8_t*)0x7fff001fedbc = 0x67;
    *(uint64_t*)0x7fff001fedb8 = v10407;

    // 0x1405c1bdb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x4;
    *(uint8_t*)0x7fff001fedc6 = 0x76;
    *(uint8_t*)0x7fff001fedc5 = 0xd5;
    *(uint8_t*)0x7fff001fedc4 = 0x30;
    *(uint64_t*)0x7fff001fedc0 = v10447;

    // 0x1405c1c1b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v10527;

    // 0x1405c1c40: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10579;

    // 0x1405c1c4a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10601;

    // 0x1405c1d48: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10876;

    // 0x1405c1d95: cmp r12, rax
    *(bytes<0>*)<sym> = 0x206af857d7de0641;

    // 0x1405c1dcd: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x46;
    *(uint8_t*)0x7fff001fed46 = 0x7a;
    *(uint8_t*)0x7fff001fed45 = 0x17;
    *(uint8_t*)0x7fff001fed44 = 0xe;
    *(uint8_t*)0x7fff001fed43 = 0xf4;
    *(uint8_t*)0x7fff001fed42 = 0x72;
    *(uint8_t*)0x7fff001fed41 = 0x57;
    *(uint64_t*)0x7fff001fed40 = v11044;

    // 0x1405c1e14: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t508;
    *(uint8_t*)0x7fff001fed4e = t509;
    *(uint8_t*)0x7fff001fed4d = t510;
    *(uint8_t*)0x7fff001fed4c = t511;
    *(uint8_t*)0x7fff001fed4b = t512;
    *(uint8_t*)0x7fff001fed4a = t513;
    *(uint8_t*)0x7fff001fed49 = t514;
    *(uint64_t*)0x7fff001fed48 = v11152;

    // 0x1405c1ea9: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11026;

    // 0x1405c1eb4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11408;

    // 0x1405c1ef6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11491;

    // 0x1405c1efe: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11516;

    // 0x1405c1f0f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t515;
    *(uint8_t*)0x7fff001fed7e = t516;
    *(uint8_t*)0x7fff001fed7d = t517;
    *(uint8_t*)0x7fff001fed7c = t518;
    *(uint8_t*)0x7fff001fed7b = t519;
    *(uint8_t*)0x7fff001fed7a = t520;
    *(uint8_t*)0x7fff001fed79 = t521;
    *(uint64_t*)0x7fff001fed78 = v11540;

    // 0x1405c1f51: or ebx, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x1405c1f54: cmp rdi, rsi
    *(bytes<0>*)<sym> = t523;

    // 0x1405c1f57: adc r9d, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x1405c1f5d: cmp rdi, rdx
    *(bytes<0>*)<sym> = t525;

    // 0x1405c1f60: sbb r9d, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x1405c1f9f: or ebx, edi
    *(bytes<0>*)<sym> = t527;

    // 0x1405c1fa1: cmp rcx, rsi
    *(bytes<0>*)<sym> = v11720;

    // 0x1405c1fa4: adc r8d, edi
    *(bytes<0>*)<sym> = t528;

    // 0x1405c1faa: cmp rcx, r14
    *(bytes<0>*)<sym> = t529;

    // 0x1405c1fad: sbb r8d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x1405c1fc4: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t531;
    *(uint8_t*)0x7fff001fedce = t532;
    *(uint8_t*)0x7fff001fedcd = t533;
    *(uint8_t*)0x7fff001fedcc = t534;
    *(uint8_t*)0x7fff001fedcb = t535;
    *(uint8_t*)0x7fff001fedca = t536;
    *(uint8_t*)0x7fff001fedc9 = t537;
    *(uint64_t*)0x7fff001fedc8 = v11823;

    // 0x1405c1fdc: or edx, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x1405c1fdf: lea ecx, [r15 + r12]
    *(bytes<0>*)<sym> = t538;

    // 0x1405c1fed: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t539;
    *(uint8_t*)0x7fff001fee06 = t540;
    *(uint8_t*)0x7fff001fee05 = t541;
    *(uint8_t*)0x7fff001fee04 = t542;
    *(uint8_t*)0x7fff001fee03 = t543;
    *(uint8_t*)0x7fff001fee02 = t544;
    *(uint8_t*)0x7fff001fee01 = t545;
    *(uint64_t*)0x7fff001fee00 = v11877;

    // 0x1405c1ff6: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11896;

    // 0x1405c2007: and eax, edx
    *(bytes<0>*)<sym> = t546;

    // 0x1405c2024: lea r8d, [r12 + rdx]
    *(bytes<0>*)<sym> = t547;

    // 0x1405c2028: or r12d, edx
    *(bytes<0>*)<sym> = t547;

    // 0x1405c202d: cmp edi, eax
    *(bytes<0>*)<sym> = t548;

    // 0x1405c2035: cmp ecx, eax
    *(bytes<0>*)<sym> = t548;

    // 0x1405c203b: add r8d, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x1405c203e: mov edi, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x1405c2043: sub r8d, r12d
    *(bytes<0>*)<sym> = t551;

    // 0x1405c2046: sub r8d, r15d
    *(bytes<0>*)<sym> = t552;

    // 0x1405c2058: and esi, eax
    *(bytes<0>*)<sym> = t553;

    // 0x1405c205a: and ebx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x1405c2069: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t555;
    *(uint8_t*)0x7fff001feda6 = t556;
    *(uint8_t*)0x7fff001feda5 = t557;
    *(uint8_t*)0x7fff001feda4 = t558;
    *(uint8_t*)0x7fff001feda3 = t559;
    *(uint8_t*)0x7fff001feda2 = t560;
    *(uint8_t*)0x7fff001feda1 = t561;
    *(uint64_t*)0x7fff001feda0 = v12081;

    // 0x1405c207d: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1405c2080: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t562;

    // 0x1405c2084: or r8d, r9d
    *(bytes<0>*)<sym> = t562;

    // 0x1405c208a: cmp r10d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x1405c2094: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = v12020;

    // 0x1405c2097: add edx, edi
    *(bytes<0>*)<sym> = t564;

    // 0x1405c209b: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t565;

    // 0x1405c20a5: mov edx, edi
    *(bytes<0>*)<sym> = t566;

    // 0x1405c20a7: and edx, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x1405c20aa: or edx, r11d
    *(bytes<0>*)<sym> = t568;

    // 0x1405c20b0: cmp ebx, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1405c20b6: mov dword ptr [rbp - 0x78], r15d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t570;

    // 0x1405c20ba: add r12d, r15d
    *(bytes<0>*)<sym> = t571;

    // 0x1405c20bd: neg r12d
    *(bytes<0>*)<sym> = t572;

    // 0x1405c20c2: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t573;

    // 0x1405c20cc: mov r12d, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x1405c20cf: and r12d, r15d
    *(bytes<0>*)<sym> = t575;

    // 0x1405c20d2: or r12d, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x1405c20d5: add eax, edx
    *(bytes<0>*)<sym> = t577;

    // 0x1405c20da: sub eax, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x1405c20dd: sub eax, r12d
    *(bytes<0>*)<sym> = t579;

    // 0x1405c20fe: mov eax, r14d
    *(bytes<0>*)<sym> = t580;

    // 0x1405c210f: and r9d, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1405c2112: and esi, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1405c2114: cmp dword ptr [rbp - 4], r9d
    *(bytes<0>*)<sym> = t583;

    // 0x1405c2131: mov qword ptr [r15 + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12406;

    // 0x1405c213c: add edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t584;

    // 0x1405c2142: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t585;

    // 0x1405c2154: cmp esi, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x1405c2160: add r12d, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x1405c2163: neg r12d
    *(bytes<0>*)<sym> = t588;

    // 0x1405c2166: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t589;

    // 0x1405c2177: movzx eax, bl
    *(bytes<0>*)<sym> = t590;
    *(bytes<0>*)<sym> = t591;

    // 0x1405c21bb: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t592;
    *(uint8_t*)0x7fff001fee06 = t593;
    *(uint8_t*)0x7fff001fee05 = t594;
    *(uint8_t*)0x7fff001fee04 = t595;
    *(uint8_t*)0x7fff001fee03 = t596;
    *(uint8_t*)0x7fff001fee02 = t597;
    *(uint8_t*)0x7fff001fee01 = t598;
    *(uint64_t*)0x7fff001fee00 = v12628;

    // 0x1405c21e4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t599;
    *(uint8_t*)0x7fff001fed8e = t600;
    *(uint8_t*)0x7fff001fed8d = t601;
    *(uint8_t*)0x7fff001fed8c = t602;
    *(uint8_t*)0x7fff001fed8b = t603;
    *(uint8_t*)0x7fff001fed8a = t604;
    *(uint8_t*)0x7fff001fed89 = t605;
    *(uint64_t*)0x7fff001fed88 = v12670;

    // 0x1405c2218: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12735;

    // 0x1405c2244: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v12783;

    // 0x1405c2263: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12822;

    // 0x1405c226e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v12839;

    // 0x1405c229d: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c22ce: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c22d8: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c2317: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c2328: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t606;
    *(uint8_t*)0x7fff001fee46 = t607;
    *(uint8_t*)0x7fff001fee45 = t608;
    *(uint8_t*)0x7fff001fee44 = t609;
    *(uint8_t*)0x7fff001fee43 = t610;
    *(uint8_t*)0x7fff001fee42 = t611;
    *(uint8_t*)0x7fff001fee41 = t612;
    *(uint64_t*)0x7fff001fee40 = v13116;

    // 0x1405c2330: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13129;

    // 0x1405c233c: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t613;
    *(uint8_t*)0x7fff001fee76 = t614;
    *(uint8_t*)0x7fff001fee75 = t615;
    *(uint8_t*)0x7fff001fee74 = t616;
    *(uint8_t*)0x7fff001fee73 = t617;
    *(uint8_t*)0x7fff001fee72 = t618;
    *(uint8_t*)0x7fff001fee71 = t619;
    *(uint64_t*)0x7fff001fee70 = v13142;

    // 0x1405c2345: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t620;
    *(uint8_t*)0x7fff001fef2e = t621;
    *(uint8_t*)0x7fff001fef2d = t622;
    *(uint8_t*)0x7fff001fef2c = t623;
    *(uint8_t*)0x7fff001fef2b = t624;
    *(uint8_t*)0x7fff001fef2a = t625;
    *(uint8_t*)0x7fff001fef29 = t626;
    *(uint64_t*)0x7fff001fef28 = v13155;

    // 0x1405c234d: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12765;

    // 0x1405c235c: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t627;
    *(uint8_t*)0x7fff001fef3e = t628;
    *(uint8_t*)0x7fff001fef3d = t629;
    *(uint8_t*)0x7fff001fef3c = t630;
    *(uint8_t*)0x7fff001fef3b = t631;
    *(uint8_t*)0x7fff001fef3a = t632;
    *(uint8_t*)0x7fff001fef39 = t633;
    *(uint64_t*)0x7fff001fef38 = v13179;

    // 0x1405c236d: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c23be: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v13322;

    // 0x1405c23e3: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13353;

    // 0x1405c2407: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13388;

    // 0x1405c2466: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13485;

    // 0x1404910dd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1404910e2;

    // 0x1404910ea: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1404910ee;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t634;
    *(uint8_t*)0x7fff001feff6 = t635;
    *(uint8_t*)0x7fff001feff5 = t636;
    *(uint8_t*)0x7fff001feff4 = t637;
    *(uint8_t*)0x7fff001feff3 = t638;
    *(uint8_t*)0x7fff001feff2 = t639;
    *(uint8_t*)0x7fff001feff1 = t640;
    *(uint64_t*)0x7fff001feff0 = v13724;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t641;
    *(uint8_t*)0x7fff001fefee = t642;
    *(uint8_t*)0x7fff001fefed = t643;
    *(uint8_t*)0x7fff001fefec = t644;
    *(uint8_t*)0x7fff001fefeb = t645;
    *(uint8_t*)0x7fff001fefea = t646;
    *(uint8_t*)0x7fff001fefe9 = t647;
    *(uint64_t*)0x7fff001fefe8 = v13732;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t648;
    *(uint8_t*)0x7fff001fefe6 = t649;
    *(uint8_t*)0x7fff001fefe5 = t650;
    *(uint8_t*)0x7fff001fefe4 = t651;
    *(uint8_t*)0x7fff001fefe3 = t652;
    *(uint8_t*)0x7fff001fefe2 = t653;
    *(uint8_t*)0x7fff001fefe1 = t654;
    *(uint64_t*)0x7fff001fefe0 = v13764;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t655;
    *(uint8_t*)0x7fff001fefde = t656;
    *(uint8_t*)0x7fff001fefdd = t657;
    *(uint8_t*)0x7fff001fefdc = t658;
    *(uint8_t*)0x7fff001fefdb = t659;
    *(uint8_t*)0x7fff001fefda = t660;
    *(uint8_t*)0x7fff001fefd9 = t661;
    *(uint64_t*)0x7fff001fefd8 = v13762;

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
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;
```
