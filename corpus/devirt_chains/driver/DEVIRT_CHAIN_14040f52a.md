# Devirtualized pseudocode — chain driver_14040f52a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040f52a` |
| seed | `0x79449734fcc88181` |
| insns_emulated | `3657` |
| expected_insns | `1115` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x103c1ae4313bdd89` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1035 |
| raw mem_writes | 6374 |
| stmts after lifting | 2533 |
| constant-only writes before fold | 1254 |
| constant-only writes after fold  | 1254 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 663 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x103c1ae4313bca29
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x103c1ae4313bdd8b
```

## CSE common sub-expressions

```
    t1 = (v4390 ^ v4388)
    t2 = (v4394 * v4388)
    t3 = (v4405 >> 0x3c)
    t4 = (v4433 >> 0x18)
    t5 = zext<?>(v4444)
    t6 = (v4437 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
    t7 = (v4447 ^ v4401)
    t8 = (v4463 ^ v4461)
    t9 = (v4467 * v4461)
   t10 = (v4478 >> 0x3c)
   t11 = (v4487 >> 0x18)
   t12 = zext<?>(v4498)
   t13 = (v4491 >> (zext<64>(extract<7:0>(v4480)) & 0x3f))
   t14 = (v4454 * v4388)
   t15 = (v4501 ^ v4474)
   t16 = (v4512 * v4461)
   t17 = (v4508 ^ v4519)
   t18 = (v4532 ^ v4530)
   t19 = (v4545 * v4530)
   t20 = (v4556 >> 0x3c)
   t21 = (v4565 >> 0x18)
   t22 = zext<?>(v4580)
   t23 = (v4573 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t24 = (v4590 ^ v4523)
   t25 = (v4583 ^ v4552)
   t26 = (v4610 * v4530)
   t27 = (v4617 ^ v4519)
   t28 = (v4643 ^ v4641)
   t29 = (v4645 * v4641)
   t30 = (v4656 >> 0x3c)
   t31 = (v4665 >> 0x18)
   t32 = zext<?>(v4676)
   t33 = (v4669 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t34 = (v4686 ^ v4621)
   t35 = (v4679 ^ v4652)
   t36 = (v4706 * v4641)
   t37 = (v4732 ^ v4730)
   t38 = (v4736 * v4730)
   t39 = (v4747 >> 0x3c)
   t40 = (v4760 >> 0x1e)
   t41 = zext<?>(v4771)
   t42 = (v4764 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
   t43 = (v4774 ^ v4743)
   t44 = (v4792 ^ v4790)
   t45 = (v4794 * v4790)
   t46 = (v4805 >> 0x3c)
   t47 = (v4814 >> 0x1e)
   t48 = zext<?>(v4825)
   t49 = (v4818 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
   t50 = (v4788 * v4730)
   t51 = (v4828 ^ v4801)
   t52 = (v4839 * v4790)
   t53 = (v4713 ^ v4628)
   t54 = (v4846 ^ v4835)
   t55 = (v4864 ^ v4857)
   t56 = concat(0x0, ((v4878 == 0) ? 0x1 : 0x0))
   t57 = (v4919 ^ v4904)
   t58 = (v4921 * v4904)
   t59 = (v4932 >> 0x3c)
   t60 = (v4941 >> 0x1e)
   t61 = zext<?>(v4959)
   t62 = (v4952 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t63 = (v4962 ^ v4928)
   t64 = (v4969 * v4904)
   t65 = (v4976 ^ v4835)
   t66 = (v4998 ^ v4991)
   t67 = concat(0x0, ((v5012 == 0) ? 0x1 : 0x0))
   t68 = (v5040 ^ v5038)
   t69 = (v5042 * v5038)
   t70 = (v5053 >> 0x3c)
   t71 = (v5062 >> 0x1e)
   t72 = zext<?>(v5073)
   t73 = (v5066 >> (zext<64>(extract<7:0>(v5055)) & 0x3f))
   t74 = (v5076 ^ v5049)
   t75 = (v5083 * v5038)
   t76 = (v5090 ^ v4835)
   t77 = concat(0x0, ((v5123 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, ((v5123 == 0) ? 0x1 : 0x0))
   t79 = (v5157 ^ v5155)
   t80 = (v5161 * v5155)
   t81 = (v5172 >> 0x3c)
   t82 = (v5200 >> 0x20)
   t83 = zext<?>(v5211)
   t84 = (v5204 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t85 = (v5214 ^ v5168)
   t86 = (v5230 ^ v5228)
   t87 = (v5232 * v5228)
   t88 = (v5243 >> 0x3c)
   t89 = (v5252 >> 0x20)
   t90 = zext<?>(v5263)
   t91 = (v5256 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
   t92 = (v5221 * v5155)
   t93 = (v5266 ^ v5239)
   t94 = (v5277 * v5228)
   t95 = (v5273 ^ v5284)
   t96 = concat(0x0, ((v5312 == 1) ? 0x1 : 0x0))
   t97 = (v5318 ^ v5316)
   t98 = (v5331 * v5316)
   t99 = (v5342 >> 0x3c)
  t100 = (v5351 >> 0x20)
  t101 = zext<?>(v5366)
  t102 = (v5359 >> (zext<64>(extract<7:0>(v5344)) & 0x3f))
  t103 = (v5369 ^ v5338)
  t104 = (v5376 * v5316)
  t105 = (v5383 ^ v5295)
  t106 = concat(0xf838ab9e948e76, ((v5413 == 1) ? 0x1 : 0x0))
  t107 = (v5419 ^ v5417)
  t108 = (v5421 * v5417)
  t109 = (v5432 >> 0x3c)
  t110 = (v5441 >> 0x20)
  t111 = zext<?>(v5452)
  t112 = (v5445 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
  t113 = (v5455 ^ v5428)
  t114 = (v5462 * v5417)
  t115 = (v5469 ^ v5295)
  t116 = concat(0x0, ((v5495 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, (0x1 | ((v5012 == 0) ? 0x1 : 0x0)))
  t118 = zext<?>(v5541)
  t119 = concat(extract<63:8>(v5542), (((v5123 == 0) ? 0x1 : 0x0) | v4901))
  t120 = concat(extract<63:8>(v5542), ((((v5123 == 0) ? 0x1 : 0x0) | v4901) | (0x1 | ((v5012 == 0) ? 0x1 : 0x0))))
  t121 = zext<?>(v5558)
  t122 = concat(extract<63:8>(v5559), (((v5495 == 1) ? 0x1 : 0x0) & ((v5413 == 1) ? 0x1 : 0x0)))
  t123 = concat(extract<63:8>(v5559), ((((v5495 == 1) ? 0x1 : 0x0) & ((v5413 == 1) ? 0x1 : 0x0)) & 0x1))
  t124 = zext<?>(v5576)
  t125 = zext<?>(v5579)
  t126 = zext<?>(v5588)
  t127 = (v5580 | v5589)
  t128 = (v5598 * v5591)
  t129 = (v5606 * v5604)
  t130 = extract<127:64>((zext<?>(v5606) * 0x809cf30369e25e18))
  t131 = (v5615 + v5600)
  t132 = (v5627 * v5625)
  t133 = extract<127:64>((zext<?>(v5627) * 0xf1270228c433b0b0))
  t134 = (v5638 * v5591)
  t135 = (v5636 + v5640)
  t136 = (v5654 * v5591)
  t137 = (v5662 * v5660)
  t138 = extract<127:64>((zext<?>(v5662) * 0xe7ee1c3463a8d796))
  t139 = (v5665 + v5656)
  t140 = (v5664 + v5677)
  t141 = ((v5700 + v5669) + zext<?>(v5681))
  t142 = (v5721 + v5634)
  t143 = ((v5744 + v5644) + zext<?>(v5725))
  t144 = (v5765 + v5613)
  t145 = ((v5788 + v5617) + zext<?>(v5769))
  t146 = (v5809 ^ v4850)
  t147 = concat(0x0, ((v5823 == 1) ? 0x1 : 0x0))
  t148 = (v5851 | v4873)
  t149 = concat(extract<63:8>(v5853), ((v5858 == 1) ? 0x1 : 0x0))
  t150 = concat(extract<63:8>(v5853), (((v5858 == 1) ? 0x1 : 0x0) & 0x1))
  t151 = zext<?>(v5870)
  t152 = zext<?>(v5875)
  t153 = concat(0x0, (((v5312 == 1) ? 0x1 : 0x0) & ((v5413 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, ((((v5312 == 1) ? 0x1 : 0x0) & ((v5413 == 1) ? 0x1 : 0x0)) & 0x1))
  t155 = zext<?>(v5911)
  t156 = zext<?>(v5916)
  t157 = (v5818 | v4688)
  t158 = (v5998 | v6005)
  t159 = concat(extract<63:8>(v6007), ((v6012 == 0) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v6007), (((v6012 == 0) ? 0x1 : 0x0) & 0x60))
  t161 = (v6030 | v5876)
  t162 = (v6032 | v5917)
  t163 = zext<?>(v6058)
  t164 = (v6050 | v6059)
  t165 = (v6068 * v6061)
  t166 = (v6074 + v6070)
  t167 = (v6076 * v2057)
  t168 = (v6164 - v6230)
  t169 = (v6248 + v6267)
  t170 = (v6192 + v6288)
  t171 = zext<?>(v6345)
  t172 = zext<?>(v6348)
  t173 = zext<?>(v6356)
  t174 = zext<?>(v6359)
  t175 = (v6367 >> 0x1f)
  t176 = zext<?>(v6376)
  t177 = zext<?>(v6379)
  t178 = zext<?>(v6395)
  t179 = zext<?>(v6406)
  t180 = (v6396 << 0x1f)
  t181 = (v6414 | v6360)
  t182 = (v6428 >> 0x3e)
  t183 = concat(extract<63:8>(v6432), (extract<7:0>(v6432) + zext<?>(v6441)))
  t184 = (v6455 & v6421)
  t185 = zext<?>(v6465)
  t186 = (v6466 << 0x3e)
  t187 = (v6457 | v6468)
  t188 = (v6491 - v6475)
  t189 = concat(0x0, ((v6631 == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (0x1 & ((v6631 == 1) ? 0x1 : 0x0)))
  t191 = (v6659 ^ v6657)
  t192 = (v6661 * v6657)
  t193 = (v6672 >> 0x3c)
  t194 = concat(extract<63:8>(v6668), 0x98)
  t195 = (v6681 >> 0x18)
  t196 = zext<?>(v6694)
  t197 = (v6687 >> (zext<64>(extract<7:0>(v6674)) & 0x3f))
  t198 = zext<?>(v6705)
  t199 = zext<?>(v6710)
  t200 = (v6697 ^ v6683)
  t201 = (v6729 * v6657)
  t202 = (v6736 ^ v4519)
  t203 = (v6740 - v6747)
  t204 = (v6763 + v6755)
  t205 = (v6775 ^ v6773)
  t206 = (v6777 * v6773)
  t207 = (v6788 >> 0x3c)
  t208 = (v6797 >> 0x1e)
  t209 = zext<?>(v6808)
  t210 = (v6801 >> (zext<64>(extract<7:0>(v6790)) & 0x3f))
  t211 = (v6765 * v6711)
  t212 = (v6818 + v6747)
  t213 = (v6811 ^ v6784)
  t214 = (v6830 * v6773)
  t215 = (v6837 ^ v4835)
  t216 = (v6848 - v6822)
  t217 = (v6903 + v6841)
  t218 = (v6841 - v6822)
  t219 = (v6932 - v6860)
  t220 = (v6948 + v6940)
  t221 = (v6962 ^ v6958)
  t222 = (v6964 * v6958)
  t223 = (v6975 >> 0x3c)
  t224 = concat(extract<63:8>(v6913), 0x20)
  t225 = (v6984 >> 0x20)
  t226 = zext<?>(v6995)
  t227 = (v6988 >> (zext<64>(extract<7:0>(v6977)) & 0x3f))
  t228 = (v6998 ^ v6971)
  t229 = (v7005 * v6958)
  t230 = (v7012 ^ v5295)
  t231 = (v6950 * v5876)
  t232 = (v6860 + v7023)
  t233 = (v7027 + v6822)
  t234 = (v6911 + v7016)
  t235 = (v7016 - v6822)
  t236 = (v7056 - v6860)
  t237 = (v7064 - v7023)
  t238 = (v7080 - v7029)
  t239 = (v7072 - v7092)
  t240 = (v7104 + v7096)
  t241 = (v7029 + v6866)
  t242 = (v7114 + v7092)
  t243 = (v7130 + v7122)
  t244 = (v7106 * v7140)
  t245 = (v7132 + v7142)
  t246 = (v7165 * v7167)
  t247 = (v7167 - v6960)
  t248 = (v7238 - v7230)
  t249 = (v7173 - v7252)
  t250 = (v7282 | v5025)
  t251 = (v7293 | v5138)
  t252 = (v7300 | v7284)
  t253 = (v7307 | v7140)
  t254 = (v7332 * v7314)
  t255 = (v7338 + v7334)
  t256 = (v7340 * v7348)
  t257 = -(v7230)
  t258 = (v7365 - v7248)
  t259 = (v7381 - v7248)
  t260 = (v7348 - v7230)
  t261 = (v7397 - v7248)
  t262 = (v7169 - v7230)
  t263 = (v7413 - v7248)
  t264 = (v7248 + v7230)
  t265 = (v7260 * v7439)
  t266 = (v7373 - v7441)
  t267 = (v7389 - v7441)
  t268 = (v7405 - v7441)
  t269 = (v7421 - v7441)
  t270 = (v7437 + v7441)
  t271 = (v7453 - v7485)
  t272 = (v7461 - v7485)
  t273 = (v7469 - v7485)
  t274 = (v7477 + v7485)
  t275 = (v7489 * v5876)
  t276 = (v7497 - v7521)
  t277 = (v7505 - v7521)
  t278 = (v7513 + v7521)
  t279 = (v7533 - v7549)
  t280 = (v7541 + v7549)
  t281 = (v7553 * v7140)
  t282 = (v7561 + v7571)
  t283 = (v7662 * v7314)
  t284 = (v7668 + v7664)
  t285 = (v7670 * v4034)
  t286 = (v7697 * v7140)
  t287 = (v7701 + v7695)
  t288 = (v7748 * v7439)
  t289 = (v7738 - v7758)
  t290 = (v7770 + v7762)
  t291 = (v7786 * v7784)
  t292 = (v7762 - v7780)
  t293 = (v7800 + v7792)
  t294 = (v7802 * v7784)
  t295 = (v7784 | v7756)
  t296 = (v7207 | v7814)
  t297 = (v7838 * v7821)
  t298 = (v7846 + v7836)
  t299 = (v7860 - v7846)
  t300 = (v7850 - v7846)
  t301 = (v7858 + v7878)
  t302 = (v7870 - v7878)
  t303 = (v7890 * v7569)
  t304 = (v7898 + v7882)
  t305 = (v8002 - v8004)
  t306 = (v8018 | v7756)
  t307 = (v8027 + v8029)
  t308 = (v8031 - v8014)
  t309 = (v8039 * v8020)
  t310 = (v8051 * v6164)
  t311 = (v8053 + v8029)
  t312 = (v8057 - v8004)
  t313 = (v8065 - v8014)
  t314 = (v8077 + v8014)
  t315 = (v8085 - v8047)
  t316 = (v8093 + v8047)
  t317 = (v8117 + v8109)
  t318 = (v8101 * v7569)
  t319 = (v8119 + v8127)
  t320 = (v8205 - v7788)
  t321 = (v8215 + v8207)
  t322 = (v8203 + v6876)
  t323 = (v8235 + v8233)
  t324 = (v8217 * v7569)
  t325 = (v8237 + v8245)
  t326 = (v7792 - v7810)
  t327 = (v8305 + v8297)
  t328 = (v8297 - v8315)
  t329 = (v8327 + v8319)
  t330 = (v8329 * v7569)
  t331 = (v8349 + v7758)
  t332 = (v8357 + v7780)
  t333 = (v8365 + v7810)
  t334 = (v8373 + v8315)
  t335 = (v8381 + v8337)
  t336 = (v8397 + v8389)
  t337 = (v8399 + v7146)
  t338 = extract<63:56>(v2048)
  t339 = extract<55:48>(v2048)
  t340 = extract<47:40>(v2048)
  t341 = extract<39:32>(v2048)
  t342 = extract<31:24>(v2048)
  t343 = extract<23:16>(v2048)
  t344 = extract<15:8>(v2048)
  t345 = extract<63:56>(v2050)
  t346 = extract<55:48>(v2050)
  t347 = extract<47:40>(v2050)
  t348 = extract<39:32>(v2050)
  t349 = extract<31:24>(v2050)
  t350 = extract<23:16>(v2050)
  t351 = extract<15:8>(v2050)
  t352 = extract<63:56>(v2054)
  t353 = extract<55:48>(v2054)
  t354 = extract<47:40>(v2054)
  t355 = extract<39:32>(v2054)
  t356 = extract<31:24>(v2054)
  t357 = extract<23:16>(v2054)
  t358 = extract<15:8>(v2054)
  t359 = extract<63:56>(v2058)
  t360 = extract<55:48>(v2058)
  t361 = extract<47:40>(v2058)
  t362 = extract<39:32>(v2058)
  t363 = extract<31:24>(v2058)
  t364 = extract<23:16>(v2058)
  t365 = extract<15:8>(v2058)
  t366 = extract<63:56>(v2056)
  t367 = extract<55:48>(v2056)
  t368 = extract<47:40>(v2056)
  t369 = extract<39:32>(v2056)
  t370 = extract<31:24>(v2056)
  t371 = extract<23:16>(v2056)
  t372 = extract<15:8>(v2056)
  t373 = extract<63:56>(v2051)
  t374 = extract<55:48>(v2051)
  t375 = extract<47:40>(v2051)
  t376 = extract<39:32>(v2051)
  t377 = extract<31:24>(v2051)
  t378 = extract<23:16>(v2051)
  t379 = extract<15:8>(v2051)
  t380 = extract<63:56>(v2053)
  t381 = extract<55:48>(v2053)
  t382 = extract<47:40>(v2053)
  t383 = extract<39:32>(v2053)
  t384 = extract<31:24>(v2053)
  t385 = extract<23:16>(v2053)
  t386 = extract<15:8>(v2053)
  t387 = extract<63:56>(v2055)
  t388 = extract<55:48>(v2055)
  t389 = extract<47:40>(v2055)
  t390 = extract<39:32>(v2055)
  t391 = extract<31:24>(v2055)
  t392 = extract<23:16>(v2055)
  t393 = extract<15:8>(v2055)
  t394 = extract<63:56>(v2057)
  t395 = extract<55:48>(v2057)
  t396 = extract<47:40>(v2057)
  t397 = extract<39:32>(v2057)
  t398 = extract<31:24>(v2057)
  t399 = extract<23:16>(v2057)
  t400 = extract<15:8>(v2057)
  t401 = extract<63:56>(v2403)
  t402 = extract<55:48>(v2403)
  t403 = extract<47:40>(v2403)
  t404 = extract<39:32>(v2403)
  t405 = extract<31:24>(v2403)
  t406 = extract<23:16>(v2403)
  t407 = extract<15:8>(v2403)
  t408 = extract<63:56>(v2059)
  t409 = extract<55:48>(v2059)
  t410 = extract<47:40>(v2059)
  t411 = extract<39:32>(v2059)
  t412 = extract<31:24>(v2059)
  t413 = extract<23:16>(v2059)
  t414 = extract<15:8>(v2059)
  t415 = extract<63:56>(v2049)
  t416 = extract<55:48>(v2049)
  t417 = extract<47:40>(v2049)
  t418 = extract<39:32>(v2049)
  t419 = extract<31:24>(v2049)
  t420 = extract<23:16>(v2049)
  t421 = extract<15:8>(v2049)
  t422 = extract<31:0>(v4407)
  t423 = extract<31:0>(v4480)
  t424 = extract<63:56>(v4465)
  t425 = extract<55:48>(v4465)
  t426 = extract<47:40>(v4465)
  t427 = extract<39:32>(v4465)
  t428 = extract<31:24>(v4465)
  t429 = extract<23:16>(v4465)
  t430 = extract<15:8>(v4465)
  t431 = extract<31:0>(v4558)
  t432 = extract<63:56>(v4592)
  t433 = extract<55:48>(v4592)
  t434 = extract<47:40>(v4592)
  t435 = extract<39:32>(v4592)
  t436 = extract<31:24>(v4592)
  t437 = extract<23:16>(v4592)
  t438 = extract<15:8>(v4592)
  t439 = extract<63:56>(v4519)
  t440 = extract<55:48>(v4519)
  t441 = extract<47:40>(v4519)
  t442 = extract<39:32>(v4519)
  t443 = extract<31:24>(v4519)
  t444 = extract<23:16>(v4519)
  t445 = extract<15:8>(v4519)
  t446 = extract<31:0>(v4658)
  t447 = extract<63:56>(v4688)
  t448 = extract<55:48>(v4688)
  t449 = extract<47:40>(v4688)
  t450 = extract<39:32>(v4688)
  t451 = extract<31:24>(v4688)
  t452 = extract<23:16>(v4688)
  t453 = extract<15:8>(v4688)
  t454 = extract<31:0>(v4749)
  t455 = extract<31:0>(v4807)
  t456 = extract<63:56>(v4873)
  t457 = extract<55:48>(v4873)
  t458 = extract<47:40>(v4873)
  t459 = extract<39:32>(v4873)
  t460 = extract<31:24>(v4873)
  t461 = extract<23:16>(v4873)
  t462 = extract<15:8>(v4873)
  t463 = extract<63:56>(v4734)
  t464 = extract<55:48>(v4734)
  t465 = extract<47:40>(v4734)
  t466 = extract<39:32>(v4734)
  t467 = extract<31:24>(v4734)
  t468 = extract<23:16>(v4734)
  t469 = extract<15:8>(v4734)
  t470 = extract<31:0>(v4934)
  t471 = extract<63:56>(v4835)
  t472 = extract<55:48>(v4835)
  t473 = extract<47:40>(v4835)
  t474 = extract<39:32>(v4835)
  t475 = extract<31:24>(v4835)
  t476 = extract<23:16>(v4835)
  t477 = extract<15:8>(v4835)
  t478 = extract<63:56>(v5007)
  t479 = extract<55:48>(v5007)
  t480 = extract<47:40>(v5007)
  t481 = extract<39:32>(v5007)
  t482 = extract<31:24>(v5007)
  t483 = extract<23:16>(v5007)
  t484 = extract<15:8>(v5007)
  t485 = extract<31:0>(v5055)
  t486 = (v5094 - v5101)
  t487 = extract<31:0>(v5174)
  t488 = extract<31:0>(v5245)
  t489 = (v5288 - v5297)
  t490 = extract<63:56>(v5159)
  t491 = extract<55:48>(v5159)
  t492 = extract<47:40>(v5159)
  t493 = extract<39:32>(v5159)
  t494 = extract<31:24>(v5159)
  t495 = extract<23:16>(v5159)
  t496 = extract<15:8>(v5159)
  t497 = extract<31:0>(v5344)
  t498 = extract<63:56>(v5295)
  t499 = extract<55:48>(v5295)
  t500 = extract<47:40>(v5295)
  t501 = extract<39:32>(v5295)
  t502 = extract<31:24>(v5295)
  t503 = extract<23:16>(v5295)
  t504 = extract<15:8>(v5295)
  t505 = (v5387 - v5405)
  t506 = extract<31:0>(v5434)
  t507 = (v5473 - v5480)
  t508 = extract<31:0>(v5140)
  t509 = extract<31:0>(v5499)
  t510 = ((((v5495 == 1) ? 0x1 : 0x0) & ((v5413 == 1) ? 0x1 : 0x0)) & 0x1)
  t511 = zext<?>(v5575)
  t512 = (v5576 & extract<31:0>(v5314))
  t513 = ((((v5123 == 0) ? 0x1 : 0x0) | v4901) | (0x1 | ((v5012 == 0) ? 0x1 : 0x0)))
  t514 = zext<?>(v5587)
  t515 = extract<63:56>(v5679)
  t516 = extract<55:48>(v5679)
  t517 = extract<47:40>(v5679)
  t518 = extract<39:32>(v5679)
  t519 = extract<31:24>(v5679)
  t520 = extract<23:16>(v5679)
  t521 = extract<15:8>(v5679)
  t522 = extract<63:56>(v5702)
  t523 = extract<55:48>(v5702)
  t524 = extract<47:40>(v5702)
  t525 = extract<39:32>(v5702)
  t526 = extract<31:24>(v5702)
  t527 = extract<23:16>(v5702)
  t528 = extract<15:8>(v5702)
  t529 = extract<63:56>(v5723)
  t530 = extract<55:48>(v5723)
  t531 = extract<47:40>(v5723)
  t532 = extract<39:32>(v5723)
  t533 = extract<31:24>(v5723)
  t534 = extract<23:16>(v5723)
  t535 = extract<15:8>(v5723)
  t536 = extract<63:56>(v5746)
  t537 = extract<55:48>(v5746)
  t538 = extract<47:40>(v5746)
  t539 = extract<39:32>(v5746)
  t540 = extract<31:24>(v5746)
  t541 = extract<23:16>(v5746)
  t542 = extract<15:8>(v5746)
  t543 = extract<63:56>(v5767)
  t544 = extract<55:48>(v5767)
  t545 = extract<47:40>(v5767)
  t546 = extract<39:32>(v5767)
  t547 = extract<31:24>(v5767)
  t548 = extract<23:16>(v5767)
  t549 = extract<15:8>(v5767)
  t550 = extract<63:56>(v5790)
  t551 = extract<55:48>(v5790)
  t552 = extract<47:40>(v5790)
  t553 = extract<39:32>(v5790)
  t554 = extract<31:24>(v5790)
  t555 = extract<23:16>(v5790)
  t556 = extract<15:8>(v5790)
  t557 = (((v5858 == 1) ? 0x1 : 0x0) & 0x1)
  t558 = zext<?>(v5869)
  t559 = (extract<31:0>(v5873) & v5870)
  t560 = extract<63:56>(v5876)
  t561 = extract<55:48>(v5876)
  t562 = extract<47:40>(v5876)
  t563 = extract<39:32>(v5876)
  t564 = extract<31:24>(v5875)
  t565 = extract<23:16>(v5875)
  t566 = extract<15:8>(v5875)
  t567 = ((((v5312 == 1) ? 0x1 : 0x0) & ((v5413 == 1) ? 0x1 : 0x0)) & 0x1)
  t568 = zext<?>(v5910)
  t569 = (extract<31:0>(v5914) & v5911)
  t570 = extract<63:56>(v5917)
  t571 = extract<55:48>(v5917)
  t572 = extract<47:40>(v5917)
  t573 = extract<39:32>(v5917)
  t574 = extract<31:24>(v5916)
  t575 = extract<23:16>(v5916)
  t576 = extract<15:8>(v5916)
  t577 = extract<63:56>(v6032)
  t578 = extract<55:48>(v6032)
  t579 = extract<47:40>(v6032)
  t580 = extract<39:32>(v6032)
  t581 = extract<31:24>(v6032)
  t582 = extract<23:16>(v6032)
  t583 = extract<15:8>(v6032)
  t584 = (((v6012 == 0) ? 0x1 : 0x0) & 0x60)
  t585 = zext<?>(v6057)
  t586 = extract<63:56>(v6084)
  t587 = extract<55:48>(v6084)
  t588 = extract<47:40>(v6084)
  t589 = extract<39:32>(v6084)
  t590 = extract<31:24>(v6084)
  t591 = extract<23:16>(v6084)
  t592 = extract<15:8>(v6084)
  t593 = extract<63:56>(v6112)
  t594 = extract<55:48>(v6112)
  t595 = extract<47:40>(v6112)
  t596 = extract<39:32>(v6112)
  t597 = extract<31:24>(v6112)
  t598 = extract<23:16>(v6112)
  t599 = extract<15:8>(v6112)
  t600 = extract<63:56>(v6138)
  t601 = extract<55:48>(v6138)
  t602 = extract<47:40>(v6138)
  t603 = extract<39:32>(v6138)
  t604 = extract<31:24>(v6138)
  t605 = extract<23:16>(v6138)
  t606 = extract<15:8>(v6138)
  t607 = extract<63:56>(v6164)
  t608 = extract<55:48>(v6164)
  t609 = extract<47:40>(v6164)
  t610 = extract<39:32>(v6164)
  t611 = extract<31:24>(v6164)
  t612 = extract<23:16>(v6164)
  t613 = extract<15:8>(v6164)
  t614 = extract<63:56>(v6248)
  t615 = extract<55:48>(v6248)
  t616 = extract<47:40>(v6248)
  t617 = extract<39:32>(v6248)
  t618 = extract<31:24>(v6248)
  t619 = extract<23:16>(v6248)
  t620 = extract<15:8>(v6248)
  t621 = extract<63:56>(v6307)
  t622 = extract<55:48>(v6307)
  t623 = extract<47:40>(v6307)
  t624 = extract<39:32>(v6307)
  t625 = extract<31:24>(v6307)
  t626 = extract<23:16>(v6307)
  t627 = extract<15:8>(v6307)
  t628 = extract<31:0>(v6343)
  t629 = (v6345 & 0x7fffffff)
  t630 = extract<31:0>((0x18 + v6343))
  t631 = (v6356 & 0x7fffffff)
  t632 = extract<31:0>(v6369)
  t633 = (v6376 & 0x7fffffff)
  t634 = (v6359 - v6348)
  t635 = (extract<31:0>(v6369) + zext<?>(v6389))
  t636 = (v6395 & 0x7fffffff)
  t637 = (v6406 - v6379)
  t638 = (extract<7:0>(v6432) + zext<?>(v6441))
  t639 = zext<?>(v6464)
  t640 = extract<63:56>((v4688 | v6005))
  t641 = extract<55:48>((v4688 | v6005))
  t642 = extract<47:40>((v4688 | v6005))
  t643 = extract<39:32>((v4688 | v6005))
  t644 = extract<31:24>((v4688 | v6005))
  t645 = extract<23:16>((v4688 | v6005))
  t646 = extract<15:8>((v4688 | v6005))
  t647 = (v4688 | v6005)
  t648 = extract<31:0>(v6674)
  t649 = (0x1 & ((v6631 == 1) ? 0x1 : 0x0))
  t650 = zext<?>(v6704)
  t651 = (extract<31:0>(v6708) & v6705)
  t652 = extract<63:56>(v6711)
  t653 = extract<55:48>(v6711)
  t654 = extract<47:40>(v6711)
  t655 = extract<39:32>(v6711)
  t656 = extract<31:24>(v6710)
  t657 = extract<23:16>(v6710)
  t658 = extract<15:8>(v6710)
  t659 = extract<31:0>(v6790)
  t660 = extract<63:56>(v6913)
  t661 = extract<55:48>(v6913)
  t662 = extract<47:40>(v6913)
  t663 = extract<39:32>(v6913)
  t664 = extract<31:24>(v6913)
  t665 = extract<23:16>(v6913)
  t666 = extract<15:8>(v6913)
  t667 = extract<31:0>(v6977)
  t668 = extract<63:56>(v7037)
  t669 = extract<55:48>(v7037)
  t670 = extract<47:40>(v7037)
  t671 = extract<39:32>(v7037)
  t672 = extract<31:24>(v7037)
  t673 = extract<23:16>(v7037)
  t674 = extract<15:8>(v7037)
  t675 = extract<63:56>(v7146)
  t676 = extract<55:48>(v7146)
  t677 = extract<47:40>(v7146)
  t678 = extract<39:32>(v7146)
  t679 = extract<31:24>(v7146)
  t680 = extract<23:16>(v7146)
  t681 = extract<15:8>(v7146)
  t682 = extract<63:56>(v7314)
  t683 = extract<55:48>(v7314)
  t684 = extract<47:40>(v7314)
  t685 = extract<39:32>(v7314)
  t686 = extract<31:24>(v7314)
  t687 = extract<23:16>(v7314)
  t688 = extract<15:8>(v7314)
  t689 = extract<63:56>(v7350)
  t690 = extract<55:48>(v7350)
  t691 = extract<47:40>(v7350)
  t692 = extract<39:32>(v7350)
  t693 = extract<31:24>(v7350)
  t694 = extract<23:16>(v7350)
  t695 = extract<15:8>(v7350)
  t696 = extract<63:56>(v7585)
  t697 = extract<55:48>(v7585)
  t698 = extract<47:40>(v7585)
  t699 = extract<39:32>(v7585)
  t700 = extract<31:24>(v7585)
  t701 = extract<23:16>(v7585)
  t702 = extract<15:8>(v7585)
  t703 = extract<63:56>(v7575)
  t704 = extract<55:48>(v7575)
  t705 = extract<47:40>(v7575)
  t706 = extract<39:32>(v7575)
  t707 = extract<31:24>(v7575)
  t708 = extract<23:16>(v7575)
  t709 = extract<15:8>(v7575)
  t710 = extract<63:56>(v7678)
  t711 = extract<55:48>(v7678)
  t712 = extract<47:40>(v7678)
  t713 = extract<39:32>(v7678)
  t714 = extract<31:24>(v7678)
  t715 = extract<23:16>(v7678)
  t716 = extract<15:8>(v7678)
  t717 = extract<63:56>(v7705)
  t718 = extract<55:48>(v7705)
  t719 = extract<47:40>(v7705)
  t720 = extract<39:32>(v7705)
  t721 = extract<31:24>(v7705)
  t722 = extract<23:16>(v7705)
  t723 = extract<15:8>(v7705)
  t724 = extract<63:56>(v7902)
  t725 = extract<55:48>(v7902)
  t726 = extract<47:40>(v7902)
  t727 = extract<39:32>(v7902)
  t728 = extract<31:24>(v7902)
  t729 = extract<23:16>(v7902)
  t730 = extract<15:8>(v7902)
  t731 = extract<63:56>(v7923)
  t732 = extract<55:48>(v7923)
  t733 = extract<47:40>(v7923)
  t734 = extract<39:32>(v7923)
  t735 = extract<31:24>(v7923)
  t736 = extract<23:16>(v7923)
  t737 = extract<15:8>(v7923)
  t738 = extract<63:56>(v7936)
  t739 = extract<55:48>(v7936)
  t740 = extract<47:40>(v7936)
  t741 = extract<39:32>(v7936)
  t742 = extract<31:24>(v7936)
  t743 = extract<23:16>(v7936)
  t744 = extract<15:8>(v7936)
  t745 = extract<63:56>(v8131)
  t746 = extract<55:48>(v8131)
  t747 = extract<47:40>(v8131)
  t748 = extract<39:32>(v8131)
  t749 = extract<31:24>(v8131)
  t750 = extract<23:16>(v8131)
  t751 = extract<15:8>(v8131)
  t752 = extract<63:56>(v8249)
  t753 = extract<55:48>(v8249)
  t754 = extract<47:40>(v8249)
  t755 = extract<39:32>(v8249)
  t756 = extract<31:24>(v8249)
  t757 = extract<23:16>(v8249)
  t758 = extract<15:8>(v8249)
  t759 = extract<7:0>(v8475)
  t760 = (0x2 * extract<7:0>(v8475))
  t761 = (0x3 * extract<7:0>(v8475))
  t762 = (0x4 * extract<7:0>(v8475))
  t763 = (0x5 * extract<7:0>(v8475))
  t764 = (0x6 * extract<7:0>(v8475))
  t765 = (0x7 * extract<7:0>(v8475))
  t766 = (0x8 * extract<7:0>(v8475))
  t767 = (0x9 * extract<7:0>(v8475))
  t768 = (0xa * extract<7:0>(v8475))
  t769 = (0xb * extract<7:0>(v8475))
  t770 = (0xc * extract<7:0>(v8475))
  t771 = (0xd * extract<7:0>(v8475))
  t772 = (0xe * extract<7:0>(v8475))
  t773 = (0xf * extract<7:0>(v8475))
  t774 = (0x10 * extract<7:0>(v8475))
  t775 = (0x11 * extract<7:0>(v8475))
  t776 = (0x12 * extract<7:0>(v8475))
  t777 = (0x13 * extract<7:0>(v8475))
  t778 = (0x14 * extract<7:0>(v8475))
  t779 = (0x15 * extract<7:0>(v8475))
  t780 = (0x16 * extract<7:0>(v8475))
  t781 = (0x17 * extract<7:0>(v8475))
  t782 = (0x18 * extract<7:0>(v8475))
  t783 = (0x19 * extract<7:0>(v8475))
  t784 = (0x1a * extract<7:0>(v8475))
  t785 = (0x1b * extract<7:0>(v8475))
  t786 = (0x1c * extract<7:0>(v8475))
  t787 = (0x1d * extract<7:0>(v8475))
  t788 = (0x1e * extract<7:0>(v8475))
  t789 = (0x1f * extract<7:0>(v8475))
  t790 = (0x20 * extract<7:0>(v8475))
  t791 = (0x21 * extract<7:0>(v8475))
  t792 = (0x22 * extract<7:0>(v8475))
  t793 = (0x23 * extract<7:0>(v8475))
  t794 = (0x24 * extract<7:0>(v8475))
  t795 = (0x25 * extract<7:0>(v8475))
  t796 = (0x26 * extract<7:0>(v8475))
  t797 = (0x27 * extract<7:0>(v8475))
  t798 = (0x28 * extract<7:0>(v8475))
  t799 = (0x29 * extract<7:0>(v8475))
  t800 = (0x2a * extract<7:0>(v8475))
  t801 = (0x2b * extract<7:0>(v8475))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416a67ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cea0c0: mov rbp, rsp
    rbp = v2770;

    // 0x140cea0ca: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140cea0d9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140cea133: imul r8, rdi
    r8 = v2879;

    // 0x140cea182: imul rcx, rdi
    rcx = v2979;

    // 0x140cea1c1: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140cea1c9: imul rdx, rdi
    rdx = v3059;

    // 0x140cea1e7: mov rsi, rax
    rsi = v3067;

    // 0x140cea202: mov rax, rsi
    rax = v3130;

    // 0x140cea208: mov rdi, rax
    rdi = v3141;

    // 0x140cea20b: mov r8, rdx
    r8 = v3142;

    // 0x140cea218: mov rax, rcx
    rax = v3123;

    // 0x140cea222: add rax, rdi
    rax = v3146;

    // 0x140cea253: mov r8, rax
    r8 = v3161;

    // 0x140cea25a: mov rsi, rax
    rsi = v3161;

    // 0x140cea29f: mov r10, rax
    r10 = v3161;

    // 0x140cea317: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140cea33e: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3067;

    // 0x140cea345: mov rbx, r13
    rbx = v3602;

    // 0x140cea34b: mov r11, r13
    r11 = v3602;

    // 0x140cea35c: mov rcx, rdx
    rcx = v3629;

    // 0x140cea36a: mov r9, r10
    r9 = v3642;

    // 0x140cea378: add r9, rdi
    r9 = v3655;

    // 0x140cea37b: mov r8, r9
    r8 = v3659;

    // 0x140cea37e: add r9, rcx
    r9 = v3635;

    // 0x140cea38e: add r14, r14
    r14 = v3679;

    // 0x140cea39b: add rcx, r9
    rcx = v3694;

    // 0x140cea39e: mov rsi, rcx
    rsi = v3696;

    // 0x140cea3a1: sub rcx, r14
    rcx = v3696;

    // 0x140cea3aa: mov r14, r13
    r14 = v3602;

    // 0x140cea3d3: imul rax, qword ptr [rbp - 0x50]
    rax = v3592;

    // 0x140cea3e8: mov r11, r9
    r11 = v3669;

    // 0x140cea3fb: mov r14, r10
    r14 = v3794;

    // 0x140cea459: imul r14, qword ptr [rbp - 0x10]
    r14 = v3989;

    // 0x140cea474: mov rsi, rax
    rsi = v4028;

    // 0x140cea477: mov r9, rax
    r9 = v4028;

    // 0x140cea481: mov rax, rsi
    rax = v4043;

    // 0x140cea488: mov r11, qword ptr [rbp - 0x58]
    r11 = v2805;

    // 0x140cea495: mov rdi, rsi
    rdi = v4043;

    // 0x140cea4a5: mov r10, rdi
    r10 = v4095;

    // 0x140cea4b2: mov r8, r9
    r8 = v4034;

    // 0x140cea4bc: mov rax, r8
    rax = v4115;

    // 0x140cea4c3: mov rsi, r8
    rsi = v4115;

    // 0x140cea4e8: mov rdi, r9
    rdi = v4034;

    // 0x140cea4f9: mov rax, rdi
    rax = v4192;

    // 0x140cea500: mov r8, rdi
    r8 = v4192;

    // 0x140cea54a: mov rdi, r9
    rdi = v4034;

    // 0x140cea554: mov rax, rdi
    rax = v4303;

    // 0x140cea55b: mov r8, rdi
    r8 = v4303;

    // 0x140cea590: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140cea5a2: mov rdi, rax
    rdi = v4386;

    // 0x140cea5a5: mov r9, rax
    r9 = v4386;

    // 0x140cea5a8: xor rdi, rsi
    rdi = t1;

    // 0x140cea5ab: imul rdi, rsi
    rdi = t2;

    // 0x140cea5af: mov rax, rdi
    rax = v4401;

    // 0x140cea5b2: shr rax, 0x3c
    rax = t3;

    // 0x140cea5b6: mov r10, r11
    r10 = v4056;

    // 0x140cea5c2: mov rdx, rdi
    rdx = v4401;

    // 0x140cea5c7: shr rdx, cl
    rdx = t4;

    // 0x140cea5ca: mov ecx, eax
    rcx = t5;

    // 0x140cea5cc: shr rdx, cl
    rdx = t6;

    // 0x140cea5cf: xor rdx, rdi
    rdx = t7;

    // 0x140cea5dc: mov r8, r9
    r8 = v4392;

    // 0x140cea5df: mov r11, r9
    r11 = v4392;

    // 0x140cea5e2: xor r8, rdi
    r8 = t8;

    // 0x140cea5e5: imul r8, rdi
    r8 = t9;

    // 0x140cea5e9: mov rax, r8
    rax = v4474;

    // 0x140cea5ec: shr rax, 0x3c
    rax = t10;

    // 0x140cea5f0: mov r9, r8
    r9 = v4474;

    // 0x140cea5f5: shr r9, cl
    r9 = t11;

    // 0x140cea5f8: mov ecx, eax
    rcx = t12;

    // 0x140cea5fa: shr r9, cl
    r9 = t13;

    // 0x140cea5fd: imul rdx, rsi
    rdx = t14;

    // 0x140cea601: xor r9, r8
    r9 = t15;

    // 0x140cea604: imul r9, rdi
    r9 = t16;

    // 0x140cea608: xor rdx, r9
    rdx = t17;

    // 0x140cea615: mov r8, r11
    r8 = v4465;

    // 0x140cea61f: xor r8, rdi
    r8 = t18;

    // 0x140cea622: imul r8, rdi
    r8 = t19;

    // 0x140cea626: mov rax, r8
    rax = v4552;

    // 0x140cea629: shr rax, 0x3c
    rax = t20;

    // 0x140cea62d: mov rsi, r8
    rsi = v4552;

    // 0x140cea635: shr rsi, cl
    rsi = t21;

    // 0x140cea638: mov ecx, eax
    rcx = t22;

    // 0x140cea63a: shr rsi, cl
    rsi = t23;

    // 0x140cea647: xor rax, rdx
    rax = t24;

    // 0x140cea651: xor rsi, r8
    rsi = t25;

    // 0x140cea654: imul rsi, rdi
    rsi = t26;

    // 0x140cea658: xor rsi, r9
    rsi = t27;

    // 0x140cea65b: mov r8, r9
    r8 = v4519;

    // 0x140cea66f: mov rdi, r11
    rdi = v4465;

    // 0x140cea672: xor rdi, rdx
    rdi = t28;

    // 0x140cea675: imul rdi, rdx
    rdi = t29;

    // 0x140cea679: mov rax, rdi
    rax = v4652;

    // 0x140cea67c: shr rax, 0x3c
    rax = t30;

    // 0x140cea680: mov r13, rdi
    r13 = v4652;

    // 0x140cea685: shr r13, cl
    r13 = t31;

    // 0x140cea688: mov ecx, eax
    rcx = t32;

    // 0x140cea68a: shr r13, cl
    r13 = t33;

    // 0x140cea697: xor rax, rsi
    rax = t34;

    // 0x140cea69e: xor r13, rdi
    r13 = t35;

    // 0x140cea6a1: imul r13, rdx
    r13 = t36;

    // 0x140cea6a5: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140cea6be: mov rsi, rax
    rsi = v4717;

    // 0x140cea6c1: mov r14, rax
    r14 = v4717;

    // 0x140cea6c4: xor rsi, rdx
    rsi = t37;

    // 0x140cea6c7: imul rsi, rdx
    rsi = t38;

    // 0x140cea6cb: mov rax, rsi
    rax = v4743;

    // 0x140cea6ce: shr rax, 0x3c
    rax = t39;

    // 0x140cea6d6: mov r9, r10
    r9 = v4414;

    // 0x140cea6d9: mov rdi, rsi
    rdi = v4743;

    // 0x140cea6de: shr rdi, cl
    rdi = t40;

    // 0x140cea6e1: mov ecx, eax
    rcx = t41;

    // 0x140cea6e3: shr rdi, cl
    rdi = t42;

    // 0x140cea6e6: xor rdi, rsi
    rdi = t43;

    // 0x140cea6e9: mov r10, rdi
    r10 = v4781;

    // 0x140cea6f6: mov rdi, r14
    rdi = v4734;

    // 0x140cea6f9: xor rdi, rsi
    rdi = t44;

    // 0x140cea6fc: imul rdi, rsi
    rdi = t45;

    // 0x140cea700: mov rax, rdi
    rax = v4801;

    // 0x140cea703: shr rax, 0x3c
    rax = t46;

    // 0x140cea707: mov r11, rdi
    r11 = v4801;

    // 0x140cea70c: shr r11, cl
    r11 = t47;

    // 0x140cea70f: mov ecx, eax
    rcx = t48;

    // 0x140cea711: shr r11, cl
    r11 = t49;

    // 0x140cea714: imul r10, rdx
    r10 = t50;

    // 0x140cea718: xor r11, rdi
    r11 = t51;

    // 0x140cea71b: imul r11, rsi
    r11 = t52;

    // 0x140cea71f: xor r13, r8
    r13 = t53;

    // 0x140cea722: xor r11, r10
    r11 = t54;

    // 0x140cea731: xor rcx, r11
    rcx = t55;

    // 0x140cea738: setne al
    rax = t56;

    // 0x140cea749: mov r8, r14
    r8 = v4734;

    // 0x140cea753: mov rsi, r14
    rsi = v4734;

    // 0x140cea756: xor rsi, rdx
    rsi = t57;

    // 0x140cea759: imul rsi, rdx
    rsi = t58;

    // 0x140cea75d: mov rax, rsi
    rax = v4928;

    // 0x140cea760: shr rax, 0x3c
    rax = t59;

    // 0x140cea764: mov rdi, rsi
    rdi = v4928;

    // 0x140cea76f: shr rdi, cl
    rdi = t60;

    // 0x140cea772: mov ecx, eax
    rcx = t61;

    // 0x140cea774: shr rdi, cl
    rdi = t62;

    // 0x140cea777: xor rdi, rsi
    rdi = t63;

    // 0x140cea77a: imul rdi, rdx
    rdi = t64;

    // 0x140cea785: xor rdi, r10
    rdi = t65;

    // 0x140cea795: xor rcx, rdi
    rcx = t66;

    // 0x140cea79c: setne r14b
    r14 = t67;

    // 0x140cea7b1: mov rsi, r8
    rsi = v4906;

    // 0x140cea7b4: xor rsi, rdx
    rsi = t68;

    // 0x140cea7b7: imul rsi, rdx
    rsi = t69;

    // 0x140cea7bb: mov rax, rsi
    rax = v5049;

    // 0x140cea7be: shr rax, 0x3c
    rax = t70;

    // 0x140cea7c2: mov rdi, rsi
    rdi = v5049;

    // 0x140cea7c7: shr rdi, cl
    rdi = t71;

    // 0x140cea7ca: mov ecx, eax
    rcx = t72;

    // 0x140cea7cc: shr rdi, cl
    rdi = t73;

    // 0x140cea7cf: xor rdi, rsi
    rdi = t74;

    // 0x140cea7d2: imul rdi, rdx
    rdi = t75;

    // 0x140cea7d6: xor rdi, r10
    rdi = t76;

    // 0x140cea7ea: sete cl
    rcx = t77;

    // 0x140cea7f1: setne dl
    rdx = t78;

    // 0x140cea7f4: mov r15, rdx
    r15 = v5138;

    // 0x140cea7fe: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140cea810: mov rdi, rax
    rdi = v5153;

    // 0x140cea813: mov rbx, rax
    rbx = v5153;

    // 0x140cea816: xor rdi, r10
    rdi = t79;

    // 0x140cea819: imul rdi, r10
    rdi = t80;

    // 0x140cea81d: mov rax, rdi
    rax = v5168;

    // 0x140cea820: shr rax, 0x3c
    rax = t81;

    // 0x140cea824: mov r12, r9
    r12 = v4758;

    // 0x140cea830: mov rsi, rdi
    rsi = v5168;

    // 0x140cea835: shr rsi, cl
    rsi = t82;

    // 0x140cea838: mov ecx, eax
    rcx = t83;

    // 0x140cea83a: shr rsi, cl
    rsi = t84;

    // 0x140cea83d: xor rsi, rdi
    rsi = t85;

    // 0x140cea84a: mov rax, rbx
    rax = v5159;

    // 0x140cea84d: xor rax, r8
    rax = t86;

    // 0x140cea850: imul rax, r8
    rax = t87;

    // 0x140cea854: mov rdi, rax
    rdi = v5239;

    // 0x140cea857: shr rdi, 0x3c
    rdi = t88;

    // 0x140cea85b: mov r11, rax
    r11 = v5239;

    // 0x140cea860: shr r11, cl
    r11 = t89;

    // 0x140cea863: mov ecx, edi
    rcx = t90;

    // 0x140cea865: shr r11, cl
    r11 = t91;

    // 0x140cea868: imul rsi, r10
    rsi = t92;

    // 0x140cea86c: xor r11, rax
    r11 = t93;

    // 0x140cea86f: imul r11, r8
    r11 = t94;

    // 0x140cea873: xor rsi, r11
    rsi = t95;

    // 0x140cea876: mov r10, r11
    r10 = v5284;

    // 0x140cea888: sete dil
    rdi = t96;

    // 0x140cea896: mov rsi, rbx
    rsi = v5159;

    // 0x140cea8a0: xor rsi, r8
    rsi = t97;

    // 0x140cea8a3: imul rsi, r8
    rsi = t98;

    // 0x140cea8a7: mov rax, rsi
    rax = v5338;

    // 0x140cea8aa: shr rax, 0x3c
    rax = t99;

    // 0x140cea8ae: mov r11, rsi
    r11 = v5338;

    // 0x140cea8b6: shr r11, cl
    r11 = t100;

    // 0x140cea8b9: mov ecx, eax
    rcx = t101;

    // 0x140cea8bb: shr r11, cl
    r11 = t102;

    // 0x140cea8be: xor r11, rsi
    r11 = t103;

    // 0x140cea8c1: imul r11, r8
    r11 = t104;

    // 0x140cea8c5: xor r11, r10
    r11 = t105;

    // 0x140cea8dc: sete r9b
    r9 = t106;

    // 0x140cea8ea: mov rsi, rbx
    rsi = v5159;

    // 0x140cea8ed: xor rsi, r8
    rsi = t107;

    // 0x140cea8f0: imul rsi, r8
    rsi = t108;

    // 0x140cea8f4: mov rax, rsi
    rax = v5428;

    // 0x140cea8f7: shr rax, 0x3c
    rax = t109;

    // 0x140cea8fb: mov r11, rsi
    r11 = v5428;

    // 0x140cea900: shr r11, cl
    r11 = t110;

    // 0x140cea903: mov ecx, eax
    rcx = t111;

    // 0x140cea905: shr r11, cl
    r11 = t112;

    // 0x140cea908: xor r11, rsi
    r11 = t113;

    // 0x140cea90b: imul r11, r8
    r11 = t114;

    // 0x140cea90f: xor r11, r10
    r11 = t115;

    // 0x140cea921: sete cl
    rcx = t116;

    // 0x140cea924: mov rsi, rcx
    rsi = v5497;

    // 0x140cea92e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3008;

    // 0x140cea934: mov r8, r12
    r8 = v5181;

    // 0x140cea93f: or al, r14b
    rax = t117;

    // 0x140cea942: mov ecx, r15d
    rcx = t118;

    // 0x140cea945: or cl, byte ptr [rbp - 0x48]
    rcx = t119;

    // 0x140cea948: or cl, al
    rcx = t120;

    // 0x140cea94a: mov eax, esi
    rax = t121;

    // 0x140cea94c: and al, r9b
    rax = t122;

    // 0x140cea94f: and al, dl
    rax = t123;

    // 0x140cea951: movzx esi, al
    rsi = t124;

    // 0x140cea954: and esi, edi
    rsi = t125;

    // 0x140cea956: movzx eax, cl
    rax = t126;

    // 0x140cea959: or rsi, rax
    rsi = t127;

    // 0x140cea966: imul r14, rsi
    r14 = t128;

    // 0x140cea974: mov rax, rsi
    rax = v5591;

    // 0x140cea977: mul rcx
    rax = t129;
    rdx = t130;

    // 0x140cea97a: mov r11, rax
    r11 = v5608;

    // 0x140cea97d: mov rcx, rdx
    rcx = v5609;

    // 0x140cea980: add rcx, r14
    rcx = t131;

    // 0x140cea98d: mov rax, rsi
    rax = v5591;

    // 0x140cea990: mul rdx
    rax = t132;
    rdx = t133;

    // 0x140cea993: mov r15, rax
    r15 = v5629;

    // 0x140cea996: mov r14, rdx
    r14 = v5630;

    // 0x140cea9a3: imul rax, rsi
    rax = t134;

    // 0x140cea9a7: add r14, rax
    r14 = t135;

    // 0x140cea9aa: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x140cea9bb: imul r12, rsi
    r12 = t136;

    // 0x140cea9c9: mov rax, rsi
    rax = v5591;

    // 0x140cea9cc: mul rdx
    rax = t137;
    rdx = t138;

    // 0x140cea9cf: add rdx, r12
    rdx = t139;

    // 0x140cea9dc: add rax, rsi
    rax = t140;

    // 0x140cea9df: mov r12, rax
    r12 = v5679;

    // 0x140cea9f3: adc rax, rdx
    rax = t141;

    // 0x140ceaa07: add rax, r15
    rax = t142;

    // 0x140ceaa0a: mov r15, rax
    r15 = v5723;

    // 0x140ceaa1e: adc rax, r14
    rax = t143;

    // 0x140ceaa32: add rax, r11
    rax = t144;

    // 0x140ceaa35: mov r14, rax
    r14 = v5767;

    // 0x140ceaa49: adc rax, rcx
    rax = t145;

    // 0x140ceaa5f: xor rcx, r13
    rcx = t146;

    // 0x140ceaa62: sete al
    rax = t147;

    // 0x140ceaa6c: mov rax, r8
    rax = v5516;

    // 0x140ceaa71: mov r8, qword ptr [rbp - 0x40]
    r8 = v2938;

    // 0x140ceaa78: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5007;

    // 0x140ceaa7c: or rsi, qword ptr [rbp - 0x28]
    rsi = t148;

    // 0x140ceaa80: sete sil
    rsi = t149;

    // 0x140ceaa84: and sil, r8b
    rsi = t150;

    // 0x140ceaa87: movzx esi, sil
    rsi = t151;

    // 0x140ceaa8b: mov r8, qword ptr [rbp - 0x18]
    r8 = v5125;

    // 0x140ceaa8f: and r8d, esi
    r8 = t152;

    // 0x140ceaa96: and dil, r9b
    rdi = t153;

    // 0x140ceaa99: mov r11, qword ptr [rbp - 0x10]
    r11 = v3008;

    // 0x140ceaa9d: and dil, r11b
    rdi = t154;

    // 0x140ceaaa0: movzx esi, dil
    rsi = t155;

    // 0x140ceaaa4: mov r9, qword ptr [rbp - 0x98]
    r9 = v5497;

    // 0x140ceaaab: and r9d, esi
    r9 = t156;

    // 0x140ceaad7: or rbx, rdi
    rbx = v5969;

    // 0x140ceaae0: or rcx, qword ptr [rbp - 0x30]
    rcx = t157;

    // 0x140ceaae4: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4592;

    // 0x140ceaaeb: or rcx, r14
    rcx = t158;

    // 0x140ceaaee: setne cl
    rcx = t159;

    // 0x140ceaaf1: or cl, dl
    rcx = t159;

    // 0x140ceaaf3: and cl, sil
    rcx = t160;

    // 0x140ceaaf6: mov rdx, rbx
    rdx = v5982;

    // 0x140ceaaf9: or rdx, r8
    rdx = t161;

    // 0x140ceab00: or rdx, r9
    rdx = t162;

    // 0x140ceab03: movzx ecx, cl
    rcx = t163;

    // 0x140ceab06: or rdx, rcx
    rdx = t164;

    // 0x140ceab13: imul rcx, rdx
    rcx = t165;

    // 0x140ceab21: add rdx, rcx
    rdx = t166;

    // 0x140ceab24: imul rdx, qword ptr [r10 + 0x120]
    rdx = t167;

    // 0x140ceab33: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x140ceab3a: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x140ceab50: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x140ceab69: mov rdi, qword ptr [r10 + 0x170]
    rdi = v2049;

    // 0x140ceab8c: mov r9, qword ptr [r10 + 0x150]
    r9 = v2403;

    // 0x140ceaba4: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3089;

    // 0x140ceabab: mov r10, qword ptr [rbp - 0x70]
    r10 = v4009;

    // 0x140ceabd2: sub rdi, rcx
    rdi = t168;

    // 0x140ceabe6: lea rcx, [rdi + rdx]
    rcx = t169;

    // 0x140ceabea: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4368;

    // 0x140ceabf9: sub rdx, rcx
    rdx = v6267;

    // 0x140ceac03: add r9, rdx
    r9 = t170;

    // 0x140ceac1d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4734;

    // 0x140ceac24: mov esi, r8d
    rsi = t171;

    // 0x140ceac27: and esi, edx
    rsi = t172;

    // 0x140ceac29: lea edi, [r8 + 0x18]
    rdi = t173;

    // 0x140ceac2d: and edi, edx
    rdi = t174;

    // 0x140ceac2f: mov rcx, r8
    rcx = v6343;

    // 0x140ceac32: shr rcx, 0x1f
    rcx = t175;

    // 0x140ceac36: mov ebx, ecx
    rbx = t176;

    // 0x140ceac38: and ebx, edx
    rbx = t177;

    // 0x140ceac3c: adc ecx, 0
    rcx = t178;

    // 0x140ceac3f: mov esi, ecx
    rsi = t178;

    // 0x140ceac41: and esi, edx
    rsi = t179;

    // 0x140ceac43: shl rcx, 0x1f
    rcx = t180;

    // 0x140ceac47: or rcx, rdi
    rcx = t181;

    // 0x140ceac4a: mov rdx, r8
    rdx = v6343;

    // 0x140ceac4d: mov r10, r8
    r10 = v6343;

    // 0x140ceac50: shr rdx, 0x3e
    rdx = t182;

    // 0x140ceac56: adc dl, 0
    rdx = t183;

    // 0x140ceac63: and rdi, rcx
    rdi = t184;

    // 0x140ceac66: movzx ecx, dl
    rcx = t185;

    // 0x140ceac69: shl rcx, 0x3e
    rcx = t186;

    // 0x140ceac6d: or rdi, rcx
    rdi = t187;

    // 0x140ceac70: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2908;

    // 0x140ceac74: or rcx, r11
    rcx = v5901;

    // 0x140ceac7e: sub r11, rdi
    r11 = t188;

    // 0x140ceac81: imul r11, rcx
    r11 = v6493;

    // 0x140ceac8f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4034;

    // 0x140ceac9d: mov rdx, r8
    rdx = v6516;

    // 0x140ceaca4: mov r9, r8
    r9 = v6516;

    // 0x140ceacd2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2847;

    // 0x140ceace2: sub rsi, r8
    rsi = v6601;

    // 0x140ceace5: imul rsi, rax
    rsi = v6603;

    // 0x140ceace9: mov rbx, rax
    rbx = v6594;

    // 0x140ceacf8: sete cl
    rcx = t189;

    // 0x140ceacfb: and dl, cl
    rdx = t190;

    // 0x140ceacfd: mov rax, rdx
    rax = v6648;

    // 0x140cead0a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4465;

    // 0x140cead11: xor rcx, rdi
    rcx = t191;

    // 0x140cead14: imul rcx, rdi
    rcx = t192;

    // 0x140cead18: mov rdx, rcx
    rdx = v6668;

    // 0x140cead1b: shr rdx, 0x3c
    rdx = t193;

    // 0x140cead1f: mov r11, rcx
    r11 = v6668;

    // 0x140cead22: mov r9, rcx
    r9 = v6668;

    // 0x140cead25: mov cl, byte ptr [rbp - 1]
    rcx = t194;

    // 0x140cead28: shr r11, cl
    r11 = t195;

    // 0x140cead2b: mov ecx, edx
    rcx = t196;

    // 0x140cead2d: shr r11, cl
    r11 = t197;

    // 0x140cead30: movzx ecx, al
    rcx = t198;

    // 0x140cead33: mov rax, qword ptr [rbp - 0x90]
    rax = v5825;

    // 0x140cead3a: and eax, ecx
    rax = t199;

    // 0x140cead43: xor r11, r9
    r11 = t200;

    // 0x140cead46: imul r11, rdi
    r11 = t201;

    // 0x140cead4a: xor r11, qword ptr [rbp - 0xd8]
    r11 = t202;

    // 0x140cead51: add rsi, r8
    rsi = v6611;

    // 0x140cead54: sub r11, rsi
    r11 = t203;

    // 0x140cead61: add r8, r11
    r8 = t204;

    // 0x140cead6e: mov r11, r10
    r11 = v6430;

    // 0x140cead71: xor r11, rdi
    r11 = t205;

    // 0x140cead74: imul r11, rdi
    r11 = t206;

    // 0x140cead78: mov rdx, r11
    rdx = v6784;

    // 0x140cead7b: shr rdx, 0x3c
    rdx = t207;

    // 0x140cead7f: mov r10, r11
    r10 = v6784;

    // 0x140cead88: shr r10, cl
    r10 = t208;

    // 0x140cead8b: mov ecx, edx
    rcx = t209;

    // 0x140cead8d: shr r10, cl
    r10 = t210;

    // 0x140cead90: imul r8, rax
    r8 = t211;

    // 0x140cead94: add r8, rsi
    r8 = t212;

    // 0x140cead97: xor r10, r11
    r10 = t213;

    // 0x140cead9a: imul r10, rdi
    r10 = t214;

    // 0x140cead9e: xor r10, qword ptr [rbp - 0xd0]
    r10 = t215;

    // 0x140ceadaf: sub r15, r8
    r15 = t216;

    // 0x140ceadb2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5969;

    // 0x140ceadb6: imul r15, rdi
    r15 = v6850;

    // 0x140ceadc4: mov rax, qword ptr [rbp - 0x38]
    rax = v6099;

    // 0x140ceadcb: imul rcx, rdi
    rcx = v6868;

    // 0x140ceadd3: mov rdx, rax
    rdx = v6866;

    // 0x140ceade6: mov r14, rdx
    r14 = v6893;

    // 0x140ceade9: add rcx, r10
    rcx = t217;

    // 0x140ceadf0: sub r10, r8
    r10 = t218;

    // 0x140ceadf3: sub r10, r15
    r10 = t219;

    // 0x140ceae00: add rsi, r10
    rsi = t220;

    // 0x140ceae0d: mov r12, qword ptr [rbp - 0x158]
    r12 = v5159;

    // 0x140ceae14: mov r10, r12
    r10 = v6960;

    // 0x140ceae17: xor r10, r9
    r10 = t221;

    // 0x140ceae1a: imul r10, r9
    r10 = t222;

    // 0x140ceae1e: mov rdx, r10
    rdx = v6971;

    // 0x140ceae21: shr rdx, 0x3c
    rdx = t223;

    // 0x140ceae25: mov r11, r10
    r11 = v6971;

    // 0x140ceae28: mov cl, byte ptr [rbp - 0x78]
    rcx = t224;

    // 0x140ceae2b: shr r11, cl
    r11 = t225;

    // 0x140ceae2e: mov ecx, edx
    rcx = t226;

    // 0x140ceae30: shr r11, cl
    r11 = t227;

    // 0x140ceae33: xor r11, r10
    r11 = t228;

    // 0x140ceae36: imul r11, r9
    r11 = t229;

    // 0x140ceae3a: xor r11, qword ptr [rbp - 0x148]
    r11 = t230;

    // 0x140ceae41: imul rsi, qword ptr [rbp - 0x18]
    rsi = t231;

    // 0x140ceae46: lea rcx, [r15 + rsi]
    rcx = t232;

    // 0x140ceae4a: add rcx, r8
    rcx = t233;

    // 0x140ceae4d: add r14, r11
    r14 = t234;

    // 0x140ceae54: sub r11, r8
    r11 = t235;

    // 0x140ceae57: sub r11, r15
    r11 = t236;

    // 0x140ceae5a: sub r11, rsi
    r11 = t237;

    // 0x140ceae67: sub rdx, rcx
    rdx = t238;

    // 0x140ceae6a: mov r9, qword ptr [rbp - 0x40]
    r9 = v5956;

    // 0x140ceae6e: imul rdx, r9
    rdx = v7082;

    // 0x140ceae72: sub r11, rdx
    r11 = t239;

    // 0x140ceae7f: add rsi, r11
    rsi = t240;

    // 0x140ceae82: add rcx, rax
    rcx = t241;

    // 0x140ceae85: add rcx, rdx
    rcx = t242;

    // 0x140ceae92: add rax, rcx
    rax = t243;

    // 0x140ceae95: mov r14, qword ptr [rbp - 0x98]
    r14 = v5917;

    // 0x140ceae9c: imul rsi, r14
    rsi = t244;

    // 0x140ceaea0: add rax, rsi
    rax = t245;

    // 0x140ceaeb1: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6112;

    // 0x140ceaeb8: imul rcx, rdx
    rcx = t246;

    // 0x140ceaebc: sub rdx, r12
    rdx = t247;

    // 0x140ceaebf: mov rax, rbx
    rax = v6615;

    // 0x140ceaec6: mov r10, rbx
    r10 = v6615;

    // 0x140ceaecc: mov r15, rdi
    r15 = v6858;

    // 0x140ceaecf: mov rsi, r13
    rsi = v6271;

    // 0x140ceaed2: or r10, r13
    r10 = v7196;

    // 0x140ceaef5: add r12, rsi
    r12 = v6960;

    // 0x140ceaef8: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6138;

    // 0x140ceaeff: sub rbx, r12
    rbx = t248;

    // 0x140ceaf02: imul rbx, rax
    rbx = v7240;

    // 0x140ceaf06: add rsi, rbx
    rsi = v7248;

    // 0x140ceaf09: sub rdx, rsi
    rdx = t249;

    // 0x140ceaf16: mov rax, qword ptr [rbp - 0x30]
    rax = v6633;

    // 0x140ceaf2c: mov rax, qword ptr [rbp - 0x48]
    rax = v4891;

    // 0x140ceaf30: or rax, qword ptr [rbp - 0x188]
    rax = t250;

    // 0x140ceaf37: mov r11, qword ptr [rbp - 0x20]
    r11 = v2908;

    // 0x140ceaf3b: or r11, r9
    r11 = v7090;

    // 0x140ceaf3e: or r11, qword ptr [rbp - 0x190]
    r11 = t251;

    // 0x140ceaf45: or r11, rax
    r11 = t252;

    // 0x140ceaf48: or r11, r14
    r11 = t253;

    // 0x140ceaf59: imul rax, r11
    rax = t254;

    // 0x140ceaf67: add r11, rax
    r11 = t255;

    // 0x140ceaf6a: mov rax, qword ptr [rbp - 0xb0]
    rax = v4734;

    // 0x140ceaf71: imul r11, rax
    r11 = t256;

    // 0x140ceaf79: sub r13, r12
    r13 = t257;

    // 0x140ceaf7c: sub r13, rbx
    r13 = t258;

    // 0x140ceaf7f: sub rsi, r12
    rsi = t257;

    // 0x140ceaf82: sub rsi, rbx
    rsi = t259;

    // 0x140ceaf85: sub rax, r12
    rax = t260;

    // 0x140ceaf88: sub rax, rbx
    rax = t261;

    // 0x140ceaf8b: sub rcx, r12
    rcx = t262;

    // 0x140ceaf8e: sub rcx, rbx
    rcx = t263;

    // 0x140ceaf91: add rbx, r12
    rbx = t264;

    // 0x140ceaf94: mov r11, rbx
    r11 = v7429;

    // 0x140ceaf97: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6711;

    // 0x140ceaf9e: imul rdx, rbx
    rdx = t265;

    // 0x140ceafa2: sub r13, rdx
    r13 = t266;

    // 0x140ceafa5: sub rsi, rdx
    rsi = t267;

    // 0x140ceafa8: sub rax, rdx
    rax = t268;

    // 0x140ceafab: sub rcx, rdx
    rcx = t269;

    // 0x140ceafae: add r11, rdx
    r11 = t270;

    // 0x140ceafb1: imul r13, r15
    r13 = v7445;

    // 0x140ceafb5: sub rsi, r13
    rsi = t271;

    // 0x140ceafb8: sub rax, r13
    rax = t272;

    // 0x140ceafbb: sub rcx, r13
    rcx = t273;

    // 0x140ceafbe: add r11, r13
    r11 = t274;

    // 0x140ceafc1: imul rsi, qword ptr [rbp - 0x18]
    rsi = t275;

    // 0x140ceafc6: sub rax, rsi
    rax = t276;

    // 0x140ceafc9: sub rcx, rsi
    rcx = t277;

    // 0x140ceafcc: add r11, rsi
    r11 = t278;

    // 0x140ceafcf: imul rax, r9
    rax = v7525;

    // 0x140ceafd3: sub rcx, rax
    rcx = t279;

    // 0x140ceafd6: add r11, rax
    r11 = t280;

    // 0x140ceafd9: mov r12, r14
    r12 = v7140;

    // 0x140ceafdc: imul rcx, r14
    rcx = t281;

    // 0x140ceafe0: add r11, rcx
    r11 = t282;

    // 0x140ceafe3: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2673;

    // 0x140ceafea: mov rax, qword ptr [rbp - 0x10]
    rax = v7146;

    // 0x140ceaff5: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5790;

    // 0x140ceaffc: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6125;

    // 0x140ceb007: mov rax, qword ptr [rbp - 0x108]
    rax = v5767;

    // 0x140ceb011: add rdx, rcx
    rdx = v7613;

    // 0x140ceb014: add rdx, qword ptr [rbp - 0x110]
    rdx = v5941;

    // 0x140ceb02d: imul rax, qword ptr [rbp - 0x20]
    rax = t283;

    // 0x140ceb03c: add rcx, rax
    rcx = t284;

    // 0x140ceb03f: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t285;

    // 0x140ceb055: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v2792;

    // 0x140ceb060: imul rax, r14
    rax = t286;

    // 0x140ceb064: add rax, rcx
    rax = t287;

    // 0x140ceb078: add r14, r8
    r14 = v7724;

    // 0x140ceb07b: imul r14, qword ptr [rbp - 0x58]
    r14 = v7726;

    // 0x140ceb090: mov r15, rbx
    r15 = v7439;

    // 0x140ceb093: imul r13, rbx
    r13 = t288;

    // 0x140ceb097: sub r8, r13
    r8 = t289;

    // 0x140ceb0a4: add rsi, r8
    rsi = t290;

    // 0x140ceb0a7: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7772;

    // 0x140ceb0ac: mov rax, qword ptr [rbp - 0x18]
    rax = v5876;

    // 0x140ceb0b0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6913;

    // 0x140ceb0b4: imul rbx, rax
    rbx = t291;

    // 0x140ceb0b8: sub r8, rsi
    r8 = t292;

    // 0x140ceb0c5: add rcx, r8
    rcx = t293;

    // 0x140ceb0c8: imul rcx, rax
    rcx = t294;

    // 0x140ceb0cc: or rax, r15
    rax = t295;

    // 0x140ceb0cf: or r10, rax
    r10 = t296;

    // 0x140ceb0dc: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3067;

    // 0x140ceb0e7: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3545;

    // 0x140ceb0f1: imul rdx, r10
    rdx = t297;

    // 0x140ceb0f8: lea r10, [rdx + r11]
    r10 = t298;

    // 0x140ceb0fc: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v3970;

    // 0x140ceb103: sub r11, rdx
    r11 = t299;

    // 0x140ceb106: sub rax, rdx
    rax = t300;

    // 0x140ceb109: imul r11, r9
    r11 = v7862;

    // 0x140ceb10d: add r10, r11
    r10 = t301;

    // 0x140ceb110: sub rax, r11
    rax = t302;

    // 0x140ceb113: imul rax, r12
    rax = t303;

    // 0x140ceb117: add rax, r10
    rax = t304;

    // 0x140ceb11a: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2673;

    // 0x140ceb128: mov rax, qword ptr [rbp - 0x170]
    rax = v6084;

    // 0x140ceb136: mov rax, qword ptr [rbp - 0x48]
    rax = v7350;

    // 0x140ceb141: mov r9, qword ptr [rbp - 0x198]
    r9 = v5746;

    // 0x140ceb148: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6151;

    // 0x140ceb153: mov rax, qword ptr [rbp - 0x118]
    rax = v5723;

    // 0x140ceb15d: add rdx, r9
    rdx = v7953;

    // 0x140ceb160: add rdx, qword ptr [rbp - 0x138]
    rdx = v6213;

    // 0x140ceb175: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6307;

    // 0x140ceb17c: mov r10, qword ptr [rbp - 0x130]
    r10 = v6230;

    // 0x140ceb183: sub rdx, r10
    rdx = t305;

    // 0x140ceb186: imul rdx, qword ptr [rbp - 0x58]
    rdx = v8006;

    // 0x140ceb18b: mov rax, qword ptr [rbp - 0x80]
    rax = v6032;

    // 0x140ceb18f: or rax, r15
    rax = t306;

    // 0x140ceb192: mov r9, qword ptr [rbp - 0x140]
    r9 = v6248;

    // 0x140ceb199: mov r15, qword ptr [rbp - 0x128]
    r15 = v6288;

    // 0x140ceb1a0: add r9, r15
    r9 = t307;

    // 0x140ceb1a3: sub r9, rdx
    r9 = t308;

    // 0x140ceb1a6: imul r9, rax
    r9 = t309;

    // 0x140ceb1b4: imul rax, qword ptr [rbp - 0x150]
    rax = t310;

    // 0x140ceb1bc: add rax, r15
    rax = t311;

    // 0x140ceb1bf: sub rax, r10
    rax = t312;

    // 0x140ceb1c2: mov r15, r10
    r15 = v8004;

    // 0x140ceb1c5: mov r10, qword ptr [rbp - 0x70]
    r10 = v6273;

    // 0x140ceb1c9: add r10, r15
    r10 = v8073;

    // 0x140ceb1cc: sub rax, rdx
    rax = t313;

    // 0x140ceb1cf: add r10, rdx
    r10 = t314;

    // 0x140ceb1d2: sub rax, r9
    rax = t315;

    // 0x140ceb1d5: add r10, r9
    r10 = t316;

    // 0x140ceb1e2: add rdx, r10
    rdx = t317;

    // 0x140ceb1e5: imul rax, r12
    rax = t318;

    // 0x140ceb1e9: add rdx, rax
    rdx = t319;

    // 0x140ceb1f3: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v5702;

    // 0x140ceb1fa: mov rdx, qword ptr [rbp - 0x180]
    rdx = v6177;

    // 0x140ceb205: mov rax, qword ptr [rbp - 0x160]
    rax = v5679;

    // 0x140ceb20f: add rdx, r10
    rdx = v8154;

    // 0x140ceb212: add rdx, qword ptr [rbp - 0x88]
    rdx = v6326;

    // 0x140ceb227: mov rdx, rbx
    rdx = v7788;

    // 0x140ceb22a: mov r10, qword ptr [rbp - 0x78]
    r10 = v7037;

    // 0x140ceb22e: sub r10, rbx
    r10 = t320;

    // 0x140ceb23b: add rax, r10
    rax = t321;

    // 0x140ceb23e: add rdx, qword ptr [rbp - 0x50]
    rdx = t322;

    // 0x140ceb242: mov r10, rdx
    r10 = v8225;

    // 0x140ceb24f: add rdx, r10
    rdx = t323;

    // 0x140ceb252: imul rax, r12
    rax = t324;

    // 0x140ceb256: add rdx, rax
    rdx = t325;

    // 0x140ceb279: sub r8, rcx
    r8 = t326;

    // 0x140ceb286: add rax, r8
    rax = t327;

    // 0x140ceb289: imul rax, qword ptr [rbp - 0x40]
    rax = v8307;

    // 0x140ceb28e: sub r8, rax
    r8 = t328;

    // 0x140ceb29b: add rdx, r8
    rdx = t329;

    // 0x140ceb29e: imul rdx, r12
    rdx = t330;

    // 0x140ceb2a2: add rdi, qword ptr [rbp - 0x1b8]
    rdi = v3561;

    // 0x140ceb2ac: add rdi, r13
    rdi = t331;

    // 0x140ceb2af: add rdi, rsi
    rdi = t332;

    // 0x140ceb2b2: add rdi, rcx
    rdi = t333;

    // 0x140ceb2b5: add rdi, rax
    rdi = t334;

    // 0x140ceb2b8: add rdi, rdx
    rdi = t335;

    // 0x140ceb2c5: add rax, rdi
    rax = t336;

    // 0x140ceb2c8: add rax, qword ptr [rbp - 0x10]
    rax = t337;

    // 0x140ceb2cc: mov r12, r11
    r12 = v7910;

    // 0x140ceb2d6: pop rbp
    rbp = v2057;

    // 0x1404096da: mov rsp, r12
    rsp = v8415;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7575;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7678;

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
    rax = v7902;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7923;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7936;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8131;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404096ea: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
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
    *(uint8_t*)0x7fff001fee97 = t352;
    *(uint8_t*)0x7fff001fee96 = t353;
    *(uint8_t*)0x7fff001fee95 = t354;
    *(uint8_t*)0x7fff001fee94 = t355;
    *(uint8_t*)0x7fff001fee93 = t356;
    *(uint8_t*)0x7fff001fee92 = t357;
    *(uint8_t*)0x7fff001fee91 = t358;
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
    *(uint8_t*)0x7fff001feecf = t359;
    *(uint8_t*)0x7fff001feece = t360;
    *(uint8_t*)0x7fff001feecd = t361;
    *(uint8_t*)0x7fff001feecc = t362;
    *(uint8_t*)0x7fff001feecb = t363;
    *(uint8_t*)0x7fff001feeca = t364;
    *(uint8_t*)0x7fff001feec9 = t365;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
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
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t380;
    *(uint8_t*)0x7fff001fef3e = t381;
    *(uint8_t*)0x7fff001fef3d = t382;
    *(uint8_t*)0x7fff001fef3c = t383;
    *(uint8_t*)0x7fff001fef3b = t384;
    *(uint8_t*)0x7fff001fef3a = t385;
    *(uint8_t*)0x7fff001fef39 = t386;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t387;
    *(uint8_t*)0x7fff001fef46 = t388;
    *(uint8_t*)0x7fff001fef45 = t389;
    *(uint8_t*)0x7fff001fef44 = t390;
    *(uint8_t*)0x7fff001fef43 = t391;
    *(uint8_t*)0x7fff001fef42 = t392;
    *(uint8_t*)0x7fff001fef41 = t393;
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
    *(uint8_t*)0x7fff001fef67 = t394;
    *(uint8_t*)0x7fff001fef66 = t395;
    *(uint8_t*)0x7fff001fef65 = t396;
    *(uint8_t*)0x7fff001fef64 = t397;
    *(uint8_t*)0x7fff001fef63 = t398;
    *(uint8_t*)0x7fff001fef62 = t399;
    *(uint8_t*)0x7fff001fef61 = t400;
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
    *(uint8_t*)0x7fff001fef97 = t401;
    *(uint8_t*)0x7fff001fef96 = t402;
    *(uint8_t*)0x7fff001fef95 = t403;
    *(uint8_t*)0x7fff001fef94 = t404;
    *(uint8_t*)0x7fff001fef93 = t405;
    *(uint8_t*)0x7fff001fef92 = t406;
    *(uint8_t*)0x7fff001fef91 = t407;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14040f541: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416a67df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416a67f0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cea0bf: push rbp
    *(uint8_t*)0x7fff001fee37 = t394;
    *(uint8_t*)0x7fff001fee36 = t395;
    *(uint8_t*)0x7fff001fee35 = t396;
    *(uint8_t*)0x7fff001fee34 = t397;
    *(uint8_t*)0x7fff001fee33 = t398;
    *(uint8_t*)0x7fff001fee32 = t399;
    *(uint8_t*)0x7fff001fee31 = t400;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cea0d2: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf0;
    *(uint64_t*)0x7fff001fec70 = v2792;

    // 0x140cea0f8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaff5afc1cdb92b6f;

    // 0x140cea10b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaff5afc1cdb92b70;

    // 0x140cea112: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2847;

    // 0x140cea143: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x460279012ae9424d;

    // 0x140cea14a: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2908;

    // 0x140cea15a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x460279012ae9424e;

    // 0x140cea161: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2938;

    // 0x140cea192: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbc6eb103b8bb4a6;

    // 0x140cea199: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3008;

    // 0x140cea1aa: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x140cea1d6: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3089;

    // 0x140cea1ea: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3067;

    // 0x140cea269: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea271: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea2b5: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea2be: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea2d3: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea2e0: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea31f: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v3561;

    // 0x140cea404: cmp rdi, r8
    *(bytes<0>*)<sym> = v3655;

    // 0x140cea40a: cmp r10, r8
    *(bytes<0>*)<sym> = v3794;

    // 0x140cea425: cmp rsi, r11
    *(bytes<0>*)<sym> = v3812;

    // 0x140cea42e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea442: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8f = 0xd2;
    *(uint8_t*)0x7fff001fec8e = 0x39;
    *(uint8_t*)0x7fff001fec8d = 0x8a;
    *(uint8_t*)0x7fff001fec8c = 0x20;
    *(uint8_t*)0x7fff001fec8b = 0xef;
    *(uint8_t*)0x7fff001fec8a = 0x73;
    *(uint8_t*)0x7fff001fec89 = 0xa1;
    *(uint64_t*)0x7fff001fec88 = v3545;

    // 0x140cea44c: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x3e;
    *(uint8_t*)0x7fff001fec86 = 0x2;
    *(uint8_t*)0x7fff001fec85 = 0x90;
    *(uint8_t*)0x7fff001fec84 = 0xc3;
    *(uint8_t*)0x7fff001fec83 = 0x41;
    *(uint8_t*)0x7fff001fec82 = 0xc8;
    *(uint8_t*)0x7fff001fec81 = 0x28;
    *(uint64_t*)0x7fff001fec80 = v3970;

    // 0x140cea461: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v4009;

    // 0x140cea4eb: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v4034;

    // 0x140cea527: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4148;

    // 0x140cea57c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe2dc5b4f0602dd79;

    // 0x140cea589: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4368;

    // 0x140cea5ca: mov ecx, eax
    *(bytes<0>*)<sym> = t422;

    // 0x140cea5f8: mov ecx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x140cea618: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t424;
    *(uint8_t*)0x7fff001fed4e = t425;
    *(uint8_t*)0x7fff001fed4d = t426;
    *(uint8_t*)0x7fff001fed4c = t427;
    *(uint8_t*)0x7fff001fed4b = t428;
    *(uint8_t*)0x7fff001fed4a = t429;
    *(uint8_t*)0x7fff001fed49 = t430;
    *(uint64_t*)0x7fff001fed48 = v4465;

    // 0x140cea632: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x98;

    // 0x140cea638: mov ecx, eax
    *(bytes<0>*)<sym> = t431;

    // 0x140cea64a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t432;
    *(uint8_t*)0x7fff001fed6e = t433;
    *(uint8_t*)0x7fff001fed6d = t434;
    *(uint8_t*)0x7fff001fed6c = t435;
    *(uint8_t*)0x7fff001fed6b = t436;
    *(uint8_t*)0x7fff001fed6a = t437;
    *(uint8_t*)0x7fff001fed69 = t438;
    *(uint64_t*)0x7fff001fed68 = v4592;

    // 0x140cea65e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t439;
    *(uint8_t*)0x7fff001fed5e = t440;
    *(uint8_t*)0x7fff001fed5d = t441;
    *(uint8_t*)0x7fff001fed5c = t442;
    *(uint8_t*)0x7fff001fed5b = t443;
    *(uint8_t*)0x7fff001fed5a = t444;
    *(uint8_t*)0x7fff001fed59 = t445;
    *(uint64_t*)0x7fff001fed58 = v4519;

    // 0x140cea688: mov ecx, eax
    *(bytes<0>*)<sym> = t446;

    // 0x140cea69a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t447;
    *(uint8_t*)0x7fff001fee06 = t448;
    *(uint8_t*)0x7fff001fee05 = t449;
    *(uint8_t*)0x7fff001fee04 = t450;
    *(uint8_t*)0x7fff001fee03 = t451;
    *(uint8_t*)0x7fff001fee02 = t452;
    *(uint8_t*)0x7fff001fee01 = t453;
    *(uint64_t*)0x7fff001fee00 = v4688;

    // 0x140cea6ad: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140cea6e1: mov ecx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x140cea70f: mov ecx, eax
    *(bytes<0>*)<sym> = t455;

    // 0x140cea734: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t456;
    *(uint8_t*)0x7fff001fee0e = t457;
    *(uint8_t*)0x7fff001fee0d = t458;
    *(uint8_t*)0x7fff001fee0c = t459;
    *(uint8_t*)0x7fff001fee0b = t460;
    *(uint8_t*)0x7fff001fee0a = t461;
    *(uint8_t*)0x7fff001fee09 = t462;
    *(uint64_t*)0x7fff001fee08 = v4873;

    // 0x140cea73b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4891;

    // 0x140cea74c: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t463;
    *(uint8_t*)0x7fff001fed86 = t464;
    *(uint8_t*)0x7fff001fed85 = t465;
    *(uint8_t*)0x7fff001fed84 = t466;
    *(uint8_t*)0x7fff001fed83 = t467;
    *(uint8_t*)0x7fff001fed82 = t468;
    *(uint8_t*)0x7fff001fed81 = t469;
    *(uint64_t*)0x7fff001fed80 = v4734;

    // 0x140cea767: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = 0x94;
    *(uint8_t*)0x7fff001fed8e = 0x8e;
    *(uint8_t*)0x7fff001fed8d = 0x77;
    *(uint8_t*)0x7fff001fed8c = 0x1e;
    *(uint32_t*)0x7fff001fed8c = 0x948e771e;

    // 0x140cea772: mov ecx, eax
    *(bytes<0>*)<sym> = t470;

    // 0x140cea77e: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t471;
    *(uint8_t*)0x7fff001fed66 = t472;
    *(uint8_t*)0x7fff001fed65 = t473;
    *(uint8_t*)0x7fff001fed64 = t474;
    *(uint8_t*)0x7fff001fed63 = t475;
    *(uint8_t*)0x7fff001fed62 = t476;
    *(uint8_t*)0x7fff001fed61 = t477;
    *(uint64_t*)0x7fff001fed60 = v4835;

    // 0x140cea798: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t478;
    *(uint8_t*)0x7fff001fedb6 = t479;
    *(uint8_t*)0x7fff001fedb5 = t480;
    *(uint8_t*)0x7fff001fedb4 = t481;
    *(uint8_t*)0x7fff001fedb3 = t482;
    *(uint8_t*)0x7fff001fedb2 = t483;
    *(uint8_t*)0x7fff001fedb1 = t484;
    *(uint64_t*)0x7fff001fedb0 = v5007;

    // 0x140cea7a0: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5025;

    // 0x140cea7ca: mov ecx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x140cea7e7: cmp rdi, rax
    *(bytes<0>*)<sym> = t486;

    // 0x140cea7ed: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5125;

    // 0x140cea7f7: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5138;

    // 0x140cea838: mov ecx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x140cea863: mov ecx, edi
    *(bytes<0>*)<sym> = t488;

    // 0x140cea885: cmp rsi, rax
    *(bytes<0>*)<sym> = t489;

    // 0x140cea899: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t490;
    *(uint8_t*)0x7fff001fecde = t491;
    *(uint8_t*)0x7fff001fecdd = t492;
    *(uint8_t*)0x7fff001fecdc = t493;
    *(uint8_t*)0x7fff001fecdb = t494;
    *(uint8_t*)0x7fff001fecda = t495;
    *(uint8_t*)0x7fff001fecd9 = t496;
    *(uint64_t*)0x7fff001fecd8 = v5159;

    // 0x140cea8b9: mov ecx, eax
    *(bytes<0>*)<sym> = t497;

    // 0x140cea8c8: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t498;
    *(uint8_t*)0x7fff001fecee = t499;
    *(uint8_t*)0x7fff001feced = t500;
    *(uint8_t*)0x7fff001fecec = t501;
    *(uint8_t*)0x7fff001feceb = t502;
    *(uint8_t*)0x7fff001fecea = t503;
    *(uint8_t*)0x7fff001fece9 = t504;
    *(uint64_t*)0x7fff001fece8 = v5295;

    // 0x140cea8d9: cmp r11, rax
    *(bytes<0>*)<sym> = t505;

    // 0x140cea903: mov ecx, eax
    *(bytes<0>*)<sym> = t506;

    // 0x140cea91e: cmp r11, rax
    *(bytes<0>*)<sym> = t507;

    // 0x140cea927: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5497;

    // 0x140cea942: mov ecx, r15d
    *(bytes<0>*)<sym> = t508;

    // 0x140cea94a: mov eax, esi
    *(bytes<0>*)<sym> = t509;

    // 0x140cea951: movzx esi, al
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x140cea954: and esi, edi
    *(bytes<0>*)<sym> = t512;

    // 0x140cea956: movzx eax, cl
    *(bytes<0>*)<sym> = t513;
    *(bytes<0>*)<sym> = t514;

    // 0x140cea9e2: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t515;
    *(uint8_t*)0x7fff001fecd6 = t516;
    *(uint8_t*)0x7fff001fecd5 = t517;
    *(uint8_t*)0x7fff001fecd4 = t518;
    *(uint8_t*)0x7fff001fecd3 = t519;
    *(uint8_t*)0x7fff001fecd2 = t520;
    *(uint8_t*)0x7fff001fecd1 = t521;
    *(uint64_t*)0x7fff001fecd0 = v5679;

    // 0x140cea9f6: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t522;
    *(uint8_t*)0x7fff001fec96 = t523;
    *(uint8_t*)0x7fff001fec95 = t524;
    *(uint8_t*)0x7fff001fec94 = t525;
    *(uint8_t*)0x7fff001fec93 = t526;
    *(uint8_t*)0x7fff001fec92 = t527;
    *(uint8_t*)0x7fff001fec91 = t528;
    *(uint64_t*)0x7fff001fec90 = v5702;

    // 0x140ceaa0d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t529;
    *(uint8_t*)0x7fff001fed1e = t530;
    *(uint8_t*)0x7fff001fed1d = t531;
    *(uint8_t*)0x7fff001fed1c = t532;
    *(uint8_t*)0x7fff001fed1b = t533;
    *(uint8_t*)0x7fff001fed1a = t534;
    *(uint8_t*)0x7fff001fed19 = t535;
    *(uint64_t*)0x7fff001fed18 = v5723;

    // 0x140ceaa21: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t536;
    *(uint8_t*)0x7fff001fec9e = t537;
    *(uint8_t*)0x7fff001fec9d = t538;
    *(uint8_t*)0x7fff001fec9c = t539;
    *(uint8_t*)0x7fff001fec9b = t540;
    *(uint8_t*)0x7fff001fec9a = t541;
    *(uint8_t*)0x7fff001fec99 = t542;
    *(uint64_t*)0x7fff001fec98 = v5746;

    // 0x140ceaa38: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t543;
    *(uint8_t*)0x7fff001fed2e = t544;
    *(uint8_t*)0x7fff001fed2d = t545;
    *(uint8_t*)0x7fff001fed2c = t546;
    *(uint8_t*)0x7fff001fed2b = t547;
    *(uint8_t*)0x7fff001fed2a = t548;
    *(uint8_t*)0x7fff001fed29 = t549;
    *(uint64_t*)0x7fff001fed28 = v5767;

    // 0x140ceaa4c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t550;
    *(uint8_t*)0x7fff001fecbe = t551;
    *(uint8_t*)0x7fff001fecbd = t552;
    *(uint8_t*)0x7fff001fecbc = t553;
    *(uint8_t*)0x7fff001fecbb = t554;
    *(uint8_t*)0x7fff001fecba = t555;
    *(uint8_t*)0x7fff001fecb9 = t556;
    *(uint64_t*)0x7fff001fecb8 = v5790;

    // 0x140ceaa65: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5825;

    // 0x140ceaa87: movzx esi, sil
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x140ceaa8f: and r8d, esi
    *(bytes<0>*)<sym> = t559;

    // 0x140ceaa92: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t560;
    *(uint8_t*)0x7fff001fee1e = t561;
    *(uint8_t*)0x7fff001fee1d = t562;
    *(uint8_t*)0x7fff001fee1c = t563;
    *(uint8_t*)0x7fff001fee1b = t564;
    *(uint8_t*)0x7fff001fee1a = t565;
    *(uint8_t*)0x7fff001fee19 = t566;
    *(uint64_t*)0x7fff001fee18 = v5876;

    // 0x140ceaaa0: movzx esi, dil
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x140ceaaab: and r9d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x140ceaaae: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t570;
    *(uint8_t*)0x7fff001fed9e = t571;
    *(uint8_t*)0x7fff001fed9d = t572;
    *(uint8_t*)0x7fff001fed9c = t573;
    *(uint8_t*)0x7fff001fed9b = t574;
    *(uint8_t*)0x7fff001fed9a = t575;
    *(uint8_t*)0x7fff001fed99 = t576;
    *(uint64_t*)0x7fff001fed98 = v5917;

    // 0x140ceaac2: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5941;

    // 0x140ceaacc: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5956;

    // 0x140ceaad3: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5969;

    // 0x140ceaafc: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t577;
    *(uint8_t*)0x7fff001fedb6 = t578;
    *(uint8_t*)0x7fff001fedb5 = t579;
    *(uint8_t*)0x7fff001fedb4 = t580;
    *(uint8_t*)0x7fff001fedb3 = t581;
    *(uint8_t*)0x7fff001fedb2 = t582;
    *(uint8_t*)0x7fff001fedb1 = t583;
    *(uint64_t*)0x7fff001fedb0 = v6032;

    // 0x140ceab03: movzx ecx, cl
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x140ceab2c: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t586;
    *(uint8_t*)0x7fff001fecc6 = t587;
    *(uint8_t*)0x7fff001fecc5 = t588;
    *(uint8_t*)0x7fff001fecc4 = t589;
    *(uint8_t*)0x7fff001fecc3 = t590;
    *(uint8_t*)0x7fff001fecc2 = t591;
    *(uint8_t*)0x7fff001fecc1 = t592;
    *(uint64_t*)0x7fff001fecc0 = v6084;

    // 0x140ceab36: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x97;
    *(uint8_t*)0x7fff001fedfe = 0xcd;
    *(uint8_t*)0x7fff001fedfd = 0x65;
    *(uint8_t*)0x7fff001fedfc = 0x20;
    *(uint8_t*)0x7fff001fedfb = 0xb4;
    *(uint8_t*)0x7fff001fedfa = 0xfa;
    *(uint8_t*)0x7fff001fedf9 = 0x3;
    *(uint64_t*)0x7fff001fedf8 = v6099;

    // 0x140ceab3e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t593;
    *(uint8_t*)0x7fff001fed46 = t594;
    *(uint8_t*)0x7fff001fed45 = t595;
    *(uint8_t*)0x7fff001fed44 = t596;
    *(uint8_t*)0x7fff001fed43 = t597;
    *(uint8_t*)0x7fff001fed42 = t598;
    *(uint8_t*)0x7fff001fed41 = t599;
    *(uint64_t*)0x7fff001fed40 = v6112;

    // 0x140ceab49: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6125;

    // 0x140ceab54: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t600;
    *(uint8_t*)0x7fff001fed3e = t601;
    *(uint8_t*)0x7fff001fed3d = t602;
    *(uint8_t*)0x7fff001fed3c = t603;
    *(uint8_t*)0x7fff001fed3b = t604;
    *(uint8_t*)0x7fff001fed3a = t605;
    *(uint8_t*)0x7fff001fed39 = t606;
    *(uint64_t*)0x7fff001fed38 = v6138;

    // 0x140ceab62: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6151;

    // 0x140ceab70: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t607;
    *(uint8_t*)0x7fff001fece6 = t608;
    *(uint8_t*)0x7fff001fece5 = t609;
    *(uint8_t*)0x7fff001fece4 = t610;
    *(uint8_t*)0x7fff001fece3 = t611;
    *(uint8_t*)0x7fff001fece2 = t612;
    *(uint8_t*)0x7fff001fece1 = t613;
    *(uint64_t*)0x7fff001fece0 = v6164;

    // 0x140ceab7e: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6177;

    // 0x140ceabaf: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001ff00f = 0x10;
    *(uint8_t*)0x7fff001ff00e = 0x3c;
    *(uint8_t*)0x7fff001ff00d = 0x1a;
    *(uint8_t*)0x7fff001ff00c = 0xe4;
    *(uint8_t*)0x7fff001ff00b = 0x31;
    *(uint8_t*)0x7fff001ff00a = 0x3b;
    *(uint8_t*)0x7fff001ff009 = 0xca;
    *(uint64_t*)0x7fff001ff008 = v6200;

    // 0x140ceabb7: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6213;

    // 0x140ceabcb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x99;
    *(uint8_t*)0x7fff001fed06 = 0x26;
    *(uint8_t*)0x7fff001fed05 = 0x3a;
    *(uint8_t*)0x7fff001fed04 = 0x93;
    *(uint8_t*)0x7fff001fed03 = 0x90;
    *(uint8_t*)0x7fff001fed02 = 0xe4;
    *(uint8_t*)0x7fff001fed01 = 0xa8;
    *(uint64_t*)0x7fff001fed00 = v6230;

    // 0x140ceabd5: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t614;
    *(uint8_t*)0x7fff001fecf6 = t615;
    *(uint8_t*)0x7fff001fecf5 = t616;
    *(uint8_t*)0x7fff001fecf4 = t617;
    *(uint8_t*)0x7fff001fecf3 = t618;
    *(uint8_t*)0x7fff001fecf2 = t619;
    *(uint8_t*)0x7fff001fecf1 = t620;
    *(uint64_t*)0x7fff001fecf0 = v6248;

    // 0x140ceabf5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6273;

    // 0x140ceabfc: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x5e;
    *(uint8_t*)0x7fff001fed0e = 0x56;
    *(uint8_t*)0x7fff001fed0d = 0x32;
    *(uint8_t*)0x7fff001fed0c = 0x76;
    *(uint8_t*)0x7fff001fed0b = 0xfd;
    *(uint8_t*)0x7fff001fed0a = 0x58;
    *(uint8_t*)0x7fff001fed09 = 0xa5;
    *(uint64_t*)0x7fff001fed08 = v6288;

    // 0x140ceac06: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t621;
    *(uint8_t*)0x7fff001fed16 = t622;
    *(uint8_t*)0x7fff001fed15 = t623;
    *(uint8_t*)0x7fff001fed14 = t624;
    *(uint8_t*)0x7fff001fed13 = t625;
    *(uint8_t*)0x7fff001fed12 = t626;
    *(uint8_t*)0x7fff001fed11 = t627;
    *(uint64_t*)0x7fff001fed10 = v6307;

    // 0x140ceac11: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6326;

    // 0x140ceac24: mov esi, r8d
    *(bytes<0>*)<sym> = t628;

    // 0x140ceac27: and esi, edx
    *(bytes<0>*)<sym> = t629;

    // 0x140ceac29: lea edi, [r8 + 0x18]
    *(bytes<0>*)<sym> = t630;

    // 0x140ceac2d: and edi, edx
    *(bytes<0>*)<sym> = t631;

    // 0x140ceac36: mov ebx, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x140ceac38: and ebx, edx
    *(bytes<0>*)<sym> = t633;

    // 0x140ceac3a: cmp edi, esi
    *(bytes<0>*)<sym> = t634;

    // 0x140ceac3c: adc ecx, 0
    *(bytes<0>*)<sym> = t635;

    // 0x140ceac41: and esi, edx
    *(bytes<0>*)<sym> = t636;

    // 0x140ceac54: cmp esi, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x140ceac66: movzx ecx, dl
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x140ceacbd: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x5e;
    *(uint8_t*)0x7fff001fedce = 0xe6;
    *(uint8_t*)0x7fff001fedcd = 0x88;
    *(uint8_t*)0x7fff001fedcc = 0xa;
    *(uint8_t*)0x7fff001fedcb = 0xe2;
    *(uint8_t*)0x7fff001fedca = 0x6a;
    *(uint8_t*)0x7fff001fedc9 = 0x53;
    *(uint64_t*)0x7fff001fedc8 = v6560;

    // 0x140ceacec: or qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t640;
    *(uint8_t*)0x7fff001fee06 = t641;
    *(uint8_t*)0x7fff001fee05 = t642;
    *(uint8_t*)0x7fff001fee04 = t643;
    *(uint8_t*)0x7fff001fee03 = t644;
    *(uint8_t*)0x7fff001fee02 = t645;
    *(uint8_t*)0x7fff001fee01 = t646;
    *(uint64_t*)0x7fff001fee00 = t647;

    // 0x140ceacf4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6633;

    // 0x140cead2b: mov ecx, edx
    *(bytes<0>*)<sym> = t648;

    // 0x140cead30: movzx ecx, al
    *(bytes<0>*)<sym> = t649;
    *(bytes<0>*)<sym> = t650;

    // 0x140cead3a: and eax, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x140cead3c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t652;
    *(uint8_t*)0x7fff001feda6 = t653;
    *(uint8_t*)0x7fff001feda5 = t654;
    *(uint8_t*)0x7fff001feda4 = t655;
    *(uint8_t*)0x7fff001feda3 = t656;
    *(uint8_t*)0x7fff001feda2 = t657;
    *(uint8_t*)0x7fff001feda1 = t658;
    *(uint64_t*)0x7fff001feda0 = v6711;

    // 0x140cead8b: mov ecx, edx
    *(bytes<0>*)<sym> = t659;

    // 0x140ceadcf: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x7f;
    *(uint8_t*)0x7fff001fede6 = 0x24;
    *(uint8_t*)0x7fff001fede5 = 0x5;
    *(uint8_t*)0x7fff001fede4 = 0x53;
    *(uint8_t*)0x7fff001fede3 = 0x6e;
    *(uint8_t*)0x7fff001fede2 = 0xa7;
    *(uint8_t*)0x7fff001fede1 = 0x6b;
    *(uint64_t*)0x7fff001fede0 = v6876;

    // 0x140ceadec: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t660;
    *(uint8_t*)0x7fff001fedd6 = t661;
    *(uint8_t*)0x7fff001fedd5 = t662;
    *(uint8_t*)0x7fff001fedd4 = t663;
    *(uint8_t*)0x7fff001fedd3 = t664;
    *(uint8_t*)0x7fff001fedd2 = t665;
    *(uint8_t*)0x7fff001fedd1 = t666;
    *(uint64_t*)0x7fff001fedd0 = v6913;

    // 0x140ceae2e: mov ecx, edx
    *(bytes<0>*)<sym> = t667;

    // 0x140ceae50: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t668;
    *(uint8_t*)0x7fff001fedbe = t669;
    *(uint8_t*)0x7fff001fedbd = t670;
    *(uint8_t*)0x7fff001fedbc = t671;
    *(uint8_t*)0x7fff001fedbb = t672;
    *(uint8_t*)0x7fff001fedba = t673;
    *(uint8_t*)0x7fff001fedb9 = t674;
    *(uint64_t*)0x7fff001fedb8 = v7037;

    // 0x140ceaea3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t675;
    *(uint8_t*)0x7fff001fee26 = t676;
    *(uint8_t*)0x7fff001fee25 = t677;
    *(uint8_t*)0x7fff001fee24 = t678;
    *(uint8_t*)0x7fff001fee23 = t679;
    *(uint8_t*)0x7fff001fee22 = t680;
    *(uint8_t*)0x7fff001fee21 = t681;
    *(uint64_t*)0x7fff001fee20 = v7146;

    // 0x140ceaec2: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6615;

    // 0x140ceaf4b: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t682;
    *(uint8_t*)0x7fff001fee16 = t683;
    *(uint8_t*)0x7fff001fee15 = t684;
    *(uint8_t*)0x7fff001fee14 = t685;
    *(uint8_t*)0x7fff001fee13 = t686;
    *(uint8_t*)0x7fff001fee12 = t687;
    *(uint8_t*)0x7fff001fee11 = t688;
    *(uint64_t*)0x7fff001fee10 = v7314;

    // 0x140ceaf75: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t689;
    *(uint8_t*)0x7fff001fedee = t690;
    *(uint8_t*)0x7fff001feded = t691;
    *(uint8_t*)0x7fff001fedec = t692;
    *(uint8_t*)0x7fff001fedeb = t693;
    *(uint8_t*)0x7fff001fedea = t694;
    *(uint8_t*)0x7fff001fede9 = t695;
    *(uint64_t*)0x7fff001fede8 = v7350;

    // 0x140ceafee: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t696;
    *(uint8_t*)0x7fff001fee46 = t697;
    *(uint8_t*)0x7fff001fee45 = t698;
    *(uint8_t*)0x7fff001fee44 = t699;
    *(uint8_t*)0x7fff001fee43 = t700;
    *(uint8_t*)0x7fff001fee42 = t701;
    *(uint8_t*)0x7fff001fee41 = t702;
    *(uint64_t*)0x7fff001fee40 = v7585;

    // 0x140ceaff1: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t703;
    *(uint8_t*)0x7fff001fee4e = t704;
    *(uint8_t*)0x7fff001fee4d = t705;
    *(uint8_t*)0x7fff001fee4c = t706;
    *(uint8_t*)0x7fff001fee4b = t707;
    *(uint8_t*)0x7fff001fee4a = t708;
    *(uint8_t*)0x7fff001fee49 = t709;
    *(uint64_t*)0x7fff001fee48 = v7575;

    // 0x140ceb01b: mov qword ptr [rsi + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7619;

    // 0x140ceb01f: mov qword ptr [rsi + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7632;

    // 0x140ceb047: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t710;
    *(uint8_t*)0x7fff001fee8e = t711;
    *(uint8_t*)0x7fff001fee8d = t712;
    *(uint8_t*)0x7fff001fee8c = t713;
    *(uint8_t*)0x7fff001fee8b = t714;
    *(uint8_t*)0x7fff001fee8a = t715;
    *(uint8_t*)0x7fff001fee89 = t716;
    *(uint64_t*)0x7fff001fee88 = v7678;

    // 0x140ceb067: mov qword ptr [rsi + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t717;
    *(uint8_t*)0x7fff001feeee = t718;
    *(uint8_t*)0x7fff001feeed = t719;
    *(uint8_t*)0x7fff001feeec = t720;
    *(uint8_t*)0x7fff001feeeb = t721;
    *(uint8_t*)0x7fff001feeea = t722;
    *(uint8_t*)0x7fff001feee9 = t723;
    *(uint64_t*)0x7fff001feee8 = v7705;

    // 0x140ceb121: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t724;
    *(uint8_t*)0x7fff001fef36 = t725;
    *(uint8_t*)0x7fff001fef35 = t726;
    *(uint8_t*)0x7fff001fef34 = t727;
    *(uint8_t*)0x7fff001fef33 = t728;
    *(uint8_t*)0x7fff001fef32 = t729;
    *(uint8_t*)0x7fff001fef31 = t730;
    *(uint64_t*)0x7fff001fef30 = v7902;

    // 0x140ceb12f: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t731;
    *(uint8_t*)0x7fff001fef66 = t732;
    *(uint8_t*)0x7fff001fef65 = t733;
    *(uint8_t*)0x7fff001fef64 = t734;
    *(uint8_t*)0x7fff001fef63 = t735;
    *(uint8_t*)0x7fff001fef62 = t736;
    *(uint8_t*)0x7fff001fef61 = t737;
    *(uint64_t*)0x7fff001fef60 = v7923;

    // 0x140ceb13a: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t738;
    *(uint8_t*)0x7fff001fef9e = t739;
    *(uint8_t*)0x7fff001fef9d = t740;
    *(uint8_t*)0x7fff001fef9c = t741;
    *(uint8_t*)0x7fff001fef9b = t742;
    *(uint8_t*)0x7fff001fef9a = t743;
    *(uint8_t*)0x7fff001fef99 = t744;
    *(uint64_t*)0x7fff001fef98 = v7936;

    // 0x140ceb167: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7972;

    // 0x140ceb16e: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7959;

    // 0x140ceb1ec: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t745;
    *(uint8_t*)0x7fff001fefb6 = t746;
    *(uint8_t*)0x7fff001fefb5 = t747;
    *(uint8_t*)0x7fff001fefb4 = t748;
    *(uint8_t*)0x7fff001fefb3 = t749;
    *(uint8_t*)0x7fff001fefb2 = t750;
    *(uint8_t*)0x7fff001fefb1 = t751;
    *(uint64_t*)0x7fff001fefb0 = v8131;

    // 0x140ceb219: mov qword ptr [r11 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8173;

    // 0x140ceb220: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8160;

    // 0x140ceb259: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v8249;

    // 0x140ceb272: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd3;
    *(uint8_t*)0x7fff001fefe6 = 0xf9;
    *(uint8_t*)0x7fff001fefe5 = 0xf9;
    *(uint8_t*)0x7fff001fefe4 = 0xfa;
    *(uint8_t*)0x7fff001fefe3 = 0xe5;
    *(uint8_t*)0x7fff001fefe2 = 0x87;
    *(uint8_t*)0x7fff001fefe1 = 0x58;
    *(uint64_t*)0x7fff001fefe0 = v8278;

    // 0x1404096dd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1404096e2;

    // 0x1404096ea: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1404096ee;

    // 0x103c1ae4313bca29: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t759;
    *(uint8_t*)0x103c1ae4313bca29 = t759;

    // 0x103c1ae4313bca2b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t760;
    *(uint8_t*)0x103c1ae4313bca29 = t760;

    // 0x103c1ae4313bca2d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t761;
    *(uint8_t*)0x103c1ae4313bca29 = t761;

    // 0x103c1ae4313bca2f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t762;
    *(uint8_t*)0x103c1ae4313bca29 = t762;

    // 0x103c1ae4313bca31: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t763;
    *(uint8_t*)0x103c1ae4313bca29 = t763;

    // 0x103c1ae4313bca33: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t764;
    *(uint8_t*)0x103c1ae4313bca29 = t764;

    // 0x103c1ae4313bca35: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t765;
    *(uint8_t*)0x103c1ae4313bca29 = t765;

    // 0x103c1ae4313bca37: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t766;
    *(uint8_t*)0x103c1ae4313bca29 = t766;

    // 0x103c1ae4313bca39: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t767;
    *(uint8_t*)0x103c1ae4313bca29 = t767;

    // 0x103c1ae4313bca3b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t768;
    *(uint8_t*)0x103c1ae4313bca29 = t768;

    // 0x103c1ae4313bca3d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t769;
    *(uint8_t*)0x103c1ae4313bca29 = t769;

    // 0x103c1ae4313bca3f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t770;
    *(uint8_t*)0x103c1ae4313bca29 = t770;

    // 0x103c1ae4313bca41: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t771;
    *(uint8_t*)0x103c1ae4313bca29 = t771;

    // 0x103c1ae4313bca43: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t772;
    *(uint8_t*)0x103c1ae4313bca29 = t772;

    // 0x103c1ae4313bca45: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t773;
    *(uint8_t*)0x103c1ae4313bca29 = t773;

    // 0x103c1ae4313bca47: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t774;
    *(uint8_t*)0x103c1ae4313bca29 = t774;

    // 0x103c1ae4313bca49: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t775;
    *(uint8_t*)0x103c1ae4313bca29 = t775;

    // 0x103c1ae4313bca4b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t776;
    *(uint8_t*)0x103c1ae4313bca29 = t776;

    // 0x103c1ae4313bca4d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t777;
    *(uint8_t*)0x103c1ae4313bca29 = t777;

    // 0x103c1ae4313bca4f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t778;
    *(uint8_t*)0x103c1ae4313bca29 = t778;

    // 0x103c1ae4313bca51: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t779;
    *(uint8_t*)0x103c1ae4313bca29 = t779;

    // 0x103c1ae4313bca53: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t780;
    *(uint8_t*)0x103c1ae4313bca29 = t780;

    // 0x103c1ae4313bca55: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t781;
    *(uint8_t*)0x103c1ae4313bca29 = t781;

    // 0x103c1ae4313bca57: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t782;
    *(uint8_t*)0x103c1ae4313bca29 = t782;

    // 0x103c1ae4313bca59: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t783;
    *(uint8_t*)0x103c1ae4313bca29 = t783;

    // 0x103c1ae4313bca5b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t784;
    *(uint8_t*)0x103c1ae4313bca29 = t784;

    // 0x103c1ae4313bca5d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t785;
    *(uint8_t*)0x103c1ae4313bca29 = t785;

    // 0x103c1ae4313bca5f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t786;
    *(uint8_t*)0x103c1ae4313bca29 = t786;

    // 0x103c1ae4313bca61: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t787;
    *(uint8_t*)0x103c1ae4313bca29 = t787;

    // 0x103c1ae4313bca63: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t788;
    *(uint8_t*)0x103c1ae4313bca29 = t788;

    // 0x103c1ae4313bca65: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t789;
    *(uint8_t*)0x103c1ae4313bca29 = t789;

    // 0x103c1ae4313bca67: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t790;
    *(uint8_t*)0x103c1ae4313bca29 = t790;

    // 0x103c1ae4313bca69: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t791;
    *(uint8_t*)0x103c1ae4313bca29 = t791;

    // 0x103c1ae4313bca6b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t792;
    *(uint8_t*)0x103c1ae4313bca29 = t792;

    // 0x103c1ae4313bca6d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t793;
    *(uint8_t*)0x103c1ae4313bca29 = t793;

    // 0x103c1ae4313bca6f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t794;
    *(uint8_t*)0x103c1ae4313bca29 = t794;

    // 0x103c1ae4313bca71: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t795;
    *(uint8_t*)0x103c1ae4313bca29 = t795;

    // 0x103c1ae4313bca73: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t796;
    *(uint8_t*)0x103c1ae4313bca29 = t796;

    // 0x103c1ae4313bca75: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t797;
    *(uint8_t*)0x103c1ae4313bca29 = t797;

    // 0x103c1ae4313bca77: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t798;
    *(uint8_t*)0x103c1ae4313bca29 = t798;

    // 0x103c1ae4313bca79: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t799;
    *(uint8_t*)0x103c1ae4313bca29 = t799;

    // 0x103c1ae4313bca7b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t800;
    *(uint8_t*)0x103c1ae4313bca29 = t800;

    // 0x103c1ae4313bca7d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t801;
    *(uint8_t*)0x103c1ae4313bca29 = t801;
```
