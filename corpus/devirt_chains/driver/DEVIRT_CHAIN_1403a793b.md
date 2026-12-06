# Devirtualized pseudocode — chain driver_1403a793b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a793b` |
| seed | `0x2c96021f157c3052` |
| insns_emulated | `3114` |
| expected_insns | `1069` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafdc9b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1010 |
| raw mem_writes | 5110 |
| stmts after lifting | 2238 |
| constant-only writes before fold | 1224 |
| constant-only writes after fold  | 1224 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 654 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.91 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafdc9d
```

## CSE common sub-expressions

```
    t1 = (v3825 & v3788)
    t2 = (v3847 >> 0x1a)
    t3 = (v3849 & v3788)
    t4 = zext<?>(v3969)
    t5 = zext<?>(v3999)
    t6 = zext<?>(v4002)
    t7 = zext<?>(v4010)
    t8 = zext<?>(v4018)
    t9 = (v4026 >> 0x1d)
   t10 = zext<?>(v4035)
   t11 = zext<?>(v4040)
   t12 = zext<?>(v4072)
   t13 = (v3823 >> 0x34)
   t14 = (v4255 >> 0x1c)
   t15 = (v4289 << 0x1d)
   t16 = (v4019 | v4299)
   t17 = (v4313 >> 0x39)
   t18 = zext<?>(v4340)
   t19 = zext<?>(v4356)
   t20 = (v4364 >> 0x3a)
   t21 = concat(extract<63:8>(v4253), 0x0)
   t22 = concat(extract<63:8>(v4357), 0x0)
   t23 = concat(0x0, extract<7:0>(v4366))
   t24 = (v4486 & v4306)
   t25 = zext<?>(v4496)
   t26 = (v4497 << 0x3a)
   t27 = (v4488 | v4499)
   t28 = (v4506 - v4524)
   t29 = (v4577 & v4575)
   t30 = (v4573 >> 0x27)
   t31 = zext<?>(v4755)
   t32 = (v4768 >> 0x1e)
   t33 = zext<?>(v4804)
   t34 = zext<?>(v4812)
   t35 = (v4820 >> 0x1f)
   t36 = zext<?>(v4847)
   t37 = concat(0x0, (((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4890)
   t39 = zext<?>(v4901)
   t40 = zext<?>(v4925)
   t41 = (v4917 << 0x1f)
   t42 = (v4813 | v4933)
   t43 = (v4947 >> 0x3d)
   t44 = (v4972 >> 0x3e)
   t45 = concat(0x0, (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4998)
   t47 = concat(extract<63:8>(v4999), ((v5012 == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, ((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, (((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)) | (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0)))
   t50 = concat(0x0, extract<7:0>(v4974))
   t51 = concat(0x0, (extract<7:0>(v4974) + (((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)) | (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0))))
   t52 = (v5263 & v4940)
   t53 = zext<?>(v5273)
   t54 = (v5274 << 0x3e)
   t55 = (v5265 - v3770)
   t56 = (v5283 + v5276)
   t57 = (v5359 ^ v5357)
   t58 = (v5361 * v5357)
   t59 = (v5372 >> 0x3c)
   t60 = (v5381 >> 0x20)
   t61 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t62 = (v5399 ^ v5397)
   t63 = (v5401 * v5397)
   t64 = (v5412 >> 0x3c)
   t65 = (v5421 >> 0x20)
   t66 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
   t67 = (v5390 ^ v5368)
   t68 = (v5437 * v5357)
   t69 = (v5430 ^ v5408)
   t70 = (v5448 * v5397)
   t71 = (v5461 ^ v5459)
   t72 = (v5463 * v5459)
   t73 = (v5474 >> 0x3c)
   t74 = (v5483 >> 0x20)
   t75 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t76 = (v5492 ^ v5470)
   t77 = (v5499 * v5459)
   t78 = (v5506 ^ v5444)
   t79 = (v5519 ^ v5517)
   t80 = (v5521 * v5517)
   t81 = (v5532 >> 0x3c)
   t82 = (v5541 >> 0x20)
   t83 = (v5543 >> (zext<64>(extract<7:0>(v5534)) & 0x3f))
   t84 = (v5557 ^ v5510)
   t85 = (v5550 ^ v5528)
   t86 = (v5566 * v5517)
   t87 = (v5573 ^ v5444)
   t88 = (v5584 ^ v5577)
   t89 = (v5455 ^ v5444)
   t90 = (v5611 + v5593)
   t91 = (v5586 | v5559)
   t92 = concat(0x0, ((v5633 == 1) ? 0x1 : 0x0))
   t93 = (v4738 ^ v5637)
   t94 = (v5639 * v5637)
   t95 = (v5650 >> 0x3c)
   t96 = (v5659 >> 0x20)
   t97 = (v5661 >> (zext<64>(extract<7:0>(v5652)) & 0x3f))
   t98 = (v5668 ^ v5646)
   t99 = (v5675 * v5637)
  t100 = (v5682 ^ v5444)
  t101 = concat(0x0, ((v5701 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v5707)
  t103 = (v5730 ^ v5728)
  t104 = (v5732 * v5728)
  t105 = (v5743 >> 0x3c)
  t106 = (v5752 >> 0x20)
  t107 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
  t108 = (v5770 ^ v5768)
  t109 = (v5772 * v5768)
  t110 = (v5783 >> 0x3c)
  t111 = (v5792 >> 0x20)
  t112 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
  t113 = (v5761 ^ v5739)
  t114 = (v5808 * v5728)
  t115 = (v5801 ^ v5779)
  t116 = (v5819 * v5768)
  t117 = (v5815 ^ v5826)
  t118 = (v5837 ^ v5830)
  t119 = (v5848 ^ v5846)
  t120 = (v5850 * v5846)
  t121 = (v5861 >> 0x3c)
  t122 = (v5870 >> 0x20)
  t123 = (v5872 >> (zext<64>(extract<7:0>(v5863)) & 0x3f))
  t124 = (v5879 ^ v5857)
  t125 = (v5886 * v5846)
  t126 = (v5893 ^ v5826)
  t127 = (v5904 ^ v5897)
  t128 = (v5915 ^ v5913)
  t129 = (v5928 * v5913)
  t130 = (v5939 >> 0x3c)
  t131 = (v5948 >> 0x20)
  t132 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
  t133 = (v5906 | v5839)
  t134 = (v5957 ^ v5935)
  t135 = (v5971 * v5913)
  t136 = (v5978 ^ v5826)
  t137 = (v5989 ^ v5982)
  t138 = (v5613 * v5715)
  t139 = (v6015 - v5998)
  t140 = (v5991 | v5964)
  t141 = concat(0x0, ((v6054 == 1) ? 0x1 : 0x0))
  t142 = (v6062 ^ v6060)
  t143 = (v6064 * v6060)
  t144 = (v6075 >> 0x3c)
  t145 = (v6084 >> 0x20)
  t146 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
  t147 = (v6093 ^ v6071)
  t148 = (v6118 * v6060)
  t149 = (v6125 ^ v5826)
  t150 = (v6129 - v6136)
  t151 = (v6152 + v6144)
  t152 = (v6376 - v6208)
  t153 = (v6603 - v6208)
  t154 = (v6621 + v6613)
  t155 = (v6843 - v6835)
  t156 = (v7034 - v6208)
  t157 = (v7068 + v7060)
  t158 = (v6835 + v5046)
  t159 = (v7094 + v7086)
  t160 = (v7191 - v7184)
  t161 = (v7193 * v5708)
  t162 = (v7201 + v7184)
  t163 = (v7215 - v7205)
  t164 = (v7230 + v7222)
  t165 = -(v7205)
  t166 = (v7291 - v7205)
  t167 = (v7371 - v7373)
  t168 = concat(extract<63:8>(v7086), 0x1)
  t169 = (v7459 + v7373)
  t170 = -(v7289)
  t171 = -(v7482)
  t172 = (v7564 & v7578)
  t173 = (v7553 >> 0x28)
  t174 = zext<?>(v7610)
  t175 = zext<?>(v7626)
  t176 = zext<?>(v7650)
  t177 = (v7651 << 0x28)
  t178 = (v7673 - v7666)
  t179 = (v7683 + v7666)
  t180 = (v7710 * v7718)
  t181 = (v7708 + v7720)
  t182 = (v7732 - v7724)
  t183 = (v7746 - v7724)
  t184 = (v7784 - v7776)
  t185 = (v7854 & 0xffffffffffffff00)
  t186 = (v7856 - v7852)
  t187 = (v7865 + v7863)
  t188 = (v7939 - v7937)
  t189 = (v7949 + v7941)
  t190 = (v7027 - v7937)
  t191 = (v7981 + v7973)
  t192 = (v7937 + v5046)
  t193 = (v8007 + v7999)
  t194 = (v8042 * v7718)
  t195 = (v8048 * v7718)
  t196 = (v8054 + v8050)
  t197 = (v8076 + v8068)
  t198 = (v8098 + v8090)
  t199 = (v8120 + v8112)
  t200 = (v8142 + v8134)
  t201 = (v8164 + v8156)
  t202 = (v8044 + v2805)
  t203 = (v8234 + v8226)
  t204 = (v8236 + v7119)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v3956)
  t290 = extract<55:48>(v3956)
  t291 = extract<47:40>(v3956)
  t292 = extract<39:32>(v3956)
  t293 = extract<31:24>(v3956)
  t294 = extract<23:16>(v3956)
  t295 = extract<15:8>(v3956)
  t296 = extract<31:0>(v3956)
  t297 = (v3999 & 0x1fffffff)
  t298 = (v3969 & 0x1fffffff)
  t299 = extract<31:0>(v4028)
  t300 = (v4035 & 0x1fffffff)
  t301 = extract<31:24>(v4040)
  t302 = extract<23:16>(v4040)
  t303 = extract<15:8>(v4040)
  t304 = (v4072 & 0x1fffffff)
  t305 = extract<7:0>(v4366)
  t306 = zext<?>(v4495)
  t307 = extract<63:56>(v4506)
  t308 = extract<55:48>(v4506)
  t309 = extract<47:40>(v4506)
  t310 = extract<39:32>(v4506)
  t311 = extract<31:24>(v4506)
  t312 = extract<23:16>(v4506)
  t313 = extract<15:8>(v4506)
  t314 = extract<31:0>(v4738)
  t315 = (v4755 & 0x7fffffff)
  t316 = extract<31:0>(v4822)
  t317 = -(v4804)
  t318 = (v4847 + extract<31:0>(v4871))
  t319 = (v4890 & 0x7fffffff)
  t320 = (0x7fffffff & v4890)
  t321 = -(v4901)
  t322 = (extract<31:0>(v4822) + extract<31:0>(v4871))
  t323 = (v4998 & 0x7fffffff)
  t324 = extract<63:56>(v5059)
  t325 = extract<55:48>(v5059)
  t326 = extract<47:40>(v5059)
  t327 = extract<39:32>(v5059)
  t328 = extract<31:24>(v5059)
  t329 = extract<23:16>(v5059)
  t330 = extract<15:8>(v5059)
  t331 = extract<63:56>(v5072)
  t332 = extract<55:48>(v5072)
  t333 = extract<47:40>(v5072)
  t334 = extract<39:32>(v5072)
  t335 = extract<31:24>(v5072)
  t336 = extract<23:16>(v5072)
  t337 = extract<15:8>(v5072)
  t338 = extract<63:56>(v5085)
  t339 = extract<55:48>(v5085)
  t340 = extract<47:40>(v5085)
  t341 = extract<39:32>(v5085)
  t342 = extract<31:24>(v5085)
  t343 = extract<23:16>(v5085)
  t344 = extract<15:8>(v5085)
  t345 = extract<63:56>(v5100)
  t346 = extract<55:48>(v5100)
  t347 = extract<47:40>(v5100)
  t348 = extract<39:32>(v5100)
  t349 = extract<31:24>(v5100)
  t350 = extract<23:16>(v5100)
  t351 = extract<15:8>(v5100)
  t352 = extract<63:56>(v5113)
  t353 = extract<55:48>(v5113)
  t354 = extract<47:40>(v5113)
  t355 = extract<39:32>(v5113)
  t356 = extract<31:24>(v5113)
  t357 = extract<23:16>(v5113)
  t358 = extract<15:8>(v5113)
  t359 = extract<63:56>(v5126)
  t360 = extract<55:48>(v5126)
  t361 = extract<47:40>(v5126)
  t362 = extract<39:32>(v5126)
  t363 = extract<31:24>(v5126)
  t364 = extract<23:16>(v5126)
  t365 = extract<15:8>(v5126)
  t366 = (extract<7:0>(v4974) + (((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)) | (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0)))
  t367 = zext<?>(v5272)
  t368 = extract<63:56>(v5291)
  t369 = extract<55:48>(v5291)
  t370 = extract<47:40>(v5291)
  t371 = extract<39:32>(v5291)
  t372 = extract<31:24>(v5291)
  t373 = extract<23:16>(v5291)
  t374 = extract<15:8>(v5291)
  t375 = extract<63:56>(v5593)
  t376 = extract<55:48>(v5593)
  t377 = extract<47:40>(v5593)
  t378 = extract<39:32>(v5593)
  t379 = extract<31:24>(v5593)
  t380 = extract<23:16>(v5593)
  t381 = extract<15:8>(v5593)
  t382 = (v5686 - v5693)
  t383 = (extract<31:0>(v5705) & extract<31:0>(v5635))
  t384 = extract<63:56>(v5708)
  t385 = extract<55:48>(v5708)
  t386 = extract<47:40>(v5708)
  t387 = extract<39:32>(v5708)
  t388 = extract<31:24>(v5707)
  t389 = extract<23:16>(v5707)
  t390 = extract<15:8>(v5707)
  t391 = extract<63:56>(v5098)
  t392 = extract<55:48>(v5098)
  t393 = extract<47:40>(v5098)
  t394 = extract<39:32>(v5098)
  t395 = extract<31:24>(v5098)
  t396 = extract<23:16>(v5098)
  t397 = extract<15:8>(v5098)
  t398 = extract<63:56>(v7119)
  t399 = extract<55:48>(v7119)
  t400 = extract<47:40>(v7119)
  t401 = extract<39:32>(v7119)
  t402 = extract<31:24>(v7119)
  t403 = extract<23:16>(v7119)
  t404 = extract<15:8>(v7119)
  t405 = extract<63:56>(v7359)
  t406 = extract<55:48>(v7359)
  t407 = extract<47:40>(v7359)
  t408 = extract<39:32>(v7359)
  t409 = extract<31:24>(v7359)
  t410 = extract<23:16>(v7359)
  t411 = extract<15:8>(v7359)
  t412 = extract<63:56>(v7463)
  t413 = extract<55:48>(v7463)
  t414 = extract<47:40>(v7463)
  t415 = extract<39:32>(v7463)
  t416 = extract<31:24>(v7463)
  t417 = extract<23:16>(v7463)
  t418 = extract<15:8>(v7463)
  t419 = extract<63:56>(v7530)
  t420 = extract<55:48>(v7530)
  t421 = extract<47:40>(v7530)
  t422 = extract<39:32>(v7530)
  t423 = extract<31:24>(v7530)
  t424 = extract<23:16>(v7530)
  t425 = extract<15:8>(v7530)
  t426 = extract<31:0>(v7594)
  t427 = (extract<31:0>(v7594) + zext<?>(v7620))
  t428 = (v7626 - (v7610 + zext<?>(v7644)))
  t429 = extract<63:56>(v7687)
  t430 = extract<55:48>(v7687)
  t431 = extract<47:40>(v7687)
  t432 = extract<39:32>(v7687)
  t433 = extract<31:24>(v7687)
  t434 = extract<23:16>(v7687)
  t435 = extract<15:8>(v7687)
  t436 = extract<63:56>(v7814)
  t437 = extract<55:48>(v7814)
  t438 = extract<47:40>(v7814)
  t439 = extract<39:32>(v7814)
  t440 = extract<31:24>(v7814)
  t441 = extract<23:16>(v7814)
  t442 = extract<15:8>(v7814)
  t443 = extract<63:56>(v7885)
  t444 = extract<55:48>(v7885)
  t445 = extract<47:40>(v7885)
  t446 = extract<39:32>(v7885)
  t447 = extract<31:24>(v7885)
  t448 = extract<23:16>(v7885)
  t449 = extract<15:8>(v7885)
  t450 = extract<63:56>(v7918)
  t451 = extract<55:48>(v7918)
  t452 = extract<47:40>(v7918)
  t453 = extract<39:32>(v7918)
  t454 = extract<31:24>(v7918)
  t455 = extract<23:16>(v7918)
  t456 = extract<15:8>(v7918)
  t457 = extract<63:56>(v8023)
  t458 = extract<55:48>(v8023)
  t459 = extract<47:40>(v8023)
  t460 = extract<39:32>(v8023)
  t461 = extract<31:24>(v8023)
  t462 = extract<23:16>(v8023)
  t463 = extract<15:8>(v8023)
  t464 = extract<7:0>(v8312)
  t465 = (0x2 * extract<7:0>(v8312))
  t466 = (0x3 * extract<7:0>(v8312))
  t467 = (0x4 * extract<7:0>(v8312))
  t468 = (0x5 * extract<7:0>(v8312))
  t469 = (0x6 * extract<7:0>(v8312))
  t470 = (0x7 * extract<7:0>(v8312))
  t471 = (0x8 * extract<7:0>(v8312))
  t472 = (0x9 * extract<7:0>(v8312))
  t473 = (0xa * extract<7:0>(v8312))
  t474 = (0xb * extract<7:0>(v8312))
  t475 = (0xc * extract<7:0>(v8312))
  t476 = (0xd * extract<7:0>(v8312))
  t477 = (0xe * extract<7:0>(v8312))
  t478 = (0xf * extract<7:0>(v8312))
  t479 = (0x10 * extract<7:0>(v8312))
  t480 = (0x11 * extract<7:0>(v8312))
  t481 = (0x12 * extract<7:0>(v8312))
  t482 = (0x13 * extract<7:0>(v8312))
  t483 = (0x14 * extract<7:0>(v8312))
  t484 = (0x15 * extract<7:0>(v8312))
  t485 = (0x16 * extract<7:0>(v8312))
  t486 = (0x17 * extract<7:0>(v8312))
  t487 = (0x18 * extract<7:0>(v8312))
  t488 = (0x19 * extract<7:0>(v8312))
  t489 = (0x1a * extract<7:0>(v8312))
  t490 = (0x1b * extract<7:0>(v8312))
  t491 = (0x1c * extract<7:0>(v8312))
  t492 = (0x1d * extract<7:0>(v8312))
  t493 = (0x1e * extract<7:0>(v8312))
  t494 = (0x1f * extract<7:0>(v8312))
  t495 = (0x20 * extract<7:0>(v8312))
  t496 = (0x21 * extract<7:0>(v8312))
  t497 = (0x22 * extract<7:0>(v8312))
  t498 = (0x23 * extract<7:0>(v8312))
  t499 = (0x24 * extract<7:0>(v8312))
  t500 = (0x25 * extract<7:0>(v8312))
  t501 = (0x26 * extract<7:0>(v8312))
  t502 = (0x27 * extract<7:0>(v8312))
  t503 = (0x28 * extract<7:0>(v8312))
  t504 = (0x29 * extract<7:0>(v8312))
  t505 = (0x2a * extract<7:0>(v8312))
  t506 = (0x2b * extract<7:0>(v8312))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14246a988: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142235fd1: mov rbp, rsp
    rbp = v2783;

    // 0x142235fdb: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142235fea: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x142235ff9: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x142236029: mov r10, r8
    r10 = v2876;

    // 0x142236055: mov r9, rdi
    r9 = v2932;

    // 0x142236065: mov rdi, rdx
    rdi = v2831;

    // 0x142236070: mov r8, rcx
    r8 = v2913;

    // 0x14223608a: mov rdx, r11
    rdx = v2963;

    // 0x14223609d: mov rdx, r11
    rdx = v2963;

    // 0x1422360a6: imul rdx, rax
    rdx = v3004;

    // 0x1422360ae: imul rbx, rax
    rbx = v2994;

    // 0x1422360b9: mov rax, rsi
    rax = v2805;

    // 0x1422360dc: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1422360e4: mov rcx, rax
    rcx = v3089;

    // 0x142236106: sub rcx, rsi
    rcx = v3110;

    // 0x14223616b: add r10, rcx
    r10 = v3190;

    // 0x14223619f: sub rcx, rdx
    rcx = v3317;

    // 0x1422361b2: add r10, rdx
    r10 = v3343;

    // 0x1422361b9: add r10, rsi
    r10 = v3351;

    // 0x1422361c0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1422361cd: mov r9, rcx
    r9 = v3382;

    // 0x1422361d0: mov r13, rcx
    r13 = v3382;

    // 0x1422361d6: mov r11, rcx
    r11 = v3382;

    // 0x1422361e7: mov r14, rcx
    r14 = v3413;

    // 0x1422361f5: add r14, rsi
    r14 = v3426;

    // 0x1422361ff: mov rbx, r10
    rbx = v3438;

    // 0x142236206: add rbx, r14
    rbx = v3430;

    // 0x142236213: mov rdi, rbx
    rdi = v3451;

    // 0x142236219: add rdi, rdi
    rdi = v3463;

    // 0x14223621c: add rax, rbx
    rax = v3459;

    // 0x14223621f: mov rdx, rax
    rdx = v3478;

    // 0x142236222: sub rax, rdi
    rax = v3478;

    // 0x14223622f: mov rdi, rbx
    rdi = v3451;

    // 0x142236261: mov r15, r13
    r15 = v3388;

    // 0x14223626f: add r15, r9
    r15 = v3565;

    // 0x142236279: add r15, r9
    r15 = v3590;

    // 0x142236280: add r10, r15
    r10 = v3594;

    // 0x142236287: add rcx, r10
    rcx = v3609;

    // 0x14223628a: mov r9, r8
    r9 = v3541;

    // 0x1422362e8: mov rdx, r13
    rdx = v3388;

    // 0x1422362ef: mov rcx, r13
    rcx = v3388;

    // 0x1422362f9: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x142236301: mov r8, r15
    r8 = v3823;

    // 0x142236304: and r8, rax
    r8 = t1;

    // 0x142236307: mov rdi, r12
    rdi = v2673;

    // 0x142236311: mov r12, r15
    r12 = v3823;

    // 0x142236314: shr r12, 0x1a
    r12 = t2;

    // 0x142236318: and r12, rax
    r12 = t3;

    // 0x142236322: mov rax, r8
    rax = v3827;

    // 0x14223632d: mov r13, r12
    r13 = v3856;

    // 0x142236334: mov r10, r13
    r10 = v3896;

    // 0x14223633b: add r10, rax
    r10 = v3879;

    // 0x14223633e: mov r9, r8
    r9 = v3827;

    // 0x142236345: mov rsi, r9
    rsi = v3919;

    // 0x14223634c: add rsi, r10
    rsi = v3909;

    // 0x14223635f: mov rbx, qword ptr [rdi + 0x158]
    rbx = v2059;

    // 0x14223636d: lea r14d, [rsi + rbx]
    r14 = t4;

    // 0x142236375: mov eax, r14d
    rax = t4;

    // 0x142236378: sub r14d, esi
    r14 = t4;

    // 0x142236380: mov esi, ebx
    rsi = t5;

    // 0x142236382: and esi, edi
    rsi = t6;

    // 0x142236384: and eax, edi
    rax = t7;

    // 0x142236386: and r14d, edi
    r14 = t8;

    // 0x142236389: mov rdi, rbx
    rdi = v3956;

    // 0x14223638c: shr rdi, 0x1d
    rdi = t9;

    // 0x142236390: mov ebx, edi
    rbx = t10;

    // 0x142236398: and ebx, r11d
    rbx = t11;

    // 0x1422363a8: add edi, ebx
    rdi = t12;

    // 0x1422363b7: mov rax, qword ptr [rbp - 0x50]
    rax = v3388;

    // 0x1422363c3: shr r15, 0x34
    r15 = t13;

    // 0x1422363cc: mov r8, rcx
    r8 = v3949;

    // 0x142236409: mov r9, qword ptr [rbp - 0x90]
    r9 = v3956;

    // 0x142236410: mov rax, r9
    rax = v4253;

    // 0x142236413: shr rax, 0x1c
    rax = t14;

    // 0x14223641b: mov eax, edi
    rax = t12;

    // 0x14223641d: sub eax, ecx
    rax = t12;

    // 0x14223641f: add eax, r8d
    rax = t12;

    // 0x142236422: mov r10d, eax
    r10 = t12;

    // 0x142236425: shl rax, 0x1d
    rax = t15;

    // 0x142236429: or r14, rax
    r14 = t16;

    // 0x14223642c: mov r11, r9
    r11 = v4253;

    // 0x14223642f: shr r11, 0x39
    r11 = t17;

    // 0x142236440: and r10d, edx
    r10 = t18;

    // 0x142236443: add edi, r8d
    rdi = t12;

    // 0x142236446: and edi, edx
    rdi = t19;

    // 0x142236448: mov rdx, r9
    rdx = v4253;

    // 0x14223644b: shr rdx, 0x3a
    rdx = t20;

    // 0x142236458: seta r9b
    r9 = t21;

    // 0x142236473: seta dil
    rdi = t22;

    // 0x142236489: add al, dl
    rax = t23;

    // 0x14223648b: add al, bl
    rax = t23;

    // 0x14223648d: sub al, sil
    rax = t23;

    // 0x14223649a: and r13, r14
    r13 = t24;

    // 0x14223649d: movzx eax, al
    rax = t25;

    // 0x1422364a0: shl rax, 0x3a
    rax = t26;

    // 0x1422364a4: or r13, rax
    r13 = t27;

    // 0x1422364ae: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3770;

    // 0x1422364b5: sub r13, r10
    r13 = t28;

    // 0x1422364d5: sub r8, r13
    r8 = v4555;

    // 0x1422364d8: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x1422364df: mov rdi, qword ptr [rax + 0xf8]
    rdi = v2053;

    // 0x1422364f0: mov rax, rdi
    rax = v4573;

    // 0x1422364f3: and rax, rcx
    rax = t29;

    // 0x1422364f6: mov r9, qword ptr [rbp - 0x50]
    r9 = v3388;

    // 0x142236500: mov rsi, rax
    rsi = v4595;

    // 0x142236503: mov rcx, rdx
    rcx = v4596;

    // 0x142236513: mov rbx, rax
    rbx = v4606;

    // 0x142236516: mov rdx, r9
    rdx = v4586;

    // 0x142236519: mov r11, r9
    r11 = v4586;

    // 0x142236520: mov rax, rdi
    rax = v4573;

    // 0x142236526: mov r8, rax
    r8 = v4629;

    // 0x142236529: mov r9, rdx
    r9 = v4630;

    // 0x142236535: shr rdi, 0x27
    rdi = t30;

    // 0x142236539: mov rax, rdi
    rax = v4653;

    // 0x14223653f: mov r15, rdx
    r15 = v4663;

    // 0x142236542: lea rdx, [r10 + r13]
    rdx = v4524;

    // 0x142236546: add rdx, rbx
    rdx = v4669;

    // 0x14223654d: add rax, r8
    rax = v4634;

    // 0x14223655c: add rax, rsi
    rax = v4600;

    // 0x142236564: mov r12, qword ptr [rbp - 0x90]
    r12 = v3956;

    // 0x142236570: lea edx, [rax + r12]
    rdx = t31;

    // 0x142236574: mov r11d, edx
    r11 = t31;

    // 0x142236577: sub edx, ecx
    rdx = t31;

    // 0x142236579: mov rcx, r12
    rcx = v4738;

    // 0x14223657c: shr rcx, 0x1e
    rcx = t32;

    // 0x142236580: mov rsi, rax
    rsi = v4720;

    // 0x142236594: and r11d, r8d
    r11 = t33;

    // 0x142236597: and edx, r8d
    rdx = t34;

    // 0x14223659a: mov r9, r12
    r9 = v4738;

    // 0x14223659d: shr r9, 0x1f
    r9 = t35;

    // 0x1422365a1: mov rcx, rax
    rcx = v4720;

    // 0x1422365ae: add ecx, r9d
    rcx = t36;

    // 0x1422365b6: seta dil
    rdi = t37;

    // 0x1422365c2: add ecx, edi
    rcx = t38;

    // 0x1422365c4: mov r14d, ecx
    r14 = t38;

    // 0x1422365c7: and r14d, r8d
    r14 = t39;

    // 0x1422365ca: sub ecx, esi
    rcx = t38;

    // 0x1422365cc: sub ecx, ebx
    rcx = t38;

    // 0x1422365ce: and r8d, ecx
    r8 = t40;

    // 0x1422365d1: shl rcx, 0x1f
    rcx = t41;

    // 0x1422365d5: or rdx, rcx
    rdx = t42;

    // 0x1422365d8: mov r11, r12
    r11 = v4738;

    // 0x1422365db: shr r11, 0x3d
    r11 = t43;

    // 0x1422365df: mov rcx, rax
    rcx = v4720;

    // 0x1422365e9: mov rax, r12
    rax = v4738;

    // 0x1422365ec: shr rax, 0x3e
    rax = t44;

    // 0x1422365f7: seta r10b
    r10 = t45;

    // 0x1422365fb: add r9d, edi
    r9 = t46;

    // 0x142236605: sete r9b
    r9 = t47;

    // 0x142236609: and dil, r9b
    rdi = t48;

    // 0x14223660c: or dil, r10b
    rdi = t49;

    // 0x142236619: mov r9, qword ptr [rbp - 0x48]
    r9 = v3129;

    // 0x14223661d: lea r8, [r9 + r8]
    r8 = v5038;

    // 0x142236621: mov r9, qword ptr [rbp - 0x98]
    r9 = v2673;

    // 0x142236628: mov r10, qword ptr [r9]
    r10 = v2710;

    // 0x14223662f: mov r10, qword ptr [r9 + 8]
    r10 = v2048;

    // 0x14223663a: mov r10, qword ptr [r9 + 0x30]
    r10 = v2050;

    // 0x142236645: mov r10, qword ptr [r9 + 0x50]
    r10 = v2054;

    // 0x142236650: mov r14, qword ptr [r9 + 0x88]
    r14 = v2058;

    // 0x142236657: mov r10, qword ptr [r9 + 0xe8]
    r10 = v2051;

    // 0x142236662: mov r10, qword ptr [r9 + 0x100]
    r10 = v2055;

    // 0x142236670: mov r10, qword ptr [r9 + 0x170]
    r10 = v2049;

    // 0x14223667b: mov r9, qword ptr [rbp - 0x20]
    r9 = v2876;

    // 0x14223667f: mov r10, qword ptr [rbp - 0x40]
    r10 = v3014;

    // 0x142236698: mov r10, qword ptr [rbp - 0x38]
    r10 = v3033;

    // 0x1422366a4: mov r9, qword ptr [rbp - 0x30]
    r9 = v3162;

    // 0x1422366d2: add cl, al
    rcx = t50;

    // 0x1422366d4: add cl, dil
    rcx = t51;

    // 0x1422366d7: sub cl, bl
    rcx = t51;

    // 0x1422366e3: and rsi, rdx
    rsi = t52;

    // 0x1422366e6: movzx eax, cl
    rax = t53;

    // 0x1422366e9: shl rax, 0x3e
    rax = t54;

    // 0x1422366ed: sub rsi, qword ptr [rbp - 0xa0]
    rsi = t55;

    // 0x1422366f4: add rsi, rax
    rsi = t56;

    // 0x1422366fe: mov rax, rsi
    rax = v5291;

    // 0x142236701: sub rax, r13
    rax = v5310;

    // 0x142236704: sub rax, qword ptr [rbp - 0x60]
    rax = v5312;

    // 0x142236708: mov r15, qword ptr [rbp - 0x68]
    r15 = v2961;

    // 0x142236710: add rax, qword ptr [rbp - 0x70]
    rax = v4671;

    // 0x14223671e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3363;

    // 0x142236730: mov rsi, r12
    rsi = v4738;

    // 0x142236733: xor rsi, rax
    rsi = t57;

    // 0x142236736: imul rsi, rax
    rsi = t58;

    // 0x14223673a: mov rcx, rsi
    rcx = v5368;

    // 0x14223673d: shr rcx, 0x3c
    rcx = t59;

    // 0x142236741: mov rdx, rsi
    rdx = v5368;

    // 0x142236744: shr rdx, 0x20
    rdx = t60;

    // 0x142236748: shr rdx, cl
    rdx = t61;

    // 0x142236755: mov r8, r12
    r8 = v4738;

    // 0x142236758: xor r8, rdi
    r8 = t62;

    // 0x14223675b: imul r8, rdi
    r8 = t63;

    // 0x14223675f: mov rcx, r8
    rcx = v5408;

    // 0x142236762: shr rcx, 0x3c
    rcx = t64;

    // 0x142236766: mov r9, r8
    r9 = v5408;

    // 0x142236769: shr r9, 0x20
    r9 = t65;

    // 0x14223676d: shr r9, cl
    r9 = t66;

    // 0x142236770: xor rdx, rsi
    rdx = t67;

    // 0x142236773: imul rdx, rax
    rdx = t68;

    // 0x142236777: xor r9, r8
    r9 = t69;

    // 0x14223677a: imul r9, rdi
    r9 = t70;

    // 0x142236788: mov rdi, r12
    rdi = v4738;

    // 0x14223678b: xor rdi, rsi
    rdi = t71;

    // 0x14223678e: imul rdi, rsi
    rdi = t72;

    // 0x142236792: mov rcx, rdi
    rcx = v5470;

    // 0x142236795: shr rcx, 0x3c
    rcx = t73;

    // 0x142236799: mov rax, rdi
    rax = v5470;

    // 0x14223679c: shr rax, 0x20
    rax = t74;

    // 0x1422367a0: shr rax, cl
    rax = t75;

    // 0x1422367a3: xor rax, rdi
    rax = t76;

    // 0x1422367a6: imul rax, rsi
    rax = t77;

    // 0x1422367aa: xor rax, rdx
    rax = t78;

    // 0x1422367b7: mov rdi, r12
    rdi = v4738;

    // 0x1422367ba: xor rdi, rsi
    rdi = t79;

    // 0x1422367bd: imul rdi, rsi
    rdi = t80;

    // 0x1422367c1: mov rcx, rdi
    rcx = v5528;

    // 0x1422367c4: shr rcx, 0x3c
    rcx = t81;

    // 0x1422367c8: mov r8, rdi
    r8 = v5528;

    // 0x1422367cb: shr r8, 0x20
    r8 = t82;

    // 0x1422367cf: shr r8, cl
    r8 = t83;

    // 0x1422367dc: xor rcx, rax
    rcx = t84;

    // 0x1422367df: xor r8, rdi
    r8 = t85;

    // 0x1422367e2: imul r8, rsi
    r8 = t86;

    // 0x1422367e6: xor r8, rdx
    r8 = t87;

    // 0x1422367f3: xor rdi, r8
    rdi = t88;

    // 0x1422367f6: xor r9, rdx
    r9 = t89;

    // 0x142236807: add rax, r9
    rax = t90;

    // 0x14223680c: or rdi, rcx
    rdi = t91;

    // 0x14223680f: sete sil
    rsi = t92;

    // 0x14223681d: xor r12, rdi
    r12 = t93;

    // 0x142236820: imul r12, rdi
    r12 = t94;

    // 0x142236824: mov rcx, r12
    rcx = v5646;

    // 0x142236827: shr rcx, 0x3c
    rcx = t95;

    // 0x14223682b: mov r9, r12
    r9 = v5646;

    // 0x14223682e: shr r9, 0x20
    r9 = t96;

    // 0x142236832: shr r9, cl
    r9 = t97;

    // 0x142236835: xor r9, r12
    r9 = t98;

    // 0x142236838: imul r9, rdi
    r9 = t99;

    // 0x14223683c: xor r9, rdx
    r9 = t100;

    // 0x142236851: sete cl
    rcx = t101;

    // 0x142236854: and ecx, esi
    rcx = t102;

    // 0x142236856: mov r11, rcx
    r11 = v5708;

    // 0x142236867: mov r8, r14
    r8 = v5098;

    // 0x14223686a: xor r8, rsi
    r8 = t103;

    // 0x14223686d: imul r8, rsi
    r8 = t104;

    // 0x142236871: mov rcx, r8
    rcx = v5739;

    // 0x142236874: shr rcx, 0x3c
    rcx = t105;

    // 0x142236878: mov rdi, r8
    rdi = v5739;

    // 0x14223687b: shr rdi, 0x20
    rdi = t106;

    // 0x14223687f: shr rdi, cl
    rdi = t107;

    // 0x14223688c: mov r10, r14
    r10 = v5098;

    // 0x14223688f: xor r10, r9
    r10 = t108;

    // 0x142236892: imul r10, r9
    r10 = t109;

    // 0x142236896: mov rcx, r10
    rcx = v5779;

    // 0x142236899: shr rcx, 0x3c
    rcx = t110;

    // 0x14223689d: mov rdx, r10
    rdx = v5779;

    // 0x1422368a0: shr rdx, 0x20
    rdx = t111;

    // 0x1422368a4: shr rdx, cl
    rdx = t112;

    // 0x1422368a7: xor rdi, r8
    rdi = t113;

    // 0x1422368aa: imul rdi, rsi
    rdi = t114;

    // 0x1422368ae: xor rdx, r10
    rdx = t115;

    // 0x1422368b1: imul rdx, r9
    rdx = t116;

    // 0x1422368b5: xor rdi, rdx
    rdi = t117;

    // 0x1422368c2: xor rsi, rdi
    rsi = t118;

    // 0x1422368cf: mov r8, r14
    r8 = v5098;

    // 0x1422368d2: xor r8, rdi
    r8 = t119;

    // 0x1422368d5: imul r8, rdi
    r8 = t120;

    // 0x1422368d9: mov rcx, r8
    rcx = v5857;

    // 0x1422368dc: shr rcx, 0x3c
    rcx = t121;

    // 0x1422368e0: mov r9, r8
    r9 = v5857;

    // 0x1422368e3: shr r9, 0x20
    r9 = t122;

    // 0x1422368e7: shr r9, cl
    r9 = t123;

    // 0x1422368ea: xor r9, r8
    r9 = t124;

    // 0x1422368ed: imul r9, rdi
    r9 = t125;

    // 0x1422368f1: xor r9, rdx
    r9 = t126;

    // 0x1422368fe: xor rdi, r9
    rdi = t127;

    // 0x14223690b: mov r9, r14
    r9 = v5098;

    // 0x142236915: xor r9, r8
    r9 = t128;

    // 0x142236918: imul r9, r8
    r9 = t129;

    // 0x14223691c: mov rcx, r9
    rcx = v5935;

    // 0x14223691f: shr rcx, 0x3c
    rcx = t130;

    // 0x142236923: mov r10, r9
    r10 = v5935;

    // 0x142236926: shr r10, 0x20
    r10 = t131;

    // 0x14223692a: shr r10, cl
    r10 = t132;

    // 0x14223692d: or rdi, rsi
    rdi = t133;

    // 0x142236930: xor r10, r9
    r10 = t134;

    // 0x142236933: imul r10, r8
    r10 = t135;

    // 0x142236937: xor r10, rdx
    r10 = t136;

    // 0x142236944: xor rcx, r10
    rcx = t137;

    // 0x142236947: imul rax, r11
    rax = t138;

    // 0x14223694b: mov r11, qword ptr [rbp - 0x10]
    r11 = v3214;

    // 0x142236952: mov r9, qword ptr [rbp - 0x58]
    r9 = v2946;

    // 0x142236963: sub rsi, rax
    rsi = t139;

    // 0x142236975: or rcx, rdi
    rcx = t140;

    // 0x142236978: sete r8b
    r8 = t141;

    // 0x14223697c: mov rbx, r8
    rbx = v6056;

    // 0x142236989: mov r8, r14
    r8 = v5098;

    // 0x14223698c: xor r8, rdi
    r8 = t142;

    // 0x14223698f: imul r8, rdi
    r8 = t143;

    // 0x142236993: mov rcx, r8
    rcx = v6071;

    // 0x142236996: shr rcx, 0x3c
    rcx = t144;

    // 0x14223699a: mov r10, r8
    r10 = v6071;

    // 0x14223699d: shr r10, 0x20
    r10 = t145;

    // 0x1422369a1: shr r10, cl
    r10 = t146;

    // 0x1422369ab: xor r10, r8
    r10 = t147;

    // 0x1422369ae: imul r10, rdi
    r10 = t148;

    // 0x1422369b2: xor r10, rdx
    r10 = t149;

    // 0x1422369b5: add rsi, rax
    rsi = v5998;

    // 0x1422369b8: sub r10, rsi
    r10 = t150;

    // 0x1422369c5: add r14, r10
    r14 = t151;

    // 0x1422369d2: mov r8, qword ptr [rbp - 0x20]
    r8 = v5160;

    // 0x1422369d6: mov rdi, r8
    rdi = v6164;

    // 0x1422369d9: xor rdi, rax
    rdi = v6162;

    // 0x1422369e0: mov rcx, rdi
    rcx = v6175;

    // 0x1422369e7: mov rdx, rdi
    rdx = v6175;

    // 0x1422369f5: add r14, rsi
    r14 = v6136;

    // 0x142236a09: mov rdi, r8
    rdi = v6164;

    // 0x142236a0c: xor rdi, rsi
    rdi = v6227;

    // 0x142236a13: mov rcx, rdi
    rcx = v6238;

    // 0x142236a1a: mov rax, rdi
    rax = v6238;

    // 0x142236a38: mov rdi, r8
    rdi = v6164;

    // 0x142236a3b: mov r11, r8
    r11 = v6164;

    // 0x142236a3e: xor rdi, rsi
    rdi = v6285;

    // 0x142236a45: mov rcx, rdi
    rcx = v6298;

    // 0x142236a4c: mov r8, rdi
    r8 = v6298;

    // 0x142236a7a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2934;

    // 0x142236a83: mov r12, r9
    r12 = v6006;

    // 0x142236a90: sub r10, r14
    r10 = t152;

    // 0x142236ab8: mov rdi, r11
    rdi = v6289;

    // 0x142236abb: xor rdi, rsi
    rdi = v6430;

    // 0x142236ac2: mov rcx, rdi
    rcx = v6441;

    // 0x142236ac9: mov r8, rdi
    r8 = v6441;

    // 0x142236aff: mov r8, rsi
    r8 = v6514;

    // 0x142236b10: mov rsi, r11
    rsi = v6289;

    // 0x142236b13: xor rsi, rdx
    rsi = v6534;

    // 0x142236b1a: mov rcx, rsi
    rcx = v6545;

    // 0x142236b21: mov rdi, rsi
    rdi = v6545;

    // 0x142236b39: mov rax, rdi
    rax = v6585;

    // 0x142236b3c: sub rax, r14
    rax = t153;

    // 0x142236b3f: sub rax, r10
    rax = v6605;

    // 0x142236b4c: add r13, rax
    r13 = t154;

    // 0x142236b59: mov r9, qword ptr [rbp - 0x50]
    r9 = v3388;

    // 0x142236b5d: mov rdi, r9
    rdi = v6633;

    // 0x142236b60: xor rdi, rsi
    rdi = v6631;

    // 0x142236b67: mov rcx, rdi
    rcx = v6644;

    // 0x142236b6e: mov rdx, rdi
    rdx = v6644;

    // 0x142236b82: mov rbx, r9
    rbx = v6633;

    // 0x142236b85: xor rbx, r11
    rbx = v6673;

    // 0x142236b8c: mov rcx, rbx
    rcx = v6684;

    // 0x142236b93: mov rax, rbx
    rax = v6684;

    // 0x142236bc5: mov rdi, r9
    rdi = v6633;

    // 0x142236bc8: xor rdi, rdx
    rdi = v6751;

    // 0x142236bcf: mov rcx, rdi
    rcx = v6762;

    // 0x142236bd6: mov r11, rdi
    r11 = v6762;

    // 0x142236bfe: mov r11, r15
    r11 = v5328;

    // 0x142236c08: add rbx, r14
    rbx = v6208;

    // 0x142236c15: sub rdx, rbx
    rdx = t155;

    // 0x142236c38: mov r15, r9
    r15 = v6633;

    // 0x142236c3b: xor r15, rsi
    r15 = v6886;

    // 0x142236c42: mov rcx, r15
    rcx = v6897;

    // 0x142236c49: mov r11, r15
    r11 = v6897;

    // 0x142236c70: mov r15, rsi
    r15 = v6961;

    // 0x142236c7d: mov rsi, r9
    rsi = v6633;

    // 0x142236c80: xor rsi, r11
    rsi = v6965;

    // 0x142236c87: mov rcx, rsi
    rcx = v6976;

    // 0x142236c8e: mov rdi, rsi
    rdi = v6976;

    // 0x142236c9c: mov r9, r15
    r9 = v6963;

    // 0x142236cac: mov rax, rdi
    rax = v7027;

    // 0x142236caf: sub rax, r14
    rax = t156;

    // 0x142236cb2: sub rax, r10
    rax = v7036;

    // 0x142236cb5: sub rax, r13
    rax = v7044;

    // 0x142236cb8: sub rax, rdx
    rax = v7052;

    // 0x142236cc5: add rcx, rax
    rcx = t157;

    // 0x142236cc8: add rbx, qword ptr [rbp - 0x48]
    rbx = t158;

    // 0x142236ccc: add rbx, rdx
    rbx = v7078;

    // 0x142236cd9: add r12, rbx
    r12 = t159;

    // 0x142236ce7: add r12, rcx
    r12 = v7096;

    // 0x142236cff: mov r14, qword ptr [rbp - 0x58]
    r14 = v2946;

    // 0x142236d15: or rcx, rax
    rcx = v7166;

    // 0x142236d18: mov rax, qword ptr [rbp - 0x108]
    rax = v3666;

    // 0x142236d23: or rax, rcx
    rax = v7168;

    // 0x142236d26: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5059;

    // 0x142236d2d: sub r8, rax
    r8 = t160;

    // 0x142236d30: imul r8, qword ptr [rbp - 0x38]
    r8 = t161;

    // 0x142236d35: add r8, rax
    r8 = t162;

    // 0x142236d45: sub rax, r8
    rax = t163;

    // 0x142236d52: add rdx, rax
    rdx = t164;

    // 0x142236d55: mov r15, qword ptr [rbp - 0x10]
    r15 = v6100;

    // 0x142236d59: or r15, qword ptr [rbp - 0x40]
    r15 = v6025;

    // 0x142236d60: mov rax, r14
    rax = v7147;

    // 0x142236d69: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5160;

    // 0x142236d74: sub rsi, r8
    rsi = t165;

    // 0x142236d77: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5098;

    // 0x142236d7e: mov r10, r14
    r10 = v7289;

    // 0x142236d81: sub r10, r8
    r10 = t166;

    // 0x142236d84: lea r11, [r8 + rdx]
    r11 = v7205;

    // 0x142236d88: sub rsi, rdx
    rsi = v7281;

    // 0x142236d8b: sub r10, rdx
    r10 = v7293;

    // 0x142236d8e: mov r13, qword ptr [rbp - 0x28]
    r13 = v6514;

    // 0x142236d92: or r13, qword ptr [rbp - 0x30]
    r13 = v6386;

    // 0x142236d9a: add r11, rsi
    r11 = v7301;

    // 0x142236d9d: sub r10, rsi
    r10 = v7311;

    // 0x142236da0: or r9, qword ptr [rbp - 0x18]
    r9 = v6853;

    // 0x142236da8: add r10, r11
    r10 = v7332;

    // 0x142236daf: mov rax, qword ptr [rbp - 0xe0]
    rax = v5072;

    // 0x142236db6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5113;

    // 0x142236dbd: sub rax, rcx
    rax = t167;

    // 0x142236dc7: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6403;

    // 0x142236dd5: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x142236de3: setne bl
    rbx = t168;

    // 0x142236de6: or bl, sil
    rbx = t168;

    // 0x142236de9: and bl, dl
    rbx = t168;

    // 0x142236def: or r12, r9
    r12 = v7450;

    // 0x142236df2: imul rax, r12
    rax = v7375;

    // 0x142236df6: add rax, rcx
    rax = t169;

    // 0x142236dfd: mov rax, r14
    rax = v7289;

    // 0x142236e00: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5143;

    // 0x142236e07: sub rcx, r14
    rcx = t170;

    // 0x142236e0e: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5175;

    // 0x142236e15: mov rdx, r14
    rdx = v7498;

    // 0x142236e18: sub rdx, rax
    rdx = t171;

    // 0x142236e1b: sub rdx, rcx
    rdx = v7502;

    // 0x142236e22: add rdx, rcx
    rdx = v7494;

    // 0x142236e25: add rdx, rax
    rdx = v7482;

    // 0x142236e2f: mov r11, qword ptr [rbp - 0x20]
    r11 = v5160;

    // 0x142236e33: mov rdx, r11
    rdx = v7549;

    // 0x142236e36: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5085;

    // 0x142236e3d: or rdx, rcx
    rdx = v7553;

    // 0x142236e40: lea rsi, [r11 + rcx]
    rsi = v7553;

    // 0x142236e44: mov r10, rsi
    r10 = v7562;

    // 0x142236e4a: mov rdx, r11
    rdx = v7549;

    // 0x142236e4d: mov rax, r11
    rax = v7549;

    // 0x142236e5d: and r10, r11
    r10 = t172;

    // 0x142236e60: shr rcx, 0x28
    rcx = t173;

    // 0x142236e6a: or ebx, ecx
    rbx = t174;

    // 0x142236e6f: adc eax, ecx
    rax = t175;

    // 0x142236e77: sbb eax, ebx
    rax = t176;

    // 0x142236e79: shl rax, 0x28
    rax = t177;

    // 0x142236e7d: or rax, rsi
    rax = v7659;

    // 0x142236e80: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5100;

    // 0x142236e84: sub rdx, rax
    rdx = t178;

    // 0x142236e87: imul rdx, r12
    rdx = v7675;

    // 0x142236e8b: add rdx, rax
    rdx = t179;

    // 0x142236e95: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3388;

    // 0x142236e99: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3770;

    // 0x142236ea3: mov r11, qword ptr [rbp - 0x38]
    r11 = v5708;

    // 0x142236ea7: imul rdx, r11
    rdx = t180;

    // 0x142236eab: add rsi, rdx
    rsi = t181;

    // 0x142236eae: mov r10, qword ptr [rbp - 0x88]
    r10 = v4506;

    // 0x142236eb5: sub r10, rsi
    r10 = t182;

    // 0x142236ebc: mov rax, qword ptr [rbp - 0x118]
    rax = v2818;

    // 0x142236ec3: sub rax, rsi
    rax = t183;

    // 0x142236ec6: sub rax, r10
    rax = v7748;

    // 0x142236ecd: add rsi, r10
    rsi = v7724;

    // 0x142236ed0: add r10, rdx
    r10 = v7720;

    // 0x142236ed3: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5291;

    // 0x142236eda: sub rdx, r10
    rdx = t184;

    // 0x142236edd: add rsi, rax
    rsi = v7768;

    // 0x142236ee0: sub rdx, rax
    rdx = v7786;

    // 0x142236ee7: add rdx, rsi
    rdx = v7794;

    // 0x142236ef1: mov rax, qword ptr [rbp - 0x58]
    rax = v2946;

    // 0x142236ef9: mov rdx, rax
    rdx = v7842;

    // 0x142236efc: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3956;

    // 0x142236f03: mov rax, rsi
    rax = v7852;

    // 0x142236f06: and rax, 0xffffffffffffff00
    rax = t185;

    // 0x142236f0f: sub rax, rsi
    rax = t186;

    // 0x142236f12: add rax, rdx
    rax = t187;

    // 0x142236f19: add rax, rsi
    rax = v7852;

    // 0x142236f23: mov rax, qword ptr [rbp - 0x80]
    rax = v5126;

    // 0x142236f27: sub rax, r14
    rax = v7904;

    // 0x142236f2a: imul rax, r12
    rax = v7906;

    // 0x142236f2e: add rax, r14
    rax = v7914;

    // 0x142236f38: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5593;

    // 0x142236f3c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6585;

    // 0x142236f40: sub rcx, rdx
    rcx = t188;

    // 0x142236f4d: add rax, rcx
    rax = t189;

    // 0x142236f50: mov r10, qword ptr [rbp - 0x28]
    r10 = v6514;

    // 0x142236f58: sub rdi, rdx
    rdi = t190;

    // 0x142236f5b: sub rdi, rax
    rdi = v7965;

    // 0x142236f68: add rcx, rdi
    rcx = t191;

    // 0x142236f6b: add rdx, qword ptr [rbp - 0x48]
    rdx = t192;

    // 0x142236f6f: add rdx, rax
    rdx = v7991;

    // 0x142236f7c: add rax, rdx
    rax = t193;

    // 0x142236f7f: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7009;

    // 0x142236f8a: add rax, rcx
    rax = v8009;

    // 0x142236f9e: imul rax, r11
    rax = t194;

    // 0x142236fac: imul rdx, r11
    rdx = t195;

    // 0x142236fba: add rcx, rdx
    rcx = t196;

    // 0x142236fc2: sub rdx, rcx
    rdx = v8050;

    // 0x142236fcf: add rsi, rdx
    rsi = t197;

    // 0x142236fd7: sub rdx, rsi
    rdx = v8068;

    // 0x142236fe4: add rdi, rdx
    rdi = t198;

    // 0x142236fec: sub rdx, rdi
    rdx = v8090;

    // 0x142236ff9: add r9, rdx
    r9 = t199;

    // 0x142237000: sub rdx, r9
    rdx = v8112;

    // 0x14223700d: add r10, rdx
    r10 = t200;

    // 0x142237015: sub rdx, r10
    rdx = v8134;

    // 0x142237022: add r11, rdx
    r11 = t201;

    // 0x142237029: add rax, qword ptr [rbp - 0xa8]
    rax = t202;

    // 0x142237030: add rax, rcx
    rax = v8178;

    // 0x142237033: add rax, rsi
    rax = v8186;

    // 0x142237036: add rax, rdi
    rax = v8194;

    // 0x142237039: add rax, r9
    rax = v8202;

    // 0x14223703c: add rax, r10
    rax = v8210;

    // 0x14223703f: add rax, r11
    rax = v8218;

    // 0x14223704c: add rcx, rax
    rcx = t203;

    // 0x14223704f: add rcx, qword ptr [rbp - 0x68]
    rcx = t204;

    // 0x142237053: mov r12, r8
    r12 = v7410;

    // 0x14223705d: pop rbp
    rbp = v2057;

    // 0x140457743: mov rsp, r12
    rsp = v8252;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7359;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7463;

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
    rsi = v7530;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7687;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7814;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7885;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7918;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140457753: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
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
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x1403a7952: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14246a999: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14246a9a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14246a9bc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x76;
    *(uint8_t*)0x7fff001fefe6 = 0xb9;
    *(uint8_t*)0x7fff001fefe5 = 0xd8;
    *(uint8_t*)0x7fff001fefe4 = 0x33;
    *(uint8_t*)0x7fff001fefe3 = 0xaa;
    *(uint8_t*)0x7fff001fefe2 = 0x87;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142235fd0: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142235fe3: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x142235ff2: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x90;
    *(uint8_t*)0x7fff001fed1e = 0x63;
    *(uint8_t*)0x7fff001fed1d = 0xa2;
    *(uint8_t*)0x7fff001fed1c = 0x81;
    *(uint8_t*)0x7fff001fed1b = 0xe3;
    *(uint8_t*)0x7fff001fed1a = 0x81;
    *(uint8_t*)0x7fff001fed19 = 0x24;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x14223601b: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x81e381242d;

    // 0x14223602c: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x14223603c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8f10d2e77254ea20;

    // 0x14223604e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xba05f0cbe059c8a2;

    // 0x142236062: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xba05f0cbe059c8a1;

    // 0x14223606b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1422360aa: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3014;

    // 0x1422360b5: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3033;

    // 0x1422360fa: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2934;

    // 0x142236102: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3129;

    // 0x14223611a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3162;

    // 0x14223611e: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v2961;

    // 0x14223613b: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xe102c0faa17cff9c;

    // 0x142236142: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3214;

    // 0x142236153: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x76;
    *(uint8_t*)0x7fff001fedde = 0xb9;
    *(uint8_t*)0x7fff001feddd = 0xd8;
    *(uint8_t*)0x7fff001feddc = 0x33;
    *(uint8_t*)0x7fff001feddb = 0xaa;
    *(uint8_t*)0x7fff001fedda = 0x87;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2946;

    // 0x1422361bc: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3363;

    // 0x142236232: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3451;

    // 0x142236254: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142236294: cmp rsi, r14
    *(bytes<0>*)<sym> = v3426;

    // 0x14223629b: cmp r8, r14
    *(bytes<0>*)<sym> = v3541;

    // 0x1422362a8: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3666;

    // 0x1422362c5: cmp rdx, rdi
    *(bytes<0>*)<sym> = v3518;

    // 0x1422362dc: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xaf;
    *(uint8_t*)0x7fff001fed96 = 0x80;
    *(uint8_t*)0x7fff001fed95 = 0x68;
    *(uint8_t*)0x7fff001fed94 = 0x9b;
    *(uint8_t*)0x7fff001fed93 = 0x3e;
    *(uint8_t*)0x7fff001fed92 = 0xaf;
    *(uint8_t*)0x7fff001fed91 = 0xcd;
    *(uint64_t*)0x7fff001fed90 = v3770;

    // 0x1422362eb: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3388;

    // 0x1422362f5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3805;

    // 0x14223630a: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x142236329: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3879;

    // 0x142236366: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t289;
    *(uint8_t*)0x7fff001feda6 = t290;
    *(uint8_t*)0x7fff001feda5 = t291;
    *(uint8_t*)0x7fff001feda4 = t292;
    *(uint8_t*)0x7fff001feda3 = t293;
    *(uint8_t*)0x7fff001feda2 = t294;
    *(uint8_t*)0x7fff001feda1 = t295;
    *(uint64_t*)0x7fff001feda0 = v3956;

    // 0x14223636d: lea r14d, [rsi + rbx]
    *(bytes<0>*)<sym> = t296;

    // 0x142236380: mov esi, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x142236382: and esi, edi
    *(bytes<0>*)<sym> = t297;

    // 0x142236384: and eax, edi
    *(bytes<0>*)<sym> = t298;

    // 0x142236386: and r14d, edi
    *(bytes<0>*)<sym> = t298;

    // 0x142236390: mov ebx, edi
    *(bytes<0>*)<sym> = t299;

    // 0x142236398: and ebx, r11d
    *(bytes<0>*)<sym> = t300;

    // 0x14223639b: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = t301;
    *(uint8_t*)0x7fff001fedaa = t302;
    *(uint8_t*)0x7fff001feda9 = t303;
    *(uint32_t*)0x7fff001feda8 = v4040;

    // 0x1422363a3: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422363a8: add edi, ebx
    *(bytes<0>*)<sym> = t299;

    // 0x1422363ac: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422363dd: cmp qword ptr [rbp - 0x80], r10
    *(bytes<0>*)<sym> = v3879;

    // 0x1422363f0: cmp rcx, r10
    *(bytes<0>*)<sym> = v3949;

    // 0x142236440: and r10d, edx
    *(bytes<0>*)<sym> = t304;

    // 0x142236446: and edi, edx
    *(bytes<0>*)<sym> = t304;

    // 0x142236452: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14223645f: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142236470: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142236477: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14223649d: movzx eax, al
    *(bytes<0>*)<sym> = t305;
    *(bytes<0>*)<sym> = t306;

    // 0x1422364a7: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t307;
    *(uint8_t*)0x7fff001fedae = t308;
    *(uint8_t*)0x7fff001fedad = t309;
    *(uint8_t*)0x7fff001fedac = t310;
    *(uint8_t*)0x7fff001fedab = t311;
    *(uint8_t*)0x7fff001fedaa = t312;
    *(uint8_t*)0x7fff001feda9 = t313;
    *(uint64_t*)0x7fff001feda8 = v4506;

    // 0x142236531: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4638;

    // 0x142236549: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4671;

    // 0x142236570: lea edx, [rax + r12]
    *(bytes<0>*)<sym> = t314;

    // 0x142236594: and r11d, r8d
    *(bytes<0>*)<sym> = t315;

    // 0x142236597: and edx, r8d
    *(bytes<0>*)<sym> = t315;

    // 0x1422365ae: add ecx, r9d
    *(bytes<0>*)<sym> = t316;

    // 0x1422365b3: cmp ebx, r11d
    *(bytes<0>*)<sym> = t317;

    // 0x1422365bc: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422365c2: add ecx, edi
    *(bytes<0>*)<sym> = t318;

    // 0x1422365c7: and r14d, r8d
    *(bytes<0>*)<sym> = t319;

    // 0x1422365ce: and r8d, ecx
    *(bytes<0>*)<sym> = t320;

    // 0x1422365f4: cmp r10d, r14d
    *(bytes<0>*)<sym> = t321;

    // 0x1422365fb: add r9d, edi
    *(bytes<0>*)<sym> = t322;

    // 0x1422365fe: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t323;

    // 0x14223660f: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14223662b: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x99;
    *(uint8_t*)0x7fff001fedee = 0x3c;
    *(uint8_t*)0x7fff001feded = 0x2f;
    *(uint8_t*)0x7fff001fedec = 0xaa;
    *(uint8_t*)0x7fff001fedeb = 0xf9;
    *(uint8_t*)0x7fff001fedea = 0x54;
    *(uint8_t*)0x7fff001fede9 = 0x16;
    *(uint64_t*)0x7fff001fede8 = v5046;

    // 0x142236633: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t324;
    *(uint8_t*)0x7fff001fed66 = t325;
    *(uint8_t*)0x7fff001fed65 = t326;
    *(uint8_t*)0x7fff001fed64 = t327;
    *(uint8_t*)0x7fff001fed63 = t328;
    *(uint8_t*)0x7fff001fed62 = t329;
    *(uint8_t*)0x7fff001fed61 = t330;
    *(uint64_t*)0x7fff001fed60 = v5059;

    // 0x14223663e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t331;
    *(uint8_t*)0x7fff001fed56 = t332;
    *(uint8_t*)0x7fff001fed55 = t333;
    *(uint8_t*)0x7fff001fed54 = t334;
    *(uint8_t*)0x7fff001fed53 = t335;
    *(uint8_t*)0x7fff001fed52 = t336;
    *(uint8_t*)0x7fff001fed51 = t337;
    *(uint64_t*)0x7fff001fed50 = v5072;

    // 0x142236649: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t338;
    *(uint8_t*)0x7fff001fed3e = t339;
    *(uint8_t*)0x7fff001fed3d = t340;
    *(uint8_t*)0x7fff001fed3c = t341;
    *(uint8_t*)0x7fff001fed3b = t342;
    *(uint8_t*)0x7fff001fed3a = t343;
    *(uint8_t*)0x7fff001fed39 = t344;
    *(uint64_t*)0x7fff001fed38 = v5085;

    // 0x14223665e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t345;
    *(uint8_t*)0x7fff001fedbe = t346;
    *(uint8_t*)0x7fff001fedbd = t347;
    *(uint8_t*)0x7fff001fedbc = t348;
    *(uint8_t*)0x7fff001fedbb = t349;
    *(uint8_t*)0x7fff001fedba = t350;
    *(uint8_t*)0x7fff001fedb9 = t351;
    *(uint64_t*)0x7fff001fedb8 = v5100;

    // 0x142236669: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t352;
    *(uint8_t*)0x7fff001fed5e = t353;
    *(uint8_t*)0x7fff001fed5d = t354;
    *(uint8_t*)0x7fff001fed5c = t355;
    *(uint8_t*)0x7fff001fed5b = t356;
    *(uint8_t*)0x7fff001fed5a = t357;
    *(uint8_t*)0x7fff001fed59 = t358;
    *(uint64_t*)0x7fff001fed58 = v5113;

    // 0x142236677: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t359;
    *(uint8_t*)0x7fff001fedb6 = t360;
    *(uint8_t*)0x7fff001fedb5 = t361;
    *(uint8_t*)0x7fff001fedb4 = t362;
    *(uint8_t*)0x7fff001fedb3 = t363;
    *(uint8_t*)0x7fff001fedb2 = t364;
    *(uint8_t*)0x7fff001fedb1 = t365;
    *(uint64_t*)0x7fff001fedb0 = v5126;

    // 0x142236687: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5143;

    // 0x1422366a0: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5160;

    // 0x1422366ac: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5175;

    // 0x1422366bf: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422366e6: movzx eax, cl
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x1422366f7: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t368;
    *(uint8_t*)0x7fff001fed36 = t369;
    *(uint8_t*)0x7fff001fed35 = t370;
    *(uint8_t*)0x7fff001fed34 = t371;
    *(uint8_t*)0x7fff001fed33 = t372;
    *(uint8_t*)0x7fff001fed32 = t373;
    *(uint8_t*)0x7fff001fed31 = t374;
    *(uint64_t*)0x7fff001fed30 = v5291;

    // 0x142236722: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v5334;

    // 0x1422367f9: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t375;
    *(uint8_t*)0x7fff001fedc6 = t376;
    *(uint8_t*)0x7fff001fedc5 = t377;
    *(uint8_t*)0x7fff001fedc4 = t378;
    *(uint8_t*)0x7fff001fedc3 = t379;
    *(uint8_t*)0x7fff001fedc2 = t380;
    *(uint8_t*)0x7fff001fedc1 = t381;
    *(uint64_t*)0x7fff001fedc0 = v5593;

    // 0x142236849: cmp r9, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x142236854: and ecx, esi
    *(bytes<0>*)<sym> = t383;

    // 0x142236859: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t384;
    *(uint8_t*)0x7fff001fedfe = t385;
    *(uint8_t*)0x7fff001fedfd = t386;
    *(uint8_t*)0x7fff001fedfc = t387;
    *(uint8_t*)0x7fff001fedfb = t388;
    *(uint8_t*)0x7fff001fedfa = t389;
    *(uint8_t*)0x7fff001fedf9 = t390;
    *(uint64_t*)0x7fff001fedf8 = v5708;

    // 0x14223690e: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t391;
    *(uint8_t*)0x7fff001fed6e = t392;
    *(uint8_t*)0x7fff001fed6d = t393;
    *(uint8_t*)0x7fff001fed6c = t394;
    *(uint8_t*)0x7fff001fed6b = t395;
    *(uint8_t*)0x7fff001fed6a = t396;
    *(uint8_t*)0x7fff001fed69 = t397;
    *(uint64_t*)0x7fff001fed68 = v5098;

    // 0x14223696a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6025;

    // 0x1422369a7: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6100;

    // 0x142236a96: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6386;

    // 0x142236aa1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xf5;
    *(uint8_t*)0x7fff001fed7e = 0xdd;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0xe2;
    *(uint8_t*)0x7fff001fed7b = 0xfb;
    *(uint8_t*)0x7fff001fed7a = 0xdb;
    *(uint8_t*)0x7fff001fed79 = 0xdf;
    *(uint64_t*)0x7fff001fed78 = v6403;

    // 0x142236aea: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6490;

    // 0x142236b02: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6514;

    // 0x142236b35: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x25;
    *(uint8_t*)0x7fff001fedd6 = 0xdc;
    *(uint8_t*)0x7fff001fedd5 = 0x30;
    *(uint8_t*)0x7fff001fedd4 = 0x1b;
    *(uint8_t*)0x7fff001fedd3 = 0x62;
    *(uint8_t*)0x7fff001fedd2 = 0x7;
    *(uint8_t*)0x7fff001fedd1 = 0x2c;
    *(uint64_t*)0x7fff001fedd0 = v6585;

    // 0x142236c1c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6853;

    // 0x142236c69: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x868cda4d0bb3260b;

    // 0x142236ce0: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7009;

    // 0x142236cea: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t398;
    *(uint8_t*)0x7fff001fedce = t399;
    *(uint8_t*)0x7fff001fedcd = t400;
    *(uint8_t*)0x7fff001fedcc = t401;
    *(uint8_t*)0x7fff001fedcb = t402;
    *(uint8_t*)0x7fff001fedca = t403;
    *(uint8_t*)0x7fff001fedc9 = t404;
    *(uint64_t*)0x7fff001fedc8 = v7119;

    // 0x142236dce: or qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xf7;
    *(uint8_t*)0x7fff001fed76 = 0xdd;
    *(uint8_t*)0x7fff001fed75 = 0xf3;
    *(uint8_t*)0x7fff001fed74 = 0xfe;
    *(uint8_t*)0x7fff001fed73 = 0xfb;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xdf;
    *(uint64_t*)0x7fff001fed70 = 0xf7ddf3fefbffdf7f;

    // 0x142236ddc: mov qword ptr [r8], r12
    *(uint8_t*)0x7fff001fee47 = t398;
    *(uint8_t*)0x7fff001fee46 = t399;
    *(uint8_t*)0x7fff001fee45 = t400;
    *(uint8_t*)0x7fff001fee44 = t401;
    *(uint8_t*)0x7fff001fee43 = t402;
    *(uint8_t*)0x7fff001fee42 = t403;
    *(uint8_t*)0x7fff001fee41 = t404;
    *(uint64_t*)0x7fff001fee40 = v7119;

    // 0x142236ddf: mov qword ptr [r8 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
    *(uint64_t*)0x7fff001fee48 = v7359;

    // 0x142236df9: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t412;
    *(uint8_t*)0x7fff001fee76 = t413;
    *(uint8_t*)0x7fff001fee75 = t414;
    *(uint8_t*)0x7fff001fee74 = t415;
    *(uint8_t*)0x7fff001fee73 = t416;
    *(uint8_t*)0x7fff001fee72 = t417;
    *(uint8_t*)0x7fff001fee71 = t418;
    *(uint64_t*)0x7fff001fee70 = v7463;

    // 0x142236e28: mov qword ptr [r8 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t419;
    *(uint8_t*)0x7fff001feece = t420;
    *(uint8_t*)0x7fff001feecd = t421;
    *(uint8_t*)0x7fff001feecc = t422;
    *(uint8_t*)0x7fff001feecb = t423;
    *(uint8_t*)0x7fff001feeca = t424;
    *(uint8_t*)0x7fff001feec9 = t425;
    *(uint64_t*)0x7fff001feec8 = v7530;

    // 0x142236e6a: or ebx, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x142236e6c: cmp r10, rdx
    *(bytes<0>*)<sym> = v7587;

    // 0x142236e6f: adc eax, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x142236e74: cmp r10, rsi
    *(bytes<0>*)<sym> = v7587;

    // 0x142236e77: sbb eax, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x142236e8e: mov qword ptr [r8 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t429;
    *(uint8_t*)0x7fff001fef2e = t430;
    *(uint8_t*)0x7fff001fef2d = t431;
    *(uint8_t*)0x7fff001fef2c = t432;
    *(uint8_t*)0x7fff001fef2b = t433;
    *(uint8_t*)0x7fff001fef2a = t434;
    *(uint8_t*)0x7fff001fef29 = t435;
    *(uint64_t*)0x7fff001fef28 = v7687;

    // 0x142236eea: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t436;
    *(uint8_t*)0x7fff001fef36 = t437;
    *(uint8_t*)0x7fff001fef35 = t438;
    *(uint8_t*)0x7fff001fef34 = t439;
    *(uint8_t*)0x7fff001fef33 = t440;
    *(uint8_t*)0x7fff001fef32 = t441;
    *(uint8_t*)0x7fff001fef31 = t442;
    *(uint64_t*)0x7fff001fef30 = v7814;

    // 0x142236f1c: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t443;
    *(uint8_t*)0x7fff001fef9e = t444;
    *(uint8_t*)0x7fff001fef9d = t445;
    *(uint8_t*)0x7fff001fef9c = t446;
    *(uint8_t*)0x7fff001fef9b = t447;
    *(uint8_t*)0x7fff001fef9a = t448;
    *(uint8_t*)0x7fff001fef99 = t449;
    *(uint64_t*)0x7fff001fef98 = v7885;

    // 0x142236f31: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v7918;

    // 0x142236f8d: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t457;
    *(uint8_t*)0x7fff001fefde = t458;
    *(uint8_t*)0x7fff001fefdd = t459;
    *(uint8_t*)0x7fff001fefdc = t460;
    *(uint8_t*)0x7fff001fefdb = t461;
    *(uint8_t*)0x7fff001fefda = t462;
    *(uint8_t*)0x7fff001fefd9 = t463;
    *(uint64_t*)0x7fff001fefd8 = v8023;

    // 0x140457746: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x14045774b;

    // 0x140457753: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x140457757;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t464;
    *(uint8_t*)0xaf80689b3eafcd1d = t464;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t465;
    *(uint8_t*)0xaf80689b3eafcd1d = t465;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t466;
    *(uint8_t*)0xaf80689b3eafcd1d = t466;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t467;
    *(uint8_t*)0xaf80689b3eafcd1d = t467;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t468;
    *(uint8_t*)0xaf80689b3eafcd1d = t468;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t469;
    *(uint8_t*)0xaf80689b3eafcd1d = t469;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t470;
    *(uint8_t*)0xaf80689b3eafcd1d = t470;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t471;
    *(uint8_t*)0xaf80689b3eafcd1d = t471;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t472;
    *(uint8_t*)0xaf80689b3eafcd1d = t472;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t473;
    *(uint8_t*)0xaf80689b3eafcd1d = t473;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t474;
    *(uint8_t*)0xaf80689b3eafcd1d = t474;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t475;
    *(uint8_t*)0xaf80689b3eafcd1d = t475;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t476;
    *(uint8_t*)0xaf80689b3eafcd1d = t476;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t477;
    *(uint8_t*)0xaf80689b3eafcd1d = t477;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t478;
    *(uint8_t*)0xaf80689b3eafcd1d = t478;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t479;
    *(uint8_t*)0xaf80689b3eafcd1d = t479;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t480;
    *(uint8_t*)0xaf80689b3eafcd1d = t480;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t481;
    *(uint8_t*)0xaf80689b3eafcd1d = t481;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t482;
    *(uint8_t*)0xaf80689b3eafcd1d = t482;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t483;
    *(uint8_t*)0xaf80689b3eafcd1d = t483;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t484;
    *(uint8_t*)0xaf80689b3eafcd1d = t484;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t485;
    *(uint8_t*)0xaf80689b3eafcd1d = t485;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t486;
    *(uint8_t*)0xaf80689b3eafcd1d = t486;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t487;
    *(uint8_t*)0xaf80689b3eafcd1d = t487;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t488;
    *(uint8_t*)0xaf80689b3eafcd1d = t488;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t489;
    *(uint8_t*)0xaf80689b3eafcd1d = t489;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t490;
    *(uint8_t*)0xaf80689b3eafcd1d = t490;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t491;
    *(uint8_t*)0xaf80689b3eafcd1d = t491;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t492;
    *(uint8_t*)0xaf80689b3eafcd1d = t492;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t493;
    *(uint8_t*)0xaf80689b3eafcd1d = t493;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t494;
    *(uint8_t*)0xaf80689b3eafcd1d = t494;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t495;
    *(uint8_t*)0xaf80689b3eafcd1d = t495;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t496;
    *(uint8_t*)0xaf80689b3eafcd1d = t496;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t497;
    *(uint8_t*)0xaf80689b3eafcd1d = t497;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t498;
    *(uint8_t*)0xaf80689b3eafcd1d = t498;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t499;
    *(uint8_t*)0xaf80689b3eafcd1d = t499;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t500;
    *(uint8_t*)0xaf80689b3eafcd1d = t500;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t501;
    *(uint8_t*)0xaf80689b3eafcd1d = t501;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t502;
    *(uint8_t*)0xaf80689b3eafcd1d = t502;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t503;
    *(uint8_t*)0xaf80689b3eafcd1d = t503;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t504;
    *(uint8_t*)0xaf80689b3eafcd1d = t504;

    // 0xaf80689b3eafcd6f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t505;
    *(uint8_t*)0xaf80689b3eafcd1d = t505;

    // 0xaf80689b3eafcd71: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t506;
    *(uint8_t*)0xaf80689b3eafcd1d = t506;
```
