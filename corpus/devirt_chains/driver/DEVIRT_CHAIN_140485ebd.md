# Devirtualized pseudocode — chain driver_140485ebd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140485ebd` |
| seed | `0x80cee36ee8399e12` |
| insns_emulated | `3592` |
| expected_insns | `900` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3b99d2b8102b19ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 878 |
| raw mem_writes | 6407 |
| stmts after lifting | 2173 |
| constant-only writes before fold | 1222 |
| constant-only writes after fold  | 1222 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 582 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x53d671a095e1d5c4
   rcx = 0x225d92cec21347a3
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x3b99d2b8102b19bc
```

## CSE common sub-expressions

```
    t1 = (v4536 ^ v4534)
    t2 = (v4538 * v4534)
    t3 = (v4549 >> 0x3c)
    t4 = (v4558 >> 0x20)
    t5 = (v4560 >> (zext<64>(extract<7:0>(v4551)) & 0x3f))
    t6 = (v4567 ^ v4545)
    t7 = (v4583 ^ v4581)
    t8 = (v4585 * v4581)
    t9 = (v4596 >> 0x3c)
   t10 = (v4605 >> 0x20)
   t11 = (v4607 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
   t12 = (v4574 * v4534)
   t13 = (v4614 ^ v4592)
   t14 = (v4625 * v4581)
   t15 = (v4632 ^ v4621)
   t16 = (v4645 ^ v4643)
   t17 = (v4647 * v4643)
   t18 = (v4658 >> 0x3c)
   t19 = (v4667 >> 0x20)
   t20 = (v4669 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t21 = (v4683 ^ v4636)
   t22 = (v4676 ^ v4654)
   t23 = (v4705 * v4643)
   t24 = (v4712 ^ v4621)
   t25 = (v4723 ^ v4716)
   t26 = (v4745 ^ v4743)
   t27 = (v4747 * v4743)
   t28 = (v4758 >> 0x3c)
   t29 = (v4767 >> 0x20)
   t30 = (v4769 >> (zext<64>(extract<7:0>(v4760)) & 0x3f))
   t31 = (v4776 ^ v4754)
   t32 = (v4783 * v4743)
   t33 = (v4790 ^ v4621)
   t34 = (v4801 ^ v4794)
   t35 = (v4725 | v4692)
   t36 = (v4886 | v4810)
   t37 = concat(0x0, ((v4905 == 1) ? 0x1 : 0x0))
   t38 = (v3097 ^ v4911)
   t39 = (v4913 * v4911)
   t40 = (v4924 >> 0x3c)
   t41 = (v4933 >> 0x20)
   t42 = (v4935 >> (zext<64>(extract<7:0>(v4926)) & 0x3f))
   t43 = (v4942 ^ v4920)
   t44 = (v4967 * v4911)
   t45 = (v4974 ^ v4621)
   t46 = (v4978 - v4851)
   t47 = (v5005 ^ v5001)
   t48 = (v5007 * v5001)
   t49 = (v5018 >> 0x3c)
   t50 = (v5027 >> 0x20)
   t51 = (v5029 >> (zext<64>(extract<7:0>(v5020)) & 0x3f))
   t52 = (v5043 + v4993)
   t53 = (v5036 ^ v5014)
   t54 = (v5088 * v5001)
   t55 = (v5101 ^ v5099)
   t56 = (v5103 * v5099)
   t57 = (v5114 >> 0x3c)
   t58 = (v5123 >> 0x20)
   t59 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t60 = (v5132 ^ v5110)
   t61 = (v5139 * v5099)
   t62 = (v5095 ^ v5146)
   t63 = (v5159 ^ v5157)
   t64 = (v5161 * v5157)
   t65 = (v5172 >> 0x3c)
   t66 = (v5181 >> 0x20)
   t67 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t68 = (v5197 ^ v5150)
   t69 = (v5190 ^ v5168)
   t70 = (v5206 * v5157)
   t71 = (v5213 ^ v5146)
   t72 = (v5224 ^ v5217)
   t73 = (v5226 | v5199)
   t74 = (v5242 ^ v5240)
   t75 = (v5244 * v5240)
   t76 = (v5255 >> 0x3c)
   t77 = (v5264 >> 0x20)
   t78 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
   t79 = (v5273 ^ v5251)
   t80 = (v5280 * v5240)
   t81 = (v5287 ^ v5146)
   t82 = (v5298 ^ v5291)
   t83 = (v5300 | v5233)
   t84 = concat(0x0, ((v5340 == 1) ? 0x1 : 0x0))
   t85 = (v5368 ^ v5366)
   t86 = (v5370 * v5366)
   t87 = (v5381 >> 0x3c)
   t88 = (v5390 >> 0x20)
   t89 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t90 = (v5399 ^ v5377)
   t91 = (v5406 * v5366)
   t92 = (v5413 ^ v5146)
   t93 = (v5435 - v4851)
   t94 = (v5469 + v5461)
   t95 = (v5544 * v5003)
   t96 = (v5572 * v5570)
   t97 = zext<?>(v5582)
   t98 = zext<?>(v5585)
   t99 = zext<?>(v5593)
  t100 = zext<?>(v5596)
  t101 = zext<?>(v5604)
  t102 = zext<?>(v5613)
  t103 = zext<?>(v5616)
  t104 = zext<?>(v5624)
  t105 = zext<?>(v5633)
  t106 = zext<?>(v5642)
  t107 = zext<?>(v5651)
  t108 = (v5659 >> 0x1e)
  t109 = zext<?>(v5668)
  t110 = zext<?>(v5671)
  t111 = (v5679 >> 0x1d)
  t112 = zext<?>(v5688)
  t113 = concat(0x0, (((~(v5705) & ~(v5709)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5721)
  t115 = zext<?>(v5732)
  t116 = zext<?>(v5741)
  t117 = (v5742 << 0x1e)
  t118 = (v5652 | v5752)
  t119 = zext<?>(v5766)
  t120 = zext<?>(v5774)
  t121 = (v5782 >> 0x3c)
  t122 = (v5791 >> 0x3b)
  t123 = concat(extract<63:8>(v5793), (extract<7:0>(v5793) & 0xe))
  t124 = zext<?>(v5807)
  t125 = zext<?>(v5816)
  t126 = concat(extract<63:8>(v5817), ((v5830 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, ((((~(v5705) & ~(v5709)) == 1) ? 0x1 : 0x0) & ((v5830 == 1) ? 0x1 : 0x0)))
  t128 = concat(extract<63:8>(v5767), (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v5767), ((((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0) | ((((~(v5705) & ~(v5709)) == 1) ? 0x1 : 0x0) & ((v5830 == 1) ? 0x1 : 0x0))))
  t130 = concat(extract<63:8>(v5767), (((((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0) | ((((~(v5705) & ~(v5709)) == 1) ? 0x1 : 0x0) & ((v5830 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5793) & 0xe)))
  t131 = concat(extract<63:8>(v5784), (extract<7:0>(v5784) + zext<?>(v5867)))
  t132 = concat(extract<63:8>(v5767), ~((((((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0) | ((((~(v5705) & ~(v5709)) == 1) ? 0x1 : 0x0) & ((v5830 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5793) & 0xe))))
  t133 = concat(extract<63:8>(v5767), (~((((((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0) | ((((~(v5705) & ~(v5709)) == 1) ? 0x1 : 0x0) & ((v5830 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5793) & 0xe))) + (extract<7:0>(v5784) + zext<?>(v5867))))
  t134 = (v5965 & v5759)
  t135 = zext<?>(v5975)
  t136 = (v5976 << 0x3c)
  t137 = (v5967 | v5978)
  t138 = (v5985 + v5574)
  t139 = (v6018 * v6025)
  t140 = (v6027 - v6014)
  t141 = (v6102 >> 0x26)
  t142 = (v5546 + v6043)
  t143 = (v6128 & v6126)
  t144 = (v6072 & v6126)
  t145 = (v6144 >> 0x27)
  t146 = zext<?>(v6168)
  t147 = (v6074 & v6126)
  t148 = (v6192 << 0x27)
  t149 = (v6202 | v6177)
  t150 = (v6216 & v6209)
  t151 = zext<?>(v6225)
  t152 = (v6233 * v6226)
  t153 = (v6239 * v6218)
  t154 = (v6241 + v6235)
  t155 = (v6253 * v6245)
  t156 = (v5574 - v6043)
  t157 = (v6259 + v6255)
  t158 = (v6275 * v6025)
  t159 = (v6277 - v6043)
  t160 = (v6245 + v6515)
  t161 = (v6517 & v6126)
  t162 = (v6245 >> 0x27)
  t163 = zext<?>(v6553)
  t164 = (v6554 << 0x27)
  t165 = (v6562 | v6519)
  t166 = (v6576 * v6569)
  t167 = (v6636 | v4725)
  t168 = (v6645 - v6647)
  t169 = (v6638 | v4685)
  t170 = concat(extract<63:8>(v6679), ((v6684 == 0) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v6679), (((v6684 == 0) ? 0x1 : 0x0) | 0x1))
  t172 = concat(extract<63:8>(v6679), ((((v6684 == 0) ? 0x1 : 0x0) | 0x1) & 0x11))
  t173 = zext<?>(v6703)
  t174 = (v6706 * v6649)
  t175 = (v6713 + v6647)
  t176 = (v6741 - v6735)
  t177 = (v6818 - v6811)
  t178 = (v6828 + v6820)
  t179 = concat(extract<63:8>(v6820), 0x0)
  t180 = concat(extract<63:8>(v6717), 0x1)
  t181 = concat(extract<63:8>(v6717), 0x0)
  t182 = (v7078 + v5417)
  t183 = (v7118 + v7116)
  t184 = (v7484 * v7482)
  t185 = (v7490 >> 0x20)
  t186 = (v7499 >> 0x3c)
  t187 = (v7492 >> (zext<64>(extract<7:0>(v7501)) & 0x3f))
  t188 = (v7508 ^ v7486)
  t189 = (v7515 * v7482)
  t190 = (v7522 ^ v7480)
  t191 = (v7533 * v7526)
  t192 = (v7539 ^ v7480)
  t193 = (v7541 ^ v7535)
  t194 = (v7555 * v7526)
  t195 = (v7561 ^ v7557)
  t196 = (v7570 * v7526)
  t197 = (v7576 - v7572)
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
  t282 = extract<63:56>(v3072)
  t283 = extract<55:48>(v3072)
  t284 = extract<47:40>(v3072)
  t285 = extract<39:32>(v3072)
  t286 = extract<31:24>(v3072)
  t287 = extract<23:16>(v3072)
  t288 = extract<15:8>(v3072)
  t289 = extract<63:56>(v3112)
  t290 = extract<55:48>(v3112)
  t291 = extract<47:40>(v3112)
  t292 = extract<39:32>(v3112)
  t293 = extract<31:24>(v3112)
  t294 = extract<23:16>(v3112)
  t295 = extract<15:8>(v3112)
  t296 = extract<63:56>(v3125)
  t297 = extract<55:48>(v3125)
  t298 = extract<47:40>(v3125)
  t299 = extract<39:32>(v3125)
  t300 = extract<31:24>(v3125)
  t301 = extract<23:16>(v3125)
  t302 = extract<15:8>(v3125)
  t303 = extract<63:56>(v3140)
  t304 = extract<55:48>(v3140)
  t305 = extract<47:40>(v3140)
  t306 = extract<39:32>(v3140)
  t307 = extract<31:24>(v3140)
  t308 = extract<23:16>(v3140)
  t309 = extract<15:8>(v3140)
  t310 = extract<63:56>(v3153)
  t311 = extract<55:48>(v3153)
  t312 = extract<47:40>(v3153)
  t313 = extract<39:32>(v3153)
  t314 = extract<31:24>(v3153)
  t315 = extract<23:16>(v3153)
  t316 = extract<15:8>(v3153)
  t317 = extract<63:56>(v3166)
  t318 = extract<55:48>(v3166)
  t319 = extract<47:40>(v3166)
  t320 = extract<39:32>(v3166)
  t321 = extract<31:24>(v3166)
  t322 = extract<23:16>(v3166)
  t323 = extract<15:8>(v3166)
  t324 = extract<63:56>(v3179)
  t325 = extract<55:48>(v3179)
  t326 = extract<47:40>(v3179)
  t327 = extract<39:32>(v3179)
  t328 = extract<31:24>(v3179)
  t329 = extract<23:16>(v3179)
  t330 = extract<15:8>(v3179)
  t331 = extract<63:56>(v4685)
  t332 = extract<55:48>(v4685)
  t333 = extract<47:40>(v4685)
  t334 = extract<39:32>(v4685)
  t335 = extract<31:24>(v4685)
  t336 = extract<23:16>(v4685)
  t337 = extract<15:8>(v4685)
  t338 = extract<63:56>(v4725)
  t339 = extract<55:48>(v4725)
  t340 = extract<47:40>(v4725)
  t341 = extract<39:32>(v4725)
  t342 = extract<31:24>(v4725)
  t343 = extract<23:16>(v4725)
  t344 = extract<15:8>(v4725)
  t345 = extract<63:56>(v4803)
  t346 = extract<55:48>(v4803)
  t347 = extract<47:40>(v4803)
  t348 = extract<39:32>(v4803)
  t349 = extract<31:24>(v4803)
  t350 = extract<23:16>(v4803)
  t351 = extract<15:8>(v4803)
  t352 = extract<63:56>(v5417)
  t353 = extract<55:48>(v5417)
  t354 = extract<47:40>(v5417)
  t355 = extract<39:32>(v5417)
  t356 = extract<31:24>(v5417)
  t357 = extract<23:16>(v5417)
  t358 = extract<15:8>(v5417)
  t359 = extract<31:0>(v5580)
  t360 = (v5582 & 0x3fffffff)
  t361 = (v5593 & 0x1cc34fdd)
  t362 = (v5596 + v5596)
  t363 = extract<31:0>((0x3cc34fdd + v5580))
  t364 = (v5613 & 0x3fffffff)
  t365 = -(v5604)
  t366 = (v5624 + extract<31:0>(v5580))
  t367 = (v5633 + 0x3cc34fdd)
  t368 = (v5642 & 0x3fffffff)
  t369 = extract<31:0>(v5661)
  t370 = (v5668 & 0x3fffffff)
  t371 = (extract<31:0>(v5681) & 0x3bbfa569)
  t372 = (v5651 - v5616)
  t373 = (v5616 - v5585)
  t374 = ((extract<31:0>(v5661) + 0x1ddfd2b4) + zext<?>(v5715))
  t375 = (v5721 - v5688)
  t376 = (v5732 - extract<31:0>(v5711))
  t377 = (v5741 & 0x3fffffff)
  t378 = (v5721 & 0x3fffffff)
  t379 = (v5688 + extract<31:0>(v5711))
  t380 = -(v5807)
  t381 = (v5816 & 0x3fffffff)
  t382 = (v5766 - v5774)
  t383 = (v5774 - v5671)
  t384 = (~((((((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0) | ((((~(v5705) & ~(v5709)) == 1) ? 0x1 : 0x0) & ((v5830 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5793) & 0xe))) + (extract<7:0>(v5784) + zext<?>(v5867)))
  t385 = zext<?>(v5974)
  t386 = (v6137 - v6130)
  t387 = (extract<31:0>(v6146) + zext<?>(v6162))
  t388 = (v6168 >> 0x3)
  t389 = extract<63:56>(v6431)
  t390 = extract<55:48>(v6431)
  t391 = extract<47:40>(v6431)
  t392 = extract<39:32>(v6431)
  t393 = extract<31:24>(v6431)
  t394 = extract<23:16>(v6431)
  t395 = extract<15:8>(v6431)
  t396 = (v6519 - v6515)
  t397 = ((extract<31:0>(v6538) + 0x75a60c) + zext<?>(v6547))
  t398 = ((((v6684 == 0) ? 0x1 : 0x0) | 0x1) & 0x11)
  t399 = zext<?>(v6702)
  t400 = extract<63:56>(v6317)
  t401 = extract<55:48>(v6317)
  t402 = extract<47:40>(v6317)
  t403 = extract<39:32>(v6317)
  t404 = extract<31:24>(v6317)
  t405 = extract<23:16>(v6317)
  t406 = extract<15:8>(v6317)
  t407 = extract<63:56>(v6902)
  t408 = extract<55:48>(v6902)
  t409 = extract<47:40>(v6902)
  t410 = extract<39:32>(v6902)
  t411 = extract<31:24>(v6902)
  t412 = extract<23:16>(v6902)
  t413 = extract<15:8>(v6902)
  t414 = extract<63:56>(v6464)
  t415 = extract<55:48>(v6464)
  t416 = extract<47:40>(v6464)
  t417 = extract<39:32>(v6464)
  t418 = extract<31:24>(v6464)
  t419 = extract<23:16>(v6464)
  t420 = extract<15:8>(v6464)
  t421 = extract<63:56>(v6717)
  t422 = extract<55:48>(v6717)
  t423 = extract<47:40>(v6717)
  t424 = extract<39:32>(v6717)
  t425 = extract<31:24>(v6717)
  t426 = extract<23:16>(v6717)
  t427 = extract<15:8>(v6717)
  t428 = extract<63:56>(v6779)
  t429 = extract<55:48>(v6779)
  t430 = extract<47:40>(v6779)
  t431 = extract<39:32>(v6779)
  t432 = extract<31:24>(v6779)
  t433 = extract<23:16>(v6779)
  t434 = extract<15:8>(v6779)
  t435 = extract<63:56>(v6805)
  t436 = extract<55:48>(v6805)
  t437 = extract<47:40>(v6805)
  t438 = extract<39:32>(v6805)
  t439 = extract<31:24>(v6805)
  t440 = extract<23:16>(v6805)
  t441 = extract<15:8>(v6805)
  t442 = extract<63:56>(v7376)
  t443 = extract<55:48>(v7376)
  t444 = extract<47:40>(v7376)
  t445 = extract<39:32>(v7376)
  t446 = extract<31:24>(v7376)
  t447 = extract<23:16>(v7376)
  t448 = extract<15:8>(v7376)
  t449 = extract<63:56>(v7408)
  t450 = extract<55:48>(v7408)
  t451 = extract<47:40>(v7408)
  t452 = extract<39:32>(v7408)
  t453 = extract<31:24>(v7408)
  t454 = extract<23:16>(v7408)
  t455 = extract<15:8>(v7408)
  t456 = extract<63:56>(v7406)
  t457 = extract<55:48>(v7406)
  t458 = extract<47:40>(v7406)
  t459 = extract<39:32>(v7406)
  t460 = extract<31:24>(v7406)
  t461 = extract<23:16>(v7406)
  t462 = extract<15:8>(v7406)
  t463 = extract<7:0>(v7572)
  t464 = (0x2 * extract<7:0>(v7572))
  t465 = (0x3 * extract<7:0>(v7572))
  t466 = (0x4 * extract<7:0>(v7572))
  t467 = (0x5 * extract<7:0>(v7572))
  t468 = (0x6 * extract<7:0>(v7572))
  t469 = (0x7 * extract<7:0>(v7572))
  t470 = (0x8 * extract<7:0>(v7572))
  t471 = (0x9 * extract<7:0>(v7572))
  t472 = (0xa * extract<7:0>(v7572))
  t473 = (0xb * extract<7:0>(v7572))
  t474 = (0xc * extract<7:0>(v7572))
  t475 = (0xd * extract<7:0>(v7572))
  t476 = (0xe * extract<7:0>(v7572))
  t477 = (0xf * extract<7:0>(v7572))
  t478 = (0x10 * extract<7:0>(v7572))
  t479 = (0x11 * extract<7:0>(v7572))
  t480 = (0x12 * extract<7:0>(v7572))
  t481 = (0x13 * extract<7:0>(v7572))
  t482 = (0x14 * extract<7:0>(v7572))
  t483 = (0x15 * extract<7:0>(v7572))
  t484 = (0x16 * extract<7:0>(v7572))
  t485 = (0x17 * extract<7:0>(v7572))
  t486 = (0x18 * extract<7:0>(v7572))
  t487 = (0x19 * extract<7:0>(v7572))
  t488 = (0x1a * extract<7:0>(v7572))
  t489 = (0x1b * extract<7:0>(v7572))
  t490 = (0x1c * extract<7:0>(v7572))
  t491 = (0x1d * extract<7:0>(v7572))
  t492 = (0x1e * extract<7:0>(v7572))
  t493 = (0x1f * extract<7:0>(v7572))
  t494 = (0x20 * extract<7:0>(v7572))
  t495 = (0x21 * extract<7:0>(v7572))
  t496 = (0x22 * extract<7:0>(v7572))
  t497 = (0x23 * extract<7:0>(v7572))
  t498 = (0x24 * extract<7:0>(v7572))
  t499 = (0x25 * extract<7:0>(v7572))
  t500 = (0x26 * extract<7:0>(v7572))
  t501 = (0x27 * extract<7:0>(v7572))
  t502 = (0x28 * extract<7:0>(v7572))
  t503 = (0x29 * extract<7:0>(v7572))
  t504 = (0x2a * extract<7:0>(v7572))
  t505 = (0x2b * extract<7:0>(v7572))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142725be0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142849d14: mov rbp, rsp
    rbp = v2783;

    // 0x142849d1e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142849d29: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142849d31: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x142849d88: imul rsi, r14
    rsi = v2883;

    // 0x142849db3: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x142849dc5: mov r8, rcx
    r8 = v2943;

    // 0x142849de5: add rdi, r9
    rdi = v2991;

    // 0x142849e29: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142849e32: imul r9, r14
    r9 = v3054;

    // 0x142849e39: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142849e47: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142849e50: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142849e5f: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142849e67: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x142849e76: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142849e85: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x142849e94: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x142849ea3: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x142849ecd: mov r8, rcx
    r8 = v2943;

    // 0x142849ee0: imul r9, r14
    r9 = v3239;

    // 0x142849f05: mov rdi, rcx
    rdi = v2943;

    // 0x142849f18: imul r8, r14
    r8 = v3292;

    // 0x142849f33: mov rdi, rcx
    rdi = v2943;

    // 0x142849f46: imul r8, r14
    r8 = v3352;

    // 0x142849f61: mov rdi, rcx
    rdi = v2943;

    // 0x142849f74: imul r8, r14
    r8 = v3412;

    // 0x142849f8f: mov rdi, rcx
    rdi = v2943;

    // 0x142849fa2: imul r8, r14
    r8 = v3472;

    // 0x142849fcd: imul rdi, r14
    rdi = v3530;

    // 0x142849fe5: mov rbx, r8
    rbx = v3559;

    // 0x142849ff9: mov r8, r10
    r8 = v2939;

    // 0x14284a01f: add rdx, rcx
    rdx = v3635;

    // 0x14284a033: mov rbx, r9
    rbx = v3269;

    // 0x14284a036: xor r9, r8
    r9 = v3666;

    // 0x14284a03d: mov rcx, r9
    rcx = v3677;

    // 0x14284a044: mov rdi, r9
    rdi = v3677;

    // 0x14284a058: mov r11, rbx
    r11 = v3668;

    // 0x14284a05b: xor r11, r10
    r11 = v3706;

    // 0x14284a062: mov rcx, r11
    rcx = v3717;

    // 0x14284a069: mov rax, r11
    rax = v3717;

    // 0x14284a09b: mov r9, rbx
    r9 = v3668;

    // 0x14284a09e: xor r9, rdi
    r9 = v3785;

    // 0x14284a0a5: mov rcx, r9
    rcx = v3796;

    // 0x14284a0ac: mov r10, r9
    r10 = v3796;

    // 0x14284a0d7: mov r10, rbx
    r10 = v3668;

    // 0x14284a0e1: xor r10, r9
    r10 = v3852;

    // 0x14284a0e8: mov rcx, r10
    rcx = v3874;

    // 0x14284a0ef: mov r11, r10
    r11 = v3874;

    // 0x14284a122: xor rbx, rdi
    rbx = v3946;

    // 0x14284a129: mov rcx, rbx
    rcx = v3955;

    // 0x14284a130: mov r10, rbx
    r10 = v3955;

    // 0x14284a160: mov r10, r15
    r10 = v3138;

    // 0x14284a163: xor r10, r9
    r10 = v4021;

    // 0x14284a16a: mov rcx, r10
    rcx = v4032;

    // 0x14284a171: mov rdi, r10
    rdi = v4032;

    // 0x14284a192: mov r10, r15
    r10 = v3138;

    // 0x14284a195: xor r10, r9
    r10 = v4083;

    // 0x14284a19c: mov rcx, r10
    rcx = v4094;

    // 0x14284a1a3: mov r8, r10
    r8 = v4094;

    // 0x14284a1c1: mov r10, r15
    r10 = v3138;

    // 0x14284a1c4: xor r10, r9
    r10 = v4141;

    // 0x14284a1cb: mov rcx, r10
    rcx = v4152;

    // 0x14284a1d2: mov r11, r10
    r11 = v4152;

    // 0x14284a1e9: mov r8, rcx
    r8 = v4183;

    // 0x14284a22c: mov r12, rcx
    r12 = v4261;

    // 0x14284a22f: sub r12, rax
    r12 = v4274;

    // 0x14284a239: imul r12, rdx
    r12 = v4284;

    // 0x14284a23d: mov rcx, r8
    rcx = v4190;

    // 0x14284a257: mov r9, r15
    r9 = v3138;

    // 0x14284a25a: xor r9, r8
    r9 = v4307;

    // 0x14284a261: mov rcx, r9
    rcx = v4329;

    // 0x14284a268: mov r10, r9
    r10 = v4329;

    // 0x14284a2a1: mov r14, rdx
    r14 = v4409;

    // 0x14284a2b2: mov r8, r15
    r8 = v3138;

    // 0x14284a2b5: xor r8, rdx
    r8 = v4429;

    // 0x14284a2bc: mov rcx, r8
    rcx = v4440;

    // 0x14284a2c3: mov r9, r8
    r9 = v4440;

    // 0x14284a2d7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2805;

    // 0x14284a2de: add rcx, rax
    rcx = v4487;

    // 0x14284a2e5: add rax, r12
    rax = v4292;

    // 0x14284a302: mov r8, rsi
    r8 = v3097;

    // 0x14284a305: xor r8, rdx
    r8 = t1;

    // 0x14284a308: imul r8, rdx
    r8 = t2;

    // 0x14284a30c: mov rcx, r8
    rcx = v4545;

    // 0x14284a30f: shr rcx, 0x3c
    rcx = t3;

    // 0x14284a313: mov rdi, r8
    rdi = v4545;

    // 0x14284a316: shr rdi, 0x20
    rdi = t4;

    // 0x14284a31a: shr rdi, cl
    rdi = t5;

    // 0x14284a31d: xor rdi, r8
    rdi = t6;

    // 0x14284a32a: mov r10, rsi
    r10 = v3097;

    // 0x14284a32d: xor r10, r9
    r10 = t7;

    // 0x14284a330: imul r10, r9
    r10 = t8;

    // 0x14284a334: mov rcx, r10
    rcx = v4592;

    // 0x14284a337: shr rcx, 0x3c
    rcx = t9;

    // 0x14284a33b: mov r8, r10
    r8 = v4592;

    // 0x14284a33e: shr r8, 0x20
    r8 = t10;

    // 0x14284a342: shr r8, cl
    r8 = t11;

    // 0x14284a345: imul rdi, rdx
    rdi = t12;

    // 0x14284a349: xor r8, r10
    r8 = t13;

    // 0x14284a34c: imul r8, r9
    r8 = t14;

    // 0x14284a350: xor r8, rdi
    r8 = t15;

    // 0x14284a35d: mov r9, rsi
    r9 = v3097;

    // 0x14284a360: xor r9, rdx
    r9 = t16;

    // 0x14284a363: imul r9, rdx
    r9 = t17;

    // 0x14284a367: mov rcx, r9
    rcx = v4654;

    // 0x14284a36a: shr rcx, 0x3c
    rcx = t18;

    // 0x14284a36e: mov r10, r9
    r10 = v4654;

    // 0x14284a371: shr r10, 0x20
    r10 = t19;

    // 0x14284a375: shr r10, cl
    r10 = t20;

    // 0x14284a382: xor rcx, r8
    rcx = t21;

    // 0x14284a385: mov rbx, rcx
    rbx = v4685;

    // 0x14284a38f: xor r10, r9
    r10 = t22;

    // 0x14284a392: imul r10, rdx
    r10 = t23;

    // 0x14284a396: xor r10, rdi
    r10 = t24;

    // 0x14284a3a3: xor r11, r10
    r11 = t25;

    // 0x14284a3b7: mov r8, rsi
    r8 = v3097;

    // 0x14284a3ba: xor r8, rdx
    r8 = t26;

    // 0x14284a3bd: imul r8, rdx
    r8 = t27;

    // 0x14284a3c1: mov rcx, r8
    rcx = v4754;

    // 0x14284a3c4: shr rcx, 0x3c
    rcx = t28;

    // 0x14284a3c8: mov r9, r8
    r9 = v4754;

    // 0x14284a3cb: shr r9, 0x20
    r9 = t29;

    // 0x14284a3cf: shr r9, cl
    r9 = t30;

    // 0x14284a3d2: xor r9, r8
    r9 = t31;

    // 0x14284a3d5: imul r9, rdx
    r9 = t32;

    // 0x14284a3d9: xor r9, rdi
    r9 = t33;

    // 0x14284a3e6: xor rcx, r9
    rcx = t34;

    // 0x14284a3e9: mov r8, rcx
    r8 = v4803;

    // 0x14284a3f7: mov r10, qword ptr [rbp - 0x10]
    r10 = v2926;

    // 0x14284a3fe: mov r14, r13
    r14 = v2820;

    // 0x14284a40b: add rax, r15
    rax = v4508;

    // 0x14284a429: or r11, rbx
    r11 = t35;

    // 0x14284a42f: or r11, r8
    r11 = t36;

    // 0x14284a432: sete r9b
    r9 = t37;

    // 0x14284a436: mov r11, r9
    r11 = v4907;

    // 0x14284a443: xor rsi, r8
    rsi = t38;

    // 0x14284a446: imul rsi, r8
    rsi = t39;

    // 0x14284a44a: mov rcx, rsi
    rcx = v4920;

    // 0x14284a44d: shr rcx, 0x3c
    rcx = t40;

    // 0x14284a451: mov r9, rsi
    r9 = v4920;

    // 0x14284a454: shr r9, 0x20
    r9 = t41;

    // 0x14284a458: shr r9, cl
    r9 = t42;

    // 0x14284a462: xor r9, rsi
    r9 = t43;

    // 0x14284a465: imul r9, r8
    r9 = t44;

    // 0x14284a469: xor r9, rdi
    r9 = t45;

    // 0x14284a46c: sub r9, rax
    r9 = t46;

    // 0x14284a46f: sub r9, rdx
    r9 = v4985;

    // 0x14284a47c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3072;

    // 0x14284a480: mov r10, rsi
    r10 = v5003;

    // 0x14284a483: xor r10, rdi
    r10 = t47;

    // 0x14284a486: imul r10, rdi
    r10 = t48;

    // 0x14284a48a: mov rcx, r10
    rcx = v5014;

    // 0x14284a48d: shr rcx, 0x3c
    rcx = t49;

    // 0x14284a491: mov r8, r10
    r8 = v5014;

    // 0x14284a494: shr r8, 0x20
    r8 = t50;

    // 0x14284a498: shr r8, cl
    r8 = t51;

    // 0x14284a4a5: add r13, r9
    r13 = t52;

    // 0x14284a4b4: add rcx, rax
    rcx = v4851;

    // 0x14284a4c4: xor r8, r10
    r8 = t53;

    // 0x14284a4c7: imul r8, rdi
    r8 = t54;

    // 0x14284a4d5: mov r10, rsi
    r10 = v5003;

    // 0x14284a4d8: xor r10, r9
    r10 = t55;

    // 0x14284a4db: imul r10, r9
    r10 = t56;

    // 0x14284a4df: mov rcx, r10
    rcx = v5110;

    // 0x14284a4e2: shr rcx, 0x3c
    rcx = t57;

    // 0x14284a4e6: mov rdi, r10
    rdi = v5110;

    // 0x14284a4e9: shr rdi, 0x20
    rdi = t58;

    // 0x14284a4ed: shr rdi, cl
    rdi = t59;

    // 0x14284a4f0: xor rdi, r10
    rdi = t60;

    // 0x14284a4f3: imul rdi, r9
    rdi = t61;

    // 0x14284a4f7: xor r8, rdi
    r8 = t62;

    // 0x14284a504: mov r10, rsi
    r10 = v5003;

    // 0x14284a507: xor r10, r9
    r10 = t63;

    // 0x14284a50a: imul r10, r9
    r10 = t64;

    // 0x14284a50e: mov rcx, r10
    rcx = v5168;

    // 0x14284a511: shr rcx, 0x3c
    rcx = t65;

    // 0x14284a515: mov r11, r10
    r11 = v5168;

    // 0x14284a518: shr r11, 0x20
    r11 = t66;

    // 0x14284a51c: shr r11, cl
    r11 = t67;

    // 0x14284a529: xor rcx, r8
    rcx = t68;

    // 0x14284a52c: xor r11, r10
    r11 = t69;

    // 0x14284a52f: imul r11, r9
    r11 = t70;

    // 0x14284a533: xor r11, rdi
    r11 = t71;

    // 0x14284a540: xor r8, r11
    r8 = t72;

    // 0x14284a543: or r8, rcx
    r8 = t73;

    // 0x14284a550: mov r10, rsi
    r10 = v5003;

    // 0x14284a553: xor r10, r9
    r10 = t74;

    // 0x14284a556: imul r10, r9
    r10 = t75;

    // 0x14284a55a: mov rcx, r10
    rcx = v5251;

    // 0x14284a55d: shr rcx, 0x3c
    rcx = t76;

    // 0x14284a561: mov r11, r10
    r11 = v5251;

    // 0x14284a564: shr r11, 0x20
    r11 = t77;

    // 0x14284a568: shr r11, cl
    r11 = t78;

    // 0x14284a56b: xor r11, r10
    r11 = t79;

    // 0x14284a56e: imul r11, r9
    r11 = t80;

    // 0x14284a572: xor r11, rdi
    r11 = t81;

    // 0x14284a57f: xor rcx, r11
    rcx = t82;

    // 0x14284a582: mov r10, qword ptr [rbp - 0x28]
    r10 = v3559;

    // 0x14284a598: or rcx, r8
    rcx = t83;

    // 0x14284a5a0: sete cl
    rcx = t84;

    // 0x14284a5a6: mov r11, rcx
    r11 = v5346;

    // 0x14284a5b7: mov r9, rsi
    r9 = v5003;

    // 0x14284a5ba: xor r9, r8
    r9 = t85;

    // 0x14284a5bd: imul r9, r8
    r9 = t86;

    // 0x14284a5c1: mov rcx, r9
    rcx = v5377;

    // 0x14284a5c4: shr rcx, 0x3c
    rcx = t87;

    // 0x14284a5c8: mov r10, r9
    r10 = v5377;

    // 0x14284a5cb: shr r10, 0x20
    r10 = t88;

    // 0x14284a5cf: shr r10, cl
    r10 = t89;

    // 0x14284a5d2: xor r10, r9
    r10 = t90;

    // 0x14284a5d5: imul r10, r8
    r10 = t91;

    // 0x14284a5d9: xor r10, rdi
    r10 = t92;

    // 0x14284a5e3: mov rcx, r10
    rcx = v5417;

    // 0x14284a5e6: sub rcx, rax
    rcx = t93;

    // 0x14284a5e9: sub rcx, rdx
    rcx = v5437;

    // 0x14284a5ec: sub rcx, r13
    rcx = v5445;

    // 0x14284a5ef: sub rcx, rbx
    rcx = v5453;

    // 0x14284a5fc: add rax, rcx
    rax = t94;

    // 0x14284a603: add r12, r15
    r12 = v5479;

    // 0x14284a606: add r12, qword ptr [rbp - 0x20]
    r12 = v5487;

    // 0x14284a60a: add r12, rbx
    r12 = v5495;

    // 0x14284a61e: add r12, rax
    r12 = v5517;

    // 0x14284a62f: imul r13, rsi
    r13 = t95;

    // 0x14284a633: mov rax, qword ptr [rbp - 0x70]
    rax = v4409;

    // 0x14284a637: or rax, qword ptr [rbp - 0x80]
    rax = v4243;

    // 0x14284a649: mov r11, rsi
    r11 = v5003;

    // 0x14284a64c: imul r11, r10
    r11 = t96;

    // 0x14284a655: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3125;

    // 0x14284a65c: mov edi, r12d
    rdi = t97;

    // 0x14284a65f: and edi, esi
    rdi = t98;

    // 0x14284a661: mov ecx, r12d
    rcx = t99;

    // 0x14284a664: and ecx, 0x1cc34fdd
    rcx = t100;

    // 0x14284a66a: add ecx, ecx
    rcx = t101;

    // 0x14284a66c: lea r15d, [r12 + 0x3cc34fdd]
    r15 = t102;

    // 0x14284a674: and r15d, esi
    r15 = t103;

    // 0x14284a677: neg ecx
    rcx = t104;

    // 0x14284a679: add ecx, r12d
    rcx = t105;

    // 0x14284a67c: add ecx, 0x3cc34fdd
    rcx = t106;

    // 0x14284a682: and ecx, esi
    rcx = t107;

    // 0x14284a684: mov rdx, r12
    rdx = v5580;

    // 0x14284a687: shr rdx, 0x1e
    rdx = t108;

    // 0x14284a68b: mov ebx, edx
    rbx = t109;

    // 0x14284a68d: and ebx, esi
    rbx = t110;

    // 0x14284a68f: mov r9, r12
    r9 = v5580;

    // 0x14284a692: shr r9, 0x1d
    r9 = t111;

    // 0x14284a696: and r9d, 0x3bbfa569
    r9 = t112;

    // 0x14284a6a3: seta r8b
    r8 = t113;

    // 0x14284a6aa: adc edx, 0x1ddfd2b4
    rdx = t114;

    // 0x14284a6b0: mov r15d, edx
    r15 = t114;

    // 0x14284a6b3: sub r15d, r9d
    r15 = t115;

    // 0x14284a6b6: sub r15d, r8d
    r15 = t116;

    // 0x14284a6b9: mov edi, r15d
    rdi = t116;

    // 0x14284a6bc: shl r15, 0x1e
    r15 = t117;

    // 0x14284a6c0: or rcx, r15
    rcx = t118;

    // 0x14284a6c3: and edi, esi
    rdi = t119;

    // 0x14284a6c5: and edx, esi
    rdx = t120;

    // 0x14284a6c7: mov rsi, r12
    rsi = v5580;

    // 0x14284a6ca: shr rsi, 0x3c
    rsi = t121;

    // 0x14284a6ce: mov r15, r12
    r15 = v5580;

    // 0x14284a6d1: shr r15, 0x3b
    r15 = t122;

    // 0x14284a6d5: and r15b, 0xe
    r15 = t123;

    // 0x14284a6d9: add r9d, r8d
    r9 = t124;

    // 0x14284a6dc: neg r9d
    r9 = t125;

    // 0x14284a6e6: sete r9b
    r9 = t126;

    // 0x14284a6ea: and r8b, r9b
    r8 = t127;

    // 0x14284a6ef: seta dil
    rdi = t128;

    // 0x14284a6f3: or dil, r8b
    rdi = t129;

    // 0x14284a6f6: or dil, r15b
    rdi = t130;

    // 0x14284a705: mov r8, qword ptr [rbp - 0x48]
    r8 = v3312;

    // 0x14284a71b: mov r8, qword ptr [rbp - 0x40]
    r8 = v3372;

    // 0x14284a734: mov r8, qword ptr [rbp - 0x38]
    r8 = v3432;

    // 0x14284a74d: mov r8, qword ptr [rbp - 0x30]
    r8 = v3492;

    // 0x14284a763: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3647;

    // 0x14284a76e: adc sil, 0
    rsi = t131;

    // 0x14284a772: not dil
    rdi = t132;

    // 0x14284a775: add dil, sil
    rdi = t133;

    // 0x14284a782: and r14, rcx
    r14 = t134;

    // 0x14284a785: movzx ecx, dil
    rcx = t135;

    // 0x14284a789: shl rcx, 0x3c
    rcx = t136;

    // 0x14284a78d: or r14, rcx
    r14 = t137;

    // 0x14284a790: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4949;

    // 0x14284a794: or rdx, qword ptr [rbp - 0xa0]
    rdx = v4869;

    // 0x14284a79f: lea rcx, [r14 + r11]
    rcx = t138;

    // 0x14284a7a3: imul rcx, rax
    rcx = v6012;

    // 0x14284a7aa: mov rax, qword ptr [rbp - 0x18]
    rax = v3072;

    // 0x14284a7ae: imul r10, rax
    r10 = t139;

    // 0x14284a7b2: sub r10, rcx
    r10 = t140;

    // 0x14284a7b9: add r10, rcx
    r10 = v6014;

    // 0x14284a7bc: mov rsi, r15
    rsi = v5945;

    // 0x14284a7bf: mov r9, qword ptr [rbp - 0x50]
    r9 = v3112;

    // 0x14284a7c6: add rsi, rsi
    rsi = v6055;

    // 0x14284a7c9: lea rcx, [r15 + r9]
    rcx = v6053;

    // 0x14284a7cd: mov rdx, rcx
    rdx = v6070;

    // 0x14284a7d0: sub rcx, rsi
    rcx = v6070;

    // 0x14284a7d3: mov rsi, r15
    rsi = v5945;

    // 0x14284a7de: mov rdi, r9
    rdi = v6053;

    // 0x14284a7e1: shr rdi, 0x26
    rdi = t141;

    // 0x14284a7e7: add r13, r10
    r13 = t142;

    // 0x14284a7f4: mov rsi, r9
    rsi = v6053;

    // 0x14284a7f7: and rsi, rbx
    rsi = t143;

    // 0x14284a7fa: and rdx, rbx
    rdx = t144;

    // 0x14284a7fd: mov r8, r9
    r8 = v6053;

    // 0x14284a800: shr r8, 0x27
    r8 = t145;

    // 0x14284a80b: adc r15d, r8d
    r15 = t146;

    // 0x14284a80e: and rcx, rbx
    rcx = t147;

    // 0x14284a814: sbb r15d, edi
    r15 = t146;

    // 0x14284a817: mov edx, r15d
    rdx = t146;

    // 0x14284a81a: shl r15, 0x27
    r15 = t148;

    // 0x14284a81e: or r15, rcx
    r15 = t149;

    // 0x14284a82b: and rsi, r15
    rsi = t150;

    // 0x14284a82e: shr edx, 3
    rdx = t151;

    // 0x14284a83b: imul rdi, rdx
    rdi = t152;

    // 0x14284a849: imul rcx, rsi
    rcx = t153;

    // 0x14284a84d: add rcx, rdi
    rcx = t154;

    // 0x14284a85a: imul rdx, rcx
    rdx = t155;

    // 0x14284a85e: sub r11, r10
    r11 = t156;

    // 0x14284a861: add r11, rdx
    r11 = t157;

    // 0x14284a86e: imul r8, rax
    r8 = t158;

    // 0x14284a872: sub r8, r10
    r8 = t159;

    // 0x14284a875: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5318;

    // 0x14284a87d: add r13, r11
    r13 = v6118;

    // 0x14284a880: sub r8, r11
    r8 = v6281;

    // 0x14284a883: mov r11, qword ptr [rbp - 0x60]
    r11 = v5346;

    // 0x14284a88b: add r8, r13
    r8 = v6295;

    // 0x14284a88e: mov rax, qword ptr [rbp - 0x58]
    rax = v3099;

    // 0x14284a892: mov r15, qword ptr [rbp - 0x90]
    r15 = v5911;

    // 0x14284a899: sub rax, r15
    rax = v6325;

    // 0x14284a89c: mov r10, rsi
    r10 = v6289;

    // 0x14284a89f: mov r13, rsi
    r13 = v6289;

    // 0x14284a8a2: or r10, r11
    r10 = v6311;

    // 0x14284a8a9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5994;

    // 0x14284a8ad: mov rdx, rdi
    rdx = v6359;

    // 0x14284a8b0: or rdx, r10
    rdx = v6341;

    // 0x14284a8b7: mov r10, rdx
    r10 = v6363;

    // 0x14284a8ba: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5552;

    // 0x14284a8be: or r10, rdx
    r10 = v6383;

    // 0x14284a8c1: imul rax, r10
    rax = v6329;

    // 0x14284a8c5: add rax, r15
    rax = v6392;

    // 0x14284a8cc: mov rax, r9
    rax = v6053;

    // 0x14284a8cf: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5928;

    // 0x14284a8d3: sub rax, rsi
    rax = v6415;

    // 0x14284a8d6: imul rax, r10
    rax = v6419;

    // 0x14284a8da: add rax, rsi
    rax = v6427;

    // 0x14284a8e1: mov rax, qword ptr [rbp - 0x98]
    rax = v5894;

    // 0x14284a8e8: sub r12, rax
    r12 = v5580;

    // 0x14284a8eb: imul r12, r10
    r12 = v6452;

    // 0x14284a8ef: add r12, rax
    r12 = v6460;

    // 0x14284a900: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3138;

    // 0x14284a90b: mov rax, rdi
    rax = v6359;

    // 0x14284a90e: or rax, rdx
    rax = v6383;

    // 0x14284a927: add rdi, rsi
    rdi = v6478;

    // 0x14284a938: lea r15, [rcx + rsi]
    r15 = t160;

    // 0x14284a93c: and r15, rbx
    r15 = t161;

    // 0x14284a943: add rdx, rax
    rdx = v6511;

    // 0x14284a946: shr rcx, 0x27
    rcx = t162;

    // 0x14284a94d: adc ecx, 0x75a60c
    rcx = t163;

    // 0x14284a953: shl rcx, 0x27
    rcx = t164;

    // 0x14284a957: or rcx, r15
    rcx = t165;

    // 0x14284a964: imul rsi, rcx
    rsi = t166;

    // 0x14284a968: add rsi, rdx
    rsi = v6578;

    // 0x14284a979: add rbx, rax
    rbx = v6511;

    // 0x14284a980: add rdi, rsi
    rdi = v6604;

    // 0x14284a983: sub rbx, rsi
    rbx = v6596;

    // 0x14284a98a: add rbx, rdi
    rbx = v6608;

    // 0x14284a98d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4803;

    // 0x14284a994: or rdx, qword ptr [rbp - 0xc0]
    rdx = t167;

    // 0x14284a99b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3140;

    // 0x14284a9a2: mov r15, qword ptr [rbp - 0x110]
    r15 = v3192;

    // 0x14284a9a9: sub rdi, r15
    rdi = t168;

    // 0x14284a9ac: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2820;

    // 0x14284a9c0: or rdx, qword ptr [rbp - 0xc8]
    rdx = t169;

    // 0x14284a9c7: setne dl
    rdx = t170;

    // 0x14284a9ca: or dl, sil
    rdx = t171;

    // 0x14284a9cd: and dl, cl
    rdx = t172;

    // 0x14284a9cf: movzx ecx, dl
    rcx = t173;

    // 0x14284a9d2: or rcx, qword ptr [rbp - 0x18]
    rcx = v6704;

    // 0x14284a9d6: imul rcx, rdi
    rcx = t174;

    // 0x14284a9da: add rcx, r15
    rcx = t175;

    // 0x14284a9dd: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3668;

    // 0x14284a9e4: sub r14, rdx
    r14 = v5985;

    // 0x14284a9e7: imul r14, qword ptr [rbp - 0x20]
    r14 = v6727;

    // 0x14284a9ec: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3153;

    // 0x14284a9f3: sub rsi, rdx
    rsi = v6739;

    // 0x14284a9f6: add rdx, r14
    rdx = v6735;

    // 0x14284a9f9: sub rsi, r14
    rsi = t176;

    // 0x14284a9fc: mov r14, qword ptr [rbp - 0x30]
    r14 = v6363;

    // 0x14284aa04: add rsi, rdx
    rsi = v6749;

    // 0x14284aa07: mov r9, rsi
    r9 = v6771;

    // 0x14284aa0a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3166;

    // 0x14284aa11: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5877;

    // 0x14284aa15: sub rdx, rsi
    rdx = v6781;

    // 0x14284aa18: imul rdx, r10
    rdx = v6785;

    // 0x14284aa1c: add rdx, rsi
    rdx = v6793;

    // 0x14284aa1f: mov r10, rdx
    r10 = v6797;

    // 0x14284aa2c: mov r15, r13
    r15 = v6657;

    // 0x14284aa32: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3179;

    // 0x14284aa39: sub rdi, rdx
    rdi = t177;

    // 0x14284aa46: add rsi, rdi
    rsi = t178;

    // 0x14284aa49: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4385;

    // 0x14284aa57: mov dil, byte ptr [rbp - 2]
    rdi = t179;

    // 0x14284aa65: mov r11, qword ptr [rbp - 0x100]
    r11 = v2673;

    // 0x14284aa6c: mov r13, qword ptr [rbp - 0x28]
    r13 = v5525;

    // 0x14284aa77: mov r8, qword ptr [rbp - 0x58]
    r8 = v6396;

    // 0x14284aa7f: mov r8, qword ptr [rbp - 0x50]
    r8 = v6431;

    // 0x14284aaaa: mov r12, r11
    r12 = v6863;

    // 0x14284aaad: setne cl
    rcx = t180;

    // 0x14284aab0: or cl, dil
    rcx = t180;

    // 0x14284aab3: and cl, al
    rcx = t181;

    // 0x14284aab8: or rax, r14
    rax = v6765;

    // 0x14284aacc: add rcx, rax
    rcx = v7003;

    // 0x14284aae0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5945;

    // 0x14284aae4: sub rax, rcx
    rax = v7030;

    // 0x14284aae7: mov r9, qword ptr [rbp - 0x18]
    r9 = v6341;

    // 0x14284aaef: add rax, rcx
    rax = v7032;

    // 0x14284ab06: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x14284ab22: add rdx, qword ptr [rbp - 0xb0]
    rdx = t182;

    // 0x14284ab29: sub rdx, rcx
    rdx = v7100;

    // 0x14284ab2c: mov rsi, rdx
    rsi = v7108;

    // 0x14284ab39: add rdx, rsi
    rdx = t183;

    // 0x14284ab41: add rcx, rax
    rcx = v7069;

    // 0x14284ab51: add rax, rdx
    rax = v7142;

    // 0x14284ab65: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2939;

    // 0x14284ab84: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4243;

    // 0x14284ab88: imul rax, rsi
    rax = v7200;

    // 0x14284ab96: imul rsi, rcx
    rsi = v7208;

    // 0x14284abac: sub rsi, rcx
    rsi = v7210;

    // 0x14284abc1: sub rsi, rdx
    rsi = v7228;

    // 0x14284abdf: add rax, rcx
    rax = v7280;

    // 0x14284abe2: add rax, rdx
    rax = v7288;

    // 0x14284abe5: add rax, rsi
    rax = v7296;

    // 0x14284ac00: pop rbp
    rbp = v2057;

    // 0x1403c5727: mov rsp, r12
    rsp = v6970;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6317;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6889;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6902;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6464;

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
    rax = v6628;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6717;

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
    rbx = v6779;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6805;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7011;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7412;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7356;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7356;

    // 0x1401b0898: imul rdx, rax
    rdx = t184;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7486;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t185;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7486;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t186;

    // 0x1401b08aa: shr rbx, cl
    rbx = t187;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t188;

    // 0x1401b08b0: imul rbx, rax
    rbx = t189;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t190;

    // 0x1401b08c1: imul rax, rbx
    rax = t191;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t192;

    // 0x1401b08d2: xor rcx, rax
    rcx = t193;

    // 0x1401b08df: imul rax, rbx
    rax = t194;

    // 0x1401b08ed: xor r8, rax
    r8 = t195;

    // 0x1401b08fa: imul rax, rbx
    rax = t196;

    // 0x1401b0905: sub r9, rax
    r9 = t197;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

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

    // 0x140485ed4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142725bf1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142725bff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142725c14: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142849d13: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142849d22: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xfb;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0x42;
    *(uint8_t*)0x7fff001fedac = 0x14;
    *(uint8_t*)0x7fff001fedab = 0x4;
    *(uint8_t*)0x7fff001fedaa = 0x52;
    *(uint8_t*)0x7fff001feda9 = 0xc;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142849d50: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x260108281f74fbd;

    // 0x142849d53: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142849d64: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x260108281f74fbe;

    // 0x142849d96: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xec9aceabc8d3baab;

    // 0x142849d99: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142849da9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xec9aceabc8d3baac;

    // 0x142849daf: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x142849e05: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v2939;

    // 0x142849e2e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t282;
    *(uint8_t*)0x7fff001fee1e = t283;
    *(uint8_t*)0x7fff001fee1d = t284;
    *(uint8_t*)0x7fff001fee1c = t285;
    *(uint8_t*)0x7fff001fee1b = t286;
    *(uint8_t*)0x7fff001fee1a = t287;
    *(uint8_t*)0x7fff001fee19 = t288;
    *(uint64_t*)0x7fff001fee18 = v3072;

    // 0x142849e43: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3099;

    // 0x142849e4c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t289;
    *(uint8_t*)0x7fff001fede6 = t290;
    *(uint8_t*)0x7fff001fede5 = t291;
    *(uint8_t*)0x7fff001fede4 = t292;
    *(uint8_t*)0x7fff001fede3 = t293;
    *(uint8_t*)0x7fff001fede2 = t294;
    *(uint8_t*)0x7fff001fede1 = t295;
    *(uint64_t*)0x7fff001fede0 = v3112;

    // 0x142849e58: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t296;
    *(uint8_t*)0x7fff001fed4e = t297;
    *(uint8_t*)0x7fff001fed4d = t298;
    *(uint8_t*)0x7fff001fed4c = t299;
    *(uint8_t*)0x7fff001fed4b = t300;
    *(uint8_t*)0x7fff001fed4a = t301;
    *(uint8_t*)0x7fff001fed49 = t302;
    *(uint64_t*)0x7fff001fed48 = v3125;

    // 0x142849e6f: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t303;
    *(uint8_t*)0x7fff001fed1e = t304;
    *(uint8_t*)0x7fff001fed1d = t305;
    *(uint8_t*)0x7fff001fed1c = t306;
    *(uint8_t*)0x7fff001fed1b = t307;
    *(uint8_t*)0x7fff001fed1a = t308;
    *(uint8_t*)0x7fff001fed19 = t309;
    *(uint64_t*)0x7fff001fed18 = v3140;

    // 0x142849e7e: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t310;
    *(uint8_t*)0x7fff001fed0e = t311;
    *(uint8_t*)0x7fff001fed0d = t312;
    *(uint8_t*)0x7fff001fed0c = t313;
    *(uint8_t*)0x7fff001fed0b = t314;
    *(uint8_t*)0x7fff001fed0a = t315;
    *(uint8_t*)0x7fff001fed09 = t316;
    *(uint64_t*)0x7fff001fed08 = v3153;

    // 0x142849e8d: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t317;
    *(uint8_t*)0x7fff001fed06 = t318;
    *(uint8_t*)0x7fff001fed05 = t319;
    *(uint8_t*)0x7fff001fed04 = t320;
    *(uint8_t*)0x7fff001fed03 = t321;
    *(uint8_t*)0x7fff001fed02 = t322;
    *(uint8_t*)0x7fff001fed01 = t323;
    *(uint64_t*)0x7fff001fed00 = v3166;

    // 0x142849e9c: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t324;
    *(uint8_t*)0x7fff001fecfe = t325;
    *(uint8_t*)0x7fff001fecfd = t326;
    *(uint8_t*)0x7fff001fecfc = t327;
    *(uint8_t*)0x7fff001fecfb = t328;
    *(uint8_t*)0x7fff001fecfa = t329;
    *(uint8_t*)0x7fff001fecf9 = t330;
    *(uint64_t*)0x7fff001fecf8 = v3179;

    // 0x142849eab: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x83;
    *(uint8_t*)0x7fff001fed26 = 0x85;
    *(uint8_t*)0x7fff001fed25 = 0xf6;
    *(uint8_t*)0x7fff001fed24 = 0x8f;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xd8;
    *(uint64_t*)0x7fff001fed20 = v3192;

    // 0x142849ebc: mov qword ptr [r9 + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v3089;

    // 0x142849f22: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3312;

    // 0x142849f50: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3372;

    // 0x142849f7e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3432;

    // 0x142849fac: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3492;

    // 0x142849fde: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7f4f4989ff4230be;

    // 0x142849fe8: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3559;

    // 0x14284a022: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xc2;
    *(uint8_t*)0x7fff001fed5e = 0x5;
    *(uint8_t*)0x7fff001fed5d = 0x8c;
    *(uint8_t*)0x7fff001fed5c = 0x3a;
    *(uint8_t*)0x7fff001fed5b = 0x33;
    *(uint8_t*)0x7fff001fed5a = 0x71;
    *(uint8_t*)0x7fff001fed59 = 0x5a;
    *(uint64_t*)0x7fff001fed58 = v3647;

    // 0x14284a0da: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3668;

    // 0x14284a150: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb6944cf7497c76c;

    // 0x14284a1ec: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5a;
    *(uint8_t*)0x7fff001fed46 = 0xaa;
    *(uint8_t*)0x7fff001fed45 = 0x94;
    *(uint8_t*)0x7fff001fed44 = 0x33;
    *(uint8_t*)0x7fff001fed43 = 0x52;
    *(uint8_t*)0x7fff001fed42 = 0x39;
    *(uint8_t*)0x7fff001fed41 = 0xe8;
    *(uint64_t*)0x7fff001fed40 = v4183;

    // 0x14284a20a: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xae;
    *(uint8_t*)0x7fff001fed3e = 0x21;
    *(uint8_t*)0x7fff001fed3d = 0x74;
    *(uint8_t*)0x7fff001fed3c = 0xab;
    *(uint8_t*)0x7fff001fed3b = 0x84;
    *(uint8_t*)0x7fff001fed3a = 0xfd;
    *(uint8_t*)0x7fff001fed39 = 0x25;
    *(uint64_t*)0x7fff001fed38 = v4223;

    // 0x14284a217: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4243;

    // 0x14284a225: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x14284a250: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3138;

    // 0x14284a28c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x97;
    *(uint8_t*)0x7fff001fed56 = 0x8e;
    *(uint8_t*)0x7fff001fed55 = 0xf6;
    *(uint8_t*)0x7fff001fed54 = 0xeb;
    *(uint8_t*)0x7fff001fed53 = 0xfd;
    *(uint8_t*)0x7fff001fed52 = 0x93;
    *(uint8_t*)0x7fff001fed51 = 0x45;
    *(uint64_t*)0x7fff001fed50 = v4385;

    // 0x14284a2a4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4409;

    // 0x14284a2e1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xfb;
    *(uint8_t*)0x7fff001fedbe = 0x4b;
    *(uint8_t*)0x7fff001fedbd = 0x42;
    *(uint8_t*)0x7fff001fedbc = 0x14;
    *(uint8_t*)0x7fff001fedbb = 0x4;
    *(uint8_t*)0x7fff001fedba = 0x52;
    *(uint8_t*)0x7fff001fedb9 = 0xc;
    *(uint64_t*)0x7fff001fedb8 = v4489;

    // 0x14284a388: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t331;
    *(uint8_t*)0x7fff001fed6e = t332;
    *(uint8_t*)0x7fff001fed6d = t333;
    *(uint8_t*)0x7fff001fed6c = t334;
    *(uint8_t*)0x7fff001fed6b = t335;
    *(uint8_t*)0x7fff001fed6a = t336;
    *(uint8_t*)0x7fff001fed69 = t337;
    *(uint64_t*)0x7fff001fed68 = v4685;

    // 0x14284a3a6: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t338;
    *(uint8_t*)0x7fff001fed76 = t339;
    *(uint8_t*)0x7fff001fed75 = t340;
    *(uint8_t*)0x7fff001fed74 = t341;
    *(uint8_t*)0x7fff001fed73 = t342;
    *(uint8_t*)0x7fff001fed72 = t343;
    *(uint8_t*)0x7fff001fed71 = t344;
    *(uint64_t*)0x7fff001fed70 = v4725;

    // 0x14284a3ec: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t345;
    *(uint8_t*)0x7fff001fed7e = t346;
    *(uint8_t*)0x7fff001fed7d = t347;
    *(uint8_t*)0x7fff001fed7c = t348;
    *(uint8_t*)0x7fff001fed7b = t349;
    *(uint8_t*)0x7fff001fed7a = t350;
    *(uint8_t*)0x7fff001fed79 = t351;
    *(uint64_t*)0x7fff001fed78 = v4803;

    // 0x14284a401: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x66;
    *(uint8_t*)0x7fff001fed8e = 0x5f;
    *(uint8_t*)0x7fff001fed8d = 0xa4;
    *(uint8_t*)0x7fff001fed8c = 0x91;
    *(uint8_t*)0x7fff001fed8b = 0x46;
    *(uint8_t*)0x7fff001fed8a = 0xf8;
    *(uint8_t*)0x7fff001fed89 = 0xa3;
    *(uint64_t*)0x7fff001fed88 = v2820;

    // 0x14284a41e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4869;

    // 0x14284a45e: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4949;

    // 0x14284a4b0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5057;

    // 0x14284a590: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5318;

    // 0x14284a5a9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5346;

    // 0x14284a5dc: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t352;
    *(uint8_t*)0x7fff001fed86 = t353;
    *(uint8_t*)0x7fff001fed85 = t354;
    *(uint8_t*)0x7fff001fed84 = t355;
    *(uint8_t*)0x7fff001fed83 = t356;
    *(uint8_t*)0x7fff001fed82 = t357;
    *(uint8_t*)0x7fff001fed81 = t358;
    *(uint64_t*)0x7fff001fed80 = v5417;

    // 0x14284a621: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x3e;
    *(uint8_t*)0x7fff001fee0e = 0x2e;
    *(uint8_t*)0x7fff001fee0d = 0xf3;
    *(uint8_t*)0x7fff001fee0c = 0xc3;
    *(uint8_t*)0x7fff001fee0b = 0x26;
    *(uint8_t*)0x7fff001fee0a = 0xd7;
    *(uint8_t*)0x7fff001fee09 = 0x3a;
    *(uint64_t*)0x7fff001fee08 = v5525;

    // 0x14284a63b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5552;

    // 0x14284a65c: mov edi, r12d
    *(bytes<0>*)<sym> = t359;

    // 0x14284a65f: and edi, esi
    *(bytes<0>*)<sym> = t360;

    // 0x14284a661: mov ecx, r12d
    *(bytes<0>*)<sym> = t359;

    // 0x14284a664: and ecx, 0x1cc34fdd
    *(bytes<0>*)<sym> = t361;

    // 0x14284a66a: add ecx, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x14284a66c: lea r15d, [r12 + 0x3cc34fdd]
    *(bytes<0>*)<sym> = t363;

    // 0x14284a674: and r15d, esi
    *(bytes<0>*)<sym> = t364;

    // 0x14284a677: neg ecx
    *(bytes<0>*)<sym> = t365;

    // 0x14284a679: add ecx, r12d
    *(bytes<0>*)<sym> = t366;

    // 0x14284a67c: add ecx, 0x3cc34fdd
    *(bytes<0>*)<sym> = t367;

    // 0x14284a682: and ecx, esi
    *(bytes<0>*)<sym> = t368;

    // 0x14284a68b: mov ebx, edx
    *(bytes<0>*)<sym> = t369;

    // 0x14284a68d: and ebx, esi
    *(bytes<0>*)<sym> = t370;

    // 0x14284a696: and r9d, 0x3bbfa569
    *(bytes<0>*)<sym> = t371;

    // 0x14284a6a0: cmp ecx, r15d
    *(bytes<0>*)<sym> = t372;

    // 0x14284a6a7: cmp r15d, edi
    *(bytes<0>*)<sym> = t373;

    // 0x14284a6aa: adc edx, 0x1ddfd2b4
    *(bytes<0>*)<sym> = t374;

    // 0x14284a6b3: sub r15d, r9d
    *(bytes<0>*)<sym> = t375;

    // 0x14284a6b6: sub r15d, r8d
    *(bytes<0>*)<sym> = t376;

    // 0x14284a6c3: and edi, esi
    *(bytes<0>*)<sym> = t377;

    // 0x14284a6c5: and edx, esi
    *(bytes<0>*)<sym> = t378;

    // 0x14284a6d9: add r9d, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x14284a6dc: neg r9d
    *(bytes<0>*)<sym> = t380;

    // 0x14284a6df: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t381;

    // 0x14284a6ed: cmp edi, edx
    *(bytes<0>*)<sym> = t382;

    // 0x14284a6f9: cmp edx, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x14284a70d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5877;

    // 0x14284a723: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5894;

    // 0x14284a73c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5911;

    // 0x14284a755: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5928;

    // 0x14284a785: movzx ecx, dil
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x14284a79b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5994;

    // 0x14284a7d6: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5945;

    // 0x14284a808: cmp rdx, rsi
    *(bytes<0>*)<sym> = t386;

    // 0x14284a80b: adc r15d, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x14284a811: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14284a82e: shr edx, 3
    *(bytes<0>*)<sym> = t388;

    // 0x14284a8a5: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6341;

    // 0x14284a8b3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6363;

    // 0x14284a8c8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v6396;

    // 0x14284a8dd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t389;
    *(uint8_t*)0x7fff001fede6 = t390;
    *(uint8_t*)0x7fff001fede5 = t391;
    *(uint8_t*)0x7fff001fede4 = t392;
    *(uint8_t*)0x7fff001fede3 = t393;
    *(uint8_t*)0x7fff001fede2 = t394;
    *(uint8_t*)0x7fff001fede1 = t395;
    *(uint64_t*)0x7fff001fede0 = v6431;

    // 0x14284a94a: cmp r15, rsi
    *(bytes<0>*)<sym> = t396;

    // 0x14284a94d: adc ecx, 0x75a60c
    *(bytes<0>*)<sym> = t397;

    // 0x14284a9cf: movzx ecx, dl
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x14284aa70: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = 0x3e;
    *(uint8_t*)0x7fff001fee46 = 0x2e;
    *(uint8_t*)0x7fff001fee45 = 0xf3;
    *(uint8_t*)0x7fff001fee44 = 0xc3;
    *(uint8_t*)0x7fff001fee43 = 0x26;
    *(uint8_t*)0x7fff001fee42 = 0xd7;
    *(uint8_t*)0x7fff001fee41 = 0x3a;
    *(uint64_t*)0x7fff001fee40 = v6865;

    // 0x14284aa73: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t400;
    *(uint8_t*)0x7fff001fee4e = t401;
    *(uint8_t*)0x7fff001fee4d = t402;
    *(uint8_t*)0x7fff001fee4c = t403;
    *(uint8_t*)0x7fff001fee4b = t404;
    *(uint8_t*)0x7fff001fee4a = t405;
    *(uint8_t*)0x7fff001fee49 = t406;
    *(uint64_t*)0x7fff001fee48 = v6317;

    // 0x14284aa7b: mov qword ptr [r11 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6889;

    // 0x14284aa83: mov qword ptr [r11 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t407;
    *(uint8_t*)0x7fff001fee96 = t408;
    *(uint8_t*)0x7fff001fee95 = t409;
    *(uint8_t*)0x7fff001fee94 = t410;
    *(uint8_t*)0x7fff001fee93 = t411;
    *(uint8_t*)0x7fff001fee92 = t412;
    *(uint8_t*)0x7fff001fee91 = t413;
    *(uint64_t*)0x7fff001fee90 = v6902;

    // 0x14284aa87: mov qword ptr [r11 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
    *(uint64_t*)0x7fff001feec8 = v6464;

    // 0x14284aa8e: mov qword ptr [r11 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6628;

    // 0x14284aa95: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t421;
    *(uint8_t*)0x7fff001fef46 = t422;
    *(uint8_t*)0x7fff001fef45 = t423;
    *(uint8_t*)0x7fff001fef44 = t424;
    *(uint8_t*)0x7fff001fef43 = t425;
    *(uint8_t*)0x7fff001fef42 = t426;
    *(uint8_t*)0x7fff001fef41 = t427;
    *(uint64_t*)0x7fff001fef40 = v6717;

    // 0x14284aa9c: mov qword ptr [r11 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v6779;

    // 0x14284aaa3: mov qword ptr [r11 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
    *(uint64_t*)0x7fff001fef98 = v6805;

    // 0x14284aacf: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x4;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7011;

    // 0x14284aaf2: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7048;

    // 0x14284ab54: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7150;

    // 0x14284ab73: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7181;

    // 0x1403c572a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x57;
    *(uint64_t*)0x7fff001fee38 = 0x1403c572f;

    // 0x1403c5737: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x57;
    *(uint64_t*)0x7fff001feff8 = 0x1403c573b;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t442;
    *(uint8_t*)0x7fff001feff6 = t443;
    *(uint8_t*)0x7fff001feff5 = t444;
    *(uint8_t*)0x7fff001feff4 = t445;
    *(uint8_t*)0x7fff001feff3 = t446;
    *(uint8_t*)0x7fff001feff2 = t447;
    *(uint8_t*)0x7fff001feff1 = t448;
    *(uint64_t*)0x7fff001feff0 = v7376;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t449;
    *(uint8_t*)0x7fff001fefee = t450;
    *(uint8_t*)0x7fff001fefed = t451;
    *(uint8_t*)0x7fff001fefec = t452;
    *(uint8_t*)0x7fff001fefeb = t453;
    *(uint8_t*)0x7fff001fefea = t454;
    *(uint8_t*)0x7fff001fefe9 = t455;
    *(uint64_t*)0x7fff001fefe8 = v7408;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t456;
    *(uint8_t*)0x7fff001fefe6 = t457;
    *(uint8_t*)0x7fff001fefe5 = t458;
    *(uint8_t*)0x7fff001fefe4 = t459;
    *(uint8_t*)0x7fff001fefe3 = t460;
    *(uint8_t*)0x7fff001fefe2 = t461;
    *(uint8_t*)0x7fff001fefe1 = t462;
    *(uint64_t*)0x7fff001fefe0 = v7406;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x3b99d2b8102b056e: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t463;
    *(uint8_t*)0x53d671a095e1d5c4 = t463;

    // 0x3b99d2b8102b0570: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t464;
    *(uint8_t*)0x53d671a095e1d5c4 = t464;

    // 0x3b99d2b8102b0572: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t465;
    *(uint8_t*)0x53d671a095e1d5c4 = t465;

    // 0x3b99d2b8102b0574: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t466;
    *(uint8_t*)0x53d671a095e1d5c4 = t466;

    // 0x3b99d2b8102b0576: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t467;
    *(uint8_t*)0x53d671a095e1d5c4 = t467;

    // 0x3b99d2b8102b0578: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t468;
    *(uint8_t*)0x53d671a095e1d5c4 = t468;

    // 0x3b99d2b8102b057a: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t469;
    *(uint8_t*)0x53d671a095e1d5c4 = t469;

    // 0x3b99d2b8102b057c: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t470;
    *(uint8_t*)0x53d671a095e1d5c4 = t470;

    // 0x3b99d2b8102b057e: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t471;
    *(uint8_t*)0x53d671a095e1d5c4 = t471;

    // 0x3b99d2b8102b0580: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t472;
    *(uint8_t*)0x53d671a095e1d5c4 = t472;

    // 0x3b99d2b8102b0582: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t473;
    *(uint8_t*)0x53d671a095e1d5c4 = t473;

    // 0x3b99d2b8102b0584: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t474;
    *(uint8_t*)0x53d671a095e1d5c4 = t474;

    // 0x3b99d2b8102b0586: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t475;
    *(uint8_t*)0x53d671a095e1d5c4 = t475;

    // 0x3b99d2b8102b0588: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t476;
    *(uint8_t*)0x53d671a095e1d5c4 = t476;

    // 0x3b99d2b8102b058a: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t477;
    *(uint8_t*)0x53d671a095e1d5c4 = t477;

    // 0x3b99d2b8102b058c: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t478;
    *(uint8_t*)0x53d671a095e1d5c4 = t478;

    // 0x3b99d2b8102b058e: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t479;
    *(uint8_t*)0x53d671a095e1d5c4 = t479;

    // 0x3b99d2b8102b0590: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t480;
    *(uint8_t*)0x53d671a095e1d5c4 = t480;

    // 0x3b99d2b8102b0592: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t481;
    *(uint8_t*)0x53d671a095e1d5c4 = t481;

    // 0x3b99d2b8102b0594: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t482;
    *(uint8_t*)0x53d671a095e1d5c4 = t482;

    // 0x3b99d2b8102b0596: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t483;
    *(uint8_t*)0x53d671a095e1d5c4 = t483;

    // 0x3b99d2b8102b0598: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t484;
    *(uint8_t*)0x53d671a095e1d5c4 = t484;

    // 0x3b99d2b8102b059a: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t485;
    *(uint8_t*)0x53d671a095e1d5c4 = t485;

    // 0x3b99d2b8102b059c: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t486;
    *(uint8_t*)0x53d671a095e1d5c4 = t486;

    // 0x3b99d2b8102b059e: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t487;
    *(uint8_t*)0x53d671a095e1d5c4 = t487;

    // 0x3b99d2b8102b05a0: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t488;
    *(uint8_t*)0x53d671a095e1d5c4 = t488;

    // 0x3b99d2b8102b05a2: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t489;
    *(uint8_t*)0x53d671a095e1d5c4 = t489;

    // 0x3b99d2b8102b05a4: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t490;
    *(uint8_t*)0x53d671a095e1d5c4 = t490;

    // 0x3b99d2b8102b05a6: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t491;
    *(uint8_t*)0x53d671a095e1d5c4 = t491;

    // 0x3b99d2b8102b05a8: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t492;
    *(uint8_t*)0x53d671a095e1d5c4 = t492;

    // 0x3b99d2b8102b05aa: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t493;
    *(uint8_t*)0x53d671a095e1d5c4 = t493;

    // 0x3b99d2b8102b05ac: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t494;
    *(uint8_t*)0x53d671a095e1d5c4 = t494;

    // 0x3b99d2b8102b05ae: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t495;
    *(uint8_t*)0x53d671a095e1d5c4 = t495;

    // 0x3b99d2b8102b05b0: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t496;
    *(uint8_t*)0x53d671a095e1d5c4 = t496;

    // 0x3b99d2b8102b05b2: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t497;
    *(uint8_t*)0x53d671a095e1d5c4 = t497;

    // 0x3b99d2b8102b05b4: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t498;
    *(uint8_t*)0x53d671a095e1d5c4 = t498;

    // 0x3b99d2b8102b05b6: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t499;
    *(uint8_t*)0x53d671a095e1d5c4 = t499;

    // 0x3b99d2b8102b05b8: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t500;
    *(uint8_t*)0x53d671a095e1d5c4 = t500;

    // 0x3b99d2b8102b05ba: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t501;
    *(uint8_t*)0x53d671a095e1d5c4 = t501;

    // 0x3b99d2b8102b05bc: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t502;
    *(uint8_t*)0x53d671a095e1d5c4 = t502;

    // 0x3b99d2b8102b05be: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t503;
    *(uint8_t*)0x53d671a095e1d5c4 = t503;

    // 0x3b99d2b8102b05c0: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t504;
    *(uint8_t*)0x53d671a095e1d5c4 = t504;

    // 0x3b99d2b8102b05c2: add byte ptr [rax], al
    *(uint8_t*)0x53d671a095e1d5c4 = t505;
    *(uint8_t*)0x53d671a095e1d5c4 = t505;
```
