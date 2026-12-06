# Devirtualized pseudocode — chain driver_140477119

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140477119` |
| seed | `0x40ba163fee2ed4c4` |
| insns_emulated | `4000` |
| expected_insns | `928` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xedcd44b6eace6066` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1232 |
| raw mem_writes | 8317 |
| stmts after lifting | 4883 |
| constant-only writes before fold | 3074 |
| constant-only writes after fold  | 3074 |
| byte-stores coalesced | 378 |
| stmts killed by DCE | 2219 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.11 |

## Final register state (meta.final_regs)

```
   rax = 0xa1a2ffa1bb3e8d56
   rcx = 0x45459f505dec9cc7
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0xedcd44b6eace6068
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
  t116 = (v5820 + v5812)
  t117 = (v5664 + v2805)
  t118 = (v5846 + v5838)
  t119 = (v5879 - v4252)
  t120 = (v5881 + v5889)
  t121 = (v5899 & v4458)
  t122 = (v5903 + v5903)
  t123 = (v5918 + v4458)
  t124 = (v5920 - v5910)
  t125 = concat(extract<63:8>(v5910), 0x0)
  t126 = concat(extract<63:8>(v5910), 0xb8)
  t127 = (v5965 * v5891)
  t128 = (v5973 & v5971)
  t129 = (v5928 & v5971)
  t130 = (v4458 >> 0x22)
  t131 = (v6007 >> 0x21)
  t132 = zext<?>(v6016)
  t133 = zext<?>(v6032)
  t134 = zext<?>(v6035)
  t135 = (v5930 & v5971)
  t136 = zext<?>(v6059)
  t137 = (v6087 + v6044)
  t138 = zext<?>(v6103)
  t139 = (v6104 << 0x22)
  t140 = (v6095 + v6112)
  t141 = (v6119 - v5967)
  t142 = (v5891 - v5967)
  t143 = (v5967 + v4273)
  t144 = (v6185 - v6187)
  t145 = (v5958 * v6189)
  t146 = (v6201 - v6187)
  t147 = (v6187 + v6197)
  t148 = (v6203 - v6197)
  t149 = (v6189 - v6197)
  t150 = (v6293 | v4788)
  t151 = (v6304 * v6306)
  t152 = (v6312 | v6327)
  t153 = (v6336 * v6306)
  t154 = (v6344 * v6342)
  t155 = (v6346 + v6308)
  t156 = (v6338 * v6302)
  t157 = (v6362 * v6306)
  t158 = (v6364 * v6342)
  t159 = (v6366 + v6358)
  t160 = (v6370 + v6358)
  t161 = (v6374 * v5956)
  t162 = (v6350 + v6392)
  t163 = (v6382 - v6392)
  t164 = (v6558 * v6568)
  t165 = (v6575 + v6550)
  t166 = (v6587 | v4589)
  t167 = (v6596 - v6598)
  t168 = (v6589 | v4709)
  t169 = concat(extract<63:8>(v6665), ((v6624 == 0) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v6665), (((v6624 == 0) ? 0x1 : 0x0) & 0xb8))
  t171 = zext<?>(v6706)
  t172 = (v6707 | v6544)
  t173 = (v6709 | v6568)
  t174 = (v6716 * v6600)
  t175 = (v6723 + v6598)
  t176 = (v6849 & v5901)
  t177 = (v6851 + v6851)
  t178 = (v5901 + v6866)
  t179 = (v6868 - v6858)
  t180 = (v6882 * v6884)
  t181 = (v6894 * v6884)
  t182 = (v6907 * v6905)
  t183 = (v6913 * v6884)
  t184 = (v6870 & v6919)
  t185 = (v5901 >> 0x23)
  t186 = zext<?>(v6937)
  t187 = zext<?>(v6953)
  t188 = (v6872 & v6919)
  t189 = zext<?>(v6977)
  t190 = (v6901 * v6880)
  t191 = zext<?>(v6990)
  t192 = (v6991 << 0x23)
  t193 = (v6999 + v6962)
  t194 = (v6884 * v6905)
  t195 = (v6915 + v6986)
  t196 = (v7006 + v7018)
  t197 = (v6986 - v7036)
  t198 = (v7040 + v7014)
  t199 = (v7018 + v3070)
  t200 = (v6909 + v6886)
  t201 = (v7056 - v7036)
  t202 = (v7064 + v7036)
  t203 = (v7088 * v7090)
  t204 = (v7072 - v7092)
  t205 = (v7048 - v7092)
  t206 = (v7080 + v7092)
  t207 = (v7193 + v7185)
  t208 = (v7195 * v7090)
  t209 = (v7209 - v7203)
  t210 = (v7227 + v7225)
  t211 = (v7237 + v7203)
  t212 = (v7253 + v7245)
  t213 = (v7300 * v6295)
  t214 = -(v7308)
  t215 = (v7320 + v7312)
  t216 = (v7312 - v7330)
  t217 = (v7342 + v7334)
  t218 = (v7344 * v7090)
  t219 = (v7334 - v7352)
  t220 = (v7364 + v7356)
  t221 = (v7386 + v7378)
  t222 = (v7400 + v7308)
  t223 = (v7408 + v7330)
  t224 = (v7416 + v7352)
  t225 = (v7448 + v7440)
  t226 = (v7450 + v5860)
  t227 = zext<?>(v8272)
  t228 = zext<?>(v8349)
  t229 = zext<?>(v8426)
  t230 = zext<?>(v8579)
  t231 = zext<?>(v8808)
  t232 = zext<?>(v8847)
  t233 = zext<?>(v8924)
  t234 = zext<?>(v9039)
  t235 = zext<?>(v9078)
  t236 = zext<?>(v9117)
  t237 = (v9472 ^ v9458)
  t238 = zext<?>(v10577)
  t239 = zext<?>(v10730)
  t240 = zext<?>(v10959)
  t241 = zext<?>(v10998)
  t242 = zext<?>(v11189)
  t243 = zext<?>(v11266)
  t244 = (v11576 ^ v11424)
  t245 = (v11642 ^ v11424)
  t246 = (v11681 ^ v11424)
  t247 = (v11905 * v11903)
  t248 = (v11911 >> 0x20)
  t249 = (v11920 >> 0x3c)
  t250 = (v11913 >> (zext<64>(extract<7:0>(v11922)) & 0x3f))
  t251 = (v11929 ^ v11907)
  t252 = (v11936 * v11903)
  t253 = (v11943 ^ v11901)
  t254 = (v11954 * v11947)
  t255 = (v11960 ^ v11901)
  t256 = (v11962 ^ v11956)
  t257 = (v11976 * v11947)
  t258 = (v11982 ^ v11978)
  t259 = (v11991 * v11947)
  t260 = (v11997 - v11993)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v2818)
  t346 = extract<55:48>(v2818)
  t347 = extract<47:40>(v2818)
  t348 = extract<39:32>(v2818)
  t349 = extract<31:24>(v2818)
  t350 = extract<23:16>(v2818)
  t351 = extract<15:8>(v2818)
  t352 = extract<63:56>(v2992)
  t353 = extract<55:48>(v2992)
  t354 = extract<47:40>(v2992)
  t355 = extract<39:32>(v2992)
  t356 = extract<31:24>(v2992)
  t357 = extract<23:16>(v2992)
  t358 = extract<15:8>(v2992)
  t359 = extract<63:56>(v3018)
  t360 = extract<55:48>(v3018)
  t361 = extract<47:40>(v3018)
  t362 = extract<39:32>(v3018)
  t363 = extract<31:24>(v3018)
  t364 = extract<23:16>(v3018)
  t365 = extract<15:8>(v3018)
  t366 = extract<63:56>(v3044)
  t367 = extract<55:48>(v3044)
  t368 = extract<47:40>(v3044)
  t369 = extract<39:32>(v3044)
  t370 = extract<31:24>(v3044)
  t371 = extract<23:16>(v3044)
  t372 = extract<15:8>(v3044)
  t373 = extract<63:56>(v3070)
  t374 = extract<55:48>(v3070)
  t375 = extract<47:40>(v3070)
  t376 = extract<39:32>(v3070)
  t377 = extract<31:24>(v3070)
  t378 = extract<23:16>(v3070)
  t379 = extract<15:8>(v3070)
  t380 = extract<63:56>(v3083)
  t381 = extract<55:48>(v3083)
  t382 = extract<47:40>(v3083)
  t383 = extract<39:32>(v3083)
  t384 = extract<31:24>(v3083)
  t385 = extract<23:16>(v3083)
  t386 = extract<15:8>(v3083)
  t387 = extract<63:56>(v3096)
  t388 = extract<55:48>(v3096)
  t389 = extract<47:40>(v3096)
  t390 = extract<39:32>(v3096)
  t391 = extract<31:24>(v3096)
  t392 = extract<23:16>(v3096)
  t393 = extract<15:8>(v3096)
  t394 = extract<63:56>(v2831)
  t395 = extract<55:48>(v2831)
  t396 = extract<47:40>(v2831)
  t397 = extract<39:32>(v2831)
  t398 = extract<31:24>(v2831)
  t399 = extract<23:16>(v2831)
  t400 = extract<15:8>(v2831)
  t401 = (v3152 - v3143)
  t402 = (extract<31:0>(v3159) + zext<?>(v3168))
  t403 = extract<63:56>(v3205)
  t404 = extract<55:48>(v3205)
  t405 = extract<47:40>(v3205)
  t406 = extract<39:32>(v3205)
  t407 = extract<31:24>(v3205)
  t408 = extract<23:16>(v3205)
  t409 = extract<15:8>(v3205)
  t410 = extract<63:56>(v4349)
  t411 = extract<55:48>(v4349)
  t412 = extract<47:40>(v4349)
  t413 = extract<39:32>(v4349)
  t414 = extract<31:24>(v4349)
  t415 = extract<23:16>(v4349)
  t416 = extract<15:8>(v4349)
  t417 = extract<63:56>(v4589)
  t418 = extract<55:48>(v4589)
  t419 = extract<47:40>(v4589)
  t420 = extract<39:32>(v4589)
  t421 = extract<31:24>(v4589)
  t422 = extract<23:16>(v4589)
  t423 = extract<15:8>(v4589)
  t424 = extract<63:56>(v4709)
  t425 = extract<55:48>(v4709)
  t426 = extract<47:40>(v4709)
  t427 = extract<39:32>(v4709)
  t428 = extract<31:24>(v4709)
  t429 = extract<23:16>(v4709)
  t430 = extract<15:8>(v4709)
  t431 = extract<63:56>(v4747)
  t432 = extract<55:48>(v4747)
  t433 = extract<47:40>(v4747)
  t434 = extract<39:32>(v4747)
  t435 = extract<31:24>(v4747)
  t436 = extract<23:16>(v4747)
  t437 = extract<15:8>(v4747)
  t438 = (extract<31:0>(v4838) & 0x1)
  t439 = extract<63:56>(v4841)
  t440 = extract<55:48>(v4841)
  t441 = extract<47:40>(v4841)
  t442 = extract<39:32>(v4841)
  t443 = extract<31:24>(v4840)
  t444 = extract<23:16>(v4840)
  t445 = extract<15:8>(v4840)
  t446 = (extract<31:0>(v5268) & 0x1)
  t447 = extract<63:56>(v5311)
  t448 = extract<55:48>(v5311)
  t449 = extract<47:40>(v5311)
  t450 = extract<39:32>(v5311)
  t451 = extract<31:24>(v5310)
  t452 = extract<23:16>(v5310)
  t453 = extract<15:8>(v5310)
  t454 = extract<63:56>(v5340)
  t455 = extract<55:48>(v5340)
  t456 = extract<47:40>(v5340)
  t457 = extract<39:32>(v5340)
  t458 = extract<31:24>(v5340)
  t459 = extract<23:16>(v5340)
  t460 = extract<15:8>(v5340)
  t461 = extract<63:56>(v5860)
  t462 = extract<55:48>(v5860)
  t463 = extract<47:40>(v5860)
  t464 = extract<39:32>(v5860)
  t465 = extract<31:24>(v5860)
  t466 = extract<23:16>(v5860)
  t467 = extract<15:8>(v5860)
  t468 = extract<63:56>(v5989)
  t469 = extract<55:48>(v5989)
  t470 = extract<47:40>(v5989)
  t471 = extract<39:32>(v5989)
  t472 = extract<31:24>(v5989)
  t473 = extract<23:16>(v5989)
  t474 = extract<15:8>(v5989)
  t475 = (extract<31:0>(v6009) & 0x2e8df28b)
  t476 = (v5982 - v5975)
  t477 = extract<31:0>(v5989)
  t478 = (v6032 + zext<?>(v6026))
  t479 = (v5982 - v6044)
  t480 = (v6035 - (v6016 + zext<?>(v6053)))
  t481 = (v6059 + 0x1746f945)
  t482 = extract<63:56>(v6274)
  t483 = extract<55:48>(v6274)
  t484 = extract<47:40>(v6274)
  t485 = extract<39:32>(v6274)
  t486 = extract<31:24>(v6274)
  t487 = extract<23:16>(v6274)
  t488 = extract<15:8>(v6274)
  t489 = extract<63:56>(v6295)
  t490 = extract<55:48>(v6295)
  t491 = extract<47:40>(v6295)
  t492 = extract<39:32>(v6295)
  t493 = extract<31:24>(v6295)
  t494 = extract<23:16>(v6295)
  t495 = extract<15:8>(v6295)
  t496 = extract<63:56>(v6425)
  t497 = extract<55:48>(v6425)
  t498 = extract<47:40>(v6425)
  t499 = extract<39:32>(v6425)
  t500 = extract<31:24>(v6425)
  t501 = extract<23:16>(v6425)
  t502 = extract<15:8>(v6425)
  t503 = extract<63:56>(v6628)
  t504 = extract<55:48>(v6628)
  t505 = extract<47:40>(v6628)
  t506 = extract<39:32>(v6628)
  t507 = extract<31:24>(v6628)
  t508 = extract<23:16>(v6628)
  t509 = extract<15:8>(v6628)
  t510 = extract<63:56>(v6177)
  t511 = extract<55:48>(v6177)
  t512 = extract<47:40>(v6177)
  t513 = extract<39:32>(v6177)
  t514 = extract<31:24>(v6177)
  t515 = extract<23:16>(v6177)
  t516 = extract<15:8>(v6177)
  t517 = extract<63:56>(v6652)
  t518 = extract<55:48>(v6652)
  t519 = extract<47:40>(v6652)
  t520 = extract<39:32>(v6652)
  t521 = extract<31:24>(v6652)
  t522 = extract<23:16>(v6652)
  t523 = extract<15:8>(v6652)
  t524 = extract<63:56>(v6665)
  t525 = extract<55:48>(v6665)
  t526 = extract<47:40>(v6665)
  t527 = extract<39:32>(v6665)
  t528 = extract<31:24>(v6665)
  t529 = extract<23:16>(v6665)
  t530 = extract<15:8>(v6665)
  t531 = extract<63:56>(v6579)
  t532 = extract<55:48>(v6579)
  t533 = extract<47:40>(v6579)
  t534 = extract<39:32>(v6579)
  t535 = extract<31:24>(v6579)
  t536 = extract<23:16>(v6579)
  t537 = extract<15:8>(v6579)
  t538 = (((v6624 == 0) ? 0x1 : 0x0) & 0xb8)
  t539 = zext<?>(v6705)
  t540 = extract<63:56>(v6727)
  t541 = extract<55:48>(v6727)
  t542 = extract<47:40>(v6727)
  t543 = extract<39:32>(v6727)
  t544 = extract<31:24>(v6727)
  t545 = extract<23:16>(v6727)
  t546 = extract<15:8>(v6727)
  t547 = (extract<31:0>(v6935) & 0x112d85b9)
  t548 = (v6921 - v6866)
  t549 = (extract<31:0>(v6928) + zext<?>(v6947))
  t550 = (v6921 - v6962)
  t551 = (v6953 - (v6937 + zext<?>(v6971)))
  t552 = (v6977 + 0x1896c2dc)
  t553 = extract<63:56>(v7148)
  t554 = extract<55:48>(v7148)
  t555 = extract<47:40>(v7148)
  t556 = extract<39:32>(v7148)
  t557 = extract<31:24>(v7148)
  t558 = extract<23:16>(v7148)
  t559 = extract<15:8>(v7148)
  t560 = extract<63:56>(v7267)
  t561 = extract<55:48>(v7267)
  t562 = extract<47:40>(v7267)
  t563 = extract<39:32>(v7267)
  t564 = extract<31:24>(v7267)
  t565 = extract<23:16>(v7267)
  t566 = extract<15:8>(v7267)
  t567 = extract<63:56>(v7492)
  t568 = extract<55:48>(v7492)
  t569 = extract<47:40>(v7492)
  t570 = extract<39:32>(v7492)
  t571 = extract<31:24>(v7492)
  t572 = extract<23:16>(v7492)
  t573 = extract<15:8>(v7492)
  t574 = extract<63:56>(v7498)
  t575 = extract<55:48>(v7498)
  t576 = extract<47:40>(v7498)
  t577 = extract<39:32>(v7498)
  t578 = extract<31:24>(v7498)
  t579 = extract<23:16>(v7498)
  t580 = extract<15:8>(v7498)
  t581 = extract<63:56>(v7504)
  t582 = extract<55:48>(v7504)
  t583 = extract<47:40>(v7504)
  t584 = extract<39:32>(v7504)
  t585 = extract<31:24>(v7504)
  t586 = extract<23:16>(v7504)
  t587 = extract<15:8>(v7504)
  t588 = extract<63:56>(v7512)
  t589 = extract<55:48>(v7512)
  t590 = extract<47:40>(v7512)
  t591 = extract<39:32>(v7512)
  t592 = extract<31:24>(v7512)
  t593 = extract<23:16>(v7512)
  t594 = extract<15:8>(v7512)
  t595 = extract<63:56>(v7524)
  t596 = extract<55:48>(v7524)
  t597 = extract<47:40>(v7524)
  t598 = extract<39:32>(v7524)
  t599 = extract<31:24>(v7524)
  t600 = extract<23:16>(v7524)
  t601 = extract<15:8>(v7524)
  t602 = extract<63:56>(v7792)
  t603 = extract<55:48>(v7792)
  t604 = extract<47:40>(v7792)
  t605 = extract<39:32>(v7792)
  t606 = extract<31:24>(v7792)
  t607 = extract<23:16>(v7792)
  t608 = extract<15:8>(v7792)
  t609 = extract<63:56>(v7839)
  t610 = extract<55:48>(v7839)
  t611 = extract<47:40>(v7839)
  t612 = extract<39:32>(v7839)
  t613 = extract<31:24>(v7839)
  t614 = extract<23:16>(v7839)
  t615 = extract<15:8>(v7839)
  t616 = extract<63:56>(v7542)
  t617 = extract<55:48>(v7542)
  t618 = extract<47:40>(v7542)
  t619 = extract<39:32>(v7542)
  t620 = extract<31:24>(v7542)
  t621 = extract<23:16>(v7542)
  t622 = extract<15:8>(v7542)
  t623 = extract<63:56>(v7522)
  t624 = extract<55:48>(v7522)
  t625 = extract<47:40>(v7522)
  t626 = extract<39:32>(v7522)
  t627 = extract<31:24>(v7522)
  t628 = extract<23:16>(v7522)
  t629 = extract<15:8>(v7522)
  t630 = extract<63:56>(v7917)
  t631 = extract<55:48>(v7917)
  t632 = extract<47:40>(v7917)
  t633 = extract<39:32>(v7917)
  t634 = extract<31:24>(v7917)
  t635 = extract<23:16>(v7917)
  t636 = extract<15:8>(v7917)
  t637 = extract<63:56>(v7526)
  t638 = extract<55:48>(v7526)
  t639 = extract<47:40>(v7526)
  t640 = extract<39:32>(v7526)
  t641 = extract<31:24>(v7526)
  t642 = extract<23:16>(v7526)
  t643 = extract<15:8>(v7526)
  t644 = extract<63:56>(v7528)
  t645 = extract<55:48>(v7528)
  t646 = extract<47:40>(v7528)
  t647 = extract<39:32>(v7528)
  t648 = extract<31:24>(v7528)
  t649 = extract<23:16>(v7528)
  t650 = extract<15:8>(v7528)
  t651 = extract<63:56>(v7534)
  t652 = extract<55:48>(v7534)
  t653 = extract<47:40>(v7534)
  t654 = extract<39:32>(v7534)
  t655 = extract<31:24>(v7534)
  t656 = extract<23:16>(v7534)
  t657 = extract<15:8>(v7534)
  t658 = extract<63:56>(v7914)
  t659 = extract<55:48>(v7914)
  t660 = extract<47:40>(v7914)
  t661 = extract<39:32>(v7914)
  t662 = extract<31:24>(v7914)
  t663 = extract<23:16>(v7914)
  t664 = extract<15:8>(v7914)
  t665 = extract<63:56>(v7544)
  t666 = extract<55:48>(v7544)
  t667 = extract<47:40>(v7544)
  t668 = extract<39:32>(v7544)
  t669 = extract<31:24>(v7544)
  t670 = extract<23:16>(v7544)
  t671 = extract<15:8>(v7544)
  t672 = extract<63:56>(v7548)
  t673 = extract<55:48>(v7548)
  t674 = extract<47:40>(v7548)
  t675 = extract<39:32>(v7548)
  t676 = extract<31:24>(v7548)
  t677 = extract<23:16>(v7548)
  t678 = extract<15:8>(v7548)
  t679 = concat(v7605, v7606, v7607, v7608, v7609, v7610, v7611, v7612, v7586, v7587, v7588, v7589, v7590, v7591, v7592, v7593)
  t680 = concat(v7635, v7636, v7637, v7638, v7639, v7640, v7641, v7642, v7616, v7617, v7618, v7619, v7620, v7621, v7622, v7623)
  t681 = concat(v7676, v7677, v7678, v7679, v7680, v7681, v7682, v7683, v7665, v7666, v7667, v7668, v7669, v7670, v7671, v7672)
  t682 = concat(v7782, v7783, v7784, v7785, v7786, v7787, v7788, v7789, v7744, v7745, v7746, v7747, v7748, v7749, v7750, v7751)
  t683 = concat(v7972, v7973, v7974, v7975, v7976, v7977, v7978, v7979, v7961, v7962, v7963, v7964, v7965, v7966, v7967, v7968)
  t684 = concat(v7994, v7995, v7996, v7997, v7998, v7999, v8000, v8001, v7983, v7984, v7985, v7986, v7987, v7988, v7989, v7990)
  t685 = concat(v8035, v8036, v8037, v8038, v8039, v8040, v8041, v8042, v8016, v8017, v8018, v8019, v8020, v8021, v8022, v8023)
  t686 = concat(v8095, v8096, v8097, v8098, v8099, v8100, v8101, v8102, v8076, v8077, v8078, v8079, v8080, v8081, v8082, v8083)
  t687 = concat(v8125, v8126, v8127, v8128, v8129, v8130, v8131, v8132, v8106, v8107, v8108, v8109, v8110, v8111, v8112, v8113)
  t688 = concat(v8136, v8137, v8138, v8139, v8140, v8141, v8142, v8143, v8117, v8118, v8119, v8120, v8121, v8122, v8123, v8124)
  t689 = extract<63:56>(v9261)
  t690 = extract<55:48>(v9261)
  t691 = extract<47:40>(v9261)
  t692 = extract<39:32>(v9261)
  t693 = extract<31:24>(v9261)
  t694 = extract<23:16>(v9261)
  t695 = extract<15:8>(v9261)
  t696 = extract<63:56>(v9253)
  t697 = extract<55:48>(v9253)
  t698 = extract<47:40>(v9253)
  t699 = extract<39:32>(v9253)
  t700 = extract<31:24>(v9253)
  t701 = extract<23:16>(v9253)
  t702 = extract<15:8>(v9253)
  t703 = extract<63:56>(v9255)
  t704 = extract<55:48>(v9255)
  t705 = extract<47:40>(v9255)
  t706 = extract<39:32>(v9255)
  t707 = extract<31:24>(v9255)
  t708 = extract<23:16>(v9255)
  t709 = extract<15:8>(v9255)
  t710 = extract<63:56>(v9265)
  t711 = extract<55:48>(v9265)
  t712 = extract<47:40>(v9265)
  t713 = extract<39:32>(v9265)
  t714 = extract<31:24>(v9265)
  t715 = extract<23:16>(v9265)
  t716 = extract<15:8>(v9265)
  t717 = extract<63:56>(v9263)
  t718 = extract<55:48>(v9263)
  t719 = extract<47:40>(v9263)
  t720 = extract<39:32>(v9263)
  t721 = extract<31:24>(v9263)
  t722 = extract<23:16>(v9263)
  t723 = extract<15:8>(v9263)
  t724 = extract<63:56>(v9251)
  t725 = extract<55:48>(v9251)
  t726 = extract<47:40>(v9251)
  t727 = extract<39:32>(v9251)
  t728 = extract<31:24>(v9251)
  t729 = extract<23:16>(v9251)
  t730 = extract<15:8>(v9251)
  t731 = extract<63:56>(v9515)
  t732 = extract<55:48>(v9515)
  t733 = extract<47:40>(v9515)
  t734 = extract<39:32>(v9515)
  t735 = extract<31:24>(v9515)
  t736 = extract<23:16>(v9515)
  t737 = extract<15:8>(v9515)
  t738 = extract<63:56>(v9521)
  t739 = extract<55:48>(v9521)
  t740 = extract<47:40>(v9521)
  t741 = extract<39:32>(v9521)
  t742 = extract<31:24>(v9521)
  t743 = extract<23:16>(v9521)
  t744 = extract<15:8>(v9521)
  t745 = extract<63:56>(v9604)
  t746 = extract<55:48>(v9604)
  t747 = extract<47:40>(v9604)
  t748 = extract<39:32>(v9604)
  t749 = extract<31:24>(v9604)
  t750 = extract<23:16>(v9604)
  t751 = extract<15:8>(v9604)
  t752 = extract<63:56>(v9657)
  t753 = extract<55:48>(v9657)
  t754 = extract<47:40>(v9657)
  t755 = extract<39:32>(v9657)
  t756 = extract<31:24>(v9657)
  t757 = extract<23:16>(v9657)
  t758 = extract<15:8>(v9657)
  t759 = extract<63:56>(v9665)
  t760 = extract<55:48>(v9665)
  t761 = extract<47:40>(v9665)
  t762 = extract<39:32>(v9665)
  t763 = extract<31:24>(v9665)
  t764 = extract<23:16>(v9665)
  t765 = extract<15:8>(v9665)
  t766 = extract<63:56>(v9695)
  t767 = extract<55:48>(v9695)
  t768 = extract<47:40>(v9695)
  t769 = extract<39:32>(v9695)
  t770 = extract<31:24>(v9695)
  t771 = extract<23:16>(v9695)
  t772 = extract<15:8>(v9695)
  t773 = extract<63:56>(v9675)
  t774 = extract<55:48>(v9675)
  t775 = extract<47:40>(v9675)
  t776 = extract<39:32>(v9675)
  t777 = extract<31:24>(v9675)
  t778 = extract<23:16>(v9675)
  t779 = extract<15:8>(v9675)
  t780 = extract<63:56>(v9679)
  t781 = extract<55:48>(v9679)
  t782 = extract<47:40>(v9679)
  t783 = extract<39:32>(v9679)
  t784 = extract<31:24>(v9679)
  t785 = extract<23:16>(v9679)
  t786 = extract<15:8>(v9679)
  t787 = extract<63:56>(v9681)
  t788 = extract<55:48>(v9681)
  t789 = extract<47:40>(v9681)
  t790 = extract<39:32>(v9681)
  t791 = extract<31:24>(v9681)
  t792 = extract<23:16>(v9681)
  t793 = extract<15:8>(v9681)
  t794 = extract<63:56>(v10067)
  t795 = extract<55:48>(v10067)
  t796 = extract<47:40>(v10067)
  t797 = extract<39:32>(v10067)
  t798 = extract<31:24>(v10067)
  t799 = extract<23:16>(v10067)
  t800 = extract<15:8>(v10067)
  t801 = extract<63:56>(v9701)
  t802 = extract<55:48>(v9701)
  t803 = extract<47:40>(v9701)
  t804 = extract<39:32>(v9701)
  t805 = extract<31:24>(v9701)
  t806 = extract<23:16>(v9701)
  t807 = extract<15:8>(v9701)
  t808 = concat(v9829, v9830, v9831, v9832, v9833, v9834, v9835, v9836, v9818, v9819, v9820, v9821, v9822, v9823, v9824, v9825)
  t809 = concat(v9935, v9936, v9937, v9938, v9939, v9940, v9941, v9942, v9897, v9898, v9899, v9900, v9901, v9902, v9903, v9904)
  t810 = concat(v10125, v10126, v10127, v10128, v10129, v10130, v10131, v10132, v10114, v10115, v10116, v10117, v10118, v10119, v10120, v10121)
  t811 = concat(v10147, v10148, v10149, v10150, v10151, v10152, v10153, v10154, v10136, v10137, v10138, v10139, v10140, v10141, v10142, v10143)
  t812 = concat(v10248, v10249, v10250, v10251, v10252, v10253, v10254, v10255, v10229, v10230, v10231, v10232, v10233, v10234, v10235, v10236)
  t813 = concat(v10289, v10290, v10291, v10292, v10293, v10294, v10295, v10296, v10270, v10271, v10272, v10273, v10274, v10275, v10276, v10277)
  t814 = extract<63:56>(v11416)
  t815 = extract<55:48>(v11416)
  t816 = extract<47:40>(v11416)
  t817 = extract<39:32>(v11416)
  t818 = extract<31:24>(v11416)
  t819 = extract<23:16>(v11416)
  t820 = extract<15:8>(v11416)
  t821 = extract<63:56>(v11406)
  t822 = extract<55:48>(v11406)
  t823 = extract<47:40>(v11406)
  t824 = extract<39:32>(v11406)
  t825 = extract<31:24>(v11406)
  t826 = extract<23:16>(v11406)
  t827 = extract<15:8>(v11406)
  t828 = extract<63:56>(v11414)
  t829 = extract<55:48>(v11414)
  t830 = extract<47:40>(v11414)
  t831 = extract<39:32>(v11414)
  t832 = extract<31:24>(v11414)
  t833 = extract<23:16>(v11414)
  t834 = extract<15:8>(v11414)
  t835 = extract<63:56>(v11408)
  t836 = extract<55:48>(v11408)
  t837 = extract<47:40>(v11408)
  t838 = extract<39:32>(v11408)
  t839 = extract<31:24>(v11408)
  t840 = extract<23:16>(v11408)
  t841 = extract<15:8>(v11408)
  t842 = extract<63:56>(v11420)
  t843 = extract<55:48>(v11420)
  t844 = extract<47:40>(v11420)
  t845 = extract<39:32>(v11420)
  t846 = extract<31:24>(v11420)
  t847 = extract<23:16>(v11420)
  t848 = extract<15:8>(v11420)
  t849 = extract<63:56>(v11578)
  t850 = extract<55:48>(v11578)
  t851 = extract<47:40>(v11578)
  t852 = extract<39:32>(v11578)
  t853 = extract<31:24>(v11578)
  t854 = extract<23:16>(v11578)
  t855 = extract<15:8>(v11578)
  t856 = extract<63:56>(v11644)
  t857 = extract<55:48>(v11644)
  t858 = extract<47:40>(v11644)
  t859 = extract<39:32>(v11644)
  t860 = extract<31:24>(v11644)
  t861 = extract<23:16>(v11644)
  t862 = extract<15:8>(v11644)
  t863 = extract<63:56>(v11683)
  t864 = extract<55:48>(v11683)
  t865 = extract<47:40>(v11683)
  t866 = extract<39:32>(v11683)
  t867 = extract<31:24>(v11683)
  t868 = extract<23:16>(v11683)
  t869 = extract<15:8>(v11683)
  t870 = extract<63:56>(v11717)
  t871 = extract<55:48>(v11717)
  t872 = extract<47:40>(v11717)
  t873 = extract<39:32>(v11717)
  t874 = extract<31:24>(v11717)
  t875 = extract<23:16>(v11717)
  t876 = extract<15:8>(v11717)
  t877 = extract<63:56>(v11827)
  t878 = extract<55:48>(v11827)
  t879 = extract<47:40>(v11827)
  t880 = extract<39:32>(v11827)
  t881 = extract<31:24>(v11827)
  t882 = extract<23:16>(v11827)
  t883 = extract<15:8>(v11827)
  t884 = extract<7:0>(v11993)
  t885 = (0x2 * extract<7:0>(v11993))
  t886 = (0x3 * extract<7:0>(v11993))
  t887 = (0x4 * extract<7:0>(v11993))
  t888 = (0x5 * extract<7:0>(v11993))
  t889 = (0x6 * extract<7:0>(v11993))
  t890 = (0x7 * extract<7:0>(v11993))
  t891 = (0x8 * extract<7:0>(v11993))
  t892 = (0x9 * extract<7:0>(v11993))
  t893 = (0xa * extract<7:0>(v11993))
  t894 = (0xb * extract<7:0>(v11993))
  t895 = (0xc * extract<7:0>(v11993))
  t896 = (0xd * extract<7:0>(v11993))
  t897 = (0xe * extract<7:0>(v11993))
  t898 = (0xf * extract<7:0>(v11993))
  t899 = (0x10 * extract<7:0>(v11993))
  t900 = (0x11 * extract<7:0>(v11993))
  t901 = (0x12 * extract<7:0>(v11993))
  t902 = (0x13 * extract<7:0>(v11993))
  t903 = (0x14 * extract<7:0>(v11993))
  t904 = (0x15 * extract<7:0>(v11993))
  t905 = (0x16 * extract<7:0>(v11993))
  t906 = (0x17 * extract<7:0>(v11993))
  t907 = (0x18 * extract<7:0>(v11993))
  t908 = (0x19 * extract<7:0>(v11993))
  t909 = (0x1a * extract<7:0>(v11993))
  t910 = (0x1b * extract<7:0>(v11993))
  t911 = (0x1c * extract<7:0>(v11993))
  t912 = (0x1d * extract<7:0>(v11993))
  t913 = (0x1e * extract<7:0>(v11993))
  t914 = (0x1f * extract<7:0>(v11993))
  t915 = (0x20 * extract<7:0>(v11993))
  t916 = (0x21 * extract<7:0>(v11993))
  t917 = (0x22 * extract<7:0>(v11993))
  t918 = (0x23 * extract<7:0>(v11993))
  t919 = (0x24 * extract<7:0>(v11993))
  t920 = (0x25 * extract<7:0>(v11993))
  t921 = (0x26 * extract<7:0>(v11993))
  t922 = (0x27 * extract<7:0>(v11993))
  t923 = (0x28 * extract<7:0>(v11993))
  t924 = (0x29 * extract<7:0>(v11993))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cb618e: mov rax, qword ptr [r12]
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

    // 0x142965133: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2890;

    // 0x14296513a: add r8, rax
    r8 = v3769;

    // 0x142965195: imul rsi, rbx
    rsi = v3852;

    // 0x1429651f9: add rcx, rsi
    rcx = v3964;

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
    rcx = v5804;

    // 0x1429657ff: add rsi, rcx
    rsi = t116;

    // 0x142965802: add rax, qword ptr [rbp - 0x88]
    rax = t117;

    // 0x142965809: add rax, rdx
    rax = v5830;

    // 0x142965816: add rcx, rax
    rcx = t118;

    // 0x14296581d: add rcx, rsi
    rcx = v5848;

    // 0x142965824: mov r11, qword ptr [rbp - 0x40]
    r11 = v2818;

    // 0x142965828: sub r11, qword ptr [rbp - 0xb0]
    r11 = t119;

    // 0x142965839: add r11, rax
    r11 = t120;

    // 0x142965846: mov r8, r10
    r8 = v4458;

    // 0x142965849: and rax, r10
    rax = t121;

    // 0x14296584c: add rax, rax
    rax = t122;

    // 0x142965859: add rsi, r10
    rsi = t123;

    // 0x14296585c: mov rdi, rsi
    rdi = v5920;

    // 0x14296585f: sub rsi, rax
    rsi = t124;

    // 0x142965862: mov al, byte ptr [rbp - 2]
    rax = t125;

    // 0x142965865: or al, byte ptr [rbp - 1]
    rax = t126;

    // 0x14296586e: mov r15, qword ptr [rbp - 0x60]
    r15 = v5311;

    // 0x142965872: or rdx, r15
    rdx = v5956;

    // 0x142965875: mov rax, rdx
    rax = v5958;

    // 0x142965878: imul rax, r11
    rax = t127;

    // 0x142965886: mov r12, r10
    r12 = v4458;

    // 0x142965889: and r12, r9
    r12 = t128;

    // 0x14296588c: and rdi, r9
    rdi = t129;

    // 0x14296588f: shr r10, 0x22
    r10 = t130;

    // 0x142965897: mov r13, r8
    r13 = v5901;

    // 0x14296589a: shr r13, 0x21
    r13 = t131;

    // 0x14296589e: and r13d, 0x2e8df28b
    r13 = t132;

    // 0x1429658a8: mov r12d, r10d
    r12 = t133;

    // 0x1429658ab: adc r12d, 0
    r12 = t134;

    // 0x1429658af: and rsi, r9
    rsi = t135;

    // 0x1429658b5: sbb r12d, r13d
    r12 = t136;

    // 0x1429658b8: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3881;

    // 0x1429658bf: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3987;

    // 0x1429658c6: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4292;

    // 0x1429658d1: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3700;

    // 0x1429658dc: add rcx, rsi
    rcx = t137;

    // 0x1429658df: add r12d, 0x1746f945
    r12 = t138;

    // 0x1429658e6: shl r12, 0x22
    r12 = t139;

    // 0x1429658ea: add rcx, r12
    rcx = t140;

    // 0x1429658ed: sub rcx, rax
    rcx = t141;

    // 0x1429658f0: sub r11, rax
    r11 = t142;

    // 0x1429658f3: add rax, qword ptr [rbp - 0xc8]
    rax = t143;

    // 0x1429658fa: mov r9, qword ptr [rbp - 0x18]
    r9 = v5682;

    // 0x142965902: sub r11, rcx
    r11 = v6135;

    // 0x142965905: add rax, rcx
    rax = v6143;

    // 0x14296590c: add rax, r11
    rax = v6165;

    // 0x14296590f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2831;

    // 0x142965913: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3083;

    // 0x14296591a: sub rcx, rsi
    rcx = t144;

    // 0x14296591d: imul rdx, rcx
    rdx = t145;

    // 0x142965921: mov rdi, r14
    rdi = v5399;

    // 0x142965924: sub rdi, rsi
    rdi = t146;

    // 0x142965927: add rsi, rdx
    rsi = t147;

    // 0x14296592a: sub rdi, rdx
    rdi = t148;

    // 0x14296592d: sub rcx, rdx
    rcx = t149;

    // 0x142965934: mov r11, r9
    r11 = v6151;

    // 0x142965937: add rsi, rdi
    rsi = v6211;

    // 0x14296593a: sub rcx, rdi
    rcx = v6227;

    // 0x142965941: mov r12, rbx
    r12 = v5710;

    // 0x14296594b: add rcx, rsi
    rcx = v6241;

    // 0x142965952: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4841;

    // 0x142965956: or rsi, qword ptr [rbp - 0xa8]
    rsi = t150;

    // 0x14296596b: mov r13, qword ptr [rbp - 0x58]
    r13 = v3018;

    // 0x14296596f: imul rdi, r13
    rdi = t151;

    // 0x142965973: mov r9, rsi
    r9 = v6295;

    // 0x142965976: mov r14, rsi
    r14 = v6295;

    // 0x14296597d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5237;

    // 0x142965981: or r9, rbx
    r9 = t152;

    // 0x142965984: mov r10, r9
    r10 = v6329;

    // 0x142965987: imul r10, r13
    r10 = t153;

    // 0x142965995: mov rsi, r10
    rsi = v6338;

    // 0x142965998: imul rsi, rcx
    rsi = t154;

    // 0x14296599c: add rsi, rdi
    rsi = t155;

    // 0x14296599f: imul r10, rdx
    r10 = t156;

    // 0x1429659ad: mov rdi, r13
    rdi = v6306;

    // 0x1429659b0: imul rdx, r13
    rdx = t157;

    // 0x1429659b4: imul rdi, rcx
    rdi = t158;

    // 0x1429659b8: add rdx, r10
    rdx = t159;

    // 0x1429659bb: add rdi, r10
    rdi = t160;

    // 0x1429659be: mov r13, r15
    r13 = v5956;

    // 0x1429659c1: imul rdx, r15
    rdx = t161;

    // 0x1429659c5: add rsi, rdx
    rsi = t162;

    // 0x1429659c8: sub rdi, rdx
    rdi = t163;

    // 0x1429659cb: mov rdx, r12
    rdx = v6261;

    // 0x1429659ce: or rdx, r11
    rdx = v6239;

    // 0x1429659d5: add rdi, rsi
    rdi = v6396;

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
    rdi = v5956;

    // 0x142965a58: imul rsi, rdi
    rsi = t164;

    // 0x142965a5c: add rsi, r10
    rsi = t165;

    // 0x142965a5f: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4747;

    // 0x142965a66: or r15, qword ptr [rbp - 0xd0]
    r15 = t166;

    // 0x142965a6d: mov r11, qword ptr [rbp - 0x120]
    r11 = v3044;

    // 0x142965a74: mov r14, qword ptr [rbp - 0x118]
    r14 = v3109;

    // 0x142965a7b: sub r11, r14
    r11 = t167;

    // 0x142965a88: or r15, qword ptr [rbp - 0xd8]
    r15 = t168;

    // 0x142965a8f: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x142965a93: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5860;

    // 0x142965a9e: mov rax, qword ptr [rbp - 0x50]
    rax = v6274;

    // 0x142965aa6: mov rax, qword ptr [rbp - 0x58]
    rax = v6425;

    // 0x142965ab8: setne al
    rax = t169;

    // 0x142965abb: or al, r10b
    rax = t169;

    // 0x142965abe: and al, cl
    rax = t170;

    // 0x142965ac0: movzx eax, al
    rax = t171;

    // 0x142965ac3: or rax, r12
    rax = t172;

    // 0x142965ac6: or rax, rdi
    rax = t173;

    // 0x142965ac9: imul rax, r11
    rax = t174;

    // 0x142965acd: add rax, r14
    rax = t175;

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
    rax = t176;

    // 0x142965b49: add rax, rax
    rax = t177;

    // 0x142965b56: lea rsi, [r8 + r13]
    rsi = t178;

    // 0x142965b5a: mov rcx, rsi
    rcx = v6868;

    // 0x142965b5d: sub rsi, rax
    rsi = t179;

    // 0x142965b6f: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3096;

    // 0x142965b76: imul r10, rdi
    r10 = t180;

    // 0x142965b7a: mov rax, qword ptr [rbp - 0x10]
    rax = v6295;

    // 0x142965b7e: mov r15, qword ptr [rbp - 0x30]
    r15 = v4498;

    // 0x142965b82: or rax, r15
    rax = v6890;

    // 0x142965b85: imul rax, rdi
    rax = t181;

    // 0x142965b93: mov rdx, rax
    rdx = v6901;

    // 0x142965b96: imul rdx, r14
    rdx = t182;

    // 0x142965b9e: imul r9, rdi
    r9 = t183;

    // 0x142965bac: and rcx, r11
    rcx = t184;

    // 0x142965baf: shr r8, 0x23
    r8 = t185;

    // 0x142965bb3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5989;

    // 0x142965bb7: and ebx, 0x112d85b9
    rbx = t186;

    // 0x142965bc0: adc r8d, 0
    r8 = t187;

    // 0x142965bc4: and rsi, r11
    rsi = t188;

    // 0x142965bca: sbb r8d, ebx
    r8 = t189;

    // 0x142965bcd: imul rax, r12
    rax = t190;

    // 0x142965bd1: add r8d, 0x1896c2dc
    r8 = t191;

    // 0x142965bd8: shl r8, 0x23
    r8 = t192;

    // 0x142965bdc: add r8, rsi
    r8 = t193;

    // 0x142965bdf: imul rdi, r14
    rdi = t194;

    // 0x142965be3: add r9, rax
    r9 = t195;

    // 0x142965be6: add r8, r9
    r8 = t196;

    // 0x142965be9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5237;

    // 0x142965bed: imul r8, rbx
    r8 = v7026;

    // 0x142965bf1: sub rax, r8
    rax = t197;

    // 0x142965bf4: add rax, rdi
    rax = t198;

    // 0x142965bf7: add r9, qword ptr [rbp - 0x80]
    r9 = t199;

    // 0x142965bfb: add rdx, r10
    rdx = t200;

    // 0x142965bfe: sub r9, r8
    r9 = t201;

    // 0x142965c01: add rdx, r8
    rdx = t202;

    // 0x142965c04: mov rcx, rax
    rcx = v7048;

    // 0x142965c07: mov r8, qword ptr [rbp - 0x60]
    r8 = v5311;

    // 0x142965c0b: imul rcx, r8
    rcx = t203;

    // 0x142965c0f: sub r9, rcx
    r9 = t204;

    // 0x142965c12: sub rax, rcx
    rax = t205;

    // 0x142965c15: add rdx, rcx
    rdx = t206;

    // 0x142965c18: mov r11, qword ptr [rbp - 0x18]
    r11 = v5682;

    // 0x142965c20: sub rax, r9
    rax = v7104;

    // 0x142965c23: add rdx, r9
    rdx = v7112;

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
    rcx = t207;

    // 0x142965c6c: imul rcx, r8
    rcx = t208;

    // 0x142965c70: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5768;

    // 0x142965c74: sub rdx, rax
    rdx = v7207;

    // 0x142965c77: sub rdx, rcx
    rdx = t209;

    // 0x142965c7a: mov rdi, rdx
    rdi = v7217;

    // 0x142965c87: add rdx, rdi
    rdx = t210;

    // 0x142965c8a: add rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x142965c91: add rax, rcx
    rax = t211;

    // 0x142965c9e: add rcx, rax
    rcx = t212;

    // 0x142965ca5: add rcx, rdx
    rcx = v7255;

    // 0x142965cd6: add rcx, rdx
    rcx = v7298;

    // 0x142965cd9: imul rcx, qword ptr [rbp - 0x10]
    rcx = t213;

    // 0x142965cde: sub rdx, rcx
    rdx = t214;

    // 0x142965ceb: add rsi, rdx
    rsi = t215;

    // 0x142965cee: imul rsi, rbx
    rsi = v7322;

    // 0x142965cf2: sub rdx, rsi
    rdx = t216;

    // 0x142965cff: add rdi, rdx
    rdi = t217;

    // 0x142965d02: imul rdi, r8
    rdi = t218;

    // 0x142965d06: sub rdx, rdi
    rdx = t219;

    // 0x142965d13: add r8, rdx
    r8 = t220;

    // 0x142965d1a: sub rdx, r8
    rdx = v7356;

    // 0x142965d27: add r9, rdx
    r9 = t221;

    // 0x142965d2e: add rax, qword ptr [rbp - 0x90]
    rax = v3005;

    // 0x142965d35: add rax, rcx
    rax = t222;

    // 0x142965d38: add rax, rsi
    rax = t223;

    // 0x142965d3b: add rax, rdi
    rax = t224;

    // 0x142965d3e: add rax, r8
    rax = v7424;

    // 0x142965d41: add rax, r9
    rax = v7432;

    // 0x142965d4e: add rcx, rax
    rcx = t225;

    // 0x142965d51: add rcx, qword ptr [rbp - 0x20]
    rcx = t226;

    // 0x142965d5c: pop rbp
    rbp = v2057;

    // 0x140422f51: mov rsp, r12
    rsp = v7156;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6177;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6652;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6665;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6579;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6727;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6830;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7148;

    // 0x14038d2f8: pop rax
    rax = v7524;

    // 0x14038d313: pop rax
    rax = v7792;

    // 0x14038d3d5: pop rbx
    rbx = v7542;

    // 0x14038d3d6: pop rax
    rax = v7839;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v7901;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8217;

    // 0x14038efcd: mov rsp, r12
    rsp = v8184;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t227;
    zmm0 = t228;
    zmm0 = t229;
    zmm0 = t230;
    zmm0 = t231;
    zmm0 = t232;
    zmm0 = t233;
    zmm0 = t234;
    zmm0 = t235;
    zmm0 = t236;

    // 0x14038f004: mov r12, rsp
    r12 = v8257;

    // 0x140ed4edd: mov rcx, qword ptr [r12]
    rcx = v7492;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v7504;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v7512;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v7534;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v7914;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v7544;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v9389;

    // 0x140080a06: mov rbp, rsp
    rbp = v9428;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v9359;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v7548;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v9413;

    // 0x140080a3f: xor rsi, rcx
    rsi = t237;

    // 0x140080a59: cmove r11, r8
    r11 = v9462;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v9491;

    // 0x140080a62: mov r8, qword ptr [r12 + 0x28]
    r8 = v7498;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v7512;

    // 0x140080a6f: cmove rbx, r8
    rbx = v9511;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v9460;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v7914;

    // 0x140080a84: cmove r14, rcx
    r14 = v9458;

    // 0x140080a91: cmovne r9, r8
    r9 = v9534;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v9474;

    // 0x140080ace: cmovne rax, rdi
    rax = v9483;

    // 0x140080ad6: pop rbp
    rbp = v9411;

    // 0x1403fe230: mov rsp, r12
    rsp = v9232;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v9509;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v9536;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v7504;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9515;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v7522;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v9517;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v7526;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v7528;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9322;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9521;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v9604;

    // 0x14038d2f8: pop rax
    rax = v9677;

    // 0x14038d313: pop rax
    rax = v9945;

    // 0x14038d3d5: pop rbx
    rbx = v9695;

    // 0x14038d3d6: pop rax
    rax = v9992;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v10054;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v10370;

    // 0x14038efcd: mov rsp, r12
    rsp = v10337;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t238;
    zmm0 = t239;
    zmm0 = t240;
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;

    // 0x14038f004: mov r12, rsp
    r12 = v10410;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v9657;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v9665;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v9679;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v9681;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v10067;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v9701;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t244;

    // 0x141d0f943: xor rsi, rdx
    rsi = t245;

    // 0x141d0f964: xor rcx, rdx
    rcx = t246;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v11607;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v11683;

    // 0x14045d391: mov rsp, r12
    rsp = v11381;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11717;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v11563;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v11578;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v9675;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v11644;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v11662;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11683;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11715;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v11833;

    // 0x1401b0888: mov rdi, rcx
    rdi = v11777;

    // 0x1401b0895: mov rdx, rcx
    rdx = v11777;

    // 0x1401b0898: imul rdx, rax
    rdx = t247;

    // 0x1401b089c: mov rbx, rdx
    rbx = v11907;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t248;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v11907;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t249;

    // 0x1401b08aa: shr rbx, cl
    rbx = t250;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t251;

    // 0x1401b08b0: imul rbx, rax
    rbx = t252;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t253;

    // 0x1401b08c1: imul rax, rbx
    rax = t254;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t255;

    // 0x1401b08d2: xor rcx, rax
    rcx = t256;

    // 0x1401b08df: imul rax, rbx
    rax = t257;

    // 0x1401b08ed: xor r8, rax
    r8 = t258;

    // 0x1401b08fa: imul rax, rbx
    rax = t259;

    // 0x1401b0905: sub r9, rax
    r9 = t260;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140477130: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cb619f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cb61ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141cb61c2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142964e3a: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142964e49: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142964e55: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t345;
    *(uint8_t*)0x7fff001fedf6 = t346;
    *(uint8_t*)0x7fff001fedf5 = t347;
    *(uint8_t*)0x7fff001fedf4 = t348;
    *(uint8_t*)0x7fff001fedf3 = t349;
    *(uint8_t*)0x7fff001fedf2 = t350;
    *(uint8_t*)0x7fff001fedf1 = t351;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x142964e66: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x142964e81: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6097c543b4be831d;

    // 0x142964e94: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6097c543b4be831e;

    // 0x142964ea5: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2890;

    // 0x142964eb9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2909;

    // 0x142964ed5: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v2948;

    // 0x142964ee0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x142964ef2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t352;
    *(uint8_t*)0x7fff001fed96 = t353;
    *(uint8_t*)0x7fff001fed95 = t354;
    *(uint8_t*)0x7fff001fed94 = t355;
    *(uint8_t*)0x7fff001fed93 = t356;
    *(uint8_t*)0x7fff001fed92 = t357;
    *(uint8_t*)0x7fff001fed91 = t358;
    *(uint64_t*)0x7fff001fed90 = v2992;

    // 0x142964f01: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3005;

    // 0x142964f10: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t359;
    *(uint8_t*)0x7fff001fedde = t360;
    *(uint8_t*)0x7fff001feddd = t361;
    *(uint8_t*)0x7fff001feddc = t362;
    *(uint8_t*)0x7fff001feddb = t363;
    *(uint8_t*)0x7fff001fedda = t364;
    *(uint8_t*)0x7fff001fedd9 = t365;
    *(uint64_t*)0x7fff001fedd8 = v3018;

    // 0x142964f1c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3031;

    // 0x142964f28: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t366;
    *(uint8_t*)0x7fff001fed16 = t367;
    *(uint8_t*)0x7fff001fed15 = t368;
    *(uint8_t*)0x7fff001fed14 = t369;
    *(uint8_t*)0x7fff001fed13 = t370;
    *(uint8_t*)0x7fff001fed12 = t371;
    *(uint8_t*)0x7fff001fed11 = t372;
    *(uint64_t*)0x7fff001fed10 = v3044;

    // 0x142964f37: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3057;

    // 0x142964f46: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t373;
    *(uint8_t*)0x7fff001fedb6 = t374;
    *(uint8_t*)0x7fff001fedb5 = t375;
    *(uint8_t*)0x7fff001fedb4 = t376;
    *(uint8_t*)0x7fff001fedb3 = t377;
    *(uint8_t*)0x7fff001fedb2 = t378;
    *(uint8_t*)0x7fff001fedb1 = t379;
    *(uint64_t*)0x7fff001fedb0 = v3070;

    // 0x142964f52: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t380;
    *(uint8_t*)0x7fff001fed26 = t381;
    *(uint8_t*)0x7fff001fed25 = t382;
    *(uint8_t*)0x7fff001fed24 = t383;
    *(uint8_t*)0x7fff001fed23 = t384;
    *(uint8_t*)0x7fff001fed22 = t385;
    *(uint8_t*)0x7fff001fed21 = t386;
    *(uint64_t*)0x7fff001fed20 = v3083;

    // 0x142964f61: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t387;
    *(uint8_t*)0x7fff001fed06 = t388;
    *(uint8_t*)0x7fff001fed05 = t389;
    *(uint8_t*)0x7fff001fed04 = t390;
    *(uint8_t*)0x7fff001fed03 = t391;
    *(uint8_t*)0x7fff001fed02 = t392;
    *(uint8_t*)0x7fff001fed01 = t393;
    *(uint64_t*)0x7fff001fed00 = v3096;

    // 0x142964f70: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3109;

    // 0x142964f92: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t394;
    *(uint8_t*)0x7fff001fede6 = t395;
    *(uint8_t*)0x7fff001fede5 = t396;
    *(uint8_t*)0x7fff001fede4 = t397;
    *(uint8_t*)0x7fff001fede3 = t398;
    *(uint8_t*)0x7fff001fede2 = t399;
    *(uint8_t*)0x7fff001fede1 = t400;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x142964fa7: cmp rcx, rax
    *(bytes<0>*)<sym> = t401;

    // 0x142964faa: adc r9d, 0
    *(bytes<0>*)<sym> = t402;

    // 0x142964fbc: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t403;
    *(uint8_t*)0x7fff001fee0e = t404;
    *(uint8_t*)0x7fff001fee0d = t405;
    *(uint8_t*)0x7fff001fee0c = t406;
    *(uint8_t*)0x7fff001fee0b = t407;
    *(uint8_t*)0x7fff001fee0a = t408;
    *(uint8_t*)0x7fff001fee09 = t409;
    *(uint64_t*)0x7fff001fee08 = v3205;

    // 0x142964fef: mov qword ptr [rbp - 0x78], r12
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
    *(bytes<0>*)<sym> = 0xf2084819a982d9dc;

    // 0x1429650bc: mov dword ptr [rax + r9], r10d
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1429650cc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1df9bcac1ad10f22;

    // 0x1429650d5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3667;

    // 0x1429650e3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1df9bcac1ad10f21;

    // 0x1429650f9: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3700;

    // 0x14296515a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3804;

    // 0x14296519c: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v3881;

    // 0x1429651f5: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3639;

    // 0x1429651fc: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3987;

    // 0x1429652ec: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4252;

    // 0x142965300: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v4273;

    // 0x14296530b: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4292;

    // 0x142965315: mov qword ptr [rbp - 0x108], r15
    *(uint64_t*)0x7fff001fed28 = v4307;

    // 0x142965333: mov qword ptr [r10 + r9], rax
    *(uint8_t*)0x7fff001ff07f = t410;
    *(uint8_t*)0x7fff001ff07e = t411;
    *(uint8_t*)0x7fff001ff07d = t412;
    *(uint8_t*)0x7fff001ff07c = t413;
    *(uint8_t*)0x7fff001ff07b = t414;
    *(uint8_t*)0x7fff001ff07a = t415;
    *(uint8_t*)0x7fff001ff079 = t416;
    *(uint64_t*)0x7fff001ff078 = v4349;

    // 0x14296536b: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x7f;
    *(uint8_t*)0x7fff001ff084 = 0xff;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x1f;
    *(uint8_t*)0x7fff001ff081 = 0xf2;
    *(uint64_t*)0x7fff001ff080 = v4404;

    // 0x142965385: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf8aa0d16b358c18b;

    // 0x1429653c0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4498;

    // 0x14296540a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t417;
    *(uint8_t*)0x7fff001fed66 = t418;
    *(uint8_t*)0x7fff001fed65 = t419;
    *(uint8_t*)0x7fff001fed64 = t420;
    *(uint8_t*)0x7fff001fed63 = t421;
    *(uint8_t*)0x7fff001fed62 = t422;
    *(uint8_t*)0x7fff001fed61 = t423;
    *(uint64_t*)0x7fff001fed60 = v4589;

    // 0x142965472: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t424;
    *(uint8_t*)0x7fff001fed5e = t425;
    *(uint8_t*)0x7fff001fed5d = t426;
    *(uint8_t*)0x7fff001fed5c = t427;
    *(uint8_t*)0x7fff001fed5b = t428;
    *(uint8_t*)0x7fff001fed5a = t429;
    *(uint8_t*)0x7fff001fed59 = t430;
    *(uint64_t*)0x7fff001fed58 = v4709;

    // 0x142965493: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t431;
    *(uint8_t*)0x7fff001fed76 = t432;
    *(uint8_t*)0x7fff001fed75 = t433;
    *(uint8_t*)0x7fff001fed74 = t434;
    *(uint8_t*)0x7fff001fed73 = t435;
    *(uint8_t*)0x7fff001fed72 = t436;
    *(uint8_t*)0x7fff001fed71 = t437;
    *(uint64_t*)0x7fff001fed70 = v4747;

    // 0x1429654b0: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4788;

    // 0x1429654d9: and eax, r9d
    *(bytes<0>*)<sym> = t438;

    // 0x1429654df: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint8_t*)0x7fff001fee23 = t443;
    *(uint8_t*)0x7fff001fee22 = t444;
    *(uint8_t*)0x7fff001fee21 = t445;
    *(uint64_t*)0x7fff001fee20 = v4841;

    // 0x142965629: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5237;

    // 0x142965660: and r13d, r11d
    *(bytes<0>*)<sym> = t446;

    // 0x142965663: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t447;
    *(uint8_t*)0x7fff001fedd6 = t448;
    *(uint8_t*)0x7fff001fedd5 = t449;
    *(uint8_t*)0x7fff001fedd4 = t450;
    *(uint8_t*)0x7fff001fedd3 = t451;
    *(uint8_t*)0x7fff001fedd2 = t452;
    *(uint8_t*)0x7fff001fedd1 = t453;
    *(uint64_t*)0x7fff001fedd0 = v5311;

    // 0x142965671: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t454;
    *(uint8_t*)0x7fff001fed56 = t455;
    *(uint8_t*)0x7fff001fed55 = t456;
    *(uint8_t*)0x7fff001fed54 = t457;
    *(uint8_t*)0x7fff001fed53 = t458;
    *(uint8_t*)0x7fff001fed52 = t459;
    *(uint8_t*)0x7fff001fed51 = t460;
    *(uint64_t*)0x7fff001fed50 = v5340;

    // 0x14296579d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5682;

    // 0x1429657e2: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5768;

    // 0x142965820: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t461;
    *(uint8_t*)0x7fff001fee16 = t462;
    *(uint8_t*)0x7fff001fee15 = t463;
    *(uint8_t*)0x7fff001fee14 = t464;
    *(uint8_t*)0x7fff001fee13 = t465;
    *(uint8_t*)0x7fff001fee12 = t466;
    *(uint8_t*)0x7fff001fee11 = t467;
    *(uint64_t*)0x7fff001fee10 = v5860;

    // 0x142965893: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t468;
    *(uint8_t*)0x7fff001fedf6 = t469;
    *(uint8_t*)0x7fff001fedf5 = t470;
    *(uint8_t*)0x7fff001fedf4 = t471;
    *(uint8_t*)0x7fff001fedf3 = t472;
    *(uint8_t*)0x7fff001fedf2 = t473;
    *(uint8_t*)0x7fff001fedf1 = t474;
    *(uint64_t*)0x7fff001fedf0 = v5989;

    // 0x14296589e: and r13d, 0x2e8df28b
    *(bytes<0>*)<sym> = t475;

    // 0x1429658a5: cmp rdi, r12
    *(bytes<0>*)<sym> = t476;

    // 0x1429658a8: mov r12d, r10d
    *(bytes<0>*)<sym> = t477;

    // 0x1429658ab: adc r12d, 0
    *(bytes<0>*)<sym> = t478;

    // 0x1429658b2: cmp rdi, rsi
    *(bytes<0>*)<sym> = t479;

    // 0x1429658b5: sbb r12d, r13d
    *(bytes<0>*)<sym> = t480;

    // 0x1429658cd: mov qword ptr [r9 + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v6070;

    // 0x1429658df: add r12d, 0x1746f945
    *(bytes<0>*)<sym> = t481;

    // 0x142965944: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v5710;

    // 0x14296594e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t482;
    *(uint8_t*)0x7fff001fede6 = t483;
    *(uint8_t*)0x7fff001fede5 = t484;
    *(uint8_t*)0x7fff001fede4 = t485;
    *(uint8_t*)0x7fff001fede3 = t486;
    *(uint8_t*)0x7fff001fede2 = t487;
    *(uint8_t*)0x7fff001fede1 = t488;
    *(uint64_t*)0x7fff001fede0 = v6274;

    // 0x142965979: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
    *(uint64_t*)0x7fff001fee20 = v6295;

    // 0x1429659d8: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t496;
    *(uint8_t*)0x7fff001fedde = t497;
    *(uint8_t*)0x7fff001feddd = t498;
    *(uint8_t*)0x7fff001feddc = t499;
    *(uint8_t*)0x7fff001feddb = t500;
    *(uint8_t*)0x7fff001fedda = t501;
    *(uint8_t*)0x7fff001fedd9 = t502;
    *(uint64_t*)0x7fff001fedd8 = v6425;

    // 0x142965a97: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v6628;

    // 0x142965a9a: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v6177;

    // 0x142965aa2: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t517;
    *(uint8_t*)0x7fff001fee76 = t518;
    *(uint8_t*)0x7fff001fee75 = t519;
    *(uint8_t*)0x7fff001fee74 = t520;
    *(uint8_t*)0x7fff001fee73 = t521;
    *(uint8_t*)0x7fff001fee72 = t522;
    *(uint8_t*)0x7fff001fee71 = t523;
    *(uint64_t*)0x7fff001fee70 = v6652;

    // 0x142965aaa: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t524;
    *(uint8_t*)0x7fff001fef2e = t525;
    *(uint8_t*)0x7fff001fef2d = t526;
    *(uint8_t*)0x7fff001fef2c = t527;
    *(uint8_t*)0x7fff001fef2b = t528;
    *(uint8_t*)0x7fff001fef2a = t529;
    *(uint8_t*)0x7fff001fef29 = t530;
    *(uint64_t*)0x7fff001fef28 = v6665;

    // 0x142965ab1: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t531;
    *(uint8_t*)0x7fff001fef36 = t532;
    *(uint8_t*)0x7fff001fef35 = t533;
    *(uint8_t*)0x7fff001fef34 = t534;
    *(uint8_t*)0x7fff001fef33 = t535;
    *(uint8_t*)0x7fff001fef32 = t536;
    *(uint8_t*)0x7fff001fef31 = t537;
    *(uint64_t*)0x7fff001fef30 = v6579;

    // 0x142965ac0: movzx eax, al
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x142965ad0: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t540;
    *(uint8_t*)0x7fff001fef46 = t541;
    *(uint8_t*)0x7fff001fef45 = t542;
    *(uint8_t*)0x7fff001fef44 = t543;
    *(uint8_t*)0x7fff001fef43 = t544;
    *(uint8_t*)0x7fff001fef42 = t545;
    *(uint8_t*)0x7fff001fef41 = t546;
    *(uint64_t*)0x7fff001fef40 = v6727;

    // 0x142965b35: mov qword ptr [r15 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v6830;

    // 0x142965bb7: and ebx, 0x112d85b9
    *(bytes<0>*)<sym> = t547;

    // 0x142965bbd: cmp rcx, r13
    *(bytes<0>*)<sym> = t548;

    // 0x142965bc0: adc r8d, 0
    *(bytes<0>*)<sym> = t549;

    // 0x142965bc7: cmp rcx, rsi
    *(bytes<0>*)<sym> = t550;

    // 0x142965bca: sbb r8d, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x142965bd1: add r8d, 0x1896c2dc
    *(bytes<0>*)<sym> = t552;

    // 0x142965c38: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
    *(uint64_t*)0x7fff001fefb0 = v7148;

    // 0x142965ca8: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v7267;

    // 0x140422f61: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x2f;
    *(uint64_t*)0x7fff001feff8 = 0x140422f65;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t567;
    *(uint8_t*)0x7fff001fee3e = t568;
    *(uint8_t*)0x7fff001fee3d = t569;
    *(uint8_t*)0x7fff001fee3c = t570;
    *(uint8_t*)0x7fff001fee3b = t571;
    *(uint8_t*)0x7fff001fee3a = t572;
    *(uint8_t*)0x7fff001fee39 = t573;
    *(uint64_t*)0x7fff001fee38 = v7492;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t574;
    *(uint8_t*)0x7fff001fee66 = t575;
    *(uint8_t*)0x7fff001fee65 = t576;
    *(uint8_t*)0x7fff001fee64 = t577;
    *(uint8_t*)0x7fff001fee63 = t578;
    *(uint8_t*)0x7fff001fee62 = t579;
    *(uint8_t*)0x7fff001fee61 = t580;
    *(uint64_t*)0x7fff001fee60 = v7498;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v7502;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t581;
    *(uint8_t*)0x7fff001fee86 = t582;
    *(uint8_t*)0x7fff001fee85 = t583;
    *(uint8_t*)0x7fff001fee84 = t584;
    *(uint8_t*)0x7fff001fee83 = t585;
    *(uint8_t*)0x7fff001fee82 = t586;
    *(uint8_t*)0x7fff001fee81 = t587;
    *(uint64_t*)0x7fff001fee80 = v7504;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t588;
    *(uint8_t*)0x7fff001feebe = t589;
    *(uint8_t*)0x7fff001feebd = t590;
    *(uint8_t*)0x7fff001feebc = t591;
    *(uint8_t*)0x7fff001feebb = t592;
    *(uint8_t*)0x7fff001feeba = t593;
    *(uint8_t*)0x7fff001feeb9 = t594;
    *(uint64_t*)0x7fff001feeb8 = v7512;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t595;
    *(uint8_t*)0x7fff001fee2e = t596;
    *(uint8_t*)0x7fff001fee2d = t597;
    *(uint8_t*)0x7fff001fee2c = t598;
    *(uint8_t*)0x7fff001fee2b = t599;
    *(uint8_t*)0x7fff001fee2a = t600;
    *(uint8_t*)0x7fff001fee29 = t601;
    *(uint64_t*)0x7fff001fee28 = v7524;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v7778;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t602;
    *(uint8_t*)0x7fff001fee2e = t603;
    *(uint8_t*)0x7fff001fee2d = t604;
    *(uint8_t*)0x7fff001fee2c = t605;
    *(uint8_t*)0x7fff001fee2b = t606;
    *(uint8_t*)0x7fff001fee2a = t607;
    *(uint8_t*)0x7fff001fee29 = t608;
    *(uint64_t*)0x7fff001fee28 = v7792;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7826;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t609;
    *(uint8_t*)0x7fff001fee26 = t610;
    *(uint8_t*)0x7fff001fee25 = t611;
    *(uint8_t*)0x7fff001fee24 = t612;
    *(uint8_t*)0x7fff001fee23 = t613;
    *(uint8_t*)0x7fff001fee22 = t614;
    *(uint8_t*)0x7fff001fee21 = t615;
    *(uint64_t*)0x7fff001fee20 = v7839;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t616;
    *(uint8_t*)0x7fff001fee1e = t617;
    *(uint8_t*)0x7fff001fee1d = t618;
    *(uint8_t*)0x7fff001fee1c = t619;
    *(uint8_t*)0x7fff001fee1b = t620;
    *(uint8_t*)0x7fff001fee1a = t621;
    *(uint8_t*)0x7fff001fee19 = t622;
    *(uint64_t*)0x7fff001fee18 = v7542;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7901;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t623;
    *(uint8_t*)0x7fff001fef1e = t624;
    *(uint8_t*)0x7fff001fef1d = t625;
    *(uint8_t*)0x7fff001fef1c = t626;
    *(uint8_t*)0x7fff001fef1b = t627;
    *(uint8_t*)0x7fff001fef1a = t628;
    *(uint8_t*)0x7fff001fef19 = t629;
    *(uint64_t*)0x7fff001fef18 = v7522;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t630;
    *(uint8_t*)0x7fff001fef26 = t631;
    *(uint8_t*)0x7fff001fef25 = t632;
    *(uint8_t*)0x7fff001fef24 = t633;
    *(uint8_t*)0x7fff001fef23 = t634;
    *(uint8_t*)0x7fff001fef22 = t635;
    *(uint8_t*)0x7fff001fef21 = t636;
    *(uint64_t*)0x7fff001fef20 = v7917;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t637;
    *(uint8_t*)0x7fff001fef2e = t638;
    *(uint8_t*)0x7fff001fef2d = t639;
    *(uint8_t*)0x7fff001fef2c = t640;
    *(uint8_t*)0x7fff001fef2b = t641;
    *(uint8_t*)0x7fff001fef2a = t642;
    *(uint8_t*)0x7fff001fef29 = t643;
    *(uint64_t*)0x7fff001fef28 = v7526;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t644;
    *(uint8_t*)0x7fff001fef36 = t645;
    *(uint8_t*)0x7fff001fef35 = t646;
    *(uint8_t*)0x7fff001fef34 = t647;
    *(uint8_t*)0x7fff001fef33 = t648;
    *(uint8_t*)0x7fff001fef32 = t649;
    *(uint8_t*)0x7fff001fef31 = t650;
    *(uint64_t*)0x7fff001fef30 = v7528;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7530;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t651;
    *(uint8_t*)0x7fff001fef56 = t652;
    *(uint8_t*)0x7fff001fef55 = t653;
    *(uint8_t*)0x7fff001fef54 = t654;
    *(uint8_t*)0x7fff001fef53 = t655;
    *(uint8_t*)0x7fff001fef52 = t656;
    *(uint8_t*)0x7fff001fef51 = t657;
    *(uint64_t*)0x7fff001fef50 = v7534;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v7536;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t658;
    *(uint8_t*)0x7fff001fef86 = t659;
    *(uint8_t*)0x7fff001fef85 = t660;
    *(uint8_t*)0x7fff001fef84 = t661;
    *(uint8_t*)0x7fff001fef83 = t662;
    *(uint8_t*)0x7fff001fef82 = t663;
    *(uint8_t*)0x7fff001fef81 = t664;
    *(uint64_t*)0x7fff001fef80 = v7914;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t665;
    *(uint8_t*)0x7fff001fef8e = t666;
    *(uint8_t*)0x7fff001fef8d = t667;
    *(uint8_t*)0x7fff001fef8c = t668;
    *(uint8_t*)0x7fff001fef8b = t669;
    *(uint8_t*)0x7fff001fef8a = t670;
    *(uint8_t*)0x7fff001fef89 = t671;
    *(uint64_t*)0x7fff001fef88 = v7544;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t672;
    *(uint8_t*)0x7fff001fefa6 = t673;
    *(uint8_t*)0x7fff001fefa5 = t674;
    *(uint8_t*)0x7fff001fefa4 = t675;
    *(uint8_t*)0x7fff001fefa3 = t676;
    *(uint8_t*)0x7fff001fefa2 = t677;
    *(uint8_t*)0x7fff001fefa1 = t678;
    *(uint64_t*)0x7fff001fefa0 = v7548;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v8217;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8239;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t679;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v7605;
    *(uint8_t*)0x7fff001fed5e = v7606;
    *(uint8_t*)0x7fff001fed5d = v7607;
    *(uint8_t*)0x7fff001fed5c = v7608;
    *(uint8_t*)0x7fff001fed5b = v7609;
    *(uint8_t*)0x7fff001fed5a = v7610;
    *(uint8_t*)0x7fff001fed59 = v7611;
    *(uint8_t*)0x7fff001fed57 = v7586;
    *(uint8_t*)0x7fff001fed56 = v7587;
    *(uint8_t*)0x7fff001fed55 = v7588;
    *(uint8_t*)0x7fff001fed54 = v7589;
    *(uint8_t*)0x7fff001fed53 = v7590;
    *(uint8_t*)0x7fff001fed52 = v7591;
    *(uint8_t*)0x7fff001fed51 = v7592;
    *(uint128_t*)0x7fff001fed50 = v8272;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t680;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v7635;
    *(uint8_t*)0x7fff001fed7e = v7636;
    *(uint8_t*)0x7fff001fed7d = v7637;
    *(uint8_t*)0x7fff001fed7c = v7638;
    *(uint8_t*)0x7fff001fed7b = v7639;
    *(uint8_t*)0x7fff001fed7a = v7640;
    *(uint8_t*)0x7fff001fed79 = v7641;
    *(uint8_t*)0x7fff001fed77 = v7616;
    *(uint8_t*)0x7fff001fed76 = v7617;
    *(uint8_t*)0x7fff001fed75 = v7618;
    *(uint8_t*)0x7fff001fed74 = v7619;
    *(uint8_t*)0x7fff001fed73 = v7620;
    *(uint8_t*)0x7fff001fed72 = v7621;
    *(uint8_t*)0x7fff001fed71 = v7622;
    *(uint128_t*)0x7fff001fed70 = v8349;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t681;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v7676;
    *(uint8_t*)0x7fff001fed9e = v7677;
    *(uint8_t*)0x7fff001fed9d = v7678;
    *(uint8_t*)0x7fff001fed9c = v7679;
    *(uint8_t*)0x7fff001fed9b = v7680;
    *(uint8_t*)0x7fff001fed9a = v7681;
    *(uint8_t*)0x7fff001fed99 = v7682;
    *(uint8_t*)0x7fff001fed97 = v7665;
    *(uint8_t*)0x7fff001fed96 = v7666;
    *(uint8_t*)0x7fff001fed95 = v7667;
    *(uint8_t*)0x7fff001fed94 = v7668;
    *(uint8_t*)0x7fff001fed93 = v7669;
    *(uint8_t*)0x7fff001fed92 = v7670;
    *(uint8_t*)0x7fff001fed91 = v7671;
    *(uint128_t*)0x7fff001fed90 = v8426;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t682;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v7782;
    *(uint8_t*)0x7fff001fedde = v7783;
    *(uint8_t*)0x7fff001feddd = v7784;
    *(uint8_t*)0x7fff001feddc = v7785;
    *(uint8_t*)0x7fff001feddb = v7786;
    *(uint8_t*)0x7fff001fedda = v7787;
    *(uint8_t*)0x7fff001fedd9 = v7788;
    *(uint8_t*)0x7fff001fedd7 = v7744;
    *(uint8_t*)0x7fff001fedd6 = v7745;
    *(uint8_t*)0x7fff001fedd5 = v7746;
    *(uint8_t*)0x7fff001fedd4 = v7747;
    *(uint8_t*)0x7fff001fedd3 = v7748;
    *(uint8_t*)0x7fff001fedd2 = v7749;
    *(uint8_t*)0x7fff001fedd1 = v7750;
    *(uint128_t*)0x7fff001fedd0 = v8579;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t683;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v7972;
    *(uint8_t*)0x7fff001fee3e = v7973;
    *(uint8_t*)0x7fff001fee3d = v7974;
    *(uint8_t*)0x7fff001fee3c = v7975;
    *(uint8_t*)0x7fff001fee3b = v7976;
    *(uint8_t*)0x7fff001fee3a = v7977;
    *(uint8_t*)0x7fff001fee39 = v7978;
    *(uint8_t*)0x7fff001fee37 = v7961;
    *(uint8_t*)0x7fff001fee36 = v7962;
    *(uint8_t*)0x7fff001fee35 = v7963;
    *(uint8_t*)0x7fff001fee34 = v7964;
    *(uint8_t*)0x7fff001fee33 = v7965;
    *(uint8_t*)0x7fff001fee32 = v7966;
    *(uint8_t*)0x7fff001fee31 = v7967;
    *(uint128_t*)0x7fff001fee30 = v8808;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t684;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v7994;
    *(uint8_t*)0x7fff001fee4e = v7995;
    *(uint8_t*)0x7fff001fee4d = v7996;
    *(uint8_t*)0x7fff001fee4c = v7997;
    *(uint8_t*)0x7fff001fee4b = v7998;
    *(uint8_t*)0x7fff001fee4a = v7999;
    *(uint8_t*)0x7fff001fee49 = v8000;
    *(uint8_t*)0x7fff001fee47 = v7983;
    *(uint8_t*)0x7fff001fee46 = v7984;
    *(uint8_t*)0x7fff001fee45 = v7985;
    *(uint8_t*)0x7fff001fee44 = v7986;
    *(uint8_t*)0x7fff001fee43 = v7987;
    *(uint8_t*)0x7fff001fee42 = v7988;
    *(uint8_t*)0x7fff001fee41 = v7989;
    *(uint128_t*)0x7fff001fee40 = v8847;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t685;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v8035;
    *(uint8_t*)0x7fff001fee6e = v8036;
    *(uint8_t*)0x7fff001fee6d = v8037;
    *(uint8_t*)0x7fff001fee6c = v8038;
    *(uint8_t*)0x7fff001fee6b = v8039;
    *(uint8_t*)0x7fff001fee6a = v8040;
    *(uint8_t*)0x7fff001fee69 = v8041;
    *(uint8_t*)0x7fff001fee67 = v8016;
    *(uint8_t*)0x7fff001fee66 = v8017;
    *(uint8_t*)0x7fff001fee65 = v8018;
    *(uint8_t*)0x7fff001fee64 = v8019;
    *(uint8_t*)0x7fff001fee63 = v8020;
    *(uint8_t*)0x7fff001fee62 = v8021;
    *(uint8_t*)0x7fff001fee61 = v8022;
    *(uint128_t*)0x7fff001fee60 = v8924;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t686;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v8095;
    *(uint8_t*)0x7fff001fee9e = v8096;
    *(uint8_t*)0x7fff001fee9d = v8097;
    *(uint8_t*)0x7fff001fee9c = v8098;
    *(uint8_t*)0x7fff001fee9b = v8099;
    *(uint8_t*)0x7fff001fee9a = v8100;
    *(uint8_t*)0x7fff001fee99 = v8101;
    *(uint8_t*)0x7fff001fee97 = v8076;
    *(uint8_t*)0x7fff001fee96 = v8077;
    *(uint8_t*)0x7fff001fee95 = v8078;
    *(uint8_t*)0x7fff001fee94 = v8079;
    *(uint8_t*)0x7fff001fee93 = v8080;
    *(uint8_t*)0x7fff001fee92 = v8081;
    *(uint8_t*)0x7fff001fee91 = v8082;
    *(uint128_t*)0x7fff001fee90 = v9039;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t687;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v8125;
    *(uint8_t*)0x7fff001feeae = v8126;
    *(uint8_t*)0x7fff001feead = v8127;
    *(uint8_t*)0x7fff001feeac = v8128;
    *(uint8_t*)0x7fff001feeab = v8129;
    *(uint8_t*)0x7fff001feeaa = v8130;
    *(uint8_t*)0x7fff001feea9 = v8131;
    *(uint8_t*)0x7fff001feea7 = v8106;
    *(uint8_t*)0x7fff001feea6 = v8107;
    *(uint8_t*)0x7fff001feea5 = v8108;
    *(uint8_t*)0x7fff001feea4 = v8109;
    *(uint8_t*)0x7fff001feea3 = v8110;
    *(uint8_t*)0x7fff001feea2 = v8111;
    *(uint8_t*)0x7fff001feea1 = v8112;
    *(uint128_t*)0x7fff001feea0 = v9078;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t688;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v8136;
    *(uint8_t*)0x7fff001feebe = v8137;
    *(uint8_t*)0x7fff001feebd = v8138;
    *(uint8_t*)0x7fff001feebc = v8139;
    *(uint8_t*)0x7fff001feebb = v8140;
    *(uint8_t*)0x7fff001feeba = v8141;
    *(uint8_t*)0x7fff001feeb9 = v8142;
    *(uint8_t*)0x7fff001feeb7 = v8117;
    *(uint8_t*)0x7fff001feeb6 = v8118;
    *(uint8_t*)0x7fff001feeb5 = v8119;
    *(uint8_t*)0x7fff001feeb4 = v8120;
    *(uint8_t*)0x7fff001feeb3 = v8121;
    *(uint8_t*)0x7fff001feeb2 = v8122;
    *(uint8_t*)0x7fff001feeb1 = v8123;
    *(uint128_t*)0x7fff001feeb0 = v9117;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t689;
    *(uint8_t*)0x7fff001feff6 = t690;
    *(uint8_t*)0x7fff001feff5 = t691;
    *(uint8_t*)0x7fff001feff4 = t692;
    *(uint8_t*)0x7fff001feff3 = t693;
    *(uint8_t*)0x7fff001feff2 = t694;
    *(uint8_t*)0x7fff001feff1 = t695;
    *(uint64_t*)0x7fff001feff0 = v9261;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t696;
    *(uint8_t*)0x7fff001fefee = t697;
    *(uint8_t*)0x7fff001fefed = t698;
    *(uint8_t*)0x7fff001fefec = t699;
    *(uint8_t*)0x7fff001fefeb = t700;
    *(uint8_t*)0x7fff001fefea = t701;
    *(uint8_t*)0x7fff001fefe9 = t702;
    *(uint64_t*)0x7fff001fefe8 = v9253;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t703;
    *(uint8_t*)0x7fff001fefe6 = t704;
    *(uint8_t*)0x7fff001fefe5 = t705;
    *(uint8_t*)0x7fff001fefe4 = t706;
    *(uint8_t*)0x7fff001fefe3 = t707;
    *(uint8_t*)0x7fff001fefe2 = t708;
    *(uint8_t*)0x7fff001fefe1 = t709;
    *(uint64_t*)0x7fff001fefe0 = v9255;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t710;
    *(uint8_t*)0x7fff001fefde = t711;
    *(uint8_t*)0x7fff001fefdd = t712;
    *(uint8_t*)0x7fff001fefdc = t713;
    *(uint8_t*)0x7fff001fefdb = t714;
    *(uint8_t*)0x7fff001fefda = t715;
    *(uint8_t*)0x7fff001fefd9 = t716;
    *(uint64_t*)0x7fff001fefd8 = v9265;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t717;
    *(uint8_t*)0x7fff001fefd6 = t718;
    *(uint8_t*)0x7fff001fefd5 = t719;
    *(uint8_t*)0x7fff001fefd4 = t720;
    *(uint8_t*)0x7fff001fefd3 = t721;
    *(uint8_t*)0x7fff001fefd2 = t722;
    *(uint8_t*)0x7fff001fefd1 = t723;
    *(uint64_t*)0x7fff001fefd0 = v9263;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = t724;
    *(uint8_t*)0x7fff001fef96 = t725;
    *(uint8_t*)0x7fff001fef95 = t726;
    *(uint8_t*)0x7fff001fef94 = t727;
    *(uint8_t*)0x7fff001fef93 = t728;
    *(uint8_t*)0x7fff001fef92 = t729;
    *(uint8_t*)0x7fff001fef91 = t730;
    *(uint64_t*)0x7fff001fef90 = v9251;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v9335;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v9359;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v9322;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v9389;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v9413;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v9411;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v9413;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v9470;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v9509;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v9536;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fedd7 = t731;
    *(uint8_t*)0x7fff001fedd6 = t732;
    *(uint8_t*)0x7fff001fedd5 = t733;
    *(uint8_t*)0x7fff001fedd4 = t734;
    *(uint8_t*)0x7fff001fedd3 = t735;
    *(uint8_t*)0x7fff001fedd2 = t736;
    *(uint8_t*)0x7fff001fedd1 = t737;
    *(uint64_t*)0x7fff001fedd0 = v9515;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v9517;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t738;
    *(uint8_t*)0x7fff001fee9e = t739;
    *(uint8_t*)0x7fff001fee9d = t740;
    *(uint8_t*)0x7fff001fee9c = t741;
    *(uint8_t*)0x7fff001fee9b = t742;
    *(uint8_t*)0x7fff001fee9a = t743;
    *(uint8_t*)0x7fff001fee99 = t744;
    *(uint64_t*)0x7fff001fee98 = v9521;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t745;
    *(uint8_t*)0x7fff001feebe = t746;
    *(uint8_t*)0x7fff001feebd = t747;
    *(uint8_t*)0x7fff001feebc = t748;
    *(uint8_t*)0x7fff001feebb = t749;
    *(uint8_t*)0x7fff001feeba = t750;
    *(uint8_t*)0x7fff001feeb9 = t751;
    *(uint64_t*)0x7fff001feeb8 = v9604;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v9645;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v9651;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed88 = v9655;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t752;
    *(uint8_t*)0x7fff001fed96 = t753;
    *(uint8_t*)0x7fff001fed95 = t754;
    *(uint8_t*)0x7fff001fed94 = t755;
    *(uint8_t*)0x7fff001fed93 = t756;
    *(uint8_t*)0x7fff001fed92 = t757;
    *(uint8_t*)0x7fff001fed91 = t758;
    *(uint64_t*)0x7fff001fed90 = v9657;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedcf = t759;
    *(uint8_t*)0x7fff001fedce = t760;
    *(uint8_t*)0x7fff001fedcd = t761;
    *(uint8_t*)0x7fff001fedcc = t762;
    *(uint8_t*)0x7fff001fedcb = t763;
    *(uint8_t*)0x7fff001fedca = t764;
    *(uint8_t*)0x7fff001fedc9 = t765;
    *(uint64_t*)0x7fff001fedc8 = v9665;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v9677;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v9931;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v9945;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v9979;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v9992;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t766;
    *(uint8_t*)0x7fff001fed2e = t767;
    *(uint8_t*)0x7fff001fed2d = t768;
    *(uint8_t*)0x7fff001fed2c = t769;
    *(uint8_t*)0x7fff001fed2b = t770;
    *(uint8_t*)0x7fff001fed2a = t771;
    *(uint8_t*)0x7fff001fed29 = t772;
    *(uint64_t*)0x7fff001fed28 = v9695;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v10054;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t773;
    *(uint8_t*)0x7fff001fee2e = t774;
    *(uint8_t*)0x7fff001fee2d = t775;
    *(uint8_t*)0x7fff001fee2c = t776;
    *(uint8_t*)0x7fff001fee2b = t777;
    *(uint8_t*)0x7fff001fee2a = t778;
    *(uint8_t*)0x7fff001fee29 = t779;
    *(uint64_t*)0x7fff001fee28 = v9675;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v10070;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t780;
    *(uint8_t*)0x7fff001fee3e = t781;
    *(uint8_t*)0x7fff001fee3d = t782;
    *(uint8_t*)0x7fff001fee3c = t783;
    *(uint8_t*)0x7fff001fee3b = t784;
    *(uint8_t*)0x7fff001fee3a = t785;
    *(uint8_t*)0x7fff001fee39 = t786;
    *(uint64_t*)0x7fff001fee38 = v9679;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t787;
    *(uint8_t*)0x7fff001fee46 = t788;
    *(uint8_t*)0x7fff001fee45 = t789;
    *(uint8_t*)0x7fff001fee44 = t790;
    *(uint8_t*)0x7fff001fee43 = t791;
    *(uint8_t*)0x7fff001fee42 = t792;
    *(uint8_t*)0x7fff001fee41 = t793;
    *(uint64_t*)0x7fff001fee40 = v9681;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v9683;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v9687;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v9689;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t794;
    *(uint8_t*)0x7fff001fee96 = t795;
    *(uint8_t*)0x7fff001fee95 = t796;
    *(uint8_t*)0x7fff001fee94 = t797;
    *(uint8_t*)0x7fff001fee93 = t798;
    *(uint8_t*)0x7fff001fee92 = t799;
    *(uint8_t*)0x7fff001fee91 = t800;
    *(uint64_t*)0x7fff001fee90 = v10067;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v9697;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t801;
    *(uint8_t*)0x7fff001feeb6 = t802;
    *(uint8_t*)0x7fff001feeb5 = t803;
    *(uint8_t*)0x7fff001feeb4 = t804;
    *(uint8_t*)0x7fff001feeb3 = t805;
    *(uint8_t*)0x7fff001feeb2 = t806;
    *(uint8_t*)0x7fff001feeb1 = t807;
    *(uint64_t*)0x7fff001feeb0 = v9701;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v10370;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v10392;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0xb;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t808;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v9829;
    *(uint8_t*)0x7fff001fecce = v9830;
    *(uint8_t*)0x7fff001feccd = v9831;
    *(uint8_t*)0x7fff001feccc = v9832;
    *(uint8_t*)0x7fff001feccb = v9833;
    *(uint8_t*)0x7fff001fecca = v9834;
    *(uint8_t*)0x7fff001fecc9 = v9835;
    *(uint8_t*)0x7fff001fecc7 = v9818;
    *(uint8_t*)0x7fff001fecc6 = v9819;
    *(uint8_t*)0x7fff001fecc5 = v9820;
    *(uint8_t*)0x7fff001fecc4 = v9821;
    *(uint8_t*)0x7fff001fecc3 = v9822;
    *(uint8_t*)0x7fff001fecc2 = v9823;
    *(uint8_t*)0x7fff001fecc1 = v9824;
    *(uint128_t*)0x7fff001fecc0 = v10577;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t809;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v9935;
    *(uint8_t*)0x7fff001fed0e = v9936;
    *(uint8_t*)0x7fff001fed0d = v9937;
    *(uint8_t*)0x7fff001fed0c = v9938;
    *(uint8_t*)0x7fff001fed0b = v9939;
    *(uint8_t*)0x7fff001fed0a = v9940;
    *(uint8_t*)0x7fff001fed09 = v9941;
    *(uint8_t*)0x7fff001fed07 = v9897;
    *(uint8_t*)0x7fff001fed06 = v9898;
    *(uint8_t*)0x7fff001fed05 = v9899;
    *(uint8_t*)0x7fff001fed04 = v9900;
    *(uint8_t*)0x7fff001fed03 = v9901;
    *(uint8_t*)0x7fff001fed02 = v9902;
    *(uint8_t*)0x7fff001fed01 = v9903;
    *(uint128_t*)0x7fff001fed00 = v10730;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t810;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v10125;
    *(uint8_t*)0x7fff001fed6e = v10126;
    *(uint8_t*)0x7fff001fed6d = v10127;
    *(uint8_t*)0x7fff001fed6c = v10128;
    *(uint8_t*)0x7fff001fed6b = v10129;
    *(uint8_t*)0x7fff001fed6a = v10130;
    *(uint8_t*)0x7fff001fed69 = v10131;
    *(uint8_t*)0x7fff001fed67 = v10114;
    *(uint8_t*)0x7fff001fed66 = v10115;
    *(uint8_t*)0x7fff001fed65 = v10116;
    *(uint8_t*)0x7fff001fed64 = v10117;
    *(uint8_t*)0x7fff001fed63 = v10118;
    *(uint8_t*)0x7fff001fed62 = v10119;
    *(uint8_t*)0x7fff001fed61 = v10120;
    *(uint128_t*)0x7fff001fed60 = v10959;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t811;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v10147;
    *(uint8_t*)0x7fff001fed7e = v10148;
    *(uint8_t*)0x7fff001fed7d = v10149;
    *(uint8_t*)0x7fff001fed7c = v10150;
    *(uint8_t*)0x7fff001fed7b = v10151;
    *(uint8_t*)0x7fff001fed7a = v10152;
    *(uint8_t*)0x7fff001fed79 = v10153;
    *(uint8_t*)0x7fff001fed77 = v10136;
    *(uint8_t*)0x7fff001fed76 = v10137;
    *(uint8_t*)0x7fff001fed75 = v10138;
    *(uint8_t*)0x7fff001fed74 = v10139;
    *(uint8_t*)0x7fff001fed73 = v10140;
    *(uint8_t*)0x7fff001fed72 = v10141;
    *(uint8_t*)0x7fff001fed71 = v10142;
    *(uint128_t*)0x7fff001fed70 = v10998;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t812;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v10248;
    *(uint8_t*)0x7fff001fedce = v10249;
    *(uint8_t*)0x7fff001fedcd = v10250;
    *(uint8_t*)0x7fff001fedcc = v10251;
    *(uint8_t*)0x7fff001fedcb = v10252;
    *(uint8_t*)0x7fff001fedca = v10253;
    *(uint8_t*)0x7fff001fedc9 = v10254;
    *(uint8_t*)0x7fff001fedc7 = v10229;
    *(uint8_t*)0x7fff001fedc6 = v10230;
    *(uint8_t*)0x7fff001fedc5 = v10231;
    *(uint8_t*)0x7fff001fedc4 = v10232;
    *(uint8_t*)0x7fff001fedc3 = v10233;
    *(uint8_t*)0x7fff001fedc2 = v10234;
    *(uint8_t*)0x7fff001fedc1 = v10235;
    *(uint128_t*)0x7fff001fedc0 = v11189;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t813;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v10289;
    *(uint8_t*)0x7fff001fedee = v10290;
    *(uint8_t*)0x7fff001feded = v10291;
    *(uint8_t*)0x7fff001fedec = v10292;
    *(uint8_t*)0x7fff001fedeb = v10293;
    *(uint8_t*)0x7fff001fedea = v10294;
    *(uint8_t*)0x7fff001fede9 = v10295;
    *(uint8_t*)0x7fff001fede7 = v10270;
    *(uint8_t*)0x7fff001fede6 = v10271;
    *(uint8_t*)0x7fff001fede5 = v10272;
    *(uint8_t*)0x7fff001fede4 = v10273;
    *(uint8_t*)0x7fff001fede3 = v10274;
    *(uint8_t*)0x7fff001fede2 = v10275;
    *(uint8_t*)0x7fff001fede1 = v10276;
    *(uint128_t*)0x7fff001fede0 = v11266;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v11418;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t814;
    *(uint8_t*)0x7fff001feefe = t815;
    *(uint8_t*)0x7fff001feefd = t816;
    *(uint8_t*)0x7fff001feefc = t817;
    *(uint8_t*)0x7fff001feefb = t818;
    *(uint8_t*)0x7fff001feefa = t819;
    *(uint8_t*)0x7fff001feef9 = t820;
    *(uint64_t*)0x7fff001feef8 = v11416;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t821;
    *(uint8_t*)0x7fff001feef6 = t822;
    *(uint8_t*)0x7fff001feef5 = t823;
    *(uint8_t*)0x7fff001feef4 = t824;
    *(uint8_t*)0x7fff001feef3 = t825;
    *(uint8_t*)0x7fff001feef2 = t826;
    *(uint8_t*)0x7fff001feef1 = t827;
    *(uint64_t*)0x7fff001feef0 = v11406;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t828;
    *(uint8_t*)0x7fff001feeee = t829;
    *(uint8_t*)0x7fff001feeed = t830;
    *(uint8_t*)0x7fff001feeec = t831;
    *(uint8_t*)0x7fff001feeeb = t832;
    *(uint8_t*)0x7fff001feeea = t833;
    *(uint8_t*)0x7fff001feee9 = t834;
    *(uint64_t*)0x7fff001feee8 = v11414;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint64_t*)0x7fff001feee0 = v11404;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = t835;
    *(uint8_t*)0x7fff001feede = t836;
    *(uint8_t*)0x7fff001feedd = t837;
    *(uint8_t*)0x7fff001feedc = t838;
    *(uint8_t*)0x7fff001feedb = t839;
    *(uint8_t*)0x7fff001feeda = t840;
    *(uint8_t*)0x7fff001feed9 = t841;
    *(uint64_t*)0x7fff001feed8 = v11408;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v11422;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t842;
    *(uint8_t*)0x7fff001feece = t843;
    *(uint8_t*)0x7fff001feecd = t844;
    *(uint8_t*)0x7fff001feecc = t845;
    *(uint8_t*)0x7fff001feecb = t846;
    *(uint8_t*)0x7fff001feeca = t847;
    *(uint8_t*)0x7fff001feec9 = t848;
    *(uint64_t*)0x7fff001feec8 = v11420;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v11400;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v11532;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v11563;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t849;
    *(uint8_t*)0x7fff001fecce = t850;
    *(uint8_t*)0x7fff001feccd = t851;
    *(uint8_t*)0x7fff001feccc = t852;
    *(uint8_t*)0x7fff001feccb = t853;
    *(uint8_t*)0x7fff001fecca = t854;
    *(uint8_t*)0x7fff001fecc9 = t855;
    *(uint64_t*)0x7fff001fecc8 = v11578;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v11607;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t856;
    *(uint8_t*)0x7fff001fed7e = t857;
    *(uint8_t*)0x7fff001fed7d = t858;
    *(uint8_t*)0x7fff001fed7c = t859;
    *(uint8_t*)0x7fff001fed7b = t860;
    *(uint8_t*)0x7fff001fed7a = t861;
    *(uint8_t*)0x7fff001fed79 = t862;
    *(uint64_t*)0x7fff001fed78 = v11644;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v11662;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t863;
    *(uint8_t*)0x7fff001fedce = t864;
    *(uint8_t*)0x7fff001fedcd = t865;
    *(uint8_t*)0x7fff001fedcc = t866;
    *(uint8_t*)0x7fff001fedcb = t867;
    *(uint8_t*)0x7fff001fedca = t868;
    *(uint8_t*)0x7fff001fedc9 = t869;
    *(uint64_t*)0x7fff001fedc8 = v11683;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v11719;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t870;
    *(uint8_t*)0x7fff001fec86 = t871;
    *(uint8_t*)0x7fff001fec85 = t872;
    *(uint8_t*)0x7fff001fec84 = t873;
    *(uint8_t*)0x7fff001fec83 = t874;
    *(uint8_t*)0x7fff001fec82 = t875;
    *(uint8_t*)0x7fff001fec81 = t876;
    *(uint64_t*)0x7fff001fec80 = v11717;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v11715;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v11797;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11829;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t877;
    *(uint8_t*)0x7fff001fee26 = t878;
    *(uint8_t*)0x7fff001fee25 = t879;
    *(uint8_t*)0x7fff001fee24 = t880;
    *(uint8_t*)0x7fff001fee23 = t881;
    *(uint8_t*)0x7fff001fee22 = t882;
    *(uint8_t*)0x7fff001fee21 = t883;
    *(uint64_t*)0x7fff001fee20 = v11827;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0xedcd44b6eace4ddc: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t884;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t884;

    // 0xedcd44b6eace4dde: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t885;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t885;

    // 0xedcd44b6eace4de0: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t886;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t886;

    // 0xedcd44b6eace4de2: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t887;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t887;

    // 0xedcd44b6eace4de4: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t888;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t888;

    // 0xedcd44b6eace4de6: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t889;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t889;

    // 0xedcd44b6eace4de8: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t890;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t890;

    // 0xedcd44b6eace4dea: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t891;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t891;

    // 0xedcd44b6eace4dec: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t892;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t892;

    // 0xedcd44b6eace4dee: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t893;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t893;

    // 0xedcd44b6eace4df0: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t894;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t894;

    // 0xedcd44b6eace4df2: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t895;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t895;

    // 0xedcd44b6eace4df4: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t896;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t896;

    // 0xedcd44b6eace4df6: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t897;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t897;

    // 0xedcd44b6eace4df8: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t898;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t898;

    // 0xedcd44b6eace4dfa: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t899;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t899;

    // 0xedcd44b6eace4dfc: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t900;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t900;

    // 0xedcd44b6eace4dfe: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t901;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t901;

    // 0xedcd44b6eace4e00: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t902;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t902;

    // 0xedcd44b6eace4e02: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t903;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t903;

    // 0xedcd44b6eace4e04: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t904;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t904;

    // 0xedcd44b6eace4e06: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t905;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t905;

    // 0xedcd44b6eace4e08: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t906;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t906;

    // 0xedcd44b6eace4e0a: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t907;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t907;

    // 0xedcd44b6eace4e0c: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t908;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t908;

    // 0xedcd44b6eace4e0e: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t909;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t909;

    // 0xedcd44b6eace4e10: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t910;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t910;

    // 0xedcd44b6eace4e12: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t911;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t911;

    // 0xedcd44b6eace4e14: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t912;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t912;

    // 0xedcd44b6eace4e16: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t913;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t913;

    // 0xedcd44b6eace4e18: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t914;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t914;

    // 0xedcd44b6eace4e1a: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t915;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t915;

    // 0xedcd44b6eace4e1c: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t916;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t916;

    // 0xedcd44b6eace4e1e: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t917;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t917;

    // 0xedcd44b6eace4e20: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t918;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t918;

    // 0xedcd44b6eace4e22: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t919;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t919;

    // 0xedcd44b6eace4e24: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t920;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t920;

    // 0xedcd44b6eace4e26: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t921;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t921;

    // 0xedcd44b6eace4e28: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t922;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t922;

    // 0xedcd44b6eace4e2a: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t923;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t923;

    // 0xedcd44b6eace4e2c: add byte ptr [rax], al
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t924;
    *(uint8_t*)0xa1a2ffa1bb3e8d56 = t924;
```
