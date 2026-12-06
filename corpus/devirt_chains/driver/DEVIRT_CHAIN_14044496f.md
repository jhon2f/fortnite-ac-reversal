# Devirtualized pseudocode — chain driver_14044496f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044496f` |
| seed | `0x67fb30f1c1ce6a3f` |
| insns_emulated | `3814` |
| expected_insns | `1120` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a58` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1103 |
| raw mem_writes | 6391 |
| stmts after lifting | 2388 |
| constant-only writes before fold | 1230 |
| constant-only writes after fold  | 1230 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 619 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a5a
```

## CSE common sub-expressions

```
    t1 = (v4083 * v2053)
    t2 = (v4193 + v4095)
    t3 = (v4570 ^ v4566)
    t4 = (v4572 * v4566)
    t5 = (v4583 >> 0x3c)
    t6 = (v4592 >> 0x20)
    t7 = (v4594 >> (zext<64>(extract<7:0>(v4585)) & 0x3f))
    t8 = (v4610 ^ v4608)
    t9 = (v4614 * v4608)
   t10 = (v4625 >> 0x3c)
   t11 = (v4634 >> 0x20)
   t12 = (v4636 >> (zext<64>(extract<7:0>(v4627)) & 0x3f))
   t13 = (v4601 ^ v4579)
   t14 = (v4650 * v4566)
   t15 = (v4643 ^ v4621)
   t16 = (v4661 * v4608)
   t17 = (v4668 ^ v4657)
   t18 = (v4679 + v4672)
   t19 = (v4691 ^ v4689)
   t20 = (v4693 * v4689)
   t21 = (v4704 >> 0x3c)
   t22 = (v4713 >> 0x20)
   t23 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t24 = (v4722 ^ v4700)
   t25 = (v4729 * v4689)
   t26 = (v4736 ^ v4657)
   t27 = (v4747 ^ v4740)
   t28 = (v4758 ^ v4756)
   t29 = (v4760 * v4756)
   t30 = (v4771 >> 0x3c)
   t31 = (v4780 >> 0x20)
   t32 = (v4782 >> (zext<64>(extract<7:0>(v4773)) & 0x3f))
   t33 = (v4789 ^ v4767)
   t34 = (v4796 * v4756)
   t35 = (v4803 ^ v4657)
   t36 = (v4814 ^ v4807)
   t37 = (v4816 | v4749)
   t38 = concat(0x0, ((v4835 == 1) ? 0x1 : 0x0))
   t39 = (v4852 ^ v4850)
   t40 = (v4854 * v4850)
   t41 = (v4865 >> 0x3c)
   t42 = (v4874 >> 0x20)
   t43 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t44 = (v4883 ^ v4861)
   t45 = (v4894 * v4850)
   t46 = (v4901 ^ v4657)
   t47 = (v4912 ^ v4905)
   t48 = concat(0x0, ((v4919 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4936)
   t50 = (v4681 * v4937)
   t51 = (v4959 - v4955)
   t52 = (v4990 - v4973)
   t53 = zext<?>(v5030)
   t54 = zext<?>(v5033)
   t55 = (v5072 >> 0x1a)
   t56 = concat(0x0, (((~(v5090) & ~(v5094)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v5098)
   t58 = zext<?>(v5115)
   t59 = (v5107 << 0x1a)
   t60 = (v5034 | v5123)
   t61 = (v5028 >> 0x34)
   t62 = zext<?>(v5153)
   t63 = concat(0x0, (((~(v5171) & ~(v5175)) == 1) ? 0x1 : 0x0))
   t64 = concat(0x0, ((v5191 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v5195)
   t66 = zext<?>(v5203)
   t67 = zext<?>(v5211)
   t68 = (v5220 & v5130)
   t69 = (v5212 << 0x34)
   t70 = (v5222 | v5229)
   t71 = (v5245 ^ v5243)
   t72 = (v5249 * v5243)
   t73 = (v5260 >> 0x3c)
   t74 = (v5269 >> 0x20)
   t75 = (v5271 >> (zext<64>(extract<7:0>(v5262)) & 0x3f))
   t76 = (v5278 ^ v5256)
   t77 = (v5285 * v5243)
   t78 = (v5236 ^ v5296)
   t79 = (v5298 * v5296)
   t80 = (v5309 >> 0x3c)
   t81 = (v5318 >> 0x20)
   t82 = (v5320 >> (zext<64>(extract<7:0>(v5311)) & 0x3f))
   t83 = (v5327 ^ v5305)
   t84 = (v5334 * v5296)
   t85 = (v5292 ^ v5341)
   t86 = (v5354 ^ v5352)
   t87 = (v5358 * v5352)
   t88 = (v5369 >> 0x3c)
   t89 = (v5378 >> 0x20)
   t90 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
   t91 = (v5394 ^ v5345)
   t92 = (v5387 ^ v5365)
   t93 = (v5403 * v5352)
   t94 = (v5410 ^ v5341)
   t95 = (v5421 ^ v5414)
   t96 = (v5423 | v5396)
   t97 = concat(extract<63:8>(v5430), ((v5435 == 1) ? 0x1 : 0x0))
   t98 = (v5441 ^ v5439)
   t99 = (v5454 * v5439)
  t100 = (v5465 >> 0x3c)
  t101 = (v5474 >> 0x20)
  t102 = (v5476 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
  t103 = (v5483 ^ v5461)
  t104 = (v5503 * v5439)
  t105 = concat(extract<63:8>(v5430), 0x0)
  t106 = (v5510 ^ v5341)
  t107 = concat(0x0, ((v5538 == 1) ? 0x1 : 0x0))
  t108 = (v5568 ^ v5566)
  t109 = (v5570 * v5566)
  t110 = (v5581 >> 0x3c)
  t111 = (v5590 >> 0x20)
  t112 = (v5592 >> (zext<64>(extract<7:0>(v5583)) & 0x3f))
  t113 = (v5599 ^ v5577)
  t114 = (v5606 * v5566)
  t115 = (v5613 ^ v5341)
  t116 = (v5635 - v4973)
  t117 = (v5653 + v5645)
  t118 = (v5667 ^ v5663)
  t119 = (v5669 * v5663)
  t120 = (v5680 >> 0x3c)
  t121 = (v5689 >> 0x20)
  t122 = (v5691 >> (zext<64>(extract<7:0>(v5682)) & 0x3f))
  t123 = (v5707 ^ v5705)
  t124 = (v5709 * v5705)
  t125 = (v5720 >> 0x3c)
  t126 = (v5729 >> 0x20)
  t127 = (v5731 >> (zext<64>(extract<7:0>(v5722)) & 0x3f))
  t128 = (v5698 ^ v5676)
  t129 = (v5745 * v5663)
  t130 = (v5738 ^ v5716)
  t131 = (v5756 * v5705)
  t132 = (v5752 ^ v5763)
  t133 = (v5774 ^ v5767)
  t134 = (v5785 ^ v5783)
  t135 = (v5787 * v5783)
  t136 = (v5798 >> 0x3c)
  t137 = (v5807 >> 0x20)
  t138 = (v5809 >> (zext<64>(extract<7:0>(v5800)) & 0x3f))
  t139 = (v5816 ^ v5794)
  t140 = (v5823 * v5783)
  t141 = (v5830 ^ v5763)
  t142 = (v5841 ^ v5834)
  t143 = (v5852 ^ v5850)
  t144 = (v5854 * v5850)
  t145 = (v5865 >> 0x3c)
  t146 = (v5874 >> 0x20)
  t147 = (v5876 >> (zext<64>(extract<7:0>(v5867)) & 0x3f))
  t148 = (v5843 | v5776)
  t149 = (v5883 ^ v5861)
  t150 = (v5897 * v5850)
  t151 = (v5904 ^ v5763)
  t152 = (v5915 ^ v5908)
  t153 = (v5917 | v5890)
  t154 = concat(0x0, ((v5933 == 1) ? 0x1 : 0x0))
  t155 = (v5961 ^ v5959)
  t156 = (v5963 * v5959)
  t157 = (v5974 >> 0x3c)
  t158 = (v5983 >> 0x20)
  t159 = (v5985 >> (zext<64>(extract<7:0>(v5976)) & 0x3f))
  t160 = (v5992 ^ v5970)
  t161 = (v5999 * v5959)
  t162 = (v6006 ^ v5763)
  t163 = (v6010 - v4973)
  t164 = (v6041 + v6033)
  t165 = (v6055 ^ v6051)
  t166 = (v6057 * v6051)
  t167 = (v6068 >> 0x3c)
  t168 = (v6077 >> 0x20)
  t169 = (v6079 >> (zext<64>(extract<7:0>(v6070)) & 0x3f))
  t170 = (v6086 ^ v6064)
  t171 = (v6102 ^ v6100)
  t172 = (v6106 * v6100)
  t173 = (v6117 >> 0x3c)
  t174 = (v6126 >> 0x20)
  t175 = (v6128 >> (zext<64>(extract<7:0>(v6119)) & 0x3f))
  t176 = (v6093 * v6051)
  t177 = (v6135 ^ v6113)
  t178 = (v6146 * v6100)
  t179 = (v6142 ^ v6153)
  t180 = (v6166 ^ v6164)
  t181 = (v6168 * v6164)
  t182 = (v6179 >> 0x3c)
  t183 = (v6188 >> 0x20)
  t184 = (v6190 >> (zext<64>(extract<7:0>(v6181)) & 0x3f))
  t185 = (v6204 ^ v6157)
  t186 = (v6197 ^ v6175)
  t187 = (v6213 * v6164)
  t188 = (v6220 ^ v6153)
  t189 = (v6231 ^ v6224)
  t190 = (v6233 | v6206)
  t191 = (v6249 ^ v6247)
  t192 = (v6251 * v6247)
  t193 = (v6262 >> 0x3c)
  t194 = (v6271 >> 0x20)
  t195 = (v6273 >> (zext<64>(extract<7:0>(v6264)) & 0x3f))
  t196 = (v6280 ^ v6258)
  t197 = (v6287 * v6247)
  t198 = (v6294 ^ v6153)
  t199 = (v6305 ^ v6298)
  t200 = (v6349 - v6341)
  t201 = (v6307 | v6240)
  t202 = concat(0x0, ((v6381 == 1) ? 0x1 : 0x0))
  t203 = (v6396 ^ v6394)
  t204 = (v6398 * v6394)
  t205 = (v6409 >> 0x3c)
  t206 = (v6418 >> 0x20)
  t207 = (v6420 >> (zext<64>(extract<7:0>(v6411)) & 0x3f))
  t208 = (v6427 ^ v6405)
  t209 = (v6434 * v6394)
  t210 = (v6441 ^ v6153)
  t211 = (v6463 - v4973)
  t212 = (v6505 + v6497)
  t213 = (v6341 + v4248)
  t214 = (v6531 + v6523)
  t215 = (v6746 * v6740)
  t216 = (v7023 - v7025)
  t217 = (v7027 * v7035)
  t218 = (v7042 + v7025)
  t219 = zext<?>(v7163)
  t220 = zext<?>(v7171)
  t221 = zext<?>(v7195)
  t222 = (v7212 >> 0x1b)
  t223 = zext<?>(v7239)
  t224 = zext<?>(v7242)
  t225 = concat(0x0, (((~(v7259) & ~(v7263)) == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, (((~(v7276) & ~(v7280)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v7284)
  t228 = zext<?>(v7295)
  t229 = zext<?>(v7303)
  t230 = zext<?>(v7312)
  t231 = zext<?>(v7321)
  t232 = (v7313 << 0x1b)
  t233 = (v7161 >> 0x36)
  t234 = zext<?>(v7359)
  t235 = concat(0x0, (((~(v7376) & ~(v7380)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7384)
  t237 = concat(0x0, ((v7405 == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v7409)
  t239 = zext<?>(v7417)
  t240 = concat(0x0, (((~(v7434) & ~(v7438)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7442)
  t242 = zext<?>(v7451)
  t243 = concat(0x0, ((v7472 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v7476)
  t245 = zext<?>(v7484)
  t246 = zext<?>(v7492)
  t247 = zext<?>(v7501)
  t248 = zext<?>(v7510)
  t249 = zext<?>(v7519)
  t250 = (v7336 & v7528)
  t251 = (v7520 << 0x36)
  t252 = (v7530 | v7537)
  t253 = (v7551 - v7544)
  t254 = (v7553 * v7035)
  t255 = (v7561 + v7544)
  t256 = (v7647 * v7661)
  t257 = (v7676 ^ v7672)
  t258 = (v7678 * v7672)
  t259 = (v7689 >> 0x3c)
  t260 = (v7698 >> 0x20)
  t261 = (v7700 >> (zext<64>(extract<7:0>(v7691)) & 0x3f))
  t262 = (v7668 + v7621)
  t263 = (v7674 ^ v7722)
  t264 = (v7724 * v7722)
  t265 = (v7735 >> 0x3c)
  t266 = (v7744 >> 0x20)
  t267 = (v7746 >> (zext<64>(extract<7:0>(v7737)) & 0x3f))
  t268 = (v7707 ^ v7685)
  t269 = (v7760 * v7672)
  t270 = (v7753 ^ v7731)
  t271 = (v7771 * v7722)
  t272 = (v7778 ^ v7767)
  t273 = (v7789 ^ v7782)
  t274 = (v7798 * v7791)
  t275 = -(v7714)
  t276 = (v7800 - v7714)
  t277 = (v7840 + v7832)
  t278 = (v7910 | v4830)
  t279 = concat(extract<63:8>(v7912), ((v7917 == 0) ? 0x1 : 0x0))
  t280 = concat(0xeef7b7bfddffdf, (0x1 & ((v7917 == 0) ? 0x1 : 0x0)))
  t281 = zext<?>(v8039)
  t282 = zext<?>(v8042)
  t283 = (v8057 * v7902)
  t284 = (v8068 - v8064)
  t285 = (v8064 + v3315)
  t286 = (v8134 * v7659)
  t287 = (v8136 + v8140)
  t288 = (v8150 + v6445)
  t289 = (v8188 + v8180)
  t290 = (v8251 + v5617)
  t291 = (v8294 * v7659)
  t292 = (v8296 + v8300)
  t293 = (v8316 + v8308)
  t294 = (v8300 + v8330)
  t295 = (v8358 + v8350)
  t296 = (v8380 + v8372)
  t297 = (v8434 + v8426)
  t298 = (v8436 + v7964)
  t299 = (v8618 * v8616)
  t300 = (v8624 >> 0x20)
  t301 = (v8633 >> 0x3c)
  t302 = (v8626 >> (zext<64>(extract<7:0>(v8635)) & 0x3f))
  t303 = (v8642 ^ v8620)
  t304 = (v8651 * v8616)
  t305 = (v8658 ^ v8612)
  t306 = (v8683 * v8662)
  t307 = -(v8685)
  t308 = (v8701 * v8662)
  t309 = (v8707 ^ v8612)
  t310 = (v8709 ^ v8703)
  t311 = (v8723 * v8662)
  t312 = (v8729 - v8725)
  t313 = extract<63:56>(v2048)
  t314 = extract<55:48>(v2048)
  t315 = extract<47:40>(v2048)
  t316 = extract<39:32>(v2048)
  t317 = extract<31:24>(v2048)
  t318 = extract<23:16>(v2048)
  t319 = extract<15:8>(v2048)
  t320 = extract<63:56>(v2050)
  t321 = extract<55:48>(v2050)
  t322 = extract<47:40>(v2050)
  t323 = extract<39:32>(v2050)
  t324 = extract<31:24>(v2050)
  t325 = extract<23:16>(v2050)
  t326 = extract<15:8>(v2050)
  t327 = extract<63:56>(v2054)
  t328 = extract<55:48>(v2054)
  t329 = extract<47:40>(v2054)
  t330 = extract<39:32>(v2054)
  t331 = extract<31:24>(v2054)
  t332 = extract<23:16>(v2054)
  t333 = extract<15:8>(v2054)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2056)
  t342 = extract<55:48>(v2056)
  t343 = extract<47:40>(v2056)
  t344 = extract<39:32>(v2056)
  t345 = extract<31:24>(v2056)
  t346 = extract<23:16>(v2056)
  t347 = extract<15:8>(v2056)
  t348 = extract<63:56>(v2051)
  t349 = extract<55:48>(v2051)
  t350 = extract<47:40>(v2051)
  t351 = extract<39:32>(v2051)
  t352 = extract<31:24>(v2051)
  t353 = extract<23:16>(v2051)
  t354 = extract<15:8>(v2051)
  t355 = extract<63:56>(v2053)
  t356 = extract<55:48>(v2053)
  t357 = extract<47:40>(v2053)
  t358 = extract<39:32>(v2053)
  t359 = extract<31:24>(v2053)
  t360 = extract<23:16>(v2053)
  t361 = extract<15:8>(v2053)
  t362 = extract<63:56>(v2055)
  t363 = extract<55:48>(v2055)
  t364 = extract<47:40>(v2055)
  t365 = extract<39:32>(v2055)
  t366 = extract<31:24>(v2055)
  t367 = extract<23:16>(v2055)
  t368 = extract<15:8>(v2055)
  t369 = extract<63:56>(v2057)
  t370 = extract<55:48>(v2057)
  t371 = extract<47:40>(v2057)
  t372 = extract<39:32>(v2057)
  t373 = extract<31:24>(v2057)
  t374 = extract<23:16>(v2057)
  t375 = extract<15:8>(v2057)
  t376 = extract<63:56>(v2403)
  t377 = extract<55:48>(v2403)
  t378 = extract<47:40>(v2403)
  t379 = extract<39:32>(v2403)
  t380 = extract<31:24>(v2403)
  t381 = extract<23:16>(v2403)
  t382 = extract<15:8>(v2403)
  t383 = extract<63:56>(v2059)
  t384 = extract<55:48>(v2059)
  t385 = extract<47:40>(v2059)
  t386 = extract<39:32>(v2059)
  t387 = extract<31:24>(v2059)
  t388 = extract<23:16>(v2059)
  t389 = extract<15:8>(v2059)
  t390 = extract<63:56>(v2049)
  t391 = extract<55:48>(v2049)
  t392 = extract<47:40>(v2049)
  t393 = extract<39:32>(v2049)
  t394 = extract<31:24>(v2049)
  t395 = extract<23:16>(v2049)
  t396 = extract<15:8>(v2049)
  t397 = extract<63:56>(v4178)
  t398 = extract<55:48>(v4178)
  t399 = extract<47:40>(v4178)
  t400 = extract<39:32>(v4178)
  t401 = extract<31:24>(v4178)
  t402 = extract<23:16>(v4178)
  t403 = extract<15:8>(v4178)
  t404 = extract<63:56>(v4195)
  t405 = extract<55:48>(v4195)
  t406 = extract<47:40>(v4195)
  t407 = extract<39:32>(v4195)
  t408 = extract<31:24>(v4195)
  t409 = extract<23:16>(v4195)
  t410 = extract<15:8>(v4195)
  t411 = extract<63:56>(v4261)
  t412 = extract<55:48>(v4261)
  t413 = extract<47:40>(v4261)
  t414 = extract<39:32>(v4261)
  t415 = extract<31:24>(v4261)
  t416 = extract<23:16>(v4261)
  t417 = extract<15:8>(v4261)
  t418 = extract<63:56>(v4274)
  t419 = extract<55:48>(v4274)
  t420 = extract<47:40>(v4274)
  t421 = extract<39:32>(v4274)
  t422 = extract<31:24>(v4274)
  t423 = extract<23:16>(v4274)
  t424 = extract<15:8>(v4274)
  t425 = extract<63:56>(v4287)
  t426 = extract<55:48>(v4287)
  t427 = extract<47:40>(v4287)
  t428 = extract<39:32>(v4287)
  t429 = extract<31:24>(v4287)
  t430 = extract<23:16>(v4287)
  t431 = extract<15:8>(v4287)
  t432 = extract<63:56>(v4300)
  t433 = extract<55:48>(v4300)
  t434 = extract<47:40>(v4300)
  t435 = extract<39:32>(v4300)
  t436 = extract<31:24>(v4300)
  t437 = extract<23:16>(v4300)
  t438 = extract<15:8>(v4300)
  t439 = extract<63:56>(v4315)
  t440 = extract<55:48>(v4315)
  t441 = extract<47:40>(v4315)
  t442 = extract<39:32>(v4315)
  t443 = extract<31:24>(v4315)
  t444 = extract<23:16>(v4315)
  t445 = extract<15:8>(v4315)
  t446 = extract<63:56>(v4328)
  t447 = extract<55:48>(v4328)
  t448 = extract<47:40>(v4328)
  t449 = extract<39:32>(v4328)
  t450 = extract<31:24>(v4328)
  t451 = extract<23:16>(v4328)
  t452 = extract<15:8>(v4328)
  t453 = extract<63:56>(v4830)
  t454 = extract<55:48>(v4830)
  t455 = extract<47:40>(v4830)
  t456 = extract<39:32>(v4830)
  t457 = extract<31:24>(v4830)
  t458 = extract<23:16>(v4830)
  t459 = extract<15:8>(v4830)
  t460 = extract<63:56>(v4914)
  t461 = extract<55:48>(v4914)
  t462 = extract<47:40>(v4914)
  t463 = extract<39:32>(v4914)
  t464 = extract<31:24>(v4914)
  t465 = extract<23:16>(v4914)
  t466 = extract<15:8>(v4914)
  t467 = (extract<31:0>(v4934) & extract<31:0>(v4848))
  t468 = extract<63:56>(v4937)
  t469 = extract<55:48>(v4937)
  t470 = extract<47:40>(v4937)
  t471 = extract<39:32>(v4937)
  t472 = extract<31:24>(v4936)
  t473 = extract<23:16>(v4936)
  t474 = extract<15:8>(v4936)
  t475 = extract<31:0>(v5028)
  t476 = (v5030 & 0x3ffffff)
  t477 = -(v5033)
  t478 = (extract<31:0>(v5074) + extract<31:0>(v5096))
  t479 = (0x3ffffff & v5098)
  t480 = extract<31:0>(v5146)
  t481 = -(v5115)
  t482 = (v5098 & 0x3ffffff)
  t483 = (extract<31:0>(v5193) & extract<31:0>(v5096))
  t484 = (v5195 | extract<31:0>(v5177))
  t485 = (v5203 + v5153)
  t486 = extract<63:56>(v5356)
  t487 = extract<55:48>(v5356)
  t488 = extract<47:40>(v5356)
  t489 = extract<39:32>(v5356)
  t490 = extract<31:24>(v5356)
  t491 = extract<23:16>(v5356)
  t492 = extract<15:8>(v5356)
  t493 = (v5523 - v5530)
  t494 = extract<63:56>(v5617)
  t495 = extract<55:48>(v5617)
  t496 = extract<47:40>(v5617)
  t497 = extract<39:32>(v5617)
  t498 = extract<31:24>(v5617)
  t499 = extract<23:16>(v5617)
  t500 = extract<15:8>(v5617)
  t501 = extract<63:56>(v6445)
  t502 = extract<55:48>(v6445)
  t503 = extract<47:40>(v6445)
  t504 = extract<39:32>(v6445)
  t505 = extract<31:24>(v6445)
  t506 = extract<23:16>(v6445)
  t507 = extract<15:8>(v6445)
  t508 = extract<63:56>(v6545)
  t509 = extract<55:48>(v6545)
  t510 = extract<47:40>(v6545)
  t511 = extract<39:32>(v6545)
  t512 = extract<31:24>(v6545)
  t513 = extract<23:16>(v6545)
  t514 = extract<15:8>(v6545)
  t515 = extract<63:56>(v7046)
  t516 = extract<55:48>(v7046)
  t517 = extract<47:40>(v7046)
  t518 = extract<39:32>(v7046)
  t519 = extract<31:24>(v7046)
  t520 = extract<23:16>(v7046)
  t521 = extract<15:8>(v7046)
  t522 = extract<63:56>(v7144)
  t523 = extract<55:48>(v7144)
  t524 = extract<47:40>(v7144)
  t525 = extract<39:32>(v7144)
  t526 = extract<31:24>(v7144)
  t527 = extract<23:16>(v7144)
  t528 = extract<15:8>(v7144)
  t529 = extract<31:0>(v7161)
  t530 = (v7171 & 0x7ffffff)
  t531 = extract<31:0>(v7214)
  t532 = -(v7195)
  t533 = (v7239 + extract<31:0>(v7265))
  t534 = (v7284 & 0x7ffffff)
  t535 = (v7284 - v7242)
  t536 = (v7303 - extract<31:0>(v7282))
  t537 = (0x7ffffff & v7312)
  t538 = extract<31:0>(v7343)
  t539 = -(v7295)
  t540 = (extract<31:0>(v7214) + extract<31:0>(v7265))
  t541 = (v7384 & 0x7ffffff)
  t542 = (extract<31:0>(v7407) & extract<31:0>(v7265))
  t543 = (v7409 | extract<31:0>(v7382))
  t544 = (v7321 - v7295)
  t545 = (v7242 + extract<31:0>(v7282))
  t546 = -(v7442)
  t547 = (v7451 & 0x7ffffff)
  t548 = (extract<31:0>(v7474) & extract<31:0>(v7282))
  t549 = (v7476 | extract<31:0>(v7440))
  t550 = (v7484 + v7359)
  t551 = (v7501 + v7417)
  t552 = (v7510 - v7492)
  t553 = extract<63:56>(v7964)
  t554 = extract<55:48>(v7964)
  t555 = extract<47:40>(v7964)
  t556 = extract<39:32>(v7964)
  t557 = extract<31:24>(v7964)
  t558 = extract<23:16>(v7964)
  t559 = extract<15:8>(v7964)
  t560 = extract<63:56>(v7988)
  t561 = extract<55:48>(v7988)
  t562 = extract<47:40>(v7988)
  t563 = extract<39:32>(v7988)
  t564 = extract<31:24>(v7988)
  t565 = extract<23:16>(v7988)
  t566 = extract<15:8>(v7988)
  t567 = extract<63:56>(v8001)
  t568 = extract<55:48>(v8001)
  t569 = extract<47:40>(v8001)
  t570 = extract<39:32>(v8001)
  t571 = extract<31:24>(v8001)
  t572 = extract<23:16>(v8001)
  t573 = extract<15:8>(v8001)
  t574 = extract<63:56>(v7573)
  t575 = extract<55:48>(v7573)
  t576 = extract<47:40>(v7573)
  t577 = extract<39:32>(v7573)
  t578 = extract<31:24>(v7573)
  t579 = extract<23:16>(v7573)
  t580 = extract<15:8>(v7573)
  t581 = extract<63:56>(v7898)
  t582 = extract<55:48>(v7898)
  t583 = extract<47:40>(v7898)
  t584 = extract<39:32>(v7898)
  t585 = extract<31:24>(v7898)
  t586 = extract<23:16>(v7898)
  t587 = extract<15:8>(v7898)
  t588 = (0x1 & ((v7917 == 0) ? 0x1 : 0x0))
  t589 = zext<?>(v8038)
  t590 = (v8039 & 0x1)
  t591 = extract<63:56>(v8090)
  t592 = extract<55:48>(v8090)
  t593 = extract<47:40>(v8090)
  t594 = extract<39:32>(v8090)
  t595 = extract<31:24>(v8090)
  t596 = extract<23:16>(v8090)
  t597 = extract<15:8>(v8090)
  t598 = extract<63:56>(v8490)
  t599 = extract<55:48>(v8490)
  t600 = extract<47:40>(v8490)
  t601 = extract<39:32>(v8490)
  t602 = extract<31:24>(v8490)
  t603 = extract<23:16>(v8490)
  t604 = extract<15:8>(v8490)
  t605 = extract<63:56>(v8498)
  t606 = extract<55:48>(v8498)
  t607 = extract<47:40>(v8498)
  t608 = extract<39:32>(v8498)
  t609 = extract<31:24>(v8498)
  t610 = extract<23:16>(v8498)
  t611 = extract<15:8>(v8498)
  t612 = extract<63:56>(v8530)
  t613 = extract<55:48>(v8530)
  t614 = extract<47:40>(v8530)
  t615 = extract<39:32>(v8530)
  t616 = extract<31:24>(v8530)
  t617 = extract<23:16>(v8530)
  t618 = extract<15:8>(v8530)
  t619 = extract<63:56>(v8528)
  t620 = extract<55:48>(v8528)
  t621 = extract<47:40>(v8528)
  t622 = extract<39:32>(v8528)
  t623 = extract<31:24>(v8528)
  t624 = extract<23:16>(v8528)
  t625 = extract<15:8>(v8528)
  t626 = extract<7:0>(v8676)
  t627 = (0x2 * extract<7:0>(v8676))
  t628 = (0x3 * extract<7:0>(v8676))
  t629 = (0x4 * extract<7:0>(v8676))
  t630 = (0x5 * extract<7:0>(v8676))
  t631 = (0x6 * extract<7:0>(v8676))
  t632 = (0x7 * extract<7:0>(v8676))
  t633 = (0x8 * extract<7:0>(v8676))
  t634 = (0x9 * extract<7:0>(v8676))
  t635 = (0xa * extract<7:0>(v8676))
  t636 = (0xb * extract<7:0>(v8676))
  t637 = (0xc * extract<7:0>(v8676))
  t638 = (0xd * extract<7:0>(v8676))
  t639 = (0xe * extract<7:0>(v8676))
  t640 = (0xf * extract<7:0>(v8676))
  t641 = (0x10 * extract<7:0>(v8676))
  t642 = (0x11 * extract<7:0>(v8676))
  t643 = (0x12 * extract<7:0>(v8676))
  t644 = (0x13 * extract<7:0>(v8676))
  t645 = (0x14 * extract<7:0>(v8676))
  t646 = (0x15 * extract<7:0>(v8676))
  t647 = (0x16 * extract<7:0>(v8676))
  t648 = (0x17 * extract<7:0>(v8676))
  t649 = (0x18 * extract<7:0>(v8676))
  t650 = (0x19 * extract<7:0>(v8676))
  t651 = (0x1a * extract<7:0>(v8676))
  t652 = (0x1b * extract<7:0>(v8676))
  t653 = (0x1c * extract<7:0>(v8676))
  t654 = (0x1d * extract<7:0>(v8676))
  t655 = (0x1e * extract<7:0>(v8676))
  t656 = (0x1f * extract<7:0>(v8676))
  t657 = (0x20 * extract<7:0>(v8676))
  t658 = (0x21 * extract<7:0>(v8676))
  t659 = (0x22 * extract<7:0>(v8676))
  t660 = (0x23 * extract<7:0>(v8676))
  t661 = (0x24 * extract<7:0>(v8676))
  t662 = (0x25 * extract<7:0>(v8676))
  t663 = (0x26 * extract<7:0>(v8676))
  t664 = (0x27 * extract<7:0>(v8676))
  t665 = (0x28 * extract<7:0>(v8676))
  t666 = (0x29 * extract<7:0>(v8676))
  t667 = (0x2a * extract<7:0>(v8676))
  t668 = (0x2b * extract<7:0>(v8676))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140185322: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14190a3cc: mov rbp, rsp
    rbp = v2770;

    // 0x14190a3d6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14190a3e2: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14190a3f1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14190a438: mov rax, rsi
    rax = v2858;

    // 0x14190a43e: mov rdi, rax
    rdi = v2869;

    // 0x14190a453: mov rax, rcx
    rax = v2851;

    // 0x14190a459: mov r8, rdx
    r8 = v2893;

    // 0x14190a45c: add rax, rdi
    rax = v2874;

    // 0x14190a46c: mov rdi, rax
    rdi = v2899;

    // 0x14190a46f: xor rdi, rbx
    rdi = v2915;

    // 0x14190a476: mov rcx, rdi
    rcx = v2926;

    // 0x14190a47d: mov rsi, rdi
    rsi = v2926;

    // 0x14190a498: mov rbx, rax
    rbx = v2899;

    // 0x14190a49b: xor rbx, rdi
    rbx = v2966;

    // 0x14190a4a2: mov rcx, rbx
    rcx = v2977;

    // 0x14190a4a9: mov r15, rbx
    r15 = v2977;

    // 0x14190a4d4: mov rbx, rax
    rbx = v2899;

    // 0x14190a4d7: xor rbx, rsi
    rbx = v3033;

    // 0x14190a4de: mov rcx, rbx
    rcx = v3044;

    // 0x14190a4e5: mov r14, rbx
    r14 = v3044;

    // 0x14190a525: mov rdi, rax
    rdi = v2899;

    // 0x14190a528: xor rdi, rsi
    rdi = v3136;

    // 0x14190a52f: mov rcx, rdi
    rcx = v3147;

    // 0x14190a536: mov rbx, rdi
    rbx = v3147;

    // 0x14190a564: mov rbx, rsi
    rbx = v3221;

    // 0x14190a5e3: mov rdx, rax
    rdx = v2899;

    // 0x14190a5fa: mov rdi, rcx
    rdi = v3341;

    // 0x14190a679: mov rbx, rax
    rbx = v3597;

    // 0x14190a683: mov rcx, rbx
    rcx = v3615;

    // 0x14190a68a: mov rdx, rbx
    rdx = v3615;

    // 0x14190a69e: mov r15, rax
    r15 = v3597;

    // 0x14190a6a8: mov rcx, r15
    rcx = v3655;

    // 0x14190a6af: mov r12, r15
    r12 = v3655;

    // 0x14190a6f0: mov rbx, rax
    rbx = v3597;

    // 0x14190a6fa: mov rcx, rbx
    rcx = v3750;

    // 0x14190a701: mov r14, rbx
    r14 = v3750;

    // 0x14190a742: mov rcx, rax
    rcx = v3832;

    // 0x14190a749: mov rbx, rax
    rbx = v3832;

    // 0x14190a78f: or rcx, qword ptr [rbp - 0x30]
    rcx = v3347;

    // 0x14190a79b: mov rbx, rcx
    rbx = v3943;

    // 0x14190a7be: mov rcx, r13
    rcx = v2818;

    // 0x14190a7c4: mov rsi, rdx
    rsi = v3991;

    // 0x14190a7ce: mov r13, qword ptr [rbp - 0x58]
    r13 = v2792;

    // 0x14190a7d8: sub r9, rax
    r9 = v4007;

    // 0x14190a7de: add r11, rax
    r11 = v4023;

    // 0x14190a7e5: mov rax, rsi
    rax = v3993;

    // 0x14190a7ec: add r11, r9
    r11 = v4031;

    // 0x14190a809: mov r9, rsi
    r9 = v4075;

    // 0x14190a81a: mov r15, rsi
    r15 = v4087;

    // 0x14190a841: mov r12, rbx
    r12 = v3956;

    // 0x14190a858: sub rbx, r10
    rbx = v4150;

    // 0x14190a868: mov r14, qword ptr [rbp - 0x90]
    r14 = v2673;

    // 0x14190a86f: imul r9, qword ptr [r14 + 0xf8]
    r9 = t1;

    // 0x14190a87b: mov rbx, qword ptr [r14 + 0x170]
    rbx = v2049;

    // 0x14190a882: add rbx, r15
    rbx = t2;

    // 0x14190a8a6: mov rbx, qword ptr [r14]
    rbx = v2710;

    // 0x14190a8b0: mov r9, qword ptr [r14 + 8]
    r9 = v2048;

    // 0x14190a8bb: mov r9, qword ptr [r14 + 0x30]
    r9 = v2050;

    // 0x14190a8c3: mov r9, qword ptr [r14 + 0x50]
    r9 = v2054;

    // 0x14190a8cb: mov r9, qword ptr [r14 + 0x88]
    r9 = v2058;

    // 0x14190a8d6: mov r15, qword ptr [r14 + 0xa8]
    r15 = v2315;

    // 0x14190a8dd: mov rbx, qword ptr [r14 + 0xe8]
    rbx = v2051;

    // 0x14190a8eb: mov r9, qword ptr [r14 + 0x150]
    r9 = v2403;

    // 0x14190a911: sub rdi, r8
    rdi = v4356;

    // 0x14190a914: sub rdi, r10
    rdi = v4364;

    // 0x14190a91a: add rsi, r10
    rsi = v4380;

    // 0x14190a91d: add rsi, r8
    rsi = v4388;

    // 0x14190a924: add rsi, rdi
    rsi = v4396;

    // 0x14190a952: mov rdi, rcx
    rdi = v3989;

    // 0x14190a96c: sub rdx, rax
    rdx = v4465;

    // 0x14190a96f: add r8, rax
    r8 = v4473;

    // 0x14190a972: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3993;

    // 0x14190a97a: add r8, rdx
    r8 = v4504;

    // 0x14190a98a: mov rax, rdi
    rax = v4448;

    // 0x14190a9ab: mov r15, qword ptr [rbp - 0x68]
    r15 = v4300;

    // 0x14190a9af: mov r10, r15
    r10 = v4568;

    // 0x14190a9b2: xor r10, rdi
    r10 = t3;

    // 0x14190a9b5: imul r10, rdi
    r10 = t4;

    // 0x14190a9b9: mov rcx, r10
    rcx = v4579;

    // 0x14190a9bc: shr rcx, 0x3c
    rcx = t5;

    // 0x14190a9c0: mov rdx, r10
    rdx = v4579;

    // 0x14190a9c3: shr rdx, 0x20
    rdx = t6;

    // 0x14190a9c7: shr rdx, cl
    rdx = t7;

    // 0x14190a9d4: mov r14, r15
    r14 = v4568;

    // 0x14190a9d7: mov r13, r15
    r13 = v4568;

    // 0x14190a9da: xor r14, r11
    r14 = t8;

    // 0x14190a9dd: imul r14, r11
    r14 = t9;

    // 0x14190a9e1: mov rcx, r14
    rcx = v4621;

    // 0x14190a9e4: shr rcx, 0x3c
    rcx = t10;

    // 0x14190a9e8: mov r15, r14
    r15 = v4621;

    // 0x14190a9eb: shr r15, 0x20
    r15 = t11;

    // 0x14190a9ef: shr r15, cl
    r15 = t12;

    // 0x14190a9f2: xor rdx, r10
    rdx = t13;

    // 0x14190a9f5: imul rdx, rdi
    rdx = t14;

    // 0x14190a9f9: xor r15, r14
    r15 = t15;

    // 0x14190a9fc: imul r15, r11
    r15 = t16;

    // 0x14190aa00: xor r15, rdx
    r15 = t17;

    // 0x14190aa0d: add r10, r15
    r10 = t18;

    // 0x14190aa1a: mov r11, r13
    r11 = v4612;

    // 0x14190aa1d: xor r11, rdi
    r11 = t19;

    // 0x14190aa20: imul r11, rdi
    r11 = t20;

    // 0x14190aa24: mov rcx, r11
    rcx = v4700;

    // 0x14190aa27: shr rcx, 0x3c
    rcx = t21;

    // 0x14190aa2b: mov r14, r11
    r14 = v4700;

    // 0x14190aa2e: shr r14, 0x20
    r14 = t22;

    // 0x14190aa32: shr r14, cl
    r14 = t23;

    // 0x14190aa35: xor r14, r11
    r14 = t24;

    // 0x14190aa38: imul r14, rdi
    r14 = t25;

    // 0x14190aa3c: xor r14, rdx
    r14 = t26;

    // 0x14190aa49: xor r11, r14
    r11 = t27;

    // 0x14190aa56: mov r14, r13
    r14 = v4612;

    // 0x14190aa59: xor r14, rdi
    r14 = t28;

    // 0x14190aa5c: imul r14, rdi
    r14 = t29;

    // 0x14190aa60: mov rcx, r14
    rcx = v4767;

    // 0x14190aa63: shr rcx, 0x3c
    rcx = t30;

    // 0x14190aa67: mov r15, r14
    r15 = v4767;

    // 0x14190aa6a: shr r15, 0x20
    r15 = t31;

    // 0x14190aa6e: shr r15, cl
    r15 = t32;

    // 0x14190aa71: xor r15, r14
    r15 = t33;

    // 0x14190aa74: imul r15, rdi
    r15 = t34;

    // 0x14190aa78: xor r15, rdx
    r15 = t35;

    // 0x14190aa85: xor rcx, r15
    rcx = t36;

    // 0x14190aa8a: or rcx, r11
    rcx = t37;

    // 0x14190aa94: sete dil
    rdi = t38;

    // 0x14190aaa2: mov r14, r13
    r14 = v4612;

    // 0x14190aaa5: xor r14, r11
    r14 = t39;

    // 0x14190aaa8: imul r14, r11
    r14 = t40;

    // 0x14190aaac: mov rcx, r14
    rcx = v4861;

    // 0x14190aaaf: shr rcx, 0x3c
    rcx = t41;

    // 0x14190aab3: mov r15, r14
    r15 = v4861;

    // 0x14190aab6: shr r15, 0x20
    r15 = t42;

    // 0x14190aaba: shr r15, cl
    r15 = t43;

    // 0x14190aacb: xor r15, r14
    r15 = t44;

    // 0x14190aace: imul r15, r11
    r15 = t45;

    // 0x14190aad2: xor r15, rdx
    r15 = t46;

    // 0x14190aadf: xor rcx, r15
    rcx = t47;

    // 0x14190aaee: sete cl
    rcx = t48;

    // 0x14190aaf1: and ecx, edi
    rcx = t49;

    // 0x14190aaf7: imul r10, rcx
    r10 = t50;

    // 0x14190ab05: sub r13, r10
    r13 = t51;

    // 0x14190ab0c: add r13, r10
    r13 = v4955;

    // 0x14190ab1d: sub r11, r13
    r11 = t52;

    // 0x14190ab36: mov rax, qword ptr [rbp - 0x20]
    rax = v4178;

    // 0x14190ab3a: lea ecx, [rax + rsi]
    rcx = t53;

    // 0x14190ab3d: and ecx, edx
    rcx = t54;

    // 0x14190ab3f: mov r15, rsi
    r15 = v4892;

    // 0x14190ab42: mov r12, rsi
    r12 = v4892;

    // 0x14190ab56: mov rdi, rax
    rdi = v5028;

    // 0x14190ab59: shr rdi, 0x1a
    rdi = t55;

    // 0x14190ab62: seta sil
    rsi = t56;

    // 0x14190ab66: add edi, esi
    rdi = t57;

    // 0x14190ab68: add r15d, edi
    r15 = t57;

    // 0x14190ab6b: and edx, r15d
    rdx = t58;

    // 0x14190ab6e: shl r15, 0x1a
    r15 = t59;

    // 0x14190ab72: or rcx, r15
    rcx = t60;

    // 0x14190ab75: mov r14, r12
    r14 = v5043;

    // 0x14190ab7c: shr rax, 0x34
    rax = t61;

    // 0x14190ab80: add eax, r14d
    rax = t62;

    // 0x14190ab89: seta r14b
    r14 = t63;

    // 0x14190ab95: sete dl
    rdx = t64;

    // 0x14190ab98: and edx, esi
    rdx = t65;

    // 0x14190ab9a: or edx, r14d
    rdx = t66;

    // 0x14190ab9d: add edx, eax
    rdx = t67;

    // 0x14190aba9: and rdi, rcx
    rdi = t68;

    // 0x14190abac: shl rdx, 0x34
    rdx = t69;

    // 0x14190abb0: or rdi, rdx
    rdi = t70;

    // 0x14190abbd: mov rsi, rdi
    rsi = v5236;

    // 0x14190abc0: mov r10, rdi
    r10 = v5236;

    // 0x14190abc3: xor rsi, rax
    rsi = t71;

    // 0x14190abc6: imul rsi, rax
    rsi = t72;

    // 0x14190abca: mov rcx, rsi
    rcx = v5256;

    // 0x14190abcd: shr rcx, 0x3c
    rcx = t73;

    // 0x14190abd1: mov rdx, rsi
    rdx = v5256;

    // 0x14190abd4: shr rdx, 0x20
    rdx = t74;

    // 0x14190abd8: shr rdx, cl
    rdx = t75;

    // 0x14190abdb: xor rdx, rsi
    rdx = t76;

    // 0x14190abde: imul rdx, rax
    rdx = t77;

    // 0x14190abec: xor rdi, rsi
    rdi = t78;

    // 0x14190abef: imul rdi, rsi
    rdi = t79;

    // 0x14190abf3: mov rcx, rdi
    rcx = v5305;

    // 0x14190abf6: shr rcx, 0x3c
    rcx = t80;

    // 0x14190abfa: mov rax, rdi
    rax = v5305;

    // 0x14190abfd: shr rax, 0x20
    rax = t81;

    // 0x14190ac01: shr rax, cl
    rax = t82;

    // 0x14190ac04: xor rax, rdi
    rax = t83;

    // 0x14190ac07: imul rax, rsi
    rax = t84;

    // 0x14190ac0b: xor rdx, rax
    rdx = t85;

    // 0x14190ac18: mov rdi, r10
    rdi = v5247;

    // 0x14190ac1b: mov r14, r10
    r14 = v5247;

    // 0x14190ac1e: xor rdi, rsi
    rdi = t86;

    // 0x14190ac21: imul rdi, rsi
    rdi = t87;

    // 0x14190ac25: mov rcx, rdi
    rcx = v5365;

    // 0x14190ac28: shr rcx, 0x3c
    rcx = t88;

    // 0x14190ac2c: mov r10, rdi
    r10 = v5365;

    // 0x14190ac2f: shr r10, 0x20
    r10 = t89;

    // 0x14190ac33: shr r10, cl
    r10 = t90;

    // 0x14190ac40: xor rcx, rdx
    rcx = t91;

    // 0x14190ac43: xor r10, rdi
    r10 = t92;

    // 0x14190ac46: imul r10, rsi
    r10 = t93;

    // 0x14190ac4a: xor r10, rax
    r10 = t94;

    // 0x14190ac57: xor rdx, r10
    rdx = t95;

    // 0x14190ac5a: or rdx, rcx
    rdx = t96;

    // 0x14190ac5d: sete dl
    rdx = t97;

    // 0x14190ac6a: mov rdi, r14
    rdi = v5356;

    // 0x14190ac74: xor rdi, rsi
    rdi = t98;

    // 0x14190ac77: imul rdi, rsi
    rdi = t99;

    // 0x14190ac7b: mov rcx, rdi
    rcx = v5461;

    // 0x14190ac7e: shr rcx, 0x3c
    rcx = t100;

    // 0x14190ac82: mov r10, rdi
    r10 = v5461;

    // 0x14190ac85: shr r10, 0x20
    r10 = t101;

    // 0x14190ac89: shr r10, cl
    r10 = t102;

    // 0x14190ac9a: xor r10, rdi
    r10 = t103;

    // 0x14190ac9d: imul r10, rsi
    r10 = t104;

    // 0x14190aca1: mov r15, rbx
    r15 = v4512;

    // 0x14190aca4: and dl, r15b
    rdx = t105;

    // 0x14190aca7: xor r10, rax
    r10 = t106;

    // 0x14190acbc: sete sil
    rsi = t107;

    // 0x14190acc5: mov rbx, rsi
    rbx = v5546;

    // 0x14190acd6: mov rsi, r14
    rsi = v5356;

    // 0x14190acd9: xor rsi, rdx
    rsi = t108;

    // 0x14190acdc: imul rsi, rdx
    rsi = t109;

    // 0x14190ace0: mov rcx, rsi
    rcx = v5577;

    // 0x14190ace3: shr rcx, 0x3c
    rcx = t110;

    // 0x14190ace7: mov rdi, rsi
    rdi = v5577;

    // 0x14190acea: shr rdi, 0x20
    rdi = t111;

    // 0x14190acee: shr rdi, cl
    rdi = t112;

    // 0x14190acf1: xor rdi, rsi
    rdi = t113;

    // 0x14190acf4: imul rdi, rdx
    rdi = t114;

    // 0x14190acf8: xor rdi, rax
    rdi = t115;

    // 0x14190ad02: mov rax, rdi
    rax = v5617;

    // 0x14190ad05: sub rax, r13
    rax = t116;

    // 0x14190ad08: sub rax, r11
    rax = v5637;

    // 0x14190ad15: add r8, rax
    r8 = t117;

    // 0x14190ad22: mov r14, qword ptr [rbp - 0x28]
    r14 = v4287;

    // 0x14190ad26: mov rdi, r14
    rdi = v5665;

    // 0x14190ad29: xor rdi, rdx
    rdi = t118;

    // 0x14190ad2c: imul rdi, rdx
    rdi = t119;

    // 0x14190ad30: mov rcx, rdi
    rcx = v5676;

    // 0x14190ad33: shr rcx, 0x3c
    rcx = t120;

    // 0x14190ad37: mov rsi, rdi
    rsi = v5676;

    // 0x14190ad3a: shr rsi, 0x20
    rsi = t121;

    // 0x14190ad3e: shr rsi, cl
    rsi = t122;

    // 0x14190ad4b: mov r10, r14
    r10 = v5665;

    // 0x14190ad4e: xor r10, r9
    r10 = t123;

    // 0x14190ad51: imul r10, r9
    r10 = t124;

    // 0x14190ad55: mov rcx, r10
    rcx = v5716;

    // 0x14190ad58: shr rcx, 0x3c
    rcx = t125;

    // 0x14190ad5c: mov rax, r10
    rax = v5716;

    // 0x14190ad5f: shr rax, 0x20
    rax = t126;

    // 0x14190ad63: shr rax, cl
    rax = t127;

    // 0x14190ad66: xor rsi, rdi
    rsi = t128;

    // 0x14190ad69: imul rsi, rdx
    rsi = t129;

    // 0x14190ad6d: xor rax, r10
    rax = t130;

    // 0x14190ad70: imul rax, r9
    rax = t131;

    // 0x14190ad74: xor rsi, rax
    rsi = t132;

    // 0x14190ad81: xor rdx, rsi
    rdx = t133;

    // 0x14190ad8e: mov rdi, r14
    rdi = v5665;

    // 0x14190ad91: xor rdi, rsi
    rdi = t134;

    // 0x14190ad94: imul rdi, rsi
    rdi = t135;

    // 0x14190ad98: mov rcx, rdi
    rcx = v5794;

    // 0x14190ad9b: shr rcx, 0x3c
    rcx = t136;

    // 0x14190ad9f: mov r9, rdi
    r9 = v5794;

    // 0x14190ada2: shr r9, 0x20
    r9 = t137;

    // 0x14190ada6: shr r9, cl
    r9 = t138;

    // 0x14190ada9: xor r9, rdi
    r9 = t139;

    // 0x14190adac: imul r9, rsi
    r9 = t140;

    // 0x14190adb0: xor r9, rax
    r9 = t141;

    // 0x14190adbd: xor rsi, r9
    rsi = t142;

    // 0x14190adca: mov r9, r14
    r9 = v5665;

    // 0x14190adcd: xor r9, rdi
    r9 = t143;

    // 0x14190add0: imul r9, rdi
    r9 = t144;

    // 0x14190add4: mov rcx, r9
    rcx = v5861;

    // 0x14190add7: shr rcx, 0x3c
    rcx = t145;

    // 0x14190addb: mov r10, r9
    r10 = v5861;

    // 0x14190adde: shr r10, 0x20
    r10 = t146;

    // 0x14190ade2: shr r10, cl
    r10 = t147;

    // 0x14190ade5: or rsi, rdx
    rsi = t148;

    // 0x14190ade8: xor r10, r9
    r10 = t149;

    // 0x14190adeb: imul r10, rdi
    r10 = t150;

    // 0x14190adef: xor r10, rax
    r10 = t151;

    // 0x14190adfc: xor rcx, r10
    rcx = t152;

    // 0x14190ae03: or rcx, rsi
    rcx = t153;

    // 0x14190ae0b: sete cl
    rcx = t154;

    // 0x14190ae11: mov r15, rcx
    r15 = v5939;

    // 0x14190ae22: mov rsi, r14
    rsi = v5665;

    // 0x14190ae25: xor rsi, rdx
    rsi = t155;

    // 0x14190ae28: imul rsi, rdx
    rsi = t156;

    // 0x14190ae2c: mov rcx, rsi
    rcx = v5970;

    // 0x14190ae2f: shr rcx, 0x3c
    rcx = t157;

    // 0x14190ae33: mov rdi, rsi
    rdi = v5970;

    // 0x14190ae36: shr rdi, 0x20
    rdi = t158;

    // 0x14190ae3a: shr rdi, cl
    rdi = t159;

    // 0x14190ae3d: xor rdi, rsi
    rdi = t160;

    // 0x14190ae40: imul rdi, rdx
    rdi = t161;

    // 0x14190ae44: xor rdi, rax
    rdi = t162;

    // 0x14190ae47: sub rdi, r13
    rdi = t163;

    // 0x14190ae4a: sub rdi, r11
    rdi = v6017;

    // 0x14190ae4d: sub rdi, r8
    rdi = v6025;

    // 0x14190ae5a: add rdx, rdi
    rdx = t164;

    // 0x14190ae67: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4300;

    // 0x14190ae6b: mov rax, rbx
    rax = v6053;

    // 0x14190ae6e: xor rax, rdi
    rax = t165;

    // 0x14190ae71: imul rax, rdi
    rax = t166;

    // 0x14190ae75: mov rcx, rax
    rcx = v6064;

    // 0x14190ae78: shr rcx, 0x3c
    rcx = t167;

    // 0x14190ae7c: mov rsi, rax
    rsi = v6064;

    // 0x14190ae7f: shr rsi, 0x20
    rsi = t168;

    // 0x14190ae83: shr rsi, cl
    rsi = t169;

    // 0x14190ae86: xor rsi, rax
    rsi = t170;

    // 0x14190ae93: mov r10, rbx
    r10 = v6053;

    // 0x14190ae96: mov r12, rbx
    r12 = v6053;

    // 0x14190ae99: xor r10, r9
    r10 = t171;

    // 0x14190ae9c: imul r10, r9
    r10 = t172;

    // 0x14190aea0: mov rcx, r10
    rcx = v6113;

    // 0x14190aea3: shr rcx, 0x3c
    rcx = t173;

    // 0x14190aea7: mov rax, r10
    rax = v6113;

    // 0x14190aeaa: shr rax, 0x20
    rax = t174;

    // 0x14190aeae: shr rax, cl
    rax = t175;

    // 0x14190aeb1: imul rsi, rdi
    rsi = t176;

    // 0x14190aeb5: xor rax, r10
    rax = t177;

    // 0x14190aeb8: imul rax, r9
    rax = t178;

    // 0x14190aebc: xor rsi, rax
    rsi = t179;

    // 0x14190aec9: mov r9, rbx
    r9 = v6053;

    // 0x14190aecc: xor r9, rdi
    r9 = t180;

    // 0x14190aecf: imul r9, rdi
    r9 = t181;

    // 0x14190aed3: mov rcx, r9
    rcx = v6175;

    // 0x14190aed6: shr rcx, 0x3c
    rcx = t182;

    // 0x14190aeda: mov r10, r9
    r10 = v6175;

    // 0x14190aedd: shr r10, 0x20
    r10 = t183;

    // 0x14190aee1: shr r10, cl
    r10 = t184;

    // 0x14190aeee: xor rcx, rsi
    rcx = t185;

    // 0x14190aef1: xor r10, r9
    r10 = t186;

    // 0x14190aef4: imul r10, rdi
    r10 = t187;

    // 0x14190aef8: xor r10, rax
    r10 = t188;

    // 0x14190af05: xor rdi, r10
    rdi = t189;

    // 0x14190af08: or rdi, rcx
    rdi = t190;

    // 0x14190af15: mov r9, rbx
    r9 = v6053;

    // 0x14190af18: xor r9, rsi
    r9 = t191;

    // 0x14190af1b: imul r9, rsi
    r9 = t192;

    // 0x14190af1f: mov rcx, r9
    rcx = v6258;

    // 0x14190af22: shr rcx, 0x3c
    rcx = t193;

    // 0x14190af26: mov r10, r9
    r10 = v6258;

    // 0x14190af29: shr r10, 0x20
    r10 = t194;

    // 0x14190af2d: shr r10, cl
    r10 = t195;

    // 0x14190af30: xor r10, r9
    r10 = t196;

    // 0x14190af33: imul r10, rsi
    r10 = t197;

    // 0x14190af37: xor r10, rax
    r10 = t198;

    // 0x14190af44: xor rcx, r10
    rcx = t199;

    // 0x14190af4b: mov r15, qword ptr [rbp - 0x38]
    r15 = v4235;

    // 0x14190af52: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4448;

    // 0x14190af5d: add r9, r13
    r9 = v4973;

    // 0x14190af60: add r9, rdx
    r9 = v6333;

    // 0x14190af6d: sub rsi, r9
    rsi = t200;

    // 0x14190af7c: or rcx, rdi
    rcx = t201;

    // 0x14190af85: sete r14b
    r14 = t202;

    // 0x14190af96: mov r10, r12
    r10 = v6104;

    // 0x14190af99: xor r10, rdi
    r10 = t203;

    // 0x14190af9c: imul r10, rdi
    r10 = t204;

    // 0x14190afa0: mov rcx, r10
    rcx = v6405;

    // 0x14190afa3: shr rcx, 0x3c
    rcx = t205;

    // 0x14190afa7: mov r15, r10
    r15 = v6405;

    // 0x14190afaa: shr r15, 0x20
    r15 = t206;

    // 0x14190afae: shr r15, cl
    r15 = t207;

    // 0x14190afb1: xor r15, r10
    r15 = t208;

    // 0x14190afb4: imul r15, rdi
    r15 = t209;

    // 0x14190afb8: xor r15, rax
    r15 = t210;

    // 0x14190afbf: mov rax, r15
    rax = v6445;

    // 0x14190afc2: sub rax, r13
    rax = t211;

    // 0x14190afc5: sub rax, r11
    rax = v6465;

    // 0x14190afc8: sub rax, r8
    rax = v6473;

    // 0x14190afcb: sub rax, rdx
    rax = v6481;

    // 0x14190afce: sub rax, rsi
    rax = v6489;

    // 0x14190afdb: add rcx, rax
    rcx = t212;

    // 0x14190afde: add r9, qword ptr [rbp - 0x98]
    r9 = t213;

    // 0x14190afe5: add r9, rsi
    r9 = v6515;

    // 0x14190aff2: add rax, r9
    rax = t214;

    // 0x14190aff9: add rax, rcx
    rax = v6533;

    // 0x14190b003: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3221;

    // 0x14190b00b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3910;

    // 0x14190b021: mov r8, rsi
    r8 = v6566;

    // 0x14190b031: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4343;

    // 0x14190b038: mov rdi, r15
    rdi = v6640;

    // 0x14190b053: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2899;

    // 0x14190b065: or rax, rcx
    rax = v6700;

    // 0x14190b068: mov rcx, rax
    rcx = v6709;

    // 0x14190b06b: sub rcx, rdi
    rcx = v6716;

    // 0x14190b06e: mov r8, qword ptr [rbp - 0x78]
    r8 = v4937;

    // 0x14190b076: add rcx, rdi
    rcx = v6644;

    // 0x14190b087: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4261;

    // 0x14190b08e: mov r13, r10
    r13 = v6746;

    // 0x14190b091: imul r10, rdx
    r10 = t215;

    // 0x14190b095: sub rax, rcx
    rax = v6742;

    // 0x14190b0a0: sub r13, rcx
    r13 = v6748;

    // 0x14190b0a3: sub r13, rax
    r13 = v6766;

    // 0x14190b0a6: mov rsi, r13
    rsi = v6774;

    // 0x14190b0a9: mov r9, qword ptr [rbp - 0x80]
    r9 = v5000;

    // 0x14190b0b1: sub r10, rcx
    r10 = v6750;

    // 0x14190b0b4: sub r10, rax
    r10 = v6790;

    // 0x14190b0b7: sub r10, rsi
    r10 = v6798;

    // 0x14190b0ba: mov r11, qword ptr [rbp - 0x60]
    r11 = v5546;

    // 0x14190b0ca: add rdx, rdi
    rdx = v6822;

    // 0x14190b0cd: sub r13, rdi
    r13 = v6774;

    // 0x14190b0dd: sub rdi, rcx
    rdi = v6842;

    // 0x14190b0e0: sub rdi, rax
    rdi = v6849;

    // 0x14190b0e3: sub rdi, rsi
    rdi = v6857;

    // 0x14190b0e6: sub rdi, r10
    rdi = v6865;

    // 0x14190b0e9: mov rax, r13
    rax = v6832;

    // 0x14190b0ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5939;

    // 0x14190b0f4: sub rdi, rax
    rdi = v6873;

    // 0x14190b104: add rdx, rax
    rdx = v6885;

    // 0x14190b107: sub r13, rax
    r13 = v6832;

    // 0x14190b10a: mov rax, qword ptr [rbp - 0x18]
    rax = v6359;

    // 0x14190b112: add rdx, rcx
    rdx = v6925;

    // 0x14190b115: sub r13, rcx
    r13 = v6915;

    // 0x14190b123: add r13, rdx
    r13 = v6929;

    // 0x14190b126: or r14, rax
    r14 = v6923;

    // 0x14190b129: mov r10, r9
    r10 = v6784;

    // 0x14190b12c: or r10, r8
    r10 = v6726;

    // 0x14190b12f: or r10, r14
    r10 = v6977;

    // 0x14190b136: or r10, rsi
    r10 = v6984;

    // 0x14190b139: or r10, qword ptr [rbp - 0x30]
    r10 = v7002;

    // 0x14190b13d: or r10, qword ptr [rbp - 0xe0]
    r10 = v7009;

    // 0x14190b144: mov rax, qword ptr [rbp - 0x10]
    rax = v4274;

    // 0x14190b148: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4287;

    // 0x14190b14c: sub rax, rcx
    rax = t216;

    // 0x14190b14f: or r10, r11
    r10 = v7016;

    // 0x14190b152: imul rax, r10
    rax = t217;

    // 0x14190b156: add rax, rcx
    rax = t218;

    // 0x14190b16e: or r14, rsi
    r14 = v6883;

    // 0x14190b175: or r14, rcx
    r14 = v7078;

    // 0x14190b178: or r14, r11
    r14 = v7114;

    // 0x14190b185: imul rcx, r14
    rcx = v7128;

    // 0x14190b196: imul rax, r12
    rax = v6104;

    // 0x14190b1a1: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4328;

    // 0x14190b1a8: or eax, r12d
    rax = t219;

    // 0x14190b1ab: lea r11d, [r15 + r12]
    r11 = t220;

    // 0x14190b1af: mov edi, r11d
    rdi = t220;

    // 0x14190b1bf: and edi, eax
    rdi = t221;

    // 0x14190b1ca: mov rax, r12
    rax = v7161;

    // 0x14190b1cd: shr rax, 0x1b
    rax = t222;

    // 0x14190b1d1: mov rdx, r15
    rdx = v6640;

    // 0x14190b1de: lea r8d, [rdx + rax]
    r8 = t223;

    // 0x14190b1e2: or edx, eax
    rdx = t224;

    // 0x14190b1e8: seta sil
    rsi = t225;

    // 0x14190b1f1: seta bl
    rbx = t226;

    // 0x14190b1f4: add r8d, esi
    r8 = t227;

    // 0x14190b1f7: mov edi, r8d
    rdi = t227;

    // 0x14190b1fa: and edi, r14d
    rdi = t228;

    // 0x14190b1fd: sub r8d, edx
    r8 = t229;

    // 0x14190b200: sub r8d, ebx
    r8 = t230;

    // 0x14190b203: and r14d, r8d
    r14 = t231;

    // 0x14190b206: shl r8, 0x1b
    r8 = t232;

    // 0x14190b20a: or r11, r8
    r11 = v7329;

    // 0x14190b20d: shr r12, 0x36
    r12 = t233;

    // 0x14190b218: or r8d, r12d
    r8 = t234;

    // 0x14190b220: seta cl
    rcx = t235;

    // 0x14190b223: add eax, esi
    rax = t236;

    // 0x14190b22d: sete r9b
    r9 = t237;

    // 0x14190b231: and r9d, esi
    r9 = t238;

    // 0x14190b234: or r9d, ecx
    r9 = t239;

    // 0x14190b23c: seta al
    rax = t240;

    // 0x14190b23f: add edx, ebx
    rdx = t241;

    // 0x14190b241: neg edx
    rdx = t242;

    // 0x14190b24b: sete cl
    rcx = t243;

    // 0x14190b24e: and ecx, ebx
    rcx = t244;

    // 0x14190b250: or ecx, eax
    rcx = t245;

    // 0x14190b252: add ecx, r8d
    rcx = t246;

    // 0x14190b255: add r15d, r12d
    r15 = t247;

    // 0x14190b258: add r15d, r9d
    r15 = t248;

    // 0x14190b25b: sub r15d, ecx
    r15 = t249;

    // 0x14190b268: and r11, rax
    r11 = t250;

    // 0x14190b26b: shl r15, 0x36
    r15 = t251;

    // 0x14190b26f: or r11, r15
    r11 = t252;

    // 0x14190b272: mov rax, qword ptr [rbp - 0x100]
    rax = v4315;

    // 0x14190b279: sub rax, r11
    rax = t253;

    // 0x14190b27c: imul rax, r10
    rax = t254;

    // 0x14190b280: add rax, r11
    rax = t255;

    // 0x14190b283: mov r10, rax
    r10 = v7565;

    // 0x14190b290: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4448;

    // 0x14190b2a4: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3274;

    // 0x14190b2ba: or rax, rdx
    rax = v7614;

    // 0x14190b2da: mov r11, qword ptr [rbp - 0x88]
    r11 = v4135;

    // 0x14190b2e1: mov rcx, r11
    rcx = v7655;

    // 0x14190b2e4: mov r15, qword ptr [rbp - 0x78]
    r15 = v4937;

    // 0x14190b2e8: or rcx, r15
    rcx = v7659;

    // 0x14190b2eb: imul rdx, rcx
    rdx = t256;

    // 0x14190b2f9: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5356;

    // 0x14190b300: mov r8, rbx
    r8 = v7674;

    // 0x14190b303: xor r8, rsi
    r8 = t257;

    // 0x14190b306: imul r8, rsi
    r8 = t258;

    // 0x14190b30a: mov rcx, r8
    rcx = v7685;

    // 0x14190b30d: shr rcx, 0x3c
    rcx = t259;

    // 0x14190b311: mov rdi, r8
    rdi = v7685;

    // 0x14190b314: shr rdi, 0x20
    rdi = t260;

    // 0x14190b318: shr rdi, cl
    rdi = t261;

    // 0x14190b31b: add rdx, rax
    rdx = t262;

    // 0x14190b328: xor rbx, rax
    rbx = t263;

    // 0x14190b32b: imul rbx, rax
    rbx = t264;

    // 0x14190b32f: mov rcx, rbx
    rcx = v7731;

    // 0x14190b332: shr rcx, 0x3c
    rcx = t265;

    // 0x14190b336: mov r9, rbx
    r9 = v7731;

    // 0x14190b339: shr r9, 0x20
    r9 = t266;

    // 0x14190b33d: shr r9, cl
    r9 = t267;

    // 0x14190b340: xor rdi, r8
    rdi = t268;

    // 0x14190b343: imul rdi, rsi
    rdi = t269;

    // 0x14190b347: xor r9, rbx
    r9 = t270;

    // 0x14190b34a: imul r9, rax
    r9 = t271;

    // 0x14190b34e: xor r9, rdi
    r9 = t272;

    // 0x14190b35b: xor rax, r9
    rax = t273;

    // 0x14190b368: imul rcx, rax
    rcx = t274;

    // 0x14190b36c: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2805;

    // 0x14190b373: sub rsi, rdx
    rsi = t275;

    // 0x14190b376: mov rax, rsi
    rax = v7806;

    // 0x14190b379: mov rdi, rsi
    rdi = v7806;

    // 0x14190b37c: mov r8, qword ptr [rbp - 0x80]
    r8 = v5000;

    // 0x14190b384: sub rcx, rdx
    rcx = t276;

    // 0x14190b387: sub rcx, rax
    rcx = v7824;

    // 0x14190b394: add rsi, rcx
    rsi = t277;

    // 0x14190b397: lea rcx, [rdx + rax]
    rcx = v7714;

    // 0x14190b39b: sub rdi, rax
    rdi = v7816;

    // 0x14190b39e: mov r9, qword ptr [rbp - 0x60]
    r9 = v5546;

    // 0x14190b3a6: add rcx, rsi
    rcx = v7850;

    // 0x14190b3a9: mov rax, rdi
    rax = v7852;

    // 0x14190b3ac: sub rax, rsi
    rax = v7874;

    // 0x14190b3af: mov r14, qword ptr [rbp - 0x40]
    r14 = v7096;

    // 0x14190b3b7: add rax, rcx
    rax = v7866;

    // 0x14190b3ba: mov rdx, rax
    rdx = v7890;

    // 0x14190b3bd: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4087;

    // 0x14190b3c4: add rdi, qword ptr [rbp - 0xd0]
    rdi = v7900;

    // 0x14190b3cb: mov rax, qword ptr [rbp - 0xe8]
    rax = v4914;

    // 0x14190b3d2: or rax, qword ptr [rbp - 0xf0]
    rax = t278;

    // 0x14190b3d9: setne al
    rax = t279;

    // 0x14190b3dc: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3203;

    // 0x14190b3ed: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3890;

    // 0x14190b3fb: and cl, al
    rcx = t280;

    // 0x14190b406: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x14190b40d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v6545;

    // 0x14190b41d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7046;

    // 0x14190b426: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7144;

    // 0x14190b445: movzx ecx, cl
    rcx = t281;

    // 0x14190b448: and ecx, eax
    rcx = t282;

    // 0x14190b44a: or rcx, r8
    rcx = v8043;

    // 0x14190b44d: or rcx, r9
    rcx = v8050;

    // 0x14190b450: imul rcx, rdi
    rcx = t283;

    // 0x14190b454: mov rax, qword ptr [rbp - 0x110]
    rax = v4195;

    // 0x14190b45b: sub rax, rcx
    rax = t284;

    // 0x14190b462: add rcx, qword ptr [rbp - 0x138]
    rcx = t285;

    // 0x14190b469: add rcx, rax
    rcx = v8082;

    // 0x14190b47e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4248;

    // 0x14190b488: mov r14, qword ptr [rbp - 0x30]
    r14 = v7078;

    // 0x14190b48c: or r14, r9
    r14 = v8121;

    // 0x14190b48f: imul r14, rax
    r14 = v8113;

    // 0x14190b49d: imul rax, r15
    rax = t286;

    // 0x14190b4a1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2792;

    // 0x14190b4a5: add rax, rcx
    rax = t287;

    // 0x14190b4bd: add rcx, qword ptr [rbp - 0x38]
    rcx = t288;

    // 0x14190b4c1: sub rcx, rdx
    rcx = v8172;

    // 0x14190b4ce: add rsi, rcx
    rsi = t289;

    // 0x14190b4d9: mov rcx, r14
    rcx = v8130;

    // 0x14190b4df: add rcx, rdx
    rcx = v8204;

    // 0x14190b4e2: mov rdx, rcx
    rdx = v8212;

    // 0x14190b4f2: add rcx, rsi
    rcx = v8224;

    // 0x14190b507: add rcx, qword ptr [rbp - 0xc8]
    rcx = t290;

    // 0x14190b51f: add rdx, rcx
    rdx = v8263;

    // 0x14190b534: imul rcx, r15
    rcx = t291;

    // 0x14190b542: lea rsi, [rcx + rdx]
    rsi = t292;

    // 0x14190b54a: sub rcx, rsi
    rcx = v8296;

    // 0x14190b557: add rdi, rcx
    rdi = t293;

    // 0x14190b55e: sub rcx, rdi
    rcx = v8308;

    // 0x14190b561: add rdx, rcx
    rdx = t294;

    // 0x14190b568: sub rcx, rdx
    rcx = v8330;

    // 0x14190b575: add r8, rcx
    r8 = t295;

    // 0x14190b57d: sub rcx, r8
    rcx = v8350;

    // 0x14190b58a: add r9, rcx
    r9 = t296;

    // 0x14190b592: add rax, rsi
    rax = v8142;

    // 0x14190b595: add rax, rdi
    rax = v8394;

    // 0x14190b598: add rax, rdx
    rax = v8402;

    // 0x14190b59b: add rax, r8
    rax = v8410;

    // 0x14190b59e: add rax, r9
    rax = v8418;

    // 0x14190b5ab: add rcx, rax
    rcx = t297;

    // 0x14190b5ae: add rcx, rbx
    rcx = t298;

    // 0x14190b5b8: pop rbp
    rbp = v2057;

    // 0x1404436d7: mov rsp, r12
    rsp = v7962;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6960;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7988;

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
    rsi = v8001;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7573;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7898;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8090;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8484;

    // 0x14014ff7b: mov rax, rcx
    rax = v8478;

    // 0x14014ff88: mov r10, rsi
    r10 = v8612;

    // 0x14014ff8b: imul r10, r8
    r10 = t299;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8620;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t300;

    // 0x14014ff96: mov rcx, r10
    rcx = v8620;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t301;

    // 0x14014ff9d: shr rbx, cl
    rbx = t302;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8534;

    // 0x14014ffa3: xor rbx, r10
    rbx = t303;

    // 0x14014ffa6: imul rbx, r8
    rbx = t304;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t305;

    // 0x14014ffb1: or rax, r9
    rax = v8508;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t306;

    // 0x14014ffc9: neg rcx
    rcx = t307;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t308;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t309;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t310;

    // 0x14014fff8: imul rdx, rbx
    rdx = t311;

    // 0x140150003: sub r9, rdx
    r9 = t312;

    // 0x140150006: mov rdx, rax
    rdx = v8676;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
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
    *(uint8_t*)0x7fff001fee77 = t320;
    *(uint8_t*)0x7fff001fee76 = t321;
    *(uint8_t*)0x7fff001fee75 = t322;
    *(uint8_t*)0x7fff001fee74 = t323;
    *(uint8_t*)0x7fff001fee73 = t324;
    *(uint8_t*)0x7fff001fee72 = t325;
    *(uint8_t*)0x7fff001fee71 = t326;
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
    *(uint8_t*)0x7fff001fee97 = t327;
    *(uint8_t*)0x7fff001fee96 = t328;
    *(uint8_t*)0x7fff001fee95 = t329;
    *(uint8_t*)0x7fff001fee94 = t330;
    *(uint8_t*)0x7fff001fee93 = t331;
    *(uint8_t*)0x7fff001fee92 = t332;
    *(uint8_t*)0x7fff001fee91 = t333;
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
    *(uint8_t*)0x7fff001feecf = t334;
    *(uint8_t*)0x7fff001feece = t335;
    *(uint8_t*)0x7fff001feecd = t336;
    *(uint8_t*)0x7fff001feecc = t337;
    *(uint8_t*)0x7fff001feecb = t338;
    *(uint8_t*)0x7fff001feeca = t339;
    *(uint8_t*)0x7fff001feec9 = t340;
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
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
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
    *(uint8_t*)0x7fff001fef2f = t348;
    *(uint8_t*)0x7fff001fef2e = t349;
    *(uint8_t*)0x7fff001fef2d = t350;
    *(uint8_t*)0x7fff001fef2c = t351;
    *(uint8_t*)0x7fff001fef2b = t352;
    *(uint8_t*)0x7fff001fef2a = t353;
    *(uint8_t*)0x7fff001fef29 = t354;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t355;
    *(uint8_t*)0x7fff001fef3e = t356;
    *(uint8_t*)0x7fff001fef3d = t357;
    *(uint8_t*)0x7fff001fef3c = t358;
    *(uint8_t*)0x7fff001fef3b = t359;
    *(uint8_t*)0x7fff001fef3a = t360;
    *(uint8_t*)0x7fff001fef39 = t361;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t362;
    *(uint8_t*)0x7fff001fef46 = t363;
    *(uint8_t*)0x7fff001fef45 = t364;
    *(uint8_t*)0x7fff001fef44 = t365;
    *(uint8_t*)0x7fff001fef43 = t366;
    *(uint8_t*)0x7fff001fef42 = t367;
    *(uint8_t*)0x7fff001fef41 = t368;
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
    *(uint8_t*)0x7fff001fef67 = t369;
    *(uint8_t*)0x7fff001fef66 = t370;
    *(uint8_t*)0x7fff001fef65 = t371;
    *(uint8_t*)0x7fff001fef64 = t372;
    *(uint8_t*)0x7fff001fef63 = t373;
    *(uint8_t*)0x7fff001fef62 = t374;
    *(uint8_t*)0x7fff001fef61 = t375;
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
    *(uint8_t*)0x7fff001fef97 = t376;
    *(uint8_t*)0x7fff001fef96 = t377;
    *(uint8_t*)0x7fff001fef95 = t378;
    *(uint8_t*)0x7fff001fef94 = t379;
    *(uint8_t*)0x7fff001fef93 = t380;
    *(uint8_t*)0x7fff001fef92 = t381;
    *(uint8_t*)0x7fff001fef91 = t382;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t383;
    *(uint8_t*)0x7fff001fef9e = t384;
    *(uint8_t*)0x7fff001fef9d = t385;
    *(uint8_t*)0x7fff001fef9c = t386;
    *(uint8_t*)0x7fff001fef9b = t387;
    *(uint8_t*)0x7fff001fef9a = t388;
    *(uint8_t*)0x7fff001fef99 = t389;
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
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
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

    // 0x140444986: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140185333: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140185344: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14190a3cb: push rbp
    *(uint8_t*)0x7fff001fee37 = t369;
    *(uint8_t*)0x7fff001fee36 = t370;
    *(uint8_t*)0x7fff001fee35 = t371;
    *(uint8_t*)0x7fff001fee34 = t372;
    *(uint8_t*)0x7fff001fee33 = t373;
    *(uint8_t*)0x7fff001fee32 = t374;
    *(uint8_t*)0x7fff001fee31 = t375;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14190a3de: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x14190a3ea: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2805;

    // 0x14190a50b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xee;
    *(uint8_t*)0x7fff001fecee = 0xf7;
    *(uint8_t*)0x7fff001feced = 0x17;
    *(uint8_t*)0x7fff001fecec = 0xbe;
    *(uint8_t*)0x7fff001feceb = 0xdd;
    *(uint8_t*)0x7fff001fecea = 0xbe;
    *(uint8_t*)0x7fff001fece9 = 0xdf;
    *(uint64_t*)0x7fff001fece8 = v3107;

    // 0x14190a518: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14190a559: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x24;
    *(uint8_t*)0x7fff001fecf6 = 0x72;
    *(uint8_t*)0x7fff001fecf5 = 0xa2;
    *(uint8_t*)0x7fff001fecf4 = 0x3f;
    *(uint8_t*)0x7fff001fecf3 = 0x90;
    *(uint8_t*)0x7fff001fecf2 = 0x7b;
    *(uint8_t*)0x7fff001fecf1 = 0x9d;
    *(uint64_t*)0x7fff001fecf0 = v3203;

    // 0x14190a567: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3221;

    // 0x14190a5a3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x15;
    *(uint8_t*)0x7fff001fed01 = 0x1;
    *(uint64_t*)0x7fff001fed00 = v3274;

    // 0x14190a5b7: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3295;

    // 0x14190a5c8: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x7c;
    *(uint8_t*)0x7fff001fecfe = 0xce;
    *(uint8_t*)0x7fff001fecfd = 0x8c;
    *(uint8_t*)0x7fff001fecfc = 0xe8;
    *(uint8_t*)0x7fff001fecfb = 0xdd;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0xea;
    *(uint64_t*)0x7fff001fecf8 = v3315;

    // 0x14190a5da: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3347;

    // 0x14190a5ec: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x14190a601: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2899;

    // 0x14190a614: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0xfd15eb5b;

    // 0x14190a63f: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xf9d19d34;

    // 0x14190a648: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x62e62cc;

    // 0x14190a6d7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x2a;
    *(uint8_t*)0x7fff001fed0e = 0x61;
    *(uint8_t*)0x7fff001fed0d = 0x2;
    *(uint8_t*)0x7fff001fed0c = 0x89;
    *(uint8_t*)0x7fff001fed0b = 0x49;
    *(uint8_t*)0x7fff001fed0a = 0x17;
    *(uint8_t*)0x7fff001fed09 = 0xdf;
    *(uint64_t*)0x7fff001fed08 = v3715;

    // 0x14190a6e2: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14190a722: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x49;
    *(uint8_t*)0x7fff001fed16 = 0xf3;
    *(uint8_t*)0x7fff001fed15 = 0x1d;
    *(uint8_t*)0x7fff001fed14 = 0xa2;
    *(uint8_t*)0x7fff001fed13 = 0x93;
    *(uint8_t*)0x7fff001fed12 = 0x78;
    *(uint8_t*)0x7fff001fed11 = 0xbb;
    *(uint64_t*)0x7fff001fed10 = v3799;

    // 0x14190a72d: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14190a770: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x72;
    *(uint8_t*)0x7fff001fed1e = 0xe7;
    *(uint8_t*)0x7fff001fed1d = 0x47;
    *(uint8_t*)0x7fff001fed1c = 0x27;
    *(uint8_t*)0x7fff001fed1b = 0xfc;
    *(uint8_t*)0x7fff001fed1a = 0x78;
    *(uint8_t*)0x7fff001fed19 = 0x93;
    *(uint64_t*)0x7fff001fed18 = v3890;

    // 0x14190a77f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3910;

    // 0x14190a788: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3925;

    // 0x14190a7a8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe5d0fbd818496725;

    // 0x14190a7ab: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14190a7bb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe5d0fbd818496726;

    // 0x14190a7e8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3993;

    // 0x14190a81d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x83;
    *(uint8_t*)0x7fff001fed2e = 0x31;
    *(uint8_t*)0x7fff001fed2d = 0x73;
    *(uint8_t*)0x7fff001fed2c = 0x17;
    *(uint8_t*)0x7fff001fed2b = 0x22;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0x15;
    *(uint64_t*)0x7fff001fed28 = v4087;

    // 0x14190a877: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t397;
    *(uint8_t*)0x7fff001fee16 = t398;
    *(uint8_t*)0x7fff001fee15 = t399;
    *(uint8_t*)0x7fff001fee14 = t400;
    *(uint8_t*)0x7fff001fee13 = t401;
    *(uint8_t*)0x7fff001fee12 = t402;
    *(uint8_t*)0x7fff001fee11 = t403;
    *(uint64_t*)0x7fff001fee10 = v4178;

    // 0x14190a885: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t404;
    *(uint8_t*)0x7fff001fed26 = t405;
    *(uint8_t*)0x7fff001fed25 = t406;
    *(uint8_t*)0x7fff001fed24 = t407;
    *(uint8_t*)0x7fff001fed23 = t408;
    *(uint8_t*)0x7fff001fed22 = t409;
    *(uint8_t*)0x7fff001fed21 = t410;
    *(uint64_t*)0x7fff001fed20 = v4195;

    // 0x14190a89c: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x9a8e646fac9a6dc6;

    // 0x14190a8a2: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4235;

    // 0x14190a8a9: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0xfb;
    *(uint8_t*)0x7fff001fed9e = 0xb;
    *(uint8_t*)0x7fff001fed9d = 0x42;
    *(uint8_t*)0x7fff001fed9c = 0xb0;
    *(uint8_t*)0x7fff001fed9b = 0xa2;
    *(uint8_t*)0x7fff001fed9a = 0x3f;
    *(uint8_t*)0x7fff001fed99 = 0x3b;
    *(uint64_t*)0x7fff001fed98 = v4248;

    // 0x14190a8b4: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t411;
    *(uint8_t*)0x7fff001fed76 = t412;
    *(uint8_t*)0x7fff001fed75 = t413;
    *(uint8_t*)0x7fff001fed74 = t414;
    *(uint8_t*)0x7fff001fed73 = t415;
    *(uint8_t*)0x7fff001fed72 = t416;
    *(uint8_t*)0x7fff001fed71 = t417;
    *(uint64_t*)0x7fff001fed70 = v4261;

    // 0x14190a8bf: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t418;
    *(uint8_t*)0x7fff001fee26 = t419;
    *(uint8_t*)0x7fff001fee25 = t420;
    *(uint8_t*)0x7fff001fee24 = t421;
    *(uint8_t*)0x7fff001fee23 = t422;
    *(uint8_t*)0x7fff001fee22 = t423;
    *(uint8_t*)0x7fff001fee21 = t424;
    *(uint64_t*)0x7fff001fee20 = v4274;

    // 0x14190a8c7: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t425;
    *(uint8_t*)0x7fff001fee0e = t426;
    *(uint8_t*)0x7fff001fee0d = t427;
    *(uint8_t*)0x7fff001fee0c = t428;
    *(uint8_t*)0x7fff001fee0b = t429;
    *(uint8_t*)0x7fff001fee0a = t430;
    *(uint8_t*)0x7fff001fee09 = t431;
    *(uint64_t*)0x7fff001fee08 = v4287;

    // 0x14190a8d2: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t432;
    *(uint8_t*)0x7fff001fedce = t433;
    *(uint8_t*)0x7fff001fedcd = t434;
    *(uint8_t*)0x7fff001fedcc = t435;
    *(uint8_t*)0x7fff001fedcb = t436;
    *(uint8_t*)0x7fff001fedca = t437;
    *(uint8_t*)0x7fff001fedc9 = t438;
    *(uint64_t*)0x7fff001fedc8 = v4300;

    // 0x14190a8e4: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t439;
    *(uint8_t*)0x7fff001fed36 = t440;
    *(uint8_t*)0x7fff001fed35 = t441;
    *(uint8_t*)0x7fff001fed34 = t442;
    *(uint8_t*)0x7fff001fed33 = t443;
    *(uint8_t*)0x7fff001fed32 = t444;
    *(uint8_t*)0x7fff001fed31 = t445;
    *(uint64_t*)0x7fff001fed30 = v4315;

    // 0x14190a8f2: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v4328;

    // 0x14190a907: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4343;

    // 0x14190a965: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4135;

    // 0x14190a98d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x90;
    *(uint8_t*)0x7fff001fedc6 = 0x97;
    *(uint8_t*)0x7fff001fedc5 = 0x27;
    *(uint8_t*)0x7fff001fedc4 = 0x9d;
    *(uint8_t*)0x7fff001fedc3 = 0xbf;
    *(uint8_t*)0x7fff001fedc2 = 0xc4;
    *(uint8_t*)0x7fff001fedc1 = 0xb4;
    *(uint64_t*)0x7fff001fedc0 = v4448;

    // 0x14190aa8d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t453;
    *(uint8_t*)0x7fff001fed46 = t454;
    *(uint8_t*)0x7fff001fed45 = t455;
    *(uint8_t*)0x7fff001fed44 = t456;
    *(uint8_t*)0x7fff001fed43 = t457;
    *(uint8_t*)0x7fff001fed42 = t458;
    *(uint8_t*)0x7fff001fed41 = t459;
    *(uint64_t*)0x7fff001fed40 = v4830;

    // 0x14190aae2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t460;
    *(uint8_t*)0x7fff001fed4e = t461;
    *(uint8_t*)0x7fff001fed4d = t462;
    *(uint8_t*)0x7fff001fed4c = t463;
    *(uint8_t*)0x7fff001fed4b = t464;
    *(uint8_t*)0x7fff001fed4a = t465;
    *(uint8_t*)0x7fff001fed49 = t466;
    *(uint64_t*)0x7fff001fed48 = v4914;

    // 0x14190aaf1: and ecx, edi
    *(bytes<0>*)<sym> = t467;

    // 0x14190aaf3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t468;
    *(uint8_t*)0x7fff001fedbe = t469;
    *(uint8_t*)0x7fff001fedbd = t470;
    *(uint8_t*)0x7fff001fedbc = t471;
    *(uint8_t*)0x7fff001fedbb = t472;
    *(uint8_t*)0x7fff001fedba = t473;
    *(uint8_t*)0x7fff001fedb9 = t474;
    *(uint64_t*)0x7fff001fedb8 = v4937;

    // 0x14190ab23: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5000;

    // 0x14190ab3a: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t475;

    // 0x14190ab3d: and ecx, edx
    *(bytes<0>*)<sym> = t476;

    // 0x14190ab45: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4892;

    // 0x14190ab5f: cmp r14d, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x14190ab66: add edi, esi
    *(bytes<0>*)<sym> = t478;

    // 0x14190ab6b: and edx, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x14190ab80: add eax, r14d
    *(bytes<0>*)<sym> = t480;

    // 0x14190ab86: cmp r10d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x14190ab8f: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t482;

    // 0x14190ab98: and edx, esi
    *(bytes<0>*)<sym> = t483;

    // 0x14190ab9a: or edx, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x14190ab9d: add edx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x14190ac6d: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t486;
    *(uint8_t*)0x7fff001fed86 = t487;
    *(uint8_t*)0x7fff001fed85 = t488;
    *(uint8_t*)0x7fff001fed84 = t489;
    *(uint8_t*)0x7fff001fed83 = t490;
    *(uint8_t*)0x7fff001fed82 = t491;
    *(uint8_t*)0x7fff001fed81 = t492;
    *(uint64_t*)0x7fff001fed80 = v5356;

    // 0x14190ac96: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4558;

    // 0x14190acb4: cmp r10, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x14190acc8: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5546;

    // 0x14190acfb: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t494;
    *(uint8_t*)0x7fff001fed6e = t495;
    *(uint8_t*)0x7fff001fed6d = t496;
    *(uint8_t*)0x7fff001fed6c = t497;
    *(uint8_t*)0x7fff001fed6b = t498;
    *(uint8_t*)0x7fff001fed6a = t499;
    *(uint8_t*)0x7fff001fed69 = t500;
    *(uint64_t*)0x7fff001fed68 = v5617;

    // 0x14190ae14: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5939;

    // 0x14190af74: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6359;

    // 0x14190afbb: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t501;
    *(uint8_t*)0x7fff001fedfe = t502;
    *(uint8_t*)0x7fff001fedfd = t503;
    *(uint8_t*)0x7fff001fedfc = t504;
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint64_t*)0x7fff001fedf8 = v6445;

    // 0x14190affc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t508;
    *(uint8_t*)0x7fff001fed8e = t509;
    *(uint8_t*)0x7fff001fed8d = t510;
    *(uint8_t*)0x7fff001fed8c = t511;
    *(uint8_t*)0x7fff001fed8b = t512;
    *(uint8_t*)0x7fff001fed8a = t513;
    *(uint8_t*)0x7fff001fed89 = t514;
    *(uint64_t*)0x7fff001fed88 = v6545;

    // 0x14190b015: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6582;

    // 0x14190b03e: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14190b044: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14190b118: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6387;

    // 0x14190b132: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6968;

    // 0x14190b159: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t515;
    *(uint8_t*)0x7fff001fee26 = t516;
    *(uint8_t*)0x7fff001fee25 = t517;
    *(uint8_t*)0x7fff001fee24 = t518;
    *(uint8_t*)0x7fff001fee23 = t519;
    *(uint8_t*)0x7fff001fee22 = t520;
    *(uint8_t*)0x7fff001fee21 = t521;
    *(uint64_t*)0x7fff001fee20 = v7046;

    // 0x14190b16a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7078;

    // 0x14190b171: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7096;

    // 0x14190b19a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t522;
    *(uint8_t*)0x7fff001fee0e = t523;
    *(uint8_t*)0x7fff001fee0d = t524;
    *(uint8_t*)0x7fff001fee0c = t525;
    *(uint8_t*)0x7fff001fee0b = t526;
    *(uint8_t*)0x7fff001fee0a = t527;
    *(uint8_t*)0x7fff001fee09 = t528;
    *(uint64_t*)0x7fff001fee08 = v7144;

    // 0x14190b1a8: or eax, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x14190b1ab: lea r11d, [r15 + r12]
    *(bytes<0>*)<sym> = t529;

    // 0x14190b1bf: and edi, eax
    *(bytes<0>*)<sym> = t530;

    // 0x14190b1de: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t531;

    // 0x14190b1e2: or edx, eax
    *(bytes<0>*)<sym> = t531;

    // 0x14190b1e6: cmp ebx, edi
    *(bytes<0>*)<sym> = t532;

    // 0x14190b1ee: cmp r11d, edi
    *(bytes<0>*)<sym> = t532;

    // 0x14190b1f4: add r8d, esi
    *(bytes<0>*)<sym> = t533;

    // 0x14190b1fa: and edi, r14d
    *(bytes<0>*)<sym> = t534;

    // 0x14190b1fd: sub r8d, edx
    *(bytes<0>*)<sym> = t535;

    // 0x14190b200: sub r8d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x14190b203: and r14d, r8d
    *(bytes<0>*)<sym> = t537;

    // 0x14190b218: or r8d, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x14190b21d: cmp r9d, edi
    *(bytes<0>*)<sym> = t539;

    // 0x14190b223: add eax, esi
    *(bytes<0>*)<sym> = t540;

    // 0x14190b228: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t541;

    // 0x14190b231: and r9d, esi
    *(bytes<0>*)<sym> = t542;

    // 0x14190b234: or r9d, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x14190b239: cmp r14d, edi
    *(bytes<0>*)<sym> = t544;

    // 0x14190b23f: add edx, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x14190b241: neg edx
    *(bytes<0>*)<sym> = t546;

    // 0x14190b245: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t547;

    // 0x14190b24e: and ecx, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x14190b250: or ecx, eax
    *(bytes<0>*)<sym> = t549;

    // 0x14190b252: add ecx, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x14190b255: add r15d, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x14190b258: add r15d, r9d
    *(bytes<0>*)<sym> = t551;

    // 0x14190b25b: sub r15d, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x14190b414: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t553;
    *(uint8_t*)0x7fff001fee46 = t554;
    *(uint8_t*)0x7fff001fee45 = t555;
    *(uint8_t*)0x7fff001fee44 = t556;
    *(uint8_t*)0x7fff001fee43 = t557;
    *(uint8_t*)0x7fff001fee42 = t558;
    *(uint8_t*)0x7fff001fee41 = t559;
    *(uint64_t*)0x7fff001fee40 = v7964;

    // 0x14190b418: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6960;

    // 0x14190b421: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t560;
    *(uint8_t*)0x7fff001fee76 = t561;
    *(uint8_t*)0x7fff001fee75 = t562;
    *(uint8_t*)0x7fff001fee74 = t563;
    *(uint8_t*)0x7fff001fee73 = t564;
    *(uint8_t*)0x7fff001fee72 = t565;
    *(uint8_t*)0x7fff001fee71 = t566;
    *(uint64_t*)0x7fff001fee70 = v7988;

    // 0x14190b42a: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t567;
    *(uint8_t*)0x7fff001feece = t568;
    *(uint8_t*)0x7fff001feecd = t569;
    *(uint8_t*)0x7fff001feecc = t570;
    *(uint8_t*)0x7fff001feecb = t571;
    *(uint8_t*)0x7fff001feeca = t572;
    *(uint8_t*)0x7fff001feec9 = t573;
    *(uint64_t*)0x7fff001feec8 = v8001;

    // 0x14190b432: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t574;
    *(uint8_t*)0x7fff001fef2e = t575;
    *(uint8_t*)0x7fff001fef2d = t576;
    *(uint8_t*)0x7fff001fef2c = t577;
    *(uint8_t*)0x7fff001fef2b = t578;
    *(uint8_t*)0x7fff001fef2a = t579;
    *(uint8_t*)0x7fff001fef29 = t580;
    *(uint64_t*)0x7fff001fef28 = v7573;

    // 0x14190b43a: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t581;
    *(uint8_t*)0x7fff001fef36 = t582;
    *(uint8_t*)0x7fff001fef35 = t583;
    *(uint8_t*)0x7fff001fef34 = t584;
    *(uint8_t*)0x7fff001fef33 = t585;
    *(uint8_t*)0x7fff001fef32 = t586;
    *(uint8_t*)0x7fff001fef31 = t587;
    *(uint64_t*)0x7fff001fef30 = v7898;

    // 0x14190b445: movzx ecx, cl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x14190b448: and ecx, eax
    *(bytes<0>*)<sym> = t590;

    // 0x14190b46c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t591;
    *(uint8_t*)0x7fff001fefb6 = t592;
    *(uint8_t*)0x7fff001fefb5 = t593;
    *(uint8_t*)0x7fff001fefb4 = t594;
    *(uint8_t*)0x7fff001fefb3 = t595;
    *(uint8_t*)0x7fff001fefb2 = t596;
    *(uint8_t*)0x7fff001fefb1 = t597;
    *(uint64_t*)0x7fff001fefb0 = v8090;

    // 0x14190b4f5: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8232;

    // 0x14190b522: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8275;

    // 0x1404436da: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1404436df;

    // 0x1404436e7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1404436eb;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t598;
    *(uint8_t*)0x7fff001feff6 = t599;
    *(uint8_t*)0x7fff001feff5 = t600;
    *(uint8_t*)0x7fff001feff4 = t601;
    *(uint8_t*)0x7fff001feff3 = t602;
    *(uint8_t*)0x7fff001feff2 = t603;
    *(uint8_t*)0x7fff001feff1 = t604;
    *(uint64_t*)0x7fff001feff0 = v8490;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t605;
    *(uint8_t*)0x7fff001fefee = t606;
    *(uint8_t*)0x7fff001fefed = t607;
    *(uint8_t*)0x7fff001fefec = t608;
    *(uint8_t*)0x7fff001fefeb = t609;
    *(uint8_t*)0x7fff001fefea = t610;
    *(uint8_t*)0x7fff001fefe9 = t611;
    *(uint64_t*)0x7fff001fefe8 = v8498;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t612;
    *(uint8_t*)0x7fff001fefe6 = t613;
    *(uint8_t*)0x7fff001fefe5 = t614;
    *(uint8_t*)0x7fff001fefe4 = t615;
    *(uint8_t*)0x7fff001fefe3 = t616;
    *(uint8_t*)0x7fff001fefe2 = t617;
    *(uint8_t*)0x7fff001fefe1 = t618;
    *(uint64_t*)0x7fff001fefe0 = v8530;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v8528;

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
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;
```
