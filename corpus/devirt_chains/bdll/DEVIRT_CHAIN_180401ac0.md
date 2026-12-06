# Devirtualized pseudocode — chain bdll_180401ac0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401ac0` |
| seed | `0x2686092a2c85d89d` |
| insns_emulated | `2067` |
| expected_insns | `2006` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803c3fb6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1775 |
| raw mem_writes | 2497 |
| stmts after lifting | 4272 |
| constant-only writes before fold | 2794 |
| constant-only writes after fold  | 2794 |
| byte-stores coalesced | 249 |
| stmts killed by DCE | 1673 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff1a0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3543 * v3541)
    t2 = (v3826 & v3822)
    t3 = (0x10 + v3824)
    t4 = (v3835 & v3822)
    t5 = (v3844 >> 0x24)
    t6 = zext<?>(v3863)
    t7 = zext<?>(v3866)
    t8 = (v3867 << 0x24)
    t9 = (v3875 | v3837)
   t10 = (v3908 - v3882)
   t11 = (v3900 + v3910)
   t12 = (v3930 - v3882)
   t13 = (v3882 + v3926)
   t14 = (v3932 - v3926)
   t15 = (0x38 + v3846)
   t16 = (v3960 & v3822)
   t17 = zext<?>(v3977)
   t18 = (v3978 << 0x24)
   t19 = (v3999 | v3962)
   t20 = (v2813 - v4006)
   t21 = (v4024 + v4032)
   t22 = (v4222 - v4006)
   t23 = (v4224 - v4207)
   t24 = (v4623 ^ v4619)
   t25 = (v4625 * v4619)
   t26 = (v4636 >> 0x3c)
   t27 = (v4645 >> 0x20)
   t28 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
   t29 = (v4654 ^ v4632)
   t30 = (v4670 ^ v4668)
   t31 = (v4672 * v4668)
   t32 = (v4683 >> 0x3c)
   t33 = (v4692 >> 0x20)
   t34 = (v4694 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
   t35 = (v4661 * v4619)
   t36 = (v4701 ^ v4679)
   t37 = (v4712 * v4668)
   t38 = (v4708 ^ v4719)
   t39 = concat(0x0, ((v4777 == 1) ? 0x1 : 0x0))
   t40 = (v4787 ^ v4785)
   t41 = (v4789 * v4785)
   t42 = (v4800 >> 0x3c)
   t43 = (v4809 >> 0x20)
   t44 = (v4811 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
   t45 = (v4818 ^ v4796)
   t46 = (v4825 * v4785)
   t47 = (v4832 ^ v4719)
   t48 = concat(0x0, ((v4858 == 1) ? 0x1 : 0x0))
   t49 = (v4877 ^ v4875)
   t50 = (v4879 * v4875)
   t51 = (v4890 >> 0x3c)
   t52 = (v4899 >> 0x20)
   t53 = (v4901 >> (zext<64>(extract<7:0>(v4892)) & 0x3f))
   t54 = (v4908 ^ v4886)
   t55 = (v4915 * v4875)
   t56 = zext<?>(v4926)
   t57 = concat(extract<63:8>(v4927), (((v4777 == 1) ? 0x1 : 0x0) & ((v4858 == 1) ? 0x1 : 0x0)))
   t58 = concat(extract<63:8>(v4927), 0x0)
   t59 = (v4922 ^ v4719)
   t60 = concat(0x0, ((v4965 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4969)
   t62 = (v4981 ^ v4979)
   t63 = (v4983 * v4979)
   t64 = (v4994 >> 0x3c)
   t65 = (v5003 >> 0x20)
   t66 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
   t67 = (v5012 ^ v4990)
   t68 = (v5019 * v4979)
   t69 = (v5026 ^ v4719)
   t70 = (v4738 + v5030)
   t71 = (v5069 + v5061)
   t72 = (v5161 ^ v5157)
   t73 = (v5163 * v5157)
   t74 = (v5174 >> 0x3c)
   t75 = (v5183 >> 0x20)
   t76 = (v5185 >> (zext<64>(extract<7:0>(v5176)) & 0x3f))
   t77 = (v5192 ^ v5170)
   t78 = (v5219 ^ v5217)
   t79 = (v5221 * v5217)
   t80 = (v5232 >> 0x3c)
   t81 = (v5241 >> 0x20)
   t82 = (v5243 >> (zext<64>(extract<7:0>(v5234)) & 0x3f))
   t83 = (v5199 * v5157)
   t84 = (v5250 ^ v5228)
   t85 = (v5261 * v5217)
   t86 = (v5257 ^ v5268)
   t87 = concat(0x0, ((v5334 == 1) ? 0x1 : 0x0))
   t88 = (v5353 ^ v5349)
   t89 = (v5355 * v5349)
   t90 = (v5366 >> 0x3c)
   t91 = (v5375 >> 0x20)
   t92 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
   t93 = (v5384 ^ v5362)
   t94 = (v5391 * v5349)
   t95 = (v5398 ^ v5268)
   t96 = concat(extract<63:8>(v5402), ((v5417 == 1) ? 0x1 : 0x0))
   t97 = (v5427 ^ v5425)
   t98 = (v5431 * v5425)
   t99 = (v5442 >> 0x3c)
  t100 = (v5451 >> 0x20)
  t101 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
  t102 = (v5460 ^ v5438)
  t103 = (v5467 * v5425)
  t104 = zext<?>(v5478)
  t105 = concat(extract<63:8>(v5479), (((v5334 == 1) ? 0x1 : 0x0) & ((v5417 == 1) ? 0x1 : 0x0)))
  t106 = concat(extract<63:8>(v5479), 0x0)
  t107 = (v5474 ^ v5268)
  t108 = concat(0x0, ((v5517 == 1) ? 0x1 : 0x0))
  t109 = (v5523 ^ v5521)
  t110 = (v5525 * v5521)
  t111 = (v5536 >> 0x3c)
  t112 = (v5545 >> 0x20)
  t113 = (v5547 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
  t114 = (v5561 + v4006)
  t115 = (v5554 ^ v5532)
  t116 = (v5586 * v5521)
  t117 = (v5593 ^ v5268)
  t118 = (v4738 + v5597)
  t119 = (v5647 + v5639)
  t120 = (v6120 * v6122)
  t121 = (v6130 * v6122)
  t122 = (v6124 + v6143)
  t123 = (v6137 - v6143)
  t124 = zext<?>(v6293)
  t125 = concat(extract<63:8>(v6294), (((v4965 == 1) ? 0x1 : 0x0) & ((v4777 == 1) ? 0x1 : 0x0)))
  t126 = concat(extract<63:8>(v6294), 0x0)
  t127 = zext<?>(v6312)
  t128 = concat(0x0, (((v5517 == 1) ? 0x1 : 0x0) & ((v5417 == 1) ? 0x1 : 0x0)))
  t129 = (v7336 + v5597)
  t130 = (v7727 - v7729)
  t131 = (v7749 + v7747)
  t132 = zext<?>(v8200)
  t133 = zext<?>(v8381)
  t134 = zext<?>(v8442)
  t135 = zext<?>(v8503)
  t136 = zext<?>(v8534)
  t137 = zext<?>(v8655)
  t138 = (v8912 - v8908)
  t139 = (v9185 & v9183)
  t140 = (0x10 + v8908)
  t141 = (v9194 & v9183)
  t142 = (v8908 >> 0x2a)
  t143 = zext<?>(v9218)
  t144 = (v9219 << 0x2a)
  t145 = (v9227 | v9196)
  t146 = (v9286 - v9241)
  t147 = (v10460 ^ v10456)
  t148 = (v10462 * v10456)
  t149 = (v10473 >> 0x3c)
  t150 = (v10482 >> 0x20)
  t151 = (v10484 >> (zext<64>(extract<7:0>(v10475)) & 0x3f))
  t152 = (v10491 ^ v10469)
  t153 = (v10506 * v10456)
  t154 = (v10519 ^ v10517)
  t155 = (v10521 * v10517)
  t156 = (v10532 >> 0x3c)
  t157 = (v10541 >> 0x20)
  t158 = (v10543 >> (zext<64>(extract<7:0>(v10534)) & 0x3f))
  t159 = (v10550 ^ v10528)
  t160 = (v10557 * v10517)
  t161 = (v10564 ^ v10513)
  t162 = (v10575 ^ v10568)
  t163 = (v10586 ^ v10584)
  t164 = (v10588 * v10584)
  t165 = (v10599 >> 0x3c)
  t166 = (v10608 >> 0x20)
  t167 = (v10610 >> (zext<64>(extract<7:0>(v10601)) & 0x3f))
  t168 = (v10617 ^ v10595)
  t169 = (v10624 * v10584)
  t170 = (v10631 ^ v10513)
  t171 = (v10644 ^ v10642)
  t172 = (v10646 * v10642)
  t173 = (v10657 >> 0x3c)
  t174 = (v10666 >> 0x20)
  t175 = (v10668 >> (zext<64>(extract<7:0>(v10659)) & 0x3f))
  t176 = (v10682 ^ v10635)
  t177 = (v10684 | v10577)
  t178 = (v10675 ^ v10653)
  t179 = (v10698 * v10642)
  t180 = (v10705 ^ v10513)
  t181 = (v10716 ^ v10709)
  t182 = (v10718 | v10691)
  t183 = concat(0x0, ((v10791 == 1) ? 0x1 : 0x0))
  t184 = (v10458 ^ v10795)
  t185 = (v10797 * v10795)
  t186 = (v10808 >> 0x3c)
  t187 = (v10817 >> 0x20)
  t188 = (v10819 >> (zext<64>(extract<7:0>(v10810)) & 0x3f))
  t189 = (v10826 ^ v10804)
  t190 = (v10833 * v10795)
  t191 = (v10840 ^ v10513)
  t192 = (v10862 - v10498)
  t193 = (v10884 ^ v10880)
  t194 = (v10886 * v10880)
  t195 = (v10897 >> 0x3c)
  t196 = (v10906 >> 0x20)
  t197 = (v10908 >> (zext<64>(extract<7:0>(v10899)) & 0x3f))
  t198 = (v10922 + v10872)
  t199 = (v10915 ^ v10893)
  t200 = (v10932 * v10880)
  t201 = (v10945 ^ v10943)
  t202 = (v10947 * v10943)
  t203 = (v10958 >> 0x3c)
  t204 = (v10967 >> 0x20)
  t205 = (v10969 >> (zext<64>(extract<7:0>(v10960)) & 0x3f))
  t206 = (v10976 ^ v10954)
  t207 = (v10983 * v10943)
  t208 = (v10939 ^ v10990)
  t209 = (v11090 ^ v11088)
  t210 = (v11092 * v11088)
  t211 = (v11103 >> 0x3c)
  t212 = (v11112 >> 0x20)
  t213 = (v11114 >> (zext<64>(extract<7:0>(v11105)) & 0x3f))
  t214 = (v11121 ^ v11099)
  t215 = (v11145 * v11088)
  t216 = (v11152 ^ v10990)
  t217 = concat(extract<63:8>(v11132), ((v11171 == 1) ? 0x1 : 0x0))
  t218 = (v11181 ^ v11179)
  t219 = (v11183 * v11179)
  t220 = (v11194 >> 0x3c)
  t221 = (v11203 >> 0x20)
  t222 = (v11205 >> (zext<64>(extract<7:0>(v11196)) & 0x3f))
  t223 = (v11212 ^ v11190)
  t224 = (v11219 * v11179)
  t225 = (v11226 ^ v10990)
  t226 = concat(extract<63:8>(v10954), ((v11245 == 1) ? 0x1 : 0x0))
  t227 = (v10882 ^ v11259)
  t228 = (v11261 * v11259)
  t229 = (v11272 >> 0x3c)
  t230 = (v11281 >> 0x20)
  t231 = (v11283 >> (zext<64>(extract<7:0>(v11274)) & 0x3f))
  t232 = (v11290 ^ v11268)
  t233 = (v11297 * v11259)
  t234 = (v11304 ^ v10990)
  t235 = (v11326 - v10498)
  t236 = (v11360 + v11352)
  t237 = zext<?>(v11370)
  t238 = concat(extract<63:8>(v11371), (((v11171 == 1) ? 0x1 : 0x0) & ((v11082 == 1) ? 0x1 : 0x0)))
  t239 = concat(extract<63:8>(v11371), ((((v11171 == 1) ? 0x1 : 0x0) & ((v11082 == 1) ? 0x1 : 0x0)) & ((v11245 == 1) ? 0x1 : 0x0)))
  t240 = zext<?>(v11388)
  t241 = (v11800 - v11792)
  t242 = (v11802 + v11810)
  t243 = (v11840 - v11836)
  t244 = (v11848 + v11810)
  t245 = (v11812 - v11836)
  t246 = (v11836 + v11792)
  t247 = (v11900 + v11892)
  t248 = (v12137 - v12074)
  t249 = (v12323 - v12147)
  t250 = (v12139 - v12147)
  t251 = (v12147 + v12074)
  t252 = concat(extract<63:8>(v12353), 0x0)
  t253 = concat(0x21048bae71364f, ((v11245 == 1) ? 0x1 : 0x0))
  t254 = concat(0x21048bae71364f, (((v11245 == 1) ? 0x1 : 0x0) & ((v11082 == 1) ? 0x1 : 0x0)))
  t255 = concat(0x21048bae71364f, ((((v11245 == 1) ? 0x1 : 0x0) & ((v11082 == 1) ? 0x1 : 0x0)) & ((v11171 == 1) ? 0x1 : 0x0)))
  t256 = zext<?>(v12864)
  t257 = zext<?>(v12867)
  t258 = (v13215 + v11308)
  t259 = (v13185 + v10844)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2050)
  t268 = extract<55:48>(v2050)
  t269 = extract<47:40>(v2050)
  t270 = extract<39:32>(v2050)
  t271 = extract<31:24>(v2050)
  t272 = extract<23:16>(v2050)
  t273 = extract<15:8>(v2050)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2048)
  t282 = extract<55:48>(v2048)
  t283 = extract<47:40>(v2048)
  t284 = extract<39:32>(v2048)
  t285 = extract<31:24>(v2048)
  t286 = extract<23:16>(v2048)
  t287 = extract<15:8>(v2048)
  t288 = extract<63:56>(v2049)
  t289 = extract<55:48>(v2049)
  t290 = extract<47:40>(v2049)
  t291 = extract<39:32>(v2049)
  t292 = extract<31:24>(v2049)
  t293 = extract<23:16>(v2049)
  t294 = extract<15:8>(v2049)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2054)
  t303 = extract<55:48>(v2054)
  t304 = extract<47:40>(v2054)
  t305 = extract<39:32>(v2054)
  t306 = extract<31:24>(v2054)
  t307 = extract<23:16>(v2054)
  t308 = extract<15:8>(v2054)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2247)
  t317 = extract<55:48>(v2247)
  t318 = extract<47:40>(v2247)
  t319 = extract<39:32>(v2247)
  t320 = extract<31:24>(v2247)
  t321 = extract<23:16>(v2247)
  t322 = extract<15:8>(v2247)
  t323 = extract<63:56>(v2058)
  t324 = extract<55:48>(v2058)
  t325 = extract<47:40>(v2058)
  t326 = extract<39:32>(v2058)
  t327 = extract<31:24>(v2058)
  t328 = extract<23:16>(v2058)
  t329 = extract<15:8>(v2058)
  t330 = extract<63:56>(v2053)
  t331 = extract<55:48>(v2053)
  t332 = extract<47:40>(v2053)
  t333 = extract<39:32>(v2053)
  t334 = extract<31:24>(v2053)
  t335 = extract<23:16>(v2053)
  t336 = extract<15:8>(v2053)
  t337 = extract<63:56>(v2057)
  t338 = extract<55:48>(v2057)
  t339 = extract<47:40>(v2057)
  t340 = extract<39:32>(v2057)
  t341 = extract<31:24>(v2057)
  t342 = extract<23:16>(v2057)
  t343 = extract<15:8>(v2057)
  t344 = extract<63:56>(v3037)
  t345 = extract<55:48>(v3037)
  t346 = extract<47:40>(v3037)
  t347 = extract<39:32>(v3037)
  t348 = extract<31:24>(v3037)
  t349 = extract<23:16>(v3037)
  t350 = extract<15:8>(v3037)
  t351 = extract<63:56>(v3063)
  t352 = extract<55:48>(v3063)
  t353 = extract<47:40>(v3063)
  t354 = extract<39:32>(v3063)
  t355 = extract<31:24>(v3063)
  t356 = extract<23:16>(v3063)
  t357 = extract<15:8>(v3063)
  t358 = extract<63:56>(v3076)
  t359 = extract<55:48>(v3076)
  t360 = extract<47:40>(v3076)
  t361 = extract<39:32>(v3076)
  t362 = extract<31:24>(v3076)
  t363 = extract<23:16>(v3076)
  t364 = extract<15:8>(v3076)
  t365 = extract<63:56>(v3089)
  t366 = extract<55:48>(v3089)
  t367 = extract<47:40>(v3089)
  t368 = extract<39:32>(v3089)
  t369 = extract<31:24>(v3089)
  t370 = extract<23:16>(v3089)
  t371 = extract<15:8>(v3089)
  t372 = extract<63:56>(v3115)
  t373 = extract<55:48>(v3115)
  t374 = extract<47:40>(v3115)
  t375 = extract<39:32>(v3115)
  t376 = extract<31:24>(v3115)
  t377 = extract<23:16>(v3115)
  t378 = extract<15:8>(v3115)
  t379 = extract<63:56>(v3128)
  t380 = extract<55:48>(v3128)
  t381 = extract<47:40>(v3128)
  t382 = extract<39:32>(v3128)
  t383 = extract<31:24>(v3128)
  t384 = extract<23:16>(v3128)
  t385 = extract<15:8>(v3128)
  t386 = extract<63:56>(v3180)
  t387 = extract<55:48>(v3180)
  t388 = extract<47:40>(v3180)
  t389 = extract<39:32>(v3180)
  t390 = extract<31:24>(v3180)
  t391 = extract<23:16>(v3180)
  t392 = extract<15:8>(v3180)
  t393 = extract<63:56>(v3551)
  t394 = extract<55:48>(v3551)
  t395 = extract<47:40>(v3551)
  t396 = extract<39:32>(v3551)
  t397 = extract<31:24>(v3551)
  t398 = extract<23:16>(v3551)
  t399 = extract<15:8>(v3551)
  t400 = (v3837 - v3828)
  t401 = extract<31:0>(v3848)
  t402 = (v3863 + zext<?>(v3857))
  t403 = (v3962 - v3828)
  t404 = (extract<31:0>(v3848) + zext<?>(v3971))
  t405 = extract<63:56>(v4207)
  t406 = extract<55:48>(v4207)
  t407 = extract<47:40>(v4207)
  t408 = extract<39:32>(v4207)
  t409 = extract<31:24>(v4207)
  t410 = extract<23:16>(v4207)
  t411 = extract<15:8>(v4207)
  t412 = (v4762 - v4769)
  t413 = ((v4777 == 1) ? 0x1 : 0x0)
  t414 = (v4836 - v4843)
  t415 = extract<31:0>(v4779)
  t416 = (v4943 - v4950)
  t417 = extract<31:0>(v4967)
  t418 = ((v4965 == 1) ? 0x1 : 0x0)
  t419 = extract<63:56>(v5030)
  t420 = extract<55:48>(v5030)
  t421 = extract<47:40>(v5030)
  t422 = extract<39:32>(v5030)
  t423 = extract<31:24>(v5030)
  t424 = extract<23:16>(v5030)
  t425 = extract<15:8>(v5030)
  t426 = (v5312 - v5319)
  t427 = (v5402 - v5409)
  t428 = ((v5417 == 1) ? 0x1 : 0x0)
  t429 = extract<31:0>(v5336)
  t430 = (v5495 - v5502)
  t431 = extract<63:56>(v5597)
  t432 = extract<55:48>(v5597)
  t433 = extract<47:40>(v5597)
  t434 = extract<39:32>(v5597)
  t435 = extract<31:24>(v5597)
  t436 = extract<23:16>(v5597)
  t437 = extract<15:8>(v5597)
  t438 = extract<63:56>(v6167)
  t439 = extract<55:48>(v6167)
  t440 = extract<47:40>(v6167)
  t441 = extract<39:32>(v6167)
  t442 = extract<31:24>(v6167)
  t443 = extract<23:16>(v6167)
  t444 = extract<15:8>(v6167)
  t445 = extract<31:0>(v6305)
  t446 = extract<63:56>(v5968)
  t447 = extract<55:48>(v5968)
  t448 = extract<47:40>(v5968)
  t449 = extract<39:32>(v5968)
  t450 = extract<31:24>(v5968)
  t451 = extract<23:16>(v5968)
  t452 = extract<15:8>(v5968)
  t453 = extract<63:56>(v6708)
  t454 = extract<55:48>(v6708)
  t455 = extract<47:40>(v6708)
  t456 = extract<39:32>(v6708)
  t457 = extract<31:24>(v6708)
  t458 = extract<23:16>(v6708)
  t459 = extract<15:8>(v6708)
  t460 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v6711, v6712, v6713, v6714, v6715, v6716, v6717, v6718)
  t461 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t462 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t463 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v2305, v2306, v2307, v2308, v2309, v2310, v2311, v2312)
  t464 = concat(v6659, v6660, v6661, v6662, v6663, v6664, v6665, v6666, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t465 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t466 = extract<63:56>(v7960)
  t467 = extract<55:48>(v7960)
  t468 = extract<47:40>(v7960)
  t469 = extract<39:32>(v7960)
  t470 = extract<31:24>(v7960)
  t471 = extract<23:16>(v7960)
  t472 = extract<15:8>(v7960)
  t473 = extract<63:56>(v9052)
  t474 = extract<55:48>(v9052)
  t475 = extract<47:40>(v9052)
  t476 = extract<39:32>(v9052)
  t477 = extract<31:24>(v9052)
  t478 = extract<23:16>(v9052)
  t479 = extract<15:8>(v9052)
  t480 = extract<63:56>(v9078)
  t481 = extract<55:48>(v9078)
  t482 = extract<47:40>(v9078)
  t483 = extract<39:32>(v9078)
  t484 = extract<31:24>(v9078)
  t485 = extract<23:16>(v9078)
  t486 = extract<15:8>(v9078)
  t487 = extract<63:56>(v9091)
  t488 = extract<55:48>(v9091)
  t489 = extract<47:40>(v9091)
  t490 = extract<39:32>(v9091)
  t491 = extract<31:24>(v9091)
  t492 = extract<23:16>(v9091)
  t493 = extract<15:8>(v9091)
  t494 = extract<63:56>(v9104)
  t495 = extract<55:48>(v9104)
  t496 = extract<47:40>(v9104)
  t497 = extract<39:32>(v9104)
  t498 = extract<31:24>(v9104)
  t499 = extract<23:16>(v9104)
  t500 = extract<15:8>(v9104)
  t501 = (v9196 - v9187)
  t502 = (extract<31:0>(v9203) + zext<?>(v9212))
  t503 = extract<63:56>(v9234)
  t504 = extract<55:48>(v9234)
  t505 = extract<47:40>(v9234)
  t506 = extract<39:32>(v9234)
  t507 = extract<31:24>(v9234)
  t508 = extract<23:16>(v9234)
  t509 = extract<15:8>(v9234)
  t510 = extract<63:56>(v9296)
  t511 = extract<55:48>(v9296)
  t512 = extract<47:40>(v9296)
  t513 = extract<39:32>(v9296)
  t514 = extract<31:24>(v9296)
  t515 = extract<23:16>(v9296)
  t516 = extract<15:8>(v9296)
  t517 = extract<63:56>(v10844)
  t518 = extract<55:48>(v10844)
  t519 = extract<47:40>(v10844)
  t520 = extract<39:32>(v10844)
  t521 = extract<31:24>(v10844)
  t522 = extract<23:16>(v10844)
  t523 = extract<15:8>(v10844)
  t524 = (v11067 - v11074)
  t525 = ((v11082 == 1) ? 0x1 : 0x0)
  t526 = (v11156 - v11163)
  t527 = ((v11171 == 1) ? 0x1 : 0x0)
  t528 = (v11230 - v11237)
  t529 = ((v11245 == 1) ? 0x1 : 0x0)
  t530 = extract<63:56>(v11308)
  t531 = extract<55:48>(v11308)
  t532 = extract<47:40>(v11308)
  t533 = extract<39:32>(v11308)
  t534 = extract<31:24>(v11308)
  t535 = extract<23:16>(v11308)
  t536 = extract<15:8>(v11308)
  t537 = extract<31:0>(v11173)
  t538 = ((((v11171 == 1) ? 0x1 : 0x0) & ((v11082 == 1) ? 0x1 : 0x0)) & ((v11245 == 1) ? 0x1 : 0x0))
  t539 = zext<?>(v11387)
  t540 = extract<63:56>(v11775)
  t541 = extract<55:48>(v11775)
  t542 = extract<47:40>(v11775)
  t543 = extract<39:32>(v11775)
  t544 = extract<31:24>(v11775)
  t545 = extract<23:16>(v11775)
  t546 = extract<15:8>(v11775)
  t547 = extract<63:56>(v11914)
  t548 = extract<55:48>(v11914)
  t549 = extract<47:40>(v11914)
  t550 = extract<39:32>(v11914)
  t551 = extract<31:24>(v11914)
  t552 = extract<23:16>(v11914)
  t553 = extract<15:8>(v11914)
  t554 = extract<63:56>(v12373)
  t555 = extract<55:48>(v12373)
  t556 = extract<47:40>(v12373)
  t557 = extract<39:32>(v12373)
  t558 = extract<31:24>(v12373)
  t559 = extract<23:16>(v12373)
  t560 = extract<15:8>(v12373)
  t561 = ((((v11245 == 1) ? 0x1 : 0x0) & ((v11082 == 1) ? 0x1 : 0x0)) & ((v11171 == 1) ? 0x1 : 0x0))
  t562 = zext<?>(v12863)
  t563 = (v12864 | 0x49322b3)
  t564 = extract<63:56>(v13284)
  t565 = extract<55:48>(v13284)
  t566 = extract<47:40>(v13284)
  t567 = extract<39:32>(v13284)
  t568 = extract<31:24>(v13284)
  t569 = extract<23:16>(v13284)
  t570 = extract<15:8>(v13284)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c0f4de: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807f1f5e: mov rbp, rsp
    rbp = v2791;

    // 0x1807f1f68: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1807f1f70: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2752;

    // 0x1807f1f8f: mov rdx, rcx
    rdx = v2828;

    // 0x1807f1fcf: mov r9, rdi
    r9 = v2903;

    // 0x1807f2012: add rsi, r8
    rsi = v2989;

    // 0x1807f202f: mov r15, qword ptr [r12]
    r15 = v2710;

    // 0x1807f203a: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x1807f2043: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1807f204f: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x1807f2058: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x1807f2067: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x1807f2085: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x1807f2094: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x1807f20be: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1807f20cd: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1807f212c: mov r8, rcx
    r8 = v2828;

    // 0x1807f2146: add rsi, r9
    rsi = v3280;

    // 0x1807f2166: mov r8, rcx
    r8 = v2828;

    // 0x1807f2180: add rsi, r9
    rsi = v3333;

    // 0x1807f21a2: mov r8, rcx
    r8 = v2828;

    // 0x1807f21bc: add rsi, r9
    rsi = v3397;

    // 0x1807f21e1: mov r8, rcx
    r8 = v2828;

    // 0x1807f21fb: add rsi, r9
    rsi = v3461;

    // 0x1807f2220: mov r8, rcx
    r8 = v2828;

    // 0x1807f223a: add rsi, r9
    rsi = v3525;

    // 0x1807f2247: mov r9, rbx
    r9 = v3115;

    // 0x1807f224a: imul r9, r8
    r9 = t1;

    // 0x1807f2258: add r9, qword ptr [r8 + rsi]
    r9 = v3545;

    // 0x1807f2270: mov r8, rcx
    r8 = v2828;

    // 0x1807f228a: add rsi, r9
    rsi = v3603;

    // 0x1807f22a5: add r11, qword ptr [r8 + rsi]
    r11 = v3621;

    // 0x1807f22d0: mov r11, qword ptr [rbp - 0x28]
    r11 = v2903;

    // 0x1807f22e3: add r9, rsi
    r9 = v3648;

    // 0x1807f2311: add rsi, r8
    rsi = v3751;

    // 0x1807f2351: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3037;

    // 0x1807f2355: mov rcx, rsi
    rcx = v3824;

    // 0x1807f2358: and rcx, r9
    rcx = t2;

    // 0x1807f235b: lea rdx, [rsi + 0x10]
    rdx = t3;

    // 0x1807f235f: and rdx, r9
    rdx = t4;

    // 0x1807f2362: mov r15, rsi
    r15 = v3824;

    // 0x1807f2365: mov r10, rsi
    r10 = v3824;

    // 0x1807f2368: shr r15, 0x24
    r15 = t5;

    // 0x1807f236f: mov esi, r15d
    rsi = t6;

    // 0x1807f2372: adc esi, 0
    rsi = t7;

    // 0x1807f2375: shl rsi, 0x24
    rsi = t8;

    // 0x1807f2379: or rsi, rdx
    rsi = t9;

    // 0x1807f2396: mov rdx, rax
    rdx = v2813;

    // 0x1807f2399: sub rdx, rsi
    rdx = t10;

    // 0x1807f239c: add r8, rdx
    r8 = t11;

    // 0x1807f239f: imul r8, r14
    r8 = v3918;

    // 0x1807f23aa: sub rdx, rsi
    rdx = t12;

    // 0x1807f23ad: add rsi, r8
    rsi = t13;

    // 0x1807f23b0: sub rdx, r8
    rdx = t14;

    // 0x1807f23b7: lea r8, [r10 + 0x38]
    r8 = t15;

    // 0x1807f23bb: and r8, r9
    r8 = t16;

    // 0x1807f23c1: adc r15d, 0
    r15 = t17;

    // 0x1807f23d0: shl r15, 0x24
    r15 = t18;

    // 0x1807f23d4: or r15, r8
    r15 = t19;

    // 0x1807f23f1: sub rax, r15
    rax = t20;

    // 0x1807f23fe: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3167;

    // 0x1807f2405: mov r8, r9
    r8 = v4042;

    // 0x1807f2408: xor r8, rdi
    r8 = v4040;

    // 0x1807f240f: mov rcx, r8
    rcx = v4053;

    // 0x1807f2416: mov rdx, r8
    rdx = v4053;

    // 0x1807f2420: add rsi, rax
    rsi = t21;

    // 0x1807f2434: mov rax, r9
    rax = v4042;

    // 0x1807f2437: mov rbx, r9
    rbx = v4042;

    // 0x1807f243a: xor rax, rdi
    rax = v4101;

    // 0x1807f2441: mov rcx, rax
    rcx = v4114;

    // 0x1807f2448: mov r8, rax
    r8 = v4114;

    // 0x1807f2455: mov r10, r8
    r10 = v4143;

    // 0x1807f2462: xor r9, r8
    r9 = v4152;

    // 0x1807f2469: mov rcx, r9
    rcx = v4161;

    // 0x1807f2470: mov rax, r9
    rax = v4161;

    // 0x1807f2477: shr rax, cl
    rax = v4176;

    // 0x1807f2485: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2935;

    // 0x1807f2489: imul rsi, rdi
    rsi = v4082;

    // 0x1807f2498: sub rcx, r15
    rcx = t22;

    // 0x1807f249b: sub rcx, rsi
    rcx = t23;

    // 0x1807f24a6: mov rcx, r14
    rcx = v3986;

    // 0x1807f24bb: mov r8, rcx
    r8 = v4257;

    // 0x1807f24e8: add r8, r9
    r8 = v4304;

    // 0x1807f24eb: mov rsi, r13
    rsi = v2815;

    // 0x1807f2501: imul r8, rcx
    r8 = v4306;

    // 0x1807f2526: mov r14, rcx
    r14 = v4400;

    // 0x1807f2547: mov rsi, rbx
    rsi = v4105;

    // 0x1807f254a: mov r10, rbx
    r10 = v4105;

    // 0x1807f254d: xor r10, rax
    r10 = v4430;

    // 0x1807f2554: mov rcx, r10
    rcx = v4443;

    // 0x1807f255b: mov rbx, r10
    rbx = v4443;

    // 0x1807f2562: shr rbx, cl
    rbx = v4458;

    // 0x1807f2590: mov r10, rsi
    r10 = v4432;

    // 0x1807f2593: xor r10, r8
    r10 = v4512;

    // 0x1807f259a: mov rcx, r10
    rcx = v4523;

    // 0x1807f25a1: mov rbx, r10
    rbx = v4523;

    // 0x1807f25b5: mov rdx, rdi
    rdx = v4205;

    // 0x1807f25d8: mov rbx, rcx
    rbx = v4599;

    // 0x1807f25ec: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3180;

    // 0x1807f25f3: mov rax, rsi
    rax = v4621;

    // 0x1807f25f6: xor rax, rdi
    rax = t24;

    // 0x1807f25f9: imul rax, rdi
    rax = t25;

    // 0x1807f25fd: mov rcx, rax
    rcx = v4632;

    // 0x1807f2600: shr rcx, 0x3c
    rcx = t26;

    // 0x1807f2604: mov rdx, rax
    rdx = v4632;

    // 0x1807f2607: shr rdx, 0x20
    rdx = t27;

    // 0x1807f260b: shr rdx, cl
    rdx = t28;

    // 0x1807f260e: xor rdx, rax
    rdx = t29;

    // 0x1807f261b: mov r10, rsi
    r10 = v4621;

    // 0x1807f261e: xor r10, r8
    r10 = t30;

    // 0x1807f2621: imul r10, r8
    r10 = t31;

    // 0x1807f2625: mov rcx, r10
    rcx = v4679;

    // 0x1807f2628: shr rcx, 0x3c
    rcx = t32;

    // 0x1807f262c: mov rax, r10
    rax = v4679;

    // 0x1807f262f: shr rax, 0x20
    rax = t33;

    // 0x1807f2633: shr rax, cl
    rax = t34;

    // 0x1807f2636: imul rdx, rdi
    rdx = t35;

    // 0x1807f263a: xor rax, r10
    rax = t36;

    // 0x1807f263d: imul rax, r8
    rax = t37;

    // 0x1807f2649: sub r9, r14
    r9 = v4382;

    // 0x1807f265e: mov r11, rcx
    r11 = v4756;

    // 0x1807f2661: xor rdx, rax
    rdx = t38;

    // 0x1807f2671: sete bl
    rbx = t39;

    // 0x1807f2681: mov rdi, rsi
    rdi = v4621;

    // 0x1807f2684: xor rdi, rdx
    rdi = t40;

    // 0x1807f2687: imul rdi, rdx
    rdi = t41;

    // 0x1807f268b: mov rcx, rdi
    rcx = v4796;

    // 0x1807f268e: shr rcx, 0x3c
    rcx = t42;

    // 0x1807f2692: mov r8, rdi
    r8 = v4796;

    // 0x1807f2695: shr r8, 0x20
    r8 = t43;

    // 0x1807f2699: shr r8, cl
    r8 = t44;

    // 0x1807f269c: xor r8, rdi
    r8 = t45;

    // 0x1807f269f: imul r8, rdx
    r8 = t46;

    // 0x1807f26a3: xor r8, rax
    r8 = t47;

    // 0x1807f26b5: sete dl
    rdx = t48;

    // 0x1807f26b8: mov r10, rdx
    r10 = v4860;

    // 0x1807f26c9: mov rdi, rsi
    rdi = v4621;

    // 0x1807f26cc: xor rdi, rdx
    rdi = t49;

    // 0x1807f26cf: imul rdi, rdx
    rdi = t50;

    // 0x1807f26d3: mov rcx, rdi
    rcx = v4886;

    // 0x1807f26d6: shr rcx, 0x3c
    rcx = t51;

    // 0x1807f26da: mov r8, rdi
    r8 = v4886;

    // 0x1807f26dd: shr r8, 0x20
    r8 = t52;

    // 0x1807f26e1: shr r8, cl
    r8 = t53;

    // 0x1807f26e4: xor r8, rdi
    r8 = t54;

    // 0x1807f26e7: imul r8, rdx
    r8 = t55;

    // 0x1807f26eb: mov edx, ebx
    rdx = t56;

    // 0x1807f26ed: and dl, r10b
    rdx = t57;

    // 0x1807f26f0: and dl, byte ptr [rbp - 0x28]
    rdx = t58;

    // 0x1807f26f3: xor r8, rax
    r8 = t59;

    // 0x1807f2705: sete dil
    rdi = t60;

    // 0x1807f2709: mov ebx, edi
    rbx = t61;

    // 0x1807f271b: mov r8, rsi
    r8 = v4621;

    // 0x1807f271e: xor r8, rdi
    r8 = t62;

    // 0x1807f2721: imul r8, rdi
    r8 = t63;

    // 0x1807f2725: mov rcx, r8
    rcx = v4990;

    // 0x1807f2728: shr rcx, 0x3c
    rcx = t64;

    // 0x1807f272c: mov rsi, r8
    rsi = v4990;

    // 0x1807f272f: shr rsi, 0x20
    rsi = t65;

    // 0x1807f2733: shr rsi, cl
    rsi = t66;

    // 0x1807f2736: xor rsi, r8
    rsi = t67;

    // 0x1807f2739: imul rsi, rdi
    rsi = t68;

    // 0x1807f273d: xor rsi, rax
    rsi = t69;

    // 0x1807f2747: lea rax, [r9 + rsi]
    rax = t70;

    // 0x1807f2752: sub rax, r11
    rax = v5048;

    // 0x1807f275f: add r14, rax
    r14 = t71;

    // 0x1807f2791: mov rax, r9
    rax = v4738;

    // 0x1807f2794: sub rax, rcx
    rax = v5137;

    // 0x1807f27ae: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3128;

    // 0x1807f27b2: mov rax, rbx
    rax = v5159;

    // 0x1807f27b5: xor rax, r8
    rax = t72;

    // 0x1807f27b8: imul rax, r8
    rax = t73;

    // 0x1807f27bc: mov rcx, rax
    rcx = v5170;

    // 0x1807f27bf: shr rcx, 0x3c
    rcx = t74;

    // 0x1807f27c3: mov rdx, rax
    rdx = v5170;

    // 0x1807f27c6: shr rdx, 0x20
    rdx = t75;

    // 0x1807f27ca: shr rdx, cl
    rdx = t76;

    // 0x1807f27cd: xor rdx, rax
    rdx = t77;

    // 0x1807f27e1: mov rax, rbx
    rax = v5159;

    // 0x1807f27e4: xor rax, r12
    rax = t78;

    // 0x1807f27e7: imul rax, r12
    rax = t79;

    // 0x1807f27eb: mov rcx, rax
    rcx = v5228;

    // 0x1807f27ee: shr rcx, 0x3c
    rcx = t80;

    // 0x1807f27f2: mov rsi, rax
    rsi = v5228;

    // 0x1807f27f5: shr rsi, 0x20
    rsi = t81;

    // 0x1807f27f9: shr rsi, cl
    rsi = t82;

    // 0x1807f27fc: imul rdx, r8
    rdx = t83;

    // 0x1807f2800: xor rsi, rax
    rsi = t84;

    // 0x1807f2803: imul rsi, r12
    rsi = t85;

    // 0x1807f2826: xor rdx, rsi
    rdx = t86;

    // 0x1807f2839: sete r10b
    r10 = t87;

    // 0x1807f284b: mov r12, rbx
    r12 = v5159;

    // 0x1807f284e: mov rdx, rbx
    rdx = v5159;

    // 0x1807f2851: xor rdx, rax
    rdx = t88;

    // 0x1807f2854: imul rdx, rax
    rdx = t89;

    // 0x1807f2858: mov rcx, rdx
    rcx = v5362;

    // 0x1807f285b: shr rcx, 0x3c
    rcx = t90;

    // 0x1807f285f: mov rbx, rdx
    rbx = v5362;

    // 0x1807f2862: shr rbx, 0x20
    rbx = t91;

    // 0x1807f2866: shr rbx, cl
    rbx = t92;

    // 0x1807f2869: xor rbx, rdx
    rbx = t93;

    // 0x1807f286c: imul rbx, rax
    rbx = t94;

    // 0x1807f2870: xor rbx, rsi
    rbx = t95;

    // 0x1807f2880: sete bl
    rbx = t96;

    // 0x1807f2890: mov rdx, r12
    rdx = v5351;

    // 0x1807f2893: mov rax, r12
    rax = v5351;

    // 0x1807f2896: xor rdx, r8
    rdx = t97;

    // 0x1807f2899: imul rdx, r8
    rdx = t98;

    // 0x1807f289d: mov rcx, rdx
    rcx = v5438;

    // 0x1807f28a0: shr rcx, 0x3c
    rcx = t99;

    // 0x1807f28a4: mov r12, rdx
    r12 = v5438;

    // 0x1807f28a7: shr r12, 0x20
    r12 = t100;

    // 0x1807f28ab: shr r12, cl
    r12 = t101;

    // 0x1807f28ae: xor r12, rdx
    r12 = t102;

    // 0x1807f28b1: imul r12, r8
    r12 = t103;

    // 0x1807f28b5: mov edx, r10d
    rdx = t104;

    // 0x1807f28b8: and dl, bl
    rdx = t105;

    // 0x1807f28ba: and dl, dil
    rdx = t106;

    // 0x1807f28bd: xor r12, rsi
    r12 = t107;

    // 0x1807f28cf: sete bl
    rbx = t108;

    // 0x1807f28dc: mov r12, rax
    r12 = v5429;

    // 0x1807f28df: xor r12, rdi
    r12 = t109;

    // 0x1807f28e2: imul r12, rdi
    r12 = t110;

    // 0x1807f28e6: mov rcx, r12
    rcx = v5532;

    // 0x1807f28e9: shr rcx, 0x3c
    rcx = t111;

    // 0x1807f28ed: mov rax, r12
    rax = v5532;

    // 0x1807f28f0: shr rax, 0x20
    rax = t112;

    // 0x1807f28f4: shr rax, cl
    rax = t113;

    // 0x1807f28f7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4207;

    // 0x1807f28fb: add rcx, r15
    rcx = t114;

    // 0x1807f28fe: mov r15, qword ptr [rbp - 0x40]
    r15 = v4240;

    // 0x1807f290a: xor rax, r12
    rax = t115;

    // 0x1807f290d: imul rax, rdi
    rax = t116;

    // 0x1807f2911: xor rax, rsi
    rax = t117;

    // 0x1807f2918: add r9, rax
    r9 = t118;

    // 0x1807f291b: sub r9, qword ptr [rbp - 0xf0]
    r9 = v5615;

    // 0x1807f2922: sub r9, r14
    r9 = v5623;

    // 0x1807f2925: sub r9, r11
    r9 = v5631;

    // 0x1807f2932: add rax, r9
    rax = t119;

    // 0x1807f2935: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4279;

    // 0x1807f2939: add rcx, qword ptr [rbp - 0xe0]
    rcx = v3024;

    // 0x1807f2944: add rcx, qword ptr [rbp - 0x58]
    rcx = v5667;

    // 0x1807f2948: add rcx, qword ptr [rbp - 0xf8]
    rcx = v5675;

    // 0x1807f294f: add rcx, r11
    rcx = v5683;

    // 0x1807f2952: mov rsi, rcx
    rsi = v5691;

    // 0x1807f296b: mov rdi, rdx
    rdi = v5713;

    // 0x1807f296e: add rcx, rax
    rcx = v5703;

    // 0x1807f298c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3479;

    // 0x1807f2993: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3037;

    // 0x1807f2997: sub rsi, rdx
    rsi = v5790;

    // 0x1807f299a: mov r8, qword ptr [rbp - 0x30]
    r8 = v3684;

    // 0x1807f299e: or r8, qword ptr [rbp - 0xd0]
    r8 = v5295;

    // 0x1807f29a5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5081;

    // 0x1807f29ac: mov rax, r9
    rax = v5809;

    // 0x1807f29af: mov r11, rdi
    r11 = v5724;

    // 0x1807f29b6: or rax, rdi
    rax = v5724;

    // 0x1807f29b9: or rax, r8
    rax = v5802;

    // 0x1807f29bf: or rdi, rax
    rdi = v5833;

    // 0x1807f29c2: mov rcx, rsi
    rcx = v5792;

    // 0x1807f29c9: mov r14, rdi
    r14 = v5842;

    // 0x1807f29cc: add rcx, rdx
    rcx = v5788;

    // 0x1807f29d6: mov r15, r13
    r15 = v2815;

    // 0x1807f29df: mov r10, qword ptr [rbp - 0x100]
    r10 = v3986;

    // 0x1807f29e6: mov rdx, r10
    rdx = v5895;

    // 0x1807f29ec: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3063;

    // 0x1807f29f0: sub rdi, rdx
    rdi = v5906;

    // 0x1807f29f3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4257;

    // 0x1807f29fa: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4331;

    // 0x1807f2a01: or rsi, qword ptr [rbp - 0xd8]
    rsi = v5925;

    // 0x1807f2a08: or r8, r11
    r8 = v5813;

    // 0x1807f2a0b: or r8, rsi
    r8 = v5927;

    // 0x1807f2a0e: or r8, r9
    r8 = v5941;

    // 0x1807f2a18: imul r13, rdi
    r13 = v5908;

    // 0x1807f2a1c: add r13, rdx
    r13 = v5964;

    // 0x1807f2a1f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3351;

    // 0x1807f2a23: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5573;

    // 0x1807f2a27: sub rdx, rdi
    rdx = v5976;

    // 0x1807f2a2a: mov r9, rsi
    r9 = v5927;

    // 0x1807f2a31: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3089;

    // 0x1807f2a38: sub rcx, rdi
    rcx = v5994;

    // 0x1807f2a3b: sub rcx, rdx
    rcx = v5996;

    // 0x1807f2a3e: add rdx, rdi
    rdx = v5978;

    // 0x1807f2a45: add rcx, rdx
    rcx = v6012;

    // 0x1807f2a59: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3102;

    // 0x1807f2a75: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3627;

    // 0x1807f2a7c: imul rsi, r9
    rsi = v6064;

    // 0x1807f2a91: add rdx, rcx
    rdx = v6081;

    // 0x1807f2aa2: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3115;

    // 0x1807f2aa9: imul rcx, rdi
    rcx = t120;

    // 0x1807f2aba: imul rdx, rdi
    rdx = t121;

    // 0x1807f2abe: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3551;

    // 0x1807f2ac5: imul rsi, r9
    rsi = v6141;

    // 0x1807f2ac9: add rcx, rsi
    rcx = t122;

    // 0x1807f2acc: sub rdx, rsi
    rdx = t123;

    // 0x1807f2ad3: add rdx, rcx
    rdx = v6147;

    // 0x1807f2ada: mov rax, qword ptr [rbp - 0x10]
    rax = v3128;

    // 0x1807f2ade: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3769;

    // 0x1807f2ae5: sub rax, rcx
    rax = v6186;

    // 0x1807f2af0: add rax, rcx
    rax = v6188;

    // 0x1807f2afc: mov rax, qword ptr [rbp - 0x98]
    rax = v3076;

    // 0x1807f2b03: mov r9, r10
    r9 = v5895;

    // 0x1807f2b06: sub rax, r10
    rax = v6234;

    // 0x1807f2b0d: add rax, r10
    rax = v5895;

    // 0x1807f2b1c: mov r12, qword ptr [rbp - 0x140]
    r12 = v3154;

    // 0x1807f2b23: sub r12, r14
    r12 = v6271;

    // 0x1807f2b2b: mov r10, qword ptr [rbp - 0x148]
    r10 = v3141;

    // 0x1807f2b32: sbb r10, r11
    r10 = v6283;

    // 0x1807f2b35: mov ecx, dword ptr [rbp - 0xa4]
    rcx = t124;

    // 0x1807f2b3b: and cl, byte ptr [rbp - 6]
    rcx = t125;

    // 0x1807f2b3e: mov rax, qword ptr [rbp - 0x28]
    rax = v2903;

    // 0x1807f2b42: and cl, al
    rcx = t126;

    // 0x1807f2b44: mov edx, ecx
    rdx = t127;

    // 0x1807f2b4b: and bl, byte ptr [rbp - 5]
    rbx = t128;

    // 0x1807f2b57: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5336;

    // 0x1807f2b64: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4860;

    // 0x1807f2b9c: mov rax, rcx
    rax = v6466;

    // 0x1807f2ba6: add rdx, r10
    rdx = v6480;

    // 0x1807f2ba9: add rax, r14
    rax = v6269;

    // 0x1807f2bb2: mov rcx, r11
    rcx = v6508;

    // 0x1807f2bb9: mov rdi, r11
    rdi = v6508;

    // 0x1807f2bc3: mov r14, rbx
    r14 = v6529;

    // 0x1807f2bc9: mov r10, r9
    r10 = v6236;

    // 0x1807f2bcf: mov r15, r14
    r15 = v6533;

    // 0x1807f2bd5: lea rcx, [rdi + r10]
    rcx = v6521;

    // 0x1807f2bdc: mov rdi, rcx
    rdi = v6561;

    // 0x1807f2bdf: sub rcx, r15
    rcx = v6561;

    // 0x1807f2be2: mov r15, r10
    r15 = v6543;

    // 0x1807f2bf5: mov r12, r9
    r12 = v6236;

    // 0x1807f2c09: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x1807f2c10: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5726;

    // 0x1807f2c17: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5857;

    // 0x1807f2c23: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6250;

    // 0x1807f2c31: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6024;

    // 0x1807f2c3f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6101;

    // 0x1807f2c4a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6167;

    // 0x1807f2c55: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6213;

    // 0x1807f2c67: mov r13, r11
    r13 = v6630;

    // 0x1807f2c98: sub rcx, r9
    rcx = v6782;

    // 0x1807f2c9b: add rcx, r10
    rcx = v6816;

    // 0x1807f2c9e: mov r12, qword ptr [rbp - 0x50]
    r12 = v4257;

    // 0x1807f2ca6: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3167;

    // 0x1807f2cad: sub rdx, r9
    rdx = v6845;

    // 0x1807f2cb0: sub rdx, rcx
    rdx = v6847;

    // 0x1807f2cb7: add rdx, rcx
    rdx = v6841;

    // 0x1807f2cba: add rdx, r9
    rdx = v6236;

    // 0x1807f2cc4: mov rax, qword ptr [rbp - 0xc0]
    rax = v3180;

    // 0x1807f2ccb: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3415;

    // 0x1807f2cd2: sub rax, rcx
    rax = v6894;

    // 0x1807f2cda: add rax, rcx
    rax = v6896;

    // 0x1807f2cee: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3206;

    // 0x1807f2cf8: mov r14, qword ptr [rbp - 0x160]
    r14 = v3219;

    // 0x1807f2d06: or r8, rax
    r8 = v6942;

    // 0x1807f2d13: mov rax, r8
    rax = v6955;

    // 0x1807f2d19: mov rcx, rax
    rcx = v6966;

    // 0x1807f2d1c: mov r15, qword ptr [rbp - 0x170]
    r15 = v3193;

    // 0x1807f2d27: add r10, rdx
    r10 = v6967;

    // 0x1807f2d53: mov rax, r8
    rax = v6955;

    // 0x1807f2d59: mov r8, rax
    r8 = v7011;

    // 0x1807f2d60: add rdi, rdx
    rdi = v7012;

    // 0x1807f2d66: mov rdx, rax
    rdx = v7011;

    // 0x1807f2d69: add rdx, rbx
    rdx = v7038;

    // 0x1807f2d6c: mov r11, rdi
    r11 = v7030;

    // 0x1807f2d6f: adc r11, r15
    r11 = v7048;

    // 0x1807f2d72: mov rax, qword ptr [rbp - 0x178]
    rax = v2873;

    // 0x1807f2d79: or rax, qword ptr [rbp - 0x28]
    rax = v7058;

    // 0x1807f2d7d: or rax, qword ptr [rbp - 0x20]
    rax = v7060;

    // 0x1807f2d81: imul r11, rax
    r11 = v7050;

    // 0x1807f2d85: mul rdx
    rax = v7040;

    // 0x1807f2d88: mov r9, rax
    r9 = v7078;

    // 0x1807f2d8b: mov rsi, rdx
    rsi = v7079;

    // 0x1807f2d8e: or rsi, r11
    rsi = v7074;

    // 0x1807f2da1: mov rax, rbx
    rax = v6931;

    // 0x1807f2db5: add rdx, r11
    rdx = v7114;

    // 0x1807f2db8: mov r11, r15
    r11 = v6973;

    // 0x1807f2dbf: add r11, rdx
    r11 = v7125;

    // 0x1807f2dc2: add rax, r8
    rax = v7016;

    // 0x1807f2dc5: adc r11, rdi
    r11 = v7030;

    // 0x1807f2dce: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6342;

    // 0x1807f2dda: add rax, rcx
    rax = v7094;

    // 0x1807f2dee: mov r8, r12
    r8 = v6839;

    // 0x1807f2e02: lea rsi, [rax + rcx]
    rsi = v7233;

    // 0x1807f2e06: mov rdi, rsi
    rdi = v7235;

    // 0x1807f2e09: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3024;

    // 0x1807f2e13: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3050;

    // 0x1807f2e1d: add rdi, qword ptr [rbp - 0x40]
    rdi = v7251;

    // 0x1807f2e28: mov r10, qword ptr [rbp - 0x88]
    r10 = v5988;

    // 0x1807f2e2f: imul rdi, r10
    rdi = v7259;

    // 0x1807f2e46: mov r9, rsi
    r9 = v7235;

    // 0x1807f2e59: add rdx, qword ptr [rbp - 0x68]
    rdx = t129;

    // 0x1807f2e7d: add r11, rcx
    r11 = v7362;

    // 0x1807f2e80: imul r11, r10
    r11 = v7364;

    // 0x1807f2e84: mov rax, qword ptr [rbp - 0x30]
    rax = v3684;

    // 0x1807f2ea0: sub rcx, rbx
    rcx = v7382;

    // 0x1807f2eb0: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5081;

    // 0x1807f2ebb: sub rcx, r14
    rcx = v7404;

    // 0x1807f2ecb: mov rax, qword ptr [rbp - 0xd0]
    rax = v5295;

    // 0x1807f2ed6: sub rcx, r13
    rcx = v7428;

    // 0x1807f2ee6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5724;

    // 0x1807f2ef6: or rcx, rax
    rcx = v7446;

    // 0x1807f2ef9: mov rax, qword ptr [rbp - 0x10]
    rax = v6942;

    // 0x1807f2efd: mov r8, qword ptr [rbp - 0x18]
    r8 = v7267;

    // 0x1807f2f26: add rax, rdx
    rax = v7523;

    // 0x1807f2f2c: sub r9, r12
    r9 = v7531;

    // 0x1807f2f2f: sub rsi, r12
    rsi = v7547;

    // 0x1807f2f32: add rax, r12
    rax = v7567;

    // 0x1807f2f39: sub rsi, r9
    rsi = v7583;

    // 0x1807f2f3c: add rax, r9
    rax = v7591;

    // 0x1807f2f4b: add rax, rsi
    rax = v7619;

    // 0x1807f2f4e: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1807f2f5d: mov rax, qword ptr [rbp - 0x180]
    rax = v3803;

    // 0x1807f2f68: mov r9, qword ptr [rbp - 0x188]
    r9 = v3784;

    // 0x1807f2f6f: sub r9, rax
    r9 = v7660;

    // 0x1807f2f72: add rax, qword ptr [rbp - 0x190]
    rax = v3701;

    // 0x1807f2f79: mov rsi, rax
    rsi = v7670;

    // 0x1807f2f8d: add rax, r9
    rax = v7682;

    // 0x1807f2fb1: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5030;

    // 0x1807f2fb8: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3050;

    // 0x1807f2fbf: sub rsi, r8
    rsi = t130;

    // 0x1807f2fc2: sub rsi, rax
    rsi = v7731;

    // 0x1807f2fc5: mov r9, rsi
    r9 = v7739;

    // 0x1807f2fd2: add rsi, r9
    rsi = t131;

    // 0x1807f2fe6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7502;

    // 0x1807f2fea: sub rdi, rax
    rdi = v7773;

    // 0x1807f2fed: sub rdi, rsi
    rdi = v7775;

    // 0x1807f2ff7: add rax, rdx
    rax = v7523;

    // 0x1807f2ffa: add rax, rsi
    rax = v7803;

    // 0x1807f2ffd: add rax, r9
    rax = v7811;

    // 0x1807f3008: mov rax, qword ptr [rbp - 0x30]
    rax = v7472;

    // 0x1807f300c: add rax, rdx
    rax = v7523;

    // 0x1807f3038: add rax, r8
    rax = v7729;

    // 0x1807f303e: add rax, rbx
    rax = v7892;

    // 0x1807f3041: add rax, r14
    rax = v7900;

    // 0x1807f3044: add rax, r13
    rax = v7908;

    // 0x1807f3047: add rax, r10
    rax = v7916;

    // 0x1807f304a: mov rcx, rax
    rcx = v7924;

    // 0x1807f3065: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7694;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7819;

    // 0x180390c4e: mov rsp, r12
    rsp = v7641;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t132;
    zmm0 = t133;
    zmm0 = t134;
    zmm0 = t135;
    zmm0 = t136;
    zmm0 = t137;

    // 0x180390c85: mov r12, rsp
    r12 = v8768;

    // 0x181753207: mov rbp, rsp
    rbp = v8873;

    // 0x181753211: mov rax, qword ptr [r12]
    rax = v8800;

    // 0x18175321c: mov r14, qword ptr [r12 + 0x120]
    r14 = v6708;

    // 0x18175322b: mov rax, rcx
    rax = v8910;

    // 0x18175322e: mov rbx, rcx
    rbx = v8910;

    // 0x181753231: sub rax, r14
    rax = t138;

    // 0x181753234: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v8834;

    // 0x181753262: imul rax, rcx
    rax = v8916;

    // 0x181753266: mov r8, rcx
    r8 = v8952;

    // 0x1817532c2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1817532da: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5968;

    // 0x1817532e3: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1817532f2: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181753337: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v8819;

    // 0x18175335e: mov rax, r14
    rax = v8908;

    // 0x181753361: and rax, rdx
    rax = t139;

    // 0x181753364: lea rcx, [r14 + 0x10]
    rcx = t140;

    // 0x181753368: and rcx, rdx
    rcx = t141;

    // 0x18175336b: shr r14, 0x2a
    r14 = t142;

    // 0x181753372: adc r14d, 0
    r14 = t143;

    // 0x181753376: shl r14, 0x2a
    r14 = t144;

    // 0x18175337a: or r14, rcx
    r14 = t145;

    // 0x18175337d: mov rdx, r14
    rdx = v9234;

    // 0x1817533a2: mov r14, rbx
    r14 = v8914;

    // 0x1817533a5: mov rax, rbx
    rax = v8914;

    // 0x1817533a8: sub rax, rdx
    rax = t146;

    // 0x1817533ab: imul rax, r8
    rax = v9288;

    // 0x1817533b3: mov rbx, r8
    rbx = v8958;

    // 0x1817533e1: mov r13, rcx
    r13 = v9360;

    // 0x1817533f5: mov r12, rdi
    r12 = v8924;

    // 0x181753420: mov rcx, rsi
    rcx = v9162;

    // 0x181753437: mov rcx, r10
    rcx = v9119;

    // 0x18175344d: add rax, rdx
    rax = v9494;

    // 0x181753450: mov r14, rax
    r14 = v9502;

    // 0x18175345d: mov r8, r9
    r8 = v9117;

    // 0x181753460: mov rdx, r9
    rdx = v9117;

    // 0x181753463: xor rdx, rax
    rdx = v9512;

    // 0x18175346a: mov rcx, rdx
    rcx = v9525;

    // 0x181753471: mov rsi, rdx
    rsi = v9525;

    // 0x181753488: xor r9, rdi
    r9 = v9561;

    // 0x18175348f: mov rcx, r9
    rcx = v9570;

    // 0x181753496: mov rdx, r9
    rdx = v9570;

    // 0x1817534b8: mov r9, r8
    r9 = v9514;

    // 0x1817534bb: xor r9, rdi
    r9 = v9621;

    // 0x1817534c2: mov rcx, r9
    rcx = v9632;

    // 0x1817534c9: mov r10, r9
    r10 = v9632;

    // 0x1817534d0: shr r10, cl
    r10 = v9647;

    // 0x181753501: mov r9, r8
    r9 = v9514;

    // 0x18175350b: xor r9, rdx
    r9 = v9698;

    // 0x181753512: mov rcx, r9
    rcx = v9720;

    // 0x181753519: mov r10, r9
    r10 = v9720;

    // 0x181753554: mov r9, r8
    r9 = v9514;

    // 0x181753557: xor r9, rdi
    r9 = v9807;

    // 0x18175355e: mov rcx, r9
    rcx = v9818;

    // 0x181753565: mov r10, r9
    r10 = v9818;

    // 0x18175358c: mov r8, rsi
    r8 = v9882;

    // 0x181753599: mov rdi, r11
    rdi = v9121;

    // 0x18175359c: xor rdi, rsi
    rdi = v9886;

    // 0x1817535a3: mov rcx, rdi
    rcx = v9897;

    // 0x1817535aa: mov r9, rdi
    r9 = v9897;

    // 0x1817535cf: mov rsi, r11
    rsi = v9121;

    // 0x1817535d2: xor rsi, rdx
    rsi = v9955;

    // 0x1817535d9: mov rcx, rsi
    rcx = v9966;

    // 0x1817535e0: mov r10, rsi
    r10 = v9966;

    // 0x18175360f: sub rdi, r15
    rdi = v10041;

    // 0x181753612: imul rdi, rax
    rdi = v10043;

    // 0x181753642: mov rsi, r11
    rsi = v9121;

    // 0x181753645: mov rax, r11
    rax = v9121;

    // 0x181753648: xor rsi, rdx
    rsi = v10098;

    // 0x18175364f: mov rcx, rsi
    rcx = v10111;

    // 0x181753656: mov r10, rsi
    r10 = v10111;

    // 0x181753683: mov r11, rcx
    r11 = v10185;

    // 0x181753697: mov rsi, rax
    rsi = v10102;

    // 0x18175369a: mov rdx, rax
    rdx = v10102;

    // 0x1817536a1: xor rsi, r8
    rsi = v10200;

    // 0x1817536a8: mov rcx, rsi
    rcx = v10224;

    // 0x1817536af: mov r10, rsi
    r10 = v10224;

    // 0x1817536f6: xor rdx, rax
    rdx = v10327;

    // 0x1817536fd: mov rcx, rdx
    rcx = v10336;

    // 0x181753704: mov r11, rdx
    r11 = v10336;

    // 0x181753718: add rdi, r15
    rdi = v10051;

    // 0x181753745: mov r13, r12
    r13 = v9384;

    // 0x18175375b: mov r14, qword ptr [rbp - 0x80]
    r14 = v9078;

    // 0x18175375f: mov rsi, r14
    rsi = v10458;

    // 0x181753762: xor rsi, rax
    rsi = t147;

    // 0x181753765: imul rsi, rax
    rsi = t148;

    // 0x181753769: mov rcx, rsi
    rcx = v10469;

    // 0x18175376c: shr rcx, 0x3c
    rcx = t149;

    // 0x181753770: mov r10, rsi
    r10 = v10469;

    // 0x181753773: shr r10, 0x20
    r10 = t150;

    // 0x181753777: shr r10, cl
    r10 = t151;

    // 0x18175377a: add r8, rdi
    r8 = v10383;

    // 0x18175377d: xor r10, rsi
    r10 = t152;

    // 0x181753780: imul r10, rax
    r10 = t153;

    // 0x18175378e: mov rsi, r14
    rsi = v10458;

    // 0x181753791: xor rsi, rax
    rsi = t154;

    // 0x181753794: imul rsi, rax
    rsi = t155;

    // 0x181753798: mov rcx, rsi
    rcx = v10528;

    // 0x18175379b: shr rcx, 0x3c
    rcx = t156;

    // 0x18175379f: mov rdi, rsi
    rdi = v10528;

    // 0x1817537a2: shr rdi, 0x20
    rdi = t157;

    // 0x1817537a6: shr rdi, cl
    rdi = t158;

    // 0x1817537a9: xor rdi, rsi
    rdi = t159;

    // 0x1817537ac: imul rdi, rax
    rdi = t160;

    // 0x1817537b0: xor rdi, r10
    rdi = t161;

    // 0x1817537bd: xor rax, rdi
    rax = t162;

    // 0x1817537ca: mov r9, r14
    r9 = v10458;

    // 0x1817537cd: xor r9, rdi
    r9 = t163;

    // 0x1817537d0: imul r9, rdi
    r9 = t164;

    // 0x1817537d4: mov rcx, r9
    rcx = v10595;

    // 0x1817537d7: shr rcx, 0x3c
    rcx = t165;

    // 0x1817537db: mov rsi, r9
    rsi = v10595;

    // 0x1817537de: shr rsi, 0x20
    rsi = t166;

    // 0x1817537e2: shr rsi, cl
    rsi = t167;

    // 0x1817537e5: xor rsi, r9
    rsi = t168;

    // 0x1817537e8: imul rsi, rdi
    rsi = t169;

    // 0x1817537ec: xor rsi, r10
    rsi = t170;

    // 0x1817537f9: mov r9, r14
    r9 = v10458;

    // 0x1817537fc: xor r9, rdi
    r9 = t171;

    // 0x1817537ff: imul r9, rdi
    r9 = t172;

    // 0x181753803: mov rcx, r9
    rcx = v10653;

    // 0x181753806: shr rcx, 0x3c
    rcx = t173;

    // 0x18175380a: mov r11, r9
    r11 = v10653;

    // 0x18175380d: shr r11, 0x20
    r11 = t174;

    // 0x181753811: shr r11, cl
    r11 = t175;

    // 0x18175381e: xor rcx, rsi
    rcx = t176;

    // 0x181753821: or rcx, rax
    rcx = t177;

    // 0x181753824: xor r11, r9
    r11 = t178;

    // 0x181753827: imul r11, rdi
    r11 = t179;

    // 0x18175382b: xor r11, r10
    r11 = t180;

    // 0x181753838: xor rax, r11
    rax = t181;

    // 0x181753866: or rax, rcx
    rax = t182;

    // 0x181753869: sete bl
    rbx = t183;

    // 0x181753876: xor r14, rax
    r14 = t184;

    // 0x181753879: imul r14, rax
    r14 = t185;

    // 0x18175387d: mov rcx, r14
    rcx = v10804;

    // 0x181753880: shr rcx, 0x3c
    rcx = t186;

    // 0x181753884: mov rdx, r14
    rdx = v10804;

    // 0x181753887: shr rdx, 0x20
    rdx = t187;

    // 0x18175388b: shr rdx, cl
    rdx = t188;

    // 0x18175388e: xor rdx, r14
    rdx = t189;

    // 0x181753891: imul rdx, rax
    rdx = t190;

    // 0x181753895: xor rdx, r10
    rdx = t191;

    // 0x18175389f: mov rax, rdx
    rax = v10844;

    // 0x1817538a2: sub rax, r8
    rax = t192;

    // 0x1817538a5: sub rax, r15
    rax = v10864;

    // 0x1817538b2: mov r9, qword ptr [rbp - 0x90]
    r9 = v9091;

    // 0x1817538b9: mov r11, r9
    r11 = v10882;

    // 0x1817538bc: xor r11, rsi
    r11 = t193;

    // 0x1817538bf: imul r11, rsi
    r11 = t194;

    // 0x1817538c3: mov rcx, r11
    rcx = v10893;

    // 0x1817538c6: shr rcx, 0x3c
    rcx = t195;

    // 0x1817538ca: mov r10, r11
    r10 = v10893;

    // 0x1817538cd: shr r10, 0x20
    r10 = t196;

    // 0x1817538d1: shr r10, cl
    r10 = t197;

    // 0x1817538de: add rdi, rax
    rdi = t198;

    // 0x1817538e1: xor r10, r11
    r10 = t199;

    // 0x1817538e4: imul r10, rsi
    r10 = t200;

    // 0x1817538f2: mov r11, r9
    r11 = v10882;

    // 0x1817538f5: xor r11, rsi
    r11 = t201;

    // 0x1817538f8: imul r11, rsi
    r11 = t202;

    // 0x1817538fc: mov rcx, r11
    rcx = v10954;

    // 0x1817538ff: shr rcx, 0x3c
    rcx = t203;

    // 0x181753903: mov rdx, r11
    rdx = v10954;

    // 0x181753906: shr rdx, 0x20
    rdx = t204;

    // 0x18175390a: shr rdx, cl
    rdx = t205;

    // 0x18175390d: xor rdx, r11
    rdx = t206;

    // 0x181753910: imul rdx, rsi
    rdx = t207;

    // 0x18175392d: lea rsi, [r8 + rax]
    rsi = v10498;

    // 0x181753949: xor r10, rdx
    r10 = t208;

    // 0x181753967: mov rax, r9
    rax = v10882;

    // 0x18175396a: xor rax, r10
    rax = t209;

    // 0x18175396d: imul rax, r10
    rax = t210;

    // 0x181753971: mov rcx, rax
    rcx = v11099;

    // 0x181753974: shr rcx, 0x3c
    rcx = t211;

    // 0x181753978: mov rbx, rax
    rbx = v11099;

    // 0x18175397b: shr rbx, 0x20
    rbx = t212;

    // 0x18175397f: shr rbx, cl
    rbx = t213;

    // 0x181753982: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9265;

    // 0x181753986: mov r13, qword ptr [rbp - 0x10]
    r13 = v9296;

    // 0x18175398a: mov r12, qword ptr [rbp - 0x30]
    r12 = v9234;

    // 0x181753993: xor rbx, rax
    rbx = t214;

    // 0x181753996: imul rbx, r10
    rbx = t215;

    // 0x18175399a: xor rbx, rdx
    rbx = t216;

    // 0x1817539aa: sete r12b
    r12 = t217;

    // 0x1817539bc: mov r10, r9
    r10 = v10882;

    // 0x1817539bf: xor r10, rax
    r10 = t218;

    // 0x1817539c2: imul r10, rax
    r10 = t219;

    // 0x1817539c6: mov rcx, r10
    rcx = v11190;

    // 0x1817539c9: shr rcx, 0x3c
    rcx = t220;

    // 0x1817539cd: mov rbx, r10
    rbx = v11190;

    // 0x1817539d0: shr rbx, 0x20
    rbx = t221;

    // 0x1817539d4: shr rbx, cl
    rbx = t222;

    // 0x1817539d7: xor rbx, r10
    rbx = t223;

    // 0x1817539da: imul rbx, rax
    rbx = t224;

    // 0x1817539de: xor rbx, rdx
    rbx = t225;

    // 0x1817539f5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9776;

    // 0x1817539f9: mov r13, qword ptr [rcx + rax]
    r13 = v11128;

    // 0x1817539fd: sete r11b
    r11 = t226;

    // 0x181753a0f: xor r9, rax
    r9 = t227;

    // 0x181753a12: imul r9, rax
    r9 = t228;

    // 0x181753a16: mov rcx, r9
    rcx = v11268;

    // 0x181753a19: shr rcx, 0x3c
    rcx = t229;

    // 0x181753a1d: mov rbx, r9
    rbx = v11268;

    // 0x181753a20: shr rbx, 0x20
    rbx = t230;

    // 0x181753a24: shr rbx, cl
    rbx = t231;

    // 0x181753a27: xor rbx, r9
    rbx = t232;

    // 0x181753a2a: imul rbx, rax
    rbx = t233;

    // 0x181753a2e: xor rbx, rdx
    rbx = t234;

    // 0x181753a35: mov rcx, rbx
    rcx = v11308;

    // 0x181753a38: sub rcx, r8
    rcx = t235;

    // 0x181753a3b: sub rcx, r15
    rcx = v11328;

    // 0x181753a3e: sub rcx, rdi
    rcx = v11336;

    // 0x181753a41: sub rcx, r14
    rcx = v11344;

    // 0x181753a4e: add rax, rcx
    rax = t236;

    // 0x181753a51: mov ecx, r12d
    rcx = t237;

    // 0x181753a54: and cl, byte ptr [rbp - 1]
    rcx = t238;

    // 0x181753a57: and cl, r11b
    rcx = t239;

    // 0x181753a5a: movzx r12d, cl
    r12 = t240;

    // 0x181753a5e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9360;

    // 0x181753a6d: add rsi, r14
    rsi = v11038;

    // 0x181753a70: add rsi, rax
    rsi = v11415;

    // 0x181753a87: add r8, qword ptr [rbp - 0x20]
    r8 = v11441;

    // 0x181753a8b: add r8, r14
    r8 = v11449;

    // 0x181753a8e: add r8, rax
    r8 = v11457;

    // 0x181753a9e: mov rax, qword ptr [rbp - 0xb8]
    rax = v9445;

    // 0x181753aae: mov r11, rax
    r11 = v11492;

    // 0x181753ab5: add rsi, rcx
    rsi = v11475;

    // 0x181753ac6: mov r8, qword ptr [rbp - 0x40]
    r8 = v10442;

    // 0x181753acd: mov r15, qword ptr [rbp - 0xf0]
    r15 = v9022;

    // 0x181753ad4: mov rdx, r15
    rdx = v11541;

    // 0x181753ad7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9119;

    // 0x181753af1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10023;

    // 0x181753af5: or rdi, qword ptr [rbp - 0x28]
    rdi = v11573;

    // 0x181753b09: mov r9, qword ptr [rbp - 0x50]
    r9 = v11050;

    // 0x181753b0d: mov rbx, r9
    rbx = v11600;

    // 0x181753b10: mov r10, qword ptr [rbp - 0x88]
    r10 = v10762;

    // 0x181753b17: or rbx, r10
    rbx = v11604;

    // 0x181753b1a: or r12, r11
    r12 = v11498;

    // 0x181753b1d: mov r14, qword ptr [rbp - 0x78]
    r14 = v10994;

    // 0x181753b21: or rbx, r14
    rbx = v11620;

    // 0x181753b24: or rbx, r12
    rbx = v11613;

    // 0x181753b27: mov rcx, rbx
    rcx = v11629;

    // 0x181753b2a: or rcx, rdi
    rcx = v11575;

    // 0x181753b35: imul rax, rcx
    rax = v11565;

    // 0x181753b40: mov rdx, r8
    rdx = v11532;

    // 0x181753b4b: mov rax, r15
    rax = v11541;

    // 0x181753b65: or r11, qword ptr [rbp - 0x100]
    r11 = v9330;

    // 0x181753b6c: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9052;

    // 0x181753b73: sub rcx, rax
    rcx = v11754;

    // 0x181753b76: or r11, r12
    r11 = v11747;

    // 0x181753b79: imul r11, rcx
    r11 = v11756;

    // 0x181753b7d: add r11, rax
    r11 = v11771;

    // 0x181753b94: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9078;

    // 0x181753b98: sub rdx, rax
    rdx = t241;

    // 0x181753ba5: add rdx, rcx
    rdx = t242;

    // 0x181753ba8: or r10, r14
    r10 = v11620;

    // 0x181753bab: or r10, rdi
    r10 = v11575;

    // 0x181753bae: mov r8, r10
    r8 = v11827;

    // 0x181753bb1: imul r8, rdx
    r8 = v11812;

    // 0x181753bb8: sub r13, r8
    r13 = t243;

    // 0x181753bbb: add r13, rcx
    r13 = t244;

    // 0x181753bbe: sub rdx, r8
    rdx = t245;

    // 0x181753bc1: add r8, rax
    r8 = t246;

    // 0x181753bc8: sub rdx, r13
    rdx = v11864;

    // 0x181753bcb: add r8, r13
    r8 = v11872;

    // 0x181753bd8: add r14, r8
    r14 = t247;

    // 0x181753bdf: add r14, rdx
    r14 = v11902;

    // 0x181753bec: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9514;

    // 0x181753bf3: mov rcx, rdi
    rcx = v11924;

    // 0x181753bf9: add rcx, rcx
    rcx = v11928;

    // 0x181753bfc: add r13, rdi
    r13 = v11922;

    // 0x181753bff: mov rdx, r13
    rdx = v11943;

    // 0x181753c02: sub r13, rcx
    r13 = v11943;

    // 0x181753c05: mov rsi, rdi
    rsi = v11924;

    // 0x181753c1b: mov r9, rdi
    r9 = v11924;

    // 0x181753c22: mov rax, rdi
    rax = v11924;

    // 0x181753c55: mov r8, r15
    r8 = v11541;

    // 0x181753c76: mov r15, qword ptr [rbp - 0x90]
    r15 = v9091;

    // 0x181753c7d: sub r15, r9
    r15 = t248;

    // 0x181753c80: imul r10, r15
    r10 = v12139;

    // 0x181753c98: mov rsi, rdx
    rsi = v12187;

    // 0x181753c9f: or r13, rsi
    r13 = v12197;

    // 0x181753cd9: or rax, rdx
    rax = v12309;

    // 0x181753cdf: sub rax, r10
    rax = t249;

    // 0x181753ce2: sub r15, r10
    r15 = t250;

    // 0x181753ce5: lea rcx, [r10 + r9]
    rcx = t251;

    // 0x181753cee: add rcx, rax
    rcx = v12347;

    // 0x181753cf1: sub r15, rax
    r15 = v12339;

    // 0x181753cf8: add r15, rcx
    r15 = v12353;

    // 0x181753cfb: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v10167;

    // 0x181753d09: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9162;

    // 0x181753d10: mov rsi, qword ptr [rbp - 0x120]
    rsi = v9104;

    // 0x181753d17: sub rsi, rdx
    rsi = v12392;

    // 0x181753d1a: mov cl, byte ptr [rbp - 4]
    rcx = t252;

    // 0x181753d1d: mov r10, qword ptr [rbp - 0xc8]
    r10 = v11727;

    // 0x181753d2e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11511;

    // 0x181753d32: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8777;

    // 0x181753d3c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11671;

    // 0x181753d5f: or r12, rbx
    r12 = v11629;

    // 0x181753d70: mov rax, qword ptr [rbp - 0xa0]
    rax = v9514;

    // 0x181753d80: add rcx, rax
    rcx = v12512;

    // 0x181753d83: mov rax, qword ptr [rbp - 0x60]
    rax = v10102;

    // 0x181753d8a: imul rax, qword ptr [rbp - 0x28]
    rax = v12532;

    // 0x181753d96: add r12, rdx
    r12 = v12390;

    // 0x181753d99: mov rbx, rdx
    rbx = v12390;

    // 0x181753d9c: mov rax, qword ptr [rbp - 0x138]
    rax = v8962;

    // 0x181753da3: mov rsi, rax
    rsi = v12573;

    // 0x181753dbc: mov r10, qword ptr [rbp - 0x128]
    r10 = v9136;

    // 0x181753dc3: mov rdi, r10
    rdi = v12597;

    // 0x181753dc9: mov r13, qword ptr [rbp - 0x130]
    r13 = v9123;

    // 0x181753dd0: mov r8, r13
    r8 = v12609;

    // 0x181753de6: mov r14, qword ptr [rbp - 0x40]
    r14 = v10442;

    // 0x181753df1: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9311;

    // 0x181753e01: mov r9, qword ptr [rbp - 0xf8]
    r9 = v10185;

    // 0x181753e12: mov r11, r9
    r11 = v12684;

    // 0x181753e28: or rax, rdx
    rax = v12702;

    // 0x181753e4a: add r13, rdx
    r13 = v12731;

    // 0x181753e4d: add r13, r10
    r13 = v12720;

    // 0x181753e50: mov rdx, r9
    rdx = v12684;

    // 0x181753e53: imul rdx, r8
    rdx = v12631;

    // 0x181753e57: imul r11, rdi
    r11 = v12623;

    // 0x181753e5e: mov r10, r15
    r10 = v12589;

    // 0x181753e61: sbb r10, rdx
    r10 = v12769;

    // 0x181753e64: add rsi, rax
    rsi = v12761;

    // 0x181753e67: adc r10, r13
    r10 = v12771;

    // 0x181753e6a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v8777;

    // 0x181753e96: mov r9, r10
    r9 = v12828;

    // 0x181753e9d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v9445;

    // 0x181753ea8: mov al, byte ptr [rbp - 2]
    rax = t253;

    // 0x181753eab: and al, byte ptr [rbp - 1]
    rax = t254;

    // 0x181753eae: and al, byte ptr [rbp - 3]
    rax = t255;

    // 0x181753eb1: movzx eax, al
    rax = t256;

    // 0x181753eb4: or eax, r10d
    rax = t257;

    // 0x181753eba: mov rbx, qword ptr [rbp - 0x78]
    rbx = v10994;

    // 0x181753ec0: sub rdi, rsi
    rdi = v12623;

    // 0x181753ec3: sbb r8, r9
    r8 = v12631;

    // 0x181753ed4: add rsi, qword ptr [rbp - 0x140]
    rsi = v8982;

    // 0x181753eef: mov rax, qword ptr [rbp - 0x60]
    rax = v12544;

    // 0x181753efa: add rsi, rdi
    rsi = v12927;

    // 0x181753f0e: mov r10, qword ptr [rbp - 0xc0]
    r10 = v8895;

    // 0x181753f15: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9162;

    // 0x181753f36: mov r14, qword ptr [rbp - 0x118]
    r14 = v9926;

    // 0x181753f4b: add rcx, rdx
    rcx = v13055;

    // 0x181753f4e: imul rcx, qword ptr [rbp - 0x58]
    rcx = v13057;

    // 0x181753f6b: sub rdx, rsi
    rdx = v13069;

    // 0x181753f7b: mov r8, rbx
    r8 = v12882;

    // 0x181753f82: mov r15, qword ptr [rbp - 0x30]
    r15 = v11393;

    // 0x181753f86: or r8, r15
    r8 = v13115;

    // 0x181753f8d: add r8, r10
    r8 = v13025;

    // 0x181753faa: mov r12, qword ptr [rbp - 0x10]
    r12 = v11492;

    // 0x181753fb2: add r9, rax
    r9 = v13148;

    // 0x181753fc6: mov r8, r10
    r8 = v13025;

    // 0x181753fcc: mov rbx, qword ptr [rbp - 0x150]
    rbx = v9149;

    // 0x181753fd6: mov r11, qword ptr [rbp - 0x158]
    r11 = v9065;

    // 0x181753fed: add r10, qword ptr [rbp - 0x38]
    r10 = t258;

    // 0x181753ff5: add rbx, r10
    rbx = v13193;

    // 0x181753ff8: sub r8, r10
    r8 = v13195;

    // 0x18175400c: add r9, rbx
    r9 = v13235;

    // 0x181754016: add rax, qword ptr [rbp - 0x108]
    rax = t259;

    // 0x181754032: sub rdx, rdi
    rdx = v13091;

    // 0x181754047: sub rdx, r8
    rdx = v13309;

    // 0x18175405b: sub rdx, r9
    rdx = v13331;

    // 0x18175406f: add rax, r11
    rax = v13203;

    // 0x181754075: add rax, rsi
    rax = v13383;

    // 0x181754078: add rax, rdi
    rax = v13391;

    // 0x18175407b: add rax, r8
    rax = v13399;

    // 0x18175407e: add rax, r9
    rax = v13407;

    // 0x181754081: add rax, r10
    rax = v13415;

    // 0x181754095: mov r12, r13
    r12 = v12795;

    // 0x18175409f: pop rbp
    rbp = v7960;

    // 0x1803c3fa6: mov rsp, r12
    rsp = v13449;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12435;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11775;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11914;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12373;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12563;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12522;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12974;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6708;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = 0x0;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = 0x0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c3fb6: ret
    rsp = 0x7fff001ff1a0;

    // 0x180401ac8: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x180401acd;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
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
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t267;
    *(uint8_t*)0x7fff001fee7e = t268;
    *(uint8_t*)0x7fff001fee7d = t269;
    *(uint8_t*)0x7fff001fee7c = t270;
    *(uint8_t*)0x7fff001fee7b = t271;
    *(uint8_t*)0x7fff001fee7a = t272;
    *(uint8_t*)0x7fff001fee79 = t273;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t281;
    *(uint8_t*)0x7fff001feebe = t282;
    *(uint8_t*)0x7fff001feebd = t283;
    *(uint8_t*)0x7fff001feebc = t284;
    *(uint8_t*)0x7fff001feebb = t285;
    *(uint8_t*)0x7fff001feeba = t286;
    *(uint8_t*)0x7fff001feeb9 = t287;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t288;
    *(uint8_t*)0x7fff001feec6 = t289;
    *(uint8_t*)0x7fff001feec5 = t290;
    *(uint8_t*)0x7fff001feec4 = t291;
    *(uint8_t*)0x7fff001feec3 = t292;
    *(uint8_t*)0x7fff001feec2 = t293;
    *(uint8_t*)0x7fff001feec1 = t294;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t295;
    *(uint8_t*)0x7fff001feee6 = t296;
    *(uint8_t*)0x7fff001feee5 = t297;
    *(uint8_t*)0x7fff001feee4 = t298;
    *(uint8_t*)0x7fff001feee3 = t299;
    *(uint8_t*)0x7fff001feee2 = t300;
    *(uint8_t*)0x7fff001feee1 = t301;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t302;
    *(uint8_t*)0x7fff001feefe = t303;
    *(uint8_t*)0x7fff001feefd = t304;
    *(uint8_t*)0x7fff001feefc = t305;
    *(uint8_t*)0x7fff001feefb = t306;
    *(uint8_t*)0x7fff001feefa = t307;
    *(uint8_t*)0x7fff001feef9 = t308;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t309;
    *(uint8_t*)0x7fff001fef0e = t310;
    *(uint8_t*)0x7fff001fef0d = t311;
    *(uint8_t*)0x7fff001fef0c = t312;
    *(uint8_t*)0x7fff001fef0b = t313;
    *(uint8_t*)0x7fff001fef0a = t314;
    *(uint8_t*)0x7fff001fef09 = t315;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t316;
    *(uint8_t*)0x7fff001fef36 = t317;
    *(uint8_t*)0x7fff001fef35 = t318;
    *(uint8_t*)0x7fff001fef34 = t319;
    *(uint8_t*)0x7fff001fef33 = t320;
    *(uint8_t*)0x7fff001fef32 = t321;
    *(uint8_t*)0x7fff001fef31 = t322;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t330;
    *(uint8_t*)0x7fff001fef7e = t331;
    *(uint8_t*)0x7fff001fef7d = t332;
    *(uint8_t*)0x7fff001fef7c = t333;
    *(uint8_t*)0x7fff001fef7b = t334;
    *(uint8_t*)0x7fff001fef7a = t335;
    *(uint8_t*)0x7fff001fef79 = t336;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t337;
    *(uint8_t*)0x7fff001fefbe = t338;
    *(uint8_t*)0x7fff001fefbd = t339;
    *(uint8_t*)0x7fff001fefbc = t340;
    *(uint8_t*)0x7fff001fefbb = t341;
    *(uint8_t*)0x7fff001fefba = t342;
    *(uint8_t*)0x7fff001fefb9 = t343;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180401ad7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c0f4ef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c0f510: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1807f1f5d: push rbp
    *(uint8_t*)0x7fff001fee37 = t337;
    *(uint8_t*)0x7fff001fee36 = t338;
    *(uint8_t*)0x7fff001fee35 = t339;
    *(uint8_t*)0x7fff001fee34 = t340;
    *(uint8_t*)0x7fff001fee33 = t341;
    *(uint8_t*)0x7fff001fee32 = t342;
    *(uint8_t*)0x7fff001fee31 = t343;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807f1fae: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf1bf59b8f6feb43b;

    // 0x1807f1fb5: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2873;

    // 0x1807f1fc8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf1bf59b8f6feb43c;

    // 0x1807f1fd2: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2903;

    // 0x1807f1fe3: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x22e647be9b907be4;

    // 0x1807f1fea: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2935;

    // 0x1807f1ffa: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x22e647be9b907be3;

    // 0x1807f2000: mov dword ptr [rbp - 0x34], ebx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1807f2033: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x8;
    *(uint8_t*)0x7fff001fed56 = 0x37;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x22;
    *(uint8_t*)0x7fff001fed53 = 0x38;
    *(uint8_t*)0x7fff001fed52 = 0xd7;
    *(uint8_t*)0x7fff001fed51 = 0x4a;
    *(uint64_t*)0x7fff001fed50 = v3024;

    // 0x1807f203f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t344;
    *(uint8_t*)0x7fff001fee1e = t345;
    *(uint8_t*)0x7fff001fee1d = t346;
    *(uint8_t*)0x7fff001fee1c = t347;
    *(uint8_t*)0x7fff001fee1b = t348;
    *(uint8_t*)0x7fff001fee1a = t349;
    *(uint8_t*)0x7fff001fee19 = t350;
    *(uint64_t*)0x7fff001fee18 = v3037;

    // 0x1807f2048: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v3050;

    // 0x1807f2054: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t351;
    *(uint8_t*)0x7fff001fedbe = t352;
    *(uint8_t*)0x7fff001fedbd = t353;
    *(uint8_t*)0x7fff001fedbc = t354;
    *(uint8_t*)0x7fff001fedbb = t355;
    *(uint8_t*)0x7fff001fedba = t356;
    *(uint8_t*)0x7fff001fedb9 = t357;
    *(uint64_t*)0x7fff001fedb8 = v3063;

    // 0x1807f2060: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t358;
    *(uint8_t*)0x7fff001fed9e = t359;
    *(uint8_t*)0x7fff001fed9d = t360;
    *(uint8_t*)0x7fff001fed9c = t361;
    *(uint8_t*)0x7fff001fed9b = t362;
    *(uint8_t*)0x7fff001fed9a = t363;
    *(uint8_t*)0x7fff001fed99 = t364;
    *(uint64_t*)0x7fff001fed98 = v3076;

    // 0x1807f206f: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t365;
    *(uint8_t*)0x7fff001feda6 = t366;
    *(uint8_t*)0x7fff001feda5 = t367;
    *(uint8_t*)0x7fff001feda4 = t368;
    *(uint8_t*)0x7fff001feda3 = t369;
    *(uint8_t*)0x7fff001feda2 = t370;
    *(uint8_t*)0x7fff001feda1 = t371;
    *(uint64_t*)0x7fff001feda0 = v3089;

    // 0x1807f207e: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3102;

    // 0x1807f208d: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t372;
    *(uint8_t*)0x7fff001fed0e = t373;
    *(uint8_t*)0x7fff001fed0d = t374;
    *(uint8_t*)0x7fff001fed0c = t375;
    *(uint8_t*)0x7fff001fed0b = t376;
    *(uint8_t*)0x7fff001fed0a = t377;
    *(uint8_t*)0x7fff001fed09 = t378;
    *(uint64_t*)0x7fff001fed08 = v3115;

    // 0x1807f209c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint64_t*)0x7fff001fee20 = v3128;

    // 0x1807f20a8: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3141;

    // 0x1807f20b7: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3154;

    // 0x1807f20c6: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3167;

    // 0x1807f20d5: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t386;
    *(uint8_t*)0x7fff001fed76 = t387;
    *(uint8_t*)0x7fff001fed75 = t388;
    *(uint8_t*)0x7fff001fed74 = t389;
    *(uint8_t*)0x7fff001fed73 = t390;
    *(uint8_t*)0x7fff001fed72 = t391;
    *(uint8_t*)0x7fff001fed71 = t392;
    *(uint64_t*)0x7fff001fed70 = v3180;

    // 0x1807f20e4: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3193;

    // 0x1807f20f3: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3206;

    // 0x1807f2102: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x1b;
    *(uint8_t*)0x7fff001fecd6 = 0x1f;
    *(uint8_t*)0x7fff001fecd5 = 0x7b;
    *(uint8_t*)0x7fff001fecd4 = 0x47;
    *(uint8_t*)0x7fff001fecd3 = 0x61;
    *(uint8_t*)0x7fff001fecd2 = 0x8d;
    *(uint8_t*)0x7fff001fecd1 = 0x77;
    *(uint64_t*)0x7fff001fecd0 = v3219;

    // 0x1807f211b: mov qword ptr [r9 + rsi], r8
    *(uint64_t*)0x7fff001ff138 = v3016;

    // 0x1807f2191: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3351;

    // 0x1807f21cd: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3415;

    // 0x1807f220c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3479;

    // 0x1807f225c: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t393;
    *(uint8_t*)0x7fff001fed06 = t394;
    *(uint8_t*)0x7fff001fed05 = t395;
    *(uint8_t*)0x7fff001fed04 = t396;
    *(uint8_t*)0x7fff001fed03 = t397;
    *(uint8_t*)0x7fff001fed02 = t398;
    *(uint8_t*)0x7fff001fed01 = t399;
    *(uint64_t*)0x7fff001fed00 = v3551;

    // 0x1807f22a9: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x4f;
    *(uint8_t*)0x7fff001fed1e = 0x71;
    *(uint8_t*)0x7fff001fed1d = 0x52;
    *(uint8_t*)0x7fff001fed1c = 0x13;
    *(uint8_t*)0x7fff001fed1b = 0xed;
    *(uint8_t*)0x7fff001fed1a = 0x5;
    *(uint8_t*)0x7fff001fed19 = 0x14;
    *(uint64_t*)0x7fff001fed18 = v3627;

    // 0x1807f22db: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3684;

    // 0x1807f22e6: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0xec;
    *(uint8_t*)0x7fff001feca6 = 0x50;
    *(uint8_t*)0x7fff001feca5 = 0x2d;
    *(uint8_t*)0x7fff001feca4 = 0xd0;
    *(uint8_t*)0x7fff001feca3 = 0xda;
    *(uint8_t*)0x7fff001feca2 = 0x46;
    *(uint8_t*)0x7fff001feca1 = 0x20;
    *(uint64_t*)0x7fff001feca0 = v3701;

    // 0x1807f2322: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3769;

    // 0x1807f2336: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xfe;
    *(uint64_t*)0x7fff001feca8 = v3784;

    // 0x1807f2340: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0xd8;
    *(uint8_t*)0x7fff001fecb6 = 0xfd;
    *(uint8_t*)0x7fff001fecb5 = 0x89;
    *(uint8_t*)0x7fff001fecb4 = 0x39;
    *(uint8_t*)0x7fff001fecb3 = 0xe7;
    *(uint8_t*)0x7fff001fecb2 = 0xb6;
    *(uint8_t*)0x7fff001fecb1 = 0x19;
    *(uint64_t*)0x7fff001fecb0 = v3803;

    // 0x1807f236c: cmp rdx, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x1807f236f: mov esi, r15d
    *(bytes<0>*)<sym> = t401;

    // 0x1807f2372: adc esi, 0
    *(bytes<0>*)<sym> = t402;

    // 0x1807f23be: cmp r8, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x1807f23c1: adc r15d, 0
    *(bytes<0>*)<sym> = t404;

    // 0x1807f23c9: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3986;

    // 0x1807f248d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t405;
    *(uint8_t*)0x7fff001fedce = t406;
    *(uint8_t*)0x7fff001fedcd = t407;
    *(uint8_t*)0x7fff001fedcc = t408;
    *(uint8_t*)0x7fff001fedcb = t409;
    *(uint8_t*)0x7fff001fedca = t410;
    *(uint8_t*)0x7fff001fedc9 = t411;
    *(uint64_t*)0x7fff001fedc8 = v4207;

    // 0x1807f24a2: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4240;

    // 0x1807f24ad: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4257;

    // 0x1807f24c2: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4279;

    // 0x1807f24f3: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x56;

    // 0x1807f24fa: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4331;

    // 0x1807f2505: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4349;

    // 0x1807f250c: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x52;
    *(uint8_t*)0x7fff001fecde = 0xef;
    *(uint8_t*)0x7fff001fecdd = 0x11;
    *(uint8_t*)0x7fff001fecdc = 0xd1;
    *(uint8_t*)0x7fff001fecdb = 0x2a;
    *(uint8_t*)0x7fff001fecda = 0x5a;
    *(uint8_t*)0x7fff001fecd9 = 0x6a;
    *(uint64_t*)0x7fff001fecd8 = v4364;

    // 0x1807f2539: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1807f257c: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1807f25c4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9b0563c2589868f6;

    // 0x1807f25d2: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1807f25db: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4599;

    // 0x1807f2645: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v4723;

    // 0x1807f266e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x1807f2674: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t413;
    *(uint8_t*)0x7fff001fee2a = t413;

    // 0x1807f26b2: cmp r8, rcx
    *(bytes<0>*)<sym> = t414;

    // 0x1807f26bb: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4860;

    // 0x1807f26eb: mov edx, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x1807f2702: cmp r8, rcx
    *(bytes<0>*)<sym> = t416;

    // 0x1807f2709: mov ebx, edi
    *(bytes<0>*)<sym> = t417;

    // 0x1807f270b: mov dword ptr [rbp - 0xa4], edi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t418;
    *(uint32_t*)0x7fff001fed8c = t417;

    // 0x1807f2740: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t419;
    *(uint8_t*)0x7fff001fecfe = t420;
    *(uint8_t*)0x7fff001fecfd = t421;
    *(uint8_t*)0x7fff001fecfc = t422;
    *(uint8_t*)0x7fff001fecfb = t423;
    *(uint8_t*)0x7fff001fecfa = t424;
    *(uint8_t*)0x7fff001fecf9 = t425;
    *(uint64_t*)0x7fff001fecf8 = v5030;

    // 0x1807f274b: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4760;

    // 0x1807f2767: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5081;

    // 0x1807f277e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcf37c3aa4f1eb198;

    // 0x1807f278a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5124;

    // 0x1807f27d0: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1807f280a: mov dword ptr [rbp - 0x9c], edi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1807f2812: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1807f281b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5295;

    // 0x1807f2836: cmp rdx, rax
    *(bytes<0>*)<sym> = t426;

    // 0x1807f283d: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5336;

    // 0x1807f287d: cmp rbx, rax
    *(bytes<0>*)<sym> = t427;

    // 0x1807f2883: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t428;
    *(uint8_t*)0x7fff001fee2b = t428;

    // 0x1807f28b5: mov edx, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x1807f28cc: cmp r12, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x1807f2906: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5573;

    // 0x1807f2914: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t431;
    *(uint8_t*)0x7fff001fedce = t432;
    *(uint8_t*)0x7fff001fedcd = t433;
    *(uint8_t*)0x7fff001fedcc = t434;
    *(uint8_t*)0x7fff001fedcb = t435;
    *(uint8_t*)0x7fff001fedca = t436;
    *(uint8_t*)0x7fff001fedc9 = t437;
    *(uint64_t*)0x7fff001fedc8 = v5597;

    // 0x1807f2971: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x69;
    *(uint8_t*)0x7fff001fedee = 0xc4;
    *(uint8_t*)0x7fff001feded = 0x7c;
    *(uint8_t*)0x7fff001fedec = 0x3f;
    *(uint8_t*)0x7fff001fedeb = 0x7;
    *(uint8_t*)0x7fff001fedea = 0x57;
    *(uint8_t*)0x7fff001fede9 = 0xef;
    *(uint64_t*)0x7fff001fede8 = v5726;

    // 0x1807f29b2: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5724;

    // 0x1807f29cf: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5857;

    // 0x1807f2a48: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6024;

    // 0x1807f2a80: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5988;

    // 0x1807f2a94: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6101;

    // 0x1807f2ad6: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t438;
    *(uint8_t*)0x7fff001fedc6 = t439;
    *(uint8_t*)0x7fff001fedc5 = t440;
    *(uint8_t*)0x7fff001fedc4 = t441;
    *(uint8_t*)0x7fff001fedc3 = t442;
    *(uint8_t*)0x7fff001fedc2 = t443;
    *(uint8_t*)0x7fff001fedc1 = t444;
    *(uint64_t*)0x7fff001fedc0 = v6167;

    // 0x1807f2ae8: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5855;

    // 0x1807f2af3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6213;

    // 0x1807f2b10: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6250;

    // 0x1807f2b35: mov ecx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t417;

    // 0x1807f2b44: mov edx, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x1807f2b5d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6342;

    // 0x1807f2b77: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6382;

    // 0x1807f2b90: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6432;

    // 0x1807f2bff: cmp r11, rbx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1807f2c06: cmp rbx, r14
    *(bytes<0>*)<sym> = v6529;

    // 0x1807f2c14: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = 0x69;
    *(uint8_t*)0x7fff001fee46 = 0xc4;
    *(uint8_t*)0x7fff001fee45 = 0x7c;
    *(uint8_t*)0x7fff001fee44 = 0x3f;
    *(uint8_t*)0x7fff001fee43 = 0x7;
    *(uint8_t*)0x7fff001fee42 = 0x57;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v6632;

    // 0x1807f2c1b: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6645;

    // 0x1807f2c1f: mov qword ptr [r11 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t446;
    *(uint8_t*)0x7fff001feebe = t447;
    *(uint8_t*)0x7fff001feebd = t448;
    *(uint8_t*)0x7fff001feebc = t449;
    *(uint8_t*)0x7fff001feebb = t450;
    *(uint8_t*)0x7fff001feeba = t451;
    *(uint8_t*)0x7fff001feeb9 = t452;
    *(uint64_t*)0x7fff001feeb8 = v5968;

    // 0x1807f2c2a: mov qword ptr [r11 + 0xb8], rsi
    *(uint64_t*)0x7fff001feef8 = v6669;

    // 0x1807f2c38: mov qword ptr [r11 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v6682;

    // 0x1807f2c43: mov qword ptr [r11 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v6695;

    // 0x1807f2c4e: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t453;
    *(uint8_t*)0x7fff001fef66 = t454;
    *(uint8_t*)0x7fff001fef65 = t455;
    *(uint8_t*)0x7fff001fef64 = t456;
    *(uint8_t*)0x7fff001fef63 = t457;
    *(uint8_t*)0x7fff001fef62 = t458;
    *(uint8_t*)0x7fff001fef61 = t459;
    *(uint64_t*)0x7fff001fef60 = v6708;

    // 0x1807f2c59: mov qword ptr [r11 + 0x138], rsi
    *(uint64_t*)0x7fff001fef78 = v6721;

    // 0x1807f2c60: mov qword ptr [r11 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v6492;

    // 0x1807f2c74: cmp rdi, r15
    *(bytes<0>*)<sym> = v6589;

    // 0x1807f2c87: cmp rdi, rcx
    *(bytes<0>*)<sym> = v6589;

    // 0x1807f2c8d: mov qword ptr [r11 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v6500;

    // 0x1807f2cbd: mov qword ptr [r11 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v6875;

    // 0x1807f2cdd: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v6910;

    // 0x1807f2d02: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6942;

    // 0x1807f2de0: mov qword ptr [r13 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7189;

    // 0x1807f2de7: mov qword ptr [r13 + 0x188], r11
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7197;

    // 0x1807f2e24: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x8;
    *(uint8_t*)0x7fff001fee1e = 0x37;
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0x23;
    *(uint8_t*)0x7fff001fee1b = 0xb8;
    *(uint8_t*)0x7fff001fee1a = 0xd7;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7267;

    // 0x1807f2eee: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7472;

    // 0x1807f2f04: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xf7;
    *(uint8_t*)0x7fff001fee26 = 0xc8;
    *(uint8_t*)0x7fff001fee25 = 0x9f;
    *(uint8_t*)0x7fff001fee24 = 0xdc;
    *(uint8_t*)0x7fff001fee23 = 0xa8;
    *(uint8_t*)0x7fff001fee22 = 0xb6;
    *(uint8_t*)0x7fff001fee21 = 0x77;
    *(uint64_t*)0x7fff001fee20 = v7502;

    // 0x1807f2f55: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7633;

    // 0x1807f2f90: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7694;

    // 0x1807f3000: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7819;

    // 0x1807f3015: mov qword ptr [r12 + 0x1b0], 0
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x1807f3021: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v7848;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v7964;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t460;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff107 = v2543;
    *(uint8_t*)0x7fff001ff106 = v2544;
    *(uint8_t*)0x7fff001ff105 = v2545;
    *(uint8_t*)0x7fff001ff104 = v2546;
    *(uint8_t*)0x7fff001ff103 = v2547;
    *(uint8_t*)0x7fff001ff102 = v2548;
    *(uint8_t*)0x7fff001ff101 = v2549;
    *(uint8_t*)0x7fff001ff100 = v2550;
    *(uint8_t*)0x7fff001ff0ff = v6711;
    *(uint8_t*)0x7fff001ff0fe = v6712;
    *(uint8_t*)0x7fff001ff0fd = v6713;
    *(uint8_t*)0x7fff001ff0fc = v6714;
    *(uint8_t*)0x7fff001ff0fb = v6715;
    *(uint8_t*)0x7fff001ff0fa = v6716;
    *(uint8_t*)0x7fff001ff0f9 = v6717;
    *(uint128_t*)0x7fff001ff0f8 = v8200;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t461;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2415;
    *(uint8_t*)0x7fff001ff0a6 = v2416;
    *(uint8_t*)0x7fff001ff0a5 = v2417;
    *(uint8_t*)0x7fff001ff0a4 = v2418;
    *(uint8_t*)0x7fff001ff0a3 = v2419;
    *(uint8_t*)0x7fff001ff0a2 = v2420;
    *(uint8_t*)0x7fff001ff0a1 = v2421;
    *(uint8_t*)0x7fff001ff0a0 = v2422;
    *(uint8_t*)0x7fff001ff09f = v2401;
    *(uint8_t*)0x7fff001ff09e = v2402;
    *(uint8_t*)0x7fff001ff09d = v2403;
    *(uint8_t*)0x7fff001ff09c = v2404;
    *(uint8_t*)0x7fff001ff09b = v2405;
    *(uint8_t*)0x7fff001ff09a = v2406;
    *(uint8_t*)0x7fff001ff099 = v2407;
    *(uint128_t*)0x7fff001ff098 = v8381;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t462;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2365;
    *(uint8_t*)0x7fff001ff086 = v2366;
    *(uint8_t*)0x7fff001ff085 = v2367;
    *(uint8_t*)0x7fff001ff084 = v2368;
    *(uint8_t*)0x7fff001ff083 = v2369;
    *(uint8_t*)0x7fff001ff082 = v2370;
    *(uint8_t*)0x7fff001ff081 = v2371;
    *(uint8_t*)0x7fff001ff080 = v2372;
    *(uint8_t*)0x7fff001ff07f = v2346;
    *(uint8_t*)0x7fff001ff07e = v2347;
    *(uint8_t*)0x7fff001ff07d = v2348;
    *(uint8_t*)0x7fff001ff07c = v2349;
    *(uint8_t*)0x7fff001ff07b = v2350;
    *(uint8_t*)0x7fff001ff07a = v2351;
    *(uint8_t*)0x7fff001ff079 = v2352;
    *(uint128_t*)0x7fff001ff078 = v8442;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t463;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2316;
    *(uint8_t*)0x7fff001ff066 = v2317;
    *(uint8_t*)0x7fff001ff065 = v2318;
    *(uint8_t*)0x7fff001ff064 = v2319;
    *(uint8_t*)0x7fff001ff063 = v2320;
    *(uint8_t*)0x7fff001ff062 = v2321;
    *(uint8_t*)0x7fff001ff061 = v2322;
    *(uint8_t*)0x7fff001ff060 = v2323;
    *(uint8_t*)0x7fff001ff05f = v2305;
    *(uint8_t*)0x7fff001ff05e = v2306;
    *(uint8_t*)0x7fff001ff05d = v2307;
    *(uint8_t*)0x7fff001ff05c = v2308;
    *(uint8_t*)0x7fff001ff05b = v2309;
    *(uint8_t*)0x7fff001ff05a = v2310;
    *(uint8_t*)0x7fff001ff059 = v2311;
    *(uint128_t*)0x7fff001ff058 = v8503;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t464;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v6659;
    *(uint8_t*)0x7fff001ff056 = v6660;
    *(uint8_t*)0x7fff001ff055 = v6661;
    *(uint8_t*)0x7fff001ff054 = v6662;
    *(uint8_t*)0x7fff001ff053 = v6663;
    *(uint8_t*)0x7fff001ff052 = v6664;
    *(uint8_t*)0x7fff001ff051 = v6665;
    *(uint8_t*)0x7fff001ff04f = v2275;
    *(uint8_t*)0x7fff001ff04e = v2276;
    *(uint8_t*)0x7fff001ff04d = v2277;
    *(uint8_t*)0x7fff001ff04c = v2278;
    *(uint8_t*)0x7fff001ff04b = v2279;
    *(uint8_t*)0x7fff001ff04a = v2280;
    *(uint8_t*)0x7fff001ff049 = v2281;
    *(uint128_t*)0x7fff001ff048 = v8534;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x7f;
    *(uint8_t*)0x7fff001ff02a = 0xff;
    *(uint8_t*)0x7fff001ff029 = 0xb6;
    *(uint128_t*)0x7fff001ff028 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t465;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2165;
    *(uint8_t*)0x7fff001ff016 = v2166;
    *(uint8_t*)0x7fff001ff015 = v2167;
    *(uint8_t*)0x7fff001ff014 = v2168;
    *(uint8_t*)0x7fff001ff013 = v2169;
    *(uint8_t*)0x7fff001ff012 = v2170;
    *(uint8_t*)0x7fff001ff011 = v2171;
    *(uint8_t*)0x7fff001ff00f = v2146;
    *(uint8_t*)0x7fff001ff00e = v2147;
    *(uint8_t*)0x7fff001ff00d = v2148;
    *(uint8_t*)0x7fff001ff00c = v2149;
    *(uint8_t*)0x7fff001ff00b = v2150;
    *(uint8_t*)0x7fff001ff00a = v2151;
    *(uint8_t*)0x7fff001ff009 = v2152;
    *(uint128_t*)0x7fff001ff008 = v8655;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x2;
    *(uint128_t*)0x7fff001fefd8 = 0x69c47c3f0757ef3d;

    // 0x18000fb1c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fefd8 = v8800;

    // 0x18000fb2a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff178 = v8819;

    // 0x18000fb3f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001ff180 = v8834;

    // 0x181753206: push rbp
    *(uint8_t*)0x7fff001fefc7 = t466;
    *(uint8_t*)0x7fff001fefc6 = t467;
    *(uint8_t*)0x7fff001fefc5 = t468;
    *(uint8_t*)0x7fff001fefc4 = t469;
    *(uint8_t*)0x7fff001fefc3 = t470;
    *(uint8_t*)0x7fff001fefc2 = t471;
    *(uint8_t*)0x7fff001fefc1 = t472;
    *(uint64_t*)0x7fff001fefc0 = v7960;

    // 0x181753215: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x35;
    *(uint8_t*)0x7fff001fef06 = 0xb8;
    *(uint8_t*)0x7fff001fef05 = 0xa9;
    *(uint8_t*)0x7fff001fef04 = 0xe1;
    *(uint8_t*)0x7fff001fef03 = 0x98;
    *(uint8_t*)0x7fff001fef02 = 0x9e;
    *(uint8_t*)0x7fff001fef01 = 0x8;
    *(uint64_t*)0x7fff001fef00 = v8895;

    // 0x181753246: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4c1e9f70e0c839ff;

    // 0x181753249: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fefbc = 0x0;

    // 0x181753257: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4c1e9f70e0c83a00;

    // 0x181753276: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fee8f = 0xd8;
    *(uint8_t*)0x7fff001fee8e = 0xb9;
    *(uint8_t*)0x7fff001fee8d = 0x59;
    *(uint8_t*)0x7fff001fee8c = 0xda;
    *(uint8_t*)0x7fff001fee8b = 0x2f;
    *(uint8_t*)0x7fff001fee8a = 0xaa;
    *(uint8_t*)0x7fff001fee89 = 0x81;
    *(uint64_t*)0x7fff001fee88 = v8962;

    // 0x18175328a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fee87 = 0x1a;
    *(uint8_t*)0x7fff001fee86 = 0x31;
    *(uint8_t*)0x7fff001fee85 = 0x5b;
    *(uint8_t*)0x7fff001fee84 = 0x60;
    *(uint8_t*)0x7fff001fee83 = 0x58;
    *(uint8_t*)0x7fff001fee82 = 0xc0;
    *(uint8_t*)0x7fff001fee81 = 0xb1;
    *(uint64_t*)0x7fff001fee80 = v8982;

    // 0x18175329a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9003;

    // 0x1817532a6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v9022;

    // 0x1817532bb: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x7f;
    *(uint8_t*)0x7fff001fef1c = 0xff;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x1f;
    *(uint8_t*)0x7fff001fef19 = 0xef;
    *(uint64_t*)0x7fff001fef18 = v8777;

    // 0x1817532c7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001feeb7 = t473;
    *(uint8_t*)0x7fff001feeb6 = t474;
    *(uint8_t*)0x7fff001feeb5 = t475;
    *(uint8_t*)0x7fff001feeb4 = t476;
    *(uint8_t*)0x7fff001feeb3 = t477;
    *(uint8_t*)0x7fff001feeb2 = t478;
    *(uint8_t*)0x7fff001feeb1 = t479;
    *(uint64_t*)0x7fff001feeb0 = v9052;

    // 0x1817532d3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x1;
    *(uint8_t*)0x7fff001fee6b = 0x7f;
    *(uint8_t*)0x7fff001fee6a = 0xff;
    *(uint8_t*)0x7fff001fee69 = 0xb6;
    *(uint64_t*)0x7fff001fee68 = v9065;

    // 0x1817532df: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fef47 = t480;
    *(uint8_t*)0x7fff001fef46 = t481;
    *(uint8_t*)0x7fff001fef45 = t482;
    *(uint8_t*)0x7fff001fef44 = t483;
    *(uint8_t*)0x7fff001fef43 = t484;
    *(uint8_t*)0x7fff001fef42 = t485;
    *(uint8_t*)0x7fff001fef41 = t486;
    *(uint64_t*)0x7fff001fef40 = v9078;

    // 0x1817532eb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v9091;

    // 0x1817532fa: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001feea7 = t494;
    *(uint8_t*)0x7fff001feea6 = t495;
    *(uint8_t*)0x7fff001feea5 = t496;
    *(uint8_t*)0x7fff001feea4 = t497;
    *(uint8_t*)0x7fff001feea3 = t498;
    *(uint8_t*)0x7fff001feea2 = t499;
    *(uint8_t*)0x7fff001feea1 = t500;
    *(uint64_t*)0x7fff001feea0 = v9104;

    // 0x181753321: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v9123;

    // 0x181753330: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v9136;

    // 0x18175333f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fee77 = 0xd5;
    *(uint8_t*)0x7fff001fee76 = 0x11;
    *(uint8_t*)0x7fff001fee75 = 0x9c;
    *(uint8_t*)0x7fff001fee74 = 0xf6;
    *(uint8_t*)0x7fff001fee73 = 0xb8;
    *(uint8_t*)0x7fff001fee72 = 0xf7;
    *(uint8_t*)0x7fff001fee71 = 0x7f;
    *(uint64_t*)0x7fff001fee70 = v9149;

    // 0x18175334e: movdqu xmmword ptr [rax + r14], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x1a315b6058c0b1ee;

    // 0x18175336f: cmp rcx, rax
    *(bytes<0>*)<sym> = t501;

    // 0x181753372: adc r14d, 0
    *(bytes<0>*)<sym> = t502;

    // 0x181753380: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fef97 = t503;
    *(uint8_t*)0x7fff001fef96 = t504;
    *(uint8_t*)0x7fff001fef95 = t505;
    *(uint8_t*)0x7fff001fef94 = t506;
    *(uint8_t*)0x7fff001fef93 = t507;
    *(uint8_t*)0x7fff001fef92 = t508;
    *(uint8_t*)0x7fff001fef91 = t509;
    *(uint64_t*)0x7fff001fef90 = v9234;

    // 0x18175339e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fefa8 = v9265;

    // 0x1817533af: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v9296;

    // 0x1817533c2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xac4eb848c97d5b23;

    // 0x1817533c8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9330;

    // 0x1817533db: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xac4eb848c97d5b24;

    // 0x1817533e4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v9360;

    // 0x1817533ff: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v9119;

    // 0x181753419: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v9162;

    // 0x181753429: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v9445;

    // 0x181753504: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9514;

    // 0x18175353e: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fef88 = v9776;

    // 0x181753585: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc83b734a9f693b9;

    // 0x1817535b7: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9926;

    // 0x1817535f8: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v9311;

    // 0x181753601: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fef68 = v10023;

    // 0x181753629: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001feee7 = 0xb6;
    *(uint8_t*)0x7fff001feee6 = 0xe;
    *(uint8_t*)0x7fff001feee5 = 0x32;
    *(uint8_t*)0x7fff001feee4 = 0xe;
    *(uint8_t*)0x7fff001feee3 = 0x7a;
    *(uint8_t*)0x7fff001feee2 = 0x61;
    *(uint8_t*)0x7fff001feee1 = 0xd5;
    *(uint64_t*)0x7fff001feee0 = v10071;

    // 0x181753634: mov dword ptr [rbp - 0x6c], r14d
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint32_t*)0x7fff001fef54 = 0x0;

    // 0x181753679: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001feeef = 0x3e;
    *(uint8_t*)0x7fff001feeee = 0x10;
    *(uint8_t*)0x7fff001feeed = 0x2a;
    *(uint8_t*)0x7fff001feeec = 0x52;
    *(uint8_t*)0x7fff001feeeb = 0x39;
    *(uint8_t*)0x7fff001feeea = 0x9b;
    *(uint8_t*)0x7fff001feee9 = 0x34;
    *(uint64_t*)0x7fff001feee8 = v10167;

    // 0x181753686: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10185;

    // 0x18175369d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fef60 = v10102;

    // 0x1817536dd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001feef7 = 0x7c;
    *(uint8_t*)0x7fff001feef6 = 0xdd;
    *(uint8_t*)0x7fff001feef5 = 0xd5;
    *(uint8_t*)0x7fff001feef4 = 0x65;
    *(uint8_t*)0x7fff001feef3 = 0x10;
    *(uint8_t*)0x7fff001feef2 = 0xb0;
    *(uint8_t*)0x7fff001feef1 = 0x30;
    *(uint64_t*)0x7fff001feef0 = v10298;

    // 0x1817536e9: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint32_t*)0x7fff001fef58 = 0x0;

    // 0x181753731: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fef98 = v10411;

    // 0x181753748: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd530ae67bd69b706;

    // 0x18175383e: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fef87 = 0x78;
    *(uint8_t*)0x7fff001fef86 = 0x32;
    *(uint8_t*)0x7fff001fef85 = 0xaa;
    *(uint8_t*)0x7fff001fef84 = 0xa9;
    *(uint8_t*)0x7fff001fef83 = 0x4;
    *(uint8_t*)0x7fff001fef82 = 0x93;
    *(uint8_t*)0x7fff001fef81 = 0x22;
    *(uint64_t*)0x7fff001fef80 = v10442;

    // 0x181753845: mov dword ptr [rbp - 0x64], r12d
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint32_t*)0x7fff001fef5c = 0x0;

    // 0x181753859: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v10762;

    // 0x181753898: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001feebf = t517;
    *(uint8_t*)0x7fff001feebe = t518;
    *(uint8_t*)0x7fff001feebd = t519;
    *(uint8_t*)0x7fff001feebc = t520;
    *(uint8_t*)0x7fff001feebb = t521;
    *(uint8_t*)0x7fff001feeba = t522;
    *(uint8_t*)0x7fff001feeb9 = t523;
    *(uint64_t*)0x7fff001feeb8 = v10844;

    // 0x181753917: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10994;

    // 0x181753929: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fefa0 = v11025;

    // 0x181753941: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v11050;

    // 0x181753956: cmp r10, rcx
    *(bytes<0>*)<sym> = t524;

    // 0x181753959: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fefbf = t525;
    *(uint8_t*)0x7fff001fefbf = t525;

    // 0x18175398e: mov qword ptr [r13 + r12], rcx
    *(uint8_t*)0x7fff001fee57 = 0x1d;
    *(uint8_t*)0x7fff001fee56 = 0xd5;
    *(uint8_t*)0x7fff001fee55 = 0xa6;
    *(uint8_t*)0x7fff001fee54 = 0x5f;
    *(uint8_t*)0x7fff001fee53 = 0x76;
    *(uint8_t*)0x7fff001fee52 = 0xc1;
    *(uint8_t*)0x7fff001fee51 = 0x35;
    *(uint64_t*)0x7fff001fee50 = v11128;

    // 0x1817539a7: cmp rbx, rax
    *(bytes<0>*)<sym> = t526;

    // 0x1817539ae: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fefbd = t527;
    *(uint8_t*)0x7fff001fefbd = t527;

    // 0x1817539eb: cmp rbx, rax
    *(bytes<0>*)<sym> = t528;

    // 0x181753a01: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fefbe = t529;
    *(uint8_t*)0x7fff001fefbe = t529;

    // 0x181753a31: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fef8f = t530;
    *(uint8_t*)0x7fff001fef8e = t531;
    *(uint8_t*)0x7fff001fef8d = t532;
    *(uint8_t*)0x7fff001fef8c = t533;
    *(uint8_t*)0x7fff001fef8b = t534;
    *(uint8_t*)0x7fff001fef8a = t535;
    *(uint8_t*)0x7fff001fef89 = t536;
    *(uint64_t*)0x7fff001fef88 = v11308;

    // 0x181753a51: mov ecx, r12d
    *(bytes<0>*)<sym> = t537;

    // 0x181753a5a: movzx r12d, cl
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x181753a69: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11393;

    // 0x181753ab1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11492;

    // 0x181753ab8: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fefaf = 0x58;
    *(uint8_t*)0x7fff001fefae = 0xc9;
    *(uint8_t*)0x7fff001fefad = 0xc7;
    *(uint8_t*)0x7fff001fefac = 0x16;
    *(uint8_t*)0x7fff001fefab = 0x69;
    *(uint8_t*)0x7fff001fefaa = 0xe0;
    *(uint8_t*)0x7fff001fefa9 = 0xa1;
    *(uint64_t*)0x7fff001fefa8 = v11511;

    // 0x181753b2d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v11638;

    // 0x181753b31: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11575;

    // 0x181753b3c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11671;

    // 0x181753b5a: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v11727;

    // 0x181753c30: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181753c38: cmp rdx, rsi
    *(bytes<0>*)<sym> = v11972;

    // 0x181753c86: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffff1;

    // 0x181753c8d: cmp r13d, esi
    *(bytes<0>*)<sym> = 0xfffffff1;

    // 0x181753cab: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181753cbf: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181753d39: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fefdf = 0x58;
    *(uint8_t*)0x7fff001fefde = 0xc9;
    *(uint8_t*)0x7fff001fefdd = 0xc7;
    *(uint8_t*)0x7fff001fefdc = 0x16;
    *(uint8_t*)0x7fff001fefdb = 0x69;
    *(uint8_t*)0x7fff001fefda = 0xe0;
    *(uint8_t*)0x7fff001fefd9 = 0xa1;
    *(uint64_t*)0x7fff001fefd8 = v12420;

    // 0x181753d40: mov qword ptr [r8 + 8], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v12435;

    // 0x181753d44: mov qword ptr [r8 + 0x38], r11
    *(uint8_t*)0x7fff001ff017 = t540;
    *(uint8_t*)0x7fff001ff016 = t541;
    *(uint8_t*)0x7fff001ff015 = t542;
    *(uint8_t*)0x7fff001ff014 = t543;
    *(uint8_t*)0x7fff001ff013 = t544;
    *(uint8_t*)0x7fff001ff012 = t545;
    *(uint8_t*)0x7fff001ff011 = t546;
    *(uint64_t*)0x7fff001ff010 = v11775;

    // 0x181753d48: mov qword ptr [r8 + 0x78], r14
    *(uint8_t*)0x7fff001ff057 = t547;
    *(uint8_t*)0x7fff001ff056 = t548;
    *(uint8_t*)0x7fff001ff055 = t549;
    *(uint8_t*)0x7fff001ff054 = t550;
    *(uint8_t*)0x7fff001ff053 = t551;
    *(uint8_t*)0x7fff001ff052 = t552;
    *(uint8_t*)0x7fff001ff051 = t553;
    *(uint64_t*)0x7fff001ff050 = v11914;

    // 0x181753d4c: mov qword ptr [r8 + 0x80], r15
    *(uint8_t*)0x7fff001ff05f = t554;
    *(uint8_t*)0x7fff001ff05e = t555;
    *(uint8_t*)0x7fff001ff05d = t556;
    *(uint8_t*)0x7fff001ff05c = t557;
    *(uint8_t*)0x7fff001ff05b = t558;
    *(uint8_t*)0x7fff001ff05a = t559;
    *(uint8_t*)0x7fff001ff059 = t560;
    *(uint64_t*)0x7fff001ff058 = v12373;

    // 0x181753d92: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v12544;

    // 0x181753e71: mov qword ptr [r13 + 0xa0], r12
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v12563;

    // 0x181753eb1: movzx eax, al
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x181753eb4: or eax, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x181753ee2: mov qword ptr [r13 + 0xb8], rcx
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint64_t*)0x7fff001ff090 = v12522;

    // 0x181753ef3: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v12974;

    // 0x181753f00: mov qword ptr [r13 + 0x180], rsi
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint64_t*)0x7fff001ff158 = v12987;

    // 0x181753f07: mov qword ptr [r13 + 0x188], r9
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint64_t*)0x7fff001ff160 = v12995;

    // 0x181753fb5: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001ff177 = 0x39;
    *(uint8_t*)0x7fff001ff176 = 0x50;
    *(uint8_t*)0x7fff001ff175 = 0x6c;
    *(uint8_t*)0x7fff001ff174 = 0x7;
    *(uint8_t*)0x7fff001ff173 = 0x99;
    *(uint8_t*)0x7fff001ff172 = 0x1e;
    *(uint8_t*)0x7fff001ff171 = 0x33;
    *(uint64_t*)0x7fff001ff170 = v13162;

    // 0x18175400f: mov qword ptr [r13 + 0x1a0], r9
    *(uint8_t*)0x7fff001ff17f = 0xd5;
    *(uint8_t*)0x7fff001ff17e = 0x11;
    *(uint8_t*)0x7fff001ff17d = 0x9c;
    *(uint8_t*)0x7fff001ff17c = 0xf6;
    *(uint8_t*)0x7fff001ff17b = 0xb8;
    *(uint8_t*)0x7fff001ff17a = 0xf7;
    *(uint8_t*)0x7fff001ff179 = 0x7f;
    *(uint64_t*)0x7fff001ff178 = v13265;

    // 0x18175401d: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff187 = t564;
    *(uint8_t*)0x7fff001ff186 = t565;
    *(uint8_t*)0x7fff001ff185 = t566;
    *(uint8_t*)0x7fff001ff184 = t567;
    *(uint8_t*)0x7fff001ff183 = t568;
    *(uint8_t*)0x7fff001ff182 = t569;
    *(uint8_t*)0x7fff001ff181 = t570;
    *(uint64_t*)0x7fff001ff180 = v13284;

    // 0x1803c3fa9: call 0x180390039
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x3c;
    *(uint8_t*)0x7fff001fefd1 = 0x3f;
    *(uint64_t*)0x7fff001fefd0 = 0x1803c3fae;
```
