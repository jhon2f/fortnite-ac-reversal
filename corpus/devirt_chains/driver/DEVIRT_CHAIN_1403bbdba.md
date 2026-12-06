# Devirtualized pseudocode — chain driver_1403bbdba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bbdba` |
| seed | `0xa8c0ff2c510fd301` |
| insns_emulated | `3727` |
| expected_insns | `1246` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x94da2e9ea4e48bb8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1147 |
| raw mem_writes | 6126 |
| stmts after lifting | 2519 |
| constant-only writes before fold | 1534 |
| constant-only writes after fold  | 1534 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 826 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x94da2e9ea4e478d2
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x94da2e9ea4e48bba
```

## CSE common sub-expressions

```
    t1 = (v3065 - v2887)
    t2 = (v3075 - v3047)
    t3 = (v3085 + v3077)
    t4 = (v4164 + v2887)
    t5 = (v4166 + v3047)
    t6 = (v4174 - v4199)
    t7 = (v4201 + v4195)
    t8 = (v3067 - v4261)
    t9 = (v4276 + v4268)
   t10 = (v2887 - v4290)
   t11 = (v4292 + v4261)
   t12 = (v4300 - v4232)
   t13 = (v4330 + v4322)
   t14 = (v4332 + v4286)
   t15 = (v4908 ^ v4906)
   t16 = (v4910 * v4906)
   t17 = (v4921 >> 0x3c)
   t18 = (v4930 >> 0x20)
   t19 = (v4932 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
   t20 = (v4939 ^ v4917)
   t21 = (v4964 * v4906)
   t22 = (v4977 ^ v4975)
   t23 = (v4979 * v4975)
   t24 = (v4990 >> 0x3c)
   t25 = (v4999 >> 0x20)
   t26 = (v5001 >> (zext<64>(extract<7:0>(v4992)) & 0x3f))
   t27 = (v5008 ^ v4986)
   t28 = (v5026 ^ v5024)
   t29 = (v5028 * v5024)
   t30 = (v5039 >> 0x3c)
   t31 = (v5048 >> 0x20)
   t32 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
   t33 = (v5022 * v4975)
   t34 = (v5057 ^ v5035)
   t35 = (v5068 * v5024)
   t36 = (v5075 ^ v4971)
   t37 = (v5088 ^ v5086)
   t38 = (v5090 * v5086)
   t39 = (v5101 >> 0x3c)
   t40 = (v5110 >> 0x20)
   t41 = (v5112 >> (zext<64>(extract<7:0>(v5103)) & 0x3f))
   t42 = (v5126 ^ v5079)
   t43 = (v5119 ^ v5097)
   t44 = (v5135 * v5086)
   t45 = (v5142 ^ v4971)
   t46 = (v5153 ^ v5146)
   t47 = (v5064 ^ v4971)
   t48 = (v5180 + v5162)
   t49 = (v5155 | v5128)
   t50 = concat(0x0, ((v5202 == 1) ? 0x1 : 0x0))
   t51 = (v4904 ^ v5206)
   t52 = (v5208 * v5206)
   t53 = (v5219 >> 0x3c)
   t54 = (v5228 >> 0x20)
   t55 = (v5230 >> (zext<64>(extract<7:0>(v5221)) & 0x3f))
   t56 = (v5237 ^ v5215)
   t57 = (v5244 * v5206)
   t58 = (v5251 ^ v4971)
   t59 = concat(0x0, ((v5270 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5276)
   t61 = (v5182 * v5284)
   t62 = (v5431 - v5403)
   t63 = (v5767 - v5759)
   t64 = (v5777 + v5769)
   t65 = (v5791 ^ v5789)
   t66 = (v5793 * v5789)
   t67 = (v5804 >> 0x3c)
   t68 = (v5813 >> 0x20)
   t69 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
   t70 = (v5822 ^ v5800)
   t71 = (v5838 ^ v5836)
   t72 = (v5840 * v5836)
   t73 = (v5851 >> 0x3c)
   t74 = (v5860 >> 0x20)
   t75 = (v5862 >> (zext<64>(extract<7:0>(v5853)) & 0x3f))
   t76 = (v5829 * v5789)
   t77 = (v5869 ^ v5847)
   t78 = (v5880 * v5836)
   t79 = (v5876 ^ v5887)
   t80 = concat(0x85cd78138ce93a, ((v5910 == 1) ? 0x1 : 0x0))
   t81 = (v5920 ^ v5918)
   t82 = (v5922 * v5918)
   t83 = (v5933 >> 0x3c)
   t84 = (v5942 >> 0x20)
   t85 = (v5944 >> (zext<64>(extract<7:0>(v5935)) & 0x3f))
   t86 = (v5951 ^ v5929)
   t87 = (v5958 * v5918)
   t88 = (v5965 ^ v5887)
   t89 = concat(0x0, ((v5984 == 1) ? 0x1 : 0x0))
   t90 = (v5994 ^ v5992)
   t91 = (v5996 * v5992)
   t92 = (v6007 >> 0x3c)
   t93 = (v6016 >> 0x20)
   t94 = (v6018 >> (zext<64>(extract<7:0>(v6009)) & 0x3f))
   t95 = (v6025 ^ v6003)
   t96 = (v6032 * v5992)
   t97 = (v6039 ^ v5887)
   t98 = concat(extract<63:8>(v6043), ((v6058 == 1) ? 0x1 : 0x0))
   t99 = (v5787 ^ v6066)
  t100 = (v6068 * v6066)
  t101 = (v6079 >> 0x3c)
  t102 = (v6088 >> 0x20)
  t103 = (v6090 >> (zext<64>(extract<7:0>(v6081)) & 0x3f))
  t104 = (v6097 ^ v6075)
  t105 = (v6235 * v6066)
  t106 = (v6242 ^ v5887)
  t107 = (v6264 - v5759)
  t108 = (v6295 ^ v6293)
  t109 = (v6297 * v6293)
  t110 = (v6308 >> 0x3c)
  t111 = (v6317 >> 0x20)
  t112 = (v6319 >> (zext<64>(extract<7:0>(v6310)) & 0x3f))
  t113 = (v6333 + v6285)
  t114 = (v6326 ^ v6304)
  t115 = (v6343 * v6293)
  t116 = (v6356 ^ v6354)
  t117 = (v6358 * v6354)
  t118 = (v6369 >> 0x3c)
  t119 = (v6378 >> 0x20)
  t120 = (v6380 >> (zext<64>(extract<7:0>(v6371)) & 0x3f))
  t121 = (v6387 ^ v6365)
  t122 = (v6394 * v6354)
  t123 = zext<?>(v6405)
  t124 = concat(extract<63:8>(v6406), (((v5984 == 1) ? 0x1 : 0x0) & ((v5910 == 1) ? 0x1 : 0x0)))
  t125 = concat(extract<63:8>(v6406), ((((v5984 == 1) ? 0x1 : 0x0) & ((v5910 == 1) ? 0x1 : 0x0)) & ((v6058 == 1) ? 0x1 : 0x0)))
  t126 = zext<?>(v6423)
  t127 = (v6480 - v6472)
  t128 = (v6350 ^ v6401)
  t129 = concat(0x0, ((v6522 == 0) ? 0x1 : 0x0))
  t130 = (v6532 ^ v6530)
  t131 = (v6534 * v6530)
  t132 = (v6545 >> 0x3c)
  t133 = (v6554 >> 0x20)
  t134 = (v6556 >> (zext<64>(extract<7:0>(v6547)) & 0x3f))
  t135 = (v6563 ^ v6541)
  t136 = (v6570 * v6530)
  t137 = (v6577 ^ v6401)
  t138 = concat(0x0, ((v6596 == 0) ? 0x1 : 0x0))
  t139 = (v6612 ^ v6610)
  t140 = (v6614 * v6610)
  t141 = (v6625 >> 0x3c)
  t142 = (v6634 >> 0x20)
  t143 = (v6636 >> (zext<64>(extract<7:0>(v6627)) & 0x3f))
  t144 = (v6643 ^ v6621)
  t145 = (v6661 * v6610)
  t146 = (v6668 ^ v6401)
  t147 = zext<?>(v6679)
  t148 = concat(extract<63:8>(v6680), (((v6596 == 0) ? 0x1 : 0x0) | ((v6522 == 0) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v6672), ((v6697 == 0) ? 0x1 : 0x0))
  t150 = -(v6793)
  t151 = (v6813 + v6803)
  t152 = (v6880 - v5759)
  t153 = concat(extract<63:8>(v6680), ((((v6596 == 0) ? 0x1 : 0x0) | ((v6522 == 0) ? 0x1 : 0x0)) | ((v6697 == 0) ? 0x1 : 0x0)))
  t154 = zext<?>(v6950)
  t155 = (v7014 + v7006)
  t156 = (v6472 + v6889)
  t157 = (v7048 + v7040)
  t158 = (v6119 - v7101)
  t159 = (v7113 * v7103)
  t160 = (v7119 - v7101)
  t161 = (v7101 + v7115)
  t162 = (v7121 - v7115)
  t163 = (v7103 - v7115)
  t164 = (v7184 * v7111)
  t165 = (v7190 + v7186)
  t166 = (v7223 + v7215)
  t167 = (v7258 + v7250)
  t168 = (v7293 + v7285)
  t169 = (v7339 + v7320)
  t170 = (v7457 - v7450)
  t171 = (v7467 + v7459)
  t172 = (v7477 * v7469)
  t173 = (v7492 - v7479)
  t174 = (v7508 + v7500)
  t175 = (v7469 - v7479)
  t176 = (v7479 + v7450)
  t177 = (v7554 + v7546)
  t178 = (v7717 - v7710)
  t179 = (v7719 + v7727)
  t180 = (v7737 * v7729)
  t181 = (v7752 - v7739)
  t182 = (v7768 + v7760)
  t183 = (v7729 - v7739)
  t184 = (v7394 * v7851)
  t185 = (v7859 + v7849)
  t186 = (v7882 - v7710)
  t187 = (v7884 + v7727)
  t188 = (v7917 * v7111)
  t189 = (v7111 * v7892)
  t190 = (v7909 - v7923)
  t191 = (v7935 + v7927)
  t192 = (v7892 - v7923)
  t193 = concat(0x0, ((v6697 == 0) ? 0x1 : 0x0))
  t194 = concat(0x0, (((v6697 == 0) ? 0x1 : 0x0) | ((v6596 == 0) ? 0x1 : 0x0)))
  t195 = concat(0x0, ((((v6697 == 0) ? 0x1 : 0x0) | ((v6596 == 0) ? 0x1 : 0x0)) | ((v6522 == 0) ? 0x1 : 0x0)))
  t196 = zext<?>(v8122)
  t197 = zext<?>(v8271)
  t198 = (v8269 >> 0x20)
  t199 = zext<?>(v8449)
  t200 = (v8573 + v5162)
  t201 = concat(0x147514, (0x30 - extract<7:0>(v8581)))
  t202 = concat(0x147500, extract<7:0>(v8581))
  t203 = (v8581 >> 0x8)
  t204 = (v8653 - v8646)
  t205 = (v8686 - v8674)
  t206 = (v8713 - v8674)
  t207 = concat(extract<63:8>(v8723), ((v6058 == 1) ? 0x1 : 0x0))
  t208 = concat(extract<63:8>(v8723), (((v6058 == 1) ? 0x1 : 0x0) & ((v5984 == 1) ? 0x1 : 0x0)))
  t209 = concat(0xbdaab7, (0x6f - extract<7:0>(v8581)))
  t210 = concat(0x39ffbb8f9e6dd4, (0x5a - extract<7:0>(v8581)))
  t211 = concat(0x39ffbb8f9e6dd4, ((0x5a - extract<7:0>(v8581)) + 0xb8))
  t212 = zext<?>(v8822)
  t213 = concat(extract<63:16>(v8823), 0x0)
  t214 = concat(extract<63:8>(v8825), extract<7:0>(v8581))
  t215 = (v8841 >> 0x30)
  t216 = (v8745 >> 0x20)
  t217 = (v9018 + v6246)
  t218 = (v9057 + v9049)
  t219 = (v7919 + v6147)
  t220 = (v9127 + v9119)
  t221 = (v9129 + v7082)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v3087)
  t307 = extract<55:48>(v3087)
  t308 = extract<47:40>(v3087)
  t309 = extract<39:32>(v3087)
  t310 = extract<31:24>(v3087)
  t311 = extract<23:16>(v3087)
  t312 = extract<15:8>(v3087)
  t313 = extract<63:56>(v4174)
  t314 = extract<55:48>(v4174)
  t315 = extract<47:40>(v4174)
  t316 = extract<39:32>(v4174)
  t317 = extract<31:24>(v4174)
  t318 = extract<23:16>(v4174)
  t319 = extract<15:8>(v4174)
  t320 = extract<63:56>(v4209)
  t321 = extract<55:48>(v4209)
  t322 = extract<47:40>(v4209)
  t323 = extract<39:32>(v4209)
  t324 = extract<31:24>(v4209)
  t325 = extract<23:16>(v4209)
  t326 = extract<15:8>(v4209)
  t327 = extract<63:56>(v5162)
  t328 = extract<55:48>(v5162)
  t329 = extract<47:40>(v5162)
  t330 = extract<39:32>(v5162)
  t331 = extract<31:24>(v5162)
  t332 = extract<23:16>(v5162)
  t333 = extract<15:8>(v5162)
  t334 = (v5255 - v5262)
  t335 = (extract<31:0>(v5274) & extract<31:0>(v5204))
  t336 = extract<63:56>(v5277)
  t337 = extract<55:48>(v5277)
  t338 = extract<47:40>(v5277)
  t339 = extract<39:32>(v5277)
  t340 = extract<31:24>(v5276)
  t341 = extract<23:16>(v5276)
  t342 = extract<15:8>(v5276)
  t343 = (v5895 - v5902)
  t344 = ((v5910 == 1) ? 0x1 : 0x0)
  t345 = (v5969 - v5976)
  t346 = ((v5984 == 1) ? 0x1 : 0x0)
  t347 = (v6043 - v6050)
  t348 = ((v6058 == 1) ? 0x1 : 0x0)
  t349 = extract<63:56>(v6121)
  t350 = extract<55:48>(v6121)
  t351 = extract<47:40>(v6121)
  t352 = extract<39:32>(v6121)
  t353 = extract<31:24>(v6121)
  t354 = extract<23:16>(v6121)
  t355 = extract<15:8>(v6121)
  t356 = extract<63:56>(v6160)
  t357 = extract<55:48>(v6160)
  t358 = extract<47:40>(v6160)
  t359 = extract<39:32>(v6160)
  t360 = extract<31:24>(v6160)
  t361 = extract<23:16>(v6160)
  t362 = extract<15:8>(v6160)
  t363 = extract<63:56>(v6173)
  t364 = extract<55:48>(v6173)
  t365 = extract<47:40>(v6173)
  t366 = extract<39:32>(v6173)
  t367 = extract<31:24>(v6173)
  t368 = extract<23:16>(v6173)
  t369 = extract<15:8>(v6173)
  t370 = extract<63:56>(v6186)
  t371 = extract<55:48>(v6186)
  t372 = extract<47:40>(v6186)
  t373 = extract<39:32>(v6186)
  t374 = extract<31:24>(v6186)
  t375 = extract<23:16>(v6186)
  t376 = extract<15:8>(v6186)
  t377 = extract<63:56>(v6246)
  t378 = extract<55:48>(v6246)
  t379 = extract<47:40>(v6246)
  t380 = extract<39:32>(v6246)
  t381 = extract<31:24>(v6246)
  t382 = extract<23:16>(v6246)
  t383 = extract<15:8>(v6246)
  t384 = extract<31:0>(v5986)
  t385 = ((((v5984 == 1) ? 0x1 : 0x0) & ((v5910 == 1) ? 0x1 : 0x0)) & ((v6058 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v6422)
  t387 = (v6507 - v6514)
  t388 = ((v6522 == 0) ? 0x1 : 0x0)
  t389 = (v6581 - v6588)
  t390 = extract<31:0>(v6604)
  t391 = (v6672 - v6689)
  t392 = ((((v6596 == 0) ? 0x1 : 0x0) | ((v6522 == 0) ? 0x1 : 0x0)) | ((v6697 == 0) ? 0x1 : 0x0))
  t393 = zext<?>(v6949)
  t394 = extract<63:56>(v7082)
  t395 = extract<55:48>(v7082)
  t396 = extract<47:40>(v7082)
  t397 = extract<39:32>(v7082)
  t398 = extract<31:24>(v7082)
  t399 = extract<23:16>(v7082)
  t400 = extract<15:8>(v7082)
  t401 = extract<63:56>(v7320)
  t402 = extract<55:48>(v7320)
  t403 = extract<47:40>(v7320)
  t404 = extract<39:32>(v7320)
  t405 = extract<31:24>(v7320)
  t406 = extract<23:16>(v7320)
  t407 = extract<15:8>(v7320)
  t408 = extract<63:56>(v7412)
  t409 = extract<55:48>(v7412)
  t410 = extract<47:40>(v7412)
  t411 = extract<39:32>(v7412)
  t412 = extract<31:24>(v7412)
  t413 = extract<23:16>(v7412)
  t414 = extract<15:8>(v7412)
  t415 = extract<63:56>(v7568)
  t416 = extract<55:48>(v7568)
  t417 = extract<47:40>(v7568)
  t418 = extract<39:32>(v7568)
  t419 = extract<31:24>(v7568)
  t420 = extract<23:16>(v7568)
  t421 = extract<15:8>(v7568)
  t422 = extract<63:56>(v7828)
  t423 = extract<55:48>(v7828)
  t424 = extract<47:40>(v7828)
  t425 = extract<39:32>(v7828)
  t426 = extract<31:24>(v7828)
  t427 = extract<23:16>(v7828)
  t428 = extract<15:8>(v7828)
  t429 = extract<63:56>(v7863)
  t430 = extract<55:48>(v7863)
  t431 = extract<47:40>(v7863)
  t432 = extract<39:32>(v7863)
  t433 = extract<31:24>(v7863)
  t434 = extract<23:16>(v7863)
  t435 = extract<15:8>(v7863)
  t436 = extract<63:56>(v7985)
  t437 = extract<55:48>(v7985)
  t438 = extract<47:40>(v7985)
  t439 = extract<39:32>(v7985)
  t440 = extract<31:24>(v7985)
  t441 = extract<23:16>(v7985)
  t442 = extract<15:8>(v7985)
  t443 = ((((v6697 == 0) ? 0x1 : 0x0) | ((v6596 == 0) ? 0x1 : 0x0)) | ((v6522 == 0) ? 0x1 : 0x0))
  t444 = zext<?>(v8121)
  t445 = extract<31:0>((v8253 + v8269))
  t446 = (extract<31:0>(v8434) + 0x594466c5)
  t447 = extract<31:0>(v8814)
  t448 = extract<7:0>(v8843)
  t449 = extract<31:24>(v8745)
  t450 = extract<23:16>(v8745)
  t451 = extract<15:8>(v8745)
  t452 = extract<7:0>(v8745)
  t453 = extract<31:0>(v8745)
  t454 = extract<15:8>(v8861)
  t455 = extract<7:0>(v8861)
  t456 = extract<15:0>(v8861)
  t457 = extract<63:56>(v9026)
  t458 = extract<55:48>(v9026)
  t459 = extract<47:40>(v9026)
  t460 = extract<39:32>(v9026)
  t461 = extract<31:24>(v9026)
  t462 = extract<23:16>(v9026)
  t463 = extract<15:8>(v9026)
  t464 = extract<7:0>(v9203)
  t465 = (0x2 * extract<7:0>(v9203))
  t466 = (0x3 * extract<7:0>(v9203))
  t467 = (0x4 * extract<7:0>(v9203))
  t468 = (0x5 * extract<7:0>(v9203))
  t469 = (0x6 * extract<7:0>(v9203))
  t470 = (0x7 * extract<7:0>(v9203))
  t471 = (0x8 * extract<7:0>(v9203))
  t472 = (0x9 * extract<7:0>(v9203))
  t473 = (0xa * extract<7:0>(v9203))
  t474 = (0xb * extract<7:0>(v9203))
  t475 = (0xc * extract<7:0>(v9203))
  t476 = (0xd * extract<7:0>(v9203))
  t477 = (0xe * extract<7:0>(v9203))
  t478 = (0xf * extract<7:0>(v9203))
  t479 = (0x10 * extract<7:0>(v9203))
  t480 = (0x11 * extract<7:0>(v9203))
  t481 = (0x12 * extract<7:0>(v9203))
  t482 = (0x13 * extract<7:0>(v9203))
  t483 = (0x14 * extract<7:0>(v9203))
  t484 = (0x15 * extract<7:0>(v9203))
  t485 = (0x16 * extract<7:0>(v9203))
  t486 = (0x17 * extract<7:0>(v9203))
  t487 = (0x18 * extract<7:0>(v9203))
  t488 = (0x19 * extract<7:0>(v9203))
  t489 = (0x1a * extract<7:0>(v9203))
  t490 = (0x1b * extract<7:0>(v9203))
  t491 = (0x1c * extract<7:0>(v9203))
  t492 = (0x1d * extract<7:0>(v9203))
  t493 = (0x1e * extract<7:0>(v9203))
  t494 = (0x1f * extract<7:0>(v9203))
  t495 = (0x20 * extract<7:0>(v9203))
  t496 = (0x21 * extract<7:0>(v9203))
  t497 = (0x22 * extract<7:0>(v9203))
  t498 = (0x23 * extract<7:0>(v9203))
  t499 = (0x24 * extract<7:0>(v9203))
  t500 = (0x25 * extract<7:0>(v9203))
  t501 = (0x26 * extract<7:0>(v9203))
  t502 = (0x27 * extract<7:0>(v9203))
  t503 = (0x28 * extract<7:0>(v9203))
  t504 = (0x29 * extract<7:0>(v9203))
  t505 = (0x2a * extract<7:0>(v9203))
  t506 = (0x2b * extract<7:0>(v9203))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ffd5a3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422fe975: mov rbp, rsp
    rbp = v2809;

    // 0x1422fe97f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1422fe98b: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v2770;

    // 0x1422fe9b2: mov rax, rcx
    rax = v2872;

    // 0x1422fe9b9: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1422fe9cb: mov rcx, r11
    rcx = v2891;

    // 0x1422fe9e5: add rdi, rdx
    rdi = v2923;

    // 0x1422fea4d: sub rdi, rsi
    rdi = t1;

    // 0x1422fea50: mov rcx, rdi
    rcx = v3067;

    // 0x1422fea53: sub rcx, rax
    rcx = t2;

    // 0x1422fea60: add rax, rcx
    rax = t3;

    // 0x1422fea67: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x1422fea79: mov r9, rax
    r9 = v3106;

    // 0x1422fea7c: mov r15, rax
    r15 = v3106;

    // 0x1422fea86: mov rcx, r9
    rcx = v3121;

    // 0x1422fea8d: mov rax, r9
    rax = v3121;

    // 0x1422feaa1: mov rbx, r15
    rbx = v3112;

    // 0x1422feaab: mov rcx, rbx
    rcx = v3161;

    // 0x1422feab2: mov r14, rbx
    r14 = v3161;

    // 0x1422feaee: mov r9, r15
    r9 = v3112;

    // 0x1422feaf8: mov rcx, r9
    rcx = v3253;

    // 0x1422feaff: mov r10, r9
    r10 = v3253;

    // 0x1422feb32: mov r10, r15
    r10 = v3112;

    // 0x1422feb3c: mov rcx, r10
    rcx = v3334;

    // 0x1422feb43: mov r14, r10
    r14 = v3334;

    // 0x1422feb85: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1422feb9c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1422febab: mov r9, rdx
    r9 = v3457;

    // 0x1422febb9: mov r8, rax
    r8 = v3436;

    // 0x1422fec03: mov r12, rax
    r12 = v3436;

    // 0x1422fec62: mov r9, r8
    r9 = v3774;

    // 0x1422fec65: mov r10, r8
    r10 = v3774;

    // 0x1422fec6f: mov rcx, r9
    rcx = v3794;

    // 0x1422fec76: mov r8, r9
    r8 = v3794;

    // 0x1422fec91: mov r9, r10
    r9 = v3785;

    // 0x1422fec94: mov r14, r10
    r14 = v3785;

    // 0x1422fec9e: mov rcx, r9
    rcx = v3847;

    // 0x1422feca5: mov r10, r9
    r10 = v3847;

    // 0x1422fecb9: mov rbx, r10
    rbx = v3883;

    // 0x1422fece2: mov r8, r14
    r8 = v3838;

    // 0x1422fece5: mov r15, r14
    r15 = v3838;

    // 0x1422fecf6: mov rcx, r8
    rcx = v3955;

    // 0x1422fecfd: mov r10, r8
    r10 = v3955;

    // 0x1422fed0e: or r9, qword ptr [rbp - 0x60]
    r9 = v3929;

    // 0x1422fed15: mov r14, rbx
    r14 = v3894;

    // 0x1422fed45: mov r10, r15
    r10 = v3935;

    // 0x1422fed4f: mov rcx, r10
    rcx = v4068;

    // 0x1422fed56: mov rbx, r10
    rbx = v4068;

    // 0x1422fed87: or rcx, r8
    rcx = v4148;

    // 0x1422fed8a: or rcx, r9
    rcx = v4150;

    // 0x1422fed97: add r13, rsi
    r13 = t4;

    // 0x1422fed9a: add r13, qword ptr [rbp - 0x18]
    r13 = t5;

    // 0x1422feda5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3087;

    // 0x1422feda9: imul rdx, rcx
    rdx = v4193;

    // 0x1422fedb4: sub r13, rax
    r13 = t6;

    // 0x1422fedb7: add r13, rdx
    r13 = t7;

    // 0x1422fedc8: mov r10, qword ptr [rbp - 0x48]
    r10 = v2844;

    // 0x1422fedcf: mov rax, r11
    rax = v2891;

    // 0x1422fedef: sub rdi, rax
    rdi = t8;

    // 0x1422fedfc: add r8, rdi
    r8 = t9;

    // 0x1422fedff: imul r8, rcx
    r8 = v4278;

    // 0x1422fee03: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2831;

    // 0x1422fee07: sub rsi, rcx
    rsi = t10;

    // 0x1422fee0a: add rsi, rax
    rsi = t11;

    // 0x1422fee0d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2872;

    // 0x1422fee15: sub rsi, r9
    rsi = t12;

    // 0x1422fee18: sub rsi, rdx
    rsi = v4314;

    // 0x1422fee25: add rax, rsi
    rax = t13;

    // 0x1422fee28: add rax, r8
    rax = t14;

    // 0x1422fee2e: add r9, rdx
    r9 = v4348;

    // 0x1422fee31: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3032;

    // 0x1422fee3c: add r9, rax
    r9 = v4356;

    // 0x1422fee53: mov rsi, r10
    rsi = v4230;

    // 0x1422fee6d: add rdx, rax
    rdx = v4422;

    // 0x1422fee7c: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3457;

    // 0x1422fee83: mov r9, r14
    r9 = v4451;

    // 0x1422fee89: mov rdx, r14
    rdx = v4451;

    // 0x1422fee9a: mov rdi, r15
    rdi = v4478;

    // 0x1422feea8: add rdi, r13
    rdi = v4491;

    // 0x1422feeb2: mov r8, r11
    r8 = v4503;

    // 0x1422feeb9: add r8, rdi
    r8 = v4495;

    // 0x1422feed6: mov rbx, r8
    rbx = v4516;

    // 0x1422feedc: add rbx, rbx
    rbx = v4544;

    // 0x1422feedf: add r8, rax
    r8 = v4540;

    // 0x1422feee2: mov r10, r8
    r10 = v4559;

    // 0x1422feee5: sub r8, rbx
    r8 = v4559;

    // 0x1422feef8: mov rax, qword ptr [rbp - 0x10]
    rax = v4209;

    // 0x1422fef04: mov rax, rsi
    rax = v4398;

    // 0x1422fef6a: mov r9, rcx
    r9 = v4533;

    // 0x1422fefb3: mov rax, r9
    rax = v4893;

    // 0x1422fefb6: mov r15, qword ptr [rbp - 0x50]
    r15 = v2673;

    // 0x1422fefba: mov rsi, qword ptr [r15 + 0x158]
    rsi = v2059;

    // 0x1422fefcb: mov rdi, rsi
    rdi = v4904;

    // 0x1422fefce: xor rdi, rdx
    rdi = t15;

    // 0x1422fefd1: imul rdi, rdx
    rdi = t16;

    // 0x1422fefd5: mov rcx, rdi
    rcx = v4917;

    // 0x1422fefd8: shr rcx, 0x3c
    rcx = t17;

    // 0x1422fefdc: mov r9, rdi
    r9 = v4917;

    // 0x1422fefdf: shr r9, 0x20
    r9 = t18;

    // 0x1422fefe3: shr r9, cl
    r9 = t19;

    // 0x1422feff0: xor r9, rdi
    r9 = t20;

    // 0x1422feff3: imul r9, rdx
    r9 = t21;

    // 0x1422ff001: mov rdx, rsi
    rdx = v4904;

    // 0x1422ff004: xor rdx, rax
    rdx = t22;

    // 0x1422ff007: imul rdx, rax
    rdx = t23;

    // 0x1422ff00b: mov rcx, rdx
    rcx = v4986;

    // 0x1422ff00e: shr rcx, 0x3c
    rcx = t24;

    // 0x1422ff012: mov rdi, rdx
    rdi = v4986;

    // 0x1422ff015: shr rdi, 0x20
    rdi = t25;

    // 0x1422ff019: shr rdi, cl
    rdi = t26;

    // 0x1422ff01c: xor rdi, rdx
    rdi = t27;

    // 0x1422ff01f: mov r10, rdi
    r10 = v5015;

    // 0x1422ff02c: mov r8, rsi
    r8 = v4904;

    // 0x1422ff02f: xor r8, rdi
    r8 = t28;

    // 0x1422ff032: imul r8, rdi
    r8 = t29;

    // 0x1422ff036: mov rcx, r8
    rcx = v5035;

    // 0x1422ff039: shr rcx, 0x3c
    rcx = t30;

    // 0x1422ff03d: mov rdx, r8
    rdx = v5035;

    // 0x1422ff040: shr rdx, 0x20
    rdx = t31;

    // 0x1422ff044: shr rdx, cl
    rdx = t32;

    // 0x1422ff047: imul r10, rax
    r10 = t33;

    // 0x1422ff04b: xor rdx, r8
    rdx = t34;

    // 0x1422ff04e: imul rdx, rdi
    rdx = t35;

    // 0x1422ff052: xor rdx, r9
    rdx = t36;

    // 0x1422ff05f: mov rdi, rsi
    rdi = v4904;

    // 0x1422ff062: xor rdi, rax
    rdi = t37;

    // 0x1422ff065: imul rdi, rax
    rdi = t38;

    // 0x1422ff069: mov rcx, rdi
    rcx = v5097;

    // 0x1422ff06c: shr rcx, 0x3c
    rcx = t39;

    // 0x1422ff070: mov r8, rdi
    r8 = v5097;

    // 0x1422ff073: shr r8, 0x20
    r8 = t40;

    // 0x1422ff077: shr r8, cl
    r8 = t41;

    // 0x1422ff084: xor rcx, rdx
    rcx = t42;

    // 0x1422ff087: xor r8, rdi
    r8 = t43;

    // 0x1422ff08a: imul r8, rax
    r8 = t44;

    // 0x1422ff08e: xor r8, r9
    r8 = t45;

    // 0x1422ff09b: xor rdi, r8
    rdi = t46;

    // 0x1422ff09e: xor r10, r9
    r10 = t47;

    // 0x1422ff0b2: add rax, r10
    rax = t48;

    // 0x1422ff0b7: or rdi, rcx
    rdi = t49;

    // 0x1422ff0ba: sete dl
    rdx = t50;

    // 0x1422ff0c7: xor rsi, rdi
    rsi = t51;

    // 0x1422ff0ca: imul rsi, rdi
    rsi = t52;

    // 0x1422ff0ce: mov rcx, rsi
    rcx = v5215;

    // 0x1422ff0d1: shr rcx, 0x3c
    rcx = t53;

    // 0x1422ff0d5: mov r8, rsi
    r8 = v5215;

    // 0x1422ff0d8: shr r8, 0x20
    r8 = t54;

    // 0x1422ff0dc: shr r8, cl
    r8 = t55;

    // 0x1422ff0df: xor r8, rsi
    r8 = t56;

    // 0x1422ff0e2: imul r8, rdi
    r8 = t57;

    // 0x1422ff0e6: xor r8, r9
    r8 = t58;

    // 0x1422ff0fb: sete cl
    rcx = t59;

    // 0x1422ff0fe: and ecx, edx
    rcx = t60;

    // 0x1422ff100: mov r11, rcx
    r11 = v5277;

    // 0x1422ff114: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3112;

    // 0x1422ff11b: mov r8, rsi
    r8 = v5299;

    // 0x1422ff125: mov rcx, r8
    rcx = v5310;

    // 0x1422ff12c: mov rdx, r8
    rdx = v5310;

    // 0x1422ff140: mov r10, rsi
    r10 = v5299;

    // 0x1422ff143: mov rbx, rsi
    rbx = v5299;

    // 0x1422ff14d: mov rcx, r10
    rcx = v5352;

    // 0x1422ff154: mov rsi, r10
    rsi = v5352;

    // 0x1422ff16c: imul rax, r11
    rax = t61;

    // 0x1422ff170: mov r13, qword ptr [rbp - 0x48]
    r13 = v2844;

    // 0x1422ff177: mov r9, qword ptr [rbp - 0x58]
    r9 = v2872;

    // 0x1422ff18f: sub r11, rax
    r11 = t62;

    // 0x1422ff1bc: mov rdi, rbx
    rdi = v5343;

    // 0x1422ff1c6: mov rcx, rdi
    rcx = v5491;

    // 0x1422ff1cd: mov r8, rdi
    r8 = v5491;

    // 0x1422ff20d: mov r8, rbx
    r8 = v5343;

    // 0x1422ff217: mov rcx, r8
    rcx = v5586;

    // 0x1422ff21e: mov r9, r8
    r9 = v5586;

    // 0x1422ff258: mov r8, rbx
    r8 = v5343;

    // 0x1422ff262: mov rcx, r8
    rcx = v5672;

    // 0x1422ff269: mov rbx, r8
    rbx = v5672;

    // 0x1422ff27b: mov r14, rcx
    r14 = v5710;

    // 0x1422ff296: add r11, rax
    r11 = v5403;

    // 0x1422ff299: mov rax, rbx
    rax = v5741;

    // 0x1422ff29c: sub rax, r11
    rax = t63;

    // 0x1422ff2a9: add rbx, rax
    rbx = t64;

    // 0x1422ff2ac: mov rax, qword ptr [r15 + 0x88]
    rax = v2058;

    // 0x1422ff2bd: mov rsi, rax
    rsi = v5787;

    // 0x1422ff2c0: xor rsi, rdi
    rsi = t65;

    // 0x1422ff2c3: imul rsi, rdi
    rsi = t66;

    // 0x1422ff2c7: mov rcx, rsi
    rcx = v5800;

    // 0x1422ff2ca: shr rcx, 0x3c
    rcx = t67;

    // 0x1422ff2ce: mov rdx, rsi
    rdx = v5800;

    // 0x1422ff2d1: shr rdx, 0x20
    rdx = t68;

    // 0x1422ff2d5: shr rdx, cl
    rdx = t69;

    // 0x1422ff2d8: xor rdx, rsi
    rdx = t70;

    // 0x1422ff2e5: mov r9, rax
    r9 = v5787;

    // 0x1422ff2e8: xor r9, r8
    r9 = t71;

    // 0x1422ff2eb: imul r9, r8
    r9 = t72;

    // 0x1422ff2ef: mov rcx, r9
    rcx = v5847;

    // 0x1422ff2f2: shr rcx, 0x3c
    rcx = t73;

    // 0x1422ff2f6: mov rsi, r9
    rsi = v5847;

    // 0x1422ff2f9: shr rsi, 0x20
    rsi = t74;

    // 0x1422ff2fd: shr rsi, cl
    rsi = t75;

    // 0x1422ff300: imul rdx, rdi
    rdx = t76;

    // 0x1422ff304: xor rsi, r9
    rsi = t77;

    // 0x1422ff307: imul rsi, r8
    rsi = t78;

    // 0x1422ff30f: xor rdx, rsi
    rdx = t79;

    // 0x1422ff31f: sete r10b
    r10 = t80;

    // 0x1422ff331: mov rdi, rax
    rdi = v5787;

    // 0x1422ff334: xor rdi, rdx
    rdi = t81;

    // 0x1422ff337: imul rdi, rdx
    rdi = t82;

    // 0x1422ff33b: mov rcx, rdi
    rcx = v5929;

    // 0x1422ff33e: shr rcx, 0x3c
    rcx = t83;

    // 0x1422ff342: mov r8, rdi
    r8 = v5929;

    // 0x1422ff345: shr r8, 0x20
    r8 = t84;

    // 0x1422ff349: shr r8, cl
    r8 = t85;

    // 0x1422ff34c: xor r8, rdi
    r8 = t86;

    // 0x1422ff34f: imul r8, rdx
    r8 = t87;

    // 0x1422ff353: xor r8, rsi
    r8 = t88;

    // 0x1422ff363: sete r12b
    r12 = t89;

    // 0x1422ff375: mov rdi, rax
    rdi = v5787;

    // 0x1422ff378: xor rdi, rdx
    rdi = t90;

    // 0x1422ff37b: imul rdi, rdx
    rdi = t91;

    // 0x1422ff37f: mov rcx, rdi
    rcx = v6003;

    // 0x1422ff382: shr rcx, 0x3c
    rcx = t92;

    // 0x1422ff386: mov r8, rdi
    r8 = v6003;

    // 0x1422ff389: shr r8, 0x20
    r8 = t93;

    // 0x1422ff38d: shr r8, cl
    r8 = t94;

    // 0x1422ff390: xor r8, rdi
    r8 = t95;

    // 0x1422ff393: imul r8, rdx
    r8 = t96;

    // 0x1422ff397: xor r8, rsi
    r8 = t97;

    // 0x1422ff3a7: sete r8b
    r8 = t98;

    // 0x1422ff3b9: xor rax, rdx
    rax = t99;

    // 0x1422ff3bc: imul rax, rdx
    rax = t100;

    // 0x1422ff3c0: mov rcx, rax
    rcx = v6075;

    // 0x1422ff3c3: shr rcx, 0x3c
    rcx = t101;

    // 0x1422ff3c7: mov rdi, rax
    rdi = v6075;

    // 0x1422ff3ca: shr rdi, 0x20
    rdi = t102;

    // 0x1422ff3ce: shr rdi, cl
    rdi = t103;

    // 0x1422ff3d1: mov rcx, r15
    rcx = v4902;

    // 0x1422ff3d4: mov r9, qword ptr [r15]
    r9 = v2710;

    // 0x1422ff3de: mov r9, qword ptr [r15 + 8]
    r9 = v2048;

    // 0x1422ff3e2: mov r14, qword ptr [r15 + 0x30]
    r14 = v2050;

    // 0x1422ff3ed: mov r14, qword ptr [r15 + 0x90]
    r14 = v2267;

    // 0x1422ff3fb: mov r15, qword ptr [r15 + 0xc0]
    r15 = v2390;

    // 0x1422ff409: mov r14, qword ptr [rcx + 0xe8]
    r14 = v2051;

    // 0x1422ff417: mov r14, qword ptr [rcx + 0x150]
    r14 = v2403;

    // 0x1422ff422: mov r14, qword ptr [rcx + 0x170]
    r14 = v2049;

    // 0x1422ff430: mov r15, qword ptr [rcx + 0x1a0]
    r15 = v2742;

    // 0x1422ff448: mov r15, qword ptr [rbp - 0x38]
    r15 = v2931;

    // 0x1422ff45e: mov r14, qword ptr [rbp - 0x10]
    r14 = v4595;

    // 0x1422ff46a: xor rdi, rax
    rdi = t104;

    // 0x1422ff46d: imul rdi, rdx
    rdi = t105;

    // 0x1422ff471: xor rdi, rsi
    rdi = t106;

    // 0x1422ff47b: mov rax, rdi
    rax = v6246;

    // 0x1422ff47e: sub rax, r11
    rax = t107;

    // 0x1422ff485: sub rax, rbx
    rax = v6266;

    // 0x1422ff492: mov rdi, r9
    rdi = v6119;

    // 0x1422ff495: xor rdi, rsi
    rdi = t108;

    // 0x1422ff498: imul rdi, rsi
    rdi = t109;

    // 0x1422ff49c: mov rcx, rdi
    rcx = v6304;

    // 0x1422ff49f: shr rcx, 0x3c
    rcx = t110;

    // 0x1422ff4a3: mov rdx, rdi
    rdx = v6304;

    // 0x1422ff4a6: shr rdx, 0x20
    rdx = t111;

    // 0x1422ff4aa: shr rdx, cl
    rdx = t112;

    // 0x1422ff4b7: add r14, rax
    r14 = t113;

    // 0x1422ff4ba: xor rdx, rdi
    rdx = t114;

    // 0x1422ff4bd: imul rdx, rsi
    rdx = t115;

    // 0x1422ff4cb: mov rdi, r9
    rdi = v6119;

    // 0x1422ff4ce: xor rdi, rsi
    rdi = t116;

    // 0x1422ff4d1: imul rdi, rsi
    rdi = t117;

    // 0x1422ff4d5: mov rcx, rdi
    rcx = v6365;

    // 0x1422ff4d8: shr rcx, 0x3c
    rcx = t118;

    // 0x1422ff4dc: mov rax, rdi
    rax = v6365;

    // 0x1422ff4df: shr rax, 0x20
    rax = t119;

    // 0x1422ff4e3: shr rax, cl
    rax = t120;

    // 0x1422ff4e6: xor rax, rdi
    rax = t121;

    // 0x1422ff4e9: imul rax, rsi
    rax = t122;

    // 0x1422ff4ed: mov ecx, r12d
    rcx = t123;

    // 0x1422ff4f0: and cl, r10b
    rcx = t124;

    // 0x1422ff4f3: and cl, r8b
    rcx = t125;

    // 0x1422ff4f6: movzx ecx, cl
    rcx = t126;

    // 0x1422ff508: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3032;

    // 0x1422ff519: add r12, r11
    r12 = v5759;

    // 0x1422ff526: sub rsi, r12
    rsi = t127;

    // 0x1422ff534: xor rdx, rax
    rdx = t128;

    // 0x1422ff544: setne bl
    rbx = t129;

    // 0x1422ff554: mov rdi, r9
    rdi = v6119;

    // 0x1422ff557: xor rdi, rdx
    rdi = t130;

    // 0x1422ff55a: imul rdi, rdx
    rdi = t131;

    // 0x1422ff55e: mov rcx, rdi
    rcx = v6541;

    // 0x1422ff561: shr rcx, 0x3c
    rcx = t132;

    // 0x1422ff565: mov r8, rdi
    r8 = v6541;

    // 0x1422ff568: shr r8, 0x20
    r8 = t133;

    // 0x1422ff56c: shr r8, cl
    r8 = t134;

    // 0x1422ff56f: xor r8, rdi
    r8 = t135;

    // 0x1422ff572: imul r8, rdx
    r8 = t136;

    // 0x1422ff576: xor r8, rax
    r8 = t137;

    // 0x1422ff586: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4635;

    // 0x1422ff58d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4676;

    // 0x1422ff598: setne r14b
    r14 = t138;

    // 0x1422ff5ad: mov r8, r9
    r8 = v6119;

    // 0x1422ff5b0: xor r8, rdi
    r8 = t139;

    // 0x1422ff5b3: imul r8, rdi
    r8 = t140;

    // 0x1422ff5b7: mov rcx, r8
    rcx = v6621;

    // 0x1422ff5ba: shr rcx, 0x3c
    rcx = t141;

    // 0x1422ff5be: mov r10, r8
    r10 = v6621;

    // 0x1422ff5c1: shr r10, 0x20
    r10 = t142;

    // 0x1422ff5c5: shr r10, cl
    r10 = t143;

    // 0x1422ff5d2: mov r13, qword ptr [rbp - 0x88]
    r13 = v4370;

    // 0x1422ff5dd: xor r10, r8
    r10 = t144;

    // 0x1422ff5e0: imul r10, rdi
    r10 = t145;

    // 0x1422ff5e4: xor r10, rax
    r10 = t146;

    // 0x1422ff5e7: mov eax, r14d
    rax = t147;

    // 0x1422ff5ea: or al, bl
    rax = t148;

    // 0x1422ff5f9: setne r10b
    r10 = t149;

    // 0x1422ff60e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3838;

    // 0x1422ff61c: mov rcx, rdi
    rcx = v6716;

    // 0x1422ff623: mov r14, rdi
    r14 = v6716;

    // 0x1422ff626: mov r8, rdi
    r8 = v6716;

    // 0x1422ff63a: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4946;

    // 0x1422ff641: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4430;

    // 0x1422ff661: mov rcx, r12
    rcx = v6472;

    // 0x1422ff664: neg rcx
    rcx = t150;

    // 0x1422ff667: sub rcx, rsi
    rcx = v6795;

    // 0x1422ff677: add rbx, rcx
    rbx = t151;

    // 0x1422ff684: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3112;

    // 0x1422ff692: mov rcx, r8
    rcx = v6840;

    // 0x1422ff699: mov rdx, r8
    rdx = v6840;

    // 0x1422ff6b8: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6106;

    // 0x1422ff6c9: sub rdx, r11
    rdx = t152;

    // 0x1422ff6cc: sub rdx, qword ptr [rbp - 0x68]
    rdx = v6918;

    // 0x1422ff6d0: sub rdx, qword ptr [rbp - 0x70]
    rdx = v6926;

    // 0x1422ff6d4: or al, r10b
    rax = t153;

    // 0x1422ff6d7: movzx eax, al
    rax = t154;

    // 0x1422ff6da: mov rdi, r15
    rdi = v6459;

    // 0x1422ff6f8: sub rdx, rsi
    rdx = v6934;

    // 0x1422ff6fb: sub rdx, rbx
    rdx = v6998;

    // 0x1422ff708: add rcx, rdx
    rcx = t155;

    // 0x1422ff70b: add r12, r8
    r12 = t156;

    // 0x1422ff70e: add r12, rsi
    r12 = v7024;

    // 0x1422ff711: add r12, rbx
    r12 = v7032;

    // 0x1422ff71e: add r10, r12
    r10 = t157;

    // 0x1422ff721: mov r8, qword ptr [rbp - 0x60]
    r8 = v3418;

    // 0x1422ff730: add r10, rcx
    r10 = v7050;

    // 0x1422ff737: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6173;

    // 0x1422ff73b: sub r9, rdx
    r9 = t158;

    // 0x1422ff73e: mov r12, qword ptr [rbp - 0x118]
    r12 = v5277;

    // 0x1422ff745: mov rcx, r12
    rcx = v7111;

    // 0x1422ff748: imul rcx, r9
    rcx = t159;

    // 0x1422ff74c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3436;

    // 0x1422ff753: sub rsi, rdx
    rsi = t160;

    // 0x1422ff756: add rdx, rcx
    rdx = t161;

    // 0x1422ff759: sub rsi, rcx
    rsi = t162;

    // 0x1422ff75c: sub r9, rcx
    r9 = t163;

    // 0x1422ff75f: mov r14, qword ptr [rbp - 0x120]
    r14 = v5413;

    // 0x1422ff76a: add rdx, rsi
    rdx = v7129;

    // 0x1422ff76d: sub r9, rsi
    r9 = v7145;

    // 0x1422ff770: mov r15, r14
    r15 = v7153;

    // 0x1422ff773: or r15, r12
    r15 = v7111;

    // 0x1422ff780: imul r13, r12
    r13 = t164;

    // 0x1422ff78e: add rsi, r13
    rsi = t165;

    // 0x1422ff79c: sub r13, rsi
    r13 = v7186;

    // 0x1422ff7a9: add rcx, r13
    rcx = t166;

    // 0x1422ff7ac: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5710;

    // 0x1422ff7bb: sub r13, rcx
    r13 = v7215;

    // 0x1422ff7c8: add rsi, r13
    rsi = t167;

    // 0x1422ff7cb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6426;

    // 0x1422ff7d7: sub r13, rsi
    r13 = v7250;

    // 0x1422ff7e4: add rbx, r13
    rbx = t168;

    // 0x1422ff7e7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6490;

    // 0x1422ff7f3: sub r13, rbx
    r13 = v7285;

    // 0x1422ff807: add rbx, r13
    rbx = t169;

    // 0x1422ff815: mov rbx, rax
    rbx = v6987;

    // 0x1422ff818: or rbx, r8
    rbx = v7060;

    // 0x1422ff81b: or rsi, rcx
    rsi = v7268;

    // 0x1422ff81e: or rsi, rbx
    rsi = v7366;

    // 0x1422ff821: or r15, rdi
    r15 = v7177;

    // 0x1422ff824: or r15, rsi
    r15 = v7387;

    // 0x1422ff827: or rsi, rdi
    rsi = v7233;

    // 0x1422ff82e: add r9, rdx
    r9 = v7159;

    // 0x1422ff831: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x1422ff83c: mov r10, rax
    r10 = v7420;

    // 0x1422ff849: mov r8, qword ptr [rbp - 0x48]
    r8 = v2844;

    // 0x1422ff850: mov rax, qword ptr [rbp - 0x128]
    rax = v6121;

    // 0x1422ff857: sub rax, rcx
    rax = t170;

    // 0x1422ff864: add rdx, rax
    rdx = t171;

    // 0x1422ff867: mov rdi, r12
    rdi = v7111;

    // 0x1422ff86a: imul rdi, rdx
    rdi = t172;

    // 0x1422ff87e: sub r9, rdi
    r9 = t173;

    // 0x1422ff88b: add rax, r9
    rax = t174;

    // 0x1422ff88e: sub rdx, rdi
    rdx = t175;

    // 0x1422ff891: add rdi, rcx
    rdi = t176;

    // 0x1422ff898: sub rdx, rax
    rdx = v7518;

    // 0x1422ff89b: add rdi, rax
    rdi = v7526;

    // 0x1422ff8a8: add rax, rdi
    rax = t177;

    // 0x1422ff8af: add rax, rdx
    rax = v7556;

    // 0x1422ff8c6: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6134;

    // 0x1422ff8d3: mov rcx, rdx
    rcx = v7614;

    // 0x1422ff8dd: or rax, rcx
    rax = v7641;

    // 0x1422ff8eb: or rcx, qword ptr [rbp - 0x170]
    rcx = v3002;

    // 0x1422ff8f2: or rcx, rbx
    rcx = v7663;

    // 0x1422ff8fc: add rdx, rax
    rdx = v7643;

    // 0x1422ff913: mov r11, qword ptr [rbp - 0x140]
    r11 = v6160;

    // 0x1422ff91a: sub r11, rcx
    r11 = t178;

    // 0x1422ff927: add r11, rax
    r11 = t179;

    // 0x1422ff92a: mov rdx, r12
    rdx = v7111;

    // 0x1422ff92d: imul rdx, r11
    rdx = t180;

    // 0x1422ff941: sub rdi, rdx
    rdi = t181;

    // 0x1422ff94e: add r9, rdi
    r9 = t182;

    // 0x1422ff955: sub r11, rdx
    r11 = t183;

    // 0x1422ff958: sub r11, r9
    r11 = v7782;

    // 0x1422ff968: add rdx, rdi
    rdx = v7739;

    // 0x1422ff96b: add rdx, r9
    rdx = v7808;

    // 0x1422ff972: add rdx, r11
    rdx = v7816;

    // 0x1422ff97c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3457;

    // 0x1422ff983: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4946;

    // 0x1422ff98d: imul r15, rdx
    r15 = t184;

    // 0x1422ff991: add r15, r9
    r15 = t185;

    // 0x1422ff99b: mov r9, qword ptr [rbp - 0x148]
    r9 = v6186;

    // 0x1422ff9a2: sub r9, rcx
    r9 = t186;

    // 0x1422ff9a5: add r9, rax
    r9 = t187;

    // 0x1422ff9c2: imul r11, r12
    r11 = t188;

    // 0x1422ff9c6: imul r12, r9
    r12 = t189;

    // 0x1422ff9ca: sub rax, r12
    rax = t190;

    // 0x1422ff9d7: add rdx, rax
    rdx = t191;

    // 0x1422ff9de: sub r9, r12
    r9 = t192;

    // 0x1422ff9e1: sub r9, rdx
    r9 = v7949;

    // 0x1422ff9e8: add r12, rdi
    r12 = v7923;

    // 0x1422ff9eb: add r12, rdx
    r12 = v7969;

    // 0x1422ff9ee: add r12, r9
    r12 = v7977;

    // 0x1422ffa20: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6106;

    // 0x1422ffa3a: mov rax, qword ptr [rbp - 0x58]
    rax = v2872;

    // 0x1422ffa62: mov cl, byte ptr [rbp - 0x88]
    rcx = t193;

    // 0x1422ffa68: or cl, byte ptr [rbp - 0xa8]
    rcx = t194;

    // 0x1422ffa6e: or cl, byte ptr [rbp - 1]
    rcx = t195;

    // 0x1422ffa71: movzx ebx, cl
    rbx = t196;

    // 0x1422ffa74: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3032;

    // 0x1422ffacd: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3436;

    // 0x1422ffae1: mov r15, qword ptr [rbp - 0x168]
    r15 = v4174;

    // 0x1422ffae8: lea ecx, [r8 + r15]
    rcx = t197;

    // 0x1422ffafc: mov r13, qword ptr [rbp - 0x30]
    r13 = v6899;

    // 0x1422ffb14: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x1422ffb39: mov rcx, r14
    rcx = v8245;

    // 0x1422ffb44: mov r14, qword ptr [rbp - 0x10]
    r14 = v6426;

    // 0x1422ffb4c: shr r15, 0x20
    r15 = t198;

    // 0x1422ffb52: add r15d, eax
    r15 = t199;

    // 0x1422ffb65: mov r9, qword ptr [rbp - 0x30]
    r9 = v6899;

    // 0x1422ffb89: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1422ffb9f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6106;

    // 0x1422ffba9: add rcx, qword ptr [rbp - 0x160]
    rcx = t200;

    // 0x1422ffbba: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2844;

    // 0x1422ffbcb: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6147;

    // 0x1422ffbdb: sub al, cl
    rax = t201;

    // 0x1422ffbe4: add sil, cl
    rsi = t202;

    // 0x1422ffbe7: shr rcx, 8
    rcx = t203;

    // 0x1422ffbef: sub r8, rcx
    r8 = t204;

    // 0x1422ffbf9: add r8, rcx
    r8 = v8646;

    // 0x1422ffbfc: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6199;

    // 0x1422ffc09: sub rcx, r8
    rcx = t205;

    // 0x1422ffc10: mov rbx, rcx
    rbx = v8701;

    // 0x1422ffc25: mov r9, rcx
    r9 = v8711;

    // 0x1422ffc28: sub r9, r8
    r9 = t206;

    // 0x1422ffc2b: add r8, rbx
    r8 = v8674;

    // 0x1422ffc2e: sub r9, rbx
    r9 = v8715;

    // 0x1422ffc31: mov r15, qword ptr [rbp - 0x38]
    r15 = v6490;

    // 0x1422ffc39: add r9, r8
    r9 = v8723;

    // 0x1422ffc3c: mov r8b, byte ptr [rbp - 3]
    r8 = t207;

    // 0x1422ffc40: and r8b, byte ptr [rbp - 4]
    r8 = t208;

    // 0x1422ffc4a: sub al, sil
    rax = t209;

    // 0x1422ffc53: sub dil, sil
    rdi = t210;

    // 0x1422ffc56: add sil, al
    rsi = t202;

    // 0x1422ffc59: sub dil, al
    rdi = t210;

    // 0x1422ffc5c: add dil, 0xb8
    rdi = t211;

    // 0x1422ffc60: mov eax, edi
    rax = t212;

    // 0x1422ffc62: mul r15b
    rax = t213;

    // 0x1422ffc65: add al, sil
    rax = t214;

    // 0x1422ffc70: mov rax, r9
    rax = v8745;

    // 0x1422ffc73: shr rax, 0x30
    rax = t215;

    // 0x1422ffc87: shr r9, 0x20
    r9 = t216;

    // 0x1422ffc9f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3112;

    // 0x1422ffcc8: mov rcx, rdi
    rcx = v8883;

    // 0x1422ffcd6: add rcx, rsi
    rcx = v8942;

    // 0x1422ffce1: mov rax, rcx
    rax = v8970;

    // 0x1422ffcf8: mov rax, rcx
    rax = v8970;

    // 0x1422ffd15: add rax, qword ptr [rbp - 0xb0]
    rax = t217;

    // 0x1422ffd24: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7349;

    // 0x1422ffd2b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7320;

    // 0x1422ffd32: sub rdx, rcx
    rdx = v9047;

    // 0x1422ffd3f: add rax, rdx
    rax = t218;

    // 0x1422ffd47: add r11, qword ptr [rbp - 0xe0]
    r11 = t219;

    // 0x1422ffd4e: add r11, qword ptr [rbp - 0x90]
    r11 = v9071;

    // 0x1422ffd55: add r11, qword ptr [rbp - 0x80]
    r11 = v9079;

    // 0x1422ffd59: add r11, qword ptr [rbp - 0x78]
    r11 = v9087;

    // 0x1422ffd5d: add r11, qword ptr [rbp - 0x70]
    r11 = v9095;

    // 0x1422ffd61: add r11, rcx
    r11 = v9103;

    // 0x1422ffd64: add r11, rax
    r11 = v9111;

    // 0x1422ffd71: add rax, r11
    rax = t220;

    // 0x1422ffd74: add rax, qword ptr [rbp - 0x68]
    rax = t221;

    // 0x1422ffd7f: pop rbp
    rbp = v2057;

    // 0x14047d52f: mov rsp, r12
    rsp = v8560;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7412;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7568;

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
    r9 = v7828;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7863;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7985;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047d53f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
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
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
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
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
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
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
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

    // 0x1403bbdd1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ffd5b4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ffd5c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141ffd5d4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141ffd5e6: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141ffd5fb: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1422fe974: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422fe987: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x1422fe9ac: cmp r8, rax
    *(bytes<0>*)<sym> = 0xca1471a59d73444e;

    // 0x1422fe9b5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2872;

    // 0x1422fe9e8: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2931;

    // 0x1422fe9ec: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x39;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xbb;
    *(uint8_t*)0x7fff001fedec = 0x8f;
    *(uint8_t*)0x7fff001fedeb = 0x9e;
    *(uint8_t*)0x7fff001fedea = 0x6d;
    *(uint8_t*)0x7fff001fede9 = 0xd4;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x1422fe9fd: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x10;

    // 0x1422fea0f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x93ae3898db966c63;

    // 0x1422fea15: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3002;

    // 0x1422fea28: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x93ae3898db966c64;

    // 0x1422fea2e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3032;

    // 0x1422fea42: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xf0;
    *(uint8_t*)0x7fff001fee1e = 0x7c;
    *(uint8_t*)0x7fff001fee1d = 0xe7;
    *(uint8_t*)0x7fff001fee1c = 0x14;
    *(uint64_t*)0x7fff001fee18 = v3047;

    // 0x1422fea63: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
    *(uint64_t*)0x7fff001fee20 = v3087;

    // 0x1422fead7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe812c8fdb243e6e8;

    // 0x1422feae7: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0xb2;
    *(uint8_t*)0x7fff001fed6e = 0xae;
    *(uint8_t*)0x7fff001fed6d = 0x99;
    *(uint8_t*)0x7fff001fed6c = 0x89;
    *(uint8_t*)0x7fff001fed6b = 0x2f;
    *(uint8_t*)0x7fff001fed6a = 0x7f;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3112;

    // 0x1422feb13: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3197;

    // 0x1422feb21: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3f2ac3a8d2ab5b08;

    // 0x1422feb64: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x87e00c38b90bfcd9;

    // 0x1422feb6f: mov dword ptr [rbp - 0xd4], eax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1422feb79: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1422feb81: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3418;

    // 0x1422febae: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3457;

    // 0x1422febbc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x13;
    *(uint8_t*)0x7fff001fed3e = 0x41;
    *(uint8_t*)0x7fff001fed3d = 0x80;
    *(uint8_t*)0x7fff001fed3c = 0x81;
    *(uint8_t*)0x7fff001fed3b = 0x6d;
    *(uint8_t*)0x7fff001fed3a = 0xef;
    *(uint8_t*)0x7fff001fed39 = 0x9a;
    *(uint64_t*)0x7fff001fed38 = v3436;

    // 0x1422febc9: test r15d, r15d
    *(bytes<0>*)<sym> = 0x1065e0;

    // 0x1422febd2: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422febff: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1422fec0c: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fec15: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fec2b: test r8d, r8d
    *(bytes<0>*)<sym> = 0x13fbf49;

    // 0x1422feccb: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd5997fc3a790aaae;

    // 0x1422fecd1: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1422fece8: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3838;

    // 0x1422fed18: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xca;
    *(uint8_t*)0x7fff001fed96 = 0x5f;
    *(uint8_t*)0x7fff001fed95 = 0x76;
    *(uint8_t*)0x7fff001fed94 = 0xd1;
    *(uint64_t*)0x7fff001fed90 = v3894;

    // 0x1422fed2e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x411ad07777f01367;

    // 0x1422fed34: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1422fed79: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7a9b4c2bbffc1eeb;

    // 0x1422fed80: mov dword ptr [rbp - 0x1c], r10d
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1422fed9e: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t313;
    *(uint8_t*)0x7fff001fecce = t314;
    *(uint8_t*)0x7fff001feccd = t315;
    *(uint8_t*)0x7fff001feccc = t316;
    *(uint8_t*)0x7fff001feccb = t317;
    *(uint8_t*)0x7fff001fecca = t318;
    *(uint8_t*)0x7fff001fecc9 = t319;
    *(uint64_t*)0x7fff001fecc8 = v4174;

    // 0x1422fedba: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint64_t*)0x7fff001fee20 = v4209;

    // 0x1422fee3f: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xfd;
    *(uint8_t*)0x7fff001fedae = 0x2c;
    *(uint8_t*)0x7fff001fedad = 0x3f;
    *(uint8_t*)0x7fff001fedac = 0xf5;
    *(uint8_t*)0x7fff001fedab = 0xb3;
    *(uint8_t*)0x7fff001fedaa = 0xdf;
    *(uint8_t*)0x7fff001feda9 = 0xcc;
    *(uint64_t*)0x7fff001feda8 = v4370;

    // 0x1422fee70: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4430;

    // 0x1422fef00: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4595;

    // 0x1422fef1a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x3b;
    *(uint8_t*)0x7fff001fed8a = 0xae;
    *(uint8_t*)0x7fff001fed89 = 0x42;
    *(uint64_t*)0x7fff001fed88 = v4635;

    // 0x1422fef33: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4676;

    // 0x1422fef39: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fef73: cmp r13, rdi
    *(bytes<0>*)<sym> = v4491;

    // 0x1422fef79: cmp rcx, rdi
    *(bytes<0>*)<sym> = v4533;

    // 0x1422fef9f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fefe9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x94;
    *(uint8_t*)0x7fff001fed4e = 0xda;
    *(uint8_t*)0x7fff001fed4d = 0x2e;
    *(uint8_t*)0x7fff001fed4c = 0x9e;
    *(uint8_t*)0x7fff001fed4b = 0xa4;
    *(uint8_t*)0x7fff001fed4a = 0xe4;
    *(uint8_t*)0x7fff001fed49 = 0x78;
    *(uint64_t*)0x7fff001fed48 = v4946;

    // 0x1422ff0a1: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t327;
    *(uint8_t*)0x7fff001fecd6 = t328;
    *(uint8_t*)0x7fff001fecd5 = t329;
    *(uint8_t*)0x7fff001fecd4 = t330;
    *(uint8_t*)0x7fff001fecd3 = t331;
    *(uint8_t*)0x7fff001fecd2 = t332;
    *(uint8_t*)0x7fff001fecd1 = t333;
    *(uint64_t*)0x7fff001fecd0 = v5162;

    // 0x1422ff0f3: cmp r8, rcx
    *(bytes<0>*)<sym> = t334;

    // 0x1422ff0fe: and ecx, edx
    *(bytes<0>*)<sym> = t335;

    // 0x1422ff103: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t336;
    *(uint8_t*)0x7fff001fed1e = t337;
    *(uint8_t*)0x7fff001fed1d = t338;
    *(uint8_t*)0x7fff001fed1c = t339;
    *(uint8_t*)0x7fff001fed1b = t340;
    *(uint8_t*)0x7fff001fed1a = t341;
    *(uint8_t*)0x7fff001fed19 = t342;
    *(uint64_t*)0x7fff001fed18 = v5277;

    // 0x1422ff17e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5413;

    // 0x1422ff1a5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x471287b3be04acc4;

    // 0x1422ff1f3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7702ecf41d75e837;

    // 0x1422ff1fd: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1422ff23e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa585b33a769106e7;

    // 0x1422ff248: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1422ff27e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5710;

    // 0x1422ff28f: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x52;
    *(uint8_t*)0x7fff001fecde = 0x94;
    *(uint8_t*)0x7fff001fecdd = 0xad;
    *(uint8_t*)0x7fff001fecdc = 0xeb;
    *(uint8_t*)0x7fff001fecdb = 0x32;
    *(uint8_t*)0x7fff001fecda = 0x8f;
    *(uint8_t*)0x7fff001fecd9 = 0x51;
    *(uint64_t*)0x7fff001fecd8 = v5741;

    // 0x1422ff31c: cmp rdx, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x1422ff323: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t344;
    *(uint8_t*)0x7fff001fee2e = t344;

    // 0x1422ff360: cmp r8, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x1422ff367: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t346;
    *(uint8_t*)0x7fff001fee2c = t346;

    // 0x1422ff3a4: cmp r8, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x1422ff3ab: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t348;
    *(uint8_t*)0x7fff001fee2d = t348;

    // 0x1422ff3d7: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xa3;
    *(uint8_t*)0x7fff001fed7e = 0x1e;
    *(uint8_t*)0x7fff001fed7d = 0xc4;
    *(uint8_t*)0x7fff001fed7c = 0x55;
    *(uint8_t*)0x7fff001fed7b = 0xc0;
    *(uint8_t*)0x7fff001fed7a = 0xd3;
    *(uint8_t*)0x7fff001fed79 = 0x80;
    *(uint64_t*)0x7fff001fed78 = v6106;

    // 0x1422ff3e6: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t349;
    *(uint8_t*)0x7fff001fed0e = t350;
    *(uint8_t*)0x7fff001fed0d = t351;
    *(uint8_t*)0x7fff001fed0c = t352;
    *(uint8_t*)0x7fff001fed0b = t353;
    *(uint8_t*)0x7fff001fed0a = t354;
    *(uint8_t*)0x7fff001fed09 = t355;
    *(uint64_t*)0x7fff001fed08 = v6121;

    // 0x1422ff3f4: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6134;

    // 0x1422ff402: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v6147;

    // 0x1422ff410: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t356;
    *(uint8_t*)0x7fff001fecf6 = t357;
    *(uint8_t*)0x7fff001fecf5 = t358;
    *(uint8_t*)0x7fff001fecf4 = t359;
    *(uint8_t*)0x7fff001fecf3 = t360;
    *(uint8_t*)0x7fff001fecf2 = t361;
    *(uint8_t*)0x7fff001fecf1 = t362;
    *(uint64_t*)0x7fff001fecf0 = v6160;

    // 0x1422ff41e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t363;
    *(uint8_t*)0x7fff001fedbe = t364;
    *(uint8_t*)0x7fff001fedbd = t365;
    *(uint8_t*)0x7fff001fedbc = t366;
    *(uint8_t*)0x7fff001fedbb = t367;
    *(uint8_t*)0x7fff001fedba = t368;
    *(uint8_t*)0x7fff001fedb9 = t369;
    *(uint64_t*)0x7fff001fedb8 = v6173;

    // 0x1422ff429: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t370;
    *(uint8_t*)0x7fff001fecee = t371;
    *(uint8_t*)0x7fff001feced = t372;
    *(uint8_t*)0x7fff001fecec = t373;
    *(uint8_t*)0x7fff001feceb = t374;
    *(uint8_t*)0x7fff001fecea = t375;
    *(uint8_t*)0x7fff001fece9 = t376;
    *(uint64_t*)0x7fff001fece8 = v6186;

    // 0x1422ff437: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x78;
    *(uint8_t*)0x7fff001fece6 = 0x91;
    *(uint8_t*)0x7fff001fece5 = 0xc6;
    *(uint8_t*)0x7fff001fece4 = 0x28;
    *(uint8_t*)0x7fff001fece3 = 0xbd;
    *(uint8_t*)0x7fff001fece2 = 0xaa;
    *(uint8_t*)0x7fff001fece1 = 0xb7;
    *(uint64_t*)0x7fff001fece0 = v6199;

    // 0x1422ff453: mov dword ptr [rcx + r15], r14d
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x10;
    *(uint32_t*)0x7fff001ff028 = 0x10;

    // 0x1422ff466: mov byte ptr [r14 + rcx], r15b
    *(uint8_t*)0x7fff001fed30 = 0xef;

    // 0x1422ff474: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t377;
    *(uint8_t*)0x7fff001fed86 = t378;
    *(uint8_t*)0x7fff001fed85 = t379;
    *(uint8_t*)0x7fff001fed84 = t380;
    *(uint8_t*)0x7fff001fed83 = t381;
    *(uint8_t*)0x7fff001fed82 = t382;
    *(uint8_t*)0x7fff001fed81 = t383;
    *(uint64_t*)0x7fff001fed80 = v6246;

    // 0x1422ff481: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v5891;

    // 0x1422ff4ed: mov ecx, r12d
    *(bytes<0>*)<sym> = t384;

    // 0x1422ff4f6: movzx ecx, cl
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x1422ff4fc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6426;

    // 0x1422ff504: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v6444;

    // 0x1422ff52c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6490;

    // 0x1422ff541: cmp rdx, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x1422ff547: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t388;
    *(uint8_t*)0x7fff001fee2f = t388;

    // 0x1422ff583: cmp r8, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x1422ff5d9: mov dword ptr [rcx + r13], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x1422ff5e7: mov eax, r14d
    *(bytes<0>*)<sym> = t390;

    // 0x1422ff5f6: cmp r10, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x1422ff648: mov qword ptr [rcx + rbx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x94;
    *(uint8_t*)0x7fff001ff00e = 0xda;
    *(uint8_t*)0x7fff001ff00d = 0x2e;
    *(uint8_t*)0x7fff001ff00c = 0x9e;
    *(uint8_t*)0x7fff001ff00b = 0xa4;
    *(uint8_t*)0x7fff001ff00a = 0xe4;
    *(uint8_t*)0x7fff001ff009 = 0x78;
    *(uint64_t*)0x7fff001ff008 = v6749;

    // 0x1422ff65a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x98;
    *(uint8_t*)0x7fff001fed9e = 0x4f;
    *(uint8_t*)0x7fff001fed9d = 0x76;
    *(uint8_t*)0x7fff001fed9c = 0xc7;
    *(uint8_t*)0x7fff001fed9b = 0x9c;
    *(uint8_t*)0x7fff001fed9a = 0x51;
    *(uint8_t*)0x7fff001fed99 = 0xea;
    *(uint64_t*)0x7fff001fed98 = v6775;

    // 0x1422ff6c5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x80;
    *(uint8_t*)0x7fff001fee06 = 0x24;
    *(uint8_t*)0x7fff001fee05 = 0xfb;
    *(uint8_t*)0x7fff001fee04 = 0x8b;
    *(uint8_t*)0x7fff001fee03 = 0x3;
    *(uint8_t*)0x7fff001fee02 = 0x29;
    *(uint8_t*)0x7fff001fee01 = 0x25;
    *(uint64_t*)0x7fff001fee00 = v6899;

    // 0x1422ff6d7: movzx eax, al
    *(bytes<0>*)<sym> = t392;
    *(bytes<0>*)<sym> = t393;

    // 0x1422ff6ec: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1422ff72c: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7060;

    // 0x1422ff733: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t394;
    *(uint8_t*)0x7fff001fedce = t395;
    *(uint8_t*)0x7fff001fedcd = t396;
    *(uint8_t*)0x7fff001fedcc = t397;
    *(uint8_t*)0x7fff001fedcb = t398;
    *(uint8_t*)0x7fff001fedca = t399;
    *(uint8_t*)0x7fff001fedc9 = t400;
    *(uint64_t*)0x7fff001fedc8 = v7082;

    // 0x1422ff795: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7200;

    // 0x1422ff7b7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7235;

    // 0x1422ff7d3: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7270;

    // 0x1422ff7ef: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7305;

    // 0x1422ff7f6: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t401;
    *(uint8_t*)0x7fff001fed2e = t402;
    *(uint8_t*)0x7fff001fed2d = t403;
    *(uint8_t*)0x7fff001fed2c = t404;
    *(uint8_t*)0x7fff001fed2b = t405;
    *(uint8_t*)0x7fff001fed2a = t406;
    *(uint8_t*)0x7fff001fed29 = t407;
    *(uint64_t*)0x7fff001fed28 = v7320;

    // 0x1422ff80e: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7349;

    // 0x1422ff835: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t394;
    *(uint8_t*)0x7fff001fee46 = t395;
    *(uint8_t*)0x7fff001fee45 = t396;
    *(uint8_t*)0x7fff001fee44 = t397;
    *(uint8_t*)0x7fff001fee43 = t398;
    *(uint8_t*)0x7fff001fee42 = t399;
    *(uint8_t*)0x7fff001fee41 = t400;
    *(uint64_t*)0x7fff001fee40 = v7082;

    // 0x1422ff838: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v7412;

    // 0x1422ff8b2: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
    *(uint64_t*)0x7fff001fee70 = v7568;

    // 0x1422ff8ff: mov qword ptr [r10 + 0x90], rdx
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7689;

    // 0x1422ff975: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t422;
    *(uint8_t*)0x7fff001fef2e = t423;
    *(uint8_t*)0x7fff001fef2d = t424;
    *(uint8_t*)0x7fff001fef2c = t425;
    *(uint8_t*)0x7fff001fef2b = t426;
    *(uint8_t*)0x7fff001fef2a = t427;
    *(uint8_t*)0x7fff001fef29 = t428;
    *(uint64_t*)0x7fff001fef28 = v7828;

    // 0x1422ff994: mov qword ptr [r10 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t429;
    *(uint8_t*)0x7fff001fef36 = t430;
    *(uint8_t*)0x7fff001fef35 = t431;
    *(uint8_t*)0x7fff001fef34 = t432;
    *(uint8_t*)0x7fff001fef33 = t433;
    *(uint8_t*)0x7fff001fef32 = t434;
    *(uint8_t*)0x7fff001fef31 = t435;
    *(uint64_t*)0x7fff001fef30 = v7863;

    // 0x1422ff9f1: mov qword ptr [r10 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
    *(uint64_t*)0x7fff001fefb0 = v7985;

    // 0x1422ffa4b: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1422ffa71: movzx ebx, cl
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x1422ffa95: and byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1422ffae8: lea ecx, [r8 + r15]
    *(bytes<0>*)<sym> = t445;

    // 0x1422ffb18: mov dword ptr [rcx + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = 0xac;
    *(uint8_t*)0x7fff001fefda = 0x53;
    *(uint8_t*)0x7fff001fefd9 = 0x7e;
    *(uint32_t*)0x7fff001fefd8 = 0xac537eac;

    // 0x1422ffb52: add r15d, eax
    *(bytes<0>*)<sym> = t446;

    // 0x1422ffb8d: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0xa6;
    *(uint8_t*)0x7fff001fefde = 0xbb;
    *(uint8_t*)0x7fff001fefdd = 0x99;
    *(uint8_t*)0x7fff001fefdc = 0x3b;
    *(uint32_t*)0x7fff001fefdc = 0xa6bb993b;

    // 0x1422ffc60: mov eax, edi
    *(bytes<0>*)<sym> = t447;

    // 0x1422ffc77: mov byte ptr [r12 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = t448;
    *(uint8_t*)0x7fff001fefe7 = t448;

    // 0x1422ffc7f: mov dword ptr [r12 + 0x1a1], r9d
    *(uint8_t*)0x7fff001fefe4 = t449;
    *(uint8_t*)0x7fff001fefe3 = t450;
    *(uint8_t*)0x7fff001fefe2 = t451;
    *(uint8_t*)0x7fff001fefe1 = t452;
    *(uint32_t*)0x7fff001fefe1 = t453;

    // 0x1422ffc8b: mov word ptr [r12 + 0x1a5], r9w
    *(uint8_t*)0x7fff001fefe6 = t454;
    *(uint8_t*)0x7fff001fefe5 = t455;
    *(uint16_t*)0x7fff001fefe5 = t456;

    // 0x1422ffce8: mov byte ptr [r12 + 0x1af], al
    *(uint8_t*)0x7fff001fefef = 0x0;

    // 0x1422ffcf0: mov dword ptr [r12 + 0x1a9], ecx
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x47;
    *(uint8_t*)0x7fff001fefe9 = 0xdf;
    *(uint32_t*)0x7fff001fefe9 = 0x14047df;

    // 0x1422ffcff: mov word ptr [r12 + 0x1ad], ax
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint16_t*)0x7fff001fefed = 0x0;

    // 0x1422ffd1c: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t457;
    *(uint8_t*)0x7fff001feff6 = t458;
    *(uint8_t*)0x7fff001feff5 = t459;
    *(uint8_t*)0x7fff001feff4 = t460;
    *(uint8_t*)0x7fff001feff3 = t461;
    *(uint8_t*)0x7fff001feff2 = t462;
    *(uint8_t*)0x7fff001feff1 = t463;
    *(uint64_t*)0x7fff001feff0 = v9026;

    // 0x14047d532: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x14047d537;

    // 0x14047d53f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x14047d543;

    // 0x94da2e9ea4e478d2: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t464;
    *(uint8_t*)0x94da2e9ea4e478d2 = t464;

    // 0x94da2e9ea4e478d4: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t465;
    *(uint8_t*)0x94da2e9ea4e478d2 = t465;

    // 0x94da2e9ea4e478d6: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t466;
    *(uint8_t*)0x94da2e9ea4e478d2 = t466;

    // 0x94da2e9ea4e478d8: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t467;
    *(uint8_t*)0x94da2e9ea4e478d2 = t467;

    // 0x94da2e9ea4e478da: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t468;
    *(uint8_t*)0x94da2e9ea4e478d2 = t468;

    // 0x94da2e9ea4e478dc: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t469;
    *(uint8_t*)0x94da2e9ea4e478d2 = t469;

    // 0x94da2e9ea4e478de: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t470;
    *(uint8_t*)0x94da2e9ea4e478d2 = t470;

    // 0x94da2e9ea4e478e0: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t471;
    *(uint8_t*)0x94da2e9ea4e478d2 = t471;

    // 0x94da2e9ea4e478e2: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t472;
    *(uint8_t*)0x94da2e9ea4e478d2 = t472;

    // 0x94da2e9ea4e478e4: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t473;
    *(uint8_t*)0x94da2e9ea4e478d2 = t473;

    // 0x94da2e9ea4e478e6: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t474;
    *(uint8_t*)0x94da2e9ea4e478d2 = t474;

    // 0x94da2e9ea4e478e8: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t475;
    *(uint8_t*)0x94da2e9ea4e478d2 = t475;

    // 0x94da2e9ea4e478ea: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t476;
    *(uint8_t*)0x94da2e9ea4e478d2 = t476;

    // 0x94da2e9ea4e478ec: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t477;
    *(uint8_t*)0x94da2e9ea4e478d2 = t477;

    // 0x94da2e9ea4e478ee: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t478;
    *(uint8_t*)0x94da2e9ea4e478d2 = t478;

    // 0x94da2e9ea4e478f0: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t479;
    *(uint8_t*)0x94da2e9ea4e478d2 = t479;

    // 0x94da2e9ea4e478f2: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t480;
    *(uint8_t*)0x94da2e9ea4e478d2 = t480;

    // 0x94da2e9ea4e478f4: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t481;
    *(uint8_t*)0x94da2e9ea4e478d2 = t481;

    // 0x94da2e9ea4e478f6: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t482;
    *(uint8_t*)0x94da2e9ea4e478d2 = t482;

    // 0x94da2e9ea4e478f8: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t483;
    *(uint8_t*)0x94da2e9ea4e478d2 = t483;

    // 0x94da2e9ea4e478fa: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t484;
    *(uint8_t*)0x94da2e9ea4e478d2 = t484;

    // 0x94da2e9ea4e478fc: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t485;
    *(uint8_t*)0x94da2e9ea4e478d2 = t485;

    // 0x94da2e9ea4e478fe: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t486;
    *(uint8_t*)0x94da2e9ea4e478d2 = t486;

    // 0x94da2e9ea4e47900: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t487;
    *(uint8_t*)0x94da2e9ea4e478d2 = t487;

    // 0x94da2e9ea4e47902: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t488;
    *(uint8_t*)0x94da2e9ea4e478d2 = t488;

    // 0x94da2e9ea4e47904: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t489;
    *(uint8_t*)0x94da2e9ea4e478d2 = t489;

    // 0x94da2e9ea4e47906: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t490;
    *(uint8_t*)0x94da2e9ea4e478d2 = t490;

    // 0x94da2e9ea4e47908: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t491;
    *(uint8_t*)0x94da2e9ea4e478d2 = t491;

    // 0x94da2e9ea4e4790a: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t492;
    *(uint8_t*)0x94da2e9ea4e478d2 = t492;

    // 0x94da2e9ea4e4790c: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t493;
    *(uint8_t*)0x94da2e9ea4e478d2 = t493;

    // 0x94da2e9ea4e4790e: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t494;
    *(uint8_t*)0x94da2e9ea4e478d2 = t494;

    // 0x94da2e9ea4e47910: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t495;
    *(uint8_t*)0x94da2e9ea4e478d2 = t495;

    // 0x94da2e9ea4e47912: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t496;
    *(uint8_t*)0x94da2e9ea4e478d2 = t496;

    // 0x94da2e9ea4e47914: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t497;
    *(uint8_t*)0x94da2e9ea4e478d2 = t497;

    // 0x94da2e9ea4e47916: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t498;
    *(uint8_t*)0x94da2e9ea4e478d2 = t498;

    // 0x94da2e9ea4e47918: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t499;
    *(uint8_t*)0x94da2e9ea4e478d2 = t499;

    // 0x94da2e9ea4e4791a: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t500;
    *(uint8_t*)0x94da2e9ea4e478d2 = t500;

    // 0x94da2e9ea4e4791c: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t501;
    *(uint8_t*)0x94da2e9ea4e478d2 = t501;

    // 0x94da2e9ea4e4791e: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t502;
    *(uint8_t*)0x94da2e9ea4e478d2 = t502;

    // 0x94da2e9ea4e47920: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t503;
    *(uint8_t*)0x94da2e9ea4e478d2 = t503;

    // 0x94da2e9ea4e47922: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t504;
    *(uint8_t*)0x94da2e9ea4e478d2 = t504;

    // 0x94da2e9ea4e47924: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t505;
    *(uint8_t*)0x94da2e9ea4e478d2 = t505;

    // 0x94da2e9ea4e47926: add byte ptr [rax], al
    *(uint8_t*)0x94da2e9ea4e478d2 = t506;
    *(uint8_t*)0x94da2e9ea4e478d2 = t506;
```
