# Devirtualized pseudocode — chain driver_14049a7d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049a7d5` |
| seed | `0x3dc4bc269432ca75` |
| insns_emulated | `3924` |
| expected_insns | `1069` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1010 |
| raw mem_writes | 6731 |
| stmts after lifting | 2239 |
| constant-only writes before fold | 1169 |
| constant-only writes after fold  | 1169 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 615 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.29 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15d4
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
   t29 = (v4555 - v4534)
   t30 = (v4577 & v4575)
   t31 = (v4604 + v4563)
   t32 = (v4573 >> 0x27)
   t33 = (v4524 + v4534)
   t34 = (v4669 + v4638)
   t35 = zext<?>(v4755)
   t36 = (v4768 >> 0x1e)
   t37 = zext<?>(v4804)
   t38 = zext<?>(v4812)
   t39 = (v4820 >> 0x1f)
   t40 = zext<?>(v4847)
   t41 = concat(0x0, (((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4890)
   t43 = zext<?>(v4901)
   t44 = zext<?>(v4925)
   t45 = (v4917 << 0x1f)
   t46 = (v4813 | v4933)
   t47 = (v4947 >> 0x3d)
   t48 = (v4972 >> 0x3e)
   t49 = concat(0x0, (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4998)
   t51 = concat(extract<63:8>(v4999), ((v5012 == 1) ? 0x1 : 0x0))
   t52 = concat(0x0, ((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)))
   t53 = concat(0x0, (((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)) | (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0)))
   t54 = concat(0x0, extract<7:0>(v4974))
   t55 = concat(0x0, (extract<7:0>(v4974) + (((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)) | (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0))))
   t56 = (v5263 & v4940)
   t57 = zext<?>(v5273)
   t58 = (v5274 << 0x3e)
   t59 = (v5265 - v3770)
   t60 = (v5283 + v5276)
   t61 = (v5310 - v4534)
   t62 = (v5312 - v4638)
   t63 = (v5330 + v4671)
   t64 = (v5359 ^ v5357)
   t65 = (v5361 * v5357)
   t66 = (v5372 >> 0x3c)
   t67 = (v5381 >> 0x20)
   t68 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t69 = (v5399 ^ v5397)
   t70 = (v5401 * v5397)
   t71 = (v5412 >> 0x3c)
   t72 = (v5421 >> 0x20)
   t73 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
   t74 = (v5390 ^ v5368)
   t75 = (v5437 * v5357)
   t76 = (v5430 ^ v5408)
   t77 = (v5448 * v5397)
   t78 = (v5461 ^ v5459)
   t79 = (v5463 * v5459)
   t80 = (v5474 >> 0x3c)
   t81 = (v5483 >> 0x20)
   t82 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t83 = (v5492 ^ v5470)
   t84 = (v5499 * v5459)
   t85 = (v5506 ^ v5444)
   t86 = (v5519 ^ v5517)
   t87 = (v5521 * v5517)
   t88 = (v5532 >> 0x3c)
   t89 = (v5541 >> 0x20)
   t90 = (v5543 >> (zext<64>(extract<7:0>(v5534)) & 0x3f))
   t91 = (v5557 ^ v5510)
   t92 = (v5550 ^ v5528)
   t93 = (v5566 * v5517)
   t94 = (v5573 ^ v5444)
   t95 = (v5584 ^ v5577)
   t96 = (v5455 ^ v5444)
   t97 = (v5611 + v5593)
   t98 = (v5586 | v5559)
   t99 = concat(0x0, ((v5633 == 1) ? 0x1 : 0x0))
  t100 = (v4738 ^ v5637)
  t101 = (v5639 * v5637)
  t102 = (v5650 >> 0x3c)
  t103 = (v5659 >> 0x20)
  t104 = (v5661 >> (zext<64>(extract<7:0>(v5652)) & 0x3f))
  t105 = (v5668 ^ v5646)
  t106 = (v5675 * v5637)
  t107 = (v5682 ^ v5444)
  t108 = concat(0x0, ((v5701 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v5707)
  t110 = (v5730 ^ v5728)
  t111 = (v5732 * v5728)
  t112 = (v5743 >> 0x3c)
  t113 = (v5752 >> 0x20)
  t114 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
  t115 = (v5770 ^ v5768)
  t116 = (v5772 * v5768)
  t117 = (v5783 >> 0x3c)
  t118 = (v5792 >> 0x20)
  t119 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
  t120 = (v5761 ^ v5739)
  t121 = (v5808 * v5728)
  t122 = (v5801 ^ v5779)
  t123 = (v5819 * v5768)
  t124 = (v5815 ^ v5826)
  t125 = (v5837 ^ v5830)
  t126 = (v5848 ^ v5846)
  t127 = (v5850 * v5846)
  t128 = (v5861 >> 0x3c)
  t129 = (v5870 >> 0x20)
  t130 = (v5872 >> (zext<64>(extract<7:0>(v5863)) & 0x3f))
  t131 = (v5879 ^ v5857)
  t132 = (v5886 * v5846)
  t133 = (v5893 ^ v5826)
  t134 = (v5904 ^ v5897)
  t135 = (v5915 ^ v5913)
  t136 = (v5928 * v5913)
  t137 = (v5939 >> 0x3c)
  t138 = (v5948 >> 0x20)
  t139 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
  t140 = (v5906 | v5839)
  t141 = (v5957 ^ v5935)
  t142 = (v5971 * v5913)
  t143 = (v5978 ^ v5826)
  t144 = (v5989 ^ v5982)
  t145 = (v5613 * v5715)
  t146 = (v6015 - v5998)
  t147 = (v5991 | v5964)
  t148 = concat(0x0, ((v6054 == 1) ? 0x1 : 0x0))
  t149 = (v6062 ^ v6060)
  t150 = (v6064 * v6060)
  t151 = (v6075 >> 0x3c)
  t152 = (v6084 >> 0x20)
  t153 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
  t154 = zext<?>(v6100)
  t155 = (v6093 ^ v6071)
  t156 = (v6119 * v6060)
  t157 = (v6126 ^ v5826)
  t158 = (v6038 + v5998)
  t159 = (v6130 - v6137)
  t160 = (v6153 + v6145)
  t161 = (v6155 * v6101)
  t162 = (v6205 + v6137)
  t163 = (v6377 - v6209)
  t164 = (v6604 - v6209)
  t165 = (v6606 - v6400)
  t166 = (v6622 + v6614)
  t167 = (v6834 + v6209)
  t168 = (v6844 - v6836)
  t169 = (v7035 - v6209)
  t170 = (v7037 - v6400)
  t171 = (v7053 - v6867)
  t172 = (v7069 + v7061)
  t173 = (v6836 + v5046)
  t174 = (v7079 + v6867)
  t175 = (v7095 + v7087)
  t176 = (v7192 - v7185)
  t177 = (v7194 * v5708)
  t178 = (v7202 + v7185)
  t179 = (v7216 - v7206)
  t180 = (v7231 + v7223)
  t181 = (v7241 | v6025)
  t182 = (v7233 * v7243)
  t183 = -(v7206)
  t184 = (v7292 - v7206)
  t185 = (v7206 + v7278)
  t186 = (v7282 - v7278)
  t187 = (v7294 - v7278)
  t188 = (v7302 + v7329)
  t189 = (v7312 - v7329)
  t190 = (v7356 + v7333)
  t191 = (v7372 - v7374)
  t192 = concat(extract<63:8>(v7329), 0x0)
  t193 = concat(extract<63:8>(v7087), 0x1)
  t194 = concat(extract<63:8>(v7087), 0x0)
  t195 = (v7460 + v7374)
  t196 = -(v7290)
  t197 = -(v7483)
  t198 = (v7503 - v7495)
  t199 = (v7519 + v7495)
  t200 = (v7523 + v7483)
  t201 = (v7565 & v7579)
  t202 = (v7554 >> 0x28)
  t203 = zext<?>(v7611)
  t204 = zext<?>(v7627)
  t205 = zext<?>(v7651)
  t206 = (v7652 << 0x28)
  t207 = (v7674 - v7667)
  t208 = (v7684 + v7667)
  t209 = (v7711 * v7719)
  t210 = (v7709 + v7721)
  t211 = (v7733 - v7725)
  t212 = (v7735 * v7243)
  t213 = (v7747 - v7725)
  t214 = (v7749 - v7743)
  t215 = (v7725 + v7743)
  t216 = (v7743 + v7721)
  t217 = (v7785 - v7777)
  t218 = (v7769 + v7765)
  t219 = (v7787 - v7765)
  t220 = (v7811 + v7795)
  t221 = (v7855 & 0xffffffffffffff00)
  t222 = (v7857 - v7853)
  t223 = (v7866 + v7864)
  t224 = (v7882 + v7853)
  t225 = (v7940 - v7938)
  t226 = (v7950 + v7942)
  t227 = (v7028 - v7938)
  t228 = (v7982 + v7974)
  t229 = (v7938 + v5046)
  t230 = (v8008 + v8000)
  t231 = (v8043 * v7719)
  t232 = (v8049 * v7719)
  t233 = (v8055 + v8051)
  t234 = (v8051 - v8065)
  t235 = (v8077 + v8069)
  t236 = (v8079 * v6101)
  t237 = (v8069 - v8087)
  t238 = (v8099 + v8091)
  t239 = (v8091 - v8109)
  t240 = (v8121 + v8113)
  t241 = (v8143 + v8135)
  t242 = (v8135 - v8153)
  t243 = (v8165 + v8157)
  t244 = (v8045 + v2805)
  t245 = (v8179 + v8065)
  t246 = (v8187 + v8087)
  t247 = (v8195 + v8109)
  t248 = (v8211 + v8153)
  t249 = (v8235 + v8227)
  t250 = (v8237 + v7120)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2050)
  t259 = extract<55:48>(v2050)
  t260 = extract<47:40>(v2050)
  t261 = extract<39:32>(v2050)
  t262 = extract<31:24>(v2050)
  t263 = extract<23:16>(v2050)
  t264 = extract<15:8>(v2050)
  t265 = extract<63:56>(v2054)
  t266 = extract<55:48>(v2054)
  t267 = extract<47:40>(v2054)
  t268 = extract<39:32>(v2054)
  t269 = extract<31:24>(v2054)
  t270 = extract<23:16>(v2054)
  t271 = extract<15:8>(v2054)
  t272 = extract<63:56>(v2058)
  t273 = extract<55:48>(v2058)
  t274 = extract<47:40>(v2058)
  t275 = extract<39:32>(v2058)
  t276 = extract<31:24>(v2058)
  t277 = extract<23:16>(v2058)
  t278 = extract<15:8>(v2058)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2053)
  t294 = extract<55:48>(v2053)
  t295 = extract<47:40>(v2053)
  t296 = extract<39:32>(v2053)
  t297 = extract<31:24>(v2053)
  t298 = extract<23:16>(v2053)
  t299 = extract<15:8>(v2053)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = extract<63:56>(v2403)
  t315 = extract<55:48>(v2403)
  t316 = extract<47:40>(v2403)
  t317 = extract<39:32>(v2403)
  t318 = extract<31:24>(v2403)
  t319 = extract<23:16>(v2403)
  t320 = extract<15:8>(v2403)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2049)
  t329 = extract<55:48>(v2049)
  t330 = extract<47:40>(v2049)
  t331 = extract<39:32>(v2049)
  t332 = extract<31:24>(v2049)
  t333 = extract<23:16>(v2049)
  t334 = extract<15:8>(v2049)
  t335 = extract<63:56>(v3956)
  t336 = extract<55:48>(v3956)
  t337 = extract<47:40>(v3956)
  t338 = extract<39:32>(v3956)
  t339 = extract<31:24>(v3956)
  t340 = extract<23:16>(v3956)
  t341 = extract<15:8>(v3956)
  t342 = extract<31:0>(v3956)
  t343 = (v3999 & 0x1fffffff)
  t344 = (v3969 & 0x1fffffff)
  t345 = extract<31:0>(v4028)
  t346 = (v4035 & 0x1fffffff)
  t347 = extract<31:24>(v4040)
  t348 = extract<23:16>(v4040)
  t349 = extract<15:8>(v4040)
  t350 = (v4072 & 0x1fffffff)
  t351 = extract<7:0>(v4366)
  t352 = zext<?>(v4495)
  t353 = extract<63:56>(v4506)
  t354 = extract<55:48>(v4506)
  t355 = extract<47:40>(v4506)
  t356 = extract<39:32>(v4506)
  t357 = extract<31:24>(v4506)
  t358 = extract<23:16>(v4506)
  t359 = extract<15:8>(v4506)
  t360 = extract<63:56>(v4638)
  t361 = extract<55:48>(v4638)
  t362 = extract<47:40>(v4638)
  t363 = extract<39:32>(v4638)
  t364 = extract<31:24>(v4638)
  t365 = extract<23:16>(v4638)
  t366 = extract<15:8>(v4638)
  t367 = extract<63:56>(v4671)
  t368 = extract<55:48>(v4671)
  t369 = extract<47:40>(v4671)
  t370 = extract<39:32>(v4671)
  t371 = extract<31:24>(v4671)
  t372 = extract<23:16>(v4671)
  t373 = extract<15:8>(v4671)
  t374 = extract<31:0>(v4738)
  t375 = (v4755 & 0x7fffffff)
  t376 = extract<31:0>(v4822)
  t377 = -(v4804)
  t378 = (v4847 + extract<31:0>(v4871))
  t379 = (v4890 & 0x7fffffff)
  t380 = (0x7fffffff & v4890)
  t381 = -(v4901)
  t382 = (extract<31:0>(v4822) + extract<31:0>(v4871))
  t383 = (v4998 & 0x7fffffff)
  t384 = extract<63:56>(v5059)
  t385 = extract<55:48>(v5059)
  t386 = extract<47:40>(v5059)
  t387 = extract<39:32>(v5059)
  t388 = extract<31:24>(v5059)
  t389 = extract<23:16>(v5059)
  t390 = extract<15:8>(v5059)
  t391 = extract<63:56>(v5072)
  t392 = extract<55:48>(v5072)
  t393 = extract<47:40>(v5072)
  t394 = extract<39:32>(v5072)
  t395 = extract<31:24>(v5072)
  t396 = extract<23:16>(v5072)
  t397 = extract<15:8>(v5072)
  t398 = extract<63:56>(v5085)
  t399 = extract<55:48>(v5085)
  t400 = extract<47:40>(v5085)
  t401 = extract<39:32>(v5085)
  t402 = extract<31:24>(v5085)
  t403 = extract<23:16>(v5085)
  t404 = extract<15:8>(v5085)
  t405 = extract<63:56>(v5100)
  t406 = extract<55:48>(v5100)
  t407 = extract<47:40>(v5100)
  t408 = extract<39:32>(v5100)
  t409 = extract<31:24>(v5100)
  t410 = extract<23:16>(v5100)
  t411 = extract<15:8>(v5100)
  t412 = extract<63:56>(v5113)
  t413 = extract<55:48>(v5113)
  t414 = extract<47:40>(v5113)
  t415 = extract<39:32>(v5113)
  t416 = extract<31:24>(v5113)
  t417 = extract<23:16>(v5113)
  t418 = extract<15:8>(v5113)
  t419 = extract<63:56>(v5126)
  t420 = extract<55:48>(v5126)
  t421 = extract<47:40>(v5126)
  t422 = extract<39:32>(v5126)
  t423 = extract<31:24>(v5126)
  t424 = extract<23:16>(v5126)
  t425 = extract<15:8>(v5126)
  t426 = (extract<7:0>(v4974) + (((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)) | (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0)))
  t427 = zext<?>(v5272)
  t428 = extract<63:56>(v5291)
  t429 = extract<55:48>(v5291)
  t430 = extract<47:40>(v5291)
  t431 = extract<39:32>(v5291)
  t432 = extract<31:24>(v5291)
  t433 = extract<23:16>(v5291)
  t434 = extract<15:8>(v5291)
  t435 = extract<63:56>(v5334)
  t436 = extract<55:48>(v5334)
  t437 = extract<47:40>(v5334)
  t438 = extract<39:32>(v5334)
  t439 = extract<31:24>(v5334)
  t440 = extract<23:16>(v5334)
  t441 = extract<15:8>(v5334)
  t442 = extract<63:56>(v5593)
  t443 = extract<55:48>(v5593)
  t444 = extract<47:40>(v5593)
  t445 = extract<39:32>(v5593)
  t446 = extract<31:24>(v5593)
  t447 = extract<23:16>(v5593)
  t448 = extract<15:8>(v5593)
  t449 = (v5686 - v5693)
  t450 = (extract<31:0>(v5705) & extract<31:0>(v5635))
  t451 = extract<63:56>(v5708)
  t452 = extract<55:48>(v5708)
  t453 = extract<47:40>(v5708)
  t454 = extract<39:32>(v5708)
  t455 = extract<31:24>(v5707)
  t456 = extract<23:16>(v5707)
  t457 = extract<15:8>(v5707)
  t458 = extract<63:56>(v5098)
  t459 = extract<55:48>(v5098)
  t460 = extract<47:40>(v5098)
  t461 = extract<39:32>(v5098)
  t462 = extract<31:24>(v5098)
  t463 = extract<23:16>(v5098)
  t464 = extract<15:8>(v5098)
  t465 = (extract<31:0>(v6058) & 0x1)
  t466 = extract<63:56>(v6101)
  t467 = extract<55:48>(v6101)
  t468 = extract<47:40>(v6101)
  t469 = extract<39:32>(v6101)
  t470 = extract<31:24>(v6100)
  t471 = extract<23:16>(v6100)
  t472 = extract<15:8>(v6100)
  t473 = extract<63:56>(v7120)
  t474 = extract<55:48>(v7120)
  t475 = extract<47:40>(v7120)
  t476 = extract<39:32>(v7120)
  t477 = extract<31:24>(v7120)
  t478 = extract<23:16>(v7120)
  t479 = extract<15:8>(v7120)
  t480 = extract<63:56>(v7360)
  t481 = extract<55:48>(v7360)
  t482 = extract<47:40>(v7360)
  t483 = extract<39:32>(v7360)
  t484 = extract<31:24>(v7360)
  t485 = extract<23:16>(v7360)
  t486 = extract<15:8>(v7360)
  t487 = extract<63:56>(v7464)
  t488 = extract<55:48>(v7464)
  t489 = extract<47:40>(v7464)
  t490 = extract<39:32>(v7464)
  t491 = extract<31:24>(v7464)
  t492 = extract<23:16>(v7464)
  t493 = extract<15:8>(v7464)
  t494 = extract<63:56>(v7531)
  t495 = extract<55:48>(v7531)
  t496 = extract<47:40>(v7531)
  t497 = extract<39:32>(v7531)
  t498 = extract<31:24>(v7531)
  t499 = extract<23:16>(v7531)
  t500 = extract<15:8>(v7531)
  t501 = extract<31:0>(v7595)
  t502 = (extract<31:0>(v7595) + zext<?>(v7621))
  t503 = (v7627 - (v7611 + zext<?>(v7645)))
  t504 = extract<63:56>(v7688)
  t505 = extract<55:48>(v7688)
  t506 = extract<47:40>(v7688)
  t507 = extract<39:32>(v7688)
  t508 = extract<31:24>(v7688)
  t509 = extract<23:16>(v7688)
  t510 = extract<15:8>(v7688)
  t511 = extract<63:56>(v7815)
  t512 = extract<55:48>(v7815)
  t513 = extract<47:40>(v7815)
  t514 = extract<39:32>(v7815)
  t515 = extract<31:24>(v7815)
  t516 = extract<23:16>(v7815)
  t517 = extract<15:8>(v7815)
  t518 = extract<63:56>(v7886)
  t519 = extract<55:48>(v7886)
  t520 = extract<47:40>(v7886)
  t521 = extract<39:32>(v7886)
  t522 = extract<31:24>(v7886)
  t523 = extract<23:16>(v7886)
  t524 = extract<15:8>(v7886)
  t525 = extract<63:56>(v7919)
  t526 = extract<55:48>(v7919)
  t527 = extract<47:40>(v7919)
  t528 = extract<39:32>(v7919)
  t529 = extract<31:24>(v7919)
  t530 = extract<23:16>(v7919)
  t531 = extract<15:8>(v7919)
  t532 = extract<63:56>(v8024)
  t533 = extract<55:48>(v8024)
  t534 = extract<47:40>(v8024)
  t535 = extract<39:32>(v8024)
  t536 = extract<31:24>(v8024)
  t537 = extract<23:16>(v8024)
  t538 = extract<15:8>(v8024)
  t539 = extract<7:0>(v8313)
  t540 = (0x2 * extract<7:0>(v8313))
  t541 = (0x3 * extract<7:0>(v8313))
  t542 = (0x4 * extract<7:0>(v8313))
  t543 = (0x5 * extract<7:0>(v8313))
  t544 = (0x6 * extract<7:0>(v8313))
  t545 = (0x7 * extract<7:0>(v8313))
  t546 = (0x8 * extract<7:0>(v8313))
  t547 = (0x9 * extract<7:0>(v8313))
  t548 = (0xa * extract<7:0>(v8313))
  t549 = (0xb * extract<7:0>(v8313))
  t550 = (0xc * extract<7:0>(v8313))
  t551 = (0xd * extract<7:0>(v8313))
  t552 = (0xe * extract<7:0>(v8313))
  t553 = (0xf * extract<7:0>(v8313))
  t554 = (0x10 * extract<7:0>(v8313))
  t555 = (0x11 * extract<7:0>(v8313))
  t556 = (0x12 * extract<7:0>(v8313))
  t557 = (0x13 * extract<7:0>(v8313))
  t558 = (0x14 * extract<7:0>(v8313))
  t559 = (0x15 * extract<7:0>(v8313))
  t560 = (0x16 * extract<7:0>(v8313))
  t561 = (0x17 * extract<7:0>(v8313))
  t562 = (0x18 * extract<7:0>(v8313))
  t563 = (0x19 * extract<7:0>(v8313))
  t564 = (0x1a * extract<7:0>(v8313))
  t565 = (0x1b * extract<7:0>(v8313))
  t566 = (0x1c * extract<7:0>(v8313))
  t567 = (0x1d * extract<7:0>(v8313))
  t568 = (0x1e * extract<7:0>(v8313))
  t569 = (0x1f * extract<7:0>(v8313))
  t570 = (0x20 * extract<7:0>(v8313))
  t571 = (0x21 * extract<7:0>(v8313))
  t572 = (0x22 * extract<7:0>(v8313))
  t573 = (0x23 * extract<7:0>(v8313))
  t574 = (0x24 * extract<7:0>(v8313))
  t575 = (0x25 * extract<7:0>(v8313))
  t576 = (0x26 * extract<7:0>(v8313))
  t577 = (0x27 * extract<7:0>(v8313))
  t578 = (0x28 * extract<7:0>(v8313))
  t579 = (0x29 * extract<7:0>(v8313))
  t580 = (0x2a * extract<7:0>(v8313))
  t581 = (0x2b * extract<7:0>(v8313))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14175074e: mov rax, qword ptr [r12]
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

    // 0x1422360fe: imul rsi, r9
    rsi = v3081;

    // 0x142236116: imul rdx, r8
    rdx = v3154;

    // 0x142236167: imul r10, rsi
    r10 = v3257;

    // 0x14223618b: imul rdx, r9
    rdx = v3296;

    // 0x1422361b5: imul rsi, r8
    rsi = v3335;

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

    // 0x1422364b8: imul r13, qword ptr [rbp - 0x10]
    r13 = v4526;

    // 0x1422364d5: sub r8, r13
    r8 = t29;

    // 0x1422364d8: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x1422364df: mov rdi, qword ptr [rax + 0xf8]
    rdi = v2053;

    // 0x1422364f0: mov rax, rdi
    rax = v4573;

    // 0x1422364f3: and rax, rcx
    rax = t30;

    // 0x1422364f6: mov r9, qword ptr [rbp - 0x50]
    r9 = v3388;

    // 0x142236500: mov rsi, rax
    rsi = v4595;

    // 0x142236503: mov rcx, rdx
    rcx = v4596;

    // 0x142236510: add rax, r8
    rax = t31;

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

    // 0x14223652c: imul rbx, qword ptr [rbp - 0x18]
    rbx = v4614;

    // 0x142236535: shr rdi, 0x27
    rdi = t32;

    // 0x142236539: mov rax, rdi
    rax = v4653;

    // 0x14223653f: mov r15, rdx
    r15 = v4663;

    // 0x142236542: lea rdx, [r10 + r13]
    rdx = t33;

    // 0x142236546: add rdx, rbx
    rdx = t34;

    // 0x14223654d: add rax, r8
    rax = v4634;

    // 0x14223655c: add rax, rsi
    rax = v4600;

    // 0x142236564: mov r12, qword ptr [rbp - 0x90]
    r12 = v3956;

    // 0x142236570: lea edx, [rax + r12]
    rdx = t35;

    // 0x142236574: mov r11d, edx
    r11 = t35;

    // 0x142236577: sub edx, ecx
    rdx = t35;

    // 0x142236579: mov rcx, r12
    rcx = v4738;

    // 0x14223657c: shr rcx, 0x1e
    rcx = t36;

    // 0x142236580: mov rsi, rax
    rsi = v4720;

    // 0x142236594: and r11d, r8d
    r11 = t37;

    // 0x142236597: and edx, r8d
    rdx = t38;

    // 0x14223659a: mov r9, r12
    r9 = v4738;

    // 0x14223659d: shr r9, 0x1f
    r9 = t39;

    // 0x1422365a1: mov rcx, rax
    rcx = v4720;

    // 0x1422365ae: add ecx, r9d
    rcx = t40;

    // 0x1422365b6: seta dil
    rdi = t41;

    // 0x1422365c2: add ecx, edi
    rcx = t42;

    // 0x1422365c4: mov r14d, ecx
    r14 = t42;

    // 0x1422365c7: and r14d, r8d
    r14 = t43;

    // 0x1422365ca: sub ecx, esi
    rcx = t42;

    // 0x1422365cc: sub ecx, ebx
    rcx = t42;

    // 0x1422365ce: and r8d, ecx
    r8 = t44;

    // 0x1422365d1: shl rcx, 0x1f
    rcx = t45;

    // 0x1422365d5: or rdx, rcx
    rdx = t46;

    // 0x1422365d8: mov r11, r12
    r11 = v4738;

    // 0x1422365db: shr r11, 0x3d
    r11 = t47;

    // 0x1422365df: mov rcx, rax
    rcx = v4720;

    // 0x1422365e9: mov rax, r12
    rax = v4738;

    // 0x1422365ec: shr rax, 0x3e
    rax = t48;

    // 0x1422365f7: seta r10b
    r10 = t49;

    // 0x1422365fb: add r9d, edi
    r9 = t50;

    // 0x142236605: sete r9b
    r9 = t51;

    // 0x142236609: and dil, r9b
    rdi = t52;

    // 0x14223660c: or dil, r10b
    rdi = t53;

    // 0x142236619: mov r9, qword ptr [rbp - 0x48]
    r9 = v3129;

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
    rcx = t54;

    // 0x1422366d4: add cl, dil
    rcx = t55;

    // 0x1422366d7: sub cl, bl
    rcx = t55;

    // 0x1422366e3: and rsi, rdx
    rsi = t56;

    // 0x1422366e6: movzx eax, cl
    rax = t57;

    // 0x1422366e9: shl rax, 0x3e
    rax = t58;

    // 0x1422366ed: sub rsi, qword ptr [rbp - 0xa0]
    rsi = t59;

    // 0x1422366f4: add rsi, rax
    rsi = t60;

    // 0x1422366fe: mov rax, rsi
    rax = v5291;

    // 0x142236701: sub rax, r13
    rax = t61;

    // 0x142236704: sub rax, qword ptr [rbp - 0x60]
    rax = t62;

    // 0x142236708: mov r15, qword ptr [rbp - 0x68]
    r15 = v2961;

    // 0x14223670c: imul rax, r15
    rax = v5320;

    // 0x142236710: add rax, qword ptr [rbp - 0x70]
    rax = t63;

    // 0x14223671e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3363;

    // 0x142236730: mov rsi, r12
    rsi = v4738;

    // 0x142236733: xor rsi, rax
    rsi = t64;

    // 0x142236736: imul rsi, rax
    rsi = t65;

    // 0x14223673a: mov rcx, rsi
    rcx = v5368;

    // 0x14223673d: shr rcx, 0x3c
    rcx = t66;

    // 0x142236741: mov rdx, rsi
    rdx = v5368;

    // 0x142236744: shr rdx, 0x20
    rdx = t67;

    // 0x142236748: shr rdx, cl
    rdx = t68;

    // 0x142236755: mov r8, r12
    r8 = v4738;

    // 0x142236758: xor r8, rdi
    r8 = t69;

    // 0x14223675b: imul r8, rdi
    r8 = t70;

    // 0x14223675f: mov rcx, r8
    rcx = v5408;

    // 0x142236762: shr rcx, 0x3c
    rcx = t71;

    // 0x142236766: mov r9, r8
    r9 = v5408;

    // 0x142236769: shr r9, 0x20
    r9 = t72;

    // 0x14223676d: shr r9, cl
    r9 = t73;

    // 0x142236770: xor rdx, rsi
    rdx = t74;

    // 0x142236773: imul rdx, rax
    rdx = t75;

    // 0x142236777: xor r9, r8
    r9 = t76;

    // 0x14223677a: imul r9, rdi
    r9 = t77;

    // 0x142236788: mov rdi, r12
    rdi = v4738;

    // 0x14223678b: xor rdi, rsi
    rdi = t78;

    // 0x14223678e: imul rdi, rsi
    rdi = t79;

    // 0x142236792: mov rcx, rdi
    rcx = v5470;

    // 0x142236795: shr rcx, 0x3c
    rcx = t80;

    // 0x142236799: mov rax, rdi
    rax = v5470;

    // 0x14223679c: shr rax, 0x20
    rax = t81;

    // 0x1422367a0: shr rax, cl
    rax = t82;

    // 0x1422367a3: xor rax, rdi
    rax = t83;

    // 0x1422367a6: imul rax, rsi
    rax = t84;

    // 0x1422367aa: xor rax, rdx
    rax = t85;

    // 0x1422367b7: mov rdi, r12
    rdi = v4738;

    // 0x1422367ba: xor rdi, rsi
    rdi = t86;

    // 0x1422367bd: imul rdi, rsi
    rdi = t87;

    // 0x1422367c1: mov rcx, rdi
    rcx = v5528;

    // 0x1422367c4: shr rcx, 0x3c
    rcx = t88;

    // 0x1422367c8: mov r8, rdi
    r8 = v5528;

    // 0x1422367cb: shr r8, 0x20
    r8 = t89;

    // 0x1422367cf: shr r8, cl
    r8 = t90;

    // 0x1422367dc: xor rcx, rax
    rcx = t91;

    // 0x1422367df: xor r8, rdi
    r8 = t92;

    // 0x1422367e2: imul r8, rsi
    r8 = t93;

    // 0x1422367e6: xor r8, rdx
    r8 = t94;

    // 0x1422367f3: xor rdi, r8
    rdi = t95;

    // 0x1422367f6: xor r9, rdx
    r9 = t96;

    // 0x142236807: add rax, r9
    rax = t97;

    // 0x14223680c: or rdi, rcx
    rdi = t98;

    // 0x14223680f: sete sil
    rsi = t99;

    // 0x14223681d: xor r12, rdi
    r12 = t100;

    // 0x142236820: imul r12, rdi
    r12 = t101;

    // 0x142236824: mov rcx, r12
    rcx = v5646;

    // 0x142236827: shr rcx, 0x3c
    rcx = t102;

    // 0x14223682b: mov r9, r12
    r9 = v5646;

    // 0x14223682e: shr r9, 0x20
    r9 = t103;

    // 0x142236832: shr r9, cl
    r9 = t104;

    // 0x142236835: xor r9, r12
    r9 = t105;

    // 0x142236838: imul r9, rdi
    r9 = t106;

    // 0x14223683c: xor r9, rdx
    r9 = t107;

    // 0x142236851: sete cl
    rcx = t108;

    // 0x142236854: and ecx, esi
    rcx = t109;

    // 0x142236856: mov r11, rcx
    r11 = v5708;

    // 0x142236867: mov r8, r14
    r8 = v5098;

    // 0x14223686a: xor r8, rsi
    r8 = t110;

    // 0x14223686d: imul r8, rsi
    r8 = t111;

    // 0x142236871: mov rcx, r8
    rcx = v5739;

    // 0x142236874: shr rcx, 0x3c
    rcx = t112;

    // 0x142236878: mov rdi, r8
    rdi = v5739;

    // 0x14223687b: shr rdi, 0x20
    rdi = t113;

    // 0x14223687f: shr rdi, cl
    rdi = t114;

    // 0x14223688c: mov r10, r14
    r10 = v5098;

    // 0x14223688f: xor r10, r9
    r10 = t115;

    // 0x142236892: imul r10, r9
    r10 = t116;

    // 0x142236896: mov rcx, r10
    rcx = v5779;

    // 0x142236899: shr rcx, 0x3c
    rcx = t117;

    // 0x14223689d: mov rdx, r10
    rdx = v5779;

    // 0x1422368a0: shr rdx, 0x20
    rdx = t118;

    // 0x1422368a4: shr rdx, cl
    rdx = t119;

    // 0x1422368a7: xor rdi, r8
    rdi = t120;

    // 0x1422368aa: imul rdi, rsi
    rdi = t121;

    // 0x1422368ae: xor rdx, r10
    rdx = t122;

    // 0x1422368b1: imul rdx, r9
    rdx = t123;

    // 0x1422368b5: xor rdi, rdx
    rdi = t124;

    // 0x1422368c2: xor rsi, rdi
    rsi = t125;

    // 0x1422368cf: mov r8, r14
    r8 = v5098;

    // 0x1422368d2: xor r8, rdi
    r8 = t126;

    // 0x1422368d5: imul r8, rdi
    r8 = t127;

    // 0x1422368d9: mov rcx, r8
    rcx = v5857;

    // 0x1422368dc: shr rcx, 0x3c
    rcx = t128;

    // 0x1422368e0: mov r9, r8
    r9 = v5857;

    // 0x1422368e3: shr r9, 0x20
    r9 = t129;

    // 0x1422368e7: shr r9, cl
    r9 = t130;

    // 0x1422368ea: xor r9, r8
    r9 = t131;

    // 0x1422368ed: imul r9, rdi
    r9 = t132;

    // 0x1422368f1: xor r9, rdx
    r9 = t133;

    // 0x1422368fe: xor rdi, r9
    rdi = t134;

    // 0x14223690b: mov r9, r14
    r9 = v5098;

    // 0x142236915: xor r9, r8
    r9 = t135;

    // 0x142236918: imul r9, r8
    r9 = t136;

    // 0x14223691c: mov rcx, r9
    rcx = v5935;

    // 0x14223691f: shr rcx, 0x3c
    rcx = t137;

    // 0x142236923: mov r10, r9
    r10 = v5935;

    // 0x142236926: shr r10, 0x20
    r10 = t138;

    // 0x14223692a: shr r10, cl
    r10 = t139;

    // 0x14223692d: or rdi, rsi
    rdi = t140;

    // 0x142236930: xor r10, r9
    r10 = t141;

    // 0x142236933: imul r10, r8
    r10 = t142;

    // 0x142236937: xor r10, rdx
    r10 = t143;

    // 0x142236944: xor rcx, r10
    rcx = t144;

    // 0x142236947: imul rax, r11
    rax = t145;

    // 0x14223694b: mov r11, qword ptr [rbp - 0x10]
    r11 = v3214;

    // 0x142236952: mov r9, qword ptr [rbp - 0x58]
    r9 = v2946;

    // 0x142236963: sub rsi, rax
    rsi = t146;

    // 0x14223696e: imul rsi, r8
    rsi = v6017;

    // 0x142236975: or rcx, rdi
    rcx = t147;

    // 0x142236978: sete r8b
    r8 = t148;

    // 0x14223697c: mov rbx, r8
    rbx = v6056;

    // 0x142236989: mov r8, r14
    r8 = v5098;

    // 0x14223698c: xor r8, rdi
    r8 = t149;

    // 0x14223698f: imul r8, rdi
    r8 = t150;

    // 0x142236993: mov rcx, r8
    rcx = v6071;

    // 0x142236996: shr rcx, 0x3c
    rcx = t151;

    // 0x14223699a: mov r10, r8
    r10 = v6071;

    // 0x14223699d: shr r10, 0x20
    r10 = t152;

    // 0x1422369a1: shr r10, cl
    r10 = t153;

    // 0x1422369a4: and ebx, r11d
    rbx = t154;

    // 0x1422369ab: xor r10, r8
    r10 = t155;

    // 0x1422369ae: imul r10, rdi
    r10 = t156;

    // 0x1422369b2: xor r10, rdx
    r10 = t157;

    // 0x1422369b5: add rsi, rax
    rsi = t158;

    // 0x1422369b8: sub r10, rsi
    r10 = t159;

    // 0x1422369c5: add r14, r10
    r14 = t160;

    // 0x1422369d2: mov r8, qword ptr [rbp - 0x20]
    r8 = v5160;

    // 0x1422369d6: mov rdi, r8
    rdi = v6165;

    // 0x1422369d9: xor rdi, rax
    rdi = v6163;

    // 0x1422369e0: mov rcx, rdi
    rcx = v6176;

    // 0x1422369e7: mov rdx, rdi
    rdx = v6176;

    // 0x1422369f1: imul r14, rbx
    r14 = t161;

    // 0x1422369f5: add r14, rsi
    r14 = t162;

    // 0x142236a09: mov rdi, r8
    rdi = v6165;

    // 0x142236a0c: xor rdi, rsi
    rdi = v6228;

    // 0x142236a13: mov rcx, rdi
    rcx = v6239;

    // 0x142236a1a: mov rax, rdi
    rax = v6239;

    // 0x142236a38: mov rdi, r8
    rdi = v6165;

    // 0x142236a3b: mov r11, r8
    r11 = v6165;

    // 0x142236a3e: xor rdi, rsi
    rdi = v6286;

    // 0x142236a45: mov rcx, rdi
    rcx = v6299;

    // 0x142236a4c: mov r8, rdi
    r8 = v6299;

    // 0x142236a7a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2934;

    // 0x142236a83: mov r12, r9
    r12 = v6006;

    // 0x142236a90: sub r10, r14
    r10 = t163;

    // 0x142236a9a: imul r10, rdx
    r10 = v6379;

    // 0x142236ab8: mov rdi, r11
    rdi = v6290;

    // 0x142236abb: xor rdi, rsi
    rdi = v6431;

    // 0x142236ac2: mov rcx, rdi
    rcx = v6442;

    // 0x142236ac9: mov r8, rdi
    r8 = v6442;

    // 0x142236aff: mov r8, rsi
    r8 = v6515;

    // 0x142236b10: mov rsi, r11
    rsi = v6290;

    // 0x142236b13: xor rsi, rdx
    rsi = v6535;

    // 0x142236b1a: mov rcx, rsi
    rcx = v6546;

    // 0x142236b21: mov rdi, rsi
    rdi = v6546;

    // 0x142236b39: mov rax, rdi
    rax = v6586;

    // 0x142236b3c: sub rax, r14
    rax = t164;

    // 0x142236b3f: sub rax, r10
    rax = t165;

    // 0x142236b4c: add r13, rax
    r13 = t166;

    // 0x142236b59: mov r9, qword ptr [rbp - 0x50]
    r9 = v3388;

    // 0x142236b5d: mov rdi, r9
    rdi = v6634;

    // 0x142236b60: xor rdi, rsi
    rdi = v6632;

    // 0x142236b67: mov rcx, rdi
    rcx = v6645;

    // 0x142236b6e: mov rdx, rdi
    rdx = v6645;

    // 0x142236b82: mov rbx, r9
    rbx = v6634;

    // 0x142236b85: xor rbx, r11
    rbx = v6674;

    // 0x142236b8c: mov rcx, rbx
    rcx = v6685;

    // 0x142236b93: mov rax, rbx
    rax = v6685;

    // 0x142236bc5: mov rdi, r9
    rdi = v6634;

    // 0x142236bc8: xor rdi, rdx
    rdi = v6752;

    // 0x142236bcf: mov rcx, rdi
    rcx = v6763;

    // 0x142236bd6: mov r11, rdi
    r11 = v6763;

    // 0x142236bfe: mov r11, r15
    r11 = v5328;

    // 0x142236c04: lea rbx, [r10 + r13]
    rbx = v6400;

    // 0x142236c08: add rbx, r14
    rbx = t167;

    // 0x142236c15: sub rdx, rbx
    rdx = t168;

    // 0x142236c20: imul rdx, rdi
    rdx = v6846;

    // 0x142236c38: mov r15, r9
    r15 = v6634;

    // 0x142236c3b: xor r15, rsi
    r15 = v6887;

    // 0x142236c42: mov rcx, r15
    rcx = v6898;

    // 0x142236c49: mov r11, r15
    r11 = v6898;

    // 0x142236c70: mov r15, rsi
    r15 = v6962;

    // 0x142236c7d: mov rsi, r9
    rsi = v6634;

    // 0x142236c80: xor rsi, r11
    rsi = v6966;

    // 0x142236c87: mov rcx, rsi
    rcx = v6977;

    // 0x142236c8e: mov rdi, rsi
    rdi = v6977;

    // 0x142236c9c: mov r9, r15
    r9 = v6964;

    // 0x142236cac: mov rax, rdi
    rax = v7028;

    // 0x142236caf: sub rax, r14
    rax = t169;

    // 0x142236cb2: sub rax, r10
    rax = t170;

    // 0x142236cb5: sub rax, r13
    rax = v7045;

    // 0x142236cb8: sub rax, rdx
    rax = t171;

    // 0x142236cc5: add rcx, rax
    rcx = t172;

    // 0x142236cc8: add rbx, qword ptr [rbp - 0x48]
    rbx = t173;

    // 0x142236ccc: add rbx, rdx
    rbx = t174;

    // 0x142236cd9: add r12, rbx
    r12 = t175;

    // 0x142236ce7: add r12, rcx
    r12 = v7097;

    // 0x142236cff: mov r14, qword ptr [rbp - 0x58]
    r14 = v2946;

    // 0x142236d15: or rcx, rax
    rcx = v7167;

    // 0x142236d18: mov rax, qword ptr [rbp - 0x108]
    rax = v3666;

    // 0x142236d23: or rax, rcx
    rax = v7169;

    // 0x142236d26: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5059;

    // 0x142236d2d: sub r8, rax
    r8 = t176;

    // 0x142236d30: imul r8, qword ptr [rbp - 0x38]
    r8 = t177;

    // 0x142236d35: add r8, rax
    r8 = t178;

    // 0x142236d45: sub rax, r8
    rax = t179;

    // 0x142236d52: add rdx, rax
    rdx = t180;

    // 0x142236d55: mov r15, qword ptr [rbp - 0x10]
    r15 = v6101;

    // 0x142236d59: or r15, qword ptr [rbp - 0x40]
    r15 = t181;

    // 0x142236d60: mov rax, r14
    rax = v7148;

    // 0x142236d69: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5160;

    // 0x142236d70: imul rdx, r15
    rdx = t182;

    // 0x142236d74: sub rsi, r8
    rsi = t183;

    // 0x142236d77: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5098;

    // 0x142236d7e: mov r10, r14
    r10 = v7290;

    // 0x142236d81: sub r10, r8
    r10 = t184;

    // 0x142236d84: lea r11, [r8 + rdx]
    r11 = t185;

    // 0x142236d88: sub rsi, rdx
    rsi = t186;

    // 0x142236d8b: sub r10, rdx
    r10 = t187;

    // 0x142236d8e: mov r13, qword ptr [rbp - 0x28]
    r13 = v6515;

    // 0x142236d92: or r13, qword ptr [rbp - 0x30]
    r13 = v6387;

    // 0x142236d96: imul rsi, r13
    rsi = v7304;

    // 0x142236d9a: add r11, rsi
    r11 = t188;

    // 0x142236d9d: sub r10, rsi
    r10 = t189;

    // 0x142236da0: or r9, qword ptr [rbp - 0x18]
    r9 = v6854;

    // 0x142236da4: imul r10, r9
    r10 = v7341;

    // 0x142236da8: add r10, r11
    r10 = t190;

    // 0x142236daf: mov rax, qword ptr [rbp - 0xe0]
    rax = v5072;

    // 0x142236db6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5113;

    // 0x142236dbd: sub rax, rcx
    rax = t191;

    // 0x142236dc0: mov sil, byte ptr [rbp - 1]
    rsi = t192;

    // 0x142236dc7: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6404;

    // 0x142236dd5: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x142236de3: setne bl
    rbx = t193;

    // 0x142236de6: or bl, sil
    rbx = t193;

    // 0x142236de9: and bl, dl
    rbx = t194;

    // 0x142236def: or r12, r9
    r12 = v7349;

    // 0x142236df2: imul rax, r12
    rax = v7376;

    // 0x142236df6: add rax, rcx
    rax = t195;

    // 0x142236dfd: mov rax, r14
    rax = v7290;

    // 0x142236e00: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5143;

    // 0x142236e07: sub rcx, r14
    rcx = t196;

    // 0x142236e0a: imul rcx, r13
    rcx = v7487;

    // 0x142236e0e: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5175;

    // 0x142236e15: mov rdx, r14
    rdx = v7499;

    // 0x142236e18: sub rdx, rax
    rdx = t197;

    // 0x142236e1b: sub rdx, rcx
    rdx = t198;

    // 0x142236e1e: imul rdx, r9
    rdx = v7511;

    // 0x142236e22: add rdx, rcx
    rdx = t199;

    // 0x142236e25: add rdx, rax
    rdx = t200;

    // 0x142236e2f: mov r11, qword ptr [rbp - 0x20]
    r11 = v5160;

    // 0x142236e33: mov rdx, r11
    rdx = v7550;

    // 0x142236e36: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5085;

    // 0x142236e3d: or rdx, rcx
    rdx = v7554;

    // 0x142236e40: lea rsi, [r11 + rcx]
    rsi = v7554;

    // 0x142236e44: mov r10, rsi
    r10 = v7563;

    // 0x142236e4a: mov rdx, r11
    rdx = v7550;

    // 0x142236e4d: mov rax, r11
    rax = v7550;

    // 0x142236e5d: and r10, r11
    r10 = t201;

    // 0x142236e60: shr rcx, 0x28
    rcx = t202;

    // 0x142236e6a: or ebx, ecx
    rbx = t203;

    // 0x142236e6f: adc eax, ecx
    rax = t204;

    // 0x142236e77: sbb eax, ebx
    rax = t205;

    // 0x142236e79: shl rax, 0x28
    rax = t206;

    // 0x142236e7d: or rax, rsi
    rax = v7660;

    // 0x142236e80: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5100;

    // 0x142236e84: sub rdx, rax
    rdx = t207;

    // 0x142236e87: imul rdx, r12
    rdx = v7676;

    // 0x142236e8b: add rdx, rax
    rdx = t208;

    // 0x142236e95: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3388;

    // 0x142236e99: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3770;

    // 0x142236ea3: mov r11, qword ptr [rbp - 0x38]
    r11 = v5708;

    // 0x142236ea7: imul rdx, r11
    rdx = t209;

    // 0x142236eab: add rsi, rdx
    rsi = t210;

    // 0x142236eae: mov r10, qword ptr [rbp - 0x88]
    r10 = v4506;

    // 0x142236eb5: sub r10, rsi
    r10 = t211;

    // 0x142236eb8: imul r10, r15
    r10 = t212;

    // 0x142236ebc: mov rax, qword ptr [rbp - 0x118]
    rax = v2818;

    // 0x142236ec3: sub rax, rsi
    rax = t213;

    // 0x142236ec6: sub rax, r10
    rax = t214;

    // 0x142236ec9: imul rax, r13
    rax = v7757;

    // 0x142236ecd: add rsi, r10
    rsi = t215;

    // 0x142236ed0: add r10, rdx
    r10 = t216;

    // 0x142236ed3: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5291;

    // 0x142236eda: sub rdx, r10
    rdx = t217;

    // 0x142236edd: add rsi, rax
    rsi = t218;

    // 0x142236ee0: sub rdx, rax
    rdx = t219;

    // 0x142236ee3: imul rdx, r9
    rdx = v7803;

    // 0x142236ee7: add rdx, rsi
    rdx = t220;

    // 0x142236ef1: mov rax, qword ptr [rbp - 0x58]
    rax = v2946;

    // 0x142236ef9: mov rdx, rax
    rdx = v7843;

    // 0x142236efc: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3956;

    // 0x142236f03: mov rax, rsi
    rax = v7853;

    // 0x142236f06: and rax, 0xffffffffffffff00
    rax = t221;

    // 0x142236f0f: sub rax, rsi
    rax = t222;

    // 0x142236f12: add rax, rdx
    rax = t223;

    // 0x142236f15: imul rax, r9
    rax = v7874;

    // 0x142236f19: add rax, rsi
    rax = t224;

    // 0x142236f23: mov rax, qword ptr [rbp - 0x80]
    rax = v5126;

    // 0x142236f27: sub rax, r14
    rax = v7905;

    // 0x142236f2a: imul rax, r12
    rax = v7907;

    // 0x142236f2e: add rax, r14
    rax = v7915;

    // 0x142236f38: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5593;

    // 0x142236f3c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6586;

    // 0x142236f40: sub rcx, rdx
    rcx = t225;

    // 0x142236f4d: add rax, rcx
    rax = t226;

    // 0x142236f50: mov r10, qword ptr [rbp - 0x28]
    r10 = v6515;

    // 0x142236f58: sub rdi, rdx
    rdi = t227;

    // 0x142236f5b: sub rdi, rax
    rdi = v7966;

    // 0x142236f68: add rcx, rdi
    rcx = t228;

    // 0x142236f6b: add rdx, qword ptr [rbp - 0x48]
    rdx = t229;

    // 0x142236f6f: add rdx, rax
    rdx = v7992;

    // 0x142236f7c: add rax, rdx
    rax = t230;

    // 0x142236f7f: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7010;

    // 0x142236f8a: add rax, rcx
    rax = v8010;

    // 0x142236f9e: imul rax, r11
    rax = t231;

    // 0x142236fac: imul rdx, r11
    rdx = t232;

    // 0x142236fba: add rcx, rdx
    rcx = t233;

    // 0x142236fbd: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8057;

    // 0x142236fc2: sub rdx, rcx
    rdx = t234;

    // 0x142236fcf: add rsi, rdx
    rsi = t235;

    // 0x142236fd2: imul rsi, qword ptr [rbp - 0x10]
    rsi = t236;

    // 0x142236fd7: sub rdx, rsi
    rdx = t237;

    // 0x142236fe4: add rdi, rdx
    rdi = t238;

    // 0x142236fe7: imul rdi, qword ptr [rbp - 0x30]
    rdi = v8101;

    // 0x142236fec: sub rdx, rdi
    rdx = t239;

    // 0x142236ff9: add r9, rdx
    r9 = t240;

    // 0x142237000: sub rdx, r9
    rdx = v8113;

    // 0x14223700d: add r10, rdx
    r10 = t241;

    // 0x142237010: imul r10, qword ptr [rbp - 0x18]
    r10 = v8145;

    // 0x142237015: sub rdx, r10
    rdx = t242;

    // 0x142237022: add r11, rdx
    r11 = t243;

    // 0x142237029: add rax, qword ptr [rbp - 0xa8]
    rax = t244;

    // 0x142237030: add rax, rcx
    rax = t245;

    // 0x142237033: add rax, rsi
    rax = t246;

    // 0x142237036: add rax, rdi
    rax = t247;

    // 0x142237039: add rax, r9
    rax = v8203;

    // 0x14223703c: add rax, r10
    rax = t248;

    // 0x14223703f: add rax, r11
    rax = v8219;

    // 0x14223704c: add rcx, rax
    rcx = t249;

    // 0x14223704f: add rcx, qword ptr [rbp - 0x68]
    rcx = t250;

    // 0x142237053: mov r12, r8
    r12 = v7411;

    // 0x14223705d: pop rbp
    rbp = v2057;

    // 0x1403b28dc: mov rsp, r12
    rsp = v8253;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7360;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7464;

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
    rsi = v7531;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7688;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7815;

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
    rdi = v7886;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7919;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b28ec: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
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
    *(uint8_t*)0x7fff001fee77 = t258;
    *(uint8_t*)0x7fff001fee76 = t259;
    *(uint8_t*)0x7fff001fee75 = t260;
    *(uint8_t*)0x7fff001fee74 = t261;
    *(uint8_t*)0x7fff001fee73 = t262;
    *(uint8_t*)0x7fff001fee72 = t263;
    *(uint8_t*)0x7fff001fee71 = t264;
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
    *(uint8_t*)0x7fff001fee97 = t265;
    *(uint8_t*)0x7fff001fee96 = t266;
    *(uint8_t*)0x7fff001fee95 = t267;
    *(uint8_t*)0x7fff001fee94 = t268;
    *(uint8_t*)0x7fff001fee93 = t269;
    *(uint8_t*)0x7fff001fee92 = t270;
    *(uint8_t*)0x7fff001fee91 = t271;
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
    *(uint8_t*)0x7fff001feecf = t272;
    *(uint8_t*)0x7fff001feece = t273;
    *(uint8_t*)0x7fff001feecd = t274;
    *(uint8_t*)0x7fff001feecc = t275;
    *(uint8_t*)0x7fff001feecb = t276;
    *(uint8_t*)0x7fff001feeca = t277;
    *(uint8_t*)0x7fff001feec9 = t278;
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
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001fef2f = t286;
    *(uint8_t*)0x7fff001fef2e = t287;
    *(uint8_t*)0x7fff001fef2d = t288;
    *(uint8_t*)0x7fff001fef2c = t289;
    *(uint8_t*)0x7fff001fef2b = t290;
    *(uint8_t*)0x7fff001fef2a = t291;
    *(uint8_t*)0x7fff001fef29 = t292;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t293;
    *(uint8_t*)0x7fff001fef3e = t294;
    *(uint8_t*)0x7fff001fef3d = t295;
    *(uint8_t*)0x7fff001fef3c = t296;
    *(uint8_t*)0x7fff001fef3b = t297;
    *(uint8_t*)0x7fff001fef3a = t298;
    *(uint8_t*)0x7fff001fef39 = t299;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t300;
    *(uint8_t*)0x7fff001fef46 = t301;
    *(uint8_t*)0x7fff001fef45 = t302;
    *(uint8_t*)0x7fff001fef44 = t303;
    *(uint8_t*)0x7fff001fef43 = t304;
    *(uint8_t*)0x7fff001fef42 = t305;
    *(uint8_t*)0x7fff001fef41 = t306;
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
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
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
    *(uint8_t*)0x7fff001fef97 = t314;
    *(uint8_t*)0x7fff001fef96 = t315;
    *(uint8_t*)0x7fff001fef95 = t316;
    *(uint8_t*)0x7fff001fef94 = t317;
    *(uint8_t*)0x7fff001fef93 = t318;
    *(uint8_t*)0x7fff001fef92 = t319;
    *(uint8_t*)0x7fff001fef91 = t320;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t321;
    *(uint8_t*)0x7fff001fef9e = t322;
    *(uint8_t*)0x7fff001fef9d = t323;
    *(uint8_t*)0x7fff001fef9c = t324;
    *(uint8_t*)0x7fff001fef9b = t325;
    *(uint8_t*)0x7fff001fef9a = t326;
    *(uint8_t*)0x7fff001fef99 = t327;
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
    *(uint8_t*)0x7fff001fefb7 = t328;
    *(uint8_t*)0x7fff001fefb6 = t329;
    *(uint8_t*)0x7fff001fefb5 = t330;
    *(uint8_t*)0x7fff001fefb4 = t331;
    *(uint8_t*)0x7fff001fefb3 = t332;
    *(uint8_t*)0x7fff001fefb2 = t333;
    *(uint8_t*)0x7fff001fefb1 = t334;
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

    // 0x14049a7ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14175075f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14175076d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141750782: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xed;
    *(uint8_t*)0x7fff001fefe6 = 0x2e;
    *(uint8_t*)0x7fff001fefe5 = 0xb0;
    *(uint8_t*)0x7fff001fefe4 = 0x24;
    *(uint8_t*)0x7fff001fefe3 = 0x2;
    *(uint8_t*)0x7fff001fefe2 = 0x81;
    *(uint8_t*)0x7fff001fefe1 = 0x4d;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142235fd0: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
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
    *(uint8_t*)0x7fff001fed1f = 0x43;
    *(uint8_t*)0x7fff001fed1e = 0x3a;
    *(uint8_t*)0x7fff001fed1d = 0x74;
    *(uint8_t*)0x7fff001fed1c = 0x6b;
    *(uint8_t*)0x7fff001fed1b = 0x43;
    *(uint8_t*)0x7fff001fed1a = 0x2;
    *(uint8_t*)0x7fff001fed19 = 0xe1;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x14223601b: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x6b4302e10a;

    // 0x14223602c: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x14223603c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x585aad7ca4f3708;

    // 0x14223604e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x307ac8bc3854158a;

    // 0x142236062: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x307ac8bc38541589;

    // 0x14223606b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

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
    *(bytes<0>*)<sym> = 0x577798eaf9774c84;

    // 0x142236142: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3214;

    // 0x142236153: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xed;
    *(uint8_t*)0x7fff001fedde = 0x2e;
    *(uint8_t*)0x7fff001feddd = 0xb0;
    *(uint8_t*)0x7fff001feddc = 0x24;
    *(uint8_t*)0x7fff001feddb = 0x2;
    *(uint8_t*)0x7fff001fedda = 0x81;
    *(uint8_t*)0x7fff001fedd9 = 0x4d;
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
    *(uint8_t*)0x7fff001feda7 = t335;
    *(uint8_t*)0x7fff001feda6 = t336;
    *(uint8_t*)0x7fff001feda5 = t337;
    *(uint8_t*)0x7fff001feda4 = t338;
    *(uint8_t*)0x7fff001feda3 = t339;
    *(uint8_t*)0x7fff001feda2 = t340;
    *(uint8_t*)0x7fff001feda1 = t341;
    *(uint64_t*)0x7fff001feda0 = v3956;

    // 0x14223636d: lea r14d, [rsi + rbx]
    *(bytes<0>*)<sym> = t342;

    // 0x142236380: mov esi, ebx
    *(bytes<0>*)<sym> = t342;

    // 0x142236382: and esi, edi
    *(bytes<0>*)<sym> = t343;

    // 0x142236384: and eax, edi
    *(bytes<0>*)<sym> = t344;

    // 0x142236386: and r14d, edi
    *(bytes<0>*)<sym> = t344;

    // 0x142236390: mov ebx, edi
    *(bytes<0>*)<sym> = t345;

    // 0x142236398: and ebx, r11d
    *(bytes<0>*)<sym> = t346;

    // 0x14223639b: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = t347;
    *(uint8_t*)0x7fff001fedaa = t348;
    *(uint8_t*)0x7fff001feda9 = t349;
    *(uint32_t*)0x7fff001feda8 = v4040;

    // 0x1422363a3: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422363a8: add edi, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x1422363ac: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422363dd: cmp qword ptr [rbp - 0x80], r10
    *(bytes<0>*)<sym> = v3879;

    // 0x1422363f0: cmp rcx, r10
    *(bytes<0>*)<sym> = v3949;

    // 0x142236440: and r10d, edx
    *(bytes<0>*)<sym> = t350;

    // 0x142236446: and edi, edx
    *(bytes<0>*)<sym> = t350;

    // 0x142236452: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14223645f: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142236470: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142236477: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14223649d: movzx eax, al
    *(bytes<0>*)<sym> = t351;
    *(bytes<0>*)<sym> = t352;

    // 0x1422364a7: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t353;
    *(uint8_t*)0x7fff001fedae = t354;
    *(uint8_t*)0x7fff001fedad = t355;
    *(uint8_t*)0x7fff001fedac = t356;
    *(uint8_t*)0x7fff001fedab = t357;
    *(uint8_t*)0x7fff001fedaa = t358;
    *(uint8_t*)0x7fff001feda9 = t359;
    *(uint64_t*)0x7fff001feda8 = v4506;

    // 0x142236531: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t360;
    *(uint8_t*)0x7fff001fedd6 = t361;
    *(uint8_t*)0x7fff001fedd5 = t362;
    *(uint8_t*)0x7fff001fedd4 = t363;
    *(uint8_t*)0x7fff001fedd3 = t364;
    *(uint8_t*)0x7fff001fedd2 = t365;
    *(uint8_t*)0x7fff001fedd1 = t366;
    *(uint64_t*)0x7fff001fedd0 = v4638;

    // 0x142236549: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t367;
    *(uint8_t*)0x7fff001fedc6 = t368;
    *(uint8_t*)0x7fff001fedc5 = t369;
    *(uint8_t*)0x7fff001fedc4 = t370;
    *(uint8_t*)0x7fff001fedc3 = t371;
    *(uint8_t*)0x7fff001fedc2 = t372;
    *(uint8_t*)0x7fff001fedc1 = t373;
    *(uint64_t*)0x7fff001fedc0 = v4671;

    // 0x142236570: lea edx, [rax + r12]
    *(bytes<0>*)<sym> = t374;

    // 0x142236594: and r11d, r8d
    *(bytes<0>*)<sym> = t375;

    // 0x142236597: and edx, r8d
    *(bytes<0>*)<sym> = t375;

    // 0x1422365ae: add ecx, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x1422365b3: cmp ebx, r11d
    *(bytes<0>*)<sym> = t377;

    // 0x1422365bc: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422365c2: add ecx, edi
    *(bytes<0>*)<sym> = t378;

    // 0x1422365c7: and r14d, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x1422365ce: and r8d, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x1422365f4: cmp r10d, r14d
    *(bytes<0>*)<sym> = t381;

    // 0x1422365fb: add r9d, edi
    *(bytes<0>*)<sym> = t382;

    // 0x1422365fe: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t383;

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
    *(uint8_t*)0x7fff001fed67 = t384;
    *(uint8_t*)0x7fff001fed66 = t385;
    *(uint8_t*)0x7fff001fed65 = t386;
    *(uint8_t*)0x7fff001fed64 = t387;
    *(uint8_t*)0x7fff001fed63 = t388;
    *(uint8_t*)0x7fff001fed62 = t389;
    *(uint8_t*)0x7fff001fed61 = t390;
    *(uint64_t*)0x7fff001fed60 = v5059;

    // 0x14223663e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t391;
    *(uint8_t*)0x7fff001fed56 = t392;
    *(uint8_t*)0x7fff001fed55 = t393;
    *(uint8_t*)0x7fff001fed54 = t394;
    *(uint8_t*)0x7fff001fed53 = t395;
    *(uint8_t*)0x7fff001fed52 = t396;
    *(uint8_t*)0x7fff001fed51 = t397;
    *(uint64_t*)0x7fff001fed50 = v5072;

    // 0x142236649: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t398;
    *(uint8_t*)0x7fff001fed3e = t399;
    *(uint8_t*)0x7fff001fed3d = t400;
    *(uint8_t*)0x7fff001fed3c = t401;
    *(uint8_t*)0x7fff001fed3b = t402;
    *(uint8_t*)0x7fff001fed3a = t403;
    *(uint8_t*)0x7fff001fed39 = t404;
    *(uint64_t*)0x7fff001fed38 = v5085;

    // 0x14223665e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t405;
    *(uint8_t*)0x7fff001fedbe = t406;
    *(uint8_t*)0x7fff001fedbd = t407;
    *(uint8_t*)0x7fff001fedbc = t408;
    *(uint8_t*)0x7fff001fedbb = t409;
    *(uint8_t*)0x7fff001fedba = t410;
    *(uint8_t*)0x7fff001fedb9 = t411;
    *(uint64_t*)0x7fff001fedb8 = v5100;

    // 0x142236669: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t412;
    *(uint8_t*)0x7fff001fed5e = t413;
    *(uint8_t*)0x7fff001fed5d = t414;
    *(uint8_t*)0x7fff001fed5c = t415;
    *(uint8_t*)0x7fff001fed5b = t416;
    *(uint8_t*)0x7fff001fed5a = t417;
    *(uint8_t*)0x7fff001fed59 = t418;
    *(uint64_t*)0x7fff001fed58 = v5113;

    // 0x142236677: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t419;
    *(uint8_t*)0x7fff001fedb6 = t420;
    *(uint8_t*)0x7fff001fedb5 = t421;
    *(uint8_t*)0x7fff001fedb4 = t422;
    *(uint8_t*)0x7fff001fedb3 = t423;
    *(uint8_t*)0x7fff001fedb2 = t424;
    *(uint8_t*)0x7fff001fedb1 = t425;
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
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x1422366f7: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t428;
    *(uint8_t*)0x7fff001fed36 = t429;
    *(uint8_t*)0x7fff001fed35 = t430;
    *(uint8_t*)0x7fff001fed34 = t431;
    *(uint8_t*)0x7fff001fed33 = t432;
    *(uint8_t*)0x7fff001fed32 = t433;
    *(uint8_t*)0x7fff001fed31 = t434;
    *(uint64_t*)0x7fff001fed30 = v5291;

    // 0x142236722: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = t435;
    *(uint8_t*)0x7fff001ff00e = t436;
    *(uint8_t*)0x7fff001ff00d = t437;
    *(uint8_t*)0x7fff001ff00c = t438;
    *(uint8_t*)0x7fff001ff00b = t439;
    *(uint8_t*)0x7fff001ff00a = t440;
    *(uint8_t*)0x7fff001ff009 = t441;
    *(uint64_t*)0x7fff001ff008 = v5334;

    // 0x1422367f9: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t442;
    *(uint8_t*)0x7fff001fedc6 = t443;
    *(uint8_t*)0x7fff001fedc5 = t444;
    *(uint8_t*)0x7fff001fedc4 = t445;
    *(uint8_t*)0x7fff001fedc3 = t446;
    *(uint8_t*)0x7fff001fedc2 = t447;
    *(uint8_t*)0x7fff001fedc1 = t448;
    *(uint64_t*)0x7fff001fedc0 = v5593;

    // 0x142236849: cmp r9, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x142236854: and ecx, esi
    *(bytes<0>*)<sym> = t450;

    // 0x142236859: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t451;
    *(uint8_t*)0x7fff001fedfe = t452;
    *(uint8_t*)0x7fff001fedfd = t453;
    *(uint8_t*)0x7fff001fedfc = t454;
    *(uint8_t*)0x7fff001fedfb = t455;
    *(uint8_t*)0x7fff001fedfa = t456;
    *(uint8_t*)0x7fff001fedf9 = t457;
    *(uint64_t*)0x7fff001fedf8 = v5708;

    // 0x14223690e: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t458;
    *(uint8_t*)0x7fff001fed6e = t459;
    *(uint8_t*)0x7fff001fed6d = t460;
    *(uint8_t*)0x7fff001fed6c = t461;
    *(uint8_t*)0x7fff001fed6b = t462;
    *(uint8_t*)0x7fff001fed6a = t463;
    *(uint8_t*)0x7fff001fed69 = t464;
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

    // 0x1422369a4: and ebx, r11d
    *(bytes<0>*)<sym> = t465;

    // 0x1422369a7: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v6101;

    // 0x142236a96: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6387;

    // 0x142236aa1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xf5;
    *(uint8_t*)0x7fff001fed7e = 0xdd;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0xe2;
    *(uint8_t*)0x7fff001fed7b = 0xfb;
    *(uint8_t*)0x7fff001fed7a = 0xdb;
    *(uint8_t*)0x7fff001fed79 = 0xdf;
    *(uint64_t*)0x7fff001fed78 = v6404;

    // 0x142236aea: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6491;

    // 0x142236b02: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6515;

    // 0x142236b35: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x25;
    *(uint8_t*)0x7fff001fedd6 = 0xdc;
    *(uint8_t*)0x7fff001fedd5 = 0x30;
    *(uint8_t*)0x7fff001fedd4 = 0x1b;
    *(uint8_t*)0x7fff001fedd3 = 0x62;
    *(uint8_t*)0x7fff001fedd2 = 0x7;
    *(uint8_t*)0x7fff001fedd1 = 0x2c;
    *(uint64_t*)0x7fff001fedd0 = v6586;

    // 0x142236c1c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6854;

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
    *(uint64_t*)0x7fff001fed80 = v7010;

    // 0x142236cea: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t473;
    *(uint8_t*)0x7fff001fedce = t474;
    *(uint8_t*)0x7fff001fedcd = t475;
    *(uint8_t*)0x7fff001fedcc = t476;
    *(uint8_t*)0x7fff001fedcb = t477;
    *(uint8_t*)0x7fff001fedca = t478;
    *(uint8_t*)0x7fff001fedc9 = t479;
    *(uint64_t*)0x7fff001fedc8 = v7120;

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
    *(uint8_t*)0x7fff001fee47 = t473;
    *(uint8_t*)0x7fff001fee46 = t474;
    *(uint8_t*)0x7fff001fee45 = t475;
    *(uint8_t*)0x7fff001fee44 = t476;
    *(uint8_t*)0x7fff001fee43 = t477;
    *(uint8_t*)0x7fff001fee42 = t478;
    *(uint8_t*)0x7fff001fee41 = t479;
    *(uint64_t*)0x7fff001fee40 = v7120;

    // 0x142236ddf: mov qword ptr [r8 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v7360;

    // 0x142236df9: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t487;
    *(uint8_t*)0x7fff001fee76 = t488;
    *(uint8_t*)0x7fff001fee75 = t489;
    *(uint8_t*)0x7fff001fee74 = t490;
    *(uint8_t*)0x7fff001fee73 = t491;
    *(uint8_t*)0x7fff001fee72 = t492;
    *(uint8_t*)0x7fff001fee71 = t493;
    *(uint64_t*)0x7fff001fee70 = v7464;

    // 0x142236e28: mov qword ptr [r8 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t494;
    *(uint8_t*)0x7fff001feece = t495;
    *(uint8_t*)0x7fff001feecd = t496;
    *(uint8_t*)0x7fff001feecc = t497;
    *(uint8_t*)0x7fff001feecb = t498;
    *(uint8_t*)0x7fff001feeca = t499;
    *(uint8_t*)0x7fff001feec9 = t500;
    *(uint64_t*)0x7fff001feec8 = v7531;

    // 0x142236e6a: or ebx, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x142236e6c: cmp r10, rdx
    *(bytes<0>*)<sym> = v7588;

    // 0x142236e6f: adc eax, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x142236e74: cmp r10, rsi
    *(bytes<0>*)<sym> = v7588;

    // 0x142236e77: sbb eax, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x142236e8e: mov qword ptr [r8 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t504;
    *(uint8_t*)0x7fff001fef2e = t505;
    *(uint8_t*)0x7fff001fef2d = t506;
    *(uint8_t*)0x7fff001fef2c = t507;
    *(uint8_t*)0x7fff001fef2b = t508;
    *(uint8_t*)0x7fff001fef2a = t509;
    *(uint8_t*)0x7fff001fef29 = t510;
    *(uint64_t*)0x7fff001fef28 = v7688;

    // 0x142236eea: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t511;
    *(uint8_t*)0x7fff001fef36 = t512;
    *(uint8_t*)0x7fff001fef35 = t513;
    *(uint8_t*)0x7fff001fef34 = t514;
    *(uint8_t*)0x7fff001fef33 = t515;
    *(uint8_t*)0x7fff001fef32 = t516;
    *(uint8_t*)0x7fff001fef31 = t517;
    *(uint64_t*)0x7fff001fef30 = v7815;

    // 0x142236f1c: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t518;
    *(uint8_t*)0x7fff001fef9e = t519;
    *(uint8_t*)0x7fff001fef9d = t520;
    *(uint8_t*)0x7fff001fef9c = t521;
    *(uint8_t*)0x7fff001fef9b = t522;
    *(uint8_t*)0x7fff001fef9a = t523;
    *(uint8_t*)0x7fff001fef99 = t524;
    *(uint64_t*)0x7fff001fef98 = v7886;

    // 0x142236f31: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t525;
    *(uint8_t*)0x7fff001fefb6 = t526;
    *(uint8_t*)0x7fff001fefb5 = t527;
    *(uint8_t*)0x7fff001fefb4 = t528;
    *(uint8_t*)0x7fff001fefb3 = t529;
    *(uint8_t*)0x7fff001fefb2 = t530;
    *(uint8_t*)0x7fff001fefb1 = t531;
    *(uint64_t*)0x7fff001fefb0 = v7919;

    // 0x142236f8d: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t532;
    *(uint8_t*)0x7fff001fefde = t533;
    *(uint8_t*)0x7fff001fefdd = t534;
    *(uint8_t*)0x7fff001fefdc = t535;
    *(uint8_t*)0x7fff001fefdb = t536;
    *(uint8_t*)0x7fff001fefda = t537;
    *(uint8_t*)0x7fff001fefd9 = t538;
    *(uint64_t*)0x7fff001fefd8 = v8024;

    // 0x1403b28df: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1403b28e4;

    // 0x1403b28ec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1403b28f0;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;
```
