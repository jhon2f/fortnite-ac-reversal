# Devirtualized pseudocode — chain driver_14049b535

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b535` |
| seed | `0x42bd7bfa637f33a5` |
| insns_emulated | `3921` |
| expected_insns | `1072` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801dd040c471c6f7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1010 |
| raw mem_writes | 6757 |
| stmts after lifting | 2277 |
| constant-only writes before fold | 1137 |
| constant-only writes after fold  | 1137 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 550 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x801dd040c471b131
   rcx = 0x0
   rdx = 0x200
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x801dd040c471c6f9
```

## CSE common sub-expressions

```
    t1 = (v4421 ^ v4417)
    t2 = (v4423 * v4417)
    t3 = (v4434 >> 0x3c)
    t4 = (v4443 >> 0x20)
    t5 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
    t6 = (v4461 ^ v4459)
    t7 = (v4465 * v4459)
    t8 = (v4476 >> 0x3c)
    t9 = (v4485 >> 0x20)
   t10 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t11 = (v4452 ^ v4430)
   t12 = (v4501 * v4417)
   t13 = (v4494 ^ v4472)
   t14 = (v4512 * v4459)
   t15 = (v4519 ^ v4508)
   t16 = (v4530 + v4523)
   t17 = (v4542 ^ v4540)
   t18 = (v4544 * v4540)
   t19 = (v4555 >> 0x3c)
   t20 = (v4564 >> 0x20)
   t21 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t22 = (v4573 ^ v4551)
   t23 = (v4580 * v4540)
   t24 = (v4587 ^ v4508)
   t25 = (v4598 ^ v4591)
   t26 = (v4609 ^ v4607)
   t27 = (v4611 * v4607)
   t28 = (v4622 >> 0x3c)
   t29 = (v4631 >> 0x20)
   t30 = (v4633 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
   t31 = (v4640 ^ v4618)
   t32 = (v4647 * v4607)
   t33 = (v4654 ^ v4508)
   t34 = (v4665 ^ v4658)
   t35 = (v4667 | v4600)
   t36 = concat(0x0, ((v4686 == 1) ? 0x1 : 0x0))
   t37 = (v4692 ^ v4690)
   t38 = (v4694 * v4690)
   t39 = (v4705 >> 0x3c)
   t40 = (v4714 >> 0x20)
   t41 = (v4716 >> (zext<64>(extract<7:0>(v4707)) & 0x3f))
   t42 = (v4723 ^ v4701)
   t43 = (v4747 * v4690)
   t44 = (v4754 ^ v4508)
   t45 = concat(0x0, ((v4780 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4784)
   t47 = (v4785 * v4532)
   t48 = (v4798 ^ v4796)
   t49 = (v4800 * v4796)
   t50 = (v4811 >> 0x3c)
   t51 = (v4820 >> 0x20)
   t52 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
   t53 = (v4829 ^ v4807)
   t54 = (v4845 ^ v4843)
   t55 = (v4847 * v4843)
   t56 = (v4858 >> 0x3c)
   t57 = (v4867 >> 0x20)
   t58 = (v4869 >> (zext<64>(extract<7:0>(v4860)) & 0x3f))
   t59 = (v4836 * v4796)
   t60 = (v4876 ^ v4854)
   t61 = (v4887 * v4843)
   t62 = (v4894 ^ v4883)
   t63 = (v4907 ^ v4905)
   t64 = (v4909 * v4905)
   t65 = (v4920 >> 0x3c)
   t66 = (v4929 >> 0x20)
   t67 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t68 = (v4945 ^ v4898)
   t69 = (v4938 ^ v4916)
   t70 = (v4954 * v4905)
   t71 = (v4961 ^ v4883)
   t72 = (v4972 ^ v4965)
   t73 = (v4974 | v4947)
   t74 = (v4990 ^ v4988)
   t75 = (v4992 * v4988)
   t76 = (v5003 >> 0x3c)
   t77 = (v5012 >> 0x20)
   t78 = (v5014 >> (zext<64>(extract<7:0>(v5005)) & 0x3f))
   t79 = (v5021 ^ v4999)
   t80 = (v5028 * v4988)
   t81 = (v5035 ^ v4883)
   t82 = (v5046 ^ v5039)
   t83 = (v5079 - v4792)
   t84 = (v5081 + 0x1a852)
   t85 = (v5048 | v4981)
   t86 = concat(0x0, ((v5106 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5112)
   t88 = (v5135 ^ v5133)
   t89 = (v5137 * v5133)
   t90 = (v5148 >> 0x3c)
   t91 = (v5157 >> 0x20)
   t92 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t93 = (v5166 ^ v5144)
   t94 = (v5173 * v5133)
   t95 = (v5180 ^ v4883)
   t96 = (v5097 + v4792)
   t97 = (v5210 - v5202)
   t98 = (v5220 + v5212)
   t99 = (v5232 ^ v5230)
  t100 = (v5234 * v5230)
  t101 = (v5245 >> 0x3c)
  t102 = (v5254 >> 0x20)
  t103 = (v5256 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
  t104 = (v5222 * v5120)
  t105 = (v5270 + v5202)
  t106 = (v5263 ^ v5241)
  t107 = (v5282 * v5230)
  t108 = (v5295 ^ v5293)
  t109 = (v5297 * v5293)
  t110 = (v5308 >> 0x3c)
  t111 = (v5317 >> 0x20)
  t112 = (v5319 >> (zext<64>(extract<7:0>(v5310)) & 0x3f))
  t113 = (v5326 ^ v5304)
  t114 = (v5333 * v5293)
  t115 = (v5289 ^ v5340)
  t116 = (v5353 ^ v5351)
  t117 = (v5355 * v5351)
  t118 = (v5366 >> 0x3c)
  t119 = (v5375 >> 0x20)
  t120 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
  t121 = (v5391 ^ v5344)
  t122 = (v5384 ^ v5362)
  t123 = (v5413 * v5351)
  t124 = (v5420 ^ v5340)
  t125 = (v5433 ^ v5431)
  t126 = (v5435 * v5431)
  t127 = (v5446 >> 0x3c)
  t128 = (v5455 >> 0x20)
  t129 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
  t130 = (v5471 ^ v5424)
  t131 = (v5464 ^ v5442)
  t132 = (v5491 * v5431)
  t133 = (v5498 ^ v5340)
  t134 = (v5509 ^ v5502)
  t135 = (v5542 - v5274)
  t136 = (v5473 | v5400)
  t137 = (v5569 | v5518)
  t138 = concat(0x0, ((v5581 == 1) ? 0x1 : 0x0))
  t139 = (v5609 ^ v5607)
  t140 = (v5611 * v5607)
  t141 = (v5622 >> 0x3c)
  t142 = (v5631 >> 0x20)
  t143 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
  t144 = (v5640 ^ v5618)
  t145 = (v5647 * v5607)
  t146 = (v5654 ^ v5340)
  t147 = (v5676 - v5274)
  t148 = (v5694 + v5686)
  t149 = (v5927 - v5919)
  t150 = (v6111 - v5274)
  t151 = (v6150 + v6142)
  t152 = (v5919 + v3715)
  t153 = (v6253 * v6255)
  t154 = (v6255 - v6245)
  t155 = (v6269 * v6273)
  t156 = (v6257 - v6245)
  t157 = (v6288 - v6275)
  t158 = (v6321 - v6245)
  t159 = (v6323 - v6275)
  t160 = (v6339 + v6245)
  t161 = (v6271 - v6339)
  t162 = -(v6466)
  t163 = (v6476 + v6466)
  t164 = (v6488 * v6490)
  t165 = (v6490 - v6480)
  t166 = (v6504 * v6496)
  t167 = (v6492 - v6480)
  t168 = (v6510 - v6506)
  t169 = (v6532 - v6480)
  t170 = (v6539 - v6506)
  t171 = (v6571 + v6563)
  t172 = (v6480 + v6555)
  t173 = (v6496 - v6555)
  t174 = zext<?>(v6644)
  t175 = zext<?>(v6652)
  t176 = zext<?>(v6667)
  t177 = zext<?>(v6672)
  t178 = zext<?>(v6680)
  t179 = (v6704 >> 0x15)
  t180 = zext<?>(v6715)
  t181 = zext<?>(v6718)
  t182 = zext<?>(v6726)
  t183 = zext<?>(v6729)
  t184 = concat(0x0, (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6796)
  t186 = (v6797 << 0x15)
  t187 = zext<?>(v6821)
  t188 = zext<?>(v6829)
  t189 = (v6837 >> 0x2a)
  t190 = zext<?>(v6846)
  t191 = zext<?>(v6849)
  t192 = zext<?>(v6871)
  t193 = zext<?>(v6874)
  t194 = concat(extract<63:8>(v6706), 0x0)
  t195 = concat(0x0, (((~(v6965) & ~(v6969)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v6973)
  t197 = zext<?>(v6976)
  t198 = zext<?>(v6985)
  t199 = concat(0x0, ((v7006 == 1) ? 0x1 : 0x0))
  t200 = (v7010 & v6814)
  t201 = zext<?>(v7019)
  t202 = zext<?>(v7022)
  t203 = zext<?>(v7030)
  t204 = zext<?>(v7048)
  t205 = zext<?>(v7064)
  t206 = zext<?>(v7073)
  t207 = (v7065 << 0x2a)
  t208 = (v7012 | v7081)
  t209 = (v7095 >> 0x3f)
  t210 = zext<?>(v7113)
  t211 = concat(extract<63:8>(v7114), extract<7:0>(v7097))
  t212 = concat(extract<63:8>(v7123), (extract<7:0>(v7123) ^ extract<7:0>(v7097)))
  t213 = concat(extract<63:8>(v7114), 0x1)
  t214 = concat(extract<63:8>(v7114), 0x0)
  t215 = concat(extract<63:8>(v7114), (extract<7:0>(v7123) ^ extract<7:0>(v7097)))
  t216 = concat(extract<63:8>(v7123), (((~(v7201) & ~(v7205)) == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (((v7006 == 1) ? 0x1 : 0x0) & v6775))
  t218 = concat(0x0, ((((~(v6965) & ~(v6969)) == 1) ? 0x1 : 0x0) | (((v7006 == 1) ? 0x1 : 0x0) & v6775)))
  t219 = zext<?>(v7240)
  t220 = zext<?>(v7249)
  t221 = concat(extract<63:8>(v7250), ((v7263 == 1) ? 0x1 : 0x0))
  t222 = concat(extract<63:8>(v7250), (((v7263 == 1) ? 0x1 : 0x0) & ((((~(v6965) & ~(v6969)) == 1) ? 0x1 : 0x0) | (((v7006 == 1) ? 0x1 : 0x0) & v6775))))
  t223 = concat(extract<63:8>(v7250), ((((v7263 == 1) ? 0x1 : 0x0) & ((((~(v6965) & ~(v6969)) == 1) ? 0x1 : 0x0) | (((v7006 == 1) ? 0x1 : 0x0) & v6775))) | (((~(v7201) & ~(v7205)) == 1) ? 0x1 : 0x0)))
  t224 = concat(extract<63:8>(v7250), (((((v7263 == 1) ? 0x1 : 0x0) & ((((~(v6965) & ~(v6969)) == 1) ? 0x1 : 0x0) | (((v7006 == 1) ? 0x1 : 0x0) & v6775))) | (((~(v7201) & ~(v7205)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7123) ^ extract<7:0>(v7097))))
  t225 = zext<?>(v7289)
  t226 = (v7290 << 0x3f)
  t227 = ((extract<0:0>((v7088 >> 0x3f)) == 0) ? v7088 : (v7088 & (v7088 - 0x8000000000000000)))
  t228 = (v7300 | v7292)
  t229 = (v7340 | v7342)
  t230 = (v7351 - v7302)
  t231 = (v7353 * v7344)
  t232 = (v7365 | v5393)
  t233 = (v7361 + v7302)
  t234 = concat(extract<63:8>(v6875), 0x1)
  t235 = (v7367 | v5473)
  t236 = (0x60fec + (v7416 + v7418))
  t237 = concat(extract<63:8>(v7374), ((v7414 == 0) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v7374), (((v7414 == 0) ? 0x1 : 0x0) | 0x1))
  t239 = concat(extract<63:8>(v7374), ((((v7414 == 0) ? 0x1 : 0x0) | 0x1) & 0x85))
  t240 = zext<?>(v7500)
  t241 = (v7510 * v7503)
  t242 = (v7516 + v7512)
  t243 = (v7518 * v2792)
  t244 = (v7541 - v7302)
  t245 = (v7551 + v7543)
  t246 = (v7565 - v7302)
  t247 = (v7567 - v7561)
  t248 = (v7575 * v7333)
  t249 = (v7583 + v7561)
  t250 = (v7587 + v7302)
  t251 = (v7632 * v7643)
  t252 = (v7641 + v7651)
  t253 = (v7657 - v7651)
  t254 = (v7643 - v7651)
  t255 = (v7736 * v7738)
  t256 = (v7738 - v7744)
  t257 = (v7746 + v7754)
  t258 = (v7621 * v7756)
  t259 = (v7740 - v7764)
  t260 = (v7768 - v7744)
  t261 = (v7776 + v7754)
  t262 = (v7756 - v7764)
  t263 = (v7908 * v7910)
  t264 = (v7910 - v7886)
  t265 = (v7924 * v7932)
  t266 = (v7932 * v7916)
  t267 = (v7912 - v7886)
  t268 = (v7942 - v7938)
  t269 = (v7962 - v7886)
  t270 = (v7964 - v7938)
  t271 = (v7886 + v7980)
  t272 = (v7916 - v7980)
  t273 = (v8055 - v8057)
  t274 = (v8071 - v8057)
  t275 = (v8091 + v8089)
  t276 = (v8057 + v3715)
  t277 = (v8121 + v8113)
  t278 = (v8150 - v7934)
  t279 = (v8160 + v8152)
  t280 = (v8182 + v8174)
  t281 = (v8206 + v8204)
  t282 = (v8220 + v7934)
  t283 = (v8260 + v8252)
  t284 = (v8262 + v7420)
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2054)
  t300 = extract<55:48>(v2054)
  t301 = extract<47:40>(v2054)
  t302 = extract<39:32>(v2054)
  t303 = extract<31:24>(v2054)
  t304 = extract<23:16>(v2054)
  t305 = extract<15:8>(v2054)
  t306 = extract<63:56>(v2058)
  t307 = extract<55:48>(v2058)
  t308 = extract<47:40>(v2058)
  t309 = extract<39:32>(v2058)
  t310 = extract<31:24>(v2058)
  t311 = extract<23:16>(v2058)
  t312 = extract<15:8>(v2058)
  t313 = extract<63:56>(v2056)
  t314 = extract<55:48>(v2056)
  t315 = extract<47:40>(v2056)
  t316 = extract<39:32>(v2056)
  t317 = extract<31:24>(v2056)
  t318 = extract<23:16>(v2056)
  t319 = extract<15:8>(v2056)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2053)
  t328 = extract<55:48>(v2053)
  t329 = extract<47:40>(v2053)
  t330 = extract<39:32>(v2053)
  t331 = extract<31:24>(v2053)
  t332 = extract<23:16>(v2053)
  t333 = extract<15:8>(v2053)
  t334 = extract<63:56>(v2055)
  t335 = extract<55:48>(v2055)
  t336 = extract<47:40>(v2055)
  t337 = extract<39:32>(v2055)
  t338 = extract<31:24>(v2055)
  t339 = extract<23:16>(v2055)
  t340 = extract<15:8>(v2055)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v2403)
  t349 = extract<55:48>(v2403)
  t350 = extract<47:40>(v2403)
  t351 = extract<39:32>(v2403)
  t352 = extract<31:24>(v2403)
  t353 = extract<23:16>(v2403)
  t354 = extract<15:8>(v2403)
  t355 = extract<63:56>(v2059)
  t356 = extract<55:48>(v2059)
  t357 = extract<47:40>(v2059)
  t358 = extract<39:32>(v2059)
  t359 = extract<31:24>(v2059)
  t360 = extract<23:16>(v2059)
  t361 = extract<15:8>(v2059)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<63:56>(v3728)
  t370 = extract<55:48>(v3728)
  t371 = extract<47:40>(v3728)
  t372 = extract<39:32>(v3728)
  t373 = extract<31:24>(v3728)
  t374 = extract<23:16>(v3728)
  t375 = extract<15:8>(v3728)
  t376 = extract<63:56>(v3741)
  t377 = extract<55:48>(v3741)
  t378 = extract<47:40>(v3741)
  t379 = extract<39:32>(v3741)
  t380 = extract<31:24>(v3741)
  t381 = extract<23:16>(v3741)
  t382 = extract<15:8>(v3741)
  t383 = extract<63:56>(v3756)
  t384 = extract<55:48>(v3756)
  t385 = extract<47:40>(v3756)
  t386 = extract<39:32>(v3756)
  t387 = extract<31:24>(v3756)
  t388 = extract<23:16>(v3756)
  t389 = extract<15:8>(v3756)
  t390 = extract<63:56>(v3769)
  t391 = extract<55:48>(v3769)
  t392 = extract<47:40>(v3769)
  t393 = extract<39:32>(v3769)
  t394 = extract<31:24>(v3769)
  t395 = extract<23:16>(v3769)
  t396 = extract<15:8>(v3769)
  t397 = extract<63:56>(v3782)
  t398 = extract<55:48>(v3782)
  t399 = extract<47:40>(v3782)
  t400 = extract<39:32>(v3782)
  t401 = extract<31:24>(v3782)
  t402 = extract<23:16>(v3782)
  t403 = extract<15:8>(v3782)
  t404 = extract<63:56>(v3795)
  t405 = extract<55:48>(v3795)
  t406 = extract<47:40>(v3795)
  t407 = extract<39:32>(v3795)
  t408 = extract<31:24>(v3795)
  t409 = extract<23:16>(v3795)
  t410 = extract<15:8>(v3795)
  t411 = extract<63:56>(v3808)
  t412 = extract<55:48>(v3808)
  t413 = extract<47:40>(v3808)
  t414 = extract<39:32>(v3808)
  t415 = extract<31:24>(v3808)
  t416 = extract<23:16>(v3808)
  t417 = extract<15:8>(v3808)
  t418 = extract<63:56>(v3821)
  t419 = extract<55:48>(v3821)
  t420 = extract<47:40>(v3821)
  t421 = extract<39:32>(v3821)
  t422 = extract<31:24>(v3821)
  t423 = extract<23:16>(v3821)
  t424 = extract<15:8>(v3821)
  t425 = extract<63:56>(v3834)
  t426 = extract<55:48>(v3834)
  t427 = extract<47:40>(v3834)
  t428 = extract<39:32>(v3834)
  t429 = extract<31:24>(v3834)
  t430 = extract<23:16>(v3834)
  t431 = extract<15:8>(v3834)
  t432 = extract<63:56>(v4732)
  t433 = extract<55:48>(v4732)
  t434 = extract<47:40>(v4732)
  t435 = extract<39:32>(v4732)
  t436 = extract<31:24>(v4732)
  t437 = extract<23:16>(v4732)
  t438 = extract<15:8>(v4732)
  t439 = (v4758 - v4765)
  t440 = (extract<31:0>(v4782) & extract<31:0>(v4688))
  t441 = (extract<31:0>(v5110) & 0x1)
  t442 = extract<63:56>(v5113)
  t443 = extract<55:48>(v5113)
  t444 = extract<47:40>(v5113)
  t445 = extract<39:32>(v5113)
  t446 = extract<31:24>(v5112)
  t447 = extract<23:16>(v5112)
  t448 = extract<15:8>(v5112)
  t449 = extract<63:56>(v5184)
  t450 = extract<55:48>(v5184)
  t451 = extract<47:40>(v5184)
  t452 = extract<39:32>(v5184)
  t453 = extract<31:24>(v5184)
  t454 = extract<23:16>(v5184)
  t455 = extract<15:8>(v5184)
  t456 = extract<63:56>(v5393)
  t457 = extract<55:48>(v5393)
  t458 = extract<47:40>(v5393)
  t459 = extract<39:32>(v5393)
  t460 = extract<31:24>(v5393)
  t461 = extract<23:16>(v5393)
  t462 = extract<15:8>(v5393)
  t463 = extract<63:56>(v5473)
  t464 = extract<55:48>(v5473)
  t465 = extract<47:40>(v5473)
  t466 = extract<39:32>(v5473)
  t467 = extract<31:24>(v5473)
  t468 = extract<23:16>(v5473)
  t469 = extract<15:8>(v5473)
  t470 = extract<63:56>(v5511)
  t471 = extract<55:48>(v5511)
  t472 = extract<47:40>(v5511)
  t473 = extract<39:32>(v5511)
  t474 = extract<31:24>(v5511)
  t475 = extract<23:16>(v5511)
  t476 = extract<15:8>(v5511)
  t477 = extract<63:56>(v5658)
  t478 = extract<55:48>(v5658)
  t479 = extract<47:40>(v5658)
  t480 = extract<39:32>(v5658)
  t481 = extract<31:24>(v5658)
  t482 = extract<23:16>(v5658)
  t483 = extract<15:8>(v5658)
  t484 = extract<63:56>(v6182)
  t485 = extract<55:48>(v6182)
  t486 = extract<47:40>(v6182)
  t487 = extract<39:32>(v6182)
  t488 = extract<31:24>(v6182)
  t489 = extract<23:16>(v6182)
  t490 = extract<15:8>(v6182)
  t491 = extract<63:56>(v6404)
  t492 = extract<55:48>(v6404)
  t493 = extract<47:40>(v6404)
  t494 = extract<39:32>(v6404)
  t495 = extract<31:24>(v6404)
  t496 = extract<23:16>(v6404)
  t497 = extract<15:8>(v6404)
  t498 = extract<63:56>(v6621)
  t499 = extract<55:48>(v6621)
  t500 = extract<47:40>(v6621)
  t501 = extract<39:32>(v6621)
  t502 = extract<31:24>(v6621)
  t503 = extract<23:16>(v6621)
  t504 = extract<15:8>(v6621)
  t505 = extract<31:0>(v6642)
  t506 = (v6667 & 0x1fffff)
  t507 = (v6652 & 0x1fffff)
  t508 = extract<31:0>(v6708)
  t509 = (v6715 & 0x1fffff)
  t510 = -(v6680)
  t511 = extract<31:0>(v6769)
  t512 = -(extract<31:0>(v6769))
  t513 = (v6726 & 0x1fffff)
  t514 = (v6796 & 0x1fffff)
  t515 = extract<31:0>(v6839)
  t516 = (v6846 & 0x1fffff)
  t517 = extract<31:24>(v6849)
  t518 = extract<23:16>(v6849)
  t519 = extract<15:8>(v6849)
  t520 = extract<7:0>(v6849)
  t521 = (v6829 - v6821)
  t522 = (v6729 + v6973)
  t523 = -(v6976)
  t524 = (v6985 & 0x1fffff)
  t525 = extract<31:0>(v7008)
  t526 = (v7019 & v6973)
  t527 = (v7022 | extract<31:0>(v6971))
  t528 = (v6871 & 0x1fffff)
  t529 = -(v7030)
  t530 = (0x1fffff & v7064)
  t531 = extract<31:0>(v7097)
  t532 = (v7073 - v7048)
  t533 = (v7030 + v6874)
  t534 = -(v7240)
  t535 = (v7249 & 0x1fffff)
  t536 = (((((v7263 == 1) ? 0x1 : 0x0) & ((((~(v6965) & ~(v6969)) == 1) ? 0x1 : 0x0) | (((v7006 == 1) ? 0x1 : 0x0) & v6775))) | (((~(v7201) & ~(v7205)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7123) ^ extract<7:0>(v7097)))
  t537 = zext<?>(v7288)
  t538 = extract<63:56>(v7420)
  t539 = extract<55:48>(v7420)
  t540 = extract<47:40>(v7420)
  t541 = extract<39:32>(v7420)
  t542 = extract<31:24>(v7420)
  t543 = extract<23:16>(v7420)
  t544 = extract<15:8>(v7420)
  t545 = extract<63:56>(v7446)
  t546 = extract<55:48>(v7446)
  t547 = extract<47:40>(v7446)
  t548 = extract<39:32>(v7446)
  t549 = extract<31:24>(v7446)
  t550 = extract<23:16>(v7446)
  t551 = extract<15:8>(v7446)
  t552 = extract<63:56>(v7459)
  t553 = extract<55:48>(v7459)
  t554 = extract<47:40>(v7459)
  t555 = extract<39:32>(v7459)
  t556 = extract<31:24>(v7459)
  t557 = extract<23:16>(v7459)
  t558 = extract<15:8>(v7459)
  t559 = extract<63:56>(v7374)
  t560 = extract<55:48>(v7374)
  t561 = extract<47:40>(v7374)
  t562 = extract<39:32>(v7374)
  t563 = extract<31:24>(v7374)
  t564 = extract<23:16>(v7374)
  t565 = extract<15:8>(v7374)
  t566 = ((((v7414 == 0) ? 0x1 : 0x0) | 0x1) & 0x85)
  t567 = zext<?>(v7499)
  t568 = extract<63:56>(v7526)
  t569 = extract<55:48>(v7526)
  t570 = extract<47:40>(v7526)
  t571 = extract<39:32>(v7526)
  t572 = extract<31:24>(v7526)
  t573 = extract<23:16>(v7526)
  t574 = extract<15:8>(v7526)
  t575 = extract<63:56>(v7595)
  t576 = extract<55:48>(v7595)
  t577 = extract<47:40>(v7595)
  t578 = extract<39:32>(v7595)
  t579 = extract<31:24>(v7595)
  t580 = extract<23:16>(v7595)
  t581 = extract<15:8>(v7595)
  t582 = extract<63:56>(v7717)
  t583 = extract<55:48>(v7717)
  t584 = extract<47:40>(v7717)
  t585 = extract<39:32>(v7717)
  t586 = extract<31:24>(v7717)
  t587 = extract<23:16>(v7717)
  t588 = extract<15:8>(v7717)
  t589 = extract<63:56>(v7834)
  t590 = extract<55:48>(v7834)
  t591 = extract<47:40>(v7834)
  t592 = extract<39:32>(v7834)
  t593 = extract<31:24>(v7834)
  t594 = extract<23:16>(v7834)
  t595 = extract<15:8>(v7834)
  t596 = extract<63:56>(v8036)
  t597 = extract<55:48>(v8036)
  t598 = extract<47:40>(v8036)
  t599 = extract<39:32>(v8036)
  t600 = extract<31:24>(v8036)
  t601 = extract<23:16>(v8036)
  t602 = extract<15:8>(v8036)
  t603 = extract<63:56>(v8131)
  t604 = extract<55:48>(v8131)
  t605 = extract<47:40>(v8131)
  t606 = extract<39:32>(v8131)
  t607 = extract<31:24>(v8131)
  t608 = extract<23:16>(v8131)
  t609 = extract<15:8>(v8131)
  t610 = extract<7:0>(v8338)
  t611 = (0x2 * extract<7:0>(v8338))
  t612 = (0x3 * extract<7:0>(v8338))
  t613 = (0x4 * extract<7:0>(v8338))
  t614 = (0x5 * extract<7:0>(v8338))
  t615 = (0x6 * extract<7:0>(v8338))
  t616 = (0x7 * extract<7:0>(v8338))
  t617 = (0x8 * extract<7:0>(v8338))
  t618 = (0x9 * extract<7:0>(v8338))
  t619 = (0xa * extract<7:0>(v8338))
  t620 = (0xb * extract<7:0>(v8338))
  t621 = (0xc * extract<7:0>(v8338))
  t622 = (0xd * extract<7:0>(v8338))
  t623 = (0xe * extract<7:0>(v8338))
  t624 = (0xf * extract<7:0>(v8338))
  t625 = (0x10 * extract<7:0>(v8338))
  t626 = (0x11 * extract<7:0>(v8338))
  t627 = (0x12 * extract<7:0>(v8338))
  t628 = (0x13 * extract<7:0>(v8338))
  t629 = (0x14 * extract<7:0>(v8338))
  t630 = (0x15 * extract<7:0>(v8338))
  t631 = (0x16 * extract<7:0>(v8338))
  t632 = (0x17 * extract<7:0>(v8338))
  t633 = (0x18 * extract<7:0>(v8338))
  t634 = (0x19 * extract<7:0>(v8338))
  t635 = (0x1a * extract<7:0>(v8338))
  t636 = (0x1b * extract<7:0>(v8338))
  t637 = (0x1c * extract<7:0>(v8338))
  t638 = (0x1d * extract<7:0>(v8338))
  t639 = (0x1e * extract<7:0>(v8338))
  t640 = (0x1f * extract<7:0>(v8338))
  t641 = (0x20 * extract<7:0>(v8338))
  t642 = (0x21 * extract<7:0>(v8338))
  t643 = (0x22 * extract<7:0>(v8338))
  t644 = (0x23 * extract<7:0>(v8338))
  t645 = (0x24 * extract<7:0>(v8338))
  t646 = (0x25 * extract<7:0>(v8338))
  t647 = (0x26 * extract<7:0>(v8338))
  t648 = (0x27 * extract<7:0>(v8338))
  t649 = (0x28 * extract<7:0>(v8338))
  t650 = (0x29 * extract<7:0>(v8338))
  t651 = (0x2a * extract<7:0>(v8338))
  t652 = (0x2b * extract<7:0>(v8338))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a6ca21: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14078cbdb: mov rbp, rsp
    rbp = v2770;

    // 0x14078cbe5: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14078cbed: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14078cbfc: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14078cc23: mov r8, rdx
    r8 = v2835;

    // 0x14078cc3f: mov r10, rdx
    r10 = v2867;

    // 0x14078cc49: mov rcx, rax
    rcx = v2871;

    // 0x14078cc4f: mov rdx, rcx
    rdx = v2875;

    // 0x14078cc62: imul rsi, r10
    rsi = v2895;

    // 0x14078cc66: mov r14, r10
    r14 = v2869;

    // 0x14078cc8c: imul rdx, r14
    rdx = v2944;

    // 0x14078ccaa: mov rcx, rax
    rcx = v2992;

    // 0x14078cce1: mov rcx, r8
    rcx = v2837;

    // 0x14078cce4: or rcx, rsi
    rcx = v3051;

    // 0x14078cce7: mov r8, rsi
    r8 = v3051;

    // 0x14078ccf5: add r13, rdx
    r13 = v3079;

    // 0x14078cd26: mov rdx, rax
    rdx = v2992;

    // 0x14078cd40: add rdi, rsi
    rdi = v3166;

    // 0x14078cd54: mov rdx, rax
    rdx = v2992;

    // 0x14078cd75: add rdi, rsi
    rdi = v3226;

    // 0x14078cdb0: imul rsi, r14
    rsi = v3303;

    // 0x14078cde6: mov rdi, rdx
    rdi = v3383;

    // 0x14078ce01: sub rax, rcx
    rax = v3418;

    // 0x14078ce14: add rsi, rcx
    rsi = v3444;

    // 0x14078ce1b: add rsi, rdx
    rsi = v3452;

    // 0x14078ce25: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14078ce2d: mov rcx, rax
    rcx = v3483;

    // 0x14078ce30: mov rdi, rax
    rdi = v3483;

    // 0x14078ce45: mov rax, rcx
    rax = v3500;

    // 0x14078ce4b: mov rsi, rax
    rsi = v3511;

    // 0x14078ce7c: mov rdi, rdx
    rdi = v3552;

    // 0x14078ce7f: add rax, rsi
    rax = v3516;

    // 0x14078ce8d: mov r9, r12
    r9 = v2673;

    // 0x14078ceb9: mov rsi, rax
    rsi = v3558;

    // 0x14078cec6: mov rcx, rax
    rcx = v3558;

    // 0x14078cee5: mov rdx, qword ptr [r9]
    rdx = v2710;

    // 0x14078ceef: mov rdx, qword ptr [r9 + 8]
    rdx = v2048;

    // 0x14078cef7: mov rdx, qword ptr [r9 + 0x30]
    rdx = v2050;

    // 0x14078ceff: mov r12, qword ptr [r9 + 0x50]
    r12 = v2054;

    // 0x14078cf03: mov rdx, qword ptr [r9 + 0x88]
    rdx = v2058;

    // 0x14078cf0e: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v2051;

    // 0x14078cf1c: mov rdx, qword ptr [r9 + 0xf8]
    rdx = v2053;

    // 0x14078cf2a: mov rdx, qword ptr [r9 + 0x100]
    rdx = v2055;

    // 0x14078cf38: mov rdx, qword ptr [r9 + 0x120]
    rdx = v2057;

    // 0x14078cf43: mov rdx, qword ptr [r9 + 0x158]
    rdx = v2059;

    // 0x14078cf4e: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x14078cf93: mov r9, qword ptr [rbp - 0x38]
    r9 = v3114;

    // 0x14078cff8: mov rdi, rcx
    rdi = v4080;

    // 0x14078d002: mov r9, qword ptr [rbp - 0x78]
    r9 = v3483;

    // 0x14078d006: mov rcx, r9
    rcx = v4100;

    // 0x14078d017: mov rax, rcx
    rax = v4104;

    // 0x14078d01d: mov rsi, rax
    rsi = v4115;

    // 0x14078d028: mov r14, qword ptr [rbp - 0x30]
    r14 = v3522;

    // 0x14078d043: mov r13, qword ptr [rbp - 0x48]
    r13 = v2907;

    // 0x14078d047: imul rdi, r13
    rdi = v4154;

    // 0x14078d055: mov rax, r9
    rax = v4100;

    // 0x14078d058: mov r11, r9
    r11 = v4100;

    // 0x14078d06b: add rax, rsi
    rax = v4120;

    // 0x14078d07a: lea r10, [rax + rsi]
    r10 = v4204;

    // 0x14078d08b: add rsi, rsi
    rsi = v4210;

    // 0x14078d08e: mov r9, r10
    r9 = v4206;

    // 0x14078d091: sub r10, rsi
    r10 = v4206;

    // 0x14078d094: mov rsi, rax
    rsi = v4188;

    // 0x14078d0a0: mov rsi, rax
    rsi = v4188;

    // 0x14078d0ef: add rax, rcx
    rax = v4386;

    // 0x14078d103: mov r9, qword ptr [rbp - 0x88]
    r9 = v3782;

    // 0x14078d10a: mov rsi, r9
    rsi = v4419;

    // 0x14078d10d: xor rsi, rdx
    rsi = t1;

    // 0x14078d110: imul rsi, rdx
    rsi = t2;

    // 0x14078d114: mov rcx, rsi
    rcx = v4430;

    // 0x14078d117: shr rcx, 0x3c
    rcx = t3;

    // 0x14078d11b: mov rax, rsi
    rax = v4430;

    // 0x14078d11e: shr rax, 0x20
    rax = t4;

    // 0x14078d122: shr rax, cl
    rax = t5;

    // 0x14078d12f: mov r8, r9
    r8 = v4419;

    // 0x14078d132: mov r10, r9
    r10 = v4419;

    // 0x14078d135: xor r8, rdi
    r8 = t6;

    // 0x14078d138: imul r8, rdi
    r8 = t7;

    // 0x14078d13c: mov rcx, r8
    rcx = v4472;

    // 0x14078d13f: shr rcx, 0x3c
    rcx = t8;

    // 0x14078d143: mov r9, r8
    r9 = v4472;

    // 0x14078d146: shr r9, 0x20
    r9 = t9;

    // 0x14078d14a: shr r9, cl
    r9 = t10;

    // 0x14078d14d: xor rax, rsi
    rax = t11;

    // 0x14078d150: imul rax, rdx
    rax = t12;

    // 0x14078d154: xor r9, r8
    r9 = t13;

    // 0x14078d157: imul r9, rdi
    r9 = t14;

    // 0x14078d15b: xor r9, rax
    r9 = t15;

    // 0x14078d168: add rdx, r9
    rdx = t16;

    // 0x14078d175: mov rdi, r10
    rdi = v4463;

    // 0x14078d178: xor rdi, rsi
    rdi = t17;

    // 0x14078d17b: imul rdi, rsi
    rdi = t18;

    // 0x14078d17f: mov rcx, rdi
    rcx = v4551;

    // 0x14078d182: shr rcx, 0x3c
    rcx = t19;

    // 0x14078d186: mov r8, rdi
    r8 = v4551;

    // 0x14078d189: shr r8, 0x20
    r8 = t20;

    // 0x14078d18d: shr r8, cl
    r8 = t21;

    // 0x14078d190: xor r8, rdi
    r8 = t22;

    // 0x14078d193: imul r8, rsi
    r8 = t23;

    // 0x14078d197: xor r8, rax
    r8 = t24;

    // 0x14078d1a4: xor rdi, r8
    rdi = t25;

    // 0x14078d1b1: mov r8, r10
    r8 = v4463;

    // 0x14078d1b4: xor r8, rsi
    r8 = t26;

    // 0x14078d1b7: imul r8, rsi
    r8 = t27;

    // 0x14078d1bb: mov rcx, r8
    rcx = v4618;

    // 0x14078d1be: shr rcx, 0x3c
    rcx = t28;

    // 0x14078d1c2: mov r9, r8
    r9 = v4618;

    // 0x14078d1c5: shr r9, 0x20
    r9 = t29;

    // 0x14078d1c9: shr r9, cl
    r9 = t30;

    // 0x14078d1cc: xor r9, r8
    r9 = t31;

    // 0x14078d1cf: imul r9, rsi
    r9 = t32;

    // 0x14078d1d3: xor r9, rax
    r9 = t33;

    // 0x14078d1e0: xor rcx, r9
    rcx = t34;

    // 0x14078d1e5: or rcx, rdi
    rcx = t35;

    // 0x14078d1e8: sete sil
    rsi = t36;

    // 0x14078d1f6: mov r8, r10
    r8 = v4463;

    // 0x14078d1f9: xor r8, rdi
    r8 = t37;

    // 0x14078d1fc: imul r8, rdi
    r8 = t38;

    // 0x14078d200: mov rcx, r8
    rcx = v4701;

    // 0x14078d203: shr rcx, 0x3c
    rcx = t39;

    // 0x14078d207: mov r9, r8
    r9 = v4701;

    // 0x14078d20a: shr r9, 0x20
    r9 = t40;

    // 0x14078d20e: shr r9, cl
    r9 = t41;

    // 0x14078d21b: mov r10, qword ptr [rbp - 0x90]
    r10 = v3795;

    // 0x14078d222: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3174;

    // 0x14078d22a: xor r9, r8
    r9 = t42;

    // 0x14078d22d: imul r9, rdi
    r9 = t43;

    // 0x14078d231: xor r9, rax
    r9 = t44;

    // 0x14078d243: sete al
    rax = t45;

    // 0x14078d246: and eax, esi
    rax = t46;

    // 0x14078d248: imul rax, rdx
    rax = t47;

    // 0x14078d256: mov rdi, r12
    rdi = v3754;

    // 0x14078d259: xor rdi, rsi
    rdi = t48;

    // 0x14078d25c: imul rdi, rsi
    rdi = t49;

    // 0x14078d260: mov rcx, rdi
    rcx = v4807;

    // 0x14078d263: shr rcx, 0x3c
    rcx = t50;

    // 0x14078d267: mov rdx, rdi
    rdx = v4807;

    // 0x14078d26a: shr rdx, 0x20
    rdx = t51;

    // 0x14078d26e: shr rdx, cl
    rdx = t52;

    // 0x14078d271: xor rdx, rdi
    rdx = t53;

    // 0x14078d27e: mov r9, r12
    r9 = v3754;

    // 0x14078d281: xor r9, r8
    r9 = t54;

    // 0x14078d284: imul r9, r8
    r9 = t55;

    // 0x14078d288: mov rcx, r9
    rcx = v4854;

    // 0x14078d28b: shr rcx, 0x3c
    rcx = t56;

    // 0x14078d28f: mov rdi, r9
    rdi = v4854;

    // 0x14078d292: shr rdi, 0x20
    rdi = t57;

    // 0x14078d296: shr rdi, cl
    rdi = t58;

    // 0x14078d299: imul rdx, rsi
    rdx = t59;

    // 0x14078d29d: xor rdi, r9
    rdi = t60;

    // 0x14078d2a0: imul rdi, r8
    rdi = t61;

    // 0x14078d2a4: xor rdi, rdx
    rdi = t62;

    // 0x14078d2b1: mov r8, r12
    r8 = v3754;

    // 0x14078d2b4: xor r8, rsi
    r8 = t63;

    // 0x14078d2b7: imul r8, rsi
    r8 = t64;

    // 0x14078d2bb: mov rcx, r8
    rcx = v4916;

    // 0x14078d2be: shr rcx, 0x3c
    rcx = t65;

    // 0x14078d2c2: mov r9, r8
    r9 = v4916;

    // 0x14078d2c5: shr r9, 0x20
    r9 = t66;

    // 0x14078d2c9: shr r9, cl
    r9 = t67;

    // 0x14078d2d6: xor rcx, rdi
    rcx = t68;

    // 0x14078d2d9: xor r9, r8
    r9 = t69;

    // 0x14078d2dc: imul r9, rsi
    r9 = t70;

    // 0x14078d2e0: xor r9, rdx
    r9 = t71;

    // 0x14078d2ed: xor rdi, r9
    rdi = t72;

    // 0x14078d2f0: or rdi, rcx
    rdi = t73;

    // 0x14078d2fd: mov r8, r12
    r8 = v3754;

    // 0x14078d300: xor r8, rsi
    r8 = t74;

    // 0x14078d303: imul r8, rsi
    r8 = t75;

    // 0x14078d307: mov rcx, r8
    rcx = v4999;

    // 0x14078d30a: shr rcx, 0x3c
    rcx = t76;

    // 0x14078d30e: mov r9, r8
    r9 = v4999;

    // 0x14078d311: shr r9, 0x20
    r9 = t77;

    // 0x14078d315: shr r9, cl
    r9 = t78;

    // 0x14078d318: xor r9, r8
    r9 = t79;

    // 0x14078d31b: imul r9, rsi
    r9 = t80;

    // 0x14078d31f: xor r9, rdx
    r9 = t81;

    // 0x14078d32c: xor rcx, r9
    rcx = t82;

    // 0x14078d32f: mov r15, qword ptr [rbp - 0x68]
    r15 = v2807;

    // 0x14078d336: mov r8, r13
    r8 = v4162;

    // 0x14078d34a: sub rsi, rax
    rsi = t83;

    // 0x14078d34d: add rsi, 0x1a852
    rsi = t84;

    // 0x14078d354: imul rsi, r9
    rsi = v5089;

    // 0x14078d358: or rcx, rdi
    rcx = t85;

    // 0x14078d360: sete cl
    rcx = t86;

    // 0x14078d363: and ecx, r8d
    rcx = t87;

    // 0x14078d366: mov r10, rcx
    r10 = v5113;

    // 0x14078d377: mov r8, r12
    r8 = v3754;

    // 0x14078d37a: xor r8, rdi
    r8 = t88;

    // 0x14078d37d: imul r8, rdi
    r8 = t89;

    // 0x14078d381: mov rcx, r8
    rcx = v5144;

    // 0x14078d384: shr rcx, 0x3c
    rcx = t90;

    // 0x14078d388: mov r9, r8
    r9 = v5144;

    // 0x14078d38b: shr r9, 0x20
    r9 = t91;

    // 0x14078d38f: shr r9, cl
    r9 = t92;

    // 0x14078d392: xor r9, r8
    r9 = t93;

    // 0x14078d395: imul r9, rdi
    r9 = t94;

    // 0x14078d399: xor r9, rdx
    r9 = t95;

    // 0x14078d3a3: add rsi, rax
    rsi = t96;

    // 0x14078d3a6: mov rcx, r9
    rcx = v5184;

    // 0x14078d3a9: sub rcx, rsi
    rcx = t97;

    // 0x14078d3b6: add r14, rcx
    r14 = t98;

    // 0x14078d3c3: mov r8, r12
    r8 = v3754;

    // 0x14078d3c6: xor r8, rdx
    r8 = t99;

    // 0x14078d3c9: imul r8, rdx
    r8 = t100;

    // 0x14078d3cd: mov rcx, r8
    rcx = v5241;

    // 0x14078d3d0: shr rcx, 0x3c
    rcx = t101;

    // 0x14078d3d4: mov rdi, r8
    rdi = v5241;

    // 0x14078d3d7: shr rdi, 0x20
    rdi = t102;

    // 0x14078d3db: shr rdi, cl
    rdi = t103;

    // 0x14078d3de: imul r14, r10
    r14 = t104;

    // 0x14078d3e2: add r14, rsi
    r14 = t105;

    // 0x14078d3e5: xor rdi, r8
    rdi = t106;

    // 0x14078d3e8: imul rdi, rdx
    rdi = t107;

    // 0x14078d3f6: mov r8, r12
    r8 = v3754;

    // 0x14078d3f9: xor r8, rsi
    r8 = t108;

    // 0x14078d3fc: imul r8, rsi
    r8 = t109;

    // 0x14078d400: mov rcx, r8
    rcx = v5304;

    // 0x14078d403: shr rcx, 0x3c
    rcx = t110;

    // 0x14078d407: mov rdx, r8
    rdx = v5304;

    // 0x14078d40a: shr rdx, 0x20
    rdx = t111;

    // 0x14078d40e: shr rdx, cl
    rdx = t112;

    // 0x14078d411: xor rdx, r8
    rdx = t113;

    // 0x14078d414: imul rdx, rsi
    rdx = t114;

    // 0x14078d418: xor rdi, rdx
    rdi = t115;

    // 0x14078d425: mov r9, r12
    r9 = v3754;

    // 0x14078d428: xor r9, r8
    r9 = t116;

    // 0x14078d42b: imul r9, r8
    r9 = t117;

    // 0x14078d42f: mov rcx, r9
    rcx = v5362;

    // 0x14078d432: shr rcx, 0x3c
    rcx = t118;

    // 0x14078d436: mov rsi, r9
    rsi = v5362;

    // 0x14078d439: shr rsi, 0x20
    rsi = t119;

    // 0x14078d43d: shr rsi, cl
    rsi = t120;

    // 0x14078d44a: xor rcx, rdi
    rcx = t121;

    // 0x14078d44d: mov r13, rcx
    r13 = v5393;

    // 0x14078d457: xor rsi, r9
    rsi = t122;

    // 0x14078d45a: imul rsi, r8
    rsi = t123;

    // 0x14078d45e: xor rsi, rdx
    rsi = t124;

    // 0x14078d46b: mov r8, r12
    r8 = v3754;

    // 0x14078d46e: xor r8, rdi
    r8 = t125;

    // 0x14078d471: imul r8, rdi
    r8 = t126;

    // 0x14078d475: mov rcx, r8
    rcx = v5442;

    // 0x14078d478: shr rcx, 0x3c
    rcx = t127;

    // 0x14078d47c: mov r9, r8
    r9 = v5442;

    // 0x14078d47f: shr r9, 0x20
    r9 = t128;

    // 0x14078d483: shr r9, cl
    r9 = t129;

    // 0x14078d490: xor r10, rsi
    r10 = t130;

    // 0x14078d49a: xor r9, r8
    r9 = t131;

    // 0x14078d49d: imul r9, rdi
    r9 = t132;

    // 0x14078d4a1: xor r9, rdx
    r9 = t133;

    // 0x14078d4ae: xor rcx, r9
    rcx = t134;

    // 0x14078d4b1: mov rdi, rcx
    rdi = v5511;

    // 0x14078d4bb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3051;

    // 0x14078d4ce: sub rbx, r14
    rbx = t135;

    // 0x14078d4dc: or r10, r13
    r10 = t136;

    // 0x14078d4df: or r10, rdi
    r10 = t137;

    // 0x14078d4e7: sete cl
    rcx = t138;

    // 0x14078d4ec: mov r13, rcx
    r13 = v5587;

    // 0x14078d4fd: mov rdi, r12
    rdi = v3754;

    // 0x14078d500: xor rdi, rsi
    rdi = t139;

    // 0x14078d503: imul rdi, rsi
    rdi = t140;

    // 0x14078d507: mov rcx, rdi
    rcx = v5618;

    // 0x14078d50a: shr rcx, 0x3c
    rcx = t141;

    // 0x14078d50e: mov r8, rdi
    r8 = v5618;

    // 0x14078d511: shr r8, 0x20
    r8 = t142;

    // 0x14078d515: shr r8, cl
    r8 = t143;

    // 0x14078d518: xor r8, rdi
    r8 = t144;

    // 0x14078d51b: imul r8, rsi
    r8 = t145;

    // 0x14078d51f: xor r8, rdx
    r8 = t146;

    // 0x14078d529: mov rcx, r8
    rcx = v5658;

    // 0x14078d52c: sub rcx, r14
    rcx = t147;

    // 0x14078d52f: sub rcx, rbx
    rcx = v5678;

    // 0x14078d53c: add rax, rcx
    rax = t148;

    // 0x14078d549: mov r8, r11
    r8 = v4172;

    // 0x14078d54c: xor r8, rsi
    r8 = v5704;

    // 0x14078d553: mov rcx, r8
    rcx = v5715;

    // 0x14078d55a: mov rdx, r8
    rdx = v5715;

    // 0x14078d571: mov r10, r11
    r10 = v4172;

    // 0x14078d574: xor r10, r9
    r10 = v5751;

    // 0x14078d57b: mov rcx, r10
    rcx = v5762;

    // 0x14078d582: mov r8, r10
    r8 = v5762;

    // 0x14078d5a4: mov r9, r11
    r9 = v4172;

    // 0x14078d5a7: xor r9, rsi
    r9 = v5813;

    // 0x14078d5ae: mov rcx, r9
    rcx = v5824;

    // 0x14078d5b5: mov r10, r9
    r10 = v5824;

    // 0x14078d5f5: mov r13, qword ptr [rbp - 0x10]
    r13 = v3383;

    // 0x14078d600: add rdi, r14
    rdi = v5274;

    // 0x14078d60d: sub rsi, rdi
    rsi = t149;

    // 0x14078d62d: mov r10, r11
    r10 = v4172;

    // 0x14078d630: mov r15, r11
    r15 = v4172;

    // 0x14078d633: xor r10, r9
    r10 = v5963;

    // 0x14078d63a: mov rcx, r10
    rcx = v5976;

    // 0x14078d641: mov r11, r10
    r11 = v5976;

    // 0x14078d66c: mov r13, r9
    r13 = v6047;

    // 0x14078d679: mov r10, r15
    r10 = v5967;

    // 0x14078d67c: xor r10, r9
    r10 = v6051;

    // 0x14078d683: mov rcx, r10
    rcx = v6062;

    // 0x14078d68a: mov r11, r10
    r11 = v6062;

    // 0x14078d6a5: sub r11, r14
    r11 = t150;

    // 0x14078d6a8: sub r11, rbx
    r11 = v6118;

    // 0x14078d6ab: sub r11, rax
    r11 = v6126;

    // 0x14078d6ae: sub r11, rsi
    r11 = v6134;

    // 0x14078d6bb: add rax, r11
    rax = t151;

    // 0x14078d6be: add rdi, qword ptr [rbp - 0x98]
    rdi = t152;

    // 0x14078d6c5: add rdi, rsi
    rdi = v6160;

    // 0x14078d6cc: mov r10, r13
    r10 = v6093;

    // 0x14078d6cf: add rdi, rax
    rdi = v6168;

    // 0x14078d6d9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2807;

    // 0x14078d6e5: mov r13, qword ptr [rbp - 0x80]
    r13 = v3849;

    // 0x14078d6e9: mov rax, r13
    rax = v6220;

    // 0x14078d6ef: sub r12, rax
    r12 = v3754;

    // 0x14078d6f2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5061;

    // 0x14078d6f6: imul r12, rbx
    r12 = v6231;

    // 0x14078d6fa: add r12, rax
    r12 = v6241;

    // 0x14078d707: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3728;

    // 0x14078d70b: imul rax, rdx
    rax = t153;

    // 0x14078d70f: sub rdx, r12
    rdx = t154;

    // 0x14078d712: mov rcx, rdx
    rcx = v6261;

    // 0x14078d715: mov rdi, rdx
    rdi = v6261;

    // 0x14078d718: mov r14, qword ptr [rbp - 0x18]
    r14 = v5113;

    // 0x14078d71c: imul rcx, r14
    rcx = t155;

    // 0x14078d720: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5587;

    // 0x14078d724: or rdx, qword ptr [rbp - 0x48]
    rdx = v5552;

    // 0x14078d728: sub rax, r12
    rax = t156;

    // 0x14078d72b: sub rax, rcx
    rax = t157;

    // 0x14078d732: mov r9, rdx
    r9 = v6281;

    // 0x14078d73c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3808;

    // 0x14078d740: sub rdx, r12
    rdx = t158;

    // 0x14078d743: sub rdx, rcx
    rdx = t159;

    // 0x14078d746: add rcx, rax
    rcx = v6275;

    // 0x14078d749: sub rdx, rax
    rdx = v6331;

    // 0x14078d74c: lea rax, [rcx + r12]
    rax = t160;

    // 0x14078d750: sub rdi, rcx
    rdi = t161;

    // 0x14078d753: mov r8, qword ptr [rbp - 0x30]
    r8 = v5937;

    // 0x14078d75b: add rax, rdx
    rax = v6355;

    // 0x14078d75e: sub rdi, rdx
    rdi = v6357;

    // 0x14078d765: mov r11, r10
    r11 = v6180;

    // 0x14078d76c: add rdi, rax
    rdi = v6371;

    // 0x14078d787: mov rdi, rsi
    rdi = v6201;

    // 0x14078d79b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3821;

    // 0x14078d79f: sub rax, rcx
    rax = t162;

    // 0x14078d7a2: imul rax, rbx
    rax = v6468;

    // 0x14078d7a6: add rax, rcx
    rax = t163;

    // 0x14078d7b3: mov r10, qword ptr [rbp - 0x28]
    r10 = v3741;

    // 0x14078d7b7: imul rcx, r10
    rcx = t164;

    // 0x14078d7bb: sub r10, rax
    r10 = t165;

    // 0x14078d7be: mov rdx, r14
    rdx = v6273;

    // 0x14078d7c1: imul rdx, r10
    rdx = t166;

    // 0x14078d7c5: sub rcx, rax
    rcx = t167;

    // 0x14078d7c8: sub rcx, rdx
    rcx = t168;

    // 0x14078d7dc: sub rsi, rax
    rsi = t169;

    // 0x14078d7df: sub rsi, rdx
    rsi = t170;

    // 0x14078d7e2: add rdx, rcx
    rdx = v6506;

    // 0x14078d7e5: sub rsi, rcx
    rsi = v6547;

    // 0x14078d7f2: add rcx, rsi
    rcx = t171;

    // 0x14078d7f5: add rax, rdx
    rax = t172;

    // 0x14078d7f8: sub r10, rdx
    r10 = t173;

    // 0x14078d7ff: add rax, rcx
    rax = v6581;

    // 0x14078d802: sub r10, rcx
    r10 = v6589;

    // 0x14078d809: add r10, rax
    r10 = v6601;

    // 0x14078d813: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3756;

    // 0x14078d817: or eax, ecx
    rax = t174;

    // 0x14078d819: lea edx, [rcx + r13]
    rdx = t175;

    // 0x14078d81d: mov edi, edx
    rdi = t175;

    // 0x14078d827: mov eax, ecx
    rax = t176;

    // 0x14078d829: mov rsi, rcx
    rsi = v6642;

    // 0x14078d82c: and eax, r11d
    rax = t177;

    // 0x14078d82f: and edi, r11d
    rdi = t178;

    // 0x14078d835: mov rcx, r13
    rcx = v6220;

    // 0x14078d83c: mov r12, rsi
    r12 = v6670;

    // 0x14078d83f: mov r14, rsi
    r14 = v6670;

    // 0x14078d842: shr r12, 0x15
    r12 = t179;

    // 0x14078d846: mov esi, r12d
    rsi = t180;

    // 0x14078d849: and esi, r11d
    rsi = t181;

    // 0x14078d84c: lea r9d, [rcx + r12]
    r9 = t182;

    // 0x14078d850: or r12d, ecx
    r12 = t183;

    // 0x14078d85e: seta al
    rax = t184;

    // 0x14078d864: add r9d, ebx
    r9 = t182;

    // 0x14078d867: mov r8d, r9d
    r8 = t182;

    // 0x14078d86d: sub r9d, eax
    r9 = t185;

    // 0x14078d870: mov r10d, r9d
    r10 = t185;

    // 0x14078d873: shl r9, 0x15
    r9 = t186;

    // 0x14078d877: or rdx, r9
    rdx = v6807;

    // 0x14078d87a: and r8d, r11d
    r8 = t187;

    // 0x14078d87d: and r10d, r11d
    r10 = t188;

    // 0x14078d880: mov r9, r14
    r9 = v6706;

    // 0x14078d883: shr r9, 0x2a
    r9 = t189;

    // 0x14078d887: mov eax, r9d
    rax = t190;

    // 0x14078d88a: and eax, r11d
    rax = t191;

    // 0x14078d894: lea eax, [r9 + r13]
    rax = t192;

    // 0x14078d898: or r9d, r13d
    r9 = t193;

    // 0x14078d8af: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3245;

    // 0x14078d8b6: mov r14b, byte ptr [rbp - 2]
    r14 = t194;

    // 0x14078d8dc: seta r14b
    r14 = t195;

    // 0x14078d8e0: mov ecx, dword ptr [rbp - 0x28]
    rcx = t196;

    // 0x14078d8e3: add r12d, ecx
    r12 = t197;

    // 0x14078d8e6: neg r12d
    r12 = t198;

    // 0x14078d8f2: sete bl
    rbx = t199;

    // 0x14078d8ff: and r12, rdx
    r12 = t200;

    // 0x14078d902: mov edx, ebx
    rdx = t201;

    // 0x14078d904: and edx, ecx
    rdx = t202;

    // 0x14078d906: or edx, r14d
    rdx = t203;

    // 0x14078d909: add eax, esi
    rax = t192;

    // 0x14078d90b: mov r10d, eax
    r10 = t192;

    // 0x14078d90e: and r10d, r11d
    r10 = t204;

    // 0x14078d914: sub eax, edx
    rax = t205;

    // 0x14078d916: and r11d, eax
    r11 = t206;

    // 0x14078d919: shl rax, 0x2a
    rax = t207;

    // 0x14078d91d: or r12, rax
    r12 = t208;

    // 0x14078d920: mov rax, qword ptr [rbp - 0x20]
    rax = v3756;

    // 0x14078d924: shr rax, 0x3f
    rax = t209;

    // 0x14078d928: mov r8, qword ptr [rbp - 0x80]
    r8 = v3849;

    // 0x14078d930: mov ecx, eax
    rcx = t210;

    // 0x14078d932: xor cl, r8b
    rcx = t211;

    // 0x14078d935: or al, r8b
    rax = v7097;

    // 0x14078d938: xor al, cl
    rax = t212;

    // 0x14078d952: sete cl
    rcx = t213;

    // 0x14078d955: and cl, r15b
    rcx = t214;

    // 0x14078d958: or cl, r8b
    rcx = t214;

    // 0x14078d95b: xor cl, al
    rcx = t215;

    // 0x14078d960: seta al
    rax = t216;

    // 0x14078d96d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3464;

    // 0x14078d974: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4398;

    // 0x14078d97f: and bl, byte ptr [rbp - 0x28]
    rbx = t217;

    // 0x14078d982: or r14b, bl
    r14 = t218;

    // 0x14078d985: add edx, r9d
    rdx = t219;

    // 0x14078d988: neg edx
    rdx = t220;

    // 0x14078d990: sete dl
    rdx = t221;

    // 0x14078d993: and dl, r14b
    rdx = t222;

    // 0x14078d996: or dl, al
    rdx = t223;

    // 0x14078d998: xor dl, cl
    rdx = t224;

    // 0x14078d99a: movzx eax, dl
    rax = t225;

    // 0x14078d99d: shl rax, 0x3f
    rax = t226;

    // 0x14078d9a1: btr r12, 0x3f
    r12 = t227;

    // 0x14078d9a6: or r12, rax
    r12 = t228;

    // 0x14078d9a9: mov r14, qword ptr [rbp - 0x30]
    r14 = v5937;

    // 0x14078d9ad: mov rsi, r14
    rsi = v7309;

    // 0x14078d9b0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5113;

    // 0x14078d9b4: or rsi, rdx
    rsi = v7313;

    // 0x14078d9b7: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6281;

    // 0x14078d9be: or rsi, r15
    rsi = v7315;

    // 0x14078d9c1: mov r8, qword ptr [rbp - 0x10]
    r8 = v6180;

    // 0x14078d9c5: or rsi, r8
    rsi = v7324;

    // 0x14078d9c8: mov rax, rsi
    rax = v7333;

    // 0x14078d9cb: mov r13, qword ptr [rbp - 0x38]
    r13 = v5061;

    // 0x14078d9cf: or rax, r13
    rax = t229;

    // 0x14078d9d2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3756;

    // 0x14078d9d6: sub rbx, r12
    rbx = t230;

    // 0x14078d9d9: imul rbx, rax
    rbx = t231;

    // 0x14078d9dd: mov rax, qword ptr [rbp - 0xc0]
    rax = v5511;

    // 0x14078d9e4: or rax, qword ptr [rbp - 0xc8]
    rax = t232;

    // 0x14078d9eb: add rbx, r12
    rbx = t233;

    // 0x14078d9ee: or r8, r14
    r8 = v7309;

    // 0x14078d9fa: mov r9b, byte ptr [rbp - 3]
    r9 = t234;

    // 0x14078da01: or rax, qword ptr [rbp - 0xd0]
    rax = t235;

    // 0x14078da12: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6182;

    // 0x14078da19: lea r11, [rax + r10 + 0x60fec]
    r11 = t236;

    // 0x14078da25: mov r10, qword ptr [rbp - 0x108]
    r10 = v3583;

    // 0x14078da2f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6404;

    // 0x14078da3a: mov r11, qword ptr [rbp - 0x60]
    r11 = v6621;

    // 0x14078da49: setne bl
    rbx = t237;

    // 0x14078da4c: or bl, r9b
    rbx = t238;

    // 0x14078da4f: and bl, dil
    rbx = t239;

    // 0x14078da52: movzx edi, bl
    rdi = t240;

    // 0x14078da55: or rdi, r8
    rdi = v7501;

    // 0x14078da62: imul r9, rdi
    r9 = t241;

    // 0x14078da70: add rdi, r9
    rdi = t242;

    // 0x14078da73: imul rdi, qword ptr [rbp - 0x128]
    rdi = t243;

    // 0x14078da82: mov r9, qword ptr [rbp - 0x130]
    r9 = v3275;

    // 0x14078da89: sub r9, r12
    r9 = t244;

    // 0x14078da96: add rdi, r9
    rdi = t245;

    // 0x14078da99: imul rdi, r13
    rdi = v7553;

    // 0x14078da9d: mov r11, qword ptr [rbp - 0x118]
    r11 = v3769;

    // 0x14078daa4: sub r11, r12
    r11 = t246;

    // 0x14078daa7: sub r11, rdi
    r11 = t247;

    // 0x14078daaa: imul r11, rsi
    r11 = t248;

    // 0x14078daae: add r11, rdi
    r11 = t249;

    // 0x14078dab1: add r11, r12
    r11 = t250;

    // 0x14078dabb: or rcx, qword ptr [rbp - 0x140]
    rcx = v2835;

    // 0x14078dac2: or rcx, rdx
    rcx = v7313;

    // 0x14078dac5: mov rbx, r15
    rbx = v7322;

    // 0x14078dac8: mov rsi, r15
    rsi = v7322;

    // 0x14078dacb: or rsi, rcx
    rsi = v7621;

    // 0x14078dace: mov r9, qword ptr [rbp - 0x78]
    r9 = v3483;

    // 0x14078dad2: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4080;

    // 0x14078dadc: imul rsi, r9
    rsi = t251;

    // 0x14078dae0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4342;

    // 0x14078daea: add rdi, rsi
    rdi = t252;

    // 0x14078daed: sub r11, rsi
    r11 = t253;

    // 0x14078daf0: sub r9, rsi
    r9 = t254;

    // 0x14078daf7: mov r15, r14
    r15 = v7309;

    // 0x14078dafa: add rdi, r11
    rdi = v7665;

    // 0x14078dafd: sub r9, r11
    r9 = v7681;

    // 0x14078db00: mov r14, qword ptr [rbp - 0x10]
    r14 = v6180;

    // 0x14078db08: add r9, rdi
    r9 = v7695;

    // 0x14078db1c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3782;

    // 0x14078db23: imul rsi, rdi
    rsi = t255;

    // 0x14078db27: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6425;

    // 0x14078db2b: sub rdi, rdx
    rdi = t256;

    // 0x14078db38: add rdi, r9
    rdi = t257;

    // 0x14078db3b: imul rcx, rdi
    rcx = t258;

    // 0x14078db3f: sub rsi, rcx
    rsi = t259;

    // 0x14078db42: sub rsi, rdx
    rsi = t260;

    // 0x14078db45: add rsi, r9
    rsi = t261;

    // 0x14078db4c: mov r12, rbx
    r12 = v7628;

    // 0x14078db4f: sub rdi, rcx
    rdi = t262;

    // 0x14078db52: sub rdi, rsi
    rdi = v7798;

    // 0x14078db59: add rcx, qword ptr [rbp - 0x58]
    rcx = v7764;

    // 0x14078db5d: add rcx, rsi
    rcx = v7818;

    // 0x14078db60: add rcx, rdi
    rcx = v7826;

    // 0x14078db78: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3864;

    // 0x14078db7f: sub rdx, rsi
    rdx = v7855;

    // 0x14078db8f: imul rcx, r13
    rcx = v7874;

    // 0x14078db93: add rcx, rsi
    rcx = v7882;

    // 0x14078dba0: mov rbx, r13
    rbx = v7342;

    // 0x14078dba3: imul rdx, r13
    rdx = v7894;

    // 0x14078dbb1: imul rbx, rsi
    rbx = v7902;

    // 0x14078dbbf: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3834;

    // 0x14078dbc6: imul rsi, rdi
    rsi = t263;

    // 0x14078dbca: sub rdi, rcx
    rdi = t264;

    // 0x14078dbd0: mov r9, qword ptr [rbp - 0x18]
    r9 = v5113;

    // 0x14078dbd4: imul rax, r9
    rax = t265;

    // 0x14078dbd8: imul r9, rdi
    r9 = t266;

    // 0x14078dbdc: sub rsi, rcx
    rsi = t267;

    // 0x14078dbdf: sub rsi, r9
    rsi = t268;

    // 0x14078dbe6: mov r11, qword ptr [rbp - 0x90]
    r11 = v3795;

    // 0x14078dbed: sub r11, rcx
    r11 = t269;

    // 0x14078dbf0: sub r11, r9
    r11 = t270;

    // 0x14078dbf3: add r9, rsi
    r9 = v7938;

    // 0x14078dbf6: sub r11, rsi
    r11 = v7972;

    // 0x14078dbf9: add rcx, r9
    rcx = t271;

    // 0x14078dbfc: sub rdi, r9
    rdi = t272;

    // 0x14078dc03: add rcx, r11
    rcx = v7996;

    // 0x14078dc06: sub rdi, r11
    rdi = v8004;

    // 0x14078dc0d: add rdi, rcx
    rdi = v8016;

    // 0x14078dc21: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5184;

    // 0x14078dc28: sub rcx, rdi
    rcx = t273;

    // 0x14078dc30: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5658;

    // 0x14078dc37: sub rsi, rdi
    rsi = t274;

    // 0x14078dc3a: sub rsi, rcx
    rsi = v8073;

    // 0x14078dc3d: mov r9, rsi
    r9 = v8081;

    // 0x14078dc4a: add rsi, r9
    rsi = t275;

    // 0x14078dc52: add rdi, qword ptr [rbp - 0x98]
    rdi = t276;

    // 0x14078dc59: add rdi, rcx
    rdi = v8105;

    // 0x14078dc66: add rcx, rdi
    rcx = t277;

    // 0x14078dc69: add rcx, rsi
    rcx = v8123;

    // 0x14078dc73: mov rdi, rbx
    rdi = v7904;

    // 0x14078dc76: sub rdi, rax
    rdi = t278;

    // 0x14078dc83: add rcx, rdi
    rcx = t279;

    // 0x14078dc8a: sub rdi, rcx
    rdi = v8152;

    // 0x14078dc97: add rsi, rdi
    rsi = t280;

    // 0x14078dc9e: sub rdi, rsi
    rdi = v8174;

    // 0x14078dca1: mov r9, rdi
    r9 = v8196;

    // 0x14078dcae: add rdi, r9
    rdi = t281;

    // 0x14078dcbc: add rdx, rax
    rdx = t282;

    // 0x14078dcbf: add rdx, rcx
    rdx = v8228;

    // 0x14078dcc2: add rdx, rsi
    rdx = v8236;

    // 0x14078dcc5: add rdx, rdi
    rdx = v8244;

    // 0x14078dcd2: add rcx, rdx
    rcx = t283;

    // 0x14078dcd5: add rcx, qword ptr [rbp - 0x20]
    rcx = t284;

    // 0x14078dcd9: mov r12, r10
    r12 = v7433;

    // 0x14078dce3: pop rbp
    rbp = v2057;

    // 0x140422075: mov rsp, r12
    rsp = v8278;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7446;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7459;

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
    rsi = v7374;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7595;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7717;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7834;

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
    rdx = v8036;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140422085: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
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
    *(uint8_t*)0x7fff001fee97 = t299;
    *(uint8_t*)0x7fff001fee96 = t300;
    *(uint8_t*)0x7fff001fee95 = t301;
    *(uint8_t*)0x7fff001fee94 = t302;
    *(uint8_t*)0x7fff001fee93 = t303;
    *(uint8_t*)0x7fff001fee92 = t304;
    *(uint8_t*)0x7fff001fee91 = t305;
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
    *(uint8_t*)0x7fff001feecf = t306;
    *(uint8_t*)0x7fff001feece = t307;
    *(uint8_t*)0x7fff001feecd = t308;
    *(uint8_t*)0x7fff001feecc = t309;
    *(uint8_t*)0x7fff001feecb = t310;
    *(uint8_t*)0x7fff001feeca = t311;
    *(uint8_t*)0x7fff001feec9 = t312;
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
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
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
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t327;
    *(uint8_t*)0x7fff001fef3e = t328;
    *(uint8_t*)0x7fff001fef3d = t329;
    *(uint8_t*)0x7fff001fef3c = t330;
    *(uint8_t*)0x7fff001fef3b = t331;
    *(uint8_t*)0x7fff001fef3a = t332;
    *(uint8_t*)0x7fff001fef39 = t333;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t334;
    *(uint8_t*)0x7fff001fef46 = t335;
    *(uint8_t*)0x7fff001fef45 = t336;
    *(uint8_t*)0x7fff001fef44 = t337;
    *(uint8_t*)0x7fff001fef43 = t338;
    *(uint8_t*)0x7fff001fef42 = t339;
    *(uint8_t*)0x7fff001fef41 = t340;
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
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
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
    *(uint8_t*)0x7fff001fef97 = t348;
    *(uint8_t*)0x7fff001fef96 = t349;
    *(uint8_t*)0x7fff001fef95 = t350;
    *(uint8_t*)0x7fff001fef94 = t351;
    *(uint8_t*)0x7fff001fef93 = t352;
    *(uint8_t*)0x7fff001fef92 = t353;
    *(uint8_t*)0x7fff001fef91 = t354;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t355;
    *(uint8_t*)0x7fff001fef9e = t356;
    *(uint8_t*)0x7fff001fef9d = t357;
    *(uint8_t*)0x7fff001fef9c = t358;
    *(uint8_t*)0x7fff001fef9b = t359;
    *(uint8_t*)0x7fff001fef9a = t360;
    *(uint8_t*)0x7fff001fef99 = t361;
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
    *(uint8_t*)0x7fff001fefb7 = t362;
    *(uint8_t*)0x7fff001fefb6 = t363;
    *(uint8_t*)0x7fff001fefb5 = t364;
    *(uint8_t*)0x7fff001fefb4 = t365;
    *(uint8_t*)0x7fff001fefb3 = t366;
    *(uint8_t*)0x7fff001fefb2 = t367;
    *(uint8_t*)0x7fff001fefb1 = t368;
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

    // 0x14049b54c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a6ca32: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a6ca43: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14078cbda: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14078cbf5: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x14078cc1d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1fa46e03218e21ad;

    // 0x14078cc26: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2835;

    // 0x14078cc39: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1fa46e03218e21ae;

    // 0x14078cc90: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2907;

    // 0x14078ccc7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf3e26906e1592c4b;

    // 0x14078ccca: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14078ccda: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf3e26906e1592c4c;

    // 0x14078ccea: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3051;

    // 0x14078cd15: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3114;

    // 0x14078cd43: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3174;

    // 0x14078cd6e: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x14078cd78: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x1d;
    *(uint8_t*)0x7fff001fed36 = 0x82;
    *(uint8_t*)0x7fff001fed35 = 0xa8;
    *(uint8_t*)0x7fff001fed34 = 0x2a;
    *(uint8_t*)0x7fff001fed33 = 0xb;
    *(uint8_t*)0x7fff001fed32 = 0x74;
    *(uint8_t*)0x7fff001fed31 = 0xea;
    *(uint64_t*)0x7fff001fed30 = v3245;

    // 0x14078cd99: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xdf;
    *(uint8_t*)0x7fff001fed05 = 0xf7;
    *(uint8_t*)0x7fff001fed04 = 0x25;
    *(uint8_t*)0x7fff001fed03 = 0x4e;
    *(uint8_t*)0x7fff001fed02 = 0xe;
    *(uint8_t*)0x7fff001fed01 = 0x72;
    *(uint64_t*)0x7fff001fed00 = v3275;

    // 0x14078cdcd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14078cde0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc18af6a00c83d6c8;

    // 0x14078cde9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3383;

    // 0x14078cdfa: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x5d;
    *(uint8_t*)0x7fff001fedce = 0x7c;
    *(uint8_t*)0x7fff001fedcd = 0x89;
    *(uint8_t*)0x7fff001fedcc = 0x12;
    *(uint8_t*)0x7fff001fedcb = 0x49;
    *(uint8_t*)0x7fff001fedca = 0x8e;
    *(uint8_t*)0x7fff001fedc9 = 0x44;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x14078ce1e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xaf;
    *(uint8_t*)0x7fff001fed26 = 0xba;
    *(uint8_t*)0x7fff001fed25 = 0x3e;
    *(uint8_t*)0x7fff001fed24 = 0xdb;
    *(uint8_t*)0x7fff001fed23 = 0x47;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0x57;
    *(uint64_t*)0x7fff001fed20 = v3464;

    // 0x14078ce33: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3483;

    // 0x14078ce5e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3522;

    // 0x14078ced5: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078cedb: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x471b131;

    // 0x14078cede: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v3583;

    // 0x14078cee8: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xe;
    *(uint8_t*)0x7fff001fed9e = 0xe4;
    *(uint8_t*)0x7fff001fed9d = 0xd8;
    *(uint8_t*)0x7fff001fed9c = 0xf2;
    *(uint8_t*)0x7fff001fed9b = 0x8c;
    *(uint8_t*)0x7fff001fed9a = 0x94;
    *(uint8_t*)0x7fff001fed99 = 0x4f;
    *(uint64_t*)0x7fff001fed98 = v3715;

    // 0x14078cef3: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t369;
    *(uint8_t*)0x7fff001fede6 = t370;
    *(uint8_t*)0x7fff001fede5 = t371;
    *(uint8_t*)0x7fff001fede4 = t372;
    *(uint8_t*)0x7fff001fede3 = t373;
    *(uint8_t*)0x7fff001fede2 = t374;
    *(uint8_t*)0x7fff001fede1 = t375;
    *(uint64_t*)0x7fff001fede0 = v3728;

    // 0x14078cefb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t376;
    *(uint8_t*)0x7fff001fee0e = t377;
    *(uint8_t*)0x7fff001fee0d = t378;
    *(uint8_t*)0x7fff001fee0c = t379;
    *(uint8_t*)0x7fff001fee0b = t380;
    *(uint8_t*)0x7fff001fee0a = t381;
    *(uint8_t*)0x7fff001fee09 = t382;
    *(uint64_t*)0x7fff001fee08 = v3741;

    // 0x14078cf0a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t383;
    *(uint8_t*)0x7fff001fee16 = t384;
    *(uint8_t*)0x7fff001fee15 = t385;
    *(uint8_t*)0x7fff001fee14 = t386;
    *(uint8_t*)0x7fff001fee13 = t387;
    *(uint8_t*)0x7fff001fee12 = t388;
    *(uint8_t*)0x7fff001fee11 = t389;
    *(uint64_t*)0x7fff001fee10 = v3756;

    // 0x14078cf15: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t390;
    *(uint8_t*)0x7fff001fed1e = t391;
    *(uint8_t*)0x7fff001fed1d = t392;
    *(uint8_t*)0x7fff001fed1c = t393;
    *(uint8_t*)0x7fff001fed1b = t394;
    *(uint8_t*)0x7fff001fed1a = t395;
    *(uint8_t*)0x7fff001fed19 = t396;
    *(uint64_t*)0x7fff001fed18 = v3769;

    // 0x14078cf23: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t397;
    *(uint8_t*)0x7fff001fedae = t398;
    *(uint8_t*)0x7fff001fedad = t399;
    *(uint8_t*)0x7fff001fedac = t400;
    *(uint8_t*)0x7fff001fedab = t401;
    *(uint8_t*)0x7fff001fedaa = t402;
    *(uint8_t*)0x7fff001feda9 = t403;
    *(uint64_t*)0x7fff001feda8 = v3782;

    // 0x14078cf31: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t404;
    *(uint8_t*)0x7fff001feda6 = t405;
    *(uint8_t*)0x7fff001feda5 = t406;
    *(uint8_t*)0x7fff001feda4 = t407;
    *(uint8_t*)0x7fff001feda3 = t408;
    *(uint8_t*)0x7fff001feda2 = t409;
    *(uint8_t*)0x7fff001feda1 = t410;
    *(uint64_t*)0x7fff001feda0 = v3795;

    // 0x14078cf3f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t411;
    *(uint8_t*)0x7fff001fedde = t412;
    *(uint8_t*)0x7fff001feddd = t413;
    *(uint8_t*)0x7fff001feddc = t414;
    *(uint8_t*)0x7fff001feddb = t415;
    *(uint8_t*)0x7fff001fedda = t416;
    *(uint8_t*)0x7fff001fedd9 = t417;
    *(uint64_t*)0x7fff001fedd8 = v3808;

    // 0x14078cf4a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t418;
    *(uint8_t*)0x7fff001fedd6 = t419;
    *(uint8_t*)0x7fff001fedd5 = t420;
    *(uint8_t*)0x7fff001fedd4 = t421;
    *(uint8_t*)0x7fff001fedd3 = t422;
    *(uint8_t*)0x7fff001fedd2 = t423;
    *(uint8_t*)0x7fff001fedd1 = t424;
    *(uint64_t*)0x7fff001fedd0 = v3821;

    // 0x14078cf55: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t425;
    *(uint8_t*)0x7fff001fecfe = t426;
    *(uint8_t*)0x7fff001fecfd = t427;
    *(uint8_t*)0x7fff001fecfc = t428;
    *(uint8_t*)0x7fff001fecfb = t429;
    *(uint8_t*)0x7fff001fecfa = t430;
    *(uint8_t*)0x7fff001fecf9 = t431;
    *(uint64_t*)0x7fff001fecf8 = v3834;

    // 0x14078cf6a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3849;

    // 0x14078cf7c: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3864;

    // 0x14078cf97: mov qword ptr [rdx + r13], r9
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v3887;

    // 0x14078cfbc: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078cfc8: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078cfd6: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x3ba0818;

    // 0x14078cffb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x80;
    *(uint8_t*)0x7fff001fed3e = 0x1d;
    *(uint8_t*)0x7fff001fed3d = 0xd0;
    *(uint8_t*)0x7fff001fed3c = 0x40;
    *(uint8_t*)0x7fff001fed3b = 0xc4;
    *(uint8_t*)0x7fff001fed3a = 0x71;
    *(uint8_t*)0x7fff001fed39 = 0xb1;
    *(uint64_t*)0x7fff001fed38 = v4080;

    // 0x14078d0b2: cmp r9, rsi
    *(bytes<0>*)<sym> = v4267;

    // 0x14078d0bb: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d0cd: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xfa;
    *(uint8_t*)0x7fff001fed46 = 0xa4;
    *(uint8_t*)0x7fff001fed45 = 0x45;
    *(uint8_t*)0x7fff001fed44 = 0x9c;
    *(uint8_t*)0x7fff001fed43 = 0x31;
    *(uint8_t*)0x7fff001fed42 = 0xb2;
    *(uint8_t*)0x7fff001fed41 = 0xe9;
    *(uint64_t*)0x7fff001fed40 = v4342;

    // 0x14078d0f2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x80;
    *(uint8_t*)0x7fff001fed56 = 0x1d;
    *(uint8_t*)0x7fff001fed55 = 0xd0;
    *(uint8_t*)0x7fff001fed54 = 0x40;
    *(uint8_t*)0x7fff001fed53 = 0xc4;
    *(uint8_t*)0x7fff001fed52 = 0x71;
    *(uint8_t*)0x7fff001fed51 = 0xb1;
    *(uint64_t*)0x7fff001fed50 = v4398;

    // 0x14078d226: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001ff027 = t432;
    *(uint8_t*)0x7fff001ff026 = t433;
    *(uint8_t*)0x7fff001ff025 = t434;
    *(uint8_t*)0x7fff001ff024 = t435;
    *(uint8_t*)0x7fff001ff023 = t436;
    *(uint8_t*)0x7fff001ff022 = t437;
    *(uint8_t*)0x7fff001ff021 = t438;
    *(uint64_t*)0x7fff001ff020 = v4732;

    // 0x14078d240: cmp r9, rcx
    *(bytes<0>*)<sym> = t439;

    // 0x14078d246: and eax, esi
    *(bytes<0>*)<sym> = t440;

    // 0x14078d33c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5061;

    // 0x14078d363: and ecx, r8d
    *(bytes<0>*)<sym> = t441;

    // 0x14078d369: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t442;
    *(uint8_t*)0x7fff001fee1e = t443;
    *(uint8_t*)0x7fff001fee1d = t444;
    *(uint8_t*)0x7fff001fee1c = t445;
    *(uint8_t*)0x7fff001fee1b = t446;
    *(uint8_t*)0x7fff001fee1a = t447;
    *(uint8_t*)0x7fff001fee19 = t448;
    *(uint64_t*)0x7fff001fee18 = v5113;

    // 0x14078d39c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t449;
    *(uint8_t*)0x7fff001fed4e = t450;
    *(uint8_t*)0x7fff001fed4d = t451;
    *(uint8_t*)0x7fff001fed4c = t452;
    *(uint8_t*)0x7fff001fed4b = t453;
    *(uint8_t*)0x7fff001fed4a = t454;
    *(uint8_t*)0x7fff001fed49 = t455;
    *(uint64_t*)0x7fff001fed48 = v5184;

    // 0x14078d450: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t456;
    *(uint8_t*)0x7fff001fed6e = t457;
    *(uint8_t*)0x7fff001fed6d = t458;
    *(uint8_t*)0x7fff001fed6c = t459;
    *(uint8_t*)0x7fff001fed6b = t460;
    *(uint8_t*)0x7fff001fed6a = t461;
    *(uint8_t*)0x7fff001fed69 = t462;
    *(uint64_t*)0x7fff001fed68 = v5393;

    // 0x14078d493: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t463;
    *(uint8_t*)0x7fff001fed66 = t464;
    *(uint8_t*)0x7fff001fed65 = t465;
    *(uint8_t*)0x7fff001fed64 = t466;
    *(uint8_t*)0x7fff001fed63 = t467;
    *(uint8_t*)0x7fff001fed62 = t468;
    *(uint8_t*)0x7fff001fed61 = t469;
    *(uint64_t*)0x7fff001fed60 = v5473;

    // 0x14078d4b4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t470;
    *(uint8_t*)0x7fff001fed76 = t471;
    *(uint8_t*)0x7fff001fed75 = t472;
    *(uint8_t*)0x7fff001fed74 = t473;
    *(uint8_t*)0x7fff001fed73 = t474;
    *(uint8_t*)0x7fff001fed72 = t475;
    *(uint8_t*)0x7fff001fed71 = t476;
    *(uint64_t*)0x7fff001fed70 = v5511;

    // 0x14078d4d4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5552;

    // 0x14078d4ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5587;

    // 0x14078d522: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t477;
    *(uint8_t*)0x7fff001fed5e = t478;
    *(uint8_t*)0x7fff001fed5d = t479;
    *(uint8_t*)0x7fff001fed5c = t480;
    *(uint8_t*)0x7fff001fed5b = t481;
    *(uint8_t*)0x7fff001fed5a = t482;
    *(uint8_t*)0x7fff001fed59 = t483;
    *(uint64_t*)0x7fff001fed58 = v5658;

    // 0x14078d5ee: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x84;

    // 0x14078d614: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5937;

    // 0x14078d665: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x529a6f0882512b52;

    // 0x14078d6d2: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t484;
    *(uint8_t*)0x7fff001fed7e = t485;
    *(uint8_t*)0x7fff001fed7d = t486;
    *(uint8_t*)0x7fff001fed7c = t487;
    *(uint8_t*)0x7fff001fed7b = t488;
    *(uint8_t*)0x7fff001fed7a = t489;
    *(uint8_t*)0x7fff001fed79 = t490;
    *(uint64_t*)0x7fff001fed78 = v6182;

    // 0x14078d735: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6281;

    // 0x14078d768: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6180;

    // 0x14078d76f: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t491;
    *(uint8_t*)0x7fff001fed86 = t492;
    *(uint8_t*)0x7fff001fed85 = t493;
    *(uint8_t*)0x7fff001fed84 = t494;
    *(uint8_t*)0x7fff001fed83 = t495;
    *(uint8_t*)0x7fff001fed82 = t496;
    *(uint8_t*)0x7fff001fed81 = t497;
    *(uint64_t*)0x7fff001fed80 = v6404;

    // 0x14078d783: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xe7;
    *(uint8_t*)0x7fff001fede6 = 0x11;
    *(uint8_t*)0x7fff001fede5 = 0x80;
    *(uint8_t*)0x7fff001fede4 = 0x38;
    *(uint8_t*)0x7fff001fede3 = 0x80;
    *(uint8_t*)0x7fff001fede2 = 0x6d;
    *(uint8_t*)0x7fff001fede1 = 0x2d;
    *(uint64_t*)0x7fff001fede0 = v6425;

    // 0x14078d797: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6447;

    // 0x14078d80c: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t498;
    *(uint8_t*)0x7fff001fedd6 = t499;
    *(uint8_t*)0x7fff001fedd5 = t500;
    *(uint8_t*)0x7fff001fedd4 = t501;
    *(uint8_t*)0x7fff001fedd3 = t502;
    *(uint8_t*)0x7fff001fedd2 = t503;
    *(uint8_t*)0x7fff001fedd1 = t504;
    *(uint64_t*)0x7fff001fedd0 = v6621;

    // 0x14078d817: or eax, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x14078d819: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t505;

    // 0x14078d827: mov eax, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x14078d82c: and eax, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14078d82f: and edi, r11d
    *(bytes<0>*)<sym> = t507;

    // 0x14078d846: mov esi, r12d
    *(bytes<0>*)<sym> = t508;

    // 0x14078d849: and esi, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x14078d84c: lea r9d, [rcx + r12]
    *(bytes<0>*)<sym> = t508;

    // 0x14078d850: or r12d, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x14078d855: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d85c: cmp edx, edi
    *(bytes<0>*)<sym> = t510;

    // 0x14078d861: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t511;

    // 0x14078d86d: sub r9d, eax
    *(bytes<0>*)<sym> = t512;

    // 0x14078d87a: and r8d, r11d
    *(bytes<0>*)<sym> = t513;

    // 0x14078d87d: and r10d, r11d
    *(bytes<0>*)<sym> = t514;

    // 0x14078d887: mov eax, r9d
    *(bytes<0>*)<sym> = t515;

    // 0x14078d88a: and eax, r11d
    *(bytes<0>*)<sym> = t516;

    // 0x14078d88d: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t517;
    *(uint8_t*)0x7fff001fedc2 = t518;
    *(uint8_t*)0x7fff001fedc1 = t519;
    *(uint8_t*)0x7fff001fedc0 = t520;
    *(uint32_t*)0x7fff001fedc0 = v6849;

    // 0x14078d894: lea eax, [r9 + r13]
    *(bytes<0>*)<sym> = t515;

    // 0x14078d898: or r9d, r13d
    *(bytes<0>*)<sym> = t515;

    // 0x14078d89e: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d8ba: mov byte ptr [rsi + rdi], r14b
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x14078d8be: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x14078d8c5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d8d9: cmp r10d, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x14078d8e0: mov ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t511;

    // 0x14078d8e3: add r12d, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x14078d8e6: neg r12d
    *(bytes<0>*)<sym> = t523;

    // 0x14078d8eb: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t524;

    // 0x14078d902: mov edx, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x14078d904: and edx, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x14078d906: or edx, r14d
    *(bytes<0>*)<sym> = t527;

    // 0x14078d90e: and r10d, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x14078d914: sub eax, edx
    *(bytes<0>*)<sym> = t529;

    // 0x14078d916: and r11d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x14078d930: mov ecx, eax
    *(bytes<0>*)<sym> = t531;

    // 0x14078d93a: cmp dword ptr [rbp - 0x70], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d94c: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d95d: cmp r11d, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x14078d97b: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x80;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xd0;
    *(uint8_t*)0x7fff001ff00c = 0x40;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x71;
    *(uint8_t*)0x7fff001ff009 = 0xb1;
    *(uint64_t*)0x7fff001ff008 = v7213;

    // 0x14078d985: add edx, r9d
    *(bytes<0>*)<sym> = t533;

    // 0x14078d988: neg edx
    *(bytes<0>*)<sym> = t534;

    // 0x14078d98a: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t535;

    // 0x14078d99a: movzx eax, dl
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x14078da21: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t538;
    *(uint8_t*)0x7fff001fee16 = t539;
    *(uint8_t*)0x7fff001fee15 = t540;
    *(uint8_t*)0x7fff001fee14 = t541;
    *(uint8_t*)0x7fff001fee13 = t542;
    *(uint8_t*)0x7fff001fee12 = t543;
    *(uint8_t*)0x7fff001fee11 = t544;
    *(uint64_t*)0x7fff001fee10 = v7420;

    // 0x14078da2c: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = t538;
    *(uint8_t*)0x7fff001fee46 = t539;
    *(uint8_t*)0x7fff001fee45 = t540;
    *(uint8_t*)0x7fff001fee44 = t541;
    *(uint8_t*)0x7fff001fee43 = t542;
    *(uint8_t*)0x7fff001fee42 = t543;
    *(uint8_t*)0x7fff001fee41 = t544;
    *(uint64_t*)0x7fff001fee40 = v7420;

    // 0x14078da36: mov qword ptr [r10 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t545;
    *(uint8_t*)0x7fff001fee4e = t546;
    *(uint8_t*)0x7fff001fee4d = t547;
    *(uint8_t*)0x7fff001fee4c = t548;
    *(uint8_t*)0x7fff001fee4b = t549;
    *(uint8_t*)0x7fff001fee4a = t550;
    *(uint8_t*)0x7fff001fee49 = t551;
    *(uint64_t*)0x7fff001fee48 = v7446;

    // 0x14078da3e: mov qword ptr [r10 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t552;
    *(uint8_t*)0x7fff001fee76 = t553;
    *(uint8_t*)0x7fff001fee75 = t554;
    *(uint8_t*)0x7fff001fee74 = t555;
    *(uint8_t*)0x7fff001fee73 = t556;
    *(uint8_t*)0x7fff001fee72 = t557;
    *(uint8_t*)0x7fff001fee71 = t558;
    *(uint64_t*)0x7fff001fee70 = v7459;

    // 0x14078da42: mov qword ptr [r10 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t559;
    *(uint8_t*)0x7fff001feece = t560;
    *(uint8_t*)0x7fff001feecd = t561;
    *(uint8_t*)0x7fff001feecc = t562;
    *(uint8_t*)0x7fff001feecb = t563;
    *(uint8_t*)0x7fff001feeca = t564;
    *(uint8_t*)0x7fff001feec9 = t565;
    *(uint64_t*)0x7fff001feec8 = v7374;

    // 0x14078da52: movzx edi, bl
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x14078da7b: mov qword ptr [r10 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t568;
    *(uint8_t*)0x7fff001feeee = t569;
    *(uint8_t*)0x7fff001feeed = t570;
    *(uint8_t*)0x7fff001feeec = t571;
    *(uint8_t*)0x7fff001feeeb = t572;
    *(uint8_t*)0x7fff001feeea = t573;
    *(uint8_t*)0x7fff001feee9 = t574;
    *(uint64_t*)0x7fff001feee8 = v7526;

    // 0x14078dab4: mov qword ptr [r10 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t575;
    *(uint8_t*)0x7fff001fef2e = t576;
    *(uint8_t*)0x7fff001fef2d = t577;
    *(uint8_t*)0x7fff001fef2c = t578;
    *(uint8_t*)0x7fff001fef2b = t579;
    *(uint8_t*)0x7fff001fef2a = t580;
    *(uint8_t*)0x7fff001fef29 = t581;
    *(uint64_t*)0x7fff001fef28 = v7595;

    // 0x14078db0b: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t582;
    *(uint8_t*)0x7fff001fef36 = t583;
    *(uint8_t*)0x7fff001fef35 = t584;
    *(uint8_t*)0x7fff001fef34 = t585;
    *(uint8_t*)0x7fff001fef33 = t586;
    *(uint8_t*)0x7fff001fef32 = t587;
    *(uint8_t*)0x7fff001fef31 = t588;
    *(uint64_t*)0x7fff001fef30 = v7717;

    // 0x14078db63: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t589;
    *(uint8_t*)0x7fff001fef3e = t590;
    *(uint8_t*)0x7fff001fef3d = t591;
    *(uint8_t*)0x7fff001fef3c = t592;
    *(uint8_t*)0x7fff001fef3b = t593;
    *(uint8_t*)0x7fff001fef3a = t594;
    *(uint8_t*)0x7fff001fef39 = t595;
    *(uint64_t*)0x7fff001fef38 = v7834;

    // 0x14078dc10: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t596;
    *(uint8_t*)0x7fff001fefb6 = t597;
    *(uint8_t*)0x7fff001fefb5 = t598;
    *(uint8_t*)0x7fff001fefb4 = t599;
    *(uint8_t*)0x7fff001fefb3 = t600;
    *(uint8_t*)0x7fff001fefb2 = t601;
    *(uint8_t*)0x7fff001fefb1 = t602;
    *(uint64_t*)0x7fff001fefb0 = v8036;

    // 0x14078dc6c: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t603;
    *(uint8_t*)0x7fff001fefde = t604;
    *(uint8_t*)0x7fff001fefdd = t605;
    *(uint8_t*)0x7fff001fefdc = t606;
    *(uint8_t*)0x7fff001fefdb = t607;
    *(uint8_t*)0x7fff001fefda = t608;
    *(uint8_t*)0x7fff001fefd9 = t609;
    *(uint64_t*)0x7fff001fefd8 = v8131;

    // 0x140422078: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x14042207d;

    // 0x140422085: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x140422089;

    // 0x801dd040c471b131: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t610;
    *(uint8_t*)0x801dd040c471b131 = t610;

    // 0x801dd040c471b133: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t611;
    *(uint8_t*)0x801dd040c471b131 = t611;

    // 0x801dd040c471b135: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t612;
    *(uint8_t*)0x801dd040c471b131 = t612;

    // 0x801dd040c471b137: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t613;
    *(uint8_t*)0x801dd040c471b131 = t613;

    // 0x801dd040c471b139: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t614;
    *(uint8_t*)0x801dd040c471b131 = t614;

    // 0x801dd040c471b13b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t615;
    *(uint8_t*)0x801dd040c471b131 = t615;

    // 0x801dd040c471b13d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t616;
    *(uint8_t*)0x801dd040c471b131 = t616;

    // 0x801dd040c471b13f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t617;
    *(uint8_t*)0x801dd040c471b131 = t617;

    // 0x801dd040c471b141: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t618;
    *(uint8_t*)0x801dd040c471b131 = t618;

    // 0x801dd040c471b143: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t619;
    *(uint8_t*)0x801dd040c471b131 = t619;

    // 0x801dd040c471b145: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t620;
    *(uint8_t*)0x801dd040c471b131 = t620;

    // 0x801dd040c471b147: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t621;
    *(uint8_t*)0x801dd040c471b131 = t621;

    // 0x801dd040c471b149: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t622;
    *(uint8_t*)0x801dd040c471b131 = t622;

    // 0x801dd040c471b14b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t623;
    *(uint8_t*)0x801dd040c471b131 = t623;

    // 0x801dd040c471b14d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t624;
    *(uint8_t*)0x801dd040c471b131 = t624;

    // 0x801dd040c471b14f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t625;
    *(uint8_t*)0x801dd040c471b131 = t625;

    // 0x801dd040c471b151: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t626;
    *(uint8_t*)0x801dd040c471b131 = t626;

    // 0x801dd040c471b153: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t627;
    *(uint8_t*)0x801dd040c471b131 = t627;

    // 0x801dd040c471b155: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t628;
    *(uint8_t*)0x801dd040c471b131 = t628;

    // 0x801dd040c471b157: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t629;
    *(uint8_t*)0x801dd040c471b131 = t629;

    // 0x801dd040c471b159: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t630;
    *(uint8_t*)0x801dd040c471b131 = t630;

    // 0x801dd040c471b15b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t631;
    *(uint8_t*)0x801dd040c471b131 = t631;

    // 0x801dd040c471b15d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t632;
    *(uint8_t*)0x801dd040c471b131 = t632;

    // 0x801dd040c471b15f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t633;
    *(uint8_t*)0x801dd040c471b131 = t633;

    // 0x801dd040c471b161: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t634;
    *(uint8_t*)0x801dd040c471b131 = t634;

    // 0x801dd040c471b163: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t635;
    *(uint8_t*)0x801dd040c471b131 = t635;

    // 0x801dd040c471b165: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t636;
    *(uint8_t*)0x801dd040c471b131 = t636;

    // 0x801dd040c471b167: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t637;
    *(uint8_t*)0x801dd040c471b131 = t637;

    // 0x801dd040c471b169: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t638;
    *(uint8_t*)0x801dd040c471b131 = t638;

    // 0x801dd040c471b16b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t639;
    *(uint8_t*)0x801dd040c471b131 = t639;

    // 0x801dd040c471b16d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t640;
    *(uint8_t*)0x801dd040c471b131 = t640;

    // 0x801dd040c471b16f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t641;
    *(uint8_t*)0x801dd040c471b131 = t641;

    // 0x801dd040c471b171: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t642;
    *(uint8_t*)0x801dd040c471b131 = t642;

    // 0x801dd040c471b173: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t643;
    *(uint8_t*)0x801dd040c471b131 = t643;

    // 0x801dd040c471b175: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t644;
    *(uint8_t*)0x801dd040c471b131 = t644;

    // 0x801dd040c471b177: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t645;
    *(uint8_t*)0x801dd040c471b131 = t645;

    // 0x801dd040c471b179: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t646;
    *(uint8_t*)0x801dd040c471b131 = t646;

    // 0x801dd040c471b17b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t647;
    *(uint8_t*)0x801dd040c471b131 = t647;

    // 0x801dd040c471b17d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t648;
    *(uint8_t*)0x801dd040c471b131 = t648;

    // 0x801dd040c471b17f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t649;
    *(uint8_t*)0x801dd040c471b131 = t649;

    // 0x801dd040c471b181: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t650;
    *(uint8_t*)0x801dd040c471b131 = t650;

    // 0x801dd040c471b183: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t651;
    *(uint8_t*)0x801dd040c471b131 = t651;

    // 0x801dd040c471b185: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t652;
    *(uint8_t*)0x801dd040c471b131 = t652;
```
