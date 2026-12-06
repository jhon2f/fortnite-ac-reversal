# Devirtualized pseudocode — chain driver_14047c40f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047c40f` |
| seed | `0xf95aa9370dfa4937` |
| insns_emulated | `3765` |
| expected_insns | `1065` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a64` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1032 |
| raw mem_writes | 6511 |
| stmts after lifting | 2425 |
| constant-only writes before fold | 1229 |
| constant-only writes after fold  | 1229 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 613 |
| CSE duplicate RHS avoided | 92 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a66
```

## CSE common sub-expressions

```
    t1 = (v3662 + v3401)
    t2 = (v2892 - v3688)
    t3 = (v3704 + v3696)
    t4 = (v4616 ^ v4612)
    t5 = (v4618 * v4612)
    t6 = (v4629 >> 0x3c)
    t7 = (v4638 >> 0x20)
    t8 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
    t9 = (v4647 ^ v4625)
   t10 = (v4663 ^ v4661)
   t11 = (v4667 * v4661)
   t12 = (v4678 >> 0x3c)
   t13 = (v4687 >> 0x20)
   t14 = (v4689 >> (zext<64>(extract<7:0>(v4680)) & 0x3f))
   t15 = (v4654 * v4612)
   t16 = (v4696 ^ v4674)
   t17 = (v4707 * v4661)
   t18 = (v4703 ^ v4714)
   t19 = (v4727 ^ v4725)
   t20 = (v4729 * v4725)
   t21 = (v4740 >> 0x3c)
   t22 = (v4749 >> 0x20)
   t23 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t24 = (v4765 + v4718)
   t25 = (v4758 ^ v4736)
   t26 = (v4775 * v4725)
   t27 = (v4782 ^ v4714)
   t28 = (v4793 ^ v4786)
   t29 = (v4804 ^ v4802)
   t30 = (v4806 * v4802)
   t31 = (v4817 >> 0x3c)
   t32 = (v4826 >> 0x20)
   t33 = (v4828 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t34 = (v4835 ^ v4813)
   t35 = (v4842 * v4802)
   t36 = (v4849 ^ v4714)
   t37 = (v4860 ^ v4853)
   t38 = (v4862 | v4795)
   t39 = concat(0x0, ((v4881 == 1) ? 0x1 : 0x0))
   t40 = (v4887 ^ v4885)
   t41 = (v4889 * v4885)
   t42 = (v4900 >> 0x3c)
   t43 = (v4909 >> 0x20)
   t44 = (v4911 >> (zext<64>(extract<7:0>(v4902)) & 0x3f))
   t45 = (v4918 ^ v4896)
   t46 = (v4938 * v4885)
   t47 = (v4945 ^ v4714)
   t48 = concat(0x0, ((v4964 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4976)
   t50 = (v4767 * v4984)
   t51 = (v5236 - v5208)
   t52 = (v5246 + v5208)
   t53 = (v5438 - v5445)
   t54 = (v5461 + v5453)
   t55 = (v5479 ^ v5475)
   t56 = (v5481 * v5475)
   t57 = (v5492 >> 0x3c)
   t58 = (v5501 >> 0x20)
   t59 = (v5503 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
   t60 = (v5510 ^ v5488)
   t61 = (v5525 * v5475)
   t62 = (v5538 ^ v5536)
   t63 = (v5542 * v5536)
   t64 = (v5553 >> 0x3c)
   t65 = (v5562 >> 0x20)
   t66 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
   t67 = (v5571 ^ v5549)
   t68 = (v5578 * v5536)
   t69 = (v5532 ^ v5585)
   t70 = (v5596 ^ v5589)
   t71 = (v5477 ^ v5605)
   t72 = (v5607 * v5605)
   t73 = (v5618 >> 0x3c)
   t74 = (v5627 >> 0x20)
   t75 = (v5629 >> (zext<64>(extract<7:0>(v5620)) & 0x3f))
   t76 = (v5636 ^ v5614)
   t77 = (v5643 * v5605)
   t78 = (v5650 ^ v5585)
   t79 = (v5663 ^ v5661)
   t80 = (v5667 * v5661)
   t81 = (v5678 >> 0x3c)
   t82 = (v5687 >> 0x20)
   t83 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
   t84 = (v5703 ^ v5654)
   t85 = (v5705 | v5598)
   t86 = (v5696 ^ v5674)
   t87 = (v5719 * v5661)
   t88 = (v5726 ^ v5585)
   t89 = (v5737 ^ v5730)
   t90 = (v5757 - v5517)
   t91 = (v5739 | v5712)
   t92 = concat(0x0, ((v5796 == 1) ? 0x1 : 0x0))
   t93 = (v5804 ^ v5802)
   t94 = (v5806 * v5802)
   t95 = (v5817 >> 0x3c)
   t96 = (v5826 >> 0x20)
   t97 = (v5828 >> (zext<64>(extract<7:0>(v5819)) & 0x3f))
   t98 = (v5835 ^ v5813)
   t99 = (v5862 * v5802)
  t100 = (v5869 ^ v5585)
  t101 = (v5891 - v5517)
  t102 = (v5913 ^ v5909)
  t103 = (v5915 * v5909)
  t104 = (v5926 >> 0x3c)
  t105 = (v5935 >> 0x20)
  t106 = (v5937 >> (zext<64>(extract<7:0>(v5928)) & 0x3f))
  t107 = (v5951 + v5901)
  t108 = (v5944 ^ v5922)
  t109 = (v5961 * v5909)
  t110 = (v5974 ^ v5972)
  t111 = (v5976 * v5972)
  t112 = (v5987 >> 0x3c)
  t113 = (v5996 >> 0x20)
  t114 = (v5998 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
  t115 = (v6005 ^ v5983)
  t116 = (v6012 * v5972)
  t117 = (v6019 ^ v5968)
  t118 = (v6032 ^ v6030)
  t119 = (v6036 * v6030)
  t120 = (v6047 >> 0x3c)
  t121 = (v6056 >> 0x20)
  t122 = (v6058 >> (zext<64>(extract<7:0>(v6049)) & 0x3f))
  t123 = (v6072 ^ v6023)
  t124 = (v6065 ^ v6043)
  t125 = (v6081 * v6030)
  t126 = (v6088 ^ v5968)
  t127 = (v6099 ^ v6092)
  t128 = (v6101 | v6074)
  t129 = (v6117 ^ v6115)
  t130 = (v6121 * v6115)
  t131 = (v6132 >> 0x3c)
  t132 = (v6141 >> 0x20)
  t133 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
  t134 = (v6150 ^ v6128)
  t135 = (v6157 * v6115)
  t136 = (v6164 ^ v5968)
  t137 = (v6175 ^ v6168)
  t138 = (v6209 - v6201)
  t139 = (v6177 | v6108)
  t140 = concat(0x0, ((v6248 == 1) ? 0x1 : 0x0))
  t141 = (v6256 ^ v6254)
  t142 = (v6258 * v6254)
  t143 = (v6269 >> 0x3c)
  t144 = (v6278 >> 0x20)
  t145 = (v6280 >> (zext<64>(extract<7:0>(v6271)) & 0x3f))
  t146 = (v6287 ^ v6265)
  t147 = (v6312 * v6254)
  t148 = (v6319 ^ v5968)
  t149 = (v6323 - v5517)
  t150 = (v6362 + v6354)
  t151 = (v6201 + v2805)
  t152 = (v6380 + v6392)
  t153 = zext<?>(v6425)
  t154 = zext<?>(v6428)
  t155 = zext<?>(v6438)
  t156 = zext<?>(v6441)
  t157 = zext<?>(v6449)
  t158 = zext<?>(v6458)
  t159 = zext<?>(v6467)
  t160 = zext<?>(v6475)
  t161 = zext<?>(v6484)
  t162 = zext<?>(v6487)
  t163 = zext<?>(v6496)
  t164 = (v6504 >> 0x15)
  t165 = zext<?>(v6513)
  t166 = zext<?>(v6516)
  t167 = (v6524 >> 0x14)
  t168 = zext<?>(v6533)
  t169 = concat(0x0, (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v6566)
  t171 = zext<?>(v6577)
  t172 = zext<?>(v6586)
  t173 = (v6587 << 0x15)
  t174 = (v6497 | v6597)
  t175 = zext<?>(v6611)
  t176 = (v6619 >> 0x2a)
  t177 = zext<?>(v6628)
  t178 = zext<?>(v6631)
  t179 = (v6639 >> 0x29)
  t180 = zext<?>(v6648)
  t181 = zext<?>(v6656)
  t182 = concat(0x0, (((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6681)
  t184 = zext<?>(v6689)
  t185 = concat(0x0, ((v6710 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6714)
  t187 = zext<?>(v6717)
  t188 = zext<?>(v6725)
  t189 = zext<?>(v6741)
  t190 = (v6750 & v6604)
  t191 = zext<?>(v6761)
  t192 = zext<?>(v6770)
  t193 = (v6771 << 0x2a)
  t194 = (v6752 | v6781)
  t195 = (v6795 >> 0x3e)
  t196 = (v6804 >> 0x3f)
  t197 = zext<?>(v6813)
  t198 = zext<?>(v6821)
  t199 = zext<?>(v6829)
  t200 = concat(extract<63:8>(v6814), (extract<7:0>(v6813) ^ 0x18))
  t201 = concat(extract<63:8>(v6797), (((~(v6855) & ~(v6859)) == 1) ? 0x1 : 0x0))
  t202 = concat(extract<63:8>(v6797), ((((~(v6855) & ~(v6859)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6813) ^ 0x18)))
  t203 = concat(0x0, (((v6710 == 1) ? 0x1 : 0x0) & (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0)))
  t204 = concat(0x0, ((((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0) | (((v6710 == 1) ? 0x1 : 0x0) & (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))))
  t205 = zext<?>(v6884)
  t206 = zext<?>(v6892)
  t207 = concat(extract<63:8>(v6893), ((v6906 == 1) ? 0x1 : 0x0))
  t208 = concat(extract<63:8>(v6893), (((v6906 == 1) ? 0x1 : 0x0) & ((((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0) | (((v6710 == 1) ? 0x1 : 0x0) & (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0)))))
  t209 = concat(0x0, (((~(v6919) & ~(v6923)) == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((((~(v6919) & ~(v6923)) == 1) ? 0x1 : 0x0) | (((v6906 == 1) ? 0x1 : 0x0) & ((((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0) | (((v6710 == 1) ? 0x1 : 0x0) & (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))))))
  t211 = concat(0x0, (((((~(v6919) & ~(v6923)) == 1) ? 0x1 : 0x0) | (((v6906 == 1) ? 0x1 : 0x0) & ((((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0) | (((v6710 == 1) ? 0x1 : 0x0) & (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6855) & ~(v6859)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6813) ^ 0x18))))
  t212 = concat(0x0, ~((((((~(v6919) & ~(v6923)) == 1) ? 0x1 : 0x0) | (((v6906 == 1) ? 0x1 : 0x0) & ((((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0) | (((v6710 == 1) ? 0x1 : 0x0) & (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6855) & ~(v6859)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6813) ^ 0x18)))))
  t213 = zext<?>(v6944)
  t214 = (v6945 << 0x3f)
  t215 = ((extract<0:0>((v6788 >> 0x3f)) == 0) ? v6788 : (v6788 & (v6788 - 0x8000000000000000)))
  t216 = (v6955 | v6947)
  t217 = (v6964 - v6957)
  t218 = (v6974 * v6976)
  t219 = (v6957 + v6978)
  t220 = -(v6982)
  t221 = (v7001 + v6999)
  t222 = (v6982 + v7077)
  t223 = (v7009 - v7077)
  t224 = (v7077 + v6978)
  t225 = (v6966 - v7097)
  t226 = (v7178 - v7180)
  t227 = (v7300 | v6976)
  t228 = (v7316 - v6423)
  t229 = (v7326 * v7318)
  t230 = (v7333 + v6423)
  t231 = zext<?>(v7351)
  t232 = zext<?>(v7359)
  t233 = zext<?>(v7376)
  t234 = zext<?>(v7379)
  t235 = zext<?>(v7387)
  t236 = (v7411 >> 0x1f)
  t237 = zext<?>(v7420)
  t238 = zext<?>(v7423)
  t239 = zext<?>(v7431)
  t240 = zext<?>(v7434)
  t241 = concat(0x0, (((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v7486)
  t243 = zext<?>(v7502)
  t244 = zext<?>(v7511)
  t245 = (v7503 << 0x1f)
  t246 = (v7349 >> 0x3e)
  t247 = concat(0x0, extract<7:0>(v7533))
  t248 = concat(extract<63:8>(v7424), 0x0)
  t249 = concat(extract<63:8>(v7670), (((~(v7638) & ~(v7642)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v7696)
  t251 = zext<?>(v7705)
  t252 = concat(0x53e4ca0db5590e, ((v7719 == 1) ? 0x1 : 0x0))
  t253 = concat(0x0, v7548)
  t254 = concat(0x0, ((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7719 == 1) ? 0x1 : 0x0)))
  t255 = concat(0x0, (((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7719 == 1) ? 0x1 : 0x0)) | (((~(v7638) & ~(v7642)) == 1) ? 0x1 : 0x0)))
  t256 = concat(0x0, ((((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7719 == 1) ? 0x1 : 0x0)) | (((~(v7638) & ~(v7642)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7533)))
  t257 = concat(0x0, (v7548 - ((((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7719 == 1) ? 0x1 : 0x0)) | (((~(v7638) & ~(v7642)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7533))))
  t258 = (v7771 & v7526)
  t259 = zext<?>(v7781)
  t260 = (v7782 << 0x3e)
  t261 = (v7773 | v7784)
  t262 = (v7798 - v7791)
  t263 = (v7853 * v7855)
  t264 = (v7861 + v7857)
  t265 = (v7857 - v7871)
  t266 = (v7883 + v7875)
  t267 = (v7905 + v7897)
  t268 = (v7921 + v7929)
  t269 = (v7931 + 0xb636c)
  t270 = (v7964 | v7855)
  t271 = (v7966 * v7845)
  t272 = (v7956 - v7973)
  t273 = (v7977 + v4523)
  t274 = (v8006 - v7973)
  t275 = (v7973 + v3567)
  t276 = (v8065 - v8063)
  t277 = (v8148 + v5873)
  t278 = (v8175 * v7855)
  t279 = (v8189 + v8181)
  t280 = (v8177 + v2983)
  t281 = (v8203 + v7871)
  t282 = (v8251 + v8243)
  t283 = (v8253 + v7646)
  t284 = (v8435 * v8433)
  t285 = (v8441 >> 0x20)
  t286 = (v8450 >> 0x3c)
  t287 = (v8443 >> (zext<64>(extract<7:0>(v8452)) & 0x3f))
  t288 = (v8459 ^ v8437)
  t289 = (v8468 * v8433)
  t290 = (v8475 ^ v8429)
  t291 = (v8431 << 0x30)
  t292 = (v8486 | v8325)
  t293 = (v8500 * v8479)
  t294 = -(v8502)
  t295 = (v8518 * v8479)
  t296 = (v8524 ^ v8429)
  t297 = (v8526 ^ v8520)
  t298 = (v8540 * v8479)
  t299 = (v8546 - v8542)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2050)
  t308 = extract<55:48>(v2050)
  t309 = extract<47:40>(v2050)
  t310 = extract<39:32>(v2050)
  t311 = extract<31:24>(v2050)
  t312 = extract<23:16>(v2050)
  t313 = extract<15:8>(v2050)
  t314 = extract<63:56>(v2054)
  t315 = extract<55:48>(v2054)
  t316 = extract<47:40>(v2054)
  t317 = extract<39:32>(v2054)
  t318 = extract<31:24>(v2054)
  t319 = extract<23:16>(v2054)
  t320 = extract<15:8>(v2054)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2056)
  t329 = extract<55:48>(v2056)
  t330 = extract<47:40>(v2056)
  t331 = extract<39:32>(v2056)
  t332 = extract<31:24>(v2056)
  t333 = extract<23:16>(v2056)
  t334 = extract<15:8>(v2056)
  t335 = extract<63:56>(v2051)
  t336 = extract<55:48>(v2051)
  t337 = extract<47:40>(v2051)
  t338 = extract<39:32>(v2051)
  t339 = extract<31:24>(v2051)
  t340 = extract<23:16>(v2051)
  t341 = extract<15:8>(v2051)
  t342 = extract<63:56>(v2053)
  t343 = extract<55:48>(v2053)
  t344 = extract<47:40>(v2053)
  t345 = extract<39:32>(v2053)
  t346 = extract<31:24>(v2053)
  t347 = extract<23:16>(v2053)
  t348 = extract<15:8>(v2053)
  t349 = extract<63:56>(v2055)
  t350 = extract<55:48>(v2055)
  t351 = extract<47:40>(v2055)
  t352 = extract<39:32>(v2055)
  t353 = extract<31:24>(v2055)
  t354 = extract<23:16>(v2055)
  t355 = extract<15:8>(v2055)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = extract<63:56>(v2403)
  t364 = extract<55:48>(v2403)
  t365 = extract<47:40>(v2403)
  t366 = extract<39:32>(v2403)
  t367 = extract<31:24>(v2403)
  t368 = extract<23:16>(v2403)
  t369 = extract<15:8>(v2403)
  t370 = extract<63:56>(v2059)
  t371 = extract<55:48>(v2059)
  t372 = extract<47:40>(v2059)
  t373 = extract<39:32>(v2059)
  t374 = extract<31:24>(v2059)
  t375 = extract<23:16>(v2059)
  t376 = extract<15:8>(v2059)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = extract<63:56>(v2818)
  t385 = extract<55:48>(v2818)
  t386 = extract<47:40>(v2818)
  t387 = extract<39:32>(v2818)
  t388 = extract<31:24>(v2818)
  t389 = extract<23:16>(v2818)
  t390 = extract<15:8>(v2818)
  t391 = extract<63:56>(v2831)
  t392 = extract<55:48>(v2831)
  t393 = extract<47:40>(v2831)
  t394 = extract<39:32>(v2831)
  t395 = extract<31:24>(v2831)
  t396 = extract<23:16>(v2831)
  t397 = extract<15:8>(v2831)
  t398 = extract<63:56>(v2957)
  t399 = extract<55:48>(v2957)
  t400 = extract<47:40>(v2957)
  t401 = extract<39:32>(v2957)
  t402 = extract<31:24>(v2957)
  t403 = extract<23:16>(v2957)
  t404 = extract<15:8>(v2957)
  t405 = extract<63:56>(v2970)
  t406 = extract<55:48>(v2970)
  t407 = extract<47:40>(v2970)
  t408 = extract<39:32>(v2970)
  t409 = extract<31:24>(v2970)
  t410 = extract<23:16>(v2970)
  t411 = extract<15:8>(v2970)
  t412 = extract<63:56>(v2996)
  t413 = extract<55:48>(v2996)
  t414 = extract<47:40>(v2996)
  t415 = extract<39:32>(v2996)
  t416 = extract<31:24>(v2996)
  t417 = extract<23:16>(v2996)
  t418 = extract<15:8>(v2996)
  t419 = extract<63:56>(v3024)
  t420 = extract<55:48>(v3024)
  t421 = extract<47:40>(v3024)
  t422 = extract<39:32>(v3024)
  t423 = extract<31:24>(v3024)
  t424 = extract<23:16>(v3024)
  t425 = extract<15:8>(v3024)
  t426 = extract<63:56>(v3037)
  t427 = extract<55:48>(v3037)
  t428 = extract<47:40>(v3037)
  t429 = extract<39:32>(v3037)
  t430 = extract<31:24>(v3037)
  t431 = extract<23:16>(v3037)
  t432 = extract<15:8>(v3037)
  t433 = extract<63:56>(v3050)
  t434 = extract<55:48>(v3050)
  t435 = extract<47:40>(v3050)
  t436 = extract<39:32>(v3050)
  t437 = extract<31:24>(v3050)
  t438 = extract<23:16>(v3050)
  t439 = extract<15:8>(v3050)
  t440 = extract<63:56>(v3063)
  t441 = extract<55:48>(v3063)
  t442 = extract<47:40>(v3063)
  t443 = extract<39:32>(v3063)
  t444 = extract<31:24>(v3063)
  t445 = extract<23:16>(v3063)
  t446 = extract<15:8>(v3063)
  t447 = extract<63:56>(v3022)
  t448 = extract<55:48>(v3022)
  t449 = extract<47:40>(v3022)
  t450 = extract<39:32>(v3022)
  t451 = extract<31:24>(v3022)
  t452 = extract<23:16>(v3022)
  t453 = extract<15:8>(v3022)
  t454 = extract<63:56>(v3401)
  t455 = extract<55:48>(v3401)
  t456 = extract<47:40>(v3401)
  t457 = extract<39:32>(v3401)
  t458 = extract<31:24>(v3401)
  t459 = extract<23:16>(v3401)
  t460 = extract<15:8>(v3401)
  t461 = extract<63:56>(v3742)
  t462 = extract<55:48>(v3742)
  t463 = extract<47:40>(v3742)
  t464 = extract<39:32>(v3742)
  t465 = extract<31:24>(v3742)
  t466 = extract<23:16>(v3742)
  t467 = extract<15:8>(v3742)
  t468 = (v4949 - v4956)
  t469 = (extract<31:0>(v4974) & extract<31:0>(v4883))
  t470 = extract<63:56>(v4977)
  t471 = extract<55:48>(v4977)
  t472 = extract<47:40>(v4977)
  t473 = extract<39:32>(v4977)
  t474 = extract<31:24>(v4976)
  t475 = extract<23:16>(v4976)
  t476 = extract<15:8>(v4976)
  t477 = extract<63:56>(v5873)
  t478 = extract<55:48>(v5873)
  t479 = extract<47:40>(v5873)
  t480 = extract<39:32>(v5873)
  t481 = extract<31:24>(v5873)
  t482 = extract<23:16>(v5873)
  t483 = extract<15:8>(v5873)
  t484 = extract<63:56>(v6402)
  t485 = extract<55:48>(v6402)
  t486 = extract<47:40>(v6402)
  t487 = extract<39:32>(v6402)
  t488 = extract<31:24>(v6402)
  t489 = extract<23:16>(v6402)
  t490 = extract<15:8>(v6402)
  t491 = extract<31:0>(v6423)
  t492 = (v6425 & 0x1fffff)
  t493 = (v6438 & 0x179d4)
  t494 = (v6441 + v6441)
  t495 = (0x179d4 + extract<31:0>(v6423))
  t496 = (v6458 & 0x1fffff)
  t497 = -(v6449)
  t498 = extract<31:0>((v6423 + v6476))
  t499 = (v6484 + 0x179d4)
  t500 = (v6487 & 0x1fffff)
  t501 = extract<31:0>(v6506)
  t502 = (v6513 & 0x1fffff)
  t503 = (extract<31:0>(v6526) & 0x139450)
  t504 = (v6496 - v6467)
  t505 = (v6467 - v6428)
  t506 = ((extract<31:0>(v6506) + 0x9ca28) + zext<?>(v6560))
  t507 = (v6566 - v6533)
  t508 = (v6577 - extract<31:0>(v6556))
  t509 = (v6586 & 0x1fffff)
  t510 = extract<31:0>(v6621)
  t511 = (v6628 & 0x1fffff)
  t512 = (extract<31:0>(v6641) & 0x19305e)
  t513 = (v6566 & 0x1fffff)
  t514 = (v6611 - v6656)
  t515 = (v6533 | extract<31:0>(v6556))
  t516 = -(v6681)
  t517 = (v6689 & 0x1fffff)
  t518 = extract<31:0>(v6712)
  t519 = (v6714 & extract<31:0>(v6556))
  t520 = (v6717 | extract<31:0>(v6679))
  t521 = (v6656 - v6516)
  t522 = ((extract<31:0>(v6621) + 0x1c982f) + zext<?>(v6735))
  t523 = (v6741 - v6648)
  t524 = (v6761 - v6725)
  t525 = (extract<31:0>(v6806) ^ extract<31:0>(v6797))
  t526 = (v6770 & 0x1fffff)
  t527 = (v6741 & 0x1fffff)
  t528 = (v6631 - v6829)
  t529 = (v6725 | v6648)
  t530 = -(v6884)
  t531 = (v6892 & 0x1fffff)
  t532 = (v6821 - v6829)
  t533 = ~((((((~(v6919) & ~(v6923)) == 1) ? 0x1 : 0x0) | (((v6906 == 1) ? 0x1 : 0x0) & ((((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0) | (((v6710 == 1) ? 0x1 : 0x0) & (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6855) & ~(v6859)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6813) ^ 0x18))))
  t534 = zext<?>(v6943)
  t535 = extract<63:56>(v7281)
  t536 = extract<55:48>(v7281)
  t537 = extract<47:40>(v7281)
  t538 = extract<39:32>(v7281)
  t539 = extract<31:24>(v7281)
  t540 = extract<23:16>(v7281)
  t541 = extract<15:8>(v7281)
  t542 = extract<31:0>(v7349)
  t543 = (v7376 & 0x7fffffff)
  t544 = (v7359 & 0x7fffffff)
  t545 = extract<31:0>(v7413)
  t546 = (v7420 & 0x7fffffff)
  t547 = -(v7387)
  t548 = (v7431 & 0x7fffffff)
  t549 = -(extract<31:0>(v7474))
  t550 = (0x7fffffff & v7502)
  t551 = extract<63:56>(v7533)
  t552 = extract<55:48>(v7533)
  t553 = extract<47:40>(v7533)
  t554 = extract<39:32>(v7533)
  t555 = extract<31:24>(v7533)
  t556 = extract<23:16>(v7533)
  t557 = extract<15:8>(v7533)
  t558 = (v7511 - v7486)
  t559 = extract<63:56>(v7646)
  t560 = extract<55:48>(v7646)
  t561 = extract<47:40>(v7646)
  t562 = extract<39:32>(v7646)
  t563 = extract<31:24>(v7646)
  t564 = extract<23:16>(v7646)
  t565 = extract<15:8>(v7646)
  t566 = extract<63:56>(v7161)
  t567 = extract<55:48>(v7161)
  t568 = extract<47:40>(v7161)
  t569 = extract<39:32>(v7161)
  t570 = extract<31:24>(v7161)
  t571 = extract<23:16>(v7161)
  t572 = extract<15:8>(v7161)
  t573 = extract<63:56>(v7670)
  t574 = extract<55:48>(v7670)
  t575 = extract<47:40>(v7670)
  t576 = extract<39:32>(v7670)
  t577 = extract<31:24>(v7670)
  t578 = extract<23:16>(v7670)
  t579 = extract<15:8>(v7670)
  t580 = extract<63:56>(v7337)
  t581 = extract<55:48>(v7337)
  t582 = extract<47:40>(v7337)
  t583 = extract<39:32>(v7337)
  t584 = extract<31:24>(v7337)
  t585 = extract<23:16>(v7337)
  t586 = extract<15:8>(v7337)
  t587 = (v7434 + extract<31:0>(v7474))
  t588 = -(v7696)
  t589 = (v7705 & 0x7fffffff)
  t590 = (v7548 - ((((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7719 == 1) ? 0x1 : 0x0)) | (((~(v7638) & ~(v7642)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7533)))
  t591 = zext<?>(v7780)
  t592 = extract<63:56>(v7814)
  t593 = extract<55:48>(v7814)
  t594 = extract<47:40>(v7814)
  t595 = extract<39:32>(v7814)
  t596 = extract<31:24>(v7814)
  t597 = extract<23:16>(v7814)
  t598 = extract<15:8>(v7814)
  t599 = extract<63:56>(v8044)
  t600 = extract<55:48>(v8044)
  t601 = extract<47:40>(v8044)
  t602 = extract<39:32>(v8044)
  t603 = extract<31:24>(v8044)
  t604 = extract<23:16>(v8044)
  t605 = extract<15:8>(v8044)
  t606 = extract<63:56>(v8079)
  t607 = extract<55:48>(v8079)
  t608 = extract<47:40>(v8079)
  t609 = extract<39:32>(v8079)
  t610 = extract<31:24>(v8079)
  t611 = extract<23:16>(v8079)
  t612 = extract<15:8>(v8079)
  t613 = extract<63:56>(v8156)
  t614 = extract<55:48>(v8156)
  t615 = extract<47:40>(v8156)
  t616 = extract<39:32>(v8156)
  t617 = extract<31:24>(v8156)
  t618 = extract<23:16>(v8156)
  t619 = extract<15:8>(v8156)
  t620 = extract<63:56>(v8307)
  t621 = extract<55:48>(v8307)
  t622 = extract<47:40>(v8307)
  t623 = extract<39:32>(v8307)
  t624 = extract<31:24>(v8307)
  t625 = extract<23:16>(v8307)
  t626 = extract<15:8>(v8307)
  t627 = extract<63:56>(v8315)
  t628 = extract<55:48>(v8315)
  t629 = extract<47:40>(v8315)
  t630 = extract<39:32>(v8315)
  t631 = extract<31:24>(v8315)
  t632 = extract<23:16>(v8315)
  t633 = extract<15:8>(v8315)
  t634 = extract<63:56>(v8347)
  t635 = extract<55:48>(v8347)
  t636 = extract<47:40>(v8347)
  t637 = extract<39:32>(v8347)
  t638 = extract<31:24>(v8347)
  t639 = extract<23:16>(v8347)
  t640 = extract<15:8>(v8347)
  t641 = extract<63:56>(v8345)
  t642 = extract<55:48>(v8345)
  t643 = extract<47:40>(v8345)
  t644 = extract<39:32>(v8345)
  t645 = extract<31:24>(v8345)
  t646 = extract<23:16>(v8345)
  t647 = extract<15:8>(v8345)
  t648 = extract<7:0>(v8493)
  t649 = (0x2 * extract<7:0>(v8493))
  t650 = (0x3 * extract<7:0>(v8493))
  t651 = (0x4 * extract<7:0>(v8493))
  t652 = (0x5 * extract<7:0>(v8493))
  t653 = (0x6 * extract<7:0>(v8493))
  t654 = (0x7 * extract<7:0>(v8493))
  t655 = (0x8 * extract<7:0>(v8493))
  t656 = (0x9 * extract<7:0>(v8493))
  t657 = (0xa * extract<7:0>(v8493))
  t658 = (0xb * extract<7:0>(v8493))
  t659 = (0xc * extract<7:0>(v8493))
  t660 = (0xd * extract<7:0>(v8493))
  t661 = (0xe * extract<7:0>(v8493))
  t662 = (0xf * extract<7:0>(v8493))
  t663 = (0x10 * extract<7:0>(v8493))
  t664 = (0x11 * extract<7:0>(v8493))
  t665 = (0x12 * extract<7:0>(v8493))
  t666 = (0x13 * extract<7:0>(v8493))
  t667 = (0x14 * extract<7:0>(v8493))
  t668 = (0x15 * extract<7:0>(v8493))
  t669 = (0x16 * extract<7:0>(v8493))
  t670 = (0x17 * extract<7:0>(v8493))
  t671 = (0x18 * extract<7:0>(v8493))
  t672 = (0x19 * extract<7:0>(v8493))
  t673 = (0x1a * extract<7:0>(v8493))
  t674 = (0x1b * extract<7:0>(v8493))
  t675 = (0x1c * extract<7:0>(v8493))
  t676 = (0x1d * extract<7:0>(v8493))
  t677 = (0x1e * extract<7:0>(v8493))
  t678 = (0x1f * extract<7:0>(v8493))
  t679 = (0x20 * extract<7:0>(v8493))
  t680 = (0x21 * extract<7:0>(v8493))
  t681 = (0x22 * extract<7:0>(v8493))
  t682 = (0x23 * extract<7:0>(v8493))
  t683 = (0x24 * extract<7:0>(v8493))
  t684 = (0x25 * extract<7:0>(v8493))
  t685 = (0x26 * extract<7:0>(v8493))
  t686 = (0x27 * extract<7:0>(v8493))
  t687 = (0x28 * extract<7:0>(v8493))
  t688 = (0x29 * extract<7:0>(v8493))
  t689 = (0x2a * extract<7:0>(v8493))
  t690 = (0x2b * extract<7:0>(v8493))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419fd798: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e60fd5: mov rbp, rsp
    rbp = v2783;

    // 0x141e60fdf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e60fea: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e60ff6: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141e60fff: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141e61007: mov r10, r12
    r10 = v2673;

    // 0x141e6100a: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x141e6104b: mov rsi, r13
    rsi = v2892;

    // 0x141e61051: mov rax, rsi
    rax = v2896;

    // 0x141e61068: imul r9, r14
    r9 = v2916;

    // 0x141e61079: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x141e61081: mov rdx, qword ptr [r10 + 0x88]
    rdx = v2058;

    // 0x141e6108f: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x141e6109a: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x141e610a8: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x141e610b3: mov r9, qword ptr [r10 + 0xf8]
    r9 = v2053;

    // 0x141e610ba: mov r11, qword ptr [r10 + 0x100]
    r11 = v2055;

    // 0x141e610c8: mov rax, qword ptr [r10 + 0x150]
    rax = v2403;

    // 0x141e610d6: mov r15, qword ptr [r10 + 0x158]
    r15 = v2059;

    // 0x141e610e1: mov r15, qword ptr [r10 + 0x170]
    r15 = v2049;

    // 0x141e610ef: mov r15, qword ptr [r10 + 0x198]
    r15 = v2729;

    // 0x141e61118: mov r10, rsi
    r10 = v2896;

    // 0x141e6112b: imul r11, r14
    r11 = v3123;

    // 0x141e61150: mov r10, rsi
    r10 = v2896;

    // 0x141e61163: imul r11, r14
    r11 = v3185;

    // 0x141e61188: mov r9, rsi
    r9 = v2896;

    // 0x141e6119b: imul r10, r14
    r10 = v3247;

    // 0x141e611c0: mov r8, rsi
    r8 = v2896;

    // 0x141e611d3: imul r9, r14
    r9 = v3309;

    // 0x141e611f8: mov r8, rsi
    r8 = v2896;

    // 0x141e6120b: imul r9, r14
    r9 = v3371;

    // 0x141e6121f: mov rcx, qword ptr [rbp - 8]
    rcx = v3050;

    // 0x141e61234: mov r8, rsi
    r8 = v2896;

    // 0x141e61247: imul r9, r14
    r9 = v3435;

    // 0x141e612a4: mov r15, rbx
    r15 = v2844;

    // 0x141e612b2: mov rax, r14
    rax = v2890;

    // 0x141e612b5: imul rdi, r14
    rdi = v3557;

    // 0x141e612de: mov rdi, r13
    rdi = v2892;

    // 0x141e612e1: mov r14, qword ptr [rbp - 0x60]
    r14 = v2983;

    // 0x141e612e8: mov r8, rdi
    r8 = v3610;

    // 0x141e612fb: imul r10, rax
    r10 = v3630;

    // 0x141e612ff: mov rdx, rax
    rdx = v3559;

    // 0x141e61327: add r10, rcx
    r10 = t1;

    // 0x141e6132a: sub r13, r10
    r13 = t2;

    // 0x141e61337: add r11, r13
    r11 = t3;

    // 0x141e6133f: mov rcx, rax
    rcx = v3686;

    // 0x141e6134e: add r11, r10
    r11 = v3688;

    // 0x141e61362: mov r10, rdi
    r10 = v3610;

    // 0x141e6137c: add rax, r11
    rax = v3794;

    // 0x141e613a7: add rax, r10
    rax = v3852;

    // 0x141e613dc: imul rax, rdx
    rax = v3907;

    // 0x141e6141d: sub rsi, r8
    rsi = v3999;

    // 0x141e61430: add rax, r8
    rax = v4025;

    // 0x141e61437: add rax, rdi
    rax = v4033;

    // 0x141e61472: mov rax, qword ptr [rbp - 0x50]
    rax = v3009;

    // 0x141e61476: mov rdi, rax
    rdi = v4111;

    // 0x141e614a6: add r12, r8
    r12 = v4124;

    // 0x141e614a9: imul r11, rdx
    r11 = v4103;

    // 0x141e614de: mov r15, r12
    r15 = v4143;

    // 0x141e614eb: mov r8, r12
    r8 = v4143;

    // 0x141e6150c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3567;

    // 0x141e6153e: mov r14, r12
    r14 = v4143;

    // 0x141e61545: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2848;

    // 0x141e615c4: mov rax, rdx
    rax = v4523;

    // 0x141e615e4: mov r14, qword ptr [rbp - 0x10]
    r14 = v3686;

    // 0x141e615ec: add rax, rsi
    rax = v4579;

    // 0x141e61600: mov r9, qword ptr [rbp - 0x90]
    r9 = v3063;

    // 0x141e61607: mov rax, r9
    rax = v4614;

    // 0x141e6160a: xor rax, r8
    rax = t4;

    // 0x141e6160d: imul rax, r8
    rax = t5;

    // 0x141e61611: mov rcx, rax
    rcx = v4625;

    // 0x141e61614: shr rcx, 0x3c
    rcx = t6;

    // 0x141e61618: mov rdi, rax
    rdi = v4625;

    // 0x141e6161b: shr rdi, 0x20
    rdi = t7;

    // 0x141e6161f: shr rdi, cl
    rdi = t8;

    // 0x141e61622: xor rdi, rax
    rdi = t9;

    // 0x141e6162f: mov rsi, r9
    rsi = v4614;

    // 0x141e61632: mov rdx, r9
    rdx = v4614;

    // 0x141e61635: xor rsi, rax
    rsi = t10;

    // 0x141e61638: imul rsi, rax
    rsi = t11;

    // 0x141e6163c: mov rcx, rsi
    rcx = v4674;

    // 0x141e6163f: shr rcx, 0x3c
    rcx = t12;

    // 0x141e61643: mov r9, rsi
    r9 = v4674;

    // 0x141e61646: shr r9, 0x20
    r9 = t13;

    // 0x141e6164a: shr r9, cl
    r9 = t14;

    // 0x141e6164d: imul rdi, r8
    rdi = t15;

    // 0x141e61651: xor r9, rsi
    r9 = t16;

    // 0x141e61654: imul r9, rax
    r9 = t17;

    // 0x141e61658: xor rdi, r9
    rdi = t18;

    // 0x141e61665: mov rsi, rdx
    rsi = v4665;

    // 0x141e61668: xor rsi, rax
    rsi = t19;

    // 0x141e6166b: imul rsi, rax
    rsi = t20;

    // 0x141e6166f: mov rcx, rsi
    rcx = v4736;

    // 0x141e61672: shr rcx, 0x3c
    rcx = t21;

    // 0x141e61676: mov r8, rsi
    r8 = v4736;

    // 0x141e61679: shr r8, 0x20
    r8 = t22;

    // 0x141e6167d: shr r8, cl
    r8 = t23;

    // 0x141e6168a: add r11, rdi
    r11 = t24;

    // 0x141e6168d: xor r8, rsi
    r8 = t25;

    // 0x141e61690: imul r8, rax
    r8 = t26;

    // 0x141e61694: xor r8, r9
    r8 = t27;

    // 0x141e616a1: xor rax, r8
    rax = t28;

    // 0x141e616ae: mov rdi, rdx
    rdi = v4665;

    // 0x141e616b1: xor rdi, rsi
    rdi = t29;

    // 0x141e616b4: imul rdi, rsi
    rdi = t30;

    // 0x141e616b8: mov rcx, rdi
    rcx = v4813;

    // 0x141e616bb: shr rcx, 0x3c
    rcx = t31;

    // 0x141e616bf: mov r8, rdi
    r8 = v4813;

    // 0x141e616c2: shr r8, 0x20
    r8 = t32;

    // 0x141e616c6: shr r8, cl
    r8 = t33;

    // 0x141e616c9: xor r8, rdi
    r8 = t34;

    // 0x141e616cc: imul r8, rsi
    r8 = t35;

    // 0x141e616d0: xor r8, r9
    r8 = t36;

    // 0x141e616dd: xor rcx, r8
    rcx = t37;

    // 0x141e616e2: or rcx, rax
    rcx = t38;

    // 0x141e616e5: sete dil
    rdi = t39;

    // 0x141e616f3: mov rsi, rdx
    rsi = v4665;

    // 0x141e616f6: xor rsi, rax
    rsi = t40;

    // 0x141e616f9: imul rsi, rax
    rsi = t41;

    // 0x141e616fd: mov rcx, rsi
    rcx = v4896;

    // 0x141e61700: shr rcx, 0x3c
    rcx = t42;

    // 0x141e61704: mov r8, rsi
    r8 = v4896;

    // 0x141e61707: shr r8, 0x20
    r8 = t43;

    // 0x141e6170b: shr r8, cl
    r8 = t44;

    // 0x141e61718: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3009;

    // 0x141e6171c: mov r10, qword ptr [rbp - 8]
    r10 = v3742;

    // 0x141e61724: xor r8, rsi
    r8 = t45;

    // 0x141e61727: imul r8, rax
    r8 = t46;

    // 0x141e6172b: xor r8, r9
    r8 = t47;

    // 0x141e61745: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3802;

    // 0x141e61752: sete al
    rax = t48;

    // 0x141e61755: and eax, edi
    rax = t49;

    // 0x141e61757: mov r10, rax
    r10 = v4977;

    // 0x141e61768: mov rax, rcx
    rax = v4970;

    // 0x141e6176b: mov rdx, rcx
    rdx = v4970;

    // 0x141e6176e: xor rax, rdi
    rax = v4997;

    // 0x141e61775: mov rcx, rax
    rcx = v5010;

    // 0x141e6177c: mov rsi, rax
    rsi = v5010;

    // 0x141e61793: mov r9, rdx
    r9 = v5001;

    // 0x141e61796: xor r9, r8
    r9 = v5046;

    // 0x141e6179d: mov rcx, r9
    rcx = v5057;

    // 0x141e617a4: mov rax, r9
    rax = v5057;

    // 0x141e617c6: mov r8, rdx
    r8 = v5001;

    // 0x141e617c9: xor r8, rdi
    r8 = v5108;

    // 0x141e617d0: mov rcx, r8
    rcx = v5119;

    // 0x141e617d7: mov r9, r8
    r9 = v5119;

    // 0x141e617ee: mov rsi, rcx
    rsi = v5150;

    // 0x141e61816: imul r11, r10
    r11 = t50;

    // 0x141e6181a: mov r12, r13
    r12 = v4367;

    // 0x141e61820: mov r15, qword ptr [rbp - 0x20]
    r15 = v3642;

    // 0x141e61835: sub r9, r11
    r9 = t51;

    // 0x141e61838: imul r9, rcx
    r9 = v5238;

    // 0x141e6183c: mov rcx, rsi
    rcx = v5157;

    // 0x141e6184f: mov rdi, rdx
    rdi = v5001;

    // 0x141e61852: mov r10, rdx
    r10 = v5001;

    // 0x141e61859: xor rdi, rsi
    rdi = v5261;

    // 0x141e61860: mov rcx, rdi
    rcx = v5285;

    // 0x141e61867: mov r8, rdi
    r8 = v5285;

    // 0x141e61878: mov rsi, r15
    rsi = v5216;

    // 0x141e618a3: mov r8, rdx
    r8 = v5367;

    // 0x141e618b4: mov rsi, r10
    rsi = v5265;

    // 0x141e618b7: xor rsi, rdx
    rsi = v5387;

    // 0x141e618be: mov rcx, rsi
    rcx = v5398;

    // 0x141e618c5: mov rdi, rsi
    rdi = v5398;

    // 0x141e618d9: add r9, r11
    r9 = t52;

    // 0x141e618dc: sub rdi, r9
    rdi = t53;

    // 0x141e618e9: add r15, rdi
    r15 = t54;

    // 0x141e618fa: mov r8, qword ptr [rbp - 0x88]
    r8 = v2970;

    // 0x141e61901: mov rdx, r8
    rdx = v5477;

    // 0x141e61904: xor rdx, rax
    rdx = t55;

    // 0x141e61907: imul rdx, rax
    rdx = t56;

    // 0x141e6190b: mov rcx, rdx
    rcx = v5488;

    // 0x141e6190e: shr rcx, 0x3c
    rcx = t57;

    // 0x141e61912: mov rsi, rdx
    rsi = v5488;

    // 0x141e61915: shr rsi, 0x20
    rsi = t58;

    // 0x141e61919: shr rsi, cl
    rsi = t59;

    // 0x141e6191c: add r15, r9
    r15 = v5445;

    // 0x141e6191f: xor rsi, rdx
    rsi = t60;

    // 0x141e61922: imul rsi, rax
    rsi = t61;

    // 0x141e61930: mov rdi, r8
    rdi = v5477;

    // 0x141e61933: mov r9, r8
    r9 = v5477;

    // 0x141e61936: xor rdi, rax
    rdi = t62;

    // 0x141e61939: imul rdi, rax
    rdi = t63;

    // 0x141e6193d: mov rcx, rdi
    rcx = v5549;

    // 0x141e61940: shr rcx, 0x3c
    rcx = t64;

    // 0x141e61944: mov rdx, rdi
    rdx = v5549;

    // 0x141e61947: shr rdx, 0x20
    rdx = t65;

    // 0x141e6194b: shr rdx, cl
    rdx = t66;

    // 0x141e6194e: xor rdx, rdi
    rdx = t67;

    // 0x141e61951: imul rdx, rax
    rdx = t68;

    // 0x141e61955: xor rsi, rdx
    rsi = t69;

    // 0x141e61962: xor rax, rsi
    rax = t70;

    // 0x141e6196f: xor r8, rdi
    r8 = t71;

    // 0x141e61972: imul r8, rdi
    r8 = t72;

    // 0x141e61976: mov rcx, r8
    rcx = v5614;

    // 0x141e61979: shr rcx, 0x3c
    rcx = t73;

    // 0x141e6197d: mov rsi, r8
    rsi = v5614;

    // 0x141e61980: shr rsi, 0x20
    rsi = t74;

    // 0x141e61984: shr rsi, cl
    rsi = t75;

    // 0x141e61987: xor rsi, r8
    rsi = t76;

    // 0x141e6198a: imul rsi, rdi
    rsi = t77;

    // 0x141e6198e: xor rsi, rdx
    rsi = t78;

    // 0x141e6199b: mov r8, r9
    r8 = v5540;

    // 0x141e6199e: mov r11, r9
    r11 = v5540;

    // 0x141e619a1: xor r8, rdi
    r8 = t79;

    // 0x141e619a4: imul r8, rdi
    r8 = t80;

    // 0x141e619a8: mov rcx, r8
    rcx = v5674;

    // 0x141e619ab: shr rcx, 0x3c
    rcx = t81;

    // 0x141e619af: mov r9, r8
    r9 = v5674;

    // 0x141e619b2: shr r9, 0x20
    r9 = t82;

    // 0x141e619b6: shr r9, cl
    r9 = t83;

    // 0x141e619c3: xor rcx, rsi
    rcx = t84;

    // 0x141e619c6: or rcx, rax
    rcx = t85;

    // 0x141e619c9: xor r9, r8
    r9 = t86;

    // 0x141e619cc: imul r9, rdi
    r9 = t87;

    // 0x141e619d0: xor r9, rdx
    r9 = t88;

    // 0x141e619dd: xor rsi, r9
    rsi = t89;

    // 0x141e619e0: mov r10, r14
    r10 = v4587;

    // 0x141e619f3: sub rax, r15
    rax = t90;

    // 0x141e61a03: or rsi, rcx
    rsi = t91;

    // 0x141e61a06: sete dil
    rdi = t92;

    // 0x141e61a0a: mov r9, rdi
    r9 = v5798;

    // 0x141e61a17: mov rdi, r11
    rdi = v5665;

    // 0x141e61a1a: xor rdi, rsi
    rdi = t93;

    // 0x141e61a1d: imul rdi, rsi
    rdi = t94;

    // 0x141e61a21: mov rcx, rdi
    rcx = v5813;

    // 0x141e61a24: shr rcx, 0x3c
    rcx = t95;

    // 0x141e61a28: mov r8, rdi
    r8 = v5813;

    // 0x141e61a2b: shr r8, 0x20
    r8 = t96;

    // 0x141e61a2f: shr r8, cl
    r8 = t97;

    // 0x141e61a35: mov r10, r9
    r10 = v5842;

    // 0x141e61a3c: xor r8, rdi
    r8 = t98;

    // 0x141e61a3f: imul r8, rsi
    r8 = t99;

    // 0x141e61a43: xor r8, rdx
    r8 = t100;

    // 0x141e61a4d: mov rsi, r8
    rsi = v5873;

    // 0x141e61a50: sub rsi, r15
    rsi = t101;

    // 0x141e61a53: sub rsi, rax
    rsi = v5893;

    // 0x141e61a60: mov r9, qword ptr [rbp - 0x38]
    r9 = v2957;

    // 0x141e61a64: mov r8, r9
    r8 = v5911;

    // 0x141e61a67: xor r8, rdi
    r8 = t102;

    // 0x141e61a6a: imul r8, rdi
    r8 = t103;

    // 0x141e61a6e: mov rcx, r8
    rcx = v5922;

    // 0x141e61a71: shr rcx, 0x3c
    rcx = t104;

    // 0x141e61a75: mov rbx, r8
    rbx = v5922;

    // 0x141e61a78: shr rbx, 0x20
    rbx = t105;

    // 0x141e61a7c: shr rbx, cl
    rbx = t106;

    // 0x141e61a89: add rdx, rsi
    rdx = t107;

    // 0x141e61a8c: xor rbx, r8
    rbx = t108;

    // 0x141e61a8f: imul rbx, rdi
    rbx = t109;

    // 0x141e61a9d: mov r8, r9
    r8 = v5911;

    // 0x141e61aa0: xor r8, rdi
    r8 = t110;

    // 0x141e61aa3: imul r8, rdi
    r8 = t111;

    // 0x141e61aa7: mov rcx, r8
    rcx = v5983;

    // 0x141e61aaa: shr rcx, 0x3c
    rcx = t112;

    // 0x141e61aae: mov rsi, r8
    rsi = v5983;

    // 0x141e61ab1: shr rsi, 0x20
    rsi = t113;

    // 0x141e61ab5: shr rsi, cl
    rsi = t114;

    // 0x141e61ab8: xor rsi, r8
    rsi = t115;

    // 0x141e61abb: imul rsi, rdi
    rsi = t116;

    // 0x141e61abf: xor rsi, rbx
    rsi = t117;

    // 0x141e61acc: mov r8, r9
    r8 = v5911;

    // 0x141e61acf: mov r11, r9
    r11 = v5911;

    // 0x141e61ad2: xor r8, rdi
    r8 = t118;

    // 0x141e61ad5: imul r8, rdi
    r8 = t119;

    // 0x141e61ad9: mov rcx, r8
    rcx = v6043;

    // 0x141e61adc: shr rcx, 0x3c
    rcx = t120;

    // 0x141e61ae0: mov r9, r8
    r9 = v6043;

    // 0x141e61ae3: shr r9, 0x20
    r9 = t121;

    // 0x141e61ae7: shr r9, cl
    r9 = t122;

    // 0x141e61af4: xor rcx, rsi
    rcx = t123;

    // 0x141e61af7: xor r9, r8
    r9 = t124;

    // 0x141e61afa: imul r9, rdi
    r9 = t125;

    // 0x141e61afe: xor r9, rbx
    r9 = t126;

    // 0x141e61b0b: xor rdi, r9
    rdi = t127;

    // 0x141e61b0e: or rdi, rcx
    rdi = t128;

    // 0x141e61b1b: mov r8, r11
    r8 = v6034;

    // 0x141e61b1e: mov r13, r11
    r13 = v6034;

    // 0x141e61b21: xor r8, rsi
    r8 = t129;

    // 0x141e61b24: imul r8, rsi
    r8 = t130;

    // 0x141e61b28: mov rcx, r8
    rcx = v6128;

    // 0x141e61b2b: shr rcx, 0x3c
    rcx = t131;

    // 0x141e61b2f: mov r9, r8
    r9 = v6128;

    // 0x141e61b32: shr r9, 0x20
    r9 = t132;

    // 0x141e61b36: shr r9, cl
    r9 = t133;

    // 0x141e61b39: xor r9, r8
    r9 = t134;

    // 0x141e61b3c: imul r9, rsi
    r9 = t135;

    // 0x141e61b40: xor r9, rbx
    r9 = t136;

    // 0x141e61b4d: xor rcx, r9
    rcx = t137;

    // 0x141e61b54: mov r10, qword ptr [rbp - 0x18]
    r10 = v3986;

    // 0x141e61b62: add r11, r15
    r11 = v5517;

    // 0x141e61b6f: sub rsi, r11
    rsi = t138;

    // 0x141e61b81: or rcx, rdi
    rcx = t139;

    // 0x141e61b84: sete r8b
    r8 = t140;

    // 0x141e61b88: mov r14, r8
    r14 = v6250;

    // 0x141e61b95: mov r8, r13
    r8 = v6119;

    // 0x141e61b98: xor r8, rdi
    r8 = t141;

    // 0x141e61b9b: imul r8, rdi
    r8 = t142;

    // 0x141e61b9f: mov rcx, r8
    rcx = v6265;

    // 0x141e61ba2: shr rcx, 0x3c
    rcx = t143;

    // 0x141e61ba6: mov r9, r8
    r9 = v6265;

    // 0x141e61ba9: shr r9, 0x20
    r9 = t144;

    // 0x141e61bad: shr r9, cl
    r9 = t145;

    // 0x141e61bb7: xor r9, r8
    r9 = t146;

    // 0x141e61bba: imul r9, rdi
    r9 = t147;

    // 0x141e61bbe: xor r9, rbx
    r9 = t148;

    // 0x141e61bc1: sub r9, r15
    r9 = t149;

    // 0x141e61bc4: sub r9, rax
    r9 = v6330;

    // 0x141e61bc7: sub r9, rdx
    r9 = v6338;

    // 0x141e61bca: sub r9, rsi
    r9 = v6346;

    // 0x141e61bd7: add rax, r9
    rax = t150;

    // 0x141e61bda: add r11, qword ptr [rbp - 0xa0]
    r11 = t151;

    // 0x141e61be1: add r11, rsi
    r11 = v6372;

    // 0x141e61bf2: add r11, rcx
    r11 = t152;

    // 0x141e61bf5: add r11, rax
    r11 = v6394;

    // 0x141e61c05: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2818;

    // 0x141e61c0c: mov ecx, r14d
    rcx = t153;

    // 0x141e61c0f: and ecx, r10d
    rcx = t154;

    // 0x141e61c17: mov eax, r14d
    rax = t155;

    // 0x141e61c1a: and eax, esi
    rax = t156;

    // 0x141e61c1c: add eax, eax
    rax = t157;

    // 0x141e61c1e: add esi, r14d
    rsi = t158;

    // 0x141e61c21: and esi, r10d
    rsi = t159;

    // 0x141e61c24: neg eax
    rax = t160;

    // 0x141e61c26: lea ebx, [r14 + rax]
    rbx = t161;

    // 0x141e61c2a: add ebx, 0x179d4
    rbx = t162;

    // 0x141e61c30: and ebx, r10d
    rbx = t163;

    // 0x141e61c33: mov rdx, r14
    rdx = v6423;

    // 0x141e61c36: shr rdx, 0x15
    rdx = t164;

    // 0x141e61c3a: mov r9d, edx
    r9 = t165;

    // 0x141e61c3d: and r9d, r10d
    r9 = t166;

    // 0x141e61c40: mov rax, r14
    rax = v6423;

    // 0x141e61c43: shr rax, 0x14
    rax = t167;

    // 0x141e61c47: and eax, 0x139450
    rax = t168;

    // 0x141e61c51: seta r8b
    r8 = t169;

    // 0x141e61c57: adc edx, 0x9ca28
    rdx = t170;

    // 0x141e61c5d: mov ecx, edx
    rcx = t170;

    // 0x141e61c5f: sub ecx, eax
    rcx = t171;

    // 0x141e61c61: sub ecx, r8d
    rcx = t172;

    // 0x141e61c64: mov r11d, ecx
    r11 = t172;

    // 0x141e61c67: shl rcx, 0x15
    rcx = t173;

    // 0x141e61c6b: or rbx, rcx
    rbx = t174;

    // 0x141e61c6e: and r11d, r10d
    r11 = t175;

    // 0x141e61c71: mov r15, r14
    r15 = v6423;

    // 0x141e61c74: shr r15, 0x2a
    r15 = t176;

    // 0x141e61c78: mov r13d, r15d
    r13 = t177;

    // 0x141e61c7b: and r13d, r10d
    r13 = t178;

    // 0x141e61c7e: mov rsi, r14
    rsi = v6423;

    // 0x141e61c81: shr rsi, 0x29
    rsi = t179;

    // 0x141e61c85: and esi, 0x19305e
    rsi = t180;

    // 0x141e61c8b: and edx, r10d
    rdx = t181;

    // 0x141e61c93: seta dil
    rdi = t182;

    // 0x141e61c97: or eax, r8d
    rax = t183;

    // 0x141e61c9a: neg eax
    rax = t184;

    // 0x141e61ca3: sete cl
    rcx = t185;

    // 0x141e61ca6: mov eax, ecx
    rax = t186;

    // 0x141e61ca8: and eax, r8d
    rax = t187;

    // 0x141e61cab: or eax, edi
    rax = t188;

    // 0x141e61cb0: adc r15d, 0x1c982f
    r15 = t189;

    // 0x141e61cc1: and rdx, rbx
    rdx = t190;

    // 0x141e61cc4: mov r11d, r15d
    r11 = t189;

    // 0x141e61cc7: sub r11d, esi
    r11 = t191;

    // 0x141e61cca: sub r11d, eax
    r11 = t192;

    // 0x141e61ccd: mov r9d, r11d
    r9 = t192;

    // 0x141e61cd0: shl r11, 0x2a
    r11 = t193;

    // 0x141e61cd4: or rdx, r11
    rdx = t194;

    // 0x141e61cd7: mov r11, r14
    r11 = v6423;

    // 0x141e61cda: shr r11, 0x3e
    r11 = t195;

    // 0x141e61cde: mov rbx, r14
    rbx = v6423;

    // 0x141e61ce1: shr rbx, 0x3f
    rbx = t196;

    // 0x141e61ce5: xor ebx, r11d
    rbx = t197;

    // 0x141e61ce8: and r9d, r10d
    r9 = t198;

    // 0x141e61ceb: and r15d, r10d
    r15 = t199;

    // 0x141e61cf5: xor bl, r10b
    rbx = t200;

    // 0x141e61cfb: seta r11b
    r11 = t201;

    // 0x141e61cff: xor r11b, bl
    r11 = t202;

    // 0x141e61d02: and cl, r8b
    rcx = t203;

    // 0x141e61d05: or dil, cl
    rdi = t204;

    // 0x141e61d08: or eax, esi
    rax = t205;

    // 0x141e61d0a: neg eax
    rax = t206;

    // 0x141e61d11: sete al
    rax = t207;

    // 0x141e61d14: and al, dil
    rax = t208;

    // 0x141e61d1a: seta cl
    rcx = t209;

    // 0x141e61d1d: or cl, al
    rcx = t210;

    // 0x141e61d1f: xor cl, r11b
    rcx = t211;

    // 0x141e61d22: not cl
    rcx = t212;

    // 0x141e61d24: movzx eax, cl
    rax = t213;

    // 0x141e61d27: shl rax, 0x3f
    rax = t214;

    // 0x141e61d2b: btr rdx, 0x3f
    rdx = t215;

    // 0x141e61d30: or rdx, rax
    rdx = t216;

    // 0x141e61d33: mov r11, r14
    r11 = v6423;

    // 0x141e61d36: sub r11, rdx
    r11 = t217;

    // 0x141e61d39: mov rsi, r11
    rsi = v6966;

    // 0x141e61d3c: mov r9, qword ptr [rbp - 0x80]
    r9 = v4977;

    // 0x141e61d40: imul rsi, r9
    rsi = t218;

    // 0x141e61d44: add rdx, rsi
    rdx = t219;

    // 0x141e61d47: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4143;

    // 0x141e61d56: sub rdi, rdx
    rdi = t220;

    // 0x141e61d59: add rdi, rax
    rdi = t221;

    // 0x141e61d5c: mov r13, qword ptr [rbp - 0x78]
    r13 = v5367;

    // 0x141e61d60: mov r8, r13
    r8 = v7017;

    // 0x141e61d63: mov r15, qword ptr [rbp - 0x28]
    r15 = v5218;

    // 0x141e61d67: or r8, r15
    r8 = v7021;

    // 0x141e61d6e: mov rcx, r12
    rcx = v5212;

    // 0x141e61d77: mov r12, qword ptr [rbp - 8]
    r12 = v5001;

    // 0x141e61d7b: mov rax, r12
    rax = v7058;

    // 0x141e61d81: sub rax, rdx
    rax = t220;

    // 0x141e61d84: imul rax, r8
    rax = v7069;

    // 0x141e61d88: add rdx, rax
    rdx = t222;

    // 0x141e61d8b: sub rdi, rax
    rdi = t223;

    // 0x141e61d8e: add rax, rsi
    rax = t224;

    // 0x141e61d91: sub r11, rax
    r11 = t225;

    // 0x141e61d94: mov rax, rdi
    rax = v7089;

    // 0x141e61d97: mov r8, qword ptr [rbp - 0x70]
    r8 = v5767;

    // 0x141e61d9f: add rdx, rax
    rdx = v7081;

    // 0x141e61da2: sub r11, rax
    r11 = v7105;

    // 0x141e61da5: mov rax, qword ptr [rbp - 0x18]
    rax = v6294;

    // 0x141e61da9: or rax, qword ptr [rbp - 0x20]
    rax = v5842;

    // 0x141e61dad: mov rcx, rax
    rcx = v7139;

    // 0x141e61db0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6219;

    // 0x141e61db4: or rcx, rbx
    rcx = v7148;

    // 0x141e61dbb: add r11, rdx
    r11 = v7121;

    // 0x141e61dbe: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5343;

    // 0x141e61dcc: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2831;

    // 0x141e61dd0: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3037;

    // 0x141e61dd7: sub rsi, rdi
    rsi = t226;

    // 0x141e61dda: mov rcx, r8
    rcx = v7115;

    // 0x141e61ddd: or rcx, rbx
    rcx = v7148;

    // 0x141e61df7: mov r8, qword ptr [rbp - 0x48]
    r8 = v3860;

    // 0x141e61e06: or rcx, rax
    rcx = v7139;

    // 0x141e61e11: or rdx, rcx
    rdx = v7234;

    // 0x141e61e18: mov rax, rsi
    rax = v7182;

    // 0x141e61e1f: add rax, rdi
    rax = v7180;

    // 0x141e61e26: mov rdi, r15
    rdi = v7021;

    // 0x141e61e29: or rdi, r9
    rdi = t227;

    // 0x141e61e2c: or rdi, rcx
    rdi = v7302;

    // 0x141e61e2f: mov rax, qword ptr [rbp - 0x88]
    rax = v2970;

    // 0x141e61e36: sub rax, r14
    rax = t228;

    // 0x141e61e39: or rdi, r13
    rdi = v7309;

    // 0x141e61e3c: imul rdi, rax
    rdi = t229;

    // 0x141e61e40: add rdi, r14
    rdi = t230;

    // 0x141e61e43: mov rcx, r12
    rcx = v7058;

    // 0x141e61e48: mov r14, qword ptr [rbp - 0x38]
    r14 = v2957;

    // 0x141e61e4c: or eax, r14d
    rax = t231;

    // 0x141e61e4f: lea edx, [r12 + r14]
    rdx = t232;

    // 0x141e61e53: mov rsi, r12
    rsi = v7058;

    // 0x141e61e56: mov ecx, edx
    rcx = t232;

    // 0x141e61e60: mov r8d, r14d
    r8 = t233;

    // 0x141e61e63: and r8d, r13d
    r8 = t234;

    // 0x141e61e66: and ecx, r13d
    rcx = t235;

    // 0x141e61e6c: mov r9, r12
    r9 = v7058;

    // 0x141e61e73: mov r10, r14
    r10 = v7349;

    // 0x141e61e76: shr r10, 0x1f
    r10 = t236;

    // 0x141e61e7a: mov r12d, r10d
    r12 = t237;

    // 0x141e61e7d: and r12d, r13d
    r12 = t238;

    // 0x141e61e80: lea eax, [r9 + r10]
    rax = t239;

    // 0x141e61e84: or r10d, r9d
    r10 = t240;

    // 0x141e61e94: seta r8b
    r8 = t241;

    // 0x141e61e98: add eax, ebx
    rax = t239;

    // 0x141e61e9a: mov ecx, eax
    rcx = t239;

    // 0x141e61e9c: and ecx, r13d
    rcx = t242;

    // 0x141e61ea2: sub eax, r8d
    rax = t243;

    // 0x141e61ea5: and r13d, eax
    r13 = t244;

    // 0x141e61ea8: shl rax, 0x1f
    rax = t245;

    // 0x141e61eac: or rdx, rax
    rdx = v7519;

    // 0x141e61eaf: shr r14, 0x3e
    r14 = t246;

    // 0x141e61ec1: or al, r14b
    rax = t247;

    // 0x141e61ec7: seta r12b
    r12 = t248;

    // 0x141e61ed5: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4045;

    // 0x141e61edc: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4593;

    // 0x141e61efe: mov r12, qword ptr [rbp - 0x110]
    r12 = v2846;

    // 0x141e61f05: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6402;

    // 0x141e61f15: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7281;

    // 0x141e61f1e: seta cl
    rcx = t249;

    // 0x141e61f29: add r10d, r8d
    r10 = t250;

    // 0x141e61f2c: neg r10d
    r10 = t251;

    // 0x141e61f36: sete sil
    rsi = t252;

    // 0x141e61f3a: mov rdi, qword ptr [rbp - 8]
    rdi = v7551;

    // 0x141e61f3e: add dil, byte ptr [rbp - 0x38]
    rdi = t253;

    // 0x141e61f42: add dil, bl
    rdi = t253;

    // 0x141e61f45: and r8b, sil
    r8 = t254;

    // 0x141e61f48: or r8b, cl
    r8 = t255;

    // 0x141e61f4b: add r8b, al
    r8 = t256;

    // 0x141e61f4e: sub dil, r8b
    rdi = t257;

    // 0x141e61f5b: and rax, rdx
    rax = t258;

    // 0x141e61f5e: movzx ecx, dil
    rcx = t259;

    // 0x141e61f62: shl rcx, 0x3e
    rcx = t260;

    // 0x141e61f66: or rax, rcx
    rax = t261;

    // 0x141e61f69: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2996;

    // 0x141e61f70: sub rcx, rax
    rcx = t262;

    // 0x141e61f73: mov r13, qword ptr [rbp - 0x30]
    r13 = v7257;

    // 0x141e61f7b: add rcx, rax
    rcx = v7791;

    // 0x141e61f86: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3009;

    // 0x141e61fa8: mov r11, qword ptr [rbp - 0x80]
    r11 = v4977;

    // 0x141e61fac: imul rdx, r11
    rdx = t263;

    // 0x141e61fba: add rax, rdx
    rax = t264;

    // 0x141e61fbd: imul rax, qword ptr [rbp - 0x28]
    rax = v7863;

    // 0x141e61fc2: sub rdx, rax
    rdx = t265;

    // 0x141e61fcf: add rdi, rdx
    rdi = t266;

    // 0x141e61fd7: sub rdx, rdi
    rdx = v7875;

    // 0x141e61fe4: add r8, rdx
    r8 = t267;

    // 0x141e61fe7: mov r10, qword ptr [rbp - 0x70]
    r10 = v5767;

    // 0x141e61fef: sub rdx, r8
    rdx = v7897;

    // 0x141e61ffc: lea r9, [rdx + rcx]
    r9 = t268;

    // 0x141e62000: add r9, 0xb636c
    r9 = t269;

    // 0x141e62007: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5842;

    // 0x141e6200f: or rcx, r10
    rcx = v7915;

    // 0x141e62012: mov r10, qword ptr [rbp - 0x118]
    r10 = v3506;

    // 0x141e62020: mov r15, qword ptr [rbp - 0x40]
    r15 = v7023;

    // 0x141e62024: or r15, r11
    r15 = t270;

    // 0x141e62027: imul r15, rsi
    r15 = t271;

    // 0x141e6202b: sub r10, r15
    r10 = t272;

    // 0x141e6202e: add r10, qword ptr [rbp - 0xe8]
    r10 = t273;

    // 0x141e62039: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6294;

    // 0x141e6203d: or rbx, qword ptr [rbp - 0x10]
    rbx = v6219;

    // 0x141e62041: mov rcx, rsi
    rcx = v7845;

    // 0x141e62044: sub rcx, r15
    rcx = t274;

    // 0x141e62047: add r15, qword ptr [rbp - 0x98]
    r15 = t275;

    // 0x141e6204e: sub rcx, r10
    rcx = v8008;

    // 0x141e62051: add r15, r10
    r15 = v8016;

    // 0x141e62058: add r15, rcx
    r15 = v8032;

    // 0x141e62063: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3024;

    // 0x141e6206a: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3076;

    // 0x141e62071: sub rsi, rcx
    rsi = t276;

    // 0x141e62078: add rsi, rcx
    rsi = v8063;

    // 0x141e62083: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3063;

    // 0x141e6208a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7219;

    // 0x141e6208e: sub rcx, rsi
    rcx = v8098;

    // 0x141e62095: add rcx, rsi
    rcx = v8100;

    // 0x141e620c3: add rcx, qword ptr [rbp - 0xd0]
    rcx = t277;

    // 0x141e620dc: imul rcx, r11
    rcx = t278;

    // 0x141e620e0: sub rdx, r9
    rdx = v7921;

    // 0x141e620ed: add rsi, rdx
    rsi = t279;

    // 0x141e620f4: add rcx, qword ptr [rbp - 0x60]
    rcx = t280;

    // 0x141e620f8: add rcx, rax
    rcx = t281;

    // 0x141e620fb: add rcx, rdi
    rcx = v8211;

    // 0x141e620fe: add rcx, r8
    rcx = v8219;

    // 0x141e62101: add rcx, r9
    rcx = v8227;

    // 0x141e62104: add rcx, rsi
    rcx = v8235;

    // 0x141e62111: add rax, rcx
    rax = t282;

    // 0x141e62114: add rax, r14
    rax = t283;

    // 0x141e6211e: pop rbp
    rbp = v2057;

    // 0x1403bf8a2: mov rsp, r12
    rsp = v7644;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7161;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7670;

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
    rsi = v7337;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7814;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8044;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8079;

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
    rdx = v8114;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8301;

    // 0x14014ff7b: mov rax, rcx
    rax = v8295;

    // 0x14014ff88: mov r10, rsi
    r10 = v8429;

    // 0x14014ff8b: imul r10, r8
    r10 = t284;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8437;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t285;

    // 0x14014ff96: mov rcx, r10
    rcx = v8437;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t286;

    // 0x14014ff9d: shr rbx, cl
    rbx = t287;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8351;

    // 0x14014ffa3: xor rbx, r10
    rbx = t288;

    // 0x14014ffa6: imul rbx, r8
    rbx = t289;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t290;

    // 0x14014ffad: shl rax, 0x30
    rax = t291;

    // 0x14014ffb1: or rax, r9
    rax = t292;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t293;

    // 0x14014ffc9: neg rcx
    rcx = t294;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t295;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t296;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t297;

    // 0x14014fff8: imul rdx, rbx
    rdx = t298;

    // 0x140150003: sub r9, rdx
    r9 = t299;

    // 0x140150006: mov rdx, rax
    rdx = v8493;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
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
    *(uint8_t*)0x7fff001fee77 = t307;
    *(uint8_t*)0x7fff001fee76 = t308;
    *(uint8_t*)0x7fff001fee75 = t309;
    *(uint8_t*)0x7fff001fee74 = t310;
    *(uint8_t*)0x7fff001fee73 = t311;
    *(uint8_t*)0x7fff001fee72 = t312;
    *(uint8_t*)0x7fff001fee71 = t313;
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
    *(uint8_t*)0x7fff001fee97 = t314;
    *(uint8_t*)0x7fff001fee96 = t315;
    *(uint8_t*)0x7fff001fee95 = t316;
    *(uint8_t*)0x7fff001fee94 = t317;
    *(uint8_t*)0x7fff001fee93 = t318;
    *(uint8_t*)0x7fff001fee92 = t319;
    *(uint8_t*)0x7fff001fee91 = t320;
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
    *(uint8_t*)0x7fff001feecf = t321;
    *(uint8_t*)0x7fff001feece = t322;
    *(uint8_t*)0x7fff001feecd = t323;
    *(uint8_t*)0x7fff001feecc = t324;
    *(uint8_t*)0x7fff001feecb = t325;
    *(uint8_t*)0x7fff001feeca = t326;
    *(uint8_t*)0x7fff001feec9 = t327;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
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
    *(uint8_t*)0x7fff001fef2f = t335;
    *(uint8_t*)0x7fff001fef2e = t336;
    *(uint8_t*)0x7fff001fef2d = t337;
    *(uint8_t*)0x7fff001fef2c = t338;
    *(uint8_t*)0x7fff001fef2b = t339;
    *(uint8_t*)0x7fff001fef2a = t340;
    *(uint8_t*)0x7fff001fef29 = t341;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t342;
    *(uint8_t*)0x7fff001fef3e = t343;
    *(uint8_t*)0x7fff001fef3d = t344;
    *(uint8_t*)0x7fff001fef3c = t345;
    *(uint8_t*)0x7fff001fef3b = t346;
    *(uint8_t*)0x7fff001fef3a = t347;
    *(uint8_t*)0x7fff001fef39 = t348;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t349;
    *(uint8_t*)0x7fff001fef46 = t350;
    *(uint8_t*)0x7fff001fef45 = t351;
    *(uint8_t*)0x7fff001fef44 = t352;
    *(uint8_t*)0x7fff001fef43 = t353;
    *(uint8_t*)0x7fff001fef42 = t354;
    *(uint8_t*)0x7fff001fef41 = t355;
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
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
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
    *(uint8_t*)0x7fff001fef97 = t363;
    *(uint8_t*)0x7fff001fef96 = t364;
    *(uint8_t*)0x7fff001fef95 = t365;
    *(uint8_t*)0x7fff001fef94 = t366;
    *(uint8_t*)0x7fff001fef93 = t367;
    *(uint8_t*)0x7fff001fef92 = t368;
    *(uint8_t*)0x7fff001fef91 = t369;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t370;
    *(uint8_t*)0x7fff001fef9e = t371;
    *(uint8_t*)0x7fff001fef9d = t372;
    *(uint8_t*)0x7fff001fef9c = t373;
    *(uint8_t*)0x7fff001fef9b = t374;
    *(uint8_t*)0x7fff001fef9a = t375;
    *(uint8_t*)0x7fff001fef99 = t376;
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
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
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

    // 0x14047c426: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419fd7a9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419fd7b7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1419fd7cc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141e60fd4: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e60fe3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x9c;
    *(uint8_t*)0x7fff001fed96 = 0x30;
    *(uint8_t*)0x7fff001fed95 = 0x5a;
    *(uint8_t*)0x7fff001fed94 = 0x92;
    *(uint8_t*)0x7fff001fed93 = 0x4d;
    *(uint8_t*)0x7fff001fed92 = 0xd5;
    *(uint8_t*)0x7fff001fed91 = 0x38;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x141e60fef: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t384;
    *(uint8_t*)0x7fff001fed56 = t385;
    *(uint8_t*)0x7fff001fed55 = t386;
    *(uint8_t*)0x7fff001fed54 = t387;
    *(uint8_t*)0x7fff001fed53 = t388;
    *(uint8_t*)0x7fff001fed52 = t389;
    *(uint8_t*)0x7fff001fed51 = t390;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x141e60ffb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t391;
    *(uint8_t*)0x7fff001fedde = t392;
    *(uint8_t*)0x7fff001feddd = t393;
    *(uint8_t*)0x7fff001feddc = t394;
    *(uint8_t*)0x7fff001feddb = t395;
    *(uint8_t*)0x7fff001fedda = t396;
    *(uint8_t*)0x7fff001fedd9 = t397;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x141e61029: cmp r12, rax
    *(bytes<0>*)<sym> = 0x166ac1b6873b3207;

    // 0x141e6103d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x166ac1b6873b3208;

    // 0x141e61072: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2846;

    // 0x141e6107d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t398;
    *(uint8_t*)0x7fff001fedfe = t399;
    *(uint8_t*)0x7fff001fedfd = t400;
    *(uint8_t*)0x7fff001fedfc = t401;
    *(uint8_t*)0x7fff001fedfb = t402;
    *(uint8_t*)0x7fff001fedfa = t403;
    *(uint8_t*)0x7fff001fedf9 = t404;
    *(uint64_t*)0x7fff001fedf8 = v2957;

    // 0x141e61088: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t405;
    *(uint8_t*)0x7fff001fedae = t406;
    *(uint8_t*)0x7fff001fedad = t407;
    *(uint8_t*)0x7fff001fedac = t408;
    *(uint8_t*)0x7fff001fedab = t409;
    *(uint8_t*)0x7fff001fedaa = t410;
    *(uint8_t*)0x7fff001feda9 = t411;
    *(uint64_t*)0x7fff001feda8 = v2970;

    // 0x141e61096: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2983;

    // 0x141e610a1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t412;
    *(uint8_t*)0x7fff001fed16 = t413;
    *(uint8_t*)0x7fff001fed15 = t414;
    *(uint8_t*)0x7fff001fed14 = t415;
    *(uint8_t*)0x7fff001fed13 = t416;
    *(uint8_t*)0x7fff001fed12 = t417;
    *(uint8_t*)0x7fff001fed11 = t418;
    *(uint64_t*)0x7fff001fed10 = v2996;

    // 0x141e610af: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3009;

    // 0x141e610c1: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t419;
    *(uint8_t*)0x7fff001fed0e = t420;
    *(uint8_t*)0x7fff001fed0d = t421;
    *(uint8_t*)0x7fff001fed0c = t422;
    *(uint8_t*)0x7fff001fed0b = t423;
    *(uint8_t*)0x7fff001fed0a = t424;
    *(uint8_t*)0x7fff001fed09 = t425;
    *(uint64_t*)0x7fff001fed08 = v3024;

    // 0x141e610cf: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t426;
    *(uint8_t*)0x7fff001fed3e = t427;
    *(uint8_t*)0x7fff001fed3d = t428;
    *(uint8_t*)0x7fff001fed3c = t429;
    *(uint8_t*)0x7fff001fed3b = t430;
    *(uint8_t*)0x7fff001fed3a = t431;
    *(uint8_t*)0x7fff001fed39 = t432;
    *(uint64_t*)0x7fff001fed38 = v3037;

    // 0x141e610dd: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t433;
    *(uint8_t*)0x7fff001fee2e = t434;
    *(uint8_t*)0x7fff001fee2d = t435;
    *(uint8_t*)0x7fff001fee2c = t436;
    *(uint8_t*)0x7fff001fee2b = t437;
    *(uint8_t*)0x7fff001fee2a = t438;
    *(uint8_t*)0x7fff001fee29 = t439;
    *(uint64_t*)0x7fff001fee28 = v3050;

    // 0x141e610e8: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t440;
    *(uint8_t*)0x7fff001feda6 = t441;
    *(uint8_t*)0x7fff001feda5 = t442;
    *(uint8_t*)0x7fff001feda4 = t443;
    *(uint8_t*)0x7fff001feda3 = t444;
    *(uint8_t*)0x7fff001feda2 = t445;
    *(uint8_t*)0x7fff001feda1 = t446;
    *(uint64_t*)0x7fff001feda0 = v3063;

    // 0x141e610f6: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x4f;
    *(uint8_t*)0x7fff001fed06 = 0xe0;
    *(uint8_t*)0x7fff001fed05 = 0x11;
    *(uint8_t*)0x7fff001fed04 = 0x37;
    *(uint8_t*)0x7fff001fed03 = 0x85;
    *(uint8_t*)0x7fff001fed02 = 0xcb;
    *(uint8_t*)0x7fff001fed01 = 0x71;
    *(uint64_t*)0x7fff001fed00 = v3076;

    // 0x141e61107: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001fecff = t419;
    *(uint8_t*)0x7fff001fecfe = t420;
    *(uint8_t*)0x7fff001fecfd = t421;
    *(uint8_t*)0x7fff001fecfc = t422;
    *(uint8_t*)0x7fff001fecfb = t423;
    *(uint8_t*)0x7fff001fecfa = t424;
    *(uint8_t*)0x7fff001fecf9 = t425;
    *(uint64_t*)0x7fff001fecf8 = v3024;

    // 0x141e6113f: mov qword ptr [r10 + r8], rcx
    *(uint8_t*)0x7fff001fecff = t398;
    *(uint8_t*)0x7fff001fecfe = t399;
    *(uint8_t*)0x7fff001fecfd = t400;
    *(uint8_t*)0x7fff001fecfc = t401;
    *(uint8_t*)0x7fff001fecfb = t402;
    *(uint8_t*)0x7fff001fecfa = t403;
    *(uint8_t*)0x7fff001fecf9 = t404;
    *(uint64_t*)0x7fff001fecf8 = v2957;

    // 0x141e61177: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fecff = t447;
    *(uint8_t*)0x7fff001fecfe = t448;
    *(uint8_t*)0x7fff001fecfd = t449;
    *(uint8_t*)0x7fff001fecfc = t450;
    *(uint8_t*)0x7fff001fecfb = t451;
    *(uint8_t*)0x7fff001fecfa = t452;
    *(uint8_t*)0x7fff001fecf9 = t453;
    *(uint64_t*)0x7fff001fecf8 = v3022;

    // 0x141e611af: mov qword ptr [r9 + r8], rdi
    *(uint64_t*)0x7fff001fecf8 = v2924;

    // 0x141e611e7: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fecff = t405;
    *(uint8_t*)0x7fff001fecfe = t406;
    *(uint8_t*)0x7fff001fecfd = t407;
    *(uint8_t*)0x7fff001fecfc = t408;
    *(uint8_t*)0x7fff001fecfb = t409;
    *(uint8_t*)0x7fff001fecfa = t410;
    *(uint8_t*)0x7fff001fecf9 = t411;
    *(uint64_t*)0x7fff001fecf8 = v2970;

    // 0x141e61223: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fecff = t454;
    *(uint8_t*)0x7fff001fecfe = t455;
    *(uint8_t*)0x7fff001fecfd = t456;
    *(uint8_t*)0x7fff001fecfc = t457;
    *(uint8_t*)0x7fff001fecfb = t458;
    *(uint8_t*)0x7fff001fecfa = t459;
    *(uint8_t*)0x7fff001fecf9 = t460;
    *(uint64_t*)0x7fff001fecf8 = v3401;

    // 0x141e6125b: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fecff = t426;
    *(uint8_t*)0x7fff001fecfe = t427;
    *(uint8_t*)0x7fff001fecfd = t428;
    *(uint8_t*)0x7fff001fecfc = t429;
    *(uint8_t*)0x7fff001fecfb = t430;
    *(uint8_t*)0x7fff001fecfa = t431;
    *(uint8_t*)0x7fff001fecf9 = t432;
    *(uint64_t*)0x7fff001fecf8 = v3037;

    // 0x141e61293: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xe8;
    *(uint8_t*)0x7fff001fed1e = 0x7e;
    *(uint8_t*)0x7fff001fed1d = 0x9f;
    *(uint8_t*)0x7fff001fed1c = 0x86;
    *(uint8_t*)0x7fff001fed1b = 0xfc;
    *(uint8_t*)0x7fff001fed1a = 0xb5;
    *(uint8_t*)0x7fff001fed19 = 0xc;
    *(uint64_t*)0x7fff001fed18 = v3506;

    // 0x141e6129d: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x7c;
    *(uint8_t*)0x7fff001fed2e = 0xc1;
    *(uint8_t*)0x7fff001fed2d = 0xb4;
    *(uint8_t*)0x7fff001fed2c = 0xa9;
    *(uint8_t*)0x7fff001fed2b = 0x4d;
    *(uint8_t*)0x7fff001fed2a = 0x95;
    *(uint8_t*)0x7fff001fed29 = 0xcb;
    *(uint64_t*)0x7fff001fed28 = v3525;

    // 0x141e612a7: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2844;

    // 0x141e612c6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x17;
    *(uint8_t*)0x7fff001fed9e = 0x81;
    *(uint8_t*)0x7fff001fed9d = 0xe0;
    *(uint8_t*)0x7fff001fed9c = 0x78;
    *(uint8_t*)0x7fff001fed9b = 0x3;
    *(uint8_t*)0x7fff001fed9a = 0x6a;
    *(uint8_t*)0x7fff001fed99 = 0xe3;
    *(uint64_t*)0x7fff001fed98 = v3567;

    // 0x141e612cd: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fecf8 = v3487;

    // 0x141e61321: cmp r12, r8
    *(bytes<0>*)<sym> = 0xfffa8784cb33a78e;

    // 0x141e61342: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3686;

    // 0x141e61351: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t461;
    *(uint8_t*)0x7fff001fee2e = t462;
    *(uint8_t*)0x7fff001fee2d = t463;
    *(uint8_t*)0x7fff001fee2c = t464;
    *(uint8_t*)0x7fff001fee2b = t465;
    *(uint8_t*)0x7fff001fee2a = t466;
    *(uint8_t*)0x7fff001fee29 = t467;
    *(uint64_t*)0x7fff001fee28 = v3742;

    // 0x141e6137f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3802;

    // 0x141e613aa: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3860;

    // 0x141e613d8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3642;

    // 0x141e61410: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xb10de68b2af099a4;

    // 0x141e61416: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3986;

    // 0x141e6143a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xac;
    *(uint8_t*)0x7fff001fed46 = 0x1b;
    *(uint8_t*)0x7fff001fed45 = 0xb5;
    *(uint8_t*)0x7fff001fed44 = 0xf1;
    *(uint8_t*)0x7fff001fed43 = 0x4a;
    *(uint8_t*)0x7fff001fed42 = 0xc6;
    *(uint8_t*)0x7fff001fed41 = 0xe1;
    *(uint64_t*)0x7fff001fed40 = v4045;

    // 0x141e6144b: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x5c;
    *(uint8_t*)0x7fff001fed8e = 0xee;
    *(uint8_t*)0x7fff001fed8d = 0xba;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x6e;
    *(uint8_t*)0x7fff001fed8a = 0x3d;
    *(uint8_t*)0x7fff001fed89 = 0x68;
    *(uint64_t*)0x7fff001fed88 = v2848;

    // 0x141e614fc: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e61513: mov qword ptr [rsi + r9], rdx
    *(uint8_t*)0x7fff001fecff = 0x17;
    *(uint8_t*)0x7fff001fecfe = 0x81;
    *(uint8_t*)0x7fff001fecfd = 0xe0;
    *(uint8_t*)0x7fff001fecfc = 0x78;
    *(uint8_t*)0x7fff001fecfb = 0x3;
    *(uint8_t*)0x7fff001fecfa = 0x6a;
    *(uint8_t*)0x7fff001fecf9 = 0xe3;
    *(uint64_t*)0x7fff001fecf8 = v4270;

    // 0x141e61517: cmp eax, r13d
    *(bytes<0>*)<sym> = 0xafcd1d;

    // 0x141e6153a: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4143;

    // 0x141e61559: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x6e;
    *(uint8_t*)0x7fff001fedce = 0x3c;
    *(uint8_t*)0x7fff001fedcd = 0xf2;
    *(uint8_t*)0x7fff001fedcc = 0xcf;
    *(uint32_t*)0x7fff001fedcc = 0x6e3cf2cf;

    // 0x141e6156f: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e61580: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e61591: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x689b3e;

    // 0x141e615b6: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xaf;
    *(uint8_t*)0x7fff001fed4e = 0x80;
    *(uint8_t*)0x7fff001fed4d = 0x68;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0x3e;
    *(uint8_t*)0x7fff001fed4a = 0xaf;
    *(uint8_t*)0x7fff001fed49 = 0xcd;
    *(uint64_t*)0x7fff001fed48 = v4523;

    // 0x141e615ef: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v4593;

    // 0x141e61720: mov dword ptr [rcx + r10], edx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint32_t*)0x4 = 0x0;

    // 0x141e61738: cmp r8, rax
    *(bytes<0>*)<sym> = t468;

    // 0x141e61755: and eax, edi
    *(bytes<0>*)<sym> = t469;

    // 0x141e6175a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t470;
    *(uint8_t*)0x7fff001fedb6 = t471;
    *(uint8_t*)0x7fff001fedb5 = t472;
    *(uint8_t*)0x7fff001fedb4 = t473;
    *(uint8_t*)0x7fff001fedb3 = t474;
    *(uint8_t*)0x7fff001fedb2 = t475;
    *(uint8_t*)0x7fff001fedb1 = t476;
    *(uint64_t*)0x7fff001fedb0 = v4977;

    // 0x141e617f1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x1a;
    *(uint8_t*)0x7fff001fed76 = 0xb1;
    *(uint8_t*)0x7fff001fed75 = 0xc2;
    *(uint8_t*)0x7fff001fed74 = 0x6b;
    *(uint8_t*)0x7fff001fed73 = 0xd1;
    *(uint8_t*)0x7fff001fed72 = 0x77;
    *(uint8_t*)0x7fff001fed71 = 0xfc;
    *(uint64_t*)0x7fff001fed70 = v5150;

    // 0x141e6180f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x8e;
    *(uint8_t*)0x7fff001fed6e = 0x1b;
    *(uint8_t*)0x7fff001fed6d = 0x20;
    *(uint8_t*)0x7fff001fed6c = 0x1d;
    *(uint8_t*)0x7fff001fed6b = 0x49;
    *(uint8_t*)0x7fff001fed6a = 0xc3;
    *(uint8_t*)0x7fff001fed69 = 0x96;
    *(uint64_t*)0x7fff001fed68 = v5190;

    // 0x141e61827: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5218;

    // 0x141e61855: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5001;

    // 0x141e6188e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x33;
    *(uint8_t*)0x7fff001fed7e = 0x28;
    *(uint8_t*)0x7fff001fed7d = 0x7d;
    *(uint8_t*)0x7fff001fed7c = 0xcb;
    *(uint8_t*)0x7fff001fed7b = 0x18;
    *(uint8_t*)0x7fff001fed7a = 0xc;
    *(uint8_t*)0x7fff001fed79 = 0xd2;
    *(uint64_t*)0x7fff001fed78 = v5343;

    // 0x141e618a6: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5367;

    // 0x141e619f9: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5767;

    // 0x141e61a38: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5842;

    // 0x141e61a46: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t477;
    *(uint8_t*)0x7fff001fed66 = t478;
    *(uint8_t*)0x7fff001fed65 = t479;
    *(uint8_t*)0x7fff001fed64 = t480;
    *(uint8_t*)0x7fff001fed63 = t481;
    *(uint8_t*)0x7fff001fed62 = t482;
    *(uint8_t*)0x7fff001fed61 = t483;
    *(uint64_t*)0x7fff001fed60 = v5873;

    // 0x141e61b76: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6219;

    // 0x141e61bb3: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6294;

    // 0x141e61bf8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t484;
    *(uint8_t*)0x7fff001fed86 = t485;
    *(uint8_t*)0x7fff001fed85 = t486;
    *(uint8_t*)0x7fff001fed84 = t487;
    *(uint8_t*)0x7fff001fed83 = t488;
    *(uint8_t*)0x7fff001fed82 = t489;
    *(uint8_t*)0x7fff001fed81 = t490;
    *(uint64_t*)0x7fff001fed80 = v6402;

    // 0x141e61c0c: mov ecx, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x141e61c0f: and ecx, r10d
    *(bytes<0>*)<sym> = t492;

    // 0x141e61c17: mov eax, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x141e61c1a: and eax, esi
    *(bytes<0>*)<sym> = t493;

    // 0x141e61c1c: add eax, eax
    *(bytes<0>*)<sym> = t494;

    // 0x141e61c1e: add esi, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x141e61c21: and esi, r10d
    *(bytes<0>*)<sym> = t496;

    // 0x141e61c24: neg eax
    *(bytes<0>*)<sym> = t497;

    // 0x141e61c26: lea ebx, [r14 + rax]
    *(bytes<0>*)<sym> = t498;

    // 0x141e61c2a: add ebx, 0x179d4
    *(bytes<0>*)<sym> = t499;

    // 0x141e61c30: and ebx, r10d
    *(bytes<0>*)<sym> = t500;

    // 0x141e61c3a: mov r9d, edx
    *(bytes<0>*)<sym> = t501;

    // 0x141e61c3d: and r9d, r10d
    *(bytes<0>*)<sym> = t502;

    // 0x141e61c47: and eax, 0x139450
    *(bytes<0>*)<sym> = t503;

    // 0x141e61c4f: cmp ebx, esi
    *(bytes<0>*)<sym> = t504;

    // 0x141e61c55: cmp esi, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x141e61c57: adc edx, 0x9ca28
    *(bytes<0>*)<sym> = t506;

    // 0x141e61c5f: sub ecx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x141e61c61: sub ecx, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x141e61c6e: and r11d, r10d
    *(bytes<0>*)<sym> = t509;

    // 0x141e61c78: mov r13d, r15d
    *(bytes<0>*)<sym> = t510;

    // 0x141e61c7b: and r13d, r10d
    *(bytes<0>*)<sym> = t511;

    // 0x141e61c85: and esi, 0x19305e
    *(bytes<0>*)<sym> = t512;

    // 0x141e61c8b: and edx, r10d
    *(bytes<0>*)<sym> = t513;

    // 0x141e61c90: cmp r11d, edx
    *(bytes<0>*)<sym> = t514;

    // 0x141e61c97: or eax, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x141e61c9a: neg eax
    *(bytes<0>*)<sym> = t516;

    // 0x141e61c9e: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t517;

    // 0x141e61ca6: mov eax, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x141e61ca8: and eax, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x141e61cab: or eax, edi
    *(bytes<0>*)<sym> = t520;

    // 0x141e61cad: cmp edx, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x141e61cb0: adc r15d, 0x1c982f
    *(bytes<0>*)<sym> = t522;

    // 0x141e61cc7: sub r11d, esi
    *(bytes<0>*)<sym> = t523;

    // 0x141e61cca: sub r11d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x141e61ce5: xor ebx, r11d
    *(bytes<0>*)<sym> = t525;

    // 0x141e61ce8: and r9d, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x141e61ceb: and r15d, r10d
    *(bytes<0>*)<sym> = t527;

    // 0x141e61cf8: cmp r13d, r15d
    *(bytes<0>*)<sym> = t528;

    // 0x141e61d08: or eax, esi
    *(bytes<0>*)<sym> = t529;

    // 0x141e61d0a: neg eax
    *(bytes<0>*)<sym> = t530;

    // 0x141e61d0c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t531;

    // 0x141e61d17: cmp r9d, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x141e61d24: movzx eax, cl
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x141e61d6a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7023;

    // 0x141e61dff: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7219;

    // 0x141e61e14: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7257;

    // 0x141e61e22: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t535;
    *(uint8_t*)0x7fff001fedde = t536;
    *(uint8_t*)0x7fff001feddd = t537;
    *(uint8_t*)0x7fff001feddc = t538;
    *(uint8_t*)0x7fff001feddb = t539;
    *(uint8_t*)0x7fff001fedda = t540;
    *(uint8_t*)0x7fff001fedd9 = t541;
    *(uint64_t*)0x7fff001fedd8 = v7281;

    // 0x141e61e4c: or eax, r14d
    *(bytes<0>*)<sym> = t542;

    // 0x141e61e4f: lea edx, [r12 + r14]
    *(bytes<0>*)<sym> = t542;

    // 0x141e61e60: mov r8d, r14d
    *(bytes<0>*)<sym> = t542;

    // 0x141e61e63: and r8d, r13d
    *(bytes<0>*)<sym> = t543;

    // 0x141e61e66: and ecx, r13d
    *(bytes<0>*)<sym> = t544;

    // 0x141e61e7a: mov r12d, r10d
    *(bytes<0>*)<sym> = t545;

    // 0x141e61e7d: and r12d, r13d
    *(bytes<0>*)<sym> = t546;

    // 0x141e61e80: lea eax, [r9 + r10]
    *(bytes<0>*)<sym> = t545;

    // 0x141e61e84: or r10d, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x141e61e89: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e61e92: cmp edx, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x141e61e9c: and ecx, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x141e61ea2: sub eax, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x141e61ea5: and r13d, eax
    *(bytes<0>*)<sym> = t550;

    // 0x141e61eb3: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t551;
    *(uint8_t*)0x7fff001fedfe = t552;
    *(uint8_t*)0x7fff001fedfd = t553;
    *(uint8_t*)0x7fff001fedfc = t554;
    *(uint8_t*)0x7fff001fedfb = t555;
    *(uint8_t*)0x7fff001fedfa = t556;
    *(uint8_t*)0x7fff001fedf9 = t557;
    *(uint64_t*)0x7fff001fedf8 = v7533;

    // 0x141e61ebb: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7551;

    // 0x141e61ec4: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e61ee3: mov qword ptr [rsi + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7592;

    // 0x141e61eea: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e61efb: cmp r13d, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x141e61f0c: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v7646;

    // 0x141e61f10: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
    *(uint64_t*)0x7fff001fee48 = v7161;

    // 0x141e61f19: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t573;
    *(uint8_t*)0x7fff001fee76 = t574;
    *(uint8_t*)0x7fff001fee75 = t575;
    *(uint8_t*)0x7fff001fee74 = t576;
    *(uint8_t*)0x7fff001fee73 = t577;
    *(uint8_t*)0x7fff001fee72 = t578;
    *(uint8_t*)0x7fff001fee71 = t579;
    *(uint64_t*)0x7fff001fee70 = v7670;

    // 0x141e61f21: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t580;
    *(uint8_t*)0x7fff001feece = t581;
    *(uint8_t*)0x7fff001feecd = t582;
    *(uint8_t*)0x7fff001feecc = t583;
    *(uint8_t*)0x7fff001feecb = t584;
    *(uint8_t*)0x7fff001feeca = t585;
    *(uint8_t*)0x7fff001feec9 = t586;
    *(uint64_t*)0x7fff001feec8 = v7337;

    // 0x141e61f29: add r10d, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x141e61f2c: neg r10d
    *(bytes<0>*)<sym> = t588;

    // 0x141e61f2f: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t589;

    // 0x141e61f5e: movzx ecx, dil
    *(bytes<0>*)<sym> = t590;
    *(bytes<0>*)<sym> = t591;

    // 0x141e61f7e: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t592;
    *(uint8_t*)0x7fff001fef2e = t593;
    *(uint8_t*)0x7fff001fef2d = t594;
    *(uint8_t*)0x7fff001fef2c = t595;
    *(uint8_t*)0x7fff001fef2b = t596;
    *(uint8_t*)0x7fff001fef2a = t597;
    *(uint8_t*)0x7fff001fef29 = t598;
    *(uint64_t*)0x7fff001fef28 = v7814;

    // 0x141e6205b: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t599;
    *(uint8_t*)0x7fff001fef36 = t600;
    *(uint8_t*)0x7fff001fef35 = t601;
    *(uint8_t*)0x7fff001fef34 = t602;
    *(uint8_t*)0x7fff001fef33 = t603;
    *(uint8_t*)0x7fff001fef32 = t604;
    *(uint8_t*)0x7fff001fef31 = t605;
    *(uint64_t*)0x7fff001fef30 = v8044;

    // 0x141e6207b: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t606;
    *(uint8_t*)0x7fff001fef46 = t607;
    *(uint8_t*)0x7fff001fef45 = t608;
    *(uint8_t*)0x7fff001fef44 = t609;
    *(uint8_t*)0x7fff001fef43 = t610;
    *(uint8_t*)0x7fff001fef42 = t611;
    *(uint8_t*)0x7fff001fef41 = t612;
    *(uint64_t*)0x7fff001fef40 = v8079;

    // 0x141e62098: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8114;

    // 0x141e620aa: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8133;

    // 0x141e620ca: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t613;
    *(uint8_t*)0x7fff001fefe6 = t614;
    *(uint8_t*)0x7fff001fefe5 = t615;
    *(uint8_t*)0x7fff001fefe4 = t616;
    *(uint8_t*)0x7fff001fefe3 = t617;
    *(uint8_t*)0x7fff001fefe2 = t618;
    *(uint8_t*)0x7fff001fefe1 = t619;
    *(uint64_t*)0x7fff001fefe0 = v8156;

    // 0x1403bf8a5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x1403bf8aa;

    // 0x1403bf8b2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x1403bf8b6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t620;
    *(uint8_t*)0x7fff001feff6 = t621;
    *(uint8_t*)0x7fff001feff5 = t622;
    *(uint8_t*)0x7fff001feff4 = t623;
    *(uint8_t*)0x7fff001feff3 = t624;
    *(uint8_t*)0x7fff001feff2 = t625;
    *(uint8_t*)0x7fff001feff1 = t626;
    *(uint64_t*)0x7fff001feff0 = v8307;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t627;
    *(uint8_t*)0x7fff001fefee = t628;
    *(uint8_t*)0x7fff001fefed = t629;
    *(uint8_t*)0x7fff001fefec = t630;
    *(uint8_t*)0x7fff001fefeb = t631;
    *(uint8_t*)0x7fff001fefea = t632;
    *(uint8_t*)0x7fff001fefe9 = t633;
    *(uint64_t*)0x7fff001fefe8 = v8315;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t634;
    *(uint8_t*)0x7fff001fefe6 = t635;
    *(uint8_t*)0x7fff001fefe5 = t636;
    *(uint8_t*)0x7fff001fefe4 = t637;
    *(uint8_t*)0x7fff001fefe3 = t638;
    *(uint8_t*)0x7fff001fefe2 = t639;
    *(uint8_t*)0x7fff001fefe1 = t640;
    *(uint64_t*)0x7fff001fefe0 = v8347;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t641;
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint8_t*)0x7fff001fefdc = t644;
    *(uint8_t*)0x7fff001fefdb = t645;
    *(uint8_t*)0x7fff001fefda = t646;
    *(uint8_t*)0x7fff001fefd9 = t647;
    *(uint64_t*)0x7fff001fefd8 = v8345;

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
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;
```
