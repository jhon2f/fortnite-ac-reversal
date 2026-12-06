# Devirtualized pseudocode — chain bdll_180408829

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180408829` |
| seed | `0xffee0712cef83cbe` |
| insns_emulated | `4000` |
| expected_insns | `2740` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efaa6dd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2538 |
| raw mem_writes | 4612 |
| stmts after lifting | 7150 |
| constant-only writes before fold | 5658 |
| constant-only writes after fold  | 5658 |
| byte-stores coalesced | 254 |
| stmts killed by DCE | 4820 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x40
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efaa6df
```

## CSE common sub-expressions

```
    t1 = (v2885 & v2872)
    t2 = (0x10 + v2815)
    t3 = (v2894 & v2872)
    t4 = (v2815 >> 0x23)
    t5 = zext<?>(v2918)
    t6 = (v2919 << 0x23)
    t7 = (v2946 + v2896)
    t8 = (v2954 + v2927)
    t9 = (v3525 ^ v3523)
   t10 = (v3527 * v3523)
   t11 = (v3538 >> 0x3c)
   t12 = (v3547 >> 0x20)
   t13 = (v3549 >> (zext<64>(extract<7:0>(v3540)) & 0x3f))
   t14 = (v3567 ^ v3563)
   t15 = (v3569 * v3563)
   t16 = (v3580 >> 0x3c)
   t17 = (v3589 >> 0x20)
   t18 = (v3591 >> (zext<64>(extract<7:0>(v3582)) & 0x3f))
   t19 = (v3556 ^ v3534)
   t20 = (v3605 * v3523)
   t21 = (v3598 ^ v3576)
   t22 = (v3616 * v3563)
   t23 = (v3612 ^ v3623)
   t24 = (v3661 ^ v3648)
   t25 = (v3663 * v3648)
   t26 = (v3674 >> 0x3c)
   t27 = (v3683 >> 0x20)
   t28 = (v3685 >> (zext<64>(extract<7:0>(v3676)) & 0x3f))
   t29 = (v3692 ^ v3670)
   t30 = (v3699 * v3648)
   t31 = (v3706 ^ v3623)
   t32 = concat(0x0, ((v3743 == 1) ? 0x1 : 0x0))
   t33 = (v3756 ^ v3754)
   t34 = (v3758 * v3754)
   t35 = (v3769 >> 0x3c)
   t36 = (v3778 >> 0x20)
   t37 = (v3780 >> (zext<64>(extract<7:0>(v3771)) & 0x3f))
   t38 = (v3787 ^ v3765)
   t39 = (v3794 * v3754)
   t40 = (v3801 ^ v3623)
   t41 = concat(0x0, ((v3827 == 1) ? 0x1 : 0x0))
   t42 = (v3846 ^ v3844)
   t43 = (v3848 * v3844)
   t44 = (v3859 >> 0x3c)
   t45 = (v3868 >> 0x20)
   t46 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t47 = (v3886 ^ v3884)
   t48 = (v3888 * v3884)
   t49 = (v3899 >> 0x3c)
   t50 = (v3908 >> 0x20)
   t51 = (v3910 >> (zext<64>(extract<7:0>(v3901)) & 0x3f))
   t52 = (v3877 ^ v3855)
   t53 = (v3924 * v3844)
   t54 = (v3917 ^ v3895)
   t55 = (v3935 * v3884)
   t56 = (v3942 ^ v3931)
   t57 = concat(extract<63:8>(v3895), ((v3961 == 1) ? 0x1 : 0x0))
   t58 = (v3982 ^ v3969)
   t59 = (v3984 * v3969)
   t60 = (v3995 >> 0x3c)
   t61 = (v4004 >> 0x20)
   t62 = (v4006 >> (zext<64>(extract<7:0>(v3997)) & 0x3f))
   t63 = (v4013 ^ v3991)
   t64 = (v4020 * v3969)
   t65 = (v4027 ^ v3931)
   t66 = concat(extract<63:8>(v3946), ((v4057 == 1) ? 0x1 : 0x0))
   t67 = (v4067 ^ v4065)
   t68 = (v4069 * v4065)
   t69 = (v4080 >> 0x3c)
   t70 = (v4089 >> 0x20)
   t71 = (v4091 >> (zext<64>(extract<7:0>(v4082)) & 0x3f))
   t72 = (v4098 ^ v4076)
   t73 = (v4105 * v4065)
   t74 = (v4112 ^ v3931)
   t75 = concat(extract<63:8>(v4076), ((v4131 == 1) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v4076), (((v4131 == 1) ? 0x1 : 0x0) & ((v4057 == 1) ? 0x1 : 0x0)))
   t77 = concat(extract<63:8>(v4076), ((((v4131 == 1) ? 0x1 : 0x0) & ((v4057 == 1) ? 0x1 : 0x0)) & ((v3961 == 1) ? 0x1 : 0x0)))
   t78 = zext<?>(v4174)
   t79 = zext<?>(v4224)
   t80 = concat(extract<63:8>(v4225), (((v3827 == 1) ? 0x1 : 0x0) & ((v3642 == 1) ? 0x1 : 0x0)))
   t81 = concat(extract<63:8>(v4225), 0x0)
   t82 = (v4361 * v4348)
   t83 = (v4363 + v2050)
   t84 = zext<?>(v10641)
   t85 = concat(extract<63:8>(v10642), (((v3743 == 1) ? 0x1 : 0x0) & ((v3642 == 1) ? 0x1 : 0x0)))
   t86 = concat(extract<63:8>(v10642), 0x0)
   t87 = (v10684 ^ v10682)
   t88 = (v10686 * v10682)
   t89 = (v10697 >> 0x3c)
   t90 = (v10706 >> 0x20)
   t91 = (v10708 >> (zext<64>(extract<7:0>(v10699)) & 0x3f))
   t92 = (v10715 ^ v10693)
   t93 = (v10722 * v10682)
   t94 = (v10729 ^ v3623)
   t95 = (v10794 + v10786)
   t96 = concat(0x0, ((v4057 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, (((v4057 == 1) ? 0x1 : 0x0) & ((v3961 == 1) ? 0x1 : 0x0)))
   t98 = concat(0x0, ((((v4057 == 1) ? 0x1 : 0x0) & ((v3961 == 1) ? 0x1 : 0x0)) & ((v4131 == 1) ? 0x1 : 0x0)))
   t99 = zext<?>(v10820)
  t100 = (v10836 ^ v10834)
  t101 = (v10838 * v10834)
  t102 = (v10849 >> 0x3c)
  t103 = (v10858 >> 0x20)
  t104 = (v10860 >> (zext<64>(extract<7:0>(v10851)) & 0x3f))
  t105 = zext<?>(v10875)
  t106 = (v10867 ^ v10845)
  t107 = (v10887 * v10834)
  t108 = (v10894 ^ v3931)
  t109 = (v10978 + v10970)
  t110 = (v11448 * v4348)
  t111 = (v11465 + v11450)
  t112 = (v11591 - v11589)
  t113 = (v11593 - v11582)
  t114 = (v11611 + v11609)
  t115 = (v11631 + v11639)
  t116 = (v11884 * v2815)
  t117 = (v11917 * v11919)
  t118 = (v11949 * v11919)
  t119 = (v11919 * v11929)
  t120 = (v12243 + v10898)
  t121 = (v13925 ^ v13923)
  t122 = (v13927 * v13923)
  t123 = (v13938 >> 0x3c)
  t124 = (v13947 >> 0x20)
  t125 = (v13949 >> (zext<64>(extract<7:0>(v13940)) & 0x3f))
  t126 = (v13956 ^ v13934)
  t127 = (v13973 * v13923)
  t128 = (v13986 ^ v13984)
  t129 = (v13988 * v13984)
  t130 = (v13999 >> 0x3c)
  t131 = (v14008 >> 0x20)
  t132 = (v14010 >> (zext<64>(extract<7:0>(v14001)) & 0x3f))
  t133 = (v14017 ^ v13995)
  t134 = (v14024 * v13984)
  t135 = (v14031 ^ v13980)
  t136 = (v14173 ^ v14171)
  t137 = (v14175 * v14171)
  t138 = (v14186 >> 0x3c)
  t139 = (v14195 >> 0x20)
  t140 = (v14197 >> (zext<64>(extract<7:0>(v14188)) & 0x3f))
  t141 = (v14204 ^ v14182)
  t142 = (v14211 * v14171)
  t143 = (v14218 ^ v13980)
  t144 = concat(0x8e53491488b129, ((v14237 == 1) ? 0x1 : 0x0))
  t145 = (v14247 ^ v14245)
  t146 = (v14249 * v14245)
  t147 = (v14260 >> 0x3c)
  t148 = (v14269 >> 0x20)
  t149 = (v14271 >> (zext<64>(extract<7:0>(v14262)) & 0x3f))
  t150 = (v14278 ^ v14256)
  t151 = (v14285 * v14245)
  t152 = (v14292 ^ v13980)
  t153 = concat(extract<63:8>(v14256), ((v14311 == 1) ? 0x1 : 0x0))
  t154 = (v12657 ^ v14319)
  t155 = (v14321 * v14319)
  t156 = (v14332 >> 0x3c)
  t157 = (v14341 >> 0x20)
  t158 = (v14343 >> (zext<64>(extract<7:0>(v14334)) & 0x3f))
  t159 = (v14350 ^ v14328)
  t160 = (v14357 * v14319)
  t161 = (v14364 ^ v13980)
  t162 = (v14115 + v14368)
  t163 = (v14396 + v14388)
  t164 = concat(0x8e53491488b129, (((v14237 == 1) ? 0x1 : 0x0) & ((v14165 == 1) ? 0x1 : 0x0)))
  t165 = concat(0x8e53491488b129, ((((v14237 == 1) ? 0x1 : 0x0) & ((v14165 == 1) ? 0x1 : 0x0)) & ((v14311 == 1) ? 0x1 : 0x0)))
  t166 = zext<?>(v14421)
  t167 = (v15043 - v15036)
  t168 = (v15053 + v15045)
  t169 = -(v15218)
  t170 = (v15218 + v15263)
  t171 = -(v15263)
  t172 = -(v15529)
  t173 = (v15547 * v15549)
  t174 = (v15555 * v15549)
  t175 = (v15551 - v15529)
  t176 = (v15529 + v15599)
  t177 = -(v15599)
  t178 = (v15696 * v15698)
  t179 = (v15792 * v15794)
  t180 = (v15812 - v15808)
  t181 = concat(extract<63:8>(v15848), ((v14237 == 1) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v15848), (((v14237 == 1) ? 0x1 : 0x0) & ((v14311 == 1) ? 0x1 : 0x0)))
  t183 = concat(extract<63:8>(v15848), ((((v14237 == 1) ? 0x1 : 0x0) & ((v14311 == 1) ? 0x1 : 0x0)) & ((v14165 == 1) ? 0x1 : 0x0)))
  t184 = zext<?>(v15899)
  t185 = zext<?>(v15950)
  t186 = (v16787 + v14368)
  t187 = extract<63:56>(v2059)
  t188 = extract<55:48>(v2059)
  t189 = extract<47:40>(v2059)
  t190 = extract<39:32>(v2059)
  t191 = extract<31:24>(v2059)
  t192 = extract<23:16>(v2059)
  t193 = extract<15:8>(v2059)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2049)
  t216 = extract<55:48>(v2049)
  t217 = extract<47:40>(v2049)
  t218 = extract<39:32>(v2049)
  t219 = extract<31:24>(v2049)
  t220 = extract<23:16>(v2049)
  t221 = extract<15:8>(v2049)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2247)
  t244 = extract<55:48>(v2247)
  t245 = extract<47:40>(v2247)
  t246 = extract<39:32>(v2247)
  t247 = extract<31:24>(v2247)
  t248 = extract<23:16>(v2247)
  t249 = extract<15:8>(v2247)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2815)
  t272 = extract<55:48>(v2815)
  t273 = extract<47:40>(v2815)
  t274 = extract<39:32>(v2815)
  t275 = extract<31:24>(v2815)
  t276 = extract<23:16>(v2815)
  t277 = extract<15:8>(v2815)
  t278 = (v2896 - v2887)
  t279 = (extract<31:0>(v2903) + zext<?>(v2912))
  t280 = (v3627 - v3634)
  t281 = extract<63:56>(v3521)
  t282 = extract<55:48>(v3521)
  t283 = extract<47:40>(v3521)
  t284 = extract<39:32>(v3521)
  t285 = extract<31:24>(v3521)
  t286 = extract<23:16>(v3521)
  t287 = extract<15:8>(v3521)
  t288 = extract<63:56>(v3623)
  t289 = extract<55:48>(v3623)
  t290 = extract<47:40>(v3623)
  t291 = extract<39:32>(v3623)
  t292 = extract<31:24>(v3623)
  t293 = extract<23:16>(v3623)
  t294 = extract<15:8>(v3623)
  t295 = (v3710 - v3728)
  t296 = extract<31:0>(v3745)
  t297 = (v3805 - v3812)
  t298 = (v3946 - v3953)
  t299 = ((v3961 == 1) ? 0x1 : 0x0)
  t300 = extract<63:56>(v3842)
  t301 = extract<55:48>(v3842)
  t302 = extract<47:40>(v3842)
  t303 = extract<39:32>(v3842)
  t304 = extract<31:24>(v3842)
  t305 = extract<23:16>(v3842)
  t306 = extract<15:8>(v3842)
  t307 = extract<63:56>(v3931)
  t308 = extract<55:48>(v3931)
  t309 = extract<47:40>(v3931)
  t310 = extract<39:32>(v3931)
  t311 = extract<31:24>(v3931)
  t312 = extract<23:16>(v3931)
  t313 = extract<15:8>(v3931)
  t314 = (v4042 - v4049)
  t315 = ((v4057 == 1) ? 0x1 : 0x0)
  t316 = (v4116 - v4123)
  t317 = ((v4131 == 1) ? 0x1 : 0x0)
  t318 = ((((v4131 == 1) ? 0x1 : 0x0) & ((v4057 == 1) ? 0x1 : 0x0)) & ((v3961 == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v4173)
  t320 = extract<31:0>(v3829)
  t321 = extract<63:56>(v4348)
  t322 = extract<55:48>(v4348)
  t323 = extract<47:40>(v4348)
  t324 = extract<39:32>(v4348)
  t325 = extract<31:24>(v4348)
  t326 = extract<23:16>(v4348)
  t327 = extract<15:8>(v4348)
  t328 = extract<63:56>(v4367)
  t329 = extract<55:48>(v4367)
  t330 = extract<47:40>(v4367)
  t331 = extract<39:32>(v4367)
  t332 = extract<31:24>(v4367)
  t333 = extract<23:16>(v4367)
  t334 = extract<15:8>(v4367)
  t335 = extract<63:56>(v4532)
  t336 = extract<55:48>(v4532)
  t337 = extract<47:40>(v4532)
  t338 = extract<39:32>(v4532)
  t339 = extract<31:24>(v4532)
  t340 = extract<23:16>(v4532)
  t341 = extract<15:8>(v4532)
  t342 = extract<63:56>(v4545)
  t343 = extract<55:48>(v4545)
  t344 = extract<47:40>(v4545)
  t345 = extract<39:32>(v4545)
  t346 = extract<31:24>(v4545)
  t347 = extract<23:16>(v4545)
  t348 = extract<15:8>(v4545)
  t349 = extract<31:0>(v10813)
  t350 = ((((v4057 == 1) ? 0x1 : 0x0) & ((v3961 == 1) ? 0x1 : 0x0)) & ((v4131 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v10874)
  t352 = extract<63:56>(v10898)
  t353 = extract<55:48>(v10898)
  t354 = extract<47:40>(v10898)
  t355 = extract<39:32>(v10898)
  t356 = extract<31:24>(v10898)
  t357 = extract<23:16>(v10898)
  t358 = extract<15:8>(v10898)
  t359 = extract<63:56>(v11469)
  t360 = extract<55:48>(v11469)
  t361 = extract<47:40>(v11469)
  t362 = extract<39:32>(v11469)
  t363 = extract<31:24>(v11469)
  t364 = extract<23:16>(v11469)
  t365 = extract<15:8>(v11469)
  t366 = extract<63:56>(v11559)
  t367 = extract<55:48>(v11559)
  t368 = extract<47:40>(v11559)
  t369 = extract<39:32>(v11559)
  t370 = extract<31:24>(v11559)
  t371 = extract<23:16>(v11559)
  t372 = extract<15:8>(v11559)
  t373 = extract<63:56>(v11643)
  t374 = extract<55:48>(v11643)
  t375 = extract<47:40>(v11643)
  t376 = extract<39:32>(v11643)
  t377 = extract<31:24>(v11643)
  t378 = extract<23:16>(v11643)
  t379 = extract<15:8>(v11643)
  t380 = extract<63:56>(v11676)
  t381 = extract<55:48>(v11676)
  t382 = extract<47:40>(v11676)
  t383 = extract<39:32>(v11676)
  t384 = extract<31:24>(v11676)
  t385 = extract<23:16>(v11676)
  t386 = extract<15:8>(v11676)
  t387 = extract<63:56>(v11892)
  t388 = extract<55:48>(v11892)
  t389 = extract<47:40>(v11892)
  t390 = extract<39:32>(v11892)
  t391 = extract<31:24>(v11892)
  t392 = extract<23:16>(v11892)
  t393 = extract<15:8>(v11892)
  t394 = extract<63:56>(v11999)
  t395 = extract<55:48>(v11999)
  t396 = extract<47:40>(v11999)
  t397 = extract<39:32>(v11999)
  t398 = extract<31:24>(v11999)
  t399 = extract<23:16>(v11999)
  t400 = extract<15:8>(v11999)
  t401 = extract<63:56>(v12415)
  t402 = extract<55:48>(v12415)
  t403 = extract<47:40>(v12415)
  t404 = extract<39:32>(v12415)
  t405 = extract<31:24>(v12415)
  t406 = extract<23:16>(v12415)
  t407 = extract<15:8>(v12415)
  t408 = extract<63:56>(v12686)
  t409 = extract<55:48>(v12686)
  t410 = extract<47:40>(v12686)
  t411 = extract<39:32>(v12686)
  t412 = extract<31:24>(v12686)
  t413 = extract<23:16>(v12686)
  t414 = extract<15:8>(v12686)
  t415 = extract<63:56>(v12724)
  t416 = extract<55:48>(v12724)
  t417 = extract<47:40>(v12724)
  t418 = extract<39:32>(v12724)
  t419 = extract<31:24>(v12724)
  t420 = extract<23:16>(v12724)
  t421 = extract<15:8>(v12724)
  t422 = extract<63:56>(v12737)
  t423 = extract<55:48>(v12737)
  t424 = extract<47:40>(v12737)
  t425 = extract<39:32>(v12737)
  t426 = extract<31:24>(v12737)
  t427 = extract<23:16>(v12737)
  t428 = extract<15:8>(v12737)
  t429 = extract<63:56>(v12763)
  t430 = extract<55:48>(v12763)
  t431 = extract<47:40>(v12763)
  t432 = extract<39:32>(v12763)
  t433 = extract<31:24>(v12763)
  t434 = extract<23:16>(v12763)
  t435 = extract<15:8>(v12763)
  t436 = extract<63:56>(v12778)
  t437 = extract<55:48>(v12778)
  t438 = extract<47:40>(v12778)
  t439 = extract<39:32>(v12778)
  t440 = extract<31:24>(v12778)
  t441 = extract<23:16>(v12778)
  t442 = extract<15:8>(v12778)
  t443 = extract<63:56>(v12791)
  t444 = extract<55:48>(v12791)
  t445 = extract<47:40>(v12791)
  t446 = extract<39:32>(v12791)
  t447 = extract<31:24>(v12791)
  t448 = extract<23:16>(v12791)
  t449 = extract<15:8>(v12791)
  t450 = (v14150 - v14157)
  t451 = ((v14165 == 1) ? 0x1 : 0x0)
  t452 = (v14222 - v14229)
  t453 = ((v14237 == 1) ? 0x1 : 0x0)
  t454 = (v14296 - v14303)
  t455 = ((v14311 == 1) ? 0x1 : 0x0)
  t456 = extract<63:56>(v14368)
  t457 = extract<55:48>(v14368)
  t458 = extract<47:40>(v14368)
  t459 = extract<39:32>(v14368)
  t460 = extract<31:24>(v14368)
  t461 = extract<23:16>(v14368)
  t462 = extract<15:8>(v14368)
  t463 = ((((v14237 == 1) ? 0x1 : 0x0) & ((v14165 == 1) ? 0x1 : 0x0)) & ((v14311 == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v14420)
  t465 = extract<63:56>(v15291)
  t466 = extract<55:48>(v15291)
  t467 = extract<47:40>(v15291)
  t468 = extract<39:32>(v15291)
  t469 = extract<31:24>(v15291)
  t470 = extract<23:16>(v15291)
  t471 = extract<15:8>(v15291)
  t472 = extract<63:56>(v15627)
  t473 = extract<55:48>(v15627)
  t474 = extract<47:40>(v15627)
  t475 = extract<39:32>(v15627)
  t476 = extract<31:24>(v15627)
  t477 = extract<23:16>(v15627)
  t478 = extract<15:8>(v15627)
  t479 = extract<63:56>(v15571)
  t480 = extract<55:48>(v15571)
  t481 = extract<47:40>(v15571)
  t482 = extract<39:32>(v15571)
  t483 = extract<31:24>(v15571)
  t484 = extract<23:16>(v15571)
  t485 = extract<15:8>(v15571)
  t486 = extract<63:56>(v15848)
  t487 = extract<55:48>(v15848)
  t488 = extract<47:40>(v15848)
  t489 = extract<39:32>(v15848)
  t490 = extract<31:24>(v15848)
  t491 = extract<23:16>(v15848)
  t492 = extract<15:8>(v15848)
  t493 = extract<31:0>(v15892)
  t494 = ((((v14237 == 1) ? 0x1 : 0x0) & ((v14311 == 1) ? 0x1 : 0x0)) & ((v14165 == 1) ? 0x1 : 0x0))
  t495 = zext<?>(v15949)
  t496 = extract<63:56>(v17113)
  t497 = extract<55:48>(v17113)
  t498 = extract<47:40>(v17113)
  t499 = extract<39:32>(v17113)
  t500 = extract<31:24>(v17113)
  t501 = extract<23:16>(v17113)
  t502 = extract<15:8>(v17113)
  t503 = extract<63:56>(v17117)
  t504 = extract<55:48>(v17117)
  t505 = extract<47:40>(v17117)
  t506 = extract<39:32>(v17117)
  t507 = extract<31:24>(v17117)
  t508 = extract<23:16>(v17117)
  t509 = extract<15:8>(v17117)
  t510 = extract<63:56>(v17137)
  t511 = extract<55:48>(v17137)
  t512 = extract<47:40>(v17137)
  t513 = extract<39:32>(v17137)
  t514 = extract<31:24>(v17137)
  t515 = extract<23:16>(v17137)
  t516 = extract<15:8>(v17137)
  t517 = extract<63:56>(v17091)
  t518 = extract<55:48>(v17091)
  t519 = extract<47:40>(v17091)
  t520 = extract<39:32>(v17091)
  t521 = extract<31:24>(v17091)
  t522 = extract<23:16>(v17091)
  t523 = extract<15:8>(v17091)
  t524 = extract<63:56>(v17147)
  t525 = extract<55:48>(v17147)
  t526 = extract<47:40>(v17147)
  t527 = extract<39:32>(v17147)
  t528 = extract<31:24>(v17147)
  t529 = extract<23:16>(v17147)
  t530 = extract<15:8>(v17147)
  t531 = extract<63:56>(v17125)
  t532 = extract<55:48>(v17125)
  t533 = extract<47:40>(v17125)
  t534 = extract<39:32>(v17125)
  t535 = extract<31:24>(v17125)
  t536 = extract<23:16>(v17125)
  t537 = extract<15:8>(v17125)
  t538 = extract<63:56>(v17275)
  t539 = extract<55:48>(v17275)
  t540 = extract<47:40>(v17275)
  t541 = extract<39:32>(v17275)
  t542 = extract<31:24>(v17275)
  t543 = extract<23:16>(v17275)
  t544 = extract<15:8>(v17275)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f238b5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813b21a5: mov rbp, rsp
    rbp = v2791;

    // 0x1813b21af: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1813b21b7: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x1813b21bf: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2752;

    // 0x1813b220f: mov rdx, r8
    rdx = v2815;

    // 0x1813b2212: and rdx, rcx
    rdx = t1;

    // 0x1813b2215: lea rdi, [r8 + 0x10]
    rdi = t2;

    // 0x1813b2219: and rdi, rcx
    rdi = t3;

    // 0x1813b221c: shr r8, 0x23
    r8 = t4;

    // 0x1813b2223: adc r8d, 0
    r8 = t5;

    // 0x1813b2227: shl r8, 0x23
    r8 = t6;

    // 0x1813b2238: mov rcx, rdx
    rcx = v2936;

    // 0x1813b223e: add rcx, rdi
    rcx = t7;

    // 0x1813b2241: add rcx, r8
    rcx = t8;

    // 0x1813b227f: add rsi, rcx
    rsi = v2821;

    // 0x1813b22a5: mov r14, r10
    r14 = v2817;

    // 0x1813b22c4: sub rdx, rcx
    rdx = v3121;

    // 0x1813b22cf: sub rdx, r8
    rdx = v3129;

    // 0x1813b22d5: add rsi, r8
    rsi = v3147;

    // 0x1813b22e2: mov r8, rax
    r8 = v3137;

    // 0x1813b22e5: xor r8, rdi
    r8 = v3163;

    // 0x1813b22ec: mov rcx, r8
    rcx = v3174;

    // 0x1813b22f3: mov r9, r8
    r9 = v3174;

    // 0x1813b2301: add rsi, rdx
    rsi = v3155;

    // 0x1813b230b: mov r10, r9
    r10 = v3222;

    // 0x1813b2318: mov rdi, rax
    rdi = v3137;

    // 0x1813b231b: mov r11, rax
    r11 = v3137;

    // 0x1813b231e: xor rdi, rdx
    rdi = v3228;

    // 0x1813b2325: mov rcx, rdi
    rcx = v3241;

    // 0x1813b232c: mov r9, rdi
    r9 = v3241;

    // 0x1813b2345: mov rax, r10
    rax = v3226;

    // 0x1813b236d: mov r9, r11
    r9 = v3232;

    // 0x1813b2377: xor r9, rdi
    r9 = v3327;

    // 0x1813b237e: mov rcx, r9
    rcx = v3349;

    // 0x1813b2385: mov r10, r9
    r10 = v3349;

    // 0x1813b23c2: mov r10, r11
    r10 = v3232;

    // 0x1813b23c5: xor r10, r9
    r10 = v3429;

    // 0x1813b23cc: mov rcx, r10
    rcx = v3440;

    // 0x1813b23d3: mov r11, r10
    r11 = v3440;

    // 0x1813b2404: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1813b2416: mov r14, rdx
    r14 = v3521;

    // 0x1813b2419: xor r14, r11
    r14 = t9;

    // 0x1813b241c: imul r14, r11
    r14 = t10;

    // 0x1813b2420: mov rcx, r14
    rcx = v3534;

    // 0x1813b2423: shr rcx, 0x3c
    rcx = t11;

    // 0x1813b2427: mov r10, r14
    r10 = v3534;

    // 0x1813b242a: shr r10, 0x20
    r10 = t12;

    // 0x1813b242e: shr r10, cl
    r10 = t13;

    // 0x1813b243b: mov r13, r12
    r13 = v2673;

    // 0x1813b243e: mov rax, rdx
    rax = v3521;

    // 0x1813b2441: xor rax, r15
    rax = t14;

    // 0x1813b2444: imul rax, r15
    rax = t15;

    // 0x1813b2448: mov rcx, rax
    rcx = v3576;

    // 0x1813b244b: shr rcx, 0x3c
    rcx = t16;

    // 0x1813b244f: mov r12, rax
    r12 = v3576;

    // 0x1813b2452: shr r12, 0x20
    r12 = t17;

    // 0x1813b2456: shr r12, cl
    r12 = t18;

    // 0x1813b2459: xor r10, r14
    r10 = t19;

    // 0x1813b245c: imul r10, r11
    r10 = t20;

    // 0x1813b2460: xor r12, rax
    r12 = t21;

    // 0x1813b2463: imul r12, r15
    r12 = t22;

    // 0x1813b2467: xor r10, r12
    r10 = t23;

    // 0x1813b248c: mov r11, rdx
    r11 = v3521;

    // 0x1813b248f: xor r11, r10
    r11 = t24;

    // 0x1813b2492: imul r11, r10
    r11 = t25;

    // 0x1813b2496: mov rcx, r11
    rcx = v3670;

    // 0x1813b2499: shr rcx, 0x3c
    rcx = t26;

    // 0x1813b249d: mov r14, r11
    r14 = v3670;

    // 0x1813b24a0: shr r14, 0x20
    r14 = t27;

    // 0x1813b24a4: shr r14, cl
    r14 = t28;

    // 0x1813b24a7: xor r14, r11
    r14 = t29;

    // 0x1813b24aa: imul r14, r10
    r14 = t30;

    // 0x1813b24ae: xor r14, r12
    r14 = t31;

    // 0x1813b24c8: sete r9b
    r9 = t32;

    // 0x1813b24dd: mov r11, rdx
    r11 = v3521;

    // 0x1813b24e0: xor r11, r10
    r11 = t33;

    // 0x1813b24e3: imul r11, r10
    r11 = t34;

    // 0x1813b24e7: mov rcx, r11
    rcx = v3765;

    // 0x1813b24ea: shr rcx, 0x3c
    rcx = t35;

    // 0x1813b24ee: mov r14, r11
    r14 = v3765;

    // 0x1813b24f1: shr r14, 0x20
    r14 = t36;

    // 0x1813b24f5: shr r14, cl
    r14 = t37;

    // 0x1813b24f8: xor r14, r11
    r14 = t38;

    // 0x1813b24fb: imul r14, r10
    r14 = t39;

    // 0x1813b24ff: xor r14, r12
    r14 = t40;

    // 0x1813b2512: sete r8b
    r8 = t41;

    // 0x1813b251d: mov rax, qword ptr [r13 + 0x78]
    rax = v2048;

    // 0x1813b252b: mov r11, rax
    r11 = v3842;

    // 0x1813b252e: xor r11, r10
    r11 = t42;

    // 0x1813b2531: imul r11, r10
    r11 = t43;

    // 0x1813b2535: mov rcx, r11
    rcx = v3855;

    // 0x1813b2538: shr rcx, 0x3c
    rcx = t44;

    // 0x1813b253c: mov rdx, r11
    rdx = v3855;

    // 0x1813b253f: shr rdx, 0x20
    rdx = t45;

    // 0x1813b2543: shr rdx, cl
    rdx = t46;

    // 0x1813b2550: mov r15, rax
    r15 = v3842;

    // 0x1813b2553: xor r15, r14
    r15 = t47;

    // 0x1813b2556: imul r15, r14
    r15 = t48;

    // 0x1813b255a: mov rcx, r15
    rcx = v3895;

    // 0x1813b255d: shr rcx, 0x3c
    rcx = t49;

    // 0x1813b2561: mov r12, r15
    r12 = v3895;

    // 0x1813b2564: shr r12, 0x20
    r12 = t50;

    // 0x1813b2568: shr r12, cl
    r12 = t51;

    // 0x1813b256b: xor rdx, r11
    rdx = t52;

    // 0x1813b256e: imul rdx, r10
    rdx = t53;

    // 0x1813b2572: xor r12, r15
    r12 = t54;

    // 0x1813b2575: imul r12, r14
    r12 = t55;

    // 0x1813b2579: xor r12, rdx
    r12 = t56;

    // 0x1813b2589: sete r15b
    r15 = t57;

    // 0x1813b25a2: mov r11, rax
    r11 = v3842;

    // 0x1813b25a5: xor r11, r10
    r11 = t58;

    // 0x1813b25a8: imul r11, r10
    r11 = t59;

    // 0x1813b25ac: mov rcx, r11
    rcx = v3991;

    // 0x1813b25af: shr rcx, 0x3c
    rcx = t60;

    // 0x1813b25b3: mov r14, r11
    r14 = v3991;

    // 0x1813b25b6: shr r14, 0x20
    r14 = t61;

    // 0x1813b25ba: shr r14, cl
    r14 = t62;

    // 0x1813b25bd: xor r14, r11
    r14 = t63;

    // 0x1813b25c0: imul r14, r10
    r14 = t64;

    // 0x1813b25cb: xor r14, rdx
    r14 = t65;

    // 0x1813b25db: sete r12b
    r12 = t66;

    // 0x1813b25ed: mov r11, rax
    r11 = v3842;

    // 0x1813b25f0: xor r11, r10
    r11 = t67;

    // 0x1813b25f3: imul r11, r10
    r11 = t68;

    // 0x1813b25f7: mov rcx, r11
    rcx = v4076;

    // 0x1813b25fa: shr rcx, 0x3c
    rcx = t69;

    // 0x1813b25fe: mov r14, r11
    r14 = v4076;

    // 0x1813b2601: shr r14, 0x20
    r14 = t70;

    // 0x1813b2605: shr r14, cl
    r14 = t71;

    // 0x1813b2608: xor r14, r11
    r14 = t72;

    // 0x1813b260b: imul r14, r10
    r14 = t73;

    // 0x1813b260f: xor r14, rdx
    r14 = t74;

    // 0x1813b261f: sete r11b
    r11 = t75;

    // 0x1813b2627: mov r14, qword ptr [rbp - 0x48]
    r14 = v2817;

    // 0x1813b2637: and r11b, r12b
    r11 = t76;

    // 0x1813b263a: and r11b, r15b
    r11 = t77;

    // 0x1813b263d: movzx eax, r11b
    rax = t78;

    // 0x1813b264c: mov rdx, rax
    rdx = v4195;

    // 0x1813b2656: mov rax, qword ptr [rbp - 0xa8]
    rax = v3005;

    // 0x1813b2660: mov ecx, r8d
    rcx = t79;

    // 0x1813b2663: and cl, byte ptr [rbp - 0x78]
    rcx = t80;

    // 0x1813b2666: and cl, al
    rcx = t81;

    // 0x1813b2699: or rcx, rax
    rcx = v4305;

    // 0x1813b26a6: mov rax, rcx
    rax = v4318;

    // 0x1813b26a9: mul rdx
    rax = v4325;

    // 0x1813b26b6: imul rdi, rcx
    rdi = v4334;

    // 0x1813b26ba: add rdx, rdi
    rdx = v4336;

    // 0x1813b26bd: mov rcx, qword ptr [r13 + 0x138]
    rcx = v2053;

    // 0x1813b26d5: imul rdi, rcx
    rdi = t82;

    // 0x1813b26d9: add rdi, qword ptr [r13 + 0x38]
    rdi = t83;

    // 0x1813b26f1: mov rdi, rax
    rdi = v4388;

    // 0x1813b2721: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1813b274d: mov rax, qword ptr [r13 + 0x50]
    rax = v2234;

    // 0x1813b2763: mov rax, qword ptr [r13 + 0x80]
    rax = v2049;

    // 0x1813b2771: mov rax, qword ptr [r13 + 0xa0]
    rax = v2055;

    // 0x1813b277f: mov rax, qword ptr [r13 + 0x170]
    rax = v2411;

    // 0x1813b27d3: mov r11, r14
    r11 = v4139;

    // 0x1813b27d9: mov rax, qword ptr [rbp - 0x38]
    rax = v3102;

    // 0x1813b27f9: imul rcx, rax
    rcx = v4639;

    // 0x1813b2850: mov rax, r13
    rax = v4614;

    // 0x1813b285a: mov r8, rax
    r8 = v4791;

    // 0x1813b2868: mov rax, r13
    rax = v4614;

    // 0x1813b28a1: mov r10, r13
    r10 = v4614;

    // 0x1813b28a8: mov rdi, r13
    rdi = v4614;

    // 0x1813b2903: mov rax, qword ptr [rbp - 0x38]
    rax = v3102;

    // 0x1813b2917: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5105;

    // 0x1813b2931: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4735;

    // 0x1813b2953: mov rcx, qword ptr [rbp - 8]
    rcx = v4829;

    // 0x1813b296b: mov r15, qword ptr [rbp - 0x10]
    r15 = v4791;

    // 0x1813b298c: mov rax, qword ptr [rbp - 0x60]
    rax = v4941;

    // 0x1813b2a11: mov rax, qword ptr [rbp - 0x38]
    rax = v3102;

    // 0x1813b2a25: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5483;

    // 0x1813b2a31: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4614;

    // 0x1813b2a60: mov rax, qword ptr [rbp - 8]
    rax = v4829;

    // 0x1813b2a7a: mov rbx, r15
    rbx = v5237;

    // 0x1813b2aa8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4941;

    // 0x1813b2b1d: mov r9, qword ptr [rbp - 0x48]
    r9 = v2817;

    // 0x1813b2b24: mov rax, qword ptr [rbp - 0x38]
    rax = v3102;

    // 0x1813b2b38: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5851;

    // 0x1813b2b44: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4614;

    // 0x1813b2b4f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4735;

    // 0x1813b2b77: mov rax, qword ptr [rbp - 8]
    rax = v4829;

    // 0x1813b2bbc: mov r14, qword ptr [rbp - 0x60]
    r14 = v4941;

    // 0x1813b2c3d: mov rax, qword ptr [rbp - 0x38]
    rax = v3102;

    // 0x1813b2c51: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6220;

    // 0x1813b2c66: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4614;

    // 0x1813b2c6e: mov r9, qword ptr [rbp - 0x28]
    r9 = v4735;

    // 0x1813b2c92: mov rax, qword ptr [rbp - 8]
    rax = v4829;

    // 0x1813b2cad: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4791;

    // 0x1813b2cdf: mov r15, qword ptr [rbp - 0x60]
    r15 = v4941;

    // 0x1813b2d4d: mov r8, qword ptr [rbp - 0x48]
    r8 = v2817;

    // 0x1813b2d54: mov r13, qword ptr [rbp - 0x38]
    r13 = v3102;

    // 0x1813b2d58: mov rax, r13
    rax = v6585;

    // 0x1813b2d6b: imul r9, qword ptr [rbp - 0x18]
    r9 = v6599;

    // 0x1813b2d70: mov r12, qword ptr [rbp - 0x50]
    r12 = v2813;

    // 0x1813b2d7f: mov r10, qword ptr [rbp - 0x40]
    r10 = v4614;

    // 0x1813b2d88: mov r9, qword ptr [rbp - 0x28]
    r9 = v4735;

    // 0x1813b2dac: mov rax, qword ptr [rbp - 8]
    rax = v4829;

    // 0x1813b2dc5: mov r10, qword ptr [rbp - 0x10]
    r10 = v4791;

    // 0x1813b2e5a: mov rax, r13
    rax = v6585;

    // 0x1813b2e6d: mov r13, qword ptr [rbp - 0x18]
    r13 = v4656;

    // 0x1813b2e71: imul r9, r13
    r9 = v6940;

    // 0x1813b2e7b: mov r8, qword ptr [rbp - 0x40]
    r8 = v4614;

    // 0x1813b2e87: mov r12, qword ptr [rbp - 0x28]
    r12 = v4735;

    // 0x1813b2ea9: mov r15, qword ptr [rbp - 8]
    r15 = v4829;

    // 0x1813b2ec2: mov r8, qword ptr [rbp - 0x10]
    r8 = v4791;

    // 0x1813b2eda: mov r8, qword ptr [rbp - 0x80]
    r8 = v6240;

    // 0x1813b2efc: mov r8, qword ptr [rbp - 0x60]
    r8 = v4941;

    // 0x1813b2f5d: mov rax, qword ptr [rbp - 0x38]
    rax = v3102;

    // 0x1813b2f71: imul r9, r13
    r9 = v7273;

    // 0x1813b2f75: mov r14, qword ptr [rbp - 0x50]
    r14 = v2813;

    // 0x1813b2f7f: mov r9, qword ptr [rbp - 0x40]
    r9 = v4614;

    // 0x1813b2fbd: mov r15, qword ptr [rbp - 0x10]
    r15 = v4791;

    // 0x1813b2ff3: mov r13, qword ptr [rbp - 0x60]
    r13 = v4941;

    // 0x1813b3050: mov rax, qword ptr [rbp - 0x38]
    rax = v3102;

    // 0x1813b3064: imul r9, qword ptr [rbp - 0x18]
    r9 = v7609;

    // 0x1813b306f: mov r10, qword ptr [rbp - 0x40]
    r10 = v4614;

    // 0x1813b307b: mov r9, qword ptr [rbp - 0x28]
    r9 = v4735;

    // 0x1813b30a3: mov rax, qword ptr [rbp - 8]
    rax = v4829;

    // 0x1813b30f1: mov r10, r13
    r10 = v7458;

    // 0x1813b3124: mov r15, qword ptr [rbp - 0x30]
    r15 = v4932;

    // 0x1813b316a: mov r9, qword ptr [rbp - 0x48]
    r9 = v2817;

    // 0x1813b3171: mov r14, qword ptr [rbp - 0x38]
    r14 = v3102;

    // 0x1813b3175: mov rax, r14
    rax = v7958;

    // 0x1813b3188: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7972;

    // 0x1813b318d: mov r12, qword ptr [rbp - 0x50]
    r12 = v2813;

    // 0x1813b3197: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4614;

    // 0x1813b31a2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4735;

    // 0x1813b31cc: mov rax, qword ptr [rbp - 8]
    rax = v4829;

    // 0x1813b31e3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4791;

    // 0x1813b326e: mov rax, r14
    rax = v7958;

    // 0x1813b3281: mov r15, qword ptr [rbp - 0x18]
    r15 = v4656;

    // 0x1813b3285: imul rdx, r15
    rdx = v8321;

    // 0x1813b3298: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4614;

    // 0x1813b32a0: mov r13, qword ptr [rbp - 0x28]
    r13 = v4735;

    // 0x1813b32c2: mov r9, qword ptr [rbp - 8]
    r9 = v4829;

    // 0x1813b32da: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4791;

    // 0x1813b3366: imul rdi, r15
    rdi = v8658;

    // 0x1813b3370: mov r8, qword ptr [rbp - 0x40]
    r8 = v4614;

    // 0x1813b33b8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4791;

    // 0x1813b345b: mov rax, qword ptr [rbp - 0x38]
    rax = v3102;

    // 0x1813b346f: imul r9, r15
    r9 = v8996;

    // 0x1813b3473: mov r13, qword ptr [rbp - 0x50]
    r13 = v2813;

    // 0x1813b347d: mov r15, qword ptr [rbp - 0x40]
    r15 = v4614;

    // 0x1813b3489: mov r9, qword ptr [rbp - 0x28]
    r9 = v4735;

    // 0x1813b34aa: mov rax, qword ptr [rbp - 8]
    rax = v4829;

    // 0x1813b34c3: mov r10, qword ptr [rbp - 0x10]
    r10 = v4791;

    // 0x1813b34db: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8343;

    // 0x1813b34fd: mov r9, qword ptr [rbp - 0x60]
    r9 = v4941;

    // 0x1813b3575: mov rax, qword ptr [rbp - 0x38]
    rax = v3102;

    // 0x1813b3589: imul rcx, qword ptr [rbp - 0x18]
    rcx = v9355;

    // 0x1813b359c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4735;

    // 0x1813b35b4: mov rsi, qword ptr [rbp - 8]
    rsi = v4829;

    // 0x1813b35d1: mov r12, qword ptr [rbp - 0x10]
    r12 = v4791;

    // 0x1813b36a9: or r8, rax
    r8 = v9803;

    // 0x1813b36c4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2817;

    // 0x1813b36cb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3102;

    // 0x1813b36df: imul rax, qword ptr [rbp - 0x18]
    rax = v9853;

    // 0x1813b36f6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9471;

    // 0x1813b370d: mov r14, rdx
    r14 = v9832;

    // 0x1813b3716: mov r9, qword ptr [rbp - 0x60]
    r9 = v4941;

    // 0x1813b3734: mov rdx, qword ptr [rbp - 8]
    rdx = v9425;

    // 0x1813b377d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4558;

    // 0x1813b3784: mov rdi, r11
    rdi = v10100;

    // 0x1813b3787: xor rdi, rax
    rdi = v10098;

    // 0x1813b378e: mov rcx, rdi
    rcx = v10111;

    // 0x1813b3795: mov rdx, rdi
    rdx = v10111;

    // 0x1813b37a9: mov r10, r11
    r10 = v10100;

    // 0x1813b37ac: xor r10, r9
    r10 = v10140;

    // 0x1813b37b3: mov rcx, r10
    rcx = v10151;

    // 0x1813b37ba: mov rsi, r10
    rsi = v10151;

    // 0x1813b37ec: mov rdi, r11
    rdi = v10100;

    // 0x1813b37ef: xor rdi, rdx
    rdi = v10219;

    // 0x1813b37f6: mov rcx, rdi
    rcx = v10230;

    // 0x1813b37fd: mov r9, rdi
    r9 = v10230;

    // 0x1813b3828: mov r9, r11
    r9 = v10100;

    // 0x1813b382b: xor r9, rdx
    r9 = v10286;

    // 0x1813b3832: mov rcx, r9
    rcx = v10297;

    // 0x1813b3839: mov r10, r9
    r10 = v10297;

    // 0x1813b386c: mov r10, r11
    r10 = v10100;

    // 0x1813b386f: xor r10, rdi
    r10 = v10369;

    // 0x1813b3876: mov rcx, r10
    rcx = v10380;

    // 0x1813b387d: mov r9, r10
    r9 = v10380;

    // 0x1813b38ac: mov r11, rcx
    r11 = v10441;

    // 0x1813b38b2: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2859;

    // 0x1813b38c9: sub rsi, rax
    rsi = v10476;

    // 0x1813b38d0: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3409;

    // 0x1813b38f0: mov r9, qword ptr [rbp - 0x138]
    r9 = v3232;

    // 0x1813b38f7: xor r9, rdi
    r9 = v10510;

    // 0x1813b38fe: mov rcx, r9
    rcx = v10521;

    // 0x1813b3905: mov r8, r9
    r8 = v10521;

    // 0x1813b3908: mov r10, r9
    r10 = v10521;

    // 0x1813b3912: mov r9, qword ptr [rbp - 0x90]
    r9 = v3504;

    // 0x1813b3935: add rsi, rax
    rsi = v10448;

    // 0x1813b3938: mov rcx, r8
    rcx = v10583;

    // 0x1813b393b: sub rcx, rsi
    rcx = v10609;

    // 0x1813b394f: add r8, rsi
    r8 = v10601;

    // 0x1813b3952: mov ecx, dword ptr [rbp - 0xa0]
    rcx = t84;

    // 0x1813b3958: and cl, byte ptr [rbp - 0x78]
    rcx = t85;

    // 0x1813b395b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3005;

    // 0x1813b3962: and cl, dil
    rcx = t86;

    // 0x1813b3968: mov r10, qword ptr [rbp - 0x88]
    r10 = v3829;

    // 0x1813b3983: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3521;

    // 0x1813b398a: xor rsi, rdx
    rsi = t87;

    // 0x1813b398d: imul rsi, rdx
    rsi = t88;

    // 0x1813b3991: mov rcx, rsi
    rcx = v10693;

    // 0x1813b3994: shr rcx, 0x3c
    rcx = t89;

    // 0x1813b3998: mov r9, rsi
    r9 = v10693;

    // 0x1813b399b: shr r9, 0x20
    r9 = t90;

    // 0x1813b399f: shr r9, cl
    r9 = t91;

    // 0x1813b39a2: xor r9, rsi
    r9 = t92;

    // 0x1813b39a5: imul r9, rdx
    r9 = t93;

    // 0x1813b39a9: xor r9, qword ptr [rbp - 0x128]
    r9 = t94;

    // 0x1813b39b2: mov rax, r14
    rax = v9923;

    // 0x1813b39c1: sub rsi, r8
    rsi = v10751;

    // 0x1813b39cf: sub r9, r8
    r9 = v10733;

    // 0x1813b39d2: sub r9, rsi
    r9 = v10778;

    // 0x1813b39df: add rdi, r9
    rdi = t95;

    // 0x1813b39e2: mov cl, byte ptr [rbp - 0x1a]
    rcx = t96;

    // 0x1813b39e5: and cl, byte ptr [rbp - 0x19]
    rcx = t97;

    // 0x1813b39e8: and cl, byte ptr [rbp - 0x1b]
    rcx = t98;

    // 0x1813b39eb: mov r14d, ecx
    r14 = t99;

    // 0x1813b39f0: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3087;

    // 0x1813b3a04: mov rax, qword ptr [rbp - 0xc8]
    rax = v3842;

    // 0x1813b3a0b: xor rax, rdx
    rax = t100;

    // 0x1813b3a0e: imul rax, rdx
    rax = t101;

    // 0x1813b3a12: mov rcx, rax
    rcx = v10845;

    // 0x1813b3a15: shr rcx, 0x3c
    rcx = t102;

    // 0x1813b3a19: mov r9, rax
    r9 = v10845;

    // 0x1813b3a1c: shr r9, 0x20
    r9 = t103;

    // 0x1813b3a20: shr r9, cl
    r9 = t104;

    // 0x1813b3a23: movzx ecx, r14b
    rcx = t105;

    // 0x1813b3a2a: mov r14, rcx
    r14 = v10878;

    // 0x1813b3a2d: xor r9, rax
    r9 = t106;

    // 0x1813b3a30: imul r9, rdx
    r9 = t107;

    // 0x1813b3a34: xor r9, qword ptr [rbp - 0x120]
    r9 = t108;

    // 0x1813b3a47: add rcx, r8
    rcx = v10633;

    // 0x1813b3a4a: sub r9, r8
    r9 = v10898;

    // 0x1813b3a4d: sub r9, rsi
    r9 = v10930;

    // 0x1813b3a50: sub r9, rdi
    r9 = v10938;

    // 0x1813b3a5d: sub rsi, rcx
    rsi = v10954;

    // 0x1813b3a67: sub r9, rsi
    r9 = v10946;

    // 0x1813b3a74: add rdi, r9
    rdi = t109;

    // 0x1813b3a77: add rcx, qword ptr [rbp - 0x98]
    rcx = v4454;

    // 0x1813b3a7e: add rcx, rsi
    rcx = v10988;

    // 0x1813b3a92: add rdx, rdi
    rdx = v11006;

    // 0x1813b3a95: mov r8, rdx
    r8 = v11018;

    // 0x1813b3aa6: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4467;

    // 0x1813b3ab0: sub rdx, rbx
    rdx = v11043;

    // 0x1813b3ab3: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4441;

    // 0x1813b3aba: mov rcx, r10
    rcx = v11058;

    // 0x1813b3abd: sbb rcx, r10
    rcx = v11060;

    // 0x1813b3ac0: add rdx, qword ptr [rbp - 0xc0]
    rdx = v4599;

    // 0x1813b3acb: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4195;

    // 0x1813b3ada: add rdx, rbx
    rdx = v11041;

    // 0x1813b3aea: mov r10, qword ptr [rbp - 0x28]
    r10 = v9873;

    // 0x1813b3af2: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3565;

    // 0x1813b3b00: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4586;

    // 0x1813b3b07: mov r8, qword ptr [rbp - 0x108]
    r8 = v4493;

    // 0x1813b3b0e: sub rdx, r8
    rdx = v11151;

    // 0x1813b3b11: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4480;

    // 0x1813b3b18: mov r10, qword ptr [rbp - 0x100]
    r10 = v4571;

    // 0x1813b3b1f: sbb r10, rsi
    r10 = v11165;

    // 0x1813b3b2a: add rdx, r8
    rdx = v11153;

    // 0x1813b3b40: mov rcx, r14
    rcx = v10885;

    // 0x1813b3b43: or rcx, rax
    rcx = v10964;

    // 0x1813b3b54: mov r10, r11
    r10 = v10452;

    // 0x1813b3b65: add rcx, r15
    rcx = v11271;

    // 0x1813b3b68: mov r12, qword ptr [rbp - 0x30]
    r12 = v10458;

    // 0x1813b3b74: sub r15, rcx
    r15 = v11267;

    // 0x1813b3b81: add rcx, r15
    rcx = v11306;

    // 0x1813b3b84: mov r11, qword ptr [rbp - 0x90]
    r11 = v10554;

    // 0x1813b3b93: sub r15, rcx
    r15 = v11298;

    // 0x1813b3ba0: add rcx, r15
    rcx = v11341;

    // 0x1813b3ba3: mov rdx, qword ptr [rbp - 8]
    rdx = v10761;

    // 0x1813b3baf: sub r15, rcx
    r15 = v11333;

    // 0x1813b3bbc: add rsi, r15
    rsi = v11376;

    // 0x1813b3bbf: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10664;

    // 0x1813b3bce: sub r15, rsi
    r15 = v11368;

    // 0x1813b3bdb: add r13, r15
    r13 = v11411;

    // 0x1813b3be2: mov r8, rax
    r8 = v10964;

    // 0x1813b3be5: or r8, rdx
    r8 = v11351;

    // 0x1813b3be8: or r8, r14
    r8 = v10885;

    // 0x1813b3beb: or r8, rcx
    r8 = v11386;

    // 0x1813b3bf8: imul rax, qword ptr [rbp - 0xb0]
    rax = t110;

    // 0x1813b3c00: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4305;

    // 0x1813b3c07: or rsi, r8
    rsi = v11454;

    // 0x1813b3c0a: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4367;

    // 0x1813b3c11: imul rcx, rsi
    rcx = v11463;

    // 0x1813b3c15: add rcx, rax
    rcx = t111;

    // 0x1813b3c1c: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4411;

    // 0x1813b3c23: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4519;

    // 0x1813b3c2e: mov rax, qword ptr [rbp - 0x158]
    rax = v4388;

    // 0x1813b3c38: add rdx, rcx
    rdx = v11492;

    // 0x1813b3c3b: add rdx, qword ptr [rbp - 0x160]
    rdx = v4689;

    // 0x1813b3c4a: mov r9, qword ptr [rbp - 0x40]
    r9 = v4614;

    // 0x1813b3c52: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3842;

    // 0x1813b3c59: sub rcx, rax
    rcx = v11545;

    // 0x1813b3c5c: imul rcx, rsi
    rcx = v11547;

    // 0x1813b3c60: add rcx, rax
    rcx = v11555;

    // 0x1813b3c71: mov r14, qword ptr [rbp - 0x48]
    r14 = v2817;

    // 0x1813b3c78: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2813;

    // 0x1813b3c7c: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4532;

    // 0x1813b3c83: sub rcx, rdx
    rcx = t112;

    // 0x1813b3c86: sub rcx, rax
    rcx = t113;

    // 0x1813b3c89: mov rdi, rcx
    rdi = v11601;

    // 0x1813b3c96: add rcx, rdi
    rcx = t114;

    // 0x1813b3ca9: imul rcx, rsi
    rcx = v11613;

    // 0x1813b3cad: add rdx, rcx
    rdx = t115;

    // 0x1813b3cb7: mov rax, qword ptr [rbp - 0x188]
    rax = v4545;

    // 0x1813b3cbe: sub rax, r9
    rax = v11662;

    // 0x1813b3cc1: imul rax, rsi
    rax = v11664;

    // 0x1813b3cc5: add rax, r9
    rax = v11672;

    // 0x1813b3ce4: mov rax, r12
    rax = v11281;

    // 0x1813b3ce7: or rax, r10
    rax = v11265;

    // 0x1813b3cea: or rax, r11
    rax = v11316;

    // 0x1813b3cf1: mov rdi, r11
    rdi = v11316;

    // 0x1813b3cf4: or rdi, r12
    rdi = v11281;

    // 0x1813b3d13: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3521;

    // 0x1813b3d1a: add rdx, r11
    rdx = v11754;

    // 0x1813b3d2b: add r9, r11
    r9 = v11750;

    // 0x1813b3d2e: mov rcx, r10
    rcx = v11265;

    // 0x1813b3d35: add r12, rcx
    r12 = v11798;

    // 0x1813b3d38: sub r9, rcx
    r9 = v11788;

    // 0x1813b3d3b: sub rdx, rcx
    rdx = v11756;

    // 0x1813b3d42: add r12, r9
    r12 = v11826;

    // 0x1813b3d45: sub rdx, r9
    rdx = v11818;

    // 0x1813b3d4c: add rdx, r12
    rdx = v11830;

    // 0x1813b3d56: or rax, r8
    rax = v11441;

    // 0x1813b3d71: add rax, rcx
    rax = v11882;

    // 0x1813b3d74: imul rax, qword ptr [rbp - 0x1a0]
    rax = t116;

    // 0x1813b3d91: mov rax, r10
    rax = v11265;

    // 0x1813b3da2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4348;

    // 0x1813b3da9: imul r12, rdx
    r12 = t117;

    // 0x1813b3dbb: mov rcx, rax
    rcx = v11925;

    // 0x1813b3dc2: add rcx, r12
    rcx = v11921;

    // 0x1813b3dd3: imul r11, rdx
    r11 = t118;

    // 0x1813b3dd7: add r11, rax
    r11 = v11951;

    // 0x1813b3dde: imul rdx, r10
    rdx = t119;

    // 0x1813b3de2: add rdx, rax
    rdx = v11967;

    // 0x1813b3de5: add rcx, r11
    rcx = v11937;

    // 0x1813b3de8: sub rdx, r11
    rdx = v11971;

    // 0x1813b3def: add rdx, rcx
    rdx = v11979;

    // 0x1813b3e09: sub rcx, rsi
    rcx = v12020;

    // 0x1813b3e0c: mov rdx, qword ptr [rbp - 8]
    rdx = v10761;

    // 0x1813b3e14: sub rax, rsi
    rax = v12018;

    // 0x1813b3e17: sub rax, rcx
    rax = v12036;

    // 0x1813b3e24: add rdi, rax
    rdi = v12052;

    // 0x1813b3e27: add rcx, rsi
    rcx = v11729;

    // 0x1813b3e34: add rax, rcx
    rax = v12070;

    // 0x1813b3e37: mov r10, qword ptr [rbp - 0x28]
    r10 = v11245;

    // 0x1813b3e3f: add rax, rdi
    rax = v12072;

    // 0x1813b3e61: add rcx, rax
    rcx = v12111;

    // 0x1813b3e7c: add rsi, rax
    rsi = v12127;

    // 0x1813b3e83: add rsi, rcx
    rsi = v12129;

    // 0x1813b3ea9: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4454;

    // 0x1813b3eb0: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4599;

    // 0x1813b3ec7: add rsi, rcx
    rsi = v12186;

    // 0x1813b3ece: add rax, rdi
    rax = v12172;

    // 0x1813b3ede: add rcx, rsi
    rcx = v12216;

    // 0x1813b3ef2: add rax, qword ptr [rbp - 0x10]
    rax = t120;

    // 0x1813b3ef6: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4506;

    // 0x1813b3f0d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10885;

    // 0x1813b3f15: add rcx, rax
    rcx = v12265;

    // 0x1813b3f2a: sub r15, r13
    r15 = v11403;

    // 0x1813b3f37: add rax, r15
    rax = v12317;

    // 0x1813b3f3e: add r9, rsi
    r9 = v12253;

    // 0x1813b3f41: add r9, qword ptr [rbp - 0x68]
    r9 = v12331;

    // 0x1813b3f45: add r9, qword ptr [rbp - 0x60]
    r9 = v12339;

    // 0x1813b3f49: add r9, qword ptr [rbp - 0x58]
    r9 = v12347;

    // 0x1813b3f4d: add r9, qword ptr [rbp - 0x70]
    r9 = v12355;

    // 0x1813b3f51: add r9, r13
    r9 = v12363;

    // 0x1813b3f54: add r9, rax
    r9 = v12371;

    // 0x1813b3f68: mov r12, rbx
    r12 = v11127;

    // 0x1813b3f72: pop rbp
    rbp = v2057;

    // 0x180d428e9: mov rbp, rsp
    rbp = v12420;

    // 0x180d428f3: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180d428fb: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v12224;

    // 0x180d42943: mov rsi, rcx
    rsi = v12492;

    // 0x180d42956: mov rsi, rax
    rsi = v12512;

    // 0x180d42959: imul rsi, r13
    rsi = v12520;

    // 0x180d42971: mov r10, r8
    r10 = v12543;

    // 0x180d42998: mov r15, r10
    r15 = v12545;

    // 0x180d429af: mov rbx, r10
    rbx = v12605;

    // 0x180d429b6: mov rdi, qword ptr [r12]
    rdi = v11026;

    // 0x180d429ca: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x180d429cf: sub rax, r8
    rax = v12633;

    // 0x180d429d2: add rdx, r8
    rdx = v12649;

    // 0x180d429dc: mov rsi, qword ptr [r12 + 0x38]
    rsi = v11469;

    // 0x180d429e9: add rdx, rax
    rdx = v12667;

    // 0x180d429ec: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d429f8: mov rax, qword ptr [r12 + 0x78]
    rax = v11559;

    // 0x180d42a04: mov rax, qword ptr [r12 + 0x80]
    rax = v11643;

    // 0x180d42a13: mov rax, qword ptr [r12 + 0xc8]
    rax = v11850;

    // 0x180d42a1f: mov rax, qword ptr [r12 + 0xf0]
    rax = v11892;

    // 0x180d42a36: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180d42a45: mov rsi, qword ptr [r12 + 0x138]
    rsi = v11999;

    // 0x180d42a72: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180d42acc: mov rsi, rcx
    rsi = v12492;

    // 0x180d42af1: add rdx, rdi
    rdx = v12950;

    // 0x180d42b62: imul rdi, r13
    rdi = v13078;

    // 0x180d42b87: add rdx, rsi
    rdx = v13135;

    // 0x180d42ba6: mov rdx, rax
    rdx = v12776;

    // 0x180d42bb0: mov rcx, rdx
    rcx = v13181;

    // 0x180d42bb7: mov rsi, rdx
    rsi = v13181;

    // 0x180d42bce: mov r11, rax
    r11 = v12776;

    // 0x180d42bd8: mov rcx, r11
    rcx = v13228;

    // 0x180d42bdf: mov rdx, r11
    rdx = v13228;

    // 0x180d42c01: mov r8, rax
    r8 = v12776;

    // 0x180d42c0b: mov rcx, r8
    rcx = v13290;

    // 0x180d42c12: mov r11, r8
    r11 = v13290;

    // 0x180d42c54: mov rcx, rax
    rcx = v13371;

    // 0x180d42c5b: mov r8, rax
    r8 = v13371;

    // 0x180d42c7c: mov rdi, r9
    rdi = v13157;

    // 0x180d42ca6: mov r8, rcx
    r8 = v13461;

    // 0x180d42ca9: mov r9, rcx
    r9 = v13461;

    // 0x180d42cac: xor r8, rax
    r8 = v13465;

    // 0x180d42cb3: mov rcx, r8
    rcx = v13478;

    // 0x180d42cba: mov rsi, r8
    rsi = v13478;

    // 0x180d42cce: mov rbx, r9
    rbx = v13469;

    // 0x180d42cd1: xor rbx, r11
    rbx = v13507;

    // 0x180d42cd8: mov rcx, rbx
    rcx = v13518;

    // 0x180d42cdf: mov rdx, rbx
    rdx = v13518;

    // 0x180d42d01: mov rax, rdi
    rax = v13452;

    // 0x180d42d08: mov r15, rdi
    r15 = v13452;

    // 0x180d42d3c: add rax, rdi
    rax = v13626;

    // 0x180d42d3f: imul rax, r8
    rax = v13628;

    // 0x180d42d43: mov r12, rax
    r12 = v13636;

    // 0x180d42d73: mov r8, r9
    r8 = v13469;

    // 0x180d42d76: xor r8, rsi
    r8 = v13686;

    // 0x180d42d7d: mov rcx, r8
    rcx = v13697;

    // 0x180d42d84: mov r11, r8
    r11 = v13697;

    // 0x180d42dbe: mov r8, r9
    r8 = v13469;

    // 0x180d42dc8: xor r8, rsi
    r8 = v13770;

    // 0x180d42dcf: mov rcx, r8
    rcx = v13792;

    // 0x180d42dd6: mov r11, r8
    r11 = v13792;

    // 0x180d42e0e: mov r11, r9
    r11 = v13469;

    // 0x180d42e11: xor r11, r8
    r11 = v13865;

    // 0x180d42e18: mov rcx, r11
    rcx = v13876;

    // 0x180d42e1f: mov rsi, r11
    rsi = v13876;

    // 0x180d42e3d: mov rbx, r10
    rbx = v12657;

    // 0x180d42e40: xor rbx, r11
    rbx = t121;

    // 0x180d42e43: imul rbx, r11
    rbx = t122;

    // 0x180d42e47: mov rcx, rbx
    rcx = v13934;

    // 0x180d42e4a: shr rcx, 0x3c
    rcx = t123;

    // 0x180d42e4e: mov rdx, rbx
    rdx = v13934;

    // 0x180d42e51: shr rdx, 0x20
    rdx = t124;

    // 0x180d42e55: shr rdx, cl
    rdx = t125;

    // 0x180d42e65: xor rdx, rbx
    rdx = t126;

    // 0x180d42e68: imul rdx, r11
    rdx = t127;

    // 0x180d42e76: mov r11, r10
    r11 = v12657;

    // 0x180d42e79: xor r11, rsi
    r11 = t128;

    // 0x180d42e7c: imul r11, rsi
    r11 = t129;

    // 0x180d42e80: mov rcx, r11
    rcx = v13995;

    // 0x180d42e83: shr rcx, 0x3c
    rcx = t130;

    // 0x180d42e87: mov rbx, r11
    rbx = v13995;

    // 0x180d42e8a: shr rbx, 0x20
    rbx = t131;

    // 0x180d42e8e: shr rbx, cl
    rbx = t132;

    // 0x180d42e91: xor rbx, r11
    rbx = t133;

    // 0x180d42e94: imul rbx, rsi
    rbx = t134;

    // 0x180d42ebb: mov rax, qword ptr [rbp - 0x30]
    rax = v12444;

    // 0x180d42ec1: mov r13, qword ptr [rbp - 0x60]
    r13 = v12586;

    // 0x180d42ec8: sub rdi, r8
    rdi = v14071;

    // 0x180d42ee6: xor rbx, rdx
    rbx = t135;

    // 0x180d42f04: mov rbx, r10
    rbx = v12657;

    // 0x180d42f07: xor rbx, r11
    rbx = t136;

    // 0x180d42f0a: imul rbx, r11
    rbx = t137;

    // 0x180d42f0e: mov rcx, rbx
    rcx = v14182;

    // 0x180d42f11: shr rcx, 0x3c
    rcx = t138;

    // 0x180d42f15: mov r14, rbx
    r14 = v14182;

    // 0x180d42f18: shr r14, 0x20
    r14 = t139;

    // 0x180d42f1c: shr r14, cl
    r14 = t140;

    // 0x180d42f1f: xor r14, rbx
    r14 = t141;

    // 0x180d42f22: imul r14, r11
    r14 = t142;

    // 0x180d42f26: xor r14, rdx
    r14 = t143;

    // 0x180d42f36: sete sil
    rsi = t144;

    // 0x180d42f48: mov rbx, r10
    rbx = v12657;

    // 0x180d42f4b: xor rbx, r11
    rbx = t145;

    // 0x180d42f4e: imul rbx, r11
    rbx = t146;

    // 0x180d42f52: mov rcx, rbx
    rcx = v14256;

    // 0x180d42f55: shr rcx, 0x3c
    rcx = t147;

    // 0x180d42f59: mov r14, rbx
    r14 = v14256;

    // 0x180d42f5c: shr r14, 0x20
    r14 = t148;

    // 0x180d42f60: shr r14, cl
    r14 = t149;

    // 0x180d42f63: xor r14, rbx
    r14 = t150;

    // 0x180d42f66: imul r14, r11
    r14 = t151;

    // 0x180d42f6a: xor r14, rdx
    r14 = t152;

    // 0x180d42f7a: sete bl
    rbx = t153;

    // 0x180d42f8a: xor r10, r11
    r10 = t154;

    // 0x180d42f8d: imul r10, r11
    r10 = t155;

    // 0x180d42f91: mov rcx, r10
    rcx = v14328;

    // 0x180d42f94: shr rcx, 0x3c
    rcx = t156;

    // 0x180d42f98: mov rax, r10
    rax = v14328;

    // 0x180d42f9b: shr rax, 0x20
    rax = t157;

    // 0x180d42f9f: shr rax, cl
    rax = t158;

    // 0x180d42fa2: xor rax, r10
    rax = t159;

    // 0x180d42fa5: imul rax, r11
    rax = t160;

    // 0x180d42fa9: xor rax, rdx
    rax = t161;

    // 0x180d42fb3: lea rcx, [rdi + rax]
    rcx = t162;

    // 0x180d42fb7: sub rcx, r12
    rcx = v14386;

    // 0x180d42fc4: add r10, rcx
    r10 = t163;

    // 0x180d42fc7: and sil, byte ptr [rbp - 1]
    rsi = t164;

    // 0x180d42fcb: and sil, bl
    rsi = t165;

    // 0x180d42fce: movzx eax, sil
    rax = t166;

    // 0x180d42feb: mov rcx, rdi
    rcx = v14115;

    // 0x180d42fee: sub rcx, rax
    rcx = v14459;

    // 0x180d43008: mov r14, qword ptr [rbp - 0x68]
    r14 = v12830;

    // 0x180d4300c: mov r11, r14
    r11 = v14481;

    // 0x180d4300f: xor r11, rdx
    r11 = v14479;

    // 0x180d43016: mov rcx, r11
    rcx = v14492;

    // 0x180d4301d: mov rbx, r11
    rbx = v14492;

    // 0x180d43034: mov r11, r14
    r11 = v14481;

    // 0x180d43037: xor r11, r13
    r11 = v14528;

    // 0x180d4303e: mov rcx, r11
    rcx = v14539;

    // 0x180d43045: mov rax, r11
    rax = v14539;

    // 0x180d4305a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12444;

    // 0x180d4305e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12605;

    // 0x180d43095: mov rbx, r14
    rbx = v14481;

    // 0x180d43098: mov r13, r14
    r13 = v14481;

    // 0x180d4309b: xor rbx, r11
    rbx = v14648;

    // 0x180d430a2: mov rcx, rbx
    rcx = v14661;

    // 0x180d430a9: mov r14, rbx
    r14 = v14661;

    // 0x180d430da: mov rbx, r13
    rbx = v14652;

    // 0x180d430dd: mov r11, r13
    r11 = v14652;

    // 0x180d430e0: xor rbx, r14
    rbx = v14724;

    // 0x180d430e7: mov rcx, rbx
    rcx = v14737;

    // 0x180d430ee: mov r13, rbx
    r13 = v14737;

    // 0x180d430f5: shr r13, cl
    r13 = v14752;

    // 0x180d4312c: xor r11, rbx
    r11 = v14828;

    // 0x180d43133: mov rcx, r11
    rcx = v14837;

    // 0x180d4313a: mov rdx, r11
    rdx = v14837;

    // 0x180d43158: sub rdi, r12
    rdi = v14895;

    // 0x180d4315b: sub rdi, r10
    rdi = v14903;

    // 0x180d4315e: sub rdi, r9
    rdi = v14911;

    // 0x180d4316e: add r15, qword ptr [rbp - 0xc0]
    r15 = v12620;

    // 0x180d43179: add r15, qword ptr [rbp - 0x18]
    r15 = v14945;

    // 0x180d4317d: add r15, qword ptr [rbp - 0xc8]
    r15 = v14953;

    // 0x180d43184: add r15, r9
    r15 = v14961;

    // 0x180d4319e: mov r8, rdx
    r8 = v14989;

    // 0x180d431a5: add rcx, rax
    rcx = v14979;

    // 0x180d431b6: mov rax, qword ptr [rbp - 0x30]
    rax = v12444;

    // 0x180d431bd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12686;

    // 0x180d431c1: sub rdx, rsi
    rdx = t167;

    // 0x180d431ce: add rcx, rdx
    rcx = t168;

    // 0x180d431d1: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v13841;

    // 0x180d431e1: mov r9, rax
    r9 = v15034;

    // 0x180d431e7: mov rax, qword ptr [rbp - 0x88]
    rax = v14424;

    // 0x180d431ee: or rax, qword ptr [rbp - 0x98]
    rax = v14133;

    // 0x180d431f9: mov rbx, qword ptr [rbp - 0x48]
    rbx = v14594;

    // 0x180d431fd: or rbx, r8
    rbx = v15000;

    // 0x180d43200: or rbx, rax
    rbx = v15080;

    // 0x180d4322b: mov rax, rbx
    rax = v15107;

    // 0x180d4322e: or rax, rsi
    rax = v15156;

    // 0x180d43239: add rdx, rcx
    rdx = v15134;

    // 0x180d43245: mov r10, qword ptr [rbp - 0x70]
    r10 = v13157;

    // 0x180d43249: mov rdi, r10
    rdi = v15207;

    // 0x180d4324f: mov rax, qword ptr [rbp - 0xf8]
    rax = v12724;

    // 0x180d43256: sub rdi, rax
    rdi = t169;

    // 0x180d4325e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v14053;

    // 0x180d43265: or r8, qword ptr [rbp - 0xb0]
    r8 = v13592;

    // 0x180d4326c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v13469;

    // 0x180d43273: sub r9, rax
    r9 = t169;

    // 0x180d43276: sub r9, rdi
    r9 = v15243;

    // 0x180d43279: imul r9, r8
    r9 = v15251;

    // 0x180d4327d: add r9, rdi
    r9 = v15259;

    // 0x180d43280: add rax, r9
    rax = t170;

    // 0x180d43283: neg r9
    r9 = t171;

    // 0x180d4328a: add r9, rax
    r9 = v15271;

    // 0x180d4328d: mov rcx, r10
    rcx = v15207;

    // 0x180d43293: mov rdi, r11
    rdi = v15301;

    // 0x180d4329a: mov r10, r11
    r10 = v15301;

    // 0x180d432a3: mov r15, r11
    r15 = v15322;

    // 0x180d432a9: mov rdi, rcx
    rdi = v15299;

    // 0x180d432af: mov r13, r15
    r13 = v15331;

    // 0x180d432b5: add r10, rdi
    r10 = v15314;

    // 0x180d432bb: mov r14, r10
    r14 = v15365;

    // 0x180d432be: sub r10, r13
    r10 = v15365;

    // 0x180d432e0: mov r12, qword ptr [rbp - 0x90]
    r12 = v12405;

    // 0x180d432e7: mov r11, qword ptr [rbp - 0x20]
    r11 = v15013;

    // 0x180d43311: mov rcx, qword ptr [rbp - 0x108]
    rcx = v12737;

    // 0x180d43318: sub r10, rcx
    r10 = t172;

    // 0x180d4331b: add r10, rax
    r10 = v15531;

    // 0x180d43328: mov rdi, qword ptr [rbp - 0x110]
    rdi = v12763;

    // 0x180d4332f: imul rdx, rdi
    rdx = t173;

    // 0x180d4333d: imul rax, rdi
    rax = t174;

    // 0x180d43346: mov r9, qword ptr [rbp - 0x38]
    r9 = v15160;

    // 0x180d4334e: add rax, rdx
    rax = v15551;

    // 0x180d43351: sub rdx, rcx
    rdx = t175;

    // 0x180d43354: sub rdx, r10
    rdx = v15579;

    // 0x180d43357: imul rdx, r8
    rdx = v15587;

    // 0x180d4335b: add rdx, r10
    rdx = v15595;

    // 0x180d4335e: add rcx, rdx
    rcx = t176;

    // 0x180d43361: neg rdx
    rdx = t177;

    // 0x180d43368: add rdx, rcx
    rdx = v15607;

    // 0x180d43373: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12750;

    // 0x180d43377: mov rdi, qword ptr [rbp - 0x70]
    rdi = v13157;

    // 0x180d4337b: sub rcx, rdi
    rcx = v15646;

    // 0x180d43382: mov r10, r9
    r10 = v15565;

    // 0x180d43385: add rcx, rdi
    rcx = v15648;

    // 0x180d43398: mov r14, r12
    r14 = v15429;

    // 0x180d433a5: mov rcx, qword ptr [rbp - 0x118]
    rcx = v12778;

    // 0x180d433ac: imul rax, rcx
    rax = t178;

    // 0x180d433b0: sub rcx, rdi
    rcx = v15698;

    // 0x180d433b3: or rsi, qword ptr [rbp - 0x10]
    rsi = v15080;

    // 0x180d433bb: sub rax, rdi
    rax = v15700;

    // 0x180d433be: sub rax, rsi
    rax = v15723;

    // 0x180d433c1: sub rcx, rsi
    rcx = v15704;

    // 0x180d433cd: add rdx, rax
    rdx = v15749;

    // 0x180d433d0: sub rcx, rax
    rcx = v15739;

    // 0x180d433d8: add rcx, rdx
    rcx = v15753;

    // 0x180d433ed: mov rdx, qword ptr [rbp - 0x120]
    rdx = v12791;

    // 0x180d433f4: imul rax, rdx
    rax = t179;

    // 0x180d433f8: sub rax, rdi
    rax = v15796;

    // 0x180d433fb: imul rax, r8
    rax = v15800;

    // 0x180d433ff: sub rdx, rdi
    rdx = v15794;

    // 0x180d43402: sub rdx, rax
    rdx = t180;

    // 0x180d43409: add rdx, rax
    rdx = v15808;

    // 0x180d4340c: add rdx, rdi
    rdx = v15832;

    // 0x180d4340f: mov rax, rdx
    rax = v15840;

    // 0x180d43412: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v12884;

    // 0x180d43419: mov r8, qword ptr [rbp - 0x128]
    r8 = v12817;

    // 0x180d43420: sub r8, rsi
    r8 = v15852;

    // 0x180d43423: mov rdx, qword ptr [rbp - 0x130]
    rdx = v12804;

    // 0x180d4342a: sbb rdx, 0
    rdx = v15862;

    // 0x180d43436: mov al, byte ptr [rbp - 4]
    rax = t181;

    // 0x180d43439: and al, byte ptr [rbp - 3]
    rax = t182;

    // 0x180d4343c: and al, byte ptr [rbp - 1]
    rax = t183;

    // 0x180d4343f: mov ecx, eax
    rcx = t184;

    // 0x180d43448: mov rax, qword ptr [rbp - 0x78]
    rax = v12605;

    // 0x180d4344f: mov r9, qword ptr [rbp - 0x30]
    r9 = v12444;

    // 0x180d43456: mov r11, rax
    r11 = v15922;

    // 0x180d43461: movzx r12d, cl
    r12 = t185;

    // 0x180d43465: mov rax, qword ptr [rbp - 0x60]
    rax = v12586;

    // 0x180d43476: mov rdi, qword ptr [rbp - 0x40]
    rdi = v14635;

    // 0x180d4348b: mov rax, qword ptr [rbp - 0x80]
    rax = v12488;

    // 0x180d43497: mov rax, r11
    rax = v15929;

    // 0x180d4349a: or rax, r9
    rax = v16018;

    // 0x180d4349d: or rax, r12
    rax = v16036;

    // 0x180d434a0: or rax, rdi
    rax = v16043;

    // 0x180d434a3: or rax, rcx
    rax = v16050;

    // 0x180d434aa: mov rdi, rdx
    rdi = v16064;

    // 0x180d434b0: add rax, rsi
    rax = v15850;

    // 0x180d434c4: mov rax, qword ptr [rbp - 0x68]
    rax = v12830;

    // 0x180d434d6: mov rdx, rax
    rdx = v16123;

    // 0x180d434ea: add rax, qword ptr [rbp - 0x148]
    rax = v13007;

    // 0x180d43502: mov r14, qword ptr [rbp - 0x150]
    r14 = v12856;

    // 0x180d43509: mov rsi, r14
    rsi = v16168;

    // 0x180d4351a: mov rax, r14
    rax = v16168;

    // 0x180d43520: mov r13, rax
    r13 = v16180;

    // 0x180d43523: add rdx, rsi
    rdx = v16172;

    // 0x180d43526: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v12843;

    // 0x180d43531: add rdi, rdx
    rdi = v16187;

    // 0x180d43534: or rcx, r9
    rcx = v16018;

    // 0x180d43537: mov rsi, rcx
    rsi = v16209;

    // 0x180d43548: mov r9, rcx
    r9 = v16218;

    // 0x180d43559: mov rax, rcx
    rax = v16218;

    // 0x180d4355f: mov r15, rax
    r15 = v16234;

    // 0x180d43562: add rdx, r9
    rdx = v16226;

    // 0x180d43569: mov rbx, rsi
    rbx = v16249;

    // 0x180d43570: add rbx, rdx
    rbx = v16241;

    // 0x180d43573: add r15, r13
    r15 = v16185;

    // 0x180d43583: mov rax, r14
    rax = v16168;

    // 0x180d43589: mov r8, rax
    r8 = v16287;

    // 0x180d4358c: mov rdi, rdx
    rdi = v16288;

    // 0x180d4359d: mov rax, rcx
    rax = v16218;

    // 0x180d435a3: mov rcx, rax
    rcx = v16304;

    // 0x180d435a6: add rdx, r11
    rdx = v16296;

    // 0x180d435ad: add rsi, rdx
    rsi = v16311;

    // 0x180d435b4: add rdi, r10
    rdi = v16331;

    // 0x180d435b7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v12843;

    // 0x180d435cf: mov r11, qword ptr [rbp - 0x158]
    r11 = v12869;

    // 0x180d435d6: add r8, r11
    r8 = v16358;

    // 0x180d435dc: add r8, rax
    r8 = v16360;

    // 0x180d435e2: mov rdi, rdx
    rdi = v16343;

    // 0x180d435e5: add r8, rcx
    r8 = v16376;

    // 0x180d435f3: add r15, r8
    r15 = v16414;

    // 0x180d435f9: mov r12, qword ptr [rbp - 0x40]
    r12 = v15980;

    // 0x180d435fd: or r12, qword ptr [rbp - 0x28]
    r12 = v15922;

    // 0x180d43601: mov rax, r14
    rax = v16168;

    // 0x180d43611: add rdx, r10
    rdx = v16331;

    // 0x180d43618: add rdi, rdx
    rdi = v16452;

    // 0x180d4361b: add rax, rcx
    rax = v16309;

    // 0x180d43621: sub rax, r8
    rax = v16472;

    // 0x180d43624: sbb rdi, r9
    rdi = v16480;

    // 0x180d4362f: add rax, r15
    rax = v16418;

    // 0x180d43635: mov r12, qword ptr [rbp - 0x90]
    r12 = v12405;

    // 0x180d43659: mov r9, qword ptr [rbp - 0x160]
    r9 = v12711;

    // 0x180d43660: mov r10, qword ptr [rbp - 0xc0]
    r10 = v12620;

    // 0x180d4366b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v13452;

    // 0x180d43676: mov rsi, rax
    rsi = v16570;

    // 0x180d43684: sub rax, rcx
    rax = v16570;

    // 0x180d43697: mov r14, qword ptr [rbp - 0x48]
    r14 = v14594;

    // 0x180d4369f: sub rsi, rcx
    rsi = v16576;

    // 0x180d436a2: sub rsi, rdi
    rsi = v16628;

    // 0x180d436c6: add rdx, rax
    rdx = v16656;

    // 0x180d436c9: add rdx, rcx
    rdx = v16668;

    // 0x180d436cc: add rdx, rdi
    rdx = v16676;

    // 0x180d436cf: mov r15, qword ptr [rbp - 0x18]
    r15 = v14989;

    // 0x180d436d7: add rdx, r8
    rdx = v16684;

    // 0x180d43709: mov rdx, r10
    rdx = v16564;

    // 0x180d4370c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v12884;

    // 0x180d43713: sub rdx, rsi
    rdx = v16744;

    // 0x180d4371d: add rcx, rsi
    rcx = v16746;

    // 0x180d43732: add rcx, qword ptr [rbp - 0x100]
    rcx = t186;

    // 0x180d43739: mov rdi, qword ptr [rbp - 0x88]
    rdi = v14424;

    // 0x180d43744: add rax, rcx
    rax = v16656;

    // 0x180d4378f: add rax, r8
    rax = v16863;

    // 0x180d43792: imul rax, qword ptr [rbp - 0xb0]
    rax = v16865;

    // 0x180d437b2: sub r8, rcx
    r8 = v16877;

    // 0x180d437ca: sub r8, rdx
    r8 = v16899;

    // 0x180d437de: sub r8, rsi
    r8 = v16921;

    // 0x180d437f2: sub r8, rdi
    r8 = v16943;

    // 0x180d437f5: mov r10, r8
    r10 = v16965;

    // 0x180d43809: mov r10, r11
    r10 = v16855;

    // 0x180d4380c: add r10, r9
    r10 = v16562;

    // 0x180d43812: add r10, rcx
    r10 = v16999;

    // 0x180d43815: add r10, rdx
    r10 = v17007;

    // 0x180d43818: add r10, rsi
    r10 = v17015;

    // 0x180d4381b: add r10, rdi
    r10 = v17023;

    // 0x180d4381e: add r10, r8
    r10 = v17031;

    // 0x180d43839: pop rbp
    rbp = v12415;

    // 0x180409fc5: mov rsp, r12
    rsp = v16528;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15182;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15291;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15627;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11676;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15664;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15571;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15773;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15848;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16147;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v17097;

    // 0x18006d4e7: mov r12, rdx
    r12 = v17107;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v17105;

    // 0x18006d4f7: mov rdi, r9
    rdi = v17119;

    // 0x18006d4fe: mov r8, rdi
    r8 = v17283;

    // 0x18006d505: mov rcx, rdi
    rcx = v17283;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v13007;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v17324;

    // 0x18006d52d: sub rcx, r15
    rcx = v17326;

    // 0x18006d539: xor rdi, r8
    rdi = v17283;

    // 0x18006d540: xor rdi, r9
    rdi = v17352;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v17322;

    // 0x18006d54f: sub rcx, r12
    rcx = v17376;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v17273;

    // 0x18006d55b: sub rax, r12
    rax = v17324;

    // 0x18006d57b: xor r13, rcx
    r13 = v17424;

    // 0x18006d57e: mov rbp, rax
    rbp = v17399;

    // 0x18006d59f: xor rdx, rcx
    rdx = v17450;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v17452;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v17459;

    // 0x18006d5a8: add rbp, rax
    rbp = v17399;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = v17397;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = v17495;

    // 0x18006d5db: xor rcx, r9
    rcx = v17513;

    // 0x18006d5de: xor rcx, rax
    rcx = v17526;

    // 0x18006d5eb: imul rax, rdi
    rax = 0x0;

    // 0x18006d5f6: sub r8, rax
    r8 = v17546;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v17505;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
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
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t194;
    *(uint8_t*)0x7fff001fee7e = t195;
    *(uint8_t*)0x7fff001fee7d = t196;
    *(uint8_t*)0x7fff001fee7c = t197;
    *(uint8_t*)0x7fff001fee7b = t198;
    *(uint8_t*)0x7fff001fee7a = t199;
    *(uint8_t*)0x7fff001fee79 = t200;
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
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t208;
    *(uint8_t*)0x7fff001feebe = t209;
    *(uint8_t*)0x7fff001feebd = t210;
    *(uint8_t*)0x7fff001feebc = t211;
    *(uint8_t*)0x7fff001feebb = t212;
    *(uint8_t*)0x7fff001feeba = t213;
    *(uint8_t*)0x7fff001feeb9 = t214;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t215;
    *(uint8_t*)0x7fff001feec6 = t216;
    *(uint8_t*)0x7fff001feec5 = t217;
    *(uint8_t*)0x7fff001feec4 = t218;
    *(uint8_t*)0x7fff001feec3 = t219;
    *(uint8_t*)0x7fff001feec2 = t220;
    *(uint8_t*)0x7fff001feec1 = t221;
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
    *(uint8_t*)0x7fff001feee7 = t222;
    *(uint8_t*)0x7fff001feee6 = t223;
    *(uint8_t*)0x7fff001feee5 = t224;
    *(uint8_t*)0x7fff001feee4 = t225;
    *(uint8_t*)0x7fff001feee3 = t226;
    *(uint8_t*)0x7fff001feee2 = t227;
    *(uint8_t*)0x7fff001feee1 = t228;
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
    *(uint8_t*)0x7fff001feeff = t229;
    *(uint8_t*)0x7fff001feefe = t230;
    *(uint8_t*)0x7fff001feefd = t231;
    *(uint8_t*)0x7fff001feefc = t232;
    *(uint8_t*)0x7fff001feefb = t233;
    *(uint8_t*)0x7fff001feefa = t234;
    *(uint8_t*)0x7fff001feef9 = t235;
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
    *(uint8_t*)0x7fff001fef0f = t236;
    *(uint8_t*)0x7fff001fef0e = t237;
    *(uint8_t*)0x7fff001fef0d = t238;
    *(uint8_t*)0x7fff001fef0c = t239;
    *(uint8_t*)0x7fff001fef0b = t240;
    *(uint8_t*)0x7fff001fef0a = t241;
    *(uint8_t*)0x7fff001fef09 = t242;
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
    *(uint8_t*)0x7fff001fef37 = t243;
    *(uint8_t*)0x7fff001fef36 = t244;
    *(uint8_t*)0x7fff001fef35 = t245;
    *(uint8_t*)0x7fff001fef34 = t246;
    *(uint8_t*)0x7fff001fef33 = t247;
    *(uint8_t*)0x7fff001fef32 = t248;
    *(uint8_t*)0x7fff001fef31 = t249;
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
    *(uint8_t*)0x7fff001fef67 = t250;
    *(uint8_t*)0x7fff001fef66 = t251;
    *(uint8_t*)0x7fff001fef65 = t252;
    *(uint8_t*)0x7fff001fef64 = t253;
    *(uint8_t*)0x7fff001fef63 = t254;
    *(uint8_t*)0x7fff001fef62 = t255;
    *(uint8_t*)0x7fff001fef61 = t256;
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
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t257;
    *(uint8_t*)0x7fff001fef7e = t258;
    *(uint8_t*)0x7fff001fef7d = t259;
    *(uint8_t*)0x7fff001fef7c = t260;
    *(uint8_t*)0x7fff001fef7b = t261;
    *(uint8_t*)0x7fff001fef7a = t262;
    *(uint8_t*)0x7fff001fef79 = t263;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t264;
    *(uint8_t*)0x7fff001fefbe = t265;
    *(uint8_t*)0x7fff001fefbd = t266;
    *(uint8_t*)0x7fff001fefbc = t267;
    *(uint8_t*)0x7fff001fefbb = t268;
    *(uint8_t*)0x7fff001fefba = t269;
    *(uint8_t*)0x7fff001fefb9 = t270;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180408840: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f238c6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f238d1: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x23860f8c6849b7318cef5baaba623ad0;

    // 0x180f238e7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1813b21a4: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813b21de: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf773c034d431a015;

    // 0x1813b21f1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf773c034d431a016;

    // 0x1813b21f7: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v2859;

    // 0x1813b2208: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t271;
    *(uint8_t*)0x7fff001fec96 = t272;
    *(uint8_t*)0x7fff001fec95 = t273;
    *(uint8_t*)0x7fff001fec94 = t274;
    *(uint8_t*)0x7fff001fec93 = t275;
    *(uint8_t*)0x7fff001fec92 = t276;
    *(uint8_t*)0x7fff001fec91 = t277;
    *(uint64_t*)0x7fff001fec90 = v2815;

    // 0x1813b2220: cmp rdi, rdx
    *(bytes<0>*)<sym> = t278;

    // 0x1813b2223: adc r8d, 0
    *(bytes<0>*)<sym> = t279;

    // 0x1813b2252: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xe2f8c21ce8ed06c5;

    // 0x1813b2265: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xe2f8c21ce8ed06c6;

    // 0x1813b226b: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3005;

    // 0x1813b22a2: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x9a80fe1062216ad8;

    // 0x1813b22a8: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2817;

    // 0x1813b22b6: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2813;

    // 0x1813b22bd: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3102;

    // 0x1813b2358: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3305;

    // 0x1813b2370: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v3232;

    // 0x1813b2399: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3294;

    // 0x1813b23ad: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3409;

    // 0x1813b23f3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa337947feae699;

    // 0x1813b23f9: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3504;

    // 0x1813b2474: cmp r10, rcx
    *(bytes<0>*)<sym> = t280;

    // 0x1813b2485: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t281;
    *(uint8_t*)0x7fff001fed66 = t282;
    *(uint8_t*)0x7fff001fed65 = t283;
    *(uint8_t*)0x7fff001fed64 = t284;
    *(uint8_t*)0x7fff001fed63 = t285;
    *(uint8_t*)0x7fff001fed62 = t286;
    *(uint8_t*)0x7fff001fed61 = t287;
    *(uint64_t*)0x7fff001fed60 = v3521;

    // 0x1813b24b1: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = t288;
    *(uint8_t*)0x7fff001fed0e = t289;
    *(uint8_t*)0x7fff001fed0d = t290;
    *(uint8_t*)0x7fff001fed0c = t291;
    *(uint8_t*)0x7fff001fed0b = t292;
    *(uint8_t*)0x7fff001fed0a = t293;
    *(uint8_t*)0x7fff001fed09 = t294;
    *(uint64_t*)0x7fff001fed08 = v3623;

    // 0x1813b24c5: cmp r14, rcx
    *(bytes<0>*)<sym> = t295;

    // 0x1813b24cc: mov dword ptr [rbp - 0xa0], r9d
    *(uint32_t*)0x7fff001fed90 = t296;

    // 0x1813b250f: cmp r14, rcx
    *(bytes<0>*)<sym> = t297;

    // 0x1813b2516: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3829;

    // 0x1813b2586: cmp r12, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x1813b258d: mov byte ptr [rbp - 0x19], r15b
    *(uint8_t*)0x7fff001fee17 = t299;
    *(uint8_t*)0x7fff001fee17 = t299;

    // 0x1813b259b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t300;
    *(uint8_t*)0x7fff001fed6e = t301;
    *(uint8_t*)0x7fff001fed6d = t302;
    *(uint8_t*)0x7fff001fed6c = t303;
    *(uint8_t*)0x7fff001fed6b = t304;
    *(uint8_t*)0x7fff001fed6a = t305;
    *(uint8_t*)0x7fff001fed69 = t306;
    *(uint64_t*)0x7fff001fed68 = v3842;

    // 0x1813b25c4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t307;
    *(uint8_t*)0x7fff001fed16 = t308;
    *(uint8_t*)0x7fff001fed15 = t309;
    *(uint8_t*)0x7fff001fed14 = t310;
    *(uint8_t*)0x7fff001fed13 = t311;
    *(uint8_t*)0x7fff001fed12 = t312;
    *(uint8_t*)0x7fff001fed11 = t313;
    *(uint64_t*)0x7fff001fed10 = v3931;

    // 0x1813b25d8: cmp r14, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x1813b25df: mov byte ptr [rbp - 0x1a], r12b
    *(uint8_t*)0x7fff001fee16 = t315;
    *(uint8_t*)0x7fff001fee16 = t315;

    // 0x1813b261c: cmp r14, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x1813b2623: mov byte ptr [rbp - 0x1b], r11b
    *(uint8_t*)0x7fff001fee15 = t317;
    *(uint8_t*)0x7fff001fee15 = t317;

    // 0x1813b263d: movzx eax, r11b
    *(bytes<0>*)<sym> = t318;
    *(bytes<0>*)<sym> = t319;

    // 0x1813b2643: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v3087;

    // 0x1813b264f: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4195;

    // 0x1813b2660: mov ecx, r8d
    *(bytes<0>*)<sym> = t320;

    // 0x1813b2692: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4305;

    // 0x1813b26c4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t321;
    *(uint8_t*)0x7fff001fed86 = t322;
    *(uint8_t*)0x7fff001fed85 = t323;
    *(uint8_t*)0x7fff001fed84 = t324;
    *(uint8_t*)0x7fff001fed83 = t325;
    *(uint8_t*)0x7fff001fed82 = t326;
    *(uint8_t*)0x7fff001fed81 = t327;
    *(uint64_t*)0x7fff001fed80 = v4348;

    // 0x1813b26dd: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t328;
    *(uint8_t*)0x7fff001fecbe = t329;
    *(uint8_t*)0x7fff001fecbd = t330;
    *(uint8_t*)0x7fff001fecbc = t331;
    *(uint8_t*)0x7fff001fecbb = t332;
    *(uint8_t*)0x7fff001fecba = t333;
    *(uint8_t*)0x7fff001fecb9 = t334;
    *(uint64_t*)0x7fff001fecb8 = v4367;

    // 0x1813b26f4: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v4388;

    // 0x1813b2708: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4411;

    // 0x1813b270f: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v3565;

    // 0x1813b271a: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4441;

    // 0x1813b2725: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4454;

    // 0x1813b2730: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4467;

    // 0x1813b273b: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4480;

    // 0x1813b2746: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4493;

    // 0x1813b2751: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v4506;

    // 0x1813b275c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4519;

    // 0x1813b276a: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t335;
    *(uint8_t*)0x7fff001fecb6 = t336;
    *(uint8_t*)0x7fff001fecb5 = t337;
    *(uint8_t*)0x7fff001fecb4 = t338;
    *(uint8_t*)0x7fff001fecb3 = t339;
    *(uint8_t*)0x7fff001fecb2 = t340;
    *(uint8_t*)0x7fff001fecb1 = t341;
    *(uint64_t*)0x7fff001fecb0 = v4532;

    // 0x1813b2778: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t342;
    *(uint8_t*)0x7fff001fecae = t343;
    *(uint8_t*)0x7fff001fecad = t344;
    *(uint8_t*)0x7fff001fecac = t345;
    *(uint8_t*)0x7fff001fecab = t346;
    *(uint8_t*)0x7fff001fecaa = t347;
    *(uint8_t*)0x7fff001feca9 = t348;
    *(uint64_t*)0x7fff001feca8 = v4545;

    // 0x1813b2786: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4558;

    // 0x1813b2794: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v4571;

    // 0x1813b27a6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4586;

    // 0x1813b27b4: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4599;

    // 0x1813b27f5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4656;

    // 0x1813b2808: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v4689;

    // 0x1813b281e: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1813b2830: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4735;

    // 0x1813b285d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4791;

    // 0x1813b2864: mov dword ptr [rbp - 0x70], r15d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1813b286f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4829;

    // 0x1813b287a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b287f: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0xf1ebc81;

    // 0x1813b28af: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4941;

    // 0x1813b28ca: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b28d7: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0xbef546;

    // 0x1813b2928: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v4614;

    // 0x1813b2963: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2968: cmp eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x372db4c;

    // 0x1813b29a4: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b29b4: mov qword ptr [r14 + rsi], r12
    *(uint64_t*)0x7fff001fec88 = v5077;

    // 0x1813b29be: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b29d2: cmp r11d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x3f37a84;

    // 0x1813b29d6: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4932;

    // 0x1813b29de: mov dword ptr [rbp - 0x9c], ecx
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1813b2a6b: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2a74: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2aaf: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2abd: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2acb: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2ad5: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2ae5: mov qword ptr [rsi + r9], r8
    *(uint64_t*)0x7fff001fec88 = v5455;

    // 0x1813b2b83: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2b8b: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2bc7: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2bd3: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2be1: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2bec: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2bfc: mov qword ptr [rcx + r10], r12
    *(uint64_t*)0x7fff001fec88 = v5821;

    // 0x1813b2c5d: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v6240;

    // 0x1813b2c9e: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2ca6: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2cea: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2cf8: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2d06: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2d11: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2dbc: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2dc2: cmp ebx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x11f7be;

    // 0x1813b2ddd: mov qword ptr [r10 + rsi], rdx
    *(uint64_t*)0x7fff001fec88 = v6192;

    // 0x1813b2e0a: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2e17: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2e2d: cmp r11d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0xc7b7185;

    // 0x1813b2eb9: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2ebf: cmp ebx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x8ddca6b;

    // 0x1813b2ede: mov qword ptr [r10 + r8], rcx
    *(uint64_t*)0x7fff001fec88 = v6567;

    // 0x1813b2f0d: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2f19: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2f2f: cmp r11d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x382450e;

    // 0x1813b2fb3: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b2fba: cmp ebx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0xb9b353f;

    // 0x1813b2fd5: mov qword ptr [r10 + rdi], rdx
    *(uint64_t*)0x7fff001fec88 = v6912;

    // 0x1813b3005: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3010: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3022: cmp r11d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0xc5e10e3;

    // 0x1813b30b3: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b30b9: cmp ebx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0xcab13fd;

    // 0x1813b30d0: mov qword ptr [r10 + rsi], rcx
    *(uint64_t*)0x7fff001fec88 = v7245;

    // 0x1813b30fa: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3107: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3121: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x26ce432;

    // 0x1813b3135: mov qword ptr [rsi + r8], rdx
    *(uint64_t*)0x7fff001fec88 = v7581;

    // 0x1813b315c: mov qword ptr [rax + rdi], rcx
    *(uint64_t*)0x7fff001fec88 = v7927;

    // 0x1813b31da: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b31e0: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0xfbd065f;

    // 0x1813b3212: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b321b: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3234: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x7b77fab;

    // 0x1813b325d: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fec88 = v8280;

    // 0x1813b328f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8343;

    // 0x1813b32d1: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b32d7: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x739271a;

    // 0x1813b330b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3314: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3329: cmp esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0xd995dee;

    // 0x1813b33aa: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b33b2: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b33ec: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b33fa: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3404: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3410: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b34ba: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b34c0: cmp ebx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0xcf5b5a6;

    // 0x1813b34df: mov qword ptr [r10 + rcx], rdx
    *(uint64_t*)0x7fff001fec88 = v8632;

    // 0x1813b350a: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3516: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b352b: cmp r11d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x30a30de;

    // 0x1813b353c: mov qword ptr [rdx + rsi], rdi
    *(uint64_t*)0x7fff001fec88 = v8968;

    // 0x1813b3563: mov qword ptr [rax + r8], rcx
    *(uint64_t*)0x7fff001fec88 = v9314;

    // 0x1813b35be: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v9425;

    // 0x1813b35cb: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b35d8: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v9471;

    // 0x1813b35f4: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfeaca103;

    // 0x1813b35fc: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1813b3605: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3658: cmp r9d, 0xa9857bb
    *(bytes<0>*)<sym> = 0xf567a846;

    // 0x1813b366b: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x567a846;

    // 0x1813b3675: cmp edx, r10d
    *(bytes<0>*)<sym> = 0xfa985700;

    // 0x1813b367f: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0xa985700;

    // 0x1813b36b6: mov qword ptr [rax + r14], r8
    *(uint64_t*)0x7fff001fec88 = v9810;

    // 0x1813b36eb: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9873;

    // 0x1813b371e: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3724: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b373d: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b3749: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b389b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x80d6051a6bc42eeb;

    // 0x1813b38bb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10458;

    // 0x1813b391c: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v10554;

    // 0x1813b3931: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v10583;

    // 0x1813b3952: mov ecx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t296;

    // 0x1813b3972: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v10664;

    // 0x1813b39c7: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v10761;

    // 0x1813b39eb: mov r14d, ecx
    *(bytes<0>*)<sym> = t349;

    // 0x1813b3a23: movzx ecx, r14b
    *(bytes<0>*)<sym> = t350;
    *(bytes<0>*)<sym> = t351;

    // 0x1813b3a3b: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t352;
    *(uint8_t*)0x7fff001fee26 = t353;
    *(uint8_t*)0x7fff001fee25 = t354;
    *(uint8_t*)0x7fff001fee24 = t355;
    *(uint8_t*)0x7fff001fee23 = t356;
    *(uint8_t*)0x7fff001fee22 = t357;
    *(uint8_t*)0x7fff001fee21 = t358;
    *(uint64_t*)0x7fff001fee20 = v10898;

    // 0x1813b3a98: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11018;

    // 0x1813b3aee: mov qword ptr [rsi + r10], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0xdf;
    *(uint8_t*)0x7fff001fec8c = 0x56;
    *(uint8_t*)0x7fff001fec8b = 0x7a;
    *(uint8_t*)0x7fff001fec8a = 0x84;
    *(uint8_t*)0x7fff001fec89 = 0x5e;
    *(uint64_t*)0x7fff001fec88 = v10091;

    // 0x1813b3af9: mov qword ptr [rbx], r8
    *(uint64_t*)0x7fff001fee40 = v11026;

    // 0x1813b3afc: mov qword ptr [rbx + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v11096;

    // 0x1813b3b30: mov qword ptr [rbx + 0x20], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v11104;

    // 0x1813b3b34: mov qword ptr [rbx + 0x28], rdx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v11183;

    // 0x1813b3b38: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v11191;

    // 0x1813b3b3c: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v10885;

    // 0x1813b3b46: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11245;

    // 0x1813b3b70: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v11283;

    // 0x1813b3b8f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11318;

    // 0x1813b3bab: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11353;

    // 0x1813b3bca: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v11388;

    // 0x1813b3c18: mov qword ptr [rbx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t359;
    *(uint8_t*)0x7fff001fee7e = t360;
    *(uint8_t*)0x7fff001fee7d = t361;
    *(uint8_t*)0x7fff001fee7c = t362;
    *(uint8_t*)0x7fff001fee7b = t363;
    *(uint8_t*)0x7fff001fee7a = t364;
    *(uint8_t*)0x7fff001fee79 = t365;
    *(uint64_t*)0x7fff001fee78 = v11469;

    // 0x1813b3c42: mov qword ptr [rbx + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v11511;

    // 0x1813b3c46: mov qword ptr [rbx + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v11498;

    // 0x1813b3c63: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t366;
    *(uint8_t*)0x7fff001feebe = t367;
    *(uint8_t*)0x7fff001feebd = t368;
    *(uint8_t*)0x7fff001feebc = t369;
    *(uint8_t*)0x7fff001feebb = t370;
    *(uint8_t*)0x7fff001feeba = t371;
    *(uint8_t*)0x7fff001feeb9 = t372;
    *(uint64_t*)0x7fff001feeb8 = v11559;

    // 0x1813b3cb0: mov qword ptr [rbx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t373;
    *(uint8_t*)0x7fff001feec6 = t374;
    *(uint8_t*)0x7fff001feec5 = t375;
    *(uint8_t*)0x7fff001feec4 = t376;
    *(uint8_t*)0x7fff001feec3 = t377;
    *(uint8_t*)0x7fff001feec2 = t378;
    *(uint8_t*)0x7fff001feec1 = t379;
    *(uint64_t*)0x7fff001feec0 = v11643;

    // 0x1813b3cc8: mov qword ptr [rbx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t380;
    *(uint8_t*)0x7fff001feee6 = t381;
    *(uint8_t*)0x7fff001feee5 = t382;
    *(uint8_t*)0x7fff001feee4 = t383;
    *(uint8_t*)0x7fff001feee3 = t384;
    *(uint8_t*)0x7fff001feee2 = t385;
    *(uint8_t*)0x7fff001feee1 = t386;
    *(uint64_t*)0x7fff001feee0 = v11676;

    // 0x1813b3d4f: mov qword ptr [rbx + 0xc8], rdx
    *(uint64_t*)0x7fff001fef08 = v11850;

    // 0x1813b3d7c: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t387;
    *(uint8_t*)0x7fff001fef36 = t388;
    *(uint8_t*)0x7fff001fef35 = t389;
    *(uint8_t*)0x7fff001fef34 = t390;
    *(uint8_t*)0x7fff001fef33 = t391;
    *(uint8_t*)0x7fff001fef32 = t392;
    *(uint8_t*)0x7fff001fef31 = t393;
    *(uint64_t*)0x7fff001fef30 = v11892;

    // 0x1813b3df2: mov qword ptr [rbx + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t394;
    *(uint8_t*)0x7fff001fef7e = t395;
    *(uint8_t*)0x7fff001fef7d = t396;
    *(uint8_t*)0x7fff001fef7c = t397;
    *(uint8_t*)0x7fff001fef7b = t398;
    *(uint8_t*)0x7fff001fef7a = t399;
    *(uint8_t*)0x7fff001fef79 = t400;
    *(uint64_t*)0x7fff001fef78 = v11999;

    // 0x1813b3e42: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12086;

    // 0x1813b3e86: mov qword ptr [rbx + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v12141;

    // 0x1813b3ee1: mov qword ptr [rbx + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v12224;

    // 0x1813b3f23: mov qword ptr [rbx + 0x1b8], rcx
    *(uint64_t*)0x7fff001feff8 = v12279;

    // 0x180d428e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v12415;

    // 0x180d4291a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8b6e08d203e74a3;

    // 0x180d42932: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8b6e08d203e74a4;

    // 0x180d4296a: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xf706bf6ed7b50c48;

    // 0x180d429a8: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa6c2f145fb80aff8;

    // 0x180d429b2: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12605;

    // 0x180d429ba: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x69;
    *(uint8_t*)0x7fff001fed76 = 0xc5;
    *(uint8_t*)0x7fff001fed75 = 0x6;
    *(uint8_t*)0x7fff001fed74 = 0x49;
    *(uint8_t*)0x7fff001fed73 = 0x56;
    *(uint8_t*)0x7fff001fed72 = 0x80;
    *(uint8_t*)0x7fff001fed71 = 0x76;
    *(uint64_t*)0x7fff001fed70 = v12620;

    // 0x180d429d5: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v12405;

    // 0x180d429e1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v12686;

    // 0x180d429f1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v12711;

    // 0x180d429fd: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t415;
    *(uint8_t*)0x7fff001fed3e = t416;
    *(uint8_t*)0x7fff001fed3d = t417;
    *(uint8_t*)0x7fff001fed3c = t418;
    *(uint8_t*)0x7fff001fed3b = t419;
    *(uint8_t*)0x7fff001fed3a = t420;
    *(uint8_t*)0x7fff001fed39 = t421;
    *(uint64_t*)0x7fff001fed38 = v12724;

    // 0x180d42a0c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t422;
    *(uint8_t*)0x7fff001fed2e = t423;
    *(uint8_t*)0x7fff001fed2d = t424;
    *(uint8_t*)0x7fff001fed2c = t425;
    *(uint8_t*)0x7fff001fed2b = t426;
    *(uint8_t*)0x7fff001fed2a = t427;
    *(uint8_t*)0x7fff001fed29 = t428;
    *(uint64_t*)0x7fff001fed28 = v12737;

    // 0x180d42a1b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12750;

    // 0x180d42a27: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t429;
    *(uint8_t*)0x7fff001fed26 = t430;
    *(uint8_t*)0x7fff001fed25 = t431;
    *(uint8_t*)0x7fff001fed24 = t432;
    *(uint8_t*)0x7fff001fed23 = t433;
    *(uint8_t*)0x7fff001fed22 = t434;
    *(uint8_t*)0x7fff001fed21 = t435;
    *(uint64_t*)0x7fff001fed20 = v12763;

    // 0x180d42a3e: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t436;
    *(uint8_t*)0x7fff001fed1e = t437;
    *(uint8_t*)0x7fff001fed1d = t438;
    *(uint8_t*)0x7fff001fed1c = t439;
    *(uint8_t*)0x7fff001fed1b = t440;
    *(uint8_t*)0x7fff001fed1a = t441;
    *(uint8_t*)0x7fff001fed19 = t442;
    *(uint64_t*)0x7fff001fed18 = v12778;

    // 0x180d42a4d: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t443;
    *(uint8_t*)0x7fff001fed16 = t444;
    *(uint8_t*)0x7fff001fed15 = t445;
    *(uint8_t*)0x7fff001fed14 = t446;
    *(uint8_t*)0x7fff001fed13 = t447;
    *(uint8_t*)0x7fff001fed12 = t448;
    *(uint8_t*)0x7fff001fed11 = t449;
    *(uint64_t*)0x7fff001fed10 = v12791;

    // 0x180d42a5c: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12804;

    // 0x180d42a6b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12817;

    // 0x180d42a7a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12830;

    // 0x180d42a86: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12843;

    // 0x180d42a95: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12856;

    // 0x180d42aa4: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x75;
    *(uint8_t*)0x7fff001fecda = 0xdf;
    *(uint8_t*)0x7fff001fecd9 = 0x28;
    *(uint64_t*)0x7fff001fecd8 = v12869;

    // 0x180d42ab8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12884;

    // 0x180d42adf: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12586;

    // 0x180d42b01: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xb0;
    *(uint8_t*)0x7fff001fecf6 = 0x6;
    *(uint8_t*)0x7fff001fecf5 = 0xf0;
    *(uint8_t*)0x7fff001fecf4 = 0x81;
    *(uint8_t*)0x7fff001fecf3 = 0xa3;
    *(uint8_t*)0x7fff001fecf2 = 0x72;
    *(uint8_t*)0x7fff001fecf1 = 0x75;
    *(uint64_t*)0x7fff001fecf0 = v12968;

    // 0x180d42b15: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v12442;

    // 0x180d42b1f: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf1;
    *(uint64_t*)0x7fff001fece8 = v13007;

    // 0x180d42b30: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf1;
    *(uint64_t*)0x7fff001ff020 = v13007;

    // 0x180d42b4e: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x4b;
    *(uint8_t*)0x7fff001fee06 = 0x5e;
    *(uint8_t*)0x7fff001fee05 = 0x13;
    *(uint8_t*)0x7fff001fee04 = 0x95;
    *(uint8_t*)0x7fff001fee03 = 0xde;
    *(uint8_t*)0x7fff001fee02 = 0x8;
    *(uint8_t*)0x7fff001fee01 = 0xea;
    *(uint64_t*)0x7fff001fee00 = v12444;

    // 0x180d42b66: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12488;

    // 0x180d42b98: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13157;

    // 0x180d42d04: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13452;

    // 0x180d42d15: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13592;

    // 0x180d42d46: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13636;

    // 0x180d42d5a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x5a;
    *(uint8_t*)0x7fff001fed4e = 0x5d;
    *(uint8_t*)0x7fff001fed4d = 0x67;
    *(uint8_t*)0x7fff001fed4c = 0xba;
    *(uint8_t*)0x7fff001fed4b = 0x75;
    *(uint8_t*)0x7fff001fed4a = 0x6d;
    *(uint8_t*)0x7fff001fed49 = 0xb3;
    *(uint64_t*)0x7fff001fed48 = v13662;

    // 0x180d42d65: mov byte ptr [rbp - 7], r14b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180d42da5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x66;
    *(uint8_t*)0x7fff001fed56 = 0x3e;
    *(uint8_t*)0x7fff001fed55 = 0xd6;
    *(uint8_t*)0x7fff001fed54 = 0x66;
    *(uint8_t*)0x7fff001fed53 = 0x79;
    *(uint8_t*)0x7fff001fed52 = 0xac;
    *(uint8_t*)0x7fff001fed51 = 0x7c;
    *(uint64_t*)0x7fff001fed50 = v13746;

    // 0x180d42db0: mov byte ptr [rbp - 6], r13b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180d42dc1: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13469;

    // 0x180d42df7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x54;
    *(uint8_t*)0x7fff001fed5e = 0x4c;
    *(uint8_t*)0x7fff001fed5d = 0x1d;
    *(uint8_t*)0x7fff001fed5c = 0x3;
    *(uint8_t*)0x7fff001fed5b = 0xcd;
    *(uint8_t*)0x7fff001fed5a = 0x6f;
    *(uint8_t*)0x7fff001fed59 = 0xd7;
    *(uint64_t*)0x7fff001fed58 = v13841;

    // 0x180d42e01: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180d42ea6: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14053;

    // 0x180d42eb7: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v14087;

    // 0x180d42edb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14133;

    // 0x180d42ef3: cmp rbx, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x180d42ef6: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t451;
    *(uint8_t*)0x7fff001fee2f = t451;

    // 0x180d42f33: cmp r14, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x180d42f3a: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = t453;
    *(uint8_t*)0x7fff001fee2c = t453;

    // 0x180d42f77: cmp r14, rcx
    *(bytes<0>*)<sym> = t454;

    // 0x180d42f7d: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t455;
    *(uint8_t*)0x7fff001fee2d = t455;

    // 0x180d42fac: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t456;
    *(uint8_t*)0x7fff001fed36 = t457;
    *(uint8_t*)0x7fff001fed35 = t458;
    *(uint8_t*)0x7fff001fed34 = t459;
    *(uint8_t*)0x7fff001fed33 = t460;
    *(uint8_t*)0x7fff001fed32 = t461;
    *(uint8_t*)0x7fff001fed31 = t462;
    *(uint64_t*)0x7fff001fed30 = v14368;

    // 0x180d42fce: movzx eax, sil
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x180d42fd5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14424;

    // 0x180d42fe4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14446;

    // 0x180d43068: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14594;

    // 0x180d43080: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x71fd80f409891ea1;

    // 0x180d43087: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v14635;

    // 0x180d430c7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2949b1bb88ba5b35;

    // 0x180d430cd: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180d43117: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfec7d8cbdf05e177;

    // 0x180d4311f: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180d4314e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xb;
    *(uint8_t*)0x7fff001fed46 = 0x1;
    *(uint8_t*)0x7fff001fed45 = 0x23;
    *(uint8_t*)0x7fff001fed44 = 0x6a;
    *(uint8_t*)0x7fff001fed43 = 0x35;
    *(uint8_t*)0x7fff001fed42 = 0x6b;
    *(uint8_t*)0x7fff001fed41 = 0x37;
    *(uint64_t*)0x7fff001fed40 = v14877;

    // 0x180d431a1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14989;

    // 0x180d431a8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x1d;
    *(uint8_t*)0x7fff001fee16 = 0xfb;
    *(uint8_t*)0x7fff001fee15 = 0x5a;
    *(uint8_t*)0x7fff001fee14 = 0x90;
    *(uint8_t*)0x7fff001fee13 = 0xb1;
    *(uint8_t*)0x7fff001fee12 = 0xea;
    *(uint8_t*)0x7fff001fee11 = 0x39;
    *(uint64_t*)0x7fff001fee10 = v15013;

    // 0x180d431f5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15080;

    // 0x180d43231: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15160;

    // 0x180d432d7: test r11, r11
    *(bytes<0>*)<sym> = v15322;

    // 0x180d432dd: cmp r11, r15
    *(bytes<0>*)<sym> = v15322;

    // 0x180d432eb: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x1d;
    *(uint8_t*)0x7fff001fee46 = 0xfb;
    *(uint8_t*)0x7fff001fee45 = 0x5a;
    *(uint8_t*)0x7fff001fee44 = 0x90;
    *(uint8_t*)0x7fff001fee43 = 0xb1;
    *(uint8_t*)0x7fff001fee42 = 0xea;
    *(uint8_t*)0x7fff001fee41 = 0x39;
    *(uint64_t*)0x7fff001fee40 = v15431;

    // 0x180d432ef: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v15182;

    // 0x180d432f4: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t465;
    *(uint8_t*)0x7fff001feebe = t466;
    *(uint8_t*)0x7fff001feebd = t467;
    *(uint8_t*)0x7fff001feebc = t468;
    *(uint8_t*)0x7fff001feebb = t469;
    *(uint8_t*)0x7fff001feeba = t470;
    *(uint8_t*)0x7fff001feeb9 = t471;
    *(uint64_t*)0x7fff001feeb8 = v15291;

    // 0x180d43300: cmp r14, rdi
    *(bytes<0>*)<sym> = v15391;

    // 0x180d43308: cmp r14, r10
    *(bytes<0>*)<sym> = v15391;

    // 0x180d4336b: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t472;
    *(uint8_t*)0x7fff001feec6 = t473;
    *(uint8_t*)0x7fff001feec5 = t474;
    *(uint8_t*)0x7fff001feec4 = t475;
    *(uint8_t*)0x7fff001feec3 = t476;
    *(uint8_t*)0x7fff001feec2 = t477;
    *(uint8_t*)0x7fff001feec1 = t478;
    *(uint64_t*)0x7fff001feec0 = v15627;

    // 0x180d43388: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v15664;

    // 0x180d43390: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t479;
    *(uint8_t*)0x7fff001fef36 = t480;
    *(uint8_t*)0x7fff001fef35 = t481;
    *(uint8_t*)0x7fff001fef34 = t482;
    *(uint8_t*)0x7fff001fef33 = t483;
    *(uint8_t*)0x7fff001fef32 = t484;
    *(uint8_t*)0x7fff001fef31 = t485;
    *(uint64_t*)0x7fff001fef30 = v15571;

    // 0x180d433db: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v15773;

    // 0x180d4342e: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t486;
    *(uint8_t*)0x7fff001fef7e = t487;
    *(uint8_t*)0x7fff001fef7d = t488;
    *(uint8_t*)0x7fff001fef7c = t489;
    *(uint8_t*)0x7fff001fef7b = t490;
    *(uint8_t*)0x7fff001fef7a = t491;
    *(uint8_t*)0x7fff001fef79 = t492;
    *(uint64_t*)0x7fff001fef78 = v15848;

    // 0x180d4343f: mov ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x180d43459: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15922;

    // 0x180d43461: movzx r12d, cl
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x180d4347c: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15980;

    // 0x180d434b6: mov qword ptr [r14 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v16075;

    // 0x180d434bd: mov qword ptr [r14 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v16083;

    // 0x180d434f1: mov qword ptr [r14 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v16147;

    // 0x180d4363c: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v16512;

    // 0x180d43644: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v16520;

    // 0x180d436da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v16698;

    // 0x180d436f0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v16719;

    // 0x180d43720: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v16768;

    // 0x180d43759: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v16811;

    // 0x180409fc8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x180409fcd;

    // 0x180409fd5: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x180409fda;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t496;
    *(uint8_t*)0x7fff001feff6 = t497;
    *(uint8_t*)0x7fff001feff5 = t498;
    *(uint8_t*)0x7fff001feff4 = t499;
    *(uint8_t*)0x7fff001feff3 = t500;
    *(uint8_t*)0x7fff001feff2 = t501;
    *(uint8_t*)0x7fff001feff1 = t502;
    *(uint64_t*)0x7fff001feff0 = v17113;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t503;
    *(uint8_t*)0x7fff001fefee = t504;
    *(uint8_t*)0x7fff001fefed = t505;
    *(uint8_t*)0x7fff001fefec = t506;
    *(uint8_t*)0x7fff001fefeb = t507;
    *(uint8_t*)0x7fff001fefea = t508;
    *(uint8_t*)0x7fff001fefe9 = t509;
    *(uint64_t*)0x7fff001fefe8 = v17117;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t510;
    *(uint8_t*)0x7fff001fefe6 = t511;
    *(uint8_t*)0x7fff001fefe5 = t512;
    *(uint8_t*)0x7fff001fefe4 = t513;
    *(uint8_t*)0x7fff001fefe3 = t514;
    *(uint8_t*)0x7fff001fefe2 = t515;
    *(uint8_t*)0x7fff001fefe1 = t516;
    *(uint64_t*)0x7fff001fefe0 = v17137;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v17127;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v17133;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t517;
    *(uint8_t*)0x7fff001fefce = t518;
    *(uint8_t*)0x7fff001fefcd = t519;
    *(uint8_t*)0x7fff001fefcc = t520;
    *(uint8_t*)0x7fff001fefcb = t521;
    *(uint8_t*)0x7fff001fefca = t522;
    *(uint8_t*)0x7fff001fefc9 = t523;
    *(uint64_t*)0x7fff001fefc8 = v17091;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t524;
    *(uint8_t*)0x7fff001fefc6 = t525;
    *(uint8_t*)0x7fff001fefc5 = t526;
    *(uint8_t*)0x7fff001fefc4 = t527;
    *(uint8_t*)0x7fff001fefc3 = t528;
    *(uint8_t*)0x7fff001fefc2 = t529;
    *(uint8_t*)0x7fff001fefc1 = t530;
    *(uint64_t*)0x7fff001fefc0 = v17147;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t531;
    *(uint8_t*)0x7fff001fefbe = t532;
    *(uint8_t*)0x7fff001fefbd = t533;
    *(uint8_t*)0x7fff001fefbc = t534;
    *(uint8_t*)0x7fff001fefbb = t535;
    *(uint8_t*)0x7fff001fefba = t536;
    *(uint8_t*)0x7fff001fefb9 = t537;
    *(uint64_t*)0x7fff001fefb8 = v17125;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v17273;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v17273;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t538;
    *(uint8_t*)0x7fff001fefb6 = t539;
    *(uint8_t*)0x7fff001fefb5 = t540;
    *(uint8_t*)0x7fff001fefb4 = t541;
    *(uint8_t*)0x7fff001fefb3 = t542;
    *(uint8_t*)0x7fff001fefb2 = t543;
    *(uint8_t*)0x7fff001fefb1 = t544;
    *(uint64_t*)0x7fff001fefb0 = v17275;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v17378;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf1;
    *(uint64_t*)0x7fff001fef80 = v17320;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v17397;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x139b3ca97135ce1d;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v17119;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efaa6dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
