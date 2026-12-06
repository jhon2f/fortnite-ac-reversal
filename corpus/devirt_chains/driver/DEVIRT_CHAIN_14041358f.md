# Devirtualized pseudocode — chain driver_14041358f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041358f` |
| seed | `0xb371e697ae34494b` |
| insns_emulated | `3757` |
| expected_insns | `1096` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f327425` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1026 |
| raw mem_writes | 6448 |
| stmts after lifting | 2360 |
| constant-only writes before fold | 1289 |
| constant-only writes after fold  | 1289 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 637 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f327427
```

## CSE common sub-expressions

```
    t1 = (v4607 ^ v4605)
    t2 = (v4611 * v4605)
    t3 = (v4622 >> 0x3c)
    t4 = (v4631 >> 0x20)
    t5 = (v4633 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
    t6 = (v4640 ^ v4618)
    t7 = (v4656 ^ v4654)
    t8 = (v4660 * v4654)
    t9 = (v4671 >> 0x3c)
   t10 = (v4680 >> 0x20)
   t11 = (v4682 >> (zext<64>(extract<7:0>(v4673)) & 0x3f))
   t12 = (v4647 * v4605)
   t13 = (v4689 ^ v4667)
   t14 = (v4700 * v4654)
   t15 = (v4707 ^ v4696)
   t16 = (v4718 ^ v4711)
   t17 = concat(0x0, ((v4732 == 0) ? 0x1 : 0x0))
   t18 = (v4749 ^ v4747)
   t19 = (v4762 * v4747)
   t20 = (v4773 >> 0x3c)
   t21 = (v4782 >> 0x20)
   t22 = (v4784 >> (zext<64>(extract<7:0>(v4775)) & 0x3f))
   t23 = (v4791 ^ v4769)
   t24 = (v4798 * v4747)
   t25 = (v4805 ^ v4696)
   t26 = (v4816 ^ v4809)
   t27 = concat(0x0, ((v4830 == 0) ? 0x1 : 0x0))
   t28 = (v4858 ^ v4856)
   t29 = (v4860 * v4856)
   t30 = (v4871 >> 0x3c)
   t31 = (v4880 >> 0x20)
   t32 = (v4882 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
   t33 = (v4889 ^ v4867)
   t34 = (v4896 * v4856)
   t35 = (v4903 ^ v4696)
   t36 = concat(0x0, ((v4936 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v4936 == 0) ? 0x1 : 0x0))
   t38 = (v4968 ^ v4966)
   t39 = (v4972 * v4966)
   t40 = (v4983 >> 0x3c)
   t41 = (v4992 >> 0x20)
   t42 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
   t43 = (v5001 ^ v4979)
   t44 = (v5017 ^ v5015)
   t45 = (v5019 * v5015)
   t46 = (v5030 >> 0x3c)
   t47 = (v5039 >> 0x20)
   t48 = (v5041 >> (zext<64>(extract<7:0>(v5032)) & 0x3f))
   t49 = (v5008 * v4966)
   t50 = (v5048 ^ v5026)
   t51 = (v5059 * v5015)
   t52 = (v5055 ^ v5066)
   t53 = (v5079 ^ v5077)
   t54 = (v5092 * v5077)
   t55 = (v5103 >> 0x3c)
   t56 = (v5112 >> 0x20)
   t57 = (v5114 >> (zext<64>(extract<7:0>(v5105)) & 0x3f))
   t58 = (v5128 ^ v5070)
   t59 = (v5121 ^ v5099)
   t60 = (v5137 * v5077)
   t61 = (v5144 ^ v5066)
   t62 = (v5155 ^ v5148)
   t63 = (v5157 | v5130)
   t64 = concat(extract<63:8>(v5184), ((v5189 == 1) ? 0x1 : 0x0))
   t65 = (v5195 ^ v5193)
   t66 = (v5197 * v5193)
   t67 = (v5208 >> 0x3c)
   t68 = (v5217 >> 0x20)
   t69 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t70 = (v5226 ^ v5204)
   t71 = (v5233 * v5193)
   t72 = (v5240 ^ v5066)
   t73 = concat(0x0, ((v5273 == 1) ? 0x1 : 0x0))
   t74 = (v5285 ^ v5283)
   t75 = (v5289 * v5283)
   t76 = (v5300 >> 0x3c)
   t77 = (v5309 >> 0x20)
   t78 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
   t79 = (v5318 ^ v5296)
   t80 = (v5343 * v5283)
   t81 = (v5356 ^ v5354)
   t82 = (v5358 * v5354)
   t83 = (v5369 >> 0x3c)
   t84 = (v5378 >> 0x20)
   t85 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
   t86 = (v5387 ^ v5365)
   t87 = (v5394 * v5354)
   t88 = (v5350 ^ v5401)
   t89 = (v5412 ^ v5405)
   t90 = (v5423 ^ v5421)
   t91 = (v5436 * v5421)
   t92 = (v5447 >> 0x3c)
   t93 = (v5456 >> 0x20)
   t94 = (v5458 >> (zext<64>(extract<7:0>(v5449)) & 0x3f))
   t95 = (v5465 ^ v5443)
   t96 = (v5472 * v5421)
   t97 = (v5479 ^ v5401)
   t98 = (v5492 ^ v5490)
   t99 = (v5494 * v5490)
  t100 = (v5505 >> 0x3c)
  t101 = (v5514 >> 0x20)
  t102 = (v5516 >> (zext<64>(extract<7:0>(v5507)) & 0x3f))
  t103 = (v5530 ^ v5483)
  t104 = (v5532 | v5414)
  t105 = (v5523 ^ v5501)
  t106 = (v5546 * v5490)
  t107 = (v5553 ^ v5401)
  t108 = (v5564 ^ v5557)
  t109 = (v5566 | v5539)
  t110 = concat(0x0, ((v5609 == 1) ? 0x1 : 0x0))
  t111 = (v5677 | v4843)
  t112 = (v5684 | v4951)
  t113 = (v5741 * v5734)
  t114 = (v5749 ^ v5747)
  t115 = (v5751 * v5747)
  t116 = (v5762 >> 0x3c)
  t117 = (v5771 >> 0x20)
  t118 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
  t119 = (v5787 + v5743)
  t120 = (v5780 ^ v5758)
  t121 = (v5797 * v5747)
  t122 = (v5804 ^ v4696)
  t123 = (v5843 + v5808)
  t124 = (v5860 | v4727)
  t125 = concat(0x0, ((v5867 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5873)
  t127 = (v5845 * v5874)
  t128 = (v5967 - v5963)
  t129 = (v5950 - v5981)
  t130 = (v5997 + v5989)
  t131 = (v6009 ^ v6007)
  t132 = (v6011 * v6007)
  t133 = (v6022 >> 0x3c)
  t134 = (v6031 >> 0x20)
  t135 = (v6033 >> (zext<64>(extract<7:0>(v6024)) & 0x3f))
  t136 = (v6040 ^ v6018)
  t137 = (v6047 * v6007)
  t138 = (v6054 ^ v5066)
  t139 = (v6099 - v6091)
  t140 = (v6109 + v6101)
  t141 = (v6198 - v6196)
  t142 = (v6172 - v6091)
  t143 = (v6238 ^ v6236)
  t144 = (v6240 * v6236)
  t145 = (v6251 >> 0x3c)
  t146 = (v6260 >> 0x20)
  t147 = (v6262 >> (zext<64>(extract<7:0>(v6253)) & 0x3f))
  t148 = (v6276 + v6228)
  t149 = (v6269 ^ v6247)
  t150 = (v6286 * v6236)
  t151 = (v6293 ^ v5401)
  t152 = (v6315 - v6091)
  t153 = (v6353 + v6345)
  t154 = (v6196 + v6365)
  t155 = (v6402 + v6394)
  t156 = (v6462 * v5874)
  t157 = (v6476 - v6468)
  t158 = (v6454 - v6505)
  t159 = (v6712 - v6549)
  t160 = zext<?>(v6739)
  t161 = zext<?>(v6742)
  t162 = zext<?>(v6750)
  t163 = zext<?>(v6759)
  t164 = zext<?>(v6764)
  t165 = (v6773 >> 0x1d)
  t166 = (v6782 >> 0x1d)
  t167 = zext<?>(v6791)
  t168 = zext<?>(v6846)
  t169 = zext<?>(v6849)
  t170 = zext<?>(v6857)
  t171 = zext<?>(v6865)
  t172 = (v6873 >> 0x1e)
  t173 = (v6882 >> 0x1e)
  t174 = zext<?>(v6891)
  t175 = zext<?>(v6894)
  t176 = concat(0x0, (((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, (((~(v6928) & ~(v6932)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6979)
  t179 = zext<?>(v6990)
  t180 = zext<?>(v6998)
  t181 = zext<?>(v7007)
  t182 = zext<?>(v7016)
  t183 = (v7008 << 0x1e)
  t184 = (v6866 | v7024)
  t185 = (v6735 >> 0x3b)
  t186 = (v7049 >> 0x3b)
  t187 = zext<?>(v7058)
  t188 = (v7038 >> 0x3c)
  t189 = (v7073 >> 0x3c)
  t190 = concat(extract<63:8>(v6895), (((~(v7084) & ~(v7088)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7092)
  t192 = concat(extract<63:8>(v7093), ((v7106 == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, ((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7106 == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, (((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7106 == 1) ? 0x1 : 0x0)) | (((~(v7084) & ~(v7088)) == 1) ? 0x1 : 0x0)))
  t195 = concat(extract<63:8>(v6991), (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7134)
  t197 = zext<?>(v7143)
  t198 = concat(extract<63:8>(v7144), ((v7157 == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, ((((~(v6928) & ~(v6932)) == 1) ? 0x1 : 0x0) & ((v7157 == 1) ? 0x1 : 0x0)))
  t200 = concat(0x0, (((((~(v6928) & ~(v6932)) == 1) ? 0x1 : 0x0) & ((v7157 == 1) ? 0x1 : 0x0)) | (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0)))
  t201 = concat(0x0, ((((((~(v6928) & ~(v6932)) == 1) ? 0x1 : 0x0) & ((v7157 == 1) ? 0x1 : 0x0)) | (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7058)))
  t202 = concat(extract<63:8>(v7075), (extract<7:0>(v7075) + extract<7:0>(v7066)))
  t203 = concat(extract<63:8>(v7075), ((extract<7:0>(v7075) + extract<7:0>(v7066)) + (((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7106 == 1) ? 0x1 : 0x0)) | (((~(v7084) & ~(v7088)) == 1) ? 0x1 : 0x0))))
  t204 = concat(extract<63:8>(v7075), (((extract<7:0>(v7075) + extract<7:0>(v7066)) + (((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7106 == 1) ? 0x1 : 0x0)) | (((~(v7084) & ~(v7088)) == 1) ? 0x1 : 0x0))) - ((((((~(v6928) & ~(v6932)) == 1) ? 0x1 : 0x0) & ((v7157 == 1) ? 0x1 : 0x0)) | (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7058))))
  t205 = (v7031 & v7207)
  t206 = zext<?>(v7217)
  t207 = (v7218 << 0x3c)
  t208 = (v7209 | v7220)
  t209 = (v7234 * v7227)
  t210 = (v7236 - v6486)
  t211 = (v7343 - v7345)
  t212 = (v7347 + v7336)
  t213 = (v7363 + v7355)
  t214 = concat(extract<63:8>(v7384), 0x0)
  t215 = concat(extract<63:8>(v7384), 0x1)
  t216 = (v7441 - v7345)
  t217 = (v7464 + v7456)
  t218 = (v7558 * v7227)
  t219 = (v7564 * v7227)
  t220 = (v7566 + v7047)
  t221 = (v7585 + v7560)
  t222 = (v7693 * v7716)
  t223 = (v7714 + v7724)
  t224 = (v7728 - v7724)
  t225 = (v7716 - v7724)
  t226 = (v7829 - v7831)
  t227 = (v7833 + v7612)
  t228 = (v7849 + v7841)
  t229 = (v7621 - v7863)
  t230 = (v7879 + v7871)
  t231 = (v7893 - v7863)
  t232 = (v7982 + v7980)
  t233 = (v7986 - v7984)
  t234 = (v8010 - v8002)
  t235 = (v8022 + v8012)
  t236 = (v8040 - v8020)
  t237 = (v8070 - v8054)
  t238 = (v8094 + v8086)
  t239 = (v8112 + v8104)
  t240 = (v8264 * v7671)
  t241 = (v8270 * v7671)
  t242 = (v8276 + v8272)
  t243 = (v8290 + v8298)
  t244 = (v8314 + v8306)
  t245 = (v8336 + v8328)
  t246 = (v8298 + v8350)
  t247 = (v8378 + v8370)
  t248 = (v8266 + v4489)
  t249 = (v8448 + v8440)
  t250 = (v8450 + v6416)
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
  t335 = extract<63:56>(v4727)
  t336 = extract<55:48>(v4727)
  t337 = extract<47:40>(v4727)
  t338 = extract<39:32>(v4727)
  t339 = extract<31:24>(v4727)
  t340 = extract<23:16>(v4727)
  t341 = extract<15:8>(v4727)
  t342 = extract<63:56>(v4658)
  t343 = extract<55:48>(v4658)
  t344 = extract<47:40>(v4658)
  t345 = extract<39:32>(v4658)
  t346 = extract<31:24>(v4658)
  t347 = extract<23:16>(v4658)
  t348 = extract<15:8>(v4658)
  t349 = extract<63:56>(v4825)
  t350 = extract<55:48>(v4825)
  t351 = extract<47:40>(v4825)
  t352 = extract<39:32>(v4825)
  t353 = extract<31:24>(v4825)
  t354 = extract<23:16>(v4825)
  t355 = extract<15:8>(v4825)
  t356 = (v4907 - v4914)
  t357 = extract<63:56>(v4970)
  t358 = extract<55:48>(v4970)
  t359 = extract<47:40>(v4970)
  t360 = extract<39:32>(v4970)
  t361 = extract<31:24>(v4970)
  t362 = extract<23:16>(v4970)
  t363 = extract<15:8>(v4970)
  t364 = (v5251 - v5258)
  t365 = extract<63:56>(v5287)
  t366 = extract<55:48>(v5287)
  t367 = extract<47:40>(v5287)
  t368 = extract<39:32>(v5287)
  t369 = extract<31:24>(v5287)
  t370 = extract<23:16>(v5287)
  t371 = extract<15:8>(v5287)
  t372 = extract<63:56>(v5808)
  t373 = extract<55:48>(v5808)
  t374 = extract<47:40>(v5808)
  t375 = extract<39:32>(v5808)
  t376 = extract<31:24>(v5808)
  t377 = extract<23:16>(v5808)
  t378 = extract<15:8>(v5808)
  t379 = (extract<31:0>(v5871) & extract<31:0>(v5869))
  t380 = extract<63:56>(v5874)
  t381 = extract<55:48>(v5874)
  t382 = extract<47:40>(v5874)
  t383 = extract<39:32>(v5874)
  t384 = extract<31:24>(v5873)
  t385 = extract<23:16>(v5873)
  t386 = extract<15:8>(v5873)
  t387 = extract<63:56>(v6058)
  t388 = extract<55:48>(v6058)
  t389 = extract<47:40>(v6058)
  t390 = extract<39:32>(v6058)
  t391 = extract<31:24>(v6058)
  t392 = extract<23:16>(v6058)
  t393 = extract<15:8>(v6058)
  t394 = extract<63:56>(v6297)
  t395 = extract<55:48>(v6297)
  t396 = extract<47:40>(v6297)
  t397 = extract<39:32>(v6297)
  t398 = extract<31:24>(v6297)
  t399 = extract<23:16>(v6297)
  t400 = extract<15:8>(v6297)
  t401 = extract<63:56>(v6416)
  t402 = extract<55:48>(v6416)
  t403 = extract<47:40>(v6416)
  t404 = extract<39:32>(v6416)
  t405 = extract<31:24>(v6416)
  t406 = extract<23:16>(v6416)
  t407 = extract<15:8>(v6416)
  t408 = extract<63:56>(v6486)
  t409 = extract<55:48>(v6486)
  t410 = extract<47:40>(v6486)
  t411 = extract<39:32>(v6486)
  t412 = extract<31:24>(v6486)
  t413 = extract<23:16>(v6486)
  t414 = extract<15:8>(v6486)
  t415 = extract<31:0>(v6737)
  t416 = (v6739 & extract<31:0>(v6735))
  t417 = (v6742 + v6742)
  t418 = extract<31:0>((v6735 + v6737))
  t419 = (v6759 - v6750)
  t420 = (extract<31:0>(v6784) & extract<31:0>(v6775))
  t421 = extract<63:56>(v6827)
  t422 = extract<55:48>(v6827)
  t423 = extract<47:40>(v6827)
  t424 = extract<39:32>(v6827)
  t425 = extract<31:24>(v6827)
  t426 = extract<23:16>(v6827)
  t427 = extract<15:8>(v6827)
  t428 = extract<31:0>(v6735)
  t429 = (v6846 & 0x3fffffff)
  t430 = (v6759 & 0x3fffffff)
  t431 = (v6764 & 0x3fffffff)
  t432 = extract<31:0>((v6875 + v6884))
  t433 = (extract<31:0>(v6884) & 0x3fffffff)
  t434 = (v6849 - v6857)
  t435 = (v6865 - v6857)
  t436 = extract<63:56>(v6936)
  t437 = extract<55:48>(v6936)
  t438 = extract<47:40>(v6936)
  t439 = extract<39:32>(v6936)
  t440 = extract<31:24>(v6936)
  t441 = extract<23:16>(v6936)
  t442 = extract<15:8>(v6936)
  t443 = extract<63:56>(v6949)
  t444 = extract<55:48>(v6949)
  t445 = extract<47:40>(v6949)
  t446 = extract<39:32>(v6949)
  t447 = extract<31:24>(v6949)
  t448 = extract<23:16>(v6949)
  t449 = extract<15:8>(v6949)
  t450 = (v6891 + extract<31:0>(v6917))
  t451 = (v6979 & 0x3fffffff)
  t452 = (v6979 - v6791)
  t453 = (v6998 - extract<31:0>(v6934))
  t454 = (0x3fffffff & v7007)
  t455 = (extract<31:0>(v7051) & extract<31:0>(v7040))
  t456 = (v6894 - v6990)
  t457 = (extract<31:0>(v6875) + extract<31:0>(v6917))
  t458 = (v7092 & 0x3fffffff)
  t459 = (v7016 - v6990)
  t460 = (v6791 + extract<31:0>(v6934))
  t461 = -(v7134)
  t462 = (v7143 & 0x3fffffff)
  t463 = (((extract<7:0>(v7075) + extract<7:0>(v7066)) + (((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7106 == 1) ? 0x1 : 0x0)) | (((~(v7084) & ~(v7088)) == 1) ? 0x1 : 0x0))) - ((((((~(v6928) & ~(v6932)) == 1) ? 0x1 : 0x0) & ((v7157 == 1) ? 0x1 : 0x0)) | (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7058)))
  t464 = zext<?>(v7216)
  t465 = extract<63:56>(v7384)
  t466 = extract<55:48>(v7384)
  t467 = extract<47:40>(v7384)
  t468 = extract<39:32>(v7384)
  t469 = extract<31:24>(v7384)
  t470 = extract<23:16>(v7384)
  t471 = extract<15:8>(v7384)
  t472 = extract<63:56>(v7324)
  t473 = extract<55:48>(v7324)
  t474 = extract<47:40>(v7324)
  t475 = extract<39:32>(v7324)
  t476 = extract<31:24>(v7324)
  t477 = extract<23:16>(v7324)
  t478 = extract<15:8>(v7324)
  t479 = extract<63:56>(v7512)
  t480 = extract<55:48>(v7512)
  t481 = extract<47:40>(v7512)
  t482 = extract<39:32>(v7512)
  t483 = extract<31:24>(v7512)
  t484 = extract<23:16>(v7512)
  t485 = extract<15:8>(v7512)
  t486 = extract<63:56>(v7589)
  t487 = extract<55:48>(v7589)
  t488 = extract<47:40>(v7589)
  t489 = extract<39:32>(v7589)
  t490 = extract<31:24>(v7589)
  t491 = extract<23:16>(v7589)
  t492 = extract<15:8>(v7589)
  t493 = extract<63:56>(v7786)
  t494 = extract<55:48>(v7786)
  t495 = extract<47:40>(v7786)
  t496 = extract<39:32>(v7786)
  t497 = extract<31:24>(v7786)
  t498 = extract<23:16>(v7786)
  t499 = extract<15:8>(v7786)
  t500 = extract<63:56>(v7706)
  t501 = extract<55:48>(v7706)
  t502 = extract<47:40>(v7706)
  t503 = extract<39:32>(v7706)
  t504 = extract<31:24>(v7706)
  t505 = extract<23:16>(v7706)
  t506 = extract<15:8>(v7706)
  t507 = extract<63:56>(v7961)
  t508 = extract<55:48>(v7961)
  t509 = extract<47:40>(v7961)
  t510 = extract<39:32>(v7961)
  t511 = extract<31:24>(v7961)
  t512 = extract<23:16>(v7961)
  t513 = extract<15:8>(v7961)
  t514 = extract<63:56>(v8126)
  t515 = extract<55:48>(v8126)
  t516 = extract<47:40>(v8126)
  t517 = extract<39:32>(v8126)
  t518 = extract<31:24>(v8126)
  t519 = extract<23:16>(v8126)
  t520 = extract<15:8>(v8126)
  t521 = extract<7:0>(v8524)
  t522 = (0x2 * extract<7:0>(v8524))
  t523 = (0x3 * extract<7:0>(v8524))
  t524 = (0x4 * extract<7:0>(v8524))
  t525 = (0x5 * extract<7:0>(v8524))
  t526 = (0x6 * extract<7:0>(v8524))
  t527 = (0x7 * extract<7:0>(v8524))
  t528 = (0x8 * extract<7:0>(v8524))
  t529 = (0x9 * extract<7:0>(v8524))
  t530 = (0xa * extract<7:0>(v8524))
  t531 = (0xb * extract<7:0>(v8524))
  t532 = (0xc * extract<7:0>(v8524))
  t533 = (0xd * extract<7:0>(v8524))
  t534 = (0xe * extract<7:0>(v8524))
  t535 = (0xf * extract<7:0>(v8524))
  t536 = (0x10 * extract<7:0>(v8524))
  t537 = (0x11 * extract<7:0>(v8524))
  t538 = (0x12 * extract<7:0>(v8524))
  t539 = (0x13 * extract<7:0>(v8524))
  t540 = (0x14 * extract<7:0>(v8524))
  t541 = (0x15 * extract<7:0>(v8524))
  t542 = (0x16 * extract<7:0>(v8524))
  t543 = (0x17 * extract<7:0>(v8524))
  t544 = (0x18 * extract<7:0>(v8524))
  t545 = (0x19 * extract<7:0>(v8524))
  t546 = (0x1a * extract<7:0>(v8524))
  t547 = (0x1b * extract<7:0>(v8524))
  t548 = (0x1c * extract<7:0>(v8524))
  t549 = (0x1d * extract<7:0>(v8524))
  t550 = (0x1e * extract<7:0>(v8524))
  t551 = (0x1f * extract<7:0>(v8524))
  t552 = (0x20 * extract<7:0>(v8524))
  t553 = (0x21 * extract<7:0>(v8524))
  t554 = (0x22 * extract<7:0>(v8524))
  t555 = (0x23 * extract<7:0>(v8524))
  t556 = (0x24 * extract<7:0>(v8524))
  t557 = (0x25 * extract<7:0>(v8524))
  t558 = (0x26 * extract<7:0>(v8524))
  t559 = (0x27 * extract<7:0>(v8524))
  t560 = (0x28 * extract<7:0>(v8524))
  t561 = (0x29 * extract<7:0>(v8524))
  t562 = (0x2a * extract<7:0>(v8524))
  t563 = (0x2b * extract<7:0>(v8524))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141322c16: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d941f4: mov rbp, rsp
    rbp = v2770;

    // 0x140d94202: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140d94211: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140d94219: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140d94259: mov r12, rsi
    r12 = v2871;

    // 0x140d94277: mov rax, r14
    rax = v2897;

    // 0x140d94298: mov rdx, rsi
    rdx = v2925;

    // 0x140d9429b: xor rdx, rbx
    rdx = v2927;

    // 0x140d942a2: mov rcx, rdx
    rcx = v2938;

    // 0x140d942a9: mov rax, rdx
    rax = v2938;

    // 0x140d942bd: mov r10, rsi
    r10 = v2925;

    // 0x140d942c0: xor r10, r9
    r10 = v2967;

    // 0x140d942c7: mov rcx, r10
    rcx = v2978;

    // 0x140d942ce: mov r11, r10
    r11 = v2978;

    // 0x140d942e9: mov rbx, rax
    rbx = v3014;

    // 0x140d94307: mov r9, rsi
    r9 = v2925;

    // 0x140d9430a: xor r9, rax
    r9 = v3047;

    // 0x140d94311: mov rcx, r9
    rcx = v3069;

    // 0x140d94318: mov r10, r9
    r10 = v3069;

    // 0x140d9433f: or rcx, rdx
    rcx = v3040;

    // 0x140d94356: xor rsi, rdx
    rsi = v3163;

    // 0x140d9435d: mov rcx, rsi
    rcx = v3172;

    // 0x140d94364: mov r10, rsi
    r10 = v3172;

    // 0x140d943ad: imul r8, rcx
    r8 = v2917;

    // 0x140d943c4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2818;

    // 0x140d94417: mov rsi, r13
    rsi = v2816;

    // 0x140d9441a: xor rsi, rax
    rsi = v3384;

    // 0x140d94421: mov rcx, rsi
    rcx = v3395;

    // 0x140d94428: mov r9, rsi
    r9 = v3395;

    // 0x140d94435: mov r11, r9
    r11 = v3424;

    // 0x140d94442: mov r9, r13
    r9 = v2816;

    // 0x140d94445: xor r9, rsi
    r9 = v3433;

    // 0x140d9444c: mov rcx, r9
    rcx = v3444;

    // 0x140d94453: mov r10, r9
    r10 = v3444;

    // 0x140d9448e: mov r9, r13
    r9 = v2816;

    // 0x140d94491: xor r9, rax
    r9 = v3524;

    // 0x140d94498: mov rcx, r9
    rcx = v3535;

    // 0x140d9449f: mov r10, r9
    r10 = v3535;

    // 0x140d944d2: or rcx, rsi
    rcx = v3504;

    // 0x140d944e2: mov r9, r13
    r9 = v2816;

    // 0x140d944e5: xor r9, rsi
    r9 = v3638;

    // 0x140d944ec: mov rcx, r9
    rcx = v3649;

    // 0x140d944f3: mov r10, r9
    r10 = v3649;

    // 0x140d9452f: imul r8, rcx
    r8 = v3376;

    // 0x140d94539: sub rdi, rdx
    rdi = v3760;

    // 0x140d94550: add r15, rdx
    r15 = v3786;

    // 0x140d94557: add r15, rax
    r15 = v3794;

    // 0x140d9456e: mov rbx, r13
    rbx = v2816;

    // 0x140d9457b: mov r11, r9
    r11 = v3847;

    // 0x140d9458d: add r11, rax
    r11 = v3860;

    // 0x140d94590: mov rax, r13
    rax = v2816;

    // 0x140d945a5: mov rcx, r8
    rcx = v3910;

    // 0x140d945ac: add rcx, r11
    rcx = v3875;

    // 0x140d945bc: mov r15, rcx
    r15 = v3923;

    // 0x140d945ec: mov r13, rcx
    r13 = v3923;

    // 0x140d9464e: sub rbx, rax
    rbx = v4162;

    // 0x140d94658: add rax, rbx
    rax = v4169;

    // 0x140d9465f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2816;

    // 0x140d94675: add rdx, r9
    rdx = v4189;

    // 0x140d94678: add rdx, rax
    rdx = v4181;

    // 0x140d9467f: add r8, rdx
    r8 = v4228;

    // 0x140d94686: mov r9, r15
    r9 = v3942;

    // 0x140d94703: mov r13, qword ptr [rbp - 0x90]
    r13 = v2818;

    // 0x140d9471a: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x140d9471e: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x140d9472f: mov rdi, rdx
    rdi = v4459;

    // 0x140d9474c: mov r14, qword ptr [rbp - 0x20]
    r14 = v2871;

    // 0x140d94754: sub rdx, rcx
    rdx = v4540;

    // 0x140d94769: add rsi, rdi
    rsi = v4510;

    // 0x140d9476c: add rsi, rcx
    rsi = v4576;

    // 0x140d94776: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x140d94787: mov rdx, rcx
    rdx = v4603;

    // 0x140d9478a: mov rdi, rcx
    rdi = v4603;

    // 0x140d9478d: xor rdx, rax
    rdx = t1;

    // 0x140d94790: imul rdx, rax
    rdx = t2;

    // 0x140d94794: mov rcx, rdx
    rcx = v4618;

    // 0x140d94797: shr rcx, 0x3c
    rcx = t3;

    // 0x140d9479b: mov r9, rdx
    r9 = v4618;

    // 0x140d9479e: shr r9, 0x20
    r9 = t4;

    // 0x140d947a2: shr r9, cl
    r9 = t5;

    // 0x140d947a5: xor r9, rdx
    r9 = t6;

    // 0x140d947b2: mov rsi, rdi
    rsi = v4609;

    // 0x140d947b5: mov r8, rdi
    r8 = v4609;

    // 0x140d947b8: xor rsi, rdx
    rsi = t7;

    // 0x140d947bb: imul rsi, rdx
    rsi = t8;

    // 0x140d947bf: mov rcx, rsi
    rcx = v4667;

    // 0x140d947c2: shr rcx, 0x3c
    rcx = t9;

    // 0x140d947c6: mov rdi, rsi
    rdi = v4667;

    // 0x140d947c9: shr rdi, 0x20
    rdi = t10;

    // 0x140d947cd: shr rdi, cl
    rdi = t11;

    // 0x140d947d0: imul r9, rax
    r9 = t12;

    // 0x140d947d4: xor rdi, rsi
    rdi = t13;

    // 0x140d947d7: imul rdi, rdx
    rdi = t14;

    // 0x140d947db: xor rdi, r9
    rdi = t15;

    // 0x140d947ea: xor rax, rdi
    rax = t16;

    // 0x140d947f1: setne dl
    rdx = t17;

    // 0x140d947fe: mov rsi, r8
    rsi = v4658;

    // 0x140d94808: xor rsi, rax
    rsi = t18;

    // 0x140d9480b: imul rsi, rax
    rsi = t19;

    // 0x140d9480f: mov rcx, rsi
    rcx = v4769;

    // 0x140d94812: shr rcx, 0x3c
    rcx = t20;

    // 0x140d94816: mov rdi, rsi
    rdi = v4769;

    // 0x140d94819: shr rdi, 0x20
    rdi = t21;

    // 0x140d9481d: shr rdi, cl
    rdi = t22;

    // 0x140d94820: xor rdi, rsi
    rdi = t23;

    // 0x140d94823: imul rdi, rax
    rdi = t24;

    // 0x140d94827: xor rdi, r9
    rdi = t25;

    // 0x140d94836: xor rax, rdi
    rax = t26;

    // 0x140d9483d: setne cl
    rcx = t27;

    // 0x140d9484e: mov rsi, r8
    rsi = v4658;

    // 0x140d94851: xor rsi, rax
    rsi = t28;

    // 0x140d94854: imul rsi, rax
    rsi = t29;

    // 0x140d94858: mov rcx, rsi
    rcx = v4867;

    // 0x140d9485b: shr rcx, 0x3c
    rcx = t30;

    // 0x140d9485f: mov rdi, rsi
    rdi = v4867;

    // 0x140d94862: shr rdi, 0x20
    rdi = t31;

    // 0x140d94866: shr rdi, cl
    rdi = t32;

    // 0x140d94869: xor rdi, rsi
    rdi = t33;

    // 0x140d9486c: imul rdi, rax
    rdi = t34;

    // 0x140d94870: xor rdi, r9
    rdi = t35;

    // 0x140d94884: sete cl
    rcx = t36;

    // 0x140d9488b: setne sil
    rsi = t37;

    // 0x140d94893: mov rax, qword ptr [rbx + 0xf8]
    rax = v2053;

    // 0x140d948a4: mov rsi, rax
    rsi = v4964;

    // 0x140d948a7: mov r11, rax
    r11 = v4964;

    // 0x140d948aa: xor rsi, rdi
    rsi = t38;

    // 0x140d948ad: imul rsi, rdi
    rsi = t39;

    // 0x140d948b1: mov rcx, rsi
    rcx = v4979;

    // 0x140d948b4: shr rcx, 0x3c
    rcx = t40;

    // 0x140d948b8: mov rax, rsi
    rax = v4979;

    // 0x140d948bb: shr rax, 0x20
    rax = t41;

    // 0x140d948bf: shr rax, cl
    rax = t42;

    // 0x140d948c2: xor rax, rsi
    rax = t43;

    // 0x140d948cf: mov r10, r11
    r10 = v4970;

    // 0x140d948d2: xor r10, r8
    r10 = t44;

    // 0x140d948d5: imul r10, r8
    r10 = t45;

    // 0x140d948d9: mov rcx, r10
    rcx = v5026;

    // 0x140d948dc: shr rcx, 0x3c
    rcx = t46;

    // 0x140d948e0: mov rsi, r10
    rsi = v5026;

    // 0x140d948e3: shr rsi, 0x20
    rsi = t47;

    // 0x140d948e7: shr rsi, cl
    rsi = t48;

    // 0x140d948ea: imul rax, rdi
    rax = t49;

    // 0x140d948ee: xor rsi, r10
    rsi = t50;

    // 0x140d948f1: imul rsi, r8
    rsi = t51;

    // 0x140d948f5: xor rax, rsi
    rax = t52;

    // 0x140d94902: mov r8, r11
    r8 = v4970;

    // 0x140d9490c: xor r8, rdi
    r8 = t53;

    // 0x140d9490f: imul r8, rdi
    r8 = t54;

    // 0x140d94913: mov rcx, r8
    rcx = v5099;

    // 0x140d94916: shr rcx, 0x3c
    rcx = t55;

    // 0x140d9491a: mov r10, r8
    r10 = v5099;

    // 0x140d9491d: shr r10, 0x20
    r10 = t56;

    // 0x140d94921: shr r10, cl
    r10 = t57;

    // 0x140d9492e: xor rcx, rax
    rcx = t58;

    // 0x140d94931: xor r10, r8
    r10 = t59;

    // 0x140d94934: imul r10, rdi
    r10 = t60;

    // 0x140d94938: xor r10, rsi
    r10 = t61;

    // 0x140d94945: xor rax, r10
    rax = t62;

    // 0x140d9494e: mov r12, rdi
    r12 = v5166;

    // 0x140d94951: mov r15, qword ptr [rbp - 0x98]
    r15 = v3243;

    // 0x140d9495b: or rax, rcx
    rax = t63;

    // 0x140d9495e: sete al
    rax = t64;

    // 0x140d9496b: mov r8, r11
    r8 = v4970;

    // 0x140d9496e: xor r8, rdi
    r8 = t65;

    // 0x140d94971: imul r8, rdi
    r8 = t66;

    // 0x140d94975: mov rcx, r8
    rcx = v5204;

    // 0x140d94978: shr rcx, 0x3c
    rcx = t67;

    // 0x140d9497c: mov r10, r8
    r10 = v5204;

    // 0x140d9497f: shr r10, 0x20
    r10 = t68;

    // 0x140d94983: shr r10, cl
    r10 = t69;

    // 0x140d94986: xor r10, r8
    r10 = t70;

    // 0x140d94989: imul r10, rdi
    r10 = t71;

    // 0x140d94990: xor r10, rsi
    r10 = t72;

    // 0x140d949a2: sete cl
    rcx = t73;

    // 0x140d949a5: mov r11, rcx
    r11 = v5275;

    // 0x140d949ac: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x140d949bd: mov r10, rcx
    r10 = v5281;

    // 0x140d949c0: mov rbx, rcx
    rbx = v5281;

    // 0x140d949c3: xor r10, rdi
    r10 = t74;

    // 0x140d949c6: imul r10, rdi
    r10 = t75;

    // 0x140d949ca: mov rcx, r10
    rcx = v5296;

    // 0x140d949cd: shr rcx, 0x3c
    rcx = t76;

    // 0x140d949d1: mov r8, r10
    r8 = v5296;

    // 0x140d949d4: shr r8, 0x20
    r8 = t77;

    // 0x140d949d8: shr r8, cl
    r8 = t78;

    // 0x140d949e5: xor r8, r10
    r8 = t79;

    // 0x140d949e8: imul r8, rdi
    r8 = t80;

    // 0x140d949f6: mov r10, rbx
    r10 = v5287;

    // 0x140d949f9: xor r10, rdi
    r10 = t81;

    // 0x140d949fc: imul r10, rdi
    r10 = t82;

    // 0x140d94a00: mov rcx, r10
    rcx = v5365;

    // 0x140d94a03: shr rcx, 0x3c
    rcx = t83;

    // 0x140d94a07: mov rax, r10
    rax = v5365;

    // 0x140d94a0a: shr rax, 0x20
    rax = t84;

    // 0x140d94a0e: shr rax, cl
    rax = t85;

    // 0x140d94a11: xor rax, r10
    rax = t86;

    // 0x140d94a14: imul rax, rdi
    rax = t87;

    // 0x140d94a18: xor r8, rax
    r8 = t88;

    // 0x140d94a25: xor rdi, r8
    rdi = t89;

    // 0x140d94a32: mov r11, rbx
    r11 = v5287;

    // 0x140d94a39: xor r11, r10
    r11 = t90;

    // 0x140d94a3c: imul r11, r10
    r11 = t91;

    // 0x140d94a40: mov rcx, r11
    rcx = v5443;

    // 0x140d94a43: shr rcx, 0x3c
    rcx = t92;

    // 0x140d94a47: mov r8, r11
    r8 = v5443;

    // 0x140d94a4a: shr r8, 0x20
    r8 = t93;

    // 0x140d94a4e: shr r8, cl
    r8 = t94;

    // 0x140d94a51: xor r8, r11
    r8 = t95;

    // 0x140d94a54: imul r8, r10
    r8 = t96;

    // 0x140d94a58: xor r8, rax
    r8 = t97;

    // 0x140d94a65: mov r11, rbx
    r11 = v5287;

    // 0x140d94a68: xor r11, r10
    r11 = t98;

    // 0x140d94a6b: imul r11, r10
    r11 = t99;

    // 0x140d94a6f: mov rcx, r11
    rcx = v5501;

    // 0x140d94a72: shr rcx, 0x3c
    rcx = t100;

    // 0x140d94a76: mov r14, r11
    r14 = v5501;

    // 0x140d94a79: shr r14, 0x20
    r14 = t101;

    // 0x140d94a7d: shr r14, cl
    r14 = t102;

    // 0x140d94a8a: xor rcx, r8
    rcx = t103;

    // 0x140d94a8d: or rcx, rdi
    rcx = t104;

    // 0x140d94a90: xor r14, r11
    r14 = t105;

    // 0x140d94a93: imul r14, r10
    r14 = t106;

    // 0x140d94a97: xor r14, rax
    r14 = t107;

    // 0x140d94aa4: xor rdi, r14
    rdi = t108;

    // 0x140d94aa7: mov r11, qword ptr [rbp - 0x10]
    r11 = v3344;

    // 0x140d94ab1: mov r10, qword ptr [rbp - 0x28]
    r10 = v3730;

    // 0x140d94abc: or rdi, rcx
    rdi = t109;

    // 0x140d94ac4: sete cl
    rcx = t110;

    // 0x140d94ad9: mov r8, rdi
    r8 = v5633;

    // 0x140d94ae3: or r8, r12
    r8 = v5173;

    // 0x140d94aed: or rdx, r8
    rdx = v4745;

    // 0x140d94af0: or rdx, qword ptr [rbp - 0x58]
    rdx = t111;

    // 0x140d94af4: or rdx, qword ptr [rbp - 0x48]
    rdx = t112;

    // 0x140d94af8: or r10, rcx
    r10 = v5615;

    // 0x140d94b02: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5325;

    // 0x140d94b09: or rdx, rbx
    rdx = v5691;

    // 0x140d94b0c: or rdx, r10
    rdx = v5718;

    // 0x140d94b0f: mov r13, r15
    r13 = v5177;

    // 0x140d94b12: or rdx, r15
    rdx = v5725;

    // 0x140d94b1f: imul rdi, rdx
    rdi = t113;

    // 0x140d94b2d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4658;

    // 0x140d94b34: xor r8, rdx
    r8 = t114;

    // 0x140d94b37: imul r8, rdx
    r8 = t115;

    // 0x140d94b3b: mov rcx, r8
    rcx = v5758;

    // 0x140d94b3e: shr rcx, 0x3c
    rcx = t116;

    // 0x140d94b42: mov r11, r8
    r11 = v5758;

    // 0x140d94b45: shr r11, 0x20
    r11 = t117;

    // 0x140d94b49: shr r11, cl
    r11 = t118;

    // 0x140d94b56: add rcx, rdi
    rcx = t119;

    // 0x140d94b59: xor r11, r8
    r11 = t120;

    // 0x140d94b5c: imul r11, rdx
    r11 = t121;

    // 0x140d94b60: xor r11, r9
    r11 = t122;

    // 0x140d94b67: mov r15, qword ptr [rbp - 0x80]
    r15 = v2673;

    // 0x140d94b81: add rdx, r11
    rdx = t123;

    // 0x140d94b86: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4825;

    // 0x140d94b8a: or rdi, qword ptr [rbp - 0x60]
    rdi = t124;

    // 0x140d94b8e: sete cl
    rcx = t125;

    // 0x140d94b91: mov r11, qword ptr [rbp - 0x18]
    r11 = v4938;

    // 0x140d94b95: and r11d, ecx
    r11 = t126;

    // 0x140d94ba6: mov r8, qword ptr [rbp - 0x38]
    r8 = v2925;

    // 0x140d94baa: xor r8, rdi
    r8 = v5892;

    // 0x140d94bb1: mov rcx, r8
    rcx = v5903;

    // 0x140d94bb8: mov r9, r8
    r9 = v5903;

    // 0x140d94bcd: mov rcx, r9
    rcx = v5943;

    // 0x140d94bd4: imul rdx, r11
    rdx = t127;

    // 0x140d94be2: sub rdi, rdx
    rdi = t128;

    // 0x140d94be9: add rdi, rdx
    rdi = v5963;

    // 0x140d94bec: sub rcx, rdi
    rcx = t129;

    // 0x140d94bf9: add rdx, rcx
    rdx = t130;

    // 0x140d94c06: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4970;

    // 0x140d94c0d: xor r9, r8
    r9 = t131;

    // 0x140d94c10: imul r9, r8
    r9 = t132;

    // 0x140d94c14: mov rcx, r9
    rcx = v6018;

    // 0x140d94c17: shr rcx, 0x3c
    rcx = t133;

    // 0x140d94c1b: mov r11, r9
    r11 = v6018;

    // 0x140d94c1e: shr r11, 0x20
    r11 = t134;

    // 0x140d94c22: shr r11, cl
    r11 = t135;

    // 0x140d94c25: xor r11, r9
    r11 = t136;

    // 0x140d94c28: imul r11, r8
    r11 = t137;

    // 0x140d94c2c: xor r11, rsi
    r11 = t138;

    // 0x140d94c3e: add rdx, rdi
    rdx = v5981;

    // 0x140d94c41: mov rcx, r11
    rcx = v6058;

    // 0x140d94c44: sub rcx, rdx
    rcx = t139;

    // 0x140d94c51: add rsi, rcx
    rsi = t140;

    // 0x140d94c5e: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2816;

    // 0x140d94c65: mov r8, r14
    r8 = v6121;

    // 0x140d94c68: xor r8, rdi
    r8 = v6119;

    // 0x140d94c6f: mov rcx, r8
    rcx = v6132;

    // 0x140d94c76: mov r9, r8
    r9 = v6132;

    // 0x140d94c8f: mov r12, rbx
    r12 = v5716;

    // 0x140d94c96: lea rdi, [rdx + rsi]
    rdi = v6091;

    // 0x140d94ca4: sub r8, rdi
    r8 = t141;

    // 0x140d94cac: sub r9, rdx
    r9 = t142;

    // 0x140d94caf: sub r9, rsi
    r9 = v6212;

    // 0x140d94cb2: sub r9, r8
    r9 = v6220;

    // 0x140d94cbf: mov r11, qword ptr [rbp - 0x20]
    r11 = v5287;

    // 0x140d94cc3: xor r11, r10
    r11 = t143;

    // 0x140d94cc6: imul r11, r10
    r11 = t144;

    // 0x140d94cca: mov rcx, r11
    rcx = v6247;

    // 0x140d94ccd: shr rcx, 0x3c
    rcx = t145;

    // 0x140d94cd1: mov rbx, r11
    rbx = v6247;

    // 0x140d94cd4: shr rbx, 0x20
    rbx = t146;

    // 0x140d94cd8: shr rbx, cl
    rbx = t147;

    // 0x140d94ce5: add rcx, r9
    rcx = t148;

    // 0x140d94ce8: xor rbx, r11
    rbx = t149;

    // 0x140d94ceb: imul rbx, r10
    rbx = t150;

    // 0x140d94cef: xor rbx, rax
    rbx = t151;

    // 0x140d94cf9: mov rax, rbx
    rax = v6297;

    // 0x140d94cfc: sub rax, rdx
    rax = t152;

    // 0x140d94cff: sub rax, rsi
    rax = v6317;

    // 0x140d94d07: sub rax, r8
    rax = v6325;

    // 0x140d94d0a: sub rax, rcx
    rax = v6337;

    // 0x140d94d17: add rdx, rax
    rdx = t153;

    // 0x140d94d1a: mov rbx, r15
    rbx = v5826;

    // 0x140d94d1d: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x140d94d27: add rdi, rax
    rdi = t154;

    // 0x140d94d2a: add rdi, r8
    rdi = v6378;

    // 0x140d94d2d: add rdi, rcx
    rdi = v6386;

    // 0x140d94d3a: add rax, rdi
    rax = t155;

    // 0x140d94d45: add rax, rdx
    rax = v6404;

    // 0x140d94d4c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4296;

    // 0x140d94d57: add rcx, qword ptr [rbp - 0x50]
    rcx = v3942;

    // 0x140d94d5b: mov r15, qword ptr [r15 + 8]
    r15 = v2048;

    // 0x140d94d5f: sub r15, rcx
    r15 = v6452;

    // 0x140d94d62: mov rax, r15
    rax = v6454;

    // 0x140d94d65: imul rax, qword ptr [rbp - 0x18]
    rax = t156;

    // 0x140d94d6a: add rcx, rax
    rcx = v6464;

    // 0x140d94d71: sub rdx, rcx
    rdx = t157;

    // 0x140d94d74: mov rsi, rcx
    rsi = v6468;

    // 0x140d94d77: mov rcx, rdx
    rcx = v6478;

    // 0x140d94d86: add rax, rcx
    rax = v6464;

    // 0x140d94d89: sub r15, rax
    r15 = t158;

    // 0x140d94d8c: mov rdi, r15
    rdi = v6513;

    // 0x140d94d93: sub rdx, rcx
    rdx = v6478;

    // 0x140d94d96: sub rdx, rdi
    rdx = v6527;

    // 0x140d94d9d: lea rax, [rsi + rcx]
    rax = v6486;

    // 0x140d94da1: mov r9, rsi
    r9 = v6486;

    // 0x140d94db3: mov r10, rdi
    r10 = v6523;

    // 0x140d94dbd: mov r8, rdx
    r8 = v6543;

    // 0x140d94dc7: add rax, rcx
    rax = v6547;

    // 0x140d94dca: mov rdi, rax
    rdi = v6601;

    // 0x140d94dd3: mov rcx, r14
    rcx = v6121;

    // 0x140d94de2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3885;

    // 0x140d94df6: or rsi, rdx
    rsi = v6626;

    // 0x140d94dfe: mov rax, qword ptr [rbp - 0x68]
    rax = v4198;

    // 0x140d94e18: sub rsi, r9
    rsi = t159;

    // 0x140d94e1b: add rsi, rax
    rsi = v6719;

    // 0x140d94e1e: mov r9, qword ptr [rbx + 0x50]
    r9 = v2054;

    // 0x140d94e22: mov r13, qword ptr [rbp - 0x20]
    r13 = v5287;

    // 0x140d94e26: mov eax, r13d
    rax = t160;

    // 0x140d94e29: and eax, r9d
    rax = t161;

    // 0x140d94e2c: add eax, eax
    rax = t162;

    // 0x140d94e2e: lea r14d, [r9 + r13]
    r14 = t163;

    // 0x140d94e32: mov r12d, r14d
    r12 = t163;

    // 0x140d94e35: sub r14d, eax
    r14 = t164;

    // 0x140d94e38: mov rax, r9
    rax = v6735;

    // 0x140d94e3b: shr rax, 0x1d
    rax = t165;

    // 0x140d94e3f: mov rdx, r13
    rdx = v6737;

    // 0x140d94e42: shr rdx, 0x1d
    rdx = t166;

    // 0x140d94e46: and edx, eax
    rdx = t167;

    // 0x140d94e48: sub rsi, qword ptr [rbp - 0x30]
    rsi = v6727;

    // 0x140d94e4c: sub rsi, r10
    rsi = v6799;

    // 0x140d94e4f: sub rsi, r8
    rsi = v6807;

    // 0x140d94e57: add rdi, rsi
    rdi = v6609;

    // 0x140d94e5e: mov eax, r9d
    rax = t168;

    // 0x140d94e61: and eax, r11d
    rax = t169;

    // 0x140d94e64: and r12d, r11d
    r12 = t170;

    // 0x140d94e67: and r14d, r11d
    r14 = t171;

    // 0x140d94e6a: mov r10, r13
    r10 = v6737;

    // 0x140d94e6d: shr r10, 0x1e
    r10 = t172;

    // 0x140d94e71: mov r8, r9
    r8 = v6735;

    // 0x140d94e74: shr r8, 0x1e
    r8 = t173;

    // 0x140d94e78: lea ecx, [r10 + r8]
    rcx = t174;

    // 0x140d94e7c: and r8d, r11d
    r8 = t175;

    // 0x140d94e84: seta dil
    rdi = t176;

    // 0x140d94e8d: seta al
    rax = t177;

    // 0x140d94e90: mov r12, qword ptr [rbx + 0x30]
    r12 = v2050;

    // 0x140d94e9b: mov r12, qword ptr [rbx + 0x170]
    r12 = v2049;

    // 0x140d94eb0: mov r12, qword ptr [rbp - 0x118]
    r12 = v3806;

    // 0x140d94eb7: mov r13, qword ptr [rbp - 0x110]
    r13 = v4584;

    // 0x140d94ec2: add ecx, edi
    rcx = t178;

    // 0x140d94ec4: mov ebx, ecx
    rbx = t178;

    // 0x140d94ec6: and ebx, r11d
    rbx = t179;

    // 0x140d94ec9: sub ecx, edx
    rcx = t180;

    // 0x140d94ecb: sub ecx, eax
    rcx = t181;

    // 0x140d94ecd: and r11d, ecx
    r11 = t182;

    // 0x140d94ed0: shl rcx, 0x1e
    rcx = t183;

    // 0x140d94ed4: or r14, rcx
    r14 = t184;

    // 0x140d94ed7: mov r12, r9
    r12 = v6735;

    // 0x140d94eda: shr r9, 0x3b
    r9 = t185;

    // 0x140d94ede: mov r13, qword ptr [rbp - 0x20]
    r13 = v5287;

    // 0x140d94ee2: mov rcx, r13
    rcx = v7047;

    // 0x140d94ee5: shr rcx, 0x3b
    rcx = t186;

    // 0x140d94ee9: and ecx, r9d
    rcx = t187;

    // 0x140d94eec: shr r12, 0x3c
    r12 = t188;

    // 0x140d94ef0: mov r9, r13
    r9 = v7047;

    // 0x140d94ef3: shr r9, 0x3c
    r9 = t189;

    // 0x140d94efa: seta r8b
    r8 = t190;

    // 0x140d94efe: add r10d, edi
    r10 = t191;

    // 0x140d94f08: sete r10b
    r10 = t192;

    // 0x140d94f0c: and dil, r10b
    rdi = t193;

    // 0x140d94f0f: or dil, r8b
    rdi = t194;

    // 0x140d94f15: seta bl
    rbx = t195;

    // 0x140d94f18: add edx, eax
    rdx = t196;

    // 0x140d94f1a: neg edx
    rdx = t197;

    // 0x140d94f22: sete dl
    rdx = t198;

    // 0x140d94f25: and al, dl
    rax = t199;

    // 0x140d94f27: or al, bl
    rax = t200;

    // 0x140d94f29: add al, cl
    rax = t201;

    // 0x140d94f2b: add r9b, r12b
    r9 = t202;

    // 0x140d94f2e: add r9b, dil
    r9 = t203;

    // 0x140d94f31: sub r9b, al
    r9 = t204;

    // 0x140d94f3e: and r14, rax
    r14 = t205;

    // 0x140d94f41: movzx eax, r9b
    rax = t206;

    // 0x140d94f45: shl rax, 0x3c
    rax = t207;

    // 0x140d94f49: or r14, rax
    r14 = t208;

    // 0x140d94f56: imul rax, r14
    rax = t209;

    // 0x140d94f5a: sub rax, qword ptr [rbp - 0xa0]
    rax = t210;

    // 0x140d94f61: sub rax, qword ptr [rbp - 0x30]
    rax = v7240;

    // 0x140d94f65: sub rax, qword ptr [rbp - 0xd8]
    rax = v7248;

    // 0x140d94f6c: sub rax, qword ptr [rbp - 0xe0]
    rax = v7256;

    // 0x140d94f73: sub r15, qword ptr [rbp - 0x50]
    r15 = v6513;

    // 0x140d94f77: sub rax, rsi
    rax = v7264;

    // 0x140d94f7a: sub r15, rsi
    r15 = v7272;

    // 0x140d94f82: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6827;

    // 0x140d94f86: add rcx, rax
    rcx = v7300;

    // 0x140d94f89: sub r15, rax
    r15 = v7288;

    // 0x140d94f8c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5615;

    // 0x140d94f97: add r15, rcx
    r15 = v7302;

    // 0x140d94fa4: mov r8, qword ptr [rbp - 0x90]
    r8 = v2818;

    // 0x140d94fae: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2803;

    // 0x140d94fb5: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6936;

    // 0x140d94fbc: sub rdx, rdi
    rdx = t211;

    // 0x140d94fbf: add rdx, rax
    rdx = t212;

    // 0x140d94fcc: add rcx, rdx
    rcx = t213;

    // 0x140d94fcf: mov rax, qword ptr [rbp - 0x148]
    rax = v3221;

    // 0x140d94fd6: or rax, qword ptr [rbp - 0x150]
    rax = v3143;

    // 0x140d94fdd: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x140d94fe1: mov rax, qword ptr [rbp - 0x38]
    rax = v6416;

    // 0x140d94fee: setne al
    rax = t214;

    // 0x140d94ff1: or al, byte ptr [rbp - 1]
    rax = t215;

    // 0x140d94ffd: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5325;

    // 0x140d95018: sub rdx, rdi
    rdx = t216;

    // 0x140d9501b: sub rdx, rcx
    rdx = v7448;

    // 0x140d95028: add rsi, rdx
    rsi = t217;

    // 0x140d9502b: mov r15, qword ptr [rbp - 0x10]
    r15 = v5633;

    // 0x140d95033: add rsi, rcx
    rsi = v7435;

    // 0x140d95036: mov rcx, rdi
    rcx = v7345;

    // 0x140d95039: add rcx, rsi
    rcx = v7488;

    // 0x140d9503f: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5698;

    // 0x140d9504a: add rsi, rcx
    rsi = v7490;

    // 0x140d95052: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3314;

    // 0x140d95059: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3609;

    // 0x140d95060: or rcx, rdi
    rcx = v7531;

    // 0x140d95063: or rcx, qword ptr [rbp - 0x128]
    rcx = v7535;

    // 0x140d9506a: or rcx, qword ptr [rbp - 0x140]
    rcx = v7542;

    // 0x140d95071: mov rsi, rcx
    rsi = v7549;

    // 0x140d9507e: imul rcx, r14
    rcx = t218;

    // 0x140d9508c: imul rdx, r14
    rdx = t219;

    // 0x140d95090: add rdx, r13
    rdx = t220;

    // 0x140d95093: or rsi, r11
    rsi = v7556;

    // 0x140d95096: imul rdx, rsi
    rdx = v7570;

    // 0x140d9509a: add rdx, rcx
    rdx = t221;

    // 0x140d950af: mov rsi, r8
    rsi = v7334;

    // 0x140d950cc: or rsi, rdi
    rsi = v7531;

    // 0x140d950cf: or rsi, r9
    rsi = v7641;

    // 0x140d950d2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2816;

    // 0x140d950d9: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4658;

    // 0x140d950e0: sub rdi, r8
    rdi = v7657;

    // 0x140d950e3: imul rsi, rdi
    rsi = v7659;

    // 0x140d950e7: mov r13, qword ptr [rbp - 0x18]
    r13 = v5874;

    // 0x140d950eb: mov r14, qword ptr [rbp - 0x108]
    r14 = v5659;

    // 0x140d950f2: or r14, r13
    r14 = v7671;

    // 0x140d950f5: mov rbx, r10
    rbx = v7426;

    // 0x140d950f8: or r14, r10
    r14 = v7675;

    // 0x140d950fb: mov r10, qword ptr [rbp - 0x98]
    r10 = v5732;

    // 0x140d95102: or r14, r10
    r14 = v7684;

    // 0x140d95113: add rsi, r8
    rsi = v7667;

    // 0x140d95116: mov r9, qword ptr [rbp - 0x120]
    r9 = v4459;

    // 0x140d95120: imul r14, r8
    r14 = t222;

    // 0x140d95127: add r9, r14
    r9 = t223;

    // 0x140d9512a: sub rdi, r14
    rdi = t224;

    // 0x140d9512d: sub r8, r14
    r8 = t225;

    // 0x140d95130: mov r14, qword ptr [rbp - 0x28]
    r14 = v5586;

    // 0x140d95138: add r9, rdi
    r9 = v7736;

    // 0x140d9513b: sub r8, rdi
    r8 = v7752;

    // 0x140d95142: add r8, r9
    r8 = v7766;

    // 0x140d9514d: mov r8, qword ptr [rbp - 0x48]
    r8 = v5828;

    // 0x140d95161: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2803;

    // 0x140d95168: mov r8, qword ptr [rbp - 0x78]
    r8 = v6949;

    // 0x140d9516c: sub rsi, r8
    rsi = t226;

    // 0x140d9516f: add rsi, rcx
    rsi = t227;

    // 0x140d9517c: add rcx, rsi
    rcx = t228;

    // 0x140d95183: add r8, rcx
    r8 = v7831;

    // 0x140d95186: sub rdx, r8
    rdx = t229;

    // 0x140d95193: add rax, rdx
    rax = t230;

    // 0x140d9519a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4970;

    // 0x140d951a1: sub rdx, r8
    rdx = t231;

    // 0x140d951a4: sub rdx, rax
    rdx = v7895;

    // 0x140d951a7: add rcx, rax
    rcx = v7889;

    // 0x140d951aa: add rax, r8
    rax = v7863;

    // 0x140d951b1: mov rsi, r14
    rsi = v7760;

    // 0x140d951b4: add rcx, rdx
    rcx = v7927;

    // 0x140d951b7: add rax, rdx
    rax = v7919;

    // 0x140d951c1: add rax, rcx
    rax = v7941;

    // 0x140d951cc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5808;

    // 0x140d951d0: mov r14, qword ptr [rbp - 0xf0]
    r14 = v6365;

    // 0x140d951d7: lea rcx, [r14 + rdx]
    rcx = t232;

    // 0x140d951e5: sub rax, rcx
    rax = t233;

    // 0x140d951ec: mov r8, r10
    r8 = v7691;

    // 0x140d951ef: add rdx, rax
    rdx = v7980;

    // 0x140d951f2: mov r9, qword ptr [rbp - 0x40]
    r9 = v6058;

    // 0x140d951f6: sub r9, rdx
    r9 = t234;

    // 0x140d951f9: mov rdi, rdx
    rdi = v8002;

    // 0x140d95206: add rdx, r9
    rdx = t235;

    // 0x140d95209: add rax, rcx
    rax = v7984;

    // 0x140d9520c: mov r9, qword ptr [rbp - 0x100]
    r9 = v6297;

    // 0x140d95213: sub r9, rdi
    r9 = t236;

    // 0x140d9521a: add rax, rdx
    rax = v8032;

    // 0x140d9521d: sub r9, rdx
    r9 = v8042;

    // 0x140d9522a: sub rcx, rax
    rcx = t237;

    // 0x140d9522d: mov r10, rsi
    r10 = v7931;

    // 0x140d95234: sub r9, rcx
    r9 = v8062;

    // 0x140d95241: add rdx, r9
    rdx = t238;

    // 0x140d95244: add rcx, rax
    rcx = v8054;

    // 0x140d95251: add rax, rcx
    rax = t239;

    // 0x140d95258: add rax, rdx
    rax = v8114;

    // 0x140d9527b: add rcx, rax
    rcx = v8151;

    // 0x140d9529e: add rcx, rax
    rcx = v8178;

    // 0x140d952a9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5943;

    // 0x140d952ad: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6172;

    // 0x140d952c8: mov rdx, rcx
    rdx = v8225;

    // 0x140d952d8: add rcx, rax
    rcx = v8237;

    // 0x140d952ed: imul rax, r13
    rax = t240;

    // 0x140d952fb: imul rsi, r13
    rsi = t241;

    // 0x140d95309: add rdx, rsi
    rdx = t242;

    // 0x140d95314: sub rsi, rdx
    rsi = v8272;

    // 0x140d95321: lea rdi, [rsi + rcx]
    rdi = t243;

    // 0x140d95329: sub rsi, rdi
    rsi = v8290;

    // 0x140d95336: add r8, rsi
    r8 = t244;

    // 0x140d9533d: sub rsi, r8
    rsi = v8306;

    // 0x140d9534a: add r9, rsi
    r9 = t245;

    // 0x140d95351: sub rsi, r9
    rsi = v8328;

    // 0x140d95354: add rcx, rsi
    rcx = t246;

    // 0x140d9535b: sub rsi, rcx
    rsi = v8350;

    // 0x140d95368: add r10, rsi
    r10 = t247;

    // 0x140d9536f: add rax, qword ptr [rbp - 0x138]
    rax = t248;

    // 0x140d95376: add rax, rdx
    rax = v8392;

    // 0x140d95379: add rax, rdi
    rax = v8400;

    // 0x140d9537c: add rax, r8
    rax = v8408;

    // 0x140d9537f: add rax, r9
    rax = v8416;

    // 0x140d95382: add rax, rcx
    rax = v8424;

    // 0x140d95385: add rax, r10
    rax = v8432;

    // 0x140d95392: add rcx, rax
    rcx = t249;

    // 0x140d95395: add rcx, qword ptr [rbp - 0x38]
    rcx = t250;

    // 0x140d953a0: pop rbp
    rbp = v2057;

    // 0x14041b487: mov rsp, r12
    rsp = v7382;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7324;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7512;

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
    rsi = v7589;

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
    rax = v7786;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7805;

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
    rdi = v7706;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7961;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041b497: call qword ptr [rsp + 8]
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

    // 0x1404135a6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141322c27: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141322c38: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d941f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d941fe: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140d9420a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2803;

    // 0x140d94221: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xb;
    *(uint8_t*)0x7fff001feda6 = 0x33;
    *(uint8_t*)0x7fff001feda5 = 0xb3;
    *(uint8_t*)0x7fff001feda4 = 0x26;
    *(uint8_t*)0x7fff001feda3 = 0x7;
    *(uint8_t*)0x7fff001feda2 = 0x7;
    *(uint8_t*)0x7fff001feda1 = 0x10;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x140d9423f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc850700b5fa65741;

    // 0x140d94242: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140d94252: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc850700b5fa65742;

    // 0x140d9425c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2871;

    // 0x140d94303: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2925;

    // 0x140d94329: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3036;

    // 0x140d94342: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3143;

    // 0x140d94385: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3221;

    // 0x140d94396: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3243;

    // 0x140d943cb: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x453189f25e51caeb;

    // 0x140d943d1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3314;

    // 0x140d943e5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x453189f25e51caec;

    // 0x140d943ec: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3344;

    // 0x140d9447d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3511;

    // 0x140d944b3: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3473;

    // 0x140d944c9: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3609;

    // 0x140d94513: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9451a: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3713;

    // 0x140d9452b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3730;

    // 0x140d9455a: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0xd5;
    *(uint8_t*)0x7fff001fed1e = 0xfd;
    *(uint8_t*)0x7fff001fed1d = 0xa8;
    *(uint8_t*)0x7fff001fed1c = 0xe7;
    *(uint8_t*)0x7fff001fed1b = 0x56;
    *(uint8_t*)0x7fff001fed1a = 0xa5;
    *(uint8_t*)0x7fff001fed19 = 0xe1;
    *(uint64_t*)0x7fff001fed18 = v3806;

    // 0x140d94567: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2816;

    // 0x140d94589: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3860;

    // 0x140d94597: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3885;

    // 0x140d945ff: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d94608: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9462c: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9463d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9466a: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4198;

    // 0x140d94682: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3942;

    // 0x140d9468f: cmp qword ptr [rbp - 0x18], r11
    *(bytes<0>*)<sym> = v3860;

    // 0x140d94696: cmp r15, r11
    *(bytes<0>*)<sym> = v3942;

    // 0x140d9469c: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v4296;

    // 0x140d946bd: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d946c9: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d94725: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v4489;

    // 0x140d94732: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xeb;
    *(uint8_t*)0x7fff001fed16 = 0x4b;
    *(uint8_t*)0x7fff001fed15 = 0x40;
    *(uint8_t*)0x7fff001fed14 = 0x64;
    *(uint8_t*)0x7fff001fed13 = 0x2f;
    *(uint8_t*)0x7fff001fed12 = 0x32;
    *(uint8_t*)0x7fff001fed11 = 0x5f;
    *(uint64_t*)0x7fff001fed10 = v4459;

    // 0x140d9476f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xeb;
    *(uint8_t*)0x7fff001fed26 = 0x4b;
    *(uint8_t*)0x7fff001fed25 = 0x40;
    *(uint8_t*)0x7fff001fed24 = 0x64;
    *(uint8_t*)0x7fff001fed23 = 0x2f;
    *(uint8_t*)0x7fff001fed22 = 0x32;
    *(uint8_t*)0x7fff001fed21 = 0x5f;
    *(uint64_t*)0x7fff001fed20 = v4584;

    // 0x140d947ed: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t335;
    *(uint8_t*)0x7fff001fedd6 = t336;
    *(uint8_t*)0x7fff001fedd5 = t337;
    *(uint8_t*)0x7fff001fedd4 = t338;
    *(uint8_t*)0x7fff001fedd3 = t339;
    *(uint8_t*)0x7fff001fedd2 = t340;
    *(uint8_t*)0x7fff001fedd1 = t341;
    *(uint64_t*)0x7fff001fedd0 = v4727;

    // 0x140d94801: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t342;
    *(uint8_t*)0x7fff001fed66 = t343;
    *(uint8_t*)0x7fff001fed65 = t344;
    *(uint8_t*)0x7fff001fed64 = t345;
    *(uint8_t*)0x7fff001fed63 = t346;
    *(uint8_t*)0x7fff001fed62 = t347;
    *(uint8_t*)0x7fff001fed61 = t348;
    *(uint64_t*)0x7fff001fed60 = v4658;

    // 0x140d94839: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t349;
    *(uint8_t*)0x7fff001fedf6 = t350;
    *(uint8_t*)0x7fff001fedf5 = t351;
    *(uint8_t*)0x7fff001fedf4 = t352;
    *(uint8_t*)0x7fff001fedf3 = t353;
    *(uint8_t*)0x7fff001fedf2 = t354;
    *(uint8_t*)0x7fff001fedf1 = t355;
    *(uint64_t*)0x7fff001fedf0 = v4825;

    // 0x140d94840: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4843;

    // 0x140d94881: cmp rdi, rax
    *(bytes<0>*)<sym> = t356;

    // 0x140d94887: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4938;

    // 0x140d9488f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4951;

    // 0x140d94905: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t357;
    *(uint8_t*)0x7fff001fed6e = t358;
    *(uint8_t*)0x7fff001fed6d = t359;
    *(uint8_t*)0x7fff001fed6c = t360;
    *(uint8_t*)0x7fff001fed6b = t361;
    *(uint8_t*)0x7fff001fed6a = t362;
    *(uint8_t*)0x7fff001fed69 = t363;
    *(uint64_t*)0x7fff001fed68 = v4970;

    // 0x140d9499f: cmp r10, rax
    *(bytes<0>*)<sym> = t364;

    // 0x140d949de: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5325;

    // 0x140d94a35: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t365;
    *(uint8_t*)0x7fff001fee16 = t366;
    *(uint8_t*)0x7fff001fee15 = t367;
    *(uint8_t*)0x7fff001fee14 = t368;
    *(uint8_t*)0x7fff001fee13 = t369;
    *(uint8_t*)0x7fff001fee12 = t370;
    *(uint8_t*)0x7fff001fee11 = t371;
    *(uint64_t*)0x7fff001fee10 = v5287;

    // 0x140d94ab8: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5586;

    // 0x140d94aca: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5615;

    // 0x140d94ad5: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5633;

    // 0x140d94adc: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5173;

    // 0x140d94ae6: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5659;

    // 0x140d94afb: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5698;

    // 0x140d94b63: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t372;
    *(uint8_t*)0x7fff001fedde = t373;
    *(uint8_t*)0x7fff001feddd = t374;
    *(uint8_t*)0x7fff001feddc = t375;
    *(uint8_t*)0x7fff001feddb = t376;
    *(uint8_t*)0x7fff001fedda = t377;
    *(uint8_t*)0x7fff001fedd9 = t378;
    *(uint64_t*)0x7fff001fedd8 = v5808;

    // 0x140d94b73: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5828;

    // 0x140d94b95: and r11d, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x140d94b98: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t380;
    *(uint8_t*)0x7fff001fee1e = t381;
    *(uint8_t*)0x7fff001fee1d = t382;
    *(uint8_t*)0x7fff001fee1c = t383;
    *(uint8_t*)0x7fff001fee1b = t384;
    *(uint8_t*)0x7fff001fee1a = t385;
    *(uint8_t*)0x7fff001fee19 = t386;
    *(uint64_t*)0x7fff001fee18 = v5874;

    // 0x140d94bd0: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x75;
    *(uint8_t*)0x7fff001fedd6 = 0xbf;
    *(uint8_t*)0x7fff001fedd5 = 0x52;
    *(uint8_t*)0x7fff001fedd4 = 0xb5;
    *(uint8_t*)0x7fff001fedd3 = 0x4d;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0x2f;
    *(uint64_t*)0x7fff001fedd0 = v5943;

    // 0x140d94c2f: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t387;
    *(uint8_t*)0x7fff001fedf6 = t388;
    *(uint8_t*)0x7fff001fedf5 = t389;
    *(uint8_t*)0x7fff001fedf4 = t390;
    *(uint8_t*)0x7fff001fedf3 = t391;
    *(uint8_t*)0x7fff001fedf2 = t392;
    *(uint8_t*)0x7fff001fedf1 = t393;
    *(uint64_t*)0x7fff001fedf0 = v6058;

    // 0x140d94c37: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5732;

    // 0x140d94c8b: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x22;
    *(uint8_t*)0x7fff001fedc6 = 0xaf;
    *(uint8_t*)0x7fff001fedc5 = 0xaf;
    *(uint8_t*)0x7fff001fedc4 = 0xde;
    *(uint8_t*)0x7fff001fedc3 = 0x74;
    *(uint8_t*)0x7fff001fedc2 = 0xfe;
    *(uint8_t*)0x7fff001fedc1 = 0xcf;
    *(uint64_t*)0x7fff001fedc0 = v6172;

    // 0x140d94cf2: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t394;
    *(uint8_t*)0x7fff001fed36 = t395;
    *(uint8_t*)0x7fff001fed35 = t396;
    *(uint8_t*)0x7fff001fed34 = t397;
    *(uint8_t*)0x7fff001fed33 = t398;
    *(uint8_t*)0x7fff001fed32 = t399;
    *(uint8_t*)0x7fff001fed31 = t400;
    *(uint64_t*)0x7fff001fed30 = v6297;

    // 0x140d94d20: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x92;
    *(uint8_t*)0x7fff001fed46 = 0x47;
    *(uint8_t*)0x7fff001fed45 = 0x38;
    *(uint8_t*)0x7fff001fed44 = 0x9b;
    *(uint8_t*)0x7fff001fed43 = 0x30;
    *(uint8_t*)0x7fff001fed42 = 0x5a;
    *(uint8_t*)0x7fff001fed41 = 0xaa;
    *(uint64_t*)0x7fff001fed40 = v6365;

    // 0x140d94d48: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t401;
    *(uint8_t*)0x7fff001fedfe = t402;
    *(uint8_t*)0x7fff001fedfd = t403;
    *(uint8_t*)0x7fff001fedfc = t404;
    *(uint8_t*)0x7fff001fedfb = t405;
    *(uint8_t*)0x7fff001fedfa = t406;
    *(uint8_t*)0x7fff001fedf9 = t407;
    *(uint64_t*)0x7fff001fedf8 = v6416;

    // 0x140d94d82: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6490;

    // 0x140d94da4: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t408;
    *(uint8_t*)0x7fff001fed96 = t409;
    *(uint8_t*)0x7fff001fed95 = t410;
    *(uint8_t*)0x7fff001fed94 = t411;
    *(uint8_t*)0x7fff001fed93 = t412;
    *(uint8_t*)0x7fff001fed92 = t413;
    *(uint8_t*)0x7fff001fed91 = t414;
    *(uint64_t*)0x7fff001fed90 = v6486;

    // 0x140d94daf: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6562;

    // 0x140d94db6: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6523;

    // 0x140d94dc0: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6543;

    // 0x140d94deb: cmp esi, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x140d94dfc: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d94e26: mov eax, r13d
    *(bytes<0>*)<sym> = t415;

    // 0x140d94e29: and eax, r9d
    *(bytes<0>*)<sym> = t416;

    // 0x140d94e2c: add eax, eax
    *(bytes<0>*)<sym> = t417;

    // 0x140d94e2e: lea r14d, [r9 + r13]
    *(bytes<0>*)<sym> = t418;

    // 0x140d94e35: sub r14d, eax
    *(bytes<0>*)<sym> = t419;

    // 0x140d94e46: and edx, eax
    *(bytes<0>*)<sym> = t420;

    // 0x140d94e5a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t421;
    *(uint8_t*)0x7fff001fedce = t422;
    *(uint8_t*)0x7fff001fedcd = t423;
    *(uint8_t*)0x7fff001fedcc = t424;
    *(uint8_t*)0x7fff001fedcb = t425;
    *(uint8_t*)0x7fff001fedca = t426;
    *(uint8_t*)0x7fff001fedc9 = t427;
    *(uint64_t*)0x7fff001fedc8 = v6827;

    // 0x140d94e5e: mov eax, r9d
    *(bytes<0>*)<sym> = t428;

    // 0x140d94e61: and eax, r11d
    *(bytes<0>*)<sym> = t429;

    // 0x140d94e64: and r12d, r11d
    *(bytes<0>*)<sym> = t430;

    // 0x140d94e67: and r14d, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x140d94e78: lea ecx, [r10 + r8]
    *(bytes<0>*)<sym> = t432;

    // 0x140d94e7c: and r8d, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x140d94e81: cmp eax, r12d
    *(bytes<0>*)<sym> = t434;

    // 0x140d94e8a: cmp r14d, r12d
    *(bytes<0>*)<sym> = t435;

    // 0x140d94e94: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t436;
    *(uint8_t*)0x7fff001fed4e = t437;
    *(uint8_t*)0x7fff001fed4d = t438;
    *(uint8_t*)0x7fff001fed4c = t439;
    *(uint8_t*)0x7fff001fed4b = t440;
    *(uint8_t*)0x7fff001fed4a = t441;
    *(uint8_t*)0x7fff001fed49 = t442;
    *(uint64_t*)0x7fff001fed48 = v6936;

    // 0x140d94ea2: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t443;
    *(uint8_t*)0x7fff001fedbe = t444;
    *(uint8_t*)0x7fff001fedbd = t445;
    *(uint8_t*)0x7fff001fedbc = t446;
    *(uint8_t*)0x7fff001fedbb = t447;
    *(uint8_t*)0x7fff001fedba = t448;
    *(uint8_t*)0x7fff001fedb9 = t449;
    *(uint64_t*)0x7fff001fedb8 = v6949;

    // 0x140d94ebe: mov qword ptr [rbx + r12], r13
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v6966;

    // 0x140d94ec2: add ecx, edi
    *(bytes<0>*)<sym> = t450;

    // 0x140d94ec6: and ebx, r11d
    *(bytes<0>*)<sym> = t451;

    // 0x140d94ec9: sub ecx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x140d94ecb: sub ecx, eax
    *(bytes<0>*)<sym> = t453;

    // 0x140d94ecd: and r11d, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x140d94ee9: and ecx, r9d
    *(bytes<0>*)<sym> = t455;

    // 0x140d94ef7: cmp r8d, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x140d94efe: add r10d, edi
    *(bytes<0>*)<sym> = t457;

    // 0x140d94f01: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t458;

    // 0x140d94f12: cmp r11d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x140d94f18: add edx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x140d94f1a: neg edx
    *(bytes<0>*)<sym> = t461;

    // 0x140d94f1c: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t462;

    // 0x140d94f41: movzx eax, r9b
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x140d94fe5: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t465;
    *(uint8_t*)0x7fff001fee46 = t466;
    *(uint8_t*)0x7fff001fee45 = t467;
    *(uint8_t*)0x7fff001fee44 = t468;
    *(uint8_t*)0x7fff001fee43 = t469;
    *(uint8_t*)0x7fff001fee42 = t470;
    *(uint8_t*)0x7fff001fee41 = t471;
    *(uint64_t*)0x7fff001fee40 = v7384;

    // 0x140d94fe9: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v7324;

    // 0x140d9504d: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
    *(uint64_t*)0x7fff001fee70 = v7512;

    // 0x140d9509d: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t486;
    *(uint8_t*)0x7fff001feece = t487;
    *(uint8_t*)0x7fff001feecd = t488;
    *(uint8_t*)0x7fff001feecc = t489;
    *(uint8_t*)0x7fff001feecb = t490;
    *(uint8_t*)0x7fff001feeca = t491;
    *(uint8_t*)0x7fff001feec9 = t492;
    *(uint64_t*)0x7fff001feec8 = v7589;

    // 0x140d95145: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t493;
    *(uint8_t*)0x7fff001fef36 = t494;
    *(uint8_t*)0x7fff001fef35 = t495;
    *(uint8_t*)0x7fff001fef34 = t496;
    *(uint8_t*)0x7fff001fef33 = t497;
    *(uint8_t*)0x7fff001fef32 = t498;
    *(uint8_t*)0x7fff001fef31 = t499;
    *(uint64_t*)0x7fff001fef30 = v7786;

    // 0x140d95151: mov qword ptr [r12 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7805;

    // 0x140d95159: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t500;
    *(uint8_t*)0x7fff001fef9e = t501;
    *(uint8_t*)0x7fff001fef9d = t502;
    *(uint8_t*)0x7fff001fef9c = t503;
    *(uint8_t*)0x7fff001fef9b = t504;
    *(uint8_t*)0x7fff001fef9a = t505;
    *(uint8_t*)0x7fff001fef99 = t506;
    *(uint64_t*)0x7fff001fef98 = v7706;

    // 0x140d951c4: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t507;
    *(uint8_t*)0x7fff001fefb6 = t508;
    *(uint8_t*)0x7fff001fefb5 = t509;
    *(uint8_t*)0x7fff001fefb4 = t510;
    *(uint8_t*)0x7fff001fefb3 = t511;
    *(uint8_t*)0x7fff001fefb2 = t512;
    *(uint8_t*)0x7fff001fefb1 = t513;
    *(uint64_t*)0x7fff001fefb0 = v7961;

    // 0x140d9525b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t514;
    *(uint8_t*)0x7fff001fefde = t515;
    *(uint8_t*)0x7fff001fefdd = t516;
    *(uint8_t*)0x7fff001fefdc = t517;
    *(uint8_t*)0x7fff001fefdb = t518;
    *(uint8_t*)0x7fff001fefda = t519;
    *(uint8_t*)0x7fff001fefd9 = t520;
    *(uint64_t*)0x7fff001fefd8 = v8126;

    // 0x140d9527e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xc9;
    *(uint8_t*)0x7fff001fefe6 = 0xd6;
    *(uint8_t*)0x7fff001fefe5 = 0x13;
    *(uint8_t*)0x7fff001fefe4 = 0x5d;
    *(uint8_t*)0x7fff001fefe3 = 0x30;
    *(uint8_t*)0x7fff001fefe2 = 0x93;
    *(uint8_t*)0x7fff001fefe1 = 0xa8;
    *(uint64_t*)0x7fff001fefe0 = v8153;

    // 0x140d952a1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xbe;
    *(uint8_t*)0x7fff001fefee = 0x3d;
    *(uint8_t*)0x7fff001fefed = 0x4b;
    *(uint8_t*)0x7fff001fefec = 0x64;
    *(uint8_t*)0x7fff001fefeb = 0x6b;
    *(uint8_t*)0x7fff001fefea = 0x9e;
    *(uint8_t*)0x7fff001fefe9 = 0x5;
    *(uint64_t*)0x7fff001fefe8 = v8180;

    // 0x140d952db: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0xca;
    *(uint8_t*)0x7fff001feff6 = 0x6f;
    *(uint8_t*)0x7fff001feff5 = 0xcb;
    *(uint8_t*)0x7fff001feff4 = 0x88;
    *(uint8_t*)0x7fff001feff3 = 0xd6;
    *(uint8_t*)0x7fff001feff2 = 0x14;
    *(uint8_t*)0x7fff001feff1 = 0xa;
    *(uint64_t*)0x7fff001feff0 = v8245;

    // 0x14041b48a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x14041b48f;

    // 0x14041b497: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x14041b49b;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t521;
    *(uint8_t*)0xeb4b40642f325fd7 = t521;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t522;
    *(uint8_t*)0xeb4b40642f325fd7 = t522;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t523;
    *(uint8_t*)0xeb4b40642f325fd7 = t523;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t524;
    *(uint8_t*)0xeb4b40642f325fd7 = t524;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t525;
    *(uint8_t*)0xeb4b40642f325fd7 = t525;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t526;
    *(uint8_t*)0xeb4b40642f325fd7 = t526;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t527;
    *(uint8_t*)0xeb4b40642f325fd7 = t527;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t528;
    *(uint8_t*)0xeb4b40642f325fd7 = t528;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t529;
    *(uint8_t*)0xeb4b40642f325fd7 = t529;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t530;
    *(uint8_t*)0xeb4b40642f325fd7 = t530;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t531;
    *(uint8_t*)0xeb4b40642f325fd7 = t531;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t532;
    *(uint8_t*)0xeb4b40642f325fd7 = t532;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t533;
    *(uint8_t*)0xeb4b40642f325fd7 = t533;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t534;
    *(uint8_t*)0xeb4b40642f325fd7 = t534;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t535;
    *(uint8_t*)0xeb4b40642f325fd7 = t535;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t536;
    *(uint8_t*)0xeb4b40642f325fd7 = t536;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t537;
    *(uint8_t*)0xeb4b40642f325fd7 = t537;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t538;
    *(uint8_t*)0xeb4b40642f325fd7 = t538;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t539;
    *(uint8_t*)0xeb4b40642f325fd7 = t539;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t540;
    *(uint8_t*)0xeb4b40642f325fd7 = t540;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t541;
    *(uint8_t*)0xeb4b40642f325fd7 = t541;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t542;
    *(uint8_t*)0xeb4b40642f325fd7 = t542;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t543;
    *(uint8_t*)0xeb4b40642f325fd7 = t543;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t544;
    *(uint8_t*)0xeb4b40642f325fd7 = t544;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t545;
    *(uint8_t*)0xeb4b40642f325fd7 = t545;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t546;
    *(uint8_t*)0xeb4b40642f325fd7 = t546;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t547;
    *(uint8_t*)0xeb4b40642f325fd7 = t547;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t548;
    *(uint8_t*)0xeb4b40642f325fd7 = t548;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t549;
    *(uint8_t*)0xeb4b40642f325fd7 = t549;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t550;
    *(uint8_t*)0xeb4b40642f325fd7 = t550;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t551;
    *(uint8_t*)0xeb4b40642f325fd7 = t551;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t552;
    *(uint8_t*)0xeb4b40642f325fd7 = t552;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t553;
    *(uint8_t*)0xeb4b40642f325fd7 = t553;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t554;
    *(uint8_t*)0xeb4b40642f325fd7 = t554;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t555;
    *(uint8_t*)0xeb4b40642f325fd7 = t555;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t556;
    *(uint8_t*)0xeb4b40642f325fd7 = t556;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t557;
    *(uint8_t*)0xeb4b40642f325fd7 = t557;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t558;
    *(uint8_t*)0xeb4b40642f325fd7 = t558;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t559;
    *(uint8_t*)0xeb4b40642f325fd7 = t559;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t560;
    *(uint8_t*)0xeb4b40642f325fd7 = t560;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t561;
    *(uint8_t*)0xeb4b40642f325fd7 = t561;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t562;
    *(uint8_t*)0xeb4b40642f325fd7 = t562;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t563;
    *(uint8_t*)0xeb4b40642f325fd7 = t563;
```
