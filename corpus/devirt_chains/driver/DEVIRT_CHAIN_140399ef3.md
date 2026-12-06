# Devirtualized pseudocode — chain driver_140399ef3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140399ef3` |
| seed | `0x2f58c2774f5c49c3` |
| insns_emulated | `3467` |
| expected_insns | `1017` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x82d64af29ae08304` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 993 |
| raw mem_writes | 5894 |
| stmts after lifting | 2255 |
| constant-only writes before fold | 1246 |
| constant-only writes after fold  | 1246 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 563 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x82d64af29ae07098
   rcx = 0xf41b50660d318485
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x82d64af29ae08306
```

## CSE common sub-expressions

```
    t1 = (v3914 ^ v3912)
    t2 = (v3918 * v3912)
    t3 = (v3929 >> 0x3c)
    t4 = (v3938 >> 0x20)
    t5 = (v3940 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
    t6 = (v3947 ^ v3925)
    t7 = (v3972 * v3912)
    t8 = (v3985 ^ v3983)
    t9 = (v3987 * v3983)
   t10 = (v3998 >> 0x3c)
   t11 = (v4007 >> 0x20)
   t12 = (v4009 >> (zext<64>(extract<7:0>(v4000)) & 0x3f))
   t13 = (v4016 ^ v3994)
   t14 = (v4023 * v3983)
   t15 = (v4030 ^ v3979)
   t16 = (v4043 ^ v4041)
   t17 = (v4045 * v4041)
   t18 = (v4056 >> 0x3c)
   t19 = (v4065 >> 0x20)
   t20 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
   t21 = (v4081 ^ v4034)
   t22 = (v4074 ^ v4052)
   t23 = (v4103 * v4041)
   t24 = (v4110 ^ v3979)
   t25 = (v4123 ^ v4121)
   t26 = (v4138 * v4121)
   t27 = (v4149 >> 0x3c)
   t28 = (v4158 >> 0x20)
   t29 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
   t30 = (v4174 ^ v4114)
   t31 = (v4167 ^ v4145)
   t32 = (v4196 * v4121)
   t33 = (v4203 ^ v3979)
   t34 = (v4214 ^ v4207)
   t35 = (v4298 | v4090)
   t36 = (v4300 | v4223)
   t37 = concat(0x0, ((v4319 == 1) ? 0x1 : 0x0))
   t38 = (v4327 ^ v4325)
   t39 = (v4329 * v4325)
   t40 = (v4340 >> 0x3c)
   t41 = (v4349 >> 0x20)
   t42 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
   t43 = (v4358 ^ v4336)
   t44 = (v4383 * v4325)
   t45 = (v4390 ^ v3979)
   t46 = (v4430 + v4422)
   t47 = (v4448 ^ v4446)
   t48 = (v4450 * v4446)
   t49 = (v4461 >> 0x3c)
   t50 = (v4470 >> 0x20)
   t51 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t52 = (v4479 ^ v4457)
   t53 = (v4494 * v4446)
   t54 = (v4507 ^ v4505)
   t55 = (v4509 * v4505)
   t56 = (v4520 >> 0x3c)
   t57 = (v4529 >> 0x20)
   t58 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
   t59 = (v4538 ^ v4516)
   t60 = (v4545 * v4505)
   t61 = (v4501 ^ v4552)
   t62 = (v4563 ^ v4556)
   t63 = (v4574 ^ v4572)
   t64 = (v4576 * v4572)
   t65 = (v4587 >> 0x3c)
   t66 = (v4596 >> 0x20)
   t67 = (v4598 >> (zext<64>(extract<7:0>(v4589)) & 0x3f))
   t68 = (v4605 ^ v4583)
   t69 = (v4612 * v4572)
   t70 = (v4619 ^ v4552)
   t71 = (v4632 ^ v4630)
   t72 = (v4634 * v4630)
   t73 = (v4645 >> 0x3c)
   t74 = (v4654 >> 0x20)
   t75 = (v4656 >> (zext<64>(extract<7:0>(v4647)) & 0x3f))
   t76 = (v4670 ^ v4623)
   t77 = (v4672 | v4565)
   t78 = (v4663 ^ v4641)
   t79 = (v4686 * v4630)
   t80 = (v4693 ^ v4552)
   t81 = (v4704 ^ v4697)
   t82 = (v4706 | v4679)
   t83 = concat(0x0, ((v4765 == 1) ? 0x1 : 0x0))
   t84 = (v4771 ^ v4769)
   t85 = (v4773 * v4769)
   t86 = (v4784 >> 0x3c)
   t87 = (v4793 >> 0x20)
   t88 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
   t89 = (v4802 ^ v4780)
   t90 = (v4816 * v4769)
   t91 = (v4823 ^ v4552)
   t92 = (v4852 ^ v4850)
   t93 = (v4854 * v4850)
   t94 = (v4865 >> 0x3c)
   t95 = (v4874 >> 0x20)
   t96 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t97 = (v4890 + v4842)
   t98 = (v4883 ^ v4861)
   t99 = (v4900 * v4850)
  t100 = (v4913 ^ v4911)
  t101 = (v4915 * v4911)
  t102 = (v4926 >> 0x3c)
  t103 = (v4935 >> 0x20)
  t104 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
  t105 = (v4944 ^ v4922)
  t106 = (v4951 * v4911)
  t107 = (v4907 ^ v4958)
  t108 = (v4969 ^ v4962)
  t109 = (v4980 ^ v4978)
  t110 = (v4982 * v4978)
  t111 = (v4993 >> 0x3c)
  t112 = (v5002 >> 0x20)
  t113 = (v5004 >> (zext<64>(extract<7:0>(v4995)) & 0x3f))
  t114 = (v5011 ^ v4989)
  t115 = (v5018 * v4978)
  t116 = (v5025 ^ v4958)
  t117 = (v5038 ^ v5036)
  t118 = (v5040 * v5036)
  t119 = (v5051 >> 0x3c)
  t120 = (v5060 >> 0x20)
  t121 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
  t122 = (v5076 ^ v5029)
  t123 = (v5078 | v4971)
  t124 = (v5069 ^ v5047)
  t125 = (v5092 * v5036)
  t126 = (v5099 ^ v4958)
  t127 = (v5110 ^ v5103)
  t128 = (v5112 | v5085)
  t129 = concat(0x0, ((v5187 == 1) ? 0x1 : 0x0))
  t130 = (v5204 ^ v5202)
  t131 = (v5206 * v5202)
  t132 = (v5217 >> 0x3c)
  t133 = (v5226 >> 0x20)
  t134 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
  t135 = (v5235 ^ v5213)
  t136 = (v5242 * v5202)
  t137 = (v5249 ^ v4958)
  t138 = (v5292 + v5284)
  t139 = (v5379 - v5385)
  t140 = (v5387 + v5395)
  t141 = (v5539 - v5383)
  t142 = (v5541 - v5433)
  t143 = (v5606 + v5669)
  t144 = (v5750 & v5735)
  t145 = (v5752 + v5752)
  t146 = (v4444 + v5735)
  t147 = (v5767 - v5759)
  t148 = (v5779 - v5781)
  t149 = (v5769 & v5797)
  t150 = (v5806 >> 0x22)
  t151 = (v5737 >> 0x21)
  t152 = zext<?>(v5822)
  t153 = (v5771 & v5797)
  t154 = concat(0x0, (((~(v5846) & ~(v5850)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5854)
  t156 = zext<?>(v5870)
  t157 = zext<?>(v5879)
  t158 = zext<?>(v5888)
  t159 = (v5889 << 0x22)
  t160 = (v5897 | v5830)
  t161 = (v5922 - v5781)
  t162 = (v6082 & v6078)
  t163 = (v6080 >> 0x1b)
  t164 = (v6102 & v6078)
  t165 = (v6301 ^ v6288)
  t166 = (v6321 - v6303)
  t167 = concat(extract<63:8>(v6288), 0x1)
  t168 = concat(extract<63:8>(v6288), 0x57)
  t169 = (v6356 + v6303)
  t170 = (v6400 >> 0x36)
  t171 = (v6653 - v6646)
  t172 = (v7282 - v7280)
  t173 = (v7292 + v7284)
  t174 = (v7302 | v4083)
  t175 = (v7304 | v4176)
  t176 = concat(0x995ec93be2f725, ((v7327 == 0) ? 0x1 : 0x0))
  t177 = concat(0x995ec93be2f725, (((v7327 == 0) ? 0x1 : 0x0) | 0x1))
  t178 = concat(0x995ec93be2f725, ((((v7327 == 0) ? 0x1 : 0x0) | 0x1) & 0x57))
  t179 = zext<?>(v7453)
  t180 = (v7294 * v7458)
  t181 = (v7430 + v7465)
  t182 = (v7490 - v7492)
  t183 = (v7494 * v7458)
  t184 = (v7502 + v7492)
  t185 = (v7527 - v7525)
  t186 = (v7537 - v7525)
  t187 = (v7529 + v7547)
  t188 = (v7559 - v6646)
  t189 = (v7593 + v7601)
  t190 = (v7690 - v7670)
  t191 = (v7712 - v7670)
  t192 = (v7821 + v4394)
  t193 = (v8212 * v8210)
  t194 = (v8218 >> 0x20)
  t195 = (v8227 >> 0x3c)
  t196 = (v8220 >> (zext<64>(extract<7:0>(v8229)) & 0x3f))
  t197 = (v8236 ^ v8214)
  t198 = (v8243 * v8210)
  t199 = (v8250 ^ v8078)
  t200 = (v8274 * v8254)
  t201 = (v8280 ^ v8078)
  t202 = (v8282 ^ v8276)
  t203 = (v8254 * v8208)
  t204 = (v8300 - v8296)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v4083)
  t290 = extract<55:48>(v4083)
  t291 = extract<47:40>(v4083)
  t292 = extract<39:32>(v4083)
  t293 = extract<31:24>(v4083)
  t294 = extract<23:16>(v4083)
  t295 = extract<15:8>(v4083)
  t296 = extract<63:56>(v3916)
  t297 = extract<55:48>(v3916)
  t298 = extract<47:40>(v3916)
  t299 = extract<39:32>(v3916)
  t300 = extract<31:24>(v3916)
  t301 = extract<23:16>(v3916)
  t302 = extract<15:8>(v3916)
  t303 = extract<63:56>(v4176)
  t304 = extract<55:48>(v4176)
  t305 = extract<47:40>(v4176)
  t306 = extract<39:32>(v4176)
  t307 = extract<31:24>(v4176)
  t308 = extract<23:16>(v4176)
  t309 = extract<15:8>(v4176)
  t310 = extract<63:56>(v4216)
  t311 = extract<55:48>(v4216)
  t312 = extract<47:40>(v4216)
  t313 = extract<39:32>(v4216)
  t314 = extract<31:24>(v4216)
  t315 = extract<23:16>(v4216)
  t316 = extract<15:8>(v4216)
  t317 = extract<63:56>(v4394)
  t318 = extract<55:48>(v4394)
  t319 = extract<47:40>(v4394)
  t320 = extract<39:32>(v4394)
  t321 = extract<31:24>(v4394)
  t322 = extract<23:16>(v4394)
  t323 = extract<15:8>(v4394)
  t324 = extract<63:56>(v5541)
  t325 = extract<55:48>(v5541)
  t326 = extract<47:40>(v5541)
  t327 = extract<39:32>(v5541)
  t328 = extract<31:24>(v5541)
  t329 = extract<23:16>(v5541)
  t330 = extract<15:8>(v5541)
  t331 = extract<63:56>(v4444)
  t332 = extract<55:48>(v4444)
  t333 = extract<47:40>(v4444)
  t334 = extract<39:32>(v4444)
  t335 = extract<31:24>(v4444)
  t336 = extract<23:16>(v4444)
  t337 = extract<15:8>(v4444)
  t338 = (extract<31:0>(v5815) & 0x661bbca)
  t339 = (v5830 - v5799)
  t340 = (extract<31:0>(v5852) | v5822)
  t341 = (v5799 - v5735)
  t342 = (extract<31:0>(v5808) + zext<?>(v5864))
  t343 = (v5870 - v5854)
  t344 = (v5879 + 0x2330dde5)
  t345 = extract<63:56>(v5904)
  t346 = extract<55:48>(v5904)
  t347 = extract<47:40>(v5904)
  t348 = extract<39:32>(v5904)
  t349 = extract<31:24>(v5904)
  t350 = extract<23:16>(v5904)
  t351 = extract<15:8>(v5904)
  t352 = extract<63:56>(v5781)
  t353 = extract<55:48>(v5781)
  t354 = extract<47:40>(v5781)
  t355 = extract<39:32>(v5781)
  t356 = extract<31:24>(v5781)
  t357 = extract<23:16>(v5781)
  t358 = extract<15:8>(v5781)
  t359 = extract<63:56>(v6029)
  t360 = extract<55:48>(v6029)
  t361 = extract<47:40>(v6029)
  t362 = extract<39:32>(v6029)
  t363 = extract<31:24>(v6029)
  t364 = extract<23:16>(v6029)
  t365 = extract<15:8>(v6029)
  t366 = extract<63:56>(v6288)
  t367 = extract<55:48>(v6288)
  t368 = extract<47:40>(v6288)
  t369 = extract<39:32>(v6288)
  t370 = extract<31:24>(v6288)
  t371 = extract<23:16>(v6288)
  t372 = extract<15:8>(v6288)
  t373 = extract<63:56>(v6303)
  t374 = extract<55:48>(v6303)
  t375 = extract<47:40>(v6303)
  t376 = extract<39:32>(v6303)
  t377 = extract<31:24>(v6303)
  t378 = extract<23:16>(v6303)
  t379 = extract<15:8>(v6303)
  t380 = extract<63:56>(v6360)
  t381 = extract<55:48>(v6360)
  t382 = extract<47:40>(v6360)
  t383 = extract<39:32>(v6360)
  t384 = extract<31:24>(v6360)
  t385 = extract<23:16>(v6360)
  t386 = extract<15:8>(v6360)
  t387 = extract<63:56>(v6516)
  t388 = extract<55:48>(v6516)
  t389 = extract<47:40>(v6516)
  t390 = extract<39:32>(v6516)
  t391 = extract<31:24>(v6516)
  t392 = extract<23:16>(v6516)
  t393 = extract<15:8>(v6516)
  t394 = extract<63:56>(v6533)
  t395 = extract<55:48>(v6533)
  t396 = extract<47:40>(v6533)
  t397 = extract<39:32>(v6533)
  t398 = extract<31:24>(v6533)
  t399 = extract<23:16>(v6533)
  t400 = extract<15:8>(v6533)
  t401 = extract<63:56>(v7357)
  t402 = extract<55:48>(v7357)
  t403 = extract<47:40>(v7357)
  t404 = extract<39:32>(v7357)
  t405 = extract<31:24>(v7357)
  t406 = extract<23:16>(v7357)
  t407 = extract<15:8>(v7357)
  t408 = extract<63:56>(v7370)
  t409 = extract<55:48>(v7370)
  t410 = extract<47:40>(v7370)
  t411 = extract<39:32>(v7370)
  t412 = extract<31:24>(v7370)
  t413 = extract<23:16>(v7370)
  t414 = extract<15:8>(v7370)
  t415 = extract<63:56>(v6787)
  t416 = extract<55:48>(v6787)
  t417 = extract<47:40>(v6787)
  t418 = extract<39:32>(v6787)
  t419 = extract<31:24>(v6787)
  t420 = extract<23:16>(v6787)
  t421 = extract<15:8>(v6787)
  t422 = ((((v7327 == 0) ? 0x1 : 0x0) | 0x1) & 0x57)
  t423 = zext<?>(v7452)
  t424 = extract<63:56>(v7469)
  t425 = extract<55:48>(v7469)
  t426 = extract<47:40>(v7469)
  t427 = extract<39:32>(v7469)
  t428 = extract<31:24>(v7469)
  t429 = extract<23:16>(v7469)
  t430 = extract<15:8>(v7469)
  t431 = extract<63:56>(v7506)
  t432 = extract<55:48>(v7506)
  t433 = extract<47:40>(v7506)
  t434 = extract<39:32>(v7506)
  t435 = extract<31:24>(v7506)
  t436 = extract<23:16>(v7506)
  t437 = extract<15:8>(v7506)
  t438 = extract<63:56>(v7829)
  t439 = extract<55:48>(v7829)
  t440 = extract<47:40>(v7829)
  t441 = extract<39:32>(v7829)
  t442 = extract<31:24>(v7829)
  t443 = extract<23:16>(v7829)
  t444 = extract<15:8>(v7829)
  t445 = extract<63:56>(v8092)
  t446 = extract<55:48>(v8092)
  t447 = extract<47:40>(v8092)
  t448 = extract<39:32>(v8092)
  t449 = extract<31:24>(v8092)
  t450 = extract<23:16>(v8092)
  t451 = extract<15:8>(v8092)
  t452 = extract<63:56>(v8122)
  t453 = extract<55:48>(v8122)
  t454 = extract<47:40>(v8122)
  t455 = extract<39:32>(v8122)
  t456 = extract<31:24>(v8122)
  t457 = extract<23:16>(v8122)
  t458 = extract<15:8>(v8122)
  t459 = extract<7:0>(v8302)
  t460 = (0x2 * extract<7:0>(v8302))
  t461 = (0x3 * extract<7:0>(v8302))
  t462 = (0x4 * extract<7:0>(v8302))
  t463 = (0x5 * extract<7:0>(v8302))
  t464 = (0x6 * extract<7:0>(v8302))
  t465 = (0x7 * extract<7:0>(v8302))
  t466 = (0x8 * extract<7:0>(v8302))
  t467 = (0x9 * extract<7:0>(v8302))
  t468 = (0xa * extract<7:0>(v8302))
  t469 = (0xb * extract<7:0>(v8302))
  t470 = (0xc * extract<7:0>(v8302))
  t471 = (0xd * extract<7:0>(v8302))
  t472 = (0xe * extract<7:0>(v8302))
  t473 = (0xf * extract<7:0>(v8302))
  t474 = (0x10 * extract<7:0>(v8302))
  t475 = (0x11 * extract<7:0>(v8302))
  t476 = (0x12 * extract<7:0>(v8302))
  t477 = (0x13 * extract<7:0>(v8302))
  t478 = (0x14 * extract<7:0>(v8302))
  t479 = (0x15 * extract<7:0>(v8302))
  t480 = (0x16 * extract<7:0>(v8302))
  t481 = (0x17 * extract<7:0>(v8302))
  t482 = (0x18 * extract<7:0>(v8302))
  t483 = (0x19 * extract<7:0>(v8302))
  t484 = (0x1a * extract<7:0>(v8302))
  t485 = (0x1b * extract<7:0>(v8302))
  t486 = (0x1c * extract<7:0>(v8302))
  t487 = (0x1d * extract<7:0>(v8302))
  t488 = (0x1e * extract<7:0>(v8302))
  t489 = (0x1f * extract<7:0>(v8302))
  t490 = (0x20 * extract<7:0>(v8302))
  t491 = (0x21 * extract<7:0>(v8302))
  t492 = (0x22 * extract<7:0>(v8302))
  t493 = (0x23 * extract<7:0>(v8302))
  t494 = (0x24 * extract<7:0>(v8302))
  t495 = (0x25 * extract<7:0>(v8302))
  t496 = (0x26 * extract<7:0>(v8302))
  t497 = (0x27 * extract<7:0>(v8302))
  t498 = (0x28 * extract<7:0>(v8302))
  t499 = (0x29 * extract<7:0>(v8302))
  t500 = (0x2a * extract<7:0>(v8302))
  t501 = (0x2b * extract<7:0>(v8302))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ba546c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406b61a0: mov rbp, rsp
    rbp = v2770;

    // 0x1406b61aa: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1406b61d5: mov r8, rcx
    r8 = v2825;

    // 0x1406b61d8: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1406b61f4: mov rcx, rdx
    rcx = v2829;

    // 0x1406b61f7: mov rdi, rdx
    rdi = v2829;

    // 0x1406b6291: add rsi, rax
    rsi = v2900;

    // 0x1406b62a8: mov r9, rdx
    r9 = v2988;

    // 0x1406b62bf: sub rcx, rax
    rcx = v3051;

    // 0x1406b62da: add rsi, rax
    rsi = v3092;

    // 0x1406b62dd: add rsi, rdx
    rsi = v3100;

    // 0x1406b6311: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1406b6319: mov rcx, rax
    rcx = v3163;

    // 0x1406b631c: mov r14, rax
    r14 = v3163;

    // 0x1406b632d: mov rax, rcx
    rax = v3169;

    // 0x1406b6333: mov rsi, rax
    rsi = v3180;

    // 0x1406b6336: mov rdi, rdx
    rdi = v3181;

    // 0x1406b6360: add rax, rsi
    rax = v3185;

    // 0x1406b636f: add rcx, rax
    rcx = v3237;

    // 0x1406b637f: add rsi, rsi
    rsi = v3249;

    // 0x1406b6382: mov rdi, rcx
    rdi = v3239;

    // 0x1406b6385: sub rcx, rsi
    rcx = v3239;

    // 0x1406b638b: mov r15, rax
    r15 = v3221;

    // 0x1406b639f: mov rsi, rax
    rsi = v3221;

    // 0x1406b63d6: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1406b63de: lea rax, [r10 + r11]
    rax = v3129;

    // 0x1406b63e9: mov rdx, r15
    rdx = v3383;

    // 0x1406b6413: sub rdx, rcx
    rdx = v3453;

    // 0x1406b6426: add r10, r11
    r10 = v3483;

    // 0x1406b6429: add r10, rcx
    r10 = v3491;

    // 0x1406b643d: add rcx, rax
    rcx = v3509;

    // 0x1406b6451: mov rsi, r14
    rsi = v3167;

    // 0x1406b6454: xor rsi, rax
    rsi = v3540;

    // 0x1406b645b: mov rcx, rsi
    rcx = v3551;

    // 0x1406b6462: mov rdx, rsi
    rdx = v3551;

    // 0x1406b6476: mov r10, r14
    r10 = v3167;

    // 0x1406b6479: xor r10, rdi
    r10 = v3580;

    // 0x1406b6480: mov rcx, r10
    rcx = v3591;

    // 0x1406b6487: mov r11, r10
    r11 = v3591;

    // 0x1406b64b9: mov rdi, r14
    rdi = v3167;

    // 0x1406b64bc: xor rdi, rsi
    rdi = v3659;

    // 0x1406b64c3: mov rcx, rdi
    rcx = v3670;

    // 0x1406b64ca: mov r10, rdi
    r10 = v3670;

    // 0x1406b64f5: mov r10, r14
    r10 = v3167;

    // 0x1406b64fc: xor r10, rsi
    r10 = v3726;

    // 0x1406b6503: mov rcx, r10
    rcx = v3748;

    // 0x1406b650a: mov r11, r10
    r11 = v3748;

    // 0x1406b653e: mov r10, r14
    r10 = v3167;

    // 0x1406b6541: xor r10, rdi
    r10 = v3820;

    // 0x1406b6548: mov rcx, r10
    rcx = v3831;

    // 0x1406b654f: mov r11, r10
    r11 = v3831;

    // 0x1406b6575: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1406b657a: mov r9, r12
    r9 = v2673;

    // 0x1406b658b: mov r10, rcx
    r10 = v3897;

    // 0x1406b658e: mov r14, rcx
    r14 = v3897;

    // 0x1406b6591: xor r10, rdi
    r10 = t1;

    // 0x1406b6594: imul r10, rdi
    r10 = t2;

    // 0x1406b6598: mov rcx, r10
    rcx = v3925;

    // 0x1406b659b: shr rcx, 0x3c
    rcx = t3;

    // 0x1406b659f: mov rdx, r10
    rdx = v3925;

    // 0x1406b65a2: shr rdx, 0x20
    rdx = t4;

    // 0x1406b65a6: shr rdx, cl
    rdx = t5;

    // 0x1406b65af: xor rdx, r10
    rdx = t6;

    // 0x1406b65b2: imul rdx, rdi
    rdx = t7;

    // 0x1406b65c0: mov r10, r14
    r10 = v3916;

    // 0x1406b65c3: xor r10, rsi
    r10 = t8;

    // 0x1406b65c6: imul r10, rsi
    r10 = t9;

    // 0x1406b65ca: mov rcx, r10
    rcx = v3994;

    // 0x1406b65cd: shr rcx, 0x3c
    rcx = t10;

    // 0x1406b65d1: mov rdi, r10
    rdi = v3994;

    // 0x1406b65d4: shr rdi, 0x20
    rdi = t11;

    // 0x1406b65d8: shr rdi, cl
    rdi = t12;

    // 0x1406b65db: xor rdi, r10
    rdi = t13;

    // 0x1406b65de: imul rdi, rsi
    rdi = t14;

    // 0x1406b65e2: xor rdi, rdx
    rdi = t15;

    // 0x1406b65ef: mov r11, r14
    r11 = v3916;

    // 0x1406b65f2: xor r11, r10
    r11 = t16;

    // 0x1406b65f5: imul r11, r10
    r11 = t17;

    // 0x1406b65f9: mov rcx, r11
    rcx = v4052;

    // 0x1406b65fc: shr rcx, 0x3c
    rcx = t18;

    // 0x1406b6600: mov rsi, r11
    rsi = v4052;

    // 0x1406b6603: shr rsi, 0x20
    rsi = t19;

    // 0x1406b6607: shr rsi, cl
    rsi = t20;

    // 0x1406b6614: xor rcx, rdi
    rcx = t21;

    // 0x1406b6617: mov r15, rcx
    r15 = v4083;

    // 0x1406b6621: xor rsi, r11
    rsi = t22;

    // 0x1406b6624: imul rsi, r10
    rsi = t23;

    // 0x1406b6628: xor rsi, rdx
    rsi = t24;

    // 0x1406b6635: mov r10, r14
    r10 = v3916;

    // 0x1406b6638: mov r12, r14
    r12 = v3916;

    // 0x1406b663f: xor r10, rdi
    r10 = t25;

    // 0x1406b6642: imul r10, rdi
    r10 = t26;

    // 0x1406b6646: mov rcx, r10
    rcx = v4145;

    // 0x1406b6649: shr rcx, 0x3c
    rcx = t27;

    // 0x1406b664d: mov r11, r10
    r11 = v4145;

    // 0x1406b6650: shr r11, 0x20
    r11 = t28;

    // 0x1406b6654: shr r11, cl
    r11 = t29;

    // 0x1406b6661: xor rcx, rsi
    rcx = t30;

    // 0x1406b6664: mov r14, rcx
    r14 = v4176;

    // 0x1406b666e: xor r11, r10
    r11 = t31;

    // 0x1406b6671: imul r11, rdi
    r11 = t32;

    // 0x1406b6675: xor r11, rdx
    r11 = t33;

    // 0x1406b6682: xor rcx, r11
    rcx = t34;

    // 0x1406b6685: mov r10, rcx
    r10 = v4216;

    // 0x1406b66b5: sub rsi, r8
    rsi = v4284;

    // 0x1406b66bc: mov rcx, r14
    rcx = v4183;

    // 0x1406b66bf: or rcx, r15
    rcx = t35;

    // 0x1406b66c4: or rcx, r10
    rcx = t36;

    // 0x1406b66c7: sete dil
    rdi = t37;

    // 0x1406b66cb: mov r11, rdi
    r11 = v4321;

    // 0x1406b66d8: mov r10, r12
    r10 = v4125;

    // 0x1406b66db: xor r10, rdi
    r10 = t38;

    // 0x1406b66de: imul r10, rdi
    r10 = t39;

    // 0x1406b66e2: mov rcx, r10
    rcx = v4336;

    // 0x1406b66e5: shr rcx, 0x3c
    rcx = t40;

    // 0x1406b66e9: mov rbx, r10
    rbx = v4336;

    // 0x1406b66ec: shr rbx, 0x20
    rbx = t41;

    // 0x1406b66f0: shr rbx, cl
    rbx = t42;

    // 0x1406b66fd: xor rbx, r10
    rbx = t43;

    // 0x1406b6700: imul rbx, rdi
    rbx = t44;

    // 0x1406b6704: xor rbx, rdx
    rbx = t45;

    // 0x1406b670e: add rsi, r8
    rsi = v4236;

    // 0x1406b6711: mov rcx, rbx
    rcx = v4394;

    // 0x1406b6714: sub rcx, rsi
    rcx = v4420;

    // 0x1406b6721: add rax, rcx
    rax = t46;

    // 0x1406b6728: mov r15, qword ptr [r9 + 0x88]
    r15 = v2058;

    // 0x1406b6739: mov r9, r15
    r9 = v4444;

    // 0x1406b673c: xor r9, rdx
    r9 = t47;

    // 0x1406b673f: imul r9, rdx
    r9 = t48;

    // 0x1406b6743: mov rcx, r9
    rcx = v4457;

    // 0x1406b6746: shr rcx, 0x3c
    rcx = t49;

    // 0x1406b674a: mov rdi, r9
    rdi = v4457;

    // 0x1406b674d: shr rdi, 0x20
    rdi = t50;

    // 0x1406b6751: shr rdi, cl
    rdi = t51;

    // 0x1406b6754: add rax, rsi
    rax = v4412;

    // 0x1406b6757: xor rdi, r9
    rdi = t52;

    // 0x1406b675a: imul rdi, rdx
    rdi = t53;

    // 0x1406b6768: mov r9, r15
    r9 = v4444;

    // 0x1406b676b: xor r9, rdx
    r9 = t54;

    // 0x1406b676e: imul r9, rdx
    r9 = t55;

    // 0x1406b6772: mov rcx, r9
    rcx = v4516;

    // 0x1406b6775: shr rcx, 0x3c
    rcx = t56;

    // 0x1406b6779: mov rsi, r9
    rsi = v4516;

    // 0x1406b677c: shr rsi, 0x20
    rsi = t57;

    // 0x1406b6780: shr rsi, cl
    rsi = t58;

    // 0x1406b6783: xor rsi, r9
    rsi = t59;

    // 0x1406b6786: imul rsi, rdx
    rsi = t60;

    // 0x1406b678a: xor rdi, rsi
    rdi = t61;

    // 0x1406b6797: xor rdx, rdi
    rdx = t62;

    // 0x1406b67a4: mov r10, r15
    r10 = v4444;

    // 0x1406b67a7: xor r10, r9
    r10 = t63;

    // 0x1406b67aa: imul r10, r9
    r10 = t64;

    // 0x1406b67ae: mov rcx, r10
    rcx = v4583;

    // 0x1406b67b1: shr rcx, 0x3c
    rcx = t65;

    // 0x1406b67b5: mov rdi, r10
    rdi = v4583;

    // 0x1406b67b8: shr rdi, 0x20
    rdi = t66;

    // 0x1406b67bc: shr rdi, cl
    rdi = t67;

    // 0x1406b67bf: xor rdi, r10
    rdi = t68;

    // 0x1406b67c2: imul rdi, r9
    rdi = t69;

    // 0x1406b67c6: xor rdi, rsi
    rdi = t70;

    // 0x1406b67d3: mov r10, r15
    r10 = v4444;

    // 0x1406b67d6: xor r10, r9
    r10 = t71;

    // 0x1406b67d9: imul r10, r9
    r10 = t72;

    // 0x1406b67dd: mov rcx, r10
    rcx = v4641;

    // 0x1406b67e0: shr rcx, 0x3c
    rcx = t73;

    // 0x1406b67e4: mov r11, r10
    r11 = v4641;

    // 0x1406b67e7: shr r11, 0x20
    r11 = t74;

    // 0x1406b67eb: shr r11, cl
    r11 = t75;

    // 0x1406b67f8: xor rcx, rdi
    rcx = t76;

    // 0x1406b67fb: or rcx, rdx
    rcx = t77;

    // 0x1406b67fe: xor r11, r10
    r11 = t78;

    // 0x1406b6801: imul r11, r9
    r11 = t79;

    // 0x1406b6805: xor r11, rsi
    r11 = t80;

    // 0x1406b6812: xor rdi, r11
    rdi = t81;

    // 0x1406b6815: mov r8, qword ptr [rbp - 0x10]
    r8 = v2988;

    // 0x1406b681c: mov r13, qword ptr [rbp - 0x48]
    r13 = v2792;

    // 0x1406b682d: sub rdx, rax
    rdx = v4726;

    // 0x1406b6842: or rdi, rcx
    rdi = t82;

    // 0x1406b6845: sete r12b
    r12 = t83;

    // 0x1406b6853: mov r10, r15
    r10 = v4444;

    // 0x1406b6856: xor r10, r9
    r10 = t84;

    // 0x1406b6859: imul r10, r9
    r10 = t85;

    // 0x1406b685d: mov rcx, r10
    rcx = v4780;

    // 0x1406b6860: shr rcx, 0x3c
    rcx = t86;

    // 0x1406b6864: mov rdi, r10
    rdi = v4780;

    // 0x1406b6867: shr rdi, 0x20
    rdi = t87;

    // 0x1406b686b: shr rdi, cl
    rdi = t88;

    // 0x1406b6871: xor rdi, r10
    rdi = t89;

    // 0x1406b6874: imul rdi, r9
    rdi = t90;

    // 0x1406b6878: xor rdi, rsi
    rdi = t91;

    // 0x1406b687b: sub rdi, rax
    rdi = v4827;

    // 0x1406b687e: sub rdi, rdx
    rdi = v4834;

    // 0x1406b688b: mov r10, r15
    r10 = v4444;

    // 0x1406b688e: xor r10, r8
    r10 = t92;

    // 0x1406b6891: imul r10, r8
    r10 = t93;

    // 0x1406b6895: mov rcx, r10
    rcx = v4861;

    // 0x1406b6898: shr rcx, 0x3c
    rcx = t94;

    // 0x1406b689c: mov r9, r10
    r9 = v4861;

    // 0x1406b689f: shr r9, 0x20
    r9 = t95;

    // 0x1406b68a3: shr r9, cl
    r9 = t96;

    // 0x1406b68b0: add rsi, rdi
    rsi = t97;

    // 0x1406b68b3: xor r9, r10
    r9 = t98;

    // 0x1406b68b6: imul r9, r8
    r9 = t99;

    // 0x1406b68c4: mov r10, r15
    r10 = v4444;

    // 0x1406b68c7: xor r10, r8
    r10 = t100;

    // 0x1406b68ca: imul r10, r8
    r10 = t101;

    // 0x1406b68ce: mov rcx, r10
    rcx = v4922;

    // 0x1406b68d1: shr rcx, 0x3c
    rcx = t102;

    // 0x1406b68d5: mov rdi, r10
    rdi = v4922;

    // 0x1406b68d8: shr rdi, 0x20
    rdi = t103;

    // 0x1406b68dc: shr rdi, cl
    rdi = t104;

    // 0x1406b68df: xor rdi, r10
    rdi = t105;

    // 0x1406b68e2: imul rdi, r8
    rdi = t106;

    // 0x1406b68e6: xor r9, rdi
    r9 = t107;

    // 0x1406b68f3: xor r8, r9
    r8 = t108;

    // 0x1406b6900: mov r11, r15
    r11 = v4444;

    // 0x1406b6903: xor r11, r10
    r11 = t109;

    // 0x1406b6906: imul r11, r10
    r11 = t110;

    // 0x1406b690a: mov rcx, r11
    rcx = v4989;

    // 0x1406b690d: shr rcx, 0x3c
    rcx = t111;

    // 0x1406b6911: mov r9, r11
    r9 = v4989;

    // 0x1406b6914: shr r9, 0x20
    r9 = t112;

    // 0x1406b6918: shr r9, cl
    r9 = t113;

    // 0x1406b691b: xor r9, r11
    r9 = t114;

    // 0x1406b691e: imul r9, r10
    r9 = t115;

    // 0x1406b6922: xor r9, rdi
    r9 = t116;

    // 0x1406b692f: mov r11, r15
    r11 = v4444;

    // 0x1406b6932: xor r11, r10
    r11 = t117;

    // 0x1406b6935: imul r11, r10
    r11 = t118;

    // 0x1406b6939: mov rcx, r11
    rcx = v5047;

    // 0x1406b693c: shr rcx, 0x3c
    rcx = t119;

    // 0x1406b6940: mov rbx, r11
    rbx = v5047;

    // 0x1406b6943: shr rbx, 0x20
    rbx = t120;

    // 0x1406b6947: shr rbx, cl
    rbx = t121;

    // 0x1406b6954: xor rcx, r9
    rcx = t122;

    // 0x1406b6957: or rcx, r8
    rcx = t123;

    // 0x1406b695a: xor rbx, r11
    rbx = t124;

    // 0x1406b695d: imul rbx, r10
    rbx = t125;

    // 0x1406b6961: xor rbx, rdi
    rbx = t126;

    // 0x1406b696e: xor r10, rbx
    r10 = t127;

    // 0x1406b697c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2827;

    // 0x1406b698a: add r8, rax
    r8 = v4486;

    // 0x1406b6997: sub r9, r8
    r9 = v5155;

    // 0x1406b69a6: or r10, rcx
    r10 = t128;

    // 0x1406b69ae: sete cl
    rcx = t129;

    // 0x1406b69b4: mov r14, rcx
    r14 = v5193;

    // 0x1406b69c1: mov r11, r15
    r11 = v4444;

    // 0x1406b69c4: xor r11, r10
    r11 = t130;

    // 0x1406b69c7: imul r11, r10
    r11 = t131;

    // 0x1406b69cb: mov rcx, r11
    rcx = v5213;

    // 0x1406b69ce: shr rcx, 0x3c
    rcx = t132;

    // 0x1406b69d2: mov rbx, r11
    rbx = v5213;

    // 0x1406b69d5: shr rbx, 0x20
    rbx = t133;

    // 0x1406b69d9: shr rbx, cl
    rbx = t134;

    // 0x1406b69dc: xor rbx, r11
    rbx = t135;

    // 0x1406b69df: imul rbx, r10
    rbx = t136;

    // 0x1406b69e3: xor rbx, rdi
    rbx = t137;

    // 0x1406b69e6: sub rbx, rax
    rbx = v5253;

    // 0x1406b69e9: sub rbx, rdx
    rbx = v5260;

    // 0x1406b69ec: sub rbx, rsi
    rbx = v5268;

    // 0x1406b69ef: sub rbx, r9
    rbx = v5276;

    // 0x1406b69fc: add rax, rbx
    rax = t138;

    // 0x1406b69ff: mov r10, qword ptr [rbp - 0x40]
    r10 = v2673;

    // 0x1406b6a03: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x1406b6a0d: add r8, rcx
    r8 = v5304;

    // 0x1406b6a10: add r8, r9
    r8 = v5317;

    // 0x1406b6a24: mov r11, r14
    r11 = v5200;

    // 0x1406b6a27: add rcx, rax
    rcx = v5335;

    // 0x1406b6a38: mov rsi, r13
    rsi = v4717;

    // 0x1406b6a3e: mov rdx, qword ptr [r10 + 8]
    rdx = v2048;

    // 0x1406b6a42: mov r13, r10
    r13 = v5302;

    // 0x1406b6a45: mov r14, qword ptr [rbp - 0x88]
    r14 = v2829;

    // 0x1406b6a50: sub rdx, rbx
    rdx = t139;

    // 0x1406b6a5d: add rdx, rax
    rdx = t140;

    // 0x1406b6a60: mov r9, qword ptr [rbp - 0x20]
    r9 = v3954;

    // 0x1406b6a7c: mov r10, rsi
    r10 = v5370;

    // 0x1406b6a7f: add r8, r9
    r8 = v5372;

    // 0x1406b6a82: mov rsi, rax
    rsi = v5413;

    // 0x1406b6a95: mov rax, qword ptr [rbp - 0x98]
    rax = v4365;

    // 0x1406b6a9c: or rax, qword ptr [rbp - 0xa0]
    rax = v4266;

    // 0x1406b6ac2: sub rdi, r9
    rdi = v5494;

    // 0x1406b6ac5: sub rdi, rcx
    rdi = v5513;

    // 0x1406b6ad5: mov rdi, qword ptr [r13 + 0xf8]
    rdi = v2053;

    // 0x1406b6adc: sub rdi, r14
    rdi = t141;

    // 0x1406b6ae6: sub rdi, r8
    rdi = t142;

    // 0x1406b6ae9: sub rdi, rcx
    rdi = v5560;

    // 0x1406b6aec: add rcx, r9
    rcx = v5407;

    // 0x1406b6aef: or r12, qword ptr [rbp - 0x90]
    r12 = v4736;

    // 0x1406b6afe: sub rdi, rsi
    rdi = v5568;

    // 0x1406b6b01: mov rax, rcx
    rax = v5576;

    // 0x1406b6b04: sub rdx, rcx
    rdx = v5397;

    // 0x1406b6b07: sub rdx, rsi
    rdx = v5616;

    // 0x1406b6b1e: add rax, rcx
    rax = v5634;

    // 0x1406b6b21: add rax, rsi
    rax = v5653;

    // 0x1406b6b2e: add rdi, rcx
    rdi = t143;

    // 0x1406b6b31: mov r9, qword ptr [rbp - 0x70]
    r9 = v5165;

    // 0x1406b6b39: sub rdx, rdi
    rdx = v5624;

    // 0x1406b6b3c: add rax, rdi
    rax = v5661;

    // 0x1406b6b47: add rax, rdx
    rax = v5693;

    // 0x1406b6b5b: mov rdi, r15
    rdi = v4444;

    // 0x1406b6b62: mov rax, r15
    rax = v4444;

    // 0x1406b6b65: and rax, rdx
    rax = t144;

    // 0x1406b6b68: add rax, rax
    rax = t145;

    // 0x1406b6b6b: lea rcx, [r15 + rdx]
    rcx = t146;

    // 0x1406b6b6f: mov rsi, rcx
    rsi = v5767;

    // 0x1406b6b72: sub rcx, rax
    rcx = t147;

    // 0x1406b6b75: mov r15, qword ptr [r13 + 0x30]
    r15 = v2050;

    // 0x1406b6b79: mov r10, qword ptr [r13 + 0x100]
    r10 = v2055;

    // 0x1406b6b80: sub r15, r10
    r15 = t148;

    // 0x1406b6b83: mov rax, qword ptr [rbp - 0x20]
    rax = v3954;

    // 0x1406b6b95: and rsi, rbx
    rsi = t149;

    // 0x1406b6b98: mov r8, rdi
    r8 = v5737;

    // 0x1406b6b9b: shr r8, 0x22
    r8 = t150;

    // 0x1406b6b9f: shr rdi, 0x21
    rdi = t151;

    // 0x1406b6ba3: and edi, 0x661bbca
    rdi = t152;

    // 0x1406b6ba9: and rcx, rbx
    rcx = t153;

    // 0x1406b6bb1: seta bl
    rbx = t154;

    // 0x1406b6bb4: or ebx, edi
    rbx = t155;

    // 0x1406b6bb9: adc r8d, 0
    r8 = t156;

    // 0x1406b6bbd: sub r8d, ebx
    r8 = t157;

    // 0x1406b6bc0: add r8d, 0x2330dde5
    r8 = t158;

    // 0x1406b6bc7: shl r8, 0x22
    r8 = t159;

    // 0x1406b6bcb: or r8, rcx
    r8 = t160;

    // 0x1406b6bd5: mov rcx, r8
    rcx = v5904;

    // 0x1406b6bdf: sub rcx, r10
    rcx = t161;

    // 0x1406b6be2: sub rcx, rax
    rcx = v5935;

    // 0x1406b6be5: sub r15, rax
    r15 = v5783;

    // 0x1406b6be8: add rax, r10
    rax = v5781;

    // 0x1406b6bf0: add rax, rcx
    rax = v5959;

    // 0x1406b6bf3: sub r15, rcx
    r15 = v5951;

    // 0x1406b6bf6: or r11, r9
    r11 = v5679;

    // 0x1406b6c00: mov rcx, r11
    rcx = v5987;

    // 0x1406b6c03: or rcx, r12
    rcx = v5584;

    // 0x1406b6c0e: add r15, rax
    r15 = v5971;

    // 0x1406b6c3c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3916;

    // 0x1406b6c40: mov r8, rbx
    r8 = v6080;

    // 0x1406b6c43: and r8, rax
    r8 = t162;

    // 0x1406b6c46: mov r9, qword ptr [rbp - 0x30]
    r9 = v3167;

    // 0x1406b6c4a: mov r11, r9
    r11 = v6091;

    // 0x1406b6c50: shr rbx, 0x1b
    rbx = t163;

    // 0x1406b6c54: and rbx, rax
    rbx = t164;

    // 0x1406b6c5e: mov rax, r11
    rax = v6095;

    // 0x1406b6c65: mov rcx, rax
    rcx = v6132;

    // 0x1406b6c6f: mov rdx, r11
    rdx = v6095;

    // 0x1406b6c76: mov rax, rdx
    rax = v6151;

    // 0x1406b6c7d: mov rsi, r9
    rsi = v6123;

    // 0x1406b6c84: mov r10, rsi
    r10 = v6166;

    // 0x1406b6c8b: add r10, rcx
    r10 = v6136;

    // 0x1406b6c8e: mov r12, r10
    r12 = v6179;

    // 0x1406b6c91: add r10, rax
    r10 = v6157;

    // 0x1406b6cae: mov r15, r10
    r15 = v6189;

    // 0x1406b6cb4: add r15, r15
    r15 = v6217;

    // 0x1406b6cb7: mov rax, r10
    rax = v6189;

    // 0x1406b6cba: add r10, rcx
    r10 = v6213;

    // 0x1406b6cbd: mov rcx, r13
    rcx = v5381;

    // 0x1406b6cc0: mov r13, r10
    r13 = v6234;

    // 0x1406b6cc3: sub r10, r15
    r10 = v6234;

    // 0x1406b6ce0: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x1406b6ceb: mov r15, qword ptr [rbp - 0x10]
    r15 = v6059;

    // 0x1406b6cef: xor r15, rax
    r15 = t165;

    // 0x1406b6cfa: sub rcx, r15
    rcx = t166;

    // 0x1406b6cfd: mov al, byte ptr [rbp - 0x38]
    rax = t167;

    // 0x1406b6d00: or al, byte ptr [rbp - 1]
    rax = t168;

    // 0x1406b6d0b: or r14, qword ptr [rbp - 0x78]
    r14 = v6342;

    // 0x1406b6d0f: imul rcx, r14
    rcx = v6323;

    // 0x1406b6d13: add rcx, r15
    rcx = t169;

    // 0x1406b6d2b: mov rax, qword ptr [rbp - 0x28]
    rax = v3916;

    // 0x1406b6d2f: shr rax, 0x36
    rax = t170;

    // 0x1406b6d37: mov r11, qword ptr [rbp - 0x30]
    r11 = v3167;

    // 0x1406b6d43: mov rbx, rdi
    rbx = v6206;

    // 0x1406b6d70: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x1406b6d74: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1406b6d86: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2883;

    // 0x1406b6d8d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6288;

    // 0x1406b6dc2: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3108;

    // 0x1406b6dc9: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3521;

    // 0x1406b6de3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3916;

    // 0x1406b6de7: sub rcx, rbx
    rcx = t171;

    // 0x1406b6dea: mov rax, rcx
    rax = v6655;

    // 0x1406b6ded: mov rdx, rcx
    rdx = v6655;

    // 0x1406b6dff: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2792;

    // 0x1406b6e09: sub rcx, rax
    rcx = v6682;

    // 0x1406b6e19: mov rcx, rdx
    rcx = v6665;

    // 0x1406b6e1c: sub rcx, rax
    rcx = v6708;

    // 0x1406b6e1f: add rax, rbx
    rax = v6646;

    // 0x1406b6e27: add rax, rsi
    rax = v6718;

    // 0x1406b6e2a: sub rcx, rsi
    rcx = v6710;

    // 0x1406b6e32: add rcx, rax
    rcx = v6730;

    // 0x1406b6e39: mov r9, qword ptr [rbp - 0x30]
    r9 = v3167;

    // 0x1406b6e40: mov r10, qword ptr [rbp - 0x68]
    r10 = v4444;

    // 0x1406b6e44: sub r10, rax
    r10 = v6773;

    // 0x1406b6e47: imul r10, r14
    r10 = v6775;

    // 0x1406b6e4b: add r10, rax
    r10 = v6783;

    // 0x1406b6e60: mov rax, r9
    rax = v6769;

    // 0x1406b6e74: mov r12, r8
    r12 = v6829;

    // 0x1406b6e82: add r12, rdi
    r12 = v6842;

    // 0x1406b6e8c: mov rcx, r14
    rcx = v6854;

    // 0x1406b6e93: add rcx, r12
    rcx = v6846;

    // 0x1406b6eb3: add r15, r15
    r15 = v6893;

    // 0x1406b6ec0: add rcx, rdx
    rcx = v6908;

    // 0x1406b6ec3: mov r11, rcx
    r11 = v6910;

    // 0x1406b6ec6: sub rcx, r15
    rcx = v6910;

    // 0x1406b6ed0: mov rax, qword ptr [rbp - 0x30]
    rax = v3167;

    // 0x1406b6ed4: mov rdx, rax
    rdx = v6932;

    // 0x1406b6f0c: mov r14, qword ptr [rbp - 0x20]
    r14 = v3954;

    // 0x1406b6f21: mov r15, rsi
    r15 = v6884;

    // 0x1406b6f7b: add r13, r14
    r13 = v6797;

    // 0x1406b6f8c: sub rdx, r14
    rdx = v7007;

    // 0x1406b6f8f: mov r8, qword ptr [rbp - 0x18]
    r8 = v5463;

    // 0x1406b6f97: sub r9, rax
    r9 = v7192;

    // 0x1406b6f9f: sub rdx, rax
    rdx = v7200;

    // 0x1406b6fa2: sub rdx, r9
    rdx = v7226;

    // 0x1406b6fad: add rax, r13
    rax = v7174;

    // 0x1406b6fb0: add rax, r9
    rax = v7246;

    // 0x1406b6fc0: add rcx, rdx
    rcx = v7264;

    // 0x1406b6fc3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5413;

    // 0x1406b6fca: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5541;

    // 0x1406b6fd1: sub rdx, r9
    rdx = t172;

    // 0x1406b6fde: add rax, rdx
    rax = t173;

    // 0x1406b6fe1: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4216;

    // 0x1406b6fe8: or rdx, qword ptr [rbp - 0x120]
    rdx = t174;

    // 0x1406b6ffa: or rdx, qword ptr [rbp - 0x128]
    rdx = t175;

    // 0x1406b7001: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x1406b7005: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5349;

    // 0x1406b700d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5716;

    // 0x1406b7019: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6029;

    // 0x1406b7025: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6360;

    // 0x1406b7031: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6750;

    // 0x1406b704a: setne cl
    rcx = t176;

    // 0x1406b7061: or cl, sil
    rcx = t177;

    // 0x1406b7064: and cl, dil
    rcx = t178;

    // 0x1406b7067: movzx ecx, cl
    rcx = t179;

    // 0x1406b706a: mov r13, qword ptr [rbp - 0x60]
    r13 = v6007;

    // 0x1406b706e: or rcx, r13
    rcx = v7454;

    // 0x1406b7071: imul rax, rcx
    rax = t180;

    // 0x1406b7075: add rdx, rax
    rdx = t181;

    // 0x1406b7080: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5781;

    // 0x1406b7087: mov rax, r10
    rax = v7488;

    // 0x1406b708a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5904;

    // 0x1406b7091: sub rax, rdx
    rax = t182;

    // 0x1406b7094: imul rax, rcx
    rax = t183;

    // 0x1406b7098: add rax, rdx
    rax = t184;

    // 0x1406b70a3: mov rax, qword ptr [rbp - 0xf0]
    rax = v5385;

    // 0x1406b70aa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6288;

    // 0x1406b70ae: sub rcx, rax
    rcx = t185;

    // 0x1406b70b1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4444;

    // 0x1406b70b5: sub rdi, rax
    rdi = t186;

    // 0x1406b70c2: add rcx, rax
    rcx = t187;

    // 0x1406b70c5: mov rax, rcx
    rax = v7549;

    // 0x1406b70c8: mov r11, qword ptr [rbp - 0x38]
    r11 = v6516;

    // 0x1406b70cc: sub r11, rbx
    r11 = t188;

    // 0x1406b70cf: mov r9, r11
    r9 = v7561;

    // 0x1406b70d2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3954;

    // 0x1406b70fa: sub rdi, rdx
    rdi = v7539;

    // 0x1406b7107: add rdi, r14
    rdi = t189;

    // 0x1406b710e: sub rax, rdx
    rax = v7557;

    // 0x1406b7111: sub rax, rdi
    rax = v7615;

    // 0x1406b7118: add rdx, qword ptr [rbp - 0x100]
    rdx = v5634;

    // 0x1406b711f: add rdx, rdi
    rdx = v7635;

    // 0x1406b7122: add rdx, rax
    rdx = v7643;

    // 0x1406b712d: add rbx, r9
    rbx = v6646;

    // 0x1406b7137: mov rdi, r10
    rdi = v7488;

    // 0x1406b713a: sub rdi, rbx
    rdi = t190;

    // 0x1406b713d: sub rdi, r15
    rdi = v7692;

    // 0x1406b7145: mov r8, qword ptr [rbp - 0x10]
    r8 = v6303;

    // 0x1406b7149: sub r8, rbx
    r8 = t191;

    // 0x1406b714c: lea rdx, [rbx + r15]
    rdx = v7670;

    // 0x1406b7150: sub r8, r15
    r8 = v7714;

    // 0x1406b7153: add r15, r9
    r15 = v7573;

    // 0x1406b7156: sub r11, r15
    r11 = v7561;

    // 0x1406b7159: add rdx, rdi
    rdx = v7722;

    // 0x1406b715c: sub r8, rdi
    r8 = v7724;

    // 0x1406b715f: sub r11, rdi
    r11 = v7740;

    // 0x1406b7162: mov r10, qword ptr [rbp - 0x70]
    r10 = v5165;

    // 0x1406b716a: add rdx, r8
    rdx = v7748;

    // 0x1406b716d: sub r11, r8
    r11 = v7764;

    // 0x1406b7170: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5347;

    // 0x1406b7178: add r11, rdx
    r11 = v7778;

    // 0x1406b7194: add rdx, qword ptr [rbp - 0x138]
    rdx = t192;

    // 0x1406b71ad: add rdx, rcx
    rdx = v7848;

    // 0x1406b71b8: sub rcx, rdx
    rcx = v7585;

    // 0x1406b71c5: add rax, rcx
    rax = v7870;

    // 0x1406b71d0: sub rcx, rax
    rcx = v7862;

    // 0x1406b71dd: add rdi, rcx
    rdi = v7892;

    // 0x1406b71e8: sub rcx, rdi
    rcx = v7884;

    // 0x1406b71f5: add r8, rcx
    r8 = v7914;

    // 0x1406b7200: sub rcx, r8
    rcx = v7906;

    // 0x1406b720d: add r9, rcx
    r9 = v7936;

    // 0x1406b7214: sub rcx, r9
    rcx = v7928;

    // 0x1406b7221: add r10, rcx
    r10 = v7958;

    // 0x1406b7228: add rsi, qword ptr [rbp - 0x158]
    rsi = v3401;

    // 0x1406b722f: add rsi, rdx
    rsi = v7972;

    // 0x1406b7232: add rsi, rax
    rsi = v7980;

    // 0x1406b7235: add rsi, rdi
    rsi = v7988;

    // 0x1406b7238: add rsi, r8
    rsi = v7996;

    // 0x1406b723b: add rsi, r9
    rsi = v8004;

    // 0x1406b723e: add rsi, r10
    rsi = v8012;

    // 0x1406b7259: pop rbp
    rbp = v2057;

    // 0x140397737: mov rsp, r12
    rsp = v7329;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7344;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7357;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7370;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7383;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6787;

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
    rax = v7272;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7469;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7506;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7651;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7800;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v8072;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v8078;

    // 0x14000fb9f: imul r10, r9
    r10 = t193;

    // 0x14000fba3: mov rbx, r10
    rbx = v8214;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t194;

    // 0x14000fbaa: mov rcx, r10
    rcx = v8214;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t195;

    // 0x14000fbb1: shr rbx, cl
    rbx = t196;

    // 0x14000fbb4: xor rbx, r10
    rbx = t197;

    // 0x14000fbb7: imul rbx, r9
    rbx = t198;

    // 0x14000fbbb: xor rbx, r8
    rbx = t199;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t200;

    // 0x14000fbe2: xor rdi, r8
    rdi = t201;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t202;

    // 0x14000fbe8: imul rbx, rax
    rbx = t203;

    // 0x14000fbf3: sub rax, rbx
    rax = t204;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v8289;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x140399f0a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ba547d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ba548e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406b619f: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406b61bc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6958bb6dc33c3a01;

    // 0x1406b61cf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6958bb6dc33c3a02;

    // 0x1406b61fa: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2829;

    // 0x1406b6218: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2883;

    // 0x1406b6236: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xebab5d86d8c2252d;

    // 0x1406b6239: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1406b624a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xebab5d86d8c2252e;

    // 0x1406b627e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8c6e93a8a38c3be0;

    // 0x1406b62ab: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2988;

    // 0x1406b62d3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2827;

    // 0x1406b62e0: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x59;
    *(uint8_t*)0x7fff001fecf6 = 0xe0;
    *(uint8_t*)0x7fff001fecf5 = 0x34;
    *(uint8_t*)0x7fff001fecf4 = 0xb8;
    *(uint8_t*)0x7fff001fecf3 = 0x1f;
    *(uint8_t*)0x7fff001fecf2 = 0x84;
    *(uint8_t*)0x7fff001fecf1 = 0xd8;
    *(uint64_t*)0x7fff001fecf0 = v3108;

    // 0x1406b63b1: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3308;

    // 0x1406b63bb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b63cf: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0xcd;
    *(uint8_t*)0x7fff001fece6 = 0xd3;
    *(uint8_t*)0x7fff001fece5 = 0x37;
    *(uint8_t*)0x7fff001fece4 = 0xc2;
    *(uint8_t*)0x7fff001fece3 = 0x31;
    *(uint8_t*)0x7fff001fece2 = 0x54;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v3383;

    // 0x1406b63e2: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v3401;

    // 0x1406b6440: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0xfb;
    *(uint64_t*)0x7fff001fed00 = v3521;

    // 0x1406b64f8: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3167;

    // 0x1406b656f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb7ea735a4ada5198;

    // 0x1406b657d: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x1406b65ab: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3954;

    // 0x1406b661a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t289;
    *(uint8_t*)0x7fff001fed16 = t290;
    *(uint8_t*)0x7fff001fed15 = t291;
    *(uint8_t*)0x7fff001fed14 = t292;
    *(uint8_t*)0x7fff001fed13 = t293;
    *(uint8_t*)0x7fff001fed12 = t294;
    *(uint8_t*)0x7fff001fed11 = t295;
    *(uint64_t*)0x7fff001fed10 = v4083;

    // 0x1406b663b: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t296;
    *(uint8_t*)0x7fff001fee0e = t297;
    *(uint8_t*)0x7fff001fee0d = t298;
    *(uint8_t*)0x7fff001fee0c = t299;
    *(uint8_t*)0x7fff001fee0b = t300;
    *(uint8_t*)0x7fff001fee0a = t301;
    *(uint8_t*)0x7fff001fee09 = t302;
    *(uint64_t*)0x7fff001fee08 = v3916;

    // 0x1406b6667: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t303;
    *(uint8_t*)0x7fff001fed0e = t304;
    *(uint8_t*)0x7fff001fed0d = t305;
    *(uint8_t*)0x7fff001fed0c = t306;
    *(uint8_t*)0x7fff001fed0b = t307;
    *(uint8_t*)0x7fff001fed0a = t308;
    *(uint8_t*)0x7fff001fed09 = t309;
    *(uint64_t*)0x7fff001fed08 = v4176;

    // 0x1406b6688: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t310;
    *(uint8_t*)0x7fff001fed1e = t311;
    *(uint8_t*)0x7fff001fed1d = t312;
    *(uint8_t*)0x7fff001fed1c = t313;
    *(uint8_t*)0x7fff001fed1b = t314;
    *(uint8_t*)0x7fff001fed1a = t315;
    *(uint8_t*)0x7fff001fed19 = t316;
    *(uint64_t*)0x7fff001fed18 = v4216;

    // 0x1406b6693: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x14;
    *(uint8_t*)0x7fff001fedee = 0x39;
    *(uint8_t*)0x7fff001feded = 0x80;
    *(uint8_t*)0x7fff001fedec = 0xc4;
    *(uint8_t*)0x7fff001fedeb = 0xbb;
    *(uint8_t*)0x7fff001fedea = 0x24;
    *(uint8_t*)0x7fff001fede9 = 0xbd;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1406b669c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x56;

    // 0x1406b66a4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4266;

    // 0x1406b66f6: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4365;

    // 0x1406b6707: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t317;
    *(uint8_t*)0x7fff001fecfe = t318;
    *(uint8_t*)0x7fff001fecfd = t319;
    *(uint8_t*)0x7fff001fecfc = t320;
    *(uint8_t*)0x7fff001fecfb = t321;
    *(uint8_t*)0x7fff001fecfa = t322;
    *(uint8_t*)0x7fff001fecf9 = t323;
    *(uint64_t*)0x7fff001fecf8 = v4394;

    // 0x1406b6834: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4736;

    // 0x1406b6975: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4809;

    // 0x1406b699e: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5165;

    // 0x1406b6a06: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x6e;
    *(uint8_t*)0x7fff001fed26 = 0xbc;
    *(uint8_t*)0x7fff001fed25 = 0xc5;
    *(uint8_t*)0x7fff001fed24 = 0x1b;
    *(uint8_t*)0x7fff001fed23 = 0xd2;
    *(uint8_t*)0x7fff001fed22 = 0xfe;
    *(uint8_t*)0x7fff001fed21 = 0x2;
    *(uint64_t*)0x7fff001fed20 = v5304;

    // 0x1406b6a2a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x1f;
    *(uint8_t*)0x7fff001fedb6 = 0x33;
    *(uint8_t*)0x7fff001fedb5 = 0xb1;
    *(uint8_t*)0x7fff001fedb4 = 0xc4;
    *(uint8_t*)0x7fff001fedb3 = 0xb3;
    *(uint8_t*)0x7fff001fedb2 = 0xd0;
    *(uint8_t*)0x7fff001fedb1 = 0x70;
    *(uint64_t*)0x7fff001fedb0 = v5349;

    // 0x1406b6a75: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc0;
    *(uint8_t*)0x7fff001fed3e = 0x43;
    *(uint8_t*)0x7fff001fed3d = 0x80;
    *(uint8_t*)0x7fff001fed3c = 0xf8;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0x93;
    *(uint8_t*)0x7fff001fed39 = 0x81;
    *(uint64_t*)0x7fff001fed38 = v5413;

    // 0x1406b6aa3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5463;

    // 0x1406b6abb: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0xda;
    *(uint8_t*)0x7fff001fed46 = 0xd;
    *(uint8_t*)0x7fff001fed45 = 0x22;
    *(uint8_t*)0x7fff001fed44 = 0x51;
    *(uint8_t*)0x7fff001fed43 = 0x8c;
    *(uint8_t*)0x7fff001fed42 = 0xc5;
    *(uint8_t*)0x7fff001fed41 = 0xa1;
    *(uint64_t*)0x7fff001fed40 = v5385;

    // 0x1406b6adf: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t324;
    *(uint8_t*)0x7fff001fed4e = t325;
    *(uint8_t*)0x7fff001fed4d = t326;
    *(uint8_t*)0x7fff001fed4c = t327;
    *(uint8_t*)0x7fff001fed4b = t328;
    *(uint8_t*)0x7fff001fed4a = t329;
    *(uint8_t*)0x7fff001fed49 = t330;
    *(uint64_t*)0x7fff001fed48 = v5541;

    // 0x1406b6afa: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5584;

    // 0x1406b6b17: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v5634;

    // 0x1406b6b3f: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5347;

    // 0x1406b6b4a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v5716;

    // 0x1406b6b5e: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t331;
    *(uint8_t*)0x7fff001fedce = t332;
    *(uint8_t*)0x7fff001fedcd = t333;
    *(uint8_t*)0x7fff001fedcc = t334;
    *(uint8_t*)0x7fff001fedcb = t335;
    *(uint8_t*)0x7fff001fedca = t336;
    *(uint8_t*)0x7fff001fedc9 = t337;
    *(uint64_t*)0x7fff001fedc8 = v4444;

    // 0x1406b6ba3: and edi, 0x661bbca
    *(bytes<0>*)<sym> = t338;

    // 0x1406b6bae: cmp rcx, rsi
    *(bytes<0>*)<sym> = t339;

    // 0x1406b6bb4: or ebx, edi
    *(bytes<0>*)<sym> = t340;

    // 0x1406b6bb6: cmp rsi, rdx
    *(bytes<0>*)<sym> = t341;

    // 0x1406b6bb9: adc r8d, 0
    *(bytes<0>*)<sym> = t342;

    // 0x1406b6bbd: sub r8d, ebx
    *(bytes<0>*)<sym> = t343;

    // 0x1406b6bc0: add r8d, 0x2330dde5
    *(bytes<0>*)<sym> = t344;

    // 0x1406b6bce: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t345;
    *(uint8_t*)0x7fff001fed5e = t346;
    *(uint8_t*)0x7fff001fed5d = t347;
    *(uint8_t*)0x7fff001fed5c = t348;
    *(uint8_t*)0x7fff001fed5b = t349;
    *(uint8_t*)0x7fff001fed5a = t350;
    *(uint8_t*)0x7fff001fed59 = t351;
    *(uint64_t*)0x7fff001fed58 = v5904;

    // 0x1406b6bd8: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t352;
    *(uint8_t*)0x7fff001fed66 = t353;
    *(uint8_t*)0x7fff001fed65 = t354;
    *(uint8_t*)0x7fff001fed64 = t355;
    *(uint8_t*)0x7fff001fed63 = t356;
    *(uint8_t*)0x7fff001fed62 = t357;
    *(uint8_t*)0x7fff001fed61 = t358;
    *(uint64_t*)0x7fff001fed60 = v5781;

    // 0x1406b6bf9: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5987;

    // 0x1406b6c06: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6007;

    // 0x1406b6c11: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t359;
    *(uint8_t*)0x7fff001fed6e = t360;
    *(uint8_t*)0x7fff001fed6d = t361;
    *(uint8_t*)0x7fff001fed6c = t362;
    *(uint8_t*)0x7fff001fed6b = t363;
    *(uint8_t*)0x7fff001fed6a = t364;
    *(uint8_t*)0x7fff001fed69 = t365;
    *(uint64_t*)0x7fff001fed68 = v6029;

    // 0x1406b6c33: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6059;

    // 0x1406b6c68: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6132;

    // 0x1406b6cd3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6256;

    // 0x1406b6ce7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t366;
    *(uint8_t*)0x7fff001fede6 = t367;
    *(uint8_t*)0x7fff001fede5 = t368;
    *(uint8_t*)0x7fff001fede4 = t369;
    *(uint8_t*)0x7fff001fede3 = t370;
    *(uint8_t*)0x7fff001fede2 = t371;
    *(uint8_t*)0x7fff001fede1 = t372;
    *(uint64_t*)0x7fff001fede0 = v6288;

    // 0x1406b6cf2: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
    *(uint64_t*)0x7fff001fee20 = v6303;

    // 0x1406b6d16: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t380;
    *(uint8_t*)0x7fff001fed7e = t381;
    *(uint8_t*)0x7fff001fed7d = t382;
    *(uint8_t*)0x7fff001fed7c = t383;
    *(uint8_t*)0x7fff001fed7b = t384;
    *(uint8_t*)0x7fff001fed7a = t385;
    *(uint8_t*)0x7fff001fed79 = t386;
    *(uint64_t*)0x7fff001fed78 = v6360;

    // 0x1406b6d20: cmp r10, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b6d55: cmp qword ptr [rbp - 0xa8], r12
    *(bytes<0>*)<sym> = v6132;

    // 0x1406b6d6a: cmp rdi, r12
    *(bytes<0>*)<sym> = v6206;

    // 0x1406b6d7b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t387;
    *(uint8_t*)0x7fff001fedfe = t388;
    *(uint8_t*)0x7fff001fedfd = t389;
    *(uint8_t*)0x7fff001fedfc = t390;
    *(uint8_t*)0x7fff001fedfb = t391;
    *(uint8_t*)0x7fff001fedfa = t392;
    *(uint8_t*)0x7fff001fedf9 = t393;
    *(uint64_t*)0x7fff001fedf8 = v6516;

    // 0x1406b6d91: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecd7 = t394;
    *(uint8_t*)0x7fff001fecd6 = t395;
    *(uint8_t*)0x7fff001fecd5 = t396;
    *(uint8_t*)0x7fff001fecd4 = t397;
    *(uint8_t*)0x7fff001fecd3 = t398;
    *(uint8_t*)0x7fff001fecd2 = t399;
    *(uint8_t*)0x7fff001fecd1 = t400;
    *(uint64_t*)0x7fff001fecd0 = v6533;

    // 0x1406b6daf: cmp r13, qword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = v6274;

    // 0x1406b6dd0: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v6610;

    // 0x1406b6e35: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x99;
    *(uint8_t*)0x7fff001fee0e = 0x5e;
    *(uint8_t*)0x7fff001fee0d = 0xc9;
    *(uint8_t*)0x7fff001fee0c = 0x3b;
    *(uint8_t*)0x7fff001fee0b = 0xe2;
    *(uint8_t*)0x7fff001fee0a = 0xf7;
    *(uint8_t*)0x7fff001fee09 = 0x25;
    *(uint64_t*)0x7fff001fee08 = v6750;

    // 0x1406b6f2a: cmp rdi, r12
    *(bytes<0>*)<sym> = v6842;

    // 0x1406b6f30: cmp rsi, r12
    *(bytes<0>*)<sym> = v6884;

    // 0x1406b6f54: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b6f67: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b7009: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x1f;
    *(uint8_t*)0x7fff001fee46 = 0x33;
    *(uint8_t*)0x7fff001fee45 = 0xb1;
    *(uint8_t*)0x7fff001fee44 = 0xc4;
    *(uint8_t*)0x7fff001fee43 = 0xb3;
    *(uint8_t*)0x7fff001fee42 = 0xd0;
    *(uint8_t*)0x7fff001fee41 = 0x70;
    *(uint64_t*)0x7fff001fee40 = v7331;

    // 0x1406b7014: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v7344;

    // 0x1406b7020: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
    *(uint64_t*)0x7fff001fee70 = v7357;

    // 0x1406b702c: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t408;
    *(uint8_t*)0x7fff001fee8e = t409;
    *(uint8_t*)0x7fff001fee8d = t410;
    *(uint8_t*)0x7fff001fee8c = t411;
    *(uint8_t*)0x7fff001fee8b = t412;
    *(uint8_t*)0x7fff001fee8a = t413;
    *(uint8_t*)0x7fff001fee89 = t414;
    *(uint64_t*)0x7fff001fee88 = v7370;

    // 0x1406b7035: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x99;
    *(uint8_t*)0x7fff001fee96 = 0x5e;
    *(uint8_t*)0x7fff001fee95 = 0xc9;
    *(uint8_t*)0x7fff001fee94 = 0x3b;
    *(uint8_t*)0x7fff001fee93 = 0xe2;
    *(uint8_t*)0x7fff001fee92 = 0xf7;
    *(uint8_t*)0x7fff001fee91 = 0x25;
    *(uint64_t*)0x7fff001fee90 = v7383;

    // 0x1406b703a: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t415;
    *(uint8_t*)0x7fff001feece = t416;
    *(uint8_t*)0x7fff001feecd = t417;
    *(uint8_t*)0x7fff001feecc = t418;
    *(uint8_t*)0x7fff001feecb = t419;
    *(uint8_t*)0x7fff001feeca = t420;
    *(uint8_t*)0x7fff001feec9 = t421;
    *(uint64_t*)0x7fff001feec8 = v6787;

    // 0x1406b7042: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x99;
    *(uint8_t*)0x7fff001fef36 = 0x5e;
    *(uint8_t*)0x7fff001fef35 = 0xc9;
    *(uint8_t*)0x7fff001fef34 = 0x3b;
    *(uint8_t*)0x7fff001fef33 = 0xe2;
    *(uint8_t*)0x7fff001fef32 = 0xf7;
    *(uint8_t*)0x7fff001fef31 = 0x25;
    *(uint64_t*)0x7fff001fef30 = v7272;

    // 0x1406b7067: movzx ecx, cl
    *(bytes<0>*)<sym> = t422;
    *(bytes<0>*)<sym> = t423;

    // 0x1406b7078: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t424;
    *(uint8_t*)0x7fff001fef3e = t425;
    *(uint8_t*)0x7fff001fef3d = t426;
    *(uint8_t*)0x7fff001fef3c = t427;
    *(uint8_t*)0x7fff001fef3b = t428;
    *(uint8_t*)0x7fff001fef3a = t429;
    *(uint8_t*)0x7fff001fef39 = t430;
    *(uint64_t*)0x7fff001fef38 = v7469;

    // 0x1406b709b: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t431;
    *(uint8_t*)0x7fff001fef46 = t432;
    *(uint8_t*)0x7fff001fef45 = t433;
    *(uint8_t*)0x7fff001fef44 = t434;
    *(uint8_t*)0x7fff001fef43 = t435;
    *(uint8_t*)0x7fff001fef42 = t436;
    *(uint8_t*)0x7fff001fef41 = t437;
    *(uint64_t*)0x7fff001fef40 = v7506;

    // 0x1406b7125: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf0;
    *(uint64_t*)0x7fff001fef98 = v7651;

    // 0x1406b717b: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x99;
    *(uint8_t*)0x7fff001fefb6 = 0x5e;
    *(uint8_t*)0x7fff001fefb5 = 0xc9;
    *(uint8_t*)0x7fff001fefb4 = 0x3b;
    *(uint8_t*)0x7fff001fefb3 = 0xe2;
    *(uint8_t*)0x7fff001fefb2 = 0xf7;
    *(uint8_t*)0x7fff001fefb1 = 0x25;
    *(uint64_t*)0x7fff001fefb0 = v7800;

    // 0x1406b719b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t438;
    *(uint8_t*)0x7fff001fefde = t439;
    *(uint8_t*)0x7fff001fefdd = t440;
    *(uint8_t*)0x7fff001fefdc = t441;
    *(uint8_t*)0x7fff001fefdb = t442;
    *(uint8_t*)0x7fff001fefda = t443;
    *(uint8_t*)0x7fff001fefd9 = t444;
    *(uint64_t*)0x7fff001fefd8 = v7829;

    // 0x14039773a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x14039773f;

    // 0x140397747: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x14039774b;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = 0x99;
    *(uint8_t*)0x7fff001feff6 = 0x5e;
    *(uint8_t*)0x7fff001feff5 = 0xc9;
    *(uint8_t*)0x7fff001feff4 = 0x3b;
    *(uint8_t*)0x7fff001feff3 = 0xe2;
    *(uint8_t*)0x7fff001feff2 = 0xf7;
    *(uint8_t*)0x7fff001feff1 = 0x25;
    *(uint64_t*)0x7fff001feff0 = v8084;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t445;
    *(uint8_t*)0x7fff001fefee = t446;
    *(uint8_t*)0x7fff001fefed = t447;
    *(uint8_t*)0x7fff001fefec = t448;
    *(uint8_t*)0x7fff001fefeb = t449;
    *(uint8_t*)0x7fff001fefea = t450;
    *(uint8_t*)0x7fff001fefe9 = t451;
    *(uint64_t*)0x7fff001fefe8 = v8092;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint64_t*)0x7fff001fefe0 = v8124;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t452;
    *(uint8_t*)0x7fff001fefde = t453;
    *(uint8_t*)0x7fff001fefdd = t454;
    *(uint8_t*)0x7fff001fefdc = t455;
    *(uint8_t*)0x7fff001fefdb = t456;
    *(uint8_t*)0x7fff001fefda = t457;
    *(uint8_t*)0x7fff001fefd9 = t458;
    *(uint64_t*)0x7fff001fefd8 = v8122;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff04f = 0x99;
    *(uint8_t*)0x7fff001ff04e = 0x5e;
    *(uint8_t*)0x7fff001ff04d = 0xc9;
    *(uint8_t*)0x7fff001ff04c = 0x3b;
    *(uint8_t*)0x7fff001ff04b = 0xe2;
    *(uint8_t*)0x7fff001ff04a = 0xf7;
    *(uint8_t*)0x7fff001ff049 = 0x25;
    *(uint64_t*)0x7fff001ff048 = v8128;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x82d64af29ae07098: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t459;
    *(uint8_t*)0x82d64af29ae07098 = t459;

    // 0x82d64af29ae0709a: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t460;
    *(uint8_t*)0x82d64af29ae07098 = t460;

    // 0x82d64af29ae0709c: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t461;
    *(uint8_t*)0x82d64af29ae07098 = t461;

    // 0x82d64af29ae0709e: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t462;
    *(uint8_t*)0x82d64af29ae07098 = t462;

    // 0x82d64af29ae070a0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t463;
    *(uint8_t*)0x82d64af29ae07098 = t463;

    // 0x82d64af29ae070a2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t464;
    *(uint8_t*)0x82d64af29ae07098 = t464;

    // 0x82d64af29ae070a4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t465;
    *(uint8_t*)0x82d64af29ae07098 = t465;

    // 0x82d64af29ae070a6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t466;
    *(uint8_t*)0x82d64af29ae07098 = t466;

    // 0x82d64af29ae070a8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t467;
    *(uint8_t*)0x82d64af29ae07098 = t467;

    // 0x82d64af29ae070aa: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t468;
    *(uint8_t*)0x82d64af29ae07098 = t468;

    // 0x82d64af29ae070ac: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t469;
    *(uint8_t*)0x82d64af29ae07098 = t469;

    // 0x82d64af29ae070ae: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t470;
    *(uint8_t*)0x82d64af29ae07098 = t470;

    // 0x82d64af29ae070b0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t471;
    *(uint8_t*)0x82d64af29ae07098 = t471;

    // 0x82d64af29ae070b2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t472;
    *(uint8_t*)0x82d64af29ae07098 = t472;

    // 0x82d64af29ae070b4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t473;
    *(uint8_t*)0x82d64af29ae07098 = t473;

    // 0x82d64af29ae070b6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t474;
    *(uint8_t*)0x82d64af29ae07098 = t474;

    // 0x82d64af29ae070b8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t475;
    *(uint8_t*)0x82d64af29ae07098 = t475;

    // 0x82d64af29ae070ba: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t476;
    *(uint8_t*)0x82d64af29ae07098 = t476;

    // 0x82d64af29ae070bc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t477;
    *(uint8_t*)0x82d64af29ae07098 = t477;

    // 0x82d64af29ae070be: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t478;
    *(uint8_t*)0x82d64af29ae07098 = t478;

    // 0x82d64af29ae070c0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t479;
    *(uint8_t*)0x82d64af29ae07098 = t479;

    // 0x82d64af29ae070c2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t480;
    *(uint8_t*)0x82d64af29ae07098 = t480;

    // 0x82d64af29ae070c4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t481;
    *(uint8_t*)0x82d64af29ae07098 = t481;

    // 0x82d64af29ae070c6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t482;
    *(uint8_t*)0x82d64af29ae07098 = t482;

    // 0x82d64af29ae070c8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t483;
    *(uint8_t*)0x82d64af29ae07098 = t483;

    // 0x82d64af29ae070ca: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t484;
    *(uint8_t*)0x82d64af29ae07098 = t484;

    // 0x82d64af29ae070cc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t485;
    *(uint8_t*)0x82d64af29ae07098 = t485;

    // 0x82d64af29ae070ce: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t486;
    *(uint8_t*)0x82d64af29ae07098 = t486;

    // 0x82d64af29ae070d0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t487;
    *(uint8_t*)0x82d64af29ae07098 = t487;

    // 0x82d64af29ae070d2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t488;
    *(uint8_t*)0x82d64af29ae07098 = t488;

    // 0x82d64af29ae070d4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t489;
    *(uint8_t*)0x82d64af29ae07098 = t489;

    // 0x82d64af29ae070d6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t490;
    *(uint8_t*)0x82d64af29ae07098 = t490;

    // 0x82d64af29ae070d8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t491;
    *(uint8_t*)0x82d64af29ae07098 = t491;

    // 0x82d64af29ae070da: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t492;
    *(uint8_t*)0x82d64af29ae07098 = t492;

    // 0x82d64af29ae070dc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t493;
    *(uint8_t*)0x82d64af29ae07098 = t493;

    // 0x82d64af29ae070de: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t494;
    *(uint8_t*)0x82d64af29ae07098 = t494;

    // 0x82d64af29ae070e0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t495;
    *(uint8_t*)0x82d64af29ae07098 = t495;

    // 0x82d64af29ae070e2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t496;
    *(uint8_t*)0x82d64af29ae07098 = t496;

    // 0x82d64af29ae070e4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t497;
    *(uint8_t*)0x82d64af29ae07098 = t497;

    // 0x82d64af29ae070e6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t498;
    *(uint8_t*)0x82d64af29ae07098 = t498;

    // 0x82d64af29ae070e8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t499;
    *(uint8_t*)0x82d64af29ae07098 = t499;

    // 0x82d64af29ae070ea: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t500;
    *(uint8_t*)0x82d64af29ae07098 = t500;

    // 0x82d64af29ae070ec: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t501;
    *(uint8_t*)0x82d64af29ae07098 = t501;
```
