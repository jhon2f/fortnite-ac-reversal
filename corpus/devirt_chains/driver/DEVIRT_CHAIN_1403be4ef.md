# Devirtualized pseudocode — chain driver_1403be4ef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403be4ef` |
| seed | `0xe641f6eb9ca8894b` |
| insns_emulated | `3540` |
| expected_insns | `1069` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1010 |
| raw mem_writes | 5963 |
| stmts after lifting | 2239 |
| constant-only writes before fold | 1191 |
| constant-only writes after fold  | 1191 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 637 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.93 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12d4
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
   t34 = zext<?>(v4755)
   t35 = (v4768 >> 0x1e)
   t36 = zext<?>(v4804)
   t37 = zext<?>(v4812)
   t38 = (v4820 >> 0x1f)
   t39 = zext<?>(v4847)
   t40 = concat(0x0, (((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4890)
   t42 = zext<?>(v4901)
   t43 = zext<?>(v4925)
   t44 = (v4917 << 0x1f)
   t45 = (v4813 | v4933)
   t46 = (v4947 >> 0x3d)
   t47 = (v4972 >> 0x3e)
   t48 = concat(0x0, (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4998)
   t50 = concat(extract<63:8>(v4999), ((v5012 == 1) ? 0x1 : 0x0))
   t51 = concat(0x0, ((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)))
   t52 = concat(0x0, (((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)) | (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0)))
   t53 = concat(0x0, extract<7:0>(v4974))
   t54 = concat(0x0, (extract<7:0>(v4974) + (((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)) | (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0))))
   t55 = (v5263 & v4940)
   t56 = zext<?>(v5273)
   t57 = (v5274 << 0x3e)
   t58 = (v5265 - v3770)
   t59 = (v5283 + v5276)
   t60 = (v5310 - v4534)
   t61 = (v5359 ^ v5357)
   t62 = (v5361 * v5357)
   t63 = (v5372 >> 0x3c)
   t64 = (v5381 >> 0x20)
   t65 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t66 = (v5399 ^ v5397)
   t67 = (v5401 * v5397)
   t68 = (v5412 >> 0x3c)
   t69 = (v5421 >> 0x20)
   t70 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
   t71 = (v5390 ^ v5368)
   t72 = (v5437 * v5357)
   t73 = (v5430 ^ v5408)
   t74 = (v5448 * v5397)
   t75 = (v5461 ^ v5459)
   t76 = (v5463 * v5459)
   t77 = (v5474 >> 0x3c)
   t78 = (v5483 >> 0x20)
   t79 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t80 = (v5492 ^ v5470)
   t81 = (v5499 * v5459)
   t82 = (v5506 ^ v5444)
   t83 = (v5519 ^ v5517)
   t84 = (v5521 * v5517)
   t85 = (v5532 >> 0x3c)
   t86 = (v5541 >> 0x20)
   t87 = (v5543 >> (zext<64>(extract<7:0>(v5534)) & 0x3f))
   t88 = (v5557 ^ v5510)
   t89 = (v5550 ^ v5528)
   t90 = (v5566 * v5517)
   t91 = (v5573 ^ v5444)
   t92 = (v5584 ^ v5577)
   t93 = (v5455 ^ v5444)
   t94 = (v5611 + v5593)
   t95 = (v5586 | v5559)
   t96 = concat(0x0, ((v5633 == 1) ? 0x1 : 0x0))
   t97 = (v4738 ^ v5637)
   t98 = (v5639 * v5637)
   t99 = (v5650 >> 0x3c)
  t100 = (v5659 >> 0x20)
  t101 = (v5661 >> (zext<64>(extract<7:0>(v5652)) & 0x3f))
  t102 = (v5668 ^ v5646)
  t103 = (v5675 * v5637)
  t104 = (v5682 ^ v5444)
  t105 = concat(0x0, ((v5701 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v5707)
  t107 = (v5730 ^ v5728)
  t108 = (v5732 * v5728)
  t109 = (v5743 >> 0x3c)
  t110 = (v5752 >> 0x20)
  t111 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
  t112 = (v5770 ^ v5768)
  t113 = (v5772 * v5768)
  t114 = (v5783 >> 0x3c)
  t115 = (v5792 >> 0x20)
  t116 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
  t117 = (v5761 ^ v5739)
  t118 = (v5808 * v5728)
  t119 = (v5801 ^ v5779)
  t120 = (v5819 * v5768)
  t121 = (v5815 ^ v5826)
  t122 = (v5837 ^ v5830)
  t123 = (v5848 ^ v5846)
  t124 = (v5850 * v5846)
  t125 = (v5861 >> 0x3c)
  t126 = (v5870 >> 0x20)
  t127 = (v5872 >> (zext<64>(extract<7:0>(v5863)) & 0x3f))
  t128 = (v5879 ^ v5857)
  t129 = (v5886 * v5846)
  t130 = (v5893 ^ v5826)
  t131 = (v5904 ^ v5897)
  t132 = (v5915 ^ v5913)
  t133 = (v5928 * v5913)
  t134 = (v5939 >> 0x3c)
  t135 = (v5948 >> 0x20)
  t136 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
  t137 = (v5906 | v5839)
  t138 = (v5957 ^ v5935)
  t139 = (v5971 * v5913)
  t140 = (v5978 ^ v5826)
  t141 = (v5989 ^ v5982)
  t142 = (v5613 * v5715)
  t143 = (v6015 - v5998)
  t144 = (v5991 | v5964)
  t145 = concat(0x0, ((v6054 == 1) ? 0x1 : 0x0))
  t146 = (v6062 ^ v6060)
  t147 = (v6064 * v6060)
  t148 = (v6075 >> 0x3c)
  t149 = (v6084 >> 0x20)
  t150 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
  t151 = zext<?>(v6100)
  t152 = (v6093 ^ v6071)
  t153 = (v6119 * v6060)
  t154 = (v6126 ^ v5826)
  t155 = (v6038 + v5998)
  t156 = (v6130 - v6137)
  t157 = (v6153 + v6145)
  t158 = (v6155 * v6101)
  t159 = (v6205 + v6137)
  t160 = (v6377 - v6209)
  t161 = (v6604 - v6209)
  t162 = (v6622 + v6614)
  t163 = (v6844 - v6836)
  t164 = (v7035 - v6209)
  t165 = (v7069 + v7061)
  t166 = (v6836 + v5046)
  t167 = (v7095 + v7087)
  t168 = (v7192 - v7185)
  t169 = (v7194 * v5708)
  t170 = (v7202 + v7185)
  t171 = (v7216 - v7206)
  t172 = (v7231 + v7223)
  t173 = (v7241 | v6025)
  t174 = (v7233 * v7243)
  t175 = -(v7206)
  t176 = (v7292 - v7206)
  t177 = (v7206 + v7278)
  t178 = (v7282 - v7278)
  t179 = (v7294 - v7278)
  t180 = (v7372 - v7374)
  t181 = concat(extract<63:8>(v7087), 0x1)
  t182 = (v7460 + v7374)
  t183 = -(v7290)
  t184 = -(v7483)
  t185 = (v7565 & v7579)
  t186 = (v7554 >> 0x28)
  t187 = zext<?>(v7611)
  t188 = zext<?>(v7627)
  t189 = zext<?>(v7651)
  t190 = (v7652 << 0x28)
  t191 = (v7674 - v7667)
  t192 = (v7684 + v7667)
  t193 = (v7711 * v7719)
  t194 = (v7709 + v7721)
  t195 = (v7733 - v7725)
  t196 = (v7735 * v7243)
  t197 = (v7747 - v7725)
  t198 = (v7749 - v7743)
  t199 = (v7725 + v7743)
  t200 = (v7743 + v7721)
  t201 = (v7785 - v7777)
  t202 = (v7855 & 0xffffffffffffff00)
  t203 = (v7857 - v7853)
  t204 = (v7866 + v7864)
  t205 = (v7940 - v7938)
  t206 = (v7950 + v7942)
  t207 = (v7028 - v7938)
  t208 = (v7982 + v7974)
  t209 = (v7938 + v5046)
  t210 = (v8008 + v8000)
  t211 = (v8043 * v7719)
  t212 = (v8049 * v7719)
  t213 = (v8055 + v8051)
  t214 = (v8051 - v8065)
  t215 = (v8077 + v8069)
  t216 = (v8079 * v6101)
  t217 = (v8069 - v8087)
  t218 = (v8099 + v8091)
  t219 = (v8121 + v8113)
  t220 = (v8143 + v8135)
  t221 = (v8165 + v8157)
  t222 = (v8045 + v2805)
  t223 = (v8179 + v8065)
  t224 = (v8187 + v8087)
  t225 = (v8235 + v8227)
  t226 = (v8237 + v7120)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v3956)
  t312 = extract<55:48>(v3956)
  t313 = extract<47:40>(v3956)
  t314 = extract<39:32>(v3956)
  t315 = extract<31:24>(v3956)
  t316 = extract<23:16>(v3956)
  t317 = extract<15:8>(v3956)
  t318 = extract<31:0>(v3956)
  t319 = (v3999 & 0x1fffffff)
  t320 = (v3969 & 0x1fffffff)
  t321 = extract<31:0>(v4028)
  t322 = (v4035 & 0x1fffffff)
  t323 = extract<31:24>(v4040)
  t324 = extract<23:16>(v4040)
  t325 = extract<15:8>(v4040)
  t326 = (v4072 & 0x1fffffff)
  t327 = extract<7:0>(v4366)
  t328 = zext<?>(v4495)
  t329 = extract<63:56>(v4506)
  t330 = extract<55:48>(v4506)
  t331 = extract<47:40>(v4506)
  t332 = extract<39:32>(v4506)
  t333 = extract<31:24>(v4506)
  t334 = extract<23:16>(v4506)
  t335 = extract<15:8>(v4506)
  t336 = extract<63:56>(v4671)
  t337 = extract<55:48>(v4671)
  t338 = extract<47:40>(v4671)
  t339 = extract<39:32>(v4671)
  t340 = extract<31:24>(v4671)
  t341 = extract<23:16>(v4671)
  t342 = extract<15:8>(v4671)
  t343 = extract<31:0>(v4738)
  t344 = (v4755 & 0x7fffffff)
  t345 = extract<31:0>(v4822)
  t346 = -(v4804)
  t347 = (v4847 + extract<31:0>(v4871))
  t348 = (v4890 & 0x7fffffff)
  t349 = (0x7fffffff & v4890)
  t350 = -(v4901)
  t351 = (extract<31:0>(v4822) + extract<31:0>(v4871))
  t352 = (v4998 & 0x7fffffff)
  t353 = extract<63:56>(v5059)
  t354 = extract<55:48>(v5059)
  t355 = extract<47:40>(v5059)
  t356 = extract<39:32>(v5059)
  t357 = extract<31:24>(v5059)
  t358 = extract<23:16>(v5059)
  t359 = extract<15:8>(v5059)
  t360 = extract<63:56>(v5072)
  t361 = extract<55:48>(v5072)
  t362 = extract<47:40>(v5072)
  t363 = extract<39:32>(v5072)
  t364 = extract<31:24>(v5072)
  t365 = extract<23:16>(v5072)
  t366 = extract<15:8>(v5072)
  t367 = extract<63:56>(v5085)
  t368 = extract<55:48>(v5085)
  t369 = extract<47:40>(v5085)
  t370 = extract<39:32>(v5085)
  t371 = extract<31:24>(v5085)
  t372 = extract<23:16>(v5085)
  t373 = extract<15:8>(v5085)
  t374 = extract<63:56>(v5100)
  t375 = extract<55:48>(v5100)
  t376 = extract<47:40>(v5100)
  t377 = extract<39:32>(v5100)
  t378 = extract<31:24>(v5100)
  t379 = extract<23:16>(v5100)
  t380 = extract<15:8>(v5100)
  t381 = extract<63:56>(v5113)
  t382 = extract<55:48>(v5113)
  t383 = extract<47:40>(v5113)
  t384 = extract<39:32>(v5113)
  t385 = extract<31:24>(v5113)
  t386 = extract<23:16>(v5113)
  t387 = extract<15:8>(v5113)
  t388 = extract<63:56>(v5126)
  t389 = extract<55:48>(v5126)
  t390 = extract<47:40>(v5126)
  t391 = extract<39:32>(v5126)
  t392 = extract<31:24>(v5126)
  t393 = extract<23:16>(v5126)
  t394 = extract<15:8>(v5126)
  t395 = (extract<7:0>(v4974) + (((((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0) & ((v5012 == 1) ? 0x1 : 0x0)) | (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0)))
  t396 = zext<?>(v5272)
  t397 = extract<63:56>(v5291)
  t398 = extract<55:48>(v5291)
  t399 = extract<47:40>(v5291)
  t400 = extract<39:32>(v5291)
  t401 = extract<31:24>(v5291)
  t402 = extract<23:16>(v5291)
  t403 = extract<15:8>(v5291)
  t404 = extract<63:56>(v5334)
  t405 = extract<55:48>(v5334)
  t406 = extract<47:40>(v5334)
  t407 = extract<39:32>(v5334)
  t408 = extract<31:24>(v5334)
  t409 = extract<23:16>(v5334)
  t410 = extract<15:8>(v5334)
  t411 = extract<63:56>(v5593)
  t412 = extract<55:48>(v5593)
  t413 = extract<47:40>(v5593)
  t414 = extract<39:32>(v5593)
  t415 = extract<31:24>(v5593)
  t416 = extract<23:16>(v5593)
  t417 = extract<15:8>(v5593)
  t418 = (v5686 - v5693)
  t419 = (extract<31:0>(v5705) & extract<31:0>(v5635))
  t420 = extract<63:56>(v5708)
  t421 = extract<55:48>(v5708)
  t422 = extract<47:40>(v5708)
  t423 = extract<39:32>(v5708)
  t424 = extract<31:24>(v5707)
  t425 = extract<23:16>(v5707)
  t426 = extract<15:8>(v5707)
  t427 = extract<63:56>(v5098)
  t428 = extract<55:48>(v5098)
  t429 = extract<47:40>(v5098)
  t430 = extract<39:32>(v5098)
  t431 = extract<31:24>(v5098)
  t432 = extract<23:16>(v5098)
  t433 = extract<15:8>(v5098)
  t434 = (extract<31:0>(v6058) & 0x1)
  t435 = extract<63:56>(v6101)
  t436 = extract<55:48>(v6101)
  t437 = extract<47:40>(v6101)
  t438 = extract<39:32>(v6101)
  t439 = extract<31:24>(v6100)
  t440 = extract<23:16>(v6100)
  t441 = extract<15:8>(v6100)
  t442 = extract<63:56>(v7120)
  t443 = extract<55:48>(v7120)
  t444 = extract<47:40>(v7120)
  t445 = extract<39:32>(v7120)
  t446 = extract<31:24>(v7120)
  t447 = extract<23:16>(v7120)
  t448 = extract<15:8>(v7120)
  t449 = extract<63:56>(v7360)
  t450 = extract<55:48>(v7360)
  t451 = extract<47:40>(v7360)
  t452 = extract<39:32>(v7360)
  t453 = extract<31:24>(v7360)
  t454 = extract<23:16>(v7360)
  t455 = extract<15:8>(v7360)
  t456 = extract<63:56>(v7464)
  t457 = extract<55:48>(v7464)
  t458 = extract<47:40>(v7464)
  t459 = extract<39:32>(v7464)
  t460 = extract<31:24>(v7464)
  t461 = extract<23:16>(v7464)
  t462 = extract<15:8>(v7464)
  t463 = extract<63:56>(v7531)
  t464 = extract<55:48>(v7531)
  t465 = extract<47:40>(v7531)
  t466 = extract<39:32>(v7531)
  t467 = extract<31:24>(v7531)
  t468 = extract<23:16>(v7531)
  t469 = extract<15:8>(v7531)
  t470 = extract<31:0>(v7595)
  t471 = (extract<31:0>(v7595) + zext<?>(v7621))
  t472 = (v7627 - (v7611 + zext<?>(v7645)))
  t473 = extract<63:56>(v7688)
  t474 = extract<55:48>(v7688)
  t475 = extract<47:40>(v7688)
  t476 = extract<39:32>(v7688)
  t477 = extract<31:24>(v7688)
  t478 = extract<23:16>(v7688)
  t479 = extract<15:8>(v7688)
  t480 = extract<63:56>(v7815)
  t481 = extract<55:48>(v7815)
  t482 = extract<47:40>(v7815)
  t483 = extract<39:32>(v7815)
  t484 = extract<31:24>(v7815)
  t485 = extract<23:16>(v7815)
  t486 = extract<15:8>(v7815)
  t487 = extract<63:56>(v7886)
  t488 = extract<55:48>(v7886)
  t489 = extract<47:40>(v7886)
  t490 = extract<39:32>(v7886)
  t491 = extract<31:24>(v7886)
  t492 = extract<23:16>(v7886)
  t493 = extract<15:8>(v7886)
  t494 = extract<63:56>(v7919)
  t495 = extract<55:48>(v7919)
  t496 = extract<47:40>(v7919)
  t497 = extract<39:32>(v7919)
  t498 = extract<31:24>(v7919)
  t499 = extract<23:16>(v7919)
  t500 = extract<15:8>(v7919)
  t501 = extract<63:56>(v8024)
  t502 = extract<55:48>(v8024)
  t503 = extract<47:40>(v8024)
  t504 = extract<39:32>(v8024)
  t505 = extract<31:24>(v8024)
  t506 = extract<23:16>(v8024)
  t507 = extract<15:8>(v8024)
  t508 = extract<7:0>(v8313)
  t509 = (0x2 * extract<7:0>(v8313))
  t510 = (0x3 * extract<7:0>(v8313))
  t511 = (0x4 * extract<7:0>(v8313))
  t512 = (0x5 * extract<7:0>(v8313))
  t513 = (0x6 * extract<7:0>(v8313))
  t514 = (0x7 * extract<7:0>(v8313))
  t515 = (0x8 * extract<7:0>(v8313))
  t516 = (0x9 * extract<7:0>(v8313))
  t517 = (0xa * extract<7:0>(v8313))
  t518 = (0xb * extract<7:0>(v8313))
  t519 = (0xc * extract<7:0>(v8313))
  t520 = (0xd * extract<7:0>(v8313))
  t521 = (0xe * extract<7:0>(v8313))
  t522 = (0xf * extract<7:0>(v8313))
  t523 = (0x10 * extract<7:0>(v8313))
  t524 = (0x11 * extract<7:0>(v8313))
  t525 = (0x12 * extract<7:0>(v8313))
  t526 = (0x13 * extract<7:0>(v8313))
  t527 = (0x14 * extract<7:0>(v8313))
  t528 = (0x15 * extract<7:0>(v8313))
  t529 = (0x16 * extract<7:0>(v8313))
  t530 = (0x17 * extract<7:0>(v8313))
  t531 = (0x18 * extract<7:0>(v8313))
  t532 = (0x19 * extract<7:0>(v8313))
  t533 = (0x1a * extract<7:0>(v8313))
  t534 = (0x1b * extract<7:0>(v8313))
  t535 = (0x1c * extract<7:0>(v8313))
  t536 = (0x1d * extract<7:0>(v8313))
  t537 = (0x1e * extract<7:0>(v8313))
  t538 = (0x1f * extract<7:0>(v8313))
  t539 = (0x20 * extract<7:0>(v8313))
  t540 = (0x21 * extract<7:0>(v8313))
  t541 = (0x22 * extract<7:0>(v8313))
  t542 = (0x23 * extract<7:0>(v8313))
  t543 = (0x24 * extract<7:0>(v8313))
  t544 = (0x25 * extract<7:0>(v8313))
  t545 = (0x26 * extract<7:0>(v8313))
  t546 = (0x27 * extract<7:0>(v8313))
  t547 = (0x28 * extract<7:0>(v8313))
  t548 = (0x29 * extract<7:0>(v8313))
  t549 = (0x2a * extract<7:0>(v8313))
  t550 = (0x2b * extract<7:0>(v8313))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423a6bec: mov rax, qword ptr [r12]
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

    // 0x142236167: imul r10, rsi
    r10 = v3257;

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

    // 0x142236535: shr rdi, 0x27
    rdi = t32;

    // 0x142236539: mov rax, rdi
    rax = v4653;

    // 0x14223653f: mov r15, rdx
    r15 = v4663;

    // 0x142236542: lea rdx, [r10 + r13]
    rdx = t33;

    // 0x142236546: add rdx, rbx
    rdx = v4669;

    // 0x14223654d: add rax, r8
    rax = v4634;

    // 0x14223655c: add rax, rsi
    rax = v4600;

    // 0x142236564: mov r12, qword ptr [rbp - 0x90]
    r12 = v3956;

    // 0x142236570: lea edx, [rax + r12]
    rdx = t34;

    // 0x142236574: mov r11d, edx
    r11 = t34;

    // 0x142236577: sub edx, ecx
    rdx = t34;

    // 0x142236579: mov rcx, r12
    rcx = v4738;

    // 0x14223657c: shr rcx, 0x1e
    rcx = t35;

    // 0x142236580: mov rsi, rax
    rsi = v4720;

    // 0x142236594: and r11d, r8d
    r11 = t36;

    // 0x142236597: and edx, r8d
    rdx = t37;

    // 0x14223659a: mov r9, r12
    r9 = v4738;

    // 0x14223659d: shr r9, 0x1f
    r9 = t38;

    // 0x1422365a1: mov rcx, rax
    rcx = v4720;

    // 0x1422365ae: add ecx, r9d
    rcx = t39;

    // 0x1422365b6: seta dil
    rdi = t40;

    // 0x1422365c2: add ecx, edi
    rcx = t41;

    // 0x1422365c4: mov r14d, ecx
    r14 = t41;

    // 0x1422365c7: and r14d, r8d
    r14 = t42;

    // 0x1422365ca: sub ecx, esi
    rcx = t41;

    // 0x1422365cc: sub ecx, ebx
    rcx = t41;

    // 0x1422365ce: and r8d, ecx
    r8 = t43;

    // 0x1422365d1: shl rcx, 0x1f
    rcx = t44;

    // 0x1422365d5: or rdx, rcx
    rdx = t45;

    // 0x1422365d8: mov r11, r12
    r11 = v4738;

    // 0x1422365db: shr r11, 0x3d
    r11 = t46;

    // 0x1422365df: mov rcx, rax
    rcx = v4720;

    // 0x1422365e9: mov rax, r12
    rax = v4738;

    // 0x1422365ec: shr rax, 0x3e
    rax = t47;

    // 0x1422365f7: seta r10b
    r10 = t48;

    // 0x1422365fb: add r9d, edi
    r9 = t49;

    // 0x142236605: sete r9b
    r9 = t50;

    // 0x142236609: and dil, r9b
    rdi = t51;

    // 0x14223660c: or dil, r10b
    rdi = t52;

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
    rcx = t53;

    // 0x1422366d4: add cl, dil
    rcx = t54;

    // 0x1422366d7: sub cl, bl
    rcx = t54;

    // 0x1422366e3: and rsi, rdx
    rsi = t55;

    // 0x1422366e6: movzx eax, cl
    rax = t56;

    // 0x1422366e9: shl rax, 0x3e
    rax = t57;

    // 0x1422366ed: sub rsi, qword ptr [rbp - 0xa0]
    rsi = t58;

    // 0x1422366f4: add rsi, rax
    rsi = t59;

    // 0x1422366fe: mov rax, rsi
    rax = v5291;

    // 0x142236701: sub rax, r13
    rax = t60;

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
    rsi = t61;

    // 0x142236736: imul rsi, rax
    rsi = t62;

    // 0x14223673a: mov rcx, rsi
    rcx = v5368;

    // 0x14223673d: shr rcx, 0x3c
    rcx = t63;

    // 0x142236741: mov rdx, rsi
    rdx = v5368;

    // 0x142236744: shr rdx, 0x20
    rdx = t64;

    // 0x142236748: shr rdx, cl
    rdx = t65;

    // 0x142236755: mov r8, r12
    r8 = v4738;

    // 0x142236758: xor r8, rdi
    r8 = t66;

    // 0x14223675b: imul r8, rdi
    r8 = t67;

    // 0x14223675f: mov rcx, r8
    rcx = v5408;

    // 0x142236762: shr rcx, 0x3c
    rcx = t68;

    // 0x142236766: mov r9, r8
    r9 = v5408;

    // 0x142236769: shr r9, 0x20
    r9 = t69;

    // 0x14223676d: shr r9, cl
    r9 = t70;

    // 0x142236770: xor rdx, rsi
    rdx = t71;

    // 0x142236773: imul rdx, rax
    rdx = t72;

    // 0x142236777: xor r9, r8
    r9 = t73;

    // 0x14223677a: imul r9, rdi
    r9 = t74;

    // 0x142236788: mov rdi, r12
    rdi = v4738;

    // 0x14223678b: xor rdi, rsi
    rdi = t75;

    // 0x14223678e: imul rdi, rsi
    rdi = t76;

    // 0x142236792: mov rcx, rdi
    rcx = v5470;

    // 0x142236795: shr rcx, 0x3c
    rcx = t77;

    // 0x142236799: mov rax, rdi
    rax = v5470;

    // 0x14223679c: shr rax, 0x20
    rax = t78;

    // 0x1422367a0: shr rax, cl
    rax = t79;

    // 0x1422367a3: xor rax, rdi
    rax = t80;

    // 0x1422367a6: imul rax, rsi
    rax = t81;

    // 0x1422367aa: xor rax, rdx
    rax = t82;

    // 0x1422367b7: mov rdi, r12
    rdi = v4738;

    // 0x1422367ba: xor rdi, rsi
    rdi = t83;

    // 0x1422367bd: imul rdi, rsi
    rdi = t84;

    // 0x1422367c1: mov rcx, rdi
    rcx = v5528;

    // 0x1422367c4: shr rcx, 0x3c
    rcx = t85;

    // 0x1422367c8: mov r8, rdi
    r8 = v5528;

    // 0x1422367cb: shr r8, 0x20
    r8 = t86;

    // 0x1422367cf: shr r8, cl
    r8 = t87;

    // 0x1422367dc: xor rcx, rax
    rcx = t88;

    // 0x1422367df: xor r8, rdi
    r8 = t89;

    // 0x1422367e2: imul r8, rsi
    r8 = t90;

    // 0x1422367e6: xor r8, rdx
    r8 = t91;

    // 0x1422367f3: xor rdi, r8
    rdi = t92;

    // 0x1422367f6: xor r9, rdx
    r9 = t93;

    // 0x142236807: add rax, r9
    rax = t94;

    // 0x14223680c: or rdi, rcx
    rdi = t95;

    // 0x14223680f: sete sil
    rsi = t96;

    // 0x14223681d: xor r12, rdi
    r12 = t97;

    // 0x142236820: imul r12, rdi
    r12 = t98;

    // 0x142236824: mov rcx, r12
    rcx = v5646;

    // 0x142236827: shr rcx, 0x3c
    rcx = t99;

    // 0x14223682b: mov r9, r12
    r9 = v5646;

    // 0x14223682e: shr r9, 0x20
    r9 = t100;

    // 0x142236832: shr r9, cl
    r9 = t101;

    // 0x142236835: xor r9, r12
    r9 = t102;

    // 0x142236838: imul r9, rdi
    r9 = t103;

    // 0x14223683c: xor r9, rdx
    r9 = t104;

    // 0x142236851: sete cl
    rcx = t105;

    // 0x142236854: and ecx, esi
    rcx = t106;

    // 0x142236856: mov r11, rcx
    r11 = v5708;

    // 0x142236867: mov r8, r14
    r8 = v5098;

    // 0x14223686a: xor r8, rsi
    r8 = t107;

    // 0x14223686d: imul r8, rsi
    r8 = t108;

    // 0x142236871: mov rcx, r8
    rcx = v5739;

    // 0x142236874: shr rcx, 0x3c
    rcx = t109;

    // 0x142236878: mov rdi, r8
    rdi = v5739;

    // 0x14223687b: shr rdi, 0x20
    rdi = t110;

    // 0x14223687f: shr rdi, cl
    rdi = t111;

    // 0x14223688c: mov r10, r14
    r10 = v5098;

    // 0x14223688f: xor r10, r9
    r10 = t112;

    // 0x142236892: imul r10, r9
    r10 = t113;

    // 0x142236896: mov rcx, r10
    rcx = v5779;

    // 0x142236899: shr rcx, 0x3c
    rcx = t114;

    // 0x14223689d: mov rdx, r10
    rdx = v5779;

    // 0x1422368a0: shr rdx, 0x20
    rdx = t115;

    // 0x1422368a4: shr rdx, cl
    rdx = t116;

    // 0x1422368a7: xor rdi, r8
    rdi = t117;

    // 0x1422368aa: imul rdi, rsi
    rdi = t118;

    // 0x1422368ae: xor rdx, r10
    rdx = t119;

    // 0x1422368b1: imul rdx, r9
    rdx = t120;

    // 0x1422368b5: xor rdi, rdx
    rdi = t121;

    // 0x1422368c2: xor rsi, rdi
    rsi = t122;

    // 0x1422368cf: mov r8, r14
    r8 = v5098;

    // 0x1422368d2: xor r8, rdi
    r8 = t123;

    // 0x1422368d5: imul r8, rdi
    r8 = t124;

    // 0x1422368d9: mov rcx, r8
    rcx = v5857;

    // 0x1422368dc: shr rcx, 0x3c
    rcx = t125;

    // 0x1422368e0: mov r9, r8
    r9 = v5857;

    // 0x1422368e3: shr r9, 0x20
    r9 = t126;

    // 0x1422368e7: shr r9, cl
    r9 = t127;

    // 0x1422368ea: xor r9, r8
    r9 = t128;

    // 0x1422368ed: imul r9, rdi
    r9 = t129;

    // 0x1422368f1: xor r9, rdx
    r9 = t130;

    // 0x1422368fe: xor rdi, r9
    rdi = t131;

    // 0x14223690b: mov r9, r14
    r9 = v5098;

    // 0x142236915: xor r9, r8
    r9 = t132;

    // 0x142236918: imul r9, r8
    r9 = t133;

    // 0x14223691c: mov rcx, r9
    rcx = v5935;

    // 0x14223691f: shr rcx, 0x3c
    rcx = t134;

    // 0x142236923: mov r10, r9
    r10 = v5935;

    // 0x142236926: shr r10, 0x20
    r10 = t135;

    // 0x14223692a: shr r10, cl
    r10 = t136;

    // 0x14223692d: or rdi, rsi
    rdi = t137;

    // 0x142236930: xor r10, r9
    r10 = t138;

    // 0x142236933: imul r10, r8
    r10 = t139;

    // 0x142236937: xor r10, rdx
    r10 = t140;

    // 0x142236944: xor rcx, r10
    rcx = t141;

    // 0x142236947: imul rax, r11
    rax = t142;

    // 0x14223694b: mov r11, qword ptr [rbp - 0x10]
    r11 = v3214;

    // 0x142236952: mov r9, qword ptr [rbp - 0x58]
    r9 = v2946;

    // 0x142236963: sub rsi, rax
    rsi = t143;

    // 0x14223696e: imul rsi, r8
    rsi = v6017;

    // 0x142236975: or rcx, rdi
    rcx = t144;

    // 0x142236978: sete r8b
    r8 = t145;

    // 0x14223697c: mov rbx, r8
    rbx = v6056;

    // 0x142236989: mov r8, r14
    r8 = v5098;

    // 0x14223698c: xor r8, rdi
    r8 = t146;

    // 0x14223698f: imul r8, rdi
    r8 = t147;

    // 0x142236993: mov rcx, r8
    rcx = v6071;

    // 0x142236996: shr rcx, 0x3c
    rcx = t148;

    // 0x14223699a: mov r10, r8
    r10 = v6071;

    // 0x14223699d: shr r10, 0x20
    r10 = t149;

    // 0x1422369a1: shr r10, cl
    r10 = t150;

    // 0x1422369a4: and ebx, r11d
    rbx = t151;

    // 0x1422369ab: xor r10, r8
    r10 = t152;

    // 0x1422369ae: imul r10, rdi
    r10 = t153;

    // 0x1422369b2: xor r10, rdx
    r10 = t154;

    // 0x1422369b5: add rsi, rax
    rsi = t155;

    // 0x1422369b8: sub r10, rsi
    r10 = t156;

    // 0x1422369c5: add r14, r10
    r14 = t157;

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
    r14 = t158;

    // 0x1422369f5: add r14, rsi
    r14 = t159;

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
    r10 = t160;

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
    rax = t161;

    // 0x142236b3f: sub rax, r10
    rax = v6606;

    // 0x142236b4c: add r13, rax
    r13 = t162;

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

    // 0x142236c08: add rbx, r14
    rbx = v6209;

    // 0x142236c15: sub rdx, rbx
    rdx = t163;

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
    rax = t164;

    // 0x142236cb2: sub rax, r10
    rax = v7037;

    // 0x142236cb5: sub rax, r13
    rax = v7045;

    // 0x142236cb8: sub rax, rdx
    rax = v7053;

    // 0x142236cc5: add rcx, rax
    rcx = t165;

    // 0x142236cc8: add rbx, qword ptr [rbp - 0x48]
    rbx = t166;

    // 0x142236ccc: add rbx, rdx
    rbx = v7079;

    // 0x142236cd9: add r12, rbx
    r12 = t167;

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
    r8 = t168;

    // 0x142236d30: imul r8, qword ptr [rbp - 0x38]
    r8 = t169;

    // 0x142236d35: add r8, rax
    r8 = t170;

    // 0x142236d45: sub rax, r8
    rax = t171;

    // 0x142236d52: add rdx, rax
    rdx = t172;

    // 0x142236d55: mov r15, qword ptr [rbp - 0x10]
    r15 = v6101;

    // 0x142236d59: or r15, qword ptr [rbp - 0x40]
    r15 = t173;

    // 0x142236d60: mov rax, r14
    rax = v7148;

    // 0x142236d69: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5160;

    // 0x142236d70: imul rdx, r15
    rdx = t174;

    // 0x142236d74: sub rsi, r8
    rsi = t175;

    // 0x142236d77: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5098;

    // 0x142236d7e: mov r10, r14
    r10 = v7290;

    // 0x142236d81: sub r10, r8
    r10 = t176;

    // 0x142236d84: lea r11, [r8 + rdx]
    r11 = t177;

    // 0x142236d88: sub rsi, rdx
    rsi = t178;

    // 0x142236d8b: sub r10, rdx
    r10 = t179;

    // 0x142236d8e: mov r13, qword ptr [rbp - 0x28]
    r13 = v6515;

    // 0x142236d92: or r13, qword ptr [rbp - 0x30]
    r13 = v6387;

    // 0x142236d9a: add r11, rsi
    r11 = v7302;

    // 0x142236d9d: sub r10, rsi
    r10 = v7312;

    // 0x142236da0: or r9, qword ptr [rbp - 0x18]
    r9 = v6854;

    // 0x142236da8: add r10, r11
    r10 = v7333;

    // 0x142236daf: mov rax, qword ptr [rbp - 0xe0]
    rax = v5072;

    // 0x142236db6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5113;

    // 0x142236dbd: sub rax, rcx
    rax = t180;

    // 0x142236dc7: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6404;

    // 0x142236dd5: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x142236de3: setne bl
    rbx = t181;

    // 0x142236de6: or bl, sil
    rbx = t181;

    // 0x142236de9: and bl, dl
    rbx = t181;

    // 0x142236def: or r12, r9
    r12 = v7451;

    // 0x142236df2: imul rax, r12
    rax = v7376;

    // 0x142236df6: add rax, rcx
    rax = t182;

    // 0x142236dfd: mov rax, r14
    rax = v7290;

    // 0x142236e00: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5143;

    // 0x142236e07: sub rcx, r14
    rcx = t183;

    // 0x142236e0e: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5175;

    // 0x142236e15: mov rdx, r14
    rdx = v7499;

    // 0x142236e18: sub rdx, rax
    rdx = t184;

    // 0x142236e1b: sub rdx, rcx
    rdx = v7503;

    // 0x142236e22: add rdx, rcx
    rdx = v7495;

    // 0x142236e25: add rdx, rax
    rdx = v7483;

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
    r10 = t185;

    // 0x142236e60: shr rcx, 0x28
    rcx = t186;

    // 0x142236e6a: or ebx, ecx
    rbx = t187;

    // 0x142236e6f: adc eax, ecx
    rax = t188;

    // 0x142236e77: sbb eax, ebx
    rax = t189;

    // 0x142236e79: shl rax, 0x28
    rax = t190;

    // 0x142236e7d: or rax, rsi
    rax = v7660;

    // 0x142236e80: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5100;

    // 0x142236e84: sub rdx, rax
    rdx = t191;

    // 0x142236e87: imul rdx, r12
    rdx = v7676;

    // 0x142236e8b: add rdx, rax
    rdx = t192;

    // 0x142236e95: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3388;

    // 0x142236e99: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3770;

    // 0x142236ea3: mov r11, qword ptr [rbp - 0x38]
    r11 = v5708;

    // 0x142236ea7: imul rdx, r11
    rdx = t193;

    // 0x142236eab: add rsi, rdx
    rsi = t194;

    // 0x142236eae: mov r10, qword ptr [rbp - 0x88]
    r10 = v4506;

    // 0x142236eb5: sub r10, rsi
    r10 = t195;

    // 0x142236eb8: imul r10, r15
    r10 = t196;

    // 0x142236ebc: mov rax, qword ptr [rbp - 0x118]
    rax = v2818;

    // 0x142236ec3: sub rax, rsi
    rax = t197;

    // 0x142236ec6: sub rax, r10
    rax = t198;

    // 0x142236ecd: add rsi, r10
    rsi = t199;

    // 0x142236ed0: add r10, rdx
    r10 = t200;

    // 0x142236ed3: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5291;

    // 0x142236eda: sub rdx, r10
    rdx = t201;

    // 0x142236edd: add rsi, rax
    rsi = v7769;

    // 0x142236ee0: sub rdx, rax
    rdx = v7787;

    // 0x142236ee7: add rdx, rsi
    rdx = v7795;

    // 0x142236ef1: mov rax, qword ptr [rbp - 0x58]
    rax = v2946;

    // 0x142236ef9: mov rdx, rax
    rdx = v7843;

    // 0x142236efc: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3956;

    // 0x142236f03: mov rax, rsi
    rax = v7853;

    // 0x142236f06: and rax, 0xffffffffffffff00
    rax = t202;

    // 0x142236f0f: sub rax, rsi
    rax = t203;

    // 0x142236f12: add rax, rdx
    rax = t204;

    // 0x142236f19: add rax, rsi
    rax = v7853;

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
    rcx = t205;

    // 0x142236f4d: add rax, rcx
    rax = t206;

    // 0x142236f50: mov r10, qword ptr [rbp - 0x28]
    r10 = v6515;

    // 0x142236f58: sub rdi, rdx
    rdi = t207;

    // 0x142236f5b: sub rdi, rax
    rdi = v7966;

    // 0x142236f68: add rcx, rdi
    rcx = t208;

    // 0x142236f6b: add rdx, qword ptr [rbp - 0x48]
    rdx = t209;

    // 0x142236f6f: add rdx, rax
    rdx = v7992;

    // 0x142236f7c: add rax, rdx
    rax = t210;

    // 0x142236f7f: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7010;

    // 0x142236f8a: add rax, rcx
    rax = v8010;

    // 0x142236f9e: imul rax, r11
    rax = t211;

    // 0x142236fac: imul rdx, r11
    rdx = t212;

    // 0x142236fba: add rcx, rdx
    rcx = t213;

    // 0x142236fbd: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8057;

    // 0x142236fc2: sub rdx, rcx
    rdx = t214;

    // 0x142236fcf: add rsi, rdx
    rsi = t215;

    // 0x142236fd2: imul rsi, qword ptr [rbp - 0x10]
    rsi = t216;

    // 0x142236fd7: sub rdx, rsi
    rdx = t217;

    // 0x142236fe4: add rdi, rdx
    rdi = t218;

    // 0x142236fec: sub rdx, rdi
    rdx = v8091;

    // 0x142236ff9: add r9, rdx
    r9 = t219;

    // 0x142237000: sub rdx, r9
    rdx = v8113;

    // 0x14223700d: add r10, rdx
    r10 = t220;

    // 0x142237015: sub rdx, r10
    rdx = v8135;

    // 0x142237022: add r11, rdx
    r11 = t221;

    // 0x142237029: add rax, qword ptr [rbp - 0xa8]
    rax = t222;

    // 0x142237030: add rax, rcx
    rax = t223;

    // 0x142237033: add rax, rsi
    rax = t224;

    // 0x142237036: add rax, rdi
    rax = v8195;

    // 0x142237039: add rax, r9
    rax = v8203;

    // 0x14223703c: add rax, r10
    rax = v8211;

    // 0x14223703f: add rax, r11
    rax = v8219;

    // 0x14223704c: add rcx, rax
    rcx = t225;

    // 0x14223704f: add rcx, qword ptr [rbp - 0x68]
    rcx = t226;

    // 0x142237053: mov r12, r8
    r12 = v7411;

    // 0x14223705d: pop rbp
    rbp = v2057;

    // 0x1403a98e3: mov rsp, r12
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

    // 0x1403a98f3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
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
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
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
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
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
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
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
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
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

    // 0x1403be506: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423a6bfd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423a6c0b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1423a6c20: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xaa;
    *(uint8_t*)0x7fff001fefe6 = 0xb0;
    *(uint8_t*)0x7fff001fefe5 = 0xf0;
    *(uint8_t*)0x7fff001fefe4 = 0x59;
    *(uint8_t*)0x7fff001fefe3 = 0x5f;
    *(uint8_t*)0x7fff001fefe2 = 0x61;
    *(uint8_t*)0x7fff001fefe1 = 0xe7;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142235fd0: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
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
    *(uint8_t*)0x7fff001fed1f = 0x5;
    *(uint8_t*)0x7fff001fed1e = 0x29;
    *(uint8_t*)0x7fff001fed1d = 0x3b;
    *(uint8_t*)0x7fff001fed1c = 0x17;
    *(uint8_t*)0x7fff001fed1b = 0xb;
    *(uint8_t*)0x7fff001fed1a = 0x25;
    *(uint8_t*)0x7fff001fed19 = 0x28;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x14223601b: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x170b252845;

    // 0x14223602c: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x14223603c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc307eb0d272fd11a;

    // 0x14223604e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xedfd08f19534af9c;

    // 0x142236062: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xedfd08f19534af9b;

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
    *(bytes<0>*)<sym> = 0x14f9d9205657e696;

    // 0x142236142: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3214;

    // 0x142236153: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xaa;
    *(uint8_t*)0x7fff001fedde = 0xb0;
    *(uint8_t*)0x7fff001feddd = 0xf0;
    *(uint8_t*)0x7fff001feddc = 0x59;
    *(uint8_t*)0x7fff001feddb = 0x5f;
    *(uint8_t*)0x7fff001fedda = 0x61;
    *(uint8_t*)0x7fff001fedd9 = 0xe7;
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
    *(uint8_t*)0x7fff001feda7 = t311;
    *(uint8_t*)0x7fff001feda6 = t312;
    *(uint8_t*)0x7fff001feda5 = t313;
    *(uint8_t*)0x7fff001feda4 = t314;
    *(uint8_t*)0x7fff001feda3 = t315;
    *(uint8_t*)0x7fff001feda2 = t316;
    *(uint8_t*)0x7fff001feda1 = t317;
    *(uint64_t*)0x7fff001feda0 = v3956;

    // 0x14223636d: lea r14d, [rsi + rbx]
    *(bytes<0>*)<sym> = t318;

    // 0x142236380: mov esi, ebx
    *(bytes<0>*)<sym> = t318;

    // 0x142236382: and esi, edi
    *(bytes<0>*)<sym> = t319;

    // 0x142236384: and eax, edi
    *(bytes<0>*)<sym> = t320;

    // 0x142236386: and r14d, edi
    *(bytes<0>*)<sym> = t320;

    // 0x142236390: mov ebx, edi
    *(bytes<0>*)<sym> = t321;

    // 0x142236398: and ebx, r11d
    *(bytes<0>*)<sym> = t322;

    // 0x14223639b: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = t323;
    *(uint8_t*)0x7fff001fedaa = t324;
    *(uint8_t*)0x7fff001feda9 = t325;
    *(uint32_t*)0x7fff001feda8 = v4040;

    // 0x1422363a3: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422363a8: add edi, ebx
    *(bytes<0>*)<sym> = t321;

    // 0x1422363ac: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422363dd: cmp qword ptr [rbp - 0x80], r10
    *(bytes<0>*)<sym> = v3879;

    // 0x1422363f0: cmp rcx, r10
    *(bytes<0>*)<sym> = v3949;

    // 0x142236440: and r10d, edx
    *(bytes<0>*)<sym> = t326;

    // 0x142236446: and edi, edx
    *(bytes<0>*)<sym> = t326;

    // 0x142236452: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14223645f: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142236470: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142236477: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14223649d: movzx eax, al
    *(bytes<0>*)<sym> = t327;
    *(bytes<0>*)<sym> = t328;

    // 0x1422364a7: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t329;
    *(uint8_t*)0x7fff001fedae = t330;
    *(uint8_t*)0x7fff001fedad = t331;
    *(uint8_t*)0x7fff001fedac = t332;
    *(uint8_t*)0x7fff001fedab = t333;
    *(uint8_t*)0x7fff001fedaa = t334;
    *(uint8_t*)0x7fff001feda9 = t335;
    *(uint64_t*)0x7fff001feda8 = v4506;

    // 0x142236531: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4638;

    // 0x142236549: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t336;
    *(uint8_t*)0x7fff001fedc6 = t337;
    *(uint8_t*)0x7fff001fedc5 = t338;
    *(uint8_t*)0x7fff001fedc4 = t339;
    *(uint8_t*)0x7fff001fedc3 = t340;
    *(uint8_t*)0x7fff001fedc2 = t341;
    *(uint8_t*)0x7fff001fedc1 = t342;
    *(uint64_t*)0x7fff001fedc0 = v4671;

    // 0x142236570: lea edx, [rax + r12]
    *(bytes<0>*)<sym> = t343;

    // 0x142236594: and r11d, r8d
    *(bytes<0>*)<sym> = t344;

    // 0x142236597: and edx, r8d
    *(bytes<0>*)<sym> = t344;

    // 0x1422365ae: add ecx, r9d
    *(bytes<0>*)<sym> = t345;

    // 0x1422365b3: cmp ebx, r11d
    *(bytes<0>*)<sym> = t346;

    // 0x1422365bc: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422365c2: add ecx, edi
    *(bytes<0>*)<sym> = t347;

    // 0x1422365c7: and r14d, r8d
    *(bytes<0>*)<sym> = t348;

    // 0x1422365ce: and r8d, ecx
    *(bytes<0>*)<sym> = t349;

    // 0x1422365f4: cmp r10d, r14d
    *(bytes<0>*)<sym> = t350;

    // 0x1422365fb: add r9d, edi
    *(bytes<0>*)<sym> = t351;

    // 0x1422365fe: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t352;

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
    *(uint8_t*)0x7fff001fed67 = t353;
    *(uint8_t*)0x7fff001fed66 = t354;
    *(uint8_t*)0x7fff001fed65 = t355;
    *(uint8_t*)0x7fff001fed64 = t356;
    *(uint8_t*)0x7fff001fed63 = t357;
    *(uint8_t*)0x7fff001fed62 = t358;
    *(uint8_t*)0x7fff001fed61 = t359;
    *(uint64_t*)0x7fff001fed60 = v5059;

    // 0x14223663e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t360;
    *(uint8_t*)0x7fff001fed56 = t361;
    *(uint8_t*)0x7fff001fed55 = t362;
    *(uint8_t*)0x7fff001fed54 = t363;
    *(uint8_t*)0x7fff001fed53 = t364;
    *(uint8_t*)0x7fff001fed52 = t365;
    *(uint8_t*)0x7fff001fed51 = t366;
    *(uint64_t*)0x7fff001fed50 = v5072;

    // 0x142236649: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t367;
    *(uint8_t*)0x7fff001fed3e = t368;
    *(uint8_t*)0x7fff001fed3d = t369;
    *(uint8_t*)0x7fff001fed3c = t370;
    *(uint8_t*)0x7fff001fed3b = t371;
    *(uint8_t*)0x7fff001fed3a = t372;
    *(uint8_t*)0x7fff001fed39 = t373;
    *(uint64_t*)0x7fff001fed38 = v5085;

    // 0x14223665e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t374;
    *(uint8_t*)0x7fff001fedbe = t375;
    *(uint8_t*)0x7fff001fedbd = t376;
    *(uint8_t*)0x7fff001fedbc = t377;
    *(uint8_t*)0x7fff001fedbb = t378;
    *(uint8_t*)0x7fff001fedba = t379;
    *(uint8_t*)0x7fff001fedb9 = t380;
    *(uint64_t*)0x7fff001fedb8 = v5100;

    // 0x142236669: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t381;
    *(uint8_t*)0x7fff001fed5e = t382;
    *(uint8_t*)0x7fff001fed5d = t383;
    *(uint8_t*)0x7fff001fed5c = t384;
    *(uint8_t*)0x7fff001fed5b = t385;
    *(uint8_t*)0x7fff001fed5a = t386;
    *(uint8_t*)0x7fff001fed59 = t387;
    *(uint64_t*)0x7fff001fed58 = v5113;

    // 0x142236677: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t388;
    *(uint8_t*)0x7fff001fedb6 = t389;
    *(uint8_t*)0x7fff001fedb5 = t390;
    *(uint8_t*)0x7fff001fedb4 = t391;
    *(uint8_t*)0x7fff001fedb3 = t392;
    *(uint8_t*)0x7fff001fedb2 = t393;
    *(uint8_t*)0x7fff001fedb1 = t394;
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
    *(bytes<0>*)<sym> = t395;
    *(bytes<0>*)<sym> = t396;

    // 0x1422366f7: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t397;
    *(uint8_t*)0x7fff001fed36 = t398;
    *(uint8_t*)0x7fff001fed35 = t399;
    *(uint8_t*)0x7fff001fed34 = t400;
    *(uint8_t*)0x7fff001fed33 = t401;
    *(uint8_t*)0x7fff001fed32 = t402;
    *(uint8_t*)0x7fff001fed31 = t403;
    *(uint64_t*)0x7fff001fed30 = v5291;

    // 0x142236722: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = t404;
    *(uint8_t*)0x7fff001ff00e = t405;
    *(uint8_t*)0x7fff001ff00d = t406;
    *(uint8_t*)0x7fff001ff00c = t407;
    *(uint8_t*)0x7fff001ff00b = t408;
    *(uint8_t*)0x7fff001ff00a = t409;
    *(uint8_t*)0x7fff001ff009 = t410;
    *(uint64_t*)0x7fff001ff008 = v5334;

    // 0x1422367f9: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t411;
    *(uint8_t*)0x7fff001fedc6 = t412;
    *(uint8_t*)0x7fff001fedc5 = t413;
    *(uint8_t*)0x7fff001fedc4 = t414;
    *(uint8_t*)0x7fff001fedc3 = t415;
    *(uint8_t*)0x7fff001fedc2 = t416;
    *(uint8_t*)0x7fff001fedc1 = t417;
    *(uint64_t*)0x7fff001fedc0 = v5593;

    // 0x142236849: cmp r9, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x142236854: and ecx, esi
    *(bytes<0>*)<sym> = t419;

    // 0x142236859: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t420;
    *(uint8_t*)0x7fff001fedfe = t421;
    *(uint8_t*)0x7fff001fedfd = t422;
    *(uint8_t*)0x7fff001fedfc = t423;
    *(uint8_t*)0x7fff001fedfb = t424;
    *(uint8_t*)0x7fff001fedfa = t425;
    *(uint8_t*)0x7fff001fedf9 = t426;
    *(uint64_t*)0x7fff001fedf8 = v5708;

    // 0x14223690e: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t427;
    *(uint8_t*)0x7fff001fed6e = t428;
    *(uint8_t*)0x7fff001fed6d = t429;
    *(uint8_t*)0x7fff001fed6c = t430;
    *(uint8_t*)0x7fff001fed6b = t431;
    *(uint8_t*)0x7fff001fed6a = t432;
    *(uint8_t*)0x7fff001fed69 = t433;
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
    *(bytes<0>*)<sym> = t434;

    // 0x1422369a7: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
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
    *(uint8_t*)0x7fff001fedcf = t442;
    *(uint8_t*)0x7fff001fedce = t443;
    *(uint8_t*)0x7fff001fedcd = t444;
    *(uint8_t*)0x7fff001fedcc = t445;
    *(uint8_t*)0x7fff001fedcb = t446;
    *(uint8_t*)0x7fff001fedca = t447;
    *(uint8_t*)0x7fff001fedc9 = t448;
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
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v7120;

    // 0x142236ddf: mov qword ptr [r8 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v7360;

    // 0x142236df9: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v7464;

    // 0x142236e28: mov qword ptr [r8 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
    *(uint64_t*)0x7fff001feec8 = v7531;

    // 0x142236e6a: or ebx, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x142236e6c: cmp r10, rdx
    *(bytes<0>*)<sym> = v7588;

    // 0x142236e6f: adc eax, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x142236e74: cmp r10, rsi
    *(bytes<0>*)<sym> = v7588;

    // 0x142236e77: sbb eax, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x142236e8e: mov qword ptr [r8 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v7688;

    // 0x142236eea: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
    *(uint64_t*)0x7fff001fef30 = v7815;

    // 0x142236f1c: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t487;
    *(uint8_t*)0x7fff001fef9e = t488;
    *(uint8_t*)0x7fff001fef9d = t489;
    *(uint8_t*)0x7fff001fef9c = t490;
    *(uint8_t*)0x7fff001fef9b = t491;
    *(uint8_t*)0x7fff001fef9a = t492;
    *(uint8_t*)0x7fff001fef99 = t493;
    *(uint64_t*)0x7fff001fef98 = v7886;

    // 0x142236f31: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v7919;

    // 0x142236f8d: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t501;
    *(uint8_t*)0x7fff001fefde = t502;
    *(uint8_t*)0x7fff001fefdd = t503;
    *(uint8_t*)0x7fff001fefdc = t504;
    *(uint8_t*)0x7fff001fefdb = t505;
    *(uint8_t*)0x7fff001fefda = t506;
    *(uint8_t*)0x7fff001fefd9 = t507;
    *(uint64_t*)0x7fff001fefd8 = v8024;

    // 0x1403a98e6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x1403a98eb;

    // 0x1403a98f3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1403a98f7;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;
```
