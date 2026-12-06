# Devirtualized pseudocode — chain driver_1403a7db8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a7db8` |
| seed | `0xf6a415933ae5af5f` |
| insns_emulated | `3013` |
| expected_insns | `795` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b444` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 757 |
| raw mem_writes | 5313 |
| stmts after lifting | 1842 |
| constant-only writes before fold | 974 |
| constant-only writes after fold  | 974 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 464 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b446
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2813)
    t2 = zext<?>(v2816)
    t3 = zext<?>(v2824)
    t4 = zext<?>(v2827)
    t5 = (v2835 >> 0x17)
    t6 = zext<?>(v2857)
    t7 = zext<?>(v2860)
    t8 = zext<?>(v2876)
    t9 = zext<?>(v2887)
   t10 = (v2877 << 0x17)
   t11 = (v2828 | v2895)
   t12 = (v2909 >> 0x2e)
   t13 = zext<?>(v2926)
   t14 = (v2927 << 0x2e)
   t15 = (v2902 & v2942)
   t16 = (v2944 | v2935)
   t17 = concat(extract<63:8>(v2861), 0x1)
   t18 = (v3025 - v2951)
   t19 = (v4444 ^ v4440)
   t20 = (v4446 * v4440)
   t21 = (v4457 >> 0x3c)
   t22 = (v4466 >> 0x20)
   t23 = (v4468 >> (zext<64>(extract<7:0>(v4459)) & 0x3f))
   t24 = (v4475 ^ v4453)
   t25 = (v4494 * v4440)
   t26 = (v4507 ^ v4505)
   t27 = (v4509 * v4505)
   t28 = (v4520 >> 0x3c)
   t29 = (v4529 >> 0x20)
   t30 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
   t31 = (v4538 ^ v4516)
   t32 = (v4545 * v4505)
   t33 = (v4552 ^ v4501)
   t34 = (v4565 ^ v4563)
   t35 = (v4569 * v4563)
   t36 = (v4580 >> 0x3c)
   t37 = (v4589 >> 0x20)
   t38 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
   t39 = (v4605 ^ v4556)
   t40 = (v4598 ^ v4576)
   t41 = (v4614 * v4563)
   t42 = (v4621 ^ v4501)
   t43 = (v4632 ^ v4625)
   t44 = (v4634 | v4607)
   t45 = concat(0x0, ((v4721 == 1) ? 0x1 : 0x0))
   t46 = (v4738 ^ v4736)
   t47 = (v4742 * v4736)
   t48 = (v4753 >> 0x3c)
   t49 = (v4762 >> 0x20)
   t50 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
   t51 = (v4771 ^ v4749)
   t52 = (v4778 * v4736)
   t53 = concat(0x0, (((v4721 == 1) ? 0x1 : 0x0) & 0x1))
   t54 = (v4785 ^ v4501)
   t55 = (v4803 ^ v4796)
   t56 = concat(0x0, ((v4817 == 1) ? 0x1 : 0x0))
   t57 = (v4740 ^ v4832)
   t58 = (v4834 * v4832)
   t59 = (v4845 >> 0x3c)
   t60 = (v4854 >> 0x20)
   t61 = (v4856 >> (zext<64>(extract<7:0>(v4847)) & 0x3f))
   t62 = zext<?>(v4871)
   t63 = zext<?>(v4874)
   t64 = (v4863 ^ v4841)
   t65 = (v4882 * v4832)
   t66 = (v4889 ^ v4501)
   t67 = (v4893 - v4486)
   t68 = (v4900 - v4712)
   t69 = (v4920 ^ v4916)
   t70 = (v4922 * v4916)
   t71 = (v4933 >> 0x3c)
   t72 = (v4942 >> 0x20)
   t73 = (v4944 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
   t74 = (v4958 + v4908)
   t75 = (v4951 ^ v4929)
   t76 = (v4968 * v4916)
   t77 = (v4981 ^ v4979)
   t78 = (v4983 * v4979)
   t79 = (v4994 >> 0x3c)
   t80 = (v5003 >> 0x20)
   t81 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
   t82 = (v5012 ^ v4990)
   t83 = (v5019 * v4979)
   t84 = (v4975 ^ v5026)
   t85 = (v5037 ^ v5030)
   t86 = (v5048 ^ v5046)
   t87 = (v5050 * v5046)
   t88 = (v5061 >> 0x3c)
   t89 = (v5070 >> 0x20)
   t90 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t91 = (v5079 ^ v5057)
   t92 = (v5086 * v5046)
   t93 = (v5093 ^ v5026)
   t94 = (v5104 ^ v5097)
   t95 = (v4960 * v4875)
   t96 = (v4712 + v5113)
   t97 = (v5128 + v4486)
   t98 = (v5138 - v5130)
   t99 = (v5106 | v5039)
  t100 = concat(extract<63:8>(v4749), ((v5170 == 1) ? 0x1 : 0x0))
  t101 = (v5176 ^ v5174)
  t102 = (v5178 * v5174)
  t103 = (v5189 >> 0x3c)
  t104 = (v5198 >> 0x20)
  t105 = (v5200 >> (zext<64>(extract<7:0>(v5191)) & 0x3f))
  t106 = concat(extract<63:8>(v4749), (((v5170 == 1) ? 0x1 : 0x0) & 0x1))
  t107 = (v5207 ^ v5185)
  t108 = (v5221 * v5174)
  t109 = (v5228 ^ v5026)
  t110 = concat(0x0, ((v5254 == 1) ? 0x1 : 0x0))
  t111 = (v4918 ^ v5260)
  t112 = (v5262 * v5260)
  t113 = (v5273 >> 0x3c)
  t114 = (v5282 >> 0x20)
  t115 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
  t116 = zext<?>(v5299)
  t117 = zext<?>(v5302)
  t118 = (v5291 ^ v5269)
  t119 = (v5310 * v5260)
  t120 = (v5317 ^ v5026)
  t121 = (v5321 - v4486)
  t122 = (v5328 - v4712)
  t123 = (v5336 - v5113)
  t124 = (v5344 - v5161)
  t125 = (v5360 + v5352)
  t126 = (v5130 + v3400)
  t127 = (v5370 + v5161)
  t128 = (v5386 + v5378)
  t129 = (v5362 * v5303)
  t130 = (v5388 + v5396)
  t131 = zext<?>(v5434)
  t132 = zext<?>(v5439)
  t133 = zext<?>(v5449)
  t134 = zext<?>(v5452)
  t135 = (v5460 >> 0x17)
  t136 = zext<?>(v5471)
  t137 = zext<?>(v5474)
  t138 = zext<?>(v5518)
  t139 = (v5519 << 0x17)
  t140 = (v5453 | v5529)
  t141 = (v5462 >> 0x2e)
  t142 = zext<?>(v5559)
  t143 = zext<?>(v5570)
  t144 = (v5625 << 0x2e)
  t145 = (v5536 & v5640)
  t146 = (v5642 | v5633)
  t147 = (v5656 | v4699)
  t148 = (v5665 - v5649)
  t149 = (v5667 * v5704)
  t150 = (v5726 - v5649)
  t151 = (v5722 + v5649)
  t152 = (v5728 - v5722)
  t153 = (v5400 | v5148)
  t154 = (v5792 * v5759)
  t155 = (v5794 + v5736)
  t156 = (v5817 - v5785)
  t157 = (v5704 | v5759)
  t158 = (v5819 * v5827)
  t159 = (v5834 + v5785)
  t160 = (v5861 * v5827)
  t161 = (v5869 + v5785)
  t162 = (v5881 - v5750)
  t163 = (v5891 + v5883)
  t164 = (v5893 * v5827)
  t165 = (v5903 + v5911)
  t166 = (v5927 * v5759)
  t167 = (v5958 - v5960)
  t168 = (v5979 | v4716)
  t169 = concat(extract<63:8>(v5981), ((v5986 == 0) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v5981), (((v5986 == 0) ? 0x1 : 0x0) & 0xbc))
  t171 = zext<?>(v6005)
  t172 = (v6006 | v5759)
  t173 = (v6008 * v5962)
  t174 = (v6015 + v5960)
  t175 = (v6035 * v6031)
  t176 = (v6037 + v6029)
  t177 = (v6049 * v6029)
  t178 = (v6055 * v6031)
  t179 = (v6051 + v6057)
  t180 = (v5759 | v5658)
  t181 = (v6081 * v6089)
  t182 = (v6096 + v6073)
  t183 = (v6446 - v6439)
  t184 = (v6448 * v5827)
  t185 = (v6456 + v6439)
  t186 = (v6584 * v5658)
  t187 = (v6574 - v6592)
  t188 = (v6604 + v6596)
  t189 = (v6596 - v6614)
  t190 = (v6626 + v6618)
  t191 = (v6628 * v5303)
  t192 = (v6656 + v6592)
  t193 = (v6664 + v6614)
  t194 = (v6672 + v6636)
  t195 = (v6688 + v6680)
  t196 = (v6690 + v6311)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<31:0>(v2805)
  t282 = (v2813 & 0x7fffff)
  t283 = extract<31:0>((0xd8 + v2805))
  t284 = (v2824 & 0x7fffff)
  t285 = extract<63:56>(v2805)
  t286 = extract<55:48>(v2805)
  t287 = extract<47:40>(v2805)
  t288 = extract<39:32>(v2805)
  t289 = extract<31:24>(v2805)
  t290 = extract<23:16>(v2805)
  t291 = extract<15:8>(v2805)
  t292 = extract<31:0>(v2850)
  t293 = (v2857 & 0x7fffff)
  t294 = (v2827 - v2816)
  t295 = (extract<31:0>(v2850) + zext<?>(v2870))
  t296 = (v2876 & 0x7fffff)
  t297 = (v2887 - v2860)
  t298 = (extract<31:0>(v2911) + zext<?>(v2920))
  t299 = extract<63:56>(v3413)
  t300 = extract<55:48>(v3413)
  t301 = extract<47:40>(v3413)
  t302 = extract<39:32>(v3413)
  t303 = extract<31:24>(v3413)
  t304 = extract<23:16>(v3413)
  t305 = extract<15:8>(v3413)
  t306 = extract<63:56>(v3426)
  t307 = extract<55:48>(v3426)
  t308 = extract<47:40>(v3426)
  t309 = extract<39:32>(v3426)
  t310 = extract<31:24>(v3426)
  t311 = extract<23:16>(v3426)
  t312 = extract<15:8>(v3426)
  t313 = extract<63:56>(v3454)
  t314 = extract<55:48>(v3454)
  t315 = extract<47:40>(v3454)
  t316 = extract<39:32>(v3454)
  t317 = extract<31:24>(v3454)
  t318 = extract<23:16>(v3454)
  t319 = extract<15:8>(v3454)
  t320 = extract<63:56>(v3467)
  t321 = extract<55:48>(v3467)
  t322 = extract<47:40>(v3467)
  t323 = extract<39:32>(v3467)
  t324 = extract<31:24>(v3467)
  t325 = extract<23:16>(v3467)
  t326 = extract<15:8>(v3467)
  t327 = extract<63:56>(v3480)
  t328 = extract<55:48>(v3480)
  t329 = extract<47:40>(v3480)
  t330 = extract<39:32>(v3480)
  t331 = extract<31:24>(v3480)
  t332 = extract<23:16>(v3480)
  t333 = extract<15:8>(v3480)
  t334 = extract<63:56>(v3493)
  t335 = extract<55:48>(v3493)
  t336 = extract<47:40>(v3493)
  t337 = extract<39:32>(v3493)
  t338 = extract<31:24>(v3493)
  t339 = extract<23:16>(v3493)
  t340 = extract<15:8>(v3493)
  t341 = extract<63:56>(v3506)
  t342 = extract<55:48>(v3506)
  t343 = extract<47:40>(v3506)
  t344 = extract<39:32>(v3506)
  t345 = extract<31:24>(v3506)
  t346 = extract<23:16>(v3506)
  t347 = extract<15:8>(v3506)
  t348 = extract<63:56>(v4716)
  t349 = extract<55:48>(v4716)
  t350 = extract<47:40>(v4716)
  t351 = extract<39:32>(v4716)
  t352 = extract<31:24>(v4716)
  t353 = extract<23:16>(v4716)
  t354 = extract<15:8>(v4716)
  t355 = extract<63:56>(v4812)
  t356 = extract<55:48>(v4812)
  t357 = extract<47:40>(v4812)
  t358 = extract<39:32>(v4812)
  t359 = extract<31:24>(v4812)
  t360 = extract<23:16>(v4812)
  t361 = extract<15:8>(v4812)
  t362 = (((v4721 == 1) ? 0x1 : 0x0) & 0x1)
  t363 = zext<?>(v4870)
  t364 = (extract<31:0>(v4830) & v4871)
  t365 = (v5232 - v5239)
  t366 = (((v5170 == 1) ? 0x1 : 0x0) & 0x1)
  t367 = zext<?>(v5298)
  t368 = (extract<31:0>(v5258) & v5299)
  t369 = extract<63:56>(v5303)
  t370 = extract<55:48>(v5303)
  t371 = extract<47:40>(v5303)
  t372 = extract<39:32>(v5303)
  t373 = extract<31:24>(v5302)
  t374 = extract<23:16>(v5302)
  t375 = extract<15:8>(v5302)
  t376 = extract<63:56>(v5413)
  t377 = extract<55:48>(v5413)
  t378 = extract<47:40>(v5413)
  t379 = extract<39:32>(v5413)
  t380 = extract<31:24>(v5413)
  t381 = extract<23:16>(v5413)
  t382 = extract<15:8>(v5413)
  t383 = extract<31:0>(v5432)
  t384 = (v5434 & 0x7fffff)
  t385 = (v5449 & 0x7fffff)
  t386 = extract<31:0>(v5464)
  t387 = (v5471 & 0x7fffff)
  t388 = extract<31:0>(v5543)
  t389 = (v5518 & 0x7fffff)
  t390 = extract<63:56>(v5658)
  t391 = extract<55:48>(v5658)
  t392 = extract<47:40>(v5658)
  t393 = extract<39:32>(v5658)
  t394 = extract<31:24>(v5658)
  t395 = extract<23:16>(v5658)
  t396 = extract<15:8>(v5658)
  t397 = extract<63:56>(v5798)
  t398 = extract<55:48>(v5798)
  t399 = extract<47:40>(v5798)
  t400 = extract<39:32>(v5798)
  t401 = extract<31:24>(v5798)
  t402 = extract<23:16>(v5798)
  t403 = extract<15:8>(v5798)
  t404 = extract<63:56>(v5838)
  t405 = extract<55:48>(v5838)
  t406 = extract<47:40>(v5838)
  t407 = extract<39:32>(v5838)
  t408 = extract<31:24>(v5838)
  t409 = extract<23:16>(v5838)
  t410 = extract<15:8>(v5838)
  t411 = extract<63:56>(v5939)
  t412 = extract<55:48>(v5939)
  t413 = extract<47:40>(v5939)
  t414 = extract<39:32>(v5939)
  t415 = extract<31:24>(v5939)
  t416 = extract<23:16>(v5939)
  t417 = extract<15:8>(v5939)
  t418 = (((v5986 == 0) ? 0x1 : 0x0) & 0xbc)
  t419 = zext<?>(v6004)
  t420 = extract<63:56>(v6311)
  t421 = extract<55:48>(v6311)
  t422 = extract<47:40>(v6311)
  t423 = extract<39:32>(v6311)
  t424 = extract<31:24>(v6311)
  t425 = extract<23:16>(v6311)
  t426 = extract<15:8>(v6311)
  t427 = extract<63:56>(v6324)
  t428 = extract<55:48>(v6324)
  t429 = extract<47:40>(v6324)
  t430 = extract<39:32>(v6324)
  t431 = extract<31:24>(v6324)
  t432 = extract<23:16>(v6324)
  t433 = extract<15:8>(v6324)
  t434 = extract<63:56>(v6337)
  t435 = extract<55:48>(v6337)
  t436 = extract<47:40>(v6337)
  t437 = extract<39:32>(v6337)
  t438 = extract<31:24>(v6337)
  t439 = extract<23:16>(v6337)
  t440 = extract<15:8>(v6337)
  t441 = extract<63:56>(v5873)
  t442 = extract<55:48>(v5873)
  t443 = extract<47:40>(v5873)
  t444 = extract<39:32>(v5873)
  t445 = extract<31:24>(v5873)
  t446 = extract<23:16>(v5873)
  t447 = extract<15:8>(v5873)
  t448 = extract<63:56>(v5915)
  t449 = extract<55:48>(v5915)
  t450 = extract<47:40>(v5915)
  t451 = extract<39:32>(v5915)
  t452 = extract<31:24>(v5915)
  t453 = extract<23:16>(v5915)
  t454 = extract<15:8>(v5915)
  t455 = extract<63:56>(v6372)
  t456 = extract<55:48>(v6372)
  t457 = extract<47:40>(v6372)
  t458 = extract<39:32>(v6372)
  t459 = extract<31:24>(v6372)
  t460 = extract<23:16>(v6372)
  t461 = extract<15:8>(v6372)
  t462 = extract<63:56>(v6019)
  t463 = extract<55:48>(v6019)
  t464 = extract<47:40>(v6019)
  t465 = extract<39:32>(v6019)
  t466 = extract<31:24>(v6019)
  t467 = extract<23:16>(v6019)
  t468 = extract<15:8>(v6019)
  t469 = extract<63:56>(v6100)
  t470 = extract<55:48>(v6100)
  t471 = extract<47:40>(v6100)
  t472 = extract<39:32>(v6100)
  t473 = extract<31:24>(v6100)
  t474 = extract<23:16>(v6100)
  t475 = extract<15:8>(v6100)
  t476 = extract<63:56>(v6460)
  t477 = extract<55:48>(v6460)
  t478 = extract<47:40>(v6460)
  t479 = extract<39:32>(v6460)
  t480 = extract<31:24>(v6460)
  t481 = extract<23:16>(v6460)
  t482 = extract<15:8>(v6460)
  t483 = extract<7:0>(v6764)
  t484 = (0x2 * extract<7:0>(v6764))
  t485 = (0x3 * extract<7:0>(v6764))
  t486 = (0x4 * extract<7:0>(v6764))
  t487 = (0x5 * extract<7:0>(v6764))
  t488 = (0x6 * extract<7:0>(v6764))
  t489 = (0x7 * extract<7:0>(v6764))
  t490 = (0x8 * extract<7:0>(v6764))
  t491 = (0x9 * extract<7:0>(v6764))
  t492 = (0xa * extract<7:0>(v6764))
  t493 = (0xb * extract<7:0>(v6764))
  t494 = (0xc * extract<7:0>(v6764))
  t495 = (0xd * extract<7:0>(v6764))
  t496 = (0xe * extract<7:0>(v6764))
  t497 = (0xf * extract<7:0>(v6764))
  t498 = (0x10 * extract<7:0>(v6764))
  t499 = (0x11 * extract<7:0>(v6764))
  t500 = (0x12 * extract<7:0>(v6764))
  t501 = (0x13 * extract<7:0>(v6764))
  t502 = (0x14 * extract<7:0>(v6764))
  t503 = (0x15 * extract<7:0>(v6764))
  t504 = (0x16 * extract<7:0>(v6764))
  t505 = (0x17 * extract<7:0>(v6764))
  t506 = (0x18 * extract<7:0>(v6764))
  t507 = (0x19 * extract<7:0>(v6764))
  t508 = (0x1a * extract<7:0>(v6764))
  t509 = (0x1b * extract<7:0>(v6764))
  t510 = (0x1c * extract<7:0>(v6764))
  t511 = (0x1d * extract<7:0>(v6764))
  t512 = (0x1e * extract<7:0>(v6764))
  t513 = (0x1f * extract<7:0>(v6764))
  t514 = (0x20 * extract<7:0>(v6764))
  t515 = (0x21 * extract<7:0>(v6764))
  t516 = (0x22 * extract<7:0>(v6764))
  t517 = (0x23 * extract<7:0>(v6764))
  t518 = (0x24 * extract<7:0>(v6764))
  t519 = (0x25 * extract<7:0>(v6764))
  t520 = (0x26 * extract<7:0>(v6764))
  t521 = (0x27 * extract<7:0>(v6764))
  t522 = (0x28 * extract<7:0>(v6764))
  t523 = (0x29 * extract<7:0>(v6764))
  t524 = (0x2a * extract<7:0>(v6764))
  t525 = (0x2b * extract<7:0>(v6764))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14151181c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f7ab76: mov rbp, rsp
    rbp = v2783;

    // 0x141f7ab80: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141f7ab88: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141f7ab90: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141f7ab9d: mov ecx, esi
    rcx = t1;

    // 0x141f7ab9f: and ecx, ebx
    rcx = t2;

    // 0x141f7aba1: lea edi, [rsi + 0xd8]
    rdi = t3;

    // 0x141f7aba7: and edi, ebx
    rdi = t4;

    // 0x141f7aba9: mov rdx, rsi
    rdx = v2805;

    // 0x141f7abac: mov r9, rsi
    r9 = v2805;

    // 0x141f7abb3: shr rdx, 0x17
    rdx = t5;

    // 0x141f7abb7: mov esi, edx
    rsi = t6;

    // 0x141f7abb9: and esi, ebx
    rsi = t7;

    // 0x141f7abbd: adc edx, 0
    rdx = t8;

    // 0x141f7abc0: mov ecx, edx
    rcx = t8;

    // 0x141f7abc2: and ecx, ebx
    rcx = t9;

    // 0x141f7abc4: shl rdx, 0x17
    rdx = t10;

    // 0x141f7abc8: or rdi, rdx
    rdi = t11;

    // 0x141f7abcb: mov rdx, r9
    rdx = v2837;

    // 0x141f7abce: shr rdx, 0x2e
    rdx = t12;

    // 0x141f7abd4: adc edx, 0
    rdx = t13;

    // 0x141f7abd7: shl rdx, 0x2e
    rdx = t14;

    // 0x141f7abe5: and rdi, rcx
    rdi = t15;

    // 0x141f7abe8: or rdi, rdx
    rdi = t16;

    // 0x141f7ac09: seta sil
    rsi = t17;

    // 0x141f7ac3f: mov r9, rdx
    r9 = v3023;

    // 0x141f7ac67: sub r9, rdi
    r9 = t18;

    // 0x141f7ac6d: imul r9, rdx
    r9 = v3071;

    // 0x141f7ac71: imul rcx, rdx
    rcx = v3054;

    // 0x141f7ac88: mov r10, rsi
    r10 = v3106;

    // 0x141f7acb1: imul rsi, r10
    rsi = v3137;

    // 0x141f7acb5: mov r11, r10
    r11 = v3108;

    // 0x141f7acbf: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141f7acc7: mov rcx, rax
    rcx = v3186;

    // 0x141f7acca: mov r10, rax
    r10 = v3186;

    // 0x141f7ace2: mov rax, rcx
    rax = v3203;

    // 0x141f7ace8: mov rsi, rax
    rsi = v3214;

    // 0x141f7ad1a: mov r15, rdx
    r15 = v3254;

    // 0x141f7ad1d: add rax, rsi
    rax = v3219;

    // 0x141f7ad2d: mov rbx, rax
    rbx = v3260;

    // 0x141f7ad33: add rbx, rbx
    rbx = v3280;

    // 0x141f7ad36: lea rsi, [rax + rdx]
    rsi = v3276;

    // 0x141f7ad3a: mov r10, rsi
    r10 = v3295;

    // 0x141f7ad3d: sub rsi, rbx
    rsi = v3295;

    // 0x141f7ad40: mov rbx, rax
    rbx = v3260;

    // 0x141f7ad78: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f7ad80: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f7ad8c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141f7ad9a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141f7ada9: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141f7adb8: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141f7adc7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141f7add3: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141f7addf: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141f7adee: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141f7ae3d: imul rdx, r11
    rdx = v3604;

    // 0x141f7ae5c: mov rdi, r10
    rdi = v3439;

    // 0x141f7ae66: mov rcx, rdi
    rcx = v3658;

    // 0x141f7ae6d: mov rdx, rdi
    rdx = v3658;

    // 0x141f7ae81: mov r9, r10
    r9 = v3439;

    // 0x141f7ae8b: mov rcx, r9
    rcx = v3698;

    // 0x141f7ae92: mov rax, r9
    rax = v3698;

    // 0x141f7aec4: mov rdi, r10
    rdi = v3439;

    // 0x141f7aece: mov rcx, rdi
    rcx = v3777;

    // 0x141f7aed5: mov r8, rdi
    r8 = v3777;

    // 0x141f7af00: mov r8, r10
    r8 = v3439;

    // 0x141f7af0a: mov rcx, r8
    rcx = v3844;

    // 0x141f7af11: mov r9, r8
    r9 = v3844;

    // 0x141f7af44: mov r8, r10
    r8 = v3439;

    // 0x141f7af4e: mov rcx, r8
    rcx = v3927;

    // 0x141f7af55: mov r9, r8
    r9 = v3927;

    // 0x141f7af94: mov rdi, r10
    rdi = v3439;

    // 0x141f7af9e: mov rcx, rdi
    rcx = v4017;

    // 0x141f7afa5: mov rax, rdi
    rax = v4017;

    // 0x141f7afb9: mov r9, r10
    r9 = v3439;

    // 0x141f7afc3: mov rcx, r9
    rcx = v4057;

    // 0x141f7afca: mov rbx, r9
    rbx = v4057;

    // 0x141f7affc: mov r8, r10
    r8 = v3439;

    // 0x141f7b006: mov rcx, r8
    rcx = v4135;

    // 0x141f7b00d: mov r9, r8
    r9 = v4135;

    // 0x141f7b038: mov r9, r10
    r9 = v3439;

    // 0x141f7b049: mov rcx, r9
    rcx = v4213;

    // 0x141f7b050: mov rbx, r9
    rbx = v4213;

    // 0x141f7b08c: sub rbx, rsi
    rbx = v4300;

    // 0x141f7b08f: imul rbx, rdx
    rbx = v4302;

    // 0x141f7b0a1: mov rdi, rcx
    rdi = v4325;

    // 0x141f7b0b9: mov rcx, r10
    rcx = v4354;

    // 0x141f7b0c0: mov r9, r10
    r9 = v4354;

    // 0x141f7b0c7: shr r9, cl
    r9 = v4369;

    // 0x141f7b0db: add rbx, rsi
    rbx = v4310;

    // 0x141f7b0de: mov rax, r9
    rax = v4394;

    // 0x141f7b0fb: mov r10, qword ptr [rbp - 0x10]
    r10 = v3480;

    // 0x141f7b0ff: mov rdx, r10
    rdx = v4442;

    // 0x141f7b102: xor rdx, rax
    rdx = t19;

    // 0x141f7b105: imul rdx, rax
    rdx = t20;

    // 0x141f7b109: mov rcx, rdx
    rcx = v4453;

    // 0x141f7b10c: shr rcx, 0x3c
    rcx = t21;

    // 0x141f7b110: mov r8, rdx
    r8 = v4453;

    // 0x141f7b113: shr r8, 0x20
    r8 = t22;

    // 0x141f7b117: shr r8, cl
    r8 = t23;

    // 0x141f7b11e: add r15, rbx
    r15 = v4412;

    // 0x141f7b121: xor r8, rdx
    r8 = t24;

    // 0x141f7b124: imul r8, rax
    r8 = t25;

    // 0x141f7b132: mov rsi, r10
    rsi = v4442;

    // 0x141f7b135: xor rsi, rdx
    rsi = t26;

    // 0x141f7b138: imul rsi, rdx
    rsi = t27;

    // 0x141f7b13c: mov rcx, rsi
    rcx = v4516;

    // 0x141f7b13f: shr rcx, 0x3c
    rcx = t28;

    // 0x141f7b143: mov rax, rsi
    rax = v4516;

    // 0x141f7b146: shr rax, 0x20
    rax = t29;

    // 0x141f7b14a: shr rax, cl
    rax = t30;

    // 0x141f7b14d: xor rax, rsi
    rax = t31;

    // 0x141f7b150: imul rax, rdx
    rax = t32;

    // 0x141f7b154: xor rax, r8
    rax = t33;

    // 0x141f7b161: mov rsi, r10
    rsi = v4442;

    // 0x141f7b164: mov r9, r10
    r9 = v4442;

    // 0x141f7b167: xor rsi, rdx
    rsi = t34;

    // 0x141f7b16a: imul rsi, rdx
    rsi = t35;

    // 0x141f7b16e: mov rcx, rsi
    rcx = v4576;

    // 0x141f7b171: shr rcx, 0x3c
    rcx = t36;

    // 0x141f7b175: mov r11, rsi
    r11 = v4576;

    // 0x141f7b178: shr r11, 0x20
    r11 = t37;

    // 0x141f7b17c: shr r11, cl
    r11 = t38;

    // 0x141f7b189: xor rcx, rax
    rcx = t39;

    // 0x141f7b18c: xor r11, rsi
    r11 = t40;

    // 0x141f7b18f: imul r11, rdx
    r11 = t41;

    // 0x141f7b193: xor r11, r8
    r11 = t42;

    // 0x141f7b1a0: xor rdx, r11
    rdx = t43;

    // 0x141f7b1ae: mov r10, r14
    r10 = v2809;

    // 0x141f7b1d7: imul r12, rax
    r12 = v4691;

    // 0x141f7b1db: or rdx, rcx
    rdx = t44;

    // 0x141f7b1e2: sete al
    rax = t45;

    // 0x141f7b1ef: mov rsi, r9
    rsi = v4567;

    // 0x141f7b1f2: mov r14, r9
    r14 = v4567;

    // 0x141f7b1f5: xor rsi, rdx
    rsi = t46;

    // 0x141f7b1f8: imul rsi, rdx
    rsi = t47;

    // 0x141f7b1fc: mov rcx, rsi
    rcx = v4749;

    // 0x141f7b1ff: shr rcx, 0x3c
    rcx = t48;

    // 0x141f7b203: mov rbx, rsi
    rbx = v4749;

    // 0x141f7b206: shr rbx, 0x20
    rbx = t49;

    // 0x141f7b20a: shr rbx, cl
    rbx = t50;

    // 0x141f7b20d: xor rbx, rsi
    rbx = t51;

    // 0x141f7b210: imul rbx, rdx
    rbx = t52;

    // 0x141f7b214: and al, dil
    rax = t53;

    // 0x141f7b217: xor rbx, r8
    rbx = t54;

    // 0x141f7b227: xor rcx, rbx
    rcx = t55;

    // 0x141f7b22e: sete r11b
    r11 = t56;

    // 0x141f7b23c: xor r14, rdx
    r14 = t57;

    // 0x141f7b23f: imul r14, rdx
    r14 = t58;

    // 0x141f7b243: mov rcx, r14
    rcx = v4841;

    // 0x141f7b246: shr rcx, 0x3c
    rcx = t59;

    // 0x141f7b24a: mov rbx, r14
    rbx = v4841;

    // 0x141f7b24d: shr rbx, 0x20
    rbx = t60;

    // 0x141f7b251: shr rbx, cl
    rbx = t61;

    // 0x141f7b254: movzx eax, al
    rax = t62;

    // 0x141f7b257: and r11d, eax
    r11 = t63;

    // 0x141f7b25a: xor rbx, r14
    rbx = t64;

    // 0x141f7b25d: imul rbx, rdx
    rbx = t65;

    // 0x141f7b261: xor rbx, r8
    rbx = t66;

    // 0x141f7b264: sub rbx, r15
    rbx = t67;

    // 0x141f7b267: sub rbx, r12
    rbx = t68;

    // 0x141f7b274: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3493;

    // 0x141f7b278: mov r14, rdi
    r14 = v4918;

    // 0x141f7b27b: xor r14, rax
    r14 = t69;

    // 0x141f7b27e: imul r14, rax
    r14 = t70;

    // 0x141f7b282: mov rcx, r14
    rcx = v4929;

    // 0x141f7b285: shr rcx, 0x3c
    rcx = t71;

    // 0x141f7b289: mov r8, r14
    r8 = v4929;

    // 0x141f7b28c: shr r8, 0x20
    r8 = t72;

    // 0x141f7b290: shr r8, cl
    r8 = t73;

    // 0x141f7b29d: add r9, rbx
    r9 = t74;

    // 0x141f7b2a0: xor r8, r14
    r8 = t75;

    // 0x141f7b2a3: imul r8, rax
    r8 = t76;

    // 0x141f7b2b1: mov rbx, rdi
    rbx = v4918;

    // 0x141f7b2b4: xor rbx, rax
    rbx = t77;

    // 0x141f7b2b7: imul rbx, rax
    rbx = t78;

    // 0x141f7b2bb: mov rcx, rbx
    rcx = v4990;

    // 0x141f7b2be: shr rcx, 0x3c
    rcx = t79;

    // 0x141f7b2c2: mov r13, rbx
    r13 = v4990;

    // 0x141f7b2c5: shr r13, 0x20
    r13 = t80;

    // 0x141f7b2c9: shr r13, cl
    r13 = t81;

    // 0x141f7b2cc: xor r13, rbx
    r13 = t82;

    // 0x141f7b2cf: imul r13, rax
    r13 = t83;

    // 0x141f7b2d3: xor r8, r13
    r8 = t84;

    // 0x141f7b2e0: xor rax, r8
    rax = t85;

    // 0x141f7b2ed: mov rbx, rdi
    rbx = v4918;

    // 0x141f7b2f0: xor rbx, r8
    rbx = t86;

    // 0x141f7b2f3: imul rbx, r8
    rbx = t87;

    // 0x141f7b2f7: mov rcx, rbx
    rcx = v5057;

    // 0x141f7b2fa: shr rcx, 0x3c
    rcx = t88;

    // 0x141f7b2fe: mov r14, rbx
    r14 = v5057;

    // 0x141f7b301: shr r14, 0x20
    r14 = t89;

    // 0x141f7b305: shr r14, cl
    r14 = t90;

    // 0x141f7b308: xor r14, rbx
    r14 = t91;

    // 0x141f7b30b: imul r14, r8
    r14 = t92;

    // 0x141f7b30f: xor r14, r13
    r14 = t93;

    // 0x141f7b31c: xor rcx, r14
    rcx = t94;

    // 0x141f7b31f: imul r9, r11
    r9 = t95;

    // 0x141f7b326: mov r10, qword ptr [rbp - 0x20]
    r10 = v3108;

    // 0x141f7b32d: lea r14, [r12 + r9]
    r14 = t96;

    // 0x141f7b331: add r14, r15
    r14 = t97;

    // 0x141f7b33e: sub rbx, r14
    rbx = t98;

    // 0x141f7b349: imul rbx, rdx
    rbx = v5140;

    // 0x141f7b34d: or rcx, rax
    rcx = t99;

    // 0x141f7b350: sete sil
    rsi = t100;

    // 0x141f7b35e: mov rdx, rdi
    rdx = v4918;

    // 0x141f7b361: xor rdx, r8
    rdx = t101;

    // 0x141f7b364: imul rdx, r8
    rdx = t102;

    // 0x141f7b368: mov rcx, rdx
    rcx = v5185;

    // 0x141f7b36b: shr rcx, 0x3c
    rcx = t103;

    // 0x141f7b36f: mov rax, rdx
    rax = v5185;

    // 0x141f7b372: shr rax, 0x20
    rax = t104;

    // 0x141f7b376: shr rax, cl
    rax = t105;

    // 0x141f7b379: and sil, r10b
    rsi = t106;

    // 0x141f7b37c: xor rax, rdx
    rax = t107;

    // 0x141f7b37f: imul rax, r8
    rax = t108;

    // 0x141f7b383: xor rax, r13
    rax = t109;

    // 0x141f7b395: sete dl
    rdx = t110;

    // 0x141f7b398: mov r10, rdx
    r10 = v5256;

    // 0x141f7b3a5: xor rdi, r8
    rdi = t111;

    // 0x141f7b3a8: imul rdi, r8
    rdi = t112;

    // 0x141f7b3ac: mov rcx, rdi
    rcx = v5269;

    // 0x141f7b3af: shr rcx, 0x3c
    rcx = t113;

    // 0x141f7b3b3: mov rdx, rdi
    rdx = v5269;

    // 0x141f7b3b6: shr rdx, 0x20
    rdx = t114;

    // 0x141f7b3ba: shr rdx, cl
    rdx = t115;

    // 0x141f7b3bd: movzx ecx, sil
    rcx = t116;

    // 0x141f7b3c1: and r10d, ecx
    r10 = t117;

    // 0x141f7b3c4: xor rdx, rdi
    rdx = t118;

    // 0x141f7b3c7: imul rdx, r8
    rdx = t119;

    // 0x141f7b3cb: xor rdx, r13
    rdx = t120;

    // 0x141f7b3ce: sub rdx, r15
    rdx = t121;

    // 0x141f7b3d1: sub rdx, r12
    rdx = t122;

    // 0x141f7b3d4: sub rdx, r9
    rdx = t123;

    // 0x141f7b3d7: sub rdx, rbx
    rdx = t124;

    // 0x141f7b3e4: add rax, rdx
    rax = t125;

    // 0x141f7b3e7: add r14, qword ptr [rbp - 0x58]
    r14 = t126;

    // 0x141f7b3eb: add r14, rbx
    r14 = t127;

    // 0x141f7b3f8: add rcx, r14
    rcx = t128;

    // 0x141f7b3fb: imul rax, r10
    rax = t129;

    // 0x141f7b3ff: mov r12, r10
    r12 = v5303;

    // 0x141f7b406: add rcx, rax
    rcx = t130;

    // 0x141f7b40d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3480;

    // 0x141f7b411: mov esi, edx
    rsi = t131;

    // 0x141f7b418: and esi, eax
    rsi = t132;

    // 0x141f7b41a: mov r9, qword ptr [rbp - 0x98]
    r9 = v3532;

    // 0x141f7b421: lea ecx, [r9 + rdx]
    rcx = t133;

    // 0x141f7b425: and ecx, eax
    rcx = t134;

    // 0x141f7b427: mov rdi, rdx
    rdi = v5432;

    // 0x141f7b42a: mov r8, rdx
    r8 = v5432;

    // 0x141f7b42d: shr rdi, 0x17
    rdi = t135;

    // 0x141f7b431: mov ebx, edi
    rbx = t136;

    // 0x141f7b433: and ebx, eax
    rbx = t137;

    // 0x141f7b43b: mov rdx, r9
    rdx = v5447;

    // 0x141f7b44b: add edi, edx
    rdi = t138;

    // 0x141f7b44d: mov esi, edi
    rsi = t138;

    // 0x141f7b44f: shl rdi, 0x17
    rdi = t139;

    // 0x141f7b453: or rcx, rdi
    rcx = t140;

    // 0x141f7b456: shr r8, 0x2e
    r8 = t141;

    // 0x141f7b45a: mov rdi, r9
    rdi = v5447;

    // 0x141f7b461: add edi, r8d
    rdi = t142;

    // 0x141f7b464: mov r8, rdi
    r8 = v5560;

    // 0x141f7b467: and esi, r10d
    rsi = t143;

    // 0x141f7b482: add esi, r8d
    rsi = t142;

    // 0x141f7b485: shl rsi, 0x2e
    rsi = t144;

    // 0x141f7b493: and rcx, rax
    rcx = t145;

    // 0x141f7b496: or rcx, rsi
    rcx = t146;

    // 0x141f7b499: mov r13, r11
    r13 = v4875;

    // 0x141f7b49c: or r13, qword ptr [rbp - 0x70]
    r13 = t147;

    // 0x141f7b4a0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3413;

    // 0x141f7b4a7: sub rsi, rcx
    rsi = t148;

    // 0x141f7b4bc: mov r15, qword ptr [rbp - 0x40]
    r15 = v4325;

    // 0x141f7b4c0: or r9, r15
    r9 = v5695;

    // 0x141f7b4c3: or r9, r13
    r9 = v5658;

    // 0x141f7b4ca: imul rsi, r9
    rsi = t149;

    // 0x141f7b4ce: mov r8, qword ptr [rbp - 0x38]
    r8 = v2805;

    // 0x141f7b4d2: sub r8, rcx
    r8 = t150;

    // 0x141f7b4d5: lea rdx, [rsi + rcx]
    rdx = t151;

    // 0x141f7b4d9: sub r8, rsi
    r8 = t152;

    // 0x141f7b4e6: mov rax, qword ptr [rbp - 0x60]
    rax = v2809;

    // 0x141f7b4ef: or r12, qword ptr [rbp - 0x18]
    r12 = t153;

    // 0x141f7b4f9: mov rax, qword ptr [rbp - 0x88]
    rax = v3439;

    // 0x141f7b500: mov rsi, rax
    rsi = v5781;

    // 0x141f7b506: mov rcx, r8
    rcx = v5738;

    // 0x141f7b509: imul rcx, r12
    rcx = t154;

    // 0x141f7b50d: add rcx, rdx
    rcx = t155;

    // 0x141f7b514: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3426;

    // 0x141f7b518: sub rcx, rsi
    rcx = t156;

    // 0x141f7b51b: or r9, r12
    r9 = t157;

    // 0x141f7b51e: imul rcx, r9
    rcx = t158;

    // 0x141f7b522: add rcx, rsi
    rcx = t159;

    // 0x141f7b529: mov rcx, rax
    rcx = v5781;

    // 0x141f7b52c: mov r8, rax
    r8 = v5781;

    // 0x141f7b532: imul rcx, r9
    rcx = t160;

    // 0x141f7b536: add rcx, rsi
    rcx = t161;

    // 0x141f7b539: mov rax, qword ptr [rbp - 0xb8]
    rax = v3454;

    // 0x141f7b540: sub rax, rbx
    rax = t162;

    // 0x141f7b54d: add rdx, rax
    rdx = t163;

    // 0x141f7b55d: imul rdx, r9
    rdx = t164;

    // 0x141f7b561: add r10, rdx
    r10 = t165;

    // 0x141f7b564: mov rax, qword ptr [rbp - 0xd0]
    rax = v3186;

    // 0x141f7b56b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3568;

    // 0x141f7b56f: sub rdx, rax
    rdx = v5925;

    // 0x141f7b572: imul rdx, r12
    rdx = t166;

    // 0x141f7b576: add rdx, rax
    rdx = v5935;

    // 0x141f7b57d: mov rax, qword ptr [rbp - 0xc8]
    rax = v3467;

    // 0x141f7b584: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3519;

    // 0x141f7b58b: sub rax, rsi
    rax = t167;

    // 0x141f7b594: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4812;

    // 0x141f7b598: or rdx, qword ptr [rbp - 0x80]
    rdx = t168;

    // 0x141f7b59c: setne dl
    rdx = t169;

    // 0x141f7b59f: or dl, bl
    rdx = t169;

    // 0x141f7b5a1: and dl, dil
    rdx = t170;

    // 0x141f7b5a4: movzx r11d, dl
    r11 = t171;

    // 0x141f7b5a8: or r11, r12
    r11 = t172;

    // 0x141f7b5ab: imul r11, rax
    r11 = t173;

    // 0x141f7b5af: add r11, rsi
    r11 = t174;

    // 0x141f7b5b2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4282;

    // 0x141f7b5b6: mov rax, qword ptr [rbp - 0x48]
    rax = v3493;

    // 0x141f7b5ba: imul rdx, rax
    rdx = v6029;

    // 0x141f7b5c8: imul rsi, rdx
    rsi = t175;

    // 0x141f7b5cc: add rsi, rax
    rsi = t176;

    // 0x141f7b5d9: imul rdi, rax
    rdi = t177;

    // 0x141f7b5e7: imul r14, rdx
    r14 = t178;

    // 0x141f7b5eb: add rdi, r14
    rdi = t179;

    // 0x141f7b5f2: add rsi, rdi
    rsi = v6041;

    // 0x141f7b5f5: sub r14, rdi
    r14 = v6057;

    // 0x141f7b5f8: or r12, r13
    r12 = t180;

    // 0x141f7b5fb: imul r14, r12
    r14 = t181;

    // 0x141f7b5ff: add r14, rsi
    r14 = t182;

    // 0x141f7b602: mov r12, r8
    r12 = v5859;

    // 0x141f7b630: mov rax, r12
    rax = v6108;

    // 0x141f7b64b: mov rdi, rsi
    rdi = v6212;

    // 0x141f7b652: or rbx, rdi
    rbx = v6169;

    // 0x141f7b676: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x141f7b67d: mov r15, qword ptr [rbp - 0x20]
    r15 = v5413;

    // 0x141f7b685: mov rax, qword ptr [rbp - 0x38]
    rax = v5798;

    // 0x141f7b68e: mov rax, qword ptr [rbp - 0x30]
    rax = v5838;

    // 0x141f7b6a4: mov rax, qword ptr [rbp - 0x28]
    rax = v5939;

    // 0x141f7b6d8: or rbx, r8
    rbx = v6417;

    // 0x141f7b6db: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3506;

    // 0x141f7b6e2: sub rcx, rbx
    rcx = t183;

    // 0x141f7b6e5: imul rcx, r9
    rcx = t184;

    // 0x141f7b6e9: add rcx, rbx
    rcx = t185;

    // 0x141f7b713: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4325;

    // 0x141f7b71b: add rcx, rax
    rcx = v6491;

    // 0x141f7b730: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3988;

    // 0x141f7b753: add rcx, rdx
    rcx = v6538;

    // 0x141f7b756: imul rcx, qword ptr [rbp - 0x50]
    rcx = v6540;

    // 0x141f7b76f: sub rdx, rdi
    rdx = v6552;

    // 0x141f7b77f: imul rsi, qword ptr [rbp - 0x10]
    rsi = t186;

    // 0x141f7b784: sub rdx, rsi
    rdx = t187;

    // 0x141f7b791: add r8, rdx
    r8 = t188;

    // 0x141f7b794: imul r8, qword ptr [rbp - 0x18]
    r8 = v6606;

    // 0x141f7b799: sub rdx, r8
    rdx = t189;

    // 0x141f7b7a6: add r10, rdx
    r10 = t190;

    // 0x141f7b7a9: imul r10, qword ptr [rbp - 0x68]
    r10 = t191;

    // 0x141f7b7ae: add rax, qword ptr [rbp - 0xe0]
    rax = v3441;

    // 0x141f7b7b8: add rax, rdi
    rax = v6648;

    // 0x141f7b7bb: add rax, rsi
    rax = t192;

    // 0x141f7b7be: add rax, r8
    rax = t193;

    // 0x141f7b7c1: add rax, r10
    rax = t194;

    // 0x141f7b7ce: add rcx, rax
    rcx = t195;

    // 0x141f7b7d1: add rcx, r15
    rcx = t196;

    // 0x141f7b7db: pop rbp
    rbp = v2057;

    // 0x1403a36aa: mov rsp, r12
    rsp = v6309;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6324;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6337;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5873;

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
    r9 = v5915;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6372;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6019;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6100;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6460;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a36ba: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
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
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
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

    // 0x1403a7dcf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14151182d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14151183b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141511850: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xfc;
    *(uint8_t*)0x7fff001fefe6 = 0xea;
    *(uint8_t*)0x7fff001fefe5 = 0x4c;
    *(uint8_t*)0x7fff001fefe4 = 0xcd;
    *(uint8_t*)0x7fff001fefe3 = 0x73;
    *(uint8_t*)0x7fff001fefe2 = 0x79;
    *(uint8_t*)0x7fff001fefe1 = 0xea;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141f7ab75: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f7ab9d: mov ecx, esi
    *(bytes<0>*)<sym> = t281;

    // 0x141f7ab9f: and ecx, ebx
    *(bytes<0>*)<sym> = t282;

    // 0x141f7aba1: lea edi, [rsi + 0xd8]
    *(bytes<0>*)<sym> = t283;

    // 0x141f7aba7: and edi, ebx
    *(bytes<0>*)<sym> = t284;

    // 0x141f7abaf: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t285;
    *(uint8_t*)0x7fff001fedfe = t286;
    *(uint8_t*)0x7fff001fedfd = t287;
    *(uint8_t*)0x7fff001fedfc = t288;
    *(uint8_t*)0x7fff001fedfb = t289;
    *(uint8_t*)0x7fff001fedfa = t290;
    *(uint8_t*)0x7fff001fedf9 = t291;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x141f7abb7: mov esi, edx
    *(bytes<0>*)<sym> = t292;

    // 0x141f7abb9: and esi, ebx
    *(bytes<0>*)<sym> = t293;

    // 0x141f7abbb: cmp edi, ecx
    *(bytes<0>*)<sym> = t294;

    // 0x141f7abbd: adc edx, 0
    *(bytes<0>*)<sym> = t295;

    // 0x141f7abc2: and ecx, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x141f7abd2: cmp ecx, esi
    *(bytes<0>*)<sym> = t297;

    // 0x141f7abd4: adc edx, 0
    *(bytes<0>*)<sym> = t298;

    // 0x141f7abf5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x259cb1fc7e29c8dd;

    // 0x141f7abf8: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141f7ac06: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x259cb1fc7e29c8de;

    // 0x141f7ac1e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x566d8e2d2162152e;

    // 0x141f7ac2f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x566d8e2d2162152d;

    // 0x141f7ac35: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f7ac81: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x978b6ae2e8d812a;

    // 0x141f7acb8: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3108;

    // 0x141f7accd: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3186;

    // 0x141f7ad69: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7ad71: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7ad7c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x52;
    *(uint8_t*)0x7fff001fedde = 0x35;
    *(uint8_t*)0x7fff001feddd = 0x8a;
    *(uint8_t*)0x7fff001feddc = 0xf4;
    *(uint8_t*)0x7fff001feddb = 0x95;
    *(uint8_t*)0x7fff001fedda = 0x9a;
    *(uint8_t*)0x7fff001fedd9 = 0x73;
    *(uint64_t*)0x7fff001fedd8 = v3400;

    // 0x141f7ad85: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t299;
    *(uint8_t*)0x7fff001fed86 = t300;
    *(uint8_t*)0x7fff001fed85 = t301;
    *(uint8_t*)0x7fff001fed84 = t302;
    *(uint8_t*)0x7fff001fed83 = t303;
    *(uint8_t*)0x7fff001fed82 = t304;
    *(uint8_t*)0x7fff001fed81 = t305;
    *(uint64_t*)0x7fff001fed80 = v3413;

    // 0x141f7ad91: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t306;
    *(uint8_t*)0x7fff001fee06 = t307;
    *(uint8_t*)0x7fff001fee05 = t308;
    *(uint8_t*)0x7fff001fee04 = t309;
    *(uint8_t*)0x7fff001fee03 = t310;
    *(uint8_t*)0x7fff001fee02 = t311;
    *(uint8_t*)0x7fff001fee01 = t312;
    *(uint64_t*)0x7fff001fee00 = v3426;

    // 0x141f7ada2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3441;

    // 0x141f7adb1: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t313;
    *(uint8_t*)0x7fff001fed7e = t314;
    *(uint8_t*)0x7fff001fed7d = t315;
    *(uint8_t*)0x7fff001fed7c = t316;
    *(uint8_t*)0x7fff001fed7b = t317;
    *(uint8_t*)0x7fff001fed7a = t318;
    *(uint8_t*)0x7fff001fed79 = t319;
    *(uint64_t*)0x7fff001fed78 = v3454;

    // 0x141f7adc0: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t320;
    *(uint8_t*)0x7fff001fed6e = t321;
    *(uint8_t*)0x7fff001fed6d = t322;
    *(uint8_t*)0x7fff001fed6c = t323;
    *(uint8_t*)0x7fff001fed6b = t324;
    *(uint8_t*)0x7fff001fed6a = t325;
    *(uint8_t*)0x7fff001fed69 = t326;
    *(uint64_t*)0x7fff001fed68 = v3467;

    // 0x141f7adcf: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
    *(uint64_t*)0x7fff001fee20 = v3480;

    // 0x141f7addb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t334;
    *(uint8_t*)0x7fff001fedee = t335;
    *(uint8_t*)0x7fff001feded = t336;
    *(uint8_t*)0x7fff001fedec = t337;
    *(uint8_t*)0x7fff001fedeb = t338;
    *(uint8_t*)0x7fff001fedea = t339;
    *(uint8_t*)0x7fff001fede9 = t340;
    *(uint64_t*)0x7fff001fede8 = v3493;

    // 0x141f7ade7: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t341;
    *(uint8_t*)0x7fff001fed5e = t342;
    *(uint8_t*)0x7fff001fed5d = t343;
    *(uint8_t*)0x7fff001fed5c = t344;
    *(uint8_t*)0x7fff001fed5b = t345;
    *(uint8_t*)0x7fff001fed5a = t346;
    *(uint8_t*)0x7fff001fed59 = t347;
    *(uint64_t*)0x7fff001fed58 = v3506;

    // 0x141f7adf6: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x5a;
    *(uint8_t*)0x7fff001fed76 = 0xd0;
    *(uint8_t*)0x7fff001fed75 = 0x7e;
    *(uint8_t*)0x7fff001fed74 = 0xa4;
    *(uint8_t*)0x7fff001fed73 = 0xab;
    *(uint8_t*)0x7fff001fed72 = 0x86;
    *(uint8_t*)0x7fff001fed71 = 0x50;
    *(uint64_t*)0x7fff001fed70 = v3519;

    // 0x141f7ae01: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3532;

    // 0x141f7ae19: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3568;

    // 0x141f7ae4e: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v3626;

    // 0x141f7af73: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6998cd79ed0e757e;

    // 0x141f7af83: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3988;

    // 0x141f7b03b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3439;

    // 0x141f7b07e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4282;

    // 0x141f7b0a4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4325;

    // 0x141f7b0d4: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xe7;
    *(uint8_t*)0x7fff001fed96 = 0x43;
    *(uint8_t*)0x7fff001fed95 = 0xed;
    *(uint8_t*)0x7fff001fed94 = 0x27;
    *(uint8_t*)0x7fff001fed93 = 0x38;
    *(uint8_t*)0x7fff001fed92 = 0xea;
    *(uint8_t*)0x7fff001fed91 = 0x8f;
    *(uint64_t*)0x7fff001fed90 = v4394;

    // 0x141f7b1a8: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xbc;

    // 0x141f7b1b1: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0xfc;
    *(uint8_t*)0x7fff001fedd6 = 0xea;
    *(uint8_t*)0x7fff001fedd5 = 0x4c;
    *(uint8_t*)0x7fff001fedd4 = 0xcd;
    *(uint8_t*)0x7fff001fedd3 = 0x73;
    *(uint8_t*)0x7fff001fedd2 = 0x79;
    *(uint8_t*)0x7fff001fedd1 = 0xea;
    *(uint64_t*)0x7fff001fedd0 = v2809;

    // 0x141f7b1bc: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x141f7b1d3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4699;

    // 0x141f7b1de: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t348;
    *(uint8_t*)0x7fff001fedb6 = t349;
    *(uint8_t*)0x7fff001fedb5 = t350;
    *(uint8_t*)0x7fff001fedb4 = t351;
    *(uint8_t*)0x7fff001fedb3 = t352;
    *(uint8_t*)0x7fff001fedb2 = t353;
    *(uint8_t*)0x7fff001fedb1 = t354;
    *(uint64_t*)0x7fff001fedb0 = v4716;

    // 0x141f7b22a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t355;
    *(uint8_t*)0x7fff001fedbe = t356;
    *(uint8_t*)0x7fff001fedbd = t357;
    *(uint8_t*)0x7fff001fedbc = t358;
    *(uint8_t*)0x7fff001fedbb = t359;
    *(uint8_t*)0x7fff001fedba = t360;
    *(uint8_t*)0x7fff001fedb9 = t361;
    *(uint64_t*)0x7fff001fedb8 = v4812;

    // 0x141f7b254: movzx eax, al
    *(bytes<0>*)<sym> = t362;
    *(bytes<0>*)<sym> = t363;

    // 0x141f7b257: and r11d, eax
    *(bytes<0>*)<sym> = t364;

    // 0x141f7b345: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5148;

    // 0x141f7b392: cmp rax, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x141f7b3bd: movzx ecx, sil
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x141f7b3c1: and r10d, ecx
    *(bytes<0>*)<sym> = t368;

    // 0x141f7b402: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t369;
    *(uint8_t*)0x7fff001fedce = t370;
    *(uint8_t*)0x7fff001fedcd = t371;
    *(uint8_t*)0x7fff001fedcc = t372;
    *(uint8_t*)0x7fff001fedcb = t373;
    *(uint8_t*)0x7fff001fedca = t374;
    *(uint8_t*)0x7fff001fedc9 = t375;
    *(uint64_t*)0x7fff001fedc8 = v5303;

    // 0x141f7b409: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t376;
    *(uint8_t*)0x7fff001fee16 = t377;
    *(uint8_t*)0x7fff001fee15 = t378;
    *(uint8_t*)0x7fff001fee14 = t379;
    *(uint8_t*)0x7fff001fee13 = t380;
    *(uint8_t*)0x7fff001fee12 = t381;
    *(uint8_t*)0x7fff001fee11 = t382;
    *(uint64_t*)0x7fff001fee10 = v5413;

    // 0x141f7b411: mov esi, edx
    *(bytes<0>*)<sym> = t383;

    // 0x141f7b418: and esi, eax
    *(bytes<0>*)<sym> = t384;

    // 0x141f7b421: lea ecx, [r9 + rdx]
    *(bytes<0>*)<sym> = t383;

    // 0x141f7b425: and ecx, eax
    *(bytes<0>*)<sym> = t385;

    // 0x141f7b431: mov ebx, edi
    *(bytes<0>*)<sym> = t386;

    // 0x141f7b433: and ebx, eax
    *(bytes<0>*)<sym> = t387;

    // 0x141f7b444: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7b44b: add edi, edx
    *(bytes<0>*)<sym> = t386;

    // 0x141f7b461: add edi, r8d
    *(bytes<0>*)<sym> = t388;

    // 0x141f7b467: and esi, r10d
    *(bytes<0>*)<sym> = t389;

    // 0x141f7b46c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7b474: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7b4c6: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
    *(uint64_t*)0x7fff001fee20 = v5658;

    // 0x141f7b510: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t397;
    *(uint8_t*)0x7fff001fedfe = t398;
    *(uint8_t*)0x7fff001fedfd = t399;
    *(uint8_t*)0x7fff001fedfc = t400;
    *(uint8_t*)0x7fff001fedfb = t401;
    *(uint8_t*)0x7fff001fedfa = t402;
    *(uint8_t*)0x7fff001fedf9 = t403;
    *(uint64_t*)0x7fff001fedf8 = v5798;

    // 0x141f7b525: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t404;
    *(uint8_t*)0x7fff001fee06 = t405;
    *(uint8_t*)0x7fff001fee05 = t406;
    *(uint8_t*)0x7fff001fee04 = t407;
    *(uint8_t*)0x7fff001fee03 = t408;
    *(uint8_t*)0x7fff001fee02 = t409;
    *(uint8_t*)0x7fff001fee01 = t410;
    *(uint64_t*)0x7fff001fee00 = v5838;

    // 0x141f7b579: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t411;
    *(uint8_t*)0x7fff001fee0e = t412;
    *(uint8_t*)0x7fff001fee0d = t413;
    *(uint8_t*)0x7fff001fee0c = t414;
    *(uint8_t*)0x7fff001fee0b = t415;
    *(uint8_t*)0x7fff001fee0a = t416;
    *(uint8_t*)0x7fff001fee09 = t417;
    *(uint64_t*)0x7fff001fee08 = v5939;

    // 0x141f7b5a4: movzx r11d, dl
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x141f7b638: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x141f7b640: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x141f7b65c: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7b674: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7b681: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t420;
    *(uint8_t*)0x7fff001fee46 = t421;
    *(uint8_t*)0x7fff001fee45 = t422;
    *(uint8_t*)0x7fff001fee44 = t423;
    *(uint8_t*)0x7fff001fee43 = t424;
    *(uint8_t*)0x7fff001fee42 = t425;
    *(uint8_t*)0x7fff001fee41 = t426;
    *(uint64_t*)0x7fff001fee40 = v6311;

    // 0x141f7b689: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v6324;

    // 0x141f7b692: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t438;
    *(uint8_t*)0x7fff001fee72 = t439;
    *(uint8_t*)0x7fff001fee71 = t440;
    *(uint64_t*)0x7fff001fee70 = v6337;

    // 0x141f7b697: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t441;
    *(uint8_t*)0x7fff001fee8e = t442;
    *(uint8_t*)0x7fff001fee8d = t443;
    *(uint8_t*)0x7fff001fee8c = t444;
    *(uint8_t*)0x7fff001fee8b = t445;
    *(uint8_t*)0x7fff001fee8a = t446;
    *(uint8_t*)0x7fff001fee89 = t447;
    *(uint64_t*)0x7fff001fee88 = v5873;

    // 0x141f7b69c: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t448;
    *(uint8_t*)0x7fff001fef2e = t449;
    *(uint8_t*)0x7fff001fef2d = t450;
    *(uint8_t*)0x7fff001fef2c = t451;
    *(uint8_t*)0x7fff001fef2b = t452;
    *(uint8_t*)0x7fff001fef2a = t453;
    *(uint8_t*)0x7fff001fef29 = t454;
    *(uint64_t*)0x7fff001fef28 = v5915;

    // 0x141f7b6a8: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t455;
    *(uint8_t*)0x7fff001fef36 = t456;
    *(uint8_t*)0x7fff001fef35 = t457;
    *(uint8_t*)0x7fff001fef34 = t458;
    *(uint8_t*)0x7fff001fef33 = t459;
    *(uint8_t*)0x7fff001fef32 = t460;
    *(uint8_t*)0x7fff001fef31 = t461;
    *(uint64_t*)0x7fff001fef30 = v6372;

    // 0x141f7b6b0: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t462;
    *(uint8_t*)0x7fff001fef46 = t463;
    *(uint8_t*)0x7fff001fef45 = t464;
    *(uint8_t*)0x7fff001fef44 = t465;
    *(uint8_t*)0x7fff001fef43 = t466;
    *(uint8_t*)0x7fff001fef42 = t467;
    *(uint8_t*)0x7fff001fef41 = t468;
    *(uint64_t*)0x7fff001fef40 = v6019;

    // 0x141f7b6b8: mov qword ptr [r12 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t469;
    *(uint8_t*)0x7fff001fef9e = t470;
    *(uint8_t*)0x7fff001fef9d = t471;
    *(uint8_t*)0x7fff001fef9c = t472;
    *(uint8_t*)0x7fff001fef9b = t473;
    *(uint8_t*)0x7fff001fef9a = t474;
    *(uint8_t*)0x7fff001fef99 = t475;
    *(uint64_t*)0x7fff001fef98 = v6100;

    // 0x141f7b6ec: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t476;
    *(uint8_t*)0x7fff001fefb6 = t477;
    *(uint8_t*)0x7fff001fefb5 = t478;
    *(uint8_t*)0x7fff001fefb4 = t479;
    *(uint8_t*)0x7fff001fefb3 = t480;
    *(uint8_t*)0x7fff001fefb2 = t481;
    *(uint8_t*)0x7fff001fefb1 = t482;
    *(uint64_t*)0x7fff001fefb0 = v6460;

    // 0x141f7b71e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x57;
    *(uint8_t*)0x7fff001fefde = 0xcc;
    *(uint8_t*)0x7fff001fefdd = 0x50;
    *(uint8_t*)0x7fff001fefdc = 0x88;
    *(uint8_t*)0x7fff001fefdb = 0xef;
    *(uint8_t*)0x7fff001fefda = 0xc3;
    *(uint8_t*)0x7fff001fefd9 = 0xbe;
    *(uint64_t*)0x7fff001fefd8 = v6505;

    // 0x1403a36ad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1403a36b2;

    // 0x1403a36ba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1403a36be;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t483;
    *(uint8_t*)0x515a08d09627a36c = t483;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t484;
    *(uint8_t*)0x515a08d09627a36c = t484;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t485;
    *(uint8_t*)0x515a08d09627a36c = t485;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t486;
    *(uint8_t*)0x515a08d09627a36c = t486;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t487;
    *(uint8_t*)0x515a08d09627a36c = t487;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t488;
    *(uint8_t*)0x515a08d09627a36c = t488;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t489;
    *(uint8_t*)0x515a08d09627a36c = t489;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t490;
    *(uint8_t*)0x515a08d09627a36c = t490;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t491;
    *(uint8_t*)0x515a08d09627a36c = t491;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t492;
    *(uint8_t*)0x515a08d09627a36c = t492;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t493;
    *(uint8_t*)0x515a08d09627a36c = t493;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t494;
    *(uint8_t*)0x515a08d09627a36c = t494;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t495;
    *(uint8_t*)0x515a08d09627a36c = t495;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t496;
    *(uint8_t*)0x515a08d09627a36c = t496;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t497;
    *(uint8_t*)0x515a08d09627a36c = t497;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t498;
    *(uint8_t*)0x515a08d09627a36c = t498;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t499;
    *(uint8_t*)0x515a08d09627a36c = t499;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t500;
    *(uint8_t*)0x515a08d09627a36c = t500;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t501;
    *(uint8_t*)0x515a08d09627a36c = t501;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t502;
    *(uint8_t*)0x515a08d09627a36c = t502;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t503;
    *(uint8_t*)0x515a08d09627a36c = t503;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t504;
    *(uint8_t*)0x515a08d09627a36c = t504;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t505;
    *(uint8_t*)0x515a08d09627a36c = t505;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t506;
    *(uint8_t*)0x515a08d09627a36c = t506;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t507;
    *(uint8_t*)0x515a08d09627a36c = t507;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t508;
    *(uint8_t*)0x515a08d09627a36c = t508;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t509;
    *(uint8_t*)0x515a08d09627a36c = t509;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t510;
    *(uint8_t*)0x515a08d09627a36c = t510;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t511;
    *(uint8_t*)0x515a08d09627a36c = t511;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t512;
    *(uint8_t*)0x515a08d09627a36c = t512;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t513;
    *(uint8_t*)0x515a08d09627a36c = t513;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t514;
    *(uint8_t*)0x515a08d09627a36c = t514;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t515;
    *(uint8_t*)0x515a08d09627a36c = t515;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t516;
    *(uint8_t*)0x515a08d09627a36c = t516;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t517;
    *(uint8_t*)0x515a08d09627a36c = t517;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t518;
    *(uint8_t*)0x515a08d09627a36c = t518;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t519;
    *(uint8_t*)0x515a08d09627a36c = t519;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t520;
    *(uint8_t*)0x515a08d09627a36c = t520;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t521;
    *(uint8_t*)0x515a08d09627a36c = t521;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t522;
    *(uint8_t*)0x515a08d09627a36c = t522;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t523;
    *(uint8_t*)0x515a08d09627a36c = t523;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t524;
    *(uint8_t*)0x515a08d09627a36c = t524;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t525;
    *(uint8_t*)0x515a08d09627a36c = t525;
```
