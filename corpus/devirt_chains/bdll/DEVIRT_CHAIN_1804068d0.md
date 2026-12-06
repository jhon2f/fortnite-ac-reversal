# Devirtualized pseudocode — chain bdll_1804068d0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804068d0` |
| seed | `0x91eb7a4e045f039c` |
| insns_emulated | `3600` |
| expected_insns | `875` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfa9901b8d2a3dae4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 876 |
| raw mem_writes | 6330 |
| stmts after lifting | 2052 |
| constant-only writes before fold | 1116 |
| constant-only writes after fold  | 1116 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 534 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x590bee39fab747b8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xfa9901b8d2a3dae6
```

## CSE common sub-expressions

```
    t1 = (v3197 * v2818)
    t2 = (v3205 & v3203)
    t3 = (v3195 + v3199)
    t4 = (v3214 & v3203)
    t5 = (v3199 >> 0x23)
    t6 = zext<?>(v3245)
    t7 = (v3246 << 0x23)
    t8 = (v3216 - v2894)
    t9 = (v3261 + v3254)
   t10 = concat(extract<63:8>(v3254), 0x1)
   t11 = concat(extract<63:8>(v3254), 0x0)
   t12 = concat(extract<63:8>(v3254), 0x5)
   t13 = (v3602 * v2931)
   t14 = (v3619 >> 0x23)
   t15 = zext<?>(v3666)
   t16 = (v3675 - v3448)
   t17 = (v3677 & v3203)
   t18 = zext<?>(v3700)
   t19 = (v3701 << 0x23)
   t20 = (v3711 | v3685)
   t21 = zext<?>(v3725)
   t22 = zext<?>(v3733)
   t23 = (v3741 >> 0x3f)
   t24 = zext<?>(v3750)
   t25 = concat(extract<63:8>(v3751), (extract<7:0>(v3743) ^ extract<7:0>(v3733)))
   t26 = (v3762 ^ v3760)
   t27 = (v3764 * v3760)
   t28 = (v3775 >> 0x3c)
   t29 = (v3784 >> 0x20)
   t30 = (v3786 >> (zext<64>(extract<7:0>(v3777)) & 0x3f))
   t31 = concat(extract<63:8>(v3751), ((extract<7:0>(v3743) ^ extract<7:0>(v3733)) & extract<7:0>(v3743)))
   t32 = concat(extract<63:8>(v3751), (((extract<7:0>(v3743) ^ extract<7:0>(v3733)) & extract<7:0>(v3743)) ^ extract<7:0>(v3733)))
   t33 = (v3793 ^ v3771)
   t34 = (v3814 * v3760)
   t35 = (v3827 ^ v3825)
   t36 = (v3829 * v3825)
   t37 = (v3840 >> 0x3c)
   t38 = (v3849 >> 0x20)
   t39 = (v3851 >> (zext<64>(extract<7:0>(v3842)) & 0x3f))
   t40 = (v3858 ^ v3836)
   t41 = (v3865 * v3825)
   t42 = (v3872 ^ v3821)
   t43 = (v3885 ^ v3883)
   t44 = (v3887 * v3883)
   t45 = (v3898 >> 0x3c)
   t46 = (v3907 >> 0x20)
   t47 = (v3909 >> (zext<64>(extract<7:0>(v3900)) & 0x3f))
   t48 = (v3923 ^ v3876)
   t49 = (v3916 ^ v3894)
   t50 = (v3932 * v3883)
   t51 = (v3939 ^ v3821)
   t52 = (v3718 ^ v3950)
   t53 = (v3952 * v3950)
   t54 = (v3963 >> 0x3c)
   t55 = (v3972 >> 0x20)
   t56 = (v3974 >> (zext<64>(extract<7:0>(v3965)) & 0x3f))
   t57 = (v3988 ^ v3943)
   t58 = (v3990 | v3925)
   t59 = (v3981 ^ v3959)
   t60 = (v4004 * v3950)
   t61 = (v4011 ^ v3821)
   t62 = (v4022 ^ v4015)
   t63 = (v4024 | v3997)
   t64 = concat(extract<63:8>(v3751), ~((((extract<7:0>(v3743) ^ extract<7:0>(v3733)) & extract<7:0>(v3743)) ^ extract<7:0>(v3733))))
   t65 = concat(extract<63:8>(v4031), ((v4036 == 0) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v4031), (((v4036 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3743) ^ extract<7:0>(v3733)) & extract<7:0>(v3743)) ^ extract<7:0>(v3733)))))
   t67 = zext<?>(v4049)
   t68 = concat(extract<63:8>(v4050), (extract<7:0>(v3743) ^ (((v4036 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3743) ^ extract<7:0>(v3733)) & extract<7:0>(v3743)) ^ extract<7:0>(v3733))))))
   t69 = concat(extract<63:8>(v4050), ((extract<7:0>(v3743) ^ (((v4036 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3743) ^ extract<7:0>(v3733)) & extract<7:0>(v3743)) ^ extract<7:0>(v3733))))) & extract<7:0>(v3743)))
   t70 = concat(extract<63:8>(v4050), (((extract<7:0>(v3743) ^ (((v4036 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3743) ^ extract<7:0>(v3733)) & extract<7:0>(v3743)) ^ extract<7:0>(v3733))))) & extract<7:0>(v3743)) ^ (((v4036 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3743) ^ extract<7:0>(v3733)) & extract<7:0>(v3743)) ^ extract<7:0>(v3733))))))
   t71 = zext<?>(v4104)
   t72 = (v3590 * v4105)
   t73 = (v4088 + v4118)
   t74 = (v4591 ^ v4587)
   t75 = (v4593 * v4587)
   t76 = (v4604 >> 0x3c)
   t77 = (v4613 >> 0x20)
   t78 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
   t79 = (v4622 ^ v4600)
   t80 = (v4647 * v4587)
   t81 = (v4660 ^ v4658)
   t82 = (v4662 * v4658)
   t83 = (v4673 >> 0x3c)
   t84 = (v4682 >> 0x20)
   t85 = (v4684 >> (zext<64>(extract<7:0>(v4675)) & 0x3f))
   t86 = (v4691 ^ v4669)
   t87 = (v4698 * v4658)
   t88 = (v4654 ^ v4705)
   t89 = (v4758 ^ v4751)
   t90 = concat(0x0, ((v4772 == 0) ? 0x1 : 0x0))
   t91 = (v4789 ^ v4787)
   t92 = (v4791 * v4787)
   t93 = (v4802 >> 0x3c)
   t94 = (v4811 >> 0x20)
   t95 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t96 = (v4820 ^ v4798)
   t97 = (v4827 * v4787)
   t98 = (v4834 ^ v4705)
   t99 = (v4845 ^ v4838)
  t100 = concat(0x0, ((v4859 == 0) ? 0x1 : 0x0))
  t101 = (v4876 ^ v4874)
  t102 = (v4878 * v4874)
  t103 = (v4889 >> 0x3c)
  t104 = (v4898 >> 0x20)
  t105 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
  t106 = (v4907 ^ v4885)
  t107 = (v4914 * v4874)
  t108 = (v4921 ^ v4705)
  t109 = (v4932 ^ v4925)
  t110 = concat(0x0, ((v4946 == 0) ? 0x1 : 0x0))
  t111 = (v4854 | v4767)
  t112 = (v4961 | v4941)
  t113 = concat(0x0, ((v4980 == 1) ? 0x1 : 0x0))
  t114 = (v4986 ^ v4984)
  t115 = (v4988 * v4984)
  t116 = (v4999 >> 0x3c)
  t117 = (v5008 >> 0x20)
  t118 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
  t119 = (v5017 ^ v4995)
  t120 = (v5042 * v4984)
  t121 = (v5049 ^ v4705)
  t122 = (v5079 - v5071)
  t123 = (v5089 + v5081)
  t124 = (v5169 ^ v5167)
  t125 = (v5171 * v5167)
  t126 = (v5182 >> 0x3c)
  t127 = (v5191 >> 0x20)
  t128 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
  t129 = (v5209 ^ v5207)
  t130 = (v5211 * v5207)
  t131 = (v5222 >> 0x3c)
  t132 = (v5231 >> 0x20)
  t133 = (v5233 >> (zext<64>(extract<7:0>(v5224)) & 0x3f))
  t134 = (v5200 ^ v5178)
  t135 = (v5247 * v5167)
  t136 = (v5240 ^ v5218)
  t137 = (v5258 * v5207)
  t138 = (v5254 ^ v5265)
  t139 = (v5276 ^ v5269)
  t140 = (v5287 ^ v5285)
  t141 = (v5289 * v5285)
  t142 = (v5300 >> 0x3c)
  t143 = (v5309 >> 0x20)
  t144 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
  t145 = (v5318 ^ v5296)
  t146 = (v5325 * v5285)
  t147 = (v5332 ^ v5265)
  t148 = (v5343 ^ v5336)
  t149 = concat(extract<63:8>(v5352), 0x0)
  t150 = (v5345 | v5278)
  t151 = concat(extract<63:8>(v5352), ((v5385 == 1) ? 0x1 : 0x0))
  t152 = (v5398 ^ v5396)
  t153 = (v5400 * v5396)
  t154 = (v5411 >> 0x3c)
  t155 = (v5420 >> 0x20)
  t156 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
  t157 = (v5429 ^ v5407)
  t158 = (v5436 * v5396)
  t159 = (v5443 ^ v5265)
  t160 = concat(0x0, ((v5462 == 1) ? 0x1 : 0x0))
  t161 = (v3604 ^ v5479)
  t162 = (v5481 * v5479)
  t163 = (v5492 >> 0x3c)
  t164 = (v5501 >> 0x20)
  t165 = (v5503 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
  t166 = (v5510 ^ v5488)
  t167 = (v5517 * v5479)
  t168 = (v5524 ^ v5265)
  t169 = (v5535 - v5114)
  t170 = (v5561 + v5553)
  t171 = -(v5632)
  t172 = (v5654 + v5666)
  t173 = (v5660 + v5666)
  t174 = (v5698 * v5632)
  t175 = (v5939 & v5941)
  t176 = (v5943 + v5943)
  t177 = (v5931 + v5941)
  t178 = (v5958 - v5950)
  t179 = (v5941 >> 0x22)
  t180 = zext<?>(v5992)
  t181 = (v5960 & v6000)
  t182 = (v5970 >> 0x23)
  t183 = zext<?>(v6038)
  t184 = (v5962 & v6000)
  t185 = zext<?>(v6062)
  t186 = (v6063 << 0x23)
  t187 = (v6071 | v6047)
  t188 = (v6094 - v6078)
  t189 = (v6304 * v6306)
  t190 = (v6306 - v6274)
  t191 = (v6308 - v6274)
  t192 = (v6433 | v4861)
  t193 = (v6442 | v6435)
  t194 = (v6444 | v3499)
  t195 = (v6474 * v6467)
  t196 = (v6480 + v6476)
  t197 = (v6505 * v6467)
  t198 = (v6511 + v6507)
  t199 = (v6513 * v2963)
  t200 = -(v6556)
  t201 = concat(extract<63:8>(v6653), ~(v4103))
  t202 = concat(extract<63:8>(v6653), (~(v4103) | 0x1))
  t203 = zext<?>(v6665)
  t204 = (v6686 * v6688)
  t205 = (v6728 * v6467)
  t206 = (v6734 + v6730)
  t207 = (v6787 + v6779)
  t208 = (v6871 + v6863)
  t209 = (v7305 * v7303)
  t210 = (v7311 >> 0x20)
  t211 = (v7320 >> 0x3c)
  t212 = (v7313 >> (zext<64>(extract<7:0>(v7322)) & 0x3f))
  t213 = (v7329 ^ v7307)
  t214 = (v7338 * v7303)
  t215 = (v7345 ^ v7301)
  t216 = (v7356 * v7349)
  t217 = -(v7358)
  t218 = (v7374 * v7349)
  t219 = -(v7376)
  t220 = (v7392 * v7349)
  t221 = -(v7394)
  t222 = (v7410 * v7349)
  t223 = (v7416 ^ v7301)
  t224 = (v7418 ^ v7412)
  t225 = (v7432 * v7349)
  t226 = (v7438 - v7434)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2247)
  t284 = extract<55:48>(v2247)
  t285 = extract<47:40>(v2247)
  t286 = extract<39:32>(v2247)
  t287 = extract<31:24>(v2247)
  t288 = extract<23:16>(v2247)
  t289 = extract<15:8>(v2247)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2805)
  t312 = extract<55:48>(v2805)
  t313 = extract<47:40>(v2805)
  t314 = extract<39:32>(v2805)
  t315 = extract<31:24>(v2805)
  t316 = extract<23:16>(v2805)
  t317 = extract<15:8>(v2805)
  t318 = extract<63:56>(v2818)
  t319 = extract<55:48>(v2818)
  t320 = extract<47:40>(v2818)
  t321 = extract<39:32>(v2818)
  t322 = extract<31:24>(v2818)
  t323 = extract<23:16>(v2818)
  t324 = extract<15:8>(v2818)
  t325 = extract<63:56>(v2881)
  t326 = extract<55:48>(v2881)
  t327 = extract<47:40>(v2881)
  t328 = extract<39:32>(v2881)
  t329 = extract<31:24>(v2881)
  t330 = extract<23:16>(v2881)
  t331 = extract<15:8>(v2881)
  t332 = extract<63:56>(v2931)
  t333 = extract<55:48>(v2931)
  t334 = extract<47:40>(v2931)
  t335 = extract<39:32>(v2931)
  t336 = extract<31:24>(v2931)
  t337 = extract<23:16>(v2931)
  t338 = extract<15:8>(v2931)
  t339 = extract<63:56>(v2963)
  t340 = extract<55:48>(v2963)
  t341 = extract<47:40>(v2963)
  t342 = extract<39:32>(v2963)
  t343 = extract<31:24>(v2963)
  t344 = extract<23:16>(v2963)
  t345 = extract<15:8>(v2963)
  t346 = extract<63:56>(v2976)
  t347 = extract<55:48>(v2976)
  t348 = extract<47:40>(v2976)
  t349 = extract<39:32>(v2976)
  t350 = extract<31:24>(v2976)
  t351 = extract<23:16>(v2976)
  t352 = extract<15:8>(v2976)
  t353 = extract<63:56>(v2989)
  t354 = extract<55:48>(v2989)
  t355 = extract<47:40>(v2989)
  t356 = extract<39:32>(v2989)
  t357 = extract<31:24>(v2989)
  t358 = extract<23:16>(v2989)
  t359 = extract<15:8>(v2989)
  t360 = extract<63:56>(v3002)
  t361 = extract<55:48>(v3002)
  t362 = extract<47:40>(v3002)
  t363 = extract<39:32>(v3002)
  t364 = extract<31:24>(v3002)
  t365 = extract<23:16>(v3002)
  t366 = extract<15:8>(v3002)
  t367 = (v3216 - v3207)
  t368 = (extract<31:0>(v3230) + zext<?>(v3239))
  t369 = (extract<31:0>(v3621) + 0xffffffff)
  t370 = (v3685 - v3651)
  t371 = (v3666 + zext<?>(v3694))
  t372 = (v3700 >> 0x1c)
  t373 = (v3725 & 0x1)
  t374 = extract<31:0>(v3743)
  t375 = (((extract<7:0>(v3743) ^ (((v4036 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3743) ^ extract<7:0>(v3733)) & extract<7:0>(v3743)) ^ extract<7:0>(v3733))))) & extract<7:0>(v3743)) ^ (((v4036 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3743) ^ extract<7:0>(v3733)) & extract<7:0>(v3743)) ^ extract<7:0>(v3733)))))
  t376 = zext<?>(v4103)
  t377 = extract<63:56>(v4105)
  t378 = extract<55:48>(v4105)
  t379 = extract<47:40>(v4105)
  t380 = extract<39:32>(v4105)
  t381 = extract<31:24>(v4104)
  t382 = extract<23:16>(v4104)
  t383 = extract<15:8>(v4104)
  t384 = extract<63:56>(v5053)
  t385 = extract<55:48>(v5053)
  t386 = extract<47:40>(v5053)
  t387 = extract<39:32>(v5053)
  t388 = extract<31:24>(v5053)
  t389 = extract<23:16>(v5053)
  t390 = extract<15:8>(v5053)
  t391 = (v5447 - v5454)
  t392 = extract<63:56>(v5779)
  t393 = extract<55:48>(v5779)
  t394 = extract<47:40>(v5779)
  t395 = extract<39:32>(v5779)
  t396 = extract<31:24>(v5779)
  t397 = extract<23:16>(v5779)
  t398 = extract<15:8>(v5779)
  t399 = (extract<31:0>(v5979) & 0x647b064)
  t400 = (v6009 - v6002)
  t401 = ((0x323d832 + extract<31:0>(v6016)) + zext<?>(v6032))
  t402 = (v6009 - v6047)
  t403 = (v6038 - (v5992 + zext<?>(v6056)))
  t404 = extract<63:56>(v6175)
  t405 = extract<55:48>(v6175)
  t406 = extract<47:40>(v6175)
  t407 = extract<39:32>(v6175)
  t408 = extract<31:24>(v6175)
  t409 = extract<23:16>(v6175)
  t410 = extract<15:8>(v6175)
  t411 = extract<63:56>(v6521)
  t412 = extract<55:48>(v6521)
  t413 = extract<47:40>(v6521)
  t414 = extract<39:32>(v6521)
  t415 = extract<31:24>(v6521)
  t416 = extract<23:16>(v6521)
  t417 = extract<15:8>(v6521)
  t418 = extract<63:56>(v6634)
  t419 = extract<55:48>(v6634)
  t420 = extract<47:40>(v6634)
  t421 = extract<39:32>(v6634)
  t422 = extract<31:24>(v6634)
  t423 = extract<23:16>(v6634)
  t424 = extract<15:8>(v6634)
  t425 = (~(v4103) | 0x1)
  t426 = zext<?>(v6664)
  t427 = extract<63:56>(v6698)
  t428 = extract<55:48>(v6698)
  t429 = extract<47:40>(v6698)
  t430 = extract<39:32>(v6698)
  t431 = extract<31:24>(v6698)
  t432 = extract<23:16>(v6698)
  t433 = extract<15:8>(v6698)
  t434 = extract<63:56>(v7177)
  t435 = extract<55:48>(v7177)
  t436 = extract<47:40>(v7177)
  t437 = extract<39:32>(v7177)
  t438 = extract<31:24>(v7177)
  t439 = extract<23:16>(v7177)
  t440 = extract<15:8>(v7177)
  t441 = extract<63:56>(v7181)
  t442 = extract<55:48>(v7181)
  t443 = extract<47:40>(v7181)
  t444 = extract<39:32>(v7181)
  t445 = extract<31:24>(v7181)
  t446 = extract<23:16>(v7181)
  t447 = extract<15:8>(v7181)
  t448 = extract<63:56>(v7197)
  t449 = extract<55:48>(v7197)
  t450 = extract<47:40>(v7197)
  t451 = extract<39:32>(v7197)
  t452 = extract<31:24>(v7197)
  t453 = extract<23:16>(v7197)
  t454 = extract<15:8>(v7197)
  t455 = extract<63:56>(v7155)
  t456 = extract<55:48>(v7155)
  t457 = extract<47:40>(v7155)
  t458 = extract<39:32>(v7155)
  t459 = extract<31:24>(v7155)
  t460 = extract<23:16>(v7155)
  t461 = extract<15:8>(v7155)
  t462 = extract<63:56>(v7189)
  t463 = extract<55:48>(v7189)
  t464 = extract<47:40>(v7189)
  t465 = extract<39:32>(v7189)
  t466 = extract<31:24>(v7189)
  t467 = extract<23:16>(v7189)
  t468 = extract<15:8>(v7189)
  t469 = extract<7:0>(v7434)
  t470 = (0x2 * extract<7:0>(v7434))
  t471 = (0x3 * extract<7:0>(v7434))
  t472 = (0x4 * extract<7:0>(v7434))
  t473 = (0x5 * extract<7:0>(v7434))
  t474 = (0x6 * extract<7:0>(v7434))
  t475 = (0x7 * extract<7:0>(v7434))
  t476 = (0x8 * extract<7:0>(v7434))
  t477 = (0x9 * extract<7:0>(v7434))
  t478 = (0xa * extract<7:0>(v7434))
  t479 = (0xb * extract<7:0>(v7434))
  t480 = (0xc * extract<7:0>(v7434))
  t481 = (0xd * extract<7:0>(v7434))
  t482 = (0xe * extract<7:0>(v7434))
  t483 = (0xf * extract<7:0>(v7434))
  t484 = (0x10 * extract<7:0>(v7434))
  t485 = (0x11 * extract<7:0>(v7434))
  t486 = (0x12 * extract<7:0>(v7434))
  t487 = (0x13 * extract<7:0>(v7434))
  t488 = (0x14 * extract<7:0>(v7434))
  t489 = (0x15 * extract<7:0>(v7434))
  t490 = (0x16 * extract<7:0>(v7434))
  t491 = (0x17 * extract<7:0>(v7434))
  t492 = (0x18 * extract<7:0>(v7434))
  t493 = (0x19 * extract<7:0>(v7434))
  t494 = (0x1a * extract<7:0>(v7434))
  t495 = (0x1b * extract<7:0>(v7434))
  t496 = (0x1c * extract<7:0>(v7434))
  t497 = (0x1d * extract<7:0>(v7434))
  t498 = (0x1e * extract<7:0>(v7434))
  t499 = (0x1f * extract<7:0>(v7434))
  t500 = (0x20 * extract<7:0>(v7434))
  t501 = (0x21 * extract<7:0>(v7434))
  t502 = (0x22 * extract<7:0>(v7434))
  t503 = (0x23 * extract<7:0>(v7434))
  t504 = (0x24 * extract<7:0>(v7434))
  t505 = (0x25 * extract<7:0>(v7434))
  t506 = (0x26 * extract<7:0>(v7434))
  t507 = (0x27 * extract<7:0>(v7434))
  t508 = (0x28 * extract<7:0>(v7434))
  t509 = (0x29 * extract<7:0>(v7434))
  t510 = (0x2a * extract<7:0>(v7434))
  t511 = (0x2b * extract<7:0>(v7434))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b8db53: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181613f47: mov rbp, rsp
    rbp = v2770;

    // 0x181613f51: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181613f59: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181613f62: mov r10, qword ptr [r12 + 0x38]
    r10 = v2050;

    // 0x181613f6e: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x181613f77: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x181613fa2: mov rdi, rcx
    rdi = v2877;

    // 0x181613fa5: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181613fd5: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181613fe5: mov r13, rdi
    r13 = v2879;

    // 0x181613ff7: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181614006: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x181614015: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181614024: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181614033: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181614077: add r8, r9
    r8 = v3054;

    // 0x1816140e3: imul rcx, r10
    rcx = t1;

    // 0x1816140f1: mov r11, rcx
    r11 = v3199;

    // 0x1816140f4: and r11, rdi
    r11 = t2;

    // 0x1816140f7: lea r10, [rax + rcx]
    r10 = t3;

    // 0x1816140fb: and r10, rdi
    r10 = t4;

    // 0x181614102: shr rcx, 0x23
    rcx = t5;

    // 0x181614109: adc ecx, eax
    rcx = t6;

    // 0x18161410b: shl rcx, 0x23
    rcx = t7;

    // 0x18161410f: sub r10, rsi
    r10 = t8;

    // 0x181614112: add r10, rcx
    r10 = t9;

    // 0x181614131: setne cl
    rcx = t10;

    // 0x181614137: sbb cl, 0
    rcx = t11;

    // 0x18161413a: shl cl, 5
    rcx = t11;

    // 0x18161413d: or cl, al
    rcx = t12;

    // 0x1816141ce: mov r15, qword ptr [rbp - 0x28]
    r15 = v2831;

    // 0x18161420d: imul rbx, qword ptr [rbp - 0x60]
    rbx = t13;

    // 0x181614216: mov r12, rbx
    r12 = v3604;

    // 0x181614219: shr r12, 0x23
    r12 = t14;

    // 0x181614224: mov rax, r8
    rax = v3448;

    // 0x18161422a: mov rcx, rax
    rcx = v3641;

    // 0x181614234: adc r12d, -1
    r12 = t15;

    // 0x181614238: mov rdx, rbx
    rdx = v3604;

    // 0x18161423b: sub rdx, r8
    rdx = t16;

    // 0x18161423e: and rdx, rdi
    rdx = t17;

    // 0x181614244: adc r12d, 0
    r12 = t18;

    // 0x181614248: mov eax, r12d
    rax = t18;

    // 0x18161424b: shl r12, 0x23
    r12 = t19;

    // 0x18161424f: or r12, rdx
    r12 = t20;

    // 0x181614252: shr eax, 0x1c
    rax = t21;

    // 0x181614255: and eax, 1
    rax = t22;

    // 0x181614258: mov rdi, rbx
    rdi = v3604;

    // 0x18161425b: shr rdi, 0x3f
    rdi = t23;

    // 0x18161425f: mov r15d, edi
    r15 = t24;

    // 0x181614262: xor r15b, al
    r15 = t25;

    // 0x18161426f: mov r8, r12
    r8 = v3718;

    // 0x181614272: xor r8, rdx
    r8 = t26;

    // 0x181614275: imul r8, rdx
    r8 = t27;

    // 0x181614279: mov rcx, r8
    rcx = v3771;

    // 0x18161427c: shr rcx, 0x3c
    rcx = t28;

    // 0x181614280: mov r10, r8
    r10 = v3771;

    // 0x181614283: shr r10, 0x20
    r10 = t29;

    // 0x181614287: shr r10, cl
    r10 = t30;

    // 0x18161428a: and r15b, dil
    r15 = t31;

    // 0x18161428d: xor r15b, al
    r15 = t32;

    // 0x181614290: xor r10, r8
    r10 = t33;

    // 0x181614293: imul r10, rdx
    r10 = t34;

    // 0x1816142a1: mov r8, r12
    r8 = v3718;

    // 0x1816142a4: xor r8, rdx
    r8 = t35;

    // 0x1816142a7: imul r8, rdx
    r8 = t36;

    // 0x1816142ab: mov rcx, r8
    rcx = v3836;

    // 0x1816142ae: shr rcx, 0x3c
    rcx = t37;

    // 0x1816142b2: mov rax, r8
    rax = v3836;

    // 0x1816142b5: shr rax, 0x20
    rax = t38;

    // 0x1816142b9: shr rax, cl
    rax = t39;

    // 0x1816142bc: xor rax, r8
    rax = t40;

    // 0x1816142bf: imul rax, rdx
    rax = t41;

    // 0x1816142c3: xor rax, r10
    rax = t42;

    // 0x1816142d0: mov r14, r12
    r14 = v3718;

    // 0x1816142d3: xor r14, r8
    r14 = t43;

    // 0x1816142d6: imul r14, r8
    r14 = t44;

    // 0x1816142da: mov rcx, r14
    rcx = v3894;

    // 0x1816142dd: shr rcx, 0x3c
    rcx = t45;

    // 0x1816142e1: mov rdx, r14
    rdx = v3894;

    // 0x1816142e4: shr rdx, 0x20
    rdx = t46;

    // 0x1816142e8: shr rdx, cl
    rdx = t47;

    // 0x1816142f5: xor rsi, rax
    rsi = t48;

    // 0x1816142f8: xor rdx, r14
    rdx = t49;

    // 0x1816142fb: imul rdx, r8
    rdx = t50;

    // 0x1816142ff: xor rdx, r10
    rdx = t51;

    // 0x18161430c: xor r12, rax
    r12 = t52;

    // 0x18161430f: imul r12, rax
    r12 = t53;

    // 0x181614313: mov rcx, r12
    rcx = v3959;

    // 0x181614316: shr rcx, 0x3c
    rcx = t54;

    // 0x18161431a: mov r8, r12
    r8 = v3959;

    // 0x18161431d: shr r8, 0x20
    r8 = t55;

    // 0x181614321: shr r8, cl
    r8 = t56;

    // 0x18161432e: xor rcx, rdx
    rcx = t57;

    // 0x181614331: or rcx, rsi
    rcx = t58;

    // 0x181614334: xor r8, r12
    r8 = t59;

    // 0x181614337: imul r8, rax
    r8 = t60;

    // 0x18161433b: xor r8, r10
    r8 = t61;

    // 0x181614348: xor rax, r8
    rax = t62;

    // 0x18161434b: or rax, rcx
    rax = t63;

    // 0x18161434e: not r15b
    r15 = t64;

    // 0x181614351: setne al
    rax = t65;

    // 0x181614354: and al, r15b
    rax = t66;

    // 0x181614357: mov ecx, edi
    rcx = t67;

    // 0x181614359: xor cl, al
    rcx = t68;

    // 0x18161435b: and cl, dil
    rcx = t69;

    // 0x18161435e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3155;

    // 0x181614365: sub rdx, r11
    rdx = v4068;

    // 0x181614368: mov rsi, rdx
    rsi = v4076;

    // 0x181614378: xor cl, al
    rcx = t70;

    // 0x18161437a: movzx eax, cl
    rax = t71;

    // 0x181614381: imul r13, rax
    r13 = t72;

    // 0x181614385: add rdx, r13
    rdx = t73;

    // 0x18161438c: add r9, r11
    r9 = v4130;

    // 0x18161438f: mov r14, qword ptr [rbp - 0x30]
    r14 = v2948;

    // 0x181614397: add r9, rdx
    r9 = v4138;

    // 0x1816143b2: mov rdx, rcx
    rdx = v4162;

    // 0x1816143b5: mov r8, rcx
    r8 = v4162;

    // 0x1816143b8: xor rdx, rax
    rdx = v4164;

    // 0x1816143bf: mov rcx, rdx
    rcx = v4177;

    // 0x1816143c6: mov rsi, rdx
    rsi = v4177;

    // 0x1816143e1: mov rdi, r8
    rdi = v4168;

    // 0x1816143e4: xor rdi, rax
    rdi = v4217;

    // 0x1816143eb: mov rcx, rdi
    rcx = v4228;

    // 0x1816143f2: mov rdx, rdi
    rdx = v4228;

    // 0x181614410: mov rdi, r8
    rdi = v4168;

    // 0x181614413: mov r9, r8
    r9 = v4168;

    // 0x181614416: xor rdi, rax
    rdi = v4275;

    // 0x18161441d: mov rcx, rdi
    rcx = v4288;

    // 0x181614424: mov r8, rdi
    r8 = v4288;

    // 0x181614468: mov rdi, r9
    rdi = v4279;

    // 0x18161446f: xor rdi, rsi
    rdi = v4374;

    // 0x181614476: mov rcx, rdi
    rcx = v4396;

    // 0x18161447d: mov r8, rdi
    r8 = v4396;

    // 0x1816144ad: or rcx, rax
    rcx = v4354;

    // 0x1816144be: mov rdi, r9
    rdi = v4279;

    // 0x1816144c1: xor rdi, rax
    rdi = v4488;

    // 0x1816144c8: mov rcx, rdi
    rcx = v4499;

    // 0x1816144cf: mov r8, rdi
    r8 = v4499;

    // 0x181614501: mov r8, rcx
    r8 = v4583;

    // 0x18161450e: mov r11, qword ptr [rbp - 0x10]
    r11 = v2805;

    // 0x181614512: mov rdi, r11
    rdi = v4589;

    // 0x181614515: xor rdi, rdx
    rdi = t74;

    // 0x181614518: imul rdi, rdx
    rdi = t75;

    // 0x18161451c: mov rcx, rdi
    rcx = v4600;

    // 0x18161451f: shr rcx, 0x3c
    rcx = t76;

    // 0x181614523: mov rax, rdi
    rax = v4600;

    // 0x181614526: shr rax, 0x20
    rax = t77;

    // 0x18161452a: shr rax, cl
    rax = t78;

    // 0x181614537: xor rax, rdi
    rax = t79;

    // 0x18161453a: imul rax, rdx
    rax = t80;

    // 0x181614548: mov rdi, r11
    rdi = v4589;

    // 0x18161454b: xor rdi, rdx
    rdi = t81;

    // 0x18161454e: imul rdi, rdx
    rdi = t82;

    // 0x181614552: mov rcx, rdi
    rcx = v4669;

    // 0x181614555: shr rcx, 0x3c
    rcx = t83;

    // 0x181614559: mov rsi, rdi
    rsi = v4669;

    // 0x18161455c: shr rsi, 0x20
    rsi = t84;

    // 0x181614560: shr rsi, cl
    rsi = t85;

    // 0x181614563: xor rsi, rdi
    rsi = t86;

    // 0x181614566: imul rsi, rdx
    rsi = t87;

    // 0x18161456a: imul r15, r8
    r15 = v4319;

    // 0x18161456e: mov r12, qword ptr [rbp - 0x18]
    r12 = v2844;

    // 0x181614575: mov r13, qword ptr [rbp - 0x38]
    r13 = v3529;

    // 0x181614591: xor rax, rsi
    rax = t88;

    // 0x1816145a0: xor rdi, rax
    rdi = t89;

    // 0x1816145a3: setne cl
    rcx = t90;

    // 0x1816145b7: mov r8, r11
    r8 = v4589;

    // 0x1816145ba: xor r8, rax
    r8 = t91;

    // 0x1816145bd: imul r8, rax
    r8 = t92;

    // 0x1816145c1: mov rcx, r8
    rcx = v4798;

    // 0x1816145c4: shr rcx, 0x3c
    rcx = t93;

    // 0x1816145c8: mov r9, r8
    r9 = v4798;

    // 0x1816145cb: shr r9, 0x20
    r9 = t94;

    // 0x1816145cf: shr r9, cl
    r9 = t95;

    // 0x1816145d2: xor r9, r8
    r9 = t96;

    // 0x1816145d5: imul r9, rax
    r9 = t97;

    // 0x1816145d9: xor r9, rsi
    r9 = t98;

    // 0x1816145e8: xor rax, r9
    rax = t99;

    // 0x1816145eb: setne cl
    rcx = t100;

    // 0x1816145ff: mov r9, r11
    r9 = v4589;

    // 0x181614602: xor r9, r8
    r9 = t101;

    // 0x181614605: imul r9, r8
    r9 = t102;

    // 0x181614609: mov rcx, r9
    rcx = v4885;

    // 0x18161460c: shr rcx, 0x3c
    rcx = t103;

    // 0x181614610: mov r10, r9
    r10 = v4885;

    // 0x181614613: shr r10, 0x20
    r10 = t104;

    // 0x181614617: shr r10, cl
    r10 = t105;

    // 0x18161461a: xor r10, r9
    r10 = t106;

    // 0x18161461d: imul r10, r8
    r10 = t107;

    // 0x181614621: xor r10, rsi
    r10 = t108;

    // 0x181614631: xor rcx, r10
    rcx = t109;

    // 0x181614634: setne r8b
    r8 = t110;

    // 0x18161463c: or rax, rdi
    rax = t111;

    // 0x181614641: or rax, rcx
    rax = t112;

    // 0x181614644: sete dil
    rdi = t113;

    // 0x181614652: mov r8, r11
    r8 = v4589;

    // 0x181614655: xor r8, rax
    r8 = t114;

    // 0x181614658: imul r8, rax
    r8 = t115;

    // 0x18161465c: mov rcx, r8
    rcx = v4995;

    // 0x18161465f: shr rcx, 0x3c
    rcx = t116;

    // 0x181614663: mov r9, r8
    r9 = v4995;

    // 0x181614666: shr r9, 0x20
    r9 = t117;

    // 0x18161466a: shr r9, cl
    r9 = t118;

    // 0x181614674: xor r9, r8
    r9 = t119;

    // 0x181614677: imul r9, rax
    r9 = t120;

    // 0x18161467b: xor r9, rsi
    r9 = t121;

    // 0x181614682: add rdx, r15
    rdx = v4709;

    // 0x181614685: mov rax, r9
    rax = v5053;

    // 0x181614688: sub rax, rdx
    rax = t122;

    // 0x181614695: add r10, rax
    r10 = t123;

    // 0x181614698: mov r9, r14
    r9 = v4146;

    // 0x1816146a5: add r10, rdx
    r10 = v5071;

    // 0x1816146cd: sub rsi, rdx
    rsi = v5151;

    // 0x1816146da: mov r8, rbx
    r8 = v3604;

    // 0x1816146dd: xor r8, r13
    r8 = t124;

    // 0x1816146e0: imul r8, r13
    r8 = t125;

    // 0x1816146e4: mov rcx, r8
    rcx = v5178;

    // 0x1816146e7: shr rcx, 0x3c
    rcx = t126;

    // 0x1816146eb: mov rdi, r8
    rdi = v5178;

    // 0x1816146ee: shr rdi, 0x20
    rdi = t127;

    // 0x1816146f2: shr rdi, cl
    rdi = t128;

    // 0x1816146ff: mov r12, rbx
    r12 = v3604;

    // 0x181614702: xor r12, r14
    r12 = t129;

    // 0x181614705: imul r12, r14
    r12 = t130;

    // 0x181614709: mov rcx, r12
    rcx = v5218;

    // 0x18161470c: shr rcx, 0x3c
    rcx = t131;

    // 0x181614710: mov rax, r12
    rax = v5218;

    // 0x181614713: shr rax, 0x20
    rax = t132;

    // 0x181614717: shr rax, cl
    rax = t133;

    // 0x18161471a: xor rdi, r8
    rdi = t134;

    // 0x18161471d: imul rdi, r13
    rdi = t135;

    // 0x181614721: xor rax, r12
    rax = t136;

    // 0x181614724: imul rax, r14
    rax = t137;

    // 0x181614728: xor rdi, rax
    rdi = t138;

    // 0x181614735: xor r13, rdi
    r13 = t139;

    // 0x181614742: mov r8, rbx
    r8 = v3604;

    // 0x181614745: xor r8, rdi
    r8 = t140;

    // 0x181614748: imul r8, rdi
    r8 = t141;

    // 0x18161474c: mov rcx, r8
    rcx = v5296;

    // 0x18161474f: shr rcx, 0x3c
    rcx = t142;

    // 0x181614753: mov r14, r8
    r14 = v5296;

    // 0x181614756: shr r14, 0x20
    r14 = t143;

    // 0x18161475a: shr r14, cl
    r14 = t144;

    // 0x18161475d: xor r14, r8
    r14 = t145;

    // 0x181614760: imul r14, rdi
    r14 = t146;

    // 0x181614764: xor r14, rax
    r14 = t147;

    // 0x181614771: xor rcx, r14
    rcx = t148;

    // 0x181614774: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4105;

    // 0x181614778: mov r8, r9
    r8 = v5099;

    // 0x18161477b: and dil, r8b
    rdi = t149;

    // 0x18161478a: or rcx, r13
    rcx = t150;

    // 0x18161478d: sete dil
    rdi = t151;

    // 0x181614791: and dil, r8b
    rdi = t149;

    // 0x18161479e: mov r14, rbx
    r14 = v3604;

    // 0x1816147a1: xor r14, r8
    r14 = t152;

    // 0x1816147a4: imul r14, r8
    r14 = t153;

    // 0x1816147a8: mov rcx, r14
    rcx = v5407;

    // 0x1816147ab: shr rcx, 0x3c
    rcx = t154;

    // 0x1816147af: mov r12, r14
    r12 = v5407;

    // 0x1816147b2: shr r12, 0x20
    r12 = t155;

    // 0x1816147b6: shr r12, cl
    r12 = t156;

    // 0x1816147b9: xor r12, r14
    r12 = t157;

    // 0x1816147bc: imul r12, r8
    r12 = t158;

    // 0x1816147c0: xor r12, rax
    r12 = t159;

    // 0x1816147d6: sete r8b
    r8 = t160;

    // 0x1816147e1: mov rdi, r8
    rdi = v5470;

    // 0x1816147ee: xor rbx, r8
    rbx = t161;

    // 0x1816147f1: imul rbx, r8
    rbx = t162;

    // 0x1816147f5: mov rcx, rbx
    rcx = v5488;

    // 0x1816147f8: shr rcx, 0x3c
    rcx = t163;

    // 0x1816147fc: mov r11, rbx
    r11 = v5488;

    // 0x1816147ff: shr r11, 0x20
    r11 = t164;

    // 0x181614803: shr r11, cl
    r11 = t165;

    // 0x181614806: xor r11, rbx
    r11 = t166;

    // 0x181614809: imul r11, r8
    r11 = t167;

    // 0x18161480d: xor r11, rax
    r11 = t168;

    // 0x181614810: mov rax, r11
    rax = v5528;

    // 0x181614813: sub rax, r10
    rax = t169;

    // 0x181614816: sub rax, rdx
    rax = v5537;

    // 0x181614819: sub rax, rsi
    rax = v5545;

    // 0x181614826: add rcx, rax
    rcx = t170;

    // 0x18161482d: add r10, rdx
    r10 = v5571;

    // 0x181614830: add r10, rsi
    r10 = v5579;

    // 0x181614837: mov r12, rdi
    r12 = v5477;

    // 0x181614847: add r10, rcx
    r10 = v5603;

    // 0x18161484e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5024;

    // 0x181614852: mov rax, qword ptr [rbp - 0xc0]
    rax = v2818;

    // 0x181614883: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3448;

    // 0x18161489c: mov r14, rdx
    r14 = v5646;

    // 0x18161489f: sub r14, rax
    r14 = t171;

    // 0x1816148a2: add rsi, r14
    rsi = t172;

    // 0x1816148a5: add r8, r14
    r8 = t173;

    // 0x1816148a8: add rcx, rax
    rcx = v5632;

    // 0x1816148b5: imul r14, rax
    r14 = t174;

    // 0x1816148b9: mov r9, qword ptr [rbp - 0x78]
    r9 = v5132;

    // 0x1816148c1: add rcx, rsi
    rcx = v5690;

    // 0x1816148c4: sub r8, rsi
    r8 = v5682;

    // 0x1816148c7: sub rdx, rsi
    rdx = v5646;

    // 0x1816148ca: add rdx, r14
    rdx = v5700;

    // 0x1816148d1: add rcx, r8
    rcx = v5710;

    // 0x1816148d4: sub rdx, r8
    rdx = v5734;

    // 0x1816148db: mov r15, r12
    r15 = v5599;

    // 0x1816148e2: add rdx, rcx
    rdx = v5746;

    // 0x1816148e5: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1816148fa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4279;

    // 0x1816148fe: mov r14, rdx
    r14 = v5813;

    // 0x181614901: xor r14, rsi
    r14 = v5811;

    // 0x181614908: mov rcx, r14
    rcx = v5824;

    // 0x18161490f: mov r8, r14
    r8 = v5824;

    // 0x181614923: xor rdx, r12
    rdx = v5853;

    // 0x18161492a: mov rcx, rdx
    rcx = v5862;

    // 0x181614931: mov rax, rdx
    rax = v5862;

    // 0x181614966: mov rdx, r8
    rdx = v5931;

    // 0x181614969: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3002;

    // 0x181614970: and rdx, rsi
    rdx = t175;

    // 0x181614973: add rdx, rdx
    rdx = t176;

    // 0x181614976: lea rcx, [r8 + rsi]
    rcx = t177;

    // 0x18161497a: mov r14, rcx
    r14 = v5958;

    // 0x18161497d: sub rcx, rdx
    rcx = t178;

    // 0x181614980: mov rdi, rsi
    rdi = v5941;

    // 0x181614983: shr rsi, 0x22
    rsi = t179;

    // 0x181614987: mov rdx, rsi
    rdx = v5972;

    // 0x18161498a: mov r12, r8
    r12 = v5931;

    // 0x18161498d: mov rsi, r8
    rsi = v5931;

    // 0x181614994: and edx, r8d
    rdx = t180;

    // 0x1816149a4: and r14, r8
    r14 = t181;

    // 0x1816149a7: shr rdi, 0x23
    rdi = t182;

    // 0x1816149b2: adc esi, edi
    rsi = t183;

    // 0x1816149b4: and rcx, r8
    rcx = t184;

    // 0x1816149ba: sbb esi, edx
    rsi = t185;

    // 0x1816149bc: shl rsi, 0x23
    rsi = t186;

    // 0x1816149c0: or rsi, rcx
    rsi = t187;

    // 0x1816149c3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4361;

    // 0x1816149ca: or r10, qword ptr [rbp - 0x88]
    r10 = v4570;

    // 0x1816149d1: mov r14, qword ptr [rbp - 0x40]
    r14 = v2881;

    // 0x1816149d5: sub r14, rsi
    r14 = t188;

    // 0x1816149d8: mov rbx, r9
    rbx = v5704;

    // 0x1816149db: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4719;

    // 0x1816149df: or r9, rcx
    r9 = v6106;

    // 0x1816149e2: mov r13, qword ptr [rbp - 0x18]
    r13 = v5363;

    // 0x1816149e6: mov rdx, r13
    rdx = v6115;

    // 0x1816149e9: or rdx, r15
    rdx = v5766;

    // 0x1816149f0: mov r15, qword ptr [rbp - 0x10]
    r15 = v5024;

    // 0x1816149f4: or r9, r15
    r9 = v6137;

    // 0x1816149f7: or r9, rdx
    r9 = v6119;

    // 0x1816149fa: mov rdx, r9
    rdx = v6146;

    // 0x1816149fd: mov r8, qword ptr [rbp - 0x98]
    r8 = v4459;

    // 0x181614a04: or rdx, r8
    rdx = v6155;

    // 0x181614a07: or rdx, r10
    rdx = v6087;

    // 0x181614a0e: add rdx, rsi
    rdx = v6078;

    // 0x181614a11: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x181614a34: mov r14, qword ptr [rbp - 0x28]
    r14 = v2831;

    // 0x181614a38: mov rax, r14
    rax = v6215;

    // 0x181614a61: or rdx, rsi
    rdx = v6230;

    // 0x181614a64: mov rax, r15
    rax = v6137;

    // 0x181614a67: or rax, rcx
    rax = v6106;

    // 0x181614a6a: or rax, r8
    rax = v6155;

    // 0x181614a6d: or rax, r10
    rax = v6087;

    // 0x181614a7a: mov r14, qword ptr [rbp - 0x60]
    r14 = v2931;

    // 0x181614a7e: imul rsi, r14
    rsi = t189;

    // 0x181614a82: sub r14, rdx
    r14 = t190;

    // 0x181614a89: sub rsi, rdx
    rsi = t191;

    // 0x181614a8c: add rdx, rax
    rdx = v6274;

    // 0x181614a8f: sub rsi, rax
    rsi = v6324;

    // 0x181614a92: sub r14, rax
    r14 = v6312;

    // 0x181614a95: mov rax, rsi
    rax = v6340;

    // 0x181614a98: mov rcx, rbx
    rcx = v6104;

    // 0x181614a9f: add rdx, rax
    rdx = v6332;

    // 0x181614aa2: sub r14, rax
    r14 = v6348;

    // 0x181614aa5: sub rsi, rax
    rsi = v6340;

    // 0x181614aac: add rdx, r14
    rdx = v6364;

    // 0x181614aaf: sub rsi, r14
    rsi = v6380;

    // 0x181614ab2: mov r10, qword ptr [rbp - 0x70]
    r10 = v5599;

    // 0x181614aba: add rsi, rdx
    rsi = v6392;

    // 0x181614ac5: mov rax, qword ptr [rbp - 0x80]
    rax = v4948;

    // 0x181614ac9: or rax, qword ptr [rbp - 0x90]
    rax = t192;

    // 0x181614ad0: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4774;

    // 0x181614ad7: or r15, rax
    r15 = t193;

    // 0x181614ada: or r15, qword ptr [rbp - 0xd0]
    r15 = t194;

    // 0x181614ae1: or r15, rbx
    r15 = v6451;

    // 0x181614ae4: mov r13, qword ptr [rbp - 0x40]
    r13 = v6119;

    // 0x181614ae8: or r15, r13
    r15 = v6458;

    // 0x181614af5: imul rax, r15
    rax = t195;

    // 0x181614b03: add rdx, rax
    rdx = t196;

    // 0x181614b20: imul rax, r15
    rax = t197;

    // 0x181614b2e: add rdx, rax
    rdx = t198;

    // 0x181614b31: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t199;

    // 0x181614b41: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3015;

    // 0x181614b48: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4279;

    // 0x181614b4c: sub rsi, rdi
    rsi = v6536;

    // 0x181614b53: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5024;

    // 0x181614b57: mov rax, rbx
    rax = v6552;

    // 0x181614b5a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2976;

    // 0x181614b73: add rdx, r8
    rdx = v6556;

    // 0x181614b76: add rsi, rdi
    rsi = v6538;

    // 0x181614b79: mov r14, rsi
    r14 = v6576;

    // 0x181614b7c: mov rsi, rdi
    rsi = v6538;

    // 0x181614b7f: sub rsi, r8
    rsi = t200;

    // 0x181614b90: add rsi, r8
    rsi = v6588;

    // 0x181614b97: add rdx, rsi
    rdx = v6568;

    // 0x181614b9a: sub r8, rsi
    r8 = v6598;

    // 0x181614ba1: add r8, rdx
    r8 = v6614;

    // 0x181614bac: mov rax, qword ptr [rbp - 0x20]
    rax = v4105;

    // 0x181614bb0: not al
    rax = t201;

    // 0x181614bb2: or al, byte ptr [rbp - 1]
    rax = t202;

    // 0x181614bb5: movzx eax, al
    rax = t203;

    // 0x181614bba: mov r8, rcx
    r8 = v6358;

    // 0x181614bbd: mov rdi, r10
    rdi = v6408;

    // 0x181614bcc: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2989;

    // 0x181614bd3: imul rcx, rdx
    rcx = t204;

    // 0x181614bdb: add rcx, rdx
    rcx = v6688;

    // 0x181614bf8: imul rax, r15
    rax = t205;

    // 0x181614c06: add rcx, rax
    rcx = t206;

    // 0x181614c23: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x181614c2a: mov r9, qword ptr [rbp - 0x50]
    r9 = v4719;

    // 0x181614c32: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5053;

    // 0x181614c36: sub rdx, rax
    rdx = v6777;

    // 0x181614c43: add rcx, rdx
    rcx = t207;

    // 0x181614c4a: add rcx, rax
    rcx = v6773;

    // 0x181614c57: sub rax, rcx
    rax = v6809;

    // 0x181614c5e: sub r11, rcx
    r11 = v5528;

    // 0x181614c61: add rcx, rax
    rcx = v6819;

    // 0x181614c64: sub r11, rax
    r11 = v6823;

    // 0x181614c71: sub rax, rcx
    rax = v6847;

    // 0x181614c74: mov r10, qword ptr [rbp - 0x18]
    r10 = v5363;

    // 0x181614c7c: sub r11, rax
    r11 = v6839;

    // 0x181614c89: add rdx, r11
    rdx = t208;

    // 0x181614c8c: add rcx, rsi
    rcx = v6761;

    // 0x181614c8f: add rcx, rax
    rcx = v6881;

    // 0x181614c9f: mov r11, rdi
    r11 = v6677;

    // 0x181614ca6: add rax, rdx
    rax = v6899;

    // 0x181614cd0: mov rax, qword ptr [rbp - 0xb8]
    rax = v4629;

    // 0x181614cd7: imul rcx, rax
    rcx = v6953;

    // 0x181614ce5: imul rdx, rax
    rdx = v6961;

    // 0x181614cfa: sub rdx, rsi
    rdx = v6963;

    // 0x181614cfd: mov rax, rbx
    rax = v6552;

    // 0x181614d04: sub rdx, rax
    rdx = v6981;

    // 0x181614d07: mov r9, rax
    r9 = v6991;

    // 0x181614d1c: sub rdx, rdi
    rdx = v6995;

    // 0x181614d37: sub rdx, r8
    rdx = v7013;

    // 0x181614d45: add rcx, rsi
    rcx = v7063;

    // 0x181614d48: add rcx, r9
    rcx = v7071;

    // 0x181614d4b: add rcx, rdi
    rcx = v7079;

    // 0x181614d4e: add rcx, r8
    rcx = v7087;

    // 0x181614d51: add rcx, rdx
    rcx = v7095;

    // 0x181614d6c: pop rbp
    rbp = v2057;

    // 0x1803980fa: mov rsp, r12
    rsp = v6183;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5779;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6175;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6414;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6490;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6521;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6634;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6698;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v6584;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6744;

    // 0x180198963: mov rdi, rcx
    rdi = v7169;

    // 0x180198970: mov r8, rcx
    r8 = v7169;

    // 0x180198973: imul r8, rax
    r8 = t209;

    // 0x180198977: mov r14, r8
    r14 = v7307;

    // 0x18019897a: shr r14, 0x20
    r14 = t210;

    // 0x18019897e: mov rcx, r8
    rcx = v7307;

    // 0x180198981: shr rcx, 0x3c
    rcx = t211;

    // 0x180198985: shr r14, cl
    r14 = t212;

    // 0x180198988: mov rsi, rdx
    rsi = v7171;

    // 0x18019898b: xor r14, r8
    r14 = t213;

    // 0x18019898e: imul r14, rax
    r14 = t214;

    // 0x180198992: xor r14, rdi
    r14 = t215;

    // 0x18019899f: imul rax, r14
    rax = t216;

    // 0x1801989aa: neg rax
    rax = t217;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t218;

    // 0x1801989c6: neg rax
    rax = t219;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t220;

    // 0x1801989e2: neg rax
    rax = t221;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t222;

    // 0x180198a01: xor r8, rdi
    r8 = t223;

    // 0x180198a04: xor r8, rax
    r8 = t224;

    // 0x180198a11: imul rax, r14
    rax = t225;

    // 0x180198a1c: sub r9, rax
    r9 = t226;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee7f = t234;
    *(uint8_t*)0x7fff001fee7e = t235;
    *(uint8_t*)0x7fff001fee7d = t236;
    *(uint8_t*)0x7fff001fee7c = t237;
    *(uint8_t*)0x7fff001fee7b = t238;
    *(uint8_t*)0x7fff001fee7a = t239;
    *(uint8_t*)0x7fff001fee79 = t240;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001feebf = t248;
    *(uint8_t*)0x7fff001feebe = t249;
    *(uint8_t*)0x7fff001feebd = t250;
    *(uint8_t*)0x7fff001feebc = t251;
    *(uint8_t*)0x7fff001feebb = t252;
    *(uint8_t*)0x7fff001feeba = t253;
    *(uint8_t*)0x7fff001feeb9 = t254;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t255;
    *(uint8_t*)0x7fff001feec6 = t256;
    *(uint8_t*)0x7fff001feec5 = t257;
    *(uint8_t*)0x7fff001feec4 = t258;
    *(uint8_t*)0x7fff001feec3 = t259;
    *(uint8_t*)0x7fff001feec2 = t260;
    *(uint8_t*)0x7fff001feec1 = t261;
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
    *(uint8_t*)0x7fff001feee7 = t262;
    *(uint8_t*)0x7fff001feee6 = t263;
    *(uint8_t*)0x7fff001feee5 = t264;
    *(uint8_t*)0x7fff001feee4 = t265;
    *(uint8_t*)0x7fff001feee3 = t266;
    *(uint8_t*)0x7fff001feee2 = t267;
    *(uint8_t*)0x7fff001feee1 = t268;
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
    *(uint8_t*)0x7fff001feeff = t269;
    *(uint8_t*)0x7fff001feefe = t270;
    *(uint8_t*)0x7fff001feefd = t271;
    *(uint8_t*)0x7fff001feefc = t272;
    *(uint8_t*)0x7fff001feefb = t273;
    *(uint8_t*)0x7fff001feefa = t274;
    *(uint8_t*)0x7fff001feef9 = t275;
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
    *(uint8_t*)0x7fff001fef0f = t276;
    *(uint8_t*)0x7fff001fef0e = t277;
    *(uint8_t*)0x7fff001fef0d = t278;
    *(uint8_t*)0x7fff001fef0c = t279;
    *(uint8_t*)0x7fff001fef0b = t280;
    *(uint8_t*)0x7fff001fef0a = t281;
    *(uint8_t*)0x7fff001fef09 = t282;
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
    *(uint8_t*)0x7fff001fef37 = t283;
    *(uint8_t*)0x7fff001fef36 = t284;
    *(uint8_t*)0x7fff001fef35 = t285;
    *(uint8_t*)0x7fff001fef34 = t286;
    *(uint8_t*)0x7fff001fef33 = t287;
    *(uint8_t*)0x7fff001fef32 = t288;
    *(uint8_t*)0x7fff001fef31 = t289;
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
    *(uint8_t*)0x7fff001fef67 = t290;
    *(uint8_t*)0x7fff001fef66 = t291;
    *(uint8_t*)0x7fff001fef65 = t292;
    *(uint8_t*)0x7fff001fef64 = t293;
    *(uint8_t*)0x7fff001fef63 = t294;
    *(uint8_t*)0x7fff001fef62 = t295;
    *(uint8_t*)0x7fff001fef61 = t296;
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
    *(uint8_t*)0x7fff001fef7f = t297;
    *(uint8_t*)0x7fff001fef7e = t298;
    *(uint8_t*)0x7fff001fef7d = t299;
    *(uint8_t*)0x7fff001fef7c = t300;
    *(uint8_t*)0x7fff001fef7b = t301;
    *(uint8_t*)0x7fff001fef7a = t302;
    *(uint8_t*)0x7fff001fef79 = t303;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t304;
    *(uint8_t*)0x7fff001fefbe = t305;
    *(uint8_t*)0x7fff001fefbd = t306;
    *(uint8_t*)0x7fff001fefbc = t307;
    *(uint8_t*)0x7fff001fefbb = t308;
    *(uint8_t*)0x7fff001fefba = t309;
    *(uint8_t*)0x7fff001fefb9 = t310;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1804068e7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b8db64: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b8db75: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181613f46: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181613f55: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x61;
    *(uint8_t*)0x7fff001fedce = 0xad;
    *(uint8_t*)0x7fff001fedcd = 0xa8;
    *(uint8_t*)0x7fff001fedcc = 0x3d;
    *(uint8_t*)0x7fff001fedcb = 0x4f;
    *(uint8_t*)0x7fff001fedca = 0xab;
    *(uint8_t*)0x7fff001fedc9 = 0xe2;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x181613f5e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x181613f67: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t318;
    *(uint8_t*)0x7fff001fed76 = t319;
    *(uint8_t*)0x7fff001fed75 = t320;
    *(uint8_t*)0x7fff001fed74 = t321;
    *(uint8_t*)0x7fff001fed73 = t322;
    *(uint8_t*)0x7fff001fed72 = t323;
    *(uint8_t*)0x7fff001fed71 = t324;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x181613f73: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x181613f89: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd2fbe31178827425;

    // 0x181613f8c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181613f9c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd2fbe31178827426;

    // 0x181613faa: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t325;
    *(uint8_t*)0x7fff001fedf6 = t326;
    *(uint8_t*)0x7fff001fedf5 = t327;
    *(uint8_t*)0x7fff001fedf4 = t328;
    *(uint8_t*)0x7fff001fedf3 = t329;
    *(uint8_t*)0x7fff001fedf2 = t330;
    *(uint8_t*)0x7fff001fedf1 = t331;
    *(uint64_t*)0x7fff001fedf0 = v2881;

    // 0x181613fdd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t332;
    *(uint8_t*)0x7fff001fedd6 = t333;
    *(uint8_t*)0x7fff001fedd5 = t334;
    *(uint8_t*)0x7fff001fedd4 = t335;
    *(uint8_t*)0x7fff001fedd3 = t336;
    *(uint8_t*)0x7fff001fedd2 = t337;
    *(uint8_t*)0x7fff001fedd1 = t338;
    *(uint64_t*)0x7fff001fedd0 = v2931;

    // 0x181613ff0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2950;

    // 0x181613fff: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t339;
    *(uint8_t*)0x7fff001fed56 = t340;
    *(uint8_t*)0x7fff001fed55 = t341;
    *(uint8_t*)0x7fff001fed54 = t342;
    *(uint8_t*)0x7fff001fed53 = t343;
    *(uint8_t*)0x7fff001fed52 = t344;
    *(uint8_t*)0x7fff001fed51 = t345;
    *(uint64_t*)0x7fff001fed50 = v2963;

    // 0x18161400e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t346;
    *(uint8_t*)0x7fff001fed46 = t347;
    *(uint8_t*)0x7fff001fed45 = t348;
    *(uint8_t*)0x7fff001fed44 = t349;
    *(uint8_t*)0x7fff001fed43 = t350;
    *(uint8_t*)0x7fff001fed42 = t351;
    *(uint8_t*)0x7fff001fed41 = t352;
    *(uint64_t*)0x7fff001fed40 = v2976;

    // 0x18161401d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t353;
    *(uint8_t*)0x7fff001fed3e = t354;
    *(uint8_t*)0x7fff001fed3d = t355;
    *(uint8_t*)0x7fff001fed3c = t356;
    *(uint8_t*)0x7fff001fed3b = t357;
    *(uint8_t*)0x7fff001fed3a = t358;
    *(uint8_t*)0x7fff001fed39 = t359;
    *(uint64_t*)0x7fff001fed38 = v2989;

    // 0x18161402c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t360;
    *(uint8_t*)0x7fff001fed6e = t361;
    *(uint8_t*)0x7fff001fed6d = t362;
    *(uint8_t*)0x7fff001fed6c = t363;
    *(uint8_t*)0x7fff001fed6b = t364;
    *(uint8_t*)0x7fff001fed6a = t365;
    *(uint8_t*)0x7fff001fed69 = t366;
    *(uint64_t*)0x7fff001fed68 = v3002;

    // 0x18161403b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3015;

    // 0x18161404a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3028;

    // 0x181614094: cmp edi, eax
    *(bytes<0>*)<sym> = 0x125b9;

    // 0x1816140bd: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3155;

    // 0x181614106: cmp r10, r11
    *(bytes<0>*)<sym> = t367;

    // 0x181614109: adc ecx, eax
    *(bytes<0>*)<sym> = t368;

    // 0x181614115: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2948;

    // 0x18161412d: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = 0xe5;

    // 0x181614134: cmp r8b, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x18161417c: cmp edx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x18161418a: mov dword ptr [rcx + rsi], r8d
    *(uint8_t*)0x7fff001fed23 = 0x8;
    *(uint8_t*)0x7fff001fed22 = 0xc9;
    *(uint8_t*)0x7fff001fed21 = 0x25;
    *(uint8_t*)0x7fff001fed20 = 0x2e;
    *(uint32_t*)0x7fff001fed20 = 0x8c9252e;

    // 0x181614198: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2844;

    // 0x1816141ab: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf3a438ac6e662f83;

    // 0x1816141b1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3499;

    // 0x1816141c4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf3a438ac6e662f84;

    // 0x1816141ca: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3529;

    // 0x181614212: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x18161421d: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x8;
    *(uint8_t*)0x7fff001fed82 = 0xc9;
    *(uint8_t*)0x7fff001fed81 = 0x25;
    *(uint64_t*)0x7fff001fed80 = v3448;

    // 0x181614230: cmp rax, 1
    *(bytes<0>*)<sym> = 0xfffffffff736dad1;

    // 0x181614234: adc r12d, -1
    *(bytes<0>*)<sym> = t369;

    // 0x181614241: cmp rdx, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x181614244: adc r12d, 0
    *(bytes<0>*)<sym> = t371;

    // 0x181614252: shr eax, 0x1c
    *(bytes<0>*)<sym> = t372;

    // 0x181614255: and eax, 1
    *(bytes<0>*)<sym> = t373;

    // 0x18161425f: mov r15d, edi
    *(bytes<0>*)<sym> = t374;

    // 0x181614357: mov ecx, edi
    *(bytes<0>*)<sym> = t374;

    // 0x18161437a: movzx eax, cl
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x18161437d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t377;
    *(uint8_t*)0x7fff001fee16 = t378;
    *(uint8_t*)0x7fff001fee15 = t379;
    *(uint8_t*)0x7fff001fee14 = t380;
    *(uint8_t*)0x7fff001fee13 = t381;
    *(uint8_t*)0x7fff001fee12 = t382;
    *(uint8_t*)0x7fff001fee11 = t383;
    *(uint64_t*)0x7fff001fee10 = v4105;

    // 0x181614457: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4361;

    // 0x18161446b: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4279;

    // 0x1816144a4: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4459;

    // 0x1816144f1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816144f7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4570;

    // 0x181614530: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4629;

    // 0x18161457c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4719;

    // 0x1816145a6: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4774;

    // 0x1816145ee: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4861;

    // 0x181614638: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4948;

    // 0x181614670: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5024;

    // 0x18161467e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t384;
    *(uint8_t*)0x7fff001fedfe = t385;
    *(uint8_t*)0x7fff001fedfd = t386;
    *(uint8_t*)0x7fff001fedfc = t387;
    *(uint8_t*)0x7fff001fedfb = t388;
    *(uint8_t*)0x7fff001fedfa = t389;
    *(uint8_t*)0x7fff001fedf9 = t390;
    *(uint64_t*)0x7fff001fedf8 = v5053;

    // 0x1816146b8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5132;

    // 0x181614786: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5363;

    // 0x1816147cd: cmp r12, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x18161484a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xf2;
    *(uint8_t*)0x7fff001fee06 = 0x90;
    *(uint8_t*)0x7fff001fee05 = 0x1c;
    *(uint8_t*)0x7fff001fee04 = 0xe9;
    *(uint8_t*)0x7fff001fee03 = 0xb5;
    *(uint8_t*)0x7fff001fee02 = 0x3a;
    *(uint8_t*)0x7fff001fee01 = 0x63;
    *(uint64_t*)0x7fff001fee00 = v5611;

    // 0x1816148de: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5599;

    // 0x1816148e9: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = 0xf2;
    *(uint8_t*)0x7fff001fee46 = 0x90;
    *(uint8_t*)0x7fff001fee45 = 0x1c;
    *(uint8_t*)0x7fff001fee44 = 0xe9;
    *(uint8_t*)0x7fff001fee43 = 0xb5;
    *(uint8_t*)0x7fff001fee42 = 0x3a;
    *(uint8_t*)0x7fff001fee41 = 0x63;
    *(uint64_t*)0x7fff001fee40 = v5611;

    // 0x1816148ec: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t392;
    *(uint8_t*)0x7fff001fee7e = t393;
    *(uint8_t*)0x7fff001fee7d = t394;
    *(uint8_t*)0x7fff001fee7c = t395;
    *(uint8_t*)0x7fff001fee7b = t396;
    *(uint8_t*)0x7fff001fee7a = t397;
    *(uint8_t*)0x7fff001fee79 = t398;
    *(uint64_t*)0x7fff001fee78 = v5779;

    // 0x181614994: and edx, r8d
    *(bytes<0>*)<sym> = t399;

    // 0x1816149af: cmp r14, r12
    *(bytes<0>*)<sym> = t400;

    // 0x1816149b2: adc esi, edi
    *(bytes<0>*)<sym> = t401;

    // 0x1816149b7: cmp r14, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x1816149ba: sbb esi, edx
    *(bytes<0>*)<sym> = t403;

    // 0x1816149ec: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6119;

    // 0x181614a15: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t404;
    *(uint8_t*)0x7fff001feebe = t405;
    *(uint8_t*)0x7fff001feebd = t406;
    *(uint8_t*)0x7fff001feebc = t407;
    *(uint8_t*)0x7fff001feebb = t408;
    *(uint8_t*)0x7fff001feeba = t409;
    *(uint8_t*)0x7fff001feeb9 = t410;
    *(uint64_t*)0x7fff001feeb8 = v6175;

    // 0x181614a57: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3226c7;

    // 0x181614abd: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0xdd;
    *(uint64_t*)0x7fff001feec0 = v6414;

    // 0x181614b0e: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6490;

    // 0x181614b39: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t411;
    *(uint8_t*)0x7fff001feefe = t412;
    *(uint8_t*)0x7fff001feefd = t413;
    *(uint8_t*)0x7fff001feefc = t414;
    *(uint8_t*)0x7fff001feefb = t415;
    *(uint8_t*)0x7fff001feefa = t416;
    *(uint8_t*)0x7fff001feef9 = t417;
    *(uint64_t*)0x7fff001feef8 = v6521;

    // 0x181614ba4: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t418;
    *(uint8_t*)0x7fff001fef0e = t419;
    *(uint8_t*)0x7fff001fef0d = t420;
    *(uint8_t*)0x7fff001fef0c = t421;
    *(uint8_t*)0x7fff001fef0b = t422;
    *(uint8_t*)0x7fff001fef0a = t423;
    *(uint8_t*)0x7fff001fef09 = t424;
    *(uint64_t*)0x7fff001fef08 = v6634;

    // 0x181614bb5: movzx eax, al
    *(bytes<0>*)<sym> = t425;
    *(bytes<0>*)<sym> = t426;

    // 0x181614bde: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t427;
    *(uint8_t*)0x7fff001fef36 = t428;
    *(uint8_t*)0x7fff001fef35 = t429;
    *(uint8_t*)0x7fff001fef34 = t430;
    *(uint8_t*)0x7fff001fef33 = t431;
    *(uint8_t*)0x7fff001fef32 = t432;
    *(uint8_t*)0x7fff001fef31 = t433;
    *(uint64_t*)0x7fff001fef30 = v6698;

    // 0x181614be6: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6584;

    // 0x181614c11: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v6744;

    // 0x181614ca9: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6913;

    // 0x181614cbe: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6934;

    // 0x1803980fd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x180398102;

    // 0x18039810a: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x18039810f;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t434;
    *(uint8_t*)0x7fff001feff6 = t435;
    *(uint8_t*)0x7fff001feff5 = t436;
    *(uint8_t*)0x7fff001feff4 = t437;
    *(uint8_t*)0x7fff001feff3 = t438;
    *(uint8_t*)0x7fff001feff2 = t439;
    *(uint8_t*)0x7fff001feff1 = t440;
    *(uint64_t*)0x7fff001feff0 = v7177;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t441;
    *(uint8_t*)0x7fff001fefee = t442;
    *(uint8_t*)0x7fff001fefed = t443;
    *(uint8_t*)0x7fff001fefec = t444;
    *(uint8_t*)0x7fff001fefeb = t445;
    *(uint8_t*)0x7fff001fefea = t446;
    *(uint8_t*)0x7fff001fefe9 = t447;
    *(uint64_t*)0x7fff001fefe8 = v7181;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t448;
    *(uint8_t*)0x7fff001fefe6 = t449;
    *(uint8_t*)0x7fff001fefe5 = t450;
    *(uint8_t*)0x7fff001fefe4 = t451;
    *(uint8_t*)0x7fff001fefe3 = t452;
    *(uint8_t*)0x7fff001fefe2 = t453;
    *(uint8_t*)0x7fff001fefe1 = t454;
    *(uint64_t*)0x7fff001fefe0 = v7197;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t455;
    *(uint8_t*)0x7fff001fefde = t456;
    *(uint8_t*)0x7fff001fefdd = t457;
    *(uint8_t*)0x7fff001fefdc = t458;
    *(uint8_t*)0x7fff001fefdb = t459;
    *(uint8_t*)0x7fff001fefda = t460;
    *(uint8_t*)0x7fff001fefd9 = t461;
    *(uint64_t*)0x7fff001fefd8 = v7155;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t462;
    *(uint8_t*)0x7fff001fefd6 = t463;
    *(uint8_t*)0x7fff001fefd5 = t464;
    *(uint8_t*)0x7fff001fefd4 = t465;
    *(uint8_t*)0x7fff001fefd3 = t466;
    *(uint8_t*)0x7fff001fefd2 = t467;
    *(uint8_t*)0x7fff001fefd1 = t468;
    *(uint64_t*)0x7fff001fefd0 = v7189;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xfa9901b8d2a3c66e: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t469;
    *(uint8_t*)0x590bee39fab747b8 = t469;

    // 0xfa9901b8d2a3c670: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t470;
    *(uint8_t*)0x590bee39fab747b8 = t470;

    // 0xfa9901b8d2a3c672: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t471;
    *(uint8_t*)0x590bee39fab747b8 = t471;

    // 0xfa9901b8d2a3c674: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t472;
    *(uint8_t*)0x590bee39fab747b8 = t472;

    // 0xfa9901b8d2a3c676: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t473;
    *(uint8_t*)0x590bee39fab747b8 = t473;

    // 0xfa9901b8d2a3c678: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t474;
    *(uint8_t*)0x590bee39fab747b8 = t474;

    // 0xfa9901b8d2a3c67a: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t475;
    *(uint8_t*)0x590bee39fab747b8 = t475;

    // 0xfa9901b8d2a3c67c: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t476;
    *(uint8_t*)0x590bee39fab747b8 = t476;

    // 0xfa9901b8d2a3c67e: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t477;
    *(uint8_t*)0x590bee39fab747b8 = t477;

    // 0xfa9901b8d2a3c680: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t478;
    *(uint8_t*)0x590bee39fab747b8 = t478;

    // 0xfa9901b8d2a3c682: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t479;
    *(uint8_t*)0x590bee39fab747b8 = t479;

    // 0xfa9901b8d2a3c684: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t480;
    *(uint8_t*)0x590bee39fab747b8 = t480;

    // 0xfa9901b8d2a3c686: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t481;
    *(uint8_t*)0x590bee39fab747b8 = t481;

    // 0xfa9901b8d2a3c688: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t482;
    *(uint8_t*)0x590bee39fab747b8 = t482;

    // 0xfa9901b8d2a3c68a: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t483;
    *(uint8_t*)0x590bee39fab747b8 = t483;

    // 0xfa9901b8d2a3c68c: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t484;
    *(uint8_t*)0x590bee39fab747b8 = t484;

    // 0xfa9901b8d2a3c68e: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t485;
    *(uint8_t*)0x590bee39fab747b8 = t485;

    // 0xfa9901b8d2a3c690: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t486;
    *(uint8_t*)0x590bee39fab747b8 = t486;

    // 0xfa9901b8d2a3c692: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t487;
    *(uint8_t*)0x590bee39fab747b8 = t487;

    // 0xfa9901b8d2a3c694: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t488;
    *(uint8_t*)0x590bee39fab747b8 = t488;

    // 0xfa9901b8d2a3c696: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t489;
    *(uint8_t*)0x590bee39fab747b8 = t489;

    // 0xfa9901b8d2a3c698: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t490;
    *(uint8_t*)0x590bee39fab747b8 = t490;

    // 0xfa9901b8d2a3c69a: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t491;
    *(uint8_t*)0x590bee39fab747b8 = t491;

    // 0xfa9901b8d2a3c69c: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t492;
    *(uint8_t*)0x590bee39fab747b8 = t492;

    // 0xfa9901b8d2a3c69e: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t493;
    *(uint8_t*)0x590bee39fab747b8 = t493;

    // 0xfa9901b8d2a3c6a0: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t494;
    *(uint8_t*)0x590bee39fab747b8 = t494;

    // 0xfa9901b8d2a3c6a2: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t495;
    *(uint8_t*)0x590bee39fab747b8 = t495;

    // 0xfa9901b8d2a3c6a4: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t496;
    *(uint8_t*)0x590bee39fab747b8 = t496;

    // 0xfa9901b8d2a3c6a6: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t497;
    *(uint8_t*)0x590bee39fab747b8 = t497;

    // 0xfa9901b8d2a3c6a8: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t498;
    *(uint8_t*)0x590bee39fab747b8 = t498;

    // 0xfa9901b8d2a3c6aa: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t499;
    *(uint8_t*)0x590bee39fab747b8 = t499;

    // 0xfa9901b8d2a3c6ac: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t500;
    *(uint8_t*)0x590bee39fab747b8 = t500;

    // 0xfa9901b8d2a3c6ae: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t501;
    *(uint8_t*)0x590bee39fab747b8 = t501;

    // 0xfa9901b8d2a3c6b0: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t502;
    *(uint8_t*)0x590bee39fab747b8 = t502;

    // 0xfa9901b8d2a3c6b2: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t503;
    *(uint8_t*)0x590bee39fab747b8 = t503;

    // 0xfa9901b8d2a3c6b4: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t504;
    *(uint8_t*)0x590bee39fab747b8 = t504;

    // 0xfa9901b8d2a3c6b6: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t505;
    *(uint8_t*)0x590bee39fab747b8 = t505;

    // 0xfa9901b8d2a3c6b8: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t506;
    *(uint8_t*)0x590bee39fab747b8 = t506;

    // 0xfa9901b8d2a3c6ba: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t507;
    *(uint8_t*)0x590bee39fab747b8 = t507;

    // 0xfa9901b8d2a3c6bc: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t508;
    *(uint8_t*)0x590bee39fab747b8 = t508;

    // 0xfa9901b8d2a3c6be: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t509;
    *(uint8_t*)0x590bee39fab747b8 = t509;

    // 0xfa9901b8d2a3c6c0: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t510;
    *(uint8_t*)0x590bee39fab747b8 = t510;

    // 0xfa9901b8d2a3c6c2: add byte ptr [rax], al
    *(uint8_t*)0x590bee39fab747b8 = t511;
    *(uint8_t*)0x590bee39fab747b8 = t511;
```
