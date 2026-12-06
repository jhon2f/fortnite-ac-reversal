# Devirtualized pseudocode — chain driver_1403ad11e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ad11e` |
| seed | `0xc0f61bde953c95ed` |
| insns_emulated | `1594` |
| expected_insns | `1533` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140395c00` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1387 |
| raw mem_writes | 1869 |
| stmts after lifting | 3256 |
| constant-only writes before fold | 1744 |
| constant-only writes after fold  | 1744 |
| byte-stores coalesced | 193 |
| stmts killed by DCE | 1233 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3375 - v3570)
    t2 = (v3585 + v3577)
    t3 = (v4357 ^ v4353)
    t4 = (v4359 * v4353)
    t5 = (v4370 >> 0x3c)
    t6 = (v4379 >> 0x20)
    t7 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
    t8 = (v4397 ^ v4395)
    t9 = (v4399 * v4395)
   t10 = (v4410 >> 0x3c)
   t11 = (v4419 >> 0x20)
   t12 = (v4421 >> (zext<64>(extract<7:0>(v4412)) & 0x3f))
   t13 = (v4388 ^ v4366)
   t14 = (v4435 * v4353)
   t15 = (v4428 ^ v4406)
   t16 = (v4446 * v4395)
   t17 = (v4442 ^ v4453)
   t18 = (v4464 + v4457)
   t19 = (v4487 ^ v4485)
   t20 = (v4489 * v4485)
   t21 = (v4500 >> 0x3c)
   t22 = (v4509 >> 0x20)
   t23 = (v4511 >> (zext<64>(extract<7:0>(v4502)) & 0x3f))
   t24 = (v4518 ^ v4496)
   t25 = (v4525 * v4485)
   t26 = (v4532 ^ v4453)
   t27 = (v4543 ^ v4536)
   t28 = (v4554 ^ v4552)
   t29 = (v4556 * v4552)
   t30 = (v4567 >> 0x3c)
   t31 = (v4576 >> 0x20)
   t32 = (v4578 >> (zext<64>(extract<7:0>(v4569)) & 0x3f))
   t33 = (v4585 ^ v4563)
   t34 = (v4592 * v4552)
   t35 = (v4599 ^ v4453)
   t36 = (v4610 ^ v4603)
   t37 = (v4612 | v4545)
   t38 = concat(0x0, ((v4728 == 1) ? 0x1 : 0x0))
   t39 = (v4734 ^ v4732)
   t40 = (v4736 * v4732)
   t41 = (v4747 >> 0x3c)
   t42 = (v4756 >> 0x20)
   t43 = zext<?>(v4765)
   t44 = (v4758 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
   t45 = (v4768 ^ v4743)
   t46 = (v4799 * v4732)
   t47 = (v4806 ^ v4453)
   t48 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4831)
   t50 = (v4832 * v4466)
   t51 = (v4882 ^ v4878)
   t52 = (v4884 * v4878)
   t53 = (v4895 >> 0x3c)
   t54 = (v4904 >> 0x20)
   t55 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t56 = (v4913 ^ v4891)
   t57 = (v4931 * v4878)
   t58 = (v4944 ^ v4942)
   t59 = (v4948 * v4942)
   t60 = (v4959 >> 0x3c)
   t61 = (v4968 >> 0x20)
   t62 = (v4970 >> (zext<64>(extract<7:0>(v4961)) & 0x3f))
   t63 = (v4977 ^ v4955)
   t64 = (v4984 * v4942)
   t65 = (v4991 ^ v4938)
   t66 = (v5002 ^ v4995)
   t67 = (v5026 ^ v5024)
   t68 = (v5028 * v5024)
   t69 = (v5039 >> 0x3c)
   t70 = (v5048 >> 0x20)
   t71 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
   t72 = (v5057 ^ v5035)
   t73 = (v5064 * v5024)
   t74 = (v5071 ^ v4938)
   t75 = (v5082 ^ v5075)
   t76 = (v5148 - v4843)
   t77 = (v5175 | v5084)
   t78 = concat(extract<63:8>(v5084), ((v5182 == 1) ? 0x1 : 0x0))
   t79 = (v5188 ^ v5186)
   t80 = (v5192 * v5186)
   t81 = (v5203 >> 0x3c)
   t82 = (v5212 >> 0x20)
   t83 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t84 = (v5221 ^ v5199)
   t85 = (v5245 * v5186)
   t86 = (v5252 ^ v4938)
   t87 = (v5270 ^ v5263)
   t88 = concat(0x0, ((v5277 == 1) ? 0x1 : 0x0))
   t89 = (v5318 ^ v5316)
   t90 = (v5320 * v5316)
   t91 = (v5331 >> 0x3c)
   t92 = (v5340 >> 0x20)
   t93 = (v5342 >> (zext<64>(extract<7:0>(v5333)) & 0x3f))
   t94 = (v5349 ^ v5327)
   t95 = (v5356 * v5316)
   t96 = (v5363 ^ v4938)
   t97 = (v5387 - v5385)
   t98 = (v5397 + v5389)
   t99 = (v5411 ^ v5407)
  t100 = (v5413 * v5407)
  t101 = (v5424 >> 0x3c)
  t102 = (v5433 >> 0x20)
  t103 = (v5435 >> (zext<64>(extract<7:0>(v5426)) & 0x3f))
  t104 = (v5442 ^ v5420)
  t105 = (v5458 ^ v5456)
  t106 = (v5460 * v5456)
  t107 = (v5471 >> 0x3c)
  t108 = (v5480 >> 0x20)
  t109 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
  t110 = (v5449 * v5407)
  t111 = (v5489 ^ v5467)
  t112 = (v5500 * v5456)
  t113 = (v5507 ^ v5496)
  t114 = (v5520 ^ v5518)
  t115 = (v5522 * v5518)
  t116 = (v5533 >> 0x3c)
  t117 = (v5542 >> 0x20)
  t118 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
  t119 = (v5558 ^ v5511)
  t120 = (v5551 ^ v5529)
  t121 = (v5567 * v5518)
  t122 = (v5574 ^ v5496)
  t123 = (v5585 ^ v5578)
  t124 = (v5587 | v5560)
  t125 = (v5603 ^ v5601)
  t126 = (v5605 * v5601)
  t127 = (v5616 >> 0x3c)
  t128 = (v5625 >> 0x20)
  t129 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
  t130 = (v5634 ^ v5612)
  t131 = (v5641 * v5601)
  t132 = (v5648 ^ v5496)
  t133 = (v5659 ^ v5652)
  t134 = (v5691 - v5683)
  t135 = (v5661 | v5594)
  t136 = concat(0x0, ((v5741 == 0) ? 0x1 : 0x0))
  t137 = zext<?>(v5794)
  t138 = (v5831 - v4843)
  t139 = (v5864 + v5872)
  t140 = (v5886 ^ v5882)
  t141 = (v5888 * v5882)
  t142 = (v5899 >> 0x3c)
  t143 = (v5908 >> 0x20)
  t144 = (v5910 >> (zext<64>(extract<7:0>(v5901)) & 0x3f))
  t145 = (v5930 - v5683)
  t146 = (v5917 ^ v5895)
  t147 = (v5948 * v5882)
  t148 = (v5961 ^ v5959)
  t149 = (v5963 * v5959)
  t150 = (v5974 >> 0x3c)
  t151 = (v5983 >> 0x20)
  t152 = (v5985 >> (zext<64>(extract<7:0>(v5976)) & 0x3f))
  t153 = (v5992 ^ v5970)
  t154 = (v5999 * v5959)
  t155 = (v6006 ^ v5955)
  t156 = (v6017 ^ v6010)
  t157 = (v6028 ^ v6026)
  t158 = (v6030 * v6026)
  t159 = (v6041 >> 0x3c)
  t160 = (v6050 >> 0x20)
  t161 = (v6052 >> (zext<64>(extract<7:0>(v6043)) & 0x3f))
  t162 = (v6059 ^ v6037)
  t163 = (v6066 * v6026)
  t164 = (v6073 ^ v5955)
  t165 = (v6084 ^ v6077)
  t166 = (v6086 | v6019)
  t167 = concat(0x0, ((v6128 == 1) ? 0x1 : 0x0))
  t168 = (v6141 ^ v6139)
  t169 = (v6143 * v6139)
  t170 = (v6154 >> 0x3c)
  t171 = (v6163 >> 0x20)
  t172 = (v6165 >> (zext<64>(extract<7:0>(v6156)) & 0x3f))
  t173 = (v6172 ^ v6150)
  t174 = (v6179 * v6139)
  t175 = (v6186 ^ v5955)
  t176 = concat(0x0, ((v6212 == 1) ? 0x1 : 0x0))
  t177 = (v5884 ^ v6218)
  t178 = (v6220 * v6218)
  t179 = (v6231 >> 0x3c)
  t180 = (v6240 >> 0x20)
  t181 = (v6242 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
  t182 = (v6249 ^ v6227)
  t183 = (v6265 * v6218)
  t184 = (v6272 ^ v5955)
  t185 = (v6283 - v5683)
  t186 = (v6317 + v6309)
  t187 = (v6327 + v6329)
  t188 = (v6366 + v6380)
  t189 = (v6513 - v6511)
  t190 = (v6515 - v6504)
  t191 = (v6533 + v6531)
  t192 = (v6553 + v6561)
  t193 = (v6593 - v6595)
  t194 = (v6624 - v6595)
  t195 = (v6631 - v6616)
  t196 = (v6647 + v6639)
  t197 = (v6699 - v6692)
  t198 = (v6709 + v6701)
  t199 = (v6725 + v6719)
  t200 = (v6765 + v6595)
  t201 = (v6790 | v5004)
  t202 = (v6792 | v5084)
  t203 = concat(extract<63:8>(v6773), ((v6825 == 0) ? 0x1 : 0x0))
  t204 = concat(extract<63:8>(v6773), (((v6825 == 0) ? 0x1 : 0x0) | 0x1))
  t205 = concat(extract<63:8>(v6773), ((((v6825 == 0) ? 0x1 : 0x0) | 0x1) & 0x5))
  t206 = zext<?>(v6929)
  t207 = (v6934 * v6801)
  t208 = (v6947 + v6276)
  t209 = (v6955 - v6941)
  t210 = (v6973 + v6971)
  t211 = (v6941 + v6783)
  t212 = (v6991 + v6983)
  t213 = (v7028 - v4843)
  t214 = (v7038 + v7030)
  t215 = (v7030 + v5367)
  t216 = (v7070 + v7062)
  t217 = (v7094 + v7102)
  t218 = (v7128 + v7120)
  t219 = (v7312 + v6829)
  t220 = concat(0x0, (((~(v7380) & ~(v7384)) == 1) ? 0x1 : 0x0))
  t221 = (v7388 ^ v7367)
  t222 = (v7390 + v7399)
  t223 = (v7415 + v7407)
  t224 = (v7427 ^ v7367)
  t225 = (v7436 + v7429)
  t226 = (v7457 ^ v7367)
  t227 = (v7459 + v7399)
  t228 = (v7525 + v7477)
  t229 = (v7425 * v7386)
  t230 = (v7535 * v7386)
  t231 = zext<?>(v8080)
  t232 = zext<?>(v8083)
  t233 = (v8093 * v8084)
  t234 = (v8337 - v8101)
  t235 = (v8353 + v8345)
  t236 = (v8365 + v8101)
  t237 = (v8381 + v8373)
  t238 = (v8167 - v8403)
  t239 = (v8405 * v8413)
  t240 = (v8420 + v8403)
  t241 = (v8465 ^ v7367)
  t242 = (v8474 + v8467)
  t243 = (v8363 + v8499)
  t244 = (v8509 + v8501)
  t245 = (v8538 * v8413)
  t246 = (v8540 + v8499)
  t247 = (v8552 + v8544)
  t248 = (v8554 + v8395)
  t249 = (v6910 + v8582)
  t250 = zext<?>(v8668)
  t251 = zext<?>(v8729)
  t252 = zext<?>(v8820)
  t253 = zext<?>(v8881)
  t254 = zext<?>(v8912)
  t255 = zext<?>(v8943)
  t256 = zext<?>(v9124)
  t257 = zext<?>(v9215)
  t258 = zext<?>(v9276)
  t259 = zext<?>(v9367)
  t260 = (v8588 + v8582)
  t261 = (v9390 & 0xfffffffffffffff0)
  t262 = (v9401 - 0x8)
  t263 = (v9420 + v9418)
  t264 = (v9441 + v9418)
  t265 = (v9422 + 0x140003dc3)
  t266 = (v9470 + v9462)
  t267 = (v9408 - 0x8)
  t268 = (v9482 - 0x48)
  t269 = concat(0x0, (((~(v9521) & ~(v9525)) == 1) ? 0x1 : 0x0))
  t270 = (v9529 ^ v9508)
  t271 = (0xffffffffffffffb8 + v9494)
  t272 = (v9504 - v9538)
  t273 = (v9531 + v9540)
  t274 = (v9556 + v9548)
  t275 = (v9568 ^ v9508)
  t276 = (v9577 + v9570)
  t277 = (v9598 ^ v9508)
  t278 = (v9600 + v9540)
  t279 = (v9666 + v9618)
  t280 = (v9566 * v9527)
  t281 = (v9676 * v9527)
  t282 = zext<?>(v10221)
  t283 = zext<?>(v10224)
  t284 = (v10234 * v10225)
  t285 = (v10478 - v10242)
  t286 = (v10494 + v10486)
  t287 = (v10506 + v10242)
  t288 = (v10522 + v10514)
  t289 = (v10546 * v10554)
  t290 = (v10606 ^ v9508)
  t291 = (v10615 + v10608)
  t292 = (v10504 + v10640)
  t293 = (v10650 + v10642)
  t294 = (v10679 * v10554)
  t295 = (v10681 + v10640)
  t296 = (v10693 + v10685)
  t297 = (v10695 + v10536)
  t298 = (v9496 + 0x48)
  t299 = (v10711 + 0x8)
  t300 = (v10723 - 0x8)
  t301 = (v10725 + 0x8)
  t302 = (0x1c0 + v10800)
  t303 = (v10801 + 0x8)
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
  t388 = extract<63:56>(v3349)
  t389 = extract<55:48>(v3349)
  t390 = extract<47:40>(v3349)
  t391 = extract<39:32>(v3349)
  t392 = extract<31:24>(v3349)
  t393 = extract<23:16>(v3349)
  t394 = extract<15:8>(v3349)
  t395 = extract<63:56>(v3362)
  t396 = extract<55:48>(v3362)
  t397 = extract<47:40>(v3362)
  t398 = extract<39:32>(v3362)
  t399 = extract<31:24>(v3362)
  t400 = extract<23:16>(v3362)
  t401 = extract<15:8>(v3362)
  t402 = extract<63:56>(v3375)
  t403 = extract<55:48>(v3375)
  t404 = extract<47:40>(v3375)
  t405 = extract<39:32>(v3375)
  t406 = extract<31:24>(v3375)
  t407 = extract<23:16>(v3375)
  t408 = extract<15:8>(v3375)
  t409 = extract<63:56>(v3390)
  t410 = extract<55:48>(v3390)
  t411 = extract<47:40>(v3390)
  t412 = extract<39:32>(v3390)
  t413 = extract<31:24>(v3390)
  t414 = extract<23:16>(v3390)
  t415 = extract<15:8>(v3390)
  t416 = extract<63:56>(v3403)
  t417 = extract<55:48>(v3403)
  t418 = extract<47:40>(v3403)
  t419 = extract<39:32>(v3403)
  t420 = extract<31:24>(v3403)
  t421 = extract<23:16>(v3403)
  t422 = extract<15:8>(v3403)
  t423 = extract<63:56>(v3416)
  t424 = extract<55:48>(v3416)
  t425 = extract<47:40>(v3416)
  t426 = extract<39:32>(v3416)
  t427 = extract<31:24>(v3416)
  t428 = extract<23:16>(v3416)
  t429 = extract<15:8>(v3416)
  t430 = extract<63:56>(v4466)
  t431 = extract<55:48>(v4466)
  t432 = extract<47:40>(v4466)
  t433 = extract<39:32>(v4466)
  t434 = extract<31:24>(v4466)
  t435 = extract<23:16>(v4466)
  t436 = extract<15:8>(v4466)
  t437 = extract<31:0>(v4749)
  t438 = (v4810 - v4817)
  t439 = (extract<31:0>(v4829) & extract<31:0>(v4730))
  t440 = extract<63:56>(v5004)
  t441 = extract<55:48>(v5004)
  t442 = extract<47:40>(v5004)
  t443 = extract<39:32>(v5004)
  t444 = extract<31:24>(v5004)
  t445 = extract<23:16>(v5004)
  t446 = extract<15:8>(v5004)
  t447 = extract<63:56>(v5084)
  t448 = extract<55:48>(v5084)
  t449 = extract<47:40>(v5084)
  t450 = extract<39:32>(v5084)
  t451 = extract<31:24>(v5084)
  t452 = extract<23:16>(v5084)
  t453 = extract<15:8>(v5084)
  t454 = extract<63:56>(v4843)
  t455 = extract<55:48>(v4843)
  t456 = extract<47:40>(v4843)
  t457 = extract<39:32>(v4843)
  t458 = extract<31:24>(v4843)
  t459 = extract<23:16>(v4843)
  t460 = extract<15:8>(v4843)
  t461 = extract<63:56>(v5272)
  t462 = extract<55:48>(v5272)
  t463 = extract<47:40>(v5272)
  t464 = extract<39:32>(v5272)
  t465 = extract<31:24>(v5272)
  t466 = extract<23:16>(v5272)
  t467 = extract<15:8>(v5272)
  t468 = extract<63:56>(v5367)
  t469 = extract<55:48>(v5367)
  t470 = extract<47:40>(v5367)
  t471 = extract<39:32>(v5367)
  t472 = extract<31:24>(v5367)
  t473 = extract<23:16>(v5367)
  t474 = extract<15:8>(v5367)
  t475 = extract<63:56>(v5683)
  t476 = extract<55:48>(v5683)
  t477 = extract<47:40>(v5683)
  t478 = extract<39:32>(v5683)
  t479 = extract<31:24>(v5683)
  t480 = extract<23:16>(v5683)
  t481 = extract<15:8>(v5683)
  t482 = (extract<31:0>(v5743) & 0x1)
  t483 = (v6190 - v6197)
  t484 = extract<63:56>(v6331)
  t485 = extract<55:48>(v6331)
  t486 = extract<47:40>(v6331)
  t487 = extract<39:32>(v6331)
  t488 = extract<31:24>(v6331)
  t489 = extract<23:16>(v6331)
  t490 = extract<15:8>(v6331)
  t491 = extract<63:56>(v6390)
  t492 = extract<55:48>(v6390)
  t493 = extract<47:40>(v6390)
  t494 = extract<39:32>(v6390)
  t495 = extract<31:24>(v6390)
  t496 = extract<23:16>(v6390)
  t497 = extract<15:8>(v6390)
  t498 = extract<63:56>(v6481)
  t499 = extract<55:48>(v6481)
  t500 = extract<47:40>(v6481)
  t501 = extract<39:32>(v6481)
  t502 = extract<31:24>(v6481)
  t503 = extract<23:16>(v6481)
  t504 = extract<15:8>(v6481)
  t505 = extract<63:56>(v6829)
  t506 = extract<55:48>(v6829)
  t507 = extract<47:40>(v6829)
  t508 = extract<39:32>(v6829)
  t509 = extract<31:24>(v6829)
  t510 = extract<23:16>(v6829)
  t511 = extract<15:8>(v6829)
  t512 = extract<63:56>(v6842)
  t513 = extract<55:48>(v6842)
  t514 = extract<47:40>(v6842)
  t515 = extract<39:32>(v6842)
  t516 = extract<31:24>(v6842)
  t517 = extract<23:16>(v6842)
  t518 = extract<15:8>(v6842)
  t519 = extract<63:56>(v6565)
  t520 = extract<55:48>(v6565)
  t521 = extract<47:40>(v6565)
  t522 = extract<39:32>(v6565)
  t523 = extract<31:24>(v6565)
  t524 = extract<23:16>(v6565)
  t525 = extract<15:8>(v6565)
  t526 = extract<63:56>(v6757)
  t527 = extract<55:48>(v6757)
  t528 = extract<47:40>(v6757)
  t529 = extract<39:32>(v6757)
  t530 = extract<31:24>(v6757)
  t531 = extract<23:16>(v6757)
  t532 = extract<15:8>(v6757)
  t533 = extract<63:56>(v6733)
  t534 = extract<55:48>(v6733)
  t535 = extract<47:40>(v6733)
  t536 = extract<39:32>(v6733)
  t537 = extract<31:24>(v6733)
  t538 = extract<23:16>(v6733)
  t539 = extract<15:8>(v6733)
  t540 = extract<63:56>(v6773)
  t541 = extract<55:48>(v6773)
  t542 = extract<47:40>(v6773)
  t543 = extract<39:32>(v6773)
  t544 = extract<31:24>(v6773)
  t545 = extract<23:16>(v6773)
  t546 = extract<15:8>(v6773)
  t547 = ((((v6825 == 0) ? 0x1 : 0x0) | 0x1) & 0x5)
  t548 = zext<?>(v6928)
  t549 = extract<63:56>(v7007)
  t550 = extract<55:48>(v7007)
  t551 = extract<47:40>(v7007)
  t552 = extract<39:32>(v7007)
  t553 = extract<31:24>(v7007)
  t554 = extract<23:16>(v7007)
  t555 = extract<15:8>(v7007)
  t556 = extract<63:56>(v7142)
  t557 = extract<55:48>(v7142)
  t558 = extract<47:40>(v7142)
  t559 = extract<39:32>(v7142)
  t560 = extract<31:24>(v7142)
  t561 = extract<23:16>(v7142)
  t562 = extract<15:8>(v7142)
  t563 = extract<63:56>(v7336)
  t564 = extract<55:48>(v7336)
  t565 = extract<47:40>(v7336)
  t566 = extract<39:32>(v7336)
  t567 = extract<31:24>(v7336)
  t568 = extract<23:16>(v7336)
  t569 = extract<15:8>(v7336)
  t570 = (v7367 - v7369)
  t571 = extract<63:56>(v7438)
  t572 = extract<55:48>(v7438)
  t573 = extract<47:40>(v7438)
  t574 = extract<39:32>(v7438)
  t575 = extract<31:24>(v7438)
  t576 = extract<23:16>(v7438)
  t577 = extract<15:8>(v7438)
  t578 = extract<63:56>(v7367)
  t579 = extract<55:48>(v7367)
  t580 = extract<47:40>(v7367)
  t581 = extract<39:32>(v7367)
  t582 = extract<31:24>(v7367)
  t583 = extract<23:16>(v7367)
  t584 = extract<15:8>(v7367)
  t585 = extract<63:56>(v7730)
  t586 = extract<55:48>(v7730)
  t587 = extract<47:40>(v7730)
  t588 = extract<39:32>(v7730)
  t589 = extract<31:24>(v7730)
  t590 = extract<23:16>(v7730)
  t591 = extract<15:8>(v7730)
  t592 = extract<63:56>(v7745)
  t593 = extract<55:48>(v7745)
  t594 = extract<47:40>(v7745)
  t595 = extract<39:32>(v7745)
  t596 = extract<31:24>(v7745)
  t597 = extract<23:16>(v7745)
  t598 = extract<15:8>(v7745)
  t599 = extract<31:0>(v7367)
  t600 = (v8080 & extract<31:0>(v7386))
  t601 = extract<63:56>(v8154)
  t602 = extract<55:48>(v8154)
  t603 = extract<47:40>(v8154)
  t604 = extract<39:32>(v8154)
  t605 = extract<31:24>(v8154)
  t606 = extract<23:16>(v8154)
  t607 = extract<15:8>(v8154)
  t608 = extract<63:56>(v8182)
  t609 = extract<55:48>(v8182)
  t610 = extract<47:40>(v8182)
  t611 = extract<39:32>(v8182)
  t612 = extract<31:24>(v8182)
  t613 = extract<23:16>(v8182)
  t614 = extract<15:8>(v8182)
  t615 = extract<63:56>(v8197)
  t616 = extract<55:48>(v8197)
  t617 = extract<47:40>(v8197)
  t618 = extract<39:32>(v8197)
  t619 = extract<31:24>(v8197)
  t620 = extract<23:16>(v8197)
  t621 = extract<15:8>(v8197)
  t622 = extract<63:56>(v8395)
  t623 = extract<55:48>(v8395)
  t624 = extract<47:40>(v8395)
  t625 = extract<39:32>(v8395)
  t626 = extract<31:24>(v8395)
  t627 = extract<23:16>(v8395)
  t628 = extract<15:8>(v8395)
  t629 = extract<63:56>(v8424)
  t630 = extract<55:48>(v8424)
  t631 = extract<47:40>(v8424)
  t632 = extract<39:32>(v8424)
  t633 = extract<31:24>(v8424)
  t634 = extract<23:16>(v8424)
  t635 = extract<15:8>(v8424)
  t636 = extract<63:56>(v8476)
  t637 = extract<55:48>(v8476)
  t638 = extract<47:40>(v8476)
  t639 = extract<39:32>(v8476)
  t640 = extract<31:24>(v8476)
  t641 = extract<23:16>(v8476)
  t642 = extract<15:8>(v8476)
  t643 = extract<63:56>(v8519)
  t644 = extract<55:48>(v8519)
  t645 = extract<47:40>(v8519)
  t646 = extract<39:32>(v8519)
  t647 = extract<31:24>(v8519)
  t648 = extract<23:16>(v8519)
  t649 = extract<15:8>(v8519)
  t650 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v6900, v6901, v6902, v6903, v6904, v6905, v6906, v6907)
  t651 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t652 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t653 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t654 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v6889, v6890, v6891, v6892, v6893, v6894, v6895, v6896)
  t655 = concat(v6878, v6879, v6880, v6881, v6882, v6883, v6884, v6885, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t656 = concat(v8444, v8445, v8446, v8447, v8448, v8449, v8450, v8451, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t657 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t658 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v6856, v6857, v6858, v6859, v6860, v6861, v6862, v6863)
  t659 = concat(v6845, v6846, v6847, v6848, v6849, v6850, v6851, v6852, v8433, v8434, v8435, v8436, v8437, v8438, v8439, v8440)
  t660 = extract<63:56>(v9422)
  t661 = extract<55:48>(v9422)
  t662 = extract<47:40>(v9422)
  t663 = extract<39:32>(v9422)
  t664 = extract<31:24>(v9422)
  t665 = extract<23:16>(v9422)
  t666 = extract<15:8>(v9422)
  t667 = extract<63:56>(v9443)
  t668 = extract<55:48>(v9443)
  t669 = extract<47:40>(v9443)
  t670 = extract<39:32>(v9443)
  t671 = extract<31:24>(v9443)
  t672 = extract<23:16>(v9443)
  t673 = extract<15:8>(v9443)
  t674 = extract<63:56>(v8578)
  t675 = extract<55:48>(v8578)
  t676 = extract<47:40>(v8578)
  t677 = extract<39:32>(v8578)
  t678 = extract<31:24>(v8578)
  t679 = extract<23:16>(v8578)
  t680 = extract<15:8>(v8578)
  t681 = (v9508 - v9510)
  t682 = extract<63:56>(v9579)
  t683 = extract<55:48>(v9579)
  t684 = extract<47:40>(v9579)
  t685 = extract<39:32>(v9579)
  t686 = extract<31:24>(v9579)
  t687 = extract<23:16>(v9579)
  t688 = extract<15:8>(v9579)
  t689 = extract<63:56>(v9508)
  t690 = extract<55:48>(v9508)
  t691 = extract<47:40>(v9508)
  t692 = extract<39:32>(v9508)
  t693 = extract<31:24>(v9508)
  t694 = extract<23:16>(v9508)
  t695 = extract<15:8>(v9508)
  t696 = extract<63:56>(v9871)
  t697 = extract<55:48>(v9871)
  t698 = extract<47:40>(v9871)
  t699 = extract<39:32>(v9871)
  t700 = extract<31:24>(v9871)
  t701 = extract<23:16>(v9871)
  t702 = extract<15:8>(v9871)
  t703 = extract<63:56>(v9886)
  t704 = extract<55:48>(v9886)
  t705 = extract<47:40>(v9886)
  t706 = extract<39:32>(v9886)
  t707 = extract<31:24>(v9886)
  t708 = extract<23:16>(v9886)
  t709 = extract<15:8>(v9886)
  t710 = extract<31:0>(v9508)
  t711 = (v10221 & extract<31:0>(v9527))
  t712 = extract<63:56>(v10295)
  t713 = extract<55:48>(v10295)
  t714 = extract<47:40>(v10295)
  t715 = extract<39:32>(v10295)
  t716 = extract<31:24>(v10295)
  t717 = extract<23:16>(v10295)
  t718 = extract<15:8>(v10295)
  t719 = extract<63:56>(v10338)
  t720 = extract<55:48>(v10338)
  t721 = extract<47:40>(v10338)
  t722 = extract<39:32>(v10338)
  t723 = extract<31:24>(v10338)
  t724 = extract<23:16>(v10338)
  t725 = extract<15:8>(v10338)
  t726 = extract<63:56>(v10536)
  t727 = extract<55:48>(v10536)
  t728 = extract<47:40>(v10536)
  t729 = extract<39:32>(v10536)
  t730 = extract<31:24>(v10536)
  t731 = extract<23:16>(v10536)
  t732 = extract<15:8>(v10536)
  t733 = extract<63:56>(v10565)
  t734 = extract<55:48>(v10565)
  t735 = extract<47:40>(v10565)
  t736 = extract<39:32>(v10565)
  t737 = extract<31:24>(v10565)
  t738 = extract<23:16>(v10565)
  t739 = extract<15:8>(v10565)
  t740 = extract<63:56>(v10399)
  t741 = extract<55:48>(v10399)
  t742 = extract<47:40>(v10399)
  t743 = extract<39:32>(v10399)
  t744 = extract<31:24>(v10399)
  t745 = extract<23:16>(v10399)
  t746 = extract<15:8>(v10399)
  t747 = extract<63:56>(v10617)
  t748 = extract<55:48>(v10617)
  t749 = extract<47:40>(v10617)
  t750 = extract<39:32>(v10617)
  t751 = extract<31:24>(v10617)
  t752 = extract<23:16>(v10617)
  t753 = extract<15:8>(v10617)
  t754 = extract<63:56>(v10660)
  t755 = extract<55:48>(v10660)
  t756 = extract<47:40>(v10660)
  t757 = extract<39:32>(v10660)
  t758 = extract<31:24>(v10660)
  t759 = extract<23:16>(v10660)
  t760 = extract<15:8>(v10660)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a54335: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e051ae: mov rbp, rsp
    rbp = v2770;

    // 0x140e051b8: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x140e051c0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140e051cf: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140e0520c: mov r10, rcx
    r10 = v2841;

    // 0x140e0520f: mov r11, rcx
    r11 = v2841;

    // 0x140e05212: xor r10, r8
    r10 = v2843;

    // 0x140e05219: mov rcx, r10
    rcx = v2856;

    // 0x140e05220: mov rsi, r10
    rsi = v2856;

    // 0x140e05241: mov r10, r11
    r10 = v2847;

    // 0x140e05244: mov r14, r11
    r14 = v2847;

    // 0x140e05247: xor r10, r8
    r10 = v2912;

    // 0x140e0524e: mov rcx, r10
    rcx = v2925;

    // 0x140e05255: mov r11, r10
    r11 = v2925;

    // 0x140e05285: mov r8, r14
    r8 = v2916;

    // 0x140e0528c: xor r8, rsi
    r8 = v2991;

    // 0x140e05293: mov rcx, r8
    rcx = v3013;

    // 0x140e0529a: mov r10, r8
    r10 = v3013;

    // 0x140e052db: mov r8, r14
    r8 = v2916;

    // 0x140e052de: xor r8, rsi
    r8 = v3101;

    // 0x140e052e5: mov rcx, r8
    rcx = v3112;

    // 0x140e052ec: mov r10, r8
    r10 = v3112;

    // 0x140e0531f: imul rdx, rsi
    rdx = v2893;

    // 0x140e05323: mov r11, rsi
    r11 = v3182;

    // 0x140e0534b: mov r8, rsi
    r8 = v3231;

    // 0x140e05384: imul rax, rcx
    rax = v3280;

    // 0x140e0538b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e05396: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e053a2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e053ae: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140e053bd: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140e053c5: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140e053d1: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140e053dd: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140e05418: mov rax, rsi
    rax = v3455;

    // 0x140e0541b: mov r13, rsi
    r13 = v3455;

    // 0x140e0542e: mov rax, rdx
    rax = v3388;

    // 0x140e05437: mov rsi, rax
    rsi = v3487;

    // 0x140e05447: imul rdi, r11
    rdi = v3477;

    // 0x140e0544b: mov r14, r11
    r14 = v3193;

    // 0x140e05465: sub rcx, rax
    rcx = v3542;

    // 0x140e05482: sub r10, rcx
    r10 = t1;

    // 0x140e0548f: add r11, r10
    r11 = t2;

    // 0x140e054a7: add r10, r11
    r10 = v3597;

    // 0x140e054aa: add rax, r15
    rax = v3262;

    // 0x140e054c9: mov rdi, r9
    rdi = v2807;

    // 0x140e05503: mov r10, r13
    r10 = v3465;

    // 0x140e05506: mov rbx, r13
    rbx = v3465;

    // 0x140e0551d: mov rcx, rsi
    rcx = v3503;

    // 0x140e05534: mov r13, r14
    r13 = v3519;

    // 0x140e05537: imul r11, r14
    r11 = v3760;

    // 0x140e0553e: mov r10, qword ptr [rbp - 0x28]
    r10 = v3231;

    // 0x140e0554a: mov rdx, r12
    rdx = v3673;

    // 0x140e05550: sub rdx, rsi
    rdx = v3832;

    // 0x140e0556e: mov r14, rdi
    r14 = v3671;

    // 0x140e055a9: mov r11, rbx
    r11 = v3737;

    // 0x140e055cc: imul rbx, r13
    rbx = v3950;

    // 0x140e055e0: mov r15, qword ptr [rbp - 0x88]
    r15 = v2792;

    // 0x140e055e7: mov rdx, r15
    rdx = v3997;

    // 0x140e055f7: mov rdi, r10
    rdi = v3813;

    // 0x140e055fe: sub rdx, r11
    rdx = v4011;

    // 0x140e0560e: mov r10, rcx
    r10 = v4035;

    // 0x140e05628: imul r9, r13
    r9 = v3700;

    // 0x140e0562f: imul rax, qword ptr [rbp - 0x10]
    rax = v4078;

    // 0x140e0564b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3465;

    // 0x140e0565f: imul rcx, r13
    rcx = v4138;

    // 0x140e05663: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3503;

    // 0x140e05695: add r11, rcx
    r11 = v4195;

    // 0x140e0569c: add rcx, rdx
    rcx = v4195;

    // 0x140e056a3: sub rax, rdx
    rax = v4187;

    // 0x140e056f1: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3212;

    // 0x140e056f9: add rcx, rdx
    rcx = v4320;

    // 0x140e0570a: mov r13, qword ptr [rbp - 0x38]
    r13 = v3403;

    // 0x140e0570e: mov rsi, r13
    rsi = v4355;

    // 0x140e05711: xor rsi, rdi
    rsi = t3;

    // 0x140e05714: imul rsi, rdi
    rsi = t4;

    // 0x140e05718: mov rcx, rsi
    rcx = v4366;

    // 0x140e0571b: shr rcx, 0x3c
    rcx = t5;

    // 0x140e0571f: mov rax, rsi
    rax = v4366;

    // 0x140e05722: shr rax, 0x20
    rax = t6;

    // 0x140e05726: shr rax, cl
    rax = t7;

    // 0x140e05733: mov r8, r13
    r8 = v4355;

    // 0x140e05736: xor r8, r9
    r8 = t8;

    // 0x140e05739: imul r8, r9
    r8 = t9;

    // 0x140e0573d: mov rcx, r8
    rcx = v4406;

    // 0x140e05740: shr rcx, 0x3c
    rcx = t10;

    // 0x140e05744: mov rdx, r8
    rdx = v4406;

    // 0x140e05747: shr rdx, 0x20
    rdx = t11;

    // 0x140e0574b: shr rdx, cl
    rdx = t12;

    // 0x140e0574e: xor rax, rsi
    rax = t13;

    // 0x140e05751: imul rax, rdi
    rax = t14;

    // 0x140e05755: xor rdx, r8
    rdx = t15;

    // 0x140e05758: imul rdx, r9
    rdx = t16;

    // 0x140e0575c: xor rax, rdx
    rax = t17;

    // 0x140e05769: add rcx, rax
    rcx = t18;

    // 0x140e0577a: mov rsi, r13
    rsi = v4355;

    // 0x140e0577d: xor rsi, rax
    rsi = t19;

    // 0x140e05780: imul rsi, rax
    rsi = t20;

    // 0x140e05784: mov rcx, rsi
    rcx = v4496;

    // 0x140e05787: shr rcx, 0x3c
    rcx = t21;

    // 0x140e0578b: mov rdi, rsi
    rdi = v4496;

    // 0x140e0578e: shr rdi, 0x20
    rdi = t22;

    // 0x140e05792: shr rdi, cl
    rdi = t23;

    // 0x140e05795: xor rdi, rsi
    rdi = t24;

    // 0x140e05798: imul rdi, rax
    rdi = t25;

    // 0x140e0579c: xor rdi, rdx
    rdi = t26;

    // 0x140e057a9: xor r9, rdi
    r9 = t27;

    // 0x140e057b6: mov rsi, r13
    rsi = v4355;

    // 0x140e057b9: xor rsi, rax
    rsi = t28;

    // 0x140e057bc: imul rsi, rax
    rsi = t29;

    // 0x140e057c0: mov rcx, rsi
    rcx = v4563;

    // 0x140e057c3: shr rcx, 0x3c
    rcx = t30;

    // 0x140e057c7: mov rdi, rsi
    rdi = v4563;

    // 0x140e057ca: shr rdi, 0x20
    rdi = t31;

    // 0x140e057ce: shr rdi, cl
    rdi = t32;

    // 0x140e057d1: xor rdi, rsi
    rdi = t33;

    // 0x140e057d4: imul rdi, rax
    rdi = t34;

    // 0x140e057d8: xor rdi, rdx
    rdi = t35;

    // 0x140e057e5: xor rcx, rdi
    rcx = t36;

    // 0x140e057e8: mov rax, rbx
    rax = v4328;

    // 0x140e057eb: mov r15, qword ptr [rbp - 0x68]
    r15 = v3850;

    // 0x140e057f3: mov r12, qword ptr [rbp - 0x60]
    r12 = v3910;

    // 0x140e05810: add r12, rsi
    r12 = v4635;

    // 0x140e05813: mov r8, r10
    r8 = v4043;

    // 0x140e0581a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4055;

    // 0x140e05825: add rdi, rsi
    rdi = v4635;

    // 0x140e05837: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4255;

    // 0x140e05845: or rcx, r9
    rcx = t37;

    // 0x140e05848: sete sil
    rsi = t38;

    // 0x140e05856: mov r9, r13
    r9 = v4355;

    // 0x140e05859: xor r9, r10
    r9 = t39;

    // 0x140e0585c: imul r9, r10
    r9 = t40;

    // 0x140e05860: mov rax, r9
    rax = v4743;

    // 0x140e05863: shr rax, 0x3c
    rax = t41;

    // 0x140e05867: mov r13, r9
    r13 = v4743;

    // 0x140e0586a: shr r13, 0x20
    r13 = t42;

    // 0x140e0586e: mov ecx, eax
    rcx = t43;

    // 0x140e05870: shr r13, cl
    r13 = t44;

    // 0x140e05873: mov rax, qword ptr [rbp - 0x18]
    rax = v4195;

    // 0x140e0587f: xor r13, r9
    r13 = t45;

    // 0x140e05882: imul r13, r10
    r13 = t46;

    // 0x140e05886: xor r13, rdx
    r13 = t47;

    // 0x140e0589b: sete cl
    rcx = t48;

    // 0x140e0589e: and ecx, esi
    rcx = t49;

    // 0x140e058a0: imul rcx, qword ptr [rbp - 0x20]
    rcx = t50;

    // 0x140e058a5: mov r9, rcx
    r9 = v4839;

    // 0x140e058d7: mov r8, qword ptr [rbp - 0x80]
    r8 = v3390;

    // 0x140e058db: mov rdi, r8
    rdi = v4880;

    // 0x140e058de: xor rdi, rax
    rdi = t51;

    // 0x140e058e1: imul rdi, rax
    rdi = t52;

    // 0x140e058e5: mov rcx, rdi
    rcx = v4891;

    // 0x140e058e8: shr rcx, 0x3c
    rcx = t53;

    // 0x140e058ec: mov rdx, rdi
    rdx = v4891;

    // 0x140e058ef: shr rdx, 0x20
    rdx = t54;

    // 0x140e058f3: shr rdx, cl
    rdx = t55;

    // 0x140e05900: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4098;

    // 0x140e05907: xor rdx, rdi
    rdx = t56;

    // 0x140e0590a: imul rdx, rax
    rdx = t57;

    // 0x140e05918: mov rsi, r8
    rsi = v4880;

    // 0x140e0591b: mov rbx, r8
    rbx = v4880;

    // 0x140e0591e: xor rsi, rax
    rsi = t58;

    // 0x140e05921: imul rsi, rax
    rsi = t59;

    // 0x140e05925: mov rcx, rsi
    rcx = v4955;

    // 0x140e05928: shr rcx, 0x3c
    rcx = t60;

    // 0x140e0592c: mov rdi, rsi
    rdi = v4955;

    // 0x140e0592f: shr rdi, 0x20
    rdi = t61;

    // 0x140e05933: shr rdi, cl
    rdi = t62;

    // 0x140e05936: xor rdi, rsi
    rdi = t63;

    // 0x140e05939: imul rdi, rax
    rdi = t64;

    // 0x140e0593d: xor rdi, rdx
    rdi = t65;

    // 0x140e0594a: xor rax, rdi
    rax = t66;

    // 0x140e0594d: mov r8, rax
    r8 = v5004;

    // 0x140e0595e: mov rsi, rbx
    rsi = v4946;

    // 0x140e05961: xor rsi, rax
    rsi = t67;

    // 0x140e05964: imul rsi, rax
    rsi = t68;

    // 0x140e05968: mov rcx, rsi
    rcx = v5035;

    // 0x140e0596b: shr rcx, 0x3c
    rcx = t69;

    // 0x140e0596f: mov rdi, rsi
    rdi = v5035;

    // 0x140e05972: shr rdi, 0x20
    rdi = t70;

    // 0x140e05976: shr rdi, cl
    rdi = t71;

    // 0x140e05979: xor rdi, rsi
    rdi = t72;

    // 0x140e0597c: imul rdi, rax
    rdi = t73;

    // 0x140e05980: xor rdi, rdx
    rdi = t74;

    // 0x140e0598d: xor rsi, rdi
    rsi = t75;

    // 0x140e059a0: mov r12, r14
    r12 = v3871;

    // 0x140e059bb: mov r10, r9
    r10 = v4843;

    // 0x140e059c2: sub rax, r9
    rax = t76;

    // 0x140e059c9: mov rcx, r8
    rcx = v5011;

    // 0x140e059cc: or rcx, rsi
    rcx = t77;

    // 0x140e059cf: sete sil
    rsi = t78;

    // 0x140e059dd: mov r8, rbx
    r8 = v4946;

    // 0x140e059e0: mov r13, rbx
    r13 = v4946;

    // 0x140e059e3: xor r8, rdi
    r8 = t79;

    // 0x140e059e6: imul r8, rdi
    r8 = t80;

    // 0x140e059ea: mov rcx, r8
    rcx = v5199;

    // 0x140e059ed: shr rcx, 0x3c
    rcx = t81;

    // 0x140e059f1: mov r9, r8
    r9 = v5199;

    // 0x140e059f4: shr r9, 0x20
    r9 = t82;

    // 0x140e059f8: shr r9, cl
    r9 = t83;

    // 0x140e059fb: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4226;

    // 0x140e059ff: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4334;

    // 0x140e05a03: mov r14, qword ptr [rbp - 0x10]
    r14 = v4701;

    // 0x140e05a0b: xor r9, r8
    r9 = t84;

    // 0x140e05a0e: imul r9, rdi
    r9 = t85;

    // 0x140e05a15: xor r9, rdx
    r9 = t86;

    // 0x140e05a22: xor rcx, r9
    rcx = t87;

    // 0x140e05a2e: sete sil
    rsi = t88;

    // 0x140e05a38: mov r15, rsi
    r15 = v5296;

    // 0x140e05a4c: mov rdi, r13
    rdi = v5190;

    // 0x140e05a4f: xor rdi, rsi
    rdi = t89;

    // 0x140e05a52: imul rdi, rsi
    rdi = t90;

    // 0x140e05a56: mov rcx, rdi
    rcx = v5327;

    // 0x140e05a59: shr rcx, 0x3c
    rcx = t91;

    // 0x140e05a5d: mov r8, rdi
    r8 = v5327;

    // 0x140e05a60: shr r8, 0x20
    r8 = t92;

    // 0x140e05a64: shr r8, cl
    r8 = t93;

    // 0x140e05a67: xor r8, rdi
    r8 = t94;

    // 0x140e05a6a: imul r8, rsi
    r8 = t95;

    // 0x140e05a6e: xor r8, rdx
    r8 = t96;

    // 0x140e05a75: lea r13, [r10 + rax]
    r13 = v5150;

    // 0x140e05a79: mov rcx, r8
    rcx = v5367;

    // 0x140e05a7c: sub rcx, r13
    rcx = t97;

    // 0x140e05a89: add r11, rcx
    r11 = t98;

    // 0x140e05a96: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3375;

    // 0x140e05a9d: mov rdi, r8
    rdi = v5409;

    // 0x140e05aa0: xor rdi, rsi
    rdi = t99;

    // 0x140e05aa3: imul rdi, rsi
    rdi = t100;

    // 0x140e05aa7: mov rcx, rdi
    rcx = v5420;

    // 0x140e05aaa: shr rcx, 0x3c
    rcx = t101;

    // 0x140e05aae: mov rdx, rdi
    rdx = v5420;

    // 0x140e05ab1: shr rdx, 0x20
    rdx = t102;

    // 0x140e05ab5: shr rdx, cl
    rdx = t103;

    // 0x140e05ab8: xor rdx, rdi
    rdx = t104;

    // 0x140e05ac5: mov rbx, r8
    rbx = v5409;

    // 0x140e05ac8: xor rbx, r9
    rbx = t105;

    // 0x140e05acb: imul rbx, r9
    rbx = t106;

    // 0x140e05acf: mov rcx, rbx
    rcx = v5467;

    // 0x140e05ad2: shr rcx, 0x3c
    rcx = t107;

    // 0x140e05ad6: mov rdi, rbx
    rdi = v5467;

    // 0x140e05ad9: shr rdi, 0x20
    rdi = t108;

    // 0x140e05add: shr rdi, cl
    rdi = t109;

    // 0x140e05ae0: imul rdx, rsi
    rdx = t110;

    // 0x140e05ae4: xor rdi, rbx
    rdi = t111;

    // 0x140e05ae7: imul rdi, r9
    rdi = t112;

    // 0x140e05aeb: xor rdi, rdx
    rdi = t113;

    // 0x140e05af8: mov r9, r8
    r9 = v5409;

    // 0x140e05afb: xor r9, rsi
    r9 = t114;

    // 0x140e05afe: imul r9, rsi
    r9 = t115;

    // 0x140e05b02: mov rcx, r9
    rcx = v5529;

    // 0x140e05b05: shr rcx, 0x3c
    rcx = t116;

    // 0x140e05b09: mov rbx, r9
    rbx = v5529;

    // 0x140e05b0c: shr rbx, 0x20
    rbx = t117;

    // 0x140e05b10: shr rbx, cl
    rbx = t118;

    // 0x140e05b1d: xor rcx, rdi
    rcx = t119;

    // 0x140e05b20: xor rbx, r9
    rbx = t120;

    // 0x140e05b23: imul rbx, rsi
    rbx = t121;

    // 0x140e05b27: xor rbx, rdx
    rbx = t122;

    // 0x140e05b34: xor rsi, rbx
    rsi = t123;

    // 0x140e05b37: or rsi, rcx
    rsi = t124;

    // 0x140e05b44: mov r9, r8
    r9 = v5409;

    // 0x140e05b47: xor r9, rdi
    r9 = t125;

    // 0x140e05b4a: imul r9, rdi
    r9 = t126;

    // 0x140e05b4e: mov rcx, r9
    rcx = v5612;

    // 0x140e05b51: shr rcx, 0x3c
    rcx = t127;

    // 0x140e05b55: mov rbx, r9
    rbx = v5612;

    // 0x140e05b58: shr rbx, 0x20
    rbx = t128;

    // 0x140e05b5c: shr rbx, cl
    rbx = t129;

    // 0x140e05b5f: xor rbx, r9
    rbx = t130;

    // 0x140e05b62: imul rbx, rdi
    rbx = t131;

    // 0x140e05b66: xor rbx, rdx
    rbx = t132;

    // 0x140e05b73: xor rcx, rbx
    rcx = t133;

    // 0x140e05b7a: mov r8, qword ptr [rbp - 0x28]
    r8 = v3231;

    // 0x140e05b84: add r13, r11
    r13 = v5385;

    // 0x140e05b91: sub r12, r13
    r12 = t134;

    // 0x140e05bac: or rcx, rsi
    rcx = t135;

    // 0x140e05baf: setne r9b
    r9 = t136;

    // 0x140e05bc6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2916;

    // 0x140e05bca: xor rsi, rdx
    rsi = v5754;

    // 0x140e05bd1: mov rcx, rsi
    rcx = v5765;

    // 0x140e05bd8: mov r10, rsi
    r10 = v5765;

    // 0x140e05be2: and r9d, dword ptr [rbp - 0x98]
    r9 = t137;

    // 0x140e05bfb: add r11, rax
    r11 = v5171;

    // 0x140e05bfe: sub r10, qword ptr [rbp - 0x18]
    r10 = t138;

    // 0x140e05c02: mov r15, r10
    r15 = v5846;

    // 0x140e05c05: sub r15, r11
    r15 = v5854;

    // 0x140e05c08: sub r15, r12
    r15 = v5856;

    // 0x140e05c15: add r15, rax
    r15 = t139;

    // 0x140e05c22: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3390;

    // 0x140e05c26: mov rbx, rsi
    rbx = v5884;

    // 0x140e05c29: xor rbx, rdx
    rbx = t140;

    // 0x140e05c2c: imul rbx, rdx
    rbx = t141;

    // 0x140e05c30: mov rcx, rbx
    rcx = v5895;

    // 0x140e05c33: shr rcx, 0x3c
    rcx = t142;

    // 0x140e05c37: mov rax, rbx
    rax = v5895;

    // 0x140e05c3a: shr rax, 0x20
    rax = t143;

    // 0x140e05c3e: shr rax, cl
    rax = t144;

    // 0x140e05c53: sub rdi, r13
    rdi = t145;

    // 0x140e05c56: sub rdi, r9
    rdi = v5932;

    // 0x140e05c59: xor rax, rbx
    rax = t146;

    // 0x140e05c5c: imul rax, rdx
    rax = t147;

    // 0x140e05c6a: mov rbx, rsi
    rbx = v5884;

    // 0x140e05c6d: xor rbx, rdx
    rbx = t148;

    // 0x140e05c70: imul rbx, rdx
    rbx = t149;

    // 0x140e05c74: mov rcx, rbx
    rcx = v5970;

    // 0x140e05c77: shr rcx, 0x3c
    rcx = t150;

    // 0x140e05c7b: mov r14, rbx
    r14 = v5970;

    // 0x140e05c7e: shr r14, 0x20
    r14 = t151;

    // 0x140e05c82: shr r14, cl
    r14 = t152;

    // 0x140e05c85: xor r14, rbx
    r14 = t153;

    // 0x140e05c88: imul r14, rdx
    r14 = t154;

    // 0x140e05c8c: xor r14, rax
    r14 = t155;

    // 0x140e05c99: xor rdx, r14
    rdx = t156;

    // 0x140e05ca6: mov r14, rsi
    r14 = v5884;

    // 0x140e05ca9: xor r14, rbx
    r14 = t157;

    // 0x140e05cac: imul r14, rbx
    r14 = t158;

    // 0x140e05cb0: mov rcx, r14
    rcx = v6037;

    // 0x140e05cb3: shr rcx, 0x3c
    rcx = t159;

    // 0x140e05cb7: mov r13, r14
    r13 = v6037;

    // 0x140e05cba: shr r13, 0x20
    r13 = t160;

    // 0x140e05cbe: shr r13, cl
    r13 = t161;

    // 0x140e05cc1: xor r13, r14
    r13 = t162;

    // 0x140e05cc4: imul r13, rbx
    r13 = t163;

    // 0x140e05cc8: xor r13, rax
    r13 = t164;

    // 0x140e05cd5: xor rcx, r13
    rcx = t165;

    // 0x140e05cd8: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3871;

    // 0x140e05ce2: mov r8, qword ptr [rbp - 0x30]
    r8 = v3212;

    // 0x140e05cf4: or rcx, rdx
    rcx = t166;

    // 0x140e05cf7: sete bl
    rbx = t167;

    // 0x140e05d07: mov r13, rsi
    r13 = v5884;

    // 0x140e05d0a: xor r13, rdx
    r13 = t168;

    // 0x140e05d0d: imul r13, rdx
    r13 = t169;

    // 0x140e05d11: mov rcx, r13
    rcx = v6150;

    // 0x140e05d14: shr rcx, 0x3c
    rcx = t170;

    // 0x140e05d18: mov r14, r13
    r14 = v6150;

    // 0x140e05d1b: shr r14, 0x20
    r14 = t171;

    // 0x140e05d1f: shr r14, cl
    r14 = t172;

    // 0x140e05d22: xor r14, r13
    r14 = t173;

    // 0x140e05d25: imul r14, rdx
    r14 = t174;

    // 0x140e05d29: xor r14, rax
    r14 = t175;

    // 0x140e05d3b: sete dl
    rdx = t176;

    // 0x140e05d3e: mov r13, rdx
    r13 = v6214;

    // 0x140e05d4b: xor rsi, r14
    rsi = t177;

    // 0x140e05d4e: imul rsi, r14
    rsi = t178;

    // 0x140e05d52: mov rcx, rsi
    rcx = v6227;

    // 0x140e05d55: shr rcx, 0x3c
    rcx = t179;

    // 0x140e05d59: mov r8, rsi
    r8 = v6227;

    // 0x140e05d5c: shr r8, 0x20
    r8 = t180;

    // 0x140e05d60: shr r8, cl
    r8 = t181;

    // 0x140e05d69: xor r8, rsi
    r8 = t182;

    // 0x140e05d6c: imul r8, r14
    r8 = t183;

    // 0x140e05d70: xor r8, rax
    r8 = t184;

    // 0x140e05d73: mov rax, r8
    rax = v6276;

    // 0x140e05d76: sub rax, qword ptr [rbp - 0xd0]
    rax = t185;

    // 0x140e05d7d: sub rax, r12
    rax = v6285;

    // 0x140e05d80: sub rax, r15
    rax = v6293;

    // 0x140e05d83: sub rax, rdi
    rax = v6301;

    // 0x140e05d90: add rcx, rax
    rcx = t186;

    // 0x140e05d93: mov rax, qword ptr [rbp - 0xc0]
    rax = v3336;

    // 0x140e05d9a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4843;

    // 0x140e05d9e: add rax, rdx
    rax = t187;

    // 0x140e05da5: add r11, rax
    r11 = v6331;

    // 0x140e05da8: add r11, r9
    r11 = v6350;

    // 0x140e05dab: add r11, rdi
    r11 = v6358;

    // 0x140e05db2: mov r9, r13
    r9 = v6258;

    // 0x140e05dbf: add r11, rax
    r11 = t188;

    // 0x140e05dc2: add r11, rcx
    r11 = v6382;

    // 0x140e05dc9: mov rax, qword ptr [rbp - 0x90]
    rax = v3349;

    // 0x140e05dd0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3431;

    // 0x140e05dd7: sub rax, rdx
    rax = v6409;

    // 0x140e05de6: mov r14, rdi
    r14 = v6432;

    // 0x140e05de9: mov r15, qword ptr [rbp - 0x28]
    r15 = v6106;

    // 0x140e05ded: or r14, r15
    r14 = v6439;

    // 0x140e05df0: or r14, r13
    r14 = v6443;

    // 0x140e05df7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5802;

    // 0x140e05dfb: or r14, rsi
    r14 = v6450;

    // 0x140e05dfe: imul rax, r14
    rax = v6413;

    // 0x140e05e02: add rax, rdx
    rax = v6477;

    // 0x140e05e16: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3871;

    // 0x140e05e20: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x140e05e27: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3362;

    // 0x140e05e2e: sub rcx, rdx
    rcx = t189;

    // 0x140e05e31: sub rcx, rax
    rcx = t190;

    // 0x140e05e34: mov rbx, rcx
    rbx = v6523;

    // 0x140e05e41: add rcx, rbx
    rcx = t191;

    // 0x140e05e54: imul rcx, r14
    rcx = v6535;

    // 0x140e05e58: add rbx, rcx
    rbx = t192;

    // 0x140e05e5b: mov rax, qword ptr [rbp - 0x108]
    rax = v2794;

    // 0x140e05e76: mov rax, qword ptr [rbp - 0x100]
    rax = v3416;

    // 0x140e05e7d: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3375;

    // 0x140e05e84: sub rax, r13
    rax = t193;

    // 0x140e05e87: or rdi, rsi
    rdi = v6432;

    // 0x140e05e8a: imul r12, rdi
    r12 = v6585;

    // 0x140e05e8e: imul rdi, rax
    rdi = v6597;

    // 0x140e05e92: mov rdx, rax
    rdx = v6597;

    // 0x140e05ea2: sub rcx, r13
    rcx = t194;

    // 0x140e05ea5: sub rcx, rdi
    rcx = t195;

    // 0x140e05eb2: add rax, rcx
    rax = t196;

    // 0x140e05eb5: mov rsi, r9
    rsi = v6378;

    // 0x140e05eb8: or rsi, r15
    rsi = v6441;

    // 0x140e05ebb: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4055;

    // 0x140e05edb: mov rcx, r11
    rcx = v6502;

    // 0x140e05ee1: mov r11, qword ptr [rbp - 0x80]
    r11 = v3390;

    // 0x140e05ee5: sub r11, rdx
    r11 = t197;

    // 0x140e05ef2: add r15, r11
    r15 = t198;

    // 0x140e05ef5: imul r15, r14
    r15 = v6711;

    // 0x140e05f06: add r14, r15
    r14 = t199;

    // 0x140e05f0d: add r12, r9
    r12 = v6676;

    // 0x140e05f10: add rsi, r13
    rsi = v6595;

    // 0x140e05f13: add rax, rdi
    rax = v6616;

    // 0x140e05f16: add rax, r13
    rax = t200;

    // 0x140e05f26: mov r11, qword ptr [rbp - 0x40]
    r11 = v5272;

    // 0x140e05f2a: or r11, qword ptr [rbp - 0x50]
    r11 = t201;

    // 0x140e05f45: or r11, qword ptr [rbp - 0x20]
    r11 = t202;

    // 0x140e05f49: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2673;

    // 0x140e05f50: mov r11, qword ptr [rbp - 0x78]
    r11 = v6390;

    // 0x140e05f57: mov r13, qword ptr [rbp - 0x90]
    r13 = v6481;

    // 0x140e05f82: mov r12, r15
    r12 = v6827;

    // 0x140e05f85: setne al
    rax = t203;

    // 0x140e05f88: or al, r9b
    rax = t204;

    // 0x140e05f8b: and al, cl
    rax = t205;

    // 0x140e05f8d: movzx eax, al
    rax = t206;

    // 0x140e05f90: mov r14, qword ptr [rbp - 0x10]
    r14 = v5802;

    // 0x140e05f94: or eax, r14d
    rax = t206;

    // 0x140e05f97: imul rax, rdx
    rax = t207;

    // 0x140e05f9b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3336;

    // 0x140e05fa5: add rcx, r8
    rcx = t208;

    // 0x140e05fa8: sub rcx, rax
    rcx = t209;

    // 0x140e05fab: mov rdx, rcx
    rdx = v6963;

    // 0x140e05fb8: add rcx, rdx
    rcx = t210;

    // 0x140e05fbb: add rax, rdi
    rax = t211;

    // 0x140e05fc8: add rdx, rax
    rdx = t212;

    // 0x140e05fcb: mov r9, qword ptr [rbp - 0x70]
    r9 = v6258;

    // 0x140e05fd3: add rdx, rcx
    rdx = v6993;

    // 0x140e05fdd: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2792;

    // 0x140e05fe4: mov rcx, rbx
    rcx = v7026;

    // 0x140e05fe7: sub rcx, qword ptr [rbp - 0x18]
    rcx = t213;

    // 0x140e05ff5: add rax, rcx
    rax = t214;

    // 0x140e05ff8: add rcx, qword ptr [rbp - 0x48]
    rcx = t215;

    // 0x140e05ffc: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5130;

    // 0x140e06004: sub rcx, rax
    rcx = v7048;

    // 0x140e06011: add rdx, rcx
    rdx = t216;

    // 0x140e06014: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5296;

    // 0x140e0601f: sub r10, rax
    r10 = v5846;

    // 0x140e06022: sub r10, rdx
    r10 = v7086;

    // 0x140e0602f: add r10, rcx
    r10 = t217;

    // 0x140e06032: add rax, qword ptr [rbp - 0x30]
    rax = v6331;

    // 0x140e06036: add rax, rdx
    rax = v7112;

    // 0x140e06043: add rcx, rax
    rcx = t218;

    // 0x140e0604a: add rcx, r10
    rcx = v7130;

    // 0x140e06054: mov rcx, rdi
    rcx = v7080;

    // 0x140e06057: or rcx, rsi
    rcx = v7056;

    // 0x140e06087: add rcx, rdi
    rcx = v7190;

    // 0x140e06092: sub rdi, rcx
    rdi = v7186;

    // 0x140e06095: mov rdx, rdi
    rdx = v7204;

    // 0x140e0609c: sub rdi, rdx
    rdi = v7204;

    // 0x140e060a9: add rsi, rdi
    rsi = v7226;

    // 0x140e060b1: sub rdi, rsi
    rdi = v7218;

    // 0x140e060be: add rdi, r8
    rdi = v7248;

    // 0x140e060cc: add rax, rbx
    rax = v7026;

    // 0x140e060cf: add rax, rcx
    rax = v7270;

    // 0x140e060d2: add rax, rdx
    rax = v7278;

    // 0x140e060d5: add rax, rsi
    rax = v7286;

    // 0x140e060d8: add rax, rdi
    rax = v7294;

    // 0x140e060e8: add rcx, r11
    rcx = t219;

    // 0x140e060f2: pop rbp
    rbp = v2057;

    // 0x140216fbf: mov rbp, rsp
    rbp = v7341;

    // 0x140216fc6: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140216fce: mov r15, qword ptr [r12 + 0xf0]
    r15 = v6749;

    // 0x140216fd6: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v7142;

    // 0x140216fed: seta dil
    rdi = t220;

    // 0x140216ffb: xor rcx, rdx
    rcx = t221;

    // 0x140217005: add rcx, rax
    rcx = t222;

    // 0x140217012: add rsi, rcx
    rsi = t223;

    // 0x140217015: mov r9, rsi
    r9 = v7417;

    // 0x140217022: xor rcx, rdx
    rcx = t224;

    // 0x14021702f: add rsi, rcx
    rsi = t225;

    // 0x140217040: xor rsi, rdx
    rsi = t226;

    // 0x140217047: add rsi, rax
    rsi = t227;

    // 0x140217054: mov r11, r15
    r11 = v7365;

    // 0x140217057: xor r11, r8
    r11 = v7485;

    // 0x14021705e: mov rcx, r11
    rcx = v7496;

    // 0x140217065: mov rax, r11
    rax = v7496;

    // 0x140217079: add rcx, rsi
    rcx = t228;

    // 0x14021707c: mov r10, rcx
    r10 = v7527;

    // 0x140217090: mov r8, r15
    r8 = v7365;

    // 0x140217093: xor r8, rsi
    r8 = v7548;

    // 0x14021709a: mov rcx, r8
    rcx = v7559;

    // 0x1402170a1: mov r11, r8
    r11 = v7559;

    // 0x1402170a8: shr r11, cl
    r11 = v7574;

    // 0x1402170bf: mov r14, r15
    r14 = v7365;

    // 0x1402170c2: xor r14, rbx
    r14 = v7606;

    // 0x1402170c9: mov rcx, r14
    rcx = v7617;

    // 0x1402170d0: mov r8, r14
    r8 = v7617;

    // 0x1402170fb: mov rbx, r15
    rbx = v7365;

    // 0x1402170fe: xor rbx, r11
    rbx = v7674;

    // 0x140217105: mov rcx, rbx
    rcx = v7685;

    // 0x14021710c: mov r14, rbx
    r14 = v7685;

    // 0x140217126: imul r9, rdi
    r9 = t229;

    // 0x14021712e: imul r10, rdi
    r10 = t230;

    // 0x140217160: mov r11, r15
    r11 = v7365;

    // 0x140217163: xor r11, r8
    r11 = v7807;

    // 0x14021716a: mov rcx, r11
    rcx = v7818;

    // 0x140217171: mov r14, r11
    r14 = v7818;

    // 0x1402171a6: mov r8, r15
    r8 = v7365;

    // 0x1402171a9: xor r8, rax
    r8 = v7891;

    // 0x1402171b0: mov rcx, r8
    rcx = v7902;

    // 0x1402171b7: mov r14, r8
    r14 = v7902;

    // 0x1402171d6: mov rsi, r15
    rsi = v7365;

    // 0x1402171d9: xor rsi, rax
    rsi = v7946;

    // 0x1402171e0: mov rcx, rsi
    rcx = v7957;

    // 0x1402171e7: mov r8, rsi
    r8 = v7957;

    // 0x140217212: mov r8, r15
    r8 = v7365;

    // 0x140217215: xor r8, rsi
    r8 = v8013;

    // 0x14021721c: mov rcx, r8
    rcx = v8024;

    // 0x140217223: mov rbx, r8
    rbx = v8024;

    // 0x140217244: mov ebx, edx
    rbx = t231;

    // 0x140217246: and ebx, edi
    rbx = t232;

    // 0x140217252: sub rsi, r11
    rsi = v8091;

    // 0x140217255: imul rsi, rbx
    rsi = t233;

    // 0x14021726a: mov r10, r15
    r10 = v7365;

    // 0x14021726d: xor r10, rdi
    r10 = v8114;

    // 0x140217274: mov rcx, r10
    rcx = v8125;

    // 0x14021727b: mov rdx, r10
    rdx = v8125;

    // 0x140217285: mov rax, qword ptr [r12]
    rax = v6829;

    // 0x14021728d: mov rax, qword ptr [r12 + 0x88]
    rax = v6757;

    // 0x140217295: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1402172a1: mov rcx, qword ptr [r12 + 0x198]
    rcx = v7007;

    // 0x1402172b1: mov r9, qword ptr [rbp - 0x40]
    r9 = v7438;

    // 0x1402172b5: mov r13, qword ptr [rbp - 0x30]
    r13 = v7730;

    // 0x1402172c5: mov r10, qword ptr [rbp - 8]
    r10 = v7386;

    // 0x1402172df: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7745;

    // 0x1402172fc: xor r15, rdx
    r15 = v8271;

    // 0x140217303: mov rcx, r15
    rcx = v8280;

    // 0x14021730a: mov rdi, r15
    rdi = v8280;

    // 0x14021732b: sub rdi, r11
    rdi = v8320;

    // 0x14021732e: sub rdi, rsi
    rdi = t234;

    // 0x14021733b: add r10, rdi
    r10 = t235;

    // 0x14021733e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8154;

    // 0x140217342: add r11, rdi
    r11 = v8363;

    // 0x140217345: add r11, rsi
    r11 = t236;

    // 0x140217352: add rcx, r11
    rcx = t237;

    // 0x140217359: add rcx, r10
    rcx = v8383;

    // 0x14021735c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8182;

    // 0x140217360: sub rax, rsi
    rax = t238;

    // 0x140217363: or rbx, r9
    rbx = v8084;

    // 0x140217366: imul rax, rbx
    rax = t239;

    // 0x14021736a: add rax, rsi
    rax = t240;

    // 0x14021738b: xor rax, qword ptr [rbp - 0x28]
    rax = t241;

    // 0x140217399: add rsi, rax
    rsi = t242;

    // 0x1402173a8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8169;

    // 0x1402173ac: add rdi, rsi
    rdi = t243;

    // 0x1402173b9: add rax, rdi
    rax = t244;

    // 0x1402173bc: add rax, rdx
    rax = v8511;

    // 0x1402173d1: imul rax, rbx
    rax = t245;

    // 0x1402173d5: add rax, rsi
    rax = t246;

    // 0x1402173e2: add rdx, rax
    rdx = t247;

    // 0x1402173e5: add rdx, rcx
    rdx = t248;

    // 0x1402173ec: pop rbp
    rbp = v7336;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8476;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8519;

    // 0x14038d65a: mov rsp, r12
    rsp = v6910;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t249;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t250;
    zmm0 = t251;
    zmm0 = t252;
    zmm0 = t253;
    zmm0 = t254;
    zmm0 = t255;
    zmm0 = t256;
    zmm0 = t257;
    zmm0 = t258;
    zmm0 = t259;

    // 0x14038d675: add rsp, rax
    rsp = t260;

    // 0x14038d691: mov r12, rsp
    r12 = v9390;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t261;

    // 0x14038d698: sub rsp, 8
    rsp = t262;

    // 0x14003ab85: mov rax, qword ptr [r12]
    rax = v8395;

    // 0x14003ab93: add rcx, rax
    rcx = t263;

    // 0x14003aba4: add rdx, rax
    rdx = t264;

    // 0x14003abaf: add rcx, qword ptr [r12 + 0xc0]
    rcx = t265;

    // 0x14003abc1: add rax, rcx
    rax = t266;

    // 0x140216fbe: push rbp
    rsp = t267;

    // 0x140216fbf: mov rbp, rsp
    rbp = v9482;

    // 0x140216fc2: sub rsp, 0x48
    rsp = t268;

    // 0x140216fd6: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v9443;

    // 0x140216fed: seta dil
    rdi = t269;

    // 0x140216ffb: xor rcx, rdx
    rcx = t270;

    // 0x140216ffe: lea rsi, [rbp - 0x48]
    rsi = t271;

    // 0x140217002: sub rax, rsi
    rax = t272;

    // 0x140217005: add rcx, rax
    rcx = t273;

    // 0x140217012: add rsi, rcx
    rsi = t274;

    // 0x140217015: mov r9, rsi
    r9 = v9558;

    // 0x140217022: xor rcx, rdx
    rcx = t275;

    // 0x14021702f: add rsi, rcx
    rsi = t276;

    // 0x140217040: xor rsi, rdx
    rsi = t277;

    // 0x140217047: add rsi, rax
    rsi = t278;

    // 0x140217054: mov r11, r15
    r11 = v9506;

    // 0x140217057: xor r11, r8
    r11 = v9626;

    // 0x14021705e: mov rcx, r11
    rcx = v9637;

    // 0x140217065: mov rax, r11
    rax = v9637;

    // 0x140217079: add rcx, rsi
    rcx = t279;

    // 0x14021707c: mov r10, rcx
    r10 = v9668;

    // 0x140217090: mov r8, r15
    r8 = v9506;

    // 0x140217093: xor r8, rsi
    r8 = v9689;

    // 0x14021709a: mov rcx, r8
    rcx = v9700;

    // 0x1402170a1: mov r11, r8
    r11 = v9700;

    // 0x1402170a8: shr r11, cl
    r11 = v9715;

    // 0x1402170bf: mov r14, r15
    r14 = v9506;

    // 0x1402170c2: xor r14, rbx
    r14 = v9747;

    // 0x1402170c9: mov rcx, r14
    rcx = v9758;

    // 0x1402170d0: mov r8, r14
    r8 = v9758;

    // 0x1402170fb: mov rbx, r15
    rbx = v9506;

    // 0x1402170fe: xor rbx, r11
    rbx = v9815;

    // 0x140217105: mov rcx, rbx
    rcx = v9826;

    // 0x14021710c: mov r14, rbx
    r14 = v9826;

    // 0x140217126: imul r9, rdi
    r9 = t280;

    // 0x14021712e: imul r10, rdi
    r10 = t281;

    // 0x140217160: mov r11, r15
    r11 = v9506;

    // 0x140217163: xor r11, r8
    r11 = v9948;

    // 0x14021716a: mov rcx, r11
    rcx = v9959;

    // 0x140217171: mov r14, r11
    r14 = v9959;

    // 0x1402171a6: mov r8, r15
    r8 = v9506;

    // 0x1402171a9: xor r8, rax
    r8 = v10032;

    // 0x1402171b0: mov rcx, r8
    rcx = v10043;

    // 0x1402171b7: mov r14, r8
    r14 = v10043;

    // 0x1402171d6: mov rsi, r15
    rsi = v9506;

    // 0x1402171d9: xor rsi, rax
    rsi = v10087;

    // 0x1402171e0: mov rcx, rsi
    rcx = v10098;

    // 0x1402171e7: mov r8, rsi
    r8 = v10098;

    // 0x140217212: mov r8, r15
    r8 = v9506;

    // 0x140217215: xor r8, rsi
    r8 = v10154;

    // 0x14021721c: mov rcx, r8
    rcx = v10165;

    // 0x140217223: mov rbx, r8
    rbx = v10165;

    // 0x140217244: mov ebx, edx
    rbx = t282;

    // 0x140217246: and ebx, edi
    rbx = t283;

    // 0x140217252: sub rsi, r11
    rsi = v10232;

    // 0x140217255: imul rsi, rbx
    rsi = t284;

    // 0x14021726a: mov r10, r15
    r10 = v9506;

    // 0x14021726d: xor r10, rdi
    r10 = v10255;

    // 0x140217274: mov rcx, r10
    rcx = v10266;

    // 0x14021727b: mov rdx, r10
    rdx = v10266;

    // 0x140217285: mov rax, qword ptr [r12]
    rax = v9422;

    // 0x14021728d: mov rax, qword ptr [r12 + 0x88]
    rax = v8424;

    // 0x1402172ad: lea rcx, [rbp - 0x48]
    rcx = t271;

    // 0x1402172b1: mov r9, qword ptr [rbp - 0x40]
    r9 = v9579;

    // 0x1402172b5: mov r13, qword ptr [rbp - 0x30]
    r13 = v9871;

    // 0x1402172c5: mov r10, qword ptr [rbp - 8]
    r10 = v9527;

    // 0x1402172df: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9886;

    // 0x1402172e3: mov r8, qword ptr [rdx + rcx]
    r8 = v10338;

    // 0x1402172fc: xor r15, rdx
    r15 = v10412;

    // 0x140217303: mov rcx, r15
    rcx = v10421;

    // 0x14021730a: mov rdi, r15
    rdi = v10421;

    // 0x14021732b: sub rdi, r11
    rdi = v10461;

    // 0x14021732e: sub rdi, rsi
    rdi = t285;

    // 0x14021733b: add r10, rdi
    r10 = t286;

    // 0x14021733e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10295;

    // 0x140217342: add r11, rdi
    r11 = v10504;

    // 0x140217345: add r11, rsi
    r11 = t287;

    // 0x140217352: add rcx, r11
    rcx = t288;

    // 0x140217359: add rcx, r10
    rcx = v10524;

    // 0x14021735c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10323;

    // 0x140217360: sub rax, rsi
    rax = v10308;

    // 0x140217363: or rbx, r9
    rbx = v10225;

    // 0x140217366: imul rax, rbx
    rax = t289;

    // 0x14021736a: add rax, rsi
    rax = v10561;

    // 0x14021738b: xor rax, qword ptr [rbp - 0x28]
    rax = t290;

    // 0x140217399: add rsi, rax
    rsi = t291;

    // 0x1402173a8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10310;

    // 0x1402173ac: add rdi, rsi
    rdi = t292;

    // 0x1402173b9: add rax, rdi
    rax = t293;

    // 0x1402173bc: add rax, rdx
    rax = v10652;

    // 0x1402173d1: imul rax, rbx
    rax = t294;

    // 0x1402173d5: add rax, rsi
    rax = t295;

    // 0x1402173e2: add rdx, rax
    rdx = t296;

    // 0x1402173e5: add rdx, rcx
    rdx = t297;

    // 0x1402173e8: add rsp, 0x48
    rsp = t298;

    // 0x1402173ec: pop rbp
    rbp = v8578;
    rsp = t299;

    // 0x140395bf0: mov rsp, r12
    rsp = v9399;

    // 0x140395bf3: call 0x14038d18e
    rsp = t300;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6842;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6565;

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
    rsi = v10565;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6733;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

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
    rdx = v6773;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t301;

    // 0x140395bf8: lea rsp, [rsp + 0x1c0]
    rsp = t302;

    // 0x140395c00: ret
    rsp = t303;

    // 0x1403ad126: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x1403ad12b;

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
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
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
    *(uint128_t*)0x7fff001fee78 = 0x0;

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
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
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
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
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

    // 0x1403ad135: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a54346: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a54357: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e051ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e051c8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x140e051f1: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140e05275: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e05288: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2916;

    // 0x140e052ae: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2961;

    // 0x140e052bc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e052cb: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x140e0530a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e05315: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x140e05332: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x39d89fabf627f326;

    // 0x140e05344: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7fe4c7a865c6bdc8;

    // 0x140e0534e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3231;

    // 0x140e0535c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7fe4c7a865c6bdc7;

    // 0x140e05380: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3311;

    // 0x140e0538f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xb0;
    *(uint8_t*)0x7fff001fed76 = 0xeb;
    *(uint8_t*)0x7fff001fed75 = 0x7c;
    *(uint8_t*)0x7fff001fed74 = 0xef;
    *(uint8_t*)0x7fff001fed73 = 0x29;
    *(uint8_t*)0x7fff001fed72 = 0xb9;
    *(uint8_t*)0x7fff001fed71 = 0x1d;
    *(uint64_t*)0x7fff001fed70 = v3336;

    // 0x140e0539b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t388;
    *(uint8_t*)0x7fff001feda6 = t389;
    *(uint8_t*)0x7fff001feda5 = t390;
    *(uint8_t*)0x7fff001feda4 = t391;
    *(uint8_t*)0x7fff001feda3 = t392;
    *(uint8_t*)0x7fff001feda2 = t393;
    *(uint8_t*)0x7fff001feda1 = t394;
    *(uint64_t*)0x7fff001feda0 = v3349;

    // 0x140e053a7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t395;
    *(uint8_t*)0x7fff001fed46 = t396;
    *(uint8_t*)0x7fff001fed45 = t397;
    *(uint8_t*)0x7fff001fed44 = t398;
    *(uint8_t*)0x7fff001fed43 = t399;
    *(uint8_t*)0x7fff001fed42 = t400;
    *(uint8_t*)0x7fff001fed41 = t401;
    *(uint64_t*)0x7fff001fed40 = v3362;

    // 0x140e053b6: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t402;
    *(uint8_t*)0x7fff001fed8e = t403;
    *(uint8_t*)0x7fff001fed8d = t404;
    *(uint8_t*)0x7fff001fed8c = t405;
    *(uint8_t*)0x7fff001fed8b = t406;
    *(uint8_t*)0x7fff001fed8a = t407;
    *(uint8_t*)0x7fff001fed89 = t408;
    *(uint64_t*)0x7fff001fed88 = v3375;

    // 0x140e053cd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t409;
    *(uint8_t*)0x7fff001fedb6 = t410;
    *(uint8_t*)0x7fff001fedb5 = t411;
    *(uint8_t*)0x7fff001fedb4 = t412;
    *(uint8_t*)0x7fff001fedb3 = t413;
    *(uint8_t*)0x7fff001fedb2 = t414;
    *(uint8_t*)0x7fff001fedb1 = t415;
    *(uint64_t*)0x7fff001fedb0 = v3390;

    // 0x140e053d9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t416;
    *(uint8_t*)0x7fff001fedfe = t417;
    *(uint8_t*)0x7fff001fedfd = t418;
    *(uint8_t*)0x7fff001fedfc = t419;
    *(uint8_t*)0x7fff001fedfb = t420;
    *(uint8_t*)0x7fff001fedfa = t421;
    *(uint8_t*)0x7fff001fedf9 = t422;
    *(uint64_t*)0x7fff001fedf8 = v3403;

    // 0x140e053e5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t423;
    *(uint8_t*)0x7fff001fed36 = t424;
    *(uint8_t*)0x7fff001fed35 = t425;
    *(uint8_t*)0x7fff001fed34 = t426;
    *(uint8_t*)0x7fff001fed33 = t427;
    *(uint8_t*)0x7fff001fed32 = t428;
    *(uint8_t*)0x7fff001fed31 = t429;
    *(uint64_t*)0x7fff001fed30 = v3416;

    // 0x140e053fa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3431;

    // 0x140e0549f: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3212;

    // 0x140e054b1: mov qword ptr [rdi + rax], r10
    *(uint64_t*)0x7fff001fed68 = v3620;

    // 0x140e054b5: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x140e05509: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3465;

    // 0x140e05520: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3503;

    // 0x140e05546: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3815;

    // 0x140e05560: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3850;

    // 0x140e05584: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x93;
    *(uint8_t*)0x7fff001fed86 = 0xec;
    *(uint8_t*)0x7fff001fed85 = 0x17;
    *(uint8_t*)0x7fff001fed84 = 0xa0;
    *(uint8_t*)0x7fff001fed83 = 0x43;
    *(uint8_t*)0x7fff001fed82 = 0xc3;
    *(uint8_t*)0x7fff001fed81 = 0xde;
    *(uint64_t*)0x7fff001fed80 = v3873;

    // 0x140e05598: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x4d;
    *(uint8_t*)0x7fff001fedd6 = 0xf7;
    *(uint8_t*)0x7fff001fedd5 = 0x6b;
    *(uint8_t*)0x7fff001fedd4 = 0xb5;
    *(uint8_t*)0x7fff001fedd3 = 0x8;
    *(uint8_t*)0x7fff001fedd2 = 0x61;
    *(uint8_t*)0x7fff001fedd1 = 0x8d;
    *(uint64_t*)0x7fff001fedd0 = v3910;

    // 0x140e05621: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x6c;
    *(uint8_t*)0x7fff001fed7e = 0x42;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0xb0;
    *(uint8_t*)0x7fff001fed7b = 0xfa;
    *(uint8_t*)0x7fff001fed7a = 0x53;
    *(uint8_t*)0x7fff001fed79 = 0x1f;
    *(uint64_t*)0x7fff001fed78 = v4055;

    // 0x140e0563a: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4098;

    // 0x140e05691: add qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4195;

    // 0x140e0569f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4226;

    // 0x140e056b3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4255;

    // 0x140e056fc: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4334;

    // 0x140e0576c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t430;
    *(uint8_t*)0x7fff001fee16 = t431;
    *(uint8_t*)0x7fff001fee15 = t432;
    *(uint8_t*)0x7fff001fee14 = t433;
    *(uint8_t*)0x7fff001fee13 = t434;
    *(uint8_t*)0x7fff001fee12 = t435;
    *(uint8_t*)0x7fff001fee11 = t436;
    *(uint64_t*)0x7fff001fee10 = v4466;

    // 0x140e0580c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x60;
    *(uint8_t*)0x7fff001fedce = 0xaa;
    *(uint8_t*)0x7fff001fedcd = 0x28;
    *(uint8_t*)0x7fff001fedcc = 0x10;
    *(uint8_t*)0x7fff001fedcb = 0x7a;
    *(uint8_t*)0x7fff001fedca = 0x14;
    *(uint8_t*)0x7fff001fedc9 = 0x1b;
    *(uint64_t*)0x7fff001fedc8 = v4635;

    // 0x140e0583f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4701;

    // 0x140e0586e: mov ecx, eax
    *(bytes<0>*)<sym> = t437;

    // 0x140e05877: mov qword ptr [r15 + rax], r12
    *(uint64_t*)0x7fff001fed68 = v4654;

    // 0x140e0587b: mov qword ptr [r8 + r11], rdi
    *(uint64_t*)0x7fff001fed68 = v4674;

    // 0x140e05893: cmp r13, rcx
    *(bytes<0>*)<sym> = t438;

    // 0x140e0589e: and ecx, esi
    *(bytes<0>*)<sym> = t439;

    // 0x140e058b2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf8e7ff9fbc9d87d9;

    // 0x140e058c6: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf8e7ff9fbc9d87da;

    // 0x140e05904: mov dword ptr [rcx + rsi], ebx
    *(uint32_t*)0x7fff001fed68 = 0x8a79bee0;

    // 0x140e05950: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t440;
    *(uint8_t*)0x7fff001fede6 = t441;
    *(uint8_t*)0x7fff001fede5 = t442;
    *(uint8_t*)0x7fff001fede4 = t443;
    *(uint8_t*)0x7fff001fede3 = t444;
    *(uint8_t*)0x7fff001fede2 = t445;
    *(uint8_t*)0x7fff001fede1 = t446;
    *(uint64_t*)0x7fff001fede0 = v5004;

    // 0x140e05990: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v5084;

    // 0x140e059a3: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xb;
    *(uint8_t*)0x7fff001fed96 = 0x29;
    *(uint8_t*)0x7fff001fed95 = 0xc1;
    *(uint8_t*)0x7fff001fed94 = 0xf8;
    *(uint8_t*)0x7fff001fed93 = 0x18;
    *(uint8_t*)0x7fff001fed92 = 0x6d;
    *(uint8_t*)0x7fff001fed91 = 0xa8;
    *(uint64_t*)0x7fff001fed90 = v3871;

    // 0x140e059ad: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5130;

    // 0x140e059be: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t454;
    *(uint8_t*)0x7fff001fee1e = t455;
    *(uint8_t*)0x7fff001fee1d = t456;
    *(uint8_t*)0x7fff001fee1c = t457;
    *(uint8_t*)0x7fff001fee1b = t458;
    *(uint8_t*)0x7fff001fee1a = t459;
    *(uint8_t*)0x7fff001fee19 = t460;
    *(uint64_t*)0x7fff001fee18 = v4843;

    // 0x140e05a07: mov qword ptr [r14 + rcx], rbx
    *(uint8_t*)0x7fff001fed6f = 0xa0;
    *(uint8_t*)0x7fff001fed6e = 0x6c;
    *(uint8_t*)0x7fff001fed6d = 0x58;
    *(uint8_t*)0x7fff001fed6c = 0x22;
    *(uint8_t*)0x7fff001fed6b = 0xc6;
    *(uint8_t*)0x7fff001fed6a = 0x78;
    *(uint8_t*)0x7fff001fed69 = 0x14;
    *(uint64_t*)0x7fff001fed68 = v5230;

    // 0x140e05a25: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t461;
    *(uint8_t*)0x7fff001fedf6 = t462;
    *(uint8_t*)0x7fff001fedf5 = t463;
    *(uint8_t*)0x7fff001fedf4 = t464;
    *(uint8_t*)0x7fff001fedf3 = t465;
    *(uint8_t*)0x7fff001fedf2 = t466;
    *(uint8_t*)0x7fff001fedf1 = t467;
    *(uint64_t*)0x7fff001fedf0 = v5272;

    // 0x140e05a3b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5296;

    // 0x140e05a71: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t468;
    *(uint8_t*)0x7fff001fedee = t469;
    *(uint8_t*)0x7fff001feded = t470;
    *(uint8_t*)0x7fff001fedec = t471;
    *(uint8_t*)0x7fff001fedeb = t472;
    *(uint8_t*)0x7fff001fedea = t473;
    *(uint8_t*)0x7fff001fede9 = t474;
    *(uint64_t*)0x7fff001fede8 = v5367;

    // 0x140e05b94: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t475;
    *(uint8_t*)0x7fff001fed66 = t476;
    *(uint8_t*)0x7fff001fed65 = t477;
    *(uint8_t*)0x7fff001fed64 = t478;
    *(uint8_t*)0x7fff001fed63 = t479;
    *(uint8_t*)0x7fff001fed62 = t480;
    *(uint8_t*)0x7fff001fed61 = t481;
    *(uint64_t*)0x7fff001fed60 = v5683;

    // 0x140e05b9e: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5712;

    // 0x140e05be2: and r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t482;

    // 0x140e05bec: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5802;

    // 0x140e05cec: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v6106;

    // 0x140e05d38: cmp r14, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x140e05da1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t484;
    *(uint8_t*)0x7fff001fee06 = t485;
    *(uint8_t*)0x7fff001fee05 = t486;
    *(uint8_t*)0x7fff001fee04 = t487;
    *(uint8_t*)0x7fff001fee03 = t488;
    *(uint8_t*)0x7fff001fee02 = t489;
    *(uint8_t*)0x7fff001fee01 = t490;
    *(uint64_t*)0x7fff001fee00 = v6331;

    // 0x140e05dc5: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t491;
    *(uint8_t*)0x7fff001fedbe = t492;
    *(uint8_t*)0x7fff001fedbd = t493;
    *(uint8_t*)0x7fff001fedbc = t494;
    *(uint8_t*)0x7fff001fedbb = t495;
    *(uint8_t*)0x7fff001fedba = t496;
    *(uint8_t*)0x7fff001fedb9 = t497;
    *(uint64_t*)0x7fff001fedb8 = v6390;

    // 0x140e05df3: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6258;

    // 0x140e05e05: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t498;
    *(uint8_t*)0x7fff001feda6 = t499;
    *(uint8_t*)0x7fff001feda5 = t500;
    *(uint8_t*)0x7fff001feda4 = t501;
    *(uint8_t*)0x7fff001feda3 = t502;
    *(uint8_t*)0x7fff001feda2 = t503;
    *(uint8_t*)0x7fff001feda1 = t504;
    *(uint64_t*)0x7fff001feda0 = v6481;

    // 0x140e05f54: mov qword ptr [r15], r11
    *(uint8_t*)0x7fff001fee47 = t505;
    *(uint8_t*)0x7fff001fee46 = t506;
    *(uint8_t*)0x7fff001fee45 = t507;
    *(uint8_t*)0x7fff001fee44 = t508;
    *(uint8_t*)0x7fff001fee43 = t509;
    *(uint8_t*)0x7fff001fee42 = t510;
    *(uint8_t*)0x7fff001fee41 = t511;
    *(uint64_t*)0x7fff001fee40 = v6829;

    // 0x140e05f5e: mov qword ptr [r15 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v6842;

    // 0x140e05f62: mov qword ptr [r15 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t519;
    *(uint8_t*)0x7fff001fee76 = t520;
    *(uint8_t*)0x7fff001fee75 = t521;
    *(uint8_t*)0x7fff001fee74 = t522;
    *(uint8_t*)0x7fff001fee73 = t523;
    *(uint8_t*)0x7fff001fee72 = t524;
    *(uint8_t*)0x7fff001fee71 = t525;
    *(uint64_t*)0x7fff001fee70 = v6565;

    // 0x140e05f66: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t526;
    *(uint8_t*)0x7fff001feece = t527;
    *(uint8_t*)0x7fff001feecd = t528;
    *(uint8_t*)0x7fff001feecc = t529;
    *(uint8_t*)0x7fff001feecb = t530;
    *(uint8_t*)0x7fff001feeca = t531;
    *(uint8_t*)0x7fff001feec9 = t532;
    *(uint64_t*)0x7fff001feec8 = v6757;

    // 0x140e05f6d: mov qword ptr [r15 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t533;
    *(uint8_t*)0x7fff001fef2e = t534;
    *(uint8_t*)0x7fff001fef2d = t535;
    *(uint8_t*)0x7fff001fef2c = t536;
    *(uint8_t*)0x7fff001fef2b = t537;
    *(uint8_t*)0x7fff001fef2a = t538;
    *(uint8_t*)0x7fff001fef29 = t539;
    *(uint64_t*)0x7fff001fef28 = v6733;

    // 0x140e05f74: mov qword ptr [r15 + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v6749;

    // 0x140e05f7b: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t540;
    *(uint8_t*)0x7fff001fefb6 = t541;
    *(uint8_t*)0x7fff001fefb5 = t542;
    *(uint8_t*)0x7fff001fefb4 = t543;
    *(uint8_t*)0x7fff001fefb3 = t544;
    *(uint8_t*)0x7fff001fefb2 = t545;
    *(uint8_t*)0x7fff001fefb1 = t546;
    *(uint64_t*)0x7fff001fefb0 = v6773;

    // 0x140e05f8d: movzx eax, al
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x140e05fd6: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t549;
    *(uint8_t*)0x7fff001fefde = t550;
    *(uint8_t*)0x7fff001fefdd = t551;
    *(uint8_t*)0x7fff001fefdc = t552;
    *(uint8_t*)0x7fff001fefdb = t553;
    *(uint8_t*)0x7fff001fefda = t554;
    *(uint8_t*)0x7fff001fefd9 = t555;
    *(uint64_t*)0x7fff001fefd8 = v7007;

    // 0x140e0604d: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t556;
    *(uint8_t*)0x7fff001fefe6 = t557;
    *(uint8_t*)0x7fff001fefe5 = t558;
    *(uint8_t*)0x7fff001fefe4 = t559;
    *(uint8_t*)0x7fff001fefe3 = t560;
    *(uint8_t*)0x7fff001fefe2 = t561;
    *(uint8_t*)0x7fff001fefe1 = t562;
    *(uint64_t*)0x7fff001fefe0 = v7142;

    // 0x140216fbe: push rbp
    *(uint8_t*)0x7fff001fee37 = t563;
    *(uint8_t*)0x7fff001fee36 = t564;
    *(uint8_t*)0x7fff001fee35 = t565;
    *(uint8_t*)0x7fff001fee34 = t566;
    *(uint8_t*)0x7fff001fee33 = t567;
    *(uint8_t*)0x7fff001fee32 = t568;
    *(uint8_t*)0x7fff001fee31 = t569;
    *(uint64_t*)0x7fff001fee30 = v7336;

    // 0x140216fea: cmp rdx, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x140217032: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t571;
    *(uint8_t*)0x7fff001fedf6 = t572;
    *(uint8_t*)0x7fff001fedf5 = t573;
    *(uint8_t*)0x7fff001fedf4 = t574;
    *(uint8_t*)0x7fff001fedf3 = t575;
    *(uint8_t*)0x7fff001fedf2 = t576;
    *(uint8_t*)0x7fff001fedf1 = t577;
    *(uint64_t*)0x7fff001fedf0 = v7438;

    // 0x140217043: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t578;
    *(uint8_t*)0x7fff001fee0e = t579;
    *(uint8_t*)0x7fff001fee0d = t580;
    *(uint8_t*)0x7fff001fee0c = t581;
    *(uint8_t*)0x7fff001fee0b = t582;
    *(uint8_t*)0x7fff001fee0a = t583;
    *(uint8_t*)0x7fff001fee09 = t584;
    *(uint64_t*)0x7fff001fee08 = v7367;

    // 0x14021712a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t585;
    *(uint8_t*)0x7fff001fee06 = t586;
    *(uint8_t*)0x7fff001fee05 = t587;
    *(uint8_t*)0x7fff001fee04 = t588;
    *(uint8_t*)0x7fff001fee03 = t589;
    *(uint8_t*)0x7fff001fee02 = t590;
    *(uint8_t*)0x7fff001fee01 = t591;
    *(uint64_t*)0x7fff001fee00 = v7730;

    // 0x140217132: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t592;
    *(uint8_t*)0x7fff001fedfe = t593;
    *(uint8_t*)0x7fff001fedfd = t594;
    *(uint8_t*)0x7fff001fedfc = t595;
    *(uint8_t*)0x7fff001fedfb = t596;
    *(uint8_t*)0x7fff001fedfa = t597;
    *(uint8_t*)0x7fff001fedf9 = t598;
    *(uint64_t*)0x7fff001fedf8 = v7745;

    // 0x140217136: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7386;

    // 0x140217192: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3439e41992c3f028;

    // 0x140217244: mov ebx, edx
    *(bytes<0>*)<sym> = t599;

    // 0x140217246: and ebx, edi
    *(bytes<0>*)<sym> = t600;

    // 0x140217289: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t601;
    *(uint8_t*)0x7fff001fee26 = t602;
    *(uint8_t*)0x7fff001fee25 = t603;
    *(uint8_t*)0x7fff001fee24 = t604;
    *(uint8_t*)0x7fff001fee23 = t605;
    *(uint8_t*)0x7fff001fee22 = t606;
    *(uint8_t*)0x7fff001fee21 = t607;
    *(uint64_t*)0x7fff001fee20 = v8154;

    // 0x14021729d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v8169;

    // 0x1402172a9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t608;
    *(uint8_t*)0x7fff001fee1e = t609;
    *(uint8_t*)0x7fff001fee1d = t610;
    *(uint8_t*)0x7fff001fee1c = t611;
    *(uint8_t*)0x7fff001fee1b = t612;
    *(uint8_t*)0x7fff001fee1a = t613;
    *(uint8_t*)0x7fff001fee19 = t614;
    *(uint64_t*)0x7fff001fee18 = v8182;

    // 0x1402172b9: mov qword ptr [r13 + rcx], r9
    *(uint8_t*)0x7fff001ff06f = t615;
    *(uint8_t*)0x7fff001ff06e = t616;
    *(uint8_t*)0x7fff001ff06d = t617;
    *(uint8_t*)0x7fff001ff06c = t618;
    *(uint8_t*)0x7fff001ff06b = t619;
    *(uint8_t*)0x7fff001ff06a = t620;
    *(uint8_t*)0x7fff001ff069 = t621;
    *(uint64_t*)0x7fff001ff068 = v8197;

    // 0x1402172dc: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x145a8f47efc4932a;

    // 0x14021736d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t622;
    *(uint8_t*)0x7fff001fee46 = t623;
    *(uint8_t*)0x7fff001fee45 = t624;
    *(uint8_t*)0x7fff001fee44 = t625;
    *(uint8_t*)0x7fff001fee43 = t626;
    *(uint8_t*)0x7fff001fee42 = t627;
    *(uint8_t*)0x7fff001fee41 = t628;
    *(uint64_t*)0x7fff001fee40 = v8395;

    // 0x140217371: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t629;
    *(uint8_t*)0x7fff001feece = t630;
    *(uint8_t*)0x7fff001feecd = t631;
    *(uint8_t*)0x7fff001feecc = t632;
    *(uint8_t*)0x7fff001feecb = t633;
    *(uint8_t*)0x7fff001feeca = t634;
    *(uint8_t*)0x7fff001feec9 = t635;
    *(uint64_t*)0x7fff001feec8 = v8424;

    // 0x140217379: mov qword ptr [r12 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v8258;

    // 0x14021739c: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t636;
    *(uint8_t*)0x7fff001fefe6 = t637;
    *(uint8_t*)0x7fff001fefe5 = t638;
    *(uint8_t*)0x7fff001fefe4 = t639;
    *(uint8_t*)0x7fff001fefe3 = t640;
    *(uint8_t*)0x7fff001fefe2 = t641;
    *(uint8_t*)0x7fff001fefe1 = t642;
    *(uint64_t*)0x7fff001fefe0 = v8476;

    // 0x1402173bf: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t643;
    *(uint8_t*)0x7fff001fefee = t644;
    *(uint8_t*)0x7fff001fefed = t645;
    *(uint8_t*)0x7fff001fefec = t646;
    *(uint8_t*)0x7fff001fefeb = t647;
    *(uint8_t*)0x7fff001fefea = t648;
    *(uint8_t*)0x7fff001fefe9 = t649;
    *(uint64_t*)0x7fff001fefe8 = v8519;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v8582;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t650;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v6900;
    *(uint8_t*)0x7fff001ff02e = v6901;
    *(uint8_t*)0x7fff001ff02d = v6902;
    *(uint8_t*)0x7fff001ff02c = v6903;
    *(uint8_t*)0x7fff001ff02b = v6904;
    *(uint8_t*)0x7fff001ff02a = v6905;
    *(uint8_t*)0x7fff001ff029 = v6906;
    *(uint128_t*)0x7fff001ff028 = v8668;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t651;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2595;
    *(uint8_t*)0x7fff001ff016 = v2596;
    *(uint8_t*)0x7fff001ff015 = v2597;
    *(uint8_t*)0x7fff001ff014 = v2598;
    *(uint8_t*)0x7fff001ff013 = v2599;
    *(uint8_t*)0x7fff001ff012 = v2600;
    *(uint8_t*)0x7fff001ff011 = v2601;
    *(uint8_t*)0x7fff001ff010 = v2602;
    *(uint8_t*)0x7fff001ff00f = v2584;
    *(uint8_t*)0x7fff001ff00e = v2585;
    *(uint8_t*)0x7fff001ff00d = v2586;
    *(uint8_t*)0x7fff001ff00c = v2587;
    *(uint8_t*)0x7fff001ff00b = v2588;
    *(uint8_t*)0x7fff001ff00a = v2589;
    *(uint8_t*)0x7fff001ff009 = v2590;
    *(uint128_t*)0x7fff001ff008 = v8729;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t652;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v8820;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t653;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v2483;
    *(uint8_t*)0x7fff001fefbe = v2484;
    *(uint8_t*)0x7fff001fefbd = v2485;
    *(uint8_t*)0x7fff001fefbc = v2486;
    *(uint8_t*)0x7fff001fefbb = v2487;
    *(uint8_t*)0x7fff001fefba = v2488;
    *(uint8_t*)0x7fff001fefb9 = v2489;
    *(uint128_t*)0x7fff001fefb8 = v8881;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t654;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v6889;
    *(uint8_t*)0x7fff001fefae = v6890;
    *(uint8_t*)0x7fff001fefad = v6891;
    *(uint8_t*)0x7fff001fefac = v6892;
    *(uint8_t*)0x7fff001fefab = v6893;
    *(uint8_t*)0x7fff001fefaa = v6894;
    *(uint8_t*)0x7fff001fefa9 = v6895;
    *(uint128_t*)0x7fff001fefa8 = v8912;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t655;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v6878;
    *(uint8_t*)0x7fff001fefa6 = v6879;
    *(uint8_t*)0x7fff001fefa5 = v6880;
    *(uint8_t*)0x7fff001fefa4 = v6881;
    *(uint8_t*)0x7fff001fefa3 = v6882;
    *(uint8_t*)0x7fff001fefa2 = v6883;
    *(uint8_t*)0x7fff001fefa1 = v6884;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v8943;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t656;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v8444;
    *(uint8_t*)0x7fff001fef46 = v8445;
    *(uint8_t*)0x7fff001fef45 = v8446;
    *(uint8_t*)0x7fff001fef44 = v8447;
    *(uint8_t*)0x7fff001fef43 = v8448;
    *(uint8_t*)0x7fff001fef42 = v8449;
    *(uint8_t*)0x7fff001fef41 = v8450;
    *(uint8_t*)0x7fff001fef3f = v2214;
    *(uint8_t*)0x7fff001fef3e = v2215;
    *(uint8_t*)0x7fff001fef3d = v2216;
    *(uint8_t*)0x7fff001fef3c = v2217;
    *(uint8_t*)0x7fff001fef3b = v2218;
    *(uint8_t*)0x7fff001fef3a = v2219;
    *(uint8_t*)0x7fff001fef39 = v2220;
    *(uint128_t*)0x7fff001fef38 = v9124;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t657;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2184;
    *(uint8_t*)0x7fff001fef16 = v2185;
    *(uint8_t*)0x7fff001fef15 = v2186;
    *(uint8_t*)0x7fff001fef14 = v2187;
    *(uint8_t*)0x7fff001fef13 = v2188;
    *(uint8_t*)0x7fff001fef12 = v2189;
    *(uint8_t*)0x7fff001fef11 = v2190;
    *(uint8_t*)0x7fff001fef10 = v2191;
    *(uint8_t*)0x7fff001fef0f = v2165;
    *(uint8_t*)0x7fff001fef0e = v2166;
    *(uint8_t*)0x7fff001fef0d = v2167;
    *(uint8_t*)0x7fff001fef0c = v2168;
    *(uint8_t*)0x7fff001fef0b = v2169;
    *(uint8_t*)0x7fff001fef0a = v2170;
    *(uint8_t*)0x7fff001fef09 = v2171;
    *(uint128_t*)0x7fff001fef08 = v9215;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t658;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v6856;
    *(uint8_t*)0x7fff001feeee = v6857;
    *(uint8_t*)0x7fff001feeed = v6858;
    *(uint8_t*)0x7fff001feeec = v6859;
    *(uint8_t*)0x7fff001feeeb = v6860;
    *(uint8_t*)0x7fff001feeea = v6861;
    *(uint8_t*)0x7fff001feee9 = v6862;
    *(uint128_t*)0x7fff001feee8 = v9276;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t659;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v6845;
    *(uint8_t*)0x7fff001feec6 = v6846;
    *(uint8_t*)0x7fff001feec5 = v6847;
    *(uint8_t*)0x7fff001feec4 = v6848;
    *(uint8_t*)0x7fff001feec3 = v6849;
    *(uint8_t*)0x7fff001feec2 = v6850;
    *(uint8_t*)0x7fff001feec1 = v6851;
    *(uint8_t*)0x7fff001feec0 = v6852;
    *(uint8_t*)0x7fff001feebf = v8433;
    *(uint8_t*)0x7fff001feebe = v8434;
    *(uint8_t*)0x7fff001feebd = v8435;
    *(uint8_t*)0x7fff001feebc = v8436;
    *(uint8_t*)0x7fff001feebb = v8437;
    *(uint8_t*)0x7fff001feeba = v8438;
    *(uint8_t*)0x7fff001feeb9 = v8439;
    *(uint128_t*)0x7fff001feeb8 = v9367;

    // 0x14003ab96: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t660;
    *(uint8_t*)0x7fff001feebe = t661;
    *(uint8_t*)0x7fff001feebd = t662;
    *(uint8_t*)0x7fff001feebc = t663;
    *(uint8_t*)0x7fff001feebb = t664;
    *(uint8_t*)0x7fff001feeba = t665;
    *(uint8_t*)0x7fff001feeb9 = t666;
    *(uint64_t*)0x7fff001feeb8 = v9422;

    // 0x14003aba7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t667;
    *(uint8_t*)0x7fff001ff05e = t668;
    *(uint8_t*)0x7fff001ff05d = t669;
    *(uint8_t*)0x7fff001ff05c = t670;
    *(uint8_t*)0x7fff001ff05b = t671;
    *(uint8_t*)0x7fff001ff05a = t672;
    *(uint8_t*)0x7fff001ff059 = t673;
    *(uint64_t*)0x7fff001ff058 = v9443;

    // 0x140216fbe: push rbp
    *(uint8_t*)0x7fff001feea7 = t674;
    *(uint8_t*)0x7fff001feea6 = t675;
    *(uint8_t*)0x7fff001feea5 = t676;
    *(uint8_t*)0x7fff001feea4 = t677;
    *(uint8_t*)0x7fff001feea3 = t678;
    *(uint8_t*)0x7fff001feea2 = t679;
    *(uint8_t*)0x7fff001feea1 = t680;
    *(uint64_t*)0x7fff001feea0 = v8578;

    // 0x140216fea: cmp rdx, rcx
    *(bytes<0>*)<sym> = t681;

    // 0x140217032: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fee67 = t682;
    *(uint8_t*)0x7fff001fee66 = t683;
    *(uint8_t*)0x7fff001fee65 = t684;
    *(uint8_t*)0x7fff001fee64 = t685;
    *(uint8_t*)0x7fff001fee63 = t686;
    *(uint8_t*)0x7fff001fee62 = t687;
    *(uint8_t*)0x7fff001fee61 = t688;
    *(uint64_t*)0x7fff001fee60 = v9579;

    // 0x140217043: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee7f = t689;
    *(uint8_t*)0x7fff001fee7e = t690;
    *(uint8_t*)0x7fff001fee7d = t691;
    *(uint8_t*)0x7fff001fee7c = t692;
    *(uint8_t*)0x7fff001fee7b = t693;
    *(uint8_t*)0x7fff001fee7a = t694;
    *(uint8_t*)0x7fff001fee79 = t695;
    *(uint64_t*)0x7fff001fee78 = v9508;

    // 0x14021712a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t696;
    *(uint8_t*)0x7fff001fee76 = t697;
    *(uint8_t*)0x7fff001fee75 = t698;
    *(uint8_t*)0x7fff001fee74 = t699;
    *(uint8_t*)0x7fff001fee73 = t700;
    *(uint8_t*)0x7fff001fee72 = t701;
    *(uint8_t*)0x7fff001fee71 = t702;
    *(uint64_t*)0x7fff001fee70 = v9871;

    // 0x140217132: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fee6f = t703;
    *(uint8_t*)0x7fff001fee6e = t704;
    *(uint8_t*)0x7fff001fee6d = t705;
    *(uint8_t*)0x7fff001fee6c = t706;
    *(uint8_t*)0x7fff001fee6b = t707;
    *(uint8_t*)0x7fff001fee6a = t708;
    *(uint8_t*)0x7fff001fee69 = t709;
    *(uint64_t*)0x7fff001fee68 = v9886;

    // 0x140217136: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v9527;

    // 0x140217192: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3439e41992c3f028;

    // 0x140217244: mov ebx, edx
    *(bytes<0>*)<sym> = t710;

    // 0x140217246: and ebx, edi
    *(bytes<0>*)<sym> = t711;

    // 0x140217289: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee97 = t712;
    *(uint8_t*)0x7fff001fee96 = t713;
    *(uint8_t*)0x7fff001fee95 = t714;
    *(uint8_t*)0x7fff001fee94 = t715;
    *(uint8_t*)0x7fff001fee93 = t716;
    *(uint8_t*)0x7fff001fee92 = t717;
    *(uint8_t*)0x7fff001fee91 = t718;
    *(uint64_t*)0x7fff001fee90 = v10295;

    // 0x14021729d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x3d;
    *(uint64_t*)0x7fff001fee80 = v10310;

    // 0x1402172a9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10323;

    // 0x1402172b9: mov qword ptr [r13 + rcx], r9
    *(uint8_t*)0x7fff001fee5f = t719;
    *(uint8_t*)0x7fff001fee5e = t720;
    *(uint8_t*)0x7fff001fee5d = t721;
    *(uint8_t*)0x7fff001fee5c = t722;
    *(uint8_t*)0x7fff001fee5b = t723;
    *(uint8_t*)0x7fff001fee5a = t724;
    *(uint8_t*)0x7fff001fee59 = t725;
    *(uint64_t*)0x7fff001fee58 = v10338;

    // 0x1402172dc: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x145a8f47efc4932a;

    // 0x14021736d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t726;
    *(uint8_t*)0x7fff001feebe = t727;
    *(uint8_t*)0x7fff001feebd = t728;
    *(uint8_t*)0x7fff001feebc = t729;
    *(uint8_t*)0x7fff001feebb = t730;
    *(uint8_t*)0x7fff001feeba = t731;
    *(uint8_t*)0x7fff001feeb9 = t732;
    *(uint64_t*)0x7fff001feeb8 = v10536;

    // 0x140217371: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001fef47 = t733;
    *(uint8_t*)0x7fff001fef46 = t734;
    *(uint8_t*)0x7fff001fef45 = t735;
    *(uint8_t*)0x7fff001fef44 = t736;
    *(uint8_t*)0x7fff001fef43 = t737;
    *(uint8_t*)0x7fff001fef42 = t738;
    *(uint8_t*)0x7fff001fef41 = t739;
    *(uint64_t*)0x7fff001fef40 = v10565;

    // 0x140217379: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001ff057 = t740;
    *(uint8_t*)0x7fff001ff056 = t741;
    *(uint8_t*)0x7fff001ff055 = t742;
    *(uint8_t*)0x7fff001ff054 = t743;
    *(uint8_t*)0x7fff001ff053 = t744;
    *(uint8_t*)0x7fff001ff052 = t745;
    *(uint8_t*)0x7fff001ff051 = t746;
    *(uint64_t*)0x7fff001ff050 = v10399;

    // 0x14021739c: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff05f = t747;
    *(uint8_t*)0x7fff001ff05e = t748;
    *(uint8_t*)0x7fff001ff05d = t749;
    *(uint8_t*)0x7fff001ff05c = t750;
    *(uint8_t*)0x7fff001ff05b = t751;
    *(uint8_t*)0x7fff001ff05a = t752;
    *(uint8_t*)0x7fff001ff059 = t753;
    *(uint64_t*)0x7fff001ff058 = v10617;

    // 0x1402173bf: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff067 = t754;
    *(uint8_t*)0x7fff001ff066 = t755;
    *(uint8_t*)0x7fff001ff065 = t756;
    *(uint8_t*)0x7fff001ff064 = t757;
    *(uint8_t*)0x7fff001ff063 = t758;
    *(uint8_t*)0x7fff001ff062 = t759;
    *(uint8_t*)0x7fff001ff061 = t760;
    *(uint64_t*)0x7fff001ff060 = v10660;

    // 0x140395bf3: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x39;
    *(uint8_t*)0x7fff001feeb1 = 0x5b;
    *(uint64_t*)0x7fff001feeb0 = 0x140395bf8;
```
