# Devirtualized pseudocode — chain driver_14042c2cd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042c2cd` |
| seed | `0xb9004e46f3eb999c` |
| insns_emulated | `1155` |
| expected_insns | `943` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1044 |
| raw mem_writes | 1253 |
| stmts after lifting | 2297 |
| constant-only writes before fold | 1213 |
| constant-only writes after fold  | 1213 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 698 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feeb0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2936 + v2057)
    t2 = (v2932 + v2913)
    t3 = (v3017 + v2913)
    t4 = (v3038 + v2913)
    t5 = (v3059 + v2913)
    t6 = (v4242 ^ v4240)
    t7 = (v4244 * v4240)
    t8 = (v4255 >> 0x3c)
    t9 = (v4264 >> 0x20)
   t10 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t11 = (v4282 ^ v4280)
   t12 = (v4284 * v4280)
   t13 = (v4295 >> 0x3c)
   t14 = (v4304 >> 0x20)
   t15 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
   t16 = (v4273 ^ v4251)
   t17 = (v4320 * v4240)
   t18 = (v4313 ^ v4291)
   t19 = (v4331 * v4280)
   t20 = (v4327 ^ v4338)
   t21 = (v4349 + v4342)
   t22 = (v4361 ^ v4359)
   t23 = (v4363 * v4359)
   t24 = (v4374 >> 0x3c)
   t25 = (v4383 >> 0x20)
   t26 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t27 = (v4392 ^ v4370)
   t28 = (v4399 * v4359)
   t29 = (v4406 ^ v4338)
   t30 = (v4417 ^ v4410)
   t31 = (v4428 ^ v4426)
   t32 = (v4430 * v4426)
   t33 = (v4441 >> 0x3c)
   t34 = (v4450 >> 0x20)
   t35 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t36 = (v4459 ^ v4437)
   t37 = (v4466 * v4426)
   t38 = (v4473 ^ v4338)
   t39 = (v4484 ^ v4477)
   t40 = (v4486 | v4419)
   t41 = concat(0x0, ((v4505 == 1) ? 0x1 : 0x0))
   t42 = (v3581 ^ v4509)
   t43 = (v4511 * v4509)
   t44 = (v4522 >> 0x3c)
   t45 = (v4531 >> 0x20)
   t46 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t47 = (v4540 ^ v4518)
   t48 = (v4547 * v4509)
   t49 = (v4554 ^ v4338)
   t50 = concat(0x0, ((v4573 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4579)
   t52 = (v4351 * v4587)
   t53 = (v4910 - v4893)
   t54 = (v4933 + v4893)
   t55 = (v5028 - v5035)
   t56 = (v5051 + v5043)
   t57 = (v5069 ^ v5065)
   t58 = (v5071 * v5065)
   t59 = (v5082 >> 0x3c)
   t60 = (v5091 >> 0x20)
   t61 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t62 = (v5100 ^ v5078)
   t63 = (v5115 * v5065)
   t64 = (v5128 ^ v5126)
   t65 = (v5130 * v5126)
   t66 = (v5141 >> 0x3c)
   t67 = (v5150 >> 0x20)
   t68 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
   t69 = (v5159 ^ v5137)
   t70 = (v5166 * v5126)
   t71 = (v5173 ^ v5122)
   t72 = (v5184 ^ v5177)
   t73 = (v5195 ^ v5193)
   t74 = (v5197 * v5193)
   t75 = (v5208 >> 0x3c)
   t76 = (v5217 >> 0x20)
   t77 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t78 = (v5226 ^ v5204)
   t79 = (v5233 * v5193)
   t80 = (v5240 ^ v5122)
   t81 = (v5253 ^ v5251)
   t82 = (v5255 * v5251)
   t83 = (v5266 >> 0x3c)
   t84 = (v5275 >> 0x20)
   t85 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
   t86 = (v5291 ^ v5244)
   t87 = (v5293 | v5186)
   t88 = (v5284 ^ v5262)
   t89 = (v5307 * v5251)
   t90 = (v5314 ^ v5122)
   t91 = (v5325 ^ v5318)
   t92 = (v5347 - v5107)
   t93 = (v5327 | v5300)
   t94 = concat(0x0, ((v5386 == 1) ? 0x1 : 0x0))
   t95 = (v5394 ^ v5392)
   t96 = (v5396 * v5392)
   t97 = (v5407 >> 0x3c)
   t98 = (v5416 >> 0x20)
   t99 = (v5418 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
  t100 = zext<?>(v5432)
  t101 = (v5425 ^ v5403)
  t102 = (v5442 * v5392)
  t103 = (v5449 ^ v5122)
  t104 = (v5471 - v5107)
  t105 = (v5473 - v5370)
  t106 = (v5493 ^ v5489)
  t107 = (v5495 * v5489)
  t108 = (v5506 >> 0x3c)
  t109 = (v5515 >> 0x20)
  t110 = (v5517 >> (zext<64>(extract<7:0>(v5508)) & 0x3f))
  t111 = (v5531 + v5481)
  t112 = (v5524 ^ v5502)
  t113 = (v5541 * v5489)
  t114 = (v5554 ^ v5552)
  t115 = (v5556 * v5552)
  t116 = (v5567 >> 0x3c)
  t117 = (v5576 >> 0x20)
  t118 = (v5578 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
  t119 = (v5585 ^ v5563)
  t120 = (v5592 * v5552)
  t121 = (v5599 ^ v5548)
  t122 = (v5610 ^ v5603)
  t123 = (v5621 ^ v5619)
  t124 = (v5623 * v5619)
  t125 = (v5634 >> 0x3c)
  t126 = (v5643 >> 0x20)
  t127 = (v5645 >> (zext<64>(extract<7:0>(v5636)) & 0x3f))
  t128 = (v5652 ^ v5630)
  t129 = (v5659 * v5619)
  t130 = (v5666 ^ v5548)
  t131 = (v5677 ^ v5670)
  t132 = (v5533 * v5440)
  t133 = (v5370 + v5686)
  t134 = (v5712 + v5107)
  t135 = (v5722 - v5714)
  t136 = (v5679 | v5612)
  t137 = concat(extract<63:8>(v5612), ((v5754 == 1) ? 0x1 : 0x0))
  t138 = (v5760 ^ v5758)
  t139 = (v5762 * v5758)
  t140 = (v5773 >> 0x3c)
  t141 = (v5782 >> 0x20)
  t142 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
  t143 = concat(extract<63:8>(v5612), 0x0)
  t144 = (v5791 ^ v5769)
  t145 = (v5805 * v5758)
  t146 = (v5812 ^ v5548)
  t147 = concat(0x0, ((v5838 == 1) ? 0x1 : 0x0))
  t148 = (v5846 ^ v5844)
  t149 = (v5848 * v5844)
  t150 = (v5859 >> 0x3c)
  t151 = (v5868 >> 0x20)
  t152 = (v5870 >> (zext<64>(extract<7:0>(v5861)) & 0x3f))
  t153 = (v5877 ^ v5855)
  t154 = (v5893 * v5844)
  t155 = (v5900 ^ v5548)
  t156 = (v5922 - v5107)
  t157 = (v5924 - v5370)
  t158 = (v5932 - v5686)
  t159 = (v5956 + v5948)
  t160 = (v5714 + v3516)
  t161 = (v5982 + v5974)
  t162 = (v6030 - v6028)
  t163 = (v6042 * v6032)
  t164 = (v6044 + v6028)
  t165 = (v6052 - v6059)
  t166 = (v6069 + v6061)
  t167 = (v6059 + v6099)
  t168 = (v6099 + v6044)
  t169 = -(v6111)
  t170 = (v6146 - v6028)
  t171 = (v6130 + v6148)
  t172 = (v6103 + v6164)
  t173 = (v6138 - v6164)
  t174 = (v6184 + v6176)
  t175 = (v6194 * v5440)
  t176 = (v6168 + v6196)
  t177 = (v6176 - v6196)
  t178 = (v6186 - v6196)
  t179 = (v6309 * v6040)
  t180 = concat(extract<63:8>(v5816), 0x1)
  t181 = (v6643 - v6311)
  t182 = (v6645 + v6636)
  t183 = (v6653 + v6671)
  t184 = (v6692 - v6311)
  t185 = (v6694 - v6688)
  t186 = (v6311 + v6716)
  t187 = (v6735 + v6688)
  t188 = (v6762 | v6780)
  t189 = (v6710 * v6782)
  t190 = (v6743 + v6789)
  t191 = (v6803 - v6801)
  t192 = (v6813 + v6805)
  t193 = concat(extract<63:8>(v5816), 0x0)
  t194 = concat(extract<63:8>(v6865), 0x1)
  t195 = concat(extract<63:8>(v6865), 0x0)
  t196 = (v6907 * v6815)
  t197 = (v6918 + v6801)
  t198 = (v6920 + v6914)
  t199 = (v6949 * v6951)
  t200 = (v6957 + v6953)
  t201 = (v6928 - v6959)
  t202 = (v6975 + v6967)
  t203 = (v6989 - v6953)
  t204 = (v6991 - v6985)
  t205 = (v7024 * v6951)
  t206 = (v7030 + v7026)
  t207 = (v7026 - v7042)
  t208 = (v7046 + v7054)
  t209 = (v7083 + v7075)
  t210 = (v7097 | v6951)
  t211 = (v6753 | v7111)
  t212 = (v7127 * v3019)
  t213 = (v7134 + v7138)
  t214 = (v7111 | v7159)
  t215 = (v7161 * v7172)
  t216 = (v7170 + v7180)
  t217 = (v7192 - v7180)
  t218 = (v7172 - v7180)
  t219 = (v7259 - v6953)
  t220 = (v7261 - v6985)
  t221 = (v7269 - v7277)
  t222 = (v7279 * v6762)
  t223 = (v6953 + v7138)
  t224 = (v7291 + v6985)
  t225 = (v7299 + v7277)
  t226 = (v7307 + v7287)
  t227 = (v7336 + v7334)
  t228 = (v7346 - v7338)
  t229 = (v7356 + v7338)
  t230 = (v7417 + v5904)
  t231 = (v7444 * v4580)
  t232 = (v7075 - v7093)
  t233 = (v7458 + v7450)
  t234 = (v7460 * v7159)
  t235 = (v7450 - v7468)
  t236 = (v7054 + v7472)
  t237 = (v7500 + v7492)
  t238 = (v7446 + v3583)
  t239 = (v7514 + v7042)
  t240 = (v7530 + v7093)
  t241 = (v7538 + v7468)
  t242 = (v7570 + v7562)
  t243 = (v7572 + v6009)
  t244 = (v7730 * v7728)
  t245 = (v7736 >> 0x20)
  t246 = (v7745 >> 0x3c)
  t247 = (v7738 >> (zext<64>(extract<7:0>(v7747)) & 0x3f))
  t248 = (v7754 ^ v7732)
  t249 = (v7761 * v7728)
  t250 = (v7768 ^ v7726)
  t251 = concat(extract<63:8>(v7666), 0x0)
  t252 = (v7783 * v7772)
  t253 = (v7789 ^ v7726)
  t254 = (v7791 ^ v7785)
  t255 = (v7805 * v7772)
  t256 = (v7811 - v7807)
  t257 = (v7941 * v7939)
  t258 = (v7947 >> 0x20)
  t259 = (v7956 >> 0x3c)
  t260 = (v7949 >> (zext<64>(extract<7:0>(v7958)) & 0x3f))
  t261 = (v7965 ^ v7943)
  t262 = (v7974 * v7939)
  t263 = (v7981 ^ v7937)
  t264 = (v7972 * v7985)
  t265 = -(v7992)
  t266 = zext<?>(v8008)
  t267 = zext<?>(v8015)
  t268 = (v8032 * v7985)
  t269 = -(v8034)
  t270 = (v8050 * v7985)
  t271 = -(v8052)
  t272 = (v8068 * v7985)
  t273 = (v8074 ^ v7937)
  t274 = (v8076 ^ v8070)
  t275 = (v8106 * v7985)
  t276 = (v8112 - v8108)
  t277 = (v8196 * v8194)
  t278 = (v8202 >> 0x20)
  t279 = (v8211 >> 0x3c)
  t280 = (v8204 >> (zext<64>(extract<7:0>(v8213)) & 0x3f))
  t281 = (v8220 ^ v8198)
  t282 = (v8229 * v8194)
  t283 = (v8236 ^ v8190)
  t284 = (v8261 * v8240)
  t285 = -(v8263)
  t286 = (v8279 * v8240)
  t287 = (v8285 ^ v8190)
  t288 = (v8287 ^ v8281)
  t289 = (v8301 * v8240)
  t290 = (v8307 - v8303)
  t291 = (v8373 * v8371)
  t292 = (v8379 >> 0x20)
  t293 = (v8388 >> 0x3c)
  t294 = (v8381 >> (zext<64>(extract<7:0>(v8390)) & 0x3f))
  t295 = (v8397 ^ v8375)
  t296 = (v8404 * v8371)
  t297 = (v8411 ^ v8369)
  t298 = (v8422 * v8415)
  t299 = (v8428 ^ v8424)
  t300 = (v8437 * v8415)
  t301 = (v8443 ^ v8439)
  t302 = (v8452 * v8415)
  t303 = (v8458 ^ v8454)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v2943)
  t389 = extract<55:48>(v2943)
  t390 = extract<47:40>(v2943)
  t391 = extract<39:32>(v2943)
  t392 = extract<31:24>(v2943)
  t393 = extract<23:16>(v2943)
  t394 = extract<15:8>(v2943)
  t395 = extract<63:56>(v2962)
  t396 = extract<55:48>(v2962)
  t397 = extract<47:40>(v2962)
  t398 = extract<39:32>(v2962)
  t399 = extract<31:24>(v2962)
  t400 = extract<23:16>(v2962)
  t401 = extract<15:8>(v2962)
  t402 = extract<63:56>(v3019)
  t403 = extract<55:48>(v3019)
  t404 = extract<47:40>(v3019)
  t405 = extract<39:32>(v3019)
  t406 = extract<31:24>(v3019)
  t407 = extract<23:16>(v3019)
  t408 = extract<15:8>(v3019)
  t409 = extract<63:56>(v3040)
  t410 = extract<55:48>(v3040)
  t411 = extract<47:40>(v3040)
  t412 = extract<39:32>(v3040)
  t413 = extract<31:24>(v3040)
  t414 = extract<23:16>(v3040)
  t415 = extract<15:8>(v3040)
  t416 = extract<63:56>(v3061)
  t417 = extract<55:48>(v3061)
  t418 = extract<47:40>(v3061)
  t419 = extract<39:32>(v3061)
  t420 = extract<31:24>(v3061)
  t421 = extract<23:16>(v3061)
  t422 = extract<15:8>(v3061)
  t423 = extract<63:56>(v3529)
  t424 = extract<55:48>(v3529)
  t425 = extract<47:40>(v3529)
  t426 = extract<39:32>(v3529)
  t427 = extract<31:24>(v3529)
  t428 = extract<23:16>(v3529)
  t429 = extract<15:8>(v3529)
  t430 = extract<63:56>(v3568)
  t431 = extract<55:48>(v3568)
  t432 = extract<47:40>(v3568)
  t433 = extract<39:32>(v3568)
  t434 = extract<31:24>(v3568)
  t435 = extract<23:16>(v3568)
  t436 = extract<15:8>(v3568)
  t437 = extract<63:56>(v3596)
  t438 = extract<55:48>(v3596)
  t439 = extract<47:40>(v3596)
  t440 = extract<39:32>(v3596)
  t441 = extract<31:24>(v3596)
  t442 = extract<23:16>(v3596)
  t443 = extract<15:8>(v3596)
  t444 = (v4558 - v4565)
  t445 = (extract<31:0>(v4577) & extract<31:0>(v4507))
  t446 = extract<63:56>(v4580)
  t447 = extract<55:48>(v4580)
  t448 = extract<47:40>(v4580)
  t449 = extract<39:32>(v4580)
  t450 = extract<31:24>(v4579)
  t451 = extract<23:16>(v4579)
  t452 = extract<15:8>(v4579)
  t453 = (extract<31:0>(v5390) & 0x1)
  t454 = extract<63:56>(v5453)
  t455 = extract<55:48>(v5453)
  t456 = extract<47:40>(v5453)
  t457 = extract<39:32>(v5453)
  t458 = extract<31:24>(v5453)
  t459 = extract<23:16>(v5453)
  t460 = extract<15:8>(v5453)
  t461 = extract<63:56>(v5440)
  t462 = extract<55:48>(v5440)
  t463 = extract<47:40>(v5440)
  t464 = extract<39:32>(v5440)
  t465 = extract<31:24>(v5432)
  t466 = extract<23:16>(v5432)
  t467 = extract<15:8>(v5432)
  t468 = (v5816 - v5823)
  t469 = extract<63:56>(v5904)
  t470 = extract<55:48>(v5904)
  t471 = extract<47:40>(v5904)
  t472 = extract<39:32>(v5904)
  t473 = extract<31:24>(v5904)
  t474 = extract<23:16>(v5904)
  t475 = extract<15:8>(v5904)
  t476 = extract<63:56>(v6009)
  t477 = extract<55:48>(v6009)
  t478 = extract<47:40>(v6009)
  t479 = extract<39:32>(v6009)
  t480 = extract<31:24>(v6009)
  t481 = extract<23:16>(v6009)
  t482 = extract<15:8>(v6009)
  t483 = extract<63:56>(v6250)
  t484 = extract<55:48>(v6250)
  t485 = extract<47:40>(v6250)
  t486 = extract<39:32>(v6250)
  t487 = extract<31:24>(v6250)
  t488 = extract<23:16>(v6250)
  t489 = extract<15:8>(v6250)
  t490 = extract<63:56>(v6762)
  t491 = extract<55:48>(v6762)
  t492 = extract<47:40>(v6762)
  t493 = extract<39:32>(v6762)
  t494 = extract<63:56>(v6852)
  t495 = extract<55:48>(v6852)
  t496 = extract<47:40>(v6852)
  t497 = extract<39:32>(v6852)
  t498 = extract<31:24>(v6852)
  t499 = extract<23:16>(v6852)
  t500 = extract<15:8>(v6852)
  t501 = extract<63:56>(v6865)
  t502 = extract<55:48>(v6865)
  t503 = extract<47:40>(v6865)
  t504 = extract<39:32>(v6865)
  t505 = extract<31:24>(v6865)
  t506 = extract<23:16>(v6865)
  t507 = extract<15:8>(v6865)
  t508 = extract<63:56>(v6793)
  t509 = extract<55:48>(v6793)
  t510 = extract<47:40>(v6793)
  t511 = extract<39:32>(v6793)
  t512 = extract<31:24>(v6793)
  t513 = extract<23:16>(v6793)
  t514 = extract<15:8>(v6793)
  t515 = extract<63:56>(v6930)
  t516 = extract<55:48>(v6930)
  t517 = extract<47:40>(v6930)
  t518 = extract<39:32>(v6930)
  t519 = extract<31:24>(v6930)
  t520 = extract<23:16>(v6930)
  t521 = extract<15:8>(v6930)
  t522 = extract<63:56>(v7007)
  t523 = extract<55:48>(v7007)
  t524 = extract<47:40>(v7007)
  t525 = extract<39:32>(v7007)
  t526 = extract<31:24>(v7007)
  t527 = extract<23:16>(v7007)
  t528 = extract<15:8>(v7007)
  t529 = extract<63:56>(v7140)
  t530 = extract<55:48>(v7140)
  t531 = extract<47:40>(v7140)
  t532 = extract<39:32>(v7140)
  t533 = extract<31:24>(v7140)
  t534 = extract<23:16>(v7140)
  t535 = extract<15:8>(v7140)
  t536 = extract<63:56>(v7240)
  t537 = extract<55:48>(v7240)
  t538 = extract<47:40>(v7240)
  t539 = extract<39:32>(v7240)
  t540 = extract<31:24>(v7240)
  t541 = extract<23:16>(v7240)
  t542 = extract<15:8>(v7240)
  t543 = extract<63:56>(v7315)
  t544 = extract<55:48>(v7315)
  t545 = extract<47:40>(v7315)
  t546 = extract<39:32>(v7315)
  t547 = extract<31:24>(v7315)
  t548 = extract<23:16>(v7315)
  t549 = extract<15:8>(v7315)
  t550 = extract<63:56>(v7370)
  t551 = extract<55:48>(v7370)
  t552 = extract<47:40>(v7370)
  t553 = extract<39:32>(v7370)
  t554 = extract<31:24>(v7370)
  t555 = extract<23:16>(v7370)
  t556 = extract<15:8>(v7370)
  t557 = extract<63:56>(v7425)
  t558 = extract<55:48>(v7425)
  t559 = extract<47:40>(v7425)
  t560 = extract<39:32>(v7425)
  t561 = extract<31:24>(v7425)
  t562 = extract<23:16>(v7425)
  t563 = extract<15:8>(v7425)
  t564 = extract<63:56>(v7636)
  t565 = extract<55:48>(v7636)
  t566 = extract<47:40>(v7636)
  t567 = extract<39:32>(v7636)
  t568 = extract<31:24>(v7636)
  t569 = extract<23:16>(v7636)
  t570 = extract<15:8>(v7636)
  t571 = extract<63:56>(v7666)
  t572 = extract<55:48>(v7666)
  t573 = extract<47:40>(v7666)
  t574 = extract<39:32>(v7666)
  t575 = extract<31:24>(v7666)
  t576 = extract<23:16>(v7666)
  t577 = extract<15:8>(v7666)
  t578 = extract<63:56>(v7652)
  t579 = extract<55:48>(v7652)
  t580 = extract<47:40>(v7652)
  t581 = extract<39:32>(v7652)
  t582 = extract<31:24>(v7652)
  t583 = extract<23:16>(v7652)
  t584 = extract<15:8>(v7652)
  t585 = extract<63:56>(v7628)
  t586 = extract<55:48>(v7628)
  t587 = extract<47:40>(v7628)
  t588 = extract<39:32>(v7628)
  t589 = extract<31:24>(v7628)
  t590 = extract<23:16>(v7628)
  t591 = extract<15:8>(v7628)
  t592 = extract<63:56>(v7650)
  t593 = extract<55:48>(v7650)
  t594 = extract<47:40>(v7650)
  t595 = extract<39:32>(v7650)
  t596 = extract<31:24>(v7650)
  t597 = extract<23:16>(v7650)
  t598 = extract<15:8>(v7650)
  t599 = extract<63:56>(v7668)
  t600 = extract<55:48>(v7668)
  t601 = extract<47:40>(v7668)
  t602 = extract<39:32>(v7668)
  t603 = extract<31:24>(v7668)
  t604 = extract<23:16>(v7668)
  t605 = extract<15:8>(v7668)
  t606 = extract<63:56>(v7658)
  t607 = extract<55:48>(v7658)
  t608 = extract<47:40>(v7658)
  t609 = extract<39:32>(v7658)
  t610 = extract<31:24>(v7658)
  t611 = extract<23:16>(v7658)
  t612 = extract<15:8>(v7658)
  t613 = (extract<31:0>(v7985) * 0xcdddc476)
  t614 = (v8008 ^ 0xffffffff)
  t615 = (v8015 - 0xe2eaae55)
  t616 = extract<63:56>(v7998)
  t617 = extract<55:48>(v7998)
  t618 = extract<47:40>(v7998)
  t619 = extract<39:32>(v7998)
  t620 = extract<31:24>(v7998)
  t621 = extract<23:16>(v7998)
  t622 = extract<15:8>(v7998)
  t623 = extract<63:56>(v7937)
  t624 = extract<55:48>(v7937)
  t625 = extract<47:40>(v7937)
  t626 = extract<39:32>(v7937)
  t627 = extract<31:24>(v7937)
  t628 = extract<23:16>(v7937)
  t629 = extract<15:8>(v7937)
  t630 = extract<63:56>(v8009)
  t631 = extract<55:48>(v8009)
  t632 = extract<47:40>(v8009)
  t633 = extract<39:32>(v8009)
  t634 = extract<31:24>(v8008)
  t635 = extract<23:16>(v8008)
  t636 = extract<15:8>(v8008)
  t637 = extract<63:56>(v8190)
  t638 = extract<55:48>(v8190)
  t639 = extract<47:40>(v8190)
  t640 = extract<39:32>(v8190)
  t641 = extract<31:24>(v8190)
  t642 = extract<23:16>(v8190)
  t643 = extract<15:8>(v8190)
  t644 = extract<63:56>(v8240)
  t645 = extract<55:48>(v8240)
  t646 = extract<47:40>(v8240)
  t647 = extract<39:32>(v8240)
  t648 = extract<31:24>(v8240)
  t649 = extract<23:16>(v8240)
  t650 = extract<15:8>(v8240)
  t651 = (v8445 & v8430)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a170a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14171a314: mov rbp, rsp
    rbp = v2770;

    // 0x14171a31e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14171a326: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14171a379: imul rcx, rdi
    rcx = v2858;

    // 0x14171a37d: mov r10, rdi
    r10 = v2836;

    // 0x14171a3af: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14171a3c1: add rdx, qword ptr [r12 + 0x120]
    rdx = t1;

    // 0x14171a3d0: add rsi, rdi
    rsi = t2;

    // 0x14171a401: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14171a409: add rsi, rdi
    rsi = t3;

    // 0x14171a413: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14171a41b: add rsi, rdi
    rsi = t4;

    // 0x14171a425: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14171a42d: add rsi, rdi
    rsi = t5;

    // 0x14171a434: imul r9, r10
    r9 = v3009;

    // 0x14171a473: imul rsi, rdi
    rsi = v3152;

    // 0x14171a48a: mov r10, rdi
    r10 = v3181;

    // 0x14171a4bb: add r9, rdi
    r9 = v3239;

    // 0x14171a4c5: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14171a4d2: mov r8, rbx
    r8 = v3270;

    // 0x14171a4d8: mov r14, rbx
    r14 = v3270;

    // 0x14171a4e9: mov rdx, r11
    rdx = v3299;

    // 0x14171a4f7: add rdx, rax
    rdx = v3312;

    // 0x14171a501: mov rdi, rsi
    rdi = v3324;

    // 0x14171a508: add rdi, rdx
    rdi = v3316;

    // 0x14171a528: add r15, r15
    r15 = v3363;

    // 0x14171a535: add rdi, r13
    rdi = v3378;

    // 0x14171a538: mov r10, rdi
    r10 = v3380;

    // 0x14171a53b: sub rdi, r15
    rdi = v3380;

    // 0x14171a556: mov r8, rbx
    r8 = v3270;

    // 0x14171a57b: mov r11, r9
    r11 = v3354;

    // 0x14171a592: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14171a59d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14171a5a6: mov rax, r12
    rax = v2673;

    // 0x14171a5b9: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14171a5c2: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x14171a5ca: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x14171a5d8: mov rax, qword ptr [rax + 0x158]
    rax = v2059;

    // 0x14171a637: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2794;

    // 0x14171a64b: mov rax, rdx
    rax = v3583;

    // 0x14171a664: imul r8, qword ptr [rbp - 0x18]
    r8 = v3762;

    // 0x14171a67e: mov r15, rbx
    r15 = v3270;

    // 0x14171a681: mov rdi, rbx
    rdi = v3270;

    // 0x14171a687: mov rcx, rbx
    rcx = v3270;

    // 0x14171a69c: mov rsi, rbx
    rsi = v3849;

    // 0x14171a6aa: add rsi, r13
    rsi = v3862;

    // 0x14171a6b4: mov r9, rdx
    r9 = v3874;

    // 0x14171a6bb: add r9, rsi
    r9 = v3866;

    // 0x14171a6db: add rax, rax
    rax = v3913;

    // 0x14171a6e8: add r9, r14
    r9 = v3928;

    // 0x14171a6eb: mov r14, r9
    r14 = v3930;

    // 0x14171a6ee: sub r9, rax
    r9 = v3930;

    // 0x14171a718: imul r11, qword ptr [rbp - 0x10]
    r11 = v3801;

    // 0x14171a71d: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3713;

    // 0x14171a738: mov rax, r10
    rax = v3904;

    // 0x14171a796: mov r14, qword ptr [rbp - 0x48]
    r14 = v3181;

    // 0x14171a79e: add rax, rdx
    rax = v4021;

    // 0x14171a7b2: mov rsi, r12
    rsi = v3581;

    // 0x14171a7b5: xor rsi, rdx
    rsi = t6;

    // 0x14171a7b8: imul rsi, rdx
    rsi = t7;

    // 0x14171a7bc: mov rcx, rsi
    rcx = v4251;

    // 0x14171a7bf: shr rcx, 0x3c
    rcx = t8;

    // 0x14171a7c3: mov rax, rsi
    rax = v4251;

    // 0x14171a7c6: shr rax, 0x20
    rax = t9;

    // 0x14171a7ca: shr rax, cl
    rax = t10;

    // 0x14171a7d7: mov r8, r12
    r8 = v3581;

    // 0x14171a7da: xor r8, rdi
    r8 = t11;

    // 0x14171a7dd: imul r8, rdi
    r8 = t12;

    // 0x14171a7e1: mov rcx, r8
    rcx = v4291;

    // 0x14171a7e4: shr rcx, 0x3c
    rcx = t13;

    // 0x14171a7e8: mov r9, r8
    r9 = v4291;

    // 0x14171a7eb: shr r9, 0x20
    r9 = t14;

    // 0x14171a7ef: shr r9, cl
    r9 = t15;

    // 0x14171a7f2: xor rax, rsi
    rax = t16;

    // 0x14171a7f5: imul rax, rdx
    rax = t17;

    // 0x14171a7f9: xor r9, r8
    r9 = t18;

    // 0x14171a7fc: imul r9, rdi
    r9 = t19;

    // 0x14171a800: xor rax, r9
    rax = t20;

    // 0x14171a80d: add rdi, rax
    rdi = t21;

    // 0x14171a81a: mov rdx, r12
    rdx = v3581;

    // 0x14171a81d: xor rdx, rax
    rdx = t22;

    // 0x14171a820: imul rdx, rax
    rdx = t23;

    // 0x14171a824: mov rcx, rdx
    rcx = v4370;

    // 0x14171a827: shr rcx, 0x3c
    rcx = t24;

    // 0x14171a82b: mov rsi, rdx
    rsi = v4370;

    // 0x14171a82e: shr rsi, 0x20
    rsi = t25;

    // 0x14171a832: shr rsi, cl
    rsi = t26;

    // 0x14171a835: xor rsi, rdx
    rsi = t27;

    // 0x14171a838: imul rsi, rax
    rsi = t28;

    // 0x14171a83c: xor rsi, r9
    rsi = t29;

    // 0x14171a849: xor rdx, rsi
    rdx = t30;

    // 0x14171a856: mov rsi, r12
    rsi = v3581;

    // 0x14171a859: xor rsi, rax
    rsi = t31;

    // 0x14171a85c: imul rsi, rax
    rsi = t32;

    // 0x14171a860: mov rcx, rsi
    rcx = v4437;

    // 0x14171a863: shr rcx, 0x3c
    rcx = t33;

    // 0x14171a867: mov r8, rsi
    r8 = v4437;

    // 0x14171a86a: shr r8, 0x20
    r8 = t34;

    // 0x14171a86e: shr r8, cl
    r8 = t35;

    // 0x14171a871: xor r8, rsi
    r8 = t36;

    // 0x14171a874: imul r8, rax
    r8 = t37;

    // 0x14171a878: xor r8, r9
    r8 = t38;

    // 0x14171a885: xor rcx, r8
    rcx = t39;

    // 0x14171a88a: or rcx, rdx
    rcx = t40;

    // 0x14171a88d: sete al
    rax = t41;

    // 0x14171a89a: xor r12, rdx
    r12 = t42;

    // 0x14171a89d: imul r12, rdx
    r12 = t43;

    // 0x14171a8a1: mov rcx, r12
    rcx = v4518;

    // 0x14171a8a4: shr rcx, 0x3c
    rcx = t44;

    // 0x14171a8a8: mov rsi, r12
    rsi = v4518;

    // 0x14171a8ab: shr rsi, 0x20
    rsi = t45;

    // 0x14171a8af: shr rsi, cl
    rsi = t46;

    // 0x14171a8b2: xor rsi, r12
    rsi = t47;

    // 0x14171a8b5: imul rsi, rdx
    rsi = t48;

    // 0x14171a8b9: xor rsi, r9
    rsi = t49;

    // 0x14171a8ce: sete cl
    rcx = t50;

    // 0x14171a8d1: and ecx, eax
    rcx = t51;

    // 0x14171a8d3: mov r11, rcx
    r11 = v4580;

    // 0x14171a8e4: mov r15, qword ptr [rbp - 0x38]
    r15 = v3555;

    // 0x14171a8e8: mov rsi, r15
    rsi = v4602;

    // 0x14171a8f2: mov rcx, rsi
    rcx = v4613;

    // 0x14171a8f9: mov rax, rsi
    rax = v4613;

    // 0x14171a910: mov r9, r15
    r9 = v4602;

    // 0x14171a91a: mov rcx, r9
    rcx = v4660;

    // 0x14171a921: mov rsi, r9
    rsi = v4660;

    // 0x14171a943: mov r8, r15
    r8 = v4602;

    // 0x14171a94d: mov rcx, r8
    rcx = v4722;

    // 0x14171a954: mov r9, r8
    r9 = v4722;

    // 0x14171a96b: mov r10, rcx
    r10 = v4753;

    // 0x14171a98c: mov rbx, rcx
    rbx = v4793;

    // 0x14171a9a0: mov rsi, r15
    rsi = v4602;

    // 0x14171a9aa: mov rcx, rsi
    rcx = v4824;

    // 0x14171a9b1: mov r8, rsi
    r8 = v4824;

    // 0x14171a9d2: mov rdx, rcx
    rdx = v4873;

    // 0x14171a9dc: imul rdi, r11
    rdi = t52;

    // 0x14171a9e0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2836;

    // 0x14171a9e6: mov r11, qword ptr [rbp - 0x20]
    r11 = v2794;

    // 0x14171a9f7: sub r9, rdi
    r9 = t53;

    // 0x14171aa01: imul r9, rcx
    r9 = v4912;

    // 0x14171aa05: mov rcx, rbx
    rcx = v4800;

    // 0x14171aa18: mov r8, rcx
    r8 = v4957;

    // 0x14171aa29: mov rsi, r15
    rsi = v4602;

    // 0x14171aa33: mov rcx, rsi
    rcx = v4988;

    // 0x14171aa36: mov r10, rsi
    r10 = v4988;

    // 0x14171aa4e: add r9, rdi
    r9 = t54;

    // 0x14171aa51: sub rsi, r9
    rsi = t55;

    // 0x14171aa5e: add r15, rsi
    r15 = t56;

    // 0x14171aa6f: mov r13, qword ptr [rbp - 0x58]
    r13 = v3568;

    // 0x14171aa73: mov rsi, r13
    rsi = v5067;

    // 0x14171aa76: xor rsi, rdx
    rsi = t57;

    // 0x14171aa79: imul rsi, rdx
    rsi = t58;

    // 0x14171aa7d: mov rcx, rsi
    rcx = v5078;

    // 0x14171aa80: shr rcx, 0x3c
    rcx = t59;

    // 0x14171aa84: mov rax, rsi
    rax = v5078;

    // 0x14171aa87: shr rax, 0x20
    rax = t60;

    // 0x14171aa8b: shr rax, cl
    rax = t61;

    // 0x14171aa8e: add r15, r9
    r15 = v5035;

    // 0x14171aa91: xor rax, rsi
    rax = t62;

    // 0x14171aa94: imul rax, rdx
    rax = t63;

    // 0x14171aaa2: mov rsi, r13
    rsi = v5067;

    // 0x14171aaa5: xor rsi, rdx
    rsi = t64;

    // 0x14171aaa8: imul rsi, rdx
    rsi = t65;

    // 0x14171aaac: mov rcx, rsi
    rcx = v5137;

    // 0x14171aaaf: shr rcx, 0x3c
    rcx = t66;

    // 0x14171aab3: mov r8, rsi
    r8 = v5137;

    // 0x14171aab6: shr r8, 0x20
    r8 = t67;

    // 0x14171aaba: shr r8, cl
    r8 = t68;

    // 0x14171aabd: xor r8, rsi
    r8 = t69;

    // 0x14171aac0: imul r8, rdx
    r8 = t70;

    // 0x14171aac4: xor r8, rax
    r8 = t71;

    // 0x14171aad1: xor rdx, r8
    rdx = t72;

    // 0x14171aade: mov r9, r13
    r9 = v5067;

    // 0x14171aae1: xor r9, r8
    r9 = t73;

    // 0x14171aae4: imul r9, r8
    r9 = t74;

    // 0x14171aae8: mov rcx, r9
    rcx = v5204;

    // 0x14171aaeb: shr rcx, 0x3c
    rcx = t75;

    // 0x14171aaef: mov rsi, r9
    rsi = v5204;

    // 0x14171aaf2: shr rsi, 0x20
    rsi = t76;

    // 0x14171aaf6: shr rsi, cl
    rsi = t77;

    // 0x14171aaf9: xor rsi, r9
    rsi = t78;

    // 0x14171aafc: imul rsi, r8
    rsi = t79;

    // 0x14171ab00: xor rsi, rax
    rsi = t80;

    // 0x14171ab0d: mov r9, r13
    r9 = v5067;

    // 0x14171ab10: xor r9, r8
    r9 = t81;

    // 0x14171ab13: imul r9, r8
    r9 = t82;

    // 0x14171ab17: mov rcx, r9
    rcx = v5262;

    // 0x14171ab1a: shr rcx, 0x3c
    rcx = t83;

    // 0x14171ab1e: mov r10, r9
    r10 = v5262;

    // 0x14171ab21: shr r10, 0x20
    r10 = t84;

    // 0x14171ab25: shr r10, cl
    r10 = t85;

    // 0x14171ab32: xor rcx, rsi
    rcx = t86;

    // 0x14171ab35: or rcx, rdx
    rcx = t87;

    // 0x14171ab38: xor r10, r9
    r10 = t88;

    // 0x14171ab3b: imul r10, r8
    r10 = t89;

    // 0x14171ab3f: xor r10, rax
    r10 = t90;

    // 0x14171ab4c: xor rdx, r10
    rdx = t91;

    // 0x14171ab4f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3112;

    // 0x14171ab58: mov r12, r11
    r12 = v4901;

    // 0x14171ab65: sub rsi, r15
    rsi = t92;

    // 0x14171ab70: imul rsi, r8
    rsi = v5349;

    // 0x14171ab77: or rdx, rcx
    rdx = t93;

    // 0x14171ab7a: sete r8b
    r8 = t94;

    // 0x14171ab7e: mov r9, r8
    r9 = v5388;

    // 0x14171ab8b: mov r8, r13
    r8 = v5067;

    // 0x14171ab8e: xor r8, rdx
    r8 = t95;

    // 0x14171ab91: imul r8, rdx
    r8 = t96;

    // 0x14171ab95: mov rcx, r8
    rcx = v5403;

    // 0x14171ab98: shr rcx, 0x3c
    rcx = t97;

    // 0x14171ab9c: mov r10, r8
    r10 = v5403;

    // 0x14171ab9f: shr r10, 0x20
    r10 = t98;

    // 0x14171aba3: shr r10, cl
    r10 = t99;

    // 0x14171aba6: and r9d, edi
    r9 = t100;

    // 0x14171aba9: mov r13, r9
    r13 = v5433;

    // 0x14171abac: xor r10, r8
    r10 = t101;

    // 0x14171abaf: imul r10, rdx
    r10 = t102;

    // 0x14171abb3: xor r10, rax
    r10 = t103;

    // 0x14171abbd: mov r8, r10
    r8 = v5453;

    // 0x14171abc0: sub r8, r15
    r8 = t104;

    // 0x14171abc3: sub r8, rsi
    r8 = t105;

    // 0x14171abd0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3596;

    // 0x14171abd4: mov r10, rdi
    r10 = v5491;

    // 0x14171abd7: xor r10, r9
    r10 = t106;

    // 0x14171abda: imul r10, r9
    r10 = t107;

    // 0x14171abde: mov rcx, r10
    rcx = v5502;

    // 0x14171abe1: shr rcx, 0x3c
    rcx = t108;

    // 0x14171abe5: mov rax, r10
    rax = v5502;

    // 0x14171abe8: shr rax, 0x20
    rax = t109;

    // 0x14171abec: shr rax, cl
    rax = t110;

    // 0x14171abf9: add rdx, r8
    rdx = t111;

    // 0x14171abfc: xor rax, r10
    rax = t112;

    // 0x14171abff: imul rax, r9
    rax = t113;

    // 0x14171ac0d: mov r9, rdi
    r9 = v5491;

    // 0x14171ac10: xor r9, r8
    r9 = t114;

    // 0x14171ac13: imul r9, r8
    r9 = t115;

    // 0x14171ac17: mov rcx, r9
    rcx = v5563;

    // 0x14171ac1a: shr rcx, 0x3c
    rcx = t116;

    // 0x14171ac1e: mov r10, r9
    r10 = v5563;

    // 0x14171ac21: shr r10, 0x20
    r10 = t117;

    // 0x14171ac25: shr r10, cl
    r10 = t118;

    // 0x14171ac28: xor r10, r9
    r10 = t119;

    // 0x14171ac2b: imul r10, r8
    r10 = t120;

    // 0x14171ac2f: xor r10, rax
    r10 = t121;

    // 0x14171ac3c: xor r8, r10
    r8 = t122;

    // 0x14171ac49: mov r10, rdi
    r10 = v5491;

    // 0x14171ac4c: xor r10, r9
    r10 = t123;

    // 0x14171ac4f: imul r10, r9
    r10 = t124;

    // 0x14171ac53: mov rcx, r10
    rcx = v5630;

    // 0x14171ac56: shr rcx, 0x3c
    rcx = t125;

    // 0x14171ac5a: mov r11, r10
    r11 = v5630;

    // 0x14171ac5d: shr r11, 0x20
    r11 = t126;

    // 0x14171ac61: shr r11, cl
    r11 = t127;

    // 0x14171ac64: xor r11, r10
    r11 = t128;

    // 0x14171ac67: imul r11, r9
    r11 = t129;

    // 0x14171ac6b: xor r11, rax
    r11 = t130;

    // 0x14171ac78: xor rcx, r11
    rcx = t131;

    // 0x14171ac7b: imul rdx, r13
    rdx = t132;

    // 0x14171ac86: mov rbx, r14
    rbx = v4215;

    // 0x14171ac8c: lea r9, [rsi + rdx]
    r9 = t133;

    // 0x14171ac90: add r9, r15
    r9 = t134;

    // 0x14171ac9d: sub r14, r9
    r14 = t135;

    // 0x14171acac: or rcx, r8
    rcx = t136;

    // 0x14171acaf: sete r8b
    r8 = t137;

    // 0x14171acbd: mov r11, rdi
    r11 = v5491;

    // 0x14171acc0: xor r11, r10
    r11 = t138;

    // 0x14171acc3: imul r11, r10
    r11 = t139;

    // 0x14171acc7: mov rcx, r11
    rcx = v5769;

    // 0x14171acca: shr rcx, 0x3c
    rcx = t140;

    // 0x14171acce: mov r12, r11
    r12 = v5769;

    // 0x14171acd1: shr r12, 0x20
    r12 = t141;

    // 0x14171acd5: shr r12, cl
    r12 = t142;

    // 0x14171acd8: and r8b, bl
    r8 = t143;

    // 0x14171acdb: xor r12, r11
    r12 = t144;

    // 0x14171acde: imul r12, r10
    r12 = t145;

    // 0x14171ace2: xor r12, rax
    r12 = t146;

    // 0x14171acf5: sete r10b
    r10 = t147;

    // 0x14171acf9: mov rbx, r10
    rbx = v5840;

    // 0x14171ad06: mov r10, rdi
    r10 = v5491;

    // 0x14171ad09: xor r10, r11
    r10 = t148;

    // 0x14171ad0c: imul r10, r11
    r10 = t149;

    // 0x14171ad10: mov rcx, r10
    rcx = v5855;

    // 0x14171ad13: shr rcx, 0x3c
    rcx = t150;

    // 0x14171ad17: mov rdi, r10
    rdi = v5855;

    // 0x14171ad1a: shr rdi, 0x20
    rdi = t151;

    // 0x14171ad1e: shr rdi, cl
    rdi = t152;

    // 0x14171ad27: xor rdi, r10
    rdi = t153;

    // 0x14171ad2a: imul rdi, r11
    rdi = t154;

    // 0x14171ad2e: xor rdi, rax
    rdi = t155;

    // 0x14171ad35: mov rax, rdi
    rax = v5904;

    // 0x14171ad38: sub rax, r15
    rax = t156;

    // 0x14171ad3b: sub rax, rsi
    rax = t157;

    // 0x14171ad3e: sub rax, rdx
    rax = t158;

    // 0x14171ad41: sub rax, r14
    rax = v5940;

    // 0x14171ad4e: add rcx, rax
    rcx = t159;

    // 0x14171ad51: add r9, qword ptr [rbp - 0x90]
    r9 = t160;

    // 0x14171ad58: add r9, r14
    r9 = v5966;

    // 0x14171ad65: add rax, r9
    rax = t161;

    // 0x14171ad6c: mov r8, rbx
    r8 = v5886;

    // 0x14171ad73: add rax, rcx
    rax = v5984;

    // 0x14171ad7a: mov r9, qword ptr [rbp - 0x58]
    r9 = v3568;

    // 0x14171ad7e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3529;

    // 0x14171ad82: sub rdi, r9
    rdi = t162;

    // 0x14171ad85: mov r14, qword ptr [rbp - 0x50]
    r14 = v4580;

    // 0x14171ad89: mov rcx, r14
    rcx = v6040;

    // 0x14171ad8c: imul rcx, rdi
    rcx = t163;

    // 0x14171ad9a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2794;

    // 0x14171ada1: lea rax, [rcx + r9]
    rax = t164;

    // 0x14171ada5: sub rsi, rax
    rsi = t165;

    // 0x14171adb2: add rdx, rsi
    rdx = t166;

    // 0x14171adb5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4957;

    // 0x14171adb9: or rsi, qword ptr [rbp - 0x80]
    rsi = v4920;

    // 0x14171adc4: imul rdx, rsi
    rdx = v6071;

    // 0x14171adc8: add rax, rdx
    rax = t167;

    // 0x14171adcb: add rdx, rcx
    rdx = t168;

    // 0x14171ade8: neg rdx
    rdx = t169;

    // 0x14171adeb: mov rcx, rdx
    rcx = v6138;

    // 0x14171adee: sub rcx, r9
    rcx = t170;

    // 0x14171adf1: add rsi, rcx
    rsi = t171;

    // 0x14171adf4: imul rsi, qword ptr [rbp - 0x38]
    rsi = v6156;

    // 0x14171adf9: add rax, rsi
    rax = t172;

    // 0x14171adfc: sub rdx, rsi
    rdx = t173;

    // 0x14171adff: mov rsi, rdi
    rsi = v6032;

    // 0x14171ae02: add rsi, rdx
    rsi = t174;

    // 0x14171ae05: mov rcx, rsi
    rcx = v6186;

    // 0x14171ae08: imul rcx, r13
    rcx = t175;

    // 0x14171ae0c: add rax, rcx
    rax = t176;

    // 0x14171ae0f: sub rdx, rcx
    rdx = t177;

    // 0x14171ae12: sub rsi, rcx
    rsi = t178;

    // 0x14171ae15: mov r10, qword ptr [rbp - 0x68]
    r10 = v5732;

    // 0x14171ae1d: add rax, rdx
    rax = v6200;

    // 0x14171ae20: sub rsi, rdx
    rsi = v6216;

    // 0x14171ae27: add rsi, rax
    rsi = v6230;

    // 0x14171ae2e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3270;

    // 0x14171ae32: mov rax, rdx
    rax = v6269;

    // 0x14171ae62: add rdx, rcx
    rdx = v6282;

    // 0x14171ae65: mov r11, qword ptr [rbp - 0x40]
    r11 = v2962;

    // 0x14171ae69: imul r11, r14
    r11 = t179;

    // 0x14171ae94: mov r9, rdx
    r9 = v6301;

    // 0x14171aea1: mov r13, rdx
    r13 = v6301;

    // 0x14171aeca: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3251;

    // 0x14171aed1: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4221;

    // 0x14171aef4: mov r8, rdx
    r8 = v6301;

    // 0x14171af1d: sete r12b
    r12 = t180;

    // 0x14171af3f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2913;

    // 0x14171af46: sub rdx, r11
    rdx = t181;

    // 0x14171af49: add rdx, rcx
    rdx = t182;

    // 0x14171af55: add rdx, rax
    rdx = t183;

    // 0x14171af58: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6081;

    // 0x14171af5f: imul rdx, r14
    rdx = v6678;

    // 0x14171af63: mov rax, qword ptr [rbp - 0x40]
    rax = v2962;

    // 0x14171af67: sub rax, r11
    rax = t184;

    // 0x14171af6a: sub rax, rdx
    rax = t185;

    // 0x14171af6d: mov rcx, rax
    rcx = v6702;

    // 0x14171af7a: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2893;

    // 0x14171af88: add r11, rax
    r11 = t186;

    // 0x14171af8b: add r11, rdx
    r11 = t187;

    // 0x14171af8e: mov r8, qword ptr [rbp - 0x70]
    r8 = v5440;

    // 0x14171af92: or r8, r10
    r8 = v6751;

    // 0x14171af95: mov rax, r8
    rax = v6753;

    // 0x14171af98: or rax, qword ptr [rbp - 0x30]
    rax = v6760;

    // 0x14171afa0: mov r13, qword ptr [rbp - 0x38]
    r13 = v5357;

    // 0x14171afa4: or rax, r13
    rax = t188;

    // 0x14171afa7: imul rcx, rax
    rcx = t189;

    // 0x14171afab: add r11, rcx
    r11 = t190;

    // 0x14171afae: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2943;

    // 0x14171afb5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3568;

    // 0x14171afb9: sub rdx, rbx
    rdx = t191;

    // 0x14171afc6: add rcx, rdx
    rcx = t192;

    // 0x14171afc9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4873;

    // 0x14171afda: mov r12b, byte ptr [rbp - 1]
    r12 = t193;

    // 0x14171afe8: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2673;

    // 0x14171afef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6009;

    // 0x14171aff6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6250;

    // 0x14171b002: setne dl
    rdx = t194;

    // 0x14171b005: or dl, r12b
    rdx = t194;

    // 0x14171b008: and dl, sil
    rdx = t195;

    // 0x14171b00e: or rdx, rax
    rdx = v6782;

    // 0x14171b011: imul rdx, rcx
    rdx = t196;

    // 0x14171b01f: add rax, rbx
    rax = t197;

    // 0x14171b022: mov rcx, rbx
    rcx = v6801;

    // 0x14171b025: add rax, rdx
    rax = t198;

    // 0x14171b02c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3040;

    // 0x14171b033: mov r9, qword ptr [rbp - 0x50]
    r9 = v4580;

    // 0x14171b037: imul rsi, r9
    rsi = t199;

    // 0x14171b03b: mov rax, rdi
    rax = v6714;

    // 0x14171b03e: add rax, rsi
    rax = t200;

    // 0x14171b041: sub rcx, rax
    rcx = t201;

    // 0x14171b04e: add r11, rcx
    r11 = t202;

    // 0x14171b051: imul r11, r14
    r11 = v6977;

    // 0x14171b055: mov rax, qword ptr [rbp - 0x60]
    rax = v3061;

    // 0x14171b059: sub rax, rsi
    rax = t203;

    // 0x14171b05c: sub rax, r11
    rax = t204;

    // 0x14171b05f: imul rax, r13
    rax = v6999;

    // 0x14171b067: mov r12, r13
    r12 = v6780;

    // 0x14171b074: imul rcx, r9
    rcx = t205;

    // 0x14171b082: add r14, rcx
    r14 = t206;

    // 0x14171b085: mov rax, qword ptr [rbp - 0x80]
    rax = v4920;

    // 0x14171b089: imul r14, rax
    r14 = v7032;

    // 0x14171b08d: sub rcx, r14
    rcx = t207;

    // 0x14171b09a: lea rdi, [rcx + r10]
    rdi = t208;

    // 0x14171b09e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4957;

    // 0x14171b0aa: sub rcx, rdi
    rcx = v7046;

    // 0x14171b0b7: add r13, rcx
    r13 = t209;

    // 0x14171b0ba: imul r13, r12
    r13 = v7085;

    // 0x14171b0c1: or r12, r9
    r12 = t210;

    // 0x14171b0c4: or r12, rdx
    r12 = v7104;

    // 0x14171b0c7: or r8, r12
    r8 = t211;

    // 0x14171b0ca: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5886;

    // 0x14171b0ce: or r8, rdi
    r8 = v7118;

    // 0x14171b0d1: imul r8, qword ptr [rbp - 0x108]
    r8 = t212;

    // 0x14171b0d9: mov r9, qword ptr [rbp - 0x40]
    r9 = v6716;

    // 0x14171b0dd: add r8, r9
    r8 = t213;

    // 0x14171b0e7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5440;

    // 0x14171b0eb: or r12, rbx
    r12 = t214;

    // 0x14171b0ee: mov r8, qword ptr [rbp - 0x78]
    r8 = v3270;

    // 0x14171b0f2: mov rax, qword ptr [rbp - 0x88]
    rax = v3713;

    // 0x14171b0fc: imul r12, r8
    r12 = t215;

    // 0x14171b100: add rax, r12
    rax = t216;

    // 0x14171b103: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4180;

    // 0x14171b10a: sub rdx, r12
    rdx = t217;

    // 0x14171b10d: sub r8, r12
    r8 = t218;

    // 0x14171b110: mov r12, rdx
    r12 = v7194;

    // 0x14171b113: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5732;

    // 0x14171b11b: add rax, r12
    rax = v7184;

    // 0x14171b11e: sub r8, r12
    r8 = v7202;

    // 0x14171b121: mov r12, rdi
    r12 = v7125;

    // 0x14171b128: add r8, rax
    r8 = v7218;

    // 0x14171b132: mov r8, qword ptr [rbp - 0x98]
    r8 = v3040;

    // 0x14171b139: sub r8, rsi
    r8 = t219;

    // 0x14171b13c: sub r8, r11
    r8 = t220;

    // 0x14171b13f: mov rax, qword ptr [rbp - 0x60]
    rax = v7007;

    // 0x14171b143: sub r8, rax
    r8 = t221;

    // 0x14171b146: imul r8, qword ptr [rbp - 0x20]
    r8 = t222;

    // 0x14171b14b: add rsi, r9
    rsi = t223;

    // 0x14171b14e: add rsi, r11
    rsi = t224;

    // 0x14171b151: add rsi, rax
    rsi = t225;

    // 0x14171b154: add rsi, r8
    rsi = t226;

    // 0x14171b15e: mov r8, qword ptr [rbp - 0x90]
    r8 = v3516;

    // 0x14171b165: mov rax, qword ptr [rbp - 0xb0]
    rax = v5453;

    // 0x14171b16c: add rax, r8
    rax = t227;

    // 0x14171b179: sub rsi, rax
    rsi = t228;

    // 0x14171b186: add rdi, rax
    rdi = t229;

    // 0x14171b18d: add rdi, rsi
    rdi = v7358;

    // 0x14171b1c6: add rsi, qword ptr [rbp - 0x48]
    rsi = t230;

    // 0x14171b1db: imul rsi, qword ptr [rbp - 0x50]
    rsi = t231;

    // 0x14171b1e0: sub rcx, r13
    rcx = t232;

    // 0x14171b1ed: add rdi, rcx
    rdi = t233;

    // 0x14171b1f0: imul rdi, rbx
    rdi = t234;

    // 0x14171b1f4: sub rcx, rdi
    rcx = t235;

    // 0x14171b1f7: add r10, rcx
    r10 = t236;

    // 0x14171b1fe: sub rcx, r10
    rcx = v7472;

    // 0x14171b20b: add r8, rcx
    r8 = t237;

    // 0x14171b212: add rsi, qword ptr [rbp - 0x100]
    rsi = t238;

    // 0x14171b219: add rsi, r14
    rsi = t239;

    // 0x14171b21c: add rsi, qword ptr [rbp - 0x28]
    rsi = v7522;

    // 0x14171b220: add rsi, r13
    rsi = t240;

    // 0x14171b223: add rsi, rdi
    rsi = t241;

    // 0x14171b226: add rsi, r10
    rsi = v7546;

    // 0x14171b229: add rsi, r8
    rsi = v7554;

    // 0x14171b236: add rax, rsi
    rax = t242;

    // 0x14171b239: add rax, qword ptr [rbp - 0x10]
    rax = t243;

    // 0x14171b23d: mov r12, r15
    r12 = v6850;

    // 0x14171b247: pop rbp
    rbp = v2057;

    // 0x140476a76: mov rsp, r12
    rsp = v7588;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6865;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6793;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6930;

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
    r9 = v7140;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7240;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v7315;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14018a68a: mov rax, rcx
    rax = v7616;

    // 0x14018a697: mov r9, rcx
    r9 = v7616;

    // 0x14018a69a: imul r9, r8
    r9 = t244;

    // 0x14018a69e: mov r10, r9
    r10 = v7732;

    // 0x14018a6a1: shr r10, 0x20
    r10 = t245;

    // 0x14018a6a5: mov rcx, r9
    rcx = v7732;

    // 0x14018a6a8: shr rcx, 0x3c
    rcx = t246;

    // 0x14018a6ac: shr r10, cl
    r10 = t247;

    // 0x14018a6af: xor r10, r9
    r10 = t248;

    // 0x14018a6b2: imul r10, r8
    r10 = t249;

    // 0x14018a6b6: xor r10, rax
    r10 = t250;

    // 0x14018a6b9: mov bl, byte ptr [rdx + 8]
    rbx = t251;

    // 0x14018a6cf: imul rdx, r10
    rdx = t252;

    // 0x14018a6dd: xor rcx, rax
    rcx = t253;

    // 0x14018a6e0: xor rcx, rdx
    rcx = t254;

    // 0x14018a6ed: imul rax, r10
    rax = t255;

    // 0x14018a6f8: sub rdx, rax
    rdx = t256;

    // 0x1400bd968: mov rsi, rcx
    rsi = v7798;

    // 0x1400bd975: mov rdx, rcx
    rdx = v7798;

    // 0x1400bd978: imul rdx, rax
    rdx = t257;

    // 0x1400bd97c: mov r15, rdx
    r15 = v7943;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t258;

    // 0x1400bd983: mov rcx, rdx
    rcx = v7943;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t259;

    // 0x1400bd98a: shr r15, cl
    r15 = t260;

    // 0x1400bd997: xor r15, rdx
    r15 = t261;

    // 0x1400bd99a: imul r15, rax
    r15 = t262;

    // 0x1400bd99e: xor r15, rsi
    r15 = t263;

    // 0x1400bd9a1: imul r14, r15
    r14 = t264;

    // 0x1400bd9ac: neg r14
    r14 = t265;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t266;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t266;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t267;

    // 0x1400bd9d4: imul rax, r15
    rax = t268;

    // 0x1400bd9df: neg rax
    rax = t269;

    // 0x1400bd9f0: imul rax, r15
    rax = t270;

    // 0x1400bd9fb: neg rax
    rax = t271;

    // 0x1400bda0c: imul rax, r15
    rax = t272;

    // 0x1400bda1a: xor r8, rsi
    r8 = t273;

    // 0x1400bda1d: xor r8, rax
    r8 = t274;

    // 0x1400bda3b: imul rax, r15
    rax = t275;

    // 0x1400bda46: sub r10, rax
    r10 = t276;

    // 0x14014ff78: mov rsi, r8
    rsi = v8083;

    // 0x14014ff7b: mov rax, rcx
    rax = v8099;

    // 0x14014ff88: mov r10, rsi
    r10 = v8190;

    // 0x14014ff8b: imul r10, r8
    r10 = t277;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8198;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t278;

    // 0x14014ff96: mov rcx, r10
    rcx = v8198;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t279;

    // 0x14014ff9d: shr rbx, cl
    rbx = t280;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8066;

    // 0x14014ffa3: xor rbx, r10
    rbx = t281;

    // 0x14014ffa6: imul rbx, r8
    rbx = t282;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t283;

    // 0x14014ffb1: or rax, r9
    rax = v8092;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t284;

    // 0x14014ffc9: neg rcx
    rcx = t285;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t286;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t287;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t288;

    // 0x14014fff8: imul rdx, rbx
    rdx = t289;

    // 0x140150003: sub r9, rdx
    r9 = t290;

    // 0x140150006: mov rdx, rax
    rdx = v8254;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feeb0;

    // 0x140097d91: mov r9, rdx
    r9 = v8317;

    // 0x140097d94: mov rax, rcx
    rax = v8294;

    // 0x140097da1: mov r10, rcx
    r10 = v8294;

    // 0x140097da4: imul r10, rdx
    r10 = t291;

    // 0x140097da8: mov rsi, r10
    rsi = v8375;

    // 0x140097dab: shr rsi, 0x20
    rsi = t292;

    // 0x140097daf: mov rcx, r10
    rcx = v8375;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t293;

    // 0x140097db6: shr rsi, cl
    rsi = t294;

    // 0x140097db9: xor rsi, r10
    rsi = t295;

    // 0x140097dbc: imul rsi, rdx
    rsi = t296;

    // 0x140097dc0: xor rsi, rax
    rsi = t297;

    // 0x140097dcd: imul rax, rsi
    rax = t298;

    // 0x140097ddb: xor rcx, rax
    rcx = t299;

    // 0x140097de8: imul rax, rsi
    rax = t300;

    // 0x140097df6: xor r11, rax
    r11 = t301;

    // 0x140097e03: imul rax, rsi
    rax = t302;

    // 0x140097e11: xor rsi, rax
    rsi = t303;

    // 0x140097e14: mov r10, rcx
    r10 = v8430;

    // 0x140097e1c: mov rax, r10
    rax = v8467;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x14042c2e4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a171b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a172c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14171a313: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14171a345: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x91e49f7183008ea1;

    // 0x14171a348: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14171a358: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x91e49f7183008ea2;

    // 0x14171a380: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2836;

    // 0x14171a394: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xb8;
    *(uint8_t*)0x7fff001fed46 = 0xb7;
    *(uint8_t*)0x7fff001fed45 = 0x98;
    *(uint8_t*)0x7fff001fed44 = 0x3a;
    *(uint8_t*)0x7fff001fed43 = 0x13;
    *(uint8_t*)0x7fff001fed42 = 0x7a;
    *(uint8_t*)0x7fff001fed41 = 0x1f;
    *(uint64_t*)0x7fff001fed40 = v2893;

    // 0x14171a3a8: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x8f;
    *(uint8_t*)0x7fff001fed4e = 0x4;
    *(uint8_t*)0x7fff001fed4d = 0xdd;
    *(uint8_t*)0x7fff001fed4c = 0xfb;
    *(uint8_t*)0x7fff001fed4b = 0x2d;
    *(uint8_t*)0x7fff001fed4a = 0x55;
    *(uint8_t*)0x7fff001fed49 = 0xc9;
    *(uint64_t*)0x7fff001fed48 = v2913;

    // 0x14171a3c9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t388;
    *(uint8_t*)0x7fff001fed3e = t389;
    *(uint8_t*)0x7fff001fed3d = t390;
    *(uint8_t*)0x7fff001fed3c = t391;
    *(uint8_t*)0x7fff001fed3b = t392;
    *(uint8_t*)0x7fff001fed3a = t393;
    *(uint8_t*)0x7fff001fed39 = t394;
    *(uint64_t*)0x7fff001fed38 = v2943;

    // 0x14171a3d3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t395;
    *(uint8_t*)0x7fff001fedf6 = t396;
    *(uint8_t*)0x7fff001fedf5 = t397;
    *(uint8_t*)0x7fff001fedf4 = t398;
    *(uint8_t*)0x7fff001fedf3 = t399;
    *(uint8_t*)0x7fff001fedf2 = t400;
    *(uint8_t*)0x7fff001fedf1 = t401;
    *(uint64_t*)0x7fff001fedf0 = v2962;

    // 0x14171a40c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t402;
    *(uint8_t*)0x7fff001fed2e = t403;
    *(uint8_t*)0x7fff001fed2d = t404;
    *(uint8_t*)0x7fff001fed2c = t405;
    *(uint8_t*)0x7fff001fed2b = t406;
    *(uint8_t*)0x7fff001fed2a = t407;
    *(uint8_t*)0x7fff001fed29 = t408;
    *(uint64_t*)0x7fff001fed28 = v3019;

    // 0x14171a41e: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t409;
    *(uint8_t*)0x7fff001fed9e = t410;
    *(uint8_t*)0x7fff001fed9d = t411;
    *(uint8_t*)0x7fff001fed9c = t412;
    *(uint8_t*)0x7fff001fed9b = t413;
    *(uint8_t*)0x7fff001fed9a = t414;
    *(uint8_t*)0x7fff001fed99 = t415;
    *(uint64_t*)0x7fff001fed98 = v3040;

    // 0x14171a430: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t416;
    *(uint8_t*)0x7fff001fedd6 = t417;
    *(uint8_t*)0x7fff001fedd5 = t418;
    *(uint8_t*)0x7fff001fedd4 = t419;
    *(uint8_t*)0x7fff001fedd3 = t420;
    *(uint8_t*)0x7fff001fedd2 = t421;
    *(uint8_t*)0x7fff001fedd1 = t422;
    *(uint64_t*)0x7fff001fedd0 = v3061;

    // 0x14171a444: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14171a448: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xe23f4db4f877770;

    // 0x14171a44f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3112;

    // 0x14171a483: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe6058c879523c526;

    // 0x14171a48d: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3181;

    // 0x14171a4be: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x47;
    *(uint8_t*)0x7fff001fed66 = 0x5d;
    *(uint8_t*)0x7fff001fed65 = 0x7a;
    *(uint8_t*)0x7fff001fed64 = 0x7b;
    *(uint8_t*)0x7fff001fed63 = 0x14;
    *(uint8_t*)0x7fff001fed62 = 0xd9;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v3251;

    // 0x14171a585: cmp rax, rdx
    *(bytes<0>*)<sym> = v3312;

    // 0x14171a58c: cmp r9, rdx
    *(bytes<0>*)<sym> = v3354;

    // 0x14171a596: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x8d;
    *(uint8_t*)0x7fff001feda6 = 0x11;
    *(uint8_t*)0x7fff001feda5 = 0x12;
    *(uint8_t*)0x7fff001feda4 = 0x81;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0xa9;
    *(uint8_t*)0x7fff001feda1 = 0x6d;
    *(uint64_t*)0x7fff001feda0 = v3516;

    // 0x14171a5a2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t423;
    *(uint8_t*)0x7fff001fee0e = t424;
    *(uint8_t*)0x7fff001fee0d = t425;
    *(uint8_t*)0x7fff001fee0c = t426;
    *(uint8_t*)0x7fff001fee0b = t427;
    *(uint8_t*)0x7fff001fee0a = t428;
    *(uint8_t*)0x7fff001fee09 = t429;
    *(uint64_t*)0x7fff001fee08 = v3529;

    // 0x14171a5a9: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x14171a5b5: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3555;

    // 0x14171a5be: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t430;
    *(uint8_t*)0x7fff001fedde = t431;
    *(uint8_t*)0x7fff001feddd = t432;
    *(uint8_t*)0x7fff001feddc = t433;
    *(uint8_t*)0x7fff001feddb = t434;
    *(uint8_t*)0x7fff001fedda = t435;
    *(uint8_t*)0x7fff001fedd9 = t436;
    *(uint64_t*)0x7fff001fedd8 = v3568;

    // 0x14171a5d1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3583;

    // 0x14171a5df: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t437;
    *(uint8_t*)0x7fff001fee06 = t438;
    *(uint8_t*)0x7fff001fee05 = t439;
    *(uint8_t*)0x7fff001fee04 = t440;
    *(uint8_t*)0x7fff001fee03 = t441;
    *(uint8_t*)0x7fff001fee02 = t442;
    *(uint8_t*)0x7fff001fee01 = t443;
    *(uint64_t*)0x7fff001fee00 = v3596;

    // 0x14171a5ed: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3555;

    // 0x14171a609: cmp r10, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171a612: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171a626: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x13;
    *(uint8_t*)0x7fff001fedae = 0xd7;
    *(uint8_t*)0x7fff001fedad = 0x55;
    *(uint8_t*)0x7fff001fedac = 0x1e;
    *(uint8_t*)0x7fff001fedab = 0x38;
    *(uint8_t*)0x7fff001fedaa = 0xd2;
    *(uint8_t*)0x7fff001feda9 = 0x42;
    *(uint64_t*)0x7fff001feda8 = v3713;

    // 0x14171a68a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3270;

    // 0x14171a741: cmp r13, rsi
    *(bytes<0>*)<sym> = v3862;

    // 0x14171a747: cmp r10, rsi
    *(bytes<0>*)<sym> = v3904;

    // 0x14171a76c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171a774: cmp r14, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171a789: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xf9;
    *(uint8_t*)0x7fff001fed5e = 0x98;
    *(uint8_t*)0x7fff001fed5d = 0x75;
    *(uint8_t*)0x7fff001fed5c = 0x89;
    *(uint8_t*)0x7fff001fed5b = 0x4b;
    *(uint8_t*)0x7fff001fed5a = 0xf2;
    *(uint8_t*)0x7fff001fed59 = 0xdc;
    *(uint64_t*)0x7fff001fed58 = v4180;

    // 0x14171a7a1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x18;
    *(uint8_t*)0x7fff001fed69 = 0xa6;
    *(uint64_t*)0x7fff001fed68 = v4221;

    // 0x14171a8c6: cmp rsi, rcx
    *(bytes<0>*)<sym> = t444;

    // 0x14171a8d1: and ecx, eax
    *(bytes<0>*)<sym> = t445;

    // 0x14171a8d6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t446;
    *(uint8_t*)0x7fff001fede6 = t447;
    *(uint8_t*)0x7fff001fede5 = t448;
    *(uint8_t*)0x7fff001fede4 = t449;
    *(uint8_t*)0x7fff001fede3 = t450;
    *(uint8_t*)0x7fff001fede2 = t451;
    *(uint8_t*)0x7fff001fede1 = t452;
    *(uint64_t*)0x7fff001fede0 = v4580;

    // 0x14171a96e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xee;
    *(uint8_t*)0x7fff001fed7e = 0x98;
    *(uint8_t*)0x7fff001fed7d = 0x3;
    *(uint8_t*)0x7fff001fed7c = 0x20;
    *(uint8_t*)0x7fff001fed7b = 0xb3;
    *(uint8_t*)0x7fff001fed7a = 0x95;
    *(uint8_t*)0x7fff001fed79 = 0x8;
    *(uint64_t*)0x7fff001fed78 = v4753;

    // 0x14171a98f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x15;
    *(uint8_t*)0x7fff001fed76 = 0xa6;
    *(uint8_t*)0x7fff001fed75 = 0x79;
    *(uint8_t*)0x7fff001fed74 = 0x25;
    *(uint8_t*)0x7fff001fed73 = 0xf6;
    *(uint8_t*)0x7fff001fed72 = 0x7d;
    *(uint8_t*)0x7fff001fed71 = 0x5e;
    *(uint64_t*)0x7fff001fed70 = v4793;

    // 0x14171a9d5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x8d;
    *(uint8_t*)0x7fff001fed8e = 0x6d;
    *(uint8_t*)0x7fff001fed8d = 0x2f;
    *(uint8_t*)0x7fff001fed8c = 0x14;
    *(uint8_t*)0x7fff001fed8b = 0xea;
    *(uint8_t*)0x7fff001fed8a = 0xd8;
    *(uint8_t*)0x7fff001fed89 = 0x1d;
    *(uint64_t*)0x7fff001fed88 = v4873;

    // 0x14171a9fd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4920;

    // 0x14171aa1b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4957;

    // 0x14171ab6c: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5357;

    // 0x14171aba6: and r9d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x14171abb6: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t454;
    *(uint8_t*)0x7fff001fed86 = t455;
    *(uint8_t*)0x7fff001fed85 = t456;
    *(uint8_t*)0x7fff001fed84 = t457;
    *(uint8_t*)0x7fff001fed83 = t458;
    *(uint8_t*)0x7fff001fed82 = t459;
    *(uint8_t*)0x7fff001fed81 = t460;
    *(uint64_t*)0x7fff001fed80 = v5453;

    // 0x14171ac7f: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t461;
    *(uint8_t*)0x7fff001fedc6 = t462;
    *(uint8_t*)0x7fff001fedc5 = t463;
    *(uint8_t*)0x7fff001fedc4 = t464;
    *(uint8_t*)0x7fff001fedc3 = t465;
    *(uint8_t*)0x7fff001fedc2 = t466;
    *(uint8_t*)0x7fff001fedc1 = t467;
    *(uint64_t*)0x7fff001fedc0 = v5440;

    // 0x14171aca4: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5732;

    // 0x14171acf2: cmp r12, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x14171ad31: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t469;
    *(uint8_t*)0x7fff001fedee = t470;
    *(uint8_t*)0x7fff001feded = t471;
    *(uint8_t*)0x7fff001fedec = t472;
    *(uint8_t*)0x7fff001fedeb = t473;
    *(uint8_t*)0x7fff001fedea = t474;
    *(uint8_t*)0x7fff001fede9 = t475;
    *(uint64_t*)0x7fff001fede8 = v5904;

    // 0x14171ad6f: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5886;

    // 0x14171ad76: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee26 = t477;
    *(uint8_t*)0x7fff001fee25 = t478;
    *(uint8_t*)0x7fff001fee24 = t479;
    *(uint8_t*)0x7fff001fee23 = t480;
    *(uint8_t*)0x7fff001fee22 = t481;
    *(uint8_t*)0x7fff001fee21 = t482;
    *(uint64_t*)0x7fff001fee20 = v6009;

    // 0x14171adbd: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6081;

    // 0x14171ae2a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t483;
    *(uint8_t*)0x7fff001fee0e = t484;
    *(uint8_t*)0x7fff001fee0d = t485;
    *(uint8_t*)0x7fff001fee0c = t486;
    *(uint8_t*)0x7fff001fee0b = t487;
    *(uint8_t*)0x7fff001fee0a = t488;
    *(uint8_t*)0x7fff001fee09 = t489;
    *(uint64_t*)0x7fff001fee08 = v6250;

    // 0x14171aeb1: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171aeb6: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x2efe44c;

    // 0x14171aed8: mov qword ptr [rax + r8], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x18;
    *(uint8_t*)0x7fff001ff009 = 0xa6;
    *(uint64_t*)0x7fff001ff008 = v6456;

    // 0x14171af0a: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171af16: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171af2c: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x6144b5f;

    // 0x14171af84: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x70;
    *(uint8_t*)0x7fff001fedf6 = 0xfb;
    *(uint8_t*)0x7fff001fedf5 = 0x22;
    *(uint8_t*)0x7fff001fedf4 = 0x4;
    *(uint8_t*)0x7fff001fedf3 = 0xd2;
    *(uint8_t*)0x7fff001fedf2 = 0xaa;
    *(uint8_t*)0x7fff001fedf1 = 0x36;
    *(uint64_t*)0x7fff001fedf0 = v6716;

    // 0x14171af9c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t490;
    *(uint8_t*)0x7fff001fee16 = t491;
    *(uint8_t*)0x7fff001fee15 = t492;
    *(uint8_t*)0x7fff001fee14 = t493;
    *(uint8_t*)0x7fff001fee13 = t465;
    *(uint8_t*)0x7fff001fee12 = t466;
    *(uint8_t*)0x7fff001fee11 = t467;
    *(uint64_t*)0x7fff001fee10 = v6762;

    // 0x14171aff3: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = t494;
    *(uint8_t*)0x7fff001fee46 = t495;
    *(uint8_t*)0x7fff001fee45 = t496;
    *(uint8_t*)0x7fff001fee44 = t497;
    *(uint8_t*)0x7fff001fee43 = t498;
    *(uint8_t*)0x7fff001fee42 = t499;
    *(uint8_t*)0x7fff001fee41 = t500;
    *(uint64_t*)0x7fff001fee40 = v6852;

    // 0x14171affa: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
    *(uint64_t*)0x7fff001fee48 = v6865;

    // 0x14171affe: mov qword ptr [r15 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t508;
    *(uint8_t*)0x7fff001fee76 = t509;
    *(uint8_t*)0x7fff001fee75 = t510;
    *(uint8_t*)0x7fff001fee74 = t511;
    *(uint8_t*)0x7fff001fee73 = t512;
    *(uint8_t*)0x7fff001fee72 = t513;
    *(uint8_t*)0x7fff001fee71 = t514;
    *(uint64_t*)0x7fff001fee70 = v6793;

    // 0x14171b028: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
    *(uint64_t*)0x7fff001fee90 = v6930;

    // 0x14171b063: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t522;
    *(uint8_t*)0x7fff001fedd6 = t523;
    *(uint8_t*)0x7fff001fedd5 = t524;
    *(uint8_t*)0x7fff001fedd4 = t525;
    *(uint8_t*)0x7fff001fedd3 = t526;
    *(uint8_t*)0x7fff001fedd2 = t527;
    *(uint8_t*)0x7fff001fedd1 = t528;
    *(uint64_t*)0x7fff001fedd0 = v7007;

    // 0x14171b0a6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7060;

    // 0x14171b0e0: mov qword ptr [r15 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v7140;

    // 0x14171b12b: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t536;
    *(uint8_t*)0x7fff001fef36 = t537;
    *(uint8_t*)0x7fff001fef35 = t538;
    *(uint8_t*)0x7fff001fef34 = t539;
    *(uint8_t*)0x7fff001fef33 = t540;
    *(uint8_t*)0x7fff001fef32 = t541;
    *(uint8_t*)0x7fff001fef31 = t542;
    *(uint64_t*)0x7fff001fef30 = v7240;

    // 0x14171b157: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t543;
    *(uint8_t*)0x7fff001fefb6 = t544;
    *(uint8_t*)0x7fff001fefb5 = t545;
    *(uint8_t*)0x7fff001fefb4 = t546;
    *(uint8_t*)0x7fff001fefb3 = t547;
    *(uint8_t*)0x7fff001fefb2 = t548;
    *(uint8_t*)0x7fff001fefb1 = t549;
    *(uint64_t*)0x7fff001fefb0 = v7315;

    // 0x14171b190: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t550;
    *(uint8_t*)0x7fff001fefde = t551;
    *(uint8_t*)0x7fff001fefdd = t552;
    *(uint8_t*)0x7fff001fefdc = t553;
    *(uint8_t*)0x7fff001fefdb = t554;
    *(uint8_t*)0x7fff001fefda = t555;
    *(uint8_t*)0x7fff001fefd9 = t556;
    *(uint64_t*)0x7fff001fefd8 = v7370;

    // 0x14171b1a1: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x53;
    *(uint8_t*)0x7fff001fefe6 = 0x1d;
    *(uint8_t*)0x7fff001fefe5 = 0xd0;
    *(uint8_t*)0x7fff001fefe4 = 0xd1;
    *(uint8_t*)0x7fff001fefe3 = 0xad;
    *(uint8_t*)0x7fff001fefe2 = 0xc2;
    *(uint8_t*)0x7fff001fefe1 = 0x97;
    *(uint64_t*)0x7fff001fefe0 = v7389;

    // 0x14171b1b2: mov qword ptr [r15 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7402;

    // 0x14171b1ca: mov qword ptr [r15 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = t557;
    *(uint8_t*)0x7fff001feff6 = t558;
    *(uint8_t*)0x7fff001feff5 = t559;
    *(uint8_t*)0x7fff001feff4 = t560;
    *(uint8_t*)0x7fff001feff3 = t561;
    *(uint8_t*)0x7fff001feff2 = t562;
    *(uint8_t*)0x7fff001feff1 = t563;
    *(uint64_t*)0x7fff001feff0 = v7425;

    // 0x140476a79: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x6a;
    *(uint64_t*)0x7fff001fee38 = 0x140476a7e;

    // 0x140476a86: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x6a;
    *(uint64_t*)0x7fff001feff8 = 0x140476a8a;

    // 0x14018a684: push rsi
    *(uint8_t*)0x7fff001feff7 = t564;
    *(uint8_t*)0x7fff001feff6 = t565;
    *(uint8_t*)0x7fff001feff5 = t566;
    *(uint8_t*)0x7fff001feff4 = t567;
    *(uint8_t*)0x7fff001feff3 = t568;
    *(uint8_t*)0x7fff001feff2 = t569;
    *(uint8_t*)0x7fff001feff1 = t570;
    *(uint64_t*)0x7fff001feff0 = v7636;

    // 0x14018a685: push rbx
    *(uint8_t*)0x7fff001fefef = t571;
    *(uint8_t*)0x7fff001fefee = t572;
    *(uint8_t*)0x7fff001fefed = t573;
    *(uint8_t*)0x7fff001fefec = t574;
    *(uint8_t*)0x7fff001fefeb = t575;
    *(uint8_t*)0x7fff001fefea = t576;
    *(uint8_t*)0x7fff001fefe9 = t577;
    *(uint64_t*)0x7fff001fefe8 = v7666;

    // 0x14018a6fb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x18;
    *(uint8_t*)0x7fff001fefb9 = 0xa6;
    *(uint64_t*)0x7fff001fefb8 = 0x14018a6fd;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
    *(uint64_t*)0x7fff001fefb0 = v7652;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fefaf = t585;
    *(uint8_t*)0x7fff001fefae = t586;
    *(uint8_t*)0x7fff001fefad = t587;
    *(uint8_t*)0x7fff001fefac = t588;
    *(uint8_t*)0x7fff001fefab = t589;
    *(uint8_t*)0x7fff001fefaa = t590;
    *(uint8_t*)0x7fff001fefa9 = t591;
    *(uint64_t*)0x7fff001fefa8 = v7628;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fefa7 = t592;
    *(uint8_t*)0x7fff001fefa6 = t593;
    *(uint8_t*)0x7fff001fefa5 = t594;
    *(uint8_t*)0x7fff001fefa4 = t595;
    *(uint8_t*)0x7fff001fefa3 = t596;
    *(uint8_t*)0x7fff001fefa2 = t597;
    *(uint8_t*)0x7fff001fefa1 = t598;
    *(uint64_t*)0x7fff001fefa0 = v7650;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v7626;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7781;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef8f = t599;
    *(uint8_t*)0x7fff001fef8e = t600;
    *(uint8_t*)0x7fff001fef8d = t601;
    *(uint8_t*)0x7fff001fef8c = t602;
    *(uint8_t*)0x7fff001fef8b = t603;
    *(uint8_t*)0x7fff001fef8a = t604;
    *(uint8_t*)0x7fff001fef89 = t605;
    *(uint64_t*)0x7fff001fef88 = v7668;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef87 = t606;
    *(uint8_t*)0x7fff001fef86 = t607;
    *(uint8_t*)0x7fff001fef85 = t608;
    *(uint8_t*)0x7fff001fef84 = t609;
    *(uint8_t*)0x7fff001fef83 = t610;
    *(uint8_t*)0x7fff001fef82 = t611;
    *(uint8_t*)0x7fff001fef81 = t612;
    *(uint64_t*)0x7fff001fef80 = v7658;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef7f = t571;
    *(uint8_t*)0x7fff001fef7e = t572;
    *(uint8_t*)0x7fff001fef7d = t573;
    *(uint8_t*)0x7fff001fef7c = t574;
    *(uint8_t*)0x7fff001fef7b = t575;
    *(uint8_t*)0x7fff001fef7a = t576;
    *(uint8_t*)0x7fff001fef79 = t577;
    *(uint64_t*)0x7fff001fef78 = v7779;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t613;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t614;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t615;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0xb;
    *(uint8_t*)0x7fff001fef19 = 0xda;
    *(uint64_t*)0x7fff001fef18 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef17 = t616;
    *(uint8_t*)0x7fff001fef16 = t617;
    *(uint8_t*)0x7fff001fef15 = t618;
    *(uint8_t*)0x7fff001fef14 = t619;
    *(uint8_t*)0x7fff001fef13 = t620;
    *(uint8_t*)0x7fff001fef12 = t621;
    *(uint8_t*)0x7fff001fef11 = t622;
    *(uint64_t*)0x7fff001fef10 = v7998;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef0f = t623;
    *(uint8_t*)0x7fff001fef0e = t624;
    *(uint8_t*)0x7fff001fef0d = t625;
    *(uint8_t*)0x7fff001fef0c = t626;
    *(uint8_t*)0x7fff001fef0b = t627;
    *(uint8_t*)0x7fff001fef0a = t628;
    *(uint8_t*)0x7fff001fef09 = t629;
    *(uint64_t*)0x7fff001fef08 = v7937;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef07 = t599;
    *(uint8_t*)0x7fff001fef06 = t600;
    *(uint8_t*)0x7fff001fef05 = t601;
    *(uint8_t*)0x7fff001fef04 = t602;
    *(uint8_t*)0x7fff001fef03 = t603;
    *(uint8_t*)0x7fff001fef02 = t604;
    *(uint8_t*)0x7fff001fef01 = t605;
    *(uint64_t*)0x7fff001fef00 = v7668;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeff = t630;
    *(uint8_t*)0x7fff001feefe = t631;
    *(uint8_t*)0x7fff001feefd = t632;
    *(uint8_t*)0x7fff001feefc = t633;
    *(uint8_t*)0x7fff001feefb = t634;
    *(uint8_t*)0x7fff001feefa = t635;
    *(uint8_t*)0x7fff001feef9 = t636;
    *(uint64_t*)0x7fff001feef8 = v8009;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feec7 = t637;
    *(uint8_t*)0x7fff001feec6 = t638;
    *(uint8_t*)0x7fff001feec5 = t639;
    *(uint8_t*)0x7fff001feec4 = t640;
    *(uint8_t*)0x7fff001feec3 = t641;
    *(uint8_t*)0x7fff001feec2 = t642;
    *(uint8_t*)0x7fff001feec1 = t643;
    *(uint64_t*)0x7fff001feec0 = v8190;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8227;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feeb7 = t644;
    *(uint8_t*)0x7fff001feeb6 = t645;
    *(uint8_t*)0x7fff001feeb5 = t646;
    *(uint8_t*)0x7fff001feeb4 = t647;
    *(uint8_t*)0x7fff001feeb3 = t648;
    *(uint8_t*)0x7fff001feeb2 = t649;
    *(uint8_t*)0x7fff001feeb1 = t650;
    *(uint64_t*)0x7fff001feeb0 = v8240;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t651;
```
