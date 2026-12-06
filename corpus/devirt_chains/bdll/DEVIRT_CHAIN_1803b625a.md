# Devirtualized pseudocode — chain bdll_1803b625a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b625a` |
| seed | `0x17b9493cba39a63f` |
| insns_emulated | `1965` |
| expected_insns | `13409` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803cc7fe)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803cc7fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1712 |
| raw mem_writes | 2153 |
| stmts after lifting | 3865 |
| constant-only writes before fold | 1806 |
| constant-only writes after fold  | 1806 |
| byte-stores coalesced | 191 |
| stmts killed by DCE | 1019 |
| CSE duplicate RHS avoided | 37 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x7fff001fee40
   rsp = 0x7fff001fee38
   rip = 0x1803cc7fe
```

## CSE common sub-expressions

```
    t1 = (v2869 + v2055)
    t2 = (v2950 - v2940)
    t3 = (v2962 + v2954)
    t4 = zext<?>(v3344)
    t5 = zext<?>(v3347)
    t6 = (v3355 >> 0x1a)
    t7 = concat(0x0, ((v3373 == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3381)
    t9 = (v3390 << 0x1a)
   t10 = (v3348 | v3392)
   t11 = (v3406 >> 0x34)
   t12 = concat(0x0, ((v3427 == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3431)
   t14 = zext<?>(v3439)
   t15 = (v3440 << 0x34)
   t16 = (v3399 & v3294)
   t17 = (v3455 | v3448)
   t18 = (v3478 - v3462)
   t19 = (v3494 + v3486)
   t20 = (v3559 - v3462)
   t21 = zext<?>(v3955)
   t22 = zext<?>(v3958)
   t23 = zext<?>(v3966)
   t24 = zext<?>(v3969)
   t25 = (v3977 >> 0x17)
   t26 = zext<?>(v3986)
   t27 = zext<?>(v3989)
   t28 = zext<?>(v4005)
   t29 = (v4006 << 0x17)
   t30 = (v3970 | v4016)
   t31 = zext<?>(v4030)
   t32 = (v3087 >> 0x2e)
   t33 = zext<?>(v4053)
   t34 = (v4054 << 0x2e)
   t35 = (v4023 & v3725)
   t36 = (v4069 | v4062)
   t37 = zext<?>(v4167)
   t38 = zext<?>(v4170)
   t39 = zext<?>(v4194)
   t40 = zext<?>(v4197)
   t41 = zext<?>(v4236)
   t42 = zext<?>(v4241)
   t43 = zext<?>(v4244)
   t44 = zext<?>(v4252)
   t45 = zext<?>(v4261)
   t46 = zext<?>(v4264)
   t47 = zext<?>(v4273)
   t48 = (v4281 >> 0x17)
   t49 = zext<?>(v4290)
   t50 = zext<?>(v4295)
   t51 = (v4310 >> 0x16)
   t52 = zext<?>(v4341)
   t53 = zext<?>(v4344)
   t54 = concat(0x0, ((v4361 == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, (((~(v4378) & ~(v4382)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4386)
   t57 = zext<?>(v4404)
   t58 = zext<?>(v4409)
   t59 = zext<?>(v4418)
   t60 = (v4419 << 0x17)
   t61 = (v4274 | v4429)
   t62 = zext<?>(v4443)
   t63 = zext<?>(v4451)
   t64 = (v4459 >> 0x2e)
   t65 = (v4481 >> 0x2d)
   t66 = zext<?>(v4501)
   t67 = zext<?>(v4504)
   t68 = concat(0x0, ((v4524 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4528)
   t70 = concat(0x0, ((v4545 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4553)
   t72 = concat(0x0, (((~(v4570) & ~(v4574)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4578)
   t74 = zext<?>(v4587)
   t75 = concat(0x0, ((v4608 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4612)
   t77 = zext<?>(v4620)
   t78 = zext<?>(v4628)
   t79 = zext<?>(v4637)
   t80 = zext<?>(v4646)
   t81 = zext<?>(v4655)
   t82 = (v4656 << 0x2e)
   t83 = (v4436 & v4671)
   t84 = (v4673 | v4664)
   t85 = zext<?>(v4768)
   t86 = zext<?>(v4771)
   t87 = zext<?>(v4781)
   t88 = zext<?>(v4784)
   t89 = zext<?>(v4793)
   t90 = zext<?>(v4801)
   t91 = zext<?>(v4810)
   t92 = zext<?>(v4819)
   t93 = zext<?>(v4828)
   t94 = zext<?>(v4838)
   t95 = zext<?>(v4841)
   t96 = concat(0x0, (((~(v4858) & ~(v4862)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4874)
   t98 = zext<?>(v4877)
   t99 = zext<?>(v4888)
  t100 = zext<?>(v4897)
  t101 = (v4898 << 0x17)
  t102 = (v4829 | v4908)
  t103 = zext<?>(v4922)
  t104 = zext<?>(v4932)
  t105 = zext<?>(v4935)
  t106 = zext<?>(v4943)
  t107 = zext<?>(v4951)
  t108 = zext<?>(v4959)
  t109 = concat(0x0, ((v4980 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v4984)
  t111 = concat(0x0, (((~(v5001) & ~(v5005)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5009)
  t113 = zext<?>(v5017)
  t114 = zext<?>(v5035)
  t115 = zext<?>(v5044)
  t116 = zext<?>(v5053)
  t117 = (v5054 << 0x2e)
  t118 = (v4915 & v5069)
  t119 = (v5071 | v5062)
  t120 = zext<?>(v5160)
  t121 = zext<?>(v5163)
  t122 = zext<?>(v5171)
  t123 = zext<?>(v5174)
  t124 = zext<?>(v5177)
  t125 = zext<?>(v5185)
  t126 = zext<?>(v5194)
  t127 = zext<?>(v5197)
  t128 = zext<?>(v5206)
  t129 = zext<?>(v5216)
  t130 = zext<?>(v5219)
  t131 = concat(0x0, ((v5236 == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (((~(v5253) & ~(v5257)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5263)
  t134 = zext<?>(v5268)
  t135 = zext<?>(v5273)
  t136 = zext<?>(v5282)
  t137 = (v5283 << 0x17)
  t138 = (v5207 | v5293)
  t139 = zext<?>(v5307)
  t140 = zext<?>(v5315)
  t141 = zext<?>(v5323)
  t142 = zext<?>(v5326)
  t143 = concat(0x0, ((v5343 == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, ((v5363 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v5367)
  t146 = zext<?>(v5375)
  t147 = zext<?>(v5390)
  t148 = concat(0x0, ((v5396 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5400)
  t150 = concat(0x0, (((~(v5417) & ~(v5421)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5425)
  t152 = zext<?>(v5433)
  t153 = zext<?>(v5444)
  t154 = zext<?>(v5453)
  t155 = zext<?>(v5462)
  t156 = (v5463 << 0x2e)
  t157 = (v5300 & v5478)
  t158 = (v5480 | v5471)
  t159 = zext<?>(v5573)
  t160 = zext<?>(v5576)
  t161 = zext<?>(v5586)
  t162 = zext<?>(v5589)
  t163 = zext<?>(v5592)
  t164 = zext<?>(v5600)
  t165 = zext<?>(v5609)
  t166 = zext<?>(v5612)
  t167 = zext<?>(v5621)
  t168 = zext<?>(v5629)
  t169 = zext<?>(v5632)
  t170 = concat(0x0, (((~(v5649) & ~(v5653)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v5667)
  t172 = zext<?>(v5670)
  t173 = zext<?>(v5681)
  t174 = zext<?>(v5690)
  t175 = (v5691 << 0x17)
  t176 = (v5622 | v5701)
  t177 = zext<?>(v5715)
  t178 = zext<?>(v5725)
  t179 = zext<?>(v5733)
  t180 = concat(0x0, (((~(v5750) & ~(v5754)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v5758)
  t182 = zext<?>(v5767)
  t183 = concat(0x0, ((v5788 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5792)
  t185 = zext<?>(v5800)
  t186 = zext<?>(v5808)
  t187 = zext<?>(v5825)
  t188 = zext<?>(v5828)
  t189 = zext<?>(v5837)
  t190 = zext<?>(v5846)
  t191 = (v5847 << 0x2e)
  t192 = (v5708 & v5862)
  t193 = (v5864 | v5855)
  t194 = zext<?>(v5949)
  t195 = zext<?>(v5952)
  t196 = zext<?>(v5962)
  t197 = zext<?>(v5967)
  t198 = zext<?>(v5970)
  t199 = zext<?>(v5978)
  t200 = zext<?>(v5987)
  t201 = zext<?>(v5990)
  t202 = zext<?>(v5999)
  t203 = zext<?>(v6007)
  t204 = zext<?>(v6010)
  t205 = concat(0x0, ((v6027 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((~(v6044) & ~(v6048)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v6052)
  t208 = zext<?>(v6057)
  t209 = zext<?>(v6062)
  t210 = zext<?>(v6071)
  t211 = (v6072 << 0x17)
  t212 = (v6000 | v6082)
  t213 = zext<?>(v6096)
  t214 = zext<?>(v6104)
  t215 = zext<?>(v6114)
  t216 = concat(0x0, ((v6131 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, ((v6151 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6155)
  t219 = zext<?>(v6163)
  t220 = concat(0x0, (((~(v6180) & ~(v6184)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v6194)
  t222 = zext<?>(v6203)
  t223 = concat(0x0, ((v6224 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v6228)
  t225 = zext<?>(v6236)
  t226 = zext<?>(v6244)
  t227 = zext<?>(v6254)
  t228 = zext<?>(v6263)
  t229 = zext<?>(v6272)
  t230 = (v6273 << 0x2e)
  t231 = (v6089 & v6288)
  t232 = (v6290 | v6281)
  t233 = zext<?>(v6383)
  t234 = zext<?>(v6386)
  t235 = zext<?>(v6396)
  t236 = zext<?>(v6399)
  t237 = zext<?>(v6402)
  t238 = zext<?>(v6410)
  t239 = zext<?>(v6419)
  t240 = zext<?>(v6422)
  t241 = zext<?>(v6431)
  t242 = zext<?>(v6441)
  t243 = zext<?>(v6444)
  t244 = concat(0x0, (((~(v6461) & ~(v6465)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v6479)
  t246 = zext<?>(v6505)
  t247 = zext<?>(v6514)
  t248 = (v6515 << 0x17)
  t249 = (v6432 | v6525)
  t250 = zext<?>(v6539)
  t251 = zext<?>(v6549)
  t252 = zext<?>(v6557)
  t253 = concat(0x0, (((~(v6574) & ~(v6578)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v6582)
  t255 = zext<?>(v6591)
  t256 = concat(0x0, ((v6612 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v6616)
  t258 = zext<?>(v6624)
  t259 = zext<?>(v6632)
  t260 = zext<?>(v6649)
  t261 = zext<?>(v6652)
  t262 = zext<?>(v6661)
  t263 = zext<?>(v6670)
  t264 = (v6671 << 0x2e)
  t265 = (v6532 & v6686)
  t266 = (v6688 | v6679)
  t267 = zext<?>(v6775)
  t268 = zext<?>(v6778)
  t269 = zext<?>(v6786)
  t270 = zext<?>(v6791)
  t271 = zext<?>(v6794)
  t272 = zext<?>(v6802)
  t273 = zext<?>(v6811)
  t274 = zext<?>(v6814)
  t275 = zext<?>(v6823)
  t276 = zext<?>(v6833)
  t277 = zext<?>(v6836)
  t278 = concat(0x0, ((v6853 == 1) ? 0x1 : 0x0))
  t279 = concat(0x0, (((~(v6870) & ~(v6874)) == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v6880)
  t281 = zext<?>(v6885)
  t282 = zext<?>(v6890)
  t283 = zext<?>(v6899)
  t284 = (v6900 << 0x17)
  t285 = (v6824 | v6910)
  t286 = zext<?>(v6924)
  t287 = zext<?>(v6932)
  t288 = zext<?>(v6942)
  t289 = concat(0x0, ((v6962 == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v6966)
  t291 = concat(0x0, ((v6983 == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v6991)
  t293 = concat(0x0, (((~(v7008) & ~(v7012)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v7023)
  t295 = concat(0x0, ((v7030 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v7034)
  t297 = zext<?>(v7042)
  t298 = zext<?>(v7050)
  t299 = zext<?>(v7061)
  t300 = zext<?>(v7070)
  t301 = zext<?>(v7079)
  t302 = (v7080 << 0x2e)
  t303 = (v6917 & v7095)
  t304 = (v7097 | v7088)
  t305 = zext<?>(v7186)
  t306 = zext<?>(v7189)
  t307 = zext<?>(v7199)
  t308 = zext<?>(v7202)
  t309 = zext<?>(v7205)
  t310 = zext<?>(v7213)
  t311 = zext<?>(v7222)
  t312 = zext<?>(v7225)
  t313 = zext<?>(v7234)
  t314 = zext<?>(v7242)
  t315 = zext<?>(v7245)
  t316 = concat(0x0, (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v7280)
  t318 = zext<?>(v7291)
  t319 = zext<?>(v7300)
  t320 = (v7301 << 0x17)
  t321 = (v7235 | v7311)
  t322 = zext<?>(v7325)
  t323 = zext<?>(v7335)
  t324 = zext<?>(v7343)
  t325 = zext<?>(v7351)
  t326 = zext<?>(v7360)
  t327 = concat(0x0, ((v7381 == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v7385)
  t329 = concat(0x0, (((~(v7402) & ~(v7406)) == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v7427)
  t331 = zext<?>(v7435)
  t332 = zext<?>(v7451)
  t333 = zext<?>(v7454)
  t334 = zext<?>(v7463)
  t335 = zext<?>(v7472)
  t336 = (v7473 << 0x2e)
  t337 = (v7318 & v7488)
  t338 = (v7490 | v7481)
  t339 = zext<?>(v7658)
  t340 = zext<?>(v7661)
  t341 = zext<?>(v7671)
  t342 = zext<?>(v7674)
  t343 = zext<?>(v7677)
  t344 = zext<?>(v7685)
  t345 = zext<?>(v7694)
  t346 = zext<?>(v7697)
  t347 = zext<?>(v7706)
  t348 = zext<?>(v7716)
  t349 = concat(0x0, ((v7733 == 1) ? 0x1 : 0x0))
  t350 = concat(0x0, (((~(v7750) & ~(v7754)) == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v7760)
  t352 = zext<?>(v7771)
  t353 = zext<?>(v7778)
  t354 = zext<?>(v7786)
  t355 = zext<?>(v7795)
  t356 = zext<?>(v7804)
  t357 = (v7796 << 0x17)
  t358 = (v7707 | v7812)
  t359 = zext<?>(v7828)
  t360 = concat(0x0, ((v7845 == 1) ? 0x1 : 0x0))
  t361 = concat(0x0, ((v7865 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v7869)
  t363 = zext<?>(v7877)
  t364 = zext<?>(v7887)
  t365 = zext<?>(v7895)
  t366 = concat(0x0, ((v7918 == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v7922)
  t368 = concat(0x0, (((~(v7939) & ~(v7943)) == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v7964)
  t370 = zext<?>(v7972)
  t371 = zext<?>(v7980)
  t372 = zext<?>(v7989)
  t373 = (v7819 & v7998)
  t374 = zext<?>(v8007)
  t375 = (v8008 << 0x2e)
  t376 = (v8000 | v8016)
  t377 = (v8032 - v8023)
  t378 = (v8047 + v8039)
  t379 = (v8307 ^ v8303)
  t380 = (v8309 * v8303)
  t381 = (v8320 >> 0x3c)
  t382 = (v8329 >> 0x20)
  t383 = (v8331 >> (zext<64>(extract<7:0>(v8322)) & 0x3f))
  t384 = (v8347 ^ v8345)
  t385 = (v8351 * v8345)
  t386 = (v8362 >> 0x3c)
  t387 = (v8371 >> 0x20)
  t388 = (v8373 >> (zext<64>(extract<7:0>(v8364)) & 0x3f))
  t389 = (v8338 ^ v8316)
  t390 = (v8387 * v8303)
  t391 = (v8380 ^ v8358)
  t392 = (v8398 * v8345)
  t393 = (v8405 ^ v8394)
  t394 = (v8416 ^ v8409)
  t395 = (v8442 ^ v8438)
  t396 = (v8444 * v8438)
  t397 = (v8455 >> 0x3c)
  t398 = (v8464 >> 0x20)
  t399 = (v8466 >> (zext<64>(extract<7:0>(v8457)) & 0x3f))
  t400 = (v8473 ^ v8451)
  t401 = (v8480 * v8438)
  t402 = (v8487 ^ v8394)
  t403 = (v8498 ^ v8491)
  t404 = (v8557 | v8425)
  t405 = concat(0x0, ((v8564 == 1) ? 0x1 : 0x0))
  t406 = (v8570 ^ v8568)
  t407 = (v8572 * v8568)
  t408 = (v8583 >> 0x3c)
  t409 = (v8592 >> 0x20)
  t410 = (v8594 >> (zext<64>(extract<7:0>(v8585)) & 0x3f))
  t411 = (v8601 ^ v8579)
  t412 = (v8608 * v8568)
  t413 = (v8615 ^ v8394)
  t414 = (v8626 ^ v8619)
  t415 = concat(0x0, ((v8640 == 1) ? 0x1 : 0x0))
  t416 = zext<?>(v8655)
  t417 = (v8789 * v8767)
  t418 = (v8767 * v8830)
  t419 = (v8836 + v8832)
  t420 = (v9208 ^ v9204)
  t421 = (v9210 * v9204)
  t422 = (v9221 >> 0x3c)
  t423 = (v9230 >> 0x20)
  t424 = (v9232 >> (zext<64>(extract<7:0>(v9223)) & 0x3f))
  t425 = (v9239 ^ v9217)
  t426 = (v9264 * v9204)
  t427 = (v9277 ^ v9275)
  t428 = (v9279 * v9275)
  t429 = (v9290 >> 0x3c)
  t430 = (v9299 >> 0x20)
  t431 = (v9301 >> (zext<64>(extract<7:0>(v9292)) & 0x3f))
  t432 = (v9308 ^ v9286)
  t433 = (v9315 * v9275)
  t434 = (v9356 + v9346)
  t435 = (v9395 + v9387)
  t436 = (v9322 ^ v9271)
  t437 = concat(extract<63:8>(v9433), ((v9448 == 1) ? 0x1 : 0x0))
  t438 = (v9458 ^ v9456)
  t439 = (v9460 * v9456)
  t440 = (v9471 >> 0x3c)
  t441 = (v9480 >> 0x20)
  t442 = (v9482 >> (zext<64>(extract<7:0>(v9473)) & 0x3f))
  t443 = (v9489 ^ v9467)
  t444 = (v9513 * v9456)
  t445 = (v9520 ^ v9271)
  t446 = concat(0x3bee0c67060103, ((v9539 == 1) ? 0x1 : 0x0))
  t447 = (v9549 ^ v9547)
  t448 = (v9551 * v9547)
  t449 = (v9562 >> 0x3c)
  t450 = (v9571 >> 0x20)
  t451 = (v9573 >> (zext<64>(extract<7:0>(v9564)) & 0x3f))
  t452 = (v9580 ^ v9558)
  t453 = (v9604 * v9547)
  t454 = (v9611 ^ v9271)
  t455 = concat(0x9d52346472313b, ((v9630 == 1) ? 0x1 : 0x0))
  t456 = (v9206 ^ v9638)
  t457 = (v9640 * v9638)
  t458 = (v9651 >> 0x3c)
  t459 = (v9660 >> 0x20)
  t460 = (v9662 >> (zext<64>(extract<7:0>(v9653)) & 0x3f))
  t461 = (v9669 ^ v9647)
  t462 = (v9693 * v9638)
  t463 = (v9700 ^ v9271)
  t464 = (v9387 + v9704)
  t465 = (v9734 + v9726)
  t466 = concat(0x3bee0c67060103, (((v9539 == 1) ? 0x1 : 0x0) & ((v9448 == 1) ? 0x1 : 0x0)))
  t467 = concat(0x3bee0c67060103, ((((v9539 == 1) ? 0x1 : 0x0) & ((v9448 == 1) ? 0x1 : 0x0)) & ((v9630 == 1) ? 0x1 : 0x0)))
  t468 = zext<?>(v9759)
  t469 = (v9813 + v9805)
  t470 = (v9827 ^ v9823)
  t471 = (v9829 * v9823)
  t472 = (v9840 >> 0x3c)
  t473 = (v9849 >> 0x20)
  t474 = (v9851 >> (zext<64>(extract<7:0>(v9842)) & 0x3f))
  t475 = (v9858 ^ v9836)
  t476 = (v9874 ^ v9872)
  t477 = (v9876 * v9872)
  t478 = (v9887 >> 0x3c)
  t479 = (v9896 >> 0x20)
  t480 = (v9898 >> (zext<64>(extract<7:0>(v9889)) & 0x3f))
  t481 = (v9865 * v9823)
  t482 = (v9905 ^ v9883)
  t483 = (v9916 * v9872)
  t484 = (v9923 ^ v9912)
  t485 = concat(0x12caa66946ec53, ((v9968 == 1) ? 0x1 : 0x0))
  t486 = (v9978 ^ v9976)
  t487 = (v9980 * v9976)
  t488 = (v9991 >> 0x3c)
  t489 = (v10000 >> 0x20)
  t490 = (v10002 >> (zext<64>(extract<7:0>(v9993)) & 0x3f))
  t491 = (v10009 ^ v9987)
  t492 = (v10033 * v9976)
  t493 = (v10040 ^ v9912)
  t494 = concat(0x3564c998eb9a93, ((v10059 == 1) ? 0x1 : 0x0))
  t495 = (v10069 ^ v10067)
  t496 = (v10071 * v10067)
  t497 = (v10082 >> 0x3c)
  t498 = (v10091 >> 0x20)
  t499 = (v10093 >> (zext<64>(extract<7:0>(v10084)) & 0x3f))
  t500 = (v10100 ^ v10078)
  t501 = (v10124 * v10067)
  t502 = (v10131 ^ v9912)
  t503 = concat(0xdf2725c42fc4cb, ((v10150 == 1) ? 0x1 : 0x0))
  t504 = (v9825 ^ v10154)
  t505 = (v10156 * v10154)
  t506 = (v10167 >> 0x3c)
  t507 = (v10176 >> 0x20)
  t508 = (v10178 >> (zext<64>(extract<7:0>(v10169)) & 0x3f))
  t509 = (v10185 ^ v10163)
  t510 = (v10192 * v10154)
  t511 = (v10199 ^ v9912)
  t512 = (v9387 + v10203)
  t513 = (v10253 + v10245)
  t514 = (v10263 + v2813)
  t515 = (v10305 + v10297)
  t516 = zext<?>(v10315)
  t517 = concat(extract<63:8>(v10316), (((v10059 == 1) ? 0x1 : 0x0) & ((v9968 == 1) ? 0x1 : 0x0)))
  t518 = concat(extract<63:8>(v10316), ((((v10059 == 1) ? 0x1 : 0x0) & ((v9968 == 1) ? 0x1 : 0x0)) & ((v10150 == 1) ? 0x1 : 0x0)))
  t519 = zext<?>(v10332)
  t520 = zext<?>(v10336)
  t521 = concat(0x0, ((v9448 == 1) ? 0x1 : 0x0))
  t522 = concat(0x0, (((v9448 == 1) ? 0x1 : 0x0) & ((v9630 == 1) ? 0x1 : 0x0)))
  t523 = concat(0x0, ((((v9448 == 1) ? 0x1 : 0x0) & ((v9630 == 1) ? 0x1 : 0x0)) & ((v9539 == 1) ? 0x1 : 0x0)))
  t524 = zext<?>(v10542)
  t525 = zext<?>(v10559)
  t526 = concat(0x0, ((v9968 == 1) ? 0x1 : 0x0))
  t527 = concat(0x0, (((v9968 == 1) ? 0x1 : 0x0) & ((v10150 == 1) ? 0x1 : 0x0)))
  t528 = concat(0x0, ((((v9968 == 1) ? 0x1 : 0x0) & ((v10150 == 1) ? 0x1 : 0x0)) & ((v10059 == 1) ? 0x1 : 0x0)))
  t529 = zext<?>(v10753)
  t530 = zext<?>(v10758)
  t531 = (v11007 | v8418)
  t532 = (v11009 | v8500)
  t533 = concat(0x0, ((v11090 == 0) ? 0x1 : 0x0))
  t534 = zext<?>(v11100)
  t535 = (v11126 * v11108)
  t536 = zext<?>(v11653)
  t537 = (v11808 - v11801)
  t538 = (v11810 * v11108)
  t539 = (v11818 + v11801)
  t540 = (v11852 - v11845)
  t541 = (v11862 + v11854)
  t542 = (v11903 + v11922)
  t543 = (v12127 * v11654)
  t544 = (v12135 * v12133)
  t545 = extract<127:64>((zext<?>(v12135) * 0x872ac27ee64aeb))
  t546 = (v12144 + v12129)
  t547 = (v12146 - zext<?>(v12158))
  t548 = (v12206 * v12204)
  t549 = extract<127:64>((zext<?>(v12206) * 0xc30984cce717927b))
  t550 = (v12213 * v11654)
  t551 = (v12209 + v12215)
  t552 = (v12219 - zext<?>(v12229))
  t553 = (v12235 - zext<?>(v12270))
  t554 = (v12672 * 0xfffffffffffe18f0)
  t555 = (v12674 - v12678)
  t556 = (v12688 + v12680)
  t557 = (v12702 + v12680)
  t558 = (v12720 + v12712)
  t559 = (v12734 - v12736)
  t560 = (v12764 + v12756)
  t561 = (v12746 + v12496)
  t562 = (v12804 + v12796)
  t563 = (v12848 + v12840)
  t564 = (v12680 + v10203)
  t565 = (v12910 + v12902)
  t566 = (v12672 * 0x1e710)
  t567 = (v12924 + v12736)
  t568 = (v12928 + v12678)
  t569 = (v12976 + v12968)
  t570 = (v13032 + v9704)
  t571 = (v13079 * v12672)
  t572 = (v13087 * v13093)
  t573 = (v13099 + v13095)
  t574 = (v13121 + v13113)
  t575 = (v13143 + v13135)
  t576 = (v13165 + v13157)
  t577 = (v13189 + v13187)
  t578 = (v13089 + v12678)
  t579 = (v13251 + v13243)
  t580 = (v13253 + v10361)
  t581 = extract<63:56>(v2059)
  t582 = extract<55:48>(v2059)
  t583 = extract<47:40>(v2059)
  t584 = extract<39:32>(v2059)
  t585 = extract<31:24>(v2059)
  t586 = extract<23:16>(v2059)
  t587 = extract<15:8>(v2059)
  t588 = extract<63:56>(v2050)
  t589 = extract<55:48>(v2050)
  t590 = extract<47:40>(v2050)
  t591 = extract<39:32>(v2050)
  t592 = extract<31:24>(v2050)
  t593 = extract<23:16>(v2050)
  t594 = extract<15:8>(v2050)
  t595 = extract<63:56>(v2056)
  t596 = extract<55:48>(v2056)
  t597 = extract<47:40>(v2056)
  t598 = extract<39:32>(v2056)
  t599 = extract<31:24>(v2056)
  t600 = extract<23:16>(v2056)
  t601 = extract<15:8>(v2056)
  t602 = extract<63:56>(v2048)
  t603 = extract<55:48>(v2048)
  t604 = extract<47:40>(v2048)
  t605 = extract<39:32>(v2048)
  t606 = extract<31:24>(v2048)
  t607 = extract<23:16>(v2048)
  t608 = extract<15:8>(v2048)
  t609 = extract<63:56>(v2049)
  t610 = extract<55:48>(v2049)
  t611 = extract<47:40>(v2049)
  t612 = extract<39:32>(v2049)
  t613 = extract<31:24>(v2049)
  t614 = extract<23:16>(v2049)
  t615 = extract<15:8>(v2049)
  t616 = extract<63:56>(v2055)
  t617 = extract<55:48>(v2055)
  t618 = extract<47:40>(v2055)
  t619 = extract<39:32>(v2055)
  t620 = extract<31:24>(v2055)
  t621 = extract<23:16>(v2055)
  t622 = extract<15:8>(v2055)
  t623 = extract<63:56>(v2054)
  t624 = extract<55:48>(v2054)
  t625 = extract<47:40>(v2054)
  t626 = extract<39:32>(v2054)
  t627 = extract<31:24>(v2054)
  t628 = extract<23:16>(v2054)
  t629 = extract<15:8>(v2054)
  t630 = extract<63:56>(v2051)
  t631 = extract<55:48>(v2051)
  t632 = extract<47:40>(v2051)
  t633 = extract<39:32>(v2051)
  t634 = extract<31:24>(v2051)
  t635 = extract<23:16>(v2051)
  t636 = extract<15:8>(v2051)
  t637 = extract<63:56>(v2247)
  t638 = extract<55:48>(v2247)
  t639 = extract<47:40>(v2247)
  t640 = extract<39:32>(v2247)
  t641 = extract<31:24>(v2247)
  t642 = extract<23:16>(v2247)
  t643 = extract<15:8>(v2247)
  t644 = extract<63:56>(v2058)
  t645 = extract<55:48>(v2058)
  t646 = extract<47:40>(v2058)
  t647 = extract<39:32>(v2058)
  t648 = extract<31:24>(v2058)
  t649 = extract<23:16>(v2058)
  t650 = extract<15:8>(v2058)
  t651 = extract<63:56>(v2053)
  t652 = extract<55:48>(v2053)
  t653 = extract<47:40>(v2053)
  t654 = extract<39:32>(v2053)
  t655 = extract<31:24>(v2053)
  t656 = extract<23:16>(v2053)
  t657 = extract<15:8>(v2053)
  t658 = extract<63:56>(v2057)
  t659 = extract<55:48>(v2057)
  t660 = extract<47:40>(v2057)
  t661 = extract<39:32>(v2057)
  t662 = extract<31:24>(v2057)
  t663 = extract<23:16>(v2057)
  t664 = extract<15:8>(v2057)
  t665 = extract<63:56>(v2826)
  t666 = extract<55:48>(v2826)
  t667 = extract<47:40>(v2826)
  t668 = extract<39:32>(v2826)
  t669 = extract<31:24>(v2826)
  t670 = extract<23:16>(v2826)
  t671 = extract<15:8>(v2826)
  t672 = extract<63:56>(v2972)
  t673 = extract<55:48>(v2972)
  t674 = extract<47:40>(v2972)
  t675 = extract<39:32>(v2972)
  t676 = extract<31:24>(v2972)
  t677 = extract<23:16>(v2972)
  t678 = extract<15:8>(v2972)
  t679 = extract<63:56>(v3020)
  t680 = extract<55:48>(v3020)
  t681 = extract<47:40>(v3020)
  t682 = extract<39:32>(v3020)
  t683 = extract<31:24>(v3020)
  t684 = extract<23:16>(v3020)
  t685 = extract<15:8>(v3020)
  t686 = extract<63:56>(v3033)
  t687 = extract<55:48>(v3033)
  t688 = extract<47:40>(v3033)
  t689 = extract<39:32>(v3033)
  t690 = extract<31:24>(v3033)
  t691 = extract<23:16>(v3033)
  t692 = extract<15:8>(v3033)
  t693 = extract<63:56>(v3048)
  t694 = extract<55:48>(v3048)
  t695 = extract<47:40>(v3048)
  t696 = extract<39:32>(v3048)
  t697 = extract<31:24>(v3048)
  t698 = extract<23:16>(v3048)
  t699 = extract<15:8>(v3048)
  t700 = extract<63:56>(v3061)
  t701 = extract<55:48>(v3061)
  t702 = extract<47:40>(v3061)
  t703 = extract<39:32>(v3061)
  t704 = extract<31:24>(v3061)
  t705 = extract<23:16>(v3061)
  t706 = extract<15:8>(v3061)
  t707 = extract<63:56>(v3117)
  t708 = extract<55:48>(v3117)
  t709 = extract<47:40>(v3117)
  t710 = extract<39:32>(v3117)
  t711 = extract<31:24>(v3117)
  t712 = extract<23:16>(v3117)
  t713 = extract<15:8>(v3117)
  t714 = extract<31:0>((v3087 + v3342))
  t715 = (v3344 & 0x3ffffff)
  t716 = (v3347 - 0x2d0)
  t717 = (extract<31:0>(v3357) + extract<31:0>(v3379))
  t718 = (v3381 & 0x3ffffff)
  t719 = (extract<31:0>(v3429) & extract<31:0>(v3379))
  t720 = (v3431 + extract<31:0>(v3408))
  t721 = extract<31:0>(v3087)
  t722 = (v3955 & 0x7fffff)
  t723 = extract<31:0>((0x2d8 + v3087))
  t724 = (v3966 & 0x7fffff)
  t725 = extract<31:0>(v3979)
  t726 = (v3986 & 0x7fffff)
  t727 = (v3969 - v3958)
  t728 = (extract<31:0>(v3979) + zext<?>(v3999))
  t729 = (v4005 & 0x7fffff)
  t730 = (v4030 - v3989)
  t731 = (extract<31:0>(v4038) + zext<?>(v4047))
  t732 = extract<63:56>(v4076)
  t733 = extract<55:48>(v4076)
  t734 = extract<47:40>(v4076)
  t735 = extract<39:32>(v4076)
  t736 = extract<31:24>(v4076)
  t737 = extract<23:16>(v4076)
  t738 = extract<15:8>(v4076)
  t739 = extract<31:0>(v4165)
  t740 = (v4167 & 0x7fffff)
  t741 = extract<31:24>(v4170)
  t742 = extract<23:16>(v4170)
  t743 = extract<15:8>(v4170)
  t744 = (v4194 & 0x2fc813)
  t745 = extract<31:0>((v4198 * 0x2))
  t746 = extract<31:0>((v4165 + v4239))
  t747 = (v4241 & 0x7fffff)
  t748 = -(v4236)
  t749 = extract<31:0>((v4165 + v4253))
  t750 = (v4261 + 0x6fc813)
  t751 = (v4264 & 0x7fffff)
  t752 = extract<31:0>(v4283)
  t753 = (v4290 & 0x7fffff)
  t754 = extract<31:24>(v4295)
  t755 = extract<23:16>(v4295)
  t756 = extract<15:8>(v4295)
  t757 = extract<63:56>(v4312)
  t758 = extract<55:48>(v4312)
  t759 = extract<47:40>(v4312)
  t760 = extract<39:32>(v4312)
  t761 = extract<31:24>(v4312)
  t762 = extract<23:16>(v4312)
  t763 = extract<15:8>(v4312)
  t764 = extract<31:0>(v4312)
  t765 = (v4341 & 0x3c633d)
  t766 = (v4244 - 0x6fc813)
  t767 = (v4273 - v4244)
  t768 = extract<31:0>((v4367 + v4293))
  t769 = extract<63:56>(v4293)
  t770 = extract<55:48>(v4293)
  t771 = extract<47:40>(v4293)
  t772 = extract<39:32>(v4293)
  t773 = extract<31:24>(v4293)
  t774 = extract<23:16>(v4293)
  t775 = extract<15:8>(v4293)
  t776 = extract<31:0>((v4387 + v4402))
  t777 = (v4404 - v4344)
  t778 = (v4409 - extract<31:0>(v4384))
  t779 = (v4404 & 0x7fffff)
  t780 = (v4418 & 0x7fffff)
  t781 = extract<63:56>(v4461)
  t782 = extract<55:48>(v4461)
  t783 = extract<47:40>(v4461)
  t784 = extract<39:32>(v4461)
  t785 = extract<31:24>(v4461)
  t786 = extract<23:16>(v4461)
  t787 = extract<15:8>(v4461)
  t788 = extract<63:56>(v4483)
  t789 = extract<55:48>(v4483)
  t790 = extract<47:40>(v4483)
  t791 = extract<39:32>(v4483)
  t792 = extract<31:24>(v4483)
  t793 = extract<23:16>(v4483)
  t794 = extract<15:8>(v4483)
  t795 = extract<31:0>(v4483)
  t796 = (v4501 & 0x3d785)
  t797 = (v4386 & 0x7fffff)
  t798 = (extract<31:0>(v4526) & extract<31:0>(v4367))
  t799 = (v4443 - 0x5e319e)
  t800 = (extract<31:0>(v4551) | v4528)
  t801 = (v4451 - v4443)
  t802 = (v4344 + extract<31:0>(v4384))
  t803 = -(v4578)
  t804 = (v4587 & 0x7fffff)
  t805 = (extract<31:0>(v4610) & extract<31:0>(v4384))
  t806 = (v4612 | extract<31:0>(v4576))
  t807 = (v4620 + v4504)
  t808 = (v4553 + extract<31:0>(v4468))
  t809 = (v4637 - v4628)
  t810 = (v4646 + 0x3ebc2)
  t811 = extract<63:56>(v4680)
  t812 = extract<55:48>(v4680)
  t813 = extract<47:40>(v4680)
  t814 = extract<39:32>(v4680)
  t815 = extract<31:24>(v4680)
  t816 = extract<23:16>(v4680)
  t817 = extract<15:8>(v4680)
  t818 = (v4768 & 0xea292)
  t819 = extract<31:0>((v4772 * 0x2))
  t820 = (0xea292 + extract<31:0>(v4165))
  t821 = (v4784 & 0x7fffff)
  t822 = -(v4781)
  t823 = (extract<31:0>(v4165) + v4801)
  t824 = (v4810 + 0xea292)
  t825 = (v4819 & 0x7fffff)
  t826 = extract<31:0>(v4836)
  t827 = (v4838 & 0x5fe258)
  t828 = (v4828 - v4793)
  t829 = (v4793 - v4170)
  t830 = extract<31:0>(v4389)
  t831 = ((v4874 + 0x2ff12c) + zext<?>(v4868))
  t832 = (v4877 - v4841)
  t833 = (v4888 - extract<31:0>(v4864))
  t834 = (v4897 & 0x7fffff)
  t835 = extract<31:0>(v4930)
  t836 = (v4932 & 0x59c6)
  t837 = (v4877 & 0x7fffff)
  t838 = (v4841 | extract<31:0>(v4864))
  t839 = -(v4951)
  t840 = (v4959 & 0x7fffff)
  t841 = (extract<31:0>(v4982) & extract<31:0>(v4864))
  t842 = (v4922 - v4943)
  t843 = (extract<31:0>(v5007) | v4984)
  t844 = (v5009 | v4935)
  t845 = (v4943 - v4295)
  t846 = (extract<31:0>(v5033) + zext<?>(v5027))
  t847 = (v5035 - v5017)
  t848 = (v5044 + 0x22ce3)
  t849 = extract<63:56>(v5078)
  t850 = extract<55:48>(v5078)
  t851 = extract<47:40>(v5078)
  t852 = extract<39:32>(v5078)
  t853 = extract<31:24>(v5078)
  t854 = extract<23:16>(v5078)
  t855 = extract<15:8>(v5078)
  t856 = extract<31:0>(v5158)
  t857 = (v5160 & 0x2aa63b)
  t858 = extract<31:0>((v5164 * 0x2))
  t859 = extract<31:0>((v5158 + v5156))
  t860 = (v5174 & 0x7fffff)
  t861 = -(v5171)
  t862 = extract<31:0>((v5158 + v5186))
  t863 = (v5194 + 0x2aa63b)
  t864 = (v5197 & 0x7fffff)
  t865 = extract<31:0>(v5214)
  t866 = (v5216 & 0x102b34)
  t867 = (v5177 - 0x2aa63b)
  t868 = (v5206 - v5177)
  t869 = extract<31:0>((v5242 + v5261))
  t870 = extract<31:0>((v5264 + v5266))
  t871 = (v5268 - v5219)
  t872 = (v5273 - extract<31:0>(v5259))
  t873 = (v5268 & 0x7fffff)
  t874 = (v5282 & 0x7fffff)
  t875 = (v5323 & 0x3bc2b)
  t876 = (v5307 - 0x48159a)
  t877 = (v5263 & 0x7fffff)
  t878 = (extract<31:0>(v5365) & extract<31:0>(v5242))
  t879 = (v5367 | extract<31:0>(v5349))
  t880 = (v5219 | extract<31:0>(v5259))
  t881 = (extract<31:0>(v5398) & extract<31:0>(v5259))
  t882 = (v5315 - v5307)
  t883 = (extract<31:0>(v5423) | v5400)
  t884 = (v5425 + v5326)
  t885 = (v5375 + extract<31:0>(v5442))
  t886 = (v5444 - v5433)
  t887 = (v5453 + 0x3de15)
  t888 = extract<63:56>(v5487)
  t889 = extract<55:48>(v5487)
  t890 = extract<47:40>(v5487)
  t891 = extract<39:32>(v5487)
  t892 = extract<31:24>(v5487)
  t893 = extract<23:16>(v5487)
  t894 = extract<15:8>(v5487)
  t895 = extract<31:0>(v5571)
  t896 = (v5573 & 0x1a5628)
  t897 = extract<31:0>((v5577 * 0x2))
  t898 = extract<31:0>((0x5a5628 + v5571))
  t899 = (v5589 & 0x7fffff)
  t900 = -(v5586)
  t901 = extract<31:0>((v5571 + v5601))
  t902 = (v5609 + 0x5a5628)
  t903 = (v5612 & 0x7fffff)
  t904 = (v5629 & 0x50f40b)
  t905 = (v5621 - v5592)
  t906 = (v5592 - v4170)
  t907 = extract<31:0>(v5665)
  t908 = ((v5667 + 0x687a05) + zext<?>(v5659))
  t909 = (v5670 - v5632)
  t910 = (v5681 - extract<31:0>(v5655))
  t911 = (v5690 & 0x7fffff)
  t912 = (extract<31:0>(v5723) & 0x12831)
  t913 = (v5670 & 0x7fffff)
  t914 = (v5715 - v5733)
  t915 = (v5632 + extract<31:0>(v5655))
  t916 = -(v5758)
  t917 = (v5767 & 0x7fffff)
  t918 = (extract<31:0>(v5790) & extract<31:0>(v5655))
  t919 = (v5792 | extract<31:0>(v5756))
  t920 = (v5800 + v5725)
  t921 = (v5733 - v4295)
  t922 = extract<31:0>(v5442)
  t923 = (v5825 + zext<?>(v5819))
  t924 = (v5828 - v5808)
  t925 = (v5837 + 0x9418)
  t926 = extract<63:56>(v5871)
  t927 = extract<55:48>(v5871)
  t928 = extract<47:40>(v5871)
  t929 = extract<39:32>(v5871)
  t930 = extract<31:24>(v5871)
  t931 = extract<23:16>(v5871)
  t932 = extract<15:8>(v5871)
  t933 = extract<31:0>(v5947)
  t934 = (v5949 & 0x324141)
  t935 = extract<31:0>((v5953 * 0x2))
  t936 = extract<31:0>((v5947 + v5965))
  t937 = (v5967 & 0x7fffff)
  t938 = -(v5962)
  t939 = extract<31:0>((v5947 + v5979))
  t940 = (v5987 + 0x724141)
  t941 = (v5990 & 0x7fffff)
  t942 = (v6007 & 0x61edc3)
  t943 = (v5970 - 0x724141)
  t944 = (v5999 - v5970)
  t945 = extract<31:0>((v6033 + v5665))
  t946 = extract<31:0>((v6053 + v6055))
  t947 = (v6057 - v6010)
  t948 = (v6062 - extract<31:0>(v6050))
  t949 = (v6057 & 0x7fffff)
  t950 = (v6071 & 0x7fffff)
  t951 = (extract<31:0>(v6112) & 0x2f034)
  t952 = (v6096 - 0x30f6e1)
  t953 = (v6052 & 0x7fffff)
  t954 = (extract<31:0>(v6153) & extract<31:0>(v6033))
  t955 = (v6155 | extract<31:0>(v6137))
  t956 = (v6104 - v6096)
  t957 = (v6010 + extract<31:0>(v6050))
  t958 = -(v6194)
  t959 = (v6203 & 0x7fffff)
  t960 = (extract<31:0>(v6226) & extract<31:0>(v6050))
  t961 = (v6228 | extract<31:0>(v6192))
  t962 = (v6236 | v6114)
  t963 = (v6163 + extract<31:0>(v6252))
  t964 = (v6254 - v6244)
  t965 = (v6263 + 0x1781a)
  t966 = extract<63:56>(v6297)
  t967 = extract<55:48>(v6297)
  t968 = extract<47:40>(v6297)
  t969 = extract<39:32>(v6297)
  t970 = extract<31:24>(v6297)
  t971 = extract<23:16>(v6297)
  t972 = extract<15:8>(v6297)
  t973 = extract<31:0>(v6381)
  t974 = (v6383 & 0xc3bdf)
  t975 = extract<31:0>((v6387 * 0x2))
  t976 = extract<31:0>((0x4c3bdf + v6381))
  t977 = (v6399 & 0x7fffff)
  t978 = -(v6396)
  t979 = extract<31:0>((v6381 + v6411))
  t980 = (v6419 + 0x4c3bdf)
  t981 = (v6422 & 0x7fffff)
  t982 = extract<31:0>(v6439)
  t983 = (v6441 & 0x7dea25)
  t984 = (v6431 - v6402)
  t985 = (v6402 - v4170)
  t986 = ((extract<31:0>(v6477) + 0x7ef512) + zext<?>(v6471))
  t987 = (v6479 - v6444)
  t988 = (v6505 - extract<31:0>(v6467))
  t989 = (v6514 & 0x7fffff)
  t990 = (extract<31:0>(v6547) & 0x3864b)
  t991 = (v6479 & 0x7fffff)
  t992 = (v6539 - v6557)
  t993 = (v6444 + extract<31:0>(v6467))
  t994 = -(v6582)
  t995 = (v6591 & 0x7fffff)
  t996 = (extract<31:0>(v6614) & extract<31:0>(v6467))
  t997 = (v6616 | extract<31:0>(v6580))
  t998 = (v6624 + v6549)
  t999 = (v6557 - v4295)
  t1000 = extract<31:0>(v6252)
  t1001 = (v6649 + zext<?>(v6643))
  t1002 = (v6652 - v6632)
  t1003 = (v6661 + 0x3c325)
  t1004 = extract<63:56>(v6695)
  t1005 = extract<55:48>(v6695)
  t1006 = extract<47:40>(v6695)
  t1007 = extract<39:32>(v6695)
  t1008 = extract<31:24>(v6695)
  t1009 = extract<23:16>(v6695)
  t1010 = extract<15:8>(v6695)
  t1011 = extract<31:0>(v6773)
  t1012 = (v6775 & 0x1e0f38)
  t1013 = extract<31:0>((v6779 * 0x2))
  t1014 = extract<31:0>((v6773 + v6789))
  t1015 = (v6791 & 0x7fffff)
  t1016 = -(v6786)
  t1017 = extract<31:0>((v6773 + v6803))
  t1018 = (v6811 + 0x5e0f38)
  t1019 = (v6814 & 0x7fffff)
  t1020 = extract<31:0>(v6831)
  t1021 = (v6833 & 0x139d0b)
  t1022 = (v6794 - 0x5e0f38)
  t1023 = (v6823 - v6794)
  t1024 = extract<31:0>((v6859 + v6878))
  t1025 = extract<31:0>((v6881 + v6883))
  t1026 = (v6885 - v6836)
  t1027 = (v6890 - extract<31:0>(v6876))
  t1028 = (v6885 & 0x7fffff)
  t1029 = (v6899 & 0x7fffff)
  t1030 = (extract<31:0>(v6940) & 0x29b1)
  t1031 = (v6880 & 0x7fffff)
  t1032 = (extract<31:0>(v6964) & extract<31:0>(v6859))
  t1033 = (v6924 - 0x49ce85)
  t1034 = (extract<31:0>(v6989) | v6966)
  t1035 = (v6932 - v6924)
  t1036 = (v6836 + extract<31:0>(v6876))
  t1037 = (extract<31:0>(v7032) & extract<31:0>(v6876))
  t1038 = (v7034 | extract<31:0>(v7014))
  t1039 = (v7042 + v6942)
  t1040 = (v6991 + extract<31:0>(v7059))
  t1041 = (v7061 - v7050)
  t1042 = (v7070 + 0x214d8)
  t1043 = extract<63:56>(v7104)
  t1044 = extract<55:48>(v7104)
  t1045 = extract<47:40>(v7104)
  t1046 = extract<39:32>(v7104)
  t1047 = extract<31:24>(v7104)
  t1048 = extract<23:16>(v7104)
  t1049 = extract<15:8>(v7104)
  t1050 = (v7186 & 0x3bd567)
  t1051 = extract<31:0>((v7190 * 0x2))
  t1052 = extract<31:0>((0x7bd567 + v6773))
  t1053 = (v7202 & 0x7fffff)
  t1054 = -(v7199)
  t1055 = extract<31:0>((v6773 + v7214))
  t1056 = (v7222 + 0x7bd567)
  t1057 = (v7225 & 0x7fffff)
  t1058 = (v7242 & 0x5c34b1)
  t1059 = (v7234 - v7205)
  t1060 = (v7205 - v4170)
  t1061 = ((extract<31:0>(v7278) + 0x2e1a58) + zext<?>(v7272))
  t1062 = (v7280 - v7245)
  t1063 = (v7291 - extract<31:0>(v7268))
  t1064 = (v7300 & 0x7fffff)
  t1065 = (extract<31:0>(v7333) & 0x3b650)
  t1066 = (v7280 & 0x7fffff)
  t1067 = (v7245 + extract<31:0>(v7268))
  t1068 = -(v7351)
  t1069 = (v7360 & 0x7fffff)
  t1070 = (extract<31:0>(v7383) & extract<31:0>(v7268))
  t1071 = (v7325 - v7343)
  t1072 = extract<63:56>(v7414)
  t1073 = extract<55:48>(v7414)
  t1074 = extract<47:40>(v7414)
  t1075 = extract<39:32>(v7414)
  t1076 = extract<31:24>(v7414)
  t1077 = extract<23:16>(v7414)
  t1078 = extract<15:8>(v7414)
  t1079 = (extract<31:0>(v7408) | v7385)
  t1080 = (v7427 | v7335)
  t1081 = (v7343 - v4295)
  t1082 = extract<31:0>(v7059)
  t1083 = (v7451 + zext<?>(v7445))
  t1084 = (v7454 - v7435)
  t1085 = (v7463 + 0x1db28)
  t1086 = extract<63:56>(v7497)
  t1087 = extract<55:48>(v7497)
  t1088 = extract<47:40>(v7497)
  t1089 = extract<39:32>(v7497)
  t1090 = extract<31:24>(v7497)
  t1091 = extract<23:16>(v7497)
  t1092 = extract<15:8>(v7497)
  t1093 = (v7658 & 0x129d84)
  t1094 = extract<31:0>((v7662 * 0x2))
  t1095 = extract<31:0>((v6773 + v7656))
  t1096 = (v7674 & 0x7fffff)
  t1097 = -(v7671)
  t1098 = extract<31:0>((v6773 + v7686))
  t1099 = (v7694 + 0x129d84)
  t1100 = (v7697 & 0x7fffff)
  t1101 = (extract<31:0>(v7714) & 0x48d124)
  t1102 = (v7677 - 0x129d84)
  t1103 = (v7706 - v7677)
  t1104 = (extract<31:0>(v7758) + extract<31:0>(v7739))
  t1105 = extract<31:0>((v7761 + v7769))
  t1106 = (v7771 & 0x7fffff)
  t1107 = (v7771 - v7716)
  t1108 = (v7786 - extract<31:0>(v7756))
  t1109 = (0x7fffff & v7795)
  t1110 = (extract<31:0>(v7826) & 0x126f8)
  t1111 = (v7778 - 0x246892)
  t1112 = (v7760 & 0x7fffff)
  t1113 = (extract<31:0>(v7867) & extract<31:0>(v7739))
  t1114 = (v7869 | extract<31:0>(v7851))
  t1115 = (v7716 | extract<31:0>(v7756))
  t1116 = -(v7887)
  t1117 = (v7895 & 0x7fffff)
  t1118 = (extract<31:0>(v7920) & extract<31:0>(v7756))
  t1119 = (v7804 - v7778)
  t1120 = extract<63:56>(v7951)
  t1121 = extract<55:48>(v7951)
  t1122 = extract<47:40>(v7951)
  t1123 = extract<39:32>(v7951)
  t1124 = extract<31:24>(v7951)
  t1125 = extract<23:16>(v7951)
  t1126 = extract<15:8>(v7951)
  t1127 = (extract<31:0>(v7945) | v7922)
  t1128 = (v7964 | v7828)
  t1129 = (v7877 + extract<31:0>(v4461))
  t1130 = (v7980 - v7972)
  t1131 = (v7989 + 0x937c)
  t1132 = extract<63:56>(v8061)
  t1133 = extract<55:48>(v8061)
  t1134 = extract<47:40>(v8061)
  t1135 = extract<39:32>(v8061)
  t1136 = extract<31:24>(v8061)
  t1137 = extract<23:16>(v8061)
  t1138 = extract<15:8>(v8061)
  t1139 = extract<63:56>(v8418)
  t1140 = extract<55:48>(v8418)
  t1141 = extract<47:40>(v8418)
  t1142 = extract<39:32>(v8418)
  t1143 = extract<31:24>(v8418)
  t1144 = extract<23:16>(v8418)
  t1145 = extract<15:8>(v8418)
  t1146 = extract<63:56>(v8500)
  t1147 = extract<55:48>(v8500)
  t1148 = extract<47:40>(v8500)
  t1149 = extract<39:32>(v8500)
  t1150 = extract<31:24>(v8500)
  t1151 = extract<23:16>(v8500)
  t1152 = extract<15:8>(v8500)
  t1153 = extract<63:56>(v8635)
  t1154 = extract<55:48>(v8635)
  t1155 = extract<47:40>(v8635)
  t1156 = extract<39:32>(v8635)
  t1157 = extract<31:24>(v8635)
  t1158 = extract<23:16>(v8635)
  t1159 = extract<15:8>(v8635)
  t1160 = (extract<31:0>(v8653) & extract<31:0>(v8566))
  t1161 = extract<63:56>(v8767)
  t1162 = extract<55:48>(v8767)
  t1163 = extract<47:40>(v8767)
  t1164 = extract<39:32>(v8767)
  t1165 = extract<31:24>(v8655)
  t1166 = extract<23:16>(v8655)
  t1167 = extract<15:8>(v8655)
  t1168 = extract<63:56>(v8791)
  t1169 = extract<55:48>(v8791)
  t1170 = extract<47:40>(v8791)
  t1171 = extract<39:32>(v8791)
  t1172 = extract<31:24>(v8791)
  t1173 = extract<23:16>(v8791)
  t1174 = extract<15:8>(v8791)
  t1175 = extract<63:56>(v9180)
  t1176 = extract<55:48>(v9180)
  t1177 = extract<47:40>(v9180)
  t1178 = extract<39:32>(v9180)
  t1179 = extract<31:24>(v9180)
  t1180 = extract<23:16>(v9180)
  t1181 = extract<15:8>(v9180)
  t1182 = (v9433 - v9440)
  t1183 = ((v9448 == 1) ? 0x1 : 0x0)
  t1184 = extract<63:56>(v9500)
  t1185 = extract<55:48>(v9500)
  t1186 = extract<47:40>(v9500)
  t1187 = extract<39:32>(v9500)
  t1188 = extract<31:24>(v9500)
  t1189 = extract<23:16>(v9500)
  t1190 = extract<15:8>(v9500)
  t1191 = (v9524 - v9531)
  t1192 = ((v9539 == 1) ? 0x1 : 0x0)
  t1193 = extract<63:56>(v9591)
  t1194 = extract<55:48>(v9591)
  t1195 = extract<47:40>(v9591)
  t1196 = extract<39:32>(v9591)
  t1197 = extract<31:24>(v9591)
  t1198 = extract<23:16>(v9591)
  t1199 = extract<15:8>(v9591)
  t1200 = (v9615 - v9622)
  t1201 = extract<63:56>(v9680)
  t1202 = extract<55:48>(v9680)
  t1203 = extract<47:40>(v9680)
  t1204 = extract<39:32>(v9680)
  t1205 = extract<31:24>(v9680)
  t1206 = extract<23:16>(v9680)
  t1207 = extract<15:8>(v9680)
  t1208 = extract<63:56>(v9704)
  t1209 = extract<55:48>(v9704)
  t1210 = extract<47:40>(v9704)
  t1211 = extract<39:32>(v9704)
  t1212 = extract<31:24>(v9704)
  t1213 = extract<23:16>(v9704)
  t1214 = extract<15:8>(v9704)
  t1215 = ((((v9539 == 1) ? 0x1 : 0x0) & ((v9448 == 1) ? 0x1 : 0x0)) & ((v9630 == 1) ? 0x1 : 0x0))
  t1216 = zext<?>(v9758)
  t1217 = (v9953 - v9960)
  t1218 = ((v9968 == 1) ? 0x1 : 0x0)
  t1219 = extract<63:56>(v10020)
  t1220 = extract<55:48>(v10020)
  t1221 = extract<47:40>(v10020)
  t1222 = extract<39:32>(v10020)
  t1223 = extract<31:24>(v10020)
  t1224 = extract<23:16>(v10020)
  t1225 = extract<15:8>(v10020)
  t1226 = (v10044 - v10051)
  t1227 = extract<63:56>(v10111)
  t1228 = extract<55:48>(v10111)
  t1229 = extract<47:40>(v10111)
  t1230 = extract<39:32>(v10111)
  t1231 = extract<31:24>(v10111)
  t1232 = extract<23:16>(v10111)
  t1233 = extract<15:8>(v10111)
  t1234 = (v10135 - v10142)
  t1235 = extract<63:56>(v10203)
  t1236 = extract<55:48>(v10203)
  t1237 = extract<47:40>(v10203)
  t1238 = extract<39:32>(v10203)
  t1239 = extract<31:24>(v10203)
  t1240 = extract<23:16>(v10203)
  t1241 = extract<15:8>(v10203)
  t1242 = extract<31:0>(v10061)
  t1243 = extract<31:0>(v10152)
  t1244 = ((((v10059 == 1) ? 0x1 : 0x0) & ((v9968 == 1) ? 0x1 : 0x0)) & ((v10150 == 1) ? 0x1 : 0x0))
  t1245 = zext<?>(v10335)
  t1246 = extract<63:56>(v10361)
  t1247 = extract<55:48>(v10361)
  t1248 = extract<47:40>(v10361)
  t1249 = extract<39:32>(v10361)
  t1250 = extract<31:24>(v10361)
  t1251 = extract<23:16>(v10361)
  t1252 = extract<15:8>(v10361)
  t1253 = extract<63:56>(v10459)
  t1254 = extract<55:48>(v10459)
  t1255 = extract<47:40>(v10459)
  t1256 = extract<39:32>(v10459)
  t1257 = extract<31:24>(v10459)
  t1258 = extract<23:16>(v10459)
  t1259 = extract<15:8>(v10459)
  t1260 = extract<31:0>(v10535)
  t1261 = ((((v9448 == 1) ? 0x1 : 0x0) & ((v9630 == 1) ? 0x1 : 0x0)) & ((v9539 == 1) ? 0x1 : 0x0))
  t1262 = zext<?>(v10558)
  t1263 = ((((v9968 == 1) ? 0x1 : 0x0) & ((v10150 == 1) ? 0x1 : 0x0)) & ((v10059 == 1) ? 0x1 : 0x0))
  t1264 = zext<?>(v10752)
  t1265 = (v10753 | 0x60103af)
  t1266 = extract<63:56>(v10994)
  t1267 = extract<55:48>(v10994)
  t1268 = extract<47:40>(v10994)
  t1269 = extract<39:32>(v10994)
  t1270 = extract<31:24>(v10994)
  t1271 = extract<23:16>(v10994)
  t1272 = extract<15:8>(v10994)
  t1273 = (extract<31:0>(v11096) & 0xff)
  t1274 = extract<63:56>(v11108)
  t1275 = extract<55:48>(v11108)
  t1276 = extract<47:40>(v11108)
  t1277 = extract<39:32>(v11108)
  t1278 = extract<31:24>(v11100)
  t1279 = extract<23:16>(v11100)
  t1280 = extract<15:8>(v11100)
  t1281 = extract<63:56>(v11132)
  t1282 = extract<55:48>(v11132)
  t1283 = extract<47:40>(v11132)
  t1284 = extract<39:32>(v11132)
  t1285 = extract<31:24>(v11132)
  t1286 = extract<23:16>(v11132)
  t1287 = extract<15:8>(v11132)
  t1288 = extract<63:56>(v11368)
  t1289 = extract<55:48>(v11368)
  t1290 = extract<47:40>(v11368)
  t1291 = extract<39:32>(v11368)
  t1292 = extract<31:24>(v11368)
  t1293 = extract<23:16>(v11368)
  t1294 = extract<15:8>(v11368)
  t1295 = extract<31:0>(v11368)
  t1296 = extract<63:56>(v11658)
  t1297 = extract<55:48>(v11658)
  t1298 = extract<47:40>(v11658)
  t1299 = extract<39:32>(v11658)
  t1300 = extract<31:24>(v11658)
  t1301 = extract<23:16>(v11658)
  t1302 = extract<15:8>(v11658)
  t1303 = extract<63:56>(v11671)
  t1304 = extract<55:48>(v11671)
  t1305 = extract<47:40>(v11671)
  t1306 = extract<39:32>(v11671)
  t1307 = extract<31:24>(v11671)
  t1308 = extract<23:16>(v11671)
  t1309 = extract<15:8>(v11671)
  t1310 = extract<63:56>(v11708)
  t1311 = extract<55:48>(v11708)
  t1312 = extract<47:40>(v11708)
  t1313 = extract<39:32>(v11708)
  t1314 = extract<31:24>(v11708)
  t1315 = extract<23:16>(v11708)
  t1316 = extract<15:8>(v11708)
  t1317 = extract<63:56>(v11822)
  t1318 = extract<55:48>(v11822)
  t1319 = extract<47:40>(v11822)
  t1320 = extract<39:32>(v11822)
  t1321 = extract<31:24>(v11822)
  t1322 = extract<23:16>(v11822)
  t1323 = extract<15:8>(v11822)
  t1324 = extract<63:56>(v11926)
  t1325 = extract<55:48>(v11926)
  t1326 = extract<47:40>(v11926)
  t1327 = extract<39:32>(v11926)
  t1328 = extract<31:24>(v11926)
  t1329 = extract<23:16>(v11926)
  t1330 = extract<15:8>(v11926)
  t1331 = extract<63:56>(v12026)
  t1332 = extract<55:48>(v12026)
  t1333 = extract<47:40>(v12026)
  t1334 = extract<39:32>(v12026)
  t1335 = extract<31:24>(v12026)
  t1336 = extract<23:16>(v12026)
  t1337 = extract<15:8>(v12026)
  t1338 = extract<63:56>(v12470)
  t1339 = extract<55:48>(v12470)
  t1340 = extract<47:40>(v12470)
  t1341 = extract<39:32>(v12470)
  t1342 = extract<31:24>(v12470)
  t1343 = extract<23:16>(v12470)
  t1344 = extract<15:8>(v12470)
  t1345 = extract<63:56>(v12986)
  t1346 = extract<55:48>(v12986)
  t1347 = extract<47:40>(v12986)
  t1348 = extract<39:32>(v12986)
  t1349 = extract<31:24>(v12986)
  t1350 = extract<23:16>(v12986)
  t1351 = extract<15:8>(v12986)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180229f66: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180229f7b: movaps xmm0, xmmword ptr [rip - 0x84582]
    zmm0 = 0x2e8eeba391bc0f323285442447ca4d80;

    // 0x180b29e7e: mov rbp, rsp
    rbp = v2791;

    // 0x180b29e88: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b29e93: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b29eb4: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2752;

    // 0x180b29ef4: mov rsi, rdx
    rsi = v2923;

    // 0x180b29ef7: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180b29f03: add rax, qword ptr [r12 + 0xa0]
    rax = t1;

    // 0x180b29f12: mov rcx, rdx
    rcx = v2948;

    // 0x180b29f15: mov r13, rdx
    r13 = v2948;

    // 0x180b29f18: sub rcx, rax
    rcx = t2;

    // 0x180b29f25: add rdx, rcx
    rdx = t3;

    // 0x180b29f28: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180b29f35: mov r10, rsi
    r10 = v2925;

    // 0x180b29f38: add rdx, rax
    rdx = v2940;

    // 0x180b29f54: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b29f63: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b29f72: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180b29f7a: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180b29f89: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180b29fa7: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180b29fcd: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180b29fd5: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180b2a02a: mov rsi, rdi
    rsi = v3115;

    // 0x180b2a02d: mov r9, rdi
    r9 = v3115;

    // 0x180b2a046: mov r8, rsi
    r8 = v3223;

    // 0x180b2a04d: or rdx, r8
    rdx = v3177;

    // 0x180b2a050: mov r8, r9
    r8 = v3186;

    // 0x180b2a07b: or rdx, r9
    rdx = v3296;

    // 0x180b2a07e: mov rsi, r13
    rsi = v2952;

    // 0x180b2a097: lea ecx, [rax + rdx]
    rcx = t4;

    // 0x180b2a09a: and ecx, r11d
    rcx = t5;

    // 0x180b2a09d: mov rsi, rax
    rsi = v3087;

    // 0x180b2a0a0: shr rsi, 0x1a
    rsi = t6;

    // 0x180b2a0a8: setb dil
    rdi = t7;

    // 0x180b2a0ac: add esi, edi
    rsi = t8;

    // 0x180b2a0ae: mov rdx, rsi
    rdx = v3382;

    // 0x180b2a0b1: shl rdx, 0x1a
    rdx = t9;

    // 0x180b2a0b5: or rcx, rdx
    rcx = t10;

    // 0x180b2a0b8: mov rdx, rax
    rdx = v3087;

    // 0x180b2a0bb: shr rdx, 0x34
    rdx = t11;

    // 0x180b2a0c8: sete r8b
    r8 = t12;

    // 0x180b2a0cc: and r8d, edi
    r8 = t13;

    // 0x180b2a0cf: add r8d, edx
    r8 = t14;

    // 0x180b2a0d2: shl r8, 0x34
    r8 = t15;

    // 0x180b2a0d6: and rcx, rbx
    rcx = t16;

    // 0x180b2a0d9: or rcx, r8
    rcx = t17;

    // 0x180b2a0ec: sub rdx, rcx
    rdx = t18;

    // 0x180b2a0f9: add rsi, rdx
    rsi = t19;

    // 0x180b2a129: mov r11, r15
    r11 = v2865;

    // 0x180b2a130: mov rdx, r13
    rdx = v2952;

    // 0x180b2a133: sub rdx, rcx
    rdx = t20;

    // 0x180b2a136: add rcx, rsi
    rcx = v3462;

    // 0x180b2a139: sub rdx, rsi
    rdx = v3561;

    // 0x180b2a140: mov r8, rdi
    r8 = v3557;

    // 0x180b2a15a: mov rcx, rdx
    rcx = v3602;

    // 0x180b2a15d: mov rdi, rdx
    rdi = v3602;

    // 0x180b2a176: mov rsi, rcx
    rsi = v3654;

    // 0x180b2a17d: or r9, rsi
    r9 = v3608;

    // 0x180b2a180: mov rsi, rdi
    rsi = v3617;

    // 0x180b2a1a8: or r9, rdi
    r9 = v3727;

    // 0x180b2a1ab: mov r15, r9
    r15 = v3734;

    // 0x180b2a1c9: mov rdx, rsi
    rdx = v3763;

    // 0x180b2a1cf: mov rcx, rdx
    rcx = v3767;

    // 0x180b2a1d2: mov r9, rdx
    r9 = v3767;

    // 0x180b2a1e5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2893;

    // 0x180b2a1ec: or rcx, r8
    rcx = v3797;

    // 0x180b2a1ef: imul rdx, rcx
    rdx = v3789;

    // 0x180b2a1f3: mov rdi, rcx
    rdi = v3799;

    // 0x180b2a210: mov rcx, r9
    rcx = v3777;

    // 0x180b2a227: imul rdx, rdi
    rdx = v3871;

    // 0x180b2a23f: imul rsi, rdi
    rsi = v3921;

    // 0x180b2a24e: mov ecx, eax
    rcx = t21;

    // 0x180b2a250: and ecx, ebx
    rcx = t22;

    // 0x180b2a252: lea r8d, [rax + 0x2d8]
    r8 = t23;

    // 0x180b2a259: and r8d, ebx
    r8 = t24;

    // 0x180b2a25c: mov rdx, rax
    rdx = v3087;

    // 0x180b2a25f: shr rdx, 0x17
    rdx = t25;

    // 0x180b2a263: mov esi, edx
    rsi = t26;

    // 0x180b2a265: and esi, ebx
    rsi = t27;

    // 0x180b2a26a: adc edx, 0
    rdx = t28;

    // 0x180b2a26d: mov ecx, edx
    rcx = t28;

    // 0x180b2a26f: shl rdx, 0x17
    rdx = t29;

    // 0x180b2a273: or r8, rdx
    r8 = t30;

    // 0x180b2a276: and ecx, ebx
    rcx = t31;

    // 0x180b2a278: shr rax, 0x2e
    rax = t32;

    // 0x180b2a27e: adc eax, 0
    rax = t33;

    // 0x180b2a281: shl rax, 0x2e
    rax = t34;

    // 0x180b2a285: and r8, r13
    r8 = t35;

    // 0x180b2a288: or r8, rax
    r8 = t36;

    // 0x180b2a2a3: mov rax, r9
    rax = v3777;

    // 0x180b2a2b6: imul rcx, rdi
    rcx = v4126;

    // 0x180b2a2c7: mov r9, qword ptr [rbp - 0x38]
    r9 = v2972;

    // 0x180b2a2cb: mov eax, r9d
    rax = t37;

    // 0x180b2a2ce: and eax, ebx
    rax = t38;

    // 0x180b2a2d8: mov ecx, r9d
    rcx = t39;

    // 0x180b2a2db: and ecx, 0x2fc813
    rcx = t40;

    // 0x180b2a2f2: lea eax, [rax + rcx*2]
    rax = t41;

    // 0x180b2a2fa: lea edx, [r9 + rcx]
    rdx = t42;

    // 0x180b2a2fe: and edx, ebx
    rdx = t43;

    // 0x180b2a300: neg eax
    rax = t44;

    // 0x180b2a302: lea r10d, [r9 + rax]
    r10 = t45;

    // 0x180b2a306: add r10d, 0x6fc813
    r10 = t46;

    // 0x180b2a30d: and r10d, ebx
    r10 = t47;

    // 0x180b2a310: mov rax, r9
    rax = v4165;

    // 0x180b2a313: shr rax, 0x17
    rax = t48;

    // 0x180b2a317: mov r8d, eax
    r8 = t49;

    // 0x180b2a31a: mov rdi, rax
    rdi = v4283;

    // 0x180b2a31d: and r8d, ebx
    r8 = t50;

    // 0x180b2a324: mov rax, r9
    rax = v4165;

    // 0x180b2a327: shr rax, 0x16
    rax = t51;

    // 0x180b2a336: mov r12d, eax
    r12 = t52;

    // 0x180b2a339: and r12d, 0x3c633d
    r12 = t53;

    // 0x180b2a344: setb al
    rax = t54;

    // 0x180b2a34d: seta r15b
    r15 = t55;

    // 0x180b2a351: lea r8d, [rax + rdi]
    r8 = t56;

    // 0x180b2a355: mov r13, rdi
    r13 = v4293;

    // 0x180b2a362: lea esi, [r8 + r11]
    rsi = t57;

    // 0x180b2a366: mov edx, esi
    rdx = t57;

    // 0x180b2a368: sub esi, r12d
    rsi = t58;

    // 0x180b2a36b: sub esi, r15d
    rsi = t59;

    // 0x180b2a36e: mov edi, esi
    rdi = t59;

    // 0x180b2a370: shl rsi, 0x17
    rsi = t60;

    // 0x180b2a374: or r10, rsi
    r10 = t61;

    // 0x180b2a377: and edx, ebx
    rdx = t62;

    // 0x180b2a379: and edi, ebx
    rdi = t63;

    // 0x180b2a37b: mov rcx, r9
    rcx = v4165;

    // 0x180b2a37e: shr rcx, 0x2e
    rcx = t64;

    // 0x180b2a382: mov r14, rcx
    r14 = v4461;

    // 0x180b2a389: mov rcx, r9
    rcx = v4165;

    // 0x180b2a38c: shr rcx, 0x2d
    rcx = t65;

    // 0x180b2a394: mov esi, ecx
    rsi = t66;

    // 0x180b2a396: and esi, 0x3d785
    rsi = t67;

    // 0x180b2a3a5: sete cl
    rcx = t68;

    // 0x180b2a3a8: and ecx, eax
    rcx = t69;

    // 0x180b2a3af: setb al
    rax = t70;

    // 0x180b2a3b2: or eax, ecx
    rax = t71;

    // 0x180b2a3b8: seta cl
    rcx = t72;

    // 0x180b2a3bb: add r12d, r15d
    r12 = t73;

    // 0x180b2a3be: neg r12d
    r12 = t74;

    // 0x180b2a3ca: sete dl
    rdx = t75;

    // 0x180b2a3cd: and edx, r15d
    rdx = t76;

    // 0x180b2a3d0: or edx, ecx
    rdx = t77;

    // 0x180b2a3d2: add edx, esi
    rdx = t78;

    // 0x180b2a3d4: add eax, r14d
    rax = t79;

    // 0x180b2a3d7: sub eax, edx
    rax = t80;

    // 0x180b2a3d9: add eax, 0x3ebc2
    rax = t81;

    // 0x180b2a3de: shl rax, 0x2e
    rax = t82;

    // 0x180b2a3ec: and r10, rcx
    r10 = t83;

    // 0x180b2a3ef: or r10, rax
    r10 = t84;

    // 0x180b2a403: mov r12, qword ptr [rbp - 0x68]
    r12 = v3555;

    // 0x180b2a40a: mov r15, qword ptr [rbp - 0x10]
    r15 = v3777;

    // 0x180b2a40e: mov rax, r15
    rax = v4709;

    // 0x180b2a421: mov r14, qword ptr [rbp - 0x40]
    r14 = v3810;

    // 0x180b2a425: imul rcx, r14
    rcx = v4723;

    // 0x180b2a429: mov r11, qword ptr [rbp - 0x78]
    r11 = v3046;

    // 0x180b2a43f: mov ecx, r9d
    rcx = t85;

    // 0x180b2a442: and ecx, eax
    rcx = t86;

    // 0x180b2a444: mov r10, qword ptr [rbp - 0x30]
    r10 = v4218;

    // 0x180b2a448: lea ecx, [r10 + rcx*2]
    rcx = t87;

    // 0x180b2a44c: add eax, r9d
    rax = t88;

    // 0x180b2a44f: and eax, ebx
    rax = t89;

    // 0x180b2a451: neg ecx
    rcx = t90;

    // 0x180b2a453: add r9d, ecx
    r9 = t91;

    // 0x180b2a456: add r9d, 0xea292
    r9 = t92;

    // 0x180b2a45d: and r9d, ebx
    r9 = t93;

    // 0x180b2a460: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4312;

    // 0x180b2a464: mov edx, ecx
    rdx = t94;

    // 0x180b2a466: and edx, 0x5fe258
    rdx = t95;

    // 0x180b2a471: seta cl
    rcx = t96;

    // 0x180b2a477: mov eax, r13d
    rax = t97;

    // 0x180b2a47a: adc eax, 0x2ff12c
    rax = t98;

    // 0x180b2a47f: mov esi, eax
    rsi = t98;

    // 0x180b2a481: sub esi, edx
    rsi = t99;

    // 0x180b2a483: sub esi, ecx
    rsi = t100;

    // 0x180b2a485: mov edi, esi
    rdi = t100;

    // 0x180b2a487: shl rsi, 0x17
    rsi = t101;

    // 0x180b2a48b: or r9, rsi
    r9 = t102;

    // 0x180b2a48e: and edi, ebx
    rdi = t103;

    // 0x180b2a490: mov r13, qword ptr [rbp - 0x20]
    r13 = v4483;

    // 0x180b2a494: mov esi, r13d
    rsi = t104;

    // 0x180b2a497: and esi, 0x59c6
    rsi = t105;

    // 0x180b2a49d: and eax, ebx
    rax = t106;

    // 0x180b2a49f: or edx, ecx
    rdx = t107;

    // 0x180b2a4a1: neg edx
    rdx = t108;

    // 0x180b2a4ac: sete r8b
    r8 = t109;

    // 0x180b2a4b0: and r8d, ecx
    r8 = t110;

    // 0x180b2a4b7: seta cl
    rcx = t111;

    // 0x180b2a4ba: or ecx, r8d
    rcx = t112;

    // 0x180b2a4bd: or ecx, esi
    rcx = t113;

    // 0x180b2a4c2: mov rax, qword ptr [rbp - 0x48]
    rax = v4461;

    // 0x180b2a4c6: adc eax, 0
    rax = t114;

    // 0x180b2a4c9: sub eax, ecx
    rax = t115;

    // 0x180b2a4cb: add eax, 0x22ce3
    rax = t116;

    // 0x180b2a4d0: shl rax, 0x2e
    rax = t117;

    // 0x180b2a4de: and r9, rcx
    r9 = t118;

    // 0x180b2a4e1: or r9, rax
    r9 = t119;

    // 0x180b2a4f8: mov rax, r15
    rax = v4709;

    // 0x180b2a50b: imul rcx, r14
    rcx = v5117;

    // 0x180b2a51e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2972;

    // 0x180b2a522: mov ecx, edx
    rcx = t120;

    // 0x180b2a524: and ecx, eax
    rcx = t121;

    // 0x180b2a526: lea ecx, [r10 + rcx*2]
    rcx = t122;

    // 0x180b2a52a: lea esi, [rdx + rax]
    rsi = t123;

    // 0x180b2a52d: and esi, ebx
    rsi = t124;

    // 0x180b2a52f: neg ecx
    rcx = t125;

    // 0x180b2a531: lea r10d, [rdx + rcx]
    r10 = t126;

    // 0x180b2a535: add r10d, 0x2aa63b
    r10 = t127;

    // 0x180b2a53c: and r10d, ebx
    r10 = t128;

    // 0x180b2a53f: mov r14, qword ptr [rbp - 0x18]
    r14 = v4312;

    // 0x180b2a543: mov r15d, r14d
    r15 = t129;

    // 0x180b2a546: and r15d, 0x102b34
    r15 = t130;

    // 0x180b2a551: setb dl
    rdx = t131;

    // 0x180b2a55a: seta r12b
    r12 = t132;

    // 0x180b2a55e: mov rax, qword ptr [rbp - 0x28]
    rax = v4293;

    // 0x180b2a562: lea r8d, [rdx + rax]
    r8 = t133;

    // 0x180b2a56b: lea esi, [r8 + rax]
    rsi = t134;

    // 0x180b2a56f: mov ecx, esi
    rcx = t134;

    // 0x180b2a571: sub esi, r15d
    rsi = t135;

    // 0x180b2a574: sub esi, r12d
    rsi = t136;

    // 0x180b2a577: mov edi, esi
    rdi = t136;

    // 0x180b2a579: shl rsi, 0x17
    rsi = t137;

    // 0x180b2a57d: or r10, rsi
    r10 = t138;

    // 0x180b2a580: and ecx, ebx
    rcx = t139;

    // 0x180b2a582: and edi, ebx
    rdi = t140;

    // 0x180b2a584: mov esi, r13d
    rsi = t141;

    // 0x180b2a587: and esi, 0x3bc2b
    rsi = t142;

    // 0x180b2a592: setb r9b
    r9 = t143;

    // 0x180b2a59f: sete al
    rax = t144;

    // 0x180b2a5a2: and eax, edx
    rax = t145;

    // 0x180b2a5a4: or eax, r9d
    rax = t146;

    // 0x180b2a5a9: or r15d, r12d
    r15 = t147;

    // 0x180b2a5ac: sete dl
    rdx = t148;

    // 0x180b2a5af: and edx, r12d
    rdx = t149;

    // 0x180b2a5b7: seta r8b
    r8 = t150;

    // 0x180b2a5bb: or r8d, edx
    r8 = t151;

    // 0x180b2a5be: add r8d, esi
    r8 = t152;

    // 0x180b2a5c1: mov r12, qword ptr [rbp - 0x48]
    r12 = v4461;

    // 0x180b2a5c5: add eax, r12d
    rax = t153;

    // 0x180b2a5c8: sub eax, r8d
    rax = t154;

    // 0x180b2a5cb: add eax, 0x3de15
    rax = t155;

    // 0x180b2a5d0: shl rax, 0x2e
    rax = t156;

    // 0x180b2a5de: and r10, rcx
    r10 = t157;

    // 0x180b2a5e1: or r10, rax
    r10 = t158;

    // 0x180b2a5f5: mov r11, qword ptr [rbp - 0x68]
    r11 = v3555;

    // 0x180b2a5fc: mov r9, qword ptr [rbp - 0x10]
    r9 = v3777;

    // 0x180b2a600: mov rax, r9
    rax = v5516;

    // 0x180b2a613: mov r15, qword ptr [rbp - 0x40]
    r15 = v3810;

    // 0x180b2a617: imul rcx, r15
    rcx = v5530;

    // 0x180b2a629: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2972;

    // 0x180b2a62d: mov eax, edx
    rax = t159;

    // 0x180b2a62f: and eax, 0x1a5628
    rax = t160;

    // 0x180b2a634: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4218;

    // 0x180b2a638: lea eax, [rcx + rax*2]
    rax = t161;

    // 0x180b2a63b: lea ecx, [rdx + 0x5a5628]
    rcx = t162;

    // 0x180b2a641: and ecx, ebx
    rcx = t163;

    // 0x180b2a643: neg eax
    rax = t164;

    // 0x180b2a645: lea r10d, [rdx + rax]
    r10 = t165;

    // 0x180b2a649: add r10d, 0x5a5628
    r10 = t166;

    // 0x180b2a650: and r10d, ebx
    r10 = t167;

    // 0x180b2a653: mov edx, r14d
    rdx = t168;

    // 0x180b2a656: and edx, 0x50f40b
    rdx = t169;

    // 0x180b2a661: seta al
    rax = t170;

    // 0x180b2a667: mov r13, qword ptr [rbp - 0x28]
    r13 = v4293;

    // 0x180b2a66b: mov ecx, r13d
    rcx = t171;

    // 0x180b2a66e: adc ecx, 0x687a05
    rcx = t172;

    // 0x180b2a674: mov esi, ecx
    rsi = t172;

    // 0x180b2a676: sub esi, edx
    rsi = t173;

    // 0x180b2a678: sub esi, eax
    rsi = t174;

    // 0x180b2a67a: mov edi, esi
    rdi = t174;

    // 0x180b2a67c: shl rsi, 0x17
    rsi = t175;

    // 0x180b2a680: or r10, rsi
    r10 = t176;

    // 0x180b2a683: and edi, ebx
    rdi = t177;

    // 0x180b2a685: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4483;

    // 0x180b2a689: and esi, 0x12831
    rsi = t178;

    // 0x180b2a68f: and ecx, ebx
    rcx = t179;

    // 0x180b2a696: seta r8b
    r8 = t180;

    // 0x180b2a69a: add edx, eax
    rdx = t181;

    // 0x180b2a69c: neg edx
    rdx = t182;

    // 0x180b2a6a6: sete dil
    rdi = t183;

    // 0x180b2a6aa: and edi, eax
    rdi = t184;

    // 0x180b2a6ac: or edi, r8d
    rdi = t185;

    // 0x180b2a6af: add edi, esi
    rdi = t186;

    // 0x180b2a6b4: mov eax, r12d
    rax = t187;

    // 0x180b2a6b7: adc eax, 0
    rax = t188;

    // 0x180b2a6ba: sub eax, edi
    rax = t189;

    // 0x180b2a6bc: add eax, 0x9418
    rax = t190;

    // 0x180b2a6c1: shl rax, 0x2e
    rax = t191;

    // 0x180b2a6cf: and r10, rcx
    r10 = t192;

    // 0x180b2a6d2: or r10, rax
    r10 = t193;

    // 0x180b2a6f6: imul rcx, r15
    rcx = v5908;

    // 0x180b2a708: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2972;

    // 0x180b2a70c: mov eax, edi
    rax = t194;

    // 0x180b2a70e: and eax, 0x324141
    rax = t195;

    // 0x180b2a713: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4218;

    // 0x180b2a717: lea eax, [rcx + rax*2]
    rax = t196;

    // 0x180b2a71f: lea esi, [rdi + rdx]
    rsi = t197;

    // 0x180b2a722: and esi, ebx
    rsi = t198;

    // 0x180b2a724: neg eax
    rax = t199;

    // 0x180b2a726: lea r10d, [rdi + rax]
    r10 = t200;

    // 0x180b2a72a: add r10d, 0x724141
    r10 = t201;

    // 0x180b2a731: and r10d, ebx
    r10 = t202;

    // 0x180b2a734: mov r12d, r14d
    r12 = t203;

    // 0x180b2a737: and r12d, 0x61edc3
    r12 = t204;

    // 0x180b2a742: setb cl
    rcx = t205;

    // 0x180b2a74b: seta r15b
    r15 = t206;

    // 0x180b2a74f: lea esi, [rcx + r13]
    rsi = t207;

    // 0x180b2a758: lea edx, [rsi + rax]
    rdx = t208;

    // 0x180b2a75b: mov edi, edx
    rdi = t208;

    // 0x180b2a75d: sub edx, r12d
    rdx = t209;

    // 0x180b2a760: sub edx, r15d
    rdx = t210;

    // 0x180b2a763: mov r8d, edx
    r8 = t210;

    // 0x180b2a766: shl rdx, 0x17
    rdx = t211;

    // 0x180b2a76a: or r10, rdx
    r10 = t212;

    // 0x180b2a76d: and edi, ebx
    rdi = t213;

    // 0x180b2a76f: and r8d, ebx
    r8 = t214;

    // 0x180b2a772: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4483;

    // 0x180b2a776: and edx, 0x2f034
    rdx = t215;

    // 0x180b2a781: setb r9b
    r9 = t216;

    // 0x180b2a78d: sete al
    rax = t217;

    // 0x180b2a790: and eax, ecx
    rax = t218;

    // 0x180b2a792: or eax, r9d
    rax = t219;

    // 0x180b2a79a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3929;

    // 0x180b2a7a1: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3734;

    // 0x180b2a7ab: seta cl
    rcx = t220;

    // 0x180b2a7ae: add r12d, r15d
    r12 = t221;

    // 0x180b2a7b1: neg r12d
    r12 = t222;

    // 0x180b2a7bd: sete sil
    rsi = t223;

    // 0x180b2a7c1: and esi, r15d
    rsi = t224;

    // 0x180b2a7c4: or esi, ecx
    rsi = t225;

    // 0x180b2a7c6: or esi, edx
    rsi = t226;

    // 0x180b2a7c8: mov r8, qword ptr [rbp - 0x48]
    r8 = v4461;

    // 0x180b2a7cc: add eax, r8d
    rax = t227;

    // 0x180b2a7cf: sub eax, esi
    rax = t228;

    // 0x180b2a7d1: add eax, 0x1781a
    rax = t229;

    // 0x180b2a7d6: shl rax, 0x2e
    rax = t230;

    // 0x180b2a7e4: and r10, rcx
    r10 = t231;

    // 0x180b2a7e7: or r10, rax
    r10 = t232;

    // 0x180b2a7fe: mov r10, qword ptr [rbp - 0x10]
    r10 = v3777;

    // 0x180b2a802: mov rax, r10
    rax = v6324;

    // 0x180b2a815: mov r13, qword ptr [rbp - 0x40]
    r13 = v3810;

    // 0x180b2a819: imul rcx, r13
    rcx = v6338;

    // 0x180b2a81d: mov r12, qword ptr [rbp - 0x78]
    r12 = v3046;

    // 0x180b2a82e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2972;

    // 0x180b2a832: mov eax, edx
    rax = t233;

    // 0x180b2a834: and eax, 0xc3bdf
    rax = t234;

    // 0x180b2a839: mov r14, qword ptr [rbp - 0x30]
    r14 = v4218;

    // 0x180b2a83d: lea eax, [r14 + rax*2]
    rax = t235;

    // 0x180b2a841: lea ecx, [rdx + 0x4c3bdf]
    rcx = t236;

    // 0x180b2a847: and ecx, ebx
    rcx = t237;

    // 0x180b2a849: neg eax
    rax = t238;

    // 0x180b2a84b: lea r9d, [rdx + rax]
    r9 = t239;

    // 0x180b2a84f: add r9d, 0x4c3bdf
    r9 = t240;

    // 0x180b2a856: and r9d, ebx
    r9 = t241;

    // 0x180b2a859: mov rax, qword ptr [rbp - 0x18]
    rax = v4312;

    // 0x180b2a85d: mov r15d, eax
    r15 = t242;

    // 0x180b2a860: and r15d, 0x7dea25
    r15 = t243;

    // 0x180b2a86c: seta al
    rax = t244;

    // 0x180b2a872: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4293;

    // 0x180b2a876: adc ecx, 0x7ef512
    rcx = t245;

    // 0x180b2a886: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3820;

    // 0x180b2a891: mov edx, ecx
    rdx = t245;

    // 0x180b2a893: sub edx, r15d
    rdx = t246;

    // 0x180b2a896: sub edx, eax
    rdx = t247;

    // 0x180b2a898: mov esi, edx
    rsi = t247;

    // 0x180b2a89a: shl rdx, 0x17
    rdx = t248;

    // 0x180b2a89e: or r9, rdx
    r9 = t249;

    // 0x180b2a8a1: and esi, ebx
    rsi = t250;

    // 0x180b2a8a3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4483;

    // 0x180b2a8a7: and edx, 0x3864b
    rdx = t251;

    // 0x180b2a8ad: and ecx, ebx
    rcx = t252;

    // 0x180b2a8b3: seta dil
    rdi = t253;

    // 0x180b2a8b7: add r15d, eax
    r15 = t254;

    // 0x180b2a8ba: neg r15d
    r15 = t255;

    // 0x180b2a8c6: sete sil
    rsi = t256;

    // 0x180b2a8ca: and esi, eax
    rsi = t257;

    // 0x180b2a8cc: or esi, edi
    rsi = t258;

    // 0x180b2a8ce: add esi, edx
    rsi = t259;

    // 0x180b2a8d3: mov eax, r8d
    rax = t260;

    // 0x180b2a8d6: adc eax, 0
    rax = t261;

    // 0x180b2a8d9: sub eax, esi
    rax = t262;

    // 0x180b2a8db: add eax, 0x3c325
    rax = t263;

    // 0x180b2a8e0: shl rax, 0x2e
    rax = t264;

    // 0x180b2a8ee: and r9, rcx
    r9 = t265;

    // 0x180b2a8f1: or r9, rax
    r9 = t266;

    // 0x180b2a908: mov rax, r10
    rax = v6324;

    // 0x180b2a91b: imul rcx, r13
    rcx = v6734;

    // 0x180b2a92c: mov r12, qword ptr [rbp - 0x38]
    r12 = v2972;

    // 0x180b2a930: mov eax, r12d
    rax = t267;

    // 0x180b2a933: and eax, 0x1e0f38
    rax = t268;

    // 0x180b2a938: lea eax, [r14 + rax*2]
    rax = t269;

    // 0x180b2a941: lea edx, [r12 + rcx]
    rdx = t270;

    // 0x180b2a945: and edx, ebx
    rdx = t271;

    // 0x180b2a947: neg eax
    rax = t272;

    // 0x180b2a949: lea r13d, [r12 + rax]
    r13 = t273;

    // 0x180b2a94d: add r13d, 0x5e0f38
    r13 = t274;

    // 0x180b2a954: and r13d, ebx
    r13 = t275;

    // 0x180b2a957: mov r15, qword ptr [rbp - 0x18]
    r15 = v4312;

    // 0x180b2a95b: mov r10d, r15d
    r10 = t276;

    // 0x180b2a95e: and r10d, 0x139d0b
    r10 = t277;

    // 0x180b2a969: setb al
    rax = t278;

    // 0x180b2a972: seta r11b
    r11 = t279;

    // 0x180b2a976: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4293;

    // 0x180b2a97a: lea edi, [rax + rcx]
    rdi = t280;

    // 0x180b2a982: lea edx, [rdi + rsi]
    rdx = t281;

    // 0x180b2a985: mov ecx, edx
    rcx = t281;

    // 0x180b2a987: sub edx, r10d
    rdx = t282;

    // 0x180b2a98a: sub edx, r11d
    rdx = t283;

    // 0x180b2a98d: mov r8d, edx
    r8 = t283;

    // 0x180b2a990: shl rdx, 0x17
    rdx = t284;

    // 0x180b2a994: or r13, rdx
    r13 = t285;

    // 0x180b2a997: and ecx, ebx
    rcx = t286;

    // 0x180b2a999: and r8d, ebx
    r8 = t287;

    // 0x180b2a99c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4483;

    // 0x180b2a9a0: and edx, 0x29b1
    rdx = t288;

    // 0x180b2a9af: sete r9b
    r9 = t289;

    // 0x180b2a9b3: and r9d, eax
    r9 = t290;

    // 0x180b2a9ba: setb al
    rax = t291;

    // 0x180b2a9bd: or eax, r9d
    rax = t292;

    // 0x180b2a9c5: seta sil
    rsi = t293;

    // 0x180b2a9cb: add r10d, r11d
    r10 = t294;

    // 0x180b2a9ce: sete cl
    rcx = t295;

    // 0x180b2a9d1: and ecx, r11d
    rcx = t296;

    // 0x180b2a9d4: or ecx, esi
    rcx = t297;

    // 0x180b2a9d6: add ecx, edx
    rcx = t298;

    // 0x180b2a9d8: mov r11, qword ptr [rbp - 0x48]
    r11 = v4461;

    // 0x180b2a9dc: add eax, r11d
    rax = t299;

    // 0x180b2a9df: sub eax, ecx
    rax = t300;

    // 0x180b2a9e1: add eax, 0x214d8
    rax = t301;

    // 0x180b2a9e6: shl rax, 0x2e
    rax = t302;

    // 0x180b2a9f4: and r13, rcx
    r13 = t303;

    // 0x180b2a9f7: or r13, rax
    r13 = t304;

    // 0x180b2aa0f: mov rax, qword ptr [rbp - 0x10]
    rax = v3777;

    // 0x180b2aa23: mov r14, qword ptr [rbp - 0x40]
    r14 = v3810;

    // 0x180b2aa27: imul rcx, r14
    rcx = v7143;

    // 0x180b2aa2b: mov r13, qword ptr [rbp - 0x78]
    r13 = v3046;

    // 0x180b2aa3c: mov eax, r12d
    rax = t305;

    // 0x180b2aa3f: and eax, 0x3bd567
    rax = t306;

    // 0x180b2aa44: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4218;

    // 0x180b2aa48: lea eax, [rcx + rax*2]
    rax = t307;

    // 0x180b2aa4b: lea esi, [r12 + 0x7bd567]
    rsi = t308;

    // 0x180b2aa53: and esi, ebx
    rsi = t309;

    // 0x180b2aa55: neg eax
    rax = t310;

    // 0x180b2aa57: lea r9d, [r12 + rax]
    r9 = t311;

    // 0x180b2aa5b: add r9d, 0x7bd567
    r9 = t312;

    // 0x180b2aa62: and r9d, ebx
    r9 = t313;

    // 0x180b2aa65: mov edx, r15d
    rdx = t314;

    // 0x180b2aa68: and edx, 0x5c34b1
    rdx = t315;

    // 0x180b2aa73: seta cl
    rcx = t316;

    // 0x180b2aa79: mov rax, qword ptr [rbp - 0x28]
    rax = v4293;

    // 0x180b2aa7d: adc eax, 0x2e1a58
    rax = t317;

    // 0x180b2aa82: mov esi, eax
    rsi = t317;

    // 0x180b2aa84: sub esi, edx
    rsi = t318;

    // 0x180b2aa86: sub esi, ecx
    rsi = t319;

    // 0x180b2aa88: mov edi, esi
    rdi = t319;

    // 0x180b2aa8a: shl rsi, 0x17
    rsi = t320;

    // 0x180b2aa8e: or r9, rsi
    r9 = t321;

    // 0x180b2aa91: and edi, ebx
    rdi = t322;

    // 0x180b2aa93: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4483;

    // 0x180b2aa97: and esi, 0x3b650
    rsi = t323;

    // 0x180b2aa9d: and eax, ebx
    rax = t324;

    // 0x180b2aa9f: add edx, ecx
    rdx = t325;

    // 0x180b2aaa1: neg edx
    rdx = t326;

    // 0x180b2aaac: sete r8b
    r8 = t327;

    // 0x180b2aab0: and r8d, ecx
    r8 = t328;

    // 0x180b2aab7: seta cl
    rcx = t329;

    // 0x180b2aac4: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3902;

    // 0x180b2aacb: mov r10, qword ptr [rbp - 0x90]
    r10 = v4076;

    // 0x180b2aad6: or ecx, r8d
    rcx = t330;

    // 0x180b2aad9: or ecx, esi
    rcx = t331;

    // 0x180b2aade: mov eax, r11d
    rax = t332;

    // 0x180b2aae1: adc eax, 0
    rax = t333;

    // 0x180b2aae4: sub eax, ecx
    rax = t334;

    // 0x180b2aae6: add eax, 0x1db28
    rax = t335;

    // 0x180b2aaeb: shl rax, 0x2e
    rax = t336;

    // 0x180b2aaf9: and r9, rcx
    r9 = t337;

    // 0x180b2aafc: or r9, rax
    r9 = t338;

    // 0x180b2ab10: mov r8, qword ptr [rbp - 0x68]
    r8 = v3555;

    // 0x180b2ab17: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3777;

    // 0x180b2ab2b: imul rax, r14
    rax = v7538;

    // 0x180b2ab6c: mov r15, rdi
    r15 = v7567;

    // 0x180b2ab73: add rsi, rdx
    rsi = v7612;

    // 0x180b2ab82: mov ecx, r12d
    rcx = t339;

    // 0x180b2ab85: and ecx, eax
    rcx = t340;

    // 0x180b2ab87: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4218;

    // 0x180b2ab8b: lea ecx, [rdx + rcx*2]
    rcx = t341;

    // 0x180b2ab8e: lea esi, [r12 + rax]
    rsi = t342;

    // 0x180b2ab92: and esi, ebx
    rsi = t343;

    // 0x180b2ab94: neg ecx
    rcx = t344;

    // 0x180b2ab96: lea edx, [r12 + rcx]
    rdx = t345;

    // 0x180b2ab9a: add edx, 0x129d84
    rdx = t346;

    // 0x180b2aba0: and edx, ebx
    rdx = t347;

    // 0x180b2aba2: mov r14, qword ptr [rbp - 0x18]
    r14 = v4312;

    // 0x180b2aba6: and r14d, 0x48d124
    r14 = t348;

    // 0x180b2abb2: setb r10b
    r10 = t349;

    // 0x180b2abbb: seta r9b
    r9 = t350;

    // 0x180b2abbf: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4293;

    // 0x180b2abc3: add ecx, r10d
    rcx = t351;

    // 0x180b2abcb: lea esi, [rcx + rax]
    rsi = t352;

    // 0x180b2abce: mov rdi, rcx
    rdi = v7761;

    // 0x180b2abd1: mov ecx, esi
    rcx = t352;

    // 0x180b2abd3: and ecx, ebx
    rcx = t353;

    // 0x180b2abd5: sub esi, r14d
    rsi = t354;

    // 0x180b2abd8: sub esi, r9d
    rsi = t355;

    // 0x180b2abdb: and ebx, esi
    rbx = t356;

    // 0x180b2abdd: shl rsi, 0x17
    rsi = t357;

    // 0x180b2abe1: or rdx, rsi
    rdx = t358;

    // 0x180b2abe4: mov r11, qword ptr [rbp - 0x20]
    r11 = v4483;

    // 0x180b2abe8: and r11d, 0x126f8
    r11 = t359;

    // 0x180b2abf3: setb sil
    rsi = t360;

    // 0x180b2abff: sete al
    rax = t361;

    // 0x180b2ac02: and eax, r10d
    rax = t362;

    // 0x180b2ac05: or eax, esi
    rax = t363;

    // 0x180b2ac07: mov rsi, r14
    rsi = v7717;

    // 0x180b2ac0a: or esi, r9d
    rsi = t364;

    // 0x180b2ac0d: neg esi
    rsi = t365;

    // 0x180b2ac0f: mov rdi, rsi
    rdi = v7896;

    // 0x180b2ac1a: sete sil
    rsi = t366;

    // 0x180b2ac1e: and esi, r9d
    rsi = t367;

    // 0x180b2ac25: seta dil
    rdi = t368;

    // 0x180b2ac33: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4146;

    // 0x180b2ac3a: mov r10, qword ptr [rbp - 0x100]
    r10 = v4680;

    // 0x180b2ac45: or edi, esi
    rdi = t369;

    // 0x180b2ac47: or edi, r11d
    rdi = t370;

    // 0x180b2ac4a: add eax, dword ptr [rbp - 0x48]
    rax = t371;

    // 0x180b2ac4d: sub eax, edi
    rax = t372;

    // 0x180b2ac59: and rdx, rcx
    rdx = t373;

    // 0x180b2ac5c: add eax, 0x937c
    rax = t374;

    // 0x180b2ac61: shl rax, 0x2e
    rax = t375;

    // 0x180b2ac65: or rdx, rax
    rdx = t376;

    // 0x180b2ac75: sub rax, rdx
    rax = t377;

    // 0x180b2ac82: add rcx, rax
    rcx = t378;

    // 0x180b2ac89: add rcx, rdx
    rcx = v8023;

    // 0x180b2aca0: mov rbx, r8
    rbx = v7517;

    // 0x180b2aca3: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2927;

    // 0x180b2acb7: mov rdx, rax
    rdx = v8103;

    // 0x180b2acc7: imul rax, qword ptr [rbp - 0x40]
    rax = v8115;

    // 0x180b2acd9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3602;

    // 0x180b2ace0: mov rax, rdx
    rax = v8154;

    // 0x180b2ace7: mov r8, rax
    r8 = v8158;

    // 0x180b2acea: mov rdi, rdx
    rdi = v8154;

    // 0x180b2ad09: mov r11, rdx
    r11 = v8154;

    // 0x180b2ad39: mov r10, r8
    r10 = v8282;

    // 0x180b2ad4d: mov r9, qword ptr [rbp - 0x120]
    r9 = v3033;

    // 0x180b2ad54: mov rsi, r9
    rsi = v8305;

    // 0x180b2ad57: xor rsi, rdx
    rsi = t379;

    // 0x180b2ad5a: imul rsi, rdx
    rsi = t380;

    // 0x180b2ad5e: mov rcx, rsi
    rcx = v8316;

    // 0x180b2ad61: shr rcx, 0x3c
    rcx = t381;

    // 0x180b2ad65: mov rax, rsi
    rax = v8316;

    // 0x180b2ad68: shr rax, 0x20
    rax = t382;

    // 0x180b2ad6c: shr rax, cl
    rax = t383;

    // 0x180b2ad79: mov r8, r9
    r8 = v8305;

    // 0x180b2ad7c: mov r14, r9
    r14 = v8305;

    // 0x180b2ad7f: xor r8, rdi
    r8 = t384;

    // 0x180b2ad82: imul r8, rdi
    r8 = t385;

    // 0x180b2ad86: mov rcx, r8
    rcx = v8358;

    // 0x180b2ad89: shr rcx, 0x3c
    rcx = t386;

    // 0x180b2ad8d: mov r9, r8
    r9 = v8358;

    // 0x180b2ad90: shr r9, 0x20
    r9 = t387;

    // 0x180b2ad94: shr r9, cl
    r9 = t388;

    // 0x180b2ad97: xor rax, rsi
    rax = t389;

    // 0x180b2ad9a: imul rax, rdx
    rax = t390;

    // 0x180b2ad9e: xor r9, r8
    r9 = t391;

    // 0x180b2ada1: imul r9, rdi
    r9 = t392;

    // 0x180b2ada5: xor r9, rax
    r9 = t393;

    // 0x180b2adb2: xor rcx, r9
    rcx = t394;

    // 0x180b2adb5: mov r8, rcx
    r8 = v8418;

    // 0x180b2adc9: mov r9, r14
    r9 = v8349;

    // 0x180b2adcc: mov rsi, r14
    rsi = v8349;

    // 0x180b2adcf: xor rsi, rdx
    rsi = t395;

    // 0x180b2add2: imul rsi, rdx
    rsi = t396;

    // 0x180b2add6: mov rcx, rsi
    rcx = v8451;

    // 0x180b2add9: shr rcx, 0x3c
    rcx = t397;

    // 0x180b2addd: mov rdi, rsi
    rdi = v8451;

    // 0x180b2ade0: shr rdi, 0x20
    rdi = t398;

    // 0x180b2ade4: shr rdi, cl
    rdi = t399;

    // 0x180b2ade7: xor rdi, rsi
    rdi = t400;

    // 0x180b2adea: imul rdi, rdx
    rdi = t401;

    // 0x180b2adee: xor rdi, rax
    rdi = t402;

    // 0x180b2adfb: xor rsi, rdi
    rsi = t403;

    // 0x180b2ae1f: mov rcx, rsi
    rcx = v8500;

    // 0x180b2ae22: or rcx, r8
    rcx = t404;

    // 0x180b2ae25: sete dl
    rdx = t405;

    // 0x180b2ae32: mov rdi, r9
    rdi = v8440;

    // 0x180b2ae35: xor rdi, rsi
    rdi = t406;

    // 0x180b2ae38: imul rdi, rsi
    rdi = t407;

    // 0x180b2ae3c: mov rcx, rdi
    rcx = v8579;

    // 0x180b2ae3f: shr rcx, 0x3c
    rcx = t408;

    // 0x180b2ae43: mov r8, rdi
    r8 = v8579;

    // 0x180b2ae46: shr r8, 0x20
    r8 = t409;

    // 0x180b2ae4a: shr r8, cl
    r8 = t410;

    // 0x180b2ae4d: xor r8, rdi
    r8 = t411;

    // 0x180b2ae50: imul r8, rsi
    r8 = t412;

    // 0x180b2ae54: xor r8, rax
    r8 = t413;

    // 0x180b2ae64: xor rax, r8
    rax = t414;

    // 0x180b2ae6e: sete r10b
    r10 = t415;

    // 0x180b2ae72: and r10d, edx
    r10 = t416;

    // 0x180b2ae7f: mov rsi, r11
    rsi = v8209;

    // 0x180b2ae82: xor rsi, rax
    rsi = v8663;

    // 0x180b2ae89: mov rcx, rsi
    rcx = v8674;

    // 0x180b2ae90: mov rdx, rsi
    rdx = v8674;

    // 0x180b2aea4: mov r8, r11
    r8 = v8209;

    // 0x180b2aea7: xor r8, rdi
    r8 = v8703;

    // 0x180b2aeae: mov rcx, r8
    rcx = v8714;

    // 0x180b2aeb5: mov r9, r8
    r9 = v8714;

    // 0x180b2aecd: mov r8, r10
    r8 = v8656;

    // 0x180b2aed0: or r8d, r14d
    r8 = t416;

    // 0x180b2aeed: imul rax, r8
    rax = t417;

    // 0x180b2aefa: mov r15, rbx
    r15 = v8089;

    // 0x180b2aefd: mov r10, qword ptr [rbp - 0x150]
    r10 = v2989;

    // 0x180b2af15: imul r8, rcx
    r8 = t418;

    // 0x180b2af23: add rcx, r8
    rcx = t419;

    // 0x180b2af2a: mov r13, rcx
    r13 = v8846;

    // 0x180b2af5d: mov rsi, r11
    rsi = v8209;

    // 0x180b2af60: xor rsi, rax
    rsi = v8906;

    // 0x180b2af67: mov rcx, rsi
    rcx = v8917;

    // 0x180b2af6e: mov r9, rsi
    r9 = v8917;

    // 0x180b2afa1: mov r14, rcx
    r14 = v9001;

    // 0x180b2afb5: mov rsi, r11
    rsi = v8209;

    // 0x180b2afb8: xor rsi, rax
    rsi = v9016;

    // 0x180b2afbf: mov rcx, rsi
    rcx = v9027;

    // 0x180b2afc6: mov r9, rsi
    r9 = v9027;

    // 0x180b2b012: mov rsi, r11
    rsi = v8209;

    // 0x180b2b015: xor rsi, rax
    rsi = v9136;

    // 0x180b2b01c: mov rcx, rsi
    rcx = v9147;

    // 0x180b2b023: mov r11, rsi
    r11 = v9147;

    // 0x180b2b037: mov r9, qword ptr [rbp - 0x108]
    r9 = v4747;

    // 0x180b2b03e: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5078;

    // 0x180b2b05a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2826;

    // 0x180b2b05e: mov r9, rdi
    r9 = v9206;

    // 0x180b2b061: xor r9, rsi
    r9 = t420;

    // 0x180b2b064: imul r9, rsi
    r9 = t421;

    // 0x180b2b068: mov rcx, r9
    rcx = v9217;

    // 0x180b2b06b: shr rcx, 0x3c
    rcx = t422;

    // 0x180b2b06f: mov rax, r9
    rax = v9217;

    // 0x180b2b072: shr rax, 0x20
    rax = t423;

    // 0x180b2b076: shr rax, cl
    rax = t424;

    // 0x180b2b083: xor rax, r9
    rax = t425;

    // 0x180b2b086: imul rax, rsi
    rax = t426;

    // 0x180b2b094: mov rsi, rdi
    rsi = v9206;

    // 0x180b2b097: xor rsi, rdx
    rsi = t427;

    // 0x180b2b09a: imul rsi, rdx
    rsi = t428;

    // 0x180b2b09e: mov rcx, rsi
    rcx = v9286;

    // 0x180b2b0a1: shr rcx, 0x3c
    rcx = t429;

    // 0x180b2b0a5: mov r10, rsi
    r10 = v9286;

    // 0x180b2b0a8: shr r10, 0x20
    r10 = t430;

    // 0x180b2b0ac: shr r10, cl
    r10 = t431;

    // 0x180b2b0af: xor r10, rsi
    r10 = t432;

    // 0x180b2b0b2: imul r10, rdx
    r10 = t433;

    // 0x180b2b0c0: sub r8, r13
    r8 = v8832;

    // 0x180b2b0d0: add r13, r8
    r13 = t434;

    // 0x180b2b0d7: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3557;

    // 0x180b2b0e4: sub r8, r13
    r8 = v9346;

    // 0x180b2b0f1: add rdx, r8
    rdx = t435;

    // 0x180b2b103: xor r10, rax
    r10 = t436;

    // 0x180b2b113: sete r10b
    r10 = t437;

    // 0x180b2b125: mov rsi, rdi
    rsi = v9206;

    // 0x180b2b128: xor rsi, rdx
    rsi = t438;

    // 0x180b2b12b: imul rsi, rdx
    rsi = t439;

    // 0x180b2b12f: mov rcx, rsi
    rcx = v9467;

    // 0x180b2b132: shr rcx, 0x3c
    rcx = t440;

    // 0x180b2b136: mov r11, rsi
    r11 = v9467;

    // 0x180b2b139: shr r11, 0x20
    r11 = t441;

    // 0x180b2b13d: shr r11, cl
    r11 = t442;

    // 0x180b2b14a: mov r14, qword ptr [rbp - 0x70]
    r14 = v5137;

    // 0x180b2b14e: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5487;

    // 0x180b2b159: xor r11, rsi
    r11 = t443;

    // 0x180b2b15c: imul r11, rdx
    r11 = t444;

    // 0x180b2b160: xor r11, rax
    r11 = t445;

    // 0x180b2b170: sete bl
    rbx = t446;

    // 0x180b2b180: mov rsi, rdi
    rsi = v9206;

    // 0x180b2b183: xor rsi, rdx
    rsi = t447;

    // 0x180b2b186: imul rsi, rdx
    rsi = t448;

    // 0x180b2b18a: mov rcx, rsi
    rcx = v9558;

    // 0x180b2b18d: shr rcx, 0x3c
    rcx = t449;

    // 0x180b2b191: mov r11, rsi
    r11 = v9558;

    // 0x180b2b194: shr r11, 0x20
    r11 = t450;

    // 0x180b2b198: shr r11, cl
    r11 = t451;

    // 0x180b2b1a5: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5552;

    // 0x180b2b1ac: mov r15, qword ptr [rbp - 0x80]
    r15 = v5871;

    // 0x180b2b1b4: xor r11, rsi
    r11 = t452;

    // 0x180b2b1b7: imul r11, rdx
    r11 = t453;

    // 0x180b2b1bb: xor r11, rax
    r11 = t454;

    // 0x180b2b1cb: sete dl
    rdx = t455;

    // 0x180b2b1db: xor rdi, r9
    rdi = t456;

    // 0x180b2b1de: imul rdi, r9
    rdi = t457;

    // 0x180b2b1e2: mov rcx, rdi
    rcx = v9647;

    // 0x180b2b1e5: shr rcx, 0x3c
    rcx = t458;

    // 0x180b2b1e9: mov r14, rdi
    r14 = v9647;

    // 0x180b2b1ec: shr r14, 0x20
    r14 = t459;

    // 0x180b2b1f0: shr r14, cl
    r14 = t460;

    // 0x180b2b1fd: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5928;

    // 0x180b2b204: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6297;

    // 0x180b2b20f: xor r14, rdi
    r14 = t461;

    // 0x180b2b212: imul r14, r9
    r14 = t462;

    // 0x180b2b216: xor r14, rax
    r14 = t463;

    // 0x180b2b220: lea rax, [r8 + r14]
    rax = t464;

    // 0x180b2b224: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9418;

    // 0x180b2b228: sub rax, rcx
    rax = v9722;

    // 0x180b2b235: add rdi, rax
    rdi = t465;

    // 0x180b2b238: and bl, r10b
    rbx = t466;

    // 0x180b2b23b: and bl, dl
    rbx = t467;

    // 0x180b2b23d: movzx eax, bl
    rax = t468;

    // 0x180b2b24b: add rcx, rdi
    rcx = v9780;

    // 0x180b2b252: mov rax, r8
    rax = v9387;

    // 0x180b2b255: sub rax, rcx
    rax = v9803;

    // 0x180b2b262: add rsi, rax
    rsi = t469;

    // 0x180b2b26f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3033;

    // 0x180b2b276: mov r14, rdx
    r14 = v9825;

    // 0x180b2b279: xor r14, rbx
    r14 = t470;

    // 0x180b2b27c: imul r14, rbx
    r14 = t471;

    // 0x180b2b280: mov rcx, r14
    rcx = v9836;

    // 0x180b2b283: shr rcx, 0x3c
    rcx = t472;

    // 0x180b2b287: mov rax, r14
    rax = v9836;

    // 0x180b2b28a: shr rax, 0x20
    rax = t473;

    // 0x180b2b28e: shr rax, cl
    rax = t474;

    // 0x180b2b291: xor rax, r14
    rax = t475;

    // 0x180b2b29e: mov r15, rdx
    r15 = v9825;

    // 0x180b2b2a1: xor r15, r14
    r15 = t476;

    // 0x180b2b2a4: imul r15, r14
    r15 = t477;

    // 0x180b2b2a8: mov rcx, r15
    rcx = v9883;

    // 0x180b2b2ab: shr rcx, 0x3c
    rcx = t478;

    // 0x180b2b2af: mov r12, r15
    r12 = v9883;

    // 0x180b2b2b2: shr r12, 0x20
    r12 = t479;

    // 0x180b2b2b6: shr r12, cl
    r12 = t480;

    // 0x180b2b2b9: imul rax, rbx
    rax = t481;

    // 0x180b2b2bd: xor r12, r15
    r12 = t482;

    // 0x180b2b2c0: imul r12, r14
    r12 = t483;

    // 0x180b2b2c4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7567;

    // 0x180b2b2d6: xor r12, rax
    r12 = t484;

    // 0x180b2b2e6: sete r9b
    r9 = t485;

    // 0x180b2b2f8: mov r15, rdx
    r15 = v9825;

    // 0x180b2b2fb: xor r15, r14
    r15 = t486;

    // 0x180b2b2fe: imul r15, r14
    r15 = t487;

    // 0x180b2b302: mov rcx, r15
    rcx = v9987;

    // 0x180b2b305: shr rcx, 0x3c
    rcx = t488;

    // 0x180b2b309: mov r12, r15
    r12 = v9987;

    // 0x180b2b30c: shr r12, 0x20
    r12 = t489;

    // 0x180b2b310: shr r12, cl
    r12 = t490;

    // 0x180b2b31d: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6362;

    // 0x180b2b324: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v6695;

    // 0x180b2b32f: xor r12, r15
    r12 = t491;

    // 0x180b2b332: imul r12, r14
    r12 = t492;

    // 0x180b2b336: xor r12, rax
    r12 = t493;

    // 0x180b2b346: sete bl
    rbx = t494;

    // 0x180b2b359: mov r15, rdx
    r15 = v9825;

    // 0x180b2b35c: xor r15, r14
    r15 = t495;

    // 0x180b2b35f: imul r15, r14
    r15 = t496;

    // 0x180b2b363: mov rcx, r15
    rcx = v10078;

    // 0x180b2b366: shr rcx, 0x3c
    rcx = t497;

    // 0x180b2b36a: mov r12, r15
    r12 = v10078;

    // 0x180b2b36d: shr r12, 0x20
    r12 = t498;

    // 0x180b2b371: shr r12, cl
    r12 = t499;

    // 0x180b2b37e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6754;

    // 0x180b2b385: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v7104;

    // 0x180b2b390: xor r12, r15
    r12 = t500;

    // 0x180b2b393: imul r12, r14
    r12 = t501;

    // 0x180b2b397: xor r12, rax
    r12 = t502;

    // 0x180b2b3a7: sete r11b
    r11 = t503;

    // 0x180b2b3b5: xor rdx, r14
    rdx = t504;

    // 0x180b2b3b8: imul rdx, r14
    rdx = t505;

    // 0x180b2b3bc: mov rcx, rdx
    rcx = v10163;

    // 0x180b2b3bf: shr rcx, 0x3c
    rcx = t506;

    // 0x180b2b3c3: mov r10, rdx
    r10 = v10163;

    // 0x180b2b3c6: shr r10, 0x20
    r10 = t507;

    // 0x180b2b3ca: shr r10, cl
    r10 = t508;

    // 0x180b2b3cd: xor r10, rdx
    r10 = t509;

    // 0x180b2b3d0: imul r10, r14
    r10 = t510;

    // 0x180b2b3d4: xor r10, rax
    r10 = t511;

    // 0x180b2b3de: add r8, r10
    r8 = t512;

    // 0x180b2b3e1: sub r8, qword ptr [rbp - 0x18]
    r8 = v10221;

    // 0x180b2b3e5: sub r8, rdi
    r8 = v10229;

    // 0x180b2b3e8: sub r8, rsi
    r8 = v10237;

    // 0x180b2b3f5: add rax, r8
    rax = t513;

    // 0x180b2b3f8: mov rcx, qword ptr [rbp - 0x178]
    rcx = v8791;

    // 0x180b2b3ff: add rcx, qword ptr [rbp - 0x160]
    rcx = t514;

    // 0x180b2b406: add rcx, qword ptr [rbp - 0x170]
    rcx = v10265;

    // 0x180b2b40d: add rcx, r13
    rcx = v10273;

    // 0x180b2b410: add rcx, qword ptr [rbp - 0x70]
    rcx = v10281;

    // 0x180b2b414: add rcx, rsi
    rcx = v10289;

    // 0x180b2b421: add rdx, rcx
    rdx = t515;

    // 0x180b2b424: mov ecx, ebx
    rcx = t516;

    // 0x180b2b426: and cl, r9b
    rcx = t517;

    // 0x180b2b429: and cl, r11b
    rcx = t518;

    // 0x180b2b42c: mov ebx, r11d
    rbx = t519;

    // 0x180b2b42f: movzx ecx, cl
    rcx = t520;

    // 0x180b2b440: add rdx, rax
    rdx = v10307;

    // 0x180b2b447: mov r8, qword ptr [rbp - 0x158]
    r8 = v4205;

    // 0x180b2b452: mov rdx, rcx
    rdx = v10339;

    // 0x180b2b455: or rdx, qword ptr [rbp - 0x58]
    rdx = v9936;

    // 0x180b2b45d: mov rax, qword ptr [rbp - 0x130]
    rax = v3525;

    // 0x180b2b464: or rax, r8
    rax = v10409;

    // 0x180b2b46e: or rax, qword ptr [rbp - 0x28]
    rax = v10411;

    // 0x180b2b472: or rax, rdx
    rax = v10429;

    // 0x180b2b47f: imul rcx, rax
    rcx = v10443;

    // 0x180b2b490: imul rax, qword ptr [rbp - 0x50]
    rax = v2826;

    // 0x180b2b4a6: mov r13, qword ptr [rbp - 0x110]
    r13 = v2852;

    // 0x180b2b4ad: mov r9, r13
    r9 = v10476;

    // 0x180b2b4be: mov rax, r13
    rax = v10476;

    // 0x180b2b4c8: add rdx, r9
    rdx = v10480;

    // 0x180b2b4cb: mov r12, qword ptr [rbp - 0x118]
    r12 = v2839;

    // 0x180b2b4d6: add rdi, rdx
    rdi = v10504;

    // 0x180b2b4d9: mov al, byte ptr [rbp - 2]
    rax = t521;

    // 0x180b2b4dc: and al, byte ptr [rbp - 0x80]
    rax = t522;

    // 0x180b2b4df: and al, byte ptr [rbp - 3]
    rax = t523;

    // 0x180b2b4e2: mov edx, eax
    rdx = t524;

    // 0x180b2b4e4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3555;

    // 0x180b2b4eb: mov rax, qword ptr [rbp - 0xb0]
    rax = v3557;

    // 0x180b2b4f5: movzx edx, dl
    rdx = t525;

    // 0x180b2b4fa: mov r10, rdx
    r10 = v10562;

    // 0x180b2b504: mov rax, qword ptr [rbp - 0x98]
    rax = v9112;

    // 0x180b2b511: mov r9, qword ptr [rbp - 0x128]
    r9 = v2893;

    // 0x180b2b520: or r11, r10
    r11 = v10569;

    // 0x180b2b539: or r8, r11
    r8 = v10643;

    // 0x180b2b53c: mov r9, r8
    r9 = v10650;

    // 0x180b2b543: mov rax, r8
    rax = v10650;

    // 0x180b2b549: mov r11, rax
    r11 = v10665;

    // 0x180b2b54c: mov r8, rdx
    r8 = v10666;

    // 0x180b2b54f: or r8, r9
    r8 = v10659;

    // 0x180b2b55c: mov r10, r8
    r10 = v10674;

    // 0x180b2b574: mov r15, rax
    r15 = v10695;

    // 0x180b2b577: mov r9, rdx
    r9 = v10696;

    // 0x180b2b57a: add r9, r14
    r9 = v10691;

    // 0x180b2b57d: add r9, r10
    r9 = v10685;

    // 0x180b2b580: add r15, qword ptr [rbp - 0x50]
    r15 = v10488;

    // 0x180b2b587: mov al, byte ptr [rbp - 1]
    rax = t526;

    // 0x180b2b58a: and al, bl
    rax = t527;

    // 0x180b2b58c: and al, byte ptr [rbp - 0xb8]
    rax = t528;

    // 0x180b2b592: movzx ebx, al
    rbx = t529;

    // 0x180b2b595: mov r10, rcx
    r10 = v10545;

    // 0x180b2b598: or ebx, r10d
    rbx = t530;

    // 0x180b2b5a8: mov rax, r13
    rax = v10476;

    // 0x180b2b5ae: mov rcx, rax
    rcx = v10777;

    // 0x180b2b5bf: add rdx, rax
    rdx = v10786;

    // 0x180b2b5c2: mov rax, r12
    rax = v10512;

    // 0x180b2b5c9: add rax, rdx
    rax = v10790;

    // 0x180b2b5cc: mov rdi, rax
    rdi = v10804;

    // 0x180b2b5e1: mov rax, r11
    rax = v10670;

    // 0x180b2b5e7: mov r12, rdx
    r12 = v10827;

    // 0x180b2b5ea: add r12, rsi
    r12 = v10820;

    // 0x180b2b5ed: add r12, r8
    r12 = v10816;

    // 0x180b2b5f0: add rax, rcx
    rax = v10782;

    // 0x180b2b602: add rax, r15
    rax = v10720;

    // 0x180b2b60f: mov rbx, qword ptr [rbp - 0x90]
    rbx = v8239;

    // 0x180b2b616: mov rax, rbx
    rax = v10911;

    // 0x180b2b61d: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v8211;

    // 0x180b2b624: lea rdx, [r8 + rax]
    rdx = v10922;

    // 0x180b2b628: mov r9, qword ptr [rbp - 0x188]
    r9 = v8282;

    // 0x180b2b644: or rdx, rax
    rdx = v10939;

    // 0x180b2b657: mov rax, rdx
    rax = v10946;

    // 0x180b2b667: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7167;

    // 0x180b2b66e: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v7497;

    // 0x180b2b679: mov rcx, qword ptr [rbp - 0x180]
    rcx = v8635;

    // 0x180b2b680: or rcx, qword ptr [rbp - 0x190]
    rcx = t531;

    // 0x180b2b687: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2972;

    // 0x180b2b68b: sub rdx, rax
    rdx = v11016;

    // 0x180b2b68e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9405;

    // 0x180b2b692: or rsi, qword ptr [rbp - 0x28]
    rsi = v9762;

    // 0x180b2b696: or rsi, qword ptr [rbp - 0x18]
    rsi = v10391;

    // 0x180b2b69e: or rsi, qword ptr [rbp - 0x30]
    rsi = v8812;

    // 0x180b2b6a2: or rsi, qword ptr [rbp - 0x20]
    rsi = v9328;

    // 0x180b2b6ad: or rcx, qword ptr [rbp - 0x198]
    rcx = t532;

    // 0x180b2b6bc: setne r10b
    r10 = t533;

    // 0x180b2b6c3: and r10d, ecx
    r10 = t534;

    // 0x180b2b6c6: or r10, rsi
    r10 = v11101;

    // 0x180b2b6d0: mov rcx, rdx
    rcx = v11018;

    // 0x180b2b6d3: imul rcx, r10
    rcx = t535;

    // 0x180b2b6d7: add rcx, rax
    rcx = v11128;

    // 0x180b2b6de: mov rax, r8
    rax = v10922;

    // 0x180b2b6e8: mov rax, qword ptr [rbp - 0x1b0]
    rax = v8196;

    // 0x180b2b6f4: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3602;

    // 0x180b2b763: mov rax, qword ptr [rbp - 0xe0]
    rax = v7637;

    // 0x180b2b76a: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v8061;

    // 0x180b2b7a1: or rbx, rax
    rbx = v11261;

    // 0x180b2b7a7: mov rax, qword ptr [rbp - 0x90]
    rax = v8239;

    // 0x180b2b806: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8135;

    // 0x180b2b80d: mov ecx, dword ptr [rcx + rsi]
    rcx = t536;

    // 0x180b2b810: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v2673;

    // 0x180b2b817: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10361;

    // 0x180b2b81f: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10459;

    // 0x180b2b82e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10884;

    // 0x180b2b839: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11132;

    // 0x180b2b872: or rbx, rdi
    rbx = v11787;

    // 0x180b2b875: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3020;

    // 0x180b2b87c: sub rax, rbx
    rax = t537;

    // 0x180b2b87f: imul rax, qword ptr [rbp - 0x88]
    rax = t538;

    // 0x180b2b887: add rax, rbx
    rax = t539;

    // 0x180b2b89b: mov r9, qword ptr [rbp - 0x68]
    r9 = v3555;

    // 0x180b2b8a2: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3033;

    // 0x180b2b8a9: sub rsi, rax
    rsi = t540;

    // 0x180b2b8b6: add rdx, rsi
    rdx = t541;

    // 0x180b2b8b9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8887;

    // 0x180b2b8c4: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4205;

    // 0x180b2b8cb: mov r8, qword ptr [rbp - 0x128]
    r8 = v2893;

    // 0x180b2b8ee: mov r10, qword ptr [rbp - 0x10]
    r10 = v11035;

    // 0x180b2b8f2: or rax, r10
    rax = v11911;

    // 0x180b2b8f5: imul rdx, rax
    rdx = v11864;

    // 0x180b2b8f9: add rsi, rdx
    rsi = t542;

    // 0x180b2b90d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3046;

    // 0x180b2b91a: add rdx, rsi
    rdx = v11947;

    // 0x180b2b924: mov rsi, r10
    rsi = v11913;

    // 0x180b2b927: or rsi, r8
    rsi = v11883;

    // 0x180b2b931: or rsi, rdi
    rsi = v11985;

    // 0x180b2b942: imul rdx, rsi
    rdx = v12010;

    // 0x180b2b953: imul rsi, qword ptr [rbp - 0x1f0]
    rsi = v3048;

    // 0x180b2b962: mov rbx, qword ptr [rbp - 0x1e8]
    rbx = v3115;

    // 0x180b2b969: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3061;

    // 0x180b2b970: sub rdx, rbx
    rdx = v12043;

    // 0x180b2b978: add rdx, rbx
    rdx = v12041;

    // 0x180b2b98f: mov rsi, qword ptr [rbp - 0x200]
    rsi = v3074;

    // 0x180b2b9a6: imul rdi, rax
    rdi = v12097;

    // 0x180b2b9c4: imul r9, rcx
    r9 = t543;

    // 0x180b2b9d2: mov rax, rcx
    rax = v11654;

    // 0x180b2b9d5: mul rdx
    rax = t544;
    rdx = t545;

    // 0x180b2b9d8: mov r8, rax
    r8 = v12137;

    // 0x180b2b9db: mov rdi, rdx
    rdi = v12138;

    // 0x180b2b9de: add rdi, r9
    rdi = t546;

    // 0x180b2b9e1: mov r15, qword ptr [rbp - 0x208]
    r15 = v3102;

    // 0x180b2b9e8: sub r8, r15
    r8 = v12142;

    // 0x180b2b9eb: mov r14, qword ptr [rbp - 0x210]
    r14 = v3089;

    // 0x180b2b9f2: sbb rdi, r14
    rdi = t547;

    // 0x180b2b9f5: mov r12, qword ptr [rbp - 0x30]
    r12 = v8812;

    // 0x180b2ba01: mov r9, r8
    r9 = v12180;

    // 0x180b2ba04: add r9, r15
    r9 = v12154;

    // 0x180b2ba07: mov r10, rdi
    r10 = v12176;

    // 0x180b2ba17: mov rax, rcx
    rax = v11654;

    // 0x180b2ba1a: mul rdx
    rax = t548;
    rdx = t549;

    // 0x180b2ba27: imul r11, rcx
    r11 = t550;

    // 0x180b2ba2b: add rdx, r11
    rdx = t551;

    // 0x180b2ba2e: sub rax, r15
    rax = v12208;

    // 0x180b2ba31: sbb rdx, r14
    rdx = t552;

    // 0x180b2ba36: mov r11, r8
    r11 = v12180;

    // 0x180b2ba3c: sbb rcx, rdi
    rcx = v12243;

    // 0x180b2ba3f: sub rax, r8
    rax = v12227;

    // 0x180b2ba42: sbb rdx, rdi
    rdx = t553;

    // 0x180b2ba5a: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v9001;

    // 0x180b2ba6c: add r9, rax
    r9 = v12315;

    // 0x180b2ba72: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v10609;

    // 0x180b2ba79: mov r14, qword ptr [rbp - 0x80]
    r14 = v10766;

    // 0x180b2ba7d: or rdi, r14
    rdi = v12337;

    // 0x180b2ba80: sub r11, rax
    r11 = v12252;

    // 0x180b2ba83: sbb rcx, rdx
    rcx = v12260;

    // 0x180b2ba95: add r11, r9
    r11 = v12319;

    // 0x180b2baa9: mov rax, rbx
    rax = v12041;

    // 0x180b2baac: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10946;

    // 0x180b2babb: add rax, rcx
    rax = v12421;

    // 0x180b2bacf: imul rax, qword ptr [rbp - 0x10]
    rax = v12454;

    // 0x180b2bae1: imul rcx, qword ptr [rbp - 0x218]
    rcx = v3117;

    // 0x180b2bafa: mov rbx, qword ptr [rbp - 0x220]
    rbx = v3143;

    // 0x180b2bb04: mov r10, qword ptr [rbp - 0x228]
    r10 = v3156;

    // 0x180b2bb0e: or rdi, rax
    rdi = v12498;

    // 0x180b2bb1b: mov rax, rdi
    rax = v12500;

    // 0x180b2bb21: mov rcx, rax
    rcx = v12511;

    // 0x180b2bb24: mov r11, qword ptr [rbp - 0x230]
    r11 = v3130;

    // 0x180b2bb2f: add rsi, rdx
    rsi = v12512;

    // 0x180b2bb5b: mov rax, rdi
    rax = v12500;

    // 0x180b2bb61: mov rdi, rax
    rdi = v12556;

    // 0x180b2bb68: add r8, rdx
    r8 = v12557;

    // 0x180b2bb6e: add rdi, rbx
    rdi = v12561;

    // 0x180b2bb71: adc r8, r11
    r8 = v12575;

    // 0x180b2bb74: mov rax, qword ptr [rbp - 0x130]
    rax = v10411;

    // 0x180b2bb7b: or rax, qword ptr [rbp - 0xb0]
    rax = v12599;

    // 0x180b2bb82: or rax, r14
    rax = v12601;

    // 0x180b2bb85: mov r9, rax
    r9 = v12608;

    // 0x180b2bb88: mul rdi
    rax = v12583;

    // 0x180b2bb8b: imul r8, r9
    r8 = v12591;

    // 0x180b2bb8f: add rdx, r8
    rdx = v12622;

    // 0x180b2bba6: mov r14, qword ptr [rbp - 0x100]
    r14 = v8767;

    // 0x180b2bbad: imul rax, r14, -0x1e710
    rax = t554;

    // 0x180b2bbb4: mov rbx, qword ptr [rbp - 0x148]
    rbx = v2927;

    // 0x180b2bbbb: sub rax, rbx
    rax = t555;

    // 0x180b2bbc8: add rdx, rax
    rdx = t556;

    // 0x180b2bbcf: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9246;

    // 0x180b2bbd6: add rcx, rax
    rcx = t557;

    // 0x180b2bbd9: sub rcx, rdx
    rcx = v12704;

    // 0x180b2bbe6: add rsi, rcx
    rsi = t558;

    // 0x180b2bbee: mov r8, rax
    r8 = v12680;

    // 0x180b2bbf1: mov r15, qword ptr [rbp - 0x160]
    r15 = v2813;

    // 0x180b2bbf8: sub r8, r15
    r8 = t559;

    // 0x180b2bbfb: sub r8, rdx
    r8 = v12738;

    // 0x180b2bbfe: mov rdi, r8
    rdi = v12746;

    // 0x180b2bc01: sub rdi, rsi
    rdi = v12754;

    // 0x180b2bc0e: add rcx, rdi
    rcx = t560;

    // 0x180b2bc11: add r8, r10
    r8 = t561;

    // 0x180b2bc14: mov r12, qword ptr [rbp - 0x48]
    r12 = v9405;

    // 0x180b2bc1c: sub r8, rsi
    r8 = v12774;

    // 0x180b2bc1f: sub r8, rcx
    r8 = v12788;

    // 0x180b2bc2c: add rdi, r8
    rdi = t562;

    // 0x180b2bc2f: mov r11, qword ptr [rbp - 0x28]
    r11 = v9762;

    // 0x180b2bc3b: mov r10, rax
    r10 = v12680;

    // 0x180b2bc3e: sub r10, r8
    r10 = v12822;

    // 0x180b2bc41: sub r10, rcx
    r10 = v12824;

    // 0x180b2bc44: sub r10, rdi
    r10 = v12832;

    // 0x180b2bc51: add r9, r10
    r9 = t563;

    // 0x180b2bc59: add rax, qword ptr [rbp - 0xf0]
    rax = t564;

    // 0x180b2bc60: sub rax, rdx
    rax = v12862;

    // 0x180b2bc63: sub rax, rsi
    rax = v12870;

    // 0x180b2bc66: sub rax, rcx
    rax = v12878;

    // 0x180b2bc69: sub rax, rdi
    rax = v12886;

    // 0x180b2bc6c: sub rax, r9
    rax = v12894;

    // 0x180b2bc79: add rdx, rax
    rdx = t565;

    // 0x180b2bc84: imul rax, r14, 0x1e710
    rax = t566;

    // 0x180b2bc8b: add rax, r15
    rax = t567;

    // 0x180b2bc8e: add rax, rbx
    rax = t568;

    // 0x180b2bc91: add rax, r8
    rax = v12936;

    // 0x180b2bc94: add rax, rcx
    rax = v12944;

    // 0x180b2bc97: add rax, rdi
    rax = v12952;

    // 0x180b2bc9a: add rax, r9
    rax = v12960;

    // 0x180b2bca7: add rcx, rax
    rcx = t569;

    // 0x180b2bcaa: add rcx, rdx
    rcx = v12978;

    // 0x180b2bcb4: mov rcx, qword ptr [rbp - 0x238]
    rcx = v3001;

    // 0x180b2bcc9: add rax, rcx
    rax = v13011;

    // 0x180b2bcdd: add rax, qword ptr [rbp - 0xf8]
    rax = t570;

    // 0x180b2bcf5: add rcx, rax
    rcx = v13044;

    // 0x180b2bd11: mov rdi, r14
    rdi = v12672;

    // 0x180b2bd14: imul r9, r14
    r9 = t571;

    // 0x180b2bd22: imul rdi, rax
    rdi = t572;

    // 0x180b2bd30: add rax, rdi
    rax = t573;

    // 0x180b2bd38: sub rdi, rax
    rdi = v13095;

    // 0x180b2bd45: add rcx, rdi
    rcx = t574;

    // 0x180b2bd48: imul rcx, qword ptr [rbp - 0x20]
    rcx = 0x0;

    // 0x180b2bd4d: sub rdi, rcx
    rdi = v13113;

    // 0x180b2bd5a: add rdx, rdi
    rdx = t575;

    // 0x180b2bd5d: imul rdx, r12
    rdx = 0x0;

    // 0x180b2bd61: sub rdi, rdx
    rdi = v13135;

    // 0x180b2bd6e: add rsi, rdi
    rsi = t576;

    // 0x180b2bd71: imul rsi, r11
    rsi = 0x0;

    // 0x180b2bd75: sub rdi, rsi
    rdi = v13157;

    // 0x180b2bd78: mov r8, rdi
    r8 = v13179;

    // 0x180b2bd85: add rdi, r8
    rdi = t577;

    // 0x180b2bd88: imul rdi, qword ptr [rbp - 0x18]
    rdi = 0x0;

    // 0x180b2bd8d: add r9, rbx
    r9 = t578;

    // 0x180b2bd90: add r9, rax
    r9 = v13203;

    // 0x180b2bd93: add r9, rcx
    r9 = v13211;

    // 0x180b2bd96: add r9, rdx
    r9 = v13219;

    // 0x180b2bd99: add r9, rsi
    r9 = v13227;

    // 0x180b2bd9c: add r9, rdi
    r9 = v13235;

    // 0x180b2bda9: add rax, r9
    rax = t579;

    // 0x180b2bdac: add rax, qword ptr [rbp - 0x70]
    rax = t580;

    // 0x180b2bdb0: mov r12, r13
    r12 = v11656;

    // 0x180b2bdba: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803cc7ee: mov rbp, qword ptr [r12 + 0x198]
    rbp = v12986;

    // 0x1803cc7f6: mov rax, qword ptr [r12 + 0x170]
    rax = v12435;

    // 0x1803b6262: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x62;
    *(uint64_t*)0x7fff001fee38 = 0x1803b6267;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t581;
    *(uint8_t*)0x7fff001fee4e = t582;
    *(uint8_t*)0x7fff001fee4d = t583;
    *(uint8_t*)0x7fff001fee4c = t584;
    *(uint8_t*)0x7fff001fee4b = t585;
    *(uint8_t*)0x7fff001fee4a = t586;
    *(uint8_t*)0x7fff001fee49 = t587;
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
    *(uint8_t*)0x7fff001fee7f = t588;
    *(uint8_t*)0x7fff001fee7e = t589;
    *(uint8_t*)0x7fff001fee7d = t590;
    *(uint8_t*)0x7fff001fee7c = t591;
    *(uint8_t*)0x7fff001fee7b = t592;
    *(uint8_t*)0x7fff001fee7a = t593;
    *(uint8_t*)0x7fff001fee79 = t594;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t595;
    *(uint8_t*)0x7fff001fee26 = t596;
    *(uint8_t*)0x7fff001fee25 = t597;
    *(uint8_t*)0x7fff001fee24 = t598;
    *(uint8_t*)0x7fff001fee23 = t599;
    *(uint8_t*)0x7fff001fee22 = t600;
    *(uint8_t*)0x7fff001fee21 = t601;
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
    *(uint8_t*)0x7fff001feebf = t602;
    *(uint8_t*)0x7fff001feebe = t603;
    *(uint8_t*)0x7fff001feebd = t604;
    *(uint8_t*)0x7fff001feebc = t605;
    *(uint8_t*)0x7fff001feebb = t606;
    *(uint8_t*)0x7fff001feeba = t607;
    *(uint8_t*)0x7fff001feeb9 = t608;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t609;
    *(uint8_t*)0x7fff001feec6 = t610;
    *(uint8_t*)0x7fff001feec5 = t611;
    *(uint8_t*)0x7fff001feec4 = t612;
    *(uint8_t*)0x7fff001feec3 = t613;
    *(uint8_t*)0x7fff001feec2 = t614;
    *(uint8_t*)0x7fff001feec1 = t615;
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
    *(uint8_t*)0x7fff001feee7 = t616;
    *(uint8_t*)0x7fff001feee6 = t617;
    *(uint8_t*)0x7fff001feee5 = t618;
    *(uint8_t*)0x7fff001feee4 = t619;
    *(uint8_t*)0x7fff001feee3 = t620;
    *(uint8_t*)0x7fff001feee2 = t621;
    *(uint8_t*)0x7fff001feee1 = t622;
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
    *(uint8_t*)0x7fff001feeff = t623;
    *(uint8_t*)0x7fff001feefe = t624;
    *(uint8_t*)0x7fff001feefd = t625;
    *(uint8_t*)0x7fff001feefc = t626;
    *(uint8_t*)0x7fff001feefb = t627;
    *(uint8_t*)0x7fff001feefa = t628;
    *(uint8_t*)0x7fff001feef9 = t629;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t630;
    *(uint8_t*)0x7fff001fef0e = t631;
    *(uint8_t*)0x7fff001fef0d = t632;
    *(uint8_t*)0x7fff001fef0c = t633;
    *(uint8_t*)0x7fff001fef0b = t634;
    *(uint8_t*)0x7fff001fef0a = t635;
    *(uint8_t*)0x7fff001fef09 = t636;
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
    *(uint8_t*)0x7fff001fef37 = t637;
    *(uint8_t*)0x7fff001fef36 = t638;
    *(uint8_t*)0x7fff001fef35 = t639;
    *(uint8_t*)0x7fff001fef34 = t640;
    *(uint8_t*)0x7fff001fef33 = t641;
    *(uint8_t*)0x7fff001fef32 = t642;
    *(uint8_t*)0x7fff001fef31 = t643;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t644;
    *(uint8_t*)0x7fff001fef66 = t645;
    *(uint8_t*)0x7fff001fef65 = t646;
    *(uint8_t*)0x7fff001fef64 = t647;
    *(uint8_t*)0x7fff001fef63 = t648;
    *(uint8_t*)0x7fff001fef62 = t649;
    *(uint8_t*)0x7fff001fef61 = t650;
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
    *(uint8_t*)0x7fff001fef7f = t651;
    *(uint8_t*)0x7fff001fef7e = t652;
    *(uint8_t*)0x7fff001fef7d = t653;
    *(uint8_t*)0x7fff001fef7c = t654;
    *(uint8_t*)0x7fff001fef7b = t655;
    *(uint8_t*)0x7fff001fef7a = t656;
    *(uint8_t*)0x7fff001fef79 = t657;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t658;
    *(uint8_t*)0x7fff001fefbe = t659;
    *(uint8_t*)0x7fff001fefbd = t660;
    *(uint8_t*)0x7fff001fefbc = t661;
    *(uint8_t*)0x7fff001fefbb = t662;
    *(uint8_t*)0x7fff001fefba = t663;
    *(uint8_t*)0x7fff001fefb9 = t664;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b6271: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180229f77: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180229f82: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x2e8eeba391bc0f323285442447ca4d80;

    // 0x180229f98: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180b29e7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t658;
    *(uint8_t*)0x7fff001fee36 = t659;
    *(uint8_t*)0x7fff001fee35 = t660;
    *(uint8_t*)0x7fff001fee34 = t661;
    *(uint8_t*)0x7fff001fee33 = t662;
    *(uint8_t*)0x7fff001fee32 = t663;
    *(uint8_t*)0x7fff001fee31 = t664;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b29e8c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xd5;
    *(uint8_t*)0x7fff001fecd6 = 0xc5;
    *(uint8_t*)0x7fff001fecd5 = 0x2a;
    *(uint8_t*)0x7fff001fecd4 = 0xb5;
    *(uint8_t*)0x7fff001fecd3 = 0x37;
    *(uint8_t*)0x7fff001fecd2 = 0x36;
    *(uint8_t*)0x7fff001fecd1 = 0xd4;
    *(uint64_t*)0x7fff001fecd0 = v2813;

    // 0x180b29e98: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t665;
    *(uint8_t*)0x7fff001fede6 = t666;
    *(uint8_t*)0x7fff001fede5 = t667;
    *(uint8_t*)0x7fff001fede4 = t668;
    *(uint8_t*)0x7fff001fede3 = t669;
    *(uint8_t*)0x7fff001fede2 = t670;
    *(uint8_t*)0x7fff001fede1 = t671;
    *(uint64_t*)0x7fff001fede0 = v2826;

    // 0x180b29ea1: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v2839;

    // 0x180b29ead: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v2852;

    // 0x180b29ed5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xef46c6d717ca58d9;

    // 0x180b29edb: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2893;

    // 0x180b29eee: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xef46c6d717ca58da;

    // 0x180b29efc: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v2927;

    // 0x180b29f2d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t672;
    *(uint8_t*)0x7fff001fedfe = t673;
    *(uint8_t*)0x7fff001fedfd = t674;
    *(uint8_t*)0x7fff001fedfc = t675;
    *(uint8_t*)0x7fff001fedfb = t676;
    *(uint8_t*)0x7fff001fedfa = t677;
    *(uint8_t*)0x7fff001fedf9 = t678;
    *(uint64_t*)0x7fff001fedf8 = v2972;

    // 0x180b29f4d: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0xe9;
    *(uint8_t*)0x7fff001febfe = 0xf5;
    *(uint8_t*)0x7fff001febfd = 0x52;
    *(uint8_t*)0x7fff001febfc = 0x8e;
    *(uint8_t*)0x7fff001febfb = 0xaf;
    *(uint8_t*)0x7fff001febfa = 0x81;
    *(uint8_t*)0x7fff001febf9 = 0xff;
    *(uint64_t*)0x7fff001febf8 = v3001;

    // 0x180b29f5c: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t679;
    *(uint8_t*)0x7fff001fec56 = t680;
    *(uint8_t*)0x7fff001fec55 = t681;
    *(uint8_t*)0x7fff001fec54 = t682;
    *(uint8_t*)0x7fff001fec53 = t683;
    *(uint8_t*)0x7fff001fec52 = t684;
    *(uint8_t*)0x7fff001fec51 = t685;
    *(uint64_t*)0x7fff001fec50 = v3020;

    // 0x180b29f6b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t686;
    *(uint8_t*)0x7fff001fed16 = t687;
    *(uint8_t*)0x7fff001fed15 = t688;
    *(uint8_t*)0x7fff001fed14 = t689;
    *(uint8_t*)0x7fff001fed13 = t690;
    *(uint8_t*)0x7fff001fed12 = t691;
    *(uint8_t*)0x7fff001fed11 = t692;
    *(uint64_t*)0x7fff001fed10 = v3033;

    // 0x180b29f82: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t693;
    *(uint8_t*)0x7fff001fec46 = t694;
    *(uint8_t*)0x7fff001fec45 = t695;
    *(uint8_t*)0x7fff001fec44 = t696;
    *(uint8_t*)0x7fff001fec43 = t697;
    *(uint8_t*)0x7fff001fec42 = t698;
    *(uint8_t*)0x7fff001fec41 = t699;
    *(uint64_t*)0x7fff001fec40 = v3048;

    // 0x180b29f91: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t700;
    *(uint8_t*)0x7fff001fec3e = t701;
    *(uint8_t*)0x7fff001fec3d = t702;
    *(uint8_t*)0x7fff001fec3c = t703;
    *(uint8_t*)0x7fff001fec3b = t704;
    *(uint8_t*)0x7fff001fec3a = t705;
    *(uint8_t*)0x7fff001fec39 = t706;
    *(uint64_t*)0x7fff001fec38 = v3061;

    // 0x180b29fa0: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x60;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x4;
    *(uint64_t*)0x7fff001fec30 = v3074;

    // 0x180b29fb7: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3089;

    // 0x180b29fc6: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3102;

    // 0x180b29fdd: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t707;
    *(uint8_t*)0x7fff001fec1e = t708;
    *(uint8_t*)0x7fff001fec1d = t709;
    *(uint8_t*)0x7fff001fec1c = t710;
    *(uint8_t*)0x7fff001fec1b = t711;
    *(uint8_t*)0x7fff001fec1a = t712;
    *(uint8_t*)0x7fff001fec19 = t713;
    *(uint64_t*)0x7fff001fec18 = v3117;

    // 0x180b29fec: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3130;

    // 0x180b29ffb: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3143;

    // 0x180b2a00a: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x32;
    *(uint8_t*)0x7fff001fec0e = 0x85;
    *(uint8_t*)0x7fff001fec0d = 0x44;
    *(uint8_t*)0x7fff001fec0c = 0x24;
    *(uint8_t*)0x7fff001fec0b = 0x47;
    *(uint8_t*)0x7fff001fec0a = 0xca;
    *(uint8_t*)0x7fff001fec09 = 0x4d;
    *(uint64_t*)0x7fff001fec08 = v3156;

    // 0x180b2a030: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3115;

    // 0x180b2a03d: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2a05a: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2a084: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2989;

    // 0x180b2a08f: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint8_t*)0x10 = 0x0;
    *(uint32_t*)0x10 = 0x0;

    // 0x180b2a097: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t714;

    // 0x180b2a09a: and ecx, r11d
    *(bytes<0>*)<sym> = t715;

    // 0x180b2a0a6: cmp ecx, edx
    *(bytes<0>*)<sym> = t716;

    // 0x180b2a0ac: add esi, edi
    *(bytes<0>*)<sym> = t717;

    // 0x180b2a0c2: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t718;

    // 0x180b2a0cc: and r8d, edi
    *(bytes<0>*)<sym> = t719;

    // 0x180b2a0cf: add r8d, edx
    *(bytes<0>*)<sym> = t720;

    // 0x180b2a10c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe3b68bb616747887;

    // 0x180b2a113: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3525;

    // 0x180b2a126: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe3b68bb616747888;

    // 0x180b2a143: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3557;

    // 0x180b2a160: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3602;

    // 0x180b2a16d: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2a189: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2a1ae: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3734;

    // 0x180b2a1fc: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3820;

    // 0x180b2a213: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3777;

    // 0x180b2a22e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v3046;

    // 0x180b2a235: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3902;

    // 0x180b2a243: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3929;

    // 0x180b2a24a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3810;

    // 0x180b2a24e: mov ecx, eax
    *(bytes<0>*)<sym> = t721;

    // 0x180b2a250: and ecx, ebx
    *(bytes<0>*)<sym> = t722;

    // 0x180b2a252: lea r8d, [rax + 0x2d8]
    *(bytes<0>*)<sym> = t723;

    // 0x180b2a259: and r8d, ebx
    *(bytes<0>*)<sym> = t724;

    // 0x180b2a263: mov esi, edx
    *(bytes<0>*)<sym> = t725;

    // 0x180b2a265: and esi, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x180b2a267: cmp r8d, ecx
    *(bytes<0>*)<sym> = t727;

    // 0x180b2a26a: adc edx, 0
    *(bytes<0>*)<sym> = t728;

    // 0x180b2a276: and ecx, ebx
    *(bytes<0>*)<sym> = t729;

    // 0x180b2a27c: cmp ecx, esi
    *(bytes<0>*)<sym> = t730;

    // 0x180b2a27e: adc eax, 0
    *(bytes<0>*)<sym> = t731;

    // 0x180b2a28b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t732;
    *(uint8_t*)0x7fff001feda6 = t733;
    *(uint8_t*)0x7fff001feda5 = t734;
    *(uint8_t*)0x7fff001feda4 = t735;
    *(uint8_t*)0x7fff001feda3 = t736;
    *(uint8_t*)0x7fff001feda2 = t737;
    *(uint8_t*)0x7fff001feda1 = t738;
    *(uint64_t*)0x7fff001feda0 = v4076;

    // 0x180b2a29c: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x3b;
    *(uint8_t*)0x7fff001fedce = 0xee;
    *(uint8_t*)0x7fff001fedcd = 0xc;
    *(uint8_t*)0x7fff001fedcc = 0x67;
    *(uint8_t*)0x7fff001fedcb = 0x6;
    *(uint8_t*)0x7fff001fedca = 0x1;
    *(uint8_t*)0x7fff001fedc9 = 0x3;
    *(uint64_t*)0x7fff001fedc8 = v3555;

    // 0x180b2a2c0: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4146;

    // 0x180b2a2cb: mov eax, r9d
    *(bytes<0>*)<sym> = t739;

    // 0x180b2a2ce: and eax, ebx
    *(bytes<0>*)<sym> = t740;

    // 0x180b2a2d0: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = t741;
    *(uint8_t*)0x7fff001fedda = t742;
    *(uint8_t*)0x7fff001fedd9 = t743;
    *(uint32_t*)0x7fff001fedd8 = v4170;

    // 0x180b2a2d8: mov ecx, r9d
    *(bytes<0>*)<sym> = t739;

    // 0x180b2a2db: and ecx, 0x2fc813
    *(bytes<0>*)<sym> = t744;

    // 0x180b2a2e4: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4205;

    // 0x180b2a2ee: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4218;

    // 0x180b2a2f2: lea eax, [rax + rcx*2]
    *(bytes<0>*)<sym> = t745;

    // 0x180b2a2fa: lea edx, [r9 + rcx]
    *(bytes<0>*)<sym> = t746;

    // 0x180b2a2fe: and edx, ebx
    *(bytes<0>*)<sym> = t747;

    // 0x180b2a300: neg eax
    *(bytes<0>*)<sym> = t748;

    // 0x180b2a302: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t749;

    // 0x180b2a306: add r10d, 0x6fc813
    *(bytes<0>*)<sym> = t750;

    // 0x180b2a30d: and r10d, ebx
    *(bytes<0>*)<sym> = t751;

    // 0x180b2a317: mov r8d, eax
    *(bytes<0>*)<sym> = t752;

    // 0x180b2a31d: and r8d, ebx
    *(bytes<0>*)<sym> = t753;

    // 0x180b2a320: mov dword ptr [rbp - 0x60], r8d
    *(uint8_t*)0x7fff001fedd3 = t754;
    *(uint8_t*)0x7fff001fedd2 = t755;
    *(uint8_t*)0x7fff001fedd1 = t756;
    *(uint32_t*)0x7fff001fedd0 = v4295;

    // 0x180b2a32b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t757;
    *(uint8_t*)0x7fff001fee1e = t758;
    *(uint8_t*)0x7fff001fee1d = t759;
    *(uint8_t*)0x7fff001fee1c = t760;
    *(uint8_t*)0x7fff001fee1b = t761;
    *(uint8_t*)0x7fff001fee1a = t762;
    *(uint8_t*)0x7fff001fee19 = t763;
    *(uint64_t*)0x7fff001fee18 = v4312;

    // 0x180b2a32f: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xee;
    *(uint64_t*)0x7fff001fec58 = v2673;

    // 0x180b2a336: mov r12d, eax
    *(bytes<0>*)<sym> = t764;

    // 0x180b2a339: and r12d, 0x3c633d
    *(bytes<0>*)<sym> = t765;

    // 0x180b2a342: cmp edx, ecx
    *(bytes<0>*)<sym> = t766;

    // 0x180b2a34a: cmp r10d, edx
    *(bytes<0>*)<sym> = t767;

    // 0x180b2a351: lea r8d, [rax + rdi]
    *(bytes<0>*)<sym> = t768;

    // 0x180b2a358: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t769;
    *(uint8_t*)0x7fff001fee0e = t770;
    *(uint8_t*)0x7fff001fee0d = t771;
    *(uint8_t*)0x7fff001fee0c = t772;
    *(uint8_t*)0x7fff001fee0b = t773;
    *(uint8_t*)0x7fff001fee0a = t774;
    *(uint8_t*)0x7fff001fee09 = t775;
    *(uint64_t*)0x7fff001fee08 = v4293;

    // 0x180b2a362: lea esi, [r8 + r11]
    *(bytes<0>*)<sym> = t776;

    // 0x180b2a368: sub esi, r12d
    *(bytes<0>*)<sym> = t777;

    // 0x180b2a36b: sub esi, r15d
    *(bytes<0>*)<sym> = t778;

    // 0x180b2a377: and edx, ebx
    *(bytes<0>*)<sym> = t779;

    // 0x180b2a379: and edi, ebx
    *(bytes<0>*)<sym> = t780;

    // 0x180b2a385: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t781;
    *(uint8_t*)0x7fff001fedee = t782;
    *(uint8_t*)0x7fff001feded = t783;
    *(uint8_t*)0x7fff001fedec = t784;
    *(uint8_t*)0x7fff001fedeb = t785;
    *(uint8_t*)0x7fff001fedea = t786;
    *(uint8_t*)0x7fff001fede9 = t787;
    *(uint64_t*)0x7fff001fede8 = v4461;

    // 0x180b2a390: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t788;
    *(uint8_t*)0x7fff001fee16 = t789;
    *(uint8_t*)0x7fff001fee15 = t790;
    *(uint8_t*)0x7fff001fee14 = t791;
    *(uint8_t*)0x7fff001fee13 = t792;
    *(uint8_t*)0x7fff001fee12 = t793;
    *(uint8_t*)0x7fff001fee11 = t794;
    *(uint64_t*)0x7fff001fee10 = v4483;

    // 0x180b2a394: mov esi, ecx
    *(bytes<0>*)<sym> = t795;

    // 0x180b2a396: and esi, 0x3d785
    *(bytes<0>*)<sym> = t796;

    // 0x180b2a39e: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t797;

    // 0x180b2a3a8: and ecx, eax
    *(bytes<0>*)<sym> = t798;

    // 0x180b2a3ac: cmp edx, r11d
    *(bytes<0>*)<sym> = t799;

    // 0x180b2a3b2: or eax, ecx
    *(bytes<0>*)<sym> = t800;

    // 0x180b2a3b6: cmp edi, edx
    *(bytes<0>*)<sym> = t801;

    // 0x180b2a3bb: add r12d, r15d
    *(bytes<0>*)<sym> = t802;

    // 0x180b2a3be: neg r12d
    *(bytes<0>*)<sym> = t803;

    // 0x180b2a3c3: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t804;

    // 0x180b2a3cd: and edx, r15d
    *(bytes<0>*)<sym> = t805;

    // 0x180b2a3d0: or edx, ecx
    *(bytes<0>*)<sym> = t806;

    // 0x180b2a3d2: add edx, esi
    *(bytes<0>*)<sym> = t807;

    // 0x180b2a3d4: add eax, r14d
    *(bytes<0>*)<sym> = t808;

    // 0x180b2a3d7: sub eax, edx
    *(bytes<0>*)<sym> = t809;

    // 0x180b2a3d9: add eax, 0x3ebc2
    *(bytes<0>*)<sym> = t810;

    // 0x180b2a3f2: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t811;
    *(uint8_t*)0x7fff001fed36 = t812;
    *(uint8_t*)0x7fff001fed35 = t813;
    *(uint8_t*)0x7fff001fed34 = t814;
    *(uint8_t*)0x7fff001fed33 = t815;
    *(uint8_t*)0x7fff001fed32 = t816;
    *(uint8_t*)0x7fff001fed31 = t817;
    *(uint64_t*)0x7fff001fed30 = v4680;

    // 0x180b2a433: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v4747;

    // 0x180b2a43f: mov ecx, r9d
    *(bytes<0>*)<sym> = t739;

    // 0x180b2a442: and ecx, eax
    *(bytes<0>*)<sym> = t818;

    // 0x180b2a448: lea ecx, [r10 + rcx*2]
    *(bytes<0>*)<sym> = t819;

    // 0x180b2a44c: add eax, r9d
    *(bytes<0>*)<sym> = t820;

    // 0x180b2a44f: and eax, ebx
    *(bytes<0>*)<sym> = t821;

    // 0x180b2a451: neg ecx
    *(bytes<0>*)<sym> = t822;

    // 0x180b2a453: add r9d, ecx
    *(bytes<0>*)<sym> = t823;

    // 0x180b2a456: add r9d, 0xea292
    *(bytes<0>*)<sym> = t824;

    // 0x180b2a45d: and r9d, ebx
    *(bytes<0>*)<sym> = t825;

    // 0x180b2a464: mov edx, ecx
    *(bytes<0>*)<sym> = t826;

    // 0x180b2a466: and edx, 0x5fe258
    *(bytes<0>*)<sym> = t827;

    // 0x180b2a46e: cmp r9d, eax
    *(bytes<0>*)<sym> = t828;

    // 0x180b2a474: cmp eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t829;

    // 0x180b2a477: mov eax, r13d
    *(bytes<0>*)<sym> = t830;

    // 0x180b2a47a: adc eax, 0x2ff12c
    *(bytes<0>*)<sym> = t831;

    // 0x180b2a481: sub esi, edx
    *(bytes<0>*)<sym> = t832;

    // 0x180b2a483: sub esi, ecx
    *(bytes<0>*)<sym> = t833;

    // 0x180b2a48e: and edi, ebx
    *(bytes<0>*)<sym> = t834;

    // 0x180b2a494: mov esi, r13d
    *(bytes<0>*)<sym> = t835;

    // 0x180b2a497: and esi, 0x59c6
    *(bytes<0>*)<sym> = t836;

    // 0x180b2a49d: and eax, ebx
    *(bytes<0>*)<sym> = t837;

    // 0x180b2a49f: or edx, ecx
    *(bytes<0>*)<sym> = t838;

    // 0x180b2a4a1: neg edx
    *(bytes<0>*)<sym> = t839;

    // 0x180b2a4a6: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t840;

    // 0x180b2a4b0: and r8d, ecx
    *(bytes<0>*)<sym> = t841;

    // 0x180b2a4b5: cmp edi, eax
    *(bytes<0>*)<sym> = t842;

    // 0x180b2a4ba: or ecx, r8d
    *(bytes<0>*)<sym> = t843;

    // 0x180b2a4bd: or ecx, esi
    *(bytes<0>*)<sym> = t844;

    // 0x180b2a4bf: cmp eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t845;

    // 0x180b2a4c6: adc eax, 0
    *(bytes<0>*)<sym> = t846;

    // 0x180b2a4c9: sub eax, ecx
    *(bytes<0>*)<sym> = t847;

    // 0x180b2a4cb: add eax, 0x22ce3
    *(bytes<0>*)<sym> = t848;

    // 0x180b2a4e4: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t849;
    *(uint8_t*)0x7fff001fed3e = t850;
    *(uint8_t*)0x7fff001fed3d = t851;
    *(uint8_t*)0x7fff001fed3c = t852;
    *(uint8_t*)0x7fff001fed3b = t853;
    *(uint8_t*)0x7fff001fed3a = t854;
    *(uint8_t*)0x7fff001fed39 = t855;
    *(uint64_t*)0x7fff001fed38 = v5078;

    // 0x180b2a515: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5137;

    // 0x180b2a522: mov ecx, edx
    *(bytes<0>*)<sym> = t856;

    // 0x180b2a524: and ecx, eax
    *(bytes<0>*)<sym> = t857;

    // 0x180b2a526: lea ecx, [r10 + rcx*2]
    *(bytes<0>*)<sym> = t858;

    // 0x180b2a52a: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t859;

    // 0x180b2a52d: and esi, ebx
    *(bytes<0>*)<sym> = t860;

    // 0x180b2a52f: neg ecx
    *(bytes<0>*)<sym> = t861;

    // 0x180b2a531: lea r10d, [rdx + rcx]
    *(bytes<0>*)<sym> = t862;

    // 0x180b2a535: add r10d, 0x2aa63b
    *(bytes<0>*)<sym> = t863;

    // 0x180b2a53c: and r10d, ebx
    *(bytes<0>*)<sym> = t864;

    // 0x180b2a543: mov r15d, r14d
    *(bytes<0>*)<sym> = t865;

    // 0x180b2a546: and r15d, 0x102b34
    *(bytes<0>*)<sym> = t866;

    // 0x180b2a54f: cmp esi, eax
    *(bytes<0>*)<sym> = t867;

    // 0x180b2a557: cmp r10d, esi
    *(bytes<0>*)<sym> = t868;

    // 0x180b2a562: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t869;

    // 0x180b2a56b: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t870;

    // 0x180b2a571: sub esi, r15d
    *(bytes<0>*)<sym> = t871;

    // 0x180b2a574: sub esi, r12d
    *(bytes<0>*)<sym> = t872;

    // 0x180b2a580: and ecx, ebx
    *(bytes<0>*)<sym> = t873;

    // 0x180b2a582: and edi, ebx
    *(bytes<0>*)<sym> = t874;

    // 0x180b2a584: mov esi, r13d
    *(bytes<0>*)<sym> = t835;

    // 0x180b2a587: and esi, 0x3bc2b
    *(bytes<0>*)<sym> = t875;

    // 0x180b2a590: cmp ecx, eax
    *(bytes<0>*)<sym> = t876;

    // 0x180b2a598: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t877;

    // 0x180b2a5a2: and eax, edx
    *(bytes<0>*)<sym> = t878;

    // 0x180b2a5a4: or eax, r9d
    *(bytes<0>*)<sym> = t879;

    // 0x180b2a5a9: or r15d, r12d
    *(bytes<0>*)<sym> = t880;

    // 0x180b2a5af: and edx, r12d
    *(bytes<0>*)<sym> = t881;

    // 0x180b2a5b5: cmp edi, ecx
    *(bytes<0>*)<sym> = t882;

    // 0x180b2a5bb: or r8d, edx
    *(bytes<0>*)<sym> = t883;

    // 0x180b2a5be: add r8d, esi
    *(bytes<0>*)<sym> = t884;

    // 0x180b2a5c5: add eax, r12d
    *(bytes<0>*)<sym> = t885;

    // 0x180b2a5c8: sub eax, r8d
    *(bytes<0>*)<sym> = t886;

    // 0x180b2a5cb: add eax, 0x3de15
    *(bytes<0>*)<sym> = t887;

    // 0x180b2a5e4: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t888;
    *(uint8_t*)0x7fff001fed4e = t889;
    *(uint8_t*)0x7fff001fed4d = t890;
    *(uint8_t*)0x7fff001fed4c = t891;
    *(uint8_t*)0x7fff001fed4b = t892;
    *(uint8_t*)0x7fff001fed4a = t893;
    *(uint8_t*)0x7fff001fed49 = t894;
    *(uint64_t*)0x7fff001fed48 = v5487;

    // 0x180b2a622: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v5552;

    // 0x180b2a62d: mov eax, edx
    *(bytes<0>*)<sym> = t895;

    // 0x180b2a62f: and eax, 0x1a5628
    *(bytes<0>*)<sym> = t896;

    // 0x180b2a638: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t897;

    // 0x180b2a63b: lea ecx, [rdx + 0x5a5628]
    *(bytes<0>*)<sym> = t898;

    // 0x180b2a641: and ecx, ebx
    *(bytes<0>*)<sym> = t899;

    // 0x180b2a643: neg eax
    *(bytes<0>*)<sym> = t900;

    // 0x180b2a645: lea r10d, [rdx + rax]
    *(bytes<0>*)<sym> = t901;

    // 0x180b2a649: add r10d, 0x5a5628
    *(bytes<0>*)<sym> = t902;

    // 0x180b2a650: and r10d, ebx
    *(bytes<0>*)<sym> = t903;

    // 0x180b2a653: mov edx, r14d
    *(bytes<0>*)<sym> = t865;

    // 0x180b2a656: and edx, 0x50f40b
    *(bytes<0>*)<sym> = t904;

    // 0x180b2a65e: cmp r10d, ecx
    *(bytes<0>*)<sym> = t905;

    // 0x180b2a664: cmp ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t906;

    // 0x180b2a66b: mov ecx, r13d
    *(bytes<0>*)<sym> = t907;

    // 0x180b2a66e: adc ecx, 0x687a05
    *(bytes<0>*)<sym> = t908;

    // 0x180b2a676: sub esi, edx
    *(bytes<0>*)<sym> = t909;

    // 0x180b2a678: sub esi, eax
    *(bytes<0>*)<sym> = t910;

    // 0x180b2a683: and edi, ebx
    *(bytes<0>*)<sym> = t911;

    // 0x180b2a689: and esi, 0x12831
    *(bytes<0>*)<sym> = t912;

    // 0x180b2a68f: and ecx, ebx
    *(bytes<0>*)<sym> = t913;

    // 0x180b2a694: cmp edi, ecx
    *(bytes<0>*)<sym> = t914;

    // 0x180b2a69a: add edx, eax
    *(bytes<0>*)<sym> = t915;

    // 0x180b2a69c: neg edx
    *(bytes<0>*)<sym> = t916;

    // 0x180b2a6a0: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t917;

    // 0x180b2a6aa: and edi, eax
    *(bytes<0>*)<sym> = t918;

    // 0x180b2a6ac: or edi, r8d
    *(bytes<0>*)<sym> = t919;

    // 0x180b2a6af: add edi, esi
    *(bytes<0>*)<sym> = t920;

    // 0x180b2a6b1: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t921;

    // 0x180b2a6b4: mov eax, r12d
    *(bytes<0>*)<sym> = t922;

    // 0x180b2a6b7: adc eax, 0
    *(bytes<0>*)<sym> = t923;

    // 0x180b2a6ba: sub eax, edi
    *(bytes<0>*)<sym> = t924;

    // 0x180b2a6bc: add eax, 0x9418
    *(bytes<0>*)<sym> = t925;

    // 0x180b2a6d5: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t926;
    *(uint8_t*)0x7fff001fedb6 = t927;
    *(uint8_t*)0x7fff001fedb5 = t928;
    *(uint8_t*)0x7fff001fedb4 = t929;
    *(uint8_t*)0x7fff001fedb3 = t930;
    *(uint8_t*)0x7fff001fedb2 = t931;
    *(uint8_t*)0x7fff001fedb1 = t932;
    *(uint64_t*)0x7fff001fedb0 = v5871;

    // 0x180b2a701: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5928;

    // 0x180b2a70c: mov eax, edi
    *(bytes<0>*)<sym> = t933;

    // 0x180b2a70e: and eax, 0x324141
    *(bytes<0>*)<sym> = t934;

    // 0x180b2a717: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t935;

    // 0x180b2a71f: lea esi, [rdi + rdx]
    *(bytes<0>*)<sym> = t936;

    // 0x180b2a722: and esi, ebx
    *(bytes<0>*)<sym> = t937;

    // 0x180b2a724: neg eax
    *(bytes<0>*)<sym> = t938;

    // 0x180b2a726: lea r10d, [rdi + rax]
    *(bytes<0>*)<sym> = t939;

    // 0x180b2a72a: add r10d, 0x724141
    *(bytes<0>*)<sym> = t940;

    // 0x180b2a731: and r10d, ebx
    *(bytes<0>*)<sym> = t941;

    // 0x180b2a734: mov r12d, r14d
    *(bytes<0>*)<sym> = t865;

    // 0x180b2a737: and r12d, 0x61edc3
    *(bytes<0>*)<sym> = t942;

    // 0x180b2a740: cmp esi, edx
    *(bytes<0>*)<sym> = t943;

    // 0x180b2a748: cmp r10d, esi
    *(bytes<0>*)<sym> = t944;

    // 0x180b2a74f: lea esi, [rcx + r13]
    *(bytes<0>*)<sym> = t945;

    // 0x180b2a758: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t946;

    // 0x180b2a75d: sub edx, r12d
    *(bytes<0>*)<sym> = t947;

    // 0x180b2a760: sub edx, r15d
    *(bytes<0>*)<sym> = t948;

    // 0x180b2a76d: and edi, ebx
    *(bytes<0>*)<sym> = t949;

    // 0x180b2a76f: and r8d, ebx
    *(bytes<0>*)<sym> = t950;

    // 0x180b2a776: and edx, 0x2f034
    *(bytes<0>*)<sym> = t951;

    // 0x180b2a77f: cmp edi, eax
    *(bytes<0>*)<sym> = t952;

    // 0x180b2a787: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t953;

    // 0x180b2a790: and eax, ecx
    *(bytes<0>*)<sym> = t954;

    // 0x180b2a792: or eax, r9d
    *(bytes<0>*)<sym> = t955;

    // 0x180b2a797: cmp r8d, edi
    *(bytes<0>*)<sym> = t956;

    // 0x180b2a7ae: add r12d, r15d
    *(bytes<0>*)<sym> = t957;

    // 0x180b2a7b1: neg r12d
    *(bytes<0>*)<sym> = t958;

    // 0x180b2a7b6: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t959;

    // 0x180b2a7c1: and esi, r15d
    *(bytes<0>*)<sym> = t960;

    // 0x180b2a7c4: or esi, ecx
    *(bytes<0>*)<sym> = t961;

    // 0x180b2a7c6: or esi, edx
    *(bytes<0>*)<sym> = t962;

    // 0x180b2a7cc: add eax, r8d
    *(bytes<0>*)<sym> = t963;

    // 0x180b2a7cf: sub eax, esi
    *(bytes<0>*)<sym> = t964;

    // 0x180b2a7d1: add eax, 0x1781a
    *(bytes<0>*)<sym> = t965;

    // 0x180b2a7ea: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t966;
    *(uint8_t*)0x7fff001fed7e = t967;
    *(uint8_t*)0x7fff001fed7d = t968;
    *(uint8_t*)0x7fff001fed7c = t969;
    *(uint8_t*)0x7fff001fed7b = t970;
    *(uint8_t*)0x7fff001fed7a = t971;
    *(uint8_t*)0x7fff001fed79 = t972;
    *(uint64_t*)0x7fff001fed78 = v6297;

    // 0x180b2a827: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x20;
    *(uint8_t*)0x7fff001fed6e = 0xe;
    *(uint8_t*)0x7fff001fed6d = 0x7d;
    *(uint8_t*)0x7fff001fed6c = 0x25;
    *(uint64_t*)0x7fff001fed68 = v6362;

    // 0x180b2a832: mov eax, edx
    *(bytes<0>*)<sym> = t973;

    // 0x180b2a834: and eax, 0xc3bdf
    *(bytes<0>*)<sym> = t974;

    // 0x180b2a83d: lea eax, [r14 + rax*2]
    *(bytes<0>*)<sym> = t975;

    // 0x180b2a841: lea ecx, [rdx + 0x4c3bdf]
    *(bytes<0>*)<sym> = t976;

    // 0x180b2a847: and ecx, ebx
    *(bytes<0>*)<sym> = t977;

    // 0x180b2a849: neg eax
    *(bytes<0>*)<sym> = t978;

    // 0x180b2a84b: lea r9d, [rdx + rax]
    *(bytes<0>*)<sym> = t979;

    // 0x180b2a84f: add r9d, 0x4c3bdf
    *(bytes<0>*)<sym> = t980;

    // 0x180b2a856: and r9d, ebx
    *(bytes<0>*)<sym> = t981;

    // 0x180b2a85d: mov r15d, eax
    *(bytes<0>*)<sym> = t982;

    // 0x180b2a860: and r15d, 0x7dea25
    *(bytes<0>*)<sym> = t983;

    // 0x180b2a869: cmp r9d, ecx
    *(bytes<0>*)<sym> = t984;

    // 0x180b2a86f: cmp ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t985;

    // 0x180b2a876: adc ecx, 0x7ef512
    *(bytes<0>*)<sym> = t986;

    // 0x180b2a88d: mov qword ptr [rdx + rsi], rdi
    *(uint64_t*)0x7fff001fecc8 = v6190;

    // 0x180b2a893: sub edx, r15d
    *(bytes<0>*)<sym> = t987;

    // 0x180b2a896: sub edx, eax
    *(bytes<0>*)<sym> = t988;

    // 0x180b2a8a1: and esi, ebx
    *(bytes<0>*)<sym> = t989;

    // 0x180b2a8a7: and edx, 0x3864b
    *(bytes<0>*)<sym> = t990;

    // 0x180b2a8ad: and ecx, ebx
    *(bytes<0>*)<sym> = t991;

    // 0x180b2a8b1: cmp esi, ecx
    *(bytes<0>*)<sym> = t992;

    // 0x180b2a8b7: add r15d, eax
    *(bytes<0>*)<sym> = t993;

    // 0x180b2a8ba: neg r15d
    *(bytes<0>*)<sym> = t994;

    // 0x180b2a8bf: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t995;

    // 0x180b2a8ca: and esi, eax
    *(bytes<0>*)<sym> = t996;

    // 0x180b2a8cc: or esi, edi
    *(bytes<0>*)<sym> = t997;

    // 0x180b2a8ce: add esi, edx
    *(bytes<0>*)<sym> = t998;

    // 0x180b2a8d0: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t999;

    // 0x180b2a8d3: mov eax, r8d
    *(bytes<0>*)<sym> = t1000;

    // 0x180b2a8d6: adc eax, 0
    *(bytes<0>*)<sym> = t1001;

    // 0x180b2a8d9: sub eax, esi
    *(bytes<0>*)<sym> = t1002;

    // 0x180b2a8db: add eax, 0x3c325
    *(bytes<0>*)<sym> = t1003;

    // 0x180b2a8f4: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t1004;
    *(uint8_t*)0x7fff001fec7e = t1005;
    *(uint8_t*)0x7fff001fec7d = t1006;
    *(uint8_t*)0x7fff001fec7c = t1007;
    *(uint8_t*)0x7fff001fec7b = t1008;
    *(uint8_t*)0x7fff001fec7a = t1009;
    *(uint8_t*)0x7fff001fec79 = t1010;
    *(uint64_t*)0x7fff001fec78 = v6695;

    // 0x180b2a925: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v6754;

    // 0x180b2a930: mov eax, r12d
    *(bytes<0>*)<sym> = t1011;

    // 0x180b2a933: and eax, 0x1e0f38
    *(bytes<0>*)<sym> = t1012;

    // 0x180b2a938: lea eax, [r14 + rax*2]
    *(bytes<0>*)<sym> = t1013;

    // 0x180b2a941: lea edx, [r12 + rcx]
    *(bytes<0>*)<sym> = t1014;

    // 0x180b2a945: and edx, ebx
    *(bytes<0>*)<sym> = t1015;

    // 0x180b2a947: neg eax
    *(bytes<0>*)<sym> = t1016;

    // 0x180b2a949: lea r13d, [r12 + rax]
    *(bytes<0>*)<sym> = t1017;

    // 0x180b2a94d: add r13d, 0x5e0f38
    *(bytes<0>*)<sym> = t1018;

    // 0x180b2a954: and r13d, ebx
    *(bytes<0>*)<sym> = t1019;

    // 0x180b2a95b: mov r10d, r15d
    *(bytes<0>*)<sym> = t1020;

    // 0x180b2a95e: and r10d, 0x139d0b
    *(bytes<0>*)<sym> = t1021;

    // 0x180b2a967: cmp edx, ecx
    *(bytes<0>*)<sym> = t1022;

    // 0x180b2a96f: cmp r13d, edx
    *(bytes<0>*)<sym> = t1023;

    // 0x180b2a97a: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t1024;

    // 0x180b2a982: lea edx, [rdi + rsi]
    *(bytes<0>*)<sym> = t1025;

    // 0x180b2a987: sub edx, r10d
    *(bytes<0>*)<sym> = t1026;

    // 0x180b2a98a: sub edx, r11d
    *(bytes<0>*)<sym> = t1027;

    // 0x180b2a997: and ecx, ebx
    *(bytes<0>*)<sym> = t1028;

    // 0x180b2a999: and r8d, ebx
    *(bytes<0>*)<sym> = t1029;

    // 0x180b2a9a0: and edx, 0x29b1
    *(bytes<0>*)<sym> = t1030;

    // 0x180b2a9a9: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t1031;

    // 0x180b2a9b3: and r9d, eax
    *(bytes<0>*)<sym> = t1032;

    // 0x180b2a9b8: cmp ecx, esi
    *(bytes<0>*)<sym> = t1033;

    // 0x180b2a9bd: or eax, r9d
    *(bytes<0>*)<sym> = t1034;

    // 0x180b2a9c2: cmp r8d, ecx
    *(bytes<0>*)<sym> = t1035;

    // 0x180b2a9cb: add r10d, r11d
    *(bytes<0>*)<sym> = t1036;

    // 0x180b2a9d1: and ecx, r11d
    *(bytes<0>*)<sym> = t1037;

    // 0x180b2a9d4: or ecx, esi
    *(bytes<0>*)<sym> = t1038;

    // 0x180b2a9d6: add ecx, edx
    *(bytes<0>*)<sym> = t1039;

    // 0x180b2a9dc: add eax, r11d
    *(bytes<0>*)<sym> = t1040;

    // 0x180b2a9df: sub eax, ecx
    *(bytes<0>*)<sym> = t1041;

    // 0x180b2a9e1: add eax, 0x214d8
    *(bytes<0>*)<sym> = t1042;

    // 0x180b2a9fa: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = t1043;
    *(uint8_t*)0x7fff001fec8e = t1044;
    *(uint8_t*)0x7fff001fec8d = t1045;
    *(uint8_t*)0x7fff001fec8c = t1046;
    *(uint8_t*)0x7fff001fec8b = t1047;
    *(uint8_t*)0x7fff001fec8a = t1048;
    *(uint8_t*)0x7fff001fec89 = t1049;
    *(uint64_t*)0x7fff001fec88 = v7104;

    // 0x180b2aa35: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7167;

    // 0x180b2aa3c: mov eax, r12d
    *(bytes<0>*)<sym> = t1011;

    // 0x180b2aa3f: and eax, 0x3bd567
    *(bytes<0>*)<sym> = t1050;

    // 0x180b2aa48: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t1051;

    // 0x180b2aa4b: lea esi, [r12 + 0x7bd567]
    *(bytes<0>*)<sym> = t1052;

    // 0x180b2aa53: and esi, ebx
    *(bytes<0>*)<sym> = t1053;

    // 0x180b2aa55: neg eax
    *(bytes<0>*)<sym> = t1054;

    // 0x180b2aa57: lea r9d, [r12 + rax]
    *(bytes<0>*)<sym> = t1055;

    // 0x180b2aa5b: add r9d, 0x7bd567
    *(bytes<0>*)<sym> = t1056;

    // 0x180b2aa62: and r9d, ebx
    *(bytes<0>*)<sym> = t1057;

    // 0x180b2aa65: mov edx, r15d
    *(bytes<0>*)<sym> = t1020;

    // 0x180b2aa68: and edx, 0x5c34b1
    *(bytes<0>*)<sym> = t1058;

    // 0x180b2aa70: cmp r9d, esi
    *(bytes<0>*)<sym> = t1059;

    // 0x180b2aa76: cmp esi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1060;

    // 0x180b2aa7d: adc eax, 0x2e1a58
    *(bytes<0>*)<sym> = t1061;

    // 0x180b2aa84: sub esi, edx
    *(bytes<0>*)<sym> = t1062;

    // 0x180b2aa86: sub esi, ecx
    *(bytes<0>*)<sym> = t1063;

    // 0x180b2aa91: and edi, ebx
    *(bytes<0>*)<sym> = t1064;

    // 0x180b2aa97: and esi, 0x3b650
    *(bytes<0>*)<sym> = t1065;

    // 0x180b2aa9d: and eax, ebx
    *(bytes<0>*)<sym> = t1066;

    // 0x180b2aa9f: add edx, ecx
    *(bytes<0>*)<sym> = t1067;

    // 0x180b2aaa1: neg edx
    *(bytes<0>*)<sym> = t1068;

    // 0x180b2aaa6: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t1069;

    // 0x180b2aab0: and r8d, ecx
    *(bytes<0>*)<sym> = t1070;

    // 0x180b2aab5: cmp edi, eax
    *(bytes<0>*)<sym> = t1071;

    // 0x180b2aad2: mov qword ptr [rdx + rdi], r10
    *(uint8_t*)0x7fff001feccf = t1072;
    *(uint8_t*)0x7fff001fecce = t1073;
    *(uint8_t*)0x7fff001feccd = t1074;
    *(uint8_t*)0x7fff001feccc = t1075;
    *(uint8_t*)0x7fff001feccb = t1076;
    *(uint8_t*)0x7fff001fecca = t1077;
    *(uint8_t*)0x7fff001fecc9 = t1078;
    *(uint64_t*)0x7fff001fecc8 = v7414;

    // 0x180b2aad6: or ecx, r8d
    *(bytes<0>*)<sym> = t1079;

    // 0x180b2aad9: or ecx, esi
    *(bytes<0>*)<sym> = t1080;

    // 0x180b2aadb: cmp eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1081;

    // 0x180b2aade: mov eax, r11d
    *(bytes<0>*)<sym> = t1082;

    // 0x180b2aae1: adc eax, 0
    *(bytes<0>*)<sym> = t1083;

    // 0x180b2aae4: sub eax, ecx
    *(bytes<0>*)<sym> = t1084;

    // 0x180b2aae6: add eax, 0x1db28
    *(bytes<0>*)<sym> = t1085;

    // 0x180b2aaff: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = t1086;
    *(uint8_t*)0x7fff001fec66 = t1087;
    *(uint8_t*)0x7fff001fec65 = t1088;
    *(uint8_t*)0x7fff001fec64 = t1089;
    *(uint8_t*)0x7fff001fec63 = t1090;
    *(uint8_t*)0x7fff001fec62 = t1091;
    *(uint8_t*)0x7fff001fec61 = t1092;
    *(uint64_t*)0x7fff001fec60 = v7497;

    // 0x180b2ab3b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7e78c59d9e5dbb12;

    // 0x180b2ab6f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7567;

    // 0x180b2ab76: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x7c;
    *(uint8_t*)0x7fff001fed56 = 0x89;
    *(uint8_t*)0x7fff001fed55 = 0x5a;
    *(uint8_t*)0x7fff001fed54 = 0xf7;
    *(uint8_t*)0x7fff001fed53 = 0x3c;
    *(uint8_t*)0x7fff001fed52 = 0x2a;
    *(uint8_t*)0x7fff001fed51 = 0x22;
    *(uint64_t*)0x7fff001fed50 = v7637;

    // 0x180b2ab82: mov ecx, r12d
    *(bytes<0>*)<sym> = t1011;

    // 0x180b2ab85: and ecx, eax
    *(bytes<0>*)<sym> = t1093;

    // 0x180b2ab8b: lea ecx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t1094;

    // 0x180b2ab8e: lea esi, [r12 + rax]
    *(bytes<0>*)<sym> = t1095;

    // 0x180b2ab92: and esi, ebx
    *(bytes<0>*)<sym> = t1096;

    // 0x180b2ab94: neg ecx
    *(bytes<0>*)<sym> = t1097;

    // 0x180b2ab96: lea edx, [r12 + rcx]
    *(bytes<0>*)<sym> = t1098;

    // 0x180b2ab9a: add edx, 0x129d84
    *(bytes<0>*)<sym> = t1099;

    // 0x180b2aba0: and edx, ebx
    *(bytes<0>*)<sym> = t1100;

    // 0x180b2aba6: and r14d, 0x48d124
    *(bytes<0>*)<sym> = t1101;

    // 0x180b2abb0: cmp esi, eax
    *(bytes<0>*)<sym> = t1102;

    // 0x180b2abb9: cmp edx, esi
    *(bytes<0>*)<sym> = t1103;

    // 0x180b2abc3: add ecx, r10d
    *(bytes<0>*)<sym> = t1104;

    // 0x180b2abcb: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t1105;

    // 0x180b2abd3: and ecx, ebx
    *(bytes<0>*)<sym> = t1106;

    // 0x180b2abd5: sub esi, r14d
    *(bytes<0>*)<sym> = t1107;

    // 0x180b2abd8: sub esi, r9d
    *(bytes<0>*)<sym> = t1108;

    // 0x180b2abdb: and ebx, esi
    *(bytes<0>*)<sym> = t1109;

    // 0x180b2abe8: and r11d, 0x126f8
    *(bytes<0>*)<sym> = t1110;

    // 0x180b2abf1: cmp ecx, eax
    *(bytes<0>*)<sym> = t1111;

    // 0x180b2abf9: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t1112;

    // 0x180b2ac02: and eax, r10d
    *(bytes<0>*)<sym> = t1113;

    // 0x180b2ac05: or eax, esi
    *(bytes<0>*)<sym> = t1114;

    // 0x180b2ac0a: or esi, r9d
    *(bytes<0>*)<sym> = t1115;

    // 0x180b2ac0d: neg esi
    *(bytes<0>*)<sym> = t1116;

    // 0x180b2ac14: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t1117;

    // 0x180b2ac1e: and esi, r9d
    *(bytes<0>*)<sym> = t1118;

    // 0x180b2ac23: cmp ebx, ecx
    *(bytes<0>*)<sym> = t1119;

    // 0x180b2ac41: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001feccf = t1120;
    *(uint8_t*)0x7fff001fecce = t1121;
    *(uint8_t*)0x7fff001feccd = t1122;
    *(uint8_t*)0x7fff001feccc = t1123;
    *(uint8_t*)0x7fff001feccb = t1124;
    *(uint8_t*)0x7fff001fecca = t1125;
    *(uint8_t*)0x7fff001fecc9 = t1126;
    *(uint64_t*)0x7fff001fecc8 = v7951;

    // 0x180b2ac45: or edi, esi
    *(bytes<0>*)<sym> = t1127;

    // 0x180b2ac47: or edi, r11d
    *(bytes<0>*)<sym> = t1128;

    // 0x180b2ac4a: add eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t1129;

    // 0x180b2ac4d: sub eax, edi
    *(bytes<0>*)<sym> = t1130;

    // 0x180b2ac5c: add eax, 0x937c
    *(bytes<0>*)<sym> = t1131;

    // 0x180b2ac8c: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t1132;
    *(uint8_t*)0x7fff001fec6e = t1133;
    *(uint8_t*)0x7fff001fec6d = t1134;
    *(uint8_t*)0x7fff001fec6c = t1135;
    *(uint8_t*)0x7fff001fec6b = t1136;
    *(uint8_t*)0x7fff001fec6a = t1137;
    *(uint8_t*)0x7fff001fec69 = t1138;
    *(uint64_t*)0x7fff001fec68 = v8061;

    // 0x180b2acd2: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x40;
    *(uint8_t*)0x7fff001fed66 = 0xa8;
    *(uint8_t*)0x7fff001fed65 = 0xcc;
    *(uint8_t*)0x7fff001fed64 = 0x46;
    *(uint8_t*)0x7fff001fed63 = 0x85;
    *(uint8_t*)0x7fff001fed62 = 0xfa;
    *(uint8_t*)0x7fff001fed61 = 0xa4;
    *(uint64_t*)0x7fff001fed60 = v8135;

    // 0x180b2ad02: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8196;

    // 0x180b2ad0f: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8211;

    // 0x180b2ad1b: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180b2ad21: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8239;

    // 0x180b2ad2c: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x180b2ad32: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2ad3c: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v8282;

    // 0x180b2adb8: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t1139;
    *(uint8_t*)0x7fff001feca6 = t1140;
    *(uint8_t*)0x7fff001feca5 = t1141;
    *(uint8_t*)0x7fff001feca4 = t1142;
    *(uint8_t*)0x7fff001feca3 = t1143;
    *(uint8_t*)0x7fff001feca2 = t1144;
    *(uint8_t*)0x7fff001feca1 = t1145;
    *(uint64_t*)0x7fff001feca0 = v8418;

    // 0x180b2adfe: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t1146;
    *(uint8_t*)0x7fff001fec9e = t1147;
    *(uint8_t*)0x7fff001fec9d = t1148;
    *(uint8_t*)0x7fff001fec9c = t1149;
    *(uint8_t*)0x7fff001fec9b = t1150;
    *(uint8_t*)0x7fff001fec9a = t1151;
    *(uint8_t*)0x7fff001fec99 = t1152;
    *(uint64_t*)0x7fff001fec98 = v8500;

    // 0x180b2ae17: mov dword ptr [rbp - 0x134], ecx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x180b2ae67: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t1153;
    *(uint8_t*)0x7fff001fecb6 = t1154;
    *(uint8_t*)0x7fff001fecb5 = t1155;
    *(uint8_t*)0x7fff001fecb4 = t1156;
    *(uint8_t*)0x7fff001fecb3 = t1157;
    *(uint8_t*)0x7fff001fecb2 = t1158;
    *(uint8_t*)0x7fff001fecb1 = t1159;
    *(uint64_t*)0x7fff001fecb0 = v8635;

    // 0x180b2ae72: and r10d, edx
    *(bytes<0>*)<sym> = t1160;

    // 0x180b2aed3: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t1161;
    *(uint8_t*)0x7fff001fed36 = t1162;
    *(uint8_t*)0x7fff001fed35 = t1163;
    *(uint8_t*)0x7fff001fed34 = t1164;
    *(uint8_t*)0x7fff001fed33 = t1165;
    *(uint8_t*)0x7fff001fed32 = t1166;
    *(uint8_t*)0x7fff001fed31 = t1167;
    *(uint64_t*)0x7fff001fed30 = v8767;

    // 0x180b2aef1: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t1168;
    *(uint8_t*)0x7fff001fecbe = t1169;
    *(uint8_t*)0x7fff001fecbd = t1170;
    *(uint8_t*)0x7fff001fecbc = t1171;
    *(uint8_t*)0x7fff001fecbb = t1172;
    *(uint8_t*)0x7fff001fecba = t1173;
    *(uint8_t*)0x7fff001fecb9 = t1174;
    *(uint64_t*)0x7fff001fecb8 = v8791;

    // 0x180b2af07: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8812;

    // 0x180b2af2d: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8846;

    // 0x180b2af43: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfc6ff4032a37f232;

    // 0x180b2af49: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8887;

    // 0x180b2af50: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180b2af90: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcfee042aa1a2e112;

    // 0x180b2af97: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8988;

    // 0x180b2afa4: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9001;

    // 0x180b2afee: cmp r9, rax
    *(bytes<0>*)<sym> = 0x837824d0afe796ce;

    // 0x180b2aff5: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9112;

    // 0x180b2b002: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180b2b045: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001feccf = t1175;
    *(uint8_t*)0x7fff001fecce = t1176;
    *(uint8_t*)0x7fff001feccd = t1177;
    *(uint8_t*)0x7fff001feccc = t1178;
    *(uint8_t*)0x7fff001feccb = t1179;
    *(uint8_t*)0x7fff001fecca = t1180;
    *(uint8_t*)0x7fff001fecc9 = t1181;
    *(uint64_t*)0x7fff001fecc8 = v9180;

    // 0x180b2b07c: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0xc7;
    *(uint8_t*)0x7fff001fed2e = 0x5;
    *(uint8_t*)0x7fff001fed2d = 0xc2;
    *(uint8_t*)0x7fff001fed2c = 0x7b;
    *(uint8_t*)0x7fff001fed2b = 0x72;
    *(uint8_t*)0x7fff001fed2a = 0xe0;
    *(uint8_t*)0x7fff001fed29 = 0xc;
    *(uint64_t*)0x7fff001fed28 = v9246;

    // 0x180b2b0bc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9328;

    // 0x180b2b0f7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9405;

    // 0x180b2b0ff: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9418;

    // 0x180b2b110: cmp r10, rcx
    *(bytes<0>*)<sym> = t1182;

    // 0x180b2b117: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t1183;
    *(uint8_t*)0x7fff001fee2e = t1183;

    // 0x180b2b155: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001feccf = t1184;
    *(uint8_t*)0x7fff001fecce = t1185;
    *(uint8_t*)0x7fff001feccd = t1186;
    *(uint8_t*)0x7fff001feccc = t1187;
    *(uint8_t*)0x7fff001feccb = t1188;
    *(uint8_t*)0x7fff001fecca = t1189;
    *(uint8_t*)0x7fff001fecc9 = t1190;
    *(uint64_t*)0x7fff001fecc8 = v9500;

    // 0x180b2b16d: cmp r11, rcx
    *(bytes<0>*)<sym> = t1191;

    // 0x180b2b173: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t1192;
    *(uint8_t*)0x7fff001fee2d = t1192;

    // 0x180b2b1b0: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001feccf = t1193;
    *(uint8_t*)0x7fff001fecce = t1194;
    *(uint8_t*)0x7fff001feccd = t1195;
    *(uint8_t*)0x7fff001feccc = t1196;
    *(uint8_t*)0x7fff001feccb = t1197;
    *(uint8_t*)0x7fff001fecca = t1198;
    *(uint8_t*)0x7fff001fecc9 = t1199;
    *(uint64_t*)0x7fff001fecc8 = v9591;

    // 0x180b2b1c8: cmp r11, rcx
    *(bytes<0>*)<sym> = t1200;

    // 0x180b2b20b: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001feccf = t1201;
    *(uint8_t*)0x7fff001fecce = t1202;
    *(uint8_t*)0x7fff001feccd = t1203;
    *(uint8_t*)0x7fff001feccc = t1204;
    *(uint8_t*)0x7fff001feccb = t1205;
    *(uint8_t*)0x7fff001fecca = t1206;
    *(uint8_t*)0x7fff001fecc9 = t1207;
    *(uint64_t*)0x7fff001fecc8 = v9680;

    // 0x180b2b219: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t1208;
    *(uint8_t*)0x7fff001fed3e = t1209;
    *(uint8_t*)0x7fff001fed3d = t1210;
    *(uint8_t*)0x7fff001fed3c = t1211;
    *(uint8_t*)0x7fff001fed3b = t1212;
    *(uint8_t*)0x7fff001fed3a = t1213;
    *(uint8_t*)0x7fff001fed39 = t1214;
    *(uint64_t*)0x7fff001fed38 = v9704;

    // 0x180b2b23d: movzx eax, bl
    *(bytes<0>*)<sym> = t1215;
    *(bytes<0>*)<sym> = t1216;

    // 0x180b2b243: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9762;

    // 0x180b2b24e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v9784;

    // 0x180b2b2ce: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9936;

    // 0x180b2b2e3: cmp r12, rcx
    *(bytes<0>*)<sym> = t1217;

    // 0x180b2b2ea: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t1218;
    *(uint8_t*)0x7fff001fee2f = t1218;

    // 0x180b2b32b: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001feccf = t1219;
    *(uint8_t*)0x7fff001fecce = t1220;
    *(uint8_t*)0x7fff001feccd = t1221;
    *(uint8_t*)0x7fff001feccc = t1222;
    *(uint8_t*)0x7fff001feccb = t1223;
    *(uint8_t*)0x7fff001fecca = t1224;
    *(uint8_t*)0x7fff001fecc9 = t1225;
    *(uint64_t*)0x7fff001fecc8 = v10020;

    // 0x180b2b343: cmp r12, rcx
    *(bytes<0>*)<sym> = t1226;

    // 0x180b2b38c: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001feccf = t1227;
    *(uint8_t*)0x7fff001fecce = t1228;
    *(uint8_t*)0x7fff001feccd = t1229;
    *(uint8_t*)0x7fff001feccc = t1230;
    *(uint8_t*)0x7fff001feccb = t1231;
    *(uint8_t*)0x7fff001fecca = t1232;
    *(uint8_t*)0x7fff001fecc9 = t1233;
    *(uint64_t*)0x7fff001fecc8 = v10111;

    // 0x180b2b3a4: cmp r12, rcx
    *(bytes<0>*)<sym> = t1234;

    // 0x180b2b3d7: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t1235;
    *(uint8_t*)0x7fff001fed46 = t1236;
    *(uint8_t*)0x7fff001fed45 = t1237;
    *(uint8_t*)0x7fff001fed44 = t1238;
    *(uint8_t*)0x7fff001fed43 = t1239;
    *(uint8_t*)0x7fff001fed42 = t1240;
    *(uint8_t*)0x7fff001fed41 = t1241;
    *(uint64_t*)0x7fff001fed40 = v10203;

    // 0x180b2b424: mov ecx, ebx
    *(bytes<0>*)<sym> = t1242;

    // 0x180b2b42c: mov ebx, r11d
    *(bytes<0>*)<sym> = t1243;

    // 0x180b2b42f: movzx ecx, cl
    *(bytes<0>*)<sym> = t1244;
    *(bytes<0>*)<sym> = t1245;

    // 0x180b2b439: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10339;

    // 0x180b2b443: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t1246;
    *(uint8_t*)0x7fff001fedc6 = t1247;
    *(uint8_t*)0x7fff001fedc5 = t1248;
    *(uint8_t*)0x7fff001fedc4 = t1249;
    *(uint8_t*)0x7fff001fedc3 = t1250;
    *(uint8_t*)0x7fff001fedc2 = t1251;
    *(uint8_t*)0x7fff001fedc1 = t1252;
    *(uint64_t*)0x7fff001fedc0 = v10361;

    // 0x180b2b459: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10391;

    // 0x180b2b467: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10411;

    // 0x180b2b495: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t1253;
    *(uint8_t*)0x7fff001fed76 = t1254;
    *(uint8_t*)0x7fff001fed75 = t1255;
    *(uint8_t*)0x7fff001fed74 = t1256;
    *(uint8_t*)0x7fff001fed73 = t1257;
    *(uint8_t*)0x7fff001fed72 = t1258;
    *(uint8_t*)0x7fff001fed71 = t1259;
    *(uint64_t*)0x7fff001fed70 = v10459;

    // 0x180b2b4c4: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10488;

    // 0x180b2b4e2: mov edx, eax
    *(bytes<0>*)<sym> = t1260;

    // 0x180b2b4f5: movzx edx, dl
    *(bytes<0>*)<sym> = t1261;
    *(bytes<0>*)<sym> = t1262;

    // 0x180b2b4fd: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10562;

    // 0x180b2b523: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10609;

    // 0x180b2b530: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x180b2b592: movzx ebx, al
    *(bytes<0>*)<sym> = t1263;
    *(bytes<0>*)<sym> = t1264;

    // 0x180b2b598: or ebx, r10d
    *(bytes<0>*)<sym> = t1265;

    // 0x180b2b5f6: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10766;

    // 0x180b2b605: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10884;

    // 0x180b2b647: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10946;

    // 0x180b2b675: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001feccf = t1266;
    *(uint8_t*)0x7fff001fecce = t1267;
    *(uint8_t*)0x7fff001feccd = t1268;
    *(uint8_t*)0x7fff001feccc = t1269;
    *(uint8_t*)0x7fff001feccb = t1270;
    *(uint8_t*)0x7fff001fecca = t1271;
    *(uint8_t*)0x7fff001fecc9 = t1272;
    *(uint64_t*)0x7fff001fecc8 = v10994;

    // 0x180b2b69a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v11035;

    // 0x180b2b6a6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11060;

    // 0x180b2b6c3: and r10d, ecx
    *(bytes<0>*)<sym> = t1273;

    // 0x180b2b6c9: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t1274;
    *(uint8_t*)0x7fff001fedae = t1275;
    *(uint8_t*)0x7fff001fedad = t1276;
    *(uint8_t*)0x7fff001fedac = t1277;
    *(uint8_t*)0x7fff001fedab = t1278;
    *(uint8_t*)0x7fff001fedaa = t1279;
    *(uint8_t*)0x7fff001feda9 = t1280;
    *(uint64_t*)0x7fff001feda8 = v11108;

    // 0x180b2b6da: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1281;
    *(uint8_t*)0x7fff001fedfe = t1282;
    *(uint8_t*)0x7fff001fedfd = t1283;
    *(uint8_t*)0x7fff001fedfc = t1284;
    *(uint8_t*)0x7fff001fedfb = t1285;
    *(uint8_t*)0x7fff001fedfa = t1286;
    *(uint8_t*)0x7fff001fedf9 = t1287;
    *(uint64_t*)0x7fff001fedf8 = v11132;

    // 0x180b2b72e: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180b2b753: cmp esi, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180b2b771: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001feccf = t1288;
    *(uint8_t*)0x7fff001fecce = t1289;
    *(uint8_t*)0x7fff001feccd = t1290;
    *(uint8_t*)0x7fff001feccc = t1291;
    *(uint8_t*)0x7fff001feccb = t1292;
    *(uint8_t*)0x7fff001fecca = t1293;
    *(uint8_t*)0x7fff001fecc9 = t1294;
    *(uint64_t*)0x7fff001fecc8 = v11368;

    // 0x180b2b779: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11381;

    // 0x180b2b78e: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2b7a4: shr dword ptr [rbp - 0x40], 1
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180b2b7bf: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2b7d4: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2b7dc: cmp dword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2b7f9: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2b80d: mov ecx, dword ptr [rcx + rsi]
    *(bytes<0>*)<sym> = t1295;

    // 0x180b2b81b: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t1296;
    *(uint8_t*)0x7fff001fee46 = t1297;
    *(uint8_t*)0x7fff001fee45 = t1298;
    *(uint8_t*)0x7fff001fee44 = t1299;
    *(uint8_t*)0x7fff001fee43 = t1300;
    *(uint8_t*)0x7fff001fee42 = t1301;
    *(uint8_t*)0x7fff001fee41 = t1302;
    *(uint64_t*)0x7fff001fee40 = v11658;

    // 0x180b2b826: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1303;
    *(uint8_t*)0x7fff001fee4e = t1304;
    *(uint8_t*)0x7fff001fee4d = t1305;
    *(uint8_t*)0x7fff001fee4c = t1306;
    *(uint8_t*)0x7fff001fee4b = t1307;
    *(uint8_t*)0x7fff001fee4a = t1308;
    *(uint8_t*)0x7fff001fee49 = t1309;
    *(uint64_t*)0x7fff001fee48 = v11671;

    // 0x180b2b82a: mov qword ptr [r13 + 0x20], r12
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v10903;

    // 0x180b2b835: mov qword ptr [r13 + 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v11695;

    // 0x180b2b83d: mov qword ptr [r13 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t1310;
    *(uint8_t*)0x7fff001feebe = t1311;
    *(uint8_t*)0x7fff001feebd = t1312;
    *(uint8_t*)0x7fff001feebc = t1313;
    *(uint8_t*)0x7fff001feebb = t1314;
    *(uint8_t*)0x7fff001feeba = t1315;
    *(uint8_t*)0x7fff001feeb9 = t1316;
    *(uint64_t*)0x7fff001feeb8 = v11708;

    // 0x180b2b847: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b2b88a: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1317;
    *(uint8_t*)0x7fff001feec6 = t1318;
    *(uint8_t*)0x7fff001feec5 = t1319;
    *(uint8_t*)0x7fff001feec4 = t1320;
    *(uint8_t*)0x7fff001feec3 = t1321;
    *(uint8_t*)0x7fff001feec2 = t1322;
    *(uint8_t*)0x7fff001feec1 = t1323;
    *(uint64_t*)0x7fff001feec0 = v11822;

    // 0x180b2b8fc: mov qword ptr [r13 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t1324;
    *(uint8_t*)0x7fff001feefe = t1325;
    *(uint8_t*)0x7fff001feefd = t1326;
    *(uint8_t*)0x7fff001feefc = t1327;
    *(uint8_t*)0x7fff001feefb = t1328;
    *(uint8_t*)0x7fff001feefa = t1329;
    *(uint8_t*)0x7fff001feef9 = t1330;
    *(uint64_t*)0x7fff001feef8 = v11926;

    // 0x180b2b91d: mov qword ptr [r13 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v11957;

    // 0x180b2b934: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11992;

    // 0x180b2b95b: mov qword ptr [r13 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t1331;
    *(uint8_t*)0x7fff001fef0e = t1332;
    *(uint8_t*)0x7fff001fef0d = t1333;
    *(uint8_t*)0x7fff001fef0c = t1334;
    *(uint8_t*)0x7fff001fef0b = t1335;
    *(uint8_t*)0x7fff001fef0a = t1336;
    *(uint8_t*)0x7fff001fef09 = t1337;
    *(uint64_t*)0x7fff001fef08 = v12026;

    // 0x180b2b97b: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12057;

    // 0x180b2ba86: mov qword ptr [r13 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v12119;

    // 0x180b2ba9b: mov qword ptr [r13 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v12381;

    // 0x180b2baa2: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12389;

    // 0x180b2babe: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12435;

    // 0x180b2bae9: mov qword ptr [r13 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t1338;
    *(uint8_t*)0x7fff001fefbe = t1339;
    *(uint8_t*)0x7fff001fefbd = t1340;
    *(uint8_t*)0x7fff001fefbc = t1341;
    *(uint8_t*)0x7fff001fefbb = t1342;
    *(uint8_t*)0x7fff001fefba = t1343;
    *(uint8_t*)0x7fff001fefb9 = t1344;
    *(uint64_t*)0x7fff001fefb8 = v12470;

    // 0x180b2bb98: mov qword ptr [r13 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v12642;

    // 0x180b2bb9f: mov qword ptr [r13 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12634;

    // 0x180b2bcad: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1345;
    *(uint8_t*)0x7fff001fefde = t1346;
    *(uint8_t*)0x7fff001fefdd = t1347;
    *(uint8_t*)0x7fff001fefdc = t1348;
    *(uint8_t*)0x7fff001fefdb = t1349;
    *(uint8_t*)0x7fff001fefda = t1350;
    *(uint8_t*)0x7fff001fefd9 = t1351;
    *(uint64_t*)0x7fff001fefd8 = v12986;

    // 0x180b2bccc: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x44;
    *(uint8_t*)0x7fff001fefe6 = 0x99;
    *(uint8_t*)0x7fff001fefe5 = 0x99;
    *(uint8_t*)0x7fff001fefe4 = 0x14;
    *(uint8_t*)0x7fff001fefe3 = 0xe2;
    *(uint8_t*)0x7fff001fefe2 = 0x3a;
    *(uint8_t*)0x7fff001fefe1 = 0xf;
    *(uint64_t*)0x7fff001fefe0 = v13013;

    // 0x180b2bcf8: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xf4;
    *(uint8_t*)0x7fff001fefee = 0x28;
    *(uint8_t*)0x7fff001fefed = 0x10;
    *(uint8_t*)0x7fff001fefec = 0xe3;
    *(uint8_t*)0x7fff001fefeb = 0xef;
    *(uint8_t*)0x7fff001fefea = 0xa3;
    *(uint8_t*)0x7fff001fefe9 = 0xc6;
    *(uint64_t*)0x7fff001fefe8 = v13056;
```
