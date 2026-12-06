# Devirtualized pseudocode — chain bdll_1803cf118

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cf118` |
| seed | `0x481260e477a6bb3b` |
| insns_emulated | `1071` |
| expected_insns | `933` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 1260 |
| stmts after lifting | 2212 |
| constant-only writes before fold | 1187 |
| constant-only writes after fold  | 1187 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 664 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x0)
    t2 = (v3412 - v3414)
    t3 = (v3424 + v3414)
    t4 = (v3544 - v3553)
    t5 = (v3555 + v3535)
    t6 = (v3553 + v3571)
    t7 = (v3571 + v3424)
    t8 = -(v3615)
    t9 = concat(extract<63:8>(v2051), 0x1)
   t10 = zext<?>(v3755)
   t11 = zext<?>(v3758)
   t12 = zext<?>(v3768)
   t13 = zext<?>(v3771)
   t14 = zext<?>(v3779)
   t15 = zext<?>(v3788)
   t16 = zext<?>(v3797)
   t17 = zext<?>(v3807)
   t18 = zext<?>(v3827)
   t19 = zext<?>(v3830)
   t20 = zext<?>(v3839)
   t21 = zext<?>(v3842)
   t22 = zext<?>(v3850)
   t23 = zext<?>(v3853)
   t24 = zext<?>(v3861)
   t25 = zext<?>(v3869)
   t26 = concat(0x0, (((~(v3886) & ~(v3890)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3894)
   t28 = concat(extract<63:16>(v3843), (extract<15:0>(v3842) + zext<?>(v3904)))
   t29 = zext<?>(v3918)
   t30 = zext<?>(v3976)
   t31 = (v3984 >> 0x20)
   t32 = zext<?>(v4006)
   t33 = zext<?>(v4009)
   t34 = zext<?>(v4017)
   t35 = zext<?>(v4026)
   t36 = zext<?>(v4029)
   t37 = zext<?>(v4037)
   t38 = zext<?>(v4046)
   t39 = zext<?>(v4055)
   t40 = (v4075 >> 0x35)
   t41 = (v3753 >> 0x34)
   t42 = zext<?>(v4091)
   t43 = zext<?>(v4099)
   t44 = concat(0x0, (((~(v4116) & ~(v4120)) == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4124)
   t46 = zext<?>(v4241)
   t47 = concat(extract<63:16>(v4077), (extract<15:0>(v4077) + zext<?>(v4134)))
   t48 = zext<?>(v4261)
   t49 = zext<?>(v4393)
   t50 = zext<?>(v4458)
   t51 = (v5079 ^ v5075)
   t52 = (v5081 * v5075)
   t53 = (v5092 >> 0x3c)
   t54 = (v5101 >> 0x20)
   t55 = (v5103 >> (zext<64>(extract<7:0>(v5094)) & 0x3f))
   t56 = (v5119 ^ v5117)
   t57 = (v5121 * v5117)
   t58 = (v5132 >> 0x3c)
   t59 = (v5141 >> 0x20)
   t60 = (v5143 >> (zext<64>(extract<7:0>(v5134)) & 0x3f))
   t61 = (v5110 ^ v5088)
   t62 = (v5157 * v5075)
   t63 = (v5150 ^ v5128)
   t64 = (v5168 * v5117)
   t65 = (v5164 ^ v5175)
   t66 = (v5186 ^ v5179)
   t67 = (v5197 ^ v5195)
   t68 = (v5199 * v5195)
   t69 = (v5210 >> 0x3c)
   t70 = (v5219 >> 0x20)
   t71 = (v5221 >> (zext<64>(extract<7:0>(v5212)) & 0x3f))
   t72 = (v5228 ^ v5206)
   t73 = (v5235 * v5195)
   t74 = (v5242 ^ v5175)
   t75 = (v5253 ^ v5246)
   t76 = (v5264 ^ v5262)
   t77 = (v5266 * v5262)
   t78 = (v5277 >> 0x3c)
   t79 = (v5286 >> 0x20)
   t80 = (v5288 >> (zext<64>(extract<7:0>(v5279)) & 0x3f))
   t81 = (v5255 | v5188)
   t82 = (v5295 ^ v5273)
   t83 = (v5309 * v5262)
   t84 = (v5316 ^ v5175)
   t85 = (v5327 ^ v5320)
   t86 = (v5329 | v5302)
   t87 = concat(0x0, ((v5404 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5410)
   t89 = (v5433 ^ v5431)
   t90 = (v5435 * v5431)
   t91 = (v5446 >> 0x3c)
   t92 = (v5455 >> 0x20)
   t93 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
   t94 = (v5464 ^ v5442)
   t95 = (v5471 * v5431)
   t96 = (v5478 ^ v5175)
   t97 = (v5500 - v5364)
   t98 = (v5502 - v5395)
   t99 = (v5518 + v5510)
  t100 = (v5520 * v5418)
  t101 = (v5395 + v5528)
  t102 = (v5532 + v5364)
  t103 = (v5553 - v5545)
  t104 = (v5954 - v5528)
  t105 = (v5962 - v5776)
  t106 = (v5978 + v5970)
  t107 = (v5996 + v5532)
  t108 = (v6004 + v5776)
  t109 = (v6020 + v6012)
  t110 = (v6055 - v6057)
  t111 = (v6095 - v6057)
  t112 = (v6102 - v6089)
  t113 = (v6118 + v6110)
  t114 = (v6130 + v6089)
  t115 = (v6177 - v6265)
  t116 = (v6273 * v6281)
  t117 = (v6298 - v6261)
  t118 = (v6306 - v6283)
  t119 = (v6322 + v6314)
  t120 = (v6057 + v6134)
  t121 = -(v6366)
  t122 = (v6380 - v6366)
  t123 = (v6376 + v6366)
  t124 = (v6382 - v6376)
  t125 = (v6376 + v6402)
  t126 = -(v6406)
  t127 = (v6414 * v6281)
  t128 = (v6426 - v6390)
  t129 = (v6428 - v6402)
  t130 = (v6436 - v6422)
  t131 = (v6458 | v6281)
  t132 = (v6465 | v6353)
  t133 = (v6353 | v6281)
  t134 = -(v6134)
  t135 = (v6488 * v6481)
  t136 = (v6496 + v6332)
  t137 = (v6530 + v6283)
  t138 = (v6538 + v6360)
  t139 = (v6390 + v6402)
  t140 = (v6554 + v6422)
  t141 = (v6452 + v6556)
  t142 = (v6590 * v6583)
  t143 = (v6596 + v6592)
  t144 = (v6598 * v3632)
  t145 = (v6621 - v6623)
  t146 = (v6633 + v6625)
  t147 = (v6677 | v6481)
  t148 = (v6684 * v6635)
  t149 = (v6697 + v6691)
  t150 = zext<?>(v6735)
  t151 = zext<?>(v6738)
  t152 = zext<?>(v6746)
  t153 = zext<?>(v6755)
  t154 = zext<?>(v6764)
  t155 = zext<?>(v6767)
  t156 = zext<?>(v6776)
  t157 = zext<?>(v6781)
  t158 = zext<?>(v6789)
  t159 = (v6813 >> 0x3c)
  t160 = (v6811 >> 0x3b)
  t161 = zext<?>(v6829)
  t162 = concat(0x0, ((v6846 == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, (((~(v6863) & ~(v6867)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6871)
  t165 = zext<?>(v6874)
  t166 = zext<?>(v6885)
  t167 = zext<?>(v6894)
  t168 = (v6903 << 0x1c)
  t169 = (v6790 | v6905)
  t170 = zext<?>(v6919)
  t171 = concat(extract<63:8>(v6815), ((v6924 == 1) ? 0x1 : 0x0))
  t172 = concat(extract<63:8>(v6920), ((v6937 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((v6846 == 1) ? 0x1 : 0x0) & ((v6937 == 1) ? 0x1 : 0x0)))
  t174 = concat(0x0, ((((v6846 == 1) ? 0x1 : 0x0) & ((v6937 == 1) ? 0x1 : 0x0)) | ((v6924 == 1) ? 0x1 : 0x0)))
  t175 = zext<?>(v6955)
  t176 = concat(extract<63:8>(v6920), ((v6961 == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, ((((~(v6863) & ~(v6867)) == 1) ? 0x1 : 0x0) & ((v6961 == 1) ? 0x1 : 0x0)))
  t178 = concat(0x7fff001fee, (((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0))
  t179 = concat(0x7fff001fee, ((((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0) | ((((~(v6863) & ~(v6867)) == 1) ? 0x1 : 0x0) & ((v6961 == 1) ? 0x1 : 0x0))))
  t180 = (v6912 & v7067)
  t181 = concat(0x0, (((((v6846 == 1) ? 0x1 : 0x0) & ((v6937 == 1) ? 0x1 : 0x0)) | ((v6924 == 1) ? 0x1 : 0x0)) - ((((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0) | ((((~(v6863) & ~(v6867)) == 1) ? 0x1 : 0x0) & ((v6961 == 1) ? 0x1 : 0x0)))))
  t182 = zext<?>(v7093)
  t183 = (v7094 << 0x38)
  t184 = (v7076 - v6727)
  t185 = (v7103 + v7096)
  t186 = (v6803 + v7140)
  t187 = (v7130 - v7140)
  t188 = (v7152 * v6481)
  t189 = (v7160 + v7144)
  t190 = (v7201 * v7225)
  t191 = (v7217 + v7227)
  t192 = (v7266 + v7274)
  t193 = (v7294 + v7292)
  t194 = (v7296 * v7225)
  t195 = (v7314 + v7322)
  t196 = (v7383 * v7225)
  t197 = (v7373 - v7391)
  t198 = (v7403 + v7395)
  t199 = (v7395 - v7413)
  t200 = (v7425 + v7417)
  t201 = (v7449 + v7391)
  t202 = (v7457 + v7413)
  t203 = (v7481 + v7473)
  t204 = (v7483 + v6982)
  t205 = (v7675 * v7673)
  t206 = (v7681 >> 0x20)
  t207 = (v7690 >> 0x3c)
  t208 = (v7683 >> (zext<64>(extract<7:0>(v7692)) & 0x3f))
  t209 = (v7699 ^ v7677)
  t210 = (v7708 * v7673)
  t211 = (v7715 ^ v7671)
  t212 = (v7726 * v7719)
  t213 = -(v7728)
  t214 = (v7744 * v7719)
  t215 = -(v7746)
  t216 = (v7762 * v7719)
  t217 = -(v7764)
  t218 = (v7780 * v7719)
  t219 = (v7786 ^ v7671)
  t220 = (v7788 ^ v7782)
  t221 = (v7802 * v7719)
  t222 = (v7808 - v7804)
  t223 = (v7872 * v7870)
  t224 = (v7878 >> 0x20)
  t225 = (v7887 >> 0x3c)
  t226 = (v7880 >> (zext<64>(extract<7:0>(v7889)) & 0x3f))
  t227 = (v7896 ^ v7874)
  t228 = (v7903 * v7870)
  t229 = (v7910 ^ v7795)
  t230 = (v7921 * v7914)
  t231 = (v7927 ^ v7923)
  t232 = (v7936 * v7914)
  t233 = (v7942 ^ v7938)
  t234 = (v7951 * v7914)
  t235 = (v7957 ^ v7953)
  t236 = extract<63:56>(v2059)
  t237 = extract<55:48>(v2059)
  t238 = extract<47:40>(v2059)
  t239 = extract<39:32>(v2059)
  t240 = extract<31:24>(v2059)
  t241 = extract<23:16>(v2059)
  t242 = extract<15:8>(v2059)
  t243 = extract<63:56>(v2050)
  t244 = extract<55:48>(v2050)
  t245 = extract<47:40>(v2050)
  t246 = extract<39:32>(v2050)
  t247 = extract<31:24>(v2050)
  t248 = extract<23:16>(v2050)
  t249 = extract<15:8>(v2050)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2049)
  t265 = extract<55:48>(v2049)
  t266 = extract<47:40>(v2049)
  t267 = extract<39:32>(v2049)
  t268 = extract<31:24>(v2049)
  t269 = extract<23:16>(v2049)
  t270 = extract<15:8>(v2049)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2051)
  t286 = extract<55:48>(v2051)
  t287 = extract<47:40>(v2051)
  t288 = extract<39:32>(v2051)
  t289 = extract<31:24>(v2051)
  t290 = extract<23:16>(v2051)
  t291 = extract<15:8>(v2051)
  t292 = extract<63:56>(v2247)
  t293 = extract<55:48>(v2247)
  t294 = extract<47:40>(v2247)
  t295 = extract<39:32>(v2247)
  t296 = extract<31:24>(v2247)
  t297 = extract<23:16>(v2247)
  t298 = extract<15:8>(v2247)
  t299 = extract<63:56>(v2058)
  t300 = extract<55:48>(v2058)
  t301 = extract<47:40>(v2058)
  t302 = extract<39:32>(v2058)
  t303 = extract<31:24>(v2058)
  t304 = extract<23:16>(v2058)
  t305 = extract<15:8>(v2058)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v3575)
  t321 = extract<55:48>(v3575)
  t322 = extract<47:40>(v3575)
  t323 = extract<39:32>(v3575)
  t324 = extract<31:24>(v3575)
  t325 = extract<23:16>(v3575)
  t326 = extract<15:8>(v3575)
  t327 = extract<31:0>(v3753)
  t328 = (v3755 & 0x1fffff)
  t329 = (v3768 & 0xd7f4)
  t330 = (v3771 + v3771)
  t331 = (0xd7f4 + extract<31:0>(v3753))
  t332 = (v3788 & 0x1fffff)
  t333 = -(v3779)
  t334 = extract<31:0>((v3753 + v3808))
  t335 = (v3827 + 0xd7f4)
  t336 = (v3839 >> 0x15)
  t337 = (v3850 >> 0x14)
  t338 = (v3853 & 0xfa)
  t339 = (v3830 & 0x1fffff)
  t340 = (v3869 - v3797)
  t341 = (extract<31:0>(v3892) | v3861)
  t342 = (v3797 - v3758)
  t343 = (extract<31:0>(v3910) - v3894)
  t344 = (v3918 << 0x15)
  t345 = extract<63:56>(v3986)
  t346 = extract<55:48>(v3986)
  t347 = extract<47:40>(v3986)
  t348 = extract<39:32>(v3986)
  t349 = extract<31:24>(v3986)
  t350 = extract<23:16>(v3986)
  t351 = extract<15:8>(v3986)
  t352 = extract<31:0>(v3986)
  t353 = (v4006 & 0x7d3a)
  t354 = (v4009 + v4009)
  t355 = extract<31:0>((v3986 + v4004))
  t356 = (v4026 & 0x1fffff)
  t357 = -(v4017)
  t358 = (v4037 + extract<31:0>(v3986))
  t359 = (v4046 + 0x7d3a)
  t360 = extract<63:56>(v3753)
  t361 = extract<55:48>(v3753)
  t362 = extract<47:40>(v3753)
  t363 = extract<39:32>(v3753)
  t364 = extract<31:24>(v3753)
  t365 = extract<23:16>(v3753)
  t366 = extract<15:8>(v3753)
  t367 = (extract<31:0>(v4084) & 0x236)
  t368 = (v4055 & 0x1fffff)
  t369 = (v4099 - v4029)
  t370 = (extract<31:0>(v4122) | v4091)
  t371 = (v4029 - 0x7d3a)
  t372 = extract<63:56>(v4142)
  t373 = extract<55:48>(v4142)
  t374 = extract<47:40>(v4142)
  t375 = extract<39:32>(v4142)
  t376 = extract<31:24>(v4142)
  t377 = extract<23:16>(v4142)
  t378 = extract<15:8>(v4142)
  t379 = extract<63:56>(v4155)
  t380 = extract<55:48>(v4155)
  t381 = extract<47:40>(v4155)
  t382 = extract<39:32>(v4155)
  t383 = extract<31:24>(v4155)
  t384 = extract<23:16>(v4155)
  t385 = extract<15:8>(v4155)
  t386 = extract<63:56>(v4181)
  t387 = extract<55:48>(v4181)
  t388 = extract<47:40>(v4181)
  t389 = extract<39:32>(v4181)
  t390 = extract<31:24>(v4181)
  t391 = extract<23:16>(v4181)
  t392 = extract<15:8>(v4181)
  t393 = extract<63:56>(v4194)
  t394 = extract<55:48>(v4194)
  t395 = extract<47:40>(v4194)
  t396 = extract<39:32>(v4194)
  t397 = extract<31:24>(v4194)
  t398 = extract<23:16>(v4194)
  t399 = extract<15:8>(v4194)
  t400 = extract<63:56>(v4207)
  t401 = extract<55:48>(v4207)
  t402 = extract<47:40>(v4207)
  t403 = extract<39:32>(v4207)
  t404 = extract<31:24>(v4207)
  t405 = extract<23:16>(v4207)
  t406 = extract<15:8>(v4207)
  t407 = extract<31:0>((0xfa00000 + (v3977 + v3870)))
  t408 = extract<31:24>((0xfa00000 + (v3977 + v3870)))
  t409 = extract<23:16>((0xfa00000 + (v3977 + v3870)))
  t410 = extract<15:8>((0xfa00000 + (v3977 + v3870)))
  t411 = extract<7:0>((0xfa00000 + (v3977 + v3870)))
  t412 = (extract<31:0>(v4244) - v4124)
  t413 = (v4261 << 0x15)
  t414 = extract<31:0>((0x23600000 + (v4394 + v4100)))
  t415 = extract<31:24>((0x23600000 + (v4394 + v4100)))
  t416 = extract<23:16>((0x23600000 + (v4394 + v4100)))
  t417 = extract<15:8>((0x23600000 + (v4394 + v4100)))
  t418 = extract<7:0>((0x23600000 + (v4394 + v4100)))
  t419 = (extract<31:0>(v5408) & 0x1)
  t420 = extract<63:56>(v5411)
  t421 = extract<55:48>(v5411)
  t422 = extract<47:40>(v5411)
  t423 = extract<39:32>(v5411)
  t424 = extract<31:24>(v5410)
  t425 = extract<23:16>(v5410)
  t426 = extract<15:8>(v5410)
  t427 = extract<63:56>(v5482)
  t428 = extract<55:48>(v5482)
  t429 = extract<47:40>(v5482)
  t430 = extract<39:32>(v5482)
  t431 = extract<31:24>(v5482)
  t432 = extract<23:16>(v5482)
  t433 = extract<15:8>(v5482)
  t434 = extract<63:56>(v5532)
  t435 = extract<55:48>(v5532)
  t436 = extract<47:40>(v5532)
  t437 = extract<39:32>(v5532)
  t438 = extract<31:24>(v5532)
  t439 = extract<23:16>(v5532)
  t440 = extract<15:8>(v5532)
  t441 = extract<63:56>(v6034)
  t442 = extract<55:48>(v6034)
  t443 = extract<47:40>(v6034)
  t444 = extract<39:32>(v6034)
  t445 = extract<31:24>(v6034)
  t446 = extract<23:16>(v6034)
  t447 = extract<15:8>(v6034)
  t448 = extract<63:56>(v6283)
  t449 = extract<55:48>(v6283)
  t450 = extract<47:40>(v6283)
  t451 = extract<39:32>(v6283)
  t452 = extract<31:24>(v6283)
  t453 = extract<23:16>(v6283)
  t454 = extract<15:8>(v6283)
  t455 = extract<63:56>(v6332)
  t456 = extract<55:48>(v6332)
  t457 = extract<47:40>(v6332)
  t458 = extract<39:32>(v6332)
  t459 = extract<31:24>(v6332)
  t460 = extract<23:16>(v6332)
  t461 = extract<15:8>(v6332)
  t462 = extract<63:56>(v6481)
  t463 = extract<55:48>(v6481)
  t464 = extract<47:40>(v6481)
  t465 = extract<39:32>(v6481)
  t466 = extract<31:24>(v6481)
  t467 = extract<23:16>(v6481)
  t468 = extract<15:8>(v6481)
  t469 = extract<63:56>(v6511)
  t470 = extract<55:48>(v6511)
  t471 = extract<47:40>(v6511)
  t472 = extract<39:32>(v6511)
  t473 = extract<31:24>(v6511)
  t474 = extract<23:16>(v6511)
  t475 = extract<15:8>(v6511)
  t476 = extract<63:56>(v6564)
  t477 = extract<55:48>(v6564)
  t478 = extract<47:40>(v6564)
  t479 = extract<39:32>(v6564)
  t480 = extract<31:24>(v6564)
  t481 = extract<23:16>(v6564)
  t482 = extract<15:8>(v6564)
  t483 = extract<63:56>(v6606)
  t484 = extract<55:48>(v6606)
  t485 = extract<47:40>(v6606)
  t486 = extract<39:32>(v6606)
  t487 = extract<31:24>(v6606)
  t488 = extract<23:16>(v6606)
  t489 = extract<15:8>(v6606)
  t490 = extract<31:0>(v6733)
  t491 = (v6735 & 0x3607d3a)
  t492 = (v6738 + v6738)
  t493 = -(v6746)
  t494 = extract<31:0>((v6733 + v6756))
  t495 = (v6764 + 0x3607d3a)
  t496 = extract<31:0>((v6733 + v6731))
  t497 = (v6776 & 0xfffffff)
  t498 = (v6767 & 0xfffffff)
  t499 = (extract<31:0>(v6822) & 0x4)
  t500 = (v6781 - 0x3607d3a)
  t501 = (v6789 - v6781)
  t502 = extract<31:0>((v6852 + v6815))
  t503 = (v6871 + 0x2)
  t504 = (v6874 - v6829)
  t505 = (v6885 - extract<31:0>(v6869))
  t506 = (v6874 - 0x2)
  t507 = (v6829 | extract<31:0>(v6869))
  t508 = (v6894 - v6874)
  t509 = extract<63:56>(v6982)
  t510 = extract<55:48>(v6982)
  t511 = extract<47:40>(v6982)
  t512 = extract<39:32>(v6982)
  t513 = extract<31:24>(v6982)
  t514 = extract<23:16>(v6982)
  t515 = extract<15:8>(v6982)
  t516 = extract<63:56>(v6995)
  t517 = extract<55:48>(v6995)
  t518 = extract<47:40>(v6995)
  t519 = extract<39:32>(v6995)
  t520 = extract<31:24>(v6995)
  t521 = extract<23:16>(v6995)
  t522 = extract<15:8>(v6995)
  t523 = extract<63:56>(v6546)
  t524 = extract<55:48>(v6546)
  t525 = extract<47:40>(v6546)
  t526 = extract<39:32>(v6546)
  t527 = extract<31:24>(v6546)
  t528 = extract<23:16>(v6546)
  t529 = extract<15:8>(v6546)
  t530 = extract<63:56>(v7019)
  t531 = extract<55:48>(v7019)
  t532 = extract<47:40>(v7019)
  t533 = extract<39:32>(v7019)
  t534 = extract<31:24>(v7019)
  t535 = extract<23:16>(v7019)
  t536 = extract<15:8>(v7019)
  t537 = extract<63:56>(v7032)
  t538 = extract<55:48>(v7032)
  t539 = extract<47:40>(v7032)
  t540 = extract<39:32>(v7032)
  t541 = extract<31:24>(v7032)
  t542 = extract<23:16>(v7032)
  t543 = extract<15:8>(v7032)
  t544 = extract<63:56>(v6705)
  t545 = extract<55:48>(v6705)
  t546 = extract<47:40>(v6705)
  t547 = extract<39:32>(v6705)
  t548 = extract<31:24>(v6705)
  t549 = extract<23:16>(v6705)
  t550 = extract<15:8>(v6705)
  t551 = (((((v6846 == 1) ? 0x1 : 0x0) & ((v6937 == 1) ? 0x1 : 0x0)) | ((v6924 == 1) ? 0x1 : 0x0)) - ((((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0) | ((((~(v6863) & ~(v6867)) == 1) ? 0x1 : 0x0) & ((v6961 == 1) ? 0x1 : 0x0))))
  t552 = zext<?>(v7092)
  t553 = extract<63:56>(v7164)
  t554 = extract<55:48>(v7164)
  t555 = extract<47:40>(v7164)
  t556 = extract<39:32>(v7164)
  t557 = extract<31:24>(v7164)
  t558 = extract<23:16>(v7164)
  t559 = extract<15:8>(v7164)
  t560 = extract<63:56>(v7231)
  t561 = extract<55:48>(v7231)
  t562 = extract<47:40>(v7231)
  t563 = extract<39:32>(v7231)
  t564 = extract<31:24>(v7231)
  t565 = extract<23:16>(v7231)
  t566 = extract<15:8>(v7231)
  t567 = extract<63:56>(v7326)
  t568 = extract<55:48>(v7326)
  t569 = extract<47:40>(v7326)
  t570 = extract<39:32>(v7326)
  t571 = extract<31:24>(v7326)
  t572 = extract<23:16>(v7326)
  t573 = extract<15:8>(v7326)
  t574 = extract<63:56>(v7551)
  t575 = extract<55:48>(v7551)
  t576 = extract<47:40>(v7551)
  t577 = extract<39:32>(v7551)
  t578 = extract<31:24>(v7551)
  t579 = extract<23:16>(v7551)
  t580 = extract<15:8>(v7551)
  t581 = extract<63:56>(v7567)
  t582 = extract<55:48>(v7567)
  t583 = extract<47:40>(v7567)
  t584 = extract<39:32>(v7567)
  t585 = extract<31:24>(v7567)
  t586 = extract<23:16>(v7567)
  t587 = extract<15:8>(v7567)
  t588 = extract<63:56>(v7525)
  t589 = extract<55:48>(v7525)
  t590 = extract<47:40>(v7525)
  t591 = extract<39:32>(v7525)
  t592 = extract<31:24>(v7525)
  t593 = extract<23:16>(v7525)
  t594 = extract<15:8>(v7525)
  t595 = extract<63:56>(v7581)
  t596 = extract<55:48>(v7581)
  t597 = extract<47:40>(v7581)
  t598 = extract<39:32>(v7581)
  t599 = extract<31:24>(v7581)
  t600 = extract<23:16>(v7581)
  t601 = extract<15:8>(v7581)
  t602 = extract<63:56>(v7559)
  t603 = extract<55:48>(v7559)
  t604 = extract<47:40>(v7559)
  t605 = extract<39:32>(v7559)
  t606 = extract<31:24>(v7559)
  t607 = extract<23:16>(v7559)
  t608 = extract<15:8>(v7559)
  t609 = extract<63:56>(v7706)
  t610 = extract<55:48>(v7706)
  t611 = extract<47:40>(v7706)
  t612 = extract<39:32>(v7706)
  t613 = extract<31:24>(v7706)
  t614 = extract<23:16>(v7706)
  t615 = extract<15:8>(v7706)
  t616 = extract<63:56>(v7671)
  t617 = extract<55:48>(v7671)
  t618 = extract<47:40>(v7671)
  t619 = extract<39:32>(v7671)
  t620 = extract<31:24>(v7671)
  t621 = extract<23:16>(v7671)
  t622 = extract<15:8>(v7671)
  t623 = (v7944 & v7929)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18018bdeb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181542311: mov rbp, rsp
    rbp = v2783;

    // 0x18154231b: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x181542327: mov rsi, rcx
    rsi = v2805;

    // 0x18154232a: mov rdx, rcx
    rdx = v2805;

    // 0x181542345: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x181542369: setb r9b
    r9 = t1;

    // 0x18154237f: mov r8, rcx
    r8 = v2912;

    // 0x181542394: mov r13, rcx
    r13 = v2933;

    // 0x18154239b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1815423b9: mov r15, r8
    r15 = v2914;

    // 0x1815423cd: imul r8, rax
    r8 = v2990;

    // 0x1815423df: mov rdi, rcx
    rdi = v2948;

    // 0x1815423e2: mov r10, rcx
    r10 = v2948;

    // 0x1815423e5: xor r10, rax
    r10 = v3013;

    // 0x1815423ec: mov rcx, r10
    rcx = v3026;

    // 0x1815423f3: mov r8, r10
    r8 = v3026;

    // 0x18154240a: mov rbx, rdi
    rbx = v3015;

    // 0x18154240d: xor rbx, r10
    rbx = v3062;

    // 0x181542414: mov rcx, rbx
    rcx = v3073;

    // 0x18154241b: mov r11, rbx
    r11 = v3073;

    // 0x18154243d: mov rbx, rdi
    rbx = v3015;

    // 0x181542440: xor rbx, rax
    rbx = v3124;

    // 0x181542447: mov rcx, rbx
    rcx = v3135;

    // 0x18154244e: mov r14, rbx
    r14 = v3135;

    // 0x181542486: mov rbx, rdi
    rbx = v3015;

    // 0x18154248d: xor rbx, rax
    rbx = v3201;

    // 0x181542494: mov rcx, rbx
    rcx = v3223;

    // 0x18154249b: mov r14, rbx
    r14 = v3223;

    // 0x1815424ce: mov rbx, rdi
    rbx = v3015;

    // 0x1815424d1: xor rbx, r11
    rbx = v3295;

    // 0x1815424d8: mov rcx, rbx
    rcx = v3306;

    // 0x1815424df: mov r14, rbx
    r14 = v3306;

    // 0x18154250a: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x18154251d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181542521: add rax, rcx
    rax = v3391;

    // 0x18154252b: mov rcx, r11
    rcx = v3374;

    // 0x181542535: sub rcx, rdi
    rcx = t2;

    // 0x181542538: imul rcx, r13
    rcx = v3416;

    // 0x181542548: mov rax, rdx
    rax = v2811;

    // 0x18154255e: mov r10, rax
    r10 = v3476;

    // 0x181542568: mov r10, rdx
    r10 = v2811;

    // 0x181542590: mov r10, rdi
    r10 = v3414;

    // 0x181542593: lea rdx, [rcx + rdi]
    rdx = t3;

    // 0x181542597: sub r8, rdx
    r8 = t4;

    // 0x18154259a: add r8, rax
    r8 = t5;

    // 0x18154259d: imul r8, r15
    r8 = v3563;

    // 0x1815425a1: add rdx, r8
    rdx = t6;

    // 0x1815425b4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2845;

    // 0x1815425bf: add r8, rcx
    r8 = t7;

    // 0x1815425cf: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1815425da: mov rcx, r10
    rcx = v3634;

    // 0x18154260c: neg r8
    r8 = t8;

    // 0x181542613: imul r8, rdi
    r8 = v3713;

    // 0x181542617: or r9b, dil
    r9 = t9;

    // 0x18154261e: imul rbx, rax
    rbx = v3665;

    // 0x181542622: mov rcx, rax
    rcx = v3743;

    // 0x18154262a: mov rax, r11
    rax = v3374;

    // 0x18154262d: mov r9d, eax
    r9 = t10;

    // 0x181542630: and r9d, edx
    r9 = t11;

    // 0x181542639: mov r14d, eax
    r14 = t12;

    // 0x18154263c: and r14d, r11d
    r14 = t13;

    // 0x18154263f: add r14d, r14d
    r14 = t14;

    // 0x181542642: add r11d, eax
    r11 = t15;

    // 0x181542645: and r11d, edx
    r11 = t16;

    // 0x18154264d: neg r14d
    r14 = t17;

    // 0x181542657: lea r12d, [rax + r14]
    r12 = t18;

    // 0x18154265b: add r12d, 0xd7f4
    r12 = t19;

    // 0x181542662: mov r13d, eax
    r13 = t20;

    // 0x181542665: shr r13d, 0x15
    r13 = t21;

    // 0x181542669: mov r14d, eax
    r14 = t22;

    // 0x18154266c: shr r14d, 0x14
    r14 = t23;

    // 0x181542670: and r14d, 0xfa
    r14 = t24;

    // 0x181542677: and r12d, edi
    r12 = t25;

    // 0x181542680: seta r15b
    r15 = t26;

    // 0x181542684: or r15d, r14d
    r15 = t27;

    // 0x18154268a: adc r13w, 0
    r13 = t28;

    // 0x18154268f: sub r13d, r15d
    r13 = t29;

    // 0x1815426b0: imul r14, rcx
    r14 = v3946;

    // 0x1815426b4: mov r10, rcx
    r10 = v3749;

    // 0x1815426bd: shl r13d, 0x15
    r13 = t30;

    // 0x1815426c1: mov rcx, rax
    rcx = v3753;

    // 0x1815426c4: shr rcx, 0x20
    rcx = t31;

    // 0x1815426d5: mov r14d, ecx
    r14 = t32;

    // 0x1815426d8: and r14d, r9d
    r14 = t33;

    // 0x1815426db: add r14d, r14d
    r14 = t34;

    // 0x1815426de: lea edx, [rcx + r9]
    rdx = t35;

    // 0x1815426e2: and edx, edi
    rdx = t36;

    // 0x1815426e4: neg r14d
    r14 = t37;

    // 0x1815426e7: add r14d, ecx
    r14 = t38;

    // 0x1815426ea: add r14d, 0x7d3a
    r14 = t39;

    // 0x1815426f8: mov r15, rax
    r15 = v3753;

    // 0x1815426fb: shr r15, 0x35
    r15 = t40;

    // 0x1815426ff: shr rax, 0x34
    rax = t41;

    // 0x181542703: and eax, 0x236
    rax = t42;

    // 0x181542708: and r14d, edi
    r14 = t43;

    // 0x181542710: seta cl
    rcx = t44;

    // 0x181542713: or ecx, eax
    rcx = t45;

    // 0x181542718: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x18154271f: mov rax, qword ptr [rdi + 8]
    rax = v2059;

    // 0x181542727: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x18154272f: mov rax, qword ptr [rdi + 0x50]
    rax = v2234;

    // 0x18154273a: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x181542742: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x181542750: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x18154275e: mov rax, qword ptr [rbp - 0x30]
    rax = v2998;

    // 0x181542762: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2854;

    // 0x18154276d: mov rax, qword ptr [rbp - 0x40]
    rax = v3575;

    // 0x181542775: lea eax, [r13 + r12 + 0xfa00000]
    rax = t46;

    // 0x18154277d: adc r15w, 0
    r15 = t47;

    // 0x181542782: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3694;

    // 0x181542789: sub r15d, ecx
    r15 = t48;

    // 0x181542796: mov r9, qword ptr [rbp - 0x18]
    r9 = v2845;

    // 0x18154279d: mov r12, qword ptr [rbp - 0x10]
    r12 = v3634;

    // 0x1815427a1: mov rax, r12
    rax = v4281;

    // 0x1815427b4: mov r13, r10
    r13 = v3958;

    // 0x1815427b7: imul rcx, r10
    rcx = v4295;

    // 0x1815427bb: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3632;

    // 0x1815427f4: shl r15d, 0x15
    r15 = t49;

    // 0x181542815: lea ecx, [r15 + r14 + 0x23600000]
    rcx = t50;

    // 0x181542853: mov r14, r9
    r14 = v4272;

    // 0x181542859: mov rdx, r12
    rdx = v4281;

    // 0x18154286c: imul rcx, r13
    rcx = v4541;

    // 0x18154289c: mov r9, qword ptr [rbp - 0x78]
    r9 = v2811;

    // 0x1815428a0: mov rdx, r9
    rdx = v4597;

    // 0x1815428aa: mov rcx, rdx
    rcx = v4608;

    // 0x1815428b1: mov rsi, rdx
    rsi = v4608;

    // 0x1815428c8: mov r8, r9
    r8 = v4597;

    // 0x1815428d2: mov rcx, r8
    rcx = v4655;

    // 0x1815428d9: mov rdx, r8
    rdx = v4655;

    // 0x1815428fb: mov rdi, r9
    rdi = v4597;

    // 0x1815428fe: mov r11, r9
    r11 = v4597;

    // 0x181542908: mov rcx, rdi
    rcx = v4719;

    // 0x18154290f: mov r8, rdi
    r8 = v4719;

    // 0x18154294b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2933;

    // 0x181542954: mov r15, r14
    r15 = v4520;

    // 0x181542961: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3376;

    // 0x181542968: sub r10, r9
    r10 = v4819;

    // 0x181542979: imul r10, rax
    r10 = v4831;

    // 0x18154297d: mov rax, rcx
    rax = v4750;

    // 0x181542993: mov rdi, r11
    rdi = v4710;

    // 0x18154299d: mov rcx, rdi
    rcx = v4885;

    // 0x1815429a4: mov r8, rdi
    r8 = v4885;

    // 0x1815429d9: mov rbx, rcx
    rbx = v4958;

    // 0x1815429ed: mov rsi, r11
    rsi = v4710;

    // 0x1815429f7: mov rcx, rsi
    rcx = v4989;

    // 0x1815429fe: mov rdi, rsi
    rdi = v4989;

    // 0x181542a12: sub rdi, r9
    rdi = v5029;

    // 0x181542a1c: mov rax, rdi
    rax = v5036;

    // 0x181542a39: mov r14, qword ptr [rbp - 0x20]
    r14 = v4155;

    // 0x181542a3d: mov rdi, r14
    rdi = v5077;

    // 0x181542a40: xor rdi, rdx
    rdi = t51;

    // 0x181542a43: imul rdi, rdx
    rdi = t52;

    // 0x181542a47: mov rcx, rdi
    rcx = v5088;

    // 0x181542a4a: shr rcx, 0x3c
    rcx = t53;

    // 0x181542a4e: mov rsi, rdi
    rsi = v5088;

    // 0x181542a51: shr rsi, 0x20
    rsi = t54;

    // 0x181542a55: shr rsi, cl
    rsi = t55;

    // 0x181542a62: mov r11, r14
    r11 = v5077;

    // 0x181542a65: xor r11, r8
    r11 = t56;

    // 0x181542a68: imul r11, r8
    r11 = t57;

    // 0x181542a6c: mov rcx, r11
    rcx = v5128;

    // 0x181542a6f: shr rcx, 0x3c
    rcx = t58;

    // 0x181542a73: mov rax, r11
    rax = v5128;

    // 0x181542a76: shr rax, 0x20
    rax = t59;

    // 0x181542a7a: shr rax, cl
    rax = t60;

    // 0x181542a7d: xor rsi, rdi
    rsi = t61;

    // 0x181542a80: imul rsi, rdx
    rsi = t62;

    // 0x181542a84: xor rax, r11
    rax = t63;

    // 0x181542a87: imul rax, r8
    rax = t64;

    // 0x181542a8b: xor rsi, rax
    rsi = t65;

    // 0x181542a98: xor rdx, rsi
    rdx = t66;

    // 0x181542aa5: mov rdi, r14
    rdi = v5077;

    // 0x181542aa8: xor rdi, rsi
    rdi = t67;

    // 0x181542aab: imul rdi, rsi
    rdi = t68;

    // 0x181542aaf: mov rcx, rdi
    rcx = v5206;

    // 0x181542ab2: shr rcx, 0x3c
    rcx = t69;

    // 0x181542ab6: mov r8, rdi
    r8 = v5206;

    // 0x181542ab9: shr r8, 0x20
    r8 = t70;

    // 0x181542abd: shr r8, cl
    r8 = t71;

    // 0x181542ac0: xor r8, rdi
    r8 = t72;

    // 0x181542ac3: imul r8, rsi
    r8 = t73;

    // 0x181542ac7: xor r8, rax
    r8 = t74;

    // 0x181542ad4: xor rsi, r8
    rsi = t75;

    // 0x181542ae1: mov r8, r14
    r8 = v5077;

    // 0x181542ae4: xor r8, rdi
    r8 = t76;

    // 0x181542ae7: imul r8, rdi
    r8 = t77;

    // 0x181542aeb: mov rcx, r8
    rcx = v5273;

    // 0x181542aee: shr rcx, 0x3c
    rcx = t78;

    // 0x181542af2: mov r11, r8
    r11 = v5273;

    // 0x181542af5: shr r11, 0x20
    r11 = t79;

    // 0x181542af9: shr r11, cl
    r11 = t80;

    // 0x181542afc: or rsi, rdx
    rsi = t81;

    // 0x181542aff: xor r11, r8
    r11 = t82;

    // 0x181542b02: imul r11, rdi
    r11 = t83;

    // 0x181542b06: xor r11, rax
    r11 = t84;

    // 0x181542b13: xor rcx, r11
    rcx = t85;

    // 0x181542b1e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2914;

    // 0x181542b27: lea r13, [r9 + r10]
    r13 = v4852;

    // 0x181542b2b: add r13, r12
    r13 = v5362;

    // 0x181542b42: imul rbx, rdx
    rbx = v5374;

    // 0x181542b46: or rcx, rsi
    rcx = t86;

    // 0x181542b4e: sete cl
    rcx = t87;

    // 0x181542b51: and ecx, edi
    rcx = t88;

    // 0x181542b53: mov r9, rcx
    r9 = v5411;

    // 0x181542b64: mov rsi, r14
    rsi = v5077;

    // 0x181542b67: xor rsi, rdx
    rsi = t89;

    // 0x181542b6a: imul rsi, rdx
    rsi = t90;

    // 0x181542b6e: mov rcx, rsi
    rcx = v5442;

    // 0x181542b71: shr rcx, 0x3c
    rcx = t91;

    // 0x181542b75: mov rdi, rsi
    rdi = v5442;

    // 0x181542b78: shr rdi, 0x20
    rdi = t92;

    // 0x181542b7c: shr rdi, cl
    rdi = t93;

    // 0x181542b7f: xor rdi, rsi
    rdi = t94;

    // 0x181542b82: imul rdi, rdx
    rdi = t95;

    // 0x181542b86: xor rdi, rax
    rdi = t96;

    // 0x181542b90: mov rax, rdi
    rax = v5482;

    // 0x181542b93: sub rax, r13
    rax = t97;

    // 0x181542b96: sub rax, rbx
    rax = t98;

    // 0x181542ba3: add r8, rax
    r8 = t99;

    // 0x181542ba6: imul r8, r9
    r8 = t100;

    // 0x181542baa: lea rax, [rbx + r8]
    rax = t101;

    // 0x181542bb2: add rax, r13
    rax = t102;

    // 0x181542bbf: sub r9, rax
    r9 = t103;

    // 0x181542bcc: mov r14, qword ptr [rbp - 0x70]
    r14 = v3015;

    // 0x181542bd0: mov rax, r14
    rax = v5565;

    // 0x181542bd3: xor rax, r15
    rax = v5563;

    // 0x181542bda: mov rcx, rax
    rcx = v5576;

    // 0x181542be1: mov r11, rax
    r11 = v5576;

    // 0x181542bf5: mov rdx, r14
    rdx = v5565;

    // 0x181542bf8: xor rdx, rdi
    rdx = v5605;

    // 0x181542bff: mov rcx, rdx
    rcx = v5616;

    // 0x181542c06: mov rsi, rdx
    rsi = v5616;

    // 0x181542c38: mov rdx, r14
    rdx = v5565;

    // 0x181542c3b: xor rdx, rax
    rdx = v5683;

    // 0x181542c42: mov rcx, rdx
    rcx = v5694;

    // 0x181542c49: mov rdi, rdx
    rdi = v5694;

    // 0x181542c6a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3613;

    // 0x181542c70: mov r12, qword ptr [rbp - 0x18]
    r12 = v2845;

    // 0x181542c7e: imul r9, rcx
    r9 = v5555;

    // 0x181542c94: mov rdi, r14
    rdi = v5565;

    // 0x181542c97: xor rdi, rdx
    rdi = v5796;

    // 0x181542c9e: mov rcx, rdi
    rcx = v5807;

    // 0x181542ca5: mov r11, rdi
    r11 = v5807;

    // 0x181542cd3: mov r11, rcx
    r11 = v5870;

    // 0x181542ce4: xor r14, rax
    r14 = v5890;

    // 0x181542ceb: mov rcx, r14
    rcx = v5899;

    // 0x181542cf2: mov rdi, r14
    rdi = v5899;

    // 0x181542d0c: sub rdi, r8
    rdi = t104;

    // 0x181542d0f: sub rdi, r9
    rdi = t105;

    // 0x181542d1c: add rax, rdi
    rax = t106;

    // 0x181542d26: add r10, qword ptr [rbp - 0x10]
    r10 = v5988;

    // 0x181542d2a: add r10, qword ptr [rbp - 0x68]
    r10 = t107;

    // 0x181542d2e: add r10, r9
    r10 = t108;

    // 0x181542d3b: add rcx, r10
    rcx = t109;

    // 0x181542d42: add rcx, rax
    rcx = v6022;

    // 0x181542d49: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3753;

    // 0x181542d50: mov rax, rsi
    rax = v6053;

    // 0x181542d53: mov r15, qword ptr [rbp - 0x20]
    r15 = v4155;

    // 0x181542d57: sub rax, r15
    rax = t110;

    // 0x181542d5a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4958;

    // 0x181542d61: mov rcx, rbx
    rcx = v6067;

    // 0x181542d64: or rcx, qword ptr [rbp - 0x58]
    rcx = v4839;

    // 0x181542d6c: imul rax, rcx
    rax = v6059;

    // 0x181542d7d: sub rcx, r15
    rcx = t111;

    // 0x181542d80: sub rcx, rax
    rcx = t112;

    // 0x181542d8d: add r14, rcx
    r14 = t113;

    // 0x181542d90: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5382;

    // 0x181542d94: imul r14, rdi
    r14 = v6120;

    // 0x181542d98: add r14, rax
    r14 = t114;

    // 0x181542dbf: mov r8, qword ptr [rbp - 0x38]
    r8 = v4181;

    // 0x181542dc3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4224;

    // 0x181542dc7: sub r8, rdx
    r8 = v6173;

    // 0x181542dda: or rcx, rbx
    rcx = v6067;

    // 0x181542de5: add rdx, rcx
    rdx = v6228;

    // 0x181542dec: mov r12, rsi
    r12 = v6053;

    // 0x181542def: sub r12, rdx
    r12 = v6251;

    // 0x181542df2: imul r12, rdi
    r12 = v6253;

    // 0x181542df6: add rcx, r12
    rcx = v6261;

    // 0x181542df9: sub r8, rcx
    r8 = t115;

    // 0x181542dfc: mov r10, qword ptr [rbp - 0x40]
    r10 = v5411;

    // 0x181542e00: imul r8, r10
    r8 = t116;

    // 0x181542e08: sub rax, rdx
    rax = v6144;

    // 0x181542e0b: sub rax, r12
    rax = t117;

    // 0x181542e0e: sub rax, r8
    rax = t118;

    // 0x181542e1b: add rdx, rax
    rdx = t119;

    // 0x181542e1e: add r15, r14
    r15 = t120;

    // 0x181542e25: mov r15, qword ptr [rbp - 0x48]
    r15 = v5870;

    // 0x181542e29: or r15, qword ptr [rbp - 0x50]
    r15 = v5763;

    // 0x181542e2d: imul rdx, r15
    rdx = v6324;

    // 0x181542e31: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4239;

    // 0x181542e38: mov rax, qword ptr [rbp - 0xf8]
    rax = v4194;

    // 0x181542e3f: sub rsi, rax
    rsi = t121;

    // 0x181542e42: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6368;

    // 0x181542e47: mov r8, qword ptr [rbp - 0x60]
    r8 = v3694;

    // 0x181542e4b: sub r8, rax
    r8 = t122;

    // 0x181542e4e: lea r11, [rsi + rax]
    r11 = t123;

    // 0x181542e52: sub r8, rsi
    r8 = t124;

    // 0x181542e55: mov rcx, rdi
    rcx = v6128;

    // 0x181542e58: imul r8, rdi
    r8 = v6392;

    // 0x181542e5c: add rsi, r8
    rsi = t125;

    // 0x181542e5f: neg rsi
    rsi = t126;

    // 0x181542e62: imul rsi, r10
    rsi = t127;

    // 0x181542e66: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4142;

    // 0x181542e6a: sub rdi, r11
    rdi = t128;

    // 0x181542e6d: sub rdi, r8
    rdi = t129;

    // 0x181542e70: sub rdi, rsi
    rdi = t130;

    // 0x181542e73: imul rdi, r15
    rdi = v6444;

    // 0x181542e77: mov rax, qword ptr [rbp - 0x58]
    rax = v4839;

    // 0x181542e7e: or rax, r10
    rax = t131;

    // 0x181542e81: or rax, r15
    rax = t132;

    // 0x181542e84: mov rcx, rax
    rcx = v6472;

    // 0x181542e87: or r15, r10
    r15 = t133;

    // 0x181542e8a: neg r14
    r14 = t134;

    // 0x181542e8d: imul r14, r15
    r14 = t135;

    // 0x181542e95: add r14, qword ptr [rbp - 0x20]
    r14 = t136;

    // 0x181542e9d: add r12, qword ptr [rbp - 0x30]
    r12 = v6261;

    // 0x181542ea1: add r12, qword ptr [rbp - 0x38]
    r12 = t137;

    // 0x181542ea5: add r12, rdx
    r12 = t138;

    // 0x181542ea8: lea rax, [r11 + r8]
    rax = t139;

    // 0x181542eac: add rax, rsi
    rax = t140;

    // 0x181542eaf: add rdi, rax
    rdi = t141;

    // 0x181542eb6: or rcx, rbx
    rcx = v6479;

    // 0x181542ec3: imul rax, rcx
    rax = t142;

    // 0x181542ed1: add rcx, rax
    rcx = t143;

    // 0x181542ed4: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t144;

    // 0x181542ee0: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4207;

    // 0x181542ee7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6153;

    // 0x181542eee: sub rcx, rdx
    rcx = t145;

    // 0x181542efb: add rax, rcx
    rax = t146;

    // 0x181542efe: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4934;

    // 0x181542f20: or rcx, qword ptr [rbp - 0x28]
    rcx = v5382;

    // 0x181542f24: or rcx, r15
    rcx = t147;

    // 0x181542f27: imul rcx, rax
    rcx = t148;

    // 0x181542f38: add r11, rcx
    r11 = t149;

    // 0x181542f45: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3015;

    // 0x181542f49: mov r14, rsi
    r14 = v6715;

    // 0x181542f50: mov rax, qword ptr [rbp - 0x78]
    rax = v2811;

    // 0x181542f54: lea r15, [r14 + rax]
    r15 = v6723;

    // 0x181542f58: imul r15, qword ptr [rbp - 0x10]
    r15 = v6725;

    // 0x181542f62: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3986;

    // 0x181542f69: mov eax, edx
    rax = t150;

    // 0x181542f6b: and eax, ecx
    rax = t151;

    // 0x181542f6d: add eax, eax
    rax = t152;

    // 0x181542f6f: neg eax
    rax = t153;

    // 0x181542f71: lea ebx, [rdx + rax]
    rbx = t154;

    // 0x181542f74: add ebx, 0x3607d3a
    rbx = t155;

    // 0x181542f7a: lea eax, [rdx + rcx]
    rax = t156;

    // 0x181542f82: and eax, edx
    rax = t157;

    // 0x181542f84: and ebx, edx
    rbx = t158;

    // 0x181542f94: add r13, r15
    r13 = v6727;

    // 0x181542f97: mov r10, qword ptr [rbp - 0x98]
    r10 = v3753;

    // 0x181542f9e: mov r8, r10
    r8 = v6811;

    // 0x181542fa1: shr r8, 0x3c
    r8 = t159;

    // 0x181542fa5: shr r10, 0x3b
    r10 = t160;

    // 0x181542fa9: and r10d, 4
    r10 = t161;

    // 0x181542fb1: setb dl
    rdx = t162;

    // 0x181542fb8: seta sil
    rsi = t163;

    // 0x181542fbc: lea r9d, [rdx + r8]
    r9 = t164;

    // 0x181542fc0: add r9d, 2
    r9 = t165;

    // 0x181542fc4: mov ecx, r9d
    rcx = t165;

    // 0x181542fc7: sub ecx, r10d
    rcx = t166;

    // 0x181542fca: sub ecx, esi
    rcx = t167;

    // 0x181542fcc: mov rax, rcx
    rax = v6895;

    // 0x181542fcf: shl rax, 0x1c
    rax = t168;

    // 0x181542fd3: or rbx, rax
    rbx = t169;

    // 0x181542fd6: lea eax, [rdx + r8]
    rax = t170;

    // 0x181542fde: setb r8b
    r8 = t171;

    // 0x181542fe4: sete al
    rax = t172;

    // 0x181542fe7: and dl, al
    rdx = t173;

    // 0x181542fe9: or dl, r8b
    rdx = t174;

    // 0x181542fec: or r10d, esi
    r10 = t175;

    // 0x181542fef: sete al
    rax = t176;

    // 0x181542ff2: and sil, al
    rsi = t177;

    // 0x181542ff8: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x181542fff: mov r10, qword ptr [rbp - 0x68]
    r10 = v6034;

    // 0x181543006: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6511;

    // 0x181543012: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6564;

    // 0x18154301d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6606;

    // 0x18154302f: mov r12, rax
    r12 = v6980;

    // 0x181543032: seta al
    rax = t178;

    // 0x181543035: or al, sil
    rax = t179;

    // 0x181543042: and rbx, rcx
    rbx = t180;

    // 0x181543045: add rbx, r14
    rbx = v7069;

    // 0x181543048: sub dl, al
    rdx = t181;

    // 0x18154304a: movzx eax, dl
    rax = t182;

    // 0x18154304d: shl rax, 0x38
    rax = t183;

    // 0x181543051: sub rbx, r15
    rbx = t184;

    // 0x181543054: add rbx, rax
    rbx = t185;

    // 0x181543062: mov r11, qword ptr [rbp - 0x28]
    r11 = v5382;

    // 0x181543066: imul rbx, r11
    rbx = v7111;

    // 0x18154306a: add r13, rbx
    r13 = t186;

    // 0x18154306d: sub rdi, rbx
    rdi = t187;

    // 0x181543070: imul rdi, qword ptr [rbp - 0x60]
    rdi = t188;

    // 0x181543075: add rdi, r13
    rdi = t189;

    // 0x181543098: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4958;

    // 0x1815430a3: add rax, rcx
    rax = v7185;

    // 0x1815430be: add rdx, rcx
    rdx = v7215;

    // 0x1815430c1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5411;

    // 0x1815430c5: imul rax, rdi
    rax = t190;

    // 0x1815430c9: add rdx, rax
    rdx = t191;

    // 0x1815430e9: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5482;

    // 0x1815430f0: sub rcx, qword ptr [rbp - 0xa0]
    rcx = v7264;

    // 0x1815430f7: mov r8, qword ptr [rbp - 0x110]
    r8 = v4168;

    // 0x1815430fe: add rcx, r8
    rcx = t192;

    // 0x181543101: sub rcx, rax
    rcx = v7276;

    // 0x181543104: mov rdx, rcx
    rdx = v7284;

    // 0x181543111: add rcx, rdx
    rcx = t193;

    // 0x181543114: add rax, qword ptr [rbp - 0xb8]
    rax = v3393;

    // 0x181543128: imul rcx, rdi
    rcx = t194;

    // 0x18154312c: add rdx, rcx
    rdx = t195;

    // 0x181543141: mov rax, qword ptr [rbp - 0x18]
    rax = v6210;

    // 0x181543161: add rax, rcx
    rax = v7359;

    // 0x181543164: imul rax, r11
    rax = v7361;

    // 0x181543178: imul rdx, rdi
    rdx = t196;

    // 0x18154317c: sub rcx, rdx
    rcx = t197;

    // 0x181543189: add rsi, rcx
    rsi = t198;

    // 0x18154318c: imul rsi, qword ptr [rbp - 0x50]
    rsi = v7405;

    // 0x181543191: sub rcx, rsi
    rcx = t199;

    // 0x18154319e: add rdi, rcx
    rdi = t200;

    // 0x1815431a6: mov rcx, r9
    rcx = v7349;

    // 0x1815431a9: add rcx, r8
    rcx = v7274;

    // 0x1815431af: add rcx, rdx
    rcx = t201;

    // 0x1815431b2: add rcx, rsi
    rcx = t202;

    // 0x1815431b5: add rcx, rdi
    rcx = v7465;

    // 0x1815431c2: add rax, rcx
    rax = t203;

    // 0x1815431c5: add rax, r10
    rax = t204;

    // 0x1815431cf: pop rbp
    rbp = v2057;

    // 0x18040c4d8: mov rsp, r12
    rsp = v7056;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6995;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6546;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7019;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6705;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7164;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v7539;

    // 0x18019f210: mov r8, rcx
    r8 = v7539;

    // 0x18019f213: imul r8, rax
    r8 = t205;

    // 0x18019f217: mov r14, r8
    r14 = v7677;

    // 0x18019f21a: shr r14, 0x20
    r14 = t206;

    // 0x18019f21e: mov rcx, r8
    rcx = v7677;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t207;

    // 0x18019f225: shr r14, cl
    r14 = t208;

    // 0x18019f228: mov rsi, rdx
    rsi = v7541;

    // 0x18019f22b: xor r14, r8
    r14 = t209;

    // 0x18019f22e: imul r14, rax
    r14 = t210;

    // 0x18019f232: xor r14, rdi
    r14 = t211;

    // 0x18019f23f: imul rax, r14
    rax = t212;

    // 0x18019f24a: neg rax
    rax = t213;

    // 0x18019f25b: imul rax, r14
    rax = t214;

    // 0x18019f266: neg rax
    rax = t215;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t216;

    // 0x18019f282: neg rax
    rax = t217;

    // 0x18019f293: imul rax, r14
    rax = t218;

    // 0x18019f2a1: xor r8, rdi
    r8 = t219;

    // 0x18019f2a4: xor r8, rax
    r8 = t220;

    // 0x18019f2b1: imul rax, r14
    rax = t221;

    // 0x18019f2bc: sub r9, rax
    r9 = t222;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v7778;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7742;

    // 0x18000fb89: mov rdx, r8
    rdx = v7795;

    // 0x18000fb8c: imul rdx, rax
    rdx = t223;

    // 0x18000fb90: mov r10, rdx
    r10 = v7874;

    // 0x18000fb93: shr r10, 0x20
    r10 = t224;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7874;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t225;

    // 0x18000fb9e: shr r10, cl
    r10 = t226;

    // 0x18000fba1: xor r10, rdx
    r10 = t227;

    // 0x18000fba4: imul r10, rax
    r10 = t228;

    // 0x18000fba8: xor r10, r8
    r10 = t229;

    // 0x18000fbb5: imul rax, r10
    rax = t230;

    // 0x18000fbc3: xor rcx, rax
    rcx = t231;

    // 0x18000fbd0: imul rax, r10
    rax = t232;

    // 0x18000fbde: xor r8, rax
    r8 = t233;

    // 0x18000fbeb: imul rax, r10
    rax = t234;

    // 0x18000fbf9: xor rsi, rax
    rsi = t235;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7929;

    // 0x18000fc04: mov rax, r10
    rax = v7966;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t236;
    *(uint8_t*)0x7fff001fee4e = t237;
    *(uint8_t*)0x7fff001fee4d = t238;
    *(uint8_t*)0x7fff001fee4c = t239;
    *(uint8_t*)0x7fff001fee4b = t240;
    *(uint8_t*)0x7fff001fee4a = t241;
    *(uint8_t*)0x7fff001fee49 = t242;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t243;
    *(uint8_t*)0x7fff001fee7e = t244;
    *(uint8_t*)0x7fff001fee7d = t245;
    *(uint8_t*)0x7fff001fee7c = t246;
    *(uint8_t*)0x7fff001fee7b = t247;
    *(uint8_t*)0x7fff001fee7a = t248;
    *(uint8_t*)0x7fff001fee79 = t249;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t257;
    *(uint8_t*)0x7fff001feebe = t258;
    *(uint8_t*)0x7fff001feebd = t259;
    *(uint8_t*)0x7fff001feebc = t260;
    *(uint8_t*)0x7fff001feebb = t261;
    *(uint8_t*)0x7fff001feeba = t262;
    *(uint8_t*)0x7fff001feeb9 = t263;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t264;
    *(uint8_t*)0x7fff001feec6 = t265;
    *(uint8_t*)0x7fff001feec5 = t266;
    *(uint8_t*)0x7fff001feec4 = t267;
    *(uint8_t*)0x7fff001feec3 = t268;
    *(uint8_t*)0x7fff001feec2 = t269;
    *(uint8_t*)0x7fff001feec1 = t270;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t271;
    *(uint8_t*)0x7fff001feee6 = t272;
    *(uint8_t*)0x7fff001feee5 = t273;
    *(uint8_t*)0x7fff001feee4 = t274;
    *(uint8_t*)0x7fff001feee3 = t275;
    *(uint8_t*)0x7fff001feee2 = t276;
    *(uint8_t*)0x7fff001feee1 = t277;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t278;
    *(uint8_t*)0x7fff001feefe = t279;
    *(uint8_t*)0x7fff001feefd = t280;
    *(uint8_t*)0x7fff001feefc = t281;
    *(uint8_t*)0x7fff001feefb = t282;
    *(uint8_t*)0x7fff001feefa = t283;
    *(uint8_t*)0x7fff001feef9 = t284;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t285;
    *(uint8_t*)0x7fff001fef0e = t286;
    *(uint8_t*)0x7fff001fef0d = t287;
    *(uint8_t*)0x7fff001fef0c = t288;
    *(uint8_t*)0x7fff001fef0b = t289;
    *(uint8_t*)0x7fff001fef0a = t290;
    *(uint8_t*)0x7fff001fef09 = t291;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t292;
    *(uint8_t*)0x7fff001fef36 = t293;
    *(uint8_t*)0x7fff001fef35 = t294;
    *(uint8_t*)0x7fff001fef34 = t295;
    *(uint8_t*)0x7fff001fef33 = t296;
    *(uint8_t*)0x7fff001fef32 = t297;
    *(uint8_t*)0x7fff001fef31 = t298;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t306;
    *(uint8_t*)0x7fff001fef7e = t307;
    *(uint8_t*)0x7fff001fef7d = t308;
    *(uint8_t*)0x7fff001fef7c = t309;
    *(uint8_t*)0x7fff001fef7b = t310;
    *(uint8_t*)0x7fff001fef7a = t311;
    *(uint8_t*)0x7fff001fef79 = t312;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t313;
    *(uint8_t*)0x7fff001fefbe = t314;
    *(uint8_t*)0x7fff001fefbd = t315;
    *(uint8_t*)0x7fff001fefbc = t316;
    *(uint8_t*)0x7fff001fefbb = t317;
    *(uint8_t*)0x7fff001fefba = t318;
    *(uint8_t*)0x7fff001fefb9 = t319;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cf12f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18018bdfc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18018be0a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18018be1f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181542310: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18154233e: cmp rcx, 0x40
    *(bytes<0>*)<sym> = 0x5ff0164e93;

    // 0x181542354: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2854;

    // 0x181542362: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2845;

    // 0x181542366: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2a2fc129bcbeb72d;

    // 0x181542379: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2a2fc129bcbeb72e;

    // 0x18154238e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x63a74fb6b197024c;

    // 0x181542397: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2933;

    // 0x1815423ad: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x63a74fb6b197024b;

    // 0x1815423b3: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815423bc: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2914;

    // 0x1815423d1: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2998;

    // 0x181542489: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3015;

    // 0x1815424fd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x937d02708f850289;

    // 0x181542516: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3376;

    // 0x181542524: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x2;
    *(uint8_t*)0x7fff001fed7e = 0xf9;
    *(uint8_t*)0x7fff001fed7d = 0x9b;
    *(uint8_t*)0x7fff001fed7c = 0x35;
    *(uint8_t*)0x7fff001fed7b = 0xf;
    *(uint8_t*)0x7fff001fed7a = 0xd5;
    *(uint8_t*)0x7fff001fed79 = 0x78;
    *(uint64_t*)0x7fff001fed78 = v3393;

    // 0x18154254b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xa9;
    *(uint8_t*)0x7fff001fedbe = 0x59;
    *(uint8_t*)0x7fff001fedbd = 0x7c;
    *(uint8_t*)0x7fff001fedbc = 0x5f;
    *(uint8_t*)0x7fff001fedbb = 0xf0;
    *(uint8_t*)0x7fff001fedba = 0x16;
    *(uint8_t*)0x7fff001fedb9 = 0x4e;
    *(uint64_t*)0x7fff001fedb8 = v2811;

    // 0x181542555: cmp r8d, 0x40
    *(bytes<0>*)<sym> = 0x164e93;

    // 0x18154256f: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x597c5ff;

    // 0x1815425a4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t320;
    *(uint8_t*)0x7fff001fedf6 = t321;
    *(uint8_t*)0x7fff001fedf5 = t322;
    *(uint8_t*)0x7fff001fedf4 = t323;
    *(uint8_t*)0x7fff001fedf3 = t324;
    *(uint8_t*)0x7fff001fedf2 = t325;
    *(uint8_t*)0x7fff001fedf1 = t326;
    *(uint64_t*)0x7fff001fedf0 = v3575;

    // 0x1815425b8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x20feb1925927f14a;

    // 0x1815425dd: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3634;

    // 0x1815425fe: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3632;

    // 0x181542608: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3694;

    // 0x18154260f: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3613;

    // 0x18154262d: mov r9d, eax
    *(bytes<0>*)<sym> = t327;

    // 0x181542630: and r9d, edx
    *(bytes<0>*)<sym> = t328;

    // 0x181542639: mov r14d, eax
    *(bytes<0>*)<sym> = t327;

    // 0x18154263c: and r14d, r11d
    *(bytes<0>*)<sym> = t329;

    // 0x18154263f: add r14d, r14d
    *(bytes<0>*)<sym> = t330;

    // 0x181542642: add r11d, eax
    *(bytes<0>*)<sym> = t331;

    // 0x181542645: and r11d, edx
    *(bytes<0>*)<sym> = t332;

    // 0x18154264d: neg r14d
    *(bytes<0>*)<sym> = t333;

    // 0x181542650: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x181542657: lea r12d, [rax + r14]
    *(bytes<0>*)<sym> = t334;

    // 0x18154265b: add r12d, 0xd7f4
    *(bytes<0>*)<sym> = t335;

    // 0x181542662: mov r13d, eax
    *(bytes<0>*)<sym> = t327;

    // 0x181542665: shr r13d, 0x15
    *(bytes<0>*)<sym> = t336;

    // 0x181542669: mov r14d, eax
    *(bytes<0>*)<sym> = t327;

    // 0x18154266c: shr r14d, 0x14
    *(bytes<0>*)<sym> = t337;

    // 0x181542670: and r14d, 0xfa
    *(bytes<0>*)<sym> = t338;

    // 0x181542677: and r12d, edi
    *(bytes<0>*)<sym> = t339;

    // 0x18154267d: cmp r12d, r11d
    *(bytes<0>*)<sym> = t340;

    // 0x181542684: or r15d, r14d
    *(bytes<0>*)<sym> = t341;

    // 0x181542687: cmp r11d, r9d
    *(bytes<0>*)<sym> = t342;

    // 0x18154268f: sub r13d, r15d
    *(bytes<0>*)<sym> = t343;

    // 0x1815426bd: shl r13d, 0x15
    *(bytes<0>*)<sym> = t344;

    // 0x1815426c8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t345;
    *(uint8_t*)0x7fff001fed2e = t346;
    *(uint8_t*)0x7fff001fed2d = t347;
    *(uint8_t*)0x7fff001fed2c = t348;
    *(uint8_t*)0x7fff001fed2b = t349;
    *(uint8_t*)0x7fff001fed2a = t350;
    *(uint8_t*)0x7fff001fed29 = t351;
    *(uint64_t*)0x7fff001fed28 = v3986;

    // 0x1815426d5: mov r14d, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x1815426d8: and r14d, r9d
    *(bytes<0>*)<sym> = t353;

    // 0x1815426db: add r14d, r14d
    *(bytes<0>*)<sym> = t354;

    // 0x1815426de: lea edx, [rcx + r9]
    *(bytes<0>*)<sym> = t355;

    // 0x1815426e2: and edx, edi
    *(bytes<0>*)<sym> = t356;

    // 0x1815426e4: neg r14d
    *(bytes<0>*)<sym> = t357;

    // 0x1815426e7: add r14d, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x1815426ea: add r14d, 0x7d3a
    *(bytes<0>*)<sym> = t359;

    // 0x1815426f1: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t360;
    *(uint8_t*)0x7fff001fed9e = t361;
    *(uint8_t*)0x7fff001fed9d = t362;
    *(uint8_t*)0x7fff001fed9c = t363;
    *(uint8_t*)0x7fff001fed9b = t364;
    *(uint8_t*)0x7fff001fed9a = t365;
    *(uint8_t*)0x7fff001fed99 = t366;
    *(uint64_t*)0x7fff001fed98 = v3753;

    // 0x181542703: and eax, 0x236
    *(bytes<0>*)<sym> = t367;

    // 0x181542708: and r14d, edi
    *(bytes<0>*)<sym> = t368;

    // 0x18154270d: cmp r14d, edx
    *(bytes<0>*)<sym> = t369;

    // 0x181542713: or ecx, eax
    *(bytes<0>*)<sym> = t370;

    // 0x181542715: cmp edx, r9d
    *(bytes<0>*)<sym> = t371;

    // 0x181542723: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t372;
    *(uint8_t*)0x7fff001fedb6 = t373;
    *(uint8_t*)0x7fff001fedb5 = t374;
    *(uint8_t*)0x7fff001fedb4 = t375;
    *(uint8_t*)0x7fff001fedb3 = t376;
    *(uint8_t*)0x7fff001fedb2 = t377;
    *(uint8_t*)0x7fff001fedb1 = t378;
    *(uint64_t*)0x7fff001fedb0 = v4142;

    // 0x18154272b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t379;
    *(uint8_t*)0x7fff001fee16 = t380;
    *(uint8_t*)0x7fff001fee15 = t381;
    *(uint8_t*)0x7fff001fee14 = t382;
    *(uint8_t*)0x7fff001fee13 = t383;
    *(uint8_t*)0x7fff001fee12 = t384;
    *(uint8_t*)0x7fff001fee11 = t385;
    *(uint64_t*)0x7fff001fee10 = v4155;

    // 0x181542733: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v4168;

    // 0x18154273e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t386;
    *(uint8_t*)0x7fff001fedfe = t387;
    *(uint8_t*)0x7fff001fedfd = t388;
    *(uint8_t*)0x7fff001fedfc = t389;
    *(uint8_t*)0x7fff001fedfb = t390;
    *(uint8_t*)0x7fff001fedfa = t391;
    *(uint8_t*)0x7fff001fedf9 = t392;
    *(uint64_t*)0x7fff001fedf8 = v4181;

    // 0x181542749: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t393;
    *(uint8_t*)0x7fff001fed3e = t394;
    *(uint8_t*)0x7fff001fed3d = t395;
    *(uint8_t*)0x7fff001fed3c = t396;
    *(uint8_t*)0x7fff001fed3b = t397;
    *(uint8_t*)0x7fff001fed3a = t398;
    *(uint8_t*)0x7fff001fed39 = t399;
    *(uint64_t*)0x7fff001fed38 = v4194;

    // 0x181542757: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t400;
    *(uint8_t*)0x7fff001fed36 = t401;
    *(uint8_t*)0x7fff001fed35 = t402;
    *(uint8_t*)0x7fff001fed34 = t403;
    *(uint8_t*)0x7fff001fed33 = t404;
    *(uint8_t*)0x7fff001fed32 = t405;
    *(uint8_t*)0x7fff001fed31 = t406;
    *(uint64_t*)0x7fff001fed30 = v4207;

    // 0x181542769: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4224;

    // 0x181542775: lea eax, [r13 + r12 + 0xfa00000]
    *(bytes<0>*)<sym> = t407;

    // 0x181542786: mov dword ptr [rbx + rdx], eax
    *(uint8_t*)0x7fff001fedaf = t408;
    *(uint8_t*)0x7fff001fedae = t409;
    *(uint8_t*)0x7fff001fedad = t410;
    *(uint8_t*)0x7fff001fedac = t411;
    *(uint32_t*)0x7fff001fedac = v4241;

    // 0x181542789: sub r15d, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x1815427cd: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4239;

    // 0x1815427f4: shl r15d, 0x15
    *(bytes<0>*)<sym> = t413;

    // 0x18154280a: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181542813: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181542815: lea ecx, [r15 + r14 + 0x23600000]
    *(bytes<0>*)<sym> = t414;

    // 0x18154282b: mov dword ptr [rdi + r11], ecx
    *(uint8_t*)0x7fff001fedaf = t415;
    *(uint8_t*)0x7fff001fedae = t416;
    *(uint8_t*)0x7fff001fedad = t417;
    *(uint8_t*)0x7fff001fedac = t418;
    *(uint32_t*)0x7fff001fedac = v4458;

    // 0x18154288f: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001fedaf = 0x8a;
    *(uint8_t*)0x7fff001fedae = 0xa7;
    *(uint8_t*)0x7fff001fedad = 0x6f;
    *(uint8_t*)0x7fff001fedac = 0x22;
    *(uint32_t*)0x7fff001fedac = 0x8aa76f22;

    // 0x181542926: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x51;
    *(uint8_t*)0x7fff001fed5e = 0xd7;
    *(uint8_t*)0x7fff001fed5d = 0xf2;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0xec;
    *(uint8_t*)0x7fff001fed5a = 0xab;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v4750;

    // 0x181542944: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x9e;
    *(uint8_t*)0x7fff001fed56 = 0xe6;
    *(uint8_t*)0x7fff001fed55 = 0x7;
    *(uint8_t*)0x7fff001fed54 = 0x9f;
    *(uint8_t*)0x7fff001fed53 = 0x4e;
    *(uint8_t*)0x7fff001fed52 = 0x68;
    *(uint8_t*)0x7fff001fed51 = 0xf9;
    *(uint64_t*)0x7fff001fed50 = v4788;

    // 0x181542975: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4839;

    // 0x1815429c5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xe;
    *(uint8_t*)0x7fff001fed6e = 0x79;
    *(uint8_t*)0x7fff001fed6d = 0x24;
    *(uint8_t*)0x7fff001fed6c = 0xf8;
    *(uint8_t*)0x7fff001fed6b = 0x45;
    *(uint8_t*)0x7fff001fed6a = 0x3;
    *(uint8_t*)0x7fff001fed69 = 0x4e;
    *(uint64_t*)0x7fff001fed68 = v4934;

    // 0x1815429dc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4958;

    // 0x181542a15: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x3a;
    *(uint8_t*)0x7fff001fed46 = 0xea;
    *(uint8_t*)0x7fff001fed45 = 0xcf;
    *(uint8_t*)0x7fff001fed44 = 0xa;
    *(uint8_t*)0x7fff001fed43 = 0x30;
    *(uint8_t*)0x7fff001fed42 = 0x2b;
    *(uint8_t*)0x7fff001fed41 = 0xc3;
    *(uint64_t*)0x7fff001fed40 = v5036;

    // 0x181542b1a: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5336;

    // 0x181542b3e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5382;

    // 0x181542b51: and ecx, edi
    *(bytes<0>*)<sym> = t419;

    // 0x181542b56: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t420;
    *(uint8_t*)0x7fff001fedf6 = t421;
    *(uint8_t*)0x7fff001fedf5 = t422;
    *(uint8_t*)0x7fff001fedf4 = t423;
    *(uint8_t*)0x7fff001fedf3 = t424;
    *(uint8_t*)0x7fff001fedf2 = t425;
    *(uint8_t*)0x7fff001fedf1 = t426;
    *(uint64_t*)0x7fff001fedf0 = v5411;

    // 0x181542b89: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t427;
    *(uint8_t*)0x7fff001fed66 = t428;
    *(uint8_t*)0x7fff001fed65 = t429;
    *(uint8_t*)0x7fff001fed64 = t430;
    *(uint8_t*)0x7fff001fed63 = t431;
    *(uint8_t*)0x7fff001fed62 = t432;
    *(uint8_t*)0x7fff001fed61 = t433;
    *(uint64_t*)0x7fff001fed60 = v5482;

    // 0x181542bae: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t434;
    *(uint8_t*)0x7fff001fedce = t435;
    *(uint8_t*)0x7fff001fedcd = t436;
    *(uint8_t*)0x7fff001fedcc = t437;
    *(uint8_t*)0x7fff001fedcb = t438;
    *(uint8_t*)0x7fff001fedca = t439;
    *(uint8_t*)0x7fff001fedc9 = t440;
    *(uint64_t*)0x7fff001fedc8 = v5532;

    // 0x181542c7a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5763;

    // 0x181542cc3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x259569dd911d8eb9;

    // 0x181542cd6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5870;

    // 0x181542d45: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t441;
    *(uint8_t*)0x7fff001fedce = t442;
    *(uint8_t*)0x7fff001fedcd = t443;
    *(uint8_t*)0x7fff001fedcc = t444;
    *(uint8_t*)0x7fff001fedcb = t445;
    *(uint8_t*)0x7fff001fedca = t446;
    *(uint8_t*)0x7fff001fedc9 = t447;
    *(uint64_t*)0x7fff001fedc8 = v6034;

    // 0x181542d68: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6071;

    // 0x181542db5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xb4;
    *(uint8_t*)0x7fff001fed76 = 0xe5;
    *(uint8_t*)0x7fff001fed75 = 0xbf;
    *(uint8_t*)0x7fff001fed74 = 0x97;
    *(uint8_t*)0x7fff001fed73 = 0xd1;
    *(uint8_t*)0x7fff001fed72 = 0x33;
    *(uint8_t*)0x7fff001fed71 = 0x45;
    *(uint64_t*)0x7fff001fed70 = v6153;

    // 0x181542ddd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6210;

    // 0x181542de8: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6232;

    // 0x181542e04: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t448;
    *(uint8_t*)0x7fff001fedfe = t449;
    *(uint8_t*)0x7fff001fedfd = t450;
    *(uint8_t*)0x7fff001fedfc = t451;
    *(uint8_t*)0x7fff001fedfb = t452;
    *(uint8_t*)0x7fff001fedfa = t453;
    *(uint8_t*)0x7fff001fedf9 = t454;
    *(uint64_t*)0x7fff001fedf8 = v6283;

    // 0x181542e21: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t455;
    *(uint8_t*)0x7fff001fee16 = t456;
    *(uint8_t*)0x7fff001fee15 = t457;
    *(uint8_t*)0x7fff001fee14 = t458;
    *(uint8_t*)0x7fff001fee13 = t459;
    *(uint8_t*)0x7fff001fee12 = t460;
    *(uint8_t*)0x7fff001fee11 = t461;
    *(uint64_t*)0x7fff001fee10 = v6332;

    // 0x181542e91: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t462;
    *(uint8_t*)0x7fff001fedd6 = t463;
    *(uint8_t*)0x7fff001fedd5 = t464;
    *(uint8_t*)0x7fff001fedd4 = t465;
    *(uint8_t*)0x7fff001fedd3 = t466;
    *(uint8_t*)0x7fff001fedd2 = t467;
    *(uint8_t*)0x7fff001fedd1 = t468;
    *(uint64_t*)0x7fff001fedd0 = v6481;

    // 0x181542e99: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t469;
    *(uint8_t*)0x7fff001fee16 = t470;
    *(uint8_t*)0x7fff001fee15 = t471;
    *(uint8_t*)0x7fff001fee14 = t472;
    *(uint8_t*)0x7fff001fee13 = t473;
    *(uint8_t*)0x7fff001fee12 = t474;
    *(uint8_t*)0x7fff001fee11 = t475;
    *(uint64_t*)0x7fff001fee10 = v6511;

    // 0x181542eb2: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t476;
    *(uint8_t*)0x7fff001fedb6 = t477;
    *(uint8_t*)0x7fff001fedb5 = t478;
    *(uint8_t*)0x7fff001fedb4 = t479;
    *(uint8_t*)0x7fff001fedb3 = t480;
    *(uint8_t*)0x7fff001fedb2 = t481;
    *(uint8_t*)0x7fff001fedb1 = t482;
    *(uint64_t*)0x7fff001fedb0 = v6564;

    // 0x181542edc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t483;
    *(uint8_t*)0x7fff001fedfe = t484;
    *(uint8_t*)0x7fff001fedfd = t485;
    *(uint8_t*)0x7fff001fedfc = t486;
    *(uint8_t*)0x7fff001fedfb = t487;
    *(uint8_t*)0x7fff001fedfa = t488;
    *(uint8_t*)0x7fff001fedf9 = t489;
    *(uint64_t*)0x7fff001fedf8 = v6606;

    // 0x181542f69: mov eax, edx
    *(bytes<0>*)<sym> = t490;

    // 0x181542f6b: and eax, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x181542f6d: add eax, eax
    *(bytes<0>*)<sym> = t492;

    // 0x181542f6f: neg eax
    *(bytes<0>*)<sym> = t493;

    // 0x181542f71: lea ebx, [rdx + rax]
    *(bytes<0>*)<sym> = t494;

    // 0x181542f74: add ebx, 0x3607d3a
    *(bytes<0>*)<sym> = t495;

    // 0x181542f7a: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t496;

    // 0x181542f82: and eax, edx
    *(bytes<0>*)<sym> = t497;

    // 0x181542f84: and ebx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x181542fa9: and r10d, 4
    *(bytes<0>*)<sym> = t499;

    // 0x181542faf: cmp eax, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x181542fb6: cmp ebx, eax
    *(bytes<0>*)<sym> = t501;

    // 0x181542fbc: lea r9d, [rdx + r8]
    *(bytes<0>*)<sym> = t502;

    // 0x181542fc0: add r9d, 2
    *(bytes<0>*)<sym> = t503;

    // 0x181542fc7: sub ecx, r10d
    *(bytes<0>*)<sym> = t504;

    // 0x181542fca: sub ecx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x181542fd6: lea eax, [rdx + r8]
    *(bytes<0>*)<sym> = t502;

    // 0x181542fda: cmp r9d, 2
    *(bytes<0>*)<sym> = t506;

    // 0x181542fe2: test eax, eax
    *(bytes<0>*)<sym> = v6919;

    // 0x181542fec: or r10d, esi
    *(bytes<0>*)<sym> = t507;

    // 0x181542ff5: cmp ecx, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x181543003: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t509;
    *(uint8_t*)0x7fff001fee46 = t510;
    *(uint8_t*)0x7fff001fee45 = t511;
    *(uint8_t*)0x7fff001fee44 = t512;
    *(uint8_t*)0x7fff001fee43 = t513;
    *(uint8_t*)0x7fff001fee42 = t514;
    *(uint8_t*)0x7fff001fee41 = t515;
    *(uint64_t*)0x7fff001fee40 = v6982;

    // 0x18154300a: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t516;
    *(uint8_t*)0x7fff001fee7e = t517;
    *(uint8_t*)0x7fff001fee7d = t518;
    *(uint8_t*)0x7fff001fee7c = t519;
    *(uint8_t*)0x7fff001fee7b = t520;
    *(uint8_t*)0x7fff001fee7a = t521;
    *(uint8_t*)0x7fff001fee79 = t522;
    *(uint64_t*)0x7fff001fee78 = v6995;

    // 0x18154300e: mov qword ptr [rax + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t523;
    *(uint8_t*)0x7fff001feebe = t524;
    *(uint8_t*)0x7fff001feebd = t525;
    *(uint8_t*)0x7fff001feebc = t526;
    *(uint8_t*)0x7fff001feebb = t527;
    *(uint8_t*)0x7fff001feeba = t528;
    *(uint8_t*)0x7fff001feeb9 = t529;
    *(uint64_t*)0x7fff001feeb8 = v6546;

    // 0x181543016: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t530;
    *(uint8_t*)0x7fff001feec6 = t531;
    *(uint8_t*)0x7fff001feec5 = t532;
    *(uint8_t*)0x7fff001feec4 = t533;
    *(uint8_t*)0x7fff001feec3 = t534;
    *(uint8_t*)0x7fff001feec2 = t535;
    *(uint8_t*)0x7fff001feec1 = t536;
    *(uint64_t*)0x7fff001feec0 = v7019;

    // 0x181543021: mov qword ptr [rax + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = t537;
    *(uint8_t*)0x7fff001fef06 = t538;
    *(uint8_t*)0x7fff001fef05 = t539;
    *(uint8_t*)0x7fff001fef04 = t540;
    *(uint8_t*)0x7fff001fef03 = t541;
    *(uint8_t*)0x7fff001fef02 = t542;
    *(uint8_t*)0x7fff001fef01 = t543;
    *(uint64_t*)0x7fff001fef00 = v7032;

    // 0x181543028: mov qword ptr [rax + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t544;
    *(uint8_t*)0x7fff001fef0e = t545;
    *(uint8_t*)0x7fff001fef0d = t546;
    *(uint8_t*)0x7fff001fef0c = t547;
    *(uint8_t*)0x7fff001fef0b = t548;
    *(uint8_t*)0x7fff001fef0a = t549;
    *(uint8_t*)0x7fff001fef09 = t550;
    *(uint64_t*)0x7fff001fef08 = v6705;

    // 0x18154304a: movzx eax, dl
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x181543078: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
    *(uint64_t*)0x7fff001fefb0 = v7164;

    // 0x1815430cc: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v7231;

    // 0x18154312f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t567;
    *(uint8_t*)0x7fff001fefe6 = t568;
    *(uint8_t*)0x7fff001fefe5 = t569;
    *(uint8_t*)0x7fff001fefe4 = t570;
    *(uint8_t*)0x7fff001fefe3 = t571;
    *(uint8_t*)0x7fff001fefe2 = t572;
    *(uint8_t*)0x7fff001fefe1 = t573;
    *(uint64_t*)0x7fff001fefe0 = v7326;

    // 0x18040c4db: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x18040c4e0;

    // 0x18040c4e8: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x18040c4ed;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t574;
    *(uint8_t*)0x7fff001feff6 = t575;
    *(uint8_t*)0x7fff001feff5 = t576;
    *(uint8_t*)0x7fff001feff4 = t577;
    *(uint8_t*)0x7fff001feff3 = t578;
    *(uint8_t*)0x7fff001feff2 = t579;
    *(uint8_t*)0x7fff001feff1 = t580;
    *(uint64_t*)0x7fff001feff0 = v7551;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t581;
    *(uint8_t*)0x7fff001fefee = t582;
    *(uint8_t*)0x7fff001fefed = t583;
    *(uint8_t*)0x7fff001fefec = t584;
    *(uint8_t*)0x7fff001fefeb = t585;
    *(uint8_t*)0x7fff001fefea = t586;
    *(uint8_t*)0x7fff001fefe9 = t587;
    *(uint64_t*)0x7fff001fefe8 = v7567;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t588;
    *(uint8_t*)0x7fff001fefe6 = t589;
    *(uint8_t*)0x7fff001fefe5 = t590;
    *(uint8_t*)0x7fff001fefe4 = t591;
    *(uint8_t*)0x7fff001fefe3 = t592;
    *(uint8_t*)0x7fff001fefe2 = t593;
    *(uint8_t*)0x7fff001fefe1 = t594;
    *(uint64_t*)0x7fff001fefe0 = v7525;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t595;
    *(uint8_t*)0x7fff001fefde = t596;
    *(uint8_t*)0x7fff001fefdd = t597;
    *(uint8_t*)0x7fff001fefdc = t598;
    *(uint8_t*)0x7fff001fefdb = t599;
    *(uint8_t*)0x7fff001fefda = t600;
    *(uint8_t*)0x7fff001fefd9 = t601;
    *(uint64_t*)0x7fff001fefd8 = v7581;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t602;
    *(uint8_t*)0x7fff001fefd6 = t603;
    *(uint8_t*)0x7fff001fefd5 = t604;
    *(uint8_t*)0x7fff001fefd4 = t605;
    *(uint8_t*)0x7fff001fefd3 = t606;
    *(uint8_t*)0x7fff001fefd2 = t607;
    *(uint8_t*)0x7fff001fefd1 = t608;
    *(uint64_t*)0x7fff001fefd0 = v7559;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = t609;
    *(uint8_t*)0x7fff001fefa6 = t610;
    *(uint8_t*)0x7fff001fefa5 = t611;
    *(uint8_t*)0x7fff001fefa4 = t612;
    *(uint8_t*)0x7fff001fefa3 = t613;
    *(uint8_t*)0x7fff001fefa2 = t614;
    *(uint8_t*)0x7fff001fefa1 = t615;
    *(uint64_t*)0x7fff001fefa0 = v7706;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = t616;
    *(uint8_t*)0x7fff001fef9e = t617;
    *(uint8_t*)0x7fff001fef9d = t618;
    *(uint8_t*)0x7fff001fef9c = t619;
    *(uint8_t*)0x7fff001fef9b = t620;
    *(uint8_t*)0x7fff001fef9a = t621;
    *(uint8_t*)0x7fff001fef99 = t622;
    *(uint64_t*)0x7fff001fef98 = v7671;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7760;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t623;
```
