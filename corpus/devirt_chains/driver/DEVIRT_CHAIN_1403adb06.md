# Devirtualized pseudocode — chain driver_1403adb06

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403adb06` |
| seed | `0x5df862671fcd150c` |
| insns_emulated | `3260` |
| expected_insns | `748` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cee16` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 742 |
| raw mem_writes | 5914 |
| stmts after lifting | 1904 |
| constant-only writes before fold | 1040 |
| constant-only writes after fold  | 1040 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 518 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.85 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cee18
```

## CSE common sub-expressions

```
    t1 = (v4404 ^ v4402)
    t2 = (v4406 * v4402)
    t3 = (v4417 >> 0x3c)
    t4 = (v4426 >> 0x20)
    t5 = (v4428 >> (zext<64>(extract<7:0>(v4419)) & 0x3f))
    t6 = (v4435 ^ v4413)
    t7 = (v4451 ^ v4449)
    t8 = (v4453 * v4449)
    t9 = (v4464 >> 0x3c)
   t10 = (v4473 >> 0x20)
   t11 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t12 = (v4442 * v4402)
   t13 = (v4482 ^ v4460)
   t14 = (v4493 * v4449)
   t15 = (v4489 ^ v4500)
   t16 = (v4513 ^ v4511)
   t17 = (v4515 * v4511)
   t18 = (v4526 >> 0x3c)
   t19 = (v4535 >> 0x20)
   t20 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t21 = (v4551 ^ v4504)
   t22 = (v4544 ^ v4522)
   t23 = (v4560 * v4511)
   t24 = (v4567 ^ v4500)
   t25 = (v4578 ^ v4571)
   t26 = (v4580 | v4553)
   t27 = (v4596 ^ v4594)
   t28 = (v4609 * v4594)
   t29 = (v4620 >> 0x3c)
   t30 = (v4629 >> 0x20)
   t31 = (v4631 >> (zext<64>(extract<7:0>(v4622)) & 0x3f))
   t32 = (v4638 ^ v4616)
   t33 = (v4645 * v4594)
   t34 = (v4652 ^ v4500)
   t35 = (v4663 ^ v4656)
   t36 = (v4665 | v4587)
   t37 = concat(0x0, ((v4749 == 1) ? 0x1 : 0x0))
   t38 = (v4755 ^ v4753)
   t39 = (v4757 * v4753)
   t40 = (v4768 >> 0x3c)
   t41 = (v4777 >> 0x20)
   t42 = (v4779 >> (zext<64>(extract<7:0>(v4770)) & 0x3f))
   t43 = zext<?>(v4793)
   t44 = (v4786 ^ v4764)
   t45 = (v4814 * v4753)
   t46 = (v4821 ^ v4500)
   t47 = (v4859 - v4851)
   t48 = (v4861 - v4735)
   t49 = (v4894 ^ v4892)
   t50 = (v4896 * v4892)
   t51 = (v4907 >> 0x3c)
   t52 = (v4916 >> 0x20)
   t53 = (v4918 >> (zext<64>(extract<7:0>(v4909)) & 0x3f))
   t54 = (v4932 + v4880)
   t55 = (v4934 * v4801)
   t56 = (v4735 + v4942)
   t57 = (v4946 + v4705)
   t58 = (v4967 - v4959)
   t59 = (v4925 ^ v4903)
   t60 = (v4977 * v4892)
   t61 = (v4990 ^ v4988)
   t62 = (v4992 * v4988)
   t63 = (v5003 >> 0x3c)
   t64 = (v5012 >> 0x20)
   t65 = (v5014 >> (zext<64>(extract<7:0>(v5005)) & 0x3f))
   t66 = (v5021 ^ v4999)
   t67 = (v5028 * v4988)
   t68 = (v4984 ^ v5035)
   t69 = (v5048 ^ v5046)
   t70 = (v5052 * v5046)
   t71 = (v5063 >> 0x3c)
   t72 = (v5072 >> 0x20)
   t73 = (v5074 >> (zext<64>(extract<7:0>(v5065)) & 0x3f))
   t74 = (v5088 ^ v5039)
   t75 = (v5081 ^ v5059)
   t76 = (v5097 * v5046)
   t77 = (v5104 ^ v5035)
   t78 = (v5115 ^ v5108)
   t79 = (v5117 | v5090)
   t80 = concat(0xb3bbd5, ((v5159 == 1) ? 0x1 : 0x0))
   t81 = (v5260 ^ v5258)
   t82 = (v5275 * v5258)
   t83 = (v5286 >> 0x3c)
   t84 = (v5295 >> 0x20)
   t85 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
   t86 = (v5304 ^ v5282)
   t87 = (v5335 * v5258)
   t88 = (v5342 ^ v5035)
   t89 = concat(0x0, ((v5368 == 1) ? 0x1 : 0x0))
   t90 = (v5385 ^ v5383)
   t91 = (v5387 * v5383)
   t92 = (v5398 >> 0x3c)
   t93 = (v5407 >> 0x20)
   t94 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
   t95 = (v5416 ^ v5394)
   t96 = (v5423 * v5383)
   t97 = (v5430 ^ v5035)
   t98 = (v5434 - v4687)
   t99 = (v5441 - v4735)
  t100 = (v5449 - v4942)
  t101 = (v5473 + v5465)
  t102 = (v5483 + v4946)
  t103 = (v5507 + v5499)
  t104 = (v5602 + v4832)
  t105 = (v5604 * v5612)
  t106 = (v5728 * v5612)
  t107 = (v5751 | v5690)
  t108 = (v5760 - v5546)
  t109 = (v5762 + v5770)
  t110 = (v5797 - v5546)
  t111 = (v5805 + v5770)
  t112 = (v5824 * v5753)
  t113 = (v5772 - v5832)
  t114 = (v5864 + v5832)
  t115 = (v5929 - v5927)
  t116 = (v5931 - v5555)
  t117 = (v5947 + v5939)
  t118 = (v5949 * v5998)
  t119 = (v5969 + v6005)
  t120 = (v6053 * v6049)
  t121 = (v6055 + v5856)
  t122 = (v6071 * v6051)
  t123 = (v6078 - v6067)
  t124 = (v6082 * v6042)
  t125 = (v6042 | v5639)
  t126 = (v6103 * v6094)
  t127 = (v6109 + v6105)
  t128 = (v6111 * v5965)
  t129 = (v6138 * v5998)
  t130 = (v6146 + v6136)
  t131 = (v6171 - v6169)
  t132 = (v6204 * v6051)
  t133 = (v6206 + v6067)
  t134 = (v6090 + v6210)
  t135 = (v6241 * v6094)
  t136 = (v6272 - v6274)
  t137 = (v6276 + v6284)
  t138 = (v6320 * v5753)
  t139 = (v6332 - v6328)
  t140 = (v6340 + v6328)
  t141 = (v6389 + v5614)
  t142 = (v6424 - v6422)
  t143 = (v6434 + v6426)
  t144 = (v6464 + v6422)
  t145 = (v6488 + v6480)
  t146 = (v6490 + v5523)
  t147 = (v6662 * v6660)
  t148 = (v6668 >> 0x20)
  t149 = (v6677 >> 0x3c)
  t150 = (v6670 >> (zext<64>(extract<7:0>(v6679)) & 0x3f))
  t151 = (v6686 ^ v6664)
  t152 = (v6693 * v6660)
  t153 = (v6700 ^ v6658)
  t154 = (v6711 * v6704)
  t155 = (v6717 ^ v6658)
  t156 = (v6719 ^ v6713)
  t157 = (v6733 * v6704)
  t158 = (v6739 ^ v6735)
  t159 = (v6748 * v6704)
  t160 = (v6754 - v6750)
  t161 = extract<63:56>(v2048)
  t162 = extract<55:48>(v2048)
  t163 = extract<47:40>(v2048)
  t164 = extract<39:32>(v2048)
  t165 = extract<31:24>(v2048)
  t166 = extract<23:16>(v2048)
  t167 = extract<15:8>(v2048)
  t168 = extract<63:56>(v2050)
  t169 = extract<55:48>(v2050)
  t170 = extract<47:40>(v2050)
  t171 = extract<39:32>(v2050)
  t172 = extract<31:24>(v2050)
  t173 = extract<23:16>(v2050)
  t174 = extract<15:8>(v2050)
  t175 = extract<63:56>(v2054)
  t176 = extract<55:48>(v2054)
  t177 = extract<47:40>(v2054)
  t178 = extract<39:32>(v2054)
  t179 = extract<31:24>(v2054)
  t180 = extract<23:16>(v2054)
  t181 = extract<15:8>(v2054)
  t182 = extract<63:56>(v2058)
  t183 = extract<55:48>(v2058)
  t184 = extract<47:40>(v2058)
  t185 = extract<39:32>(v2058)
  t186 = extract<31:24>(v2058)
  t187 = extract<23:16>(v2058)
  t188 = extract<15:8>(v2058)
  t189 = extract<63:56>(v2056)
  t190 = extract<55:48>(v2056)
  t191 = extract<47:40>(v2056)
  t192 = extract<39:32>(v2056)
  t193 = extract<31:24>(v2056)
  t194 = extract<23:16>(v2056)
  t195 = extract<15:8>(v2056)
  t196 = extract<63:56>(v2051)
  t197 = extract<55:48>(v2051)
  t198 = extract<47:40>(v2051)
  t199 = extract<39:32>(v2051)
  t200 = extract<31:24>(v2051)
  t201 = extract<23:16>(v2051)
  t202 = extract<15:8>(v2051)
  t203 = extract<63:56>(v2053)
  t204 = extract<55:48>(v2053)
  t205 = extract<47:40>(v2053)
  t206 = extract<39:32>(v2053)
  t207 = extract<31:24>(v2053)
  t208 = extract<23:16>(v2053)
  t209 = extract<15:8>(v2053)
  t210 = extract<63:56>(v2055)
  t211 = extract<55:48>(v2055)
  t212 = extract<47:40>(v2055)
  t213 = extract<39:32>(v2055)
  t214 = extract<31:24>(v2055)
  t215 = extract<23:16>(v2055)
  t216 = extract<15:8>(v2055)
  t217 = extract<63:56>(v2057)
  t218 = extract<55:48>(v2057)
  t219 = extract<47:40>(v2057)
  t220 = extract<39:32>(v2057)
  t221 = extract<31:24>(v2057)
  t222 = extract<23:16>(v2057)
  t223 = extract<15:8>(v2057)
  t224 = extract<63:56>(v2403)
  t225 = extract<55:48>(v2403)
  t226 = extract<47:40>(v2403)
  t227 = extract<39:32>(v2403)
  t228 = extract<31:24>(v2403)
  t229 = extract<23:16>(v2403)
  t230 = extract<15:8>(v2403)
  t231 = extract<63:56>(v2059)
  t232 = extract<55:48>(v2059)
  t233 = extract<47:40>(v2059)
  t234 = extract<39:32>(v2059)
  t235 = extract<31:24>(v2059)
  t236 = extract<23:16>(v2059)
  t237 = extract<15:8>(v2059)
  t238 = extract<63:56>(v2049)
  t239 = extract<55:48>(v2049)
  t240 = extract<47:40>(v2049)
  t241 = extract<39:32>(v2049)
  t242 = extract<31:24>(v2049)
  t243 = extract<23:16>(v2049)
  t244 = extract<15:8>(v2049)
  t245 = extract<63:56>(v4400)
  t246 = extract<55:48>(v4400)
  t247 = extract<47:40>(v4400)
  t248 = extract<39:32>(v4400)
  t249 = extract<31:24>(v4400)
  t250 = extract<23:16>(v4400)
  t251 = extract<15:8>(v4400)
  t252 = (extract<31:0>(v4751) & 0x1)
  t253 = extract<63:56>(v4794)
  t254 = extract<55:48>(v4794)
  t255 = extract<47:40>(v4794)
  t256 = extract<39:32>(v4794)
  t257 = extract<31:24>(v4793)
  t258 = extract<23:16>(v4793)
  t259 = extract<15:8>(v4793)
  t260 = extract<63:56>(v4832)
  t261 = extract<55:48>(v4832)
  t262 = extract<47:40>(v4832)
  t263 = extract<39:32>(v4832)
  t264 = extract<31:24>(v4832)
  t265 = extract<23:16>(v4832)
  t266 = extract<15:8>(v4832)
  t267 = extract<63:56>(v4946)
  t268 = extract<55:48>(v4946)
  t269 = extract<47:40>(v4946)
  t270 = extract<39:32>(v4946)
  t271 = extract<31:24>(v4946)
  t272 = extract<23:16>(v4946)
  t273 = extract<15:8>(v4946)
  t274 = extract<63:56>(v5161)
  t275 = extract<55:48>(v5161)
  t276 = extract<47:40>(v5161)
  t277 = extract<39:32>(v5161)
  t278 = extract<31:24>(v5161)
  t279 = extract<23:16>(v5161)
  t280 = extract<15:8>(v5161)
  t281 = extract<63:56>(v5174)
  t282 = extract<55:48>(v5174)
  t283 = extract<47:40>(v5174)
  t284 = extract<39:32>(v5174)
  t285 = extract<31:24>(v5174)
  t286 = extract<23:16>(v5174)
  t287 = extract<15:8>(v5174)
  t288 = extract<63:56>(v5187)
  t289 = extract<55:48>(v5187)
  t290 = extract<47:40>(v5187)
  t291 = extract<39:32>(v5187)
  t292 = extract<31:24>(v5187)
  t293 = extract<23:16>(v5187)
  t294 = extract<15:8>(v5187)
  t295 = extract<63:56>(v5200)
  t296 = extract<55:48>(v5200)
  t297 = extract<47:40>(v5200)
  t298 = extract<39:32>(v5200)
  t299 = extract<31:24>(v5200)
  t300 = extract<23:16>(v5200)
  t301 = extract<15:8>(v5200)
  t302 = extract<63:56>(v5213)
  t303 = extract<55:48>(v5213)
  t304 = extract<47:40>(v5213)
  t305 = extract<39:32>(v5213)
  t306 = extract<31:24>(v5213)
  t307 = extract<23:16>(v5213)
  t308 = extract<15:8>(v5213)
  t309 = extract<63:56>(v5050)
  t310 = extract<55:48>(v5050)
  t311 = extract<47:40>(v5050)
  t312 = extract<39:32>(v5050)
  t313 = extract<31:24>(v5050)
  t314 = extract<23:16>(v5050)
  t315 = extract<15:8>(v5050)
  t316 = (v5346 - v5353)
  t317 = extract<63:56>(v5523)
  t318 = extract<55:48>(v5523)
  t319 = extract<47:40>(v5523)
  t320 = extract<39:32>(v5523)
  t321 = extract<31:24>(v5523)
  t322 = extract<23:16>(v5523)
  t323 = extract<15:8>(v5523)
  t324 = extract<63:56>(v5614)
  t325 = extract<55:48>(v5614)
  t326 = extract<47:40>(v5614)
  t327 = extract<39:32>(v5614)
  t328 = extract<31:24>(v5614)
  t329 = extract<23:16>(v5614)
  t330 = extract<15:8>(v5614)
  t331 = extract<63:56>(v5736)
  t332 = extract<55:48>(v5736)
  t333 = extract<47:40>(v5736)
  t334 = extract<39:32>(v5736)
  t335 = extract<31:24>(v5736)
  t336 = extract<23:16>(v5736)
  t337 = extract<15:8>(v5736)
  t338 = extract<63:56>(v5531)
  t339 = extract<55:48>(v5531)
  t340 = extract<47:40>(v5531)
  t341 = extract<39:32>(v5531)
  t342 = extract<31:24>(v5531)
  t343 = extract<23:16>(v5531)
  t344 = extract<15:8>(v5531)
  t345 = extract<63:56>(v5895)
  t346 = extract<55:48>(v5895)
  t347 = extract<47:40>(v5895)
  t348 = extract<39:32>(v5895)
  t349 = extract<31:24>(v5895)
  t350 = extract<23:16>(v5895)
  t351 = extract<15:8>(v5895)
  t352 = extract<63:56>(v6009)
  t353 = extract<55:48>(v6009)
  t354 = extract<47:40>(v6009)
  t355 = extract<39:32>(v6009)
  t356 = extract<31:24>(v6009)
  t357 = extract<23:16>(v6009)
  t358 = extract<15:8>(v6009)
  t359 = extract<63:56>(v6119)
  t360 = extract<55:48>(v6119)
  t361 = extract<47:40>(v6119)
  t362 = extract<39:32>(v6119)
  t363 = extract<31:24>(v6119)
  t364 = extract<23:16>(v6119)
  t365 = extract<15:8>(v6119)
  t366 = extract<63:56>(v6150)
  t367 = extract<55:48>(v6150)
  t368 = extract<47:40>(v6150)
  t369 = extract<39:32>(v6150)
  t370 = extract<31:24>(v6150)
  t371 = extract<23:16>(v6150)
  t372 = extract<15:8>(v6150)
  t373 = extract<63:56>(v6185)
  t374 = extract<55:48>(v6185)
  t375 = extract<47:40>(v6185)
  t376 = extract<39:32>(v6185)
  t377 = extract<31:24>(v6185)
  t378 = extract<23:16>(v6185)
  t379 = extract<15:8>(v6185)
  t380 = extract<63:56>(v6218)
  t381 = extract<55:48>(v6218)
  t382 = extract<47:40>(v6218)
  t383 = extract<39:32>(v6218)
  t384 = extract<31:24>(v6218)
  t385 = extract<23:16>(v6218)
  t386 = extract<15:8>(v6218)
  t387 = extract<63:56>(v6253)
  t388 = extract<55:48>(v6253)
  t389 = extract<47:40>(v6253)
  t390 = extract<39:32>(v6253)
  t391 = extract<31:24>(v6253)
  t392 = extract<23:16>(v6253)
  t393 = extract<15:8>(v6253)
  t394 = extract<63:56>(v6368)
  t395 = extract<55:48>(v6368)
  t396 = extract<47:40>(v6368)
  t397 = extract<39:32>(v6368)
  t398 = extract<31:24>(v6368)
  t399 = extract<23:16>(v6368)
  t400 = extract<15:8>(v6368)
  t401 = extract<63:56>(v6397)
  t402 = extract<55:48>(v6397)
  t403 = extract<47:40>(v6397)
  t404 = extract<39:32>(v6397)
  t405 = extract<31:24>(v6397)
  t406 = extract<23:16>(v6397)
  t407 = extract<15:8>(v6397)
  t408 = extract<63:56>(v6554)
  t409 = extract<55:48>(v6554)
  t410 = extract<47:40>(v6554)
  t411 = extract<39:32>(v6554)
  t412 = extract<31:24>(v6554)
  t413 = extract<23:16>(v6554)
  t414 = extract<15:8>(v6554)
  t415 = extract<63:56>(v6586)
  t416 = extract<55:48>(v6586)
  t417 = extract<47:40>(v6586)
  t418 = extract<39:32>(v6586)
  t419 = extract<31:24>(v6586)
  t420 = extract<23:16>(v6586)
  t421 = extract<15:8>(v6586)
  t422 = extract<63:56>(v6584)
  t423 = extract<55:48>(v6584)
  t424 = extract<47:40>(v6584)
  t425 = extract<39:32>(v6584)
  t426 = extract<31:24>(v6584)
  t427 = extract<23:16>(v6584)
  t428 = extract<15:8>(v6584)
  t429 = extract<7:0>(v6750)
  t430 = (0x2 * extract<7:0>(v6750))
  t431 = (0x3 * extract<7:0>(v6750))
  t432 = (0x4 * extract<7:0>(v6750))
  t433 = (0x5 * extract<7:0>(v6750))
  t434 = (0x6 * extract<7:0>(v6750))
  t435 = (0x7 * extract<7:0>(v6750))
  t436 = (0x8 * extract<7:0>(v6750))
  t437 = (0x9 * extract<7:0>(v6750))
  t438 = (0xa * extract<7:0>(v6750))
  t439 = (0xb * extract<7:0>(v6750))
  t440 = (0xc * extract<7:0>(v6750))
  t441 = (0xd * extract<7:0>(v6750))
  t442 = (0xe * extract<7:0>(v6750))
  t443 = (0xf * extract<7:0>(v6750))
  t444 = (0x10 * extract<7:0>(v6750))
  t445 = (0x11 * extract<7:0>(v6750))
  t446 = (0x12 * extract<7:0>(v6750))
  t447 = (0x13 * extract<7:0>(v6750))
  t448 = (0x14 * extract<7:0>(v6750))
  t449 = (0x15 * extract<7:0>(v6750))
  t450 = (0x16 * extract<7:0>(v6750))
  t451 = (0x17 * extract<7:0>(v6750))
  t452 = (0x18 * extract<7:0>(v6750))
  t453 = (0x19 * extract<7:0>(v6750))
  t454 = (0x1a * extract<7:0>(v6750))
  t455 = (0x1b * extract<7:0>(v6750))
  t456 = (0x1c * extract<7:0>(v6750))
  t457 = (0x1d * extract<7:0>(v6750))
  t458 = (0x1e * extract<7:0>(v6750))
  t459 = (0x1f * extract<7:0>(v6750))
  t460 = (0x20 * extract<7:0>(v6750))
  t461 = (0x21 * extract<7:0>(v6750))
  t462 = (0x22 * extract<7:0>(v6750))
  t463 = (0x23 * extract<7:0>(v6750))
  t464 = (0x24 * extract<7:0>(v6750))
  t465 = (0x25 * extract<7:0>(v6750))
  t466 = (0x26 * extract<7:0>(v6750))
  t467 = (0x27 * extract<7:0>(v6750))
  t468 = (0x28 * extract<7:0>(v6750))
  t469 = (0x29 * extract<7:0>(v6750))
  t470 = (0x2a * extract<7:0>(v6750))
  t471 = (0x2b * extract<7:0>(v6750))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008d692: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141625cae: mov rbp, rsp
    rbp = v2783;

    // 0x141625cb8: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141625cc0: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141625cc8: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x141625d0c: mov rcx, rdx
    rcx = v2869;

    // 0x141625d22: imul rsi, rax
    rsi = v2891;

    // 0x141625d45: mov r9, r14
    r9 = v2807;

    // 0x141625d48: xor r9, rdi
    r9 = v2952;

    // 0x141625d4f: mov rcx, r9
    rcx = v2963;

    // 0x141625d56: mov r8, r9
    r8 = v2963;

    // 0x141625d6a: mov r11, r14
    r11 = v2807;

    // 0x141625d6d: xor r11, r10
    r11 = v2992;

    // 0x141625d74: mov rcx, r11
    rcx = v3003;

    // 0x141625d7b: mov rsi, r11
    rsi = v3003;

    // 0x141625dad: mov r9, r14
    r9 = v2807;

    // 0x141625db0: xor r9, r8
    r9 = v3071;

    // 0x141625db7: mov rcx, r9
    rcx = v3082;

    // 0x141625dbe: mov r10, r9
    r10 = v3082;

    // 0x141625de9: mov r10, r14
    r10 = v2807;

    // 0x141625dec: xor r10, r9
    r10 = v3138;

    // 0x141625df3: mov rcx, r10
    rcx = v3149;

    // 0x141625dfa: mov r11, r10
    r11 = v3149;

    // 0x141625e2d: mov r9, r14
    r9 = v2807;

    // 0x141625e30: xor r9, r8
    r9 = v3221;

    // 0x141625e37: mov rcx, r9
    rcx = v3232;

    // 0x141625e3e: mov r10, r9
    r10 = v3232;

    // 0x141625e6d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141625e71: add rcx, r11
    rcx = v3309;

    // 0x141625e78: mov rcx, r15
    rcx = v2805;

    // 0x141625e9b: imul rdi, rax
    rdi = v3359;

    // 0x141625eb1: mov rsi, rax
    rsi = v3388;

    // 0x141625edc: imul rax, rsi
    rax = v3441;

    // 0x141625f03: mov r12, r14
    r12 = v2807;

    // 0x141625f09: mov r15, r14
    r15 = v2807;

    // 0x141625f0c: mov r10, r14
    r10 = v2807;

    // 0x141625f1d: mov r9, rbx
    r9 = v3531;

    // 0x141625f2b: add r9, rdi
    r9 = v3544;

    // 0x141625f35: mov r14, r8
    r14 = v3556;

    // 0x141625f3c: add r14, r9
    r14 = v3548;

    // 0x141625f4c: add r13, r13
    r13 = v3579;

    // 0x141625f59: add rcx, r14
    rcx = v3594;

    // 0x141625f5c: mov rdx, rcx
    rdx = v3596;

    // 0x141625f5f: sub rcx, r13
    rcx = v3596;

    // 0x141625f69: mov r13, r10
    r13 = v3515;

    // 0x141625fac: mov r15, r9
    r15 = v3548;

    // 0x141625fcf: mov r13, r9
    r13 = v3736;

    // 0x141626027: mov r14, qword ptr [rbp - 8]
    r14 = v2809;

    // 0x14162602e: mov r15, qword ptr [rbp - 0x60]
    r15 = v2673;

    // 0x141626032: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x141626057: mov r9, r10
    r9 = v3515;

    // 0x14162605a: xor r9, r8
    r9 = v3945;

    // 0x141626061: mov rcx, r9
    rcx = v3956;

    // 0x141626068: mov rdi, r9
    rdi = v3956;

    // 0x141626090: mov r9, r10
    r9 = v3515;

    // 0x141626093: xor r9, r8
    r9 = v4006;

    // 0x14162609a: mov rcx, r9
    rcx = v4017;

    // 0x1416260a1: mov rdx, r9
    rdx = v4017;

    // 0x1416260bf: mov r9, r10
    r9 = v3515;

    // 0x1416260c2: xor r9, r8
    r9 = v4064;

    // 0x1416260c9: mov rcx, r9
    rcx = v4075;

    // 0x1416260d0: mov rbx, r9
    rbx = v4075;

    // 0x1416260fe: imul rax, qword ptr [rbp - 0x10]
    rax = v3987;

    // 0x14162610d: mov r13, r14
    r13 = v3894;

    // 0x141626110: mov rax, qword ptr [rbp - 0x30]
    rax = v2867;

    // 0x141626128: sub rdx, r11
    rdx = v4187;

    // 0x14162612b: imul rdx, r9
    rdx = v4189;

    // 0x14162613f: mov r9, r10
    r9 = v3515;

    // 0x141626149: xor r9, r8
    r9 = v4210;

    // 0x141626150: mov rcx, r9
    rcx = v4232;

    // 0x141626157: mov r14, r9
    r14 = v4232;

    // 0x14162615e: shr r14, cl
    r14 = v4247;

    // 0x141626187: mov rsi, rcx
    rsi = v4302;

    // 0x14162619b: mov r8, r10
    r8 = v3515;

    // 0x14162619e: xor r8, rax
    r8 = v4322;

    // 0x1416261a5: mov rcx, r8
    rcx = v4333;

    // 0x1416261ac: mov r9, r8
    r9 = v4333;

    // 0x1416261b3: shr r9, cl
    r9 = v4348;

    // 0x1416261c0: lea r14, [r11 + rdx]
    r14 = v4197;

    // 0x1416261d4: mov rax, qword ptr [r15 + 0x50]
    rax = v2054;

    // 0x1416261e2: mov rdi, rax
    rdi = v4400;

    // 0x1416261e5: xor rdi, r9
    rdi = t1;

    // 0x1416261e8: imul rdi, r9
    rdi = t2;

    // 0x1416261ec: mov rcx, rdi
    rcx = v4413;

    // 0x1416261ef: shr rcx, 0x3c
    rcx = t3;

    // 0x1416261f3: mov r8, rdi
    r8 = v4413;

    // 0x1416261f6: shr r8, 0x20
    r8 = t4;

    // 0x1416261fa: shr r8, cl
    r8 = t5;

    // 0x1416261fd: xor r8, rdi
    r8 = t6;

    // 0x14162620a: mov r12, rax
    r12 = v4400;

    // 0x14162620d: xor r12, rbx
    r12 = t7;

    // 0x141626210: imul r12, rbx
    r12 = t8;

    // 0x141626214: mov rcx, r12
    rcx = v4460;

    // 0x141626217: shr rcx, 0x3c
    rcx = t9;

    // 0x14162621b: mov rdi, r12
    rdi = v4460;

    // 0x14162621e: shr rdi, 0x20
    rdi = t10;

    // 0x141626222: shr rdi, cl
    rdi = t11;

    // 0x141626225: imul r8, r9
    r8 = t12;

    // 0x141626229: xor rdi, r12
    rdi = t13;

    // 0x14162622c: imul rdi, rbx
    rdi = t14;

    // 0x141626230: xor r8, rdi
    r8 = t15;

    // 0x14162623d: mov rbx, rax
    rbx = v4400;

    // 0x141626240: xor rbx, r9
    rbx = t16;

    // 0x141626243: imul rbx, r9
    rbx = t17;

    // 0x141626247: mov rcx, rbx
    rcx = v4522;

    // 0x14162624a: shr rcx, 0x3c
    rcx = t18;

    // 0x14162624e: mov r12, rbx
    r12 = v4522;

    // 0x141626251: shr r12, 0x20
    r12 = t19;

    // 0x141626255: shr r12, cl
    r12 = t20;

    // 0x141626262: xor rcx, r8
    rcx = t21;

    // 0x141626265: xor r12, rbx
    r12 = t22;

    // 0x141626268: imul r12, r9
    r12 = t23;

    // 0x14162626c: xor r12, rdi
    r12 = t24;

    // 0x141626279: xor r9, r12
    r9 = t25;

    // 0x14162627c: or r9, rcx
    r9 = t26;

    // 0x141626289: mov rbx, rax
    rbx = v4400;

    // 0x141626290: xor rbx, r8
    rbx = t27;

    // 0x141626293: imul rbx, r8
    rbx = t28;

    // 0x141626297: mov rcx, rbx
    rcx = v4616;

    // 0x14162629a: shr rcx, 0x3c
    rcx = t29;

    // 0x14162629e: mov r12, rbx
    r12 = v4616;

    // 0x1416262a1: shr r12, 0x20
    r12 = t30;

    // 0x1416262a5: shr r12, cl
    r12 = t31;

    // 0x1416262a8: xor r12, rbx
    r12 = t32;

    // 0x1416262ab: imul r12, r8
    r12 = t33;

    // 0x1416262af: xor r12, rdi
    r12 = t34;

    // 0x1416262bc: xor rcx, r12
    rcx = t35;

    // 0x1416262c3: mov r8, qword ptr [rbp - 0x10]
    r8 = v3388;

    // 0x1416262cd: add r14, r10
    r14 = v4380;

    // 0x1416262dd: mov r13, r14
    r13 = v4687;

    // 0x1416262ee: imul r12, rsi
    r12 = v4697;

    // 0x1416262f2: mov r14, r12
    r14 = v4731;

    // 0x1416262f7: or rcx, r9
    rcx = t36;

    // 0x1416262fa: sete sil
    rsi = t37;

    // 0x141626308: mov r12, rax
    r12 = v4400;

    // 0x14162630b: xor r12, rbx
    r12 = t38;

    // 0x14162630e: imul r12, rbx
    r12 = t39;

    // 0x141626312: mov rcx, r12
    rcx = v4764;

    // 0x141626315: shr rcx, 0x3c
    rcx = t40;

    // 0x141626319: mov rax, r12
    rax = v4764;

    // 0x14162631c: shr rax, 0x20
    rax = t41;

    // 0x141626320: shr rax, cl
    rax = t42;

    // 0x141626323: and esi, r8d
    rsi = t43;

    // 0x141626326: mov r8, rsi
    r8 = v4794;

    // 0x141626330: xor rax, r12
    rax = t44;

    // 0x141626333: imul rax, rbx
    rax = t45;

    // 0x141626337: xor rax, rdi
    rax = t46;

    // 0x14162633a: sub rax, r11
    rax = v4825;

    // 0x141626341: add r10, rdx
    r10 = v4197;

    // 0x141626344: mov rsi, rax
    rsi = v4832;

    // 0x141626347: sub rsi, r10
    rsi = t47;

    // 0x14162634e: sub rsi, r14
    rsi = t48;

    // 0x141626351: mov rax, r15
    rax = v3903;

    // 0x141626354: mov rdx, qword ptr [r15 + 0x158]
    rdx = v2059;

    // 0x141626365: mov rbx, rdx
    rbx = v4890;

    // 0x141626368: xor rbx, r11
    rbx = t49;

    // 0x14162636b: imul rbx, r11
    rbx = t50;

    // 0x14162636f: mov rcx, rbx
    rcx = v4903;

    // 0x141626372: shr rcx, 0x3c
    rcx = t51;

    // 0x141626376: mov rdi, rbx
    rdi = v4903;

    // 0x141626379: shr rdi, 0x20
    rdi = t52;

    // 0x14162637d: shr rdi, cl
    rdi = t53;

    // 0x14162638a: add r9, rsi
    r9 = t54;

    // 0x14162638d: imul r9, r8
    r9 = t55;

    // 0x141626391: lea rcx, [r14 + r9]
    rcx = t56;

    // 0x141626399: add rcx, r13
    rcx = t57;

    // 0x1416263a6: sub r14, rcx
    r14 = t58;

    // 0x1416263a9: xor rdi, rbx
    rdi = t59;

    // 0x1416263ac: imul rdi, r11
    rdi = t60;

    // 0x1416263ba: mov rbx, rdx
    rbx = v4890;

    // 0x1416263bd: xor rbx, r11
    rbx = t61;

    // 0x1416263c0: imul rbx, r11
    rbx = t62;

    // 0x1416263c4: mov rcx, rbx
    rcx = v4999;

    // 0x1416263c7: shr rcx, 0x3c
    rcx = t63;

    // 0x1416263cb: mov r12, rbx
    r12 = v4999;

    // 0x1416263ce: shr r12, 0x20
    r12 = t64;

    // 0x1416263d2: shr r12, cl
    r12 = t65;

    // 0x1416263d5: xor r12, rbx
    r12 = t66;

    // 0x1416263d8: imul r12, r11
    r12 = t67;

    // 0x1416263dc: xor rdi, r12
    rdi = t68;

    // 0x1416263e9: mov rbx, rdx
    rbx = v4890;

    // 0x1416263ec: mov r15, rdx
    r15 = v4890;

    // 0x1416263ef: xor rbx, r11
    rbx = t69;

    // 0x1416263f2: imul rbx, r11
    rbx = t70;

    // 0x1416263f6: mov rcx, rbx
    rcx = v5059;

    // 0x1416263f9: shr rcx, 0x3c
    rcx = t71;

    // 0x1416263fd: mov r13, rbx
    r13 = v5059;

    // 0x141626400: shr r13, 0x20
    r13 = t72;

    // 0x141626404: shr r13, cl
    r13 = t73;

    // 0x141626411: xor rcx, rdi
    rcx = t74;

    // 0x141626414: xor r13, rbx
    r13 = t75;

    // 0x141626417: imul r13, r11
    r13 = t76;

    // 0x14162641b: xor r13, r12
    r13 = t77;

    // 0x141626428: xor rdi, r13
    rdi = t78;

    // 0x14162642b: mov r13, qword ptr [rbp - 8]
    r13 = v2809;

    // 0x141626432: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3478;

    // 0x141626447: or rdi, rcx
    rdi = t79;

    // 0x14162644a: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141626452: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14162645d: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14162646b: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141626479: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141626484: mov rcx, qword ptr [rax + 0x198]
    rcx = v2729;

    // 0x14162649c: mov rax, qword ptr [rbp - 0x50]
    rax = v2933;

    // 0x1416264a8: sete bl
    rbx = t80;

    // 0x1416264b5: mov rdx, r15
    rdx = v5050;

    // 0x1416264b8: mov rdi, r15
    rdi = v5050;

    // 0x1416264c2: xor rdx, r8
    rdx = t81;

    // 0x1416264c5: imul rdx, r8
    rdx = t82;

    // 0x1416264c9: mov rcx, rdx
    rcx = v5282;

    // 0x1416264cc: shr rcx, 0x3c
    rcx = t83;

    // 0x1416264d0: mov rax, rdx
    rax = v5282;

    // 0x1416264d3: shr rax, 0x20
    rax = t84;

    // 0x1416264d7: shr rax, cl
    rax = t85;

    // 0x1416264da: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3683;

    // 0x1416264de: mov r15, qword ptr [rbp - 0x40]
    r15 = v3710;

    // 0x1416264e2: mov r11, qword ptr [rbp - 0x20]
    r11 = v4144;

    // 0x1416264ed: xor rax, rdx
    rax = t86;

    // 0x1416264f0: imul rax, r8
    rax = t87;

    // 0x1416264f4: xor rax, r12
    rax = t88;

    // 0x141626506: sete dl
    rdx = t89;

    // 0x14162650e: mov rsi, rdx
    rsi = v5374;

    // 0x14162651b: mov rdx, rdi
    rdx = v5262;

    // 0x14162651e: xor rdx, rax
    rdx = t90;

    // 0x141626521: imul rdx, rax
    rdx = t91;

    // 0x141626525: mov rcx, rdx
    rcx = v5394;

    // 0x141626528: shr rcx, 0x3c
    rcx = t92;

    // 0x14162652c: mov rdi, rdx
    rdi = v5394;

    // 0x14162652f: shr rdi, 0x20
    rdi = t93;

    // 0x141626533: shr rdi, cl
    rdi = t94;

    // 0x141626536: xor rdi, rdx
    rdi = t95;

    // 0x141626539: imul rdi, rax
    rdi = t96;

    // 0x14162653d: xor rdi, r12
    rdi = t97;

    // 0x141626540: sub rdi, qword ptr [rbp - 0x70]
    rdi = t98;

    // 0x141626544: sub rdi, qword ptr [rbp - 0x78]
    rdi = t99;

    // 0x141626548: sub rdi, r9
    rdi = t100;

    // 0x14162654b: sub rdi, r14
    rdi = v5457;

    // 0x141626558: add rax, rdi
    rax = t101;

    // 0x14162655f: add r10, qword ptr [rbp - 0x18]
    r10 = t102;

    // 0x141626563: add r10, r14
    r10 = v5491;

    // 0x141626570: add rcx, r10
    rcx = t103;

    // 0x141626577: mov r10, rsi
    r10 = v5381;

    // 0x14162657a: add rcx, rax
    rcx = v5509;

    // 0x14162657d: mov r11, rcx
    r11 = v5523;

    // 0x1416265ba: or rdx, qword ptr [rbp - 0x58]
    rdx = v2837;

    // 0x1416265c8: add rax, qword ptr [rbp - 0x28]
    rax = t104;

    // 0x1416265cc: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4794;

    // 0x1416265d3: imul rax, rsi
    rax = t105;

    // 0x1416265eb: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4169;

    // 0x1416265f2: imul rax, rbx
    rax = v5631;

    // 0x141626603: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4302;

    // 0x141626612: sub rax, rcx
    rax = v5641;

    // 0x141626622: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4718;

    // 0x141626629: imul r9, rcx
    r9 = v5682;

    // 0x141626645: imul r9, rsi
    r9 = t106;

    // 0x14162664d: mov r9, rsi
    r9 = v5612;

    // 0x141626650: or r9, rcx
    r9 = t107;

    // 0x141626653: mov r13, qword ptr [rbp - 0x80]
    r13 = v5161;

    // 0x141626657: sub r13, r15
    r13 = t108;

    // 0x141626664: add r13, r14
    r13 = t109;

    // 0x141626667: mov rcx, rdx
    rcx = v5595;

    // 0x14162666a: or rcx, r8
    rcx = v5655;

    // 0x14162666d: mov rax, rcx
    rax = v5782;

    // 0x141626674: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4400;

    // 0x141626678: sub rdi, rax
    rdi = v5795;

    // 0x14162667b: sub rdi, r15
    rdi = t110;

    // 0x141626682: add rdi, r14
    rdi = t111;

    // 0x141626685: imul rdi, r9
    rdi = t112;

    // 0x141626689: sub r13, rdi
    r13 = t113;

    // 0x14162668c: sub r13, rax
    r13 = v5836;

    // 0x14162668f: mov rsi, r13
    rsi = v5844;

    // 0x14162669f: add rax, r14
    rax = v5856;

    // 0x1416266a2: add rax, rdi
    rax = t114;

    // 0x1416266a5: mov r15, r10
    r15 = v5521;

    // 0x1416266a8: mov r13, qword ptr [rbp - 0x88]
    r13 = v5137;

    // 0x1416266af: or r10, r13
    r10 = v5882;

    // 0x1416266b6: add rax, rsi
    rax = v5872;

    // 0x1416266b9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x1416266c4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2805;

    // 0x1416266cb: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5174;

    // 0x1416266d2: sub rdi, r11
    rdi = t115;

    // 0x1416266d5: sub rdi, r12
    rdi = t116;

    // 0x1416266e2: add rax, rdi
    rax = t117;

    // 0x1416266e8: mov rdi, r11
    rdi = v5927;

    // 0x1416266f8: or rdx, r13
    rdx = v5882;

    // 0x1416266fb: or rdx, r8
    rdx = v5655;

    // 0x1416266fe: or rdx, r9
    rdx = v5753;

    // 0x141626701: or rdx, r15
    rdx = v5991;

    // 0x141626704: imul rax, rdx
    rax = t118;

    // 0x141626708: add r11, rax
    r11 = t119;

    // 0x14162670f: or r13, r8
    r13 = v5655;

    // 0x141626712: or r13, r9
    r13 = v5753;

    // 0x141626715: or r13, r15
    r13 = v6035;

    // 0x141626722: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5200;

    // 0x141626729: mov rax, r8
    rax = v6051;

    // 0x14162672c: imul rax, r11
    rax = t120;

    // 0x141626730: add rax, r14
    rax = t121;

    // 0x141626733: imul rax, rbx
    rax = v6059;

    // 0x14162673a: imul r11, r8
    r11 = t122;

    // 0x14162673e: sub r11, rax
    r11 = t123;

    // 0x141626741: imul r11, r13
    r11 = t124;

    // 0x141626745: or r13, rbx
    r13 = t125;

    // 0x141626748: mov r15, rbx
    r15 = v5639;

    // 0x141626755: imul r12, r13
    r12 = t126;

    // 0x141626763: add rbx, r12
    rbx = t127;

    // 0x141626766: imul rbx, rdi
    rbx = t128;

    // 0x141626771: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3515;

    // 0x141626778: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3885;

    // 0x141626782: imul rbx, rdx
    rbx = t129;

    // 0x141626786: add rbx, r12
    rbx = t130;

    // 0x141626790: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5187;

    // 0x141626797: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5226;

    // 0x14162679e: sub rbx, rdx
    rbx = t131;

    // 0x1416267a5: add rbx, rdx
    rbx = v6169;

    // 0x1416267b9: imul rdx, r8
    rdx = t132;

    // 0x1416267bd: add rdx, rax
    rdx = t133;

    // 0x1416267c0: add r11, rdx
    r11 = t134;

    // 0x1416267ca: mov rax, qword ptr [rbp - 0xa0]
    rax = v5050;

    // 0x1416267d1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5243;

    // 0x1416267d5: sub rax, rdx
    rax = v6237;

    // 0x1416267d8: imul rax, r13
    rax = t135;

    // 0x1416267dc: add rax, rdx
    rax = v6249;

    // 0x1416267e6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5213;

    // 0x1416267ea: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5546;

    // 0x1416267ee: sub rdx, rdi
    rdx = t136;

    // 0x1416267fb: add rdx, rax
    rdx = t137;

    // 0x1416267fe: mov rax, qword ptr [rbp - 0x48]
    rax = v5564;

    // 0x141626809: sub rax, rcx
    rax = v6296;

    // 0x14162680c: mov rdi, rax
    rdi = v6308;

    // 0x14162681c: imul rax, r9
    rax = t138;

    // 0x141626820: sub rdx, rcx
    rdx = v6286;

    // 0x141626823: add rcx, r14
    rcx = v5856;

    // 0x141626826: sub rdx, rax
    rdx = t139;

    // 0x141626829: add rcx, rax
    rcx = t140;

    // 0x141626830: add rcx, rdx
    rcx = v6356;

    // 0x141626848: add rax, qword ptr [rbp - 8]
    rax = t141;

    // 0x14162685d: imul rax, r15
    rax = v6416;

    // 0x141626861: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5736;

    // 0x141626865: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5707;

    // 0x141626869: sub rdi, rdx
    rdi = t142;

    // 0x141626876: add rcx, rdi
    rcx = t143;

    // 0x141626884: add rax, qword ptr [rbp - 0x58]
    rax = v6448;

    // 0x14162688c: add rax, rdx
    rax = t144;

    // 0x14162688f: add rax, rcx
    rax = v6472;

    // 0x14162689c: add rcx, rax
    rcx = t145;

    // 0x14162689f: add rcx, qword ptr [rbp - 0x20]
    rcx = t146;

    // 0x1416268a3: mov r12, rsi
    r12 = v5903;

    // 0x1416268ad: pop rbp
    rbp = v2057;

    // 0x140463168: mov rsp, r12
    rsp = v6506;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5895;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6009;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6150;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6185;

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
    rbx = v6218;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6253;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6368;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v6590;

    // 0x1401b0888: mov rdi, rcx
    rdi = v6534;

    // 0x1401b0895: mov rdx, rcx
    rdx = v6534;

    // 0x1401b0898: imul rdx, rax
    rdx = t147;

    // 0x1401b089c: mov rbx, rdx
    rbx = v6664;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t148;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v6664;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t149;

    // 0x1401b08aa: shr rbx, cl
    rbx = t150;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t151;

    // 0x1401b08b0: imul rbx, rax
    rbx = t152;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t153;

    // 0x1401b08c1: imul rax, rbx
    rax = t154;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t155;

    // 0x1401b08d2: xor rcx, rax
    rcx = t156;

    // 0x1401b08df: imul rax, rbx
    rax = t157;

    // 0x1401b08ed: xor r8, rax
    r8 = t158;

    // 0x1401b08fa: imul rax, rbx
    rax = t159;

    // 0x1401b0905: sub r9, rax
    r9 = t160;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t161;
    *(uint8_t*)0x7fff001fee4e = t162;
    *(uint8_t*)0x7fff001fee4d = t163;
    *(uint8_t*)0x7fff001fee4c = t164;
    *(uint8_t*)0x7fff001fee4b = t165;
    *(uint8_t*)0x7fff001fee4a = t166;
    *(uint8_t*)0x7fff001fee49 = t167;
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
    *(uint8_t*)0x7fff001fee77 = t168;
    *(uint8_t*)0x7fff001fee76 = t169;
    *(uint8_t*)0x7fff001fee75 = t170;
    *(uint8_t*)0x7fff001fee74 = t171;
    *(uint8_t*)0x7fff001fee73 = t172;
    *(uint8_t*)0x7fff001fee72 = t173;
    *(uint8_t*)0x7fff001fee71 = t174;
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
    *(uint8_t*)0x7fff001fee97 = t175;
    *(uint8_t*)0x7fff001fee96 = t176;
    *(uint8_t*)0x7fff001fee95 = t177;
    *(uint8_t*)0x7fff001fee94 = t178;
    *(uint8_t*)0x7fff001fee93 = t179;
    *(uint8_t*)0x7fff001fee92 = t180;
    *(uint8_t*)0x7fff001fee91 = t181;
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
    *(uint8_t*)0x7fff001feecf = t182;
    *(uint8_t*)0x7fff001feece = t183;
    *(uint8_t*)0x7fff001feecd = t184;
    *(uint8_t*)0x7fff001feecc = t185;
    *(uint8_t*)0x7fff001feecb = t186;
    *(uint8_t*)0x7fff001feeca = t187;
    *(uint8_t*)0x7fff001feec9 = t188;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t189;
    *(uint8_t*)0x7fff001fee26 = t190;
    *(uint8_t*)0x7fff001fee25 = t191;
    *(uint8_t*)0x7fff001fee24 = t192;
    *(uint8_t*)0x7fff001fee23 = t193;
    *(uint8_t*)0x7fff001fee22 = t194;
    *(uint8_t*)0x7fff001fee21 = t195;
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
    *(uint8_t*)0x7fff001fef2f = t196;
    *(uint8_t*)0x7fff001fef2e = t197;
    *(uint8_t*)0x7fff001fef2d = t198;
    *(uint8_t*)0x7fff001fef2c = t199;
    *(uint8_t*)0x7fff001fef2b = t200;
    *(uint8_t*)0x7fff001fef2a = t201;
    *(uint8_t*)0x7fff001fef29 = t202;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t203;
    *(uint8_t*)0x7fff001fef3e = t204;
    *(uint8_t*)0x7fff001fef3d = t205;
    *(uint8_t*)0x7fff001fef3c = t206;
    *(uint8_t*)0x7fff001fef3b = t207;
    *(uint8_t*)0x7fff001fef3a = t208;
    *(uint8_t*)0x7fff001fef39 = t209;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t210;
    *(uint8_t*)0x7fff001fef46 = t211;
    *(uint8_t*)0x7fff001fef45 = t212;
    *(uint8_t*)0x7fff001fef44 = t213;
    *(uint8_t*)0x7fff001fef43 = t214;
    *(uint8_t*)0x7fff001fef42 = t215;
    *(uint8_t*)0x7fff001fef41 = t216;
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
    *(uint8_t*)0x7fff001fef67 = t217;
    *(uint8_t*)0x7fff001fef66 = t218;
    *(uint8_t*)0x7fff001fef65 = t219;
    *(uint8_t*)0x7fff001fef64 = t220;
    *(uint8_t*)0x7fff001fef63 = t221;
    *(uint8_t*)0x7fff001fef62 = t222;
    *(uint8_t*)0x7fff001fef61 = t223;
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
    *(uint8_t*)0x7fff001fef97 = t224;
    *(uint8_t*)0x7fff001fef96 = t225;
    *(uint8_t*)0x7fff001fef95 = t226;
    *(uint8_t*)0x7fff001fef94 = t227;
    *(uint8_t*)0x7fff001fef93 = t228;
    *(uint8_t*)0x7fff001fef92 = t229;
    *(uint8_t*)0x7fff001fef91 = t230;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t231;
    *(uint8_t*)0x7fff001fef9e = t232;
    *(uint8_t*)0x7fff001fef9d = t233;
    *(uint8_t*)0x7fff001fef9c = t234;
    *(uint8_t*)0x7fff001fef9b = t235;
    *(uint8_t*)0x7fff001fef9a = t236;
    *(uint8_t*)0x7fff001fef99 = t237;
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
    *(uint8_t*)0x7fff001fefb7 = t238;
    *(uint8_t*)0x7fff001fefb6 = t239;
    *(uint8_t*)0x7fff001fefb5 = t240;
    *(uint8_t*)0x7fff001fefb4 = t241;
    *(uint8_t*)0x7fff001fefb3 = t242;
    *(uint8_t*)0x7fff001fefb2 = t243;
    *(uint8_t*)0x7fff001fefb1 = t244;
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

    // 0x1403adb1d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008d6a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008d6b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14008d6c6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141625cad: push rbp
    *(uint8_t*)0x7fff001fee37 = t217;
    *(uint8_t*)0x7fff001fee36 = t218;
    *(uint8_t*)0x7fff001fee35 = t219;
    *(uint8_t*)0x7fff001fee34 = t220;
    *(uint8_t*)0x7fff001fee33 = t221;
    *(uint8_t*)0x7fff001fee32 = t222;
    *(uint8_t*)0x7fff001fee31 = t223;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141625ce9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7a2673ec418f0517;

    // 0x141625cef: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2837;

    // 0x141625cff: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7a2673ec418f0518;

    // 0x141625d26: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2867;

    // 0x141625d2d: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x141625d37: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2933;

    // 0x141625e5f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3017fabcc703f10;

    // 0x141625e74: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xa9;
    *(uint8_t*)0x7fff001fedce = 0x36;
    *(uint8_t*)0x7fff001fedcd = 0x29;
    *(uint8_t*)0x7fff001fedcc = 0x18;
    *(uint8_t*)0x7fff001fedcb = 0x33;
    *(uint8_t*)0x7fff001fedca = 0xd4;
    *(uint8_t*)0x7fff001fedc9 = 0x58;
    *(uint64_t*)0x7fff001fedc8 = v3311;

    // 0x141625eab: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2512fd32457d2366;

    // 0x141625eb4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3388;

    // 0x141625ec5: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2809;

    // 0x141625eef: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xefcaef43cc05d226;

    // 0x141625ef6: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3478;

    // 0x141625eff: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x141625f9d: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3683;

    // 0x141625fa8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3710;

    // 0x141625fd9: cmp rdi, r15
    *(bytes<0>*)<sym> = v3544;

    // 0x141625fe0: cmp r9, r15
    *(bytes<0>*)<sym> = v3736;

    // 0x141626000: cmp rdx, r14
    *(bytes<0>*)<sym> = v3752;

    // 0x141626009: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141626039: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3905;

    // 0x141626046: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x84;
    *(uint8_t*)0x7fff001fed56 = 0x3e;
    *(uint8_t*)0x7fff001fed55 = 0x5;
    *(uint8_t*)0x7fff001fed54 = 0x99;
    *(uint8_t*)0x7fff001fed53 = 0x25;
    *(uint8_t*)0x7fff001fed52 = 0xcd;
    *(uint8_t*)0x7fff001fed51 = 0x80;
    *(uint64_t*)0x7fff001fed50 = v3885;

    // 0x141626106: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4144;

    // 0x141626117: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4169;

    // 0x141626142: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3515;

    // 0x141626177: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcbb105064bad9c6e;

    // 0x14162618a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4302;

    // 0x14162628c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t245;
    *(uint8_t*)0x7fff001fee06 = t246;
    *(uint8_t*)0x7fff001fee05 = t247;
    *(uint8_t*)0x7fff001fee04 = t248;
    *(uint8_t*)0x7fff001fee03 = t249;
    *(uint8_t*)0x7fff001fee02 = t250;
    *(uint8_t*)0x7fff001fee01 = t251;
    *(uint64_t*)0x7fff001fee00 = v4400;

    // 0x1416262e0: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x21;
    *(uint8_t*)0x7fff001fedc6 = 0x3a;
    *(uint8_t*)0x7fff001fedc5 = 0x19;
    *(uint8_t*)0x7fff001fedc4 = 0xc9;
    *(uint8_t*)0x7fff001fedc3 = 0x4;
    *(uint8_t*)0x7fff001fedc2 = 0xa0;
    *(uint8_t*)0x7fff001fedc1 = 0x7;
    *(uint64_t*)0x7fff001fedc0 = v4687;

    // 0x1416262e7: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4718;

    // 0x141626323: and esi, r8d
    *(bytes<0>*)<sym> = t252;

    // 0x141626329: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t253;
    *(uint8_t*)0x7fff001fed9e = t254;
    *(uint8_t*)0x7fff001fed9d = t255;
    *(uint8_t*)0x7fff001fed9c = t256;
    *(uint8_t*)0x7fff001fed9b = t257;
    *(uint8_t*)0x7fff001fed9a = t258;
    *(uint8_t*)0x7fff001fed99 = t259;
    *(uint64_t*)0x7fff001fed98 = v4794;

    // 0x14162633d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t260;
    *(uint8_t*)0x7fff001fee0e = t261;
    *(uint8_t*)0x7fff001fee0d = t262;
    *(uint8_t*)0x7fff001fee0c = t263;
    *(uint8_t*)0x7fff001fee0b = t264;
    *(uint8_t*)0x7fff001fee0a = t265;
    *(uint8_t*)0x7fff001fee09 = t266;
    *(uint64_t*)0x7fff001fee08 = v4832;

    // 0x14162634a: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x32;
    *(uint8_t*)0x7fff001fedbe = 0xb9;
    *(uint8_t*)0x7fff001fedbd = 0x61;
    *(uint8_t*)0x7fff001fedbc = 0xe1;
    *(uint8_t*)0x7fff001fedbb = 0x86;
    *(uint8_t*)0x7fff001fedba = 0x1;
    *(uint8_t*)0x7fff001fedb9 = 0xe6;
    *(uint64_t*)0x7fff001fedb8 = v4735;

    // 0x141626395: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t267;
    *(uint8_t*)0x7fff001fee1e = t268;
    *(uint8_t*)0x7fff001fee1d = t269;
    *(uint8_t*)0x7fff001fee1c = t270;
    *(uint8_t*)0x7fff001fee1b = t271;
    *(uint8_t*)0x7fff001fee1a = t272;
    *(uint8_t*)0x7fff001fee19 = t273;
    *(uint64_t*)0x7fff001fee18 = v4946;

    // 0x14162643c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5137;

    // 0x14162644e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t274;
    *(uint8_t*)0x7fff001fedb6 = t275;
    *(uint8_t*)0x7fff001fedb5 = t276;
    *(uint8_t*)0x7fff001fedb4 = t277;
    *(uint8_t*)0x7fff001fedb3 = t278;
    *(uint8_t*)0x7fff001fedb2 = t279;
    *(uint8_t*)0x7fff001fedb1 = t280;
    *(uint64_t*)0x7fff001fedb0 = v5161;

    // 0x141626456: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t281;
    *(uint8_t*)0x7fff001feda6 = t282;
    *(uint8_t*)0x7fff001feda5 = t283;
    *(uint8_t*)0x7fff001feda4 = t284;
    *(uint8_t*)0x7fff001feda3 = t285;
    *(uint8_t*)0x7fff001feda2 = t286;
    *(uint8_t*)0x7fff001feda1 = t287;
    *(uint64_t*)0x7fff001feda0 = v5174;

    // 0x141626464: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t288;
    *(uint8_t*)0x7fff001fed7e = t289;
    *(uint8_t*)0x7fff001fed7d = t290;
    *(uint8_t*)0x7fff001fed7c = t291;
    *(uint8_t*)0x7fff001fed7b = t292;
    *(uint8_t*)0x7fff001fed7a = t293;
    *(uint8_t*)0x7fff001fed79 = t294;
    *(uint64_t*)0x7fff001fed78 = v5187;

    // 0x141626472: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t295;
    *(uint8_t*)0x7fff001fed8e = t296;
    *(uint8_t*)0x7fff001fed8d = t297;
    *(uint8_t*)0x7fff001fed8c = t298;
    *(uint8_t*)0x7fff001fed8b = t299;
    *(uint8_t*)0x7fff001fed8a = t300;
    *(uint8_t*)0x7fff001fed89 = t301;
    *(uint64_t*)0x7fff001fed88 = v5200;

    // 0x141626480: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
    *(uint64_t*)0x7fff001fee20 = v5213;

    // 0x14162648b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xbd;
    *(uint8_t*)0x7fff001fed86 = 0x4b;
    *(uint8_t*)0x7fff001fed85 = 0x9e;
    *(uint8_t*)0x7fff001fed84 = 0x72;
    *(uint8_t*)0x7fff001fed83 = 0x1d;
    *(uint8_t*)0x7fff001fed82 = 0xe6;
    *(uint8_t*)0x7fff001fed81 = 0x8b;
    *(uint64_t*)0x7fff001fed80 = v5226;

    // 0x1416264a4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5243;

    // 0x1416264bb: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t309;
    *(uint8_t*)0x7fff001fed96 = t310;
    *(uint8_t*)0x7fff001fed95 = t311;
    *(uint8_t*)0x7fff001fed94 = t312;
    *(uint8_t*)0x7fff001fed93 = t313;
    *(uint8_t*)0x7fff001fed92 = t314;
    *(uint8_t*)0x7fff001fed91 = t315;
    *(uint64_t*)0x7fff001fed90 = v5050;

    // 0x1416264e6: mov qword ptr [r15 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5315;

    // 0x141626503: cmp rax, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x141626580: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t317;
    *(uint8_t*)0x7fff001fee16 = t318;
    *(uint8_t*)0x7fff001fee15 = t319;
    *(uint8_t*)0x7fff001fee14 = t320;
    *(uint8_t*)0x7fff001fee13 = t321;
    *(uint8_t*)0x7fff001fee12 = t322;
    *(uint8_t*)0x7fff001fee11 = t323;
    *(uint64_t*)0x7fff001fee10 = v5523;

    // 0x1416265ab: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x59;
    *(uint8_t*)0x7fff001fedee = 0x21;
    *(uint8_t*)0x7fff001feded = 0xd7;
    *(uint8_t*)0x7fff001fedec = 0xad;
    *(uint8_t*)0x7fff001fedeb = 0x2c;
    *(uint8_t*)0x7fff001fedea = 0x95;
    *(uint8_t*)0x7fff001fede9 = 0x8b;
    *(uint64_t*)0x7fff001fede8 = v5564;

    // 0x1416265d7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t324;
    *(uint8_t*)0x7fff001fee2e = t325;
    *(uint8_t*)0x7fff001fee2d = t326;
    *(uint8_t*)0x7fff001fee2c = t327;
    *(uint8_t*)0x7fff001fee2b = t328;
    *(uint8_t*)0x7fff001fee2a = t329;
    *(uint8_t*)0x7fff001fee29 = t330;
    *(uint64_t*)0x7fff001fee28 = v5614;

    // 0x14162660e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5657;

    // 0x14162662d: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xcd;
    *(uint8_t*)0x7fff001fedf6 = 0x46;
    *(uint8_t*)0x7fff001fedf5 = 0x9e;
    *(uint8_t*)0x7fff001fedf4 = 0x1e;
    *(uint8_t*)0x7fff001fedf3 = 0x7a;
    *(uint8_t*)0x7fff001fedf2 = 0x9;
    *(uint8_t*)0x7fff001fedf1 = 0x70;
    *(uint64_t*)0x7fff001fedf0 = v5692;

    // 0x141626634: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x53;
    *(uint8_t*)0x7fff001fedfe = 0xf3;
    *(uint8_t*)0x7fff001fedfd = 0x7b;
    *(uint8_t*)0x7fff001fedfc = 0xaa;
    *(uint8_t*)0x7fff001fedfb = 0x8a;
    *(uint8_t*)0x7fff001fedfa = 0xa5;
    *(uint8_t*)0x7fff001fedf9 = 0x7e;
    *(uint64_t*)0x7fff001fedf8 = v5707;

    // 0x141626649: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t331;
    *(uint8_t*)0x7fff001fee0e = t332;
    *(uint8_t*)0x7fff001fee0d = t333;
    *(uint8_t*)0x7fff001fee0c = t334;
    *(uint8_t*)0x7fff001fee0b = t335;
    *(uint8_t*)0x7fff001fee0a = t336;
    *(uint8_t*)0x7fff001fee09 = t337;
    *(uint64_t*)0x7fff001fee08 = v5736;

    // 0x14162667e: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x6b;
    *(uint8_t*)0x7fff001fee1e = 0xad;
    *(uint8_t*)0x7fff001fee1d = 0x36;
    *(uint8_t*)0x7fff001fee1c = 0x73;
    *(uint8_t*)0x7fff001fee1b = 0x54;
    *(uint8_t*)0x7fff001fee1a = 0xf;
    *(uint8_t*)0x7fff001fee19 = 0xd9;
    *(uint64_t*)0x7fff001fee18 = v5546;

    // 0x1416266bd: mov qword ptr [rsi], r11
    *(uint8_t*)0x7fff001fee47 = t338;
    *(uint8_t*)0x7fff001fee46 = t339;
    *(uint8_t*)0x7fff001fee45 = t340;
    *(uint8_t*)0x7fff001fee44 = t341;
    *(uint8_t*)0x7fff001fee43 = t342;
    *(uint8_t*)0x7fff001fee42 = t343;
    *(uint8_t*)0x7fff001fee41 = t344;
    *(uint64_t*)0x7fff001fee40 = v5531;

    // 0x1416266c0: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
    *(uint64_t*)0x7fff001fee48 = v5895;

    // 0x14162670b: mov qword ptr [rsi + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
    *(uint64_t*)0x7fff001fee70 = v6009;

    // 0x14162676a: mov qword ptr [rsi + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t359;
    *(uint8_t*)0x7fff001feeee = t360;
    *(uint8_t*)0x7fff001feeed = t361;
    *(uint8_t*)0x7fff001feeec = t362;
    *(uint8_t*)0x7fff001feeeb = t363;
    *(uint8_t*)0x7fff001feeea = t364;
    *(uint8_t*)0x7fff001feee9 = t365;
    *(uint64_t*)0x7fff001feee8 = v6119;

    // 0x141626789: mov qword ptr [rsi + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t366;
    *(uint8_t*)0x7fff001fef36 = t367;
    *(uint8_t*)0x7fff001fef35 = t368;
    *(uint8_t*)0x7fff001fef34 = t369;
    *(uint8_t*)0x7fff001fef33 = t370;
    *(uint8_t*)0x7fff001fef32 = t371;
    *(uint8_t*)0x7fff001fef31 = t372;
    *(uint64_t*)0x7fff001fef30 = v6150;

    // 0x1416267a8: mov qword ptr [rsi + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t373;
    *(uint8_t*)0x7fff001fef46 = t374;
    *(uint8_t*)0x7fff001fef45 = t375;
    *(uint8_t*)0x7fff001fef44 = t376;
    *(uint8_t*)0x7fff001fef43 = t377;
    *(uint8_t*)0x7fff001fef42 = t378;
    *(uint8_t*)0x7fff001fef41 = t379;
    *(uint64_t*)0x7fff001fef40 = v6185;

    // 0x1416267c3: mov qword ptr [rsi + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t380;
    *(uint8_t*)0x7fff001fef96 = t381;
    *(uint8_t*)0x7fff001fef95 = t382;
    *(uint8_t*)0x7fff001fef94 = t383;
    *(uint8_t*)0x7fff001fef93 = t384;
    *(uint8_t*)0x7fff001fef92 = t385;
    *(uint8_t*)0x7fff001fef91 = t386;
    *(uint64_t*)0x7fff001fef90 = v6218;

    // 0x1416267df: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t387;
    *(uint8_t*)0x7fff001fef9e = t388;
    *(uint8_t*)0x7fff001fef9d = t389;
    *(uint8_t*)0x7fff001fef9c = t390;
    *(uint8_t*)0x7fff001fef9b = t391;
    *(uint8_t*)0x7fff001fef9a = t392;
    *(uint8_t*)0x7fff001fef99 = t393;
    *(uint64_t*)0x7fff001fef98 = v6253;

    // 0x141626833: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
    *(uint64_t*)0x7fff001fefb0 = v6368;

    // 0x14162684c: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t401;
    *(uint8_t*)0x7fff001fefde = t402;
    *(uint8_t*)0x7fff001fefdd = t403;
    *(uint8_t*)0x7fff001fefdc = t404;
    *(uint8_t*)0x7fff001fefdb = t405;
    *(uint8_t*)0x7fff001fefda = t406;
    *(uint8_t*)0x7fff001fefd9 = t407;
    *(uint64_t*)0x7fff001fefd8 = v6397;

    // 0x14046316b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x140463170;

    // 0x140463178: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x14046317c;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t408;
    *(uint8_t*)0x7fff001feff6 = t409;
    *(uint8_t*)0x7fff001feff5 = t410;
    *(uint8_t*)0x7fff001feff4 = t411;
    *(uint8_t*)0x7fff001feff3 = t412;
    *(uint8_t*)0x7fff001feff2 = t413;
    *(uint8_t*)0x7fff001feff1 = t414;
    *(uint64_t*)0x7fff001feff0 = v6554;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t415;
    *(uint8_t*)0x7fff001fefee = t416;
    *(uint8_t*)0x7fff001fefed = t417;
    *(uint8_t*)0x7fff001fefec = t418;
    *(uint8_t*)0x7fff001fefeb = t419;
    *(uint8_t*)0x7fff001fefea = t420;
    *(uint8_t*)0x7fff001fefe9 = t421;
    *(uint64_t*)0x7fff001fefe8 = v6586;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t422;
    *(uint8_t*)0x7fff001fefe6 = t423;
    *(uint8_t*)0x7fff001fefe5 = t424;
    *(uint8_t*)0x7fff001fefe4 = t425;
    *(uint8_t*)0x7fff001fefe3 = t426;
    *(uint8_t*)0x7fff001fefe2 = t427;
    *(uint8_t*)0x7fff001fefe1 = t428;
    *(uint64_t*)0x7fff001fefe0 = v6584;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;
```
