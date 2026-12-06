# Devirtualized pseudocode — chain driver_140493b50

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140493b50` |
| seed | `0xa21d3612b20e5ec6` |
| insns_emulated | `4000` |
| expected_insns | `1039` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048e5f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1039 |
| raw mem_writes | 6923 |
| stmts after lifting | 2360 |
| constant-only writes before fold | 1318 |
| constant-only writes after fold  | 1318 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 790 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.89 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048e61
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3897)
    t2 = zext<?>(v3931)
    t3 = zext<?>(v3950)
    t4 = (v4742 ^ v4740)
    t5 = (v4744 * v4740)
    t6 = (v4755 >> 0x3c)
    t7 = (v4764 >> 0x20)
    t8 = (v4766 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
    t9 = (v4773 ^ v4751)
   t10 = (v4813 * v4740)
   t11 = (v4826 ^ v4824)
   t12 = (v4828 * v4824)
   t13 = (v4839 >> 0x3c)
   t14 = (v4848 >> 0x20)
   t15 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t16 = (v4857 ^ v4835)
   t17 = (v4864 * v4824)
   t18 = (v4820 ^ v4871)
   t19 = (v4884 ^ v4882)
   t20 = (v4886 * v4882)
   t21 = (v4897 >> 0x3c)
   t22 = (v4906 >> 0x20)
   t23 = (v4908 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
   t24 = (v4922 ^ v4875)
   t25 = (v4915 ^ v4893)
   t26 = (v4931 * v4882)
   t27 = (v4938 ^ v4871)
   t28 = (v4949 ^ v4942)
   t29 = (v4951 | v4924)
   t30 = (v4967 ^ v4965)
   t31 = (v4982 * v4965)
   t32 = (v4993 >> 0x3c)
   t33 = (v5002 >> 0x20)
   t34 = (v5004 >> (zext<64>(extract<7:0>(v4995)) & 0x3f))
   t35 = (v5011 ^ v4989)
   t36 = (v5018 * v4965)
   t37 = (v5025 ^ v4871)
   t38 = (v5036 ^ v5029)
   t39 = (v5038 | v4958)
   t40 = concat(0x0, ((v5094 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5100)
   t42 = (v5123 ^ v5121)
   t43 = (v5125 * v5121)
   t44 = (v5136 >> 0x3c)
   t45 = (v5145 >> 0x20)
   t46 = (v5147 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
   t47 = (v5154 ^ v5132)
   t48 = (v5161 * v5121)
   t49 = (v5168 ^ v4871)
   t50 = (v5198 - v5190)
   t51 = (v5208 + v5200)
   t52 = (v5210 * v5108)
   t53 = (v5218 + v5190)
   t54 = (v5345 - v5262)
   t55 = (v5672 - v5262)
   t56 = (v5674 - v5372)
   t57 = (v5743 + v5695)
   t58 = (v5830 + v5262)
   t59 = (v5840 - v5832)
   t60 = (v6132 - v5262)
   t61 = (v6139 - v5372)
   t62 = (v6171 + v6163)
   t63 = (v5832 + v4562)
   t64 = (v6189 + v6201)
   t65 = zext<?>(v6232)
   t66 = zext<?>(v6235)
   t67 = zext<?>(v6243)
   t68 = zext<?>(v6254)
   t69 = zext<?>(v6259)
   t70 = zext<?>(v6267)
   t71 = zext<?>(v6276)
   t72 = zext<?>(v6285)
   t73 = zext<?>(v6294)
   t74 = (v6302 >> 0x16)
   t75 = (v6311 >> 0x15)
   t76 = zext<?>(v6320)
   t77 = concat(0x0, ((v6337 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, (((~(v6354) & ~(v6358)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v6362)
   t80 = zext<?>(v6373)
   t81 = zext<?>(v6378)
   t82 = zext<?>(v6386)
   t83 = zext<?>(v6395)
   t84 = zext<?>(v6404)
   t85 = (v6396 << 0x16)
   t86 = (v6295 | v6412)
   t87 = (v6426 >> 0x2c)
   t88 = (v6230 >> 0x2b)
   t89 = zext<?>(v6442)
   t90 = concat(0x0, ((v6462 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v6466)
   t92 = concat(0x0, ((v6483 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6491)
   t94 = zext<?>(v6499)
   t95 = zext<?>(v6508)
   t96 = concat(0x0, ((v6529 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v6533)
   t98 = concat(0x0, (((~(v6550) & ~(v6554)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6575)
  t100 = zext<?>(v6583)
  t101 = zext<?>(v6591)
  t102 = zext<?>(v6600)
  t103 = (v6609 & v6419)
  t104 = zext<?>(v6618)
  t105 = (v6619 << 0x2c)
  t106 = (v6611 | v6627)
  t107 = (v6641 - v6634)
  t108 = -(v6634)
  t109 = (v6696 + v6702)
  t110 = (v6688 - v6702)
  t111 = (v6680 - v6702)
  t112 = (v6730 * v6732)
  t113 = (v6706 + v6734)
  t114 = (v6722 - v6734)
  t115 = (v6714 - v6734)
  t116 = (v6803 * v6732)
  t117 = (v6793 - v6811)
  t118 = (v6834 + v6826)
  t119 = (v6826 - v6846)
  t120 = (v6869 + v6861)
  t121 = (v6904 + v6896)
  t122 = (v6939 + v6931)
  t123 = (v6738 + v6975)
  t124 = (v6987 - v6975)
  t125 = (v6746 - v6975)
  t126 = (v7074 - v7067)
  t127 = (v7084 + v7076)
  t128 = (v7086 - v7161)
  t129 = (v7171 * v6732)
  t130 = (v7202 - v7173)
  t131 = (v7218 + v7210)
  t132 = (v7163 - v7173)
  t133 = (v7265 - v7261)
  t134 = (v7253 - v7173)
  t135 = (v7287 - v7261)
  t136 = (v7311 + v7303)
  t137 = (v7321 + v7173)
  t138 = (v7329 + v7261)
  t139 = (v7353 + v7345)
  t140 = (v7395 - v7388)
  t141 = (v7405 + v7397)
  t142 = concat(extract<63:8>(v7173), 0x0)
  t143 = concat(extract<63:8>(v7173), 0x3a)
  t144 = (v7471 * v7407)
  t145 = (v7388 + v7478)
  t146 = (v7417 - v7482)
  t147 = (v7498 + v7490)
  t148 = (v7407 - v7508)
  t149 = (v7512 - v7478)
  t150 = (v7426 - v7482)
  t151 = (v7532 - v7508)
  t152 = (v7556 + v7548)
  t153 = (v7508 + v7482)
  t154 = (v7582 + v7574)
  t155 = (v7739 | v7469)
  t156 = (v7776 - v7778)
  t157 = (v7780 * v7769)
  t158 = (v7788 + v7778)
  t159 = (v7811 - v7435)
  t160 = (v7821 + v7813)
  t161 = (v7823 - v7869)
  t162 = (v7885 * v7469)
  t163 = (v7899 - v7887)
  t164 = (v7915 + v7907)
  t165 = (v7877 - v7887)
  t166 = (v7929 - v7925)
  t167 = (v7959 - v7887)
  t168 = (v7967 - v7925)
  t169 = (v7993 + v7991)
  t170 = (v8007 + v7887)
  t171 = (v8015 + v7925)
  t172 = (v8039 + v8031)
  t173 = (v8070 - v8068)
  t174 = (v8080 + v8072)
  t175 = (v8068 + v4562)
  t176 = (v8104 + v8102)
  t177 = (v8133 + v6811)
  t178 = (v8141 + v6846)
  t179 = (v8181 + v8173)
  t180 = (v8183 + v6211)
  t181 = (v8434 * v8432)
  t182 = (v8440 >> 0x20)
  t183 = (v8449 >> 0x3c)
  t184 = (v8442 >> (zext<64>(extract<7:0>(v8451)) & 0x3f))
  t185 = (v8458 ^ v8436)
  t186 = (v8465 * v8432)
  t187 = (v8472 ^ v8426)
  t188 = (v8483 * v8476)
  t189 = (v8489 ^ v8485)
  t190 = (v8491 * v8424)
  t191 = (v8502 * v8476)
  t192 = -(v8504)
  t193 = (v8520 * v8476)
  t194 = -(v8522)
  t195 = (v8538 * v8476)
  t196 = (v8544 ^ v8426)
  t197 = (v8546 ^ v8540)
  t198 = (v8428 * v8476)
  t199 = (v8580 - v8576)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<31:0>(v2059)
  t285 = (0x60c5b3e0 - v3897)
  t286 = (v3931 + 0x87d3a02)
  t287 = extract<63:56>(v4575)
  t288 = extract<55:48>(v4575)
  t289 = extract<47:40>(v4575)
  t290 = extract<39:32>(v4575)
  t291 = extract<31:24>(v4575)
  t292 = extract<23:16>(v4575)
  t293 = extract<15:8>(v4575)
  t294 = extract<63:56>(v4588)
  t295 = extract<55:48>(v4588)
  t296 = extract<47:40>(v4588)
  t297 = extract<39:32>(v4588)
  t298 = extract<31:24>(v4588)
  t299 = extract<23:16>(v4588)
  t300 = extract<15:8>(v4588)
  t301 = extract<63:56>(v4603)
  t302 = extract<55:48>(v4603)
  t303 = extract<47:40>(v4603)
  t304 = extract<39:32>(v4603)
  t305 = extract<31:24>(v4603)
  t306 = extract<23:16>(v4603)
  t307 = extract<15:8>(v4603)
  t308 = extract<63:56>(v4618)
  t309 = extract<55:48>(v4618)
  t310 = extract<47:40>(v4618)
  t311 = extract<39:32>(v4618)
  t312 = extract<31:24>(v4618)
  t313 = extract<23:16>(v4618)
  t314 = extract<15:8>(v4618)
  t315 = extract<63:56>(v4631)
  t316 = extract<55:48>(v4631)
  t317 = extract<47:40>(v4631)
  t318 = extract<39:32>(v4631)
  t319 = extract<31:24>(v4631)
  t320 = extract<23:16>(v4631)
  t321 = extract<15:8>(v4631)
  t322 = extract<63:56>(v4616)
  t323 = extract<55:48>(v4616)
  t324 = extract<47:40>(v4616)
  t325 = extract<39:32>(v4616)
  t326 = extract<31:24>(v4616)
  t327 = extract<23:16>(v4616)
  t328 = extract<15:8>(v4616)
  t329 = extract<63:56>(v4601)
  t330 = extract<55:48>(v4601)
  t331 = extract<47:40>(v4601)
  t332 = extract<39:32>(v4601)
  t333 = extract<31:24>(v4601)
  t334 = extract<23:16>(v4601)
  t335 = extract<15:8>(v4601)
  t336 = (extract<31:0>(v5098) & 0x1)
  t337 = extract<63:56>(v5101)
  t338 = extract<55:48>(v5101)
  t339 = extract<47:40>(v5101)
  t340 = extract<39:32>(v5101)
  t341 = extract<31:24>(v5100)
  t342 = extract<23:16>(v5100)
  t343 = extract<15:8>(v5100)
  t344 = extract<63:56>(v5172)
  t345 = extract<55:48>(v5172)
  t346 = extract<47:40>(v5172)
  t347 = extract<39:32>(v5172)
  t348 = extract<31:24>(v5172)
  t349 = extract<23:16>(v5172)
  t350 = extract<15:8>(v5172)
  t351 = extract<63:56>(v5372)
  t352 = extract<55:48>(v5372)
  t353 = extract<47:40>(v5372)
  t354 = extract<39:32>(v5372)
  t355 = extract<31:24>(v5372)
  t356 = extract<23:16>(v5372)
  t357 = extract<15:8>(v5372)
  t358 = extract<7:0>(v2059)
  t359 = extract<63:56>(v6211)
  t360 = extract<55:48>(v6211)
  t361 = extract<47:40>(v6211)
  t362 = extract<39:32>(v6211)
  t363 = extract<31:24>(v6211)
  t364 = extract<23:16>(v6211)
  t365 = extract<15:8>(v6211)
  t366 = extract<31:0>(v6230)
  t367 = (v6232 & 0x11b2ac)
  t368 = (v6235 + v6235)
  t369 = extract<31:0>((v6230 + v6252))
  t370 = (v6254 & 0x3fffff)
  t371 = -(v6243)
  t372 = (v6267 + extract<31:0>(v6230))
  t373 = (v6276 + 0x31b2ac)
  t374 = (v6285 & 0x3fffff)
  t375 = (extract<31:0>(v6313) & 0x2f6b97)
  t376 = (v6259 - 0x31b2ac)
  t377 = (v6294 - v6259)
  t378 = (extract<31:0>(v6304) + extract<31:0>(v6343))
  t379 = extract<31:0>((v6363 + v6371))
  t380 = (v6373 & 0x3fffff)
  t381 = (v6373 - v6320)
  t382 = (v6386 - extract<31:0>(v6360))
  t383 = (0x3fffff & v6395)
  t384 = (extract<31:0>(v6435) & 0x97c1a)
  t385 = (v6362 & 0x3fffff)
  t386 = (extract<31:0>(v6464) & extract<31:0>(v6343))
  t387 = (v6378 - 0x17b5cb)
  t388 = (extract<31:0>(v6489) | v6466)
  t389 = (v6320 + extract<31:0>(v6360))
  t390 = -(v6499)
  t391 = (v6508 & 0x3fffff)
  t392 = (extract<31:0>(v6531) & extract<31:0>(v6360))
  t393 = (v6404 - v6378)
  t394 = (extract<31:0>(v6556) | v6533)
  t395 = (v6575 | v6442)
  t396 = (v6491 + extract<31:0>(v6428))
  t397 = (v6591 - v6583)
  t398 = (v6600 + 0xcbe0d)
  t399 = extract<63:56>(v6634)
  t400 = extract<55:48>(v6634)
  t401 = extract<47:40>(v6634)
  t402 = extract<39:32>(v6634)
  t403 = extract<31:24>(v6634)
  t404 = extract<23:16>(v6634)
  t405 = extract<15:8>(v6634)
  t406 = extract<63:56>(v6811)
  t407 = extract<55:48>(v6811)
  t408 = extract<47:40>(v6811)
  t409 = extract<39:32>(v6811)
  t410 = extract<31:24>(v6811)
  t411 = extract<23:16>(v6811)
  t412 = extract<15:8>(v6811)
  t413 = extract<63:56>(v6846)
  t414 = extract<55:48>(v6846)
  t415 = extract<47:40>(v6846)
  t416 = extract<39:32>(v6846)
  t417 = extract<31:24>(v6846)
  t418 = extract<23:16>(v6846)
  t419 = extract<15:8>(v6846)
  t420 = extract<63:56>(v7039)
  t421 = extract<55:48>(v7039)
  t422 = extract<47:40>(v7039)
  t423 = extract<39:32>(v7039)
  t424 = extract<31:24>(v7039)
  t425 = extract<23:16>(v7039)
  t426 = extract<15:8>(v7039)
  t427 = extract<63:56>(v7029)
  t428 = extract<55:48>(v7029)
  t429 = extract<47:40>(v7029)
  t430 = extract<39:32>(v7029)
  t431 = extract<31:24>(v7029)
  t432 = extract<23:16>(v7029)
  t433 = extract<15:8>(v7029)
  t434 = extract<63:56>(v7367)
  t435 = extract<55:48>(v7367)
  t436 = extract<47:40>(v7367)
  t437 = extract<39:32>(v7367)
  t438 = extract<31:24>(v7367)
  t439 = extract<23:16>(v7367)
  t440 = extract<15:8>(v7367)
  t441 = extract<63:56>(v7596)
  t442 = extract<55:48>(v7596)
  t443 = extract<47:40>(v7596)
  t444 = extract<39:32>(v7596)
  t445 = extract<31:24>(v7596)
  t446 = extract<23:16>(v7596)
  t447 = extract<15:8>(v7596)
  t448 = extract<63:56>(v7792)
  t449 = extract<55:48>(v7792)
  t450 = extract<47:40>(v7792)
  t451 = extract<39:32>(v7792)
  t452 = extract<31:24>(v7792)
  t453 = extract<23:16>(v7792)
  t454 = extract<15:8>(v7792)
  t455 = extract<63:56>(v8049)
  t456 = extract<55:48>(v8049)
  t457 = extract<47:40>(v8049)
  t458 = extract<39:32>(v8049)
  t459 = extract<31:24>(v8049)
  t460 = extract<23:16>(v8049)
  t461 = extract<15:8>(v8049)
  t462 = extract<63:56>(v8114)
  t463 = extract<55:48>(v8114)
  t464 = extract<47:40>(v8114)
  t465 = extract<39:32>(v8114)
  t466 = extract<31:24>(v8114)
  t467 = extract<23:16>(v8114)
  t468 = extract<15:8>(v8114)
  t469 = extract<63:56>(v8261)
  t470 = extract<55:48>(v8261)
  t471 = extract<47:40>(v8261)
  t472 = extract<39:32>(v8261)
  t473 = extract<31:24>(v8261)
  t474 = extract<23:16>(v8261)
  t475 = extract<15:8>(v8261)
  t476 = extract<63:56>(v8237)
  t477 = extract<55:48>(v8237)
  t478 = extract<47:40>(v8237)
  t479 = extract<39:32>(v8237)
  t480 = extract<31:24>(v8237)
  t481 = extract<23:16>(v8237)
  t482 = extract<15:8>(v8237)
  t483 = extract<63:56>(v8259)
  t484 = extract<55:48>(v8259)
  t485 = extract<47:40>(v8259)
  t486 = extract<39:32>(v8259)
  t487 = extract<31:24>(v8259)
  t488 = extract<23:16>(v8259)
  t489 = extract<15:8>(v8259)
  t490 = extract<63:56>(v8245)
  t491 = extract<55:48>(v8245)
  t492 = extract<47:40>(v8245)
  t493 = extract<39:32>(v8245)
  t494 = extract<31:24>(v8245)
  t495 = extract<23:16>(v8245)
  t496 = extract<15:8>(v8245)
  t497 = extract<63:56>(v8277)
  t498 = extract<55:48>(v8277)
  t499 = extract<47:40>(v8277)
  t500 = extract<39:32>(v8277)
  t501 = extract<31:24>(v8277)
  t502 = extract<23:16>(v8277)
  t503 = extract<15:8>(v8277)
  t504 = extract<63:56>(v8267)
  t505 = extract<55:48>(v8267)
  t506 = extract<47:40>(v8267)
  t507 = extract<39:32>(v8267)
  t508 = extract<31:24>(v8267)
  t509 = extract<23:16>(v8267)
  t510 = extract<15:8>(v8267)
  t511 = extract<63:56>(v8275)
  t512 = extract<55:48>(v8275)
  t513 = extract<47:40>(v8275)
  t514 = extract<39:32>(v8275)
  t515 = extract<31:24>(v8275)
  t516 = extract<23:16>(v8275)
  t517 = extract<15:8>(v8275)
  t518 = extract<63:56>(v8281)
  t519 = extract<55:48>(v8281)
  t520 = extract<47:40>(v8281)
  t521 = extract<39:32>(v8281)
  t522 = extract<31:24>(v8281)
  t523 = extract<23:16>(v8281)
  t524 = extract<15:8>(v8281)
  t525 = extract<7:0>(v8582)
  t526 = (0x2 * extract<7:0>(v8582))
  t527 = (0x3 * extract<7:0>(v8582))
  t528 = (0x4 * extract<7:0>(v8582))
  t529 = (0x5 * extract<7:0>(v8582))
  t530 = (0x6 * extract<7:0>(v8582))
  t531 = (0x7 * extract<7:0>(v8582))
  t532 = (0x8 * extract<7:0>(v8582))
  t533 = (0x9 * extract<7:0>(v8582))
  t534 = (0xa * extract<7:0>(v8582))
  t535 = (0xb * extract<7:0>(v8582))
  t536 = (0xc * extract<7:0>(v8582))
  t537 = (0xd * extract<7:0>(v8582))
  t538 = (0xe * extract<7:0>(v8582))
  t539 = (0xf * extract<7:0>(v8582))
  t540 = (0x10 * extract<7:0>(v8582))
  t541 = (0x11 * extract<7:0>(v8582))
  t542 = (0x12 * extract<7:0>(v8582))
  t543 = (0x13 * extract<7:0>(v8582))
  t544 = (0x14 * extract<7:0>(v8582))
  t545 = (0x15 * extract<7:0>(v8582))
  t546 = (0x16 * extract<7:0>(v8582))
  t547 = (0x17 * extract<7:0>(v8582))
  t548 = (0x18 * extract<7:0>(v8582))
  t549 = (0x19 * extract<7:0>(v8582))
  t550 = (0x1a * extract<7:0>(v8582))
  t551 = (0x1b * extract<7:0>(v8582))
  t552 = (0x1c * extract<7:0>(v8582))
  t553 = (0x1d * extract<7:0>(v8582))
  t554 = (0x1e * extract<7:0>(v8582))
  t555 = (0x1f * extract<7:0>(v8582))
  t556 = (0x20 * extract<7:0>(v8582))
  t557 = (0x21 * extract<7:0>(v8582))
  t558 = (0x22 * extract<7:0>(v8582))
  t559 = (0x23 * extract<7:0>(v8582))
  t560 = (0x24 * extract<7:0>(v8582))
  t561 = (0x25 * extract<7:0>(v8582))
  t562 = (0x26 * extract<7:0>(v8582))
  t563 = (0x27 * extract<7:0>(v8582))
  t564 = (0x28 * extract<7:0>(v8582))
  t565 = (0x29 * extract<7:0>(v8582))
  t566 = (0x2a * extract<7:0>(v8582))
  t567 = (0x2b * extract<7:0>(v8582))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f0f36: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141de6ff1: mov rbp, rsp
    rbp = v2770;

    // 0x141de6ffb: mov r10, r12
    r10 = v2673;

    // 0x141de6ffe: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141de7029: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141de705f: imul rdx, rbx
    rdx = v2871;

    // 0x141de70ac: imul rdx, r13
    rdx = v2945;

    // 0x141de711c: imul r12, rbx
    r12 = v3080;

    // 0x141de7143: mov rax, qword ptr [r10 + 0xa8]
    rax = v2315;

    // 0x141de714d: mov r14, r8
    r14 = v2842;

    // 0x141de718a: imul rcx, rbx
    rcx = v3173;

    // 0x141de718e: mov rdx, rax
    rdx = v3146;

    // 0x141de71aa: mov r15, r14
    r15 = v3144;

    // 0x141de71ad: imul r8, r13
    r8 = v3214;

    // 0x141de720d: imul r14, rbx
    r14 = v3331;

    // 0x141de7211: mov rdx, rax
    rdx = v3146;

    // 0x141de722d: mov r8, r15
    r8 = v3247;

    // 0x141de7230: imul r9, r13
    r9 = v3372;

    // 0x141de7286: imul r9, r13
    r9 = v3498;

    // 0x141de72c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2993;

    // 0x141de72c9: add rdx, r10
    rdx = v3576;

    // 0x141de7307: imul r15, rbx
    r15 = v3618;

    // 0x141de730b: mov rdx, rax
    rdx = v3146;

    // 0x141de7327: imul r9, r13
    r9 = v3659;

    // 0x141de7363: imul r9, rbx
    r9 = v3763;

    // 0x141de7367: mov r8, rbx
    r8 = v2827;

    // 0x141de73a8: imul r9, r13
    r9 = v3825;

    // 0x141de73c3: mov r15, rax
    r15 = v3883;

    // 0x141de73c6: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141de73cd: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2406;

    // 0x141de73d4: mov eax, dword ptr [rax + 0x158]
    rax = t1;

    // 0x141de73da: sub eax, edx
    rax = t1;

    // 0x141de73dc: imul eax, r13d
    rax = t1;

    // 0x141de73e0: mov r10, r13
    r10 = v2916;

    // 0x141de73ed: sub ebx, eax
    rbx = t2;

    // 0x141de73ef: add eax, edx
    rax = t1;

    // 0x141de73f1: mov r9, rdx
    r9 = v3895;

    // 0x141de73f4: add ebx, 0x87d3a02
    rbx = t3;

    // 0x141de73fa: mov r13, rcx
    r13 = v3574;

    // 0x141de7401: add ebx, eax
    rbx = t1;

    // 0x141de7413: imul rax, r10
    rax = v3982;

    // 0x141de7432: add r12, rcx
    r12 = v4023;

    // 0x141de7463: imul rax, r8
    rax = v4082;

    // 0x141de748e: imul rdi, r10
    rdi = v4132;

    // 0x141de74c9: mov r10, rcx
    r10 = v4197;

    // 0x141de74d6: mov rbx, r9
    rbx = v3948;

    // 0x141de74d9: xor r9, rdi
    r9 = v4207;

    // 0x141de74e0: mov rcx, r9
    rcx = v4218;

    // 0x141de74e7: mov rsi, r9
    rsi = v4218;

    // 0x141de74f5: add r10, rdx
    r10 = v4205;

    // 0x141de750d: mov r9, rbx
    r9 = v4209;

    // 0x141de7510: xor r9, rdx
    r9 = v4281;

    // 0x141de7517: mov rcx, r9
    rcx = v4292;

    // 0x141de751e: mov rdi, r9
    rdi = v4292;

    // 0x141de753c: mov rax, rbx
    rax = v4209;

    // 0x141de753f: xor rax, r10
    rax = v4339;

    // 0x141de7546: mov rcx, rax
    rcx = v4350;

    // 0x141de754d: mov rdx, rax
    rdx = v4350;

    // 0x141de7578: mov rdi, rbx
    rdi = v4209;

    // 0x141de7582: xor rdi, rax
    rdi = v4407;

    // 0x141de7589: mov rcx, rdi
    rcx = v4429;

    // 0x141de7590: mov r10, rdi
    r10 = v4429;

    // 0x141de75be: mov rdx, r13
    rdx = v3959;

    // 0x141de75c1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3033;

    // 0x141de75c9: mov r13, qword ptr [rbp - 0x90]
    r13 = v3293;

    // 0x141de75d4: mov r11, qword ptr [rbp - 0x88]
    r11 = v3429;

    // 0x141de75df: mov r9, qword ptr [rbp - 0x10]
    r9 = v3725;

    // 0x141de75f9: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141de7600: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141de7607: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141de760f: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141de761a: mov r10, qword ptr [rax + 0x88]
    r10 = v2058;

    // 0x141de7621: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141de762f: mov r8, qword ptr [rax + 0x100]
    r8 = v2055;

    // 0x141de7636: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141de7644: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141de7652: mov rax, qword ptr [rbp - 0x38]
    rax = v2957;

    // 0x141de7668: xor rbx, rdi
    rbx = v4650;

    // 0x141de766f: mov rcx, rbx
    rcx = v4659;

    // 0x141de7676: mov rax, rbx
    rax = v4659;

    // 0x141de7680: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3253;

    // 0x141de76a5: mov rdi, rdx
    rdi = v4736;

    // 0x141de76b2: mov rdx, r10
    rdx = v4601;

    // 0x141de76b5: xor rdx, rax
    rdx = t4;

    // 0x141de76b8: imul rdx, rax
    rdx = t5;

    // 0x141de76bc: mov rcx, rdx
    rcx = v4751;

    // 0x141de76bf: shr rcx, 0x3c
    rcx = t6;

    // 0x141de76c3: mov rsi, rdx
    rsi = v4751;

    // 0x141de76c6: shr rsi, 0x20
    rsi = t7;

    // 0x141de76ca: shr rsi, cl
    rsi = t8;

    // 0x141de76cd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3580;

    // 0x141de76d8: mov r9, rdi
    r9 = v4793;

    // 0x141de76df: xor rsi, rdx
    rsi = t9;

    // 0x141de76e2: imul rsi, rax
    rsi = t10;

    // 0x141de76f0: mov rdi, r10
    rdi = v4601;

    // 0x141de76f3: xor rdi, rdx
    rdi = t11;

    // 0x141de76f6: imul rdi, rdx
    rdi = t12;

    // 0x141de76fa: mov rcx, rdi
    rcx = v4835;

    // 0x141de76fd: shr rcx, 0x3c
    rcx = t13;

    // 0x141de7701: mov rax, rdi
    rax = v4835;

    // 0x141de7704: shr rax, 0x20
    rax = t14;

    // 0x141de7708: shr rax, cl
    rax = t15;

    // 0x141de770b: xor rax, rdi
    rax = t16;

    // 0x141de770e: imul rax, rdx
    rax = t17;

    // 0x141de7712: xor rsi, rax
    rsi = t18;

    // 0x141de771f: mov rdi, r10
    rdi = v4601;

    // 0x141de7722: xor rdi, rdx
    rdi = t19;

    // 0x141de7725: imul rdi, rdx
    rdi = t20;

    // 0x141de7729: mov rcx, rdi
    rcx = v4893;

    // 0x141de772c: shr rcx, 0x3c
    rcx = t21;

    // 0x141de7730: mov r8, rdi
    r8 = v4893;

    // 0x141de7733: shr r8, 0x20
    r8 = t22;

    // 0x141de7737: shr r8, cl
    r8 = t23;

    // 0x141de7744: xor rcx, rsi
    rcx = t24;

    // 0x141de7747: xor r8, rdi
    r8 = t25;

    // 0x141de774a: imul r8, rdx
    r8 = t26;

    // 0x141de774e: xor r8, rax
    r8 = t27;

    // 0x141de775b: xor rsi, r8
    rsi = t28;

    // 0x141de775e: or rsi, rcx
    rsi = t29;

    // 0x141de776b: mov rdi, r10
    rdi = v4601;

    // 0x141de776e: mov r11, r10
    r11 = v4601;

    // 0x141de7778: xor rdi, rdx
    rdi = t30;

    // 0x141de777b: imul rdi, rdx
    rdi = t31;

    // 0x141de777f: mov rcx, rdi
    rcx = v4989;

    // 0x141de7782: shr rcx, 0x3c
    rcx = t32;

    // 0x141de7786: mov r8, rdi
    r8 = v4989;

    // 0x141de7789: shr r8, 0x20
    r8 = t33;

    // 0x141de778d: shr r8, cl
    r8 = t34;

    // 0x141de7790: xor r8, rdi
    r8 = t35;

    // 0x141de7793: imul r8, rdx
    r8 = t36;

    // 0x141de7797: xor r8, rax
    r8 = t37;

    // 0x141de77a4: xor rcx, r8
    rcx = t38;

    // 0x141de77ab: mov r9, qword ptr [rbp - 0x28]
    r9 = v2827;

    // 0x141de77b2: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2794;

    // 0x141de77c6: sub rdx, r12
    rdx = v5062;

    // 0x141de77d0: imul rdx, rdi
    rdx = v5064;

    // 0x141de77d4: or rcx, rsi
    rcx = t39;

    // 0x141de77dc: sete cl
    rcx = t40;

    // 0x141de77df: and ecx, r9d
    rcx = t41;

    // 0x141de77e2: mov r10, rcx
    r10 = v5101;

    // 0x141de77f3: mov rdi, r11
    rdi = v4969;

    // 0x141de77f6: xor rdi, rsi
    rdi = t42;

    // 0x141de77f9: imul rdi, rsi
    rdi = t43;

    // 0x141de77fd: mov rcx, rdi
    rcx = v5132;

    // 0x141de7800: shr rcx, 0x3c
    rcx = t44;

    // 0x141de7804: mov r9, rdi
    r9 = v5132;

    // 0x141de7807: shr r9, 0x20
    r9 = t45;

    // 0x141de780b: shr r9, cl
    r9 = t46;

    // 0x141de780e: xor r9, rdi
    r9 = t47;

    // 0x141de7811: imul r9, rsi
    r9 = t48;

    // 0x141de7815: xor r9, rax
    r9 = t49;

    // 0x141de781f: add rdx, r12
    rdx = v5085;

    // 0x141de7822: mov rax, r9
    rax = v5172;

    // 0x141de7825: sub rax, rdx
    rax = t50;

    // 0x141de7832: add r13, rax
    r13 = t51;

    // 0x141de7835: imul r13, r10
    r13 = t52;

    // 0x141de7843: mov rdi, r15
    rdi = v4646;

    // 0x141de7846: xor rdi, rsi
    rdi = v5222;

    // 0x141de784d: mov rcx, rdi
    rcx = v5233;

    // 0x141de7854: mov rax, rdi
    rax = v5233;

    // 0x141de785e: add r13, rdx
    r13 = t53;

    // 0x141de7872: mov rsi, r15
    rsi = v4646;

    // 0x141de7875: xor rsi, rdx
    rsi = v5281;

    // 0x141de787c: mov rcx, rsi
    rcx = v5292;

    // 0x141de7883: mov rdi, rsi
    rdi = v5292;

    // 0x141de7894: mov r11, qword ptr [rbp - 0x58]
    r11 = v3912;

    // 0x141de789e: mov r10, r8
    r10 = v5053;

    // 0x141de78ab: sub rdx, r13
    rdx = t54;

    // 0x141de78b8: imul rdx, rcx
    rdx = v5347;

    // 0x141de78bc: mov r14, rdx
    r14 = v5368;

    // 0x141de78df: mov rdi, r15
    rdi = v4646;

    // 0x141de78e2: xor rdi, rdx
    rdi = v5400;

    // 0x141de78e9: mov rcx, rdi
    rcx = v5411;

    // 0x141de78f0: mov r9, rdi
    r9 = v5411;

    // 0x141de7925: mov rdi, r15
    rdi = v4646;

    // 0x141de7928: xor rdi, rdx
    rdi = v5484;

    // 0x141de792f: mov rcx, rdi
    rcx = v5495;

    // 0x141de7936: mov r9, rdi
    r9 = v5495;

    // 0x141de7940: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3580;

    // 0x141de7944: mov r11, qword ptr [rbp - 0x80]
    r11 = v3696;

    // 0x141de7948: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4516;

    // 0x141de7978: mov rdi, r15
    rdi = v4646;

    // 0x141de797b: xor rdi, rdx
    rdi = v5578;

    // 0x141de7982: mov rcx, rdi
    rcx = v5589;

    // 0x141de7989: mov r9, rdi
    r9 = v5589;

    // 0x141de79ab: mov rsi, r9
    rsi = v5654;

    // 0x141de79ae: sub rsi, r13
    rsi = t55;

    // 0x141de79b1: mov rbx, r14
    rbx = v5372;

    // 0x141de79bb: sub rsi, r14
    rsi = t56;

    // 0x141de79c8: mov rdi, r15
    rdi = v4646;

    // 0x141de79cb: xor rdi, rdx
    rdi = v5703;

    // 0x141de79d2: mov rcx, rdi
    rcx = v5714;

    // 0x141de79d9: mov r9, rdi
    r9 = v5714;

    // 0x141de79ed: add rax, rsi
    rax = t57;

    // 0x141de7a01: mov rsi, r15
    rsi = v4646;

    // 0x141de7a04: xor rsi, rdx
    rsi = v5764;

    // 0x141de7a0b: mov rcx, rsi
    rcx = v5775;

    // 0x141de7a12: mov r8, rsi
    r8 = v5775;

    // 0x141de7a27: mov r14, qword ptr [rbp - 0x20]
    r14 = v2993;

    // 0x141de7a31: lea r10, [rbx + rax]
    r10 = v5682;

    // 0x141de7a35: add r10, r13
    r10 = t58;

    // 0x141de7a42: sub rsi, r10
    rsi = t59;

    // 0x141de7a71: mov rdi, r15
    rdi = v4646;

    // 0x141de7a74: xor rdi, rdx
    rdi = v5893;

    // 0x141de7a7b: mov rcx, rdi
    rcx = v5904;

    // 0x141de7a82: mov rbx, rdi
    rbx = v5904;

    // 0x141de7ab7: mov rdi, r15
    rdi = v4646;

    // 0x141de7aba: xor rdi, rdx
    rdi = v5977;

    // 0x141de7ac1: mov rcx, rdi
    rcx = v5988;

    // 0x141de7ac8: mov rbx, rdi
    rbx = v5988;

    // 0x141de7ad2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3854;

    // 0x141de7ad6: mov r14d, dword ptr [rbp - 0x50]
    r14 = t1;

    // 0x141de7ada: mov r12, qword ptr [rbp - 0x48]
    r12 = v4531;

    // 0x141de7b09: mov rbx, r15
    rbx = v4646;

    // 0x141de7b0c: xor rbx, rdx
    rbx = v6067;

    // 0x141de7b13: mov rcx, rbx
    rcx = v6078;

    // 0x141de7b1a: mov r14, rbx
    r14 = v6078;

    // 0x141de7b34: sub r14, r13
    r14 = t60;

    // 0x141de7b37: sub r14, qword ptr [rbp - 0xb0]
    r14 = t61;

    // 0x141de7b3e: sub r14, rax
    r14 = v6147;

    // 0x141de7b41: sub r14, rsi
    r14 = v6155;

    // 0x141de7b4e: add rax, r14
    rax = t62;

    // 0x141de7b51: add r10, qword ptr [rbp - 0x40]
    r10 = t63;

    // 0x141de7b55: add r10, rsi
    r10 = v6181;

    // 0x141de7b66: add r10, r12
    r10 = t64;

    // 0x141de7b69: add r10, rax
    r10 = v6203;

    // 0x141de7b70: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4601;

    // 0x141de7b77: mov eax, r10d
    rax = t65;

    // 0x141de7b7a: and eax, 0x11b2ac
    rax = t66;

    // 0x141de7b7f: add eax, eax
    rax = t67;

    // 0x141de7b86: lea ebx, [r10 + rdx]
    rbx = t68;

    // 0x141de7b8f: and ebx, ecx
    rbx = t69;

    // 0x141de7b91: neg eax
    rax = t70;

    // 0x141de7b93: add eax, r10d
    rax = t71;

    // 0x141de7b96: add eax, 0x31b2ac
    rax = t72;

    // 0x141de7b9b: and eax, ecx
    rax = t73;

    // 0x141de7b9d: mov r11, r10
    r11 = v6230;

    // 0x141de7ba0: shr r11, 0x16
    r11 = t74;

    // 0x141de7ba4: mov rsi, r10
    rsi = v6230;

    // 0x141de7ba7: shr rsi, 0x15
    rsi = t75;

    // 0x141de7bab: and esi, 0x2f6b97
    rsi = t76;

    // 0x141de7bb6: setb r13b
    r13 = t77;

    // 0x141de7bbf: seta r8b
    r8 = t78;

    // 0x141de7bc3: add r11d, r13d
    r11 = t79;

    // 0x141de7bcb: lea ebx, [r11 + rdx]
    rbx = t80;

    // 0x141de7bcf: mov r9d, ebx
    r9 = t80;

    // 0x141de7bd2: and r9d, ecx
    r9 = t81;

    // 0x141de7bd5: sub ebx, esi
    rbx = t82;

    // 0x141de7bd7: sub ebx, r8d
    rbx = t83;

    // 0x141de7bda: and ecx, ebx
    rcx = t84;

    // 0x141de7bdc: shl rbx, 0x16
    rbx = t85;

    // 0x141de7be0: or rax, rbx
    rax = t86;

    // 0x141de7be3: mov r14, r10
    r14 = v6230;

    // 0x141de7be6: shr r14, 0x2c
    r14 = t87;

    // 0x141de7bea: shr r10, 0x2b
    r10 = t88;

    // 0x141de7bee: and r10d, 0x97c1a
    r10 = t89;

    // 0x141de7bfe: sete bl
    rbx = t90;

    // 0x141de7c01: and ebx, r13d
    rbx = t91;

    // 0x141de7c0a: setb r11b
    r11 = t92;

    // 0x141de7c0e: or r11d, ebx
    r11 = t93;

    // 0x141de7c11: add esi, r8d
    rsi = t94;

    // 0x141de7c14: neg esi
    rsi = t95;

    // 0x141de7c1e: sete dl
    rdx = t96;

    // 0x141de7c21: and edx, r8d
    rdx = t97;

    // 0x141de7c29: seta sil
    rsi = t98;

    // 0x141de7c37: mov r8, qword ptr [rbp - 0x78]
    r8 = v4035;

    // 0x141de7c3b: mov r9, qword ptr [rbp - 0x70]
    r9 = v4251;

    // 0x141de7c43: or esi, edx
    rsi = t99;

    // 0x141de7c45: or esi, r10d
    rsi = t100;

    // 0x141de7c48: add r11d, r14d
    r11 = t101;

    // 0x141de7c4b: sub r11d, esi
    r11 = t102;

    // 0x141de7c58: and rdx, rax
    rdx = t103;

    // 0x141de7c5b: add r11d, 0xcbe0d
    r11 = t104;

    // 0x141de7c62: shl r11, 0x2c
    r11 = t105;

    // 0x141de7c66: or rdx, r11
    rdx = t106;

    // 0x141de7c69: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4575;

    // 0x141de7c6d: sub rcx, rdx
    rcx = t107;

    // 0x141de7c70: mov rax, rcx
    rax = v6643;

    // 0x141de7c73: mov rbx, rcx
    rbx = v6643;

    // 0x141de7c76: mov r8, qword ptr [rbp - 0x30]
    r8 = v4793;

    // 0x141de7c7e: sub r15, rdx
    r15 = t108;

    // 0x141de7c85: sub r15, rax
    r15 = v6661;

    // 0x141de7c88: sub rbx, rax
    rbx = v6653;

    // 0x141de7c8b: lea r11, [rax + rdx]
    r11 = v6634;

    // 0x141de7c8f: mov rax, r15
    rax = v6680;

    // 0x141de7c92: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5072;

    // 0x141de7c96: imul rax, rsi
    rax = v6698;

    // 0x141de7c9a: add r11, rax
    r11 = t109;

    // 0x141de7c9d: sub rbx, rax
    rbx = t110;

    // 0x141de7ca0: sub r15, rax
    r15 = t111;

    // 0x141de7ca3: mov rax, rbx
    rax = v6714;

    // 0x141de7ca6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5101;

    // 0x141de7caa: imul rax, rcx
    rax = t112;

    // 0x141de7cae: add r11, rax
    r11 = t113;

    // 0x141de7cb1: sub r15, rax
    r15 = t114;

    // 0x141de7cb4: sub rbx, rax
    rbx = t115;

    // 0x141de7ccf: add rax, r9
    rax = v6768;

    // 0x141de7cd2: imul rax, rsi
    rax = v6770;

    // 0x141de7ce7: imul rax, rcx
    rax = t116;

    // 0x141de7cef: sub r9, rax
    r9 = t117;

    // 0x141de7cfc: add rdx, r9
    rdx = t118;

    // 0x141de7cff: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5355;

    // 0x141de7d06: imul rdx, r13
    rdx = v6836;

    // 0x141de7d0e: sub r9, rdx
    r9 = t119;

    // 0x141de7d1b: add rdx, r9
    rdx = t120;

    // 0x141de7d1e: mov r10, qword ptr [rbp - 0x18]
    r10 = v5625;

    // 0x141de7d2a: sub r9, rdx
    r9 = v6861;

    // 0x141de7d37: add r14, r9
    r14 = t121;

    // 0x141de7d3a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5850;

    // 0x141de7d46: sub r9, r14
    r9 = v6896;

    // 0x141de7d53: add r14, r9
    r14 = t122;

    // 0x141de7d5e: mov r14, rdi
    r14 = v6114;

    // 0x141de7d61: or r14, rdx
    r14 = v6914;

    // 0x141de7d64: mov rdx, r15
    rdx = v6746;

    // 0x141de7d67: imul rdx, r13
    rdx = v6973;

    // 0x141de7d6b: add r11, rdx
    r11 = t123;

    // 0x141de7d6e: mov rax, rbx
    rax = v6754;

    // 0x141de7d71: sub rax, rdx
    rax = t124;

    // 0x141de7d74: sub r15, rdx
    r15 = t125;

    // 0x141de7d7b: add r11, rax
    r11 = v6979;

    // 0x141de7d7e: sub r15, rax
    r15 = v6997;

    // 0x141de7d85: add r15, r11
    r15 = v7009;

    // 0x141de7d88: mov r12, qword ptr [rbp - 0x98]
    r12 = v2792;

    // 0x141de7d8f: mov rax, qword ptr [rbp - 0x10]
    rax = v6211;

    // 0x141de7da6: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2794;

    // 0x141de7db0: mov rax, qword ptr [rbp - 0xd0]
    rax = v4588;

    // 0x141de7db7: sub rax, rdi
    rax = t126;

    // 0x141de7dc4: add r9, rax
    r9 = t127;

    // 0x141de7de6: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2829;

    // 0x141de7ded: add r11, r15
    r11 = v7113;

    // 0x141de7df6: sub r10, r8
    r10 = v7131;

    // 0x141de7e06: imul rdx, rsi
    rdx = v7149;

    // 0x141de7e0a: lea r10, [r8 + rdx]
    r10 = v7157;

    // 0x141de7e0e: sub r9, r10
    r9 = t128;

    // 0x141de7e11: mov rsi, r9
    rsi = v7163;

    // 0x141de7e14: imul rsi, rcx
    rsi = t129;

    // 0x141de7e28: sub rax, r8
    rax = v7186;

    // 0x141de7e2e: sub rax, rsi
    rax = t130;

    // 0x141de7e3b: add rcx, rax
    rcx = t131;

    // 0x141de7e4e: sub rax, r8
    rax = v7237;

    // 0x141de7e54: imul rcx, r13
    rcx = v7220;

    // 0x141de7e58: sub r9, rsi
    r9 = t132;

    // 0x141de7e5b: sub r9, rcx
    r9 = t133;

    // 0x141de7e5e: mov r15, qword ptr [rbp - 0x18]
    r15 = v5625;

    // 0x141de7e66: sub rax, rsi
    rax = t134;

    // 0x141de7e69: sub rax, rcx
    rax = t135;

    // 0x141de7e6c: sub rax, r9
    rax = v7295;

    // 0x141de7e79: add rdx, rax
    rdx = t136;

    // 0x141de7e7f: add rdi, rsi
    rdi = t137;

    // 0x141de7e82: add rdi, rcx
    rdi = t138;

    // 0x141de7e85: add rdi, r9
    rdi = v7337;

    // 0x141de7e92: add rax, rdi
    rax = t139;

    // 0x141de7e99: add rax, rdx
    rax = v7355;

    // 0x141de7eae: mov rax, qword ptr [rbp - 0xd8]
    rax = v4603;

    // 0x141de7eb5: sub rax, rdx
    rax = t140;

    // 0x141de7ec2: add r10, rax
    r10 = t141;

    // 0x141de7ef3: mov sil, byte ptr [rbp - 1]
    rsi = t142;

    // 0x141de7ef7: or sil, r9b
    rsi = t143;

    // 0x141de7f01: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5101;

    // 0x141de7f05: or rsi, rbx
    rsi = v7469;

    // 0x141de7f08: imul rsi, r10
    rsi = t144;

    // 0x141de7f0c: add rdx, rsi
    rdx = t145;

    // 0x141de7f0f: sub rax, rdx
    rax = t146;

    // 0x141de7f1c: add r8, rax
    r8 = t147;

    // 0x141de7f1f: imul r8, r13
    r8 = v7500;

    // 0x141de7f23: sub r10, r8
    r10 = t148;

    // 0x141de7f26: sub r10, rsi
    r10 = t149;

    // 0x141de7f2d: sub rcx, rdx
    rcx = t150;

    // 0x141de7f30: sub rcx, r8
    rcx = t151;

    // 0x141de7f33: sub rcx, r10
    rcx = v7540;

    // 0x141de7f40: add rax, rcx
    rax = t152;

    // 0x141de7f43: add r8, rdx
    r8 = t153;

    // 0x141de7f46: add r8, r10
    r8 = v7566;

    // 0x141de7f53: add rcx, r8
    rcx = t154;

    // 0x141de7f5a: add rcx, rax
    rcx = v7584;

    // 0x141de7f65: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3470;

    // 0x141de7f6c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4209;

    // 0x141de7f8e: or rcx, r15
    rcx = v7281;

    // 0x141de7f95: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3512;

    // 0x141de7f9c: mov rax, r9
    rax = v7664;

    // 0x141de7fa2: sub rax, rcx
    rax = v7668;

    // 0x141de7fb2: add rcx, r8
    rcx = v7615;

    // 0x141de7fc6: add rax, rdx
    rax = v7712;

    // 0x141de7fd1: mov rax, r13
    rax = v6844;

    // 0x141de7fd4: mov r10, qword ptr [rbp - 0x38]
    r10 = v5072;

    // 0x141de7fdb: or rax, rbx
    rax = t155;

    // 0x141de7fde: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4793;

    // 0x141de7fe2: or rax, rsi
    rax = v7746;

    // 0x141de7fe5: or rax, r15
    rax = v7755;

    // 0x141de7fe8: or rax, r14
    rax = v7762;

    // 0x141de7feb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4618;

    // 0x141de7ff2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6634;

    // 0x141de7ff6: sub rcx, rdx
    rcx = t156;

    // 0x141de7ff9: imul rcx, rax
    rcx = t157;

    // 0x141de7ffd: add rcx, rdx
    rcx = t158;

    // 0x141de8008: mov rax, qword ptr [rbp - 0x90]
    rax = v4631;

    // 0x141de800f: sub rax, rdi
    rax = t159;

    // 0x141de801c: add rcx, rax
    rcx = t160;

    // 0x141de801f: mov rax, rsi
    rax = v7753;

    // 0x141de8026: add rdi, rax
    rdi = v7435;

    // 0x141de8029: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3450;

    // 0x141de8040: imul rdx, r10
    rdx = v7857;

    // 0x141de8044: add rax, rdx
    rax = v7865;

    // 0x141de8047: sub rcx, rax
    rcx = t161;

    // 0x141de804a: mov rax, rcx
    rax = v7877;

    // 0x141de804d: imul rax, rbx
    rax = t162;

    // 0x141de8057: sub r8, rax
    r8 = t163;

    // 0x141de8064: add rsi, r8
    rsi = t164;

    // 0x141de8067: imul rsi, r13
    rsi = v7917;

    // 0x141de806b: sub rcx, rax
    rcx = t165;

    // 0x141de806e: sub rcx, rsi
    rcx = t166;

    // 0x141de8075: mov r8, r9
    r8 = v7664;

    // 0x141de807e: sub r8, rax
    r8 = t167;

    // 0x141de8081: sub r8, rsi
    r8 = t168;

    // 0x141de8084: sub r8, rcx
    r8 = v7975;

    // 0x141de8087: mov r9, r8
    r9 = v7983;

    // 0x141de8094: add r8, r9
    r8 = t169;

    // 0x141de809e: add rdx, rax
    rdx = t170;

    // 0x141de80a1: add rdx, rsi
    rdx = t171;

    // 0x141de80a4: add rdx, rcx
    rdx = v8023;

    // 0x141de80b1: add rax, rdx
    rax = t172;

    // 0x141de80b4: add rax, r8
    rax = v8041;

    // 0x141de80bf: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5172;

    // 0x141de80c6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5654;

    // 0x141de80ca: sub rdx, rcx
    rdx = t173;

    // 0x141de80d7: add rax, rdx
    rax = t174;

    // 0x141de80de: add rcx, qword ptr [rbp - 0x40]
    rcx = t175;

    // 0x141de80e2: mov rdx, rcx
    rdx = v8094;

    // 0x141de80ef: add rcx, rdx
    rcx = t176;

    // 0x141de80f2: add rcx, rax
    rcx = v8106;

    // 0x141de8101: add r11, qword ptr [rbp - 0x70]
    r11 = t177;

    // 0x141de8105: add r11, qword ptr [rbp - 0x68]
    r11 = t178;

    // 0x141de8109: add r11, qword ptr [rbp - 0x60]
    r11 = v8149;

    // 0x141de810d: add r11, qword ptr [rbp - 0x48]
    r11 = v8157;

    // 0x141de8111: add r11, qword ptr [rbp - 0x50]
    r11 = v8165;

    // 0x141de811f: add rax, r11
    rax = t179;

    // 0x141de8122: add rax, qword ptr [rbp - 0x10]
    rax = t180;

    // 0x141de812d: pop rbp
    rbp = v2057;

    // 0x14038fa05: mov rsp, r12
    rsp = v7037;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7029;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7367;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v7596;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7716;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7792;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8255;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8231;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8225;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t1;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v4616;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8426;

    // 0x1401c0827: imul r8, rdx
    r8 = t181;

    // 0x1401c082b: mov r13, r8
    r13 = v8436;

    // 0x1401c082e: shr r13, 0x20
    r13 = t182;

    // 0x1401c0832: mov rcx, r8
    rcx = v8436;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t183;

    // 0x1401c0839: shr r13, cl
    r13 = t184;

    // 0x1401c083c: xor r13, r8
    r13 = t185;

    // 0x1401c083f: imul r13, rdx
    r13 = t186;

    // 0x1401c0843: xor r13, rbx
    r13 = t187;

    // 0x1401c0850: imul rcx, r13
    rcx = t188;

    // 0x1401c085e: xor r14, rcx
    r14 = t189;

    // 0x1401c0861: imul r14, rax
    r14 = t190;

    // 0x1401c086f: imul rax, r13
    rax = t191;

    // 0x1401c087a: neg rax
    rax = t192;

    // 0x1401c088b: imul rax, r13
    rax = t193;

    // 0x1401c0896: neg rax
    rax = t194;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t195;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t196;

    // 0x1401c08b8: xor rbp, rax
    rbp = t197;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8518;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t198;

    // 0x1401c08d0: sub rax, r12
    rax = t199;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8553;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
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
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140493b67: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f0f47: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f0f58: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141de6ff0: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141de7010: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x780fc0e9e8de4883;

    // 0x141de7013: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141de7023: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x780fc0e9e8de4884;

    // 0x141de7031: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2829;

    // 0x141de7071: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3a44f84c5ec309ed;

    // 0x141de7074: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141de7085: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3a44f84c5ec309ee;

    // 0x141de70b3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2957;

    // 0x141de70c3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd46700ba670fe146;

    // 0x141de70ca: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2993;

    // 0x141de70ee: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3033;

    // 0x141de71b4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3253;

    // 0x141de71bb: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141de71cf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3293;

    // 0x141de7247: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3429;

    // 0x141de725b: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0xf4;
    *(uint8_t*)0x7fff001fed3e = 0x15;
    *(uint8_t*)0x7fff001fed3d = 0x7d;
    *(uint8_t*)0x7fff001fed3c = 0xa9;
    *(uint8_t*)0x7fff001fed3b = 0x89;
    *(uint8_t*)0x7fff001fed3a = 0x4;
    *(uint8_t*)0x7fff001fed39 = 0x53;
    *(uint64_t*)0x7fff001fed38 = v3450;

    // 0x141de726f: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x3;
    *(uint8_t*)0x7fff001fed4e = 0x8d;
    *(uint8_t*)0x7fff001fed4d = 0x90;
    *(uint8_t*)0x7fff001fed4c = 0x61;
    *(uint8_t*)0x7fff001fed4b = 0x7;
    *(uint8_t*)0x7fff001fed4a = 0xeb;
    *(uint8_t*)0x7fff001fed49 = 0x9a;
    *(uint64_t*)0x7fff001fed48 = v3470;

    // 0x141de7297: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xd0;
    *(uint8_t*)0x7fff001fed46 = 0x90;
    *(uint8_t*)0x7fff001fed45 = 0x48;
    *(uint8_t*)0x7fff001fed44 = 0x74;
    *(uint8_t*)0x7fff001fed43 = 0x21;
    *(uint8_t*)0x7fff001fed42 = 0x18;
    *(uint8_t*)0x7fff001fed41 = 0x9f;
    *(uint64_t*)0x7fff001fed40 = v3512;

    // 0x141de72cc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3580;

    // 0x141de732e: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3696;

    // 0x141de7342: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3725;

    // 0x141de736a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x141de73af: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3854;

    // 0x141de73d4: mov eax, dword ptr [rax + 0x158]
    *(bytes<0>*)<sym> = t284;

    // 0x141de73ed: sub ebx, eax
    *(bytes<0>*)<sym> = t285;

    // 0x141de73f4: add ebx, 0x87d3a02
    *(bytes<0>*)<sym> = t286;

    // 0x141de7403: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = t274;
    *(uint8_t*)0x7fff001fede2 = t275;
    *(uint8_t*)0x7fff001fede1 = t276;
    *(uint32_t*)0x7fff001fede0 = v3897;

    // 0x141de7417: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3912;

    // 0x141de7435: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4035;

    // 0x141de7474: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xb3;
    *(uint8_t*)0x7fff001fed96 = 0xf;
    *(uint8_t*)0x7fff001fed95 = 0xe9;
    *(uint8_t*)0x7fff001fed94 = 0x55;
    *(uint8_t*)0x7fff001fed93 = 0x9e;
    *(uint8_t*)0x7fff001fed92 = 0x39;
    *(uint8_t*)0x7fff001fed91 = 0x83;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x141de74f8: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4251;

    // 0x141de757b: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4209;

    // 0x141de75e7: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4516;

    // 0x141de75ef: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4531;

    // 0x141de7603: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x9;
    *(uint8_t*)0x7fff001fedf6 = 0x19;
    *(uint8_t*)0x7fff001fedf5 = 0x4c;
    *(uint8_t*)0x7fff001fedf4 = 0x8e;
    *(uint8_t*)0x7fff001fedf3 = 0xb7;
    *(uint8_t*)0x7fff001fedf2 = 0x85;
    *(uint8_t*)0x7fff001fedf1 = 0x92;
    *(uint64_t*)0x7fff001fedf0 = v4562;

    // 0x141de760b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t287;
    *(uint8_t*)0x7fff001fedce = t288;
    *(uint8_t*)0x7fff001fedcd = t289;
    *(uint8_t*)0x7fff001fedcc = t290;
    *(uint8_t*)0x7fff001fedcb = t291;
    *(uint8_t*)0x7fff001fedca = t292;
    *(uint8_t*)0x7fff001fedc9 = t293;
    *(uint64_t*)0x7fff001fedc8 = v4575;

    // 0x141de7613: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t294;
    *(uint8_t*)0x7fff001fed66 = t295;
    *(uint8_t*)0x7fff001fed65 = t296;
    *(uint8_t*)0x7fff001fed64 = t297;
    *(uint8_t*)0x7fff001fed63 = t298;
    *(uint8_t*)0x7fff001fed62 = t299;
    *(uint8_t*)0x7fff001fed61 = t300;
    *(uint64_t*)0x7fff001fed60 = v4588;

    // 0x141de7628: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t301;
    *(uint8_t*)0x7fff001fed5e = t302;
    *(uint8_t*)0x7fff001fed5d = t303;
    *(uint8_t*)0x7fff001fed5c = t304;
    *(uint8_t*)0x7fff001fed5b = t305;
    *(uint8_t*)0x7fff001fed5a = t306;
    *(uint8_t*)0x7fff001fed59 = t307;
    *(uint64_t*)0x7fff001fed58 = v4603;

    // 0x141de763d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t308;
    *(uint8_t*)0x7fff001fedae = t309;
    *(uint8_t*)0x7fff001fedad = t310;
    *(uint8_t*)0x7fff001fedac = t311;
    *(uint8_t*)0x7fff001fedab = t312;
    *(uint8_t*)0x7fff001fedaa = t313;
    *(uint8_t*)0x7fff001feda9 = t314;
    *(uint64_t*)0x7fff001feda8 = v4618;

    // 0x141de764b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t315;
    *(uint8_t*)0x7fff001feda6 = t316;
    *(uint8_t*)0x7fff001feda5 = t317;
    *(uint8_t*)0x7fff001feda4 = t318;
    *(uint8_t*)0x7fff001feda3 = t319;
    *(uint8_t*)0x7fff001feda2 = t320;
    *(uint8_t*)0x7fff001feda1 = t321;
    *(uint64_t*)0x7fff001feda0 = v4631;

    // 0x141de7684: mov qword ptr [r13 + rcx], r8
    *(uint8_t*)0x7fff001ff03f = t322;
    *(uint8_t*)0x7fff001ff03e = t323;
    *(uint8_t*)0x7fff001ff03d = t324;
    *(uint8_t*)0x7fff001ff03c = t325;
    *(uint8_t*)0x7fff001ff03b = t326;
    *(uint8_t*)0x7fff001ff03a = t327;
    *(uint8_t*)0x7fff001ff039 = t328;
    *(uint64_t*)0x7fff001ff038 = v4616;

    // 0x141de769f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x659b43bb2cd9ff9b;

    // 0x141de76d1: mov qword ptr [r11 + r14], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4780;

    // 0x141de76db: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4793;

    // 0x141de7771: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t329;
    *(uint8_t*)0x7fff001fed7e = t330;
    *(uint8_t*)0x7fff001fed7d = t331;
    *(uint8_t*)0x7fff001fed7c = t332;
    *(uint8_t*)0x7fff001fed7b = t333;
    *(uint8_t*)0x7fff001fed7a = t334;
    *(uint8_t*)0x7fff001fed79 = t335;
    *(uint64_t*)0x7fff001fed78 = v4601;

    // 0x141de77cc: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5072;

    // 0x141de77df: and ecx, r9d
    *(bytes<0>*)<sym> = t336;

    // 0x141de77e5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t337;
    *(uint8_t*)0x7fff001fee0e = t338;
    *(uint8_t*)0x7fff001fee0d = t339;
    *(uint8_t*)0x7fff001fee0c = t340;
    *(uint8_t*)0x7fff001fee0b = t341;
    *(uint8_t*)0x7fff001fee0a = t342;
    *(uint8_t*)0x7fff001fee09 = t343;
    *(uint64_t*)0x7fff001fee08 = v5101;

    // 0x141de7818: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t344;
    *(uint8_t*)0x7fff001fed6e = t345;
    *(uint8_t*)0x7fff001fed6d = t346;
    *(uint8_t*)0x7fff001fed6c = t347;
    *(uint8_t*)0x7fff001fed6b = t348;
    *(uint8_t*)0x7fff001fed6a = t349;
    *(uint8_t*)0x7fff001fed69 = t350;
    *(uint64_t*)0x7fff001fed68 = v5172;

    // 0x141de78b1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5355;

    // 0x141de78ce: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x37fc03e55f539c40;

    // 0x141de7914: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdb48a3f311536a7d;

    // 0x141de794c: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v5524;

    // 0x141de7967: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe3d574f40f424fdc;

    // 0x141de7999: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5625;

    // 0x141de79a7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xc9;
    *(uint8_t*)0x7fff001fedb6 = 0xb6;
    *(uint8_t*)0x7fff001fedb5 = 0xd5;
    *(uint8_t*)0x7fff001fedb4 = 0xef;
    *(uint8_t*)0x7fff001fedb3 = 0xc2;
    *(uint8_t*)0x7fff001fedb2 = 0x72;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v5654;

    // 0x141de79b4: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t351;
    *(uint8_t*)0x7fff001fed86 = t352;
    *(uint8_t*)0x7fff001fed85 = t353;
    *(uint8_t*)0x7fff001fed84 = t354;
    *(uint8_t*)0x7fff001fed83 = t355;
    *(uint8_t*)0x7fff001fed82 = t356;
    *(uint8_t*)0x7fff001fed81 = t357;
    *(uint64_t*)0x7fff001fed80 = v5372;

    // 0x141de7a48: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5850;

    // 0x141de7a60: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x536d43a9090f76ae;

    // 0x141de7aa6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x85c5726c40a2fca1;

    // 0x141de7ade: mov dword ptr [r12 + rcx], r14d
    *(uint8_t*)0x7fff001ff023 = t274;
    *(uint8_t*)0x7fff001ff022 = t275;
    *(uint8_t*)0x7fff001ff021 = t276;
    *(uint8_t*)0x7fff001ff020 = t358;
    *(uint32_t*)0x7fff001ff020 = v3897;

    // 0x141de7af8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x67d3035fe5842c6f;

    // 0x141de7b6c: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
    *(uint64_t*)0x7fff001fee20 = v6211;

    // 0x141de7b77: mov eax, r10d
    *(bytes<0>*)<sym> = t366;

    // 0x141de7b7a: and eax, 0x11b2ac
    *(bytes<0>*)<sym> = t367;

    // 0x141de7b7f: add eax, eax
    *(bytes<0>*)<sym> = t368;

    // 0x141de7b86: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t369;

    // 0x141de7b8f: and ebx, ecx
    *(bytes<0>*)<sym> = t370;

    // 0x141de7b91: neg eax
    *(bytes<0>*)<sym> = t371;

    // 0x141de7b93: add eax, r10d
    *(bytes<0>*)<sym> = t372;

    // 0x141de7b96: add eax, 0x31b2ac
    *(bytes<0>*)<sym> = t373;

    // 0x141de7b9b: and eax, ecx
    *(bytes<0>*)<sym> = t374;

    // 0x141de7bab: and esi, 0x2f6b97
    *(bytes<0>*)<sym> = t375;

    // 0x141de7bb4: cmp ebx, edx
    *(bytes<0>*)<sym> = t376;

    // 0x141de7bbd: cmp eax, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x141de7bc3: add r11d, r13d
    *(bytes<0>*)<sym> = t378;

    // 0x141de7bcb: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t379;

    // 0x141de7bd2: and r9d, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x141de7bd5: sub ebx, esi
    *(bytes<0>*)<sym> = t381;

    // 0x141de7bd7: sub ebx, r8d
    *(bytes<0>*)<sym> = t382;

    // 0x141de7bda: and ecx, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x141de7bee: and r10d, 0x97c1a
    *(bytes<0>*)<sym> = t384;

    // 0x141de7bf7: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t385;

    // 0x141de7c01: and ebx, r13d
    *(bytes<0>*)<sym> = t386;

    // 0x141de7c07: cmp r9d, edx
    *(bytes<0>*)<sym> = t387;

    // 0x141de7c0e: or r11d, ebx
    *(bytes<0>*)<sym> = t388;

    // 0x141de7c11: add esi, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x141de7c14: neg esi
    *(bytes<0>*)<sym> = t390;

    // 0x141de7c18: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t391;

    // 0x141de7c21: and edx, r8d
    *(bytes<0>*)<sym> = t392;

    // 0x141de7c26: cmp ecx, r9d
    *(bytes<0>*)<sym> = t393;

    // 0x141de7c3f: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6562;

    // 0x141de7c43: or esi, edx
    *(bytes<0>*)<sym> = t394;

    // 0x141de7c45: or esi, r10d
    *(bytes<0>*)<sym> = t395;

    // 0x141de7c48: add r11d, r14d
    *(bytes<0>*)<sym> = t396;

    // 0x141de7c4b: sub r11d, esi
    *(bytes<0>*)<sym> = t397;

    // 0x141de7c5b: add r11d, 0xcbe0d
    *(bytes<0>*)<sym> = t398;

    // 0x141de7c81: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t399;
    *(uint8_t*)0x7fff001fee16 = t400;
    *(uint8_t*)0x7fff001fee15 = t401;
    *(uint8_t*)0x7fff001fee14 = t402;
    *(uint8_t*)0x7fff001fee13 = t403;
    *(uint8_t*)0x7fff001fee12 = t404;
    *(uint8_t*)0x7fff001fee11 = t405;
    *(uint64_t*)0x7fff001fee10 = v6634;

    // 0x141de7cd6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x88;
    *(uint8_t*)0x7fff001fedbe = 0x87;
    *(uint8_t*)0x7fff001fedbd = 0x27;
    *(uint8_t*)0x7fff001fedbc = 0xd8;
    *(uint8_t*)0x7fff001fedbb = 0xd;
    *(uint8_t*)0x7fff001fedba = 0x83;
    *(uint8_t*)0x7fff001fedb9 = 0x19;
    *(uint64_t*)0x7fff001fedb8 = v6778;

    // 0x141de7ceb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t406;
    *(uint8_t*)0x7fff001fedc6 = t407;
    *(uint8_t*)0x7fff001fedc5 = t408;
    *(uint8_t*)0x7fff001fedc4 = t409;
    *(uint8_t*)0x7fff001fedc3 = t410;
    *(uint8_t*)0x7fff001fedc2 = t411;
    *(uint8_t*)0x7fff001fedc1 = t412;
    *(uint64_t*)0x7fff001fedc0 = v6811;

    // 0x141de7d0a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t413;
    *(uint8_t*)0x7fff001fedce = t414;
    *(uint8_t*)0x7fff001fedcd = t415;
    *(uint8_t*)0x7fff001fedcc = t416;
    *(uint8_t*)0x7fff001fedcb = t417;
    *(uint8_t*)0x7fff001fedca = t418;
    *(uint8_t*)0x7fff001fedc9 = t419;
    *(uint64_t*)0x7fff001fedc8 = v6846;

    // 0x141de7d26: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6881;

    // 0x141de7d42: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6916;

    // 0x141de7d5a: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6949;

    // 0x141de7d93: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t420;
    *(uint8_t*)0x7fff001fee46 = t421;
    *(uint8_t*)0x7fff001fee45 = t422;
    *(uint8_t*)0x7fff001fee44 = t423;
    *(uint8_t*)0x7fff001fee43 = t424;
    *(uint8_t*)0x7fff001fee42 = t425;
    *(uint8_t*)0x7fff001fee41 = t426;
    *(uint64_t*)0x7fff001fee40 = v7039;

    // 0x141de7d97: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v7029;

    // 0x141de7e9c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t438;
    *(uint8_t*)0x7fff001fee72 = t439;
    *(uint8_t*)0x7fff001fee71 = t440;
    *(uint64_t*)0x7fff001fee70 = v7367;

    // 0x141de7f5d: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v7596;

    // 0x141de7fc9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7716;

    // 0x141de8000: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t448;
    *(uint8_t*)0x7fff001fef96 = t449;
    *(uint8_t*)0x7fff001fef95 = t450;
    *(uint8_t*)0x7fff001fef94 = t451;
    *(uint8_t*)0x7fff001fef93 = t452;
    *(uint8_t*)0x7fff001fef92 = t453;
    *(uint8_t*)0x7fff001fef91 = t454;
    *(uint64_t*)0x7fff001fef90 = v7792;

    // 0x141de80b7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
    *(uint64_t*)0x7fff001fefb0 = v8049;

    // 0x141de80f5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t462;
    *(uint8_t*)0x7fff001fefde = t463;
    *(uint8_t*)0x7fff001fefdd = t464;
    *(uint8_t*)0x7fff001fefdc = t465;
    *(uint8_t*)0x7fff001fefdb = t466;
    *(uint8_t*)0x7fff001fefda = t467;
    *(uint8_t*)0x7fff001fefd9 = t468;
    *(uint64_t*)0x7fff001fefd8 = v8114;

    // 0x14038fa08: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x14038fa0d;

    // 0x14038fa15: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x14038fa19;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t469;
    *(uint8_t*)0x7fff001feff6 = t470;
    *(uint8_t*)0x7fff001feff5 = t471;
    *(uint8_t*)0x7fff001feff4 = t472;
    *(uint8_t*)0x7fff001feff3 = t473;
    *(uint8_t*)0x7fff001feff2 = t474;
    *(uint8_t*)0x7fff001feff1 = t475;
    *(uint64_t*)0x7fff001feff0 = v8261;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t476;
    *(uint8_t*)0x7fff001fefee = t477;
    *(uint8_t*)0x7fff001fefed = t478;
    *(uint8_t*)0x7fff001fefec = t479;
    *(uint8_t*)0x7fff001fefeb = t480;
    *(uint8_t*)0x7fff001fefea = t481;
    *(uint8_t*)0x7fff001fefe9 = t482;
    *(uint64_t*)0x7fff001fefe8 = v8237;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t483;
    *(uint8_t*)0x7fff001fefe6 = t484;
    *(uint8_t*)0x7fff001fefe5 = t485;
    *(uint8_t*)0x7fff001fefe4 = t486;
    *(uint8_t*)0x7fff001fefe3 = t487;
    *(uint8_t*)0x7fff001fefe2 = t488;
    *(uint8_t*)0x7fff001fefe1 = t489;
    *(uint64_t*)0x7fff001fefe0 = v8259;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8235;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t490;
    *(uint8_t*)0x7fff001fefd6 = t491;
    *(uint8_t*)0x7fff001fefd5 = t492;
    *(uint8_t*)0x7fff001fefd4 = t493;
    *(uint8_t*)0x7fff001fefd3 = t494;
    *(uint8_t*)0x7fff001fefd2 = t495;
    *(uint8_t*)0x7fff001fefd1 = t496;
    *(uint64_t*)0x7fff001fefd0 = v8245;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t497;
    *(uint8_t*)0x7fff001fefce = t498;
    *(uint8_t*)0x7fff001fefcd = t499;
    *(uint8_t*)0x7fff001fefcc = t500;
    *(uint8_t*)0x7fff001fefcb = t501;
    *(uint8_t*)0x7fff001fefca = t502;
    *(uint8_t*)0x7fff001fefc9 = t503;
    *(uint64_t*)0x7fff001fefc8 = v8277;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t504;
    *(uint8_t*)0x7fff001fefc6 = t505;
    *(uint8_t*)0x7fff001fefc5 = t506;
    *(uint8_t*)0x7fff001fefc4 = t507;
    *(uint8_t*)0x7fff001fefc3 = t508;
    *(uint8_t*)0x7fff001fefc2 = t509;
    *(uint8_t*)0x7fff001fefc1 = t510;
    *(uint64_t*)0x7fff001fefc0 = v8267;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t511;
    *(uint8_t*)0x7fff001fefbe = t512;
    *(uint8_t*)0x7fff001fefbd = t513;
    *(uint8_t*)0x7fff001fefbc = t514;
    *(uint8_t*)0x7fff001fefbb = t515;
    *(uint8_t*)0x7fff001fefba = t516;
    *(uint8_t*)0x7fff001fefb9 = t517;
    *(uint64_t*)0x7fff001fefb8 = v8275;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t518;
    *(uint8_t*)0x7fff001fef16 = t519;
    *(uint8_t*)0x7fff001fef15 = t520;
    *(uint8_t*)0x7fff001fef14 = t521;
    *(uint8_t*)0x7fff001fef13 = t522;
    *(uint8_t*)0x7fff001fef12 = t523;
    *(uint8_t*)0x7fff001fef11 = t524;
    *(uint64_t*)0x7fff001fef10 = v8281;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t525;
    *(uint8_t*)0xc7ac146427047829 = t525;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t526;
    *(uint8_t*)0xc7ac146427047829 = t526;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t527;
    *(uint8_t*)0xc7ac146427047829 = t527;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t528;
    *(uint8_t*)0xc7ac146427047829 = t528;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t529;
    *(uint8_t*)0xc7ac146427047829 = t529;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t530;
    *(uint8_t*)0xc7ac146427047829 = t530;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t531;
    *(uint8_t*)0xc7ac146427047829 = t531;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t532;
    *(uint8_t*)0xc7ac146427047829 = t532;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t533;
    *(uint8_t*)0xc7ac146427047829 = t533;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t534;
    *(uint8_t*)0xc7ac146427047829 = t534;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t535;
    *(uint8_t*)0xc7ac146427047829 = t535;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t536;
    *(uint8_t*)0xc7ac146427047829 = t536;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t537;
    *(uint8_t*)0xc7ac146427047829 = t537;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t538;
    *(uint8_t*)0xc7ac146427047829 = t538;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t539;
    *(uint8_t*)0xc7ac146427047829 = t539;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t540;
    *(uint8_t*)0xc7ac146427047829 = t540;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t541;
    *(uint8_t*)0xc7ac146427047829 = t541;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t542;
    *(uint8_t*)0xc7ac146427047829 = t542;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t543;
    *(uint8_t*)0xc7ac146427047829 = t543;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t544;
    *(uint8_t*)0xc7ac146427047829 = t544;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t545;
    *(uint8_t*)0xc7ac146427047829 = t545;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t546;
    *(uint8_t*)0xc7ac146427047829 = t546;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t547;
    *(uint8_t*)0xc7ac146427047829 = t547;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t548;
    *(uint8_t*)0xc7ac146427047829 = t548;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t549;
    *(uint8_t*)0xc7ac146427047829 = t549;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t550;
    *(uint8_t*)0xc7ac146427047829 = t550;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t551;
    *(uint8_t*)0xc7ac146427047829 = t551;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t552;
    *(uint8_t*)0xc7ac146427047829 = t552;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t553;
    *(uint8_t*)0xc7ac146427047829 = t553;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t554;
    *(uint8_t*)0xc7ac146427047829 = t554;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t555;
    *(uint8_t*)0xc7ac146427047829 = t555;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t556;
    *(uint8_t*)0xc7ac146427047829 = t556;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t557;
    *(uint8_t*)0xc7ac146427047829 = t557;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t558;
    *(uint8_t*)0xc7ac146427047829 = t558;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t559;
    *(uint8_t*)0xc7ac146427047829 = t559;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t560;
    *(uint8_t*)0xc7ac146427047829 = t560;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t561;
    *(uint8_t*)0xc7ac146427047829 = t561;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t562;
    *(uint8_t*)0xc7ac146427047829 = t562;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t563;
    *(uint8_t*)0xc7ac146427047829 = t563;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t564;
    *(uint8_t*)0xc7ac146427047829 = t564;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t565;
    *(uint8_t*)0xc7ac146427047829 = t565;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t566;
    *(uint8_t*)0xc7ac146427047829 = t566;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t567;
    *(uint8_t*)0xc7ac146427047829 = t567;
```
