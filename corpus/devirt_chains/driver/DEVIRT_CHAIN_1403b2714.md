# Devirtualized pseudocode — chain driver_1403b2714

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b2714` |
| seed | `0x217298f6040d0a1e` |
| insns_emulated | `3193` |
| expected_insns | `727` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25890` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 709 |
| raw mem_writes | 6000 |
| stmts after lifting | 2059 |
| constant-only writes before fold | 1066 |
| constant-only writes after fold  | 1066 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 515 |
| CSE duplicate RHS avoided | 98 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.97 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25892
```

## CSE common sub-expressions

```
    t1 = (v4335 ^ v4331)
    t2 = (v4337 * v4331)
    t3 = (v4348 >> 0x3c)
    t4 = (v4357 >> 0x20)
    t5 = (v4359 >> (zext<64>(extract<7:0>(v4350)) & 0x3f))
    t6 = (v4375 ^ v4373)
    t7 = (v4377 * v4373)
    t8 = (v4388 >> 0x3c)
    t9 = (v4397 >> 0x20)
   t10 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
   t11 = (v4366 ^ v4344)
   t12 = (v4413 * v4331)
   t13 = (v4406 ^ v4384)
   t14 = (v4426 * v4373)
   t15 = (v4439 ^ v4437)
   t16 = (v4441 * v4437)
   t17 = (v4452 >> 0x3c)
   t18 = (v4461 >> 0x20)
   t19 = (v4463 >> (zext<64>(extract<7:0>(v4454)) & 0x3f))
   t20 = (v4470 ^ v4448)
   t21 = (v4477 * v4437)
   t22 = (v4424 ^ v4433)
   t23 = (v4600 + v4582)
   t24 = (v4484 ^ v4433)
   t25 = concat(0x0, ((v4625 == 1) ? 0x1 : 0x0))
   t26 = (v4635 ^ v4633)
   t27 = (v4637 * v4633)
   t28 = (v4648 >> 0x3c)
   t29 = (v4657 >> 0x20)
   t30 = (v4659 >> (zext<64>(extract<7:0>(v4650)) & 0x3f))
   t31 = (v4666 ^ v4644)
   t32 = (v4673 * v4633)
   t33 = (v4680 ^ v4433)
   t34 = concat(0x0, ((v4706 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4710)
   t36 = (v4333 ^ v4720)
   t37 = (v4722 * v4720)
   t38 = (v4733 >> 0x3c)
   t39 = (v4742 >> 0x20)
   t40 = (v4744 >> (zext<64>(extract<7:0>(v4735)) & 0x3f))
   t41 = (v4751 ^ v4729)
   t42 = (v4758 * v4720)
   t43 = (v4765 ^ v4433)
   t44 = concat(extract<63:8>(v4776), (((v4706 == 1) ? 0x1 : 0x0) & ((v4625 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((v4800 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4804)
   t47 = (v4818 ^ v4814)
   t48 = (v4820 * v4814)
   t49 = (v4831 >> 0x3c)
   t50 = (v4840 >> 0x20)
   t51 = (v4842 >> (zext<64>(extract<7:0>(v4833)) & 0x3f))
   t52 = (v4849 ^ v4827)
   t53 = (v4871 * v4814)
   t54 = (v4884 ^ v4882)
   t55 = (v4888 * v4882)
   t56 = (v4899 >> 0x3c)
   t57 = (v4908 >> 0x20)
   t58 = (v4910 >> (zext<64>(extract<7:0>(v4901)) & 0x3f))
   t59 = (v4917 ^ v4895)
   t60 = (v4924 * v4882)
   t61 = zext<?>(v4936)
   t62 = zext<?>(v4939)
   t63 = (v4602 * v4940)
   t64 = (v4984 - v4958)
   t65 = (v4878 ^ v4931)
   t66 = concat(0x0, ((v5033 == 1) ? 0x1 : 0x0))
   t67 = (v5050 ^ v5048)
   t68 = (v5054 * v5048)
   t69 = (v5065 >> 0x3c)
   t70 = (v5074 >> 0x20)
   t71 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t72 = (v5083 ^ v5061)
   t73 = (v5107 * v5048)
   t74 = (v5114 ^ v4931)
   t75 = concat(extract<63:8>(v5118), ((v5133 == 1) ? 0x1 : 0x0))
   t76 = (v5177 ^ v5175)
   t77 = (v5181 * v5175)
   t78 = (v5192 >> 0x3c)
   t79 = (v5201 >> 0x20)
   t80 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
   t81 = (v5210 ^ v5188)
   t82 = (v5234 * v5175)
   t83 = zext<?>(v5245)
   t84 = concat(extract<63:8>(v5246), (((v5033 == 1) ? 0x1 : 0x0) & ((v5133 == 1) ? 0x1 : 0x0)))
   t85 = concat(extract<63:8>(v5246), ((((v5033 == 1) ? 0x1 : 0x0) & ((v5133 == 1) ? 0x1 : 0x0)) & 0x1))
   t86 = (v5241 ^ v4931)
   t87 = concat(0x0, ((v5284 == 1) ? 0x1 : 0x0))
   t88 = (v5179 ^ v5288)
   t89 = (v5290 * v5288)
   t90 = (v5301 >> 0x3c)
   t91 = (v5310 >> 0x20)
   t92 = (v5312 >> (zext<64>(extract<7:0>(v5303)) & 0x3f))
   t93 = (v5319 ^ v5297)
   t94 = (v5326 * v5288)
   t95 = (v5333 ^ v4931)
   t96 = (v5337 - v4958)
   t97 = (v5344 - v5007)
   t98 = (v5360 + v5352)
   t99 = (v4958 + v2792)
  t100 = (v5370 + v5007)
  t101 = (v5386 + v5378)
  t102 = zext<?>(v5399)
  t103 = zext<?>(v5402)
  t104 = (v5362 * v5403)
  t105 = (v5442 + v5438)
  t106 = (v5465 + v5463)
  t107 = (v5471 * v5467)
  t108 = -(v5473)
  t109 = (v5477 + v5463)
  t110 = (v5467 - v5473)
  t111 = (v5499 - v5495)
  t112 = (v5495 + v5473)
  t113 = (v5523 + v5515)
  t114 = (v5507 * v5403)
  t115 = (v5525 + v5533)
  t116 = (v5580 - v5582)
  t117 = (v5608 * v5601)
  t118 = (v5610 + v5582)
  t119 = (v5637 * v5601)
  t120 = (v5668 - v5465)
  t121 = (v5678 | v5469)
  t122 = (v5680 | v5403)
  t123 = (v5670 * v5687)
  t124 = (v5694 + v5465)
  t125 = (v5727 * v5687)
  t126 = (v5743 + v5751)
  t127 = (v5799 & v5797)
  t128 = (v5787 & v5797)
  t129 = (v5776 >> 0x27)
  t130 = zext<?>(v5831)
  t131 = zext<?>(v5847)
  t132 = zext<?>(v5871)
  t133 = (v5872 << 0x27)
  t134 = (v5894 - v5887)
  t135 = (v5896 * v5601)
  t136 = (v5904 + v5887)
  t137 = (v5949 * v5687)
  t138 = (v5963 + v5957)
  t139 = (v5994 * v5601)
  t140 = zext<?>(v6054)
  t141 = concat(extract<63:8>(v6055), (((v4800 == 1) ? 0x1 : 0x0) & ((v4625 == 1) ? 0x1 : 0x0)))
  t142 = zext<?>(v6065)
  t143 = zext<?>(v6068)
  t144 = zext<?>(v6071)
  t145 = zext<?>(v6090)
  t146 = concat(0x0, (((v5284 == 1) ? 0x1 : 0x0) & ((v5133 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, ((((v5284 == 1) ? 0x1 : 0x0) & ((v5133 == 1) ? 0x1 : 0x0)) & 0x1))
  t148 = zext<?>(v6113)
  t149 = zext<?>(v6118)
  t150 = zext<?>(v6126)
  t151 = (v6127 * v6038)
  t152 = extract<127:64>((zext<?>(v6127) * 0xb3c619307e3ed828))
  t153 = (v6138 + v3850)
  t154 = ((v6143 + v3869) + zext<?>(v6152))
  t155 = (v6201 - v6203)
  t156 = (v6205 + v6213)
  t157 = (v6223 * v6225)
  t158 = (v6203 + v6227)
  t159 = -(v6231)
  t160 = (v6241 + v6213)
  t161 = (v6215 - v6227)
  t162 = (v6227 + v4521)
  t163 = (v6257 - v6275)
  t164 = (v6265 + v6275)
  t165 = (v6279 * v5403)
  t166 = (v6287 + v6295)
  t167 = (v6318 + v4582)
  t168 = (v6320 * v6225)
  t169 = (v6330 + v6338)
  t170 = (v6361 * v6225)
  t171 = (v6367 * v6225)
  t172 = (v6373 + v6369)
  t173 = (v6369 - v6383)
  t174 = (v6395 + v6387)
  t175 = (v6397 * v5403)
  t176 = (v6363 + v2972)
  t177 = (v6409 + v6383)
  t178 = (v6417 + v6405)
  t179 = (v6425 + v5444)
  t180 = (v6441 + v6433)
  t181 = zext<?>(v6531)
  t182 = (v6618 * v6616)
  t183 = (v6624 >> 0x20)
  t184 = (v6633 >> 0x3c)
  t185 = (v6626 >> (zext<64>(extract<7:0>(v6635)) & 0x3f))
  t186 = (v6642 ^ v6620)
  t187 = (v6651 * v6616)
  t188 = (v6658 ^ v6612)
  t189 = (v6614 << 0x30)
  t190 = (v6669 | v6507)
  t191 = (v6683 * v6662)
  t192 = -(v6685)
  t193 = (v6701 * v6662)
  t194 = (v6707 ^ v6612)
  t195 = (v6709 ^ v6703)
  t196 = (v6723 * v6662)
  t197 = (v6729 - v6725)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2050)
  t206 = extract<55:48>(v2050)
  t207 = extract<47:40>(v2050)
  t208 = extract<39:32>(v2050)
  t209 = extract<31:24>(v2050)
  t210 = extract<23:16>(v2050)
  t211 = extract<15:8>(v2050)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2403)
  t262 = extract<55:48>(v2403)
  t263 = extract<47:40>(v2403)
  t264 = extract<39:32>(v2403)
  t265 = extract<31:24>(v2403)
  t266 = extract<23:16>(v2403)
  t267 = extract<15:8>(v2403)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v2805)
  t283 = extract<55:48>(v2805)
  t284 = extract<47:40>(v2805)
  t285 = extract<39:32>(v2805)
  t286 = extract<31:24>(v2805)
  t287 = extract<23:16>(v2805)
  t288 = extract<15:8>(v2805)
  t289 = extract<63:56>(v2818)
  t290 = extract<55:48>(v2818)
  t291 = extract<47:40>(v2818)
  t292 = extract<39:32>(v2818)
  t293 = extract<31:24>(v2818)
  t294 = extract<23:16>(v2818)
  t295 = extract<15:8>(v2818)
  t296 = extract<63:56>(v2944)
  t297 = extract<55:48>(v2944)
  t298 = extract<47:40>(v2944)
  t299 = extract<39:32>(v2944)
  t300 = extract<31:24>(v2944)
  t301 = extract<23:16>(v2944)
  t302 = extract<15:8>(v2944)
  t303 = extract<63:56>(v2959)
  t304 = extract<55:48>(v2959)
  t305 = extract<47:40>(v2959)
  t306 = extract<39:32>(v2959)
  t307 = extract<31:24>(v2959)
  t308 = extract<23:16>(v2959)
  t309 = extract<15:8>(v2959)
  t310 = extract<63:56>(v2985)
  t311 = extract<55:48>(v2985)
  t312 = extract<47:40>(v2985)
  t313 = extract<39:32>(v2985)
  t314 = extract<31:24>(v2985)
  t315 = extract<23:16>(v2985)
  t316 = extract<15:8>(v2985)
  t317 = extract<63:56>(v3013)
  t318 = extract<55:48>(v3013)
  t319 = extract<47:40>(v3013)
  t320 = extract<39:32>(v3013)
  t321 = extract<31:24>(v3013)
  t322 = extract<23:16>(v3013)
  t323 = extract<15:8>(v3013)
  t324 = extract<63:56>(v3026)
  t325 = extract<55:48>(v3026)
  t326 = extract<47:40>(v3026)
  t327 = extract<39:32>(v3026)
  t328 = extract<31:24>(v3026)
  t329 = extract<23:16>(v3026)
  t330 = extract<15:8>(v3026)
  t331 = extract<63:56>(v3039)
  t332 = extract<55:48>(v3039)
  t333 = extract<47:40>(v3039)
  t334 = extract<39:32>(v3039)
  t335 = extract<31:24>(v3039)
  t336 = extract<23:16>(v3039)
  t337 = extract<15:8>(v3039)
  t338 = extract<63:56>(v3052)
  t339 = extract<55:48>(v3052)
  t340 = extract<47:40>(v3052)
  t341 = extract<39:32>(v3052)
  t342 = extract<31:24>(v3052)
  t343 = extract<23:16>(v3052)
  t344 = extract<15:8>(v3052)
  t345 = extract<63:56>(v3091)
  t346 = extract<55:48>(v3091)
  t347 = extract<47:40>(v3091)
  t348 = extract<39:32>(v3091)
  t349 = extract<31:24>(v3091)
  t350 = extract<23:16>(v3091)
  t351 = extract<15:8>(v3091)
  t352 = extract<63:56>(v3011)
  t353 = extract<55:48>(v3011)
  t354 = extract<47:40>(v3011)
  t355 = extract<39:32>(v3011)
  t356 = extract<31:24>(v3011)
  t357 = extract<23:16>(v3011)
  t358 = extract<15:8>(v3011)
  t359 = extract<63:56>(v3478)
  t360 = extract<55:48>(v3478)
  t361 = extract<47:40>(v3478)
  t362 = extract<39:32>(v3478)
  t363 = extract<31:24>(v3478)
  t364 = extract<23:16>(v3478)
  t365 = extract<15:8>(v3478)
  t366 = extract<63:56>(v4582)
  t367 = extract<55:48>(v4582)
  t368 = extract<47:40>(v4582)
  t369 = extract<39:32>(v4582)
  t370 = extract<31:24>(v4582)
  t371 = extract<23:16>(v4582)
  t372 = extract<15:8>(v4582)
  t373 = (v4610 - v4617)
  t374 = ((v4625 == 1) ? 0x1 : 0x0)
  t375 = (v4684 - v4691)
  t376 = extract<31:0>(v4708)
  t377 = ((v4706 == 1) ? 0x1 : 0x0)
  t378 = (v4769 - v4785)
  t379 = extract<31:0>(v4802)
  t380 = ((v4800 == 1) ? 0x1 : 0x0)
  t381 = (((v4706 == 1) ? 0x1 : 0x0) & ((v4625 == 1) ? 0x1 : 0x0))
  t382 = zext<?>(v4935)
  t383 = (v4936 & v4804)
  t384 = extract<63:56>(v4940)
  t385 = extract<55:48>(v4940)
  t386 = extract<47:40>(v4940)
  t387 = extract<39:32>(v4940)
  t388 = extract<31:24>(v4939)
  t389 = extract<23:16>(v4939)
  t390 = extract<15:8>(v4939)
  t391 = (v5011 - v5018)
  t392 = (v5118 - v5125)
  t393 = extract<31:0>(v5035)
  t394 = (v5262 - v5269)
  t395 = ((((v5033 == 1) ? 0x1 : 0x0) & ((v5133 == 1) ? 0x1 : 0x0)) & 0x1)
  t396 = zext<?>(v5398)
  t397 = (v5399 & extract<31:0>(v5286))
  t398 = extract<63:56>(v5444)
  t399 = extract<55:48>(v5444)
  t400 = extract<47:40>(v5444)
  t401 = extract<39:32>(v5444)
  t402 = extract<31:24>(v5444)
  t403 = extract<23:16>(v5444)
  t404 = extract<15:8>(v5444)
  t405 = extract<63:56>(v5537)
  t406 = extract<55:48>(v5537)
  t407 = extract<47:40>(v5537)
  t408 = extract<39:32>(v5537)
  t409 = extract<31:24>(v5537)
  t410 = extract<23:16>(v5537)
  t411 = extract<15:8>(v5537)
  t412 = extract<63:56>(v5614)
  t413 = extract<55:48>(v5614)
  t414 = extract<47:40>(v5614)
  t415 = extract<39:32>(v5614)
  t416 = extract<31:24>(v5614)
  t417 = extract<23:16>(v5614)
  t418 = extract<15:8>(v5614)
  t419 = extract<63:56>(v5649)
  t420 = extract<55:48>(v5649)
  t421 = extract<47:40>(v5649)
  t422 = extract<39:32>(v5649)
  t423 = extract<31:24>(v5649)
  t424 = extract<23:16>(v5649)
  t425 = extract<15:8>(v5649)
  t426 = extract<63:56>(v5698)
  t427 = extract<55:48>(v5698)
  t428 = extract<47:40>(v5698)
  t429 = extract<39:32>(v5698)
  t430 = extract<31:24>(v5698)
  t431 = extract<23:16>(v5698)
  t432 = extract<15:8>(v5698)
  t433 = extract<63:56>(v5755)
  t434 = extract<55:48>(v5755)
  t435 = extract<47:40>(v5755)
  t436 = extract<39:32>(v5755)
  t437 = extract<31:24>(v5755)
  t438 = extract<23:16>(v5755)
  t439 = extract<15:8>(v5755)
  t440 = extract<31:0>(v5822)
  t441 = (v5808 - v5801)
  t442 = (extract<31:0>(v5822) + zext<?>(v5841))
  t443 = (v5847 - (v5831 + zext<?>(v5865)))
  t444 = extract<63:56>(v5908)
  t445 = extract<55:48>(v5908)
  t446 = extract<47:40>(v5908)
  t447 = extract<39:32>(v5908)
  t448 = extract<31:24>(v5908)
  t449 = extract<23:16>(v5908)
  t450 = extract<15:8>(v5908)
  t451 = extract<63:56>(v5971)
  t452 = extract<55:48>(v5971)
  t453 = extract<47:40>(v5971)
  t454 = extract<39:32>(v5971)
  t455 = extract<31:24>(v5971)
  t456 = extract<23:16>(v5971)
  t457 = extract<15:8>(v5971)
  t458 = (((v4800 == 1) ? 0x1 : 0x0) & ((v4625 == 1) ? 0x1 : 0x0))
  t459 = zext<?>(v6064)
  t460 = (v6068 & v6065)
  t461 = (v6071 | 0x1)
  t462 = ((((v5284 == 1) ? 0x1 : 0x0) & ((v5133 == 1) ? 0x1 : 0x0)) & 0x1)
  t463 = zext<?>(v6112)
  t464 = (extract<31:0>(v6116) & v6113)
  t465 = (v6118 | v6090)
  t466 = extract<63:56>(v6006)
  t467 = extract<55:48>(v6006)
  t468 = extract<47:40>(v6006)
  t469 = extract<39:32>(v6006)
  t470 = extract<31:24>(v6006)
  t471 = extract<23:16>(v6006)
  t472 = extract<15:8>(v6006)
  t473 = extract<63:56>(v6158)
  t474 = extract<55:48>(v6158)
  t475 = extract<47:40>(v6158)
  t476 = extract<39:32>(v6158)
  t477 = extract<31:24>(v6158)
  t478 = extract<23:16>(v6158)
  t479 = extract<15:8>(v6158)
  t480 = extract<63:56>(v6150)
  t481 = extract<55:48>(v6150)
  t482 = extract<47:40>(v6150)
  t483 = extract<39:32>(v6150)
  t484 = extract<31:24>(v6150)
  t485 = extract<23:16>(v6150)
  t486 = extract<15:8>(v6150)
  t487 = extract<63:56>(v6299)
  t488 = extract<55:48>(v6299)
  t489 = extract<47:40>(v6299)
  t490 = extract<39:32>(v6299)
  t491 = extract<31:24>(v6299)
  t492 = extract<23:16>(v6299)
  t493 = extract<15:8>(v6299)
  t494 = extract<63:56>(v6342)
  t495 = extract<55:48>(v6342)
  t496 = extract<47:40>(v6342)
  t497 = extract<39:32>(v6342)
  t498 = extract<31:24>(v6342)
  t499 = extract<23:16>(v6342)
  t500 = extract<15:8>(v6342)
  t501 = concat(v6180, v6181, v6182, v6183, v6184, v6185, v6186, v6187, v6191, v6192, v6193, v6194, v6195, v6196, v6197, v6198)
  t502 = extract<63:56>(v6489)
  t503 = extract<55:48>(v6489)
  t504 = extract<47:40>(v6489)
  t505 = extract<39:32>(v6489)
  t506 = extract<31:24>(v6489)
  t507 = extract<23:16>(v6489)
  t508 = extract<15:8>(v6489)
  t509 = extract<63:56>(v6497)
  t510 = extract<55:48>(v6497)
  t511 = extract<47:40>(v6497)
  t512 = extract<39:32>(v6497)
  t513 = extract<31:24>(v6497)
  t514 = extract<23:16>(v6497)
  t515 = extract<15:8>(v6497)
  t516 = extract<63:56>(v6529)
  t517 = extract<55:48>(v6529)
  t518 = extract<47:40>(v6529)
  t519 = extract<39:32>(v6529)
  t520 = extract<31:24>(v6529)
  t521 = extract<23:16>(v6529)
  t522 = extract<15:8>(v6529)
  t523 = extract<63:56>(v6527)
  t524 = extract<55:48>(v6527)
  t525 = extract<47:40>(v6527)
  t526 = extract<39:32>(v6527)
  t527 = extract<31:24>(v6527)
  t528 = extract<23:16>(v6527)
  t529 = extract<15:8>(v6527)
  t530 = extract<7:0>(v6676)
  t531 = (0x2 * extract<7:0>(v6676))
  t532 = (0x3 * extract<7:0>(v6676))
  t533 = (0x4 * extract<7:0>(v6676))
  t534 = (0x5 * extract<7:0>(v6676))
  t535 = (0x6 * extract<7:0>(v6676))
  t536 = (0x7 * extract<7:0>(v6676))
  t537 = (0x8 * extract<7:0>(v6676))
  t538 = (0x9 * extract<7:0>(v6676))
  t539 = (0xa * extract<7:0>(v6676))
  t540 = (0xb * extract<7:0>(v6676))
  t541 = (0xc * extract<7:0>(v6676))
  t542 = (0xd * extract<7:0>(v6676))
  t543 = (0xe * extract<7:0>(v6676))
  t544 = (0xf * extract<7:0>(v6676))
  t545 = (0x10 * extract<7:0>(v6676))
  t546 = (0x11 * extract<7:0>(v6676))
  t547 = (0x12 * extract<7:0>(v6676))
  t548 = (0x13 * extract<7:0>(v6676))
  t549 = (0x14 * extract<7:0>(v6676))
  t550 = (0x15 * extract<7:0>(v6676))
  t551 = (0x16 * extract<7:0>(v6676))
  t552 = (0x17 * extract<7:0>(v6676))
  t553 = (0x18 * extract<7:0>(v6676))
  t554 = (0x19 * extract<7:0>(v6676))
  t555 = (0x1a * extract<7:0>(v6676))
  t556 = (0x1b * extract<7:0>(v6676))
  t557 = (0x1c * extract<7:0>(v6676))
  t558 = (0x1d * extract<7:0>(v6676))
  t559 = (0x1e * extract<7:0>(v6676))
  t560 = (0x1f * extract<7:0>(v6676))
  t561 = (0x20 * extract<7:0>(v6676))
  t562 = (0x21 * extract<7:0>(v6676))
  t563 = (0x22 * extract<7:0>(v6676))
  t564 = (0x23 * extract<7:0>(v6676))
  t565 = (0x24 * extract<7:0>(v6676))
  t566 = (0x25 * extract<7:0>(v6676))
  t567 = (0x26 * extract<7:0>(v6676))
  t568 = (0x27 * extract<7:0>(v6676))
  t569 = (0x28 * extract<7:0>(v6676))
  t570 = (0x29 * extract<7:0>(v6676))
  t571 = (0x2a * extract<7:0>(v6676))
  t572 = (0x2b * extract<7:0>(v6676))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008b49f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142aac885: mov rbp, rsp
    rbp = v2770;

    // 0x142aac88f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142aac897: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142aac8a0: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142aac8ac: mov r9, r12
    r9 = v2673;

    // 0x142aac8af: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x142aac8e9: mov rbx, qword ptr [r9 + 0xa8]
    rbx = v2315;

    // 0x142aac8fa: mov rcx, rax
    rcx = v2881;

    // 0x142aac911: imul rdi, r8
    rdi = v2901;

    // 0x142aac91b: mov r14, r9
    r14 = v2831;

    // 0x142aac922: mov r15, qword ptr [r9 + 0x50]
    r15 = v2054;

    // 0x142aac935: mov r11, qword ptr [r9 + 0x88]
    r11 = v2058;

    // 0x142aac943: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x142aac94e: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x142aac95c: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2406;

    // 0x142aac967: mov rdi, qword ptr [r9 + 0xf8]
    rdi = v2053;

    // 0x142aac96e: mov r10, qword ptr [r9 + 0x100]
    r10 = v2055;

    // 0x142aac97c: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2057;

    // 0x142aac987: mov r13, qword ptr [r9 + 0x150]
    r13 = v2403;

    // 0x142aac995: mov rcx, qword ptr [r9 + 0x158]
    rcx = v2059;

    // 0x142aac9bc: mov r9, qword ptr [r14 + 0x170]
    r9 = v2049;

    // 0x142aac9e5: mov r9, rax
    r9 = v2881;

    // 0x142aac9f8: imul r10, r8
    r10 = v3138;

    // 0x142aaca1d: mov r9, rax
    r9 = v2881;

    // 0x142aaca30: imul r10, r8
    r10 = v3200;

    // 0x142aaca55: mov rdi, rax
    rdi = v2881;

    // 0x142aaca68: imul r9, r8
    r9 = v3262;

    // 0x142aaca8d: mov rsi, rax
    rsi = v2881;

    // 0x142aacaa0: imul rdi, r8
    rdi = v3324;

    // 0x142aacac5: mov rsi, rax
    rsi = v2881;

    // 0x142aacad8: imul rdi, r8
    rdi = v3386;

    // 0x142aacafd: mov rsi, rax
    rsi = v2881;

    // 0x142aacb10: imul rdi, r8
    rdi = v3448;

    // 0x142aacb24: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3026;

    // 0x142aacb39: mov rdx, rax
    rdx = v2881;

    // 0x142aacb4c: imul rsi, r8
    rsi = v3512;

    // 0x142aacb71: mov rdx, rax
    rdx = v2881;

    // 0x142aacb84: imul rsi, r8
    rsi = v3574;

    // 0x142aacba9: mov rdx, rax
    rdx = v2881;

    // 0x142aacbe6: imul rsi, r8
    rsi = v3644;

    // 0x142aacbfb: mov r10, qword ptr [rbp - 0x60]
    r10 = v2972;

    // 0x142aacc09: mov rsi, r13
    rsi = v3723;

    // 0x142aacc1c: imul rdi, r8
    rdi = v3737;

    // 0x142aacc3e: mov rdx, rax
    rdx = v2881;

    // 0x142aacc51: imul rsi, r8
    rsi = v3791;

    // 0x142aaccbb: mov rdx, rax
    rdx = v2881;

    // 0x142aaccce: imul rsi, r8
    rsi = v3934;

    // 0x142aaccf5: imul rdx, r8
    rdx = v3981;

    // 0x142aacd31: mov rdx, rbx
    rdx = v2877;

    // 0x142aacd4b: mov rax, r10
    rax = v3713;

    // 0x142aacd4e: mov rsi, r10
    rsi = v3713;

    // 0x142aacd92: mov r10, rax
    r10 = v4175;

    // 0x142aacdbf: imul rdx, r8
    rdx = v4213;

    // 0x142aacde4: mov rdx, rsi
    rdx = v4108;

    // 0x142aacdfd: imul rax, r8
    rax = v4300;

    // 0x142aace15: mov r13, qword ptr [rbp - 0x50]
    r13 = v2805;

    // 0x142aace19: mov rsi, r13
    rsi = v4333;

    // 0x142aace1c: xor rsi, r9
    rsi = t1;

    // 0x142aace1f: imul rsi, r9
    rsi = t2;

    // 0x142aace23: mov rcx, rsi
    rcx = v4344;

    // 0x142aace26: shr rcx, 0x3c
    rcx = t3;

    // 0x142aace2a: mov rax, rsi
    rax = v4344;

    // 0x142aace2d: shr rax, 0x20
    rax = t4;

    // 0x142aace31: shr rax, cl
    rax = t5;

    // 0x142aace3e: mov r11, r13
    r11 = v4333;

    // 0x142aace41: xor r11, rdi
    r11 = t6;

    // 0x142aace44: imul r11, rdi
    r11 = t7;

    // 0x142aace48: mov rcx, r11
    rcx = v4384;

    // 0x142aace4b: shr rcx, 0x3c
    rcx = t8;

    // 0x142aace4f: mov rdx, r11
    rdx = v4384;

    // 0x142aace52: shr rdx, 0x20
    rdx = t9;

    // 0x142aace56: shr rdx, cl
    rdx = t10;

    // 0x142aace59: xor rax, rsi
    rax = t11;

    // 0x142aace5c: imul rax, r9
    rax = t12;

    // 0x142aace60: mov r9, rax
    r9 = v4420;

    // 0x142aace63: xor rdx, r11
    rdx = t13;

    // 0x142aace66: imul rdx, rdi
    rdx = t14;

    // 0x142aace74: mov rsi, r13
    rsi = v4333;

    // 0x142aace77: xor rsi, rax
    rsi = t15;

    // 0x142aace7a: imul rsi, rax
    rsi = t16;

    // 0x142aace7e: mov rcx, rsi
    rcx = v4448;

    // 0x142aace81: shr rcx, 0x3c
    rcx = t17;

    // 0x142aace85: mov r11, rsi
    r11 = v4448;

    // 0x142aace88: shr r11, 0x20
    r11 = t18;

    // 0x142aace8c: shr r11, cl
    r11 = t19;

    // 0x142aace8f: xor r11, rsi
    r11 = t20;

    // 0x142aace92: imul r11, rax
    r11 = t21;

    // 0x142aacebf: mov rax, qword ptr [rbp - 0x10]
    rax = v4087;

    // 0x142aacec3: imul rax, r8
    rax = v4540;

    // 0x142aacecb: mov rax, qword ptr [rbp - 0x18]
    rax = v4137;

    // 0x142aacecf: imul rax, r8
    rax = v4557;

    // 0x142aaced7: mov rbx, r10
    rbx = v4183;

    // 0x142aaceda: imul rbx, r8
    rbx = v4574;

    // 0x142aacede: mov r14, r8
    r14 = v2875;

    // 0x142aacee1: xor r9, rdx
    r9 = t22;

    // 0x142aacef5: add rdi, r9
    rdi = t23;

    // 0x142aacef8: xor r11, rdx
    r11 = t24;

    // 0x142aacf08: sete r8b
    r8 = t25;

    // 0x142aacf1a: mov rsi, r13
    rsi = v4333;

    // 0x142aacf1d: xor rsi, rax
    rsi = t26;

    // 0x142aacf20: imul rsi, rax
    rsi = t27;

    // 0x142aacf24: mov rcx, rsi
    rcx = v4644;

    // 0x142aacf27: shr rcx, 0x3c
    rcx = t28;

    // 0x142aacf2b: mov r11, rsi
    r11 = v4644;

    // 0x142aacf2e: shr r11, 0x20
    r11 = t29;

    // 0x142aacf32: shr r11, cl
    r11 = t30;

    // 0x142aacf35: xor r11, rsi
    r11 = t31;

    // 0x142aacf38: imul r11, rax
    r11 = t32;

    // 0x142aacf3c: xor r11, rdx
    r11 = t33;

    // 0x142aacf4e: sete al
    rax = t34;

    // 0x142aacf51: mov r9d, eax
    r9 = t35;

    // 0x142aacf61: xor r13, rax
    r13 = t36;

    // 0x142aacf64: imul r13, rax
    r13 = t37;

    // 0x142aacf68: mov rcx, r13
    rcx = v4729;

    // 0x142aacf6b: shr rcx, 0x3c
    rcx = t38;

    // 0x142aacf6f: mov r11, r13
    r11 = v4729;

    // 0x142aacf72: shr r11, 0x20
    r11 = t39;

    // 0x142aacf76: shr r11, cl
    r11 = t40;

    // 0x142aacf79: xor r11, r13
    r11 = t41;

    // 0x142aacf7c: imul r11, rax
    r11 = t42;

    // 0x142aacf80: xor r11, rdx
    r11 = t43;

    // 0x142aacf83: mov esi, r9d
    rsi = t35;

    // 0x142aacf86: and sil, r8b
    rsi = t44;

    // 0x142aacf98: sete cl
    rcx = t45;

    // 0x142aacf9b: mov r9d, ecx
    r9 = t46;

    // 0x142aacfab: mov r8, qword ptr [rbp - 0x48]
    r8 = v3052;

    // 0x142aacfaf: mov r11, r8
    r11 = v4816;

    // 0x142aacfb2: xor r11, rdx
    r11 = t47;

    // 0x142aacfb5: imul r11, rdx
    r11 = t48;

    // 0x142aacfb9: mov rcx, r11
    rcx = v4827;

    // 0x142aacfbc: shr rcx, 0x3c
    rcx = t49;

    // 0x142aacfc0: mov rax, r11
    rax = v4827;

    // 0x142aacfc3: shr rax, 0x20
    rax = t50;

    // 0x142aacfc7: shr rax, cl
    rax = t51;

    // 0x142aacfd4: mov r13, qword ptr [rbp - 0x58]
    r13 = v4521;

    // 0x142aacfdc: xor rax, r11
    rax = t52;

    // 0x142aacfdf: imul rax, rdx
    rax = t53;

    // 0x142aacfed: mov r15, r8
    r15 = v4816;

    // 0x142aacff0: mov r10, r8
    r10 = v4816;

    // 0x142aacff3: xor r15, r11
    r15 = t54;

    // 0x142aacff6: imul r15, r11
    r15 = t55;

    // 0x142aacffa: mov rcx, r15
    rcx = v4895;

    // 0x142aacffd: shr rcx, 0x3c
    rcx = t56;

    // 0x142aad001: mov rdx, r15
    rdx = v4895;

    // 0x142aad004: shr rdx, 0x20
    rdx = t57;

    // 0x142aad008: shr rdx, cl
    rdx = t58;

    // 0x142aad00b: xor rdx, r15
    rdx = t59;

    // 0x142aad00e: imul rdx, r11
    rdx = t60;

    // 0x142aad012: movzx ecx, sil
    rcx = t61;

    // 0x142aad016: and ecx, r9d
    rcx = t62;

    // 0x142aad01d: imul rdi, rcx
    rdi = t63;

    // 0x142aad021: mov r11, r14
    r11 = v4580;

    // 0x142aad03b: sub rsi, rdi
    rsi = t64;

    // 0x142aad045: imul rsi, rcx
    rsi = v4986;

    // 0x142aad049: xor rax, rdx
    rax = t65;

    // 0x142aad05c: sete r12b
    r12 = t66;

    // 0x142aad071: mov rax, r10
    rax = v4886;

    // 0x142aad074: mov r14, r10
    r14 = v4886;

    // 0x142aad077: xor rax, r8
    rax = t67;

    // 0x142aad07a: imul rax, r8
    rax = t68;

    // 0x142aad07e: mov rcx, rax
    rcx = v5061;

    // 0x142aad081: shr rcx, 0x3c
    rcx = t69;

    // 0x142aad085: mov r15, rax
    r15 = v5061;

    // 0x142aad088: shr r15, 0x20
    r15 = t70;

    // 0x142aad08c: shr r15, cl
    r15 = t71;

    // 0x142aad099: mov r13, qword ptr [rbp - 0x28]
    r13 = v4039;

    // 0x142aad09d: mov r10, qword ptr [rbp - 0x20]
    r10 = v4001;

    // 0x142aad0a5: xor r15, rax
    r15 = t72;

    // 0x142aad0a8: imul r15, r8
    r15 = t73;

    // 0x142aad0ac: xor r15, rdx
    r15 = t74;

    // 0x142aad0c3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4542;

    // 0x142aad0cf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4559;

    // 0x142aad0df: sete r15b
    r15 = t75;

    // 0x142aad0f1: mov r13, r14
    r13 = v5052;

    // 0x142aad0f4: mov rax, r14
    rax = v5052;

    // 0x142aad0f7: xor r13, r9
    r13 = t76;

    // 0x142aad0fa: imul r13, r9
    r13 = t77;

    // 0x142aad0fe: mov rcx, r13
    rcx = v5188;

    // 0x142aad101: shr rcx, 0x3c
    rcx = t78;

    // 0x142aad105: mov r8, r13
    r8 = v5188;

    // 0x142aad108: shr r8, 0x20
    r8 = t79;

    // 0x142aad10c: shr r8, cl
    r8 = t80;

    // 0x142aad119: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4244;

    // 0x142aad120: mov r14, qword ptr [rbp - 0x88]
    r14 = v4312;

    // 0x142aad12b: xor r8, r13
    r8 = t81;

    // 0x142aad12e: imul r8, r9
    r8 = t82;

    // 0x142aad132: mov ebx, r12d
    rbx = t83;

    // 0x142aad135: and bl, r15b
    rbx = t84;

    // 0x142aad138: and bl, r11b
    rbx = t85;

    // 0x142aad13b: xor r8, rdx
    r8 = t86;

    // 0x142aad14e: sete r13b
    r13 = t87;

    // 0x142aad15c: xor rax, r11
    rax = t88;

    // 0x142aad15f: imul rax, r11
    rax = t89;

    // 0x142aad163: mov rcx, rax
    rcx = v5297;

    // 0x142aad166: shr rcx, 0x3c
    rcx = t90;

    // 0x142aad16a: mov r9, rax
    r9 = v5297;

    // 0x142aad16d: shr r9, 0x20
    r9 = t91;

    // 0x142aad171: shr r9, cl
    r9 = t92;

    // 0x142aad174: xor r9, rax
    r9 = t93;

    // 0x142aad177: imul r9, r11
    r9 = t94;

    // 0x142aad17b: xor r9, rdx
    r9 = t95;

    // 0x142aad17e: sub r9, rdi
    r9 = t96;

    // 0x142aad181: sub r9, rsi
    r9 = t97;

    // 0x142aad18e: add rax, r9
    rax = t98;

    // 0x142aad191: add rdi, qword ptr [rbp - 0x70]
    rdi = t99;

    // 0x142aad195: add rdi, rsi
    rdi = t100;

    // 0x142aad1a2: add rcx, rdi
    rcx = t101;

    // 0x142aad1a5: mov rsi, rcx
    rsi = v5388;

    // 0x142aad1a8: movzx r15d, bl
    r15 = t102;

    // 0x142aad1ac: and r15d, r13d
    r15 = t103;

    // 0x142aad1af: mov r12, qword ptr [rbp - 0x78]
    r12 = v2833;

    // 0x142aad1bc: mov rdx, r10
    rdx = v5154;

    // 0x142aad1c2: imul rax, r15
    rax = t104;

    // 0x142aad1c6: mov r11, rsi
    r11 = v5396;

    // 0x142aad1c9: add r11, rax
    r11 = t105;

    // 0x142aad1da: mov r9, qword ptr [rbp - 0x50]
    r9 = v2805;

    // 0x142aad1de: lea rcx, [r9 + rax]
    rcx = t106;

    // 0x142aad1e2: mov r8, qword ptr [rbp - 0x38]
    r8 = v4940;

    // 0x142aad1e6: mov rdi, r8
    rdi = v5469;

    // 0x142aad1e9: imul rdi, rcx
    rdi = t107;

    // 0x142aad1ed: sub rdx, rdi
    rdx = t108;

    // 0x142aad1f0: add rdx, rax
    rdx = t109;

    // 0x142aad1f3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4994;

    // 0x142aad1f7: imul rdx, rsi
    rdx = v5485;

    // 0x142aad1fb: sub rcx, rdi
    rcx = t110;

    // 0x142aad1fe: sub rcx, rdx
    rcx = t111;

    // 0x142aad201: add rdx, rdi
    rdx = t112;

    // 0x142aad20e: add rax, rdx
    rax = t113;

    // 0x142aad211: imul rcx, r15
    rcx = t114;

    // 0x142aad215: add rax, rcx
    rax = t115;

    // 0x142aad218: mov r14, qword ptr [rbp - 0x80]
    r14 = v2831;

    // 0x142aad22b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2818;

    // 0x142aad232: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3039;

    // 0x142aad239: sub rcx, rdx
    rcx = t116;

    // 0x142aad244: or r11, r15
    r11 = v5403;

    // 0x142aad247: mov rax, rcx
    rax = v5584;

    // 0x142aad24a: imul rax, r11
    rax = t117;

    // 0x142aad24e: add rax, rdx
    rax = t118;

    // 0x142aad258: mov rax, qword ptr [rbp - 0xe8]
    rax = v2944;

    // 0x142aad25f: sub rax, rcx
    rax = v5635;

    // 0x142aad262: imul rax, r11
    rax = t119;

    // 0x142aad266: add rax, rcx
    rax = v5645;

    // 0x142aad26d: mov rax, qword ptr [rbp - 0xd0]
    rax = v2959;

    // 0x142aad274: sub rax, r9
    rax = t120;

    // 0x142aad277: mov rcx, rsi
    rcx = v5493;

    // 0x142aad27a: or rcx, r8
    rcx = t121;

    // 0x142aad27d: or rcx, r15
    rcx = t122;

    // 0x142aad280: imul rax, rcx
    rax = t123;

    // 0x142aad284: add rax, r9
    rax = t124;

    // 0x142aad298: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2877;

    // 0x142aad2cb: imul rdi, rcx
    rdi = t125;

    // 0x142aad2cf: add r8, rdi
    r8 = t126;

    // 0x142aad2d9: mov rdx, r10
    rdx = v5154;

    // 0x142aad2dc: mov rax, qword ptr [rbp - 0x48]
    rax = v3052;

    // 0x142aad2e0: or rdx, rax
    rdx = v5776;

    // 0x142aad2e3: lea rdi, [r10 + rax]
    rdi = v5776;

    // 0x142aad2e7: mov r8, rdi
    r8 = v5785;

    // 0x142aad2f7: mov r9, rax
    r9 = v5776;

    // 0x142aad2fa: and r9, rdx
    r9 = t127;

    // 0x142aad2fd: and r8, rdx
    r8 = t128;

    // 0x142aad304: shr rax, 0x27
    rax = t129;

    // 0x142aad30b: or ebx, eax
    rbx = t130;

    // 0x142aad310: adc r10d, eax
    r10 = t131;

    // 0x142aad319: sbb r10d, ebx
    r10 = t132;

    // 0x142aad31c: shl r10, 0x27
    r10 = t133;

    // 0x142aad320: or r10, rdi
    r10 = v5880;

    // 0x142aad323: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2985;

    // 0x142aad32a: sub rdx, r10
    rdx = t134;

    // 0x142aad32d: imul rdx, r11
    rdx = t135;

    // 0x142aad331: add rdx, r10
    rdx = t136;

    // 0x142aad361: add r8, qword ptr [rbp - 0x68]
    r8 = v5939;

    // 0x142aad368: imul r8, rcx
    r8 = t137;

    // 0x142aad379: add rcx, r8
    rcx = t138;

    // 0x142aad383: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3013;

    // 0x142aad38a: mov rax, qword ptr [rbp - 0x20]
    rax = v5139;

    // 0x142aad38e: sub rdi, rax
    rdi = v5990;

    // 0x142aad391: imul rdi, r11
    rdi = t139;

    // 0x142aad395: add rdi, rax
    rdi = v6002;

    // 0x142aad398: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3078;

    // 0x142aad3b0: mov r8, qword ptr [rbp - 0x110]
    r8 = v3065;

    // 0x142aad3ca: mov eax, dword ptr [rbp - 0x2c]
    rax = t140;

    // 0x142aad3cd: and al, byte ptr [rbp - 1]
    rax = t141;

    // 0x142aad3d0: movzx eax, al
    rax = t142;

    // 0x142aad3d3: mov edx, dword ptr [rbp - 0x30]
    rdx = t143;

    // 0x142aad3d6: and edx, eax
    rdx = t144;

    // 0x142aad3d8: mov rax, qword ptr [rbp - 0x90]
    rax = v4580;

    // 0x142aad3df: mov rsi, r12
    rsi = v5410;

    // 0x142aad3e4: or edx, esi
    rdx = t145;

    // 0x142aad3e6: and r13b, byte ptr [rbp - 0x28]
    r13 = t146;

    // 0x142aad3ea: and r13b, al
    r13 = t147;

    // 0x142aad3ed: movzx esi, r13b
    rsi = t148;

    // 0x142aad3f1: mov rax, qword ptr [rbp - 0xa0]
    rax = v5035;

    // 0x142aad3f8: and eax, esi
    rax = t149;

    // 0x142aad3fa: or eax, edx
    rax = t150;

    // 0x142aad400: mul rcx
    rax = t151;
    rdx = t152;

    // 0x142aad403: or rdx, r8
    rdx = v6139;

    // 0x142aad406: add rax, qword ptr [rbp - 0xd8]
    rax = t153;

    // 0x142aad40d: adc rdx, qword ptr [rbp - 0xe0]
    rdx = t154;

    // 0x142aad414: mov r12, r14
    r12 = v5545;

    // 0x142aad42c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3091;

    // 0x142aad433: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4490;

    // 0x142aad43a: sub rdx, rsi
    rdx = t155;

    // 0x142aad447: add rdx, rax
    rdx = t156;

    // 0x142aad44a: mov rcx, rdx
    rcx = v6215;

    // 0x142aad44d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4940;

    // 0x142aad451: imul rcx, rdi
    rcx = t157;

    // 0x142aad455: add rsi, rcx
    rsi = t158;

    // 0x142aad458: mov r8, qword ptr [rbp - 0x10]
    r8 = v5156;

    // 0x142aad45c: sub r8, rsi
    r8 = t159;

    // 0x142aad45f: add r8, rax
    r8 = t160;

    // 0x142aad462: sub rdx, rcx
    rdx = t161;

    // 0x142aad465: add rcx, qword ptr [rbp - 0x58]
    rcx = t162;

    // 0x142aad469: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4994;

    // 0x142aad46d: imul r8, rsi
    r8 = v6249;

    // 0x142aad471: sub rdx, r8
    rdx = t163;

    // 0x142aad474: add rcx, r8
    rcx = t164;

    // 0x142aad477: imul rdx, r15
    rdx = t165;

    // 0x142aad47b: add rcx, rdx
    rcx = t166;

    // 0x142aad48f: add rax, qword ptr [rbp - 0xb8]
    rax = t167;

    // 0x142aad4a4: imul rax, rdi
    rax = t168;

    // 0x142aad4a8: add rcx, rax
    rcx = t169;

    // 0x142aad4bc: imul rax, rdi
    rax = t170;

    // 0x142aad4ca: imul rcx, rdi
    rcx = t171;

    // 0x142aad4d8: add rdx, rcx
    rdx = t172;

    // 0x142aad4db: imul rdx, rsi
    rdx = v6375;

    // 0x142aad4df: sub rcx, rdx
    rcx = t173;

    // 0x142aad4ec: add rdi, rcx
    rdi = t174;

    // 0x142aad4ef: imul rdi, r15
    rdi = t175;

    // 0x142aad4f3: add rax, qword ptr [rbp - 0x60]
    rax = t176;

    // 0x142aad4f7: add rax, rdx
    rax = t177;

    // 0x142aad4fa: add rax, rdi
    rax = t178;

    // 0x142aad4fd: add rax, qword ptr [rbp - 0x18]
    rax = t179;

    // 0x142aad50b: add rcx, rax
    rcx = t180;

    // 0x142aad515: pop rbp
    rbp = v2057;

    // 0x140436b70: mov rsp, r12
    rsp = v6166;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5537;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5614;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5649;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5698;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5908;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5971;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6006;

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
    zmm0 = t181;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6299;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6483;

    // 0x14014ff7b: mov rax, rcx
    rax = v6477;

    // 0x14014ff88: mov r10, rsi
    r10 = v6612;

    // 0x14014ff8b: imul r10, r8
    r10 = t182;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6620;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t183;

    // 0x14014ff96: mov rcx, r10
    rcx = v6620;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t184;

    // 0x14014ff9d: shr rbx, cl
    rbx = t185;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6534;

    // 0x14014ffa3: xor rbx, r10
    rbx = t186;

    // 0x14014ffa6: imul rbx, r8
    rbx = t187;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t188;

    // 0x14014ffad: shl rax, 0x30
    rax = t189;

    // 0x14014ffb1: or rax, r9
    rax = t190;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t191;

    // 0x14014ffc9: neg rcx
    rcx = t192;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t193;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t194;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t195;

    // 0x14014fff8: imul rdx, rbx
    rdx = t196;

    // 0x140150003: sub r9, rdx
    r9 = t197;

    // 0x140150006: mov rdx, rax
    rdx = v6676;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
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
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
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
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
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
    *(uint8_t*)0x7fff001feecf = t219;
    *(uint8_t*)0x7fff001feece = t220;
    *(uint8_t*)0x7fff001feecd = t221;
    *(uint8_t*)0x7fff001feecc = t222;
    *(uint8_t*)0x7fff001feecb = t223;
    *(uint8_t*)0x7fff001feeca = t224;
    *(uint8_t*)0x7fff001feec9 = t225;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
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
    *(uint8_t*)0x7fff001fef2f = t233;
    *(uint8_t*)0x7fff001fef2e = t234;
    *(uint8_t*)0x7fff001fef2d = t235;
    *(uint8_t*)0x7fff001fef2c = t236;
    *(uint8_t*)0x7fff001fef2b = t237;
    *(uint8_t*)0x7fff001fef2a = t238;
    *(uint8_t*)0x7fff001fef29 = t239;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t240;
    *(uint8_t*)0x7fff001fef3e = t241;
    *(uint8_t*)0x7fff001fef3d = t242;
    *(uint8_t*)0x7fff001fef3c = t243;
    *(uint8_t*)0x7fff001fef3b = t244;
    *(uint8_t*)0x7fff001fef3a = t245;
    *(uint8_t*)0x7fff001fef39 = t246;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t247;
    *(uint8_t*)0x7fff001fef46 = t248;
    *(uint8_t*)0x7fff001fef45 = t249;
    *(uint8_t*)0x7fff001fef44 = t250;
    *(uint8_t*)0x7fff001fef43 = t251;
    *(uint8_t*)0x7fff001fef42 = t252;
    *(uint8_t*)0x7fff001fef41 = t253;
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
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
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
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t268;
    *(uint8_t*)0x7fff001fef9e = t269;
    *(uint8_t*)0x7fff001fef9d = t270;
    *(uint8_t*)0x7fff001fef9c = t271;
    *(uint8_t*)0x7fff001fef9b = t272;
    *(uint8_t*)0x7fff001fef9a = t273;
    *(uint8_t*)0x7fff001fef99 = t274;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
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

    // 0x1403b272b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008b4b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008b4c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142aac884: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142aac893: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xa;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x93;
    *(uint8_t*)0x7fff001fedc4 = 0x98;
    *(uint8_t*)0x7fff001fedc3 = 0x5d;
    *(uint8_t*)0x7fff001fedc2 = 0x42;
    *(uint8_t*)0x7fff001fedc1 = 0x6;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x142aac89c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t282;
    *(uint8_t*)0x7fff001fede6 = t283;
    *(uint8_t*)0x7fff001fede5 = t284;
    *(uint8_t*)0x7fff001fede4 = t285;
    *(uint8_t*)0x7fff001fede3 = t286;
    *(uint8_t*)0x7fff001fede2 = t287;
    *(uint8_t*)0x7fff001fede1 = t288;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x142aac8a5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t289;
    *(uint8_t*)0x7fff001fed46 = t290;
    *(uint8_t*)0x7fff001fed45 = t291;
    *(uint8_t*)0x7fff001fed44 = t292;
    *(uint8_t*)0x7fff001fed43 = t293;
    *(uint8_t*)0x7fff001fed42 = t294;
    *(uint8_t*)0x7fff001fed41 = t295;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x142aac8ce: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4b3dd44c92b12aeb;

    // 0x142aac8d1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142aac8e2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4b3dd44c92b12aec;

    // 0x142aac91e: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x142aac926: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t296;
    *(uint8_t*)0x7fff001fed4e = t297;
    *(uint8_t*)0x7fff001fed4d = t298;
    *(uint8_t*)0x7fff001fed4c = t299;
    *(uint8_t*)0x7fff001fed4b = t300;
    *(uint8_t*)0x7fff001fed4a = t301;
    *(uint8_t*)0x7fff001fed49 = t302;
    *(uint64_t*)0x7fff001fed48 = v2944;

    // 0x142aac93c: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t303;
    *(uint8_t*)0x7fff001fed66 = t304;
    *(uint8_t*)0x7fff001fed65 = t305;
    *(uint8_t*)0x7fff001fed64 = t306;
    *(uint8_t*)0x7fff001fed63 = t307;
    *(uint8_t*)0x7fff001fed62 = t308;
    *(uint8_t*)0x7fff001fed61 = t309;
    *(uint64_t*)0x7fff001fed60 = v2959;

    // 0x142aac94a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2972;

    // 0x142aac955: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t310;
    *(uint8_t*)0x7fff001fed3e = t311;
    *(uint8_t*)0x7fff001fed3d = t312;
    *(uint8_t*)0x7fff001fed3c = t313;
    *(uint8_t*)0x7fff001fed3b = t314;
    *(uint8_t*)0x7fff001fed3a = t315;
    *(uint8_t*)0x7fff001fed39 = t316;
    *(uint64_t*)0x7fff001fed38 = v2985;

    // 0x142aac963: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2998;

    // 0x142aac975: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t317;
    *(uint8_t*)0x7fff001fed36 = t318;
    *(uint8_t*)0x7fff001fed35 = t319;
    *(uint8_t*)0x7fff001fed34 = t320;
    *(uint8_t*)0x7fff001fed33 = t321;
    *(uint8_t*)0x7fff001fed32 = t322;
    *(uint8_t*)0x7fff001fed31 = t323;
    *(uint64_t*)0x7fff001fed30 = v3013;

    // 0x142aac983: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
    *(uint64_t*)0x7fff001fee20 = v3026;

    // 0x142aac98e: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t331;
    *(uint8_t*)0x7fff001fed76 = t332;
    *(uint8_t*)0x7fff001fed75 = t333;
    *(uint8_t*)0x7fff001fed74 = t334;
    *(uint8_t*)0x7fff001fed73 = t335;
    *(uint8_t*)0x7fff001fed72 = t336;
    *(uint8_t*)0x7fff001fed71 = t337;
    *(uint64_t*)0x7fff001fed70 = v3039;

    // 0x142aac99c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t338;
    *(uint8_t*)0x7fff001fedee = t339;
    *(uint8_t*)0x7fff001feded = t340;
    *(uint8_t*)0x7fff001fedec = t341;
    *(uint8_t*)0x7fff001fedeb = t342;
    *(uint8_t*)0x7fff001fedea = t343;
    *(uint8_t*)0x7fff001fede9 = t344;
    *(uint64_t*)0x7fff001fede8 = v3052;

    // 0x142aac9a7: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3065;

    // 0x142aac9b5: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3078;

    // 0x142aac9c3: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t345;
    *(uint8_t*)0x7fff001fed1e = t346;
    *(uint8_t*)0x7fff001fed1d = t347;
    *(uint8_t*)0x7fff001fed1c = t348;
    *(uint8_t*)0x7fff001fed1b = t349;
    *(uint8_t*)0x7fff001fed1a = t350;
    *(uint8_t*)0x7fff001fed19 = t351;
    *(uint64_t*)0x7fff001fed18 = v3091;

    // 0x142aac9d4: mov qword ptr [r9 + rsi], r10
    *(uint8_t*)0x7fff001fed07 = t317;
    *(uint8_t*)0x7fff001fed06 = t318;
    *(uint8_t*)0x7fff001fed05 = t319;
    *(uint8_t*)0x7fff001fed04 = t320;
    *(uint8_t*)0x7fff001fed03 = t321;
    *(uint8_t*)0x7fff001fed02 = t322;
    *(uint8_t*)0x7fff001fed01 = t323;
    *(uint64_t*)0x7fff001fed00 = v3013;

    // 0x142aaca0c: mov qword ptr [r9 + rsi], r15
    *(uint8_t*)0x7fff001fed07 = t296;
    *(uint8_t*)0x7fff001fed06 = t297;
    *(uint8_t*)0x7fff001fed05 = t298;
    *(uint8_t*)0x7fff001fed04 = t299;
    *(uint8_t*)0x7fff001fed03 = t300;
    *(uint8_t*)0x7fff001fed02 = t301;
    *(uint8_t*)0x7fff001fed01 = t302;
    *(uint64_t*)0x7fff001fed00 = v2944;

    // 0x142aaca44: mov qword ptr [r9 + rsi], rdi
    *(uint8_t*)0x7fff001fed07 = t352;
    *(uint8_t*)0x7fff001fed06 = t353;
    *(uint8_t*)0x7fff001fed05 = t354;
    *(uint8_t*)0x7fff001fed04 = t355;
    *(uint8_t*)0x7fff001fed03 = t356;
    *(uint8_t*)0x7fff001fed02 = t357;
    *(uint8_t*)0x7fff001fed01 = t358;
    *(uint64_t*)0x7fff001fed00 = v3011;

    // 0x142aaca7c: mov qword ptr [rdi + rsi], rdx
    *(uint64_t*)0x7fff001fed00 = v2909;

    // 0x142aacab4: mov qword ptr [rsi + rdx], r11
    *(uint8_t*)0x7fff001fed07 = t303;
    *(uint8_t*)0x7fff001fed06 = t304;
    *(uint8_t*)0x7fff001fed05 = t305;
    *(uint8_t*)0x7fff001fed04 = t306;
    *(uint8_t*)0x7fff001fed03 = t307;
    *(uint8_t*)0x7fff001fed02 = t308;
    *(uint8_t*)0x7fff001fed01 = t309;
    *(uint64_t*)0x7fff001fed00 = v2959;

    // 0x142aacaec: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed07 = t338;
    *(uint8_t*)0x7fff001fed06 = t339;
    *(uint8_t*)0x7fff001fed05 = t340;
    *(uint8_t*)0x7fff001fed04 = t341;
    *(uint8_t*)0x7fff001fed03 = t342;
    *(uint8_t*)0x7fff001fed02 = t343;
    *(uint8_t*)0x7fff001fed01 = t344;
    *(uint64_t*)0x7fff001fed00 = v3052;

    // 0x142aacb28: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed07 = t359;
    *(uint8_t*)0x7fff001fed06 = t360;
    *(uint8_t*)0x7fff001fed05 = t361;
    *(uint8_t*)0x7fff001fed04 = t362;
    *(uint8_t*)0x7fff001fed03 = t363;
    *(uint8_t*)0x7fff001fed02 = t364;
    *(uint8_t*)0x7fff001fed01 = t365;
    *(uint64_t*)0x7fff001fed00 = v3478;

    // 0x142aacb60: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fed07 = t331;
    *(uint8_t*)0x7fff001fed06 = t332;
    *(uint8_t*)0x7fff001fed05 = t333;
    *(uint8_t*)0x7fff001fed04 = t334;
    *(uint8_t*)0x7fff001fed03 = t335;
    *(uint8_t*)0x7fff001fed02 = t336;
    *(uint8_t*)0x7fff001fed01 = t337;
    *(uint64_t*)0x7fff001fed00 = v3039;

    // 0x142aacbea: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed00 = v3681;

    // 0x142aacc2d: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001fed00 = v3662;

    // 0x142aacc72: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x31;
    *(uint8_t*)0x7fff001fed6e = 0x3f;
    *(uint8_t*)0x7fff001fed6d = 0xe6;
    *(uint8_t*)0x7fff001fed6c = 0x7d;
    *(uint8_t*)0x7fff001fed6b = 0xc;
    *(uint8_t*)0x7fff001fed6a = 0x97;
    *(uint8_t*)0x7fff001fed69 = 0xbf;
    *(uint64_t*)0x7fff001fed68 = v3823;

    // 0x142aacc88: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x4c;
    *(uint8_t*)0x7fff001fed5e = 0x39;
    *(uint8_t*)0x7fff001fed5d = 0xe6;
    *(uint8_t*)0x7fff001fed5c = 0xcf;
    *(uint8_t*)0x7fff001fed5b = 0x81;
    *(uint8_t*)0x7fff001fed5a = 0xc1;
    *(uint8_t*)0x7fff001fed59 = 0x27;
    *(uint64_t*)0x7fff001fed58 = v3850;

    // 0x142aacc93: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v3869;

    // 0x142aacca8: movdqu xmmword ptr [rsi + r11], xmm0
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint8_t*)0x7fff001fed08 = 0xff;
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffff4c39e6cf81c127d8;

    // 0x142aaccff: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4001;

    // 0x142aacd20: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xac;
    *(uint8_t*)0x7fff001fee0e = 0x5;
    *(uint8_t*)0x7fff001fee0d = 0xe9;
    *(uint8_t*)0x7fff001fee0c = 0xb0;
    *(uint8_t*)0x7fff001fee0b = 0xc5;
    *(uint8_t*)0x7fff001fee0a = 0xee;
    *(uint8_t*)0x7fff001fee09 = 0xe8;
    *(uint64_t*)0x7fff001fee08 = v4039;

    // 0x142aacd47: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4087;

    // 0x142aacd71: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4137;

    // 0x142aacdc3: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2877;

    // 0x142aacdd0: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xc3;
    *(uint8_t*)0x7fff001fed9e = 0xc0;
    *(uint8_t*)0x7fff001fed9d = 0xdb;
    *(uint8_t*)0x7fff001fed9c = 0xd0;
    *(uint8_t*)0x7fff001fed9b = 0xaf;
    *(uint8_t*)0x7fff001fed9a = 0x2d;
    *(uint8_t*)0x7fff001fed99 = 0x67;
    *(uint64_t*)0x7fff001fed98 = v4244;

    // 0x142aace04: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x14;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v4312;

    // 0x142aacea3: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x91;
    *(uint8_t*)0x7fff001fedbe = 0x14;
    *(uint8_t*)0x7fff001fedbd = 0x93;
    *(uint8_t*)0x7fff001fedbc = 0x32;
    *(uint8_t*)0x7fff001fedbb = 0x15;
    *(uint8_t*)0x7fff001fedba = 0xdb;
    *(uint8_t*)0x7fff001fedb9 = 0x1e;
    *(uint64_t*)0x7fff001fedb8 = v2833;

    // 0x142aacea7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe5;
    *(uint8_t*)0x7fff001fed86 = 0xcd;
    *(uint8_t*)0x7fff001fed85 = 0x31;
    *(uint8_t*)0x7fff001fed84 = 0x86;
    *(uint8_t*)0x7fff001fed83 = 0x33;
    *(uint8_t*)0x7fff001fed82 = 0x43;
    *(uint8_t*)0x7fff001fed81 = 0x93;
    *(uint64_t*)0x7fff001fed80 = v4490;

    // 0x142aacebb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xb3;
    *(uint8_t*)0x7fff001fedde = 0xd6;
    *(uint8_t*)0x7fff001feddd = 0x9;
    *(uint8_t*)0x7fff001feddc = 0x2f;
    *(uint8_t*)0x7fff001feddb = 0x7e;
    *(uint8_t*)0x7fff001fedda = 0x40;
    *(uint8_t*)0x7fff001fedd9 = 0xd7;
    *(uint64_t*)0x7fff001fedd8 = v4521;

    // 0x142aacec7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4542;

    // 0x142aaced3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4559;

    // 0x142aacee4: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t366;
    *(uint8_t*)0x7fff001fed7e = t367;
    *(uint8_t*)0x7fff001fed7d = t368;
    *(uint8_t*)0x7fff001fed7c = t369;
    *(uint8_t*)0x7fff001fed7b = t370;
    *(uint8_t*)0x7fff001fed7a = t371;
    *(uint8_t*)0x7fff001fed79 = t372;
    *(uint64_t*)0x7fff001fed78 = v4582;

    // 0x142aacf05: cmp r11, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x142aacf0c: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t374;
    *(uint8_t*)0x7fff001fee2f = t374;

    // 0x142aacf4b: cmp r11, rcx
    *(bytes<0>*)<sym> = t375;

    // 0x142aacf51: mov r9d, eax
    *(bytes<0>*)<sym> = t376;

    // 0x142aacf54: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = t377;
    *(uint32_t*)0x7fff001fee00 = t376;

    // 0x142aacf95: cmp r11, rax
    *(bytes<0>*)<sym> = t378;

    // 0x142aacf9b: mov r9d, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x142aacf9e: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t380;
    *(uint32_t*)0x7fff001fee04 = t379;

    // 0x142aacfd8: mov qword ptr [rcx + r15], r13
    *(uint64_t*)0x7fff001fed00 = v4858;

    // 0x142aad012: movzx ecx, sil
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x142aad016: and ecx, r9d
    *(bytes<0>*)<sym> = t383;

    // 0x142aad019: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t384;
    *(uint8_t*)0x7fff001fedfe = t385;
    *(uint8_t*)0x7fff001fedfd = t386;
    *(uint8_t*)0x7fff001fedfc = t387;
    *(uint8_t*)0x7fff001fedfb = t388;
    *(uint8_t*)0x7fff001fedfa = t389;
    *(uint8_t*)0x7fff001fedf9 = t390;
    *(uint64_t*)0x7fff001fedf8 = v4940;

    // 0x142aad024: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4580;

    // 0x142aad041: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4994;

    // 0x142aad059: cmp rax, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x142aad060: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5035;

    // 0x142aad0a1: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x7fff001fed07 = 0xac;
    *(uint8_t*)0x7fff001fed06 = 0x5;
    *(uint8_t*)0x7fff001fed05 = 0xe9;
    *(uint8_t*)0x7fff001fed04 = 0xb0;
    *(uint8_t*)0x7fff001fed03 = 0xc5;
    *(uint8_t*)0x7fff001fed02 = 0xee;
    *(uint8_t*)0x7fff001fed01 = 0xe8;
    *(uint64_t*)0x7fff001fed00 = v5092;

    // 0x142aad0b9: cmp r15, rax
    *(bytes<0>*)<sym> = t392;

    // 0x142aad0cb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5139;

    // 0x142aad0db: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5156;

    // 0x142aad127: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5221;

    // 0x142aad132: mov ebx, r12d
    *(bytes<0>*)<sym> = t393;

    // 0x142aad14b: cmp r8, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x142aad1a8: movzx r15d, bl
    *(bytes<0>*)<sym> = t395;
    *(bytes<0>*)<sym> = t396;

    // 0x142aad1ac: and r15d, r13d
    *(bytes<0>*)<sym> = t397;

    // 0x142aad1cc: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t398;
    *(uint8_t*)0x7fff001fee1e = t399;
    *(uint8_t*)0x7fff001fee1d = t400;
    *(uint8_t*)0x7fff001fee1c = t401;
    *(uint8_t*)0x7fff001fee1b = t402;
    *(uint8_t*)0x7fff001fee1a = t403;
    *(uint8_t*)0x7fff001fee19 = t404;
    *(uint64_t*)0x7fff001fee18 = v5444;

    // 0x142aad21c: mov qword ptr [r14], r11
    *(uint8_t*)0x7fff001fee47 = t398;
    *(uint8_t*)0x7fff001fee46 = t399;
    *(uint8_t*)0x7fff001fee45 = t400;
    *(uint8_t*)0x7fff001fee44 = t401;
    *(uint8_t*)0x7fff001fee43 = t402;
    *(uint8_t*)0x7fff001fee42 = t403;
    *(uint8_t*)0x7fff001fee41 = t404;
    *(uint64_t*)0x7fff001fee40 = v5444;

    // 0x142aad21f: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
    *(uint64_t*)0x7fff001fee48 = v5537;

    // 0x142aad251: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t412;
    *(uint8_t*)0x7fff001fee76 = t413;
    *(uint8_t*)0x7fff001fee75 = t414;
    *(uint8_t*)0x7fff001fee74 = t415;
    *(uint8_t*)0x7fff001fee73 = t416;
    *(uint8_t*)0x7fff001fee72 = t417;
    *(uint8_t*)0x7fff001fee71 = t418;
    *(uint64_t*)0x7fff001fee70 = v5614;

    // 0x142aad269: mov qword ptr [r14 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t419;
    *(uint8_t*)0x7fff001fee96 = t420;
    *(uint8_t*)0x7fff001fee95 = t421;
    *(uint8_t*)0x7fff001fee94 = t422;
    *(uint8_t*)0x7fff001fee93 = t423;
    *(uint8_t*)0x7fff001fee92 = t424;
    *(uint8_t*)0x7fff001fee91 = t425;
    *(uint64_t*)0x7fff001fee90 = v5649;

    // 0x142aad287: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t426;
    *(uint8_t*)0x7fff001feece = t427;
    *(uint8_t*)0x7fff001feecd = t428;
    *(uint8_t*)0x7fff001feecc = t429;
    *(uint8_t*)0x7fff001feecb = t430;
    *(uint8_t*)0x7fff001feeca = t431;
    *(uint8_t*)0x7fff001feec9 = t432;
    *(uint64_t*)0x7fff001feec8 = v5698;

    // 0x142aad2d2: mov qword ptr [r14 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t433;
    *(uint8_t*)0x7fff001feeee = t434;
    *(uint8_t*)0x7fff001feeed = t435;
    *(uint8_t*)0x7fff001feeec = t436;
    *(uint8_t*)0x7fff001feeeb = t437;
    *(uint8_t*)0x7fff001feeea = t438;
    *(uint8_t*)0x7fff001feee9 = t439;
    *(uint64_t*)0x7fff001feee8 = v5755;

    // 0x142aad30b: or ebx, eax
    *(bytes<0>*)<sym> = t440;

    // 0x142aad30d: cmp r8, r9
    *(bytes<0>*)<sym> = t441;

    // 0x142aad310: adc r10d, eax
    *(bytes<0>*)<sym> = t442;

    // 0x142aad316: cmp r8, rdi
    *(bytes<0>*)<sym> = v5808;

    // 0x142aad319: sbb r10d, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x142aad334: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t444;
    *(uint8_t*)0x7fff001fef2e = t445;
    *(uint8_t*)0x7fff001fef2d = t446;
    *(uint8_t*)0x7fff001fef2c = t447;
    *(uint8_t*)0x7fff001fef2b = t448;
    *(uint8_t*)0x7fff001fef2a = t449;
    *(uint8_t*)0x7fff001fef29 = t450;
    *(uint64_t*)0x7fff001fef28 = v5908;

    // 0x142aad37c: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t451;
    *(uint8_t*)0x7fff001fef36 = t452;
    *(uint8_t*)0x7fff001fef35 = t453;
    *(uint8_t*)0x7fff001fef34 = t454;
    *(uint8_t*)0x7fff001fef33 = t455;
    *(uint8_t*)0x7fff001fef32 = t456;
    *(uint8_t*)0x7fff001fef31 = t457;
    *(uint64_t*)0x7fff001fef30 = v5971;

    // 0x142aad3ca: mov eax, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t379;

    // 0x142aad3d0: movzx eax, al
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x142aad3d3: mov edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t376;

    // 0x142aad3d6: and edx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x142aad3e4: or edx, esi
    *(bytes<0>*)<sym> = t461;

    // 0x142aad3ed: movzx esi, r13b
    *(bytes<0>*)<sym> = t462;
    *(bytes<0>*)<sym> = t463;

    // 0x142aad3f8: and eax, esi
    *(bytes<0>*)<sym> = t464;

    // 0x142aad3fa: or eax, edx
    *(bytes<0>*)<sym> = t465;

    // 0x142aad417: mov qword ptr [r14 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t466;
    *(uint8_t*)0x7fff001fef46 = t467;
    *(uint8_t*)0x7fff001fef45 = t468;
    *(uint8_t*)0x7fff001fef44 = t469;
    *(uint8_t*)0x7fff001fef43 = t470;
    *(uint8_t*)0x7fff001fef42 = t471;
    *(uint8_t*)0x7fff001fef41 = t472;
    *(uint64_t*)0x7fff001fef40 = v6006;

    // 0x142aad41e: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t473;
    *(uint8_t*)0x7fff001fefae = t474;
    *(uint8_t*)0x7fff001fefad = t475;
    *(uint8_t*)0x7fff001fefac = t476;
    *(uint8_t*)0x7fff001fefab = t477;
    *(uint8_t*)0x7fff001fefaa = t478;
    *(uint8_t*)0x7fff001fefa9 = t479;
    *(uint64_t*)0x7fff001fefa8 = v6158;

    // 0x142aad425: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t480;
    *(uint8_t*)0x7fff001fefa6 = t481;
    *(uint8_t*)0x7fff001fefa5 = t482;
    *(uint8_t*)0x7fff001fefa4 = t483;
    *(uint8_t*)0x7fff001fefa3 = t484;
    *(uint8_t*)0x7fff001fefa2 = t485;
    *(uint8_t*)0x7fff001fefa1 = t486;
    *(uint64_t*)0x7fff001fefa0 = v6150;

    // 0x142aad47e: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v6299;

    // 0x142aad4ab: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t494;
    *(uint8_t*)0x7fff001fefde = t495;
    *(uint8_t*)0x7fff001fefdd = t496;
    *(uint8_t*)0x7fff001fefdc = t497;
    *(uint8_t*)0x7fff001fefdb = t498;
    *(uint8_t*)0x7fff001fefda = t499;
    *(uint8_t*)0x7fff001fefd9 = t500;
    *(uint64_t*)0x7fff001fefd8 = v6342;

    // 0x140436b73: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x140436b78;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t501;

    // 0x140436b80: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x140436b84;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t502;
    *(uint8_t*)0x7fff001feff6 = t503;
    *(uint8_t*)0x7fff001feff5 = t504;
    *(uint8_t*)0x7fff001feff4 = t505;
    *(uint8_t*)0x7fff001feff3 = t506;
    *(uint8_t*)0x7fff001feff2 = t507;
    *(uint8_t*)0x7fff001feff1 = t508;
    *(uint64_t*)0x7fff001feff0 = v6489;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t509;
    *(uint8_t*)0x7fff001fefee = t510;
    *(uint8_t*)0x7fff001fefed = t511;
    *(uint8_t*)0x7fff001fefec = t512;
    *(uint8_t*)0x7fff001fefeb = t513;
    *(uint8_t*)0x7fff001fefea = t514;
    *(uint8_t*)0x7fff001fefe9 = t515;
    *(uint64_t*)0x7fff001fefe8 = v6497;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t516;
    *(uint8_t*)0x7fff001fefe6 = t517;
    *(uint8_t*)0x7fff001fefe5 = t518;
    *(uint8_t*)0x7fff001fefe4 = t519;
    *(uint8_t*)0x7fff001fefe3 = t520;
    *(uint8_t*)0x7fff001fefe2 = t521;
    *(uint8_t*)0x7fff001fefe1 = t522;
    *(uint64_t*)0x7fff001fefe0 = v6529;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t523;
    *(uint8_t*)0x7fff001fefde = t524;
    *(uint8_t*)0x7fff001fefdd = t525;
    *(uint8_t*)0x7fff001fefdc = t526;
    *(uint8_t*)0x7fff001fefdb = t527;
    *(uint8_t*)0x7fff001fefda = t528;
    *(uint8_t*)0x7fff001fefd9 = t529;
    *(uint64_t*)0x7fff001fefd8 = v6527;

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
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;
```
