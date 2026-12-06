# Devirtualized pseudocode — chain bdll_18039467f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039467f` |
| seed | `0xa59660202fef2588` |
| insns_emulated | `4082` |
| expected_insns | `1066` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808d60` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1051 |
| raw mem_writes | 7189 |
| stmts after lifting | 2538 |
| constant-only writes before fold | 1131 |
| constant-only writes after fold  | 1131 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 557 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808d62
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = zext<?>(v2799)
    t3 = (v2807 >> 0x1e)
    t4 = concat(0x0, ((v2827 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2835)
    t6 = (v2844 << 0x1e)
    t7 = (v2800 | v2846)
    t8 = (v2860 >> 0x3c)
    t9 = concat(extract<63:8>(v2836), ((v2874 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2827 == 1) ? 0x1 : 0x0) & ((v2874 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2827 == 1) ? 0x1 : 0x0) & ((v2874 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2862)))
   t12 = zext<?>(v2894)
   t13 = (v2895 << 0x3c)
   t14 = (v2853 & v2904)
   t15 = (v2906 | v2897)
   t16 = (v3045 - v2913)
   t17 = (v4023 ^ v4021)
   t18 = (v4025 * v4021)
   t19 = (v4036 >> 0x3c)
   t20 = (v4045 >> 0x20)
   t21 = (v4047 >> (zext<64>(extract<7:0>(v4038)) & 0x3f))
   t22 = (v4054 ^ v4032)
   t23 = (v4061 * v4021)
   t24 = (v4074 ^ v4072)
   t25 = (v4076 * v4072)
   t26 = (v4087 >> 0x3c)
   t27 = (v4096 >> 0x20)
   t28 = (v4098 >> (zext<64>(extract<7:0>(v4089)) & 0x3f))
   t29 = (v4105 ^ v4083)
   t30 = (v4112 * v4072)
   t31 = (v4119 ^ v4068)
   t32 = (v4130 ^ v4123)
   t33 = (v4154 ^ v4152)
   t34 = (v4156 * v4152)
   t35 = (v4167 >> 0x3c)
   t36 = (v4176 >> 0x20)
   t37 = (v4178 >> (zext<64>(extract<7:0>(v4169)) & 0x3f))
   t38 = (v4185 ^ v4163)
   t39 = (v4192 * v4152)
   t40 = (v4199 ^ v4068)
   t41 = (v4210 ^ v4203)
   t42 = (v4261 | v4139)
   t43 = concat(0x0, ((v4268 == 1) ? 0x1 : 0x0))
   t44 = (v4274 ^ v4272)
   t45 = (v4287 * v4272)
   t46 = (v4298 >> 0x3c)
   t47 = (v4307 >> 0x20)
   t48 = (v4309 >> (zext<64>(extract<7:0>(v4300)) & 0x3f))
   t49 = (v4316 ^ v4294)
   t50 = (v4323 * v4272)
   t51 = (v4330 ^ v4068)
   t52 = (v4341 ^ v4334)
   t53 = concat(0x0, ((v4355 == 1) ? 0x1 : 0x0))
   t54 = (v4374 ^ v4372)
   t55 = (v4376 * v4372)
   t56 = (v4387 >> 0x3c)
   t57 = (v4396 >> 0x20)
   t58 = (v4398 >> (zext<64>(extract<7:0>(v4389)) & 0x3f))
   t59 = zext<?>(v4412)
   t60 = (v4405 ^ v4383)
   t61 = (v4431 * v4372)
   t62 = (v4438 ^ v4068)
   t63 = (v4460 - v4250)
   t64 = (v4470 + v4462)
   t65 = (v4484 ^ v4480)
   t66 = (v4486 * v4480)
   t67 = (v4497 >> 0x3c)
   t68 = (v4506 >> 0x20)
   t69 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
   t70 = (v4472 * v4413)
   t71 = (v4522 + v4250)
   t72 = (v4515 ^ v4493)
   t73 = (v4534 * v4480)
   t74 = (v4547 ^ v4545)
   t75 = (v4549 * v4545)
   t76 = (v4560 >> 0x3c)
   t77 = (v4569 >> 0x20)
   t78 = (v4571 >> (zext<64>(extract<7:0>(v4562)) & 0x3f))
   t79 = (v4578 ^ v4556)
   t80 = (v4585 * v4545)
   t81 = (v4541 ^ v4592)
   t82 = (v4605 ^ v4603)
   t83 = (v4607 * v4603)
   t84 = (v4618 >> 0x3c)
   t85 = (v4627 >> 0x20)
   t86 = (v4629 >> (zext<64>(extract<7:0>(v4620)) & 0x3f))
   t87 = (v4643 ^ v4596)
   t88 = (v4636 ^ v4614)
   t89 = (v4652 * v4603)
   t90 = (v4659 ^ v4592)
   t91 = (v4670 ^ v4663)
   t92 = (v4672 | v4645)
   t93 = (v4688 ^ v4686)
   t94 = (v4692 * v4686)
   t95 = (v4703 >> 0x3c)
   t96 = (v4712 >> 0x20)
   t97 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
   t98 = (v4721 ^ v4699)
   t99 = (v4728 * v4686)
  t100 = (v4735 ^ v4592)
  t101 = (v4746 ^ v4739)
  t102 = (v4788 - v4526)
  t103 = (v4748 | v4679)
  t104 = concat(0x0, ((v4816 == 1) ? 0x1 : 0x0))
  t105 = (v4822 ^ v4820)
  t106 = (v4824 * v4820)
  t107 = (v4835 >> 0x3c)
  t108 = (v4844 >> 0x20)
  t109 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
  t110 = (v4853 ^ v4831)
  t111 = (v4860 * v4820)
  t112 = (v4867 ^ v4592)
  t113 = (v4889 - v4526)
  t114 = (v4891 - v4802)
  t115 = (v4909 + v4901)
  t116 = zext<?>(v4919)
  t117 = (v4911 * v4920)
  t118 = (v4802 + v4942)
  t119 = (v4976 + v4526)
  t120 = (v5008 - v5000)
  t121 = zext<?>(v5066)
  t122 = zext<?>(v5069)
  t123 = zext<?>(v5080)
  t124 = zext<?>(v5090)
  t125 = zext<?>(v5093)
  t126 = zext<?>(v5102)
  t127 = (v5110 >> 0x17)
  t128 = (v5119 >> 0x17)
  t129 = concat(0x0, (((~(v5137) & ~(v5141)) == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, ((v5157 == 0) ? 0x1 : 0x0))
  t131 = zext<?>(v5161)
  t132 = zext<?>(v5172)
  t133 = zext<?>(v5181)
  t134 = (v5182 << 0x17)
  t135 = (v5103 | v5203)
  t136 = zext<?>(v5217)
  t137 = (v5225 >> 0x2e)
  t138 = (v5064 >> 0x2e)
  t139 = concat(0x0, ((v5253 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5257)
  t141 = zext<?>(v5265)
  t142 = zext<?>(v5274)
  t143 = zext<?>(v5283)
  t144 = concat(0x0, (((~(v5300) & ~(v5304)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v5308)
  t146 = concat(0x0, ((v5335 == 0) ? 0x1 : 0x0))
  t147 = concat(0x0, ((v5335 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5341)
  t149 = zext<?>(v5349)
  t150 = zext<?>(v5357)
  t151 = zext<?>(v5366)
  t152 = zext<?>(v5375)
  t153 = (v5384 & v5210)
  t154 = (v5376 << 0x2e)
  t155 = (v5386 | v5393)
  t156 = (v5409 ^ v5407)
  t157 = (v5411 * v5407)
  t158 = (v5422 >> 0x3c)
  t159 = (v5431 >> 0x20)
  t160 = (v5433 >> (zext<64>(extract<7:0>(v5424)) & 0x3f))
  t161 = (v5440 ^ v5418)
  t162 = (v5456 ^ v5454)
  t163 = (v5458 * v5454)
  t164 = (v5469 >> 0x3c)
  t165 = (v5478 >> 0x20)
  t166 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
  t167 = (v5447 * v5407)
  t168 = (v5487 ^ v5465)
  t169 = (v5498 * v5454)
  t170 = (v5505 ^ v5494)
  t171 = concat(0x0, ((v5531 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v5535)
  t173 = (v5547 ^ v5545)
  t174 = (v5549 * v5545)
  t175 = (v5560 >> 0x3c)
  t176 = (v5569 >> 0x20)
  t177 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
  t178 = (v5578 ^ v5556)
  t179 = (v5585 * v5545)
  t180 = (v5592 ^ v5494)
  t181 = concat(0x0, ((v5618 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5622)
  t183 = (v5634 ^ v5632)
  t184 = (v5636 * v5632)
  t185 = (v5647 >> 0x3c)
  t186 = (v5656 >> 0x20)
  t187 = (v5658 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
  t188 = (v5665 ^ v5643)
  t189 = (v5672 * v5632)
  t190 = concat(extract<63:8>(v5683), (((v5531 == 1) ? 0x1 : 0x0) & ((v5618 == 1) ? 0x1 : 0x0)))
  t191 = concat(extract<63:8>(v5683), 0x0)
  t192 = (v5679 ^ v5494)
  t193 = concat(0x0, ((v5721 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v5725)
  t195 = (v5400 ^ v5735)
  t196 = (v5737 * v5735)
  t197 = (v5748 >> 0x3c)
  t198 = (v5757 >> 0x20)
  t199 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
  t200 = (v5766 ^ v5744)
  t201 = (v5773 * v5735)
  t202 = (v5780 ^ v5494)
  t203 = (v5802 - v4526)
  t204 = (v5804 - v4899)
  t205 = (v5812 - v5820)
  t206 = (v5838 + v5830)
  t207 = (v5852 ^ v5848)
  t208 = (v5854 * v5848)
  t209 = (v5865 >> 0x3c)
  t210 = (v5874 >> 0x20)
  t211 = (v5876 >> (zext<64>(extract<7:0>(v5867)) & 0x3f))
  t212 = (v5892 ^ v5890)
  t213 = (v5894 * v5890)
  t214 = (v5905 >> 0x3c)
  t215 = (v5914 >> 0x20)
  t216 = (v5916 >> (zext<64>(extract<7:0>(v5907)) & 0x3f))
  t217 = (v5883 ^ v5861)
  t218 = (v5930 * v5848)
  t219 = (v5923 ^ v5901)
  t220 = (v5941 * v5890)
  t221 = (v5937 ^ v5948)
  t222 = concat(0x0, ((v5998 == 1) ? 0x1 : 0x0))
  t223 = (v6004 ^ v6002)
  t224 = (v6006 * v6002)
  t225 = (v6017 >> 0x3c)
  t226 = (v6026 >> 0x20)
  t227 = (v6028 >> (zext<64>(extract<7:0>(v6019)) & 0x3f))
  t228 = (v6035 ^ v6013)
  t229 = (v6042 * v6002)
  t230 = (v6049 ^ v5948)
  t231 = concat(0x0, ((v6075 == 1) ? 0x1 : 0x0))
  t232 = (v6081 ^ v6079)
  t233 = (v6083 * v6079)
  t234 = (v6094 >> 0x3c)
  t235 = (v6103 >> 0x20)
  t236 = (v6105 >> (zext<64>(extract<7:0>(v6096)) & 0x3f))
  t237 = (v6112 ^ v6090)
  t238 = (v6119 * v6079)
  t239 = zext<?>(v6130)
  t240 = concat(extract<63:8>(v6131), (((v5998 == 1) ? 0x1 : 0x0) & ((v6075 == 1) ? 0x1 : 0x0)))
  t241 = concat(extract<63:8>(v6131), 0x0)
  t242 = (v6126 ^ v5948)
  t243 = concat(0x0, ((v6169 == 1) ? 0x1 : 0x0))
  t244 = (v6175 ^ v6173)
  t245 = (v6177 * v6173)
  t246 = (v6188 >> 0x3c)
  t247 = (v6197 >> 0x20)
  t248 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
  t249 = (v6206 ^ v6184)
  t250 = (v6213 * v6173)
  t251 = (v6220 ^ v5948)
  t252 = (v6242 - v4526)
  t253 = (v6244 - v4802)
  t254 = (v6252 - v5820)
  t255 = (v6286 + v6278)
  t256 = (v4526 + v3097)
  t257 = (v6296 + v4976)
  t258 = (v6328 + v6320)
  t259 = (v6408 | v6415)
  t260 = (v6387 * v6424)
  t261 = zext<?>(v6515)
  t262 = (v6523 - v6516)
  t263 = (v6525 * v6549)
  t264 = (v6556 + v6516)
  t265 = zext<?>(v6616)
  t266 = zext<?>(v6665)
  t267 = zext<?>(v6675)
  t268 = zext<?>(v6678)
  t269 = zext<?>(v6693)
  t270 = (v6708 | v4132)
  t271 = (v6710 | v4212)
  t272 = concat(extract<63:8>(v6717), ((v6722 == 0) ? 0x1 : 0x0))
  t273 = concat(0x0, (0x1 & ((v6722 == 0) ? 0x1 : 0x0)))
  t274 = zext<?>(v6782)
  t275 = zext<?>(v6787)
  t276 = zext<?>(v6795)
  t277 = (v6864 - v6862)
  t278 = (v6881 * v6866)
  t279 = (v6900 - v6862)
  t280 = (v6862 + v6883)
  t281 = (v6919 - v6883)
  t282 = (v6866 - v6883)
  t283 = (v7009 - v7002)
  t284 = (v7019 + v7011)
  t285 = (v6874 * v7021)
  t286 = (v7033 - v7029)
  t287 = (v7049 + v7041)
  t288 = (v7021 - v7029)
  t289 = (v7029 + v7002)
  t290 = (v7095 + v7087)
  t291 = (v7132 * v6424)
  t292 = (v7182 >> 0x9)
  t293 = (v7191 - v7184)
  t294 = (v7193 * v6549)
  t295 = (v7201 + v7184)
  t296 = (v7224 - v7184)
  t297 = (v7226 * v6549)
  t298 = (v7234 + v7184)
  t299 = (v7420 + v4871)
  t300 = (v7357 * v7385)
  t301 = (v7442 - v7438)
  t302 = (v7444 * v7452)
  t303 = (v7458 * v7385)
  t304 = (v7410 * v7385)
  t305 = (v7385 * v7490)
  t306 = (v7496 + v7492)
  t307 = (v7498 * v7452)
  t308 = (v7396 + v7475)
  t309 = (v7529 - v7510)
  t310 = (v7531 * v7452)
  t311 = (v7436 * v7452)
  t312 = (v7566 * v7374)
  t313 = (v7560 - v7574)
  t314 = (v7597 + v7589)
  t315 = (v7589 - v7609)
  t316 = (v7621 + v7613)
  t317 = (v7623 * v7452)
  t318 = (v7452 | v7607)
  t319 = (v7454 + v7438)
  t320 = (v7786 - v7766)
  t321 = (v7776 + v7788)
  t322 = (v7818 - v7766)
  t323 = (v7822 + v5784)
  t324 = (v7852 + v7844)
  t325 = (v7882 - v7874)
  t326 = (v7892 + v7874)
  t327 = (v7492 - v7506)
  t328 = (v7939 + v7929)
  t329 = (v7967 + v7959)
  t330 = (v7506 + v7460)
  t331 = (v7985 + v7993)
  t332 = (v8026 + v3733)
  t333 = (v8036 - v8028)
  t334 = (v8038 - v7539)
  t335 = (v8056 + v8054)
  t336 = (v7539 + v7510)
  t337 = (v8074 + v8066)
  t338 = (v8120 + v4442)
  t339 = (v8122 * v4413)
  t340 = (v8136 + v8130)
  t341 = (v7613 - v7631)
  t342 = (v8171 + v8163)
  t343 = (v8193 + v8185)
  t344 = (v8215 + v8207)
  t345 = (v7810 + v7574)
  t346 = (v8229 + v7609)
  t347 = (v8237 + v7631)
  t348 = (v8277 + v8269)
  t349 = (v8279 + v6364)
  t350 = (v8499 * v8497)
  t351 = (v8505 >> 0x20)
  t352 = (v8514 >> 0x3c)
  t353 = zext<?>(v8525)
  t354 = (v8523 >> (zext<64>(extract<7:0>(v8516)) & 0x3f))
  t355 = (v8528 ^ v8501)
  t356 = (v8535 * v8497)
  t357 = (v8542 ^ v8495)
  t358 = (v8493 << 0x9)
  t359 = (v8553 | v8329)
  t360 = zext<?>(v8568)
  t361 = (v8507 >> (zext<64>(extract<7:0>(v8516)) & 0x3f))
  t362 = (v8501 ^ v8571)
  t363 = (v8578 * v8497)
  t364 = (v8585 ^ v8495)
  t365 = (v8596 * v8546)
  t366 = -(v8598)
  t367 = (v8614 * v8546)
  t368 = -(v8616)
  t369 = (v8632 * v8546)
  t370 = -(v8634)
  t371 = (v8650 * v8546)
  t372 = -(v8652)
  t373 = (v8668 * v8589)
  t374 = (v8674 ^ v8495)
  t375 = (v8676 ^ v8670)
  t376 = (v8690 * v8546)
  t377 = (v8696 - v8692)
  t378 = extract<63:56>(v2059)
  t379 = extract<55:48>(v2059)
  t380 = extract<47:40>(v2059)
  t381 = extract<39:32>(v2059)
  t382 = extract<31:24>(v2059)
  t383 = extract<23:16>(v2059)
  t384 = extract<15:8>(v2059)
  t385 = extract<63:56>(v2050)
  t386 = extract<55:48>(v2050)
  t387 = extract<47:40>(v2050)
  t388 = extract<39:32>(v2050)
  t389 = extract<31:24>(v2050)
  t390 = extract<23:16>(v2050)
  t391 = extract<15:8>(v2050)
  t392 = extract<63:56>(v2056)
  t393 = extract<55:48>(v2056)
  t394 = extract<47:40>(v2056)
  t395 = extract<39:32>(v2056)
  t396 = extract<31:24>(v2056)
  t397 = extract<23:16>(v2056)
  t398 = extract<15:8>(v2056)
  t399 = extract<63:56>(v2048)
  t400 = extract<55:48>(v2048)
  t401 = extract<47:40>(v2048)
  t402 = extract<39:32>(v2048)
  t403 = extract<31:24>(v2048)
  t404 = extract<23:16>(v2048)
  t405 = extract<15:8>(v2048)
  t406 = extract<63:56>(v2049)
  t407 = extract<55:48>(v2049)
  t408 = extract<47:40>(v2049)
  t409 = extract<39:32>(v2049)
  t410 = extract<31:24>(v2049)
  t411 = extract<23:16>(v2049)
  t412 = extract<15:8>(v2049)
  t413 = extract<63:56>(v2055)
  t414 = extract<55:48>(v2055)
  t415 = extract<47:40>(v2055)
  t416 = extract<39:32>(v2055)
  t417 = extract<31:24>(v2055)
  t418 = extract<23:16>(v2055)
  t419 = extract<15:8>(v2055)
  t420 = extract<63:56>(v2054)
  t421 = extract<55:48>(v2054)
  t422 = extract<47:40>(v2054)
  t423 = extract<39:32>(v2054)
  t424 = extract<31:24>(v2054)
  t425 = extract<23:16>(v2054)
  t426 = extract<15:8>(v2054)
  t427 = extract<63:56>(v2051)
  t428 = extract<55:48>(v2051)
  t429 = extract<47:40>(v2051)
  t430 = extract<39:32>(v2051)
  t431 = extract<31:24>(v2051)
  t432 = extract<23:16>(v2051)
  t433 = extract<15:8>(v2051)
  t434 = extract<63:56>(v2247)
  t435 = extract<55:48>(v2247)
  t436 = extract<47:40>(v2247)
  t437 = extract<39:32>(v2247)
  t438 = extract<31:24>(v2247)
  t439 = extract<23:16>(v2247)
  t440 = extract<15:8>(v2247)
  t441 = extract<63:56>(v2058)
  t442 = extract<55:48>(v2058)
  t443 = extract<47:40>(v2058)
  t444 = extract<39:32>(v2058)
  t445 = extract<31:24>(v2058)
  t446 = extract<23:16>(v2058)
  t447 = extract<15:8>(v2058)
  t448 = extract<63:56>(v2053)
  t449 = extract<55:48>(v2053)
  t450 = extract<47:40>(v2053)
  t451 = extract<39:32>(v2053)
  t452 = extract<31:24>(v2053)
  t453 = extract<23:16>(v2053)
  t454 = extract<15:8>(v2053)
  t455 = extract<63:56>(v2057)
  t456 = extract<55:48>(v2057)
  t457 = extract<47:40>(v2057)
  t458 = extract<39:32>(v2057)
  t459 = extract<31:24>(v2057)
  t460 = extract<23:16>(v2057)
  t461 = extract<15:8>(v2057)
  t462 = extract<31:0>((0x28 + v2792))
  t463 = (v2794 & 0x3fffffff)
  t464 = (v2799 - 0x28)
  t465 = (extract<31:0>(v2811) + extract<31:0>(v2833))
  t466 = (v2835 & 0x3fffffff)
  t467 = ((((v2827 == 1) ? 0x1 : 0x0) & ((v2874 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2862))
  t468 = zext<?>(v2893)
  t469 = extract<63:56>(v3110)
  t470 = extract<55:48>(v3110)
  t471 = extract<47:40>(v3110)
  t472 = extract<39:32>(v3110)
  t473 = extract<31:24>(v3110)
  t474 = extract<23:16>(v3110)
  t475 = extract<15:8>(v3110)
  t476 = extract<63:56>(v3123)
  t477 = extract<55:48>(v3123)
  t478 = extract<47:40>(v3123)
  t479 = extract<39:32>(v3123)
  t480 = extract<31:24>(v3123)
  t481 = extract<23:16>(v3123)
  t482 = extract<15:8>(v3123)
  t483 = extract<63:56>(v3149)
  t484 = extract<55:48>(v3149)
  t485 = extract<47:40>(v3149)
  t486 = extract<39:32>(v3149)
  t487 = extract<31:24>(v3149)
  t488 = extract<23:16>(v3149)
  t489 = extract<15:8>(v3149)
  t490 = extract<63:56>(v3162)
  t491 = extract<55:48>(v3162)
  t492 = extract<47:40>(v3162)
  t493 = extract<39:32>(v3162)
  t494 = extract<31:24>(v3162)
  t495 = extract<23:16>(v3162)
  t496 = extract<15:8>(v3162)
  t497 = extract<63:56>(v3175)
  t498 = extract<55:48>(v3175)
  t499 = extract<47:40>(v3175)
  t500 = extract<39:32>(v3175)
  t501 = extract<31:24>(v3175)
  t502 = extract<23:16>(v3175)
  t503 = extract<15:8>(v3175)
  t504 = extract<63:56>(v3188)
  t505 = extract<55:48>(v3188)
  t506 = extract<47:40>(v3188)
  t507 = extract<39:32>(v3188)
  t508 = extract<31:24>(v3188)
  t509 = extract<23:16>(v3188)
  t510 = extract<15:8>(v3188)
  t511 = extract<63:56>(v3201)
  t512 = extract<55:48>(v3201)
  t513 = extract<47:40>(v3201)
  t514 = extract<39:32>(v3201)
  t515 = extract<31:24>(v3201)
  t516 = extract<23:16>(v3201)
  t517 = extract<15:8>(v3201)
  t518 = extract<63:56>(v3214)
  t519 = extract<55:48>(v3214)
  t520 = extract<47:40>(v3214)
  t521 = extract<39:32>(v3214)
  t522 = extract<31:24>(v3214)
  t523 = extract<23:16>(v3214)
  t524 = extract<15:8>(v3214)
  t525 = extract<63:56>(v3240)
  t526 = extract<55:48>(v3240)
  t527 = extract<47:40>(v3240)
  t528 = extract<39:32>(v3240)
  t529 = extract<31:24>(v3240)
  t530 = extract<23:16>(v3240)
  t531 = extract<15:8>(v3240)
  t532 = extract<63:56>(v4132)
  t533 = extract<55:48>(v4132)
  t534 = extract<47:40>(v4132)
  t535 = extract<39:32>(v4132)
  t536 = extract<31:24>(v4132)
  t537 = extract<23:16>(v4132)
  t538 = extract<15:8>(v4132)
  t539 = extract<63:56>(v4212)
  t540 = extract<55:48>(v4212)
  t541 = extract<47:40>(v4212)
  t542 = extract<39:32>(v4212)
  t543 = extract<31:24>(v4212)
  t544 = extract<23:16>(v4212)
  t545 = extract<15:8>(v4212)
  t546 = extract<63:56>(v2809)
  t547 = extract<55:48>(v2809)
  t548 = extract<47:40>(v2809)
  t549 = extract<39:32>(v2809)
  t550 = extract<31:24>(v2809)
  t551 = extract<23:16>(v2809)
  t552 = extract<15:8>(v2809)
  t553 = extract<63:56>(v4350)
  t554 = extract<55:48>(v4350)
  t555 = extract<47:40>(v4350)
  t556 = extract<39:32>(v4350)
  t557 = extract<31:24>(v4350)
  t558 = extract<23:16>(v4350)
  t559 = extract<15:8>(v4350)
  t560 = (extract<31:0>(v4370) & extract<31:0>(v4270))
  t561 = extract<63:56>(v4413)
  t562 = extract<55:48>(v4413)
  t563 = extract<47:40>(v4413)
  t564 = extract<39:32>(v4413)
  t565 = extract<31:24>(v4412)
  t566 = extract<23:16>(v4412)
  t567 = extract<15:8>(v4412)
  t568 = extract<63:56>(v4442)
  t569 = extract<55:48>(v4442)
  t570 = extract<47:40>(v4442)
  t571 = extract<39:32>(v4442)
  t572 = extract<31:24>(v4442)
  t573 = extract<23:16>(v4442)
  t574 = extract<15:8>(v4442)
  t575 = extract<63:56>(v4871)
  t576 = extract<55:48>(v4871)
  t577 = extract<47:40>(v4871)
  t578 = extract<39:32>(v4871)
  t579 = extract<31:24>(v4871)
  t580 = extract<23:16>(v4871)
  t581 = extract<15:8>(v4871)
  t582 = (extract<31:0>(v4818) & 0x1)
  t583 = extract<63:56>(v4920)
  t584 = extract<55:48>(v4920)
  t585 = extract<47:40>(v4920)
  t586 = extract<39:32>(v4920)
  t587 = extract<31:24>(v4919)
  t588 = extract<23:16>(v4919)
  t589 = extract<15:8>(v4919)
  t590 = extract<63:56>(v4938)
  t591 = extract<55:48>(v4938)
  t592 = extract<47:40>(v4938)
  t593 = extract<39:32>(v4938)
  t594 = extract<31:24>(v4938)
  t595 = extract<23:16>(v4938)
  t596 = extract<15:8>(v4938)
  t597 = extract<63:56>(v4976)
  t598 = extract<55:48>(v4976)
  t599 = extract<47:40>(v4976)
  t600 = extract<39:32>(v4976)
  t601 = extract<31:24>(v4976)
  t602 = extract<23:16>(v4976)
  t603 = extract<15:8>(v4976)
  t604 = extract<63:56>(v4802)
  t605 = extract<55:48>(v4802)
  t606 = extract<47:40>(v4802)
  t607 = extract<39:32>(v4802)
  t608 = extract<31:24>(v4802)
  t609 = extract<23:16>(v4802)
  t610 = extract<15:8>(v4802)
  t611 = extract<31:0>(v5064)
  t612 = -(v5066)
  t613 = (v5069 & 0x7fffff)
  t614 = extract<31:0>(v5088)
  t615 = (v5090 - extract<31:0>(v5064))
  t616 = (v5093 & 0x7fffff)
  t617 = (v5080 - v5102)
  t618 = (extract<31:0>(v5112) + extract<31:0>(v5143))
  t619 = (v5161 - extract<31:0>(v5121))
  t620 = (v5172 - extract<31:0>(v5159))
  t621 = (v5181 & 0x7fffff)
  t622 = (v5161 & 0x7fffff)
  t623 = (extract<31:0>(v5255) & extract<31:0>(v5143))
  t624 = (extract<31:0>(v5121) + extract<31:0>(v5159))
  t625 = -(v5265)
  t626 = (v5274 & 0x7fffff)
  t627 = (v5283 - v5217)
  t628 = (extract<31:0>(v5306) | v5257)
  t629 = (extract<31:0>(v5339) & extract<31:0>(v5159))
  t630 = (v5341 | extract<31:0>(v5337))
  t631 = (v5349 + extract<31:0>(v5234))
  t632 = (v5308 + extract<31:0>(v5227))
  t633 = (v5366 - v5357)
  t634 = (v5509 - v5516)
  t635 = extract<31:0>(v5533)
  t636 = ((v5531 == 1) ? 0x1 : 0x0)
  t637 = (v5596 - v5603)
  t638 = extract<31:0>(v5620)
  t639 = ((v5618 == 1) ? 0x1 : 0x0)
  t640 = (v5699 - v5706)
  t641 = extract<31:0>(v5723)
  t642 = ((v5721 == 1) ? 0x1 : 0x0)
  t643 = extract<63:56>(v5784)
  t644 = extract<55:48>(v5784)
  t645 = extract<47:40>(v5784)
  t646 = extract<39:32>(v5784)
  t647 = extract<31:24>(v5784)
  t648 = extract<23:16>(v5784)
  t649 = extract<15:8>(v5784)
  t650 = (v5976 - v5983)
  t651 = (v6053 - v6060)
  t652 = extract<31:0>(v6000)
  t653 = (v6147 - v6154)
  t654 = extract<63:56>(v6224)
  t655 = extract<55:48>(v6224)
  t656 = extract<47:40>(v6224)
  t657 = extract<39:32>(v6224)
  t658 = extract<31:24>(v6224)
  t659 = extract<23:16>(v6224)
  t660 = extract<15:8>(v6224)
  t661 = extract<63:56>(v6364)
  t662 = extract<55:48>(v6364)
  t663 = extract<47:40>(v6364)
  t664 = extract<39:32>(v6364)
  t665 = extract<31:24>(v6364)
  t666 = extract<23:16>(v6364)
  t667 = extract<15:8>(v6364)
  t668 = extract<63:56>(v6424)
  t669 = extract<55:48>(v6424)
  t670 = extract<47:40>(v6424)
  t671 = extract<39:32>(v6424)
  t672 = extract<31:24>(v6424)
  t673 = extract<23:16>(v6424)
  t674 = extract<15:8>(v6424)
  t675 = extract<63:56>(v6457)
  t676 = extract<55:48>(v6457)
  t677 = extract<47:40>(v6457)
  t678 = extract<39:32>(v6457)
  t679 = extract<31:24>(v6457)
  t680 = extract<23:16>(v6457)
  t681 = extract<15:8>(v6457)
  t682 = (0x1ff & extract<31:0>(v3201))
  t683 = (extract<31:0>(v6000) & extract<31:0>(v6171))
  t684 = (v6675 & extract<31:0>(v5620))
  t685 = (0x1 | v4919)
  t686 = extract<63:56>(v6726)
  t687 = extract<55:48>(v6726)
  t688 = extract<47:40>(v6726)
  t689 = extract<39:32>(v6726)
  t690 = extract<31:24>(v6726)
  t691 = extract<23:16>(v6726)
  t692 = extract<15:8>(v6726)
  t693 = extract<63:56>(v6739)
  t694 = extract<55:48>(v6739)
  t695 = extract<47:40>(v6739)
  t696 = extract<39:32>(v6739)
  t697 = extract<31:24>(v6739)
  t698 = extract<23:16>(v6739)
  t699 = extract<15:8>(v6739)
  t700 = extract<63:56>(v6560)
  t701 = extract<55:48>(v6560)
  t702 = extract<47:40>(v6560)
  t703 = extract<39:32>(v6560)
  t704 = extract<31:24>(v6560)
  t705 = extract<23:16>(v6560)
  t706 = extract<15:8>(v6560)
  t707 = (0x1 & ((v6722 == 0) ? 0x1 : 0x0))
  t708 = zext<?>(v6781)
  t709 = (0x1 & v6782)
  t710 = (v6787 | v6693)
  t711 = extract<63:56>(v6981)
  t712 = extract<55:48>(v6981)
  t713 = extract<47:40>(v6981)
  t714 = extract<39:32>(v6981)
  t715 = extract<31:24>(v6981)
  t716 = extract<23:16>(v6981)
  t717 = extract<15:8>(v6981)
  t718 = extract<63:56>(v7109)
  t719 = extract<55:48>(v7109)
  t720 = extract<47:40>(v7109)
  t721 = extract<39:32>(v7109)
  t722 = extract<31:24>(v7109)
  t723 = extract<23:16>(v7109)
  t724 = extract<15:8>(v7109)
  t725 = extract<63:56>(v7144)
  t726 = extract<55:48>(v7144)
  t727 = extract<47:40>(v7144)
  t728 = extract<39:32>(v7144)
  t729 = extract<31:24>(v7144)
  t730 = extract<23:16>(v7144)
  t731 = extract<15:8>(v7144)
  t732 = extract<63:56>(v7205)
  t733 = extract<55:48>(v7205)
  t734 = extract<47:40>(v7205)
  t735 = extract<39:32>(v7205)
  t736 = extract<31:24>(v7205)
  t737 = extract<23:16>(v7205)
  t738 = extract<15:8>(v7205)
  t739 = extract<63:56>(v7238)
  t740 = extract<55:48>(v7238)
  t741 = extract<47:40>(v7238)
  t742 = extract<39:32>(v7238)
  t743 = extract<31:24>(v7238)
  t744 = extract<23:16>(v7238)
  t745 = extract<15:8>(v7238)
  t746 = extract<63:56>(v7460)
  t747 = extract<55:48>(v7460)
  t748 = extract<47:40>(v7460)
  t749 = extract<39:32>(v7460)
  t750 = extract<31:24>(v7460)
  t751 = extract<23:16>(v7460)
  t752 = extract<15:8>(v7460)
  t753 = extract<63:56>(v7475)
  t754 = extract<55:48>(v7475)
  t755 = extract<47:40>(v7475)
  t756 = extract<39:32>(v7475)
  t757 = extract<31:24>(v7475)
  t758 = extract<23:16>(v7475)
  t759 = extract<15:8>(v7475)
  t760 = extract<63:56>(v7510)
  t761 = extract<55:48>(v7510)
  t762 = extract<47:40>(v7510)
  t763 = extract<39:32>(v7510)
  t764 = extract<31:24>(v7510)
  t765 = extract<23:16>(v7510)
  t766 = extract<15:8>(v7510)
  t767 = extract<63:56>(v7543)
  t768 = extract<55:48>(v7543)
  t769 = extract<47:40>(v7543)
  t770 = extract<39:32>(v7543)
  t771 = extract<31:24>(v7543)
  t772 = extract<23:16>(v7543)
  t773 = extract<15:8>(v7543)
  t774 = extract<63:56>(v7574)
  t775 = extract<55:48>(v7574)
  t776 = extract<47:40>(v7574)
  t777 = extract<39:32>(v7574)
  t778 = extract<31:24>(v7574)
  t779 = extract<23:16>(v7574)
  t780 = extract<15:8>(v7574)
  t781 = extract<63:56>(v7908)
  t782 = extract<55:48>(v7908)
  t783 = extract<47:40>(v7908)
  t784 = extract<39:32>(v7908)
  t785 = extract<31:24>(v7908)
  t786 = extract<23:16>(v7908)
  t787 = extract<15:8>(v7908)
  t788 = extract<63:56>(v8007)
  t789 = extract<55:48>(v8007)
  t790 = extract<47:40>(v8007)
  t791 = extract<39:32>(v8007)
  t792 = extract<31:24>(v8007)
  t793 = extract<23:16>(v8007)
  t794 = extract<15:8>(v8007)
  t795 = extract<63:56>(v8088)
  t796 = extract<55:48>(v8088)
  t797 = extract<47:40>(v8088)
  t798 = extract<39:32>(v8088)
  t799 = extract<31:24>(v8088)
  t800 = extract<23:16>(v8088)
  t801 = extract<15:8>(v8088)
  t802 = extract<63:56>(v8107)
  t803 = extract<55:48>(v8107)
  t804 = extract<47:40>(v8107)
  t805 = extract<39:32>(v8107)
  t806 = extract<31:24>(v8107)
  t807 = extract<23:16>(v8107)
  t808 = extract<15:8>(v8107)
  t809 = extract<63:56>(v8144)
  t810 = extract<55:48>(v8144)
  t811 = extract<47:40>(v8144)
  t812 = extract<39:32>(v8144)
  t813 = extract<31:24>(v8144)
  t814 = extract<23:16>(v8144)
  t815 = extract<15:8>(v8144)
  t816 = extract<63:56>(v8345)
  t817 = extract<55:48>(v8345)
  t818 = extract<47:40>(v8345)
  t819 = extract<39:32>(v8345)
  t820 = extract<31:24>(v8345)
  t821 = extract<23:16>(v8345)
  t822 = extract<15:8>(v8345)
  t823 = extract<63:56>(v8349)
  t824 = extract<55:48>(v8349)
  t825 = extract<47:40>(v8349)
  t826 = extract<39:32>(v8349)
  t827 = extract<31:24>(v8349)
  t828 = extract<23:16>(v8349)
  t829 = extract<15:8>(v8349)
  t830 = extract<63:56>(v8369)
  t831 = extract<55:48>(v8369)
  t832 = extract<47:40>(v8369)
  t833 = extract<39:32>(v8369)
  t834 = extract<31:24>(v8369)
  t835 = extract<23:16>(v8369)
  t836 = extract<15:8>(v8369)
  t837 = extract<63:56>(v8365)
  t838 = extract<55:48>(v8365)
  t839 = extract<47:40>(v8365)
  t840 = extract<39:32>(v8365)
  t841 = extract<31:24>(v8365)
  t842 = extract<23:16>(v8365)
  t843 = extract<15:8>(v8365)
  t844 = extract<63:56>(v8323)
  t845 = extract<55:48>(v8323)
  t846 = extract<47:40>(v8323)
  t847 = extract<39:32>(v8323)
  t848 = extract<31:24>(v8323)
  t849 = extract<23:16>(v8323)
  t850 = extract<15:8>(v8323)
  t851 = extract<63:56>(v8357)
  t852 = extract<55:48>(v8357)
  t853 = extract<47:40>(v8357)
  t854 = extract<39:32>(v8357)
  t855 = extract<31:24>(v8357)
  t856 = extract<23:16>(v8357)
  t857 = extract<15:8>(v8357)
  t858 = extract<31:0>(v8516)
  t859 = extract<7:0>(v8692)
  t860 = (0x2 * extract<7:0>(v8692))
  t861 = (0x3 * extract<7:0>(v8692))
  t862 = (0x4 * extract<7:0>(v8692))
  t863 = (0x5 * extract<7:0>(v8692))
  t864 = (0x6 * extract<7:0>(v8692))
  t865 = (0x7 * extract<7:0>(v8692))
  t866 = (0x8 * extract<7:0>(v8692))
  t867 = (0x9 * extract<7:0>(v8692))
  t868 = (0xa * extract<7:0>(v8692))
  t869 = (0xb * extract<7:0>(v8692))
  t870 = (0xc * extract<7:0>(v8692))
  t871 = (0xd * extract<7:0>(v8692))
  t872 = (0xe * extract<7:0>(v8692))
  t873 = (0xf * extract<7:0>(v8692))
  t874 = (0x10 * extract<7:0>(v8692))
  t875 = (0x11 * extract<7:0>(v8692))
  t876 = (0x12 * extract<7:0>(v8692))
  t877 = (0x13 * extract<7:0>(v8692))
  t878 = (0x14 * extract<7:0>(v8692))
  t879 = (0x15 * extract<7:0>(v8692))
  t880 = (0x16 * extract<7:0>(v8692))
  t881 = (0x17 * extract<7:0>(v8692))
  t882 = (0x18 * extract<7:0>(v8692))
  t883 = (0x19 * extract<7:0>(v8692))
  t884 = (0x1a * extract<7:0>(v8692))
  t885 = (0x1b * extract<7:0>(v8692))
  t886 = (0x1c * extract<7:0>(v8692))
  t887 = (0x1d * extract<7:0>(v8692))
  t888 = (0x1e * extract<7:0>(v8692))
  t889 = (0x1f * extract<7:0>(v8692))
  t890 = (0x20 * extract<7:0>(v8692))
  t891 = (0x21 * extract<7:0>(v8692))
  t892 = (0x22 * extract<7:0>(v8692))
  t893 = (0x23 * extract<7:0>(v8692))
  t894 = (0x24 * extract<7:0>(v8692))
  t895 = (0x25 * extract<7:0>(v8692))
  t896 = (0x26 * extract<7:0>(v8692))
  t897 = (0x27 * extract<7:0>(v8692))
  t898 = (0x28 * extract<7:0>(v8692))
  t899 = (0x29 * extract<7:0>(v8692))
  t900 = (0x2a * extract<7:0>(v8692))
  t901 = (0x2b * extract<7:0>(v8692))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814f90c3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18159f431: mov rbp, rsp
    rbp = v2770;

    // 0x18159f43b: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18159f443: lea edi, [rdx + 0x28]
    rdi = t1;

    // 0x18159f44c: and edi, r8d
    rdi = t2;

    // 0x18159f44f: mov rax, rdx
    rax = v2792;

    // 0x18159f452: mov r13, rdx
    r13 = v2792;

    // 0x18159f455: shr rax, 0x1e
    rax = t3;

    // 0x18159f45e: setb dl
    rdx = t4;

    // 0x18159f461: add eax, edx
    rax = t5;

    // 0x18159f463: mov rsi, rax
    rsi = v2836;

    // 0x18159f466: shl rsi, 0x1e
    rsi = t6;

    // 0x18159f46a: or rdi, rsi
    rdi = t7;

    // 0x18159f46d: mov rsi, r13
    rsi = v2809;

    // 0x18159f470: shr rsi, 0x3c
    rsi = t8;

    // 0x18159f479: sete al
    rax = t9;

    // 0x18159f47c: and dl, al
    rdx = t10;

    // 0x18159f47e: add dl, sil
    rdx = t11;

    // 0x18159f481: movzx eax, dl
    rax = t12;

    // 0x18159f484: shl rax, 0x3c
    rax = t13;

    // 0x18159f492: and rdi, r14
    rdi = t14;

    // 0x18159f495: or rdi, rax
    rdi = t15;

    // 0x18159f498: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x18159f4e5: mov rsi, rax
    rsi = v2982;

    // 0x18159f4f9: add rdx, rsi
    rdx = v2999;

    // 0x18159f50c: add r9, rdx
    r9 = v3010;

    // 0x18159f516: mov rdx, r10
    rdx = v3043;

    // 0x18159f519: sub rdx, rdi
    rdx = t16;

    // 0x18159f51c: imul rdx, r15
    rdx = v3047;

    // 0x18159f538: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x18159f543: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18159f54c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18159f558: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x18159f564: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18159f570: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x18159f57f: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18159f58e: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18159f59d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18159f5a9: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18159f5b5: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18159f5c4: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18159f5e0: sub r10, rsi
    r10 = v3043;

    // 0x18159f5e3: imul r10, r15
    r10 = v3268;

    // 0x18159f5f9: mov r10, rcx
    r10 = v3280;

    // 0x18159f607: mov r9, rsi
    r9 = v3266;

    // 0x18159f636: or rdi, r11
    rdi = v3417;

    // 0x18159f683: or rdi, rax
    rdi = v3566;

    // 0x18159f690: mov rdx, rdi
    rdx = v3573;

    // 0x18159f693: xor rdx, rax
    rdx = v3580;

    // 0x18159f69a: mov rcx, rdx
    rcx = v3591;

    // 0x18159f6a1: mov r8, rdx
    r8 = v3591;

    // 0x18159f6b5: mov r10, rdi
    r10 = v3573;

    // 0x18159f6b8: xor r10, r9
    r10 = v3620;

    // 0x18159f6bf: mov rcx, r10
    rcx = v3631;

    // 0x18159f6c6: mov r11, r10
    r11 = v3631;

    // 0x18159f6e8: mov rdx, rdi
    rdx = v3573;

    // 0x18159f6eb: xor rdx, rax
    rdx = v3682;

    // 0x18159f6f2: mov rcx, rdx
    rcx = v3693;

    // 0x18159f6f9: mov r9, rdx
    r9 = v3693;

    // 0x18159f754: mov r9, rdi
    r9 = v3573;

    // 0x18159f757: xor r9, rdx
    r9 = v3818;

    // 0x18159f75e: mov rcx, r9
    rcx = v3829;

    // 0x18159f765: mov r10, r9
    r10 = v3829;

    // 0x18159f7a2: xor rdi, rdx
    rdi = v3912;

    // 0x18159f7a9: mov rcx, rdi
    rcx = v3921;

    // 0x18159f7b0: mov r9, rdi
    r9 = v3921;

    // 0x18159f7f6: mov r8, r13
    r8 = v2809;

    // 0x18159f7f9: xor r8, rdx
    r8 = t17;

    // 0x18159f7fc: imul r8, rdx
    r8 = t18;

    // 0x18159f800: mov rcx, r8
    rcx = v4032;

    // 0x18159f803: shr rcx, 0x3c
    rcx = t19;

    // 0x18159f807: mov rdi, r8
    rdi = v4032;

    // 0x18159f80a: shr rdi, 0x20
    rdi = t20;

    // 0x18159f80e: shr rdi, cl
    rdi = t21;

    // 0x18159f811: xor rdi, r8
    rdi = t22;

    // 0x18159f814: imul rdi, rdx
    rdi = t23;

    // 0x18159f822: mov r8, r13
    r8 = v2809;

    // 0x18159f825: xor r8, rdx
    r8 = t24;

    // 0x18159f828: imul r8, rdx
    r8 = t25;

    // 0x18159f82c: mov rcx, r8
    rcx = v4083;

    // 0x18159f82f: shr rcx, 0x3c
    rcx = t26;

    // 0x18159f833: mov r9, r8
    r9 = v4083;

    // 0x18159f836: shr r9, 0x20
    r9 = t27;

    // 0x18159f83a: shr r9, cl
    r9 = t28;

    // 0x18159f83d: xor r9, r8
    r9 = t29;

    // 0x18159f840: imul r9, rdx
    r9 = t30;

    // 0x18159f844: xor r9, rdi
    r9 = t31;

    // 0x18159f851: xor rcx, r9
    rcx = t32;

    // 0x18159f854: mov r10, rcx
    r10 = v4132;

    // 0x18159f868: mov r8, r13
    r8 = v2809;

    // 0x18159f86b: xor r8, rdx
    r8 = t33;

    // 0x18159f86e: imul r8, rdx
    r8 = t34;

    // 0x18159f872: mov rcx, r8
    rcx = v4163;

    // 0x18159f875: shr rcx, 0x3c
    rcx = t35;

    // 0x18159f879: mov r9, r8
    r9 = v4163;

    // 0x18159f87c: shr r9, 0x20
    r9 = t36;

    // 0x18159f880: shr r9, cl
    r9 = t37;

    // 0x18159f883: xor r9, r8
    r9 = t38;

    // 0x18159f886: imul r9, rdx
    r9 = t39;

    // 0x18159f88a: xor r9, rdi
    r9 = t40;

    // 0x18159f897: xor r8, r9
    r8 = t41;

    // 0x18159f8ad: imul rax, rcx
    rax = v3753;

    // 0x18159f8b3: mov rcx, r8
    rcx = v4212;

    // 0x18159f8b6: or rcx, r10
    rcx = t42;

    // 0x18159f8b9: sete dl
    rdx = t43;

    // 0x18159f8c6: mov r9, r13
    r9 = v2809;

    // 0x18159f8d0: xor r9, r8
    r9 = t44;

    // 0x18159f8d3: imul r9, r8
    r9 = t45;

    // 0x18159f8d7: mov rcx, r9
    rcx = v4294;

    // 0x18159f8da: shr rcx, 0x3c
    rcx = t46;

    // 0x18159f8de: mov r10, r9
    r10 = v4294;

    // 0x18159f8e1: shr r10, 0x20
    r10 = t47;

    // 0x18159f8e5: shr r10, cl
    r10 = t48;

    // 0x18159f8e8: xor r10, r9
    r10 = t49;

    // 0x18159f8eb: imul r10, r8
    r10 = t50;

    // 0x18159f8ef: xor r10, rdi
    r10 = t51;

    // 0x18159f8fe: xor rsi, r10
    rsi = t52;

    // 0x18159f908: sete cl
    rcx = t53;

    // 0x18159f90b: mov r10, rcx
    r10 = v4368;

    // 0x18159f918: mov r9, r13
    r9 = v2809;

    // 0x18159f91b: xor r9, r8
    r9 = t54;

    // 0x18159f91e: imul r9, r8
    r9 = t55;

    // 0x18159f922: mov rcx, r9
    rcx = v4383;

    // 0x18159f925: shr rcx, 0x3c
    rcx = t56;

    // 0x18159f929: mov r11, r9
    r11 = v4383;

    // 0x18159f92c: shr r11, 0x20
    r11 = t57;

    // 0x18159f930: shr r11, cl
    r11 = t58;

    // 0x18159f933: and r10d, edx
    r10 = t59;

    // 0x18159f93d: xor r11, r9
    r11 = t60;

    // 0x18159f940: imul r11, r8
    r11 = t61;

    // 0x18159f944: xor r11, rdi
    r11 = t62;

    // 0x18159f94e: mov rcx, r11
    rcx = v4442;

    // 0x18159f951: sub rcx, rax
    rcx = t63;

    // 0x18159f95e: add r11, rcx
    r11 = t64;

    // 0x18159f96b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3110;

    // 0x18159f96f: mov r8, rsi
    r8 = v4482;

    // 0x18159f972: xor r8, rdi
    r8 = t65;

    // 0x18159f975: imul r8, rdi
    r8 = t66;

    // 0x18159f979: mov rcx, r8
    rcx = v4493;

    // 0x18159f97c: shr rcx, 0x3c
    rcx = t67;

    // 0x18159f980: mov rdx, r8
    rdx = v4493;

    // 0x18159f983: shr rdx, 0x20
    rdx = t68;

    // 0x18159f987: shr rdx, cl
    rdx = t69;

    // 0x18159f98a: imul r11, r10
    r11 = t70;

    // 0x18159f98e: add r11, rax
    r11 = t71;

    // 0x18159f991: xor rdx, r8
    rdx = t72;

    // 0x18159f994: imul rdx, rdi
    rdx = t73;

    // 0x18159f9a2: mov r8, rsi
    r8 = v4482;

    // 0x18159f9a5: xor r8, rdi
    r8 = t74;

    // 0x18159f9a8: imul r8, rdi
    r8 = t75;

    // 0x18159f9ac: mov rcx, r8
    rcx = v4556;

    // 0x18159f9af: shr rcx, 0x3c
    rcx = t76;

    // 0x18159f9b3: mov rax, r8
    rax = v4556;

    // 0x18159f9b6: shr rax, 0x20
    rax = t77;

    // 0x18159f9ba: shr rax, cl
    rax = t78;

    // 0x18159f9bd: xor rax, r8
    rax = t79;

    // 0x18159f9c0: imul rax, rdi
    rax = t80;

    // 0x18159f9c4: xor rdx, rax
    rdx = t81;

    // 0x18159f9d1: mov r8, rsi
    r8 = v4482;

    // 0x18159f9d4: xor r8, rdi
    r8 = t82;

    // 0x18159f9d7: imul r8, rdi
    r8 = t83;

    // 0x18159f9db: mov rcx, r8
    rcx = v4614;

    // 0x18159f9de: shr rcx, 0x3c
    rcx = t84;

    // 0x18159f9e2: mov r9, r8
    r9 = v4614;

    // 0x18159f9e5: shr r9, 0x20
    r9 = t85;

    // 0x18159f9e9: shr r9, cl
    r9 = t86;

    // 0x18159f9f6: xor rcx, rdx
    rcx = t87;

    // 0x18159f9f9: xor r9, r8
    r9 = t88;

    // 0x18159f9fc: imul r9, rdi
    r9 = t89;

    // 0x18159fa00: xor r9, rax
    r9 = t90;

    // 0x18159fa0d: xor rdx, r9
    rdx = t91;

    // 0x18159fa10: or rdx, rcx
    rdx = t92;

    // 0x18159fa1d: mov r8, rsi
    r8 = v4482;

    // 0x18159fa20: mov r10, rsi
    r10 = v4482;

    // 0x18159fa23: xor r8, rdi
    r8 = t93;

    // 0x18159fa26: imul r8, rdi
    r8 = t94;

    // 0x18159fa2a: mov rcx, r8
    rcx = v4699;

    // 0x18159fa2d: shr rcx, 0x3c
    rcx = t95;

    // 0x18159fa31: mov r9, r8
    r9 = v4699;

    // 0x18159fa34: shr r9, 0x20
    r9 = t96;

    // 0x18159fa38: shr r9, cl
    r9 = t97;

    // 0x18159fa3b: xor r9, r8
    r9 = t98;

    // 0x18159fa3e: imul r9, rdi
    r9 = t99;

    // 0x18159fa42: xor r9, rax
    r9 = t100;

    // 0x18159fa4f: xor rcx, r9
    rcx = t101;

    // 0x18159fa52: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2920;

    // 0x18159fa73: sub r8, r11
    r8 = t102;

    // 0x18159fa76: imul r8, rsi
    r8 = v4790;

    // 0x18159fa7a: mov rbx, r8
    rbx = v4798;

    // 0x18159fa7f: or rcx, rdx
    rcx = t103;

    // 0x18159fa82: sete sil
    rsi = t104;

    // 0x18159fa90: mov r8, r10
    r8 = v4690;

    // 0x18159fa93: xor r8, rdx
    r8 = t105;

    // 0x18159fa96: imul r8, rdx
    r8 = t106;

    // 0x18159fa9a: mov rcx, r8
    rcx = v4831;

    // 0x18159fa9d: shr rcx, 0x3c
    rcx = t107;

    // 0x18159faa1: mov r9, r8
    r9 = v4831;

    // 0x18159faa4: shr r9, 0x20
    r9 = t108;

    // 0x18159faa8: shr r9, cl
    r9 = t109;

    // 0x18159faab: xor r9, r8
    r9 = t110;

    // 0x18159faae: imul r9, rdx
    r9 = t111;

    // 0x18159fab2: xor r9, rax
    r9 = t112;

    // 0x18159fabc: mov rax, r9
    rax = v4871;

    // 0x18159fabf: sub rax, r11
    rax = t113;

    // 0x18159fac2: mov r9, rbx
    r9 = v4802;

    // 0x18159fac5: sub rax, rbx
    rax = t114;

    // 0x18159fad2: add rcx, rax
    rcx = t115;

    // 0x18159fad5: and esi, r15d
    rsi = t116;

    // 0x18159fadf: imul rcx, rsi
    rcx = t117;

    // 0x18159fae3: mov rsi, rcx
    rsi = v4938;

    // 0x18159faf6: mov rdx, rdi
    rdx = v4755;

    // 0x18159faff: lea rax, [rbx + rsi]
    rax = t118;

    // 0x18159fb0e: add rax, r11
    rax = t119;

    // 0x18159fb1b: sub rsi, rax
    rsi = t120;

    // 0x18159fb36: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3240;

    // 0x18159fb3a: mov r10d, esi
    r10 = t121;

    // 0x18159fb3d: neg r10d
    r10 = t122;

    // 0x18159fb45: and r10d, eax
    r10 = t123;

    // 0x18159fb48: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3201;

    // 0x18159fb4c: mov ecx, edx
    rcx = t124;

    // 0x18159fb4e: sub ecx, esi
    rcx = t125;

    // 0x18159fb50: and ecx, eax
    rcx = t126;

    // 0x18159fb52: mov r14, rdx
    r14 = v5088;

    // 0x18159fb55: shr r14, 0x17
    r14 = t127;

    // 0x18159fb59: mov r8, rsi
    r8 = v5064;

    // 0x18159fb5c: shr r8, 0x17
    r8 = t128;

    // 0x18159fb66: seta r15b
    r15 = t129;

    // 0x18159fb6f: setne bl
    rbx = t130;

    // 0x18159fb72: add r14d, r15d
    r14 = t131;

    // 0x18159fb75: mov r10d, r14d
    r10 = t131;

    // 0x18159fb78: sub r10d, r8d
    r10 = t132;

    // 0x18159fb7b: sub r10d, ebx
    r10 = t133;

    // 0x18159fb82: mov r12d, r10d
    r12 = t133;

    // 0x18159fb85: shl r10, 0x17
    r10 = t134;

    // 0x18159fb89: or rcx, r10
    rcx = t135;

    // 0x18159fb8c: and r12d, eax
    r12 = t136;

    // 0x18159fb8f: mov r10, rdx
    r10 = v5088;

    // 0x18159fb92: shr r10, 0x2e
    r10 = t137;

    // 0x18159fb96: shr rsi, 0x2e
    rsi = t138;

    // 0x18159fba4: sete r13b
    r13 = t139;

    // 0x18159fba8: and r13d, r15d
    r13 = t140;

    // 0x18159fbab: add r8d, ebx
    r8 = t141;

    // 0x18159fbae: neg r8d
    r8 = t142;

    // 0x18159fbb1: and r8d, eax
    r8 = t143;

    // 0x18159fbb9: seta al
    rax = t144;

    // 0x18159fbbc: or eax, r13d
    rax = t145;

    // 0x18159fbc8: setne r14b
    r14 = t146;

    // 0x18159fbcc: sete r15b
    r15 = t147;

    // 0x18159fbd0: and r15d, ebx
    r15 = t148;

    // 0x18159fbd3: or r15d, r14d
    r15 = t149;

    // 0x18159fbd6: add r15d, esi
    r15 = t150;

    // 0x18159fbd9: add eax, r10d
    rax = t151;

    // 0x18159fbdc: sub eax, r15d
    rax = t152;

    // 0x18159fbe9: and rsi, rcx
    rsi = t153;

    // 0x18159fbec: shl rax, 0x2e
    rax = t154;

    // 0x18159fbf0: or rsi, rax
    rsi = t155;

    // 0x18159fbfd: mov r10, rsi
    r10 = v5400;

    // 0x18159fc00: xor r10, rax
    r10 = t156;

    // 0x18159fc03: imul r10, rax
    r10 = t157;

    // 0x18159fc07: mov rcx, r10
    rcx = v5418;

    // 0x18159fc0a: shr rcx, 0x3c
    rcx = t158;

    // 0x18159fc0e: mov r8, r10
    r8 = v5418;

    // 0x18159fc11: shr r8, 0x20
    r8 = t159;

    // 0x18159fc15: shr r8, cl
    r8 = t160;

    // 0x18159fc18: xor r8, r10
    r8 = t161;

    // 0x18159fc25: mov rbx, rsi
    rbx = v5400;

    // 0x18159fc28: xor rbx, r10
    rbx = t162;

    // 0x18159fc2b: imul rbx, r10
    rbx = t163;

    // 0x18159fc2f: mov rcx, rbx
    rcx = v5465;

    // 0x18159fc32: shr rcx, 0x3c
    rcx = t164;

    // 0x18159fc36: mov r14, rbx
    r14 = v5465;

    // 0x18159fc39: shr r14, 0x20
    r14 = t165;

    // 0x18159fc3d: shr r14, cl
    r14 = t166;

    // 0x18159fc40: imul r8, rax
    r8 = t167;

    // 0x18159fc44: xor r14, rbx
    r14 = t168;

    // 0x18159fc47: imul r14, r10
    r14 = t169;

    // 0x18159fc4b: xor r14, r8
    r14 = t170;

    // 0x18159fc5d: sete cl
    rcx = t171;

    // 0x18159fc60: mov edx, ecx
    rdx = t172;

    // 0x18159fc72: mov r10, rsi
    r10 = v5400;

    // 0x18159fc75: xor r10, rax
    r10 = t173;

    // 0x18159fc78: imul r10, rax
    r10 = t174;

    // 0x18159fc7c: mov rcx, r10
    rcx = v5556;

    // 0x18159fc7f: shr rcx, 0x3c
    rcx = t175;

    // 0x18159fc83: mov rbx, r10
    rbx = v5556;

    // 0x18159fc86: shr rbx, 0x20
    rbx = t176;

    // 0x18159fc8a: shr rbx, cl
    rbx = t177;

    // 0x18159fc8d: xor rbx, r10
    rbx = t178;

    // 0x18159fc90: imul rbx, rax
    rbx = t179;

    // 0x18159fc94: xor rbx, r8
    rbx = t180;

    // 0x18159fca6: sete cl
    rcx = t181;

    // 0x18159fca9: mov r15d, ecx
    r15 = t182;

    // 0x18159fcbc: mov r10, rsi
    r10 = v5400;

    // 0x18159fcbf: xor r10, rax
    r10 = t183;

    // 0x18159fcc2: imul r10, rax
    r10 = t184;

    // 0x18159fcc6: mov rcx, r10
    rcx = v5643;

    // 0x18159fcc9: shr rcx, 0x3c
    rcx = t185;

    // 0x18159fccd: mov r14, r10
    r14 = v5643;

    // 0x18159fcd0: shr r14, 0x20
    r14 = t186;

    // 0x18159fcd4: shr r14, cl
    r14 = t187;

    // 0x18159fcd7: xor r14, r10
    r14 = t188;

    // 0x18159fcda: imul r14, rax
    r14 = t189;

    // 0x18159fcde: mov ebx, edx
    rbx = t172;

    // 0x18159fce0: and bl, r15b
    rbx = t190;

    // 0x18159fce3: and bl, dil
    rbx = t191;

    // 0x18159fce6: xor r14, r8
    r14 = t192;

    // 0x18159fcf8: sete cl
    rcx = t193;

    // 0x18159fcfb: mov r13d, ecx
    r13 = t194;

    // 0x18159fd0e: xor rsi, rax
    rsi = t195;

    // 0x18159fd11: imul rsi, rax
    rsi = t196;

    // 0x18159fd15: mov rcx, rsi
    rcx = v5744;

    // 0x18159fd18: shr rcx, 0x3c
    rcx = t197;

    // 0x18159fd1c: mov rdx, rsi
    rdx = v5744;

    // 0x18159fd1f: shr rdx, 0x20
    rdx = t198;

    // 0x18159fd23: shr rdx, cl
    rdx = t199;

    // 0x18159fd26: xor rdx, rsi
    rdx = t200;

    // 0x18159fd29: imul rdx, rax
    rdx = t201;

    // 0x18159fd2d: xor rdx, r8
    rdx = t202;

    // 0x18159fd37: mov rax, rdx
    rax = v5784;

    // 0x18159fd3a: sub rax, r11
    rax = t203;

    // 0x18159fd3d: sub rax, r9
    rax = t204;

    // 0x18159fd40: mov r15, qword ptr [rbp - 0x58]
    r15 = v4938;

    // 0x18159fd44: sub rax, r15
    rax = t205;

    // 0x18159fd47: sub rax, qword ptr [rbp - 0x18]
    rax = v5822;

    // 0x18159fd55: add rsi, rax
    rsi = t206;

    // 0x18159fd62: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3214;

    // 0x18159fd66: mov r10, rdi
    r10 = v5850;

    // 0x18159fd69: xor r10, r8
    r10 = t207;

    // 0x18159fd6c: imul r10, r8
    r10 = t208;

    // 0x18159fd70: mov rcx, r10
    rcx = v5861;

    // 0x18159fd73: shr rcx, 0x3c
    rcx = t209;

    // 0x18159fd77: mov rax, r10
    rax = v5861;

    // 0x18159fd7a: shr rax, 0x20
    rax = t210;

    // 0x18159fd7e: shr rax, cl
    rax = t211;

    // 0x18159fd8b: mov r12, rdi
    r12 = v5850;

    // 0x18159fd8e: xor r12, r14
    r12 = t212;

    // 0x18159fd91: imul r12, r14
    r12 = t213;

    // 0x18159fd95: mov rcx, r12
    rcx = v5901;

    // 0x18159fd98: shr rcx, 0x3c
    rcx = t214;

    // 0x18159fd9c: mov rdx, r12
    rdx = v5901;

    // 0x18159fd9f: shr rdx, 0x20
    rdx = t215;

    // 0x18159fda3: shr rdx, cl
    rdx = t216;

    // 0x18159fda6: xor rax, r10
    rax = t217;

    // 0x18159fda9: imul rax, r8
    rax = t218;

    // 0x18159fdad: xor rdx, r12
    rdx = t219;

    // 0x18159fdb0: imul rdx, r14
    rdx = t220;

    // 0x18159fdc3: xor rax, rdx
    rax = t221;

    // 0x18159fdd6: sete r13b
    r13 = t222;

    // 0x18159fde4: mov r10, rdi
    r10 = v5850;

    // 0x18159fde7: xor r10, rax
    r10 = t223;

    // 0x18159fdea: imul r10, rax
    r10 = t224;

    // 0x18159fdee: mov rcx, r10
    rcx = v6013;

    // 0x18159fdf1: shr rcx, 0x3c
    rcx = t225;

    // 0x18159fdf5: mov r14, r10
    r14 = v6013;

    // 0x18159fdf8: shr r14, 0x20
    r14 = t226;

    // 0x18159fdfc: shr r14, cl
    r14 = t227;

    // 0x18159fdff: xor r14, r10
    r14 = t228;

    // 0x18159fe02: imul r14, rax
    r14 = t229;

    // 0x18159fe06: xor r14, rdx
    r14 = t230;

    // 0x18159fe18: sete bl
    rbx = t231;

    // 0x18159fe25: mov r10, rdi
    r10 = v5850;

    // 0x18159fe28: xor r10, rax
    r10 = t232;

    // 0x18159fe2b: imul r10, rax
    r10 = t233;

    // 0x18159fe2f: mov rcx, r10
    rcx = v6090;

    // 0x18159fe32: shr rcx, 0x3c
    rcx = t234;

    // 0x18159fe36: mov r14, r10
    r14 = v6090;

    // 0x18159fe39: shr r14, 0x20
    r14 = t235;

    // 0x18159fe3d: shr r14, cl
    r14 = t236;

    // 0x18159fe40: xor r14, r10
    r14 = t237;

    // 0x18159fe43: imul r14, rax
    r14 = t238;

    // 0x18159fe47: mov eax, r13d
    rax = t239;

    // 0x18159fe4a: and al, bl
    rax = t240;

    // 0x18159fe4c: and al, byte ptr [rbp - 0x28]
    rax = t241;

    // 0x18159fe4f: xor r14, rdx
    r14 = t242;

    // 0x18159fe62: sete r10b
    r10 = t243;

    // 0x18159fe70: mov r12, rdi
    r12 = v5850;

    // 0x18159fe73: xor r12, r14
    r12 = t244;

    // 0x18159fe76: imul r12, r14
    r12 = t245;

    // 0x18159fe7a: mov rcx, r12
    rcx = v6184;

    // 0x18159fe7d: shr rcx, 0x3c
    rcx = t246;

    // 0x18159fe81: mov rdi, r12
    rdi = v6184;

    // 0x18159fe84: shr rdi, 0x20
    rdi = t247;

    // 0x18159fe88: shr rdi, cl
    rdi = t248;

    // 0x18159fe8b: xor rdi, r12
    rdi = t249;

    // 0x18159fe8e: imul rdi, r14
    rdi = t250;

    // 0x18159fe92: xor rdi, rdx
    rdi = t251;

    // 0x18159fe9c: mov rcx, rdi
    rcx = v6224;

    // 0x18159fe9f: sub rcx, r11
    rcx = t252;

    // 0x18159fea2: sub rcx, qword ptr [rbp - 0xc8]
    rcx = t253;

    // 0x18159fea9: sub rcx, r15
    rcx = t254;

    // 0x18159feac: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5049;

    // 0x18159feb0: sub rcx, rdi
    rcx = v6260;

    // 0x18159feb3: sub rcx, rsi
    rcx = v6270;

    // 0x18159fec0: add rdx, rcx
    rdx = t255;

    // 0x18159fec3: add r11, qword ptr [rbp - 0x88]
    r11 = t256;

    // 0x18159feca: add r11, qword ptr [rbp - 0x60]
    r11 = t257;

    // 0x18159fece: add r11, rdi
    r11 = v6304;

    // 0x18159fed1: add r11, rsi
    r11 = v6312;

    // 0x18159fede: add rcx, r11
    rcx = t258;

    // 0x18159feeb: mov rsi, rax
    rsi = v6340;

    // 0x18159fef2: add rcx, rdx
    rcx = v6330;

    // 0x18159fef9: mov r8, qword ptr [rbp - 0x10]
    r8 = v3110;

    // 0x18159fefd: mov rax, qword ptr [rbp - 0x110]
    rax = v3266;

    // 0x18159ff04: sub r8, rax
    r8 = v6383;

    // 0x18159ff07: mov rdx, r9
    rdx = v5954;

    // 0x18159ff0a: or rdx, rsi
    rdx = v6351;

    // 0x18159ff0d: mov r11, qword ptr [rbp - 0x78]
    r11 = v5036;

    // 0x18159ff11: mov rcx, r11
    rcx = v6404;

    // 0x18159ff14: or rcx, qword ptr [rbp - 0xb0]
    rcx = v4770;

    // 0x18159ff1b: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4920;

    // 0x18159ff22: or rcx, r15
    rcx = t259;

    // 0x18159ff25: or rcx, rdx
    rcx = v6417;

    // 0x18159ff30: imul r8, rcx
    r8 = t260;

    // 0x18159ff34: add r8, rax
    r8 = v6453;

    // 0x18159ff3b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2920;

    // 0x18159ff49: or rsi, qword ptr [rbp - 0x68]
    rsi = v2950;

    // 0x18159ff59: and eax, dword ptr [rbp - 0x20]
    rax = t261;

    // 0x18159ff5c: mov r12, qword ptr [rbp - 0x120]
    r12 = v3123;

    // 0x18159ff63: sub r12, rax
    r12 = t262;

    // 0x18159ff66: mov r8, rsi
    r8 = v6491;

    // 0x18159ff69: or r8, r11
    r8 = v6404;

    // 0x18159ff6c: or r8, r15
    r8 = v6415;

    // 0x18159ff6f: or r8, rdx
    r8 = v6542;

    // 0x18159ff72: imul r12, r8
    r12 = t263;

    // 0x18159ff76: add r12, rax
    r12 = t264;

    // 0x18159ff83: mov rax, qword ptr [rbp - 0x40]
    rax = v2982;

    // 0x18159ff98: mov r14, rax
    r14 = v6578;

    // 0x18159ff9f: add rdx, r11
    rdx = v6572;

    // 0x18159ffa7: add r9, rdx
    r9 = v6596;

    // 0x18159ffaa: and r13d, r10d
    r13 = t265;

    // 0x18159ffb5: mov rax, qword ptr [rbp - 0xd0]
    rax = v2980;

    // 0x18159ffc6: mov edi, dword ptr [rbp - 0x8c]
    rdi = t266;

    // 0x18159ffce: mov eax, dword ptr [rbp - 0x94]
    rax = t267;

    // 0x18159ffd4: and eax, dword ptr [rbp - 0x90]
    rax = t268;

    // 0x18159ffdc: or r13d, r15d
    r13 = t269;

    // 0x18159ffdf: or r13d, eax
    r13 = t269;

    // 0x18159ffe2: mov rax, qword ptr [rbp - 0xe0]
    rax = v4350;

    // 0x18159ffe9: or rax, qword ptr [rbp - 0xe8]
    rax = t270;

    // 0x18159fff0: or rax, qword ptr [rbp - 0xf0]
    rax = t271;

    // 0x18159fff7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2673;

    // 0x18159fffb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6364;

    // 0x1815a0002: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6457;

    // 0x1815a000e: setne al
    rax = t272;

    // 0x1815a001a: and dl, al
    rdx = t273;

    // 0x1815a001c: movzx eax, dl
    rax = t274;

    // 0x1815a001f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3805;

    // 0x1815a0026: and edx, eax
    rdx = t275;

    // 0x1815a0028: or edx, r13d
    rdx = t276;

    // 0x1815a002b: mov r10, qword ptr [rbp - 0x130]
    r10 = v3078;

    // 0x1815a0036: mov rax, rdx
    rax = v6796;

    // 0x1815a0040: add rdx, r10
    rdx = v6805;

    // 0x1815a0043: add rax, r14
    rax = v6583;

    // 0x1815a0051: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2809;

    // 0x1815a0058: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3149;

    // 0x1815a005f: sub rbx, r11
    rbx = t277;

    // 0x1815a0062: or rsi, r15
    rsi = v6415;

    // 0x1815a0065: mov rdx, rsi
    rdx = v6874;

    // 0x1815a0068: imul rdx, rbx
    rdx = t278;

    // 0x1815a0076: mov r12, qword ptr [rbp - 0x50]
    r12 = v2920;

    // 0x1815a008e: sub r10, r11
    r10 = t279;

    // 0x1815a0091: add r11, rdx
    r11 = t280;

    // 0x1815a0094: sub r10, rdx
    r10 = t281;

    // 0x1815a0097: sub rbx, rdx
    rbx = t282;

    // 0x1815a009a: mov r14, qword ptr [rbp - 0x78]
    r14 = v5036;

    // 0x1815a00a2: add r11, r10
    r11 = v6927;

    // 0x1815a00a5: mov rdx, rbx
    rdx = v6943;

    // 0x1815a00a8: sub rdx, r10
    rdx = v6965;

    // 0x1815a00ab: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6397;

    // 0x1815a00b3: add rdx, r11
    rdx = v6957;

    // 0x1815a00c7: mov r11, qword ptr [rbp - 0x160]
    r11 = v3162;

    // 0x1815a00ce: sub r11, r10
    r11 = t283;

    // 0x1815a00db: add rdx, r11
    rdx = t284;

    // 0x1815a00de: imul rsi, rdx
    rsi = t285;

    // 0x1815a00e5: sub rax, rsi
    rax = t286;

    // 0x1815a00f2: add r11, rax
    r11 = t287;

    // 0x1815a00f5: sub rdx, rsi
    rdx = t288;

    // 0x1815a00f8: add rsi, r10
    rsi = t289;

    // 0x1815a00ff: sub rdx, r11
    rdx = v7059;

    // 0x1815a0102: add rsi, r11
    rsi = v7067;

    // 0x1815a010f: add rax, rsi
    rax = t290;

    // 0x1815a0116: add rax, rdx
    rax = v7097;

    // 0x1815a0120: mov rax, qword ptr [rbp - 0x168]
    rax = v3175;

    // 0x1815a0127: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3280;

    // 0x1815a012e: sub rax, rdx
    rax = v7128;

    // 0x1815a0131: imul rax, qword ptr [rbp - 0x58]
    rax = t291;

    // 0x1815a0136: add rax, rdx
    rax = v7140;

    // 0x1815a0149: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3201;

    // 0x1815a014d: mov rax, rdx
    rax = v7180;

    // 0x1815a0150: shr rax, cl
    rax = t292;

    // 0x1815a0153: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3188;

    // 0x1815a015a: sub rcx, rax
    rcx = t293;

    // 0x1815a015d: imul rcx, r8
    rcx = t294;

    // 0x1815a0161: add rcx, rax
    rcx = t295;

    // 0x1815a016b: mov rcx, rdx
    rcx = v7180;

    // 0x1815a016e: sub rcx, rax
    rcx = t296;

    // 0x1815a0171: imul rcx, r8
    rcx = t297;

    // 0x1815a0175: add rcx, rax
    rcx = t298;

    // 0x1815a017f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3018;

    // 0x1815a0187: mov rax, qword ptr [rbp - 0x40]
    rax = v2982;

    // 0x1815a018e: mov rcx, rdx
    rcx = v7266;

    // 0x1815a0191: add rcx, rsi
    rcx = v7259;

    // 0x1815a01b3: add rdx, rsi
    rdx = v7288;

    // 0x1815a01b6: add rdx, rcx
    rdx = v7282;

    // 0x1815a01b9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6578;

    // 0x1815a01bd: add rax, rcx
    rax = v7313;

    // 0x1815a01dd: add r11, rax
    r11 = v7355;

    // 0x1815a01e0: mov r9, qword ptr [rbp - 0x158]
    r9 = v3792;

    // 0x1815a01e7: or r9, qword ptr [rbp - 0x128]
    r9 = v3999;

    // 0x1815a01ee: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4413;

    // 0x1815a01f5: mov rax, qword ptr [rbp - 0x138]
    rax = v3893;

    // 0x1815a01fc: or rax, rdx
    rax = v7374;

    // 0x1815a01ff: or r9, rax
    r9 = v7378;

    // 0x1815a0202: mov rax, qword ptr [rbp - 0x88]
    rax = v3097;

    // 0x1815a0209: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3733;

    // 0x1815a0214: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3253;

    // 0x1815a0235: add rcx, qword ptr [rbp - 0x118]
    rcx = t299;

    // 0x1815a023c: mov rax, rcx
    rax = v7428;

    // 0x1815a023f: imul r11, r9
    r11 = t300;

    // 0x1815a024d: sub rdi, r11
    rdi = t301;

    // 0x1815a0250: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4920;

    // 0x1815a0257: imul rdi, rcx
    rdi = t302;

    // 0x1815a0265: imul r10, r9
    r10 = t303;

    // 0x1815a026d: imul r8, r9
    r8 = t304;

    // 0x1815a027f: imul r9, r10
    r9 = t305;

    // 0x1815a028d: add r13, r9
    r13 = t306;

    // 0x1815a0290: imul r13, rcx
    r13 = t307;

    // 0x1815a0294: add rsi, r8
    rsi = t308;

    // 0x1815a02a5: sub rbx, rsi
    rbx = t309;

    // 0x1815a02a8: imul rbx, rcx
    rbx = t310;

    // 0x1815a02ac: imul rax, rcx
    rax = t311;

    // 0x1815a02be: imul r8, qword ptr [rbp - 0xb8]
    r8 = v7558;

    // 0x1815a02d3: imul rax, rdx
    rax = t312;

    // 0x1815a02db: sub r8, rax
    r8 = t313;

    // 0x1815a02e8: add r12, r8
    r12 = t314;

    // 0x1815a02eb: mov rax, qword ptr [rbp - 0xb0]
    rax = v4770;

    // 0x1815a02f2: imul r12, rax
    r12 = v7599;

    // 0x1815a02f6: sub r8, r12
    r8 = t315;

    // 0x1815a0303: add r15, r8
    r15 = t316;

    // 0x1815a0306: imul r15, rcx
    r15 = t317;

    // 0x1815a030a: or rcx, rax
    rcx = t318;

    // 0x1815a031b: mov rax, qword ptr [rbp - 0x180]
    rax = v3227;

    // 0x1815a0334: mov rsi, rcx
    rsi = v7652;

    // 0x1815a033b: add rsi, rdx
    rsi = v7648;

    // 0x1815a034a: add rdx, qword ptr [rbp - 0x10]
    rdx = v6900;

    // 0x1815a0352: add rdx, rcx
    rdx = v7682;

    // 0x1815a0355: add rax, rcx
    rax = v7672;

    // 0x1815a0358: mov r10, qword ptr [rbp - 0x78]
    r10 = v5036;

    // 0x1815a0360: add rsi, rdx
    rsi = v7712;

    // 0x1815a0363: sub rax, rdx
    rax = v7702;

    // 0x1815a036b: add rax, rsi
    rax = v7716;

    // 0x1815a036e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1815a0387: add rdi, r11
    rdi = t319;

    // 0x1815a0397: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3136;

    // 0x1815a039e: mov rcx, rdx
    rcx = v7784;

    // 0x1815a03a1: sub rcx, rdi
    rcx = t320;

    // 0x1815a03a4: add rax, rcx
    rax = t321;

    // 0x1815a03b1: imul r11, qword ptr [rbp - 0xb8]
    r11 = v7804;

    // 0x1815a03bc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3097;

    // 0x1815a03c7: sub rcx, rdi
    rcx = t322;

    // 0x1815a03ca: add rcx, qword ptr [rbp - 0x100]
    rcx = t323;

    // 0x1815a03d1: mov rsi, r10
    rsi = v7710;

    // 0x1815a03d8: sub rcx, rax
    rcx = v7830;

    // 0x1815a03e5: add rdx, rcx
    rdx = t324;

    // 0x1815a03e8: add rax, rdi
    rax = v7766;

    // 0x1815a03f0: add rax, rdx
    rax = v7862;

    // 0x1815a03fd: sub rcx, rax
    rcx = t325;

    // 0x1815a040a: add rdx, rax
    rdx = t326;

    // 0x1815a040d: mov r10, qword ptr [rbp - 0x60]
    r10 = v6340;

    // 0x1815a0415: add rdx, rcx
    rdx = v7894;

    // 0x1815a0418: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2673;

    // 0x1815a0423: sub r9, r13
    r9 = t327;

    // 0x1815a0433: add rax, r9
    rax = t328;

    // 0x1815a043a: sub r9, rax
    r9 = v7929;

    // 0x1815a0447: add rcx, r9
    rcx = t329;

    // 0x1815a044a: add r13, qword ptr [rbp - 0x40]
    r13 = t330;

    // 0x1815a044e: add r13, rax
    r13 = v7977;

    // 0x1815a045b: add r13, rax
    r13 = t331;

    // 0x1815a0462: add r13, rcx
    r13 = v7995;

    // 0x1815a046c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7475;

    // 0x1815a0470: add rcx, qword ptr [rbp - 0xc0]
    rcx = t332;

    // 0x1815a0477: mov rax, qword ptr [rbp - 0xd8]
    rax = v6224;

    // 0x1815a047e: sub rax, rcx
    rax = t333;

    // 0x1815a0481: sub rax, rbx
    rax = t334;

    // 0x1815a0484: mov rcx, rax
    rcx = v8046;

    // 0x1815a0491: add rax, rcx
    rax = t335;

    // 0x1815a0494: add rbx, qword ptr [rbp - 0x48]
    rbx = t336;

    // 0x1815a04a2: add rcx, rbx
    rcx = t337;

    // 0x1815a04a9: add rcx, rax
    rcx = v8076;

    // 0x1815a04b3: mov rax, qword ptr [rbp - 0x20]
    rax = v7543;

    // 0x1815a04c8: add rax, qword ptr [rbp - 0x178]
    rax = t338;

    // 0x1815a04cf: imul rax, qword ptr [rbp - 0xa8]
    rax = t339;

    // 0x1815a04e4: add rcx, rax
    rcx = t340;

    // 0x1815a04ee: sub r8, r15
    r8 = t341;

    // 0x1815a04fb: add rax, r8
    rax = t342;

    // 0x1815a0502: sub r8, rax
    r8 = v8163;

    // 0x1815a050f: add rcx, r8
    rcx = t343;

    // 0x1815a0517: sub r8, rcx
    r8 = v8185;

    // 0x1815a0524: add rdx, r8
    rdx = t344;

    // 0x1815a052b: add r11, qword ptr [rbp - 0x28]
    r11 = t345;

    // 0x1815a052f: add r11, r12
    r11 = t346;

    // 0x1815a0532: add r11, r15
    r11 = t347;

    // 0x1815a0535: add r11, rax
    r11 = v8245;

    // 0x1815a0538: add r11, rcx
    r11 = v8253;

    // 0x1815a053b: add r11, rdx
    r11 = v8261;

    // 0x1815a0548: add rax, r11
    rax = t348;

    // 0x1815a054b: add rax, qword ptr [rbp - 0x18]
    rax = t349;

    // 0x1815a054f: mov r12, rdi
    r12 = v7916;

    // 0x1815a0559: pop rbp
    rbp = v2057;

    // 0x1803c5cf0: mov rsp, r12
    rsp = v8295;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6739;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6560;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6981;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7109;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7144;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7205;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7238;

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
    rax = v7736;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v8351;

    // 0x180185f4a: mov rdi, rcx
    rdi = v8337;

    // 0x180185f57: mov r15, rcx
    r15 = v8337;

    // 0x180185f5a: imul r15, r14
    r15 = t350;

    // 0x180185f5e: mov r13, r15
    r13 = v8501;

    // 0x180185f61: shr r13, 0x20
    r13 = t351;

    // 0x180185f65: mov rbx, r15
    rbx = v8501;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t352;

    // 0x180185f6c: mov r12, r13
    r12 = v8507;

    // 0x180185f6f: mov ecx, ebx
    rcx = t353;

    // 0x180185f71: shr r12, cl
    r12 = t354;

    // 0x180185f74: xor r12, r15
    r12 = t355;

    // 0x180185f77: imul r12, r14
    r12 = t356;

    // 0x180185f7b: xor r12, rdi
    r12 = t357;

    // 0x180185f7e: shl rsi, 9
    rsi = t358;

    // 0x180185f82: or rsi, r8
    rsi = t359;

    // 0x180185f97: mov ecx, ebx
    rcx = t360;

    // 0x180185f99: shr r13, cl
    r13 = t361;

    // 0x180185f9c: xor r15, r13
    r15 = t362;

    // 0x180185f9f: imul r15, r14
    r15 = t363;

    // 0x180185fa3: xor r15, rdi
    r15 = t364;

    // 0x180185fb0: imul rax, r12
    rax = t365;

    // 0x180185fbb: neg rax
    rax = t366;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t367;

    // 0x180185fd7: neg rax
    rax = t368;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t369;

    // 0x180185ff3: neg rax
    rax = t370;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t371;

    // 0x18018600f: neg rax
    rax = t372;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t373;

    // 0x18018602e: xor r8, rdi
    r8 = t374;

    // 0x180186031: xor r8, rax
    r8 = t375;

    // 0x18018603e: imul rax, r12
    rax = t376;

    // 0x180186049: sub r9, rax
    r9 = t377;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t378;
    *(uint8_t*)0x7fff001fee4e = t379;
    *(uint8_t*)0x7fff001fee4d = t380;
    *(uint8_t*)0x7fff001fee4c = t381;
    *(uint8_t*)0x7fff001fee4b = t382;
    *(uint8_t*)0x7fff001fee4a = t383;
    *(uint8_t*)0x7fff001fee49 = t384;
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
    *(uint8_t*)0x7fff001fee7f = t385;
    *(uint8_t*)0x7fff001fee7e = t386;
    *(uint8_t*)0x7fff001fee7d = t387;
    *(uint8_t*)0x7fff001fee7c = t388;
    *(uint8_t*)0x7fff001fee7b = t389;
    *(uint8_t*)0x7fff001fee7a = t390;
    *(uint8_t*)0x7fff001fee79 = t391;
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
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t399;
    *(uint8_t*)0x7fff001feebe = t400;
    *(uint8_t*)0x7fff001feebd = t401;
    *(uint8_t*)0x7fff001feebc = t402;
    *(uint8_t*)0x7fff001feebb = t403;
    *(uint8_t*)0x7fff001feeba = t404;
    *(uint8_t*)0x7fff001feeb9 = t405;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t406;
    *(uint8_t*)0x7fff001feec6 = t407;
    *(uint8_t*)0x7fff001feec5 = t408;
    *(uint8_t*)0x7fff001feec4 = t409;
    *(uint8_t*)0x7fff001feec3 = t410;
    *(uint8_t*)0x7fff001feec2 = t411;
    *(uint8_t*)0x7fff001feec1 = t412;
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
    *(uint8_t*)0x7fff001feee7 = t413;
    *(uint8_t*)0x7fff001feee6 = t414;
    *(uint8_t*)0x7fff001feee5 = t415;
    *(uint8_t*)0x7fff001feee4 = t416;
    *(uint8_t*)0x7fff001feee3 = t417;
    *(uint8_t*)0x7fff001feee2 = t418;
    *(uint8_t*)0x7fff001feee1 = t419;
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
    *(uint8_t*)0x7fff001feeff = t420;
    *(uint8_t*)0x7fff001feefe = t421;
    *(uint8_t*)0x7fff001feefd = t422;
    *(uint8_t*)0x7fff001feefc = t423;
    *(uint8_t*)0x7fff001feefb = t424;
    *(uint8_t*)0x7fff001feefa = t425;
    *(uint8_t*)0x7fff001feef9 = t426;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t427;
    *(uint8_t*)0x7fff001fef0e = t428;
    *(uint8_t*)0x7fff001fef0d = t429;
    *(uint8_t*)0x7fff001fef0c = t430;
    *(uint8_t*)0x7fff001fef0b = t431;
    *(uint8_t*)0x7fff001fef0a = t432;
    *(uint8_t*)0x7fff001fef09 = t433;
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
    *(uint8_t*)0x7fff001fef37 = t434;
    *(uint8_t*)0x7fff001fef36 = t435;
    *(uint8_t*)0x7fff001fef35 = t436;
    *(uint8_t*)0x7fff001fef34 = t437;
    *(uint8_t*)0x7fff001fef33 = t438;
    *(uint8_t*)0x7fff001fef32 = t439;
    *(uint8_t*)0x7fff001fef31 = t440;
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
    *(uint8_t*)0x7fff001fef67 = t441;
    *(uint8_t*)0x7fff001fef66 = t442;
    *(uint8_t*)0x7fff001fef65 = t443;
    *(uint8_t*)0x7fff001fef64 = t444;
    *(uint8_t*)0x7fff001fef63 = t445;
    *(uint8_t*)0x7fff001fef62 = t446;
    *(uint8_t*)0x7fff001fef61 = t447;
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
    *(uint8_t*)0x7fff001fef7f = t448;
    *(uint8_t*)0x7fff001fef7e = t449;
    *(uint8_t*)0x7fff001fef7d = t450;
    *(uint8_t*)0x7fff001fef7c = t451;
    *(uint8_t*)0x7fff001fef7b = t452;
    *(uint8_t*)0x7fff001fef7a = t453;
    *(uint8_t*)0x7fff001fef79 = t454;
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
    *(uint8_t*)0x7fff001fefbf = t455;
    *(uint8_t*)0x7fff001fefbe = t456;
    *(uint8_t*)0x7fff001fefbd = t457;
    *(uint8_t*)0x7fff001fefbc = t458;
    *(uint8_t*)0x7fff001fefbb = t459;
    *(uint8_t*)0x7fff001fefba = t460;
    *(uint8_t*)0x7fff001fefb9 = t461;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180394696: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814f90d4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814f90e5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18159f430: push rbp
    *(uint8_t*)0x7fff001fee37 = t455;
    *(uint8_t*)0x7fff001fee36 = t456;
    *(uint8_t*)0x7fff001fee35 = t457;
    *(uint8_t*)0x7fff001fee34 = t458;
    *(uint8_t*)0x7fff001fee33 = t459;
    *(uint8_t*)0x7fff001fee32 = t460;
    *(uint8_t*)0x7fff001fee31 = t461;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18159f443: lea edi, [rdx + 0x28]
    *(bytes<0>*)<sym> = t462;

    // 0x18159f44c: and edi, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x18159f45b: cmp edi, 0x28
    *(bytes<0>*)<sym> = t464;

    // 0x18159f461: add eax, edx
    *(bytes<0>*)<sym> = t465;

    // 0x18159f474: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t466;

    // 0x18159f481: movzx eax, dl
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x18159f4a0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x68;
    *(uint8_t*)0x7fff001fede6 = 0x9d;
    *(uint8_t*)0x7fff001fede5 = 0xf;
    *(uint8_t*)0x7fff001fede4 = 0x7b;
    *(uint8_t*)0x7fff001fede3 = 0xab;
    *(uint8_t*)0x7fff001fede2 = 0xa7;
    *(uint8_t*)0x7fff001fede1 = 0xfb;
    *(uint64_t*)0x7fff001fede0 = v2920;

    // 0x18159f4b0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x21504963e3e66441;

    // 0x18159f4b7: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2950;

    // 0x18159f4c8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x21504963e3e66442;

    // 0x18159f4d7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2982;

    // 0x18159f504: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3018;

    // 0x18159f525: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3059;

    // 0x18159f531: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3078;

    // 0x18159f53c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x7f;
    *(uint8_t*)0x7fff001fedae = 0xec;
    *(uint8_t*)0x7fff001fedad = 0xab;
    *(uint8_t*)0x7fff001fedac = 0xa;
    *(uint8_t*)0x7fff001fedab = 0x45;
    *(uint8_t*)0x7fff001fedaa = 0xc4;
    *(uint8_t*)0x7fff001feda9 = 0xf;
    *(uint64_t*)0x7fff001feda8 = v3097;

    // 0x18159f548: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
    *(uint64_t*)0x7fff001fee20 = v3110;

    // 0x18159f551: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t476;
    *(uint8_t*)0x7fff001fed16 = t477;
    *(uint8_t*)0x7fff001fed15 = t478;
    *(uint8_t*)0x7fff001fed14 = t479;
    *(uint8_t*)0x7fff001fed13 = t480;
    *(uint8_t*)0x7fff001fed12 = t481;
    *(uint8_t*)0x7fff001fed11 = t482;
    *(uint64_t*)0x7fff001fed10 = v3123;

    // 0x18159f55d: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v3136;

    // 0x18159f569: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t483;
    *(uint8_t*)0x7fff001fecee = t484;
    *(uint8_t*)0x7fff001feced = t485;
    *(uint8_t*)0x7fff001fecec = t486;
    *(uint8_t*)0x7fff001feceb = t487;
    *(uint8_t*)0x7fff001fecea = t488;
    *(uint8_t*)0x7fff001fece9 = t489;
    *(uint64_t*)0x7fff001fece8 = v3149;

    // 0x18159f578: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t490;
    *(uint8_t*)0x7fff001fecd6 = t491;
    *(uint8_t*)0x7fff001fecd5 = t492;
    *(uint8_t*)0x7fff001fecd4 = t493;
    *(uint8_t*)0x7fff001fecd3 = t494;
    *(uint8_t*)0x7fff001fecd2 = t495;
    *(uint8_t*)0x7fff001fecd1 = t496;
    *(uint64_t*)0x7fff001fecd0 = v3162;

    // 0x18159f587: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t497;
    *(uint8_t*)0x7fff001fecce = t498;
    *(uint8_t*)0x7fff001feccd = t499;
    *(uint8_t*)0x7fff001feccc = t500;
    *(uint8_t*)0x7fff001feccb = t501;
    *(uint8_t*)0x7fff001fecca = t502;
    *(uint8_t*)0x7fff001fecc9 = t503;
    *(uint64_t*)0x7fff001fecc8 = v3175;

    // 0x18159f596: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t504;
    *(uint8_t*)0x7fff001fecc6 = t505;
    *(uint8_t*)0x7fff001fecc5 = t506;
    *(uint8_t*)0x7fff001fecc4 = t507;
    *(uint8_t*)0x7fff001fecc3 = t508;
    *(uint8_t*)0x7fff001fecc2 = t509;
    *(uint8_t*)0x7fff001fecc1 = t510;
    *(uint64_t*)0x7fff001fecc0 = v3188;

    // 0x18159f5a5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t511;
    *(uint8_t*)0x7fff001fee16 = t512;
    *(uint8_t*)0x7fff001fee15 = t513;
    *(uint8_t*)0x7fff001fee14 = t514;
    *(uint8_t*)0x7fff001fee13 = t515;
    *(uint8_t*)0x7fff001fee12 = t516;
    *(uint8_t*)0x7fff001fee11 = t517;
    *(uint64_t*)0x7fff001fee10 = v3201;

    // 0x18159f5b1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t518;
    *(uint8_t*)0x7fff001fee06 = t519;
    *(uint8_t*)0x7fff001fee05 = t520;
    *(uint8_t*)0x7fff001fee04 = t521;
    *(uint8_t*)0x7fff001fee03 = t522;
    *(uint8_t*)0x7fff001fee02 = t523;
    *(uint8_t*)0x7fff001fee01 = t524;
    *(uint64_t*)0x7fff001fee00 = v3214;

    // 0x18159f5bd: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3227;

    // 0x18159f5cc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t525;
    *(uint8_t*)0x7fff001fedfe = t526;
    *(uint8_t*)0x7fff001fedfd = t527;
    *(uint8_t*)0x7fff001fedfc = t528;
    *(uint8_t*)0x7fff001fedfb = t529;
    *(uint8_t*)0x7fff001fedfa = t530;
    *(uint8_t*)0x7fff001fedf9 = t531;
    *(uint64_t*)0x7fff001fedf8 = v3240;

    // 0x18159f5d8: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3253;

    // 0x18159f5fc: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3280;

    // 0x18159f60a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3266;

    // 0x18159f617: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159f61e: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159f64d: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159f653: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159f663: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159f70d: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x6d;
    *(uint8_t*)0x7fff001fed76 = 0xd5;
    *(uint8_t*)0x7fff001fed75 = 0xf0;
    *(uint8_t*)0x7fff001fed74 = 0x3b;
    *(uint8_t*)0x7fff001fed73 = 0xee;
    *(uint8_t*)0x7fff001fed72 = 0xc0;
    *(uint8_t*)0x7fff001fed71 = 0xdd;
    *(uint64_t*)0x7fff001fed70 = v3733;

    // 0x18159f732: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159f738: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3792;

    // 0x18159f743: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3805;

    // 0x18159f785: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159f78b: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3893;

    // 0x18159f795: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18159f7d5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159f7db: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3999;

    // 0x18159f7e6: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x18159f857: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t532;
    *(uint8_t*)0x7fff001fed4e = t533;
    *(uint8_t*)0x7fff001fed4d = t534;
    *(uint8_t*)0x7fff001fed4c = t535;
    *(uint8_t*)0x7fff001fed4b = t536;
    *(uint8_t*)0x7fff001fed4a = t537;
    *(uint8_t*)0x7fff001fed49 = t538;
    *(uint64_t*)0x7fff001fed48 = v4132;

    // 0x18159f89a: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t539;
    *(uint8_t*)0x7fff001fed46 = t540;
    *(uint8_t*)0x7fff001fed45 = t541;
    *(uint8_t*)0x7fff001fed44 = t542;
    *(uint8_t*)0x7fff001fed43 = t543;
    *(uint8_t*)0x7fff001fed42 = t544;
    *(uint8_t*)0x7fff001fed41 = t545;
    *(uint64_t*)0x7fff001fed40 = v4212;

    // 0x18159f8a6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4232;

    // 0x18159f8c9: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t546;
    *(uint8_t*)0x7fff001fed3e = t547;
    *(uint8_t*)0x7fff001fed3d = t548;
    *(uint8_t*)0x7fff001fed3c = t549;
    *(uint8_t*)0x7fff001fed3b = t550;
    *(uint8_t*)0x7fff001fed3a = t551;
    *(uint8_t*)0x7fff001fed39 = t552;
    *(uint64_t*)0x7fff001fed38 = v2809;

    // 0x18159f901: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t553;
    *(uint8_t*)0x7fff001fed56 = t554;
    *(uint8_t*)0x7fff001fed55 = t555;
    *(uint8_t*)0x7fff001fed54 = t556;
    *(uint8_t*)0x7fff001fed53 = t557;
    *(uint8_t*)0x7fff001fed52 = t558;
    *(uint8_t*)0x7fff001fed51 = t559;
    *(uint64_t*)0x7fff001fed50 = v4350;

    // 0x18159f933: and r10d, edx
    *(bytes<0>*)<sym> = t560;

    // 0x18159f936: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t561;
    *(uint8_t*)0x7fff001fed8e = t562;
    *(uint8_t*)0x7fff001fed8d = t563;
    *(uint8_t*)0x7fff001fed8c = t564;
    *(uint8_t*)0x7fff001fed8b = t565;
    *(uint8_t*)0x7fff001fed8a = t566;
    *(uint8_t*)0x7fff001fed89 = t567;
    *(uint64_t*)0x7fff001fed88 = v4413;

    // 0x18159f947: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t568;
    *(uint8_t*)0x7fff001fecbe = t569;
    *(uint8_t*)0x7fff001fecbd = t570;
    *(uint8_t*)0x7fff001fecbc = t571;
    *(uint8_t*)0x7fff001fecbb = t572;
    *(uint8_t*)0x7fff001fecba = t573;
    *(uint8_t*)0x7fff001fecb9 = t574;
    *(uint64_t*)0x7fff001fecb8 = v4442;

    // 0x18159fa58: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2980;

    // 0x18159fa62: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4770;

    // 0x18159fab5: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t575;
    *(uint8_t*)0x7fff001fed1e = t576;
    *(uint8_t*)0x7fff001fed1d = t577;
    *(uint8_t*)0x7fff001fed1c = t578;
    *(uint8_t*)0x7fff001fed1b = t579;
    *(uint8_t*)0x7fff001fed1a = t580;
    *(uint8_t*)0x7fff001fed19 = t581;
    *(uint64_t*)0x7fff001fed18 = v4871;

    // 0x18159fad5: and esi, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x18159fad8: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t583;
    *(uint8_t*)0x7fff001fed96 = t584;
    *(uint8_t*)0x7fff001fed95 = t585;
    *(uint8_t*)0x7fff001fed94 = t586;
    *(uint8_t*)0x7fff001fed93 = t587;
    *(uint8_t*)0x7fff001fed92 = t588;
    *(uint8_t*)0x7fff001fed91 = t589;
    *(uint64_t*)0x7fff001fed90 = v4920;

    // 0x18159fae6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t590;
    *(uint8_t*)0x7fff001fedde = t591;
    *(uint8_t*)0x7fff001feddd = t592;
    *(uint8_t*)0x7fff001feddc = t593;
    *(uint8_t*)0x7fff001feddb = t594;
    *(uint8_t*)0x7fff001fedda = t595;
    *(uint8_t*)0x7fff001fedd9 = t596;
    *(uint64_t*)0x7fff001fedd8 = v4938;

    // 0x18159faf9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xdd6680b6f4f4be42;

    // 0x18159fb03: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t597;
    *(uint8_t*)0x7fff001fedd6 = t598;
    *(uint8_t*)0x7fff001fedd5 = t599;
    *(uint8_t*)0x7fff001fedd4 = t600;
    *(uint8_t*)0x7fff001fedd3 = t601;
    *(uint8_t*)0x7fff001fedd2 = t602;
    *(uint8_t*)0x7fff001fedd1 = t603;
    *(uint64_t*)0x7fff001fedd0 = v4976;

    // 0x18159fb07: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t604;
    *(uint8_t*)0x7fff001fed6e = t605;
    *(uint8_t*)0x7fff001fed6d = t606;
    *(uint8_t*)0x7fff001fed6c = t607;
    *(uint8_t*)0x7fff001fed6b = t608;
    *(uint8_t*)0x7fff001fed6a = t609;
    *(uint8_t*)0x7fff001fed69 = t610;
    *(uint64_t*)0x7fff001fed68 = v4802;

    // 0x18159fb24: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18159fb2a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5036;

    // 0x18159fb32: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5049;

    // 0x18159fb3a: mov r10d, esi
    *(bytes<0>*)<sym> = t611;

    // 0x18159fb3d: neg r10d
    *(bytes<0>*)<sym> = t612;

    // 0x18159fb45: and r10d, eax
    *(bytes<0>*)<sym> = t613;

    // 0x18159fb4c: mov ecx, edx
    *(bytes<0>*)<sym> = t614;

    // 0x18159fb4e: sub ecx, esi
    *(bytes<0>*)<sym> = t615;

    // 0x18159fb50: and ecx, eax
    *(bytes<0>*)<sym> = t616;

    // 0x18159fb63: cmp r10d, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x18159fb6c: test r10d, r10d
    *(bytes<0>*)<sym> = v5080;

    // 0x18159fb72: add r14d, r15d
    *(bytes<0>*)<sym> = t618;

    // 0x18159fb78: sub r10d, r8d
    *(bytes<0>*)<sym> = t619;

    // 0x18159fb7b: sub r10d, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x18159fb7e: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x18159fb8c: and r12d, eax
    *(bytes<0>*)<sym> = t621;

    // 0x18159fb9d: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = t622;

    // 0x18159fba8: and r13d, r15d
    *(bytes<0>*)<sym> = t623;

    // 0x18159fbab: add r8d, ebx
    *(bytes<0>*)<sym> = t624;

    // 0x18159fbae: neg r8d
    *(bytes<0>*)<sym> = t625;

    // 0x18159fbb1: and r8d, eax
    *(bytes<0>*)<sym> = t626;

    // 0x18159fbb6: cmp r8d, r12d
    *(bytes<0>*)<sym> = t627;

    // 0x18159fbbc: or eax, r13d
    *(bytes<0>*)<sym> = t628;

    // 0x18159fbc5: test r8d, r8d
    *(bytes<0>*)<sym> = v5283;

    // 0x18159fbd0: and r15d, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x18159fbd3: or r15d, r14d
    *(bytes<0>*)<sym> = t630;

    // 0x18159fbd6: add r15d, esi
    *(bytes<0>*)<sym> = t631;

    // 0x18159fbd9: add eax, r10d
    *(bytes<0>*)<sym> = t632;

    // 0x18159fbdc: sub eax, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x18159fc5a: cmp r14, rax
    *(bytes<0>*)<sym> = t634;

    // 0x18159fc60: mov edx, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x18159fc62: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t636;
    *(uint32_t*)0x7fff001fed9c = t635;

    // 0x18159fca3: cmp rbx, rax
    *(bytes<0>*)<sym> = t637;

    // 0x18159fca9: mov r15d, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x18159fcac: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t639;
    *(uint32_t*)0x7fff001feda0 = t638;

    // 0x18159fcf5: cmp r14, rax
    *(bytes<0>*)<sym> = t640;

    // 0x18159fcfb: mov r13d, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x18159fcfe: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t642;
    *(uint32_t*)0x7fff001feda4 = t641;

    // 0x18159fd30: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t643;
    *(uint8_t*)0x7fff001fed36 = t644;
    *(uint8_t*)0x7fff001fed35 = t645;
    *(uint8_t*)0x7fff001fed34 = t646;
    *(uint8_t*)0x7fff001fed33 = t647;
    *(uint8_t*)0x7fff001fed32 = t648;
    *(uint8_t*)0x7fff001fed31 = t649;
    *(uint64_t*)0x7fff001fed30 = v5784;

    // 0x18159fdbf: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5954;

    // 0x18159fdd3: cmp rax, rcx
    *(bytes<0>*)<sym> = t650;

    // 0x18159fe15: cmp r14, rax
    *(bytes<0>*)<sym> = t651;

    // 0x18159fe47: mov eax, r13d
    *(bytes<0>*)<sym> = t652;

    // 0x18159fe5f: cmp r14, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x18159fe95: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t654;
    *(uint8_t*)0x7fff001fed5e = t655;
    *(uint8_t*)0x7fff001fed5d = t656;
    *(uint8_t*)0x7fff001fed5c = t657;
    *(uint8_t*)0x7fff001fed5b = t658;
    *(uint8_t*)0x7fff001fed5a = t659;
    *(uint8_t*)0x7fff001fed59 = t660;
    *(uint64_t*)0x7fff001fed58 = v6224;

    // 0x18159feee: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6340;

    // 0x18159fef5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t661;
    *(uint8_t*)0x7fff001fee1e = t662;
    *(uint8_t*)0x7fff001fee1d = t663;
    *(uint8_t*)0x7fff001fee1c = t664;
    *(uint8_t*)0x7fff001fee1b = t665;
    *(uint8_t*)0x7fff001fee1a = t666;
    *(uint8_t*)0x7fff001fee19 = t667;
    *(uint64_t*)0x7fff001fee18 = v6364;

    // 0x18159ff28: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t668;
    *(uint8_t*)0x7fff001fedde = t669;
    *(uint8_t*)0x7fff001feddd = t670;
    *(uint8_t*)0x7fff001feddc = t671;
    *(uint8_t*)0x7fff001feddb = t672;
    *(uint8_t*)0x7fff001fedda = t673;
    *(uint8_t*)0x7fff001fedd9 = t674;
    *(uint64_t*)0x7fff001fedd8 = v6424;

    // 0x18159ff2c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6397;

    // 0x18159ff37: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t675;
    *(uint8_t*)0x7fff001fee26 = t676;
    *(uint8_t*)0x7fff001fee25 = t677;
    *(uint8_t*)0x7fff001fee24 = t678;
    *(uint8_t*)0x7fff001fee23 = t679;
    *(uint8_t*)0x7fff001fee22 = t680;
    *(uint8_t*)0x7fff001fee21 = t681;
    *(uint64_t*)0x7fff001fee20 = v6457;

    // 0x18159ff59: and eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t682;

    // 0x18159ff9b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6578;

    // 0x18159ffaa: and r13d, r10d
    *(bytes<0>*)<sym> = t683;

    // 0x18159ffc6: mov edi, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t641;

    // 0x18159ffce: mov eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t635;

    // 0x18159ffd4: and eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t684;

    // 0x18159ffdc: or r13d, r15d
    *(bytes<0>*)<sym> = t685;

    // 0x18159ffff: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t686;
    *(uint8_t*)0x7fff001fee46 = t687;
    *(uint8_t*)0x7fff001fee45 = t688;
    *(uint8_t*)0x7fff001fee44 = t689;
    *(uint8_t*)0x7fff001fee43 = t690;
    *(uint8_t*)0x7fff001fee42 = t691;
    *(uint8_t*)0x7fff001fee41 = t692;
    *(uint64_t*)0x7fff001fee40 = v6726;

    // 0x1815a0006: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t693;
    *(uint8_t*)0x7fff001fee4e = t694;
    *(uint8_t*)0x7fff001fee4d = t695;
    *(uint8_t*)0x7fff001fee4c = t696;
    *(uint8_t*)0x7fff001fee4b = t697;
    *(uint8_t*)0x7fff001fee4a = t698;
    *(uint8_t*)0x7fff001fee49 = t699;
    *(uint64_t*)0x7fff001fee48 = v6739;

    // 0x1815a000a: mov qword ptr [rdi + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t700;
    *(uint8_t*)0x7fff001fee7e = t701;
    *(uint8_t*)0x7fff001fee7d = t702;
    *(uint8_t*)0x7fff001fee7c = t703;
    *(uint8_t*)0x7fff001fee7b = t704;
    *(uint8_t*)0x7fff001fee7a = t705;
    *(uint8_t*)0x7fff001fee79 = t706;
    *(uint64_t*)0x7fff001fee78 = v6560;

    // 0x1815a001c: movzx eax, dl
    *(bytes<0>*)<sym> = t707;
    *(bytes<0>*)<sym> = t708;

    // 0x1815a0026: and edx, eax
    *(bytes<0>*)<sym> = t709;

    // 0x1815a0028: or edx, r13d
    *(bytes<0>*)<sym> = t710;

    // 0x1815a0046: mov qword ptr [rdi + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6824;

    // 0x1815a004d: mov qword ptr [rdi + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v6843;

    // 0x1815a008a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x38;
    *(uint8_t*)0x7fff001fee26 = 0x8c;
    *(uint8_t*)0x7fff001fee25 = 0x51;
    *(uint8_t*)0x7fff001fee24 = 0xb7;
    *(uint8_t*)0x7fff001fee23 = 0x82;
    *(uint8_t*)0x7fff001fee22 = 0x5;
    *(uint8_t*)0x7fff001fee21 = 0x1e;
    *(uint64_t*)0x7fff001fee20 = v6900;

    // 0x1815a00b6: mov qword ptr [rdi + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t711;
    *(uint8_t*)0x7fff001feebe = t712;
    *(uint8_t*)0x7fff001feebd = t713;
    *(uint8_t*)0x7fff001feebc = t714;
    *(uint8_t*)0x7fff001feebb = t715;
    *(uint8_t*)0x7fff001feeba = t716;
    *(uint8_t*)0x7fff001feeb9 = t717;
    *(uint64_t*)0x7fff001feeb8 = v6981;

    // 0x1815a0119: mov qword ptr [rdi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t718;
    *(uint8_t*)0x7fff001feec6 = t719;
    *(uint8_t*)0x7fff001feec5 = t720;
    *(uint8_t*)0x7fff001feec4 = t721;
    *(uint8_t*)0x7fff001feec3 = t722;
    *(uint8_t*)0x7fff001feec2 = t723;
    *(uint8_t*)0x7fff001feec1 = t724;
    *(uint64_t*)0x7fff001feec0 = v7109;

    // 0x1815a0139: mov qword ptr [rdi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t725;
    *(uint8_t*)0x7fff001feee6 = t726;
    *(uint8_t*)0x7fff001feee5 = t727;
    *(uint8_t*)0x7fff001feee4 = t728;
    *(uint8_t*)0x7fff001feee3 = t729;
    *(uint8_t*)0x7fff001feee2 = t730;
    *(uint8_t*)0x7fff001feee1 = t731;
    *(uint64_t*)0x7fff001feee0 = v7144;

    // 0x1815a0164: mov qword ptr [rdi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t732;
    *(uint8_t*)0x7fff001fef0e = t733;
    *(uint8_t*)0x7fff001fef0d = t734;
    *(uint8_t*)0x7fff001fef0c = t735;
    *(uint8_t*)0x7fff001fef0b = t736;
    *(uint8_t*)0x7fff001fef0a = t737;
    *(uint8_t*)0x7fff001fef09 = t738;
    *(uint64_t*)0x7fff001fef08 = v7205;

    // 0x1815a0178: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t739;
    *(uint8_t*)0x7fff001fef36 = t740;
    *(uint8_t*)0x7fff001fef35 = t741;
    *(uint8_t*)0x7fff001fef34 = t742;
    *(uint8_t*)0x7fff001fef33 = t743;
    *(uint8_t*)0x7fff001fef32 = t744;
    *(uint8_t*)0x7fff001fef31 = t745;
    *(uint64_t*)0x7fff001fef30 = v7238;

    // 0x1815a01c3: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7315;

    // 0x1815a01ca: mov qword ptr [rdi + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v7323;

    // 0x1815a0269: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t746;
    *(uint8_t*)0x7fff001fedf6 = t747;
    *(uint8_t*)0x7fff001fedf5 = t748;
    *(uint8_t*)0x7fff001fedf4 = t749;
    *(uint8_t*)0x7fff001fedf3 = t750;
    *(uint8_t*)0x7fff001fedf2 = t751;
    *(uint8_t*)0x7fff001fedf1 = t752;
    *(uint64_t*)0x7fff001fedf0 = v7460;

    // 0x1815a0271: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t753;
    *(uint8_t*)0x7fff001fedc6 = t754;
    *(uint8_t*)0x7fff001fedc5 = t755;
    *(uint8_t*)0x7fff001fedc4 = t756;
    *(uint8_t*)0x7fff001fedc3 = t757;
    *(uint8_t*)0x7fff001fedc2 = t758;
    *(uint8_t*)0x7fff001fedc1 = t759;
    *(uint64_t*)0x7fff001fedc0 = v7475;

    // 0x1815a0297: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t760;
    *(uint8_t*)0x7fff001fedee = t761;
    *(uint8_t*)0x7fff001feded = t762;
    *(uint8_t*)0x7fff001fedec = t763;
    *(uint8_t*)0x7fff001fedeb = t764;
    *(uint8_t*)0x7fff001fedea = t765;
    *(uint8_t*)0x7fff001fede9 = t766;
    *(uint64_t*)0x7fff001fede8 = v7510;

    // 0x1815a02b0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t767;
    *(uint8_t*)0x7fff001fee16 = t768;
    *(uint8_t*)0x7fff001fee15 = t769;
    *(uint8_t*)0x7fff001fee14 = t770;
    *(uint8_t*)0x7fff001fee13 = t771;
    *(uint8_t*)0x7fff001fee12 = t772;
    *(uint8_t*)0x7fff001fee11 = t773;
    *(uint64_t*)0x7fff001fee10 = v7543;

    // 0x1815a02d7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t774;
    *(uint8_t*)0x7fff001fee0e = t775;
    *(uint8_t*)0x7fff001fee0d = t776;
    *(uint8_t*)0x7fff001fee0c = t777;
    *(uint8_t*)0x7fff001fee0b = t778;
    *(uint8_t*)0x7fff001fee0a = t779;
    *(uint8_t*)0x7fff001fee09 = t780;
    *(uint64_t*)0x7fff001fee08 = v7574;

    // 0x1815a0372: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7736;

    // 0x1815a041c: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t781;
    *(uint8_t*)0x7fff001fefde = t782;
    *(uint8_t*)0x7fff001fefdd = t783;
    *(uint8_t*)0x7fff001fefdc = t784;
    *(uint8_t*)0x7fff001fefdb = t785;
    *(uint8_t*)0x7fff001fefda = t786;
    *(uint8_t*)0x7fff001fefd9 = t787;
    *(uint64_t*)0x7fff001fefd8 = v7908;

    // 0x1815a0465: mov qword ptr [rdi + 0x1a0], r13
    *(uint8_t*)0x7fff001fefe7 = t788;
    *(uint8_t*)0x7fff001fefe6 = t789;
    *(uint8_t*)0x7fff001fefe5 = t790;
    *(uint8_t*)0x7fff001fefe4 = t791;
    *(uint8_t*)0x7fff001fefe3 = t792;
    *(uint8_t*)0x7fff001fefe2 = t793;
    *(uint8_t*)0x7fff001fefe1 = t794;
    *(uint64_t*)0x7fff001fefe0 = v8007;

    // 0x1815a04ac: mov qword ptr [rdi + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t795;
    *(uint8_t*)0x7fff001fefee = t796;
    *(uint8_t*)0x7fff001fefed = t797;
    *(uint8_t*)0x7fff001fefec = t798;
    *(uint8_t*)0x7fff001fefeb = t799;
    *(uint8_t*)0x7fff001fefea = t800;
    *(uint8_t*)0x7fff001fefe9 = t801;
    *(uint64_t*)0x7fff001fefe8 = v8088;

    // 0x1815a04b7: mov qword ptr [rdi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t802;
    *(uint8_t*)0x7fff001feff6 = t803;
    *(uint8_t*)0x7fff001feff5 = t804;
    *(uint8_t*)0x7fff001feff4 = t805;
    *(uint8_t*)0x7fff001feff3 = t806;
    *(uint8_t*)0x7fff001feff2 = t807;
    *(uint8_t*)0x7fff001feff1 = t808;
    *(uint64_t*)0x7fff001feff0 = v8107;

    // 0x1815a04e7: mov qword ptr [rdi + 0x1b8], rcx
    *(uint8_t*)0x7fff001fefff = t809;
    *(uint8_t*)0x7fff001feffe = t810;
    *(uint8_t*)0x7fff001feffd = t811;
    *(uint8_t*)0x7fff001feffc = t812;
    *(uint8_t*)0x7fff001feffb = t813;
    *(uint8_t*)0x7fff001feffa = t814;
    *(uint8_t*)0x7fff001feff9 = t815;
    *(uint64_t*)0x7fff001feff8 = v8144;

    // 0x1803c5cf3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x1803c5cf8;

    // 0x1803c5d00: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x1803c5d05;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t816;
    *(uint8_t*)0x7fff001feff6 = t817;
    *(uint8_t*)0x7fff001feff5 = t818;
    *(uint8_t*)0x7fff001feff4 = t819;
    *(uint8_t*)0x7fff001feff3 = t820;
    *(uint8_t*)0x7fff001feff2 = t821;
    *(uint8_t*)0x7fff001feff1 = t822;
    *(uint64_t*)0x7fff001feff0 = v8345;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t823;
    *(uint8_t*)0x7fff001fefee = t824;
    *(uint8_t*)0x7fff001fefed = t825;
    *(uint8_t*)0x7fff001fefec = t826;
    *(uint8_t*)0x7fff001fefeb = t827;
    *(uint8_t*)0x7fff001fefea = t828;
    *(uint8_t*)0x7fff001fefe9 = t829;
    *(uint64_t*)0x7fff001fefe8 = v8349;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t830;
    *(uint8_t*)0x7fff001fefe6 = t831;
    *(uint8_t*)0x7fff001fefe5 = t832;
    *(uint8_t*)0x7fff001fefe4 = t833;
    *(uint8_t*)0x7fff001fefe3 = t834;
    *(uint8_t*)0x7fff001fefe2 = t835;
    *(uint8_t*)0x7fff001fefe1 = t836;
    *(uint64_t*)0x7fff001fefe0 = v8369;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8359;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t837;
    *(uint8_t*)0x7fff001fefd6 = t838;
    *(uint8_t*)0x7fff001fefd5 = t839;
    *(uint8_t*)0x7fff001fefd4 = t840;
    *(uint8_t*)0x7fff001fefd3 = t841;
    *(uint8_t*)0x7fff001fefd2 = t842;
    *(uint8_t*)0x7fff001fefd1 = t843;
    *(uint64_t*)0x7fff001fefd0 = v8365;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t844;
    *(uint8_t*)0x7fff001fefce = t845;
    *(uint8_t*)0x7fff001fefcd = t846;
    *(uint8_t*)0x7fff001fefcc = t847;
    *(uint8_t*)0x7fff001fefcb = t848;
    *(uint8_t*)0x7fff001fefca = t849;
    *(uint8_t*)0x7fff001fefc9 = t850;
    *(uint64_t*)0x7fff001fefc8 = v8323;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t851;
    *(uint8_t*)0x7fff001fefc6 = t852;
    *(uint8_t*)0x7fff001fefc5 = t853;
    *(uint8_t*)0x7fff001fefc4 = t854;
    *(uint8_t*)0x7fff001fefc3 = t855;
    *(uint8_t*)0x7fff001fefc2 = t856;
    *(uint8_t*)0x7fff001fefc1 = t857;
    *(uint64_t*)0x7fff001fefc0 = v8357;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;
```
