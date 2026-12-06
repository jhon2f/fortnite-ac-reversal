# Devirtualized pseudocode — chain driver_140478a2e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140478a2e` |
| seed | `0xc638c4be0c3f930d` |
| insns_emulated | `3536` |
| expected_insns | `865` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2989181089e893ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 824 |
| raw mem_writes | 6228 |
| stmts after lifting | 1918 |
| constant-only writes before fold | 987 |
| constant-only writes after fold  | 987 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 477 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x2989181089e87f88
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2989181089e893ec
```

## CSE common sub-expressions

```
    t1 = (v4128 ^ v4126)
    t2 = (v4130 * v4126)
    t3 = (v4141 >> 0x3c)
    t4 = (v4150 >> 0x20)
    t5 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
    t6 = (v4159 ^ v4137)
    t7 = (v4170 * v4126)
    t8 = (v4183 ^ v4181)
    t9 = (v4185 * v4181)
   t10 = (v4196 >> 0x3c)
   t11 = (v4205 >> 0x20)
   t12 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t13 = (v4214 ^ v4192)
   t14 = (v4221 * v4181)
   t15 = (v4177 ^ v4228)
   t16 = (v4239 ^ v4232)
   t17 = (v4263 ^ v4261)
   t18 = (v4265 * v4261)
   t19 = (v4276 >> 0x3c)
   t20 = (v4285 >> 0x20)
   t21 = (v4287 >> (zext<64>(extract<7:0>(v4278)) & 0x3f))
   t22 = (v4294 ^ v4272)
   t23 = (v4301 * v4261)
   t24 = (v4308 ^ v4228)
   t25 = (v4321 ^ v4319)
   t26 = (v4334 * v4319)
   t27 = (v4345 >> 0x3c)
   t28 = (v4354 >> 0x20)
   t29 = (v4356 >> (zext<64>(extract<7:0>(v4347)) & 0x3f))
   t30 = (v4370 ^ v4312)
   t31 = (v4363 ^ v4341)
   t32 = (v4390 * v4319)
   t33 = (v4397 ^ v4228)
   t34 = (v4408 ^ v4401)
   t35 = (v4468 | v4248)
   t36 = (v4470 | v4417)
   t37 = concat(0x0, ((v4482 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4488)
   t39 = (v4511 ^ v4509)
   t40 = (v4513 * v4509)
   t41 = (v4524 >> 0x3c)
   t42 = (v4533 >> 0x20)
   t43 = (v4535 >> (zext<64>(extract<7:0>(v4526)) & 0x3f))
   t44 = (v4542 ^ v4520)
   t45 = (v4549 * v4509)
   t46 = (v4556 ^ v4228)
   t47 = (v4586 - v4464)
   t48 = (v4596 + v4588)
   t49 = (v4598 * v4496)
   t50 = (v4614 ^ v4610)
   t51 = (v4616 * v4610)
   t52 = (v4627 >> 0x3c)
   t53 = (v4636 >> 0x20)
   t54 = (v4638 >> (zext<64>(extract<7:0>(v4629)) & 0x3f))
   t55 = (v4606 + v4464)
   t56 = (v4645 ^ v4623)
   t57 = (v4660 * v4610)
   t58 = (v4673 ^ v4671)
   t59 = (v4675 * v4671)
   t60 = (v4686 >> 0x3c)
   t61 = (v4695 >> 0x20)
   t62 = (v4697 >> (zext<64>(extract<7:0>(v4688)) & 0x3f))
   t63 = (v4704 ^ v4682)
   t64 = (v4711 * v4671)
   t65 = (v4667 ^ v4718)
   t66 = (v4729 ^ v4722)
   t67 = (v4753 ^ v4751)
   t68 = (v4755 * v4751)
   t69 = (v4766 >> 0x3c)
   t70 = (v4775 >> 0x20)
   t71 = (v4777 >> (zext<64>(extract<7:0>(v4768)) & 0x3f))
   t72 = (v4784 ^ v4762)
   t73 = (v4791 * v4751)
   t74 = (v4798 ^ v4718)
   t75 = (v4811 ^ v4809)
   t76 = (v4824 * v4809)
   t77 = (v4835 >> 0x3c)
   t78 = (v4844 >> 0x20)
   t79 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t80 = (v4860 ^ v4802)
   t81 = (v4853 ^ v4831)
   t82 = (v4882 * v4809)
   t83 = (v4889 ^ v4718)
   t84 = (v4900 ^ v4893)
   t85 = (v4937 - v4935)
   t86 = (v4964 | v4738)
   t87 = (v4966 | v4909)
   t88 = concat(0x0, ((v4985 == 1) ? 0x1 : 0x0))
   t89 = (v5011 ^ v5009)
   t90 = (v5013 * v5009)
   t91 = (v5024 >> 0x3c)
   t92 = (v5033 >> 0x20)
   t93 = (v5035 >> (zext<64>(extract<7:0>(v5026)) & 0x3f))
   t94 = (v5042 ^ v5020)
   t95 = (v5049 * v5009)
   t96 = (v5056 ^ v4718)
   t97 = (v5078 - v4935)
   t98 = (v5096 + v5088)
   t99 = (v5131 - v5123)
  t100 = (v5143 ^ v5141)
  t101 = (v5145 * v5141)
  t102 = (v5156 >> 0x3c)
  t103 = (v5165 >> 0x20)
  t104 = (v5167 >> (zext<64>(extract<7:0>(v5158)) & 0x3f))
  t105 = (v5183 ^ v5181)
  t106 = (v5185 * v5181)
  t107 = (v5196 >> 0x3c)
  t108 = (v5205 >> 0x20)
  t109 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
  t110 = (v5174 ^ v5152)
  t111 = (v5221 * v5141)
  t112 = (v5214 ^ v5192)
  t113 = (v5232 * v5181)
  t114 = (v5228 ^ v5239)
  t115 = (v5250 ^ v5243)
  t116 = (v5261 ^ v5259)
  t117 = (v5263 * v5259)
  t118 = (v5274 >> 0x3c)
  t119 = (v5283 >> 0x20)
  t120 = (v5285 >> (zext<64>(extract<7:0>(v5276)) & 0x3f))
  t121 = (v5292 ^ v5270)
  t122 = (v5299 * v5259)
  t123 = (v5306 ^ v5239)
  t124 = (v5317 ^ v5310)
  t125 = (v5319 | v5252)
  t126 = concat(extract<63:8>(v5354), ((v5359 == 1) ? 0x1 : 0x0))
  t127 = concat(extract<63:8>(v5354), 0x0)
  t128 = (v5372 ^ v5370)
  t129 = (v5374 * v5370)
  t130 = (v5385 >> 0x3c)
  t131 = (v5394 >> 0x20)
  t132 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
  t133 = (v5403 ^ v5381)
  t134 = (v5410 * v5370)
  t135 = (v5417 ^ v5239)
  t136 = concat(0x0, ((v5443 == 1) ? 0x1 : 0x0))
  t137 = (v3790 ^ v5456)
  t138 = (v5458 * v5456)
  t139 = (v5469 >> 0x3c)
  t140 = (v5478 >> 0x20)
  t141 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
  t142 = (v5487 ^ v5465)
  t143 = (v5494 * v5456)
  t144 = (v5501 ^ v5239)
  t145 = (v5531 - v4652)
  t146 = (v4652 + v5559)
  t147 = (v5610 + v5602)
  t148 = (v5594 + v5620)
  t149 = (v5653 * v5655)
  t150 = (v5663 * v5661)
  t151 = (v5669 * v5655)
  t152 = (v5680 | v4441)
  t153 = (v5689 + v5665)
  t154 = (v5691 * v5682)
  t155 = (v5676 - v5693)
  t156 = (v5665 - v5720)
  t157 = (v5741 + v5749)
  t158 = (v5657 + v5771)
  t159 = -(v5771)
  t160 = (v5830 * v5826)
  t161 = (v5818 + v5832)
  t162 = (v5836 * v5697)
  t163 = (v5859 * v5828)
  t164 = (v5866 - v5844)
  t165 = (v5901 * v5828)
  t166 = (v5907 * v5828)
  t167 = (v5913 * v5828)
  t168 = (v5903 + v5893)
  t169 = (v5909 - v5893)
  t170 = (v5915 - v5893)
  t171 = (v5995 * v5689)
  t172 = (v6030 * v6017)
  t173 = (v6036 * v6032)
  t174 = (v6038 + v6019)
  t175 = (v6032 * v6013)
  t176 = (v6056 + v6050)
  t177 = (v6062 + v6050)
  t178 = (v6114 | v4241)
  t179 = concat(extract<63:8>(v5697), 0x0)
  t180 = concat(extract<63:8>(v5634), 0x1)
  t181 = (v6116 | v4372)
  t182 = concat(extract<63:8>(v6163), ((v6168 == 0) ? 0x1 : 0x0))
  t183 = (v6172 | v4731)
  t184 = (v6174 | v4862)
  t185 = concat(extract<63:8>(v6005), ((v6193 == 0) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v6005), (((v6193 == 0) ? 0x1 : 0x0) | 0x1))
  t187 = concat(extract<63:8>(v6163), (((v6168 == 0) ? 0x1 : 0x0) & 0xb2))
  t188 = zext<?>(v6278)
  t189 = concat(extract<63:8>(v6281), (v6277 & 0xb3))
  t190 = zext<?>(v6291)
  t191 = zext<?>(v6295)
  t192 = zext<?>(v6298)
  t193 = (v6315 * v6317)
  t194 = (v6319 * v6308)
  t195 = (v6323 + v6317)
  t196 = (v6348 * v6359)
  t197 = (v6382 - v6367)
  t198 = (v6398 + v6390)
  t199 = (v6367 + v6357)
  t200 = (v6359 - v6367)
  t201 = (v6478 + v6495)
  t202 = (v6486 * v6497)
  t203 = (v6503 * v6495)
  t204 = (v6505 + v6478)
  t205 = (v6509 - v6499)
  t206 = (v6499 + v6469)
  t207 = (v6533 + v6525)
  t208 = (v6589 * v6585)
  t209 = (v6577 + v6591)
  t210 = (v6595 * v5697)
  t211 = (v6607 * v6587)
  t212 = (v6614 - v6603)
  t213 = (v6638 * v6587)
  t214 = (v6644 * v6587)
  t215 = (v6650 * v6587)
  t216 = (v6640 + v6630)
  t217 = (v6646 - v6630)
  t218 = (v6652 - v6630)
  t219 = (v6723 + v4567)
  t220 = (v6725 * v6760)
  t221 = (v6752 - v6762)
  t222 = (v6774 + v6766)
  t223 = (v5523 - v6762)
  t224 = (v6796 + v6804)
  t225 = (v6762 + v5559)
  t226 = (v6830 + v6822)
  t227 = (v6863 + v5060)
  t228 = (v6940 * v6760)
  t229 = (v6934 - v6948)
  t230 = (v6960 + v6952)
  t231 = (v6982 + v6974)
  t232 = (v7008 + v6948)
  t233 = (v7048 + v7040)
  t234 = (v7050 + v5634)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v3747)
  t320 = extract<55:48>(v3747)
  t321 = extract<47:40>(v3747)
  t322 = extract<39:32>(v3747)
  t323 = extract<31:24>(v3747)
  t324 = extract<23:16>(v3747)
  t325 = extract<15:8>(v3747)
  t326 = extract<63:56>(v3764)
  t327 = extract<55:48>(v3764)
  t328 = extract<47:40>(v3764)
  t329 = extract<39:32>(v3764)
  t330 = extract<31:24>(v3764)
  t331 = extract<23:16>(v3764)
  t332 = extract<15:8>(v3764)
  t333 = extract<63:56>(v3777)
  t334 = extract<55:48>(v3777)
  t335 = extract<47:40>(v3777)
  t336 = extract<39:32>(v3777)
  t337 = extract<31:24>(v3777)
  t338 = extract<23:16>(v3777)
  t339 = extract<15:8>(v3777)
  t340 = extract<63:56>(v3792)
  t341 = extract<55:48>(v3792)
  t342 = extract<47:40>(v3792)
  t343 = extract<39:32>(v3792)
  t344 = extract<31:24>(v3792)
  t345 = extract<23:16>(v3792)
  t346 = extract<15:8>(v3792)
  t347 = extract<63:56>(v4241)
  t348 = extract<55:48>(v4241)
  t349 = extract<47:40>(v4241)
  t350 = extract<39:32>(v4241)
  t351 = extract<31:24>(v4241)
  t352 = extract<23:16>(v4241)
  t353 = extract<15:8>(v4241)
  t354 = extract<63:56>(v3762)
  t355 = extract<55:48>(v3762)
  t356 = extract<47:40>(v3762)
  t357 = extract<39:32>(v3762)
  t358 = extract<31:24>(v3762)
  t359 = extract<23:16>(v3762)
  t360 = extract<15:8>(v3762)
  t361 = extract<63:56>(v4372)
  t362 = extract<55:48>(v4372)
  t363 = extract<47:40>(v4372)
  t364 = extract<39:32>(v4372)
  t365 = extract<31:24>(v4372)
  t366 = extract<23:16>(v4372)
  t367 = extract<15:8>(v4372)
  t368 = extract<63:56>(v4410)
  t369 = extract<55:48>(v4410)
  t370 = extract<47:40>(v4410)
  t371 = extract<39:32>(v4410)
  t372 = extract<31:24>(v4410)
  t373 = extract<23:16>(v4410)
  t374 = extract<15:8>(v4410)
  t375 = (extract<31:0>(v4486) & 0x1)
  t376 = extract<63:56>(v4489)
  t377 = extract<55:48>(v4489)
  t378 = extract<47:40>(v4489)
  t379 = extract<39:32>(v4489)
  t380 = extract<31:24>(v4488)
  t381 = extract<23:16>(v4488)
  t382 = extract<15:8>(v4488)
  t383 = extract<63:56>(v4567)
  t384 = extract<55:48>(v4567)
  t385 = extract<47:40>(v4567)
  t386 = extract<39:32>(v4567)
  t387 = extract<31:24>(v4567)
  t388 = extract<23:16>(v4567)
  t389 = extract<15:8>(v4567)
  t390 = extract<63:56>(v4731)
  t391 = extract<55:48>(v4731)
  t392 = extract<47:40>(v4731)
  t393 = extract<39:32>(v4731)
  t394 = extract<31:24>(v4731)
  t395 = extract<23:16>(v4731)
  t396 = extract<15:8>(v4731)
  t397 = extract<63:56>(v3760)
  t398 = extract<55:48>(v3760)
  t399 = extract<47:40>(v3760)
  t400 = extract<39:32>(v3760)
  t401 = extract<31:24>(v3760)
  t402 = extract<23:16>(v3760)
  t403 = extract<15:8>(v3760)
  t404 = extract<63:56>(v4862)
  t405 = extract<55:48>(v4862)
  t406 = extract<47:40>(v4862)
  t407 = extract<39:32>(v4862)
  t408 = extract<31:24>(v4862)
  t409 = extract<23:16>(v4862)
  t410 = extract<15:8>(v4862)
  t411 = extract<63:56>(v4902)
  t412 = extract<55:48>(v4902)
  t413 = extract<47:40>(v4902)
  t414 = extract<39:32>(v4902)
  t415 = extract<31:24>(v4902)
  t416 = extract<23:16>(v4902)
  t417 = extract<15:8>(v4902)
  t418 = extract<63:56>(v5060)
  t419 = extract<55:48>(v5060)
  t420 = extract<47:40>(v5060)
  t421 = extract<39:32>(v5060)
  t422 = extract<31:24>(v5060)
  t423 = extract<23:16>(v5060)
  t424 = extract<15:8>(v5060)
  t425 = (v5421 - v5428)
  t426 = extract<63:56>(v5634)
  t427 = extract<55:48>(v5634)
  t428 = extract<47:40>(v5634)
  t429 = extract<39:32>(v5634)
  t430 = extract<31:24>(v5634)
  t431 = extract<23:16>(v5634)
  t432 = extract<15:8>(v5634)
  t433 = extract<63:56>(v5697)
  t434 = extract<55:48>(v5697)
  t435 = extract<47:40>(v5697)
  t436 = extract<39:32>(v5697)
  t437 = extract<31:24>(v5697)
  t438 = extract<23:16>(v5697)
  t439 = extract<15:8>(v5697)
  t440 = extract<63:56>(v6197)
  t441 = extract<55:48>(v6197)
  t442 = extract<47:40>(v6197)
  t443 = extract<39:32>(v6197)
  t444 = extract<31:24>(v6197)
  t445 = extract<23:16>(v6197)
  t446 = extract<15:8>(v6197)
  t447 = extract<63:56>(v5799)
  t448 = extract<55:48>(v5799)
  t449 = extract<47:40>(v5799)
  t450 = extract<39:32>(v5799)
  t451 = extract<31:24>(v5799)
  t452 = extract<23:16>(v5799)
  t453 = extract<15:8>(v5799)
  t454 = extract<63:56>(v5967)
  t455 = extract<55:48>(v5967)
  t456 = extract<47:40>(v5967)
  t457 = extract<39:32>(v5967)
  t458 = extract<31:24>(v5967)
  t459 = extract<23:16>(v5967)
  t460 = extract<15:8>(v5967)
  t461 = extract<63:56>(v6005)
  t462 = extract<55:48>(v6005)
  t463 = extract<47:40>(v6005)
  t464 = extract<39:32>(v6005)
  t465 = extract<31:24>(v6005)
  t466 = extract<23:16>(v6005)
  t467 = extract<15:8>(v6005)
  t468 = extract<63:56>(v6106)
  t469 = extract<55:48>(v6106)
  t470 = extract<47:40>(v6106)
  t471 = extract<39:32>(v6106)
  t472 = extract<31:24>(v6106)
  t473 = extract<23:16>(v6106)
  t474 = extract<15:8>(v6106)
  t475 = (((v6168 == 0) ? 0x1 : 0x0) & 0xb2)
  t476 = zext<?>(v6277)
  t477 = (v6277 & 0xb3)
  t478 = zext<?>(v6290)
  t479 = (((v6193 == 0) ? 0x1 : 0x0) | 0x1)
  t480 = zext<?>(v6294)
  t481 = (v6295 & v6291)
  t482 = extract<63:56>(v6327)
  t483 = extract<55:48>(v6327)
  t484 = extract<47:40>(v6327)
  t485 = extract<39:32>(v6327)
  t486 = extract<31:24>(v6327)
  t487 = extract<23:16>(v6327)
  t488 = extract<15:8>(v6327)
  t489 = extract<63:56>(v6448)
  t490 = extract<55:48>(v6448)
  t491 = extract<47:40>(v6448)
  t492 = extract<39:32>(v6448)
  t493 = extract<31:24>(v6448)
  t494 = extract<23:16>(v6448)
  t495 = extract<15:8>(v6448)
  t496 = extract<63:56>(v6547)
  t497 = extract<55:48>(v6547)
  t498 = extract<47:40>(v6547)
  t499 = extract<39:32>(v6547)
  t500 = extract<31:24>(v6547)
  t501 = extract<23:16>(v6547)
  t502 = extract<15:8>(v6547)
  t503 = extract<63:56>(v6704)
  t504 = extract<55:48>(v6704)
  t505 = extract<47:40>(v6704)
  t506 = extract<39:32>(v6704)
  t507 = extract<31:24>(v6704)
  t508 = extract<23:16>(v6704)
  t509 = extract<15:8>(v6704)
  t510 = extract<63:56>(v6844)
  t511 = extract<55:48>(v6844)
  t512 = extract<47:40>(v6844)
  t513 = extract<39:32>(v6844)
  t514 = extract<31:24>(v6844)
  t515 = extract<23:16>(v6844)
  t516 = extract<15:8>(v6844)
  t517 = extract<7:0>(v7124)
  t518 = (0x2 * extract<7:0>(v7124))
  t519 = (0x3 * extract<7:0>(v7124))
  t520 = (0x4 * extract<7:0>(v7124))
  t521 = (0x5 * extract<7:0>(v7124))
  t522 = (0x6 * extract<7:0>(v7124))
  t523 = (0x7 * extract<7:0>(v7124))
  t524 = (0x8 * extract<7:0>(v7124))
  t525 = (0x9 * extract<7:0>(v7124))
  t526 = (0xa * extract<7:0>(v7124))
  t527 = (0xb * extract<7:0>(v7124))
  t528 = (0xc * extract<7:0>(v7124))
  t529 = (0xd * extract<7:0>(v7124))
  t530 = (0xe * extract<7:0>(v7124))
  t531 = (0xf * extract<7:0>(v7124))
  t532 = (0x10 * extract<7:0>(v7124))
  t533 = (0x11 * extract<7:0>(v7124))
  t534 = (0x12 * extract<7:0>(v7124))
  t535 = (0x13 * extract<7:0>(v7124))
  t536 = (0x14 * extract<7:0>(v7124))
  t537 = (0x15 * extract<7:0>(v7124))
  t538 = (0x16 * extract<7:0>(v7124))
  t539 = (0x17 * extract<7:0>(v7124))
  t540 = (0x18 * extract<7:0>(v7124))
  t541 = (0x19 * extract<7:0>(v7124))
  t542 = (0x1a * extract<7:0>(v7124))
  t543 = (0x1b * extract<7:0>(v7124))
  t544 = (0x1c * extract<7:0>(v7124))
  t545 = (0x1d * extract<7:0>(v7124))
  t546 = (0x1e * extract<7:0>(v7124))
  t547 = (0x1f * extract<7:0>(v7124))
  t548 = (0x20 * extract<7:0>(v7124))
  t549 = (0x21 * extract<7:0>(v7124))
  t550 = (0x22 * extract<7:0>(v7124))
  t551 = (0x23 * extract<7:0>(v7124))
  t552 = (0x24 * extract<7:0>(v7124))
  t553 = (0x25 * extract<7:0>(v7124))
  t554 = (0x26 * extract<7:0>(v7124))
  t555 = (0x27 * extract<7:0>(v7124))
  t556 = (0x28 * extract<7:0>(v7124))
  t557 = (0x29 * extract<7:0>(v7124))
  t558 = (0x2a * extract<7:0>(v7124))
  t559 = (0x2b * extract<7:0>(v7124))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428479d3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14177616c: mov rbp, rsp
    rbp = v2770;

    // 0x141776176: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14177617e: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x141776186: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14177623e: mov r10, rsi
    r10 = v2987;

    // 0x141776266: sub rsi, rax
    rsi = v3025;

    // 0x14177627d: add rdx, rax
    rdx = v3055;

    // 0x141776280: add rdx, rcx
    rdx = v3063;

    // 0x14177628c: mov r12, r11
    r12 = v2794;

    // 0x141776292: mov rax, r11
    rax = v2794;

    // 0x1417762aa: mov rcx, r10
    rcx = v3128;

    // 0x1417762b8: mov rdi, r9
    rdi = v3141;

    // 0x1417762c6: add rdi, r13
    rdi = v3154;

    // 0x1417762c9: mov r14, rdi
    r14 = v3158;

    // 0x1417762cc: add rdi, rcx
    rdi = v3134;

    // 0x14177633e: mov rax, rcx
    rax = v3185;

    // 0x1417763cd: mov r10, qword ptr [rbp - 0x58]
    r10 = v2673;

    // 0x1417763d1: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x1417763e6: or r8, rax
    r8 = v3594;

    // 0x1417763fa: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2796;

    // 0x141776419: add rdi, r8
    rdi = v3625;

    // 0x14177642a: mov r9, rsi
    r9 = v3692;

    // 0x141776434: mov rcx, r9
    rcx = v3705;

    // 0x14177643b: mov rax, r9
    rax = v3705;

    // 0x141776445: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x14177644c: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x141776454: mov r14, qword ptr [r10 + 0x30]
    r14 = v2050;

    // 0x141776458: mov r11, qword ptr [r10 + 0x50]
    r11 = v2054;

    // 0x14177645c: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x14177646a: mov rcx, qword ptr [r10 + 0x100]
    rcx = v2055;

    // 0x141776478: mov r15, qword ptr [r10 + 0x150]
    r15 = v2403;

    // 0x14177647f: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x1417764ac: mov r8, rsi
    r8 = v3692;

    // 0x1417764b6: mov rcx, r8
    rcx = v3840;

    // 0x1417764bd: mov rdi, r8
    rdi = v3840;

    // 0x1417764e8: mov r9, rsi
    r9 = v3692;

    // 0x1417764f2: mov rcx, r9
    rcx = v3908;

    // 0x1417764f9: mov rax, r9
    rax = v3908;

    // 0x141776517: mov r9, rsi
    r9 = v3692;

    // 0x141776521: mov rcx, r9
    rcx = v3966;

    // 0x141776528: mov r10, r9
    r10 = v3966;

    // 0x14177656f: mov rcx, rsi
    rcx = v4056;

    // 0x141776576: mov r9, rsi
    r9 = v4056;

    // 0x1417765a1: mov r12, rcx
    r12 = v4117;

    // 0x1417765ae: mov rdi, r11
    rdi = v3762;

    // 0x1417765b1: xor rdi, rsi
    rdi = t1;

    // 0x1417765b4: imul rdi, rsi
    rdi = t2;

    // 0x1417765b8: mov rcx, rdi
    rcx = v4137;

    // 0x1417765bb: shr rcx, 0x3c
    rcx = t3;

    // 0x1417765bf: mov rax, rdi
    rax = v4137;

    // 0x1417765c2: shr rax, 0x20
    rax = t4;

    // 0x1417765c6: shr rax, cl
    rax = t5;

    // 0x1417765cd: xor rax, rdi
    rax = t6;

    // 0x1417765d0: imul rax, rsi
    rax = t7;

    // 0x1417765de: mov rdi, r11
    rdi = v3762;

    // 0x1417765e1: xor rdi, rsi
    rdi = t8;

    // 0x1417765e4: imul rdi, rsi
    rdi = t9;

    // 0x1417765e8: mov rcx, rdi
    rcx = v4192;

    // 0x1417765eb: shr rcx, 0x3c
    rcx = t10;

    // 0x1417765ef: mov rdx, rdi
    rdx = v4192;

    // 0x1417765f2: shr rdx, 0x20
    rdx = t11;

    // 0x1417765f6: shr rdx, cl
    rdx = t12;

    // 0x1417765f9: xor rdx, rdi
    rdx = t13;

    // 0x1417765fc: imul rdx, rsi
    rdx = t14;

    // 0x141776600: xor rax, rdx
    rax = t15;

    // 0x14177660d: xor rcx, rax
    rcx = t16;

    // 0x141776610: mov r9, rcx
    r9 = v4241;

    // 0x141776624: mov rdi, r11
    rdi = v3762;

    // 0x141776627: xor rdi, rsi
    rdi = t17;

    // 0x14177662a: imul rdi, rsi
    rdi = t18;

    // 0x14177662e: mov rcx, rdi
    rcx = v4272;

    // 0x141776631: shr rcx, 0x3c
    rcx = t19;

    // 0x141776635: mov rax, rdi
    rax = v4272;

    // 0x141776638: shr rax, 0x20
    rax = t20;

    // 0x14177663c: shr rax, cl
    rax = t21;

    // 0x14177663f: xor rax, rdi
    rax = t22;

    // 0x141776642: imul rax, rsi
    rax = t23;

    // 0x141776646: xor rax, rdx
    rax = t24;

    // 0x141776653: mov rdi, r11
    rdi = v3762;

    // 0x14177665a: xor rdi, rsi
    rdi = t25;

    // 0x14177665d: imul rdi, rsi
    rdi = t26;

    // 0x141776661: mov rcx, rdi
    rcx = v4341;

    // 0x141776664: shr rcx, 0x3c
    rcx = t27;

    // 0x141776668: mov r8, rdi
    r8 = v4341;

    // 0x14177666b: shr r8, 0x20
    r8 = t28;

    // 0x14177666f: shr r8, cl
    r8 = t29;

    // 0x14177667c: xor rcx, rax
    rcx = t30;

    // 0x141776686: xor r8, rdi
    r8 = t31;

    // 0x141776689: imul r8, rsi
    r8 = t32;

    // 0x14177668d: xor r8, rdx
    r8 = t33;

    // 0x14177669a: xor rax, r8
    rax = t34;

    // 0x14177669d: mov rsi, rax
    rsi = v4410;

    // 0x1417766c1: sub rdi, r12
    rdi = v4454;

    // 0x1417766c4: imul rdi, rax
    rdi = v4456;

    // 0x1417766c8: mov rax, rcx
    rax = v4372;

    // 0x1417766cb: or rax, r9
    rax = t35;

    // 0x1417766ce: or rax, rsi
    rax = t36;

    // 0x1417766d6: sete al
    rax = t37;

    // 0x1417766d9: and eax, r8d
    rax = t38;

    // 0x1417766dc: mov r8, rax
    r8 = v4489;

    // 0x1417766ed: mov rsi, r11
    rsi = v3762;

    // 0x1417766f0: xor rsi, rax
    rsi = t39;

    // 0x1417766f3: imul rsi, rax
    rsi = t40;

    // 0x1417766f7: mov rcx, rsi
    rcx = v4520;

    // 0x1417766fa: shr rcx, 0x3c
    rcx = t41;

    // 0x1417766fe: mov r9, rsi
    r9 = v4520;

    // 0x141776701: shr r9, 0x20
    r9 = t42;

    // 0x141776705: shr r9, cl
    r9 = t43;

    // 0x141776708: xor r9, rsi
    r9 = t44;

    // 0x14177670b: imul r9, rax
    r9 = t45;

    // 0x14177670f: xor r9, rdx
    r9 = t46;

    // 0x141776712: sub r9, r12
    r9 = v4560;

    // 0x14177671c: mov rax, r9
    rax = v4567;

    // 0x14177671f: sub rax, rdi
    rax = t47;

    // 0x14177672c: add rsi, rax
    rsi = t48;

    // 0x14177672f: imul rsi, r8
    rsi = t49;

    // 0x14177673d: mov r10, r14
    r10 = v3760;

    // 0x141776740: mov r8, r14
    r8 = v3760;

    // 0x141776743: xor r8, rdx
    r8 = t50;

    // 0x141776746: imul r8, rdx
    r8 = t51;

    // 0x14177674a: mov rcx, r8
    rcx = v4623;

    // 0x14177674d: shr rcx, 0x3c
    rcx = t52;

    // 0x141776751: mov rax, r8
    rax = v4623;

    // 0x141776754: shr rax, 0x20
    rax = t53;

    // 0x141776758: shr rax, cl
    rax = t54;

    // 0x14177675b: add rsi, rdi
    rsi = t55;

    // 0x14177675e: xor rax, r8
    rax = t56;

    // 0x141776761: imul rax, rdx
    rax = t57;

    // 0x14177676f: mov r8, r14
    r8 = v3760;

    // 0x141776772: xor r8, rdi
    r8 = t58;

    // 0x141776775: imul r8, rdi
    r8 = t59;

    // 0x141776779: mov rcx, r8
    rcx = v4682;

    // 0x14177677c: shr rcx, 0x3c
    rcx = t60;

    // 0x141776780: mov rdx, r8
    rdx = v4682;

    // 0x141776783: shr rdx, 0x20
    rdx = t61;

    // 0x141776787: shr rdx, cl
    rdx = t62;

    // 0x14177678a: xor rdx, r8
    rdx = t63;

    // 0x14177678d: imul rdx, rdi
    rdx = t64;

    // 0x141776791: xor rax, rdx
    rax = t65;

    // 0x14177679e: xor rcx, rax
    rcx = t66;

    // 0x1417767a1: mov r11, rcx
    r11 = v4731;

    // 0x1417767b5: mov r8, r14
    r8 = v3760;

    // 0x1417767b8: xor r8, rdi
    r8 = t67;

    // 0x1417767bb: imul r8, rdi
    r8 = t68;

    // 0x1417767bf: mov rcx, r8
    rcx = v4762;

    // 0x1417767c2: shr rcx, 0x3c
    rcx = t69;

    // 0x1417767c6: mov rax, r8
    rax = v4762;

    // 0x1417767c9: shr rax, 0x20
    rax = t70;

    // 0x1417767cd: shr rax, cl
    rax = t71;

    // 0x1417767d0: xor rax, r8
    rax = t72;

    // 0x1417767d3: imul rax, rdi
    rax = t73;

    // 0x1417767d7: xor rax, rdx
    rax = t74;

    // 0x1417767e4: mov r8, r14
    r8 = v3760;

    // 0x1417767eb: xor r8, rdi
    r8 = t75;

    // 0x1417767ee: imul r8, rdi
    r8 = t76;

    // 0x1417767f2: mov rcx, r8
    rcx = v4831;

    // 0x1417767f5: shr rcx, 0x3c
    rcx = t77;

    // 0x1417767f9: mov r9, r8
    r9 = v4831;

    // 0x1417767fc: shr r9, 0x20
    r9 = t78;

    // 0x141776800: shr r9, cl
    r9 = t79;

    // 0x14177680d: xor r14, rax
    r14 = t80;

    // 0x141776810: mov r13, r14
    r13 = v4862;

    // 0x14177681a: xor r9, r8
    r9 = t81;

    // 0x14177681d: imul r9, rdi
    r9 = t82;

    // 0x141776821: xor r9, rdx
    r9 = t83;

    // 0x14177682e: xor r14, r9
    r14 = t84;

    // 0x141776831: mov r9, r14
    r9 = v4902;

    // 0x14177683a: mov r14, rbx
    r14 = v3645;

    // 0x14177683d: mov r8, qword ptr [rbp - 0x20]
    r8 = v2877;

    // 0x141776844: lea rax, [r12 + rsi]
    rax = v4652;

    // 0x141776852: sub rbx, rax
    rbx = t85;

    // 0x141776860: mov rcx, r13
    rcx = v4869;

    // 0x141776863: or rcx, r11
    rcx = t86;

    // 0x141776868: or rcx, r9
    rcx = t87;

    // 0x14177686b: sete dil
    rdi = t88;

    // 0x141776872: mov r9, r8
    r9 = v4989;

    // 0x141776883: mov r8, r10
    r8 = v4612;

    // 0x141776886: xor r8, rdi
    r8 = t89;

    // 0x141776889: imul r8, rdi
    r8 = t90;

    // 0x14177688d: mov rcx, r8
    rcx = v5020;

    // 0x141776890: shr rcx, 0x3c
    rcx = t91;

    // 0x141776894: mov r10, r8
    r10 = v5020;

    // 0x141776897: shr r10, 0x20
    r10 = t92;

    // 0x14177689b: shr r10, cl
    r10 = t93;

    // 0x14177689e: xor r10, r8
    r10 = t94;

    // 0x1417768a1: imul r10, rdi
    r10 = t95;

    // 0x1417768a5: xor r10, rdx
    r10 = t96;

    // 0x1417768af: mov rcx, r10
    rcx = v5060;

    // 0x1417768b2: sub rcx, rax
    rcx = t97;

    // 0x1417768b5: sub rcx, rbx
    rcx = v5080;

    // 0x1417768c2: add r8, rcx
    r8 = t98;

    // 0x1417768d1: add rax, rcx
    rax = v4935;

    // 0x1417768de: sub r9, rax
    r9 = t99;

    // 0x1417768eb: mov r10, r15
    r10 = v3790;

    // 0x1417768ee: xor r10, r11
    r10 = t100;

    // 0x1417768f1: imul r10, r11
    r10 = t101;

    // 0x1417768f5: mov rcx, r10
    rcx = v5152;

    // 0x1417768f8: shr rcx, 0x3c
    rcx = t102;

    // 0x1417768fc: mov rdi, r10
    rdi = v5152;

    // 0x1417768ff: shr rdi, 0x20
    rdi = t103;

    // 0x141776903: shr rdi, cl
    rdi = t104;

    // 0x141776910: mov rax, r15
    rax = v3790;

    // 0x141776913: xor rax, r13
    rax = t105;

    // 0x141776916: imul rax, r13
    rax = t106;

    // 0x14177691a: mov rcx, rax
    rcx = v5192;

    // 0x14177691d: shr rcx, 0x3c
    rcx = t107;

    // 0x141776921: mov rdx, rax
    rdx = v5192;

    // 0x141776924: shr rdx, 0x20
    rdx = t108;

    // 0x141776928: shr rdx, cl
    rdx = t109;

    // 0x14177692b: xor rdi, r10
    rdi = t110;

    // 0x14177692e: imul rdi, r11
    rdi = t111;

    // 0x141776932: xor rdx, rax
    rdx = t112;

    // 0x141776935: imul rdx, r13
    rdx = t113;

    // 0x141776939: xor rdi, rdx
    rdi = t114;

    // 0x141776946: xor r11, rdi
    r11 = t115;

    // 0x141776953: mov rdi, r15
    rdi = v3790;

    // 0x141776956: xor rdi, rax
    rdi = t116;

    // 0x141776959: imul rdi, rax
    rdi = t117;

    // 0x14177695d: mov rcx, rdi
    rcx = v5270;

    // 0x141776960: shr rcx, 0x3c
    rcx = t118;

    // 0x141776964: mov r10, rdi
    r10 = v5270;

    // 0x141776967: shr r10, 0x20
    r10 = t119;

    // 0x14177696b: shr r10, cl
    r10 = t120;

    // 0x14177696e: xor r10, rdi
    r10 = t121;

    // 0x141776971: imul r10, rax
    r10 = t122;

    // 0x141776975: xor r10, rdx
    r10 = t123;

    // 0x141776982: xor rax, r10
    rax = t124;

    // 0x141776988: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2987;

    // 0x14177699a: or rax, r11
    rax = t125;

    // 0x14177699d: sete al
    rax = t126;

    // 0x1417769a0: and al, dil
    rax = t127;

    // 0x1417769ad: mov r10, r15
    r10 = v3790;

    // 0x1417769b0: xor r10, rdi
    r10 = t128;

    // 0x1417769b3: imul r10, rdi
    r10 = t129;

    // 0x1417769b7: mov rcx, r10
    rcx = v5381;

    // 0x1417769ba: shr rcx, 0x3c
    rcx = t130;

    // 0x1417769be: mov r13, r10
    r13 = v5381;

    // 0x1417769c1: shr r13, 0x20
    r13 = t131;

    // 0x1417769c5: shr r13, cl
    r13 = t132;

    // 0x1417769c8: xor r13, r10
    r13 = t133;

    // 0x1417769cb: imul r13, rdi
    r13 = t134;

    // 0x1417769cf: xor r13, rdx
    r13 = t135;

    // 0x1417769e2: sete r11b
    r11 = t136;

    // 0x1417769f6: xor r15, rax
    r15 = t137;

    // 0x1417769f9: imul r15, rax
    r15 = t138;

    // 0x1417769fd: mov rcx, r15
    rcx = v5465;

    // 0x141776a00: shr rcx, 0x3c
    rcx = t139;

    // 0x141776a04: mov rdi, r15
    rdi = v5465;

    // 0x141776a07: shr rdi, 0x20
    rdi = t140;

    // 0x141776a0b: shr rdi, cl
    rdi = t141;

    // 0x141776a0e: xor rdi, r15
    rdi = t142;

    // 0x141776a11: imul rdi, rax
    rdi = t143;

    // 0x141776a15: xor rdi, rdx
    rdi = t144;

    // 0x141776a1f: sub rdi, r12
    rdi = v5505;

    // 0x141776a22: mov rax, rdi
    rax = v5523;

    // 0x141776a25: sub rax, rsi
    rax = t145;

    // 0x141776a28: sub rax, rbx
    rax = v5533;

    // 0x141776a2b: sub rax, r8
    rax = v5541;

    // 0x141776a2e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3734;

    // 0x141776a32: add rcx, r12
    rcx = v5557;

    // 0x141776a3c: add rsi, rcx
    rsi = t146;

    // 0x141776a3f: add rsi, qword ptr [rbp - 0x68]
    rsi = v5578;

    // 0x141776a43: sub rax, r9
    rax = v5549;

    // 0x141776a46: add rsi, r9
    rsi = v5586;

    // 0x141776a53: add rcx, rsi
    rcx = t147;

    // 0x141776a60: add rax, rdx
    rax = t148;

    // 0x141776a67: add rcx, rax
    rcx = v5612;

    // 0x141776a78: mov rax, qword ptr [rbp - 0x28]
    rax = v3747;

    // 0x141776a7c: imul rdx, rax
    rdx = t149;

    // 0x141776a8a: mov r8, rax
    r8 = v5655;

    // 0x141776a8d: imul r8, rsi
    r8 = t150;

    // 0x141776a94: imul rsi, rax
    rsi = t151;

    // 0x141776a98: mov rax, qword ptr [rbp - 0x40]
    rax = v4489;

    // 0x141776a9c: or rax, qword ptr [rbp - 0x50]
    rax = t152;

    // 0x141776aa0: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3762;

    // 0x141776aa4: lea r9, [rbx + r8]
    r9 = t153;

    // 0x141776aa8: imul r9, rax
    r9 = t154;

    // 0x141776aac: mov r12, rax
    r12 = v5682;

    // 0x141776aaf: mov r15, qword ptr [rbp - 0x18]
    r15 = v4947;

    // 0x141776ab3: or r15, qword ptr [rbp - 0x20]
    r15 = v4989;

    // 0x141776ab7: sub rsi, r9
    rsi = t155;

    // 0x141776abe: add rsi, r9
    rsi = v5693;

    // 0x141776acb: mov rax, r14
    rax = v4924;

    // 0x141776ade: sub r8, rsi
    r8 = t156;

    // 0x141776ae1: add r10, r8
    r10 = t157;

    // 0x141776ae4: mov r14, qword ptr [rbp - 0x30]
    r14 = v5337;

    // 0x141776aec: add r10, rsi
    r10 = v5720;

    // 0x141776aef: add rdx, r10
    rdx = t158;

    // 0x141776af2: neg r10
    r10 = t159;

    // 0x141776af9: add r10, rdx
    r10 = v5779;

    // 0x141776b20: mov rax, qword ptr [rbp - 0x78]
    rax = v3760;

    // 0x141776b24: mov rdx, rax
    rdx = v5828;

    // 0x141776b27: imul rdx, rsi
    rdx = t160;

    // 0x141776b2b: add r8, rdx
    r8 = t161;

    // 0x141776b2e: imul r8, r12
    r8 = t162;

    // 0x141776b39: imul rsi, rax
    rsi = t163;

    // 0x141776b3d: sub rsi, r8
    rsi = t164;

    // 0x141776b48: add rsi, r8
    rsi = v5844;

    // 0x141776b55: imul r8, rax
    r8 = t165;

    // 0x141776b63: imul r9, rax
    r9 = t166;

    // 0x141776b71: imul rdx, rax
    rdx = t167;

    // 0x141776b75: add r8, rsi
    r8 = t168;

    // 0x141776b78: sub r9, rsi
    r9 = t169;

    // 0x141776b7b: sub rdx, rsi
    rdx = t170;

    // 0x141776b82: add r8, r9
    r8 = v5919;

    // 0x141776b85: sub rdx, r9
    rdx = v5935;

    // 0x141776b8c: add rdx, r8
    rdx = v5947;

    // 0x141776b8f: mov r8, r11
    r8 = v5449;

    // 0x141776b96: or r8, r14
    r8 = v5765;

    // 0x141776ba3: imul rsi, rbx
    rsi = t171;

    // 0x141776bab: add rsi, rbx
    rsi = v5689;

    // 0x141776bbc: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x141776bc7: or r15, r12
    r15 = v5697;

    // 0x141776bca: mov r13, r15
    r13 = v6023;

    // 0x141776bcd: imul r13, rax
    r13 = t172;

    // 0x141776bdb: imul r9, r13
    r9 = t173;

    // 0x141776bdf: add r9, rbx
    r9 = t174;

    // 0x141776be2: imul r13, r8
    r13 = t175;

    // 0x141776c02: add rbx, r13
    rbx = t176;

    // 0x141776c05: add r8, r13
    r8 = t177;

    // 0x141776c0c: add r9, rbx
    r9 = v6042;

    // 0x141776c0f: sub r8, rbx
    r8 = v6074;

    // 0x141776c16: add r8, r9
    r8 = v6086;

    // 0x141776c19: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4410;

    // 0x141776c20: or r13, qword ptr [rbp - 0xb0]
    r13 = t178;

    // 0x141776c27: mov r11, qword ptr [rbp - 0x38]
    r11 = v2796;

    // 0x141776c3b: mov r12b, byte ptr [rbp - 2]
    r12 = t179;

    // 0x141776c42: mov cl, byte ptr [rbp - 3]
    rcx = t180;

    // 0x141776c48: or r13, qword ptr [rbp - 0xb8]
    r13 = t181;

    // 0x141776c4f: setne r13b
    r13 = t182;

    // 0x141776c53: mov r14, qword ptr [rbp - 0x70]
    r14 = v4902;

    // 0x141776c57: or r14, qword ptr [rbp - 0x98]
    r14 = t183;

    // 0x141776c5e: or r13b, r12b
    r13 = t182;

    // 0x141776c61: or r14, qword ptr [rbp - 0xa0]
    r14 = t184;

    // 0x141776c68: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x141776c6c: mov r14, qword ptr [rbp - 0x10]
    r14 = v5634;

    // 0x141776c8b: setne sil
    rsi = t185;

    // 0x141776c8f: or sil, cl
    rsi = t186;

    // 0x141776c92: and r13b, bl
    r13 = t187;

    // 0x141776c98: movzx edx, r13b
    rdx = t188;

    // 0x141776c9c: mov ebx, edx
    rbx = t188;

    // 0x141776c9e: and bl, r9b
    rbx = t189;

    // 0x141776ca1: movzx ebx, bl
    rbx = t190;

    // 0x141776ca4: movzx esi, sil
    rsi = t191;

    // 0x141776ca8: and esi, ebx
    rsi = t192;

    // 0x141776caa: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5449;

    // 0x141776cae: or esi, ecx
    rsi = t192;

    // 0x141776cba: mov rax, qword ptr [rbp - 0xd0]
    rax = v3764;

    // 0x141776cc1: imul r8, rax
    r8 = t193;

    // 0x141776cc5: imul r8, rsi
    r8 = t194;

    // 0x141776cc9: add r8, rax
    r8 = t195;

    // 0x141776cd4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5701;

    // 0x141776cd8: or rdx, rbx
    rdx = v6279;

    // 0x141776cdb: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2794;

    // 0x141776ce2: mov rax, qword ptr [rbp - 0xd8]
    rax = v3625;

    // 0x141776cec: imul rdx, r10
    rdx = t196;

    // 0x141776cfa: mov r9, r11
    r9 = v6123;

    // 0x141776d03: sub rsi, rdx
    rsi = t197;

    // 0x141776d10: add r8, rsi
    r8 = t198;

    // 0x141776d13: lea rsi, [rdx + rax]
    rsi = t199;

    // 0x141776d17: sub r10, rdx
    r10 = t200;

    // 0x141776d1a: mov rax, qword ptr [rbp - 0x30]
    rax = v5337;

    // 0x141776d22: add rsi, r8
    rsi = v6408;

    // 0x141776d25: mov rdx, r10
    rdx = v6410;

    // 0x141776d28: sub rdx, r8
    rdx = v6432;

    // 0x141776d2f: mov r11, rcx
    r11 = v6306;

    // 0x141776d32: add rdx, rsi
    rdx = v6424;

    // 0x141776d57: or r15, rax
    r15 = v6023;

    // 0x141776d5a: mov r10, rax
    r10 = v6418;

    // 0x141776d5d: mov rax, qword ptr [rbp - 0xe0]
    rax = v3777;

    // 0x141776d64: lea r8, [rsi + rax]
    r8 = t201;

    // 0x141776d68: imul r15, r8
    r15 = t202;

    // 0x141776d76: imul r8, rax
    r8 = t203;

    // 0x141776d7a: add r8, rsi
    r8 = t204;

    // 0x141776d7d: sub r8, r15
    r8 = t205;

    // 0x141776d80: add r15, rdx
    r15 = t206;

    // 0x141776d8d: add rdx, r15
    rdx = t207;

    // 0x141776d94: add rdx, r8
    rdx = v6535;

    // 0x141776dc3: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3792;

    // 0x141776dca: mov r8, rcx
    r8 = v6587;

    // 0x141776dcd: imul r8, rdx
    r8 = t208;

    // 0x141776dd1: add rsi, r8
    rsi = t209;

    // 0x141776dd4: imul rsi, qword ptr [rbp - 0x28]
    rsi = t210;

    // 0x141776ddc: imul rdx, rcx
    rdx = t211;

    // 0x141776de0: sub rdx, rsi
    rdx = t212;

    // 0x141776de7: add rdx, rsi
    rdx = v6603;

    // 0x141776df4: imul rax, rcx
    rax = t213;

    // 0x141776e02: imul rsi, rcx
    rsi = t214;

    // 0x141776e10: imul r8, rcx
    r8 = t215;

    // 0x141776e14: add rax, rdx
    rax = t216;

    // 0x141776e17: sub rsi, rdx
    rsi = t217;

    // 0x141776e1a: sub r8, rdx
    r8 = t218;

    // 0x141776e21: add rax, rsi
    rax = v6656;

    // 0x141776e24: sub r8, rsi
    r8 = v6672;

    // 0x141776e2b: add r8, rax
    r8 = v6684;

    // 0x141776e40: add rax, qword ptr [rbp - 0xc8]
    rax = t219;

    // 0x141776e54: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3734;

    // 0x141776e5b: sub rdx, qword ptr [rbp - 0x88]
    rdx = v6744;

    // 0x141776e62: mov r9, qword ptr [rbp - 0x40]
    r9 = v4489;

    // 0x141776e66: imul rax, r9
    rax = t220;

    // 0x141776e6a: sub rdx, rax
    rdx = t221;

    // 0x141776e77: add rsi, rdx
    rsi = t222;

    // 0x141776e7e: sub rdi, rax
    rdi = t223;

    // 0x141776e81: sub rdi, rsi
    rdi = v6788;

    // 0x141776e8e: add rdi, rdx
    rdi = t224;

    // 0x141776e91: add rax, qword ptr [rbp - 0x90]
    rax = t225;

    // 0x141776e98: add rax, rsi
    rax = v6814;

    // 0x141776ea5: add rdx, rax
    rdx = t226;

    // 0x141776eac: add rdx, rdi
    rdx = v6832;

    // 0x141776ec1: add rax, qword ptr [rbp - 0xc0]
    rax = t227;

    // 0x141776ecd: mov r8, qword ptr [rbp - 0x100]
    r8 = v3603;

    // 0x141776ee4: add rdx, rax
    rdx = v6889;

    // 0x141776ef9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4441;

    // 0x141776efd: imul rax, rdx
    rax = v6916;

    // 0x141776f12: imul rcx, rdx
    rcx = v6926;

    // 0x141776f23: imul rdx, r9
    rdx = t228;

    // 0x141776f27: sub rcx, rdx
    rcx = t229;

    // 0x141776f34: add rsi, rcx
    rsi = t230;

    // 0x141776f3b: sub rcx, rsi
    rcx = v6952;

    // 0x141776f48: add rdi, rcx
    rdi = t231;

    // 0x141776f4f: sub rcx, rdi
    rcx = v6974;

    // 0x141776f59: add rax, rdx
    rax = t232;

    // 0x141776f5c: add rax, rsi
    rax = v7016;

    // 0x141776f5f: add rax, rdi
    rax = v7024;

    // 0x141776f62: add rax, rcx
    rax = v7032;

    // 0x141776f6f: add rdx, rax
    rdx = t233;

    // 0x141776f72: add rdx, qword ptr [rbp - 0x10]
    rdx = t234;

    // 0x141776f7d: pop rbp
    rbp = v2057;

    // 0x1403a7ea3: mov rsp, r12
    rsp = v6195;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5799;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5967;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6005;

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
    r9 = v6327;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6448;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6547;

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
    rdx = v6704;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a7eb3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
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
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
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
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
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
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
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
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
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

    // 0x140478a45: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428479e4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428479f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14177616b: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417761a5: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1417761c6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfe408e95a86cdd53;

    // 0x1417761c9: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1417761d9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfe408e95a86cdd54;

    // 0x1417761e0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2877;

    // 0x1417761f0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xdf679d7f4688b58;

    // 0x1417761f6: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x141776203: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xdf679d7f4688b57;

    // 0x141776209: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141776220: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc24196c76bc93939;

    // 0x141776223: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141776233: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc24196c76bc9393a;

    // 0x141776236: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x8f;
    *(uint8_t*)0x7fff001fedfe = 0x7d;
    *(uint8_t*)0x7fff001fedfd = 0x5b;
    *(uint8_t*)0x7fff001fedfc = 0x78;
    *(uint8_t*)0x7fff001fedfb = 0xcb;
    *(uint8_t*)0x7fff001fedfa = 0x32;
    *(uint8_t*)0x7fff001fedf9 = 0xd0;
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x141776241: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2987;

    // 0x141776288: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x141776295: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2794;

    // 0x14177630b: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141776348: cmp r13, r14
    *(bytes<0>*)<sym> = v3154;

    // 0x14177634f: cmp rcx, r14
    *(bytes<0>*)<sym> = v3185;

    // 0x141776379: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x9e87f88;

    // 0x14177639a: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417763a4: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417763b3: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x53123021;

    // 0x1417763d8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3603;

    // 0x1417763e9: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x29;
    *(uint8_t*)0x7fff001fed5e = 0x89;
    *(uint8_t*)0x7fff001fed5d = 0x18;
    *(uint8_t*)0x7fff001fed5c = 0x10;
    *(uint8_t*)0x7fff001fed5b = 0x89;
    *(uint8_t*)0x7fff001fed5a = 0xe8;
    *(uint8_t*)0x7fff001fed59 = 0x7f;
    *(uint64_t*)0x7fff001fed58 = v3625;

    // 0x141776448: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xab;
    *(uint8_t*)0x7fff001fedee = 0xb4;
    *(uint8_t*)0x7fff001feded = 0xdb;
    *(uint8_t*)0x7fff001fedec = 0x48;
    *(uint8_t*)0x7fff001fedeb = 0xe2;
    *(uint8_t*)0x7fff001fedea = 0xa4;
    *(uint8_t*)0x7fff001fede9 = 0x71;
    *(uint64_t*)0x7fff001fede8 = v3734;

    // 0x141776450: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t319;
    *(uint8_t*)0x7fff001fee0e = t320;
    *(uint8_t*)0x7fff001fee0d = t321;
    *(uint8_t*)0x7fff001fee0c = t322;
    *(uint8_t*)0x7fff001fee0b = t323;
    *(uint8_t*)0x7fff001fee0a = t324;
    *(uint8_t*)0x7fff001fee09 = t325;
    *(uint64_t*)0x7fff001fee08 = v3747;

    // 0x141776463: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t326;
    *(uint8_t*)0x7fff001fed66 = t327;
    *(uint8_t*)0x7fff001fed65 = t328;
    *(uint8_t*)0x7fff001fed64 = t329;
    *(uint8_t*)0x7fff001fed63 = t330;
    *(uint8_t*)0x7fff001fed62 = t331;
    *(uint8_t*)0x7fff001fed61 = t332;
    *(uint64_t*)0x7fff001fed60 = v3764;

    // 0x141776471: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t333;
    *(uint8_t*)0x7fff001fed56 = t334;
    *(uint8_t*)0x7fff001fed55 = t335;
    *(uint8_t*)0x7fff001fed54 = t336;
    *(uint8_t*)0x7fff001fed53 = t337;
    *(uint8_t*)0x7fff001fed52 = t338;
    *(uint8_t*)0x7fff001fed51 = t339;
    *(uint64_t*)0x7fff001fed50 = v3777;

    // 0x141776486: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t340;
    *(uint8_t*)0x7fff001fed4e = t341;
    *(uint8_t*)0x7fff001fed4d = t342;
    *(uint8_t*)0x7fff001fed4c = t343;
    *(uint8_t*)0x7fff001fed4b = t344;
    *(uint8_t*)0x7fff001fed4a = t345;
    *(uint8_t*)0x7fff001fed49 = t346;
    *(uint64_t*)0x7fff001fed48 = v3792;

    // 0x141776497: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x29;
    *(uint8_t*)0x7fff001ff00e = 0x89;
    *(uint8_t*)0x7fff001ff00d = 0x18;
    *(uint8_t*)0x7fff001ff00c = 0x10;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0xe8;
    *(uint8_t*)0x7fff001ff009 = 0x7f;
    *(uint64_t*)0x7fff001ff008 = v3684;

    // 0x141776594: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xaa08c6e7066c35f8;

    // 0x141776613: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t347;
    *(uint8_t*)0x7fff001fed86 = t348;
    *(uint8_t*)0x7fff001fed85 = t349;
    *(uint8_t*)0x7fff001fed84 = t350;
    *(uint8_t*)0x7fff001fed83 = t351;
    *(uint8_t*)0x7fff001fed82 = t352;
    *(uint8_t*)0x7fff001fed81 = t353;
    *(uint64_t*)0x7fff001fed80 = v4241;

    // 0x141776656: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t354;
    *(uint8_t*)0x7fff001fedb6 = t355;
    *(uint8_t*)0x7fff001fedb5 = t356;
    *(uint8_t*)0x7fff001fedb4 = t357;
    *(uint8_t*)0x7fff001fedb3 = t358;
    *(uint8_t*)0x7fff001fedb2 = t359;
    *(uint8_t*)0x7fff001fedb1 = t360;
    *(uint64_t*)0x7fff001fedb0 = v3762;

    // 0x14177667f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t361;
    *(uint8_t*)0x7fff001fed7e = t362;
    *(uint8_t*)0x7fff001fed7d = t363;
    *(uint8_t*)0x7fff001fed7c = t364;
    *(uint8_t*)0x7fff001fed7b = t365;
    *(uint8_t*)0x7fff001fed7a = t366;
    *(uint8_t*)0x7fff001fed79 = t367;
    *(uint64_t*)0x7fff001fed78 = v4372;

    // 0x1417766a0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t368;
    *(uint8_t*)0x7fff001fed8e = t369;
    *(uint8_t*)0x7fff001fed8d = t370;
    *(uint8_t*)0x7fff001fed8c = t371;
    *(uint8_t*)0x7fff001fed8b = t372;
    *(uint8_t*)0x7fff001fed8a = t373;
    *(uint8_t*)0x7fff001fed89 = t374;
    *(uint64_t*)0x7fff001fed88 = v4410;

    // 0x1417766b3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4441;

    // 0x1417766d9: and eax, r8d
    *(bytes<0>*)<sym> = t375;

    // 0x1417766df: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t376;
    *(uint8_t*)0x7fff001fedf6 = t377;
    *(uint8_t*)0x7fff001fedf5 = t378;
    *(uint8_t*)0x7fff001fedf4 = t379;
    *(uint8_t*)0x7fff001fedf3 = t380;
    *(uint8_t*)0x7fff001fedf2 = t381;
    *(uint8_t*)0x7fff001fedf1 = t382;
    *(uint64_t*)0x7fff001fedf0 = v4489;

    // 0x141776715: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t383;
    *(uint8_t*)0x7fff001fed6e = t384;
    *(uint8_t*)0x7fff001fed6d = t385;
    *(uint8_t*)0x7fff001fed6c = t386;
    *(uint8_t*)0x7fff001fed6b = t387;
    *(uint8_t*)0x7fff001fed6a = t388;
    *(uint8_t*)0x7fff001fed69 = t389;
    *(uint64_t*)0x7fff001fed68 = v4567;

    // 0x1417767a4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t390;
    *(uint8_t*)0x7fff001fed9e = t391;
    *(uint8_t*)0x7fff001fed9d = t392;
    *(uint8_t*)0x7fff001fed9c = t393;
    *(uint8_t*)0x7fff001fed9b = t394;
    *(uint8_t*)0x7fff001fed9a = t395;
    *(uint8_t*)0x7fff001fed99 = t396;
    *(uint64_t*)0x7fff001fed98 = v4731;

    // 0x1417767e7: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t397;
    *(uint8_t*)0x7fff001fedbe = t398;
    *(uint8_t*)0x7fff001fedbd = t399;
    *(uint8_t*)0x7fff001fedbc = t400;
    *(uint8_t*)0x7fff001fedbb = t401;
    *(uint8_t*)0x7fff001fedba = t402;
    *(uint8_t*)0x7fff001fedb9 = t403;
    *(uint64_t*)0x7fff001fedb8 = v3760;

    // 0x141776813: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t404;
    *(uint8_t*)0x7fff001fed96 = t405;
    *(uint8_t*)0x7fff001fed95 = t406;
    *(uint8_t*)0x7fff001fed94 = t407;
    *(uint8_t*)0x7fff001fed93 = t408;
    *(uint8_t*)0x7fff001fed92 = t409;
    *(uint8_t*)0x7fff001fed91 = t410;
    *(uint64_t*)0x7fff001fed90 = v4862;

    // 0x141776834: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t411;
    *(uint8_t*)0x7fff001fedc6 = t412;
    *(uint8_t*)0x7fff001fedc5 = t413;
    *(uint8_t*)0x7fff001fedc4 = t414;
    *(uint8_t*)0x7fff001fedc3 = t415;
    *(uint8_t*)0x7fff001fedc2 = t416;
    *(uint8_t*)0x7fff001fedc1 = t417;
    *(uint64_t*)0x7fff001fedc0 = v4902;

    // 0x141776858: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4947;

    // 0x141776875: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4989;

    // 0x1417768a8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t418;
    *(uint8_t*)0x7fff001fed76 = t419;
    *(uint8_t*)0x7fff001fed75 = t420;
    *(uint8_t*)0x7fff001fed74 = t421;
    *(uint8_t*)0x7fff001fed73 = t422;
    *(uint8_t*)0x7fff001fed72 = t423;
    *(uint8_t*)0x7fff001fed71 = t424;
    *(uint64_t*)0x7fff001fed70 = v5060;

    // 0x1417768cd: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5110;

    // 0x141776992: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5337;

    // 0x1417769df: cmp r13, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x141776a18: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4166;

    // 0x141776a35: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xab;
    *(uint8_t*)0x7fff001feda6 = 0xb4;
    *(uint8_t*)0x7fff001feda5 = 0xdb;
    *(uint8_t*)0x7fff001feda4 = 0x48;
    *(uint8_t*)0x7fff001feda3 = 0xe2;
    *(uint8_t*)0x7fff001feda2 = 0xa4;
    *(uint8_t*)0x7fff001feda1 = 0x71;
    *(uint64_t*)0x7fff001feda0 = v5559;

    // 0x141776a6a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
    *(uint64_t*)0x7fff001fee20 = v5634;

    // 0x141776b32: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t433;
    *(uint8_t*)0x7fff001fee0e = t434;
    *(uint8_t*)0x7fff001fee0d = t435;
    *(uint8_t*)0x7fff001fee0c = t436;
    *(uint8_t*)0x7fff001fee0b = t437;
    *(uint8_t*)0x7fff001fee0a = t438;
    *(uint8_t*)0x7fff001fee09 = t439;
    *(uint64_t*)0x7fff001fee08 = v5697;

    // 0x141776b40: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5701;

    // 0x141776b92: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5449;

    // 0x141776c70: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t440;
    *(uint8_t*)0x7fff001fee46 = t441;
    *(uint8_t*)0x7fff001fee45 = t442;
    *(uint8_t*)0x7fff001fee44 = t443;
    *(uint8_t*)0x7fff001fee43 = t444;
    *(uint8_t*)0x7fff001fee42 = t445;
    *(uint8_t*)0x7fff001fee41 = t446;
    *(uint64_t*)0x7fff001fee40 = v6197;

    // 0x141776c74: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v5799;

    // 0x141776c79: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v5967;

    // 0x141776c7e: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t461;
    *(uint8_t*)0x7fff001fee96 = t462;
    *(uint8_t*)0x7fff001fee95 = t463;
    *(uint8_t*)0x7fff001fee94 = t464;
    *(uint8_t*)0x7fff001fee93 = t465;
    *(uint8_t*)0x7fff001fee92 = t466;
    *(uint8_t*)0x7fff001fee91 = t467;
    *(uint64_t*)0x7fff001fee90 = v6005;

    // 0x141776c83: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t468;
    *(uint8_t*)0x7fff001feeee = t469;
    *(uint8_t*)0x7fff001feeed = t470;
    *(uint8_t*)0x7fff001feeec = t471;
    *(uint8_t*)0x7fff001feeeb = t472;
    *(uint8_t*)0x7fff001feeea = t473;
    *(uint8_t*)0x7fff001feee9 = t474;
    *(uint64_t*)0x7fff001feee8 = v6106;

    // 0x141776c98: movzx edx, r13b
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x141776ca1: movzx ebx, bl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x141776ca4: movzx esi, sil
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x141776ca8: and esi, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x141776ccc: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v6327;

    // 0x141776d35: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t489;
    *(uint8_t*)0x7fff001fef36 = t490;
    *(uint8_t*)0x7fff001fef35 = t491;
    *(uint8_t*)0x7fff001fef34 = t492;
    *(uint8_t*)0x7fff001fef33 = t493;
    *(uint8_t*)0x7fff001fef32 = t494;
    *(uint8_t*)0x7fff001fef31 = t495;
    *(uint64_t*)0x7fff001fef30 = v6448;

    // 0x141776d97: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t496;
    *(uint8_t*)0x7fff001fef46 = t497;
    *(uint8_t*)0x7fff001fef45 = t498;
    *(uint8_t*)0x7fff001fef44 = t499;
    *(uint8_t*)0x7fff001fef43 = t500;
    *(uint8_t*)0x7fff001fef42 = t501;
    *(uint8_t*)0x7fff001fef41 = t502;
    *(uint64_t*)0x7fff001fef40 = v6547;

    // 0x141776e2e: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t503;
    *(uint8_t*)0x7fff001fefb6 = t504;
    *(uint8_t*)0x7fff001fefb5 = t505;
    *(uint8_t*)0x7fff001fefb4 = t506;
    *(uint8_t*)0x7fff001fefb3 = t507;
    *(uint8_t*)0x7fff001fefb2 = t508;
    *(uint8_t*)0x7fff001fefb1 = t509;
    *(uint64_t*)0x7fff001fefb0 = v6704;

    // 0x141776eaf: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t510;
    *(uint8_t*)0x7fff001fefde = t511;
    *(uint8_t*)0x7fff001fefdd = t512;
    *(uint8_t*)0x7fff001fefdc = t513;
    *(uint8_t*)0x7fff001fefdb = t514;
    *(uint8_t*)0x7fff001fefda = t515;
    *(uint8_t*)0x7fff001fefd9 = t516;
    *(uint64_t*)0x7fff001fefd8 = v6844;

    // 0x141776ee7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0xe9;
    *(uint64_t*)0x7fff001fefe0 = v6897;

    // 0x1403a7ea6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x7e;
    *(uint64_t*)0x7fff001fee38 = 0x1403a7eab;

    // 0x1403a7eb3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x7e;
    *(uint64_t*)0x7fff001feff8 = 0x1403a7eb7;

    // 0x2989181089e87f88: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t517;
    *(uint8_t*)0x2989181089e87f88 = t517;

    // 0x2989181089e87f8a: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t518;
    *(uint8_t*)0x2989181089e87f88 = t518;

    // 0x2989181089e87f8c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t519;
    *(uint8_t*)0x2989181089e87f88 = t519;

    // 0x2989181089e87f8e: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t520;
    *(uint8_t*)0x2989181089e87f88 = t520;

    // 0x2989181089e87f90: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t521;
    *(uint8_t*)0x2989181089e87f88 = t521;

    // 0x2989181089e87f92: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t522;
    *(uint8_t*)0x2989181089e87f88 = t522;

    // 0x2989181089e87f94: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t523;
    *(uint8_t*)0x2989181089e87f88 = t523;

    // 0x2989181089e87f96: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t524;
    *(uint8_t*)0x2989181089e87f88 = t524;

    // 0x2989181089e87f98: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t525;
    *(uint8_t*)0x2989181089e87f88 = t525;

    // 0x2989181089e87f9a: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t526;
    *(uint8_t*)0x2989181089e87f88 = t526;

    // 0x2989181089e87f9c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t527;
    *(uint8_t*)0x2989181089e87f88 = t527;

    // 0x2989181089e87f9e: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t528;
    *(uint8_t*)0x2989181089e87f88 = t528;

    // 0x2989181089e87fa0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t529;
    *(uint8_t*)0x2989181089e87f88 = t529;

    // 0x2989181089e87fa2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t530;
    *(uint8_t*)0x2989181089e87f88 = t530;

    // 0x2989181089e87fa4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t531;
    *(uint8_t*)0x2989181089e87f88 = t531;

    // 0x2989181089e87fa6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t532;
    *(uint8_t*)0x2989181089e87f88 = t532;

    // 0x2989181089e87fa8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t533;
    *(uint8_t*)0x2989181089e87f88 = t533;

    // 0x2989181089e87faa: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t534;
    *(uint8_t*)0x2989181089e87f88 = t534;

    // 0x2989181089e87fac: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t535;
    *(uint8_t*)0x2989181089e87f88 = t535;

    // 0x2989181089e87fae: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t536;
    *(uint8_t*)0x2989181089e87f88 = t536;

    // 0x2989181089e87fb0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t537;
    *(uint8_t*)0x2989181089e87f88 = t537;

    // 0x2989181089e87fb2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t538;
    *(uint8_t*)0x2989181089e87f88 = t538;

    // 0x2989181089e87fb4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t539;
    *(uint8_t*)0x2989181089e87f88 = t539;

    // 0x2989181089e87fb6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t540;
    *(uint8_t*)0x2989181089e87f88 = t540;

    // 0x2989181089e87fb8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t541;
    *(uint8_t*)0x2989181089e87f88 = t541;

    // 0x2989181089e87fba: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t542;
    *(uint8_t*)0x2989181089e87f88 = t542;

    // 0x2989181089e87fbc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t543;
    *(uint8_t*)0x2989181089e87f88 = t543;

    // 0x2989181089e87fbe: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t544;
    *(uint8_t*)0x2989181089e87f88 = t544;

    // 0x2989181089e87fc0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t545;
    *(uint8_t*)0x2989181089e87f88 = t545;

    // 0x2989181089e87fc2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t546;
    *(uint8_t*)0x2989181089e87f88 = t546;

    // 0x2989181089e87fc4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t547;
    *(uint8_t*)0x2989181089e87f88 = t547;

    // 0x2989181089e87fc6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t548;
    *(uint8_t*)0x2989181089e87f88 = t548;

    // 0x2989181089e87fc8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t549;
    *(uint8_t*)0x2989181089e87f88 = t549;

    // 0x2989181089e87fca: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t550;
    *(uint8_t*)0x2989181089e87f88 = t550;

    // 0x2989181089e87fcc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t551;
    *(uint8_t*)0x2989181089e87f88 = t551;

    // 0x2989181089e87fce: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t552;
    *(uint8_t*)0x2989181089e87f88 = t552;

    // 0x2989181089e87fd0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t553;
    *(uint8_t*)0x2989181089e87f88 = t553;

    // 0x2989181089e87fd2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t554;
    *(uint8_t*)0x2989181089e87f88 = t554;

    // 0x2989181089e87fd4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t555;
    *(uint8_t*)0x2989181089e87f88 = t555;

    // 0x2989181089e87fd6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t556;
    *(uint8_t*)0x2989181089e87f88 = t556;

    // 0x2989181089e87fd8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t557;
    *(uint8_t*)0x2989181089e87f88 = t557;

    // 0x2989181089e87fda: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t558;
    *(uint8_t*)0x2989181089e87f88 = t558;

    // 0x2989181089e87fdc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t559;
    *(uint8_t*)0x2989181089e87f88 = t559;
```
