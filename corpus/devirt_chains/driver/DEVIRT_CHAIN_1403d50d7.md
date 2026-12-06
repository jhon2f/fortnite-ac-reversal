# Devirtualized pseudocode — chain driver_1403d50d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d50d7` |
| seed | `0xc06af8fbaca82669` |
| insns_emulated | `3402` |
| expected_insns | `928` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x433b84e8cca42b4b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 944 |
| raw mem_writes | 5886 |
| stmts after lifting | 2236 |
| constant-only writes before fold | 1150 |
| constant-only writes after fold  | 1150 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 575 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.00 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x600000000400
   rdx = 0x2e9a9cb37f7af5bb
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x433b84e8cca42b4d
```

## CSE common sub-expressions

```
    t1 = (v3141 & v3126)
    t2 = (0x1c + v2831)
    t3 = (v3150 & v3126)
    t4 = (v3128 >> 0x23)
    t5 = zext<?>(v3174)
    t6 = (v3175 << 0x23)
    t7 = (v3183 | v3152)
    t8 = (v2907 - v3190)
    t9 = (v4460 ^ v4456)
   t10 = (v4462 * v4456)
   t11 = (v4473 >> 0x3c)
   t12 = (v4482 >> 0x20)
   t13 = (v4484 >> (zext<64>(extract<7:0>(v4475)) & 0x3f))
   t14 = (v4491 ^ v4469)
   t15 = (v4518 * v4456)
   t16 = (v4531 ^ v4529)
   t17 = (v4533 * v4529)
   t18 = (v4544 >> 0x3c)
   t19 = (v4553 >> 0x20)
   t20 = (v4555 >> (zext<64>(extract<7:0>(v4546)) & 0x3f))
   t21 = (v4562 ^ v4540)
   t22 = (v4569 * v4529)
   t23 = (v4576 ^ v4525)
   t24 = (v4587 ^ v4580)
   t25 = (v4611 ^ v4609)
   t26 = (v4613 * v4609)
   t27 = (v4624 >> 0x3c)
   t28 = (v4633 >> 0x20)
   t29 = (v4635 >> (zext<64>(extract<7:0>(v4626)) & 0x3f))
   t30 = (v4642 ^ v4620)
   t31 = (v4649 * v4609)
   t32 = (v4656 ^ v4525)
   t33 = (v4669 ^ v4667)
   t34 = (v4671 * v4667)
   t35 = (v4682 >> 0x3c)
   t36 = (v4691 >> 0x20)
   t37 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t38 = (v4707 ^ v4660)
   t39 = (v4700 ^ v4678)
   t40 = (v4727 * v4667)
   t41 = (v4734 ^ v4525)
   t42 = (v4745 ^ v4738)
   t43 = (v4820 | v4596)
   t44 = (v4822 | v4754)
   t45 = concat(0x0, ((v4834 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4840)
   t47 = (v4863 ^ v4861)
   t48 = (v4865 * v4861)
   t49 = (v4876 >> 0x3c)
   t50 = (v4885 >> 0x20)
   t51 = (v4887 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
   t52 = (v4894 ^ v4872)
   t53 = (v4901 * v4861)
   t54 = (v4908 ^ v4525)
   t55 = (v4912 - v4919)
   t56 = (v4935 + v4927)
   t57 = (v4937 * v4848)
   t58 = (v4951 ^ v4949)
   t59 = (v4953 * v4949)
   t60 = (v4964 >> 0x3c)
   t61 = (v4973 >> 0x20)
   t62 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t63 = (v4945 + v4919)
   t64 = (v4982 ^ v4960)
   t65 = (v4997 * v4949)
   t66 = (v5010 ^ v5008)
   t67 = (v5012 * v5008)
   t68 = (v5023 >> 0x3c)
   t69 = (v5032 >> 0x20)
   t70 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t71 = (v5041 ^ v5019)
   t72 = (v5048 * v5008)
   t73 = (v5055 ^ v5004)
   t74 = (v5066 ^ v5059)
   t75 = (v5077 ^ v5075)
   t76 = (v5079 * v5075)
   t77 = (v5090 >> 0x3c)
   t78 = (v5099 >> 0x20)
   t79 = (v5101 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
   t80 = (v5108 ^ v5086)
   t81 = (v5115 * v5075)
   t82 = (v5122 ^ v5004)
   t83 = (v5135 ^ v5133)
   t84 = (v5137 * v5133)
   t85 = (v5148 >> 0x3c)
   t86 = (v5157 >> 0x20)
   t87 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t88 = (v5173 ^ v5126)
   t89 = (v5175 | v5068)
   t90 = (v5166 ^ v5144)
   t91 = (v5189 * v5133)
   t92 = (v5196 ^ v5004)
   t93 = (v5207 ^ v5200)
   t94 = (v5227 - v4989)
   t95 = (v5209 | v5182)
   t96 = concat(0x0, ((v5266 == 1) ? 0x1 : 0x0))
   t97 = (v5272 ^ v5270)
   t98 = (v5274 * v5270)
   t99 = (v5285 >> 0x3c)
  t100 = (v5294 >> 0x20)
  t101 = (v5296 >> (zext<64>(extract<7:0>(v5287)) & 0x3f))
  t102 = zext<?>(v5310)
  t103 = (v5303 ^ v5281)
  t104 = (v5329 * v5270)
  t105 = (v5336 ^ v5004)
  t106 = (v5358 - v4989)
  t107 = (v5360 - v5250)
  t108 = (v5376 + v5368)
  t109 = (v5378 * v5311)
  t110 = (v5250 + v5658)
  t111 = (v5662 + v4989)
  t112 = (v5672 - v5664)
  t113 = (v5786 - v4989)
  t114 = (v5788 - v5250)
  t115 = (v5796 - v5658)
  t116 = (v5804 - v5695)
  t117 = (v5820 + v5812)
  t118 = (v5664 + v2805)
  t119 = (v5830 + v5695)
  t120 = (v5846 + v5838)
  t121 = (v5879 - v4252)
  t122 = (v5881 + v5889)
  t123 = (v5899 & v4458)
  t124 = (v5903 + v5903)
  t125 = (v5918 + v4458)
  t126 = (v5920 - v5910)
  t127 = concat(extract<63:8>(v5910), 0x0)
  t128 = concat(extract<63:8>(v5910), 0x74)
  t129 = (v5965 * v5891)
  t130 = (v5973 & v5971)
  t131 = (v5928 & v5971)
  t132 = (v4458 >> 0x22)
  t133 = (v6007 >> 0x21)
  t134 = zext<?>(v6016)
  t135 = zext<?>(v6032)
  t136 = zext<?>(v6035)
  t137 = (v5930 & v5971)
  t138 = zext<?>(v6059)
  t139 = (v6087 + v6044)
  t140 = zext<?>(v6103)
  t141 = (v6104 << 0x22)
  t142 = (v6095 + v6112)
  t143 = (v6119 - v5967)
  t144 = (v5891 - v5967)
  t145 = (v5967 + v4273)
  t146 = (v6135 - v6153)
  t147 = (v6143 + v6153)
  t148 = (v6185 - v6187)
  t149 = (v5958 * v6189)
  t150 = (v6201 - v6187)
  t151 = (v6187 + v6197)
  t152 = (v6203 - v6197)
  t153 = (v6189 - v6197)
  t154 = (v6211 + v6235)
  t155 = (v6227 - v6235)
  t156 = (v6293 | v4788)
  t157 = (v6304 * v6306)
  t158 = (v6312 | v6327)
  t159 = (v6336 * v6306)
  t160 = (v6344 * v6342)
  t161 = (v6346 + v6308)
  t162 = (v6338 * v6302)
  t163 = (v6362 * v6306)
  t164 = (v6364 * v6342)
  t165 = (v6366 + v6358)
  t166 = (v6370 + v6358)
  t167 = (v6374 * v5956)
  t168 = (v6350 + v6392)
  t169 = (v6382 - v6392)
  t170 = (v6421 + v6396)
  t171 = (v6566 | v5956)
  t172 = (v6558 * v6568)
  t173 = (v6575 + v6550)
  t174 = (v6587 | v4589)
  t175 = (v6596 - v6598)
  t176 = (v6589 | v4709)
  t177 = concat(extract<63:8>(v6665), ((v6624 == 0) ? 0x1 : 0x0))
  t178 = concat(extract<63:8>(v6665), (((v6624 == 0) ? 0x1 : 0x0) & 0x74))
  t179 = zext<?>(v6706)
  t180 = (v6707 | v6544)
  t181 = (v6709 | v6568)
  t182 = (v6716 * v6600)
  t183 = (v6723 + v6598)
  t184 = (v6849 & v5901)
  t185 = (v6851 + v6851)
  t186 = (v5901 + v6866)
  t187 = (v6868 - v6858)
  t188 = (v6882 * v6884)
  t189 = (v6894 * v6884)
  t190 = (v6907 * v6905)
  t191 = (v6913 * v6884)
  t192 = (v6870 & v6919)
  t193 = (v5901 >> 0x23)
  t194 = zext<?>(v6937)
  t195 = zext<?>(v6953)
  t196 = (v6872 & v6919)
  t197 = zext<?>(v6977)
  t198 = (v6901 * v6880)
  t199 = zext<?>(v6990)
  t200 = (v6991 << 0x23)
  t201 = (v6999 + v6962)
  t202 = (v6884 * v6905)
  t203 = (v6915 + v6986)
  t204 = (v7006 + v7018)
  t205 = (v6986 - v7036)
  t206 = (v7040 + v7014)
  t207 = (v7018 + v3070)
  t208 = (v6909 + v6886)
  t209 = (v7056 - v7036)
  t210 = (v7064 + v7036)
  t211 = (v7088 * v7090)
  t212 = (v7072 - v7092)
  t213 = (v7048 - v7092)
  t214 = (v7080 + v7092)
  t215 = (v7104 - v7122)
  t216 = (v7112 + v7122)
  t217 = (v7193 + v7185)
  t218 = (v7195 * v7090)
  t219 = (v7209 - v7203)
  t220 = (v7227 + v7225)
  t221 = (v7237 + v7203)
  t222 = (v7253 + v7245)
  t223 = (v7300 * v6295)
  t224 = -(v7308)
  t225 = (v7320 + v7312)
  t226 = (v7312 - v7330)
  t227 = (v7342 + v7334)
  t228 = (v7344 * v7090)
  t229 = (v7334 - v7352)
  t230 = (v7364 + v7356)
  t231 = (v7356 - v7374)
  t232 = (v7386 + v7378)
  t233 = (v7400 + v7308)
  t234 = (v7408 + v7330)
  t235 = (v7416 + v7352)
  t236 = (v7424 + v7374)
  t237 = (v7448 + v7440)
  t238 = (v7450 + v5860)
  t239 = (v7658 * v7656)
  t240 = (v7664 >> 0x20)
  t241 = (v7673 >> 0x3c)
  t242 = (v7666 >> (zext<64>(extract<7:0>(v7675)) & 0x3f))
  t243 = (v7682 ^ v7660)
  t244 = (v7689 * v7656)
  t245 = (v7696 ^ v7654)
  t246 = (v7709 * v7700)
  t247 = (v7715 ^ v7711)
  t248 = (v7734 * v7700)
  t249 = (v7740 ^ v7736)
  t250 = (v7751 * v7700)
  t251 = (v7757 ^ v7753)
  t252 = (v7766 * v7700)
  t253 = -(v7768)
  t254 = (v7800 * v7700)
  t255 = (v7806 ^ v7802)
  t256 = zext<?>(v7822)
  t257 = concat(extract<63:8>(v7823), (extract<7:0>(v7822) ^ 0x20))
  t258 = (v7843 * v7700)
  t259 = (v7849 ^ v7845)
  t260 = (v7858 & v7851)
  t261 = (v7867 + 0x4)
  t262 = (v7893 * v7700)
  t263 = (v7654 ^ v7899)
  t264 = (v7901 ^ v7895)
  t265 = (v7915 * v7700)
  t266 = (v7921 - v7917)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2050)
  t275 = extract<55:48>(v2050)
  t276 = extract<47:40>(v2050)
  t277 = extract<39:32>(v2050)
  t278 = extract<31:24>(v2050)
  t279 = extract<23:16>(v2050)
  t280 = extract<15:8>(v2050)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2051)
  t303 = extract<55:48>(v2051)
  t304 = extract<47:40>(v2051)
  t305 = extract<39:32>(v2051)
  t306 = extract<31:24>(v2051)
  t307 = extract<23:16>(v2051)
  t308 = extract<15:8>(v2051)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = extract<63:56>(v2403)
  t331 = extract<55:48>(v2403)
  t332 = extract<47:40>(v2403)
  t333 = extract<39:32>(v2403)
  t334 = extract<31:24>(v2403)
  t335 = extract<23:16>(v2403)
  t336 = extract<15:8>(v2403)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = extract<63:56>(v2818)
  t352 = extract<55:48>(v2818)
  t353 = extract<47:40>(v2818)
  t354 = extract<39:32>(v2818)
  t355 = extract<31:24>(v2818)
  t356 = extract<23:16>(v2818)
  t357 = extract<15:8>(v2818)
  t358 = extract<63:56>(v2992)
  t359 = extract<55:48>(v2992)
  t360 = extract<47:40>(v2992)
  t361 = extract<39:32>(v2992)
  t362 = extract<31:24>(v2992)
  t363 = extract<23:16>(v2992)
  t364 = extract<15:8>(v2992)
  t365 = extract<63:56>(v3018)
  t366 = extract<55:48>(v3018)
  t367 = extract<47:40>(v3018)
  t368 = extract<39:32>(v3018)
  t369 = extract<31:24>(v3018)
  t370 = extract<23:16>(v3018)
  t371 = extract<15:8>(v3018)
  t372 = extract<63:56>(v3044)
  t373 = extract<55:48>(v3044)
  t374 = extract<47:40>(v3044)
  t375 = extract<39:32>(v3044)
  t376 = extract<31:24>(v3044)
  t377 = extract<23:16>(v3044)
  t378 = extract<15:8>(v3044)
  t379 = extract<63:56>(v3070)
  t380 = extract<55:48>(v3070)
  t381 = extract<47:40>(v3070)
  t382 = extract<39:32>(v3070)
  t383 = extract<31:24>(v3070)
  t384 = extract<23:16>(v3070)
  t385 = extract<15:8>(v3070)
  t386 = extract<63:56>(v3083)
  t387 = extract<55:48>(v3083)
  t388 = extract<47:40>(v3083)
  t389 = extract<39:32>(v3083)
  t390 = extract<31:24>(v3083)
  t391 = extract<23:16>(v3083)
  t392 = extract<15:8>(v3083)
  t393 = extract<63:56>(v3096)
  t394 = extract<55:48>(v3096)
  t395 = extract<47:40>(v3096)
  t396 = extract<39:32>(v3096)
  t397 = extract<31:24>(v3096)
  t398 = extract<23:16>(v3096)
  t399 = extract<15:8>(v3096)
  t400 = extract<63:56>(v2831)
  t401 = extract<55:48>(v2831)
  t402 = extract<47:40>(v2831)
  t403 = extract<39:32>(v2831)
  t404 = extract<31:24>(v2831)
  t405 = extract<23:16>(v2831)
  t406 = extract<15:8>(v2831)
  t407 = (v3152 - v3143)
  t408 = (extract<31:0>(v3159) + zext<?>(v3168))
  t409 = extract<63:56>(v3205)
  t410 = extract<55:48>(v3205)
  t411 = extract<47:40>(v3205)
  t412 = extract<39:32>(v3205)
  t413 = extract<31:24>(v3205)
  t414 = extract<23:16>(v3205)
  t415 = extract<15:8>(v3205)
  t416 = extract<63:56>(v4349)
  t417 = extract<55:48>(v4349)
  t418 = extract<47:40>(v4349)
  t419 = extract<39:32>(v4349)
  t420 = extract<31:24>(v4349)
  t421 = extract<23:16>(v4349)
  t422 = extract<15:8>(v4349)
  t423 = extract<63:56>(v4589)
  t424 = extract<55:48>(v4589)
  t425 = extract<47:40>(v4589)
  t426 = extract<39:32>(v4589)
  t427 = extract<31:24>(v4589)
  t428 = extract<23:16>(v4589)
  t429 = extract<15:8>(v4589)
  t430 = extract<63:56>(v4709)
  t431 = extract<55:48>(v4709)
  t432 = extract<47:40>(v4709)
  t433 = extract<39:32>(v4709)
  t434 = extract<31:24>(v4709)
  t435 = extract<23:16>(v4709)
  t436 = extract<15:8>(v4709)
  t437 = extract<63:56>(v4747)
  t438 = extract<55:48>(v4747)
  t439 = extract<47:40>(v4747)
  t440 = extract<39:32>(v4747)
  t441 = extract<31:24>(v4747)
  t442 = extract<23:16>(v4747)
  t443 = extract<15:8>(v4747)
  t444 = (extract<31:0>(v4838) & 0x1)
  t445 = extract<63:56>(v4841)
  t446 = extract<55:48>(v4841)
  t447 = extract<47:40>(v4841)
  t448 = extract<39:32>(v4841)
  t449 = extract<31:24>(v4840)
  t450 = extract<23:16>(v4840)
  t451 = extract<15:8>(v4840)
  t452 = (extract<31:0>(v5268) & 0x1)
  t453 = extract<63:56>(v5311)
  t454 = extract<55:48>(v5311)
  t455 = extract<47:40>(v5311)
  t456 = extract<39:32>(v5311)
  t457 = extract<31:24>(v5310)
  t458 = extract<23:16>(v5310)
  t459 = extract<15:8>(v5310)
  t460 = extract<63:56>(v5340)
  t461 = extract<55:48>(v5340)
  t462 = extract<47:40>(v5340)
  t463 = extract<39:32>(v5340)
  t464 = extract<31:24>(v5340)
  t465 = extract<23:16>(v5340)
  t466 = extract<15:8>(v5340)
  t467 = extract<63:56>(v5860)
  t468 = extract<55:48>(v5860)
  t469 = extract<47:40>(v5860)
  t470 = extract<39:32>(v5860)
  t471 = extract<31:24>(v5860)
  t472 = extract<23:16>(v5860)
  t473 = extract<15:8>(v5860)
  t474 = extract<63:56>(v5989)
  t475 = extract<55:48>(v5989)
  t476 = extract<47:40>(v5989)
  t477 = extract<39:32>(v5989)
  t478 = extract<31:24>(v5989)
  t479 = extract<23:16>(v5989)
  t480 = extract<15:8>(v5989)
  t481 = (extract<31:0>(v6009) & 0x2e8df28b)
  t482 = (v5982 - v5975)
  t483 = extract<31:0>(v5989)
  t484 = (v6032 + zext<?>(v6026))
  t485 = (v5982 - v6044)
  t486 = (v6035 - (v6016 + zext<?>(v6053)))
  t487 = (v6059 + 0x1746f945)
  t488 = extract<63:56>(v6274)
  t489 = extract<55:48>(v6274)
  t490 = extract<47:40>(v6274)
  t491 = extract<39:32>(v6274)
  t492 = extract<31:24>(v6274)
  t493 = extract<23:16>(v6274)
  t494 = extract<15:8>(v6274)
  t495 = extract<63:56>(v6295)
  t496 = extract<55:48>(v6295)
  t497 = extract<47:40>(v6295)
  t498 = extract<39:32>(v6295)
  t499 = extract<31:24>(v6295)
  t500 = extract<23:16>(v6295)
  t501 = extract<15:8>(v6295)
  t502 = extract<63:56>(v6425)
  t503 = extract<55:48>(v6425)
  t504 = extract<47:40>(v6425)
  t505 = extract<39:32>(v6425)
  t506 = extract<31:24>(v6425)
  t507 = extract<23:16>(v6425)
  t508 = extract<15:8>(v6425)
  t509 = extract<63:56>(v6628)
  t510 = extract<55:48>(v6628)
  t511 = extract<47:40>(v6628)
  t512 = extract<39:32>(v6628)
  t513 = extract<31:24>(v6628)
  t514 = extract<23:16>(v6628)
  t515 = extract<15:8>(v6628)
  t516 = extract<63:56>(v6177)
  t517 = extract<55:48>(v6177)
  t518 = extract<47:40>(v6177)
  t519 = extract<39:32>(v6177)
  t520 = extract<31:24>(v6177)
  t521 = extract<23:16>(v6177)
  t522 = extract<15:8>(v6177)
  t523 = extract<63:56>(v6652)
  t524 = extract<55:48>(v6652)
  t525 = extract<47:40>(v6652)
  t526 = extract<39:32>(v6652)
  t527 = extract<31:24>(v6652)
  t528 = extract<23:16>(v6652)
  t529 = extract<15:8>(v6652)
  t530 = extract<63:56>(v6665)
  t531 = extract<55:48>(v6665)
  t532 = extract<47:40>(v6665)
  t533 = extract<39:32>(v6665)
  t534 = extract<31:24>(v6665)
  t535 = extract<23:16>(v6665)
  t536 = extract<15:8>(v6665)
  t537 = extract<63:56>(v6579)
  t538 = extract<55:48>(v6579)
  t539 = extract<47:40>(v6579)
  t540 = extract<39:32>(v6579)
  t541 = extract<31:24>(v6579)
  t542 = extract<23:16>(v6579)
  t543 = extract<15:8>(v6579)
  t544 = (((v6624 == 0) ? 0x1 : 0x0) & 0x74)
  t545 = zext<?>(v6705)
  t546 = extract<63:56>(v6727)
  t547 = extract<55:48>(v6727)
  t548 = extract<47:40>(v6727)
  t549 = extract<39:32>(v6727)
  t550 = extract<31:24>(v6727)
  t551 = extract<23:16>(v6727)
  t552 = extract<15:8>(v6727)
  t553 = (extract<31:0>(v6935) & 0x112d85b9)
  t554 = (v6921 - v6866)
  t555 = (extract<31:0>(v6928) + zext<?>(v6947))
  t556 = (v6921 - v6962)
  t557 = (v6953 - (v6937 + zext<?>(v6971)))
  t558 = (v6977 + 0x1896c2dc)
  t559 = extract<63:56>(v7148)
  t560 = extract<55:48>(v7148)
  t561 = extract<47:40>(v7148)
  t562 = extract<39:32>(v7148)
  t563 = extract<31:24>(v7148)
  t564 = extract<23:16>(v7148)
  t565 = extract<15:8>(v7148)
  t566 = extract<63:56>(v7267)
  t567 = extract<55:48>(v7267)
  t568 = extract<47:40>(v7267)
  t569 = extract<39:32>(v7267)
  t570 = extract<31:24>(v7267)
  t571 = extract<23:16>(v7267)
  t572 = extract<15:8>(v7267)
  t573 = extract<63:56>(v7528)
  t574 = extract<55:48>(v7528)
  t575 = extract<47:40>(v7528)
  t576 = extract<39:32>(v7528)
  t577 = extract<31:24>(v7528)
  t578 = extract<23:16>(v7528)
  t579 = extract<15:8>(v7528)
  t580 = extract<63:56>(v7504)
  t581 = extract<55:48>(v7504)
  t582 = extract<47:40>(v7504)
  t583 = extract<39:32>(v7504)
  t584 = extract<31:24>(v7504)
  t585 = extract<23:16>(v7504)
  t586 = extract<15:8>(v7504)
  t587 = extract<63:56>(v7512)
  t588 = extract<55:48>(v7512)
  t589 = extract<47:40>(v7512)
  t590 = extract<39:32>(v7512)
  t591 = extract<31:24>(v7512)
  t592 = extract<23:16>(v7512)
  t593 = extract<15:8>(v7512)
  t594 = extract<63:56>(v7544)
  t595 = extract<55:48>(v7544)
  t596 = extract<47:40>(v7544)
  t597 = extract<39:32>(v7544)
  t598 = extract<31:24>(v7544)
  t599 = extract<23:16>(v7544)
  t600 = extract<15:8>(v7544)
  t601 = extract<63:56>(v7542)
  t602 = extract<55:48>(v7542)
  t603 = extract<47:40>(v7542)
  t604 = extract<39:32>(v7542)
  t605 = extract<31:24>(v7542)
  t606 = extract<23:16>(v7542)
  t607 = extract<15:8>(v7542)
  t608 = extract<63:56>(v7759)
  t609 = extract<55:48>(v7759)
  t610 = extract<47:40>(v7759)
  t611 = extract<39:32>(v7759)
  t612 = extract<31:24>(v7759)
  t613 = extract<23:16>(v7759)
  t614 = extract<15:8>(v7759)
  t615 = (extract<31:0>(v7700) * 0xffffffaa)
  t616 = (vip_ctx_200 + extract<7:0>(v7650))
  t617 = ((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t618 = (((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t619 = ((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t620 = (((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t621 = ((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t622 = (((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t623 = ((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t624 = (((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t625 = ((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t626 = (((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t627 = ((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t628 = (((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t629 = ((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t630 = (((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t631 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t632 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t633 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t634 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t635 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t636 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t637 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t638 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t639 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t640 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t641 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t642 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t643 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t644 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t645 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t646 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t647 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t648 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t649 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t650 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t651 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t652 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t653 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t654 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t655 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t656 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
  t657 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650)) + extract<7:0>(v7650))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141463041: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142964e3b: mov rbp, rsp
    rbp = v2783;

    // 0x142964e45: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142964e50: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142964e59: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142964e5e: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x142964e9a: mov rdi, rdx
    rdi = v2886;

    // 0x142964e9d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142964eb0: mov rdx, rcx
    rdx = v2903;

    // 0x142964eb3: mov r8, rcx
    r8 = v2903;

    // 0x142964ebd: mov rcx, rdx
    rcx = v2909;

    // 0x142964edc: imul rdx, rdi
    rdx = v2940;

    // 0x142964eea: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142964ef9: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142964f08: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142964f14: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142964f20: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142964f3e: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142964f4a: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142964f59: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142964f68: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142964f8f: mov r9, rsi
    r9 = v2831;

    // 0x142964f96: mov rax, rsi
    rax = v2831;

    // 0x142964f99: and rax, rdx
    rax = t1;

    // 0x142964f9c: lea rcx, [rsi + 0x1c]
    rcx = t2;

    // 0x142964fa0: and rcx, rdx
    rcx = t3;

    // 0x142964fa3: shr r9, 0x23
    r9 = t4;

    // 0x142964faa: adc r9d, 0
    r9 = t5;

    // 0x142964fae: shl r9, 0x23
    r9 = t6;

    // 0x142964fb2: or r9, rcx
    r9 = t7;

    // 0x142964fb5: sub r8, r9
    r8 = t8;

    // 0x142964fb8: imul r8, rdi
    r8 = v3197;

    // 0x14296509d: mov r12, qword ptr [rbp - 0x18]
    r12 = v2833;

    // 0x1429650b8: mov rax, qword ptr [rbp - 0x28]
    rax = v3205;

    // 0x1429650d2: mov rbx, rcx
    rbx = v3667;

    // 0x14296510d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2909;

    // 0x14296512b: imul r10, rcx
    r10 = v3730;

    // 0x14296512f: imul rax, rcx
    rax = v3742;

    // 0x142965133: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2890;

    // 0x142965195: imul rsi, rbx
    rsi = v3852;

    // 0x1429651f1: imul rsi, r13
    rsi = v3946;

    // 0x14296521c: mov r9, rsi
    r9 = v4008;

    // 0x14296521f: xor r9, rax
    r9 = v4012;

    // 0x142965226: mov rcx, r9
    rcx = v4023;

    // 0x14296522d: mov r11, r9
    r11 = v4023;

    // 0x142965244: mov rbx, rsi
    rbx = v4008;

    // 0x142965247: xor rbx, r9
    rbx = v4059;

    // 0x14296524e: mov rcx, rbx
    rcx = v4070;

    // 0x142965255: mov r14, rbx
    r14 = v4070;

    // 0x14296526a: mov r15, r14
    r15 = v4110;

    // 0x142965277: mov r9, rsi
    r9 = v4008;

    // 0x14296527a: xor r9, rax
    r9 = v4116;

    // 0x142965281: mov rcx, r9
    rcx = v4127;

    // 0x142965288: mov rbx, r9
    rbx = v4127;

    // 0x1429652b3: mov rbx, rsi
    rbx = v4008;

    // 0x1429652b6: xor rbx, r9
    rbx = v4183;

    // 0x1429652bd: mov rcx, rbx
    rcx = v4194;

    // 0x1429652c4: mov r14, rbx
    r14 = v4194;

    // 0x1429652e5: mov r9, qword ptr [rbp - 0x48]
    r9 = v2890;

    // 0x142965307: imul rdx, r13
    rdx = v3910;

    // 0x14296532f: mov rax, qword ptr [rbp - 0x80]
    rax = v3070;

    // 0x142965345: xor rsi, rax
    rsi = v4364;

    // 0x14296534c: mov rcx, rsi
    rcx = v4373;

    // 0x142965353: mov rdx, rsi
    rdx = v4373;

    // 0x142965367: mov r9, qword ptr [rbp - 0x28]
    r9 = v3804;

    // 0x14296538b: mov r8, rcx
    r8 = v4452;

    // 0x142965398: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2992;

    // 0x14296539f: mov rsi, r10
    rsi = v4458;

    // 0x1429653a2: xor rsi, rax
    rsi = t9;

    // 0x1429653a5: imul rsi, rax
    rsi = t10;

    // 0x1429653a9: mov rcx, rsi
    rcx = v4469;

    // 0x1429653ac: shr rcx, 0x3c
    rcx = t11;

    // 0x1429653b0: mov rdx, rsi
    rdx = v4469;

    // 0x1429653b3: shr rdx, 0x20
    rdx = t12;

    // 0x1429653b7: shr rdx, cl
    rdx = t13;

    // 0x1429653bd: mov r11, r8
    r11 = v4498;

    // 0x1429653c4: xor rdx, rsi
    rdx = t14;

    // 0x1429653c7: imul rdx, rax
    rdx = t15;

    // 0x1429653d5: mov rsi, r10
    rsi = v4458;

    // 0x1429653d8: xor rsi, rax
    rsi = t16;

    // 0x1429653db: imul rsi, rax
    rsi = t17;

    // 0x1429653df: mov rcx, rsi
    rcx = v4540;

    // 0x1429653e2: shr rcx, 0x3c
    rcx = t18;

    // 0x1429653e6: mov r8, rsi
    r8 = v4540;

    // 0x1429653e9: shr r8, 0x20
    r8 = t19;

    // 0x1429653ed: shr r8, cl
    r8 = t20;

    // 0x1429653f0: xor r8, rsi
    r8 = t21;

    // 0x1429653f3: imul r8, rax
    r8 = t22;

    // 0x1429653f7: xor r8, rdx
    r8 = t23;

    // 0x142965404: xor rax, r8
    rax = t24;

    // 0x142965407: mov rbx, rax
    rbx = v4589;

    // 0x14296541b: mov r8, r10
    r8 = v4458;

    // 0x14296541e: xor r8, rsi
    r8 = t25;

    // 0x142965421: imul r8, rsi
    r8 = t26;

    // 0x142965425: mov rcx, r8
    rcx = v4620;

    // 0x142965428: shr rcx, 0x3c
    rcx = t27;

    // 0x14296542c: mov rax, r8
    rax = v4620;

    // 0x14296542f: shr rax, 0x20
    rax = t28;

    // 0x142965433: shr rax, cl
    rax = t29;

    // 0x142965436: xor rax, r8
    rax = t30;

    // 0x142965439: imul rax, rsi
    rax = t31;

    // 0x14296543d: xor rax, rdx
    rax = t32;

    // 0x14296544a: mov r8, r10
    r8 = v4458;

    // 0x14296544d: xor r8, rsi
    r8 = t33;

    // 0x142965450: imul r8, rsi
    r8 = t34;

    // 0x142965454: mov rcx, r8
    rcx = v4678;

    // 0x142965457: shr rcx, 0x3c
    rcx = t35;

    // 0x14296545b: mov r9, r8
    r9 = v4678;

    // 0x14296545e: shr r9, 0x20
    r9 = t36;

    // 0x142965462: shr r9, cl
    r9 = t37;

    // 0x14296546f: xor rcx, rax
    rcx = t38;

    // 0x142965479: xor r9, r8
    r9 = t39;

    // 0x14296547c: imul r9, rsi
    r9 = t40;

    // 0x142965480: xor r9, rdx
    r9 = t41;

    // 0x14296548d: xor rax, r9
    rax = t42;

    // 0x142965490: mov r8, rax
    r8 = v4747;

    // 0x1429654a9: mov r9, qword ptr [rbp - 0x10]
    r9 = v2888;

    // 0x1429654c1: sub rsi, rdi
    rsi = v4806;

    // 0x1429654c4: imul rsi, rax
    rsi = v4808;

    // 0x1429654c8: mov rax, rcx
    rax = v4709;

    // 0x1429654cb: or rax, rbx
    rax = t43;

    // 0x1429654ce: or rax, r8
    rax = t44;

    // 0x1429654d6: sete al
    rax = t45;

    // 0x1429654d9: and eax, r9d
    rax = t46;

    // 0x1429654dc: mov r11, rax
    r11 = v4841;

    // 0x1429654ed: mov r8, r10
    r8 = v4458;

    // 0x1429654f0: xor r8, rax
    r8 = t47;

    // 0x1429654f3: imul r8, rax
    r8 = t48;

    // 0x1429654f7: mov rcx, r8
    rcx = v4872;

    // 0x1429654fa: shr rcx, 0x3c
    rcx = t49;

    // 0x1429654fe: mov r9, r8
    r9 = v4872;

    // 0x142965501: shr r9, 0x20
    r9 = t50;

    // 0x142965505: shr r9, cl
    r9 = t51;

    // 0x142965508: xor r9, r8
    r9 = t52;

    // 0x14296550b: imul r9, rax
    r9 = t53;

    // 0x14296550f: xor r9, rdx
    r9 = t54;

    // 0x142965512: add rsi, rdi
    rsi = v4816;

    // 0x142965515: sub r9, rsi
    r9 = t55;

    // 0x142965522: add r15, r9
    r15 = t56;

    // 0x142965525: imul r15, r11
    r15 = t57;

    // 0x142965533: mov rdi, r10
    rdi = v4458;

    // 0x142965536: xor rdi, rdx
    rdi = t58;

    // 0x142965539: imul rdi, rdx
    rdi = t59;

    // 0x14296553d: mov rcx, rdi
    rcx = v4960;

    // 0x142965540: shr rcx, 0x3c
    rcx = t60;

    // 0x142965544: mov rax, rdi
    rax = v4960;

    // 0x142965547: shr rax, 0x20
    rax = t61;

    // 0x14296554b: shr rax, cl
    rax = t62;

    // 0x14296554e: add r15, rsi
    r15 = t63;

    // 0x142965551: xor rax, rdi
    rax = t64;

    // 0x142965554: imul rax, rdx
    rax = t65;

    // 0x142965562: mov rsi, r10
    rsi = v4458;

    // 0x142965565: xor rsi, rdx
    rsi = t66;

    // 0x142965568: imul rsi, rdx
    rsi = t67;

    // 0x14296556c: mov rcx, rsi
    rcx = v5019;

    // 0x14296556f: shr rcx, 0x3c
    rcx = t68;

    // 0x142965573: mov rdi, rsi
    rdi = v5019;

    // 0x142965576: shr rdi, 0x20
    rdi = t69;

    // 0x14296557a: shr rdi, cl
    rdi = t70;

    // 0x14296557d: xor rdi, rsi
    rdi = t71;

    // 0x142965580: imul rdi, rdx
    rdi = t72;

    // 0x142965584: xor rdi, rax
    rdi = t73;

    // 0x142965591: xor rdx, rdi
    rdx = t74;

    // 0x14296559e: mov r8, r10
    r8 = v4458;

    // 0x1429655a1: xor r8, rdi
    r8 = t75;

    // 0x1429655a4: imul r8, rdi
    r8 = t76;

    // 0x1429655a8: mov rcx, r8
    rcx = v5086;

    // 0x1429655ab: shr rcx, 0x3c
    rcx = t77;

    // 0x1429655af: mov rsi, r8
    rsi = v5086;

    // 0x1429655b2: shr rsi, 0x20
    rsi = t78;

    // 0x1429655b6: shr rsi, cl
    rsi = t79;

    // 0x1429655b9: xor rsi, r8
    rsi = t80;

    // 0x1429655bc: imul rsi, rdi
    rsi = t81;

    // 0x1429655c0: xor rsi, rax
    rsi = t82;

    // 0x1429655cd: mov r8, r10
    r8 = v4458;

    // 0x1429655d0: xor r8, rdi
    r8 = t83;

    // 0x1429655d3: imul r8, rdi
    r8 = t84;

    // 0x1429655d7: mov rcx, r8
    rcx = v5144;

    // 0x1429655da: shr rcx, 0x3c
    rcx = t85;

    // 0x1429655de: mov r9, r8
    r9 = v5144;

    // 0x1429655e1: shr r9, 0x20
    r9 = t86;

    // 0x1429655e5: shr r9, cl
    r9 = t87;

    // 0x1429655f2: xor rcx, rsi
    rcx = t88;

    // 0x1429655f5: or rcx, rdx
    rcx = t89;

    // 0x1429655f8: xor r9, r8
    r9 = t90;

    // 0x1429655fb: imul r9, rdi
    r9 = t91;

    // 0x1429655ff: xor r9, rax
    r9 = t92;

    // 0x14296560c: xor rdx, r9
    rdx = t93;

    // 0x14296560f: mov r11, qword ptr [rbp - 0x20]
    r11 = v3667;

    // 0x142965623: sub rdi, r15
    rdi = t94;

    // 0x14296562d: imul rdi, rsi
    rdi = v5229;

    // 0x142965634: or rdx, rcx
    rdx = t95;

    // 0x142965637: sete r13b
    r13 = t96;

    // 0x142965645: mov rsi, r10
    rsi = v4458;

    // 0x142965648: xor rsi, rdx
    rsi = t97;

    // 0x14296564b: imul rsi, rdx
    rsi = t98;

    // 0x14296564f: mov rcx, rsi
    rcx = v5281;

    // 0x142965652: shr rcx, 0x3c
    rcx = t99;

    // 0x142965656: mov r8, rsi
    r8 = v5281;

    // 0x142965659: shr r8, 0x20
    r8 = t100;

    // 0x14296565d: shr r8, cl
    r8 = t101;

    // 0x142965660: and r13d, r11d
    r13 = t102;

    // 0x142965667: xor r8, rsi
    r8 = t103;

    // 0x14296566a: imul r8, rdx
    r8 = t104;

    // 0x14296566e: xor r8, rax
    r8 = t105;

    // 0x142965678: mov rax, r8
    rax = v5340;

    // 0x14296567b: sub rax, r15
    rax = t106;

    // 0x14296567e: sub rax, rdi
    rax = t107;

    // 0x14296568b: add rsi, rax
    rsi = t108;

    // 0x14296568e: mov r11, qword ptr [rbp - 0x38]
    r11 = v3639;

    // 0x1429656a2: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2948;

    // 0x1429656a9: mov r8, r14
    r8 = v5399;

    // 0x1429656b3: mov rcx, r8
    rcx = v5410;

    // 0x1429656ba: mov rax, r8
    rax = v5410;

    // 0x1429656d1: mov r12, r14
    r12 = v5399;

    // 0x1429656db: mov rcx, r12
    rcx = v5457;

    // 0x1429656e2: mov r9, r12
    r9 = v5457;

    // 0x142965704: mov r8, r14
    r8 = v5399;

    // 0x14296570e: mov rcx, r8
    rcx = v5519;

    // 0x142965715: mov r12, r8
    r12 = v5519;

    // 0x142965750: mov rdx, r14
    rdx = v5399;

    // 0x14296575a: mov rcx, rdx
    rcx = v5602;

    // 0x142965761: mov r12, rdx
    r12 = v5602;

    // 0x142965782: imul rsi, r13
    rsi = t109;

    // 0x142965786: lea rax, [rdi + rsi]
    rax = t110;

    // 0x14296578a: add rax, r15
    rax = t111;

    // 0x142965797: sub rdx, rax
    rdx = t112;

    // 0x1429657a1: imul rdx, rbx
    rdx = v5674;

    // 0x1429657bd: mov r13, r14
    r13 = v5399;

    // 0x1429657c7: mov rcx, r13
    rcx = v5728;

    // 0x1429657ce: mov r8, r13
    r8 = v5728;

    // 0x1429657e6: mov rcx, r8
    rcx = v5768;

    // 0x1429657e9: sub rcx, r15
    rcx = t113;

    // 0x1429657ec: sub rcx, rdi
    rcx = t114;

    // 0x1429657ef: sub rcx, rsi
    rcx = t115;

    // 0x1429657f2: sub rcx, rdx
    rcx = t116;

    // 0x1429657ff: add rsi, rcx
    rsi = t117;

    // 0x142965802: add rax, qword ptr [rbp - 0x88]
    rax = t118;

    // 0x142965809: add rax, rdx
    rax = t119;

    // 0x142965816: add rcx, rax
    rcx = t120;

    // 0x14296581d: add rcx, rsi
    rcx = v5848;

    // 0x142965824: mov r11, qword ptr [rbp - 0x40]
    r11 = v2818;

    // 0x142965828: sub r11, qword ptr [rbp - 0xb0]
    r11 = t121;

    // 0x142965839: add r11, rax
    r11 = t122;

    // 0x142965846: mov r8, r10
    r8 = v4458;

    // 0x142965849: and rax, r10
    rax = t123;

    // 0x14296584c: add rax, rax
    rax = t124;

    // 0x142965859: add rsi, r10
    rsi = t125;

    // 0x14296585c: mov rdi, rsi
    rdi = v5920;

    // 0x14296585f: sub rsi, rax
    rsi = t126;

    // 0x142965862: mov al, byte ptr [rbp - 2]
    rax = t127;

    // 0x142965865: or al, byte ptr [rbp - 1]
    rax = t128;

    // 0x14296586e: mov r15, qword ptr [rbp - 0x60]
    r15 = v5311;

    // 0x142965872: or rdx, r15
    rdx = v5956;

    // 0x142965875: mov rax, rdx
    rax = v5958;

    // 0x142965878: imul rax, r11
    rax = t129;

    // 0x142965886: mov r12, r10
    r12 = v4458;

    // 0x142965889: and r12, r9
    r12 = t130;

    // 0x14296588c: and rdi, r9
    rdi = t131;

    // 0x14296588f: shr r10, 0x22
    r10 = t132;

    // 0x142965897: mov r13, r8
    r13 = v5901;

    // 0x14296589a: shr r13, 0x21
    r13 = t133;

    // 0x14296589e: and r13d, 0x2e8df28b
    r13 = t134;

    // 0x1429658a8: mov r12d, r10d
    r12 = t135;

    // 0x1429658ab: adc r12d, 0
    r12 = t136;

    // 0x1429658af: and rsi, r9
    rsi = t137;

    // 0x1429658b5: sbb r12d, r13d
    r12 = t138;

    // 0x1429658b8: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3881;

    // 0x1429658bf: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3987;

    // 0x1429658c6: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4292;

    // 0x1429658d1: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3700;

    // 0x1429658dc: add rcx, rsi
    rcx = t139;

    // 0x1429658df: add r12d, 0x1746f945
    r12 = t140;

    // 0x1429658e6: shl r12, 0x22
    r12 = t141;

    // 0x1429658ea: add rcx, r12
    rcx = t142;

    // 0x1429658ed: sub rcx, rax
    rcx = t143;

    // 0x1429658f0: sub r11, rax
    r11 = t144;

    // 0x1429658f3: add rax, qword ptr [rbp - 0xc8]
    rax = t145;

    // 0x1429658fa: mov r9, qword ptr [rbp - 0x18]
    r9 = v5682;

    // 0x1429658fe: imul rcx, r9
    rcx = v6127;

    // 0x142965902: sub r11, rcx
    r11 = t146;

    // 0x142965905: add rax, rcx
    rax = t147;

    // 0x14296590c: add rax, r11
    rax = v6165;

    // 0x14296590f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2831;

    // 0x142965913: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3083;

    // 0x14296591a: sub rcx, rsi
    rcx = t148;

    // 0x14296591d: imul rdx, rcx
    rdx = t149;

    // 0x142965921: mov rdi, r14
    rdi = v5399;

    // 0x142965924: sub rdi, rsi
    rdi = t150;

    // 0x142965927: add rsi, rdx
    rsi = t151;

    // 0x14296592a: sub rdi, rdx
    rdi = t152;

    // 0x14296592d: sub rcx, rdx
    rcx = t153;

    // 0x142965930: imul rdi, r9
    rdi = v6219;

    // 0x142965934: mov r11, r9
    r11 = v6151;

    // 0x142965937: add rsi, rdi
    rsi = t154;

    // 0x14296593a: sub rcx, rdi
    rcx = t155;

    // 0x142965941: mov r12, rbx
    r12 = v5710;

    // 0x14296594b: add rcx, rsi
    rcx = v6241;

    // 0x142965952: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4841;

    // 0x142965956: or rsi, qword ptr [rbp - 0xa8]
    rsi = t156;

    // 0x14296596b: mov r13, qword ptr [rbp - 0x58]
    r13 = v3018;

    // 0x14296596f: imul rdi, r13
    rdi = t157;

    // 0x142965973: mov r9, rsi
    r9 = v6295;

    // 0x142965976: mov r14, rsi
    r14 = v6295;

    // 0x14296597d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5237;

    // 0x142965981: or r9, rbx
    r9 = t158;

    // 0x142965984: mov r10, r9
    r10 = v6329;

    // 0x142965987: imul r10, r13
    r10 = t159;

    // 0x142965995: mov rsi, r10
    rsi = v6338;

    // 0x142965998: imul rsi, rcx
    rsi = t160;

    // 0x14296599c: add rsi, rdi
    rsi = t161;

    // 0x14296599f: imul r10, rdx
    r10 = t162;

    // 0x1429659ad: mov rdi, r13
    rdi = v6306;

    // 0x1429659b0: imul rdx, r13
    rdx = t163;

    // 0x1429659b4: imul rdi, rcx
    rdi = t164;

    // 0x1429659b8: add rdx, r10
    rdx = t165;

    // 0x1429659bb: add rdi, r10
    rdi = t166;

    // 0x1429659be: mov r13, r15
    r13 = v5956;

    // 0x1429659c1: imul rdx, r15
    rdx = t167;

    // 0x1429659c5: add rsi, rdx
    rsi = t168;

    // 0x1429659c8: sub rdi, rdx
    rdi = t169;

    // 0x1429659cb: mov rdx, r12
    rdx = v6261;

    // 0x1429659ce: or rdx, r11
    rdx = v6239;

    // 0x1429659d1: imul rdi, rdx
    rdi = v6404;

    // 0x1429659d5: add rdi, rsi
    rdi = t170;

    // 0x1429659e6: mov r11, qword ptr [rbp - 0x70]
    r11 = v3031;

    // 0x1429659ee: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4498;

    // 0x142965a04: add r10, rsi
    r10 = v6448;

    // 0x142965a2b: add r11, qword ptr [rbp - 0x28]
    r11 = v3804;

    // 0x142965a2f: add rsi, r12
    rsi = v6474;

    // 0x142965a32: add r11, r12
    r11 = v6490;

    // 0x142965a35: mov rdi, rsi
    rdi = v6498;

    // 0x142965a3c: add r10, rdi
    r10 = v6516;

    // 0x142965a3f: sub r11, rdi
    r11 = v6506;

    // 0x142965a42: sub rsi, rdi
    rsi = v6498;

    // 0x142965a45: mov r12, rbx
    r12 = v6327;

    // 0x142965a48: imul r11, rbx
    r11 = v6528;

    // 0x142965a4c: add r10, r11
    r10 = v6546;

    // 0x142965a52: mov rdi, rdx
    rdi = v6414;

    // 0x142965a55: or rdi, r15
    rdi = t171;

    // 0x142965a58: imul rsi, rdi
    rsi = t172;

    // 0x142965a5c: add rsi, r10
    rsi = t173;

    // 0x142965a5f: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4747;

    // 0x142965a66: or r15, qword ptr [rbp - 0xd0]
    r15 = t174;

    // 0x142965a6d: mov r11, qword ptr [rbp - 0x120]
    r11 = v3044;

    // 0x142965a74: mov r14, qword ptr [rbp - 0x118]
    r14 = v3109;

    // 0x142965a7b: sub r11, r14
    r11 = t175;

    // 0x142965a88: or r15, qword ptr [rbp - 0xd8]
    r15 = t176;

    // 0x142965a8f: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x142965a93: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5860;

    // 0x142965a9e: mov rax, qword ptr [rbp - 0x50]
    rax = v6274;

    // 0x142965aa6: mov rax, qword ptr [rbp - 0x58]
    rax = v6425;

    // 0x142965ab8: setne al
    rax = t177;

    // 0x142965abb: or al, r10b
    rax = t177;

    // 0x142965abe: and al, cl
    rax = t178;

    // 0x142965ac0: movzx eax, al
    rax = t179;

    // 0x142965ac3: or rax, r12
    rax = t180;

    // 0x142965ac6: or rax, rdi
    rax = t181;

    // 0x142965ac9: imul rax, r11
    rax = t182;

    // 0x142965acd: add rax, r14
    rax = t183;

    // 0x142965ae5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3057;

    // 0x142965afe: mov rax, r9
    rax = v6756;

    // 0x142965b05: add rax, rdi
    rax = v6752;

    // 0x142965b1e: add rsi, r9
    rsi = v6776;

    // 0x142965b21: add rcx, r9
    rcx = v6776;

    // 0x142965b28: add rax, rsi
    rax = v6806;

    // 0x142965b2b: sub rcx, rsi
    rcx = v6798;

    // 0x142965b32: add rcx, rax
    rcx = v6810;

    // 0x142965b46: and rax, r8
    rax = t184;

    // 0x142965b49: add rax, rax
    rax = t185;

    // 0x142965b56: lea rsi, [r8 + r13]
    rsi = t186;

    // 0x142965b5a: mov rcx, rsi
    rcx = v6868;

    // 0x142965b5d: sub rsi, rax
    rsi = t187;

    // 0x142965b6f: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3096;

    // 0x142965b76: imul r10, rdi
    r10 = t188;

    // 0x142965b7a: mov rax, qword ptr [rbp - 0x10]
    rax = v6295;

    // 0x142965b7e: mov r15, qword ptr [rbp - 0x30]
    r15 = v4498;

    // 0x142965b82: or rax, r15
    rax = v6890;

    // 0x142965b85: imul rax, rdi
    rax = t189;

    // 0x142965b93: mov rdx, rax
    rdx = v6901;

    // 0x142965b96: imul rdx, r14
    rdx = t190;

    // 0x142965b9e: imul r9, rdi
    r9 = t191;

    // 0x142965bac: and rcx, r11
    rcx = t192;

    // 0x142965baf: shr r8, 0x23
    r8 = t193;

    // 0x142965bb3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5989;

    // 0x142965bb7: and ebx, 0x112d85b9
    rbx = t194;

    // 0x142965bc0: adc r8d, 0
    r8 = t195;

    // 0x142965bc4: and rsi, r11
    rsi = t196;

    // 0x142965bca: sbb r8d, ebx
    r8 = t197;

    // 0x142965bcd: imul rax, r12
    rax = t198;

    // 0x142965bd1: add r8d, 0x1896c2dc
    r8 = t199;

    // 0x142965bd8: shl r8, 0x23
    r8 = t200;

    // 0x142965bdc: add r8, rsi
    r8 = t201;

    // 0x142965bdf: imul rdi, r14
    rdi = t202;

    // 0x142965be3: add r9, rax
    r9 = t203;

    // 0x142965be6: add r8, r9
    r8 = t204;

    // 0x142965be9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5237;

    // 0x142965bed: imul r8, rbx
    r8 = v7026;

    // 0x142965bf1: sub rax, r8
    rax = t205;

    // 0x142965bf4: add rax, rdi
    rax = t206;

    // 0x142965bf7: add r9, qword ptr [rbp - 0x80]
    r9 = t207;

    // 0x142965bfb: add rdx, r10
    rdx = t208;

    // 0x142965bfe: sub r9, r8
    r9 = t209;

    // 0x142965c01: add rdx, r8
    rdx = t210;

    // 0x142965c04: mov rcx, rax
    rcx = v7048;

    // 0x142965c07: mov r8, qword ptr [rbp - 0x60]
    r8 = v5311;

    // 0x142965c0b: imul rcx, r8
    rcx = t211;

    // 0x142965c0f: sub r9, rcx
    r9 = t212;

    // 0x142965c12: sub rax, rcx
    rax = t213;

    // 0x142965c15: add rdx, rcx
    rdx = t214;

    // 0x142965c18: mov r11, qword ptr [rbp - 0x18]
    r11 = v5682;

    // 0x142965c1c: imul r9, r11
    r9 = v7096;

    // 0x142965c20: sub rax, r9
    rax = t215;

    // 0x142965c23: add rdx, r9
    rdx = t216;

    // 0x142965c26: mov r10, qword ptr [rbp - 0x98]
    r10 = v5710;

    // 0x142965c31: add rdx, rax
    rdx = v7134;

    // 0x142965c34: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x142965c55: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5340;

    // 0x142965c5c: sub rdx, rax
    rdx = v7183;

    // 0x142965c69: add rcx, rdx
    rcx = t217;

    // 0x142965c6c: imul rcx, r8
    rcx = t218;

    // 0x142965c70: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5768;

    // 0x142965c74: sub rdx, rax
    rdx = v7207;

    // 0x142965c77: sub rdx, rcx
    rdx = t219;

    // 0x142965c7a: mov rdi, rdx
    rdi = v7217;

    // 0x142965c87: add rdx, rdi
    rdx = t220;

    // 0x142965c8a: add rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x142965c91: add rax, rcx
    rax = t221;

    // 0x142965c9e: add rcx, rax
    rcx = t222;

    // 0x142965ca5: add rcx, rdx
    rcx = v7255;

    // 0x142965cd6: add rcx, rdx
    rcx = v7298;

    // 0x142965cd9: imul rcx, qword ptr [rbp - 0x10]
    rcx = t223;

    // 0x142965cde: sub rdx, rcx
    rdx = t224;

    // 0x142965ceb: add rsi, rdx
    rsi = t225;

    // 0x142965cee: imul rsi, rbx
    rsi = v7322;

    // 0x142965cf2: sub rdx, rsi
    rdx = t226;

    // 0x142965cff: add rdi, rdx
    rdi = t227;

    // 0x142965d02: imul rdi, r8
    rdi = t228;

    // 0x142965d06: sub rdx, rdi
    rdx = t229;

    // 0x142965d13: add r8, rdx
    r8 = t230;

    // 0x142965d16: imul r8, r11
    r8 = v7366;

    // 0x142965d1a: sub rdx, r8
    rdx = t231;

    // 0x142965d27: add r9, rdx
    r9 = t232;

    // 0x142965d2e: add rax, qword ptr [rbp - 0x90]
    rax = v3005;

    // 0x142965d35: add rax, rcx
    rax = t233;

    // 0x142965d38: add rax, rsi
    rax = t234;

    // 0x142965d3b: add rax, rdi
    rax = t235;

    // 0x142965d3e: add rax, r8
    rax = t236;

    // 0x142965d41: add rax, r9
    rax = v7432;

    // 0x142965d4e: add rcx, rax
    rcx = t237;

    // 0x142965d51: add rcx, qword ptr [rbp - 0x20]
    rcx = t238;

    // 0x142965d5c: pop rbp
    rbp = v2057;

    // 0x14043c538: mov rsp, r12
    rsp = v7156;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6177;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6652;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v6665;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6579;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6727;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6830;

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
    rdx = v7148;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400c5736: mov rax, r8
    rax = v7498;

    // 0x1400c5739: mov rsi, rdx
    rsi = v7548;

    // 0x1400c573c: mov rdx, rcx
    rdx = v7492;

    // 0x1400c5749: mov r9, rcx
    r9 = v7492;

    // 0x1400c574c: imul r9, r8
    r9 = t239;

    // 0x1400c5750: mov rbx, r9
    rbx = v7660;

    // 0x1400c5753: shr rbx, 0x20
    rbx = t240;

    // 0x1400c5757: mov rcx, r9
    rcx = v7660;

    // 0x1400c575a: shr rcx, 0x3c
    rcx = t241;

    // 0x1400c575e: shr rbx, cl
    rbx = t242;

    // 0x1400c5761: xor rbx, r9
    rbx = t243;

    // 0x1400c5764: imul rbx, r8
    rbx = t244;

    // 0x1400c5768: xor rbx, rdx
    rbx = t245;

    // 0x1400c576b: mov r14, cr8
    r14 = 0x0;

    // 0x1400c5779: imul rcx, rbx
    rcx = t246;

    // 0x1400c5787: xor r15, rcx
    r15 = t247;

    // 0x1400c579d: imul rcx, rbx
    rcx = t248;

    // 0x1400c57ab: xor r8, rcx
    r8 = t249;

    // 0x1400c57ae: mov cr8, r8
    cr8 = v7742;

    // 0x1400c57bc: imul rcx, rbx
    rcx = t250;

    // 0x1400c57ca: xor r8, rcx
    r8 = t251;

    // 0x1400c57d7: imul rcx, rbx
    rcx = t252;

    // 0x1400c57e2: neg rcx
    rcx = t253;

    // 0x1400c57f5: imul rcx, rbx
    rcx = t254;

    // 0x1400c5803: xor r9, rcx
    r9 = t255;

    // 0x1400c5809: imul ecx, ebx, -0x56
    rcx = t256;

    // 0x1400c580c: xor cl, 0x20
    rcx = t257;

    // 0x1400c580f: mov r12, r9
    r12 = v7815;

    // 0x1400c581f: imul rcx, rbx
    rcx = t258;

    // 0x1400c582d: xor r8, rcx
    r8 = t259;

    // 0x1400c5835: and rcx, r8
    rcx = t260;

    // 0x1400c5838: lea r8, [r12 + rcx]
    r8 = v7860;

    // 0x1400c583c: add r8, 4
    r8 = t261;

    // 0x1400c5840: or r12, rcx
    r12 = v7860;

    // 0x1400c5846: cmove r12, r9
    r12 = v7815;

    // 0x1400c5854: imul rcx, rbx
    rcx = t262;

    // 0x1400c5862: xor rdx, r9
    rdx = t263;

    // 0x1400c5865: xor rdx, rcx
    rdx = t264;

    // 0x1400c5872: imul rcx, rbx
    rcx = t265;

    // 0x1400c587d: sub r9, rcx
    r9 = t266;

    // 0x1400c5880: mov rcx, rax
    rcx = v7650;

    // 0x1400c5883: call r9
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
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
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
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
    *(uint8_t*)0x7fff001fee97 = t281;
    *(uint8_t*)0x7fff001fee96 = t282;
    *(uint8_t*)0x7fff001fee95 = t283;
    *(uint8_t*)0x7fff001fee94 = t284;
    *(uint8_t*)0x7fff001fee93 = t285;
    *(uint8_t*)0x7fff001fee92 = t286;
    *(uint8_t*)0x7fff001fee91 = t287;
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
    *(uint8_t*)0x7fff001feecf = t288;
    *(uint8_t*)0x7fff001feece = t289;
    *(uint8_t*)0x7fff001feecd = t290;
    *(uint8_t*)0x7fff001feecc = t291;
    *(uint8_t*)0x7fff001feecb = t292;
    *(uint8_t*)0x7fff001feeca = t293;
    *(uint8_t*)0x7fff001feec9 = t294;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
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
    *(uint8_t*)0x7fff001fef2f = t302;
    *(uint8_t*)0x7fff001fef2e = t303;
    *(uint8_t*)0x7fff001fef2d = t304;
    *(uint8_t*)0x7fff001fef2c = t305;
    *(uint8_t*)0x7fff001fef2b = t306;
    *(uint8_t*)0x7fff001fef2a = t307;
    *(uint8_t*)0x7fff001fef29 = t308;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t309;
    *(uint8_t*)0x7fff001fef3e = t310;
    *(uint8_t*)0x7fff001fef3d = t311;
    *(uint8_t*)0x7fff001fef3c = t312;
    *(uint8_t*)0x7fff001fef3b = t313;
    *(uint8_t*)0x7fff001fef3a = t314;
    *(uint8_t*)0x7fff001fef39 = t315;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t316;
    *(uint8_t*)0x7fff001fef46 = t317;
    *(uint8_t*)0x7fff001fef45 = t318;
    *(uint8_t*)0x7fff001fef44 = t319;
    *(uint8_t*)0x7fff001fef43 = t320;
    *(uint8_t*)0x7fff001fef42 = t321;
    *(uint8_t*)0x7fff001fef41 = t322;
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
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t330;
    *(uint8_t*)0x7fff001fef96 = t331;
    *(uint8_t*)0x7fff001fef95 = t332;
    *(uint8_t*)0x7fff001fef94 = t333;
    *(uint8_t*)0x7fff001fef93 = t334;
    *(uint8_t*)0x7fff001fef92 = t335;
    *(uint8_t*)0x7fff001fef91 = t336;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t337;
    *(uint8_t*)0x7fff001fef9e = t338;
    *(uint8_t*)0x7fff001fef9d = t339;
    *(uint8_t*)0x7fff001fef9c = t340;
    *(uint8_t*)0x7fff001fef9b = t341;
    *(uint8_t*)0x7fff001fef9a = t342;
    *(uint8_t*)0x7fff001fef99 = t343;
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
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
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
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d50ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141463052: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141463060: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141463075: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142964e3a: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142964e49: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x37;
    *(uint8_t*)0x7fff001fedae = 0x57;
    *(uint8_t*)0x7fff001fedad = 0x71;
    *(uint8_t*)0x7fff001fedac = 0x6a;
    *(uint8_t*)0x7fff001fedab = 0xe8;
    *(uint8_t*)0x7fff001fedaa = 0x9;
    *(uint8_t*)0x7fff001feda9 = 0x16;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142964e55: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t351;
    *(uint8_t*)0x7fff001fedf6 = t352;
    *(uint8_t*)0x7fff001fedf5 = t353;
    *(uint8_t*)0x7fff001fedf4 = t354;
    *(uint8_t*)0x7fff001fedf3 = t355;
    *(uint8_t*)0x7fff001fedf2 = t356;
    *(uint8_t*)0x7fff001fedf1 = t357;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x142964e66: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x142964e81: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x79bf7f0792161ad9;

    // 0x142964e84: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142964e94: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x79bf7f0792161ada;

    // 0x142964ea5: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v2890;

    // 0x142964eb9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2909;

    // 0x142964ed5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2948;

    // 0x142964ee0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x142964ef2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t358;
    *(uint8_t*)0x7fff001fed96 = t359;
    *(uint8_t*)0x7fff001fed95 = t360;
    *(uint8_t*)0x7fff001fed94 = t361;
    *(uint8_t*)0x7fff001fed93 = t362;
    *(uint8_t*)0x7fff001fed92 = t363;
    *(uint8_t*)0x7fff001fed91 = t364;
    *(uint64_t*)0x7fff001fed90 = v2992;

    // 0x142964f01: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3005;

    // 0x142964f10: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t365;
    *(uint8_t*)0x7fff001fedde = t366;
    *(uint8_t*)0x7fff001feddd = t367;
    *(uint8_t*)0x7fff001feddc = t368;
    *(uint8_t*)0x7fff001feddb = t369;
    *(uint8_t*)0x7fff001fedda = t370;
    *(uint8_t*)0x7fff001fedd9 = t371;
    *(uint64_t*)0x7fff001fedd8 = v3018;

    // 0x142964f1c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3031;

    // 0x142964f28: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t372;
    *(uint8_t*)0x7fff001fed16 = t373;
    *(uint8_t*)0x7fff001fed15 = t374;
    *(uint8_t*)0x7fff001fed14 = t375;
    *(uint8_t*)0x7fff001fed13 = t376;
    *(uint8_t*)0x7fff001fed12 = t377;
    *(uint8_t*)0x7fff001fed11 = t378;
    *(uint64_t*)0x7fff001fed10 = v3044;

    // 0x142964f37: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3057;

    // 0x142964f46: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t379;
    *(uint8_t*)0x7fff001fedb6 = t380;
    *(uint8_t*)0x7fff001fedb5 = t381;
    *(uint8_t*)0x7fff001fedb4 = t382;
    *(uint8_t*)0x7fff001fedb3 = t383;
    *(uint8_t*)0x7fff001fedb2 = t384;
    *(uint8_t*)0x7fff001fedb1 = t385;
    *(uint64_t*)0x7fff001fedb0 = v3070;

    // 0x142964f52: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t386;
    *(uint8_t*)0x7fff001fed26 = t387;
    *(uint8_t*)0x7fff001fed25 = t388;
    *(uint8_t*)0x7fff001fed24 = t389;
    *(uint8_t*)0x7fff001fed23 = t390;
    *(uint8_t*)0x7fff001fed22 = t391;
    *(uint8_t*)0x7fff001fed21 = t392;
    *(uint64_t*)0x7fff001fed20 = v3083;

    // 0x142964f61: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t393;
    *(uint8_t*)0x7fff001fed06 = t394;
    *(uint8_t*)0x7fff001fed05 = t395;
    *(uint8_t*)0x7fff001fed04 = t396;
    *(uint8_t*)0x7fff001fed03 = t397;
    *(uint8_t*)0x7fff001fed02 = t398;
    *(uint8_t*)0x7fff001fed01 = t399;
    *(uint64_t*)0x7fff001fed00 = v3096;

    // 0x142964f70: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x3e;
    *(uint8_t*)0x7fff001fed1e = 0x6d;
    *(uint8_t*)0x7fff001fed1d = 0xc0;
    *(uint8_t*)0x7fff001fed1c = 0x81;
    *(uint8_t*)0x7fff001fed1b = 0x2f;
    *(uint8_t*)0x7fff001fed1a = 0xeb;
    *(uint8_t*)0x7fff001fed19 = 0xf;
    *(uint64_t*)0x7fff001fed18 = v3109;

    // 0x142964f92: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t400;
    *(uint8_t*)0x7fff001fede6 = t401;
    *(uint8_t*)0x7fff001fede5 = t402;
    *(uint8_t*)0x7fff001fede4 = t403;
    *(uint8_t*)0x7fff001fede3 = t404;
    *(uint8_t*)0x7fff001fede2 = t405;
    *(uint8_t*)0x7fff001fede1 = t406;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x142964fa7: cmp rcx, rax
    *(bytes<0>*)<sym> = t407;

    // 0x142964faa: adc r9d, 0
    *(bytes<0>*)<sym> = t408;

    // 0x142964fbc: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t409;
    *(uint8_t*)0x7fff001fee0e = t410;
    *(uint8_t*)0x7fff001fee0d = t411;
    *(uint8_t*)0x7fff001fee0c = t412;
    *(uint8_t*)0x7fff001fee0b = t413;
    *(uint8_t*)0x7fff001fee0a = t414;
    *(uint8_t*)0x7fff001fee09 = t415;
    *(uint64_t*)0x7fff001fee08 = v3205;

    // 0x142964fef: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14296500b: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142965014: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142965042: cmp r12w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14296504d: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14296505c: cmp r14w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14296506b: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429650b1: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb3001dd86da7198;

    // 0x1429650bc: mov dword ptr [rax + r9], r10d
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1429650cc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3721766ff828a6de;

    // 0x1429650d5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3667;

    // 0x1429650e3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3721766ff828a6dd;

    // 0x1429650e9: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1429650f9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x5;
    *(uint8_t*)0x7fff001fed36 = 0x17;
    *(uint8_t*)0x7fff001fed35 = 0xb5;
    *(uint8_t*)0x7fff001fed34 = 0xbc;
    *(uint8_t*)0x7fff001fed33 = 0x6b;
    *(uint8_t*)0x7fff001fed32 = 0x57;
    *(uint8_t*)0x7fff001fed31 = 0x97;
    *(uint64_t*)0x7fff001fed30 = v3700;

    // 0x14296515a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xf4;
    *(uint8_t*)0x7fff001fee0e = 0xe8;
    *(uint8_t*)0x7fff001fee0d = 0x49;
    *(uint8_t*)0x7fff001fee0c = 0xc2;
    *(uint8_t*)0x7fff001fee0b = 0x9c;
    *(uint8_t*)0x7fff001fee0a = 0xf7;
    *(uint8_t*)0x7fff001fee09 = 0xaa;
    *(uint64_t*)0x7fff001fee08 = v3804;

    // 0x14296519c: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xf5;
    *(uint8_t*)0x7fff001fed46 = 0x27;
    *(uint8_t*)0x7fff001fed45 = 0xb5;
    *(uint8_t*)0x7fff001fed44 = 0xbb;
    *(uint8_t*)0x7fff001fed43 = 0x12;
    *(uint8_t*)0x7fff001fed42 = 0xb7;
    *(uint8_t*)0x7fff001fed41 = 0x88;
    *(uint64_t*)0x7fff001fed40 = v3881;

    // 0x1429651f5: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3639;

    // 0x1429651fc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0xc;
    *(uint8_t*)0x7fff001fed49 = 0x57;
    *(uint64_t*)0x7fff001fed48 = v3987;

    // 0x1429652ec: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x4b;
    *(uint8_t*)0x7fff001fed86 = 0x99;
    *(uint8_t*)0x7fff001fed85 = 0x2a;
    *(uint8_t*)0x7fff001fed84 = 0x5b;
    *(uint8_t*)0x7fff001fed83 = 0x81;
    *(uint8_t*)0x7fff001fed82 = 0x39;
    *(uint8_t*)0x7fff001fed81 = 0xe7;
    *(uint64_t*)0x7fff001fed80 = v4252;

    // 0x142965300: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xfa;
    *(uint8_t*)0x7fff001fed6e = 0xe8;
    *(uint8_t*)0x7fff001fed6d = 0xca;
    *(uint8_t*)0x7fff001fed6c = 0x42;
    *(uint8_t*)0x7fff001fed6b = 0x94;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0x58;
    *(uint64_t*)0x7fff001fed68 = v4273;

    // 0x14296530b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xa;
    *(uint8_t*)0x7fff001fed7e = 0xd8;
    *(uint8_t*)0x7fff001fed7d = 0xca;
    *(uint8_t*)0x7fff001fed7c = 0x43;
    *(uint8_t*)0x7fff001fed7b = 0xed;
    *(uint8_t*)0x7fff001fed7a = 0x68;
    *(uint8_t*)0x7fff001fed79 = 0x67;
    *(uint64_t*)0x7fff001fed78 = v4292;

    // 0x142965315: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0xfe;
    *(uint8_t*)0x7fff001fed2e = 0x84;
    *(uint8_t*)0x7fff001fed2d = 0x74;
    *(uint8_t*)0x7fff001fed2c = 0x43;
    *(uint8_t*)0x7fff001fed2b = 0x12;
    *(uint8_t*)0x7fff001fed2a = 0x84;
    *(uint8_t*)0x7fff001fed29 = 0xb0;
    *(uint64_t*)0x7fff001fed28 = v4307;

    // 0x142965333: mov qword ptr [r10 + r9], rax
    *(uint8_t*)0x7fff001fecff = t416;
    *(uint8_t*)0x7fff001fecfe = t417;
    *(uint8_t*)0x7fff001fecfd = t418;
    *(uint8_t*)0x7fff001fecfc = t419;
    *(uint8_t*)0x7fff001fecfb = t420;
    *(uint8_t*)0x7fff001fecfa = t421;
    *(uint8_t*)0x7fff001fecf9 = t422;
    *(uint64_t*)0x7fff001fecf8 = v4349;

    // 0x14296536b: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001fecff = 0xf4;
    *(uint8_t*)0x7fff001fecfe = 0xe8;
    *(uint8_t*)0x7fff001fecfd = 0x49;
    *(uint8_t*)0x7fff001fecfc = 0xc2;
    *(uint8_t*)0x7fff001fecfb = 0x9c;
    *(uint8_t*)0x7fff001fecfa = 0xf7;
    *(uint8_t*)0x7fff001fecf9 = 0xaa;
    *(uint64_t*)0x7fff001fecf8 = v4404;

    // 0x142965385: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf8aa0d16b358c18b;

    // 0x1429653c0: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4498;

    // 0x14296540a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t423;
    *(uint8_t*)0x7fff001fed66 = t424;
    *(uint8_t*)0x7fff001fed65 = t425;
    *(uint8_t*)0x7fff001fed64 = t426;
    *(uint8_t*)0x7fff001fed63 = t427;
    *(uint8_t*)0x7fff001fed62 = t428;
    *(uint8_t*)0x7fff001fed61 = t429;
    *(uint64_t*)0x7fff001fed60 = v4589;

    // 0x142965472: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t430;
    *(uint8_t*)0x7fff001fed5e = t431;
    *(uint8_t*)0x7fff001fed5d = t432;
    *(uint8_t*)0x7fff001fed5c = t433;
    *(uint8_t*)0x7fff001fed5b = t434;
    *(uint8_t*)0x7fff001fed5a = t435;
    *(uint8_t*)0x7fff001fed59 = t436;
    *(uint64_t*)0x7fff001fed58 = v4709;

    // 0x142965493: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t437;
    *(uint8_t*)0x7fff001fed76 = t438;
    *(uint8_t*)0x7fff001fed75 = t439;
    *(uint8_t*)0x7fff001fed74 = t440;
    *(uint8_t*)0x7fff001fed73 = t441;
    *(uint8_t*)0x7fff001fed72 = t442;
    *(uint8_t*)0x7fff001fed71 = t443;
    *(uint64_t*)0x7fff001fed70 = v4747;

    // 0x1429654a3: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x1429654b0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4788;

    // 0x1429654d9: and eax, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x1429654df: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t445;
    *(uint8_t*)0x7fff001fee26 = t446;
    *(uint8_t*)0x7fff001fee25 = t447;
    *(uint8_t*)0x7fff001fee24 = t448;
    *(uint8_t*)0x7fff001fee23 = t449;
    *(uint8_t*)0x7fff001fee22 = t450;
    *(uint8_t*)0x7fff001fee21 = t451;
    *(uint64_t*)0x7fff001fee20 = v4841;

    // 0x142965629: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5237;

    // 0x142965660: and r13d, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x142965663: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t453;
    *(uint8_t*)0x7fff001fedd6 = t454;
    *(uint8_t*)0x7fff001fedd5 = t455;
    *(uint8_t*)0x7fff001fedd4 = t456;
    *(uint8_t*)0x7fff001fedd3 = t457;
    *(uint8_t*)0x7fff001fedd2 = t458;
    *(uint8_t*)0x7fff001fedd1 = t459;
    *(uint64_t*)0x7fff001fedd0 = v5311;

    // 0x142965671: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t460;
    *(uint8_t*)0x7fff001fed56 = t461;
    *(uint8_t*)0x7fff001fed55 = t462;
    *(uint8_t*)0x7fff001fed54 = t463;
    *(uint8_t*)0x7fff001fed53 = t464;
    *(uint8_t*)0x7fff001fed52 = t465;
    *(uint8_t*)0x7fff001fed51 = t466;
    *(uint64_t*)0x7fff001fed50 = v5340;

    // 0x14296579d: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5682;

    // 0x1429657e2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x3f;
    *(uint8_t*)0x7fff001fedfe = 0x81;
    *(uint8_t*)0x7fff001fedfd = 0x32;
    *(uint8_t*)0x7fff001fedfc = 0xdd;
    *(uint8_t*)0x7fff001fedfb = 0x28;
    *(uint8_t*)0x7fff001fedfa = 0x95;
    *(uint8_t*)0x7fff001fedf9 = 0x22;
    *(uint64_t*)0x7fff001fedf8 = v5768;

    // 0x142965820: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t467;
    *(uint8_t*)0x7fff001fee16 = t468;
    *(uint8_t*)0x7fff001fee15 = t469;
    *(uint8_t*)0x7fff001fee14 = t470;
    *(uint8_t*)0x7fff001fee13 = t471;
    *(uint8_t*)0x7fff001fee12 = t472;
    *(uint8_t*)0x7fff001fee11 = t473;
    *(uint64_t*)0x7fff001fee10 = v5860;

    // 0x142965893: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t474;
    *(uint8_t*)0x7fff001fedf6 = t475;
    *(uint8_t*)0x7fff001fedf5 = t476;
    *(uint8_t*)0x7fff001fedf4 = t477;
    *(uint8_t*)0x7fff001fedf3 = t478;
    *(uint8_t*)0x7fff001fedf2 = t479;
    *(uint8_t*)0x7fff001fedf1 = t480;
    *(uint64_t*)0x7fff001fedf0 = v5989;

    // 0x14296589e: and r13d, 0x2e8df28b
    *(bytes<0>*)<sym> = t481;

    // 0x1429658a5: cmp rdi, r12
    *(bytes<0>*)<sym> = t482;

    // 0x1429658a8: mov r12d, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x1429658ab: adc r12d, 0
    *(bytes<0>*)<sym> = t484;

    // 0x1429658b2: cmp rdi, rsi
    *(bytes<0>*)<sym> = t485;

    // 0x1429658b5: sbb r12d, r13d
    *(bytes<0>*)<sym> = t486;

    // 0x1429658cd: mov qword ptr [r9 + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0x57;
    *(uint64_t*)0x7fff001ff008 = v6070;

    // 0x1429658df: add r12d, 0x1746f945
    *(bytes<0>*)<sym> = t487;

    // 0x142965944: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5710;

    // 0x14296594e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t488;
    *(uint8_t*)0x7fff001fede6 = t489;
    *(uint8_t*)0x7fff001fede5 = t490;
    *(uint8_t*)0x7fff001fede4 = t491;
    *(uint8_t*)0x7fff001fede3 = t492;
    *(uint8_t*)0x7fff001fede2 = t493;
    *(uint8_t*)0x7fff001fede1 = t494;
    *(uint64_t*)0x7fff001fede0 = v6274;

    // 0x142965979: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t495;
    *(uint8_t*)0x7fff001fee26 = t496;
    *(uint8_t*)0x7fff001fee25 = t497;
    *(uint8_t*)0x7fff001fee24 = t498;
    *(uint8_t*)0x7fff001fee23 = t499;
    *(uint8_t*)0x7fff001fee22 = t500;
    *(uint8_t*)0x7fff001fee21 = t501;
    *(uint64_t*)0x7fff001fee20 = v6295;

    // 0x1429659d8: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t502;
    *(uint8_t*)0x7fff001fedde = t503;
    *(uint8_t*)0x7fff001feddd = t504;
    *(uint8_t*)0x7fff001feddc = t505;
    *(uint8_t*)0x7fff001feddb = t506;
    *(uint8_t*)0x7fff001fedda = t507;
    *(uint8_t*)0x7fff001fedd9 = t508;
    *(uint64_t*)0x7fff001fedd8 = v6425;

    // 0x142965a97: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t509;
    *(uint8_t*)0x7fff001fee46 = t510;
    *(uint8_t*)0x7fff001fee45 = t511;
    *(uint8_t*)0x7fff001fee44 = t512;
    *(uint8_t*)0x7fff001fee43 = t513;
    *(uint8_t*)0x7fff001fee42 = t514;
    *(uint8_t*)0x7fff001fee41 = t515;
    *(uint64_t*)0x7fff001fee40 = v6628;

    // 0x142965a9a: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t516;
    *(uint8_t*)0x7fff001fee4e = t517;
    *(uint8_t*)0x7fff001fee4d = t518;
    *(uint8_t*)0x7fff001fee4c = t519;
    *(uint8_t*)0x7fff001fee4b = t520;
    *(uint8_t*)0x7fff001fee4a = t521;
    *(uint8_t*)0x7fff001fee49 = t522;
    *(uint64_t*)0x7fff001fee48 = v6177;

    // 0x142965aa2: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t523;
    *(uint8_t*)0x7fff001fee76 = t524;
    *(uint8_t*)0x7fff001fee75 = t525;
    *(uint8_t*)0x7fff001fee74 = t526;
    *(uint8_t*)0x7fff001fee73 = t527;
    *(uint8_t*)0x7fff001fee72 = t528;
    *(uint8_t*)0x7fff001fee71 = t529;
    *(uint64_t*)0x7fff001fee70 = v6652;

    // 0x142965aaa: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t530;
    *(uint8_t*)0x7fff001fef2e = t531;
    *(uint8_t*)0x7fff001fef2d = t532;
    *(uint8_t*)0x7fff001fef2c = t533;
    *(uint8_t*)0x7fff001fef2b = t534;
    *(uint8_t*)0x7fff001fef2a = t535;
    *(uint8_t*)0x7fff001fef29 = t536;
    *(uint64_t*)0x7fff001fef28 = v6665;

    // 0x142965ab1: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t537;
    *(uint8_t*)0x7fff001fef36 = t538;
    *(uint8_t*)0x7fff001fef35 = t539;
    *(uint8_t*)0x7fff001fef34 = t540;
    *(uint8_t*)0x7fff001fef33 = t541;
    *(uint8_t*)0x7fff001fef32 = t542;
    *(uint8_t*)0x7fff001fef31 = t543;
    *(uint64_t*)0x7fff001fef30 = v6579;

    // 0x142965ac0: movzx eax, al
    *(bytes<0>*)<sym> = t544;
    *(bytes<0>*)<sym> = t545;

    // 0x142965ad0: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t546;
    *(uint8_t*)0x7fff001fef46 = t547;
    *(uint8_t*)0x7fff001fef45 = t548;
    *(uint8_t*)0x7fff001fef44 = t549;
    *(uint8_t*)0x7fff001fef43 = t550;
    *(uint8_t*)0x7fff001fef42 = t551;
    *(uint8_t*)0x7fff001fef41 = t552;
    *(uint64_t*)0x7fff001fef40 = v6727;

    // 0x142965b35: mov qword ptr [r15 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6830;

    // 0x142965bb7: and ebx, 0x112d85b9
    *(bytes<0>*)<sym> = t553;

    // 0x142965bbd: cmp rcx, r13
    *(bytes<0>*)<sym> = t554;

    // 0x142965bc0: adc r8d, 0
    *(bytes<0>*)<sym> = t555;

    // 0x142965bc7: cmp rcx, rsi
    *(bytes<0>*)<sym> = t556;

    // 0x142965bca: sbb r8d, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x142965bd1: add r8d, 0x1896c2dc
    *(bytes<0>*)<sym> = t558;

    // 0x142965c38: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t559;
    *(uint8_t*)0x7fff001fefb6 = t560;
    *(uint8_t*)0x7fff001fefb5 = t561;
    *(uint8_t*)0x7fff001fefb4 = t562;
    *(uint8_t*)0x7fff001fefb3 = t563;
    *(uint8_t*)0x7fff001fefb2 = t564;
    *(uint8_t*)0x7fff001fefb1 = t565;
    *(uint64_t*)0x7fff001fefb0 = v7148;

    // 0x142965ca8: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v7267;

    // 0x14043c53b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x14043c540;

    // 0x14043c548: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x14043c54c;

    // 0x1400c5729: push r15
    *(uint8_t*)0x7fff001feff7 = t573;
    *(uint8_t*)0x7fff001feff6 = t574;
    *(uint8_t*)0x7fff001feff5 = t575;
    *(uint8_t*)0x7fff001feff4 = t576;
    *(uint8_t*)0x7fff001feff3 = t577;
    *(uint8_t*)0x7fff001feff2 = t578;
    *(uint8_t*)0x7fff001feff1 = t579;
    *(uint64_t*)0x7fff001feff0 = v7528;

    // 0x1400c572b: push r14
    *(uint8_t*)0x7fff001fefef = t580;
    *(uint8_t*)0x7fff001fefee = t581;
    *(uint8_t*)0x7fff001fefed = t582;
    *(uint8_t*)0x7fff001fefec = t583;
    *(uint8_t*)0x7fff001fefeb = t584;
    *(uint8_t*)0x7fff001fefea = t585;
    *(uint8_t*)0x7fff001fefe9 = t586;
    *(uint64_t*)0x7fff001fefe8 = v7504;

    // 0x1400c572d: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7502;

    // 0x1400c572f: push rsi
    *(uint8_t*)0x7fff001fefdf = t587;
    *(uint8_t*)0x7fff001fefde = t588;
    *(uint8_t*)0x7fff001fefdd = t589;
    *(uint8_t*)0x7fff001fefdc = t590;
    *(uint8_t*)0x7fff001fefdb = t591;
    *(uint8_t*)0x7fff001fefda = t592;
    *(uint8_t*)0x7fff001fefd9 = t593;
    *(uint64_t*)0x7fff001fefd8 = v7512;

    // 0x1400c5730: push rdi
    *(uint8_t*)0x7fff001fefd7 = t594;
    *(uint8_t*)0x7fff001fefd6 = t595;
    *(uint8_t*)0x7fff001fefd5 = t596;
    *(uint8_t*)0x7fff001fefd4 = t597;
    *(uint8_t*)0x7fff001fefd3 = t598;
    *(uint8_t*)0x7fff001fefd2 = t599;
    *(uint8_t*)0x7fff001fefd1 = t600;
    *(uint64_t*)0x7fff001fefd0 = v7544;

    // 0x1400c5731: push rbx
    *(uint8_t*)0x7fff001fefcf = t601;
    *(uint8_t*)0x7fff001fefce = t602;
    *(uint8_t*)0x7fff001fefcd = t603;
    *(uint8_t*)0x7fff001fefcc = t604;
    *(uint8_t*)0x7fff001fefcb = t605;
    *(uint8_t*)0x7fff001fefca = t606;
    *(uint8_t*)0x7fff001fefc9 = t607;
    *(uint64_t*)0x7fff001fefc8 = v7542;

    // 0x1400c578a: test r14, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c57e5: lock xadd qword ptr [r9 + rcx], r8
    *(uint8_t*)0xc0c7cba8cec4c925 = t608;
    *(uint8_t*)0xc0c7cba8cec4c924 = t609;
    *(uint8_t*)0xc0c7cba8cec4c923 = t610;
    *(uint8_t*)0xc0c7cba8cec4c922 = t611;
    *(uint8_t*)0xc0c7cba8cec4c921 = t612;
    *(uint8_t*)0xc0c7cba8cec4c920 = t613;
    *(uint8_t*)0xc0c7cba8cec4c91f = t614;
    *(uint64_t*)0xc0c7cba8cec4c91e = v7759;

    // 0x1400c5809: imul ecx, ebx, -0x56
    *(bytes<0>*)<sym> = t615;

    // 0x1400c5843: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5883: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0xc;
    *(uint8_t*)0x7fff001fef99 = 0x58;
    *(uint64_t*)0x7fff001fef98 = 0x1400c5886;

    // 0x433b84e8cca41907: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t616;
    *(uint8_t*)0x600000000400 = t616;

    // 0x433b84e8cca41909: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t617;
    *(uint8_t*)0x600000000400 = t617;

    // 0x433b84e8cca4190b: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t618;
    *(uint8_t*)0x600000000400 = t618;

    // 0x433b84e8cca4190d: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t619;
    *(uint8_t*)0x600000000400 = t619;

    // 0x433b84e8cca4190f: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t620;
    *(uint8_t*)0x600000000400 = t620;

    // 0x433b84e8cca41911: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t621;
    *(uint8_t*)0x600000000400 = t621;

    // 0x433b84e8cca41913: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t622;
    *(uint8_t*)0x600000000400 = t622;

    // 0x433b84e8cca41915: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t623;
    *(uint8_t*)0x600000000400 = t623;

    // 0x433b84e8cca41917: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t624;
    *(uint8_t*)0x600000000400 = t624;

    // 0x433b84e8cca41919: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t625;
    *(uint8_t*)0x600000000400 = t625;

    // 0x433b84e8cca4191b: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t626;
    *(uint8_t*)0x600000000400 = t626;

    // 0x433b84e8cca4191d: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t627;
    *(uint8_t*)0x600000000400 = t627;

    // 0x433b84e8cca4191f: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t628;
    *(uint8_t*)0x600000000400 = t628;

    // 0x433b84e8cca41921: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t629;
    *(uint8_t*)0x600000000400 = t629;

    // 0x433b84e8cca41923: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t630;
    *(uint8_t*)0x600000000400 = t630;

    // 0x433b84e8cca41925: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t631;
    *(uint8_t*)0x600000000400 = t631;

    // 0x433b84e8cca41927: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t632;
    *(uint8_t*)0x600000000400 = t632;

    // 0x433b84e8cca41929: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t633;
    *(uint8_t*)0x600000000400 = t633;

    // 0x433b84e8cca4192b: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t634;
    *(uint8_t*)0x600000000400 = t634;

    // 0x433b84e8cca4192d: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t635;
    *(uint8_t*)0x600000000400 = t635;

    // 0x433b84e8cca4192f: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t636;
    *(uint8_t*)0x600000000400 = t636;

    // 0x433b84e8cca41931: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t637;
    *(uint8_t*)0x600000000400 = t637;

    // 0x433b84e8cca41933: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t638;
    *(uint8_t*)0x600000000400 = t638;

    // 0x433b84e8cca41935: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t639;
    *(uint8_t*)0x600000000400 = t639;

    // 0x433b84e8cca41937: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t640;
    *(uint8_t*)0x600000000400 = t640;

    // 0x433b84e8cca41939: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t641;
    *(uint8_t*)0x600000000400 = t641;

    // 0x433b84e8cca4193b: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t642;
    *(uint8_t*)0x600000000400 = t642;

    // 0x433b84e8cca4193d: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t643;
    *(uint8_t*)0x600000000400 = t643;

    // 0x433b84e8cca4193f: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t644;
    *(uint8_t*)0x600000000400 = t644;

    // 0x433b84e8cca41941: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t645;
    *(uint8_t*)0x600000000400 = t645;

    // 0x433b84e8cca41943: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t646;
    *(uint8_t*)0x600000000400 = t646;

    // 0x433b84e8cca41945: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t647;
    *(uint8_t*)0x600000000400 = t647;

    // 0x433b84e8cca41947: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t648;
    *(uint8_t*)0x600000000400 = t648;

    // 0x433b84e8cca41949: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t649;
    *(uint8_t*)0x600000000400 = t649;

    // 0x433b84e8cca4194b: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t650;
    *(uint8_t*)0x600000000400 = t650;

    // 0x433b84e8cca4194d: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t651;
    *(uint8_t*)0x600000000400 = t651;

    // 0x433b84e8cca4194f: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t652;
    *(uint8_t*)0x600000000400 = t652;

    // 0x433b84e8cca41951: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t653;
    *(uint8_t*)0x600000000400 = t653;

    // 0x433b84e8cca41953: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t654;
    *(uint8_t*)0x600000000400 = t654;

    // 0x433b84e8cca41955: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t655;
    *(uint8_t*)0x600000000400 = t655;

    // 0x433b84e8cca41957: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t656;
    *(uint8_t*)0x600000000400 = t656;

    // 0x433b84e8cca41959: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t657;
    *(uint8_t*)0x600000000400 = t657;
```
