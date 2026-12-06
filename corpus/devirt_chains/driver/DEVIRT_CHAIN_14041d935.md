# Devirtualized pseudocode — chain driver_14041d935

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041d935` |
| seed | `0x2a50892562b27929` |
| insns_emulated | `3747` |
| expected_insns | `1059` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc347ae30403ee886` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1019 |
| raw mem_writes | 6439 |
| stmts after lifting | 2350 |
| constant-only writes before fold | 1248 |
| constant-only writes after fold  | 1248 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 692 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xc347ae30403ed43e
   rcx = 0xdaf9be0bf4321225
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc347ae30403ee888
```

## CSE common sub-expressions

```
    t1 = (v2982 & v2980)
    t2 = (v3044 >> 0x19)
    t3 = (v3057 & v2980)
    t4 = (v3102 >> 0x32)
    t5 = (v4136 ^ v4134)
    t6 = (v4140 * v4134)
    t7 = (v4151 >> 0x3c)
    t8 = (v4160 >> 0x20)
    t9 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t10 = (v4178 ^ v4176)
   t11 = (v4180 * v4176)
   t12 = (v4191 >> 0x3c)
   t13 = (v4200 >> 0x20)
   t14 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t15 = (v4169 ^ v4147)
   t16 = (v4216 * v4134)
   t17 = (v4209 ^ v4187)
   t18 = (v4227 * v4176)
   t19 = (v4234 ^ v4223)
   t20 = (v4245 ^ v4238)
   t21 = (v4267 ^ v4254)
   t22 = (v4269 * v4254)
   t23 = (v4280 >> 0x3c)
   t24 = (v4289 >> 0x20)
   t25 = (v4291 >> (zext<64>(extract<7:0>(v4282)) & 0x3f))
   t26 = (v4298 ^ v4276)
   t27 = (v4305 * v4254)
   t28 = (v4312 ^ v4223)
   t29 = (v4336 ^ v4329)
   t30 = (v4338 | v4247)
   t31 = concat(0x0, ((v4374 == 1) ? 0x1 : 0x0))
   t32 = (v4380 ^ v4378)
   t33 = (v4382 * v4378)
   t34 = (v4393 >> 0x3c)
   t35 = (v4402 >> 0x20)
   t36 = (v4404 >> (zext<64>(extract<7:0>(v4395)) & 0x3f))
   t37 = (v4411 ^ v4389)
   t38 = (v4418 * v4378)
   t39 = (v4425 ^ v4316)
   t40 = concat(0x0, ((v4444 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4450)
   t42 = (v4473 & v4471)
   t43 = (v4475 + v4475)
   t44 = (v4471 + v4490)
   t45 = (v4492 - v4482)
   t46 = (v4506 * v4504)
   t47 = (v4494 & v4523)
   t48 = (v4532 >> 0x29)
   t49 = (v4471 >> 0x28)
   t50 = zext<?>(v4548)
   t51 = zext<?>(v4564)
   t52 = (v4496 & v4523)
   t53 = zext<?>(v4588)
   t54 = zext<?>(v4597)
   t55 = (v4598 << 0x29)
   t56 = (v4606 | v4573)
   t57 = (v4705 * v4458)
   t58 = (v4724 * v2050)
   t59 = (v4746 * v4707)
   t60 = (v4748 - v4613)
   t61 = (v4771 + v4752)
   t62 = (v4794 * v2049)
   t63 = (v5129 & v5114)
   t64 = (v5156 >> 0x18)
   t65 = (v5158 & v5114)
   t66 = (v5127 >> 0x30)
   t67 = (v5589 ^ v5587)
   t68 = (v5591 * v5587)
   t69 = (v5602 >> 0x3c)
   t70 = (v5611 >> 0x20)
   t71 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t72 = (v5620 ^ v5598)
   t73 = (v5634 * v5587)
   t74 = (v5641 ^ v4223)
   t75 = (v5865 * v5867)
   t76 = (v5884 * v5869)
   t77 = (v5886 - v5627)
   t78 = (v5928 + v5652)
   t79 = (v5930 * v5867)
   t80 = (v5983 - v5938)
   t81 = (v6193 - v6185)
   t82 = (v6203 + v6195)
   t83 = (v6236 - v6217)
   t84 = (v6263 - v6217)
   t85 = (v6285 ^ v6281)
   t86 = (v6287 * v6281)
   t87 = (v6298 >> 0x3c)
   t88 = (v6307 >> 0x20)
   t89 = (v6309 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
   t90 = (v6325 ^ v6323)
   t91 = (v6327 * v6323)
   t92 = (v6338 >> 0x3c)
   t93 = (v6347 >> 0x20)
   t94 = (v6349 >> (zext<64>(extract<7:0>(v6340)) & 0x3f))
   t95 = (v6316 ^ v6294)
   t96 = (v6363 * v6281)
   t97 = (v6356 ^ v6334)
   t98 = (v6374 * v6323)
   t99 = (v6381 ^ v6370)
  t100 = (v6392 ^ v6385)
  t101 = (v6403 ^ v6401)
  t102 = (v6405 * v6401)
  t103 = (v6416 >> 0x3c)
  t104 = (v6425 >> 0x20)
  t105 = (v6427 >> (zext<64>(extract<7:0>(v6418)) & 0x3f))
  t106 = (v6434 ^ v6412)
  t107 = (v6441 * v6401)
  t108 = (v6448 ^ v6370)
  t109 = (v6459 ^ v6452)
  t110 = (v6470 ^ v6468)
  t111 = (v6472 * v6468)
  t112 = (v6483 >> 0x3c)
  t113 = (v6492 >> 0x20)
  t114 = (v6494 >> (zext<64>(extract<7:0>(v6485)) & 0x3f))
  t115 = (v6461 | v6394)
  t116 = (v6501 ^ v6479)
  t117 = (v6515 * v6468)
  t118 = (v6522 ^ v6370)
  t119 = (v6533 ^ v6526)
  t120 = (v6535 | v6508)
  t121 = concat(0x0, ((v6554 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v6558)
  t123 = (v6217 + v5396)
  t124 = (v6589 + v6581)
  t125 = (v6653 * v6715)
  t126 = (v6740 - v6717)
  t127 = (v6750 + v6742)
  t128 = (v6814 + v6705)
  t129 = (v6717 + v6832)
  t130 = (v6876 * v6878)
  t131 = (v6880 + v4613)
  t132 = (v6892 + v4731)
  t133 = (v6732 + v6994)
  t134 = (v7015 * v7033)
  t135 = (v7039 & v7043)
  t136 = (v7005 & v7043)
  t137 = (v7041 >> 0x28)
  t138 = zext<?>(v7075)
  t139 = zext<?>(v7091)
  t140 = zext<?>(v7115)
  t141 = (v7116 << 0x28)
  t142 = (v6732 - v7035)
  t143 = (v7033 - v7035)
  t144 = (v7035 + v6832)
  t145 = (v7138 + v7131)
  t146 = zext<?>(v7217)
  t147 = zext<?>(v7225)
  t148 = (v7244 * v7233)
  t149 = (v7248 + v7242)
  t150 = (v7267 - v7131)
  t151 = (v7284 + v7131)
  t152 = concat(extract<63:8>(v7425), 0x0)
  t153 = (v7562 * v7564)
  t154 = (v7572 * v7570)
  t155 = (v7576 + v7564)
  t156 = concat(0x0, ((v7600 == 0) ? 0x1 : 0x0))
  t157 = (v7605 & v7564)
  t158 = (v7603 | v7607)
  t159 = (v7621 * v7614)
  t160 = (v7627 * v7574)
  t161 = (v7633 - v7564)
  t162 = (v7635 + v7623)
  t163 = (v7673 * v7570)
  t164 = (v7675 + v7665)
  t165 = (v7732 - v7734)
  t166 = (v7755 * v7736)
  t167 = (v7762 + v7734)
  t168 = (v7787 * v7785)
  t169 = (v7789 + v7734)
  t170 = (v7801 + v4801)
  t171 = (v7899 - v7901)
  t172 = (v7927 - v7917)
  t173 = (v7939 + v7929)
  t174 = (v7937 + v5396)
  t175 = (v7985 + v7977)
  t176 = (v8009 * v7213)
  t177 = (v8032 + v8017)
  t178 = (v7744 * v8046)
  t179 = (v8052 + v8046)
  t180 = (v8048 + v2792)
  t181 = (v8088 + v7401)
  t182 = (v8104 + v8096)
  t183 = (v8280 * v8278)
  t184 = (v8286 >> 0x20)
  t185 = (v8295 >> 0x3c)
  t186 = (v8288 >> (zext<64>(extract<7:0>(v8297)) & 0x3f))
  t187 = (v8304 ^ v8282)
  t188 = (v8311 * v8278)
  t189 = (v8318 ^ v8146)
  t190 = (v8342 * v8322)
  t191 = (v8348 ^ v8146)
  t192 = (v8350 ^ v8344)
  t193 = (v8322 * v8276)
  t194 = (v8368 - v8364)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2794)
  t280 = extract<55:48>(v2794)
  t281 = extract<47:40>(v2794)
  t282 = extract<39:32>(v2794)
  t283 = extract<31:24>(v2794)
  t284 = extract<23:16>(v2794)
  t285 = extract<15:8>(v2794)
  t286 = extract<63:56>(v4138)
  t287 = extract<55:48>(v4138)
  t288 = extract<47:40>(v4138)
  t289 = extract<39:32>(v4138)
  t290 = extract<31:24>(v4138)
  t291 = extract<23:16>(v4138)
  t292 = extract<15:8>(v4138)
  t293 = extract<63:56>(v4223)
  t294 = extract<55:48>(v4223)
  t295 = extract<47:40>(v4223)
  t296 = extract<39:32>(v4223)
  t297 = extract<31:24>(v4223)
  t298 = extract<23:16>(v4223)
  t299 = extract<15:8>(v4223)
  t300 = (v4429 - v4436)
  t301 = (extract<31:0>(v4448) & extract<31:0>(v4376))
  t302 = extract<63:56>(v4451)
  t303 = extract<55:48>(v4451)
  t304 = extract<47:40>(v4451)
  t305 = extract<39:32>(v4451)
  t306 = extract<31:24>(v4450)
  t307 = extract<23:16>(v4450)
  t308 = extract<15:8>(v4450)
  t309 = extract<63:56>(v4508)
  t310 = extract<55:48>(v4508)
  t311 = extract<47:40>(v4508)
  t312 = extract<39:32>(v4508)
  t313 = extract<31:24>(v4508)
  t314 = extract<23:16>(v4508)
  t315 = extract<15:8>(v4508)
  t316 = (extract<31:0>(v4541) & 0x71caa9)
  t317 = (v4525 - v4490)
  t318 = (extract<31:0>(v4534) + zext<?>(v4558))
  t319 = (v4525 - v4573)
  t320 = (v4564 - (v4548 + zext<?>(v4582)))
  t321 = (v4588 + 0x38e554)
  t322 = extract<63:56>(v4613)
  t323 = extract<55:48>(v4613)
  t324 = extract<47:40>(v4613)
  t325 = extract<39:32>(v4613)
  t326 = extract<31:24>(v4613)
  t327 = extract<23:16>(v4613)
  t328 = extract<15:8>(v4613)
  t329 = extract<63:56>(v4707)
  t330 = extract<55:48>(v4707)
  t331 = extract<47:40>(v4707)
  t332 = extract<39:32>(v4707)
  t333 = extract<31:24>(v4707)
  t334 = extract<23:16>(v4707)
  t335 = extract<15:8>(v4707)
  t336 = extract<63:56>(v4731)
  t337 = extract<55:48>(v4731)
  t338 = extract<47:40>(v4731)
  t339 = extract<39:32>(v4731)
  t340 = extract<31:24>(v4731)
  t341 = extract<23:16>(v4731)
  t342 = extract<15:8>(v4731)
  t343 = extract<63:56>(v4752)
  t344 = extract<55:48>(v4752)
  t345 = extract<47:40>(v4752)
  t346 = extract<39:32>(v4752)
  t347 = extract<31:24>(v4752)
  t348 = extract<23:16>(v4752)
  t349 = extract<15:8>(v4752)
  t350 = extract<63:56>(v4773)
  t351 = extract<55:48>(v4773)
  t352 = extract<47:40>(v4773)
  t353 = extract<39:32>(v4773)
  t354 = extract<31:24>(v4773)
  t355 = extract<23:16>(v4773)
  t356 = extract<15:8>(v4773)
  t357 = extract<63:56>(v4801)
  t358 = extract<55:48>(v4801)
  t359 = extract<47:40>(v4801)
  t360 = extract<39:32>(v4801)
  t361 = extract<31:24>(v4801)
  t362 = extract<23:16>(v4801)
  t363 = extract<15:8>(v4801)
  t364 = extract<63:56>(v5409)
  t365 = extract<55:48>(v5409)
  t366 = extract<47:40>(v5409)
  t367 = extract<39:32>(v5409)
  t368 = extract<31:24>(v5409)
  t369 = extract<23:16>(v5409)
  t370 = extract<15:8>(v5409)
  t371 = extract<63:56>(v5422)
  t372 = extract<55:48>(v5422)
  t373 = extract<47:40>(v5422)
  t374 = extract<39:32>(v5422)
  t375 = extract<31:24>(v5422)
  t376 = extract<23:16>(v5422)
  t377 = extract<15:8>(v5422)
  t378 = extract<63:56>(v5435)
  t379 = extract<55:48>(v5435)
  t380 = extract<47:40>(v5435)
  t381 = extract<39:32>(v5435)
  t382 = extract<31:24>(v5435)
  t383 = extract<23:16>(v5435)
  t384 = extract<15:8>(v5435)
  t385 = extract<63:56>(v5645)
  t386 = extract<55:48>(v5645)
  t387 = extract<47:40>(v5645)
  t388 = extract<39:32>(v5645)
  t389 = extract<31:24>(v5645)
  t390 = extract<23:16>(v5645)
  t391 = extract<15:8>(v5645)
  t392 = extract<63:56>(v5869)
  t393 = extract<55:48>(v5869)
  t394 = extract<47:40>(v5869)
  t395 = extract<39:32>(v5869)
  t396 = extract<31:24>(v5869)
  t397 = extract<23:16>(v5869)
  t398 = extract<15:8>(v5869)
  t399 = extract<63:56>(v5890)
  t400 = extract<55:48>(v5890)
  t401 = extract<47:40>(v5890)
  t402 = extract<39:32>(v5890)
  t403 = extract<31:24>(v5890)
  t404 = extract<23:16>(v5890)
  t405 = extract<15:8>(v5890)
  t406 = extract<63:56>(v5909)
  t407 = extract<55:48>(v5909)
  t408 = extract<47:40>(v5909)
  t409 = extract<39:32>(v5909)
  t410 = extract<31:24>(v5909)
  t411 = extract<23:16>(v5909)
  t412 = extract<15:8>(v5909)
  t413 = extract<31:0>(v6556)
  t414 = extract<63:56>(v6603)
  t415 = extract<55:48>(v6603)
  t416 = extract<47:40>(v6603)
  t417 = extract<39:32>(v6603)
  t418 = extract<31:24>(v6603)
  t419 = extract<23:16>(v6603)
  t420 = extract<15:8>(v6603)
  t421 = extract<63:56>(v6973)
  t422 = extract<55:48>(v6973)
  t423 = extract<47:40>(v6973)
  t424 = extract<39:32>(v6973)
  t425 = extract<31:24>(v6973)
  t426 = extract<23:16>(v6973)
  t427 = extract<15:8>(v6973)
  t428 = extract<63:56>(v7015)
  t429 = extract<55:48>(v7015)
  t430 = extract<47:40>(v7015)
  t431 = extract<39:32>(v7015)
  t432 = extract<31:0>(v7066)
  t433 = (v7052 - v7045)
  t434 = (extract<31:0>(v7066) + zext<?>(v7085))
  t435 = (v7091 - (v7075 + zext<?>(v7109)))
  t436 = (v4450 & 0xbb)
  t437 = (v7217 & 0x1)
  t438 = extract<63:56>(v7401)
  t439 = extract<55:48>(v7401)
  t440 = extract<47:40>(v7401)
  t441 = extract<39:32>(v7401)
  t442 = extract<31:24>(v7401)
  t443 = extract<23:16>(v7401)
  t444 = extract<15:8>(v7401)
  t445 = extract<63:56>(v6868)
  t446 = extract<55:48>(v6868)
  t447 = extract<47:40>(v6868)
  t448 = extract<39:32>(v6868)
  t449 = extract<31:24>(v6868)
  t450 = extract<23:16>(v6868)
  t451 = extract<15:8>(v6868)
  t452 = extract<63:56>(v7425)
  t453 = extract<55:48>(v7425)
  t454 = extract<47:40>(v7425)
  t455 = extract<39:32>(v7425)
  t456 = extract<31:24>(v7425)
  t457 = extract<23:16>(v7425)
  t458 = extract<15:8>(v7425)
  t459 = extract<63:56>(v7194)
  t460 = extract<55:48>(v7194)
  t461 = extract<47:40>(v7194)
  t462 = extract<39:32>(v7194)
  t463 = extract<31:24>(v7194)
  t464 = extract<23:16>(v7194)
  t465 = extract<15:8>(v7194)
  t466 = extract<63:56>(v7252)
  t467 = extract<55:48>(v7252)
  t468 = extract<47:40>(v7252)
  t469 = extract<39:32>(v7252)
  t470 = extract<31:24>(v7252)
  t471 = extract<23:16>(v7252)
  t472 = extract<15:8>(v7252)
  t473 = extract<63:56>(v7288)
  t474 = extract<55:48>(v7288)
  t475 = extract<47:40>(v7288)
  t476 = extract<39:32>(v7288)
  t477 = extract<31:24>(v7288)
  t478 = extract<23:16>(v7288)
  t479 = extract<15:8>(v7288)
  t480 = extract<31:0>(v5435)
  t481 = extract<63:56>(v7713)
  t482 = extract<55:48>(v7713)
  t483 = extract<47:40>(v7713)
  t484 = extract<39:32>(v7713)
  t485 = extract<31:24>(v7713)
  t486 = extract<23:16>(v7713)
  t487 = extract<15:8>(v7713)
  t488 = extract<63:56>(v7766)
  t489 = extract<55:48>(v7766)
  t490 = extract<47:40>(v7766)
  t491 = extract<39:32>(v7766)
  t492 = extract<31:24>(v7766)
  t493 = extract<23:16>(v7766)
  t494 = extract<15:8>(v7766)
  t495 = extract<63:56>(v7867)
  t496 = extract<55:48>(v7867)
  t497 = extract<47:40>(v7867)
  t498 = extract<39:32>(v7867)
  t499 = extract<31:24>(v7867)
  t500 = extract<23:16>(v7867)
  t501 = extract<15:8>(v7867)
  t502 = extract<63:56>(v7999)
  t503 = extract<55:48>(v7999)
  t504 = extract<47:40>(v7999)
  t505 = extract<39:32>(v7999)
  t506 = extract<31:24>(v7999)
  t507 = extract<23:16>(v7999)
  t508 = extract<15:8>(v7999)
  t509 = extract<63:56>(v8152)
  t510 = extract<55:48>(v8152)
  t511 = extract<47:40>(v8152)
  t512 = extract<39:32>(v8152)
  t513 = extract<31:24>(v8152)
  t514 = extract<23:16>(v8152)
  t515 = extract<15:8>(v8152)
  t516 = extract<63:56>(v8160)
  t517 = extract<55:48>(v8160)
  t518 = extract<47:40>(v8160)
  t519 = extract<39:32>(v8160)
  t520 = extract<31:24>(v8160)
  t521 = extract<23:16>(v8160)
  t522 = extract<15:8>(v8160)
  t523 = extract<63:56>(v8192)
  t524 = extract<55:48>(v8192)
  t525 = extract<47:40>(v8192)
  t526 = extract<39:32>(v8192)
  t527 = extract<31:24>(v8192)
  t528 = extract<23:16>(v8192)
  t529 = extract<15:8>(v8192)
  t530 = extract<63:56>(v8190)
  t531 = extract<55:48>(v8190)
  t532 = extract<47:40>(v8190)
  t533 = extract<39:32>(v8190)
  t534 = extract<31:24>(v8190)
  t535 = extract<23:16>(v8190)
  t536 = extract<15:8>(v8190)
  t537 = extract<63:56>(v8196)
  t538 = extract<55:48>(v8196)
  t539 = extract<47:40>(v8196)
  t540 = extract<39:32>(v8196)
  t541 = extract<31:24>(v8196)
  t542 = extract<23:16>(v8196)
  t543 = extract<15:8>(v8196)
  t544 = extract<7:0>(v8370)
  t545 = (0x2 * extract<7:0>(v8370))
  t546 = (0x3 * extract<7:0>(v8370))
  t547 = (0x4 * extract<7:0>(v8370))
  t548 = (0x5 * extract<7:0>(v8370))
  t549 = (0x6 * extract<7:0>(v8370))
  t550 = (0x7 * extract<7:0>(v8370))
  t551 = (0x8 * extract<7:0>(v8370))
  t552 = (0x9 * extract<7:0>(v8370))
  t553 = (0xa * extract<7:0>(v8370))
  t554 = (0xb * extract<7:0>(v8370))
  t555 = (0xc * extract<7:0>(v8370))
  t556 = (0xd * extract<7:0>(v8370))
  t557 = (0xe * extract<7:0>(v8370))
  t558 = (0xf * extract<7:0>(v8370))
  t559 = (0x10 * extract<7:0>(v8370))
  t560 = (0x11 * extract<7:0>(v8370))
  t561 = (0x12 * extract<7:0>(v8370))
  t562 = (0x13 * extract<7:0>(v8370))
  t563 = (0x14 * extract<7:0>(v8370))
  t564 = (0x15 * extract<7:0>(v8370))
  t565 = (0x16 * extract<7:0>(v8370))
  t566 = (0x17 * extract<7:0>(v8370))
  t567 = (0x18 * extract<7:0>(v8370))
  t568 = (0x19 * extract<7:0>(v8370))
  t569 = (0x1a * extract<7:0>(v8370))
  t570 = (0x1b * extract<7:0>(v8370))
  t571 = (0x1c * extract<7:0>(v8370))
  t572 = (0x1d * extract<7:0>(v8370))
  t573 = (0x1e * extract<7:0>(v8370))
  t574 = (0x1f * extract<7:0>(v8370))
  t575 = (0x20 * extract<7:0>(v8370))
  t576 = (0x21 * extract<7:0>(v8370))
  t577 = (0x22 * extract<7:0>(v8370))
  t578 = (0x23 * extract<7:0>(v8370))
  t579 = (0x24 * extract<7:0>(v8370))
  t580 = (0x25 * extract<7:0>(v8370))
  t581 = (0x26 * extract<7:0>(v8370))
  t582 = (0x27 * extract<7:0>(v8370))
  t583 = (0x28 * extract<7:0>(v8370))
  t584 = (0x29 * extract<7:0>(v8370))
  t585 = (0x2a * extract<7:0>(v8370))
  t586 = (0x2b * extract<7:0>(v8370))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14283a745: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14243ab0e: mov rbp, rsp
    rbp = v2770;

    // 0x14243ab18: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14243ab20: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x14243ab28: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14243abd1: mov r10, r11
    r10 = v2794;

    // 0x14243abd4: and r10, rdx
    r10 = t1;

    // 0x14243abd7: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14243abdf: mov rsi, rdi
    rsi = v2991;

    // 0x14243abe5: mov rax, rdi
    rax = v2991;

    // 0x14243abe8: mov rbx, rdi
    rbx = v2991;

    // 0x14243abf6: mov r14, r12
    r14 = v2673;

    // 0x14243abfd: mov r12, r11
    r12 = v2794;

    // 0x14243ac07: shr r12, 0x19
    r12 = t2;

    // 0x14243ac0b: and r12, rdx
    r12 = t3;

    // 0x14243ac0e: mov r15, r10
    r15 = v2984;

    // 0x14243ac15: mov rdi, r12
    rdi = v3064;

    // 0x14243ac2c: mov rdx, r11
    rdx = v2794;

    // 0x14243ac2f: shr rdx, 0x32
    rdx = t4;

    // 0x14243ac4d: mov r14, r8
    r14 = v2972;

    // 0x14243ac65: mov r13, r14
    r13 = v3169;

    // 0x14243ac6b: mov rcx, r15
    rcx = v3073;

    // 0x14243ac72: add rcx, r10
    rcx = v3094;

    // 0x14243ac75: mov rsi, rdi
    rsi = v3098;

    // 0x14243ac7c: add rsi, rcx
    rsi = v3193;

    // 0x14243ac96: mov rax, rsi
    rax = v3210;

    // 0x14243aca0: add rsi, r14
    rsi = v3169;

    // 0x14243acaa: mov r8, r11
    r8 = v3238;

    // 0x14243acc1: add rbx, r12
    rbx = v3079;

    // 0x14243acc4: add rbx, r15
    rbx = v3296;

    // 0x14243acc7: add rdx, rdi
    rdx = v3303;

    // 0x14243acca: add rdx, rbx
    rdx = v3335;

    // 0x14243acf9: mov rdx, r14
    rdx = v3425;

    // 0x14243ad03: mov rcx, rdx
    rcx = v3443;

    // 0x14243ad0a: mov rax, rdx
    rax = v3443;

    // 0x14243ad21: mov rdi, r14
    rdi = v3425;

    // 0x14243ad2b: mov rcx, rdi
    rcx = v3490;

    // 0x14243ad32: mov rbx, rdi
    rbx = v3490;

    // 0x14243ad65: mov rdx, r14
    rdx = v3425;

    // 0x14243ad6f: mov rcx, rdx
    rcx = v3564;

    // 0x14243ad76: mov rdi, rdx
    rdi = v3564;

    // 0x14243adab: mov rcx, r14
    rcx = v3632;

    // 0x14243adb2: mov rdi, r14
    rdi = v3632;

    // 0x14243adf4: mov rax, qword ptr [rbp - 0xa8]
    rax = v3210;

    // 0x14243adfb: add rax, r9
    rax = v3723;

    // 0x14243ae27: mov rdx, r9
    rdx = v3776;

    // 0x14243ae31: mov rcx, rdx
    rcx = v3794;

    // 0x14243ae38: mov r11, rdx
    r11 = v3794;

    // 0x14243ae53: mov rdx, r9
    rdx = v3776;

    // 0x14243ae5d: mov rcx, rdx
    rcx = v3845;

    // 0x14243ae64: mov r10, rdx
    r10 = v3845;

    // 0x14243ae82: mov rdx, r9
    rdx = v3776;

    // 0x14243ae8c: mov rcx, rdx
    rcx = v3903;

    // 0x14243ae93: mov rsi, rdx
    rsi = v3903;

    // 0x14243aee2: mov rcx, r9
    rcx = v4002;

    // 0x14243aee9: mov rdx, r9
    rdx = v4002;

    // 0x14243af20: mov r14, qword ptr [rbp - 0x48]
    r14 = v3117;

    // 0x14243af24: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2855;

    // 0x14243af38: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2904;

    // 0x14243af40: mov r10, rcx
    r10 = v4083;

    // 0x14243af43: add rax, rdx
    rax = v4104;

    // 0x14243af46: mov rbx, rax
    rbx = v4120;

    // 0x14243af49: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x14243af4d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14243af5c: mov rdx, rcx
    rdx = v4132;

    // 0x14243af5f: mov r9, rcx
    r9 = v4132;

    // 0x14243af62: xor rdx, rax
    rdx = t5;

    // 0x14243af65: imul rdx, rax
    rdx = t6;

    // 0x14243af69: mov rcx, rdx
    rcx = v4147;

    // 0x14243af6c: shr rcx, 0x3c
    rcx = t7;

    // 0x14243af70: mov r11, rdx
    r11 = v4147;

    // 0x14243af73: shr r11, 0x20
    r11 = t8;

    // 0x14243af77: shr r11, cl
    r11 = t9;

    // 0x14243af84: mov rdi, r9
    rdi = v4138;

    // 0x14243af87: xor rdi, rsi
    rdi = t10;

    // 0x14243af8a: imul rdi, rsi
    rdi = t11;

    // 0x14243af8e: mov rcx, rdi
    rcx = v4187;

    // 0x14243af91: shr rcx, 0x3c
    rcx = t12;

    // 0x14243af95: mov r8, rdi
    r8 = v4187;

    // 0x14243af98: shr r8, 0x20
    r8 = t13;

    // 0x14243af9c: shr r8, cl
    r8 = t14;

    // 0x14243af9f: xor r11, rdx
    r11 = t15;

    // 0x14243afa2: imul r11, rax
    r11 = t16;

    // 0x14243afa6: xor r8, rdi
    r8 = t17;

    // 0x14243afa9: imul r8, rsi
    r8 = t18;

    // 0x14243afad: xor r8, r11
    r8 = t19;

    // 0x14243afba: xor rdx, r8
    rdx = t20;

    // 0x14243afcb: mov rsi, r9
    rsi = v4138;

    // 0x14243afce: xor rsi, rax
    rsi = t21;

    // 0x14243afd1: imul rsi, rax
    rsi = t22;

    // 0x14243afd5: mov rcx, rsi
    rcx = v4276;

    // 0x14243afd8: shr rcx, 0x3c
    rcx = t23;

    // 0x14243afdc: mov rdi, rsi
    rdi = v4276;

    // 0x14243afdf: shr rdi, 0x20
    rdi = t24;

    // 0x14243afe3: shr rdi, cl
    rdi = t25;

    // 0x14243afe6: xor rdi, rsi
    rdi = t26;

    // 0x14243afe9: imul rdi, rax
    rdi = t27;

    // 0x14243afed: mov r8, r11
    r8 = v4223;

    // 0x14243aff4: xor rdi, r11
    rdi = t28;

    // 0x14243b001: xor rcx, rdi
    rcx = t29;

    // 0x14243b004: mov r11, qword ptr [rbp - 0x38]
    r11 = v2829;

    // 0x14243b012: or rcx, rdx
    rcx = t30;

    // 0x14243b015: sete al
    rax = t31;

    // 0x14243b022: mov rsi, r9
    rsi = v4138;

    // 0x14243b025: xor rsi, rdx
    rsi = t32;

    // 0x14243b028: imul rsi, rdx
    rsi = t33;

    // 0x14243b02c: mov rcx, rsi
    rcx = v4389;

    // 0x14243b02f: shr rcx, 0x3c
    rcx = t34;

    // 0x14243b033: mov rdi, rsi
    rdi = v4389;

    // 0x14243b036: shr rdi, 0x20
    rdi = t35;

    // 0x14243b03a: shr rdi, cl
    rdi = t36;

    // 0x14243b03d: xor rdi, rsi
    rdi = t37;

    // 0x14243b040: imul rdi, rdx
    rdi = t38;

    // 0x14243b044: xor rdi, r8
    rdi = t39;

    // 0x14243b059: sete cl
    rcx = t40;

    // 0x14243b05c: and ecx, eax
    rcx = t41;

    // 0x14243b05e: mov r15, rcx
    r15 = v4451;

    // 0x14243b065: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14243b077: and rdx, rax
    rdx = t42;

    // 0x14243b07a: add rdx, rdx
    rdx = t43;

    // 0x14243b087: lea rcx, [rax + rsi]
    rcx = t44;

    // 0x14243b08b: mov rdi, rcx
    rdi = v4492;

    // 0x14243b08e: sub rcx, rdx
    rcx = t45;

    // 0x14243b09b: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14243b0a0: imul rdx, r8
    rdx = t46;

    // 0x14243b0b5: and rdi, r8
    rdi = t47;

    // 0x14243b0b8: mov rdx, rax
    rdx = v4471;

    // 0x14243b0bb: shr rdx, 0x29
    rdx = t48;

    // 0x14243b0bf: shr rax, 0x28
    rax = t49;

    // 0x14243b0c3: and eax, 0x71caa9
    rax = t50;

    // 0x14243b0cb: adc edx, 0
    rdx = t51;

    // 0x14243b0ce: and rcx, r8
    rcx = t52;

    // 0x14243b0d4: sbb edx, eax
    rdx = t53;

    // 0x14243b0d6: add edx, 0x38e554
    rdx = t54;

    // 0x14243b0dc: shl rdx, 0x29
    rdx = t55;

    // 0x14243b0e0: or rdx, rcx
    rdx = t56;

    // 0x14243b0ed: mov r9, qword ptr [rbp - 0x40]
    r9 = v2796;

    // 0x14243b0f4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2875;

    // 0x14243b123: add rsi, rcx
    rsi = v4661;

    // 0x14243b126: mov r8, rsi
    r8 = v4684;

    // 0x14243b130: mov rsi, rdx
    rsi = v4613;

    // 0x14243b133: imul rsi, r15
    rsi = t57;

    // 0x14243b14b: imul rax, qword ptr [r12 + 0x30]
    rax = t58;

    // 0x14243b162: imul rdi, rsi
    rdi = t59;

    // 0x14243b166: sub rdi, rdx
    rdi = t60;

    // 0x14243b16d: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14243b175: add rax, rdi
    rax = t61;

    // 0x14243b18c: imul rax, qword ptr [r12 + 0x170]
    rax = t62;

    // 0x14243b19c: mov rdx, r11
    rdx = v4345;

    // 0x14243b1b1: mov r11, r9
    r11 = v4622;

    // 0x14243b1c9: mov rbx, rcx
    rbx = v4861;

    // 0x14243b1d0: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14243b209: mov r9, rsi
    r9 = v4876;

    // 0x14243b22a: sub rcx, rax
    rcx = v4960;

    // 0x14243b23e: add rdi, rsi
    rdi = v4978;

    // 0x14243b244: add r8, rax
    r8 = v4998;

    // 0x14243b24b: add r8, rdi
    r8 = v5006;

    // 0x14243b297: add rcx, rsi
    rcx = v5083;

    // 0x14243b2a6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2991;

    // 0x14243b2aa: mov r10, rsi
    r10 = v5116;

    // 0x14243b2b0: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2794;

    // 0x14243b2b7: mov rax, r9
    rax = v5127;

    // 0x14243b2ba: and rax, rcx
    rax = t63;

    // 0x14243b2bd: mov r12, rsi
    r12 = v5116;

    // 0x14243b2c0: mov r13, rsi
    r13 = v5116;

    // 0x14243b2ca: mov rbx, r9
    rbx = v5127;

    // 0x14243b2cd: shr rbx, 0x18
    rbx = t64;

    // 0x14243b2d1: and rbx, rcx
    rbx = t65;

    // 0x14243b2dc: mov rdi, rax
    rdi = v5131;

    // 0x14243b2df: mov rcx, rax
    rcx = v5131;

    // 0x14243b2ea: mov rsi, rdi
    rsi = v5191;

    // 0x14243b2f1: mov rax, rbx
    rax = v5165;

    // 0x14243b2f8: mov r15, rax
    r15 = v5206;

    // 0x14243b2ff: add r15, rcx
    r15 = v5187;

    // 0x14243b302: mov r11, r15
    r11 = v5219;

    // 0x14243b305: add r15, rsi
    r15 = v5197;

    // 0x14243b318: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3136;

    // 0x14243b31c: lea rsi, [r15 + rdx]
    rsi = v5253;

    // 0x14243b323: add r15, r15
    r15 = v5257;

    // 0x14243b326: mov r14, rsi
    r14 = v5255;

    // 0x14243b329: sub rsi, r15
    rsi = v5255;

    // 0x14243b33a: shr r9, 0x30
    r9 = t66;

    // 0x14243b34b: mov r13, rdx
    r13 = v5253;

    // 0x14243b35e: mov rbx, rdx
    rbx = v5253;

    // 0x14243b365: mov r10, r8
    r10 = v5246;

    // 0x14243b371: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x14243b375: mov r9, qword ptr [rcx]
    r9 = v2710;

    // 0x14243b37c: mov r9, qword ptr [rcx + 0xe8]
    r9 = v2051;

    // 0x14243b38a: mov r9, qword ptr [rcx + 0x120]
    r9 = v2057;

    // 0x14243b398: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x14243b3ad: mov r9, qword ptr [rbp - 0x60]
    r9 = v4347;

    // 0x14243b3bf: mov r9, qword ptr [rbp - 0x58]
    r9 = v4818;

    // 0x14243b3f8: mov r11, r10
    r11 = v5578;

    // 0x14243b405: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4138;

    // 0x14243b409: xor rdx, rax
    rdx = t67;

    // 0x14243b40c: imul rdx, rax
    rdx = t68;

    // 0x14243b410: mov rcx, rdx
    rcx = v5598;

    // 0x14243b413: shr rcx, 0x3c
    rcx = t69;

    // 0x14243b417: mov rdi, rdx
    rdi = v5598;

    // 0x14243b41a: shr rdi, 0x20
    rdi = t70;

    // 0x14243b41e: shr rdi, cl
    rdi = t71;

    // 0x14243b424: xor rdi, rdx
    rdi = t72;

    // 0x14243b427: imul rdi, rax
    rdi = t73;

    // 0x14243b42b: xor rdi, qword ptr [rbp - 0x10]
    rdi = t74;

    // 0x14243b42f: mov r10, rdi
    r10 = v5645;

    // 0x14243b440: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2991;

    // 0x14243b444: mov rdi, rdx
    rdi = v5667;

    // 0x14243b447: xor rdi, rax
    rdi = v5665;

    // 0x14243b44e: mov rcx, rdi
    rcx = v5678;

    // 0x14243b455: mov rsi, rdi
    rsi = v5678;

    // 0x14243b469: mov r9, rdx
    r9 = v5667;

    // 0x14243b46c: mov rbx, rdx
    rbx = v5667;

    // 0x14243b46f: xor r9, r8
    r9 = v5707;

    // 0x14243b476: mov rcx, r9
    rcx = v5720;

    // 0x14243b47d: mov rdx, r9
    rdx = v5720;

    // 0x14243b4af: mov rdi, rbx
    rdi = v5711;

    // 0x14243b4b2: xor rdi, rsi
    rdi = v5787;

    // 0x14243b4b9: mov rcx, rdi
    rcx = v5798;

    // 0x14243b4c0: mov r8, rdi
    r8 = v5798;

    // 0x14243b4e8: mov r8, r11
    r8 = v5627;

    // 0x14243b4eb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4451;

    // 0x14243b4ef: imul r8, rsi
    r8 = t75;

    // 0x14243b504: imul rdi, r8
    rdi = t76;

    // 0x14243b508: sub rdi, r11
    rdi = t77;

    // 0x14243b512: add r15, rdi
    r15 = v5890;

    // 0x14243b523: add rdi, r10
    rdi = t78;

    // 0x14243b526: imul rdi, rsi
    rdi = t79;

    // 0x14243b52a: mov r10, qword ptr [rbp - 0x40]
    r10 = v2796;

    // 0x14243b53c: mov r12, r10
    r12 = v5942;

    // 0x14243b53f: mov r14, qword ptr [rbp - 0x30]
    r14 = v4861;

    // 0x14243b554: mov rsi, r8
    rsi = v5981;

    // 0x14243b557: mov r10, r8
    r10 = v5981;

    // 0x14243b55a: sub rsi, rdi
    rsi = t80;

    // 0x14243b571: mov r9, rbx
    r9 = v5711;

    // 0x14243b574: xor r9, r8
    r9 = v6008;

    // 0x14243b57b: mov rcx, r9
    rcx = v6019;

    // 0x14243b582: mov r11, r9
    r11 = v6019;

    // 0x14243b589: shr r11, cl
    r11 = v6034;

    // 0x14243b593: mov r8, r14
    r8 = v5961;

    // 0x14243b5ae: mov r11, rcx
    r11 = v6092;

    // 0x14243b5bf: mov r9, rbx
    r9 = v5711;

    // 0x14243b5c2: xor r9, r8
    r9 = v6098;

    // 0x14243b5c9: mov rcx, r9
    rcx = v6109;

    // 0x14243b5d0: mov rbx, r9
    rbx = v6109;

    // 0x14243b5f2: add rsi, rdi
    rsi = v5938;

    // 0x14243b5f5: mov rcx, rbx
    rcx = v6167;

    // 0x14243b5f8: sub rcx, rsi
    rcx = t81;

    // 0x14243b605: add rax, rcx
    rax = t82;

    // 0x14243b60c: add rax, rsi
    rax = v6185;

    // 0x14243b60f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2829;

    // 0x14243b622: sub rdx, rax
    rdx = t83;

    // 0x14243b630: mov rdi, r10
    rdi = v5985;

    // 0x14243b633: sub rdi, rax
    rdi = t84;

    // 0x14243b636: sub rdi, rdx
    rdi = v6265;

    // 0x14243b643: mov r10, qword ptr [rbp - 0x90]
    r10 = v5435;

    // 0x14243b64a: mov r9, r10
    r9 = v6283;

    // 0x14243b64d: xor r9, r8
    r9 = t85;

    // 0x14243b650: imul r9, r8
    r9 = t86;

    // 0x14243b654: mov rcx, r9
    rcx = v6294;

    // 0x14243b657: shr rcx, 0x3c
    rcx = t87;

    // 0x14243b65b: mov rsi, r9
    rsi = v6294;

    // 0x14243b65e: shr rsi, 0x20
    rsi = t88;

    // 0x14243b662: shr rsi, cl
    rsi = t89;

    // 0x14243b66f: mov r15, r10
    r15 = v6283;

    // 0x14243b672: xor r15, r11
    r15 = t90;

    // 0x14243b675: imul r15, r11
    r15 = t91;

    // 0x14243b679: mov rcx, r15
    rcx = v6334;

    // 0x14243b67c: shr rcx, 0x3c
    rcx = t92;

    // 0x14243b680: mov r13, r15
    r13 = v6334;

    // 0x14243b683: shr r13, 0x20
    r13 = t93;

    // 0x14243b687: shr r13, cl
    r13 = t94;

    // 0x14243b68a: xor rsi, r9
    rsi = t95;

    // 0x14243b68d: imul rsi, r8
    rsi = t96;

    // 0x14243b691: xor r13, r15
    r13 = t97;

    // 0x14243b694: imul r13, r11
    r13 = t98;

    // 0x14243b698: xor r13, rsi
    r13 = t99;

    // 0x14243b6a5: xor r8, r13
    r8 = t100;

    // 0x14243b6b2: mov r11, r10
    r11 = v6283;

    // 0x14243b6b5: xor r11, r9
    r11 = t101;

    // 0x14243b6b8: imul r11, r9
    r11 = t102;

    // 0x14243b6bc: mov rcx, r11
    rcx = v6412;

    // 0x14243b6bf: shr rcx, 0x3c
    rcx = t103;

    // 0x14243b6c3: mov r15, r11
    r15 = v6412;

    // 0x14243b6c6: shr r15, 0x20
    r15 = t104;

    // 0x14243b6ca: shr r15, cl
    r15 = t105;

    // 0x14243b6cd: xor r15, r11
    r15 = t106;

    // 0x14243b6d0: imul r15, r9
    r15 = t107;

    // 0x14243b6d4: xor r15, rsi
    r15 = t108;

    // 0x14243b6e1: xor r9, r15
    r9 = t109;

    // 0x14243b6ee: mov r15, r10
    r15 = v6283;

    // 0x14243b6f1: xor r15, r11
    r15 = t110;

    // 0x14243b6f4: imul r15, r11
    r15 = t111;

    // 0x14243b6f8: mov rcx, r15
    rcx = v6479;

    // 0x14243b6fb: shr rcx, 0x3c
    rcx = t112;

    // 0x14243b6ff: mov r13, r15
    r13 = v6479;

    // 0x14243b702: shr r13, 0x20
    r13 = t113;

    // 0x14243b706: shr r13, cl
    r13 = t114;

    // 0x14243b709: or r9, r8
    r9 = t115;

    // 0x14243b70c: xor r13, r15
    r13 = t116;

    // 0x14243b70f: imul r13, r11
    r13 = t117;

    // 0x14243b713: xor r13, rsi
    r13 = t118;

    // 0x14243b720: xor rcx, r13
    rcx = t119;

    // 0x14243b726: or rcx, r9
    rcx = t120;

    // 0x14243b729: sete r14b
    r14 = t121;

    // 0x14243b72d: or r14d, dword ptr [rbp - 0xc8]
    r14 = t122;

    // 0x14243b737: add rax, qword ptr [rbp - 0x48]
    rax = t123;

    // 0x14243b73b: add rax, rdx
    rax = v6573;

    // 0x14243b748: add rcx, rax
    rcx = t124;

    // 0x14243b74f: add rcx, rdi
    rcx = v6591;

    // 0x14243b760: mov r8, r12
    r8 = v5959;

    // 0x14243b774: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4876;

    // 0x14243b79f: mov rax, qword ptr [rbp - 0x70]
    rax = v3151;

    // 0x14243b7ad: or rax, rcx
    rax = v6674;

    // 0x14243b7b4: mov rdx, rax
    rdx = v6701;

    // 0x14243b7ba: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4451;

    // 0x14243b7be: imul r10, rbx
    r10 = t125;

    // 0x14243b7c2: mov r12, qword ptr [rbp - 0x10]
    r12 = v6138;

    // 0x14243b7c6: or r12, qword ptr [rbp - 0x18]
    r12 = v5963;

    // 0x14243b7d7: mov rax, r9
    rax = v6732;

    // 0x14243b7da: sub rax, r10
    rax = t126;

    // 0x14243b7dd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4508;

    // 0x14243b7e4: add rsi, rax
    rsi = t127;

    // 0x14243b7eb: mov rcx, r8
    rcx = v6624;

    // 0x14243b7f4: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5452;

    // 0x14243b7fb: mov r13, rdi
    r13 = v6781;

    // 0x14243b801: sub rax, rsi
    rax = v6742;

    // 0x14243b804: add r13, rax
    r13 = v6792;

    // 0x14243b807: mov r8, qword ptr [rbp - 0x30]
    r8 = v6246;

    // 0x14243b80f: sub rax, r13
    rax = v6792;

    // 0x14243b812: add rax, rdx
    rax = t128;

    // 0x14243b822: add r10, r11
    r10 = t129;

    // 0x14243b825: add r10, rsi
    r10 = v6840;

    // 0x14243b828: add r10, r13
    r10 = v6848;

    // 0x14243b82f: add r10, rax
    r10 = v6856;

    // 0x14243b832: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4707;

    // 0x14243b843: imul rdx, rax
    rdx = t130;

    // 0x14243b847: add rdx, qword ptr [rbp - 0x100]
    rdx = t131;

    // 0x14243b84e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4752;

    // 0x14243b852: add rcx, qword ptr [rbp - 0x110]
    rcx = t132;

    // 0x14243b859: mov r15, r12
    r15 = v6723;

    // 0x14243b860: mov rax, r12
    rax = v6723;

    // 0x14243b867: add rdx, rax
    rdx = v6884;

    // 0x14243b86a: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4773;

    // 0x14243b871: sub rsi, rax
    rsi = v6929;

    // 0x14243b874: sub rcx, rax
    rcx = v6894;

    // 0x14243b87b: mov r12, r8
    r12 = v6808;

    // 0x14243b87e: add rdx, rsi
    rdx = v6921;

    // 0x14243b881: sub rcx, rsi
    rcx = v6939;

    // 0x14243b888: add rcx, rdx
    rcx = v6953;

    // 0x14243b88f: mov rcx, rdi
    rcx = v6781;

    // 0x14243b892: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4138;

    // 0x14243b896: or rcx, rdx
    rcx = v6994;

    // 0x14243b899: lea rax, [rdi + rdx]
    rax = v6994;

    // 0x14243b89d: mov r8, rax
    r8 = v7003;

    // 0x14243b8a3: or r15, rbx
    r15 = v6715;

    // 0x14243b8aa: lea rsi, [r9 + rdx]
    rsi = t133;

    // 0x14243b8ae: imul r15, rsi
    r15 = t134;

    // 0x14243b8b2: mov rbx, rdx
    rbx = v6994;

    // 0x14243b8b5: mov rcx, rdx
    rcx = v6994;

    // 0x14243b8c2: and rbx, r13
    rbx = t135;

    // 0x14243b8c5: and r8, r13
    r8 = t136;

    // 0x14243b8cc: shr rcx, 0x28
    rcx = t137;

    // 0x14243b8d2: or edx, ecx
    rdx = t138;

    // 0x14243b8d7: adc edi, ecx
    rdi = t139;

    // 0x14243b8df: sbb edi, edx
    rdi = t140;

    // 0x14243b8e1: shl rdi, 0x28
    rdi = t141;

    // 0x14243b8e5: or rdi, rax
    rdi = v7124;

    // 0x14243b8e8: sub r9, r15
    r9 = t142;

    // 0x14243b8eb: sub rsi, r15
    rsi = t143;

    // 0x14243b8ee: add r15, r11
    r15 = t144;

    // 0x14243b8f1: add r9, rdi
    r9 = t145;

    // 0x14243b8f8: sub rsi, r9
    rsi = v7146;

    // 0x14243b8fb: add r15, r9
    r15 = v7154;

    // 0x14243b902: add r15, rsi
    r15 = v7182;

    // 0x14243b90e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7015;

    // 0x14243b912: mov ecx, ebx
    rcx = t41;

    // 0x14243b914: and ecx, eax
    rcx = t146;

    // 0x14243b916: and ecx, 1
    rcx = t147;

    // 0x14243b919: or ecx, r14d
    rcx = t147;

    // 0x14243b926: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4876;

    // 0x14243b931: imul rsi, rcx
    rsi = t148;

    // 0x14243b935: add rsi, rdx
    rsi = t149;

    // 0x14243b93b: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5409;

    // 0x14243b942: sub r13, rdi
    r13 = t150;

    // 0x14243b945: or rax, r14
    rax = v7260;

    // 0x14243b948: imul r13, rax
    r13 = v7269;

    // 0x14243b94c: add r13, rdi
    r13 = t151;

    // 0x14243b94f: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4061;

    // 0x14243b95c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6681;

    // 0x14243b966: mov r8, rdi
    r8 = v7309;

    // 0x14243b969: mov rdi, rdx
    rdi = v7298;

    // 0x14243b982: mov r9, qword ptr [rbp - 0x130]
    r9 = v5018;

    // 0x14243b989: mov r11, qword ptr [rbp - 0x128]
    r11 = v5095;

    // 0x14243b9ac: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x14243b9b0: mov r9, qword ptr [rbp - 0x38]
    r9 = v6603;

    // 0x14243b9bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6973;

    // 0x14243b9d3: seta cl
    rcx = t152;

    // 0x14243b9f3: shl cl, 6
    rcx = t152;

    // 0x14243b9fd: or rcx, rdx
    rcx = v7475;

    // 0x14243ba00: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3367;

    // 0x14243ba0b: or rdx, rcx
    rdx = v7506;

    // 0x14243ba0e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2991;

    // 0x14243ba12: sub rcx, rdx
    rcx = v7529;

    // 0x14243ba19: add rcx, rdx
    rcx = v7522;

    // 0x14243ba24: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4451;

    // 0x14243ba28: mov r8, qword ptr [rbp - 0x108]
    r8 = v5422;

    // 0x14243ba2f: imul rdx, r8
    rdx = t153;

    // 0x14243ba3d: mov rax, rdx
    rax = v7566;

    // 0x14243ba40: mov rdi, rdx
    rdi = v7566;

    // 0x14243ba43: imul rax, rcx
    rax = t154;

    // 0x14243ba47: add rax, r8
    rax = t155;

    // 0x14243ba53: setns dl
    rdx = t156;

    // 0x14243ba5d: and rsi, r8
    rsi = t157;

    // 0x14243ba60: or rdx, rsi
    rdx = t158;

    // 0x14243ba67: imul rsi, rdx
    rsi = t159;

    // 0x14243ba75: imul rdx, rdi
    rdx = t160;

    // 0x14243ba79: mov rdi, rdx
    rdi = v7629;

    // 0x14243ba7c: sub rdi, r8
    rdi = t161;

    // 0x14243ba7f: add rdi, rsi
    rdi = t162;

    // 0x14243ba82: mov r10, qword ptr [rbp - 0x70]
    r10 = v6723;

    // 0x14243ba8a: add rax, rdi
    rax = v7580;

    // 0x14243ba8d: sub rdx, rdi
    rdx = v7629;

    // 0x14243ba90: mov rsi, r8
    rsi = v7564;

    // 0x14243ba93: imul rsi, rcx
    rsi = t163;

    // 0x14243ba97: add rsi, rdx
    rsi = t164;

    // 0x14243ba9a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6246;

    // 0x14243baa2: add rax, rdx
    rax = v7657;

    // 0x14243baa5: sub rsi, rdx
    rsi = v7679;

    // 0x14243baac: add rsi, rax
    rsi = v7693;

    // 0x14243bab7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2794;

    // 0x14243babe: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5627;

    // 0x14243bac5: sub rcx, rdx
    rcx = t165;

    // 0x14243bac8: mov r13, rbx
    r13 = v7213;

    // 0x14243bacb: mov rax, rbx
    rax = v7213;

    // 0x14243bace: or rax, rdi
    rax = v7746;

    // 0x14243bad1: or rax, r14
    rax = v7748;

    // 0x14243bad4: imul rax, rcx
    rax = t166;

    // 0x14243bad8: add rax, rdx
    rax = t167;

    // 0x14243baed: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5869;

    // 0x14243baf4: imul rcx, rax
    rcx = t168;

    // 0x14243baf8: add rcx, rdx
    rcx = t169;

    // 0x14243bafb: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5890;

    // 0x14243bb02: add rdx, qword ptr [rbp - 0x138]
    rdx = t170;

    // 0x14243bb09: mov rsi, r10
    rsi = v7651;

    // 0x14243bb10: add rcx, rsi
    rcx = v7793;

    // 0x14243bb13: mov rax, qword ptr [rbp - 0x58]
    rax = v5909;

    // 0x14243bb17: sub rax, rsi
    rax = v7825;

    // 0x14243bb1a: sub rdx, rsi
    rdx = v7803;

    // 0x14243bb21: add rcx, rax
    rcx = v7817;

    // 0x14243bb24: sub rdx, rax
    rdx = v7835;

    // 0x14243bb2b: add rdx, rcx
    rdx = v7847;

    // 0x14243bb52: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5645;

    // 0x14243bb56: sub rax, rcx
    rax = t171;

    // 0x14243bb59: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5963;

    // 0x14243bb61: add rcx, rdx
    rcx = v7901;

    // 0x14243bb64: mov rsi, rdx
    rsi = v7913;

    // 0x14243bb67: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6167;

    // 0x14243bb6e: sub r8, rcx
    r8 = t172;

    // 0x14243bb71: mov rdx, rcx
    rdx = v7917;

    // 0x14243bb7e: add rcx, r8
    rcx = t173;

    // 0x14243bb86: sub rax, rsi
    rax = v7903;

    // 0x14243bb89: add rdx, qword ptr [rbp - 0x48]
    rdx = t174;

    // 0x14243bb8d: sub rax, rcx
    rax = v7953;

    // 0x14243bb90: add rdx, rcx
    rdx = v7961;

    // 0x14243bb9d: add rcx, rdx
    rcx = t175;

    // 0x14243bba4: add rcx, rax
    rcx = v7987;

    // 0x14243bbb8: imul rdx, rbx
    rdx = t176;

    // 0x14243bbce: add rax, rdx
    rax = t177;

    // 0x14243bbdf: imul r13, rcx
    r13 = t178;

    // 0x14243bbe3: sub rdx, rax
    rdx = v8017;

    // 0x14243bbe6: add rdx, rcx
    rdx = t179;

    // 0x14243bbed: add r13, qword ptr [rbp - 0xb0]
    r13 = t180;

    // 0x14243bbf4: add r13, rax
    r13 = v8072;

    // 0x14243bbf7: add r13, rdx
    r13 = v8080;

    // 0x14243bbfa: add r13, r9
    r13 = t181;

    // 0x14243bc07: add rax, r13
    rax = t182;

    // 0x14243bc11: pop rbp
    rbp = v2057;

    // 0x1403c3e08: mov rsp, r12
    rsp = v7399;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6868;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7425;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7194;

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
    r9 = v7288;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7543;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7713;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7766;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7867;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000f255: mov rsi, rcx
    rsi = v8140;

    // 0x14000f262: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000f26c: mov r10, r8
    r10 = v8146;

    // 0x14000f26f: imul r10, r9
    r10 = t183;

    // 0x14000f273: mov rbx, r10
    rbx = v8282;

    // 0x14000f276: shr rbx, 0x20
    rbx = t184;

    // 0x14000f27a: mov rcx, r10
    rcx = v8282;

    // 0x14000f27d: shr rcx, 0x3c
    rcx = t185;

    // 0x14000f281: shr rbx, cl
    rbx = t186;

    // 0x14000f284: xor rbx, r10
    rbx = t187;

    // 0x14000f287: imul rbx, r9
    rbx = t188;

    // 0x14000f28b: xor rbx, r8
    rbx = t189;

    // 0x14000f291: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000f2a4: imul rcx, rbx
    rcx = t190;

    // 0x14000f2b2: xor rdi, r8
    rdi = t191;

    // 0x14000f2b5: xor rdi, rcx
    rdi = t192;

    // 0x14000f2b8: imul rbx, rax
    rbx = t193;

    // 0x14000f2c3: sub rax, rbx
    rax = t194;

    // 0x14000f2c6: mov rcx, rdi
    rcx = v8357;

    // 0x14000f2c9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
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
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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

    // 0x14041d94c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14283a756: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14283a767: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14243ab0d: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14243ab3a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x88b1205835e1df23;

    // 0x14243ab3d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14243ab4d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x88b1205835e1df24;

    // 0x14243ab53: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2829;

    // 0x14243ab61: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x14243ab68: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2855;

    // 0x14243ab76: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2875;

    // 0x14243ab8a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x14243abc2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14243abeb: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2991;

    // 0x14243abf9: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x14243ac00: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t279;
    *(uint8_t*)0x7fff001fed96 = t280;
    *(uint8_t*)0x7fff001fed95 = t281;
    *(uint8_t*)0x7fff001fed94 = t282;
    *(uint8_t*)0x7fff001fed93 = t283;
    *(uint8_t*)0x7fff001fed92 = t284;
    *(uint8_t*)0x7fff001fed91 = t285;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x14243ac41: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3117;

    // 0x14243ac49: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3136;

    // 0x14243ac53: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3151;

    // 0x14243ac7f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3210;

    // 0x14243ac9c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3247;

    // 0x14243acbb: cmp r10, rcx
    *(bytes<0>*)<sym> = v3094;

    // 0x14243accd: cmp r11, rcx
    *(bytes<0>*)<sym> = v3238;

    // 0x14243acd3: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3367;

    // 0x14243ace2: cmp rsi, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243ad54: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfe0458d8077cd792;

    // 0x14243ad94: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x652f4636bc3cfa1e;

    // 0x14243add3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb6d740ab532f40ee;

    // 0x14243adde: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14243ade8: mov dword ptr [rbp - 0x68], r14d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14243ae0f: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v3739;

    // 0x14243aecb: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14243af07: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x36478b2fc481ceed;

    // 0x14243af12: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4061;

    // 0x14243afc7: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t286;
    *(uint8_t*)0x7fff001fede6 = t287;
    *(uint8_t*)0x7fff001fede5 = t288;
    *(uint8_t*)0x7fff001fede4 = t289;
    *(uint8_t*)0x7fff001fede3 = t290;
    *(uint8_t*)0x7fff001fede2 = t291;
    *(uint8_t*)0x7fff001fede1 = t292;
    *(uint64_t*)0x7fff001fede0 = v4138;

    // 0x14243aff0: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
    *(uint64_t*)0x7fff001fee20 = v4223;

    // 0x14243b00c: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4347;

    // 0x14243b051: cmp rdi, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x14243b05c: and ecx, eax
    *(bytes<0>*)<sym> = t301;

    // 0x14243b061: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t302;
    *(uint8_t*)0x7fff001fee16 = t303;
    *(uint8_t*)0x7fff001fee15 = t304;
    *(uint8_t*)0x7fff001fee14 = t305;
    *(uint8_t*)0x7fff001fee13 = t306;
    *(uint8_t*)0x7fff001fee12 = t307;
    *(uint8_t*)0x7fff001fee11 = t308;
    *(uint64_t*)0x7fff001fee10 = v4451;

    // 0x14243b0a4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t309;
    *(uint8_t*)0x7fff001fed16 = t310;
    *(uint8_t*)0x7fff001fed15 = t311;
    *(uint8_t*)0x7fff001fed14 = t312;
    *(uint8_t*)0x7fff001fed13 = t313;
    *(uint8_t*)0x7fff001fed12 = t314;
    *(uint8_t*)0x7fff001fed11 = t315;
    *(uint64_t*)0x7fff001fed10 = v4508;

    // 0x14243b0c3: and eax, 0x71caa9
    *(bytes<0>*)<sym> = t316;

    // 0x14243b0c8: cmp rdi, rsi
    *(bytes<0>*)<sym> = t317;

    // 0x14243b0cb: adc edx, 0
    *(bytes<0>*)<sym> = t318;

    // 0x14243b0d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t319;

    // 0x14243b0d4: sbb edx, eax
    *(bytes<0>*)<sym> = t320;

    // 0x14243b0d6: add edx, 0x38e554
    *(bytes<0>*)<sym> = t321;

    // 0x14243b118: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4118;

    // 0x14243b129: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t322;
    *(uint8_t*)0x7fff001fed36 = t323;
    *(uint8_t*)0x7fff001fed35 = t324;
    *(uint8_t*)0x7fff001fed34 = t325;
    *(uint8_t*)0x7fff001fed33 = t326;
    *(uint8_t*)0x7fff001fed32 = t327;
    *(uint8_t*)0x7fff001fed31 = t328;
    *(uint64_t*)0x7fff001fed30 = v4613;

    // 0x14243b137: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t329;
    *(uint8_t*)0x7fff001fed3e = t330;
    *(uint8_t*)0x7fff001fed3d = t331;
    *(uint8_t*)0x7fff001fed3c = t332;
    *(uint8_t*)0x7fff001fed3b = t333;
    *(uint8_t*)0x7fff001fed3a = t334;
    *(uint8_t*)0x7fff001fed39 = t335;
    *(uint64_t*)0x7fff001fed38 = v4707;

    // 0x14243b151: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t336;
    *(uint8_t*)0x7fff001fed26 = t337;
    *(uint8_t*)0x7fff001fed25 = t338;
    *(uint8_t*)0x7fff001fed24 = t339;
    *(uint8_t*)0x7fff001fed23 = t340;
    *(uint8_t*)0x7fff001fed22 = t341;
    *(uint8_t*)0x7fff001fed21 = t342;
    *(uint64_t*)0x7fff001fed20 = v4731;

    // 0x14243b169: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t343;
    *(uint8_t*)0x7fff001fee0e = t344;
    *(uint8_t*)0x7fff001fee0d = t345;
    *(uint8_t*)0x7fff001fee0c = t346;
    *(uint8_t*)0x7fff001fee0b = t347;
    *(uint8_t*)0x7fff001fee0a = t348;
    *(uint8_t*)0x7fff001fee09 = t349;
    *(uint64_t*)0x7fff001fee08 = v4752;

    // 0x14243b178: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t350;
    *(uint8_t*)0x7fff001fed1e = t351;
    *(uint8_t*)0x7fff001fed1d = t352;
    *(uint8_t*)0x7fff001fed1c = t353;
    *(uint8_t*)0x7fff001fed1b = t354;
    *(uint8_t*)0x7fff001fed1a = t355;
    *(uint8_t*)0x7fff001fed19 = t356;
    *(uint64_t*)0x7fff001fed18 = v4773;

    // 0x14243b195: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t357;
    *(uint8_t*)0x7fff001fecfe = t358;
    *(uint8_t*)0x7fff001fecfd = t359;
    *(uint8_t*)0x7fff001fecfc = t360;
    *(uint8_t*)0x7fff001fecfb = t361;
    *(uint8_t*)0x7fff001fecfa = t362;
    *(uint8_t*)0x7fff001fecf9 = t363;
    *(uint64_t*)0x7fff001fecf8 = v4801;

    // 0x14243b1a3: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4818;

    // 0x14243b1c3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9b5691ce873a48a2;

    // 0x14243b1cc: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4861;

    // 0x14243b20c: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v4876;

    // 0x14243b24e: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x61;
    *(uint8_t*)0x7fff001fed06 = 0x6b;
    *(uint8_t*)0x7fff001fed05 = 0xc6;
    *(uint8_t*)0x7fff001fed04 = 0x77;
    *(uint8_t*)0x7fff001fed03 = 0xc;
    *(uint8_t*)0x7fff001fed02 = 0x8;
    *(uint8_t*)0x7fff001fed01 = 0x4a;
    *(uint64_t*)0x7fff001fed00 = v5018;

    // 0x14243b29a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0xf2;
    *(uint64_t*)0x7fff001fed08 = v5095;

    // 0x14243b36e: cmp rcx, r11
    *(bytes<0>*)<sym> = v5187;

    // 0x14243b378: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xf0;
    *(uint8_t*)0x7fff001fedee = 0x62;
    *(uint8_t*)0x7fff001feded = 0x7;
    *(uint8_t*)0x7fff001fedec = 0x53;
    *(uint8_t*)0x7fff001fedeb = 0x5a;
    *(uint8_t*)0x7fff001fedea = 0x39;
    *(uint8_t*)0x7fff001fede9 = 0xd5;
    *(uint64_t*)0x7fff001fede8 = v5396;

    // 0x14243b383: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t364;
    *(uint8_t*)0x7fff001fed46 = t365;
    *(uint8_t*)0x7fff001fed45 = t366;
    *(uint8_t*)0x7fff001fed44 = t367;
    *(uint8_t*)0x7fff001fed43 = t368;
    *(uint8_t*)0x7fff001fed42 = t369;
    *(uint8_t*)0x7fff001fed41 = t370;
    *(uint64_t*)0x7fff001fed40 = v5409;

    // 0x14243b391: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t371;
    *(uint8_t*)0x7fff001fed2e = t372;
    *(uint8_t*)0x7fff001fed2d = t373;
    *(uint8_t*)0x7fff001fed2c = t374;
    *(uint8_t*)0x7fff001fed2b = t375;
    *(uint8_t*)0x7fff001fed2a = t376;
    *(uint8_t*)0x7fff001fed29 = t377;
    *(uint64_t*)0x7fff001fed28 = v5422;

    // 0x14243b39f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t378;
    *(uint8_t*)0x7fff001feda6 = t379;
    *(uint8_t*)0x7fff001feda5 = t380;
    *(uint8_t*)0x7fff001feda4 = t381;
    *(uint8_t*)0x7fff001feda3 = t382;
    *(uint8_t*)0x7fff001feda2 = t383;
    *(uint8_t*)0x7fff001feda1 = t384;
    *(uint64_t*)0x7fff001feda0 = v5435;

    // 0x14243b3b5: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5452;

    // 0x14243b3c7: cmp r8, r11
    *(bytes<0>*)<sym> = v5246;

    // 0x14243b3e2: cmp r14, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243b3ee: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243b432: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t385;
    *(uint8_t*)0x7fff001fedd6 = t386;
    *(uint8_t*)0x7fff001fedd5 = t387;
    *(uint8_t*)0x7fff001fedd4 = t388;
    *(uint8_t*)0x7fff001fedd3 = t389;
    *(uint8_t*)0x7fff001fedd2 = t390;
    *(uint8_t*)0x7fff001fedd1 = t391;
    *(uint64_t*)0x7fff001fedd0 = v5645;

    // 0x14243b4e1: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v5627;

    // 0x14243b4f3: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t392;
    *(uint8_t*)0x7fff001fed56 = t393;
    *(uint8_t*)0x7fff001fed55 = t394;
    *(uint8_t*)0x7fff001fed54 = t395;
    *(uint8_t*)0x7fff001fed53 = t396;
    *(uint8_t*)0x7fff001fed52 = t397;
    *(uint8_t*)0x7fff001fed51 = t398;
    *(uint64_t*)0x7fff001fed50 = v5869;

    // 0x14243b50b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t399;
    *(uint8_t*)0x7fff001fed4e = t400;
    *(uint8_t*)0x7fff001fed4d = t401;
    *(uint8_t*)0x7fff001fed4c = t402;
    *(uint8_t*)0x7fff001fed4b = t403;
    *(uint8_t*)0x7fff001fed4a = t404;
    *(uint8_t*)0x7fff001fed49 = t405;
    *(uint64_t*)0x7fff001fed48 = v5890;

    // 0x14243b515: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t406;
    *(uint8_t*)0x7fff001fedde = t407;
    *(uint8_t*)0x7fff001feddd = t408;
    *(uint8_t*)0x7fff001feddc = t409;
    *(uint8_t*)0x7fff001feddb = t410;
    *(uint8_t*)0x7fff001fedda = t411;
    *(uint8_t*)0x7fff001fedd9 = t412;
    *(uint64_t*)0x7fff001fedd8 = v5909;

    // 0x14243b535: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xba;

    // 0x14243b546: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5963;

    // 0x14243b5a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7d9f73d3d396089a;

    // 0x14243b5dd: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6138;

    // 0x14243b5eb: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x46;
    *(uint8_t*)0x7fff001fed66 = 0xa;
    *(uint8_t*)0x7fff001fed65 = 0xa7;
    *(uint8_t*)0x7fff001fed64 = 0xab;
    *(uint8_t*)0x7fff001fed63 = 0x3e;
    *(uint8_t*)0x7fff001fed62 = 0xb5;
    *(uint8_t*)0x7fff001fed61 = 0x99;
    *(uint64_t*)0x7fff001fed60 = v6167;

    // 0x14243b628: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6246;

    // 0x14243b72d: or r14d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t413;

    // 0x14243b752: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t414;
    *(uint8_t*)0x7fff001fedfe = t415;
    *(uint8_t*)0x7fff001fedfd = t416;
    *(uint8_t*)0x7fff001fedfc = t417;
    *(uint8_t*)0x7fff001fedfb = t418;
    *(uint8_t*)0x7fff001fedfa = t419;
    *(uint8_t*)0x7fff001fedf9 = t420;
    *(uint64_t*)0x7fff001fedf8 = v6603;

    // 0x14243b7a9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6681;

    // 0x14243b85c: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6723;

    // 0x14243b88b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t421;
    *(uint8_t*)0x7fff001fee0e = t422;
    *(uint8_t*)0x7fff001fee0d = t423;
    *(uint8_t*)0x7fff001fee0c = t424;
    *(uint8_t*)0x7fff001fee0b = t425;
    *(uint8_t*)0x7fff001fee0a = t426;
    *(uint8_t*)0x7fff001fee09 = t427;
    *(uint64_t*)0x7fff001fee08 = v6973;

    // 0x14243b8a6: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t428;
    *(uint8_t*)0x7fff001fedf6 = t429;
    *(uint8_t*)0x7fff001fedf5 = t430;
    *(uint8_t*)0x7fff001fedf4 = t431;
    *(uint8_t*)0x7fff001fedf3 = t306;
    *(uint8_t*)0x7fff001fedf2 = t307;
    *(uint8_t*)0x7fff001fedf1 = t308;
    *(uint64_t*)0x7fff001fedf0 = v7015;

    // 0x14243b8d2: or edx, ecx
    *(bytes<0>*)<sym> = t432;

    // 0x14243b8d4: cmp r8, rbx
    *(bytes<0>*)<sym> = t433;

    // 0x14243b8d7: adc edi, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x14243b8dc: cmp r8, rax
    *(bytes<0>*)<sym> = v7052;

    // 0x14243b8df: sbb edi, edx
    *(bytes<0>*)<sym> = t435;

    // 0x14243b914: and ecx, eax
    *(bytes<0>*)<sym> = t436;

    // 0x14243b916: and ecx, 1
    *(bytes<0>*)<sym> = t437;

    // 0x14243b971: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243b990: mov qword ptr [r8 + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xf2;
    *(uint64_t*)0x7fff001ff008 = v7344;

    // 0x14243b997: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243b9a9: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243b9b4: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t438;
    *(uint8_t*)0x7fff001fee46 = t439;
    *(uint8_t*)0x7fff001fee45 = t440;
    *(uint8_t*)0x7fff001fee44 = t441;
    *(uint8_t*)0x7fff001fee43 = t442;
    *(uint8_t*)0x7fff001fee42 = t443;
    *(uint8_t*)0x7fff001fee41 = t444;
    *(uint64_t*)0x7fff001fee40 = v7401;

    // 0x14243b9b8: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t445;
    *(uint8_t*)0x7fff001fee4e = t446;
    *(uint8_t*)0x7fff001fee4d = t447;
    *(uint8_t*)0x7fff001fee4c = t448;
    *(uint8_t*)0x7fff001fee4b = t449;
    *(uint8_t*)0x7fff001fee4a = t450;
    *(uint8_t*)0x7fff001fee49 = t451;
    *(uint64_t*)0x7fff001fee48 = v6868;

    // 0x14243b9c1: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t452;
    *(uint8_t*)0x7fff001fee76 = t453;
    *(uint8_t*)0x7fff001fee75 = t454;
    *(uint8_t*)0x7fff001fee74 = t455;
    *(uint8_t*)0x7fff001fee73 = t456;
    *(uint8_t*)0x7fff001fee72 = t457;
    *(uint8_t*)0x7fff001fee71 = t458;
    *(uint64_t*)0x7fff001fee70 = v7425;

    // 0x14243b9c6: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t459;
    *(uint8_t*)0x7fff001fee96 = t460;
    *(uint8_t*)0x7fff001fee95 = t461;
    *(uint8_t*)0x7fff001fee94 = t462;
    *(uint8_t*)0x7fff001fee93 = t463;
    *(uint8_t*)0x7fff001fee92 = t464;
    *(uint8_t*)0x7fff001fee91 = t465;
    *(uint64_t*)0x7fff001fee90 = v7194;

    // 0x14243b9cb: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t466;
    *(uint8_t*)0x7fff001feeee = t467;
    *(uint8_t*)0x7fff001feeed = t468;
    *(uint8_t*)0x7fff001feeec = t469;
    *(uint8_t*)0x7fff001feeeb = t470;
    *(uint8_t*)0x7fff001feeea = t471;
    *(uint8_t*)0x7fff001feee9 = t472;
    *(uint64_t*)0x7fff001feee8 = v7252;

    // 0x14243b9d6: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v7288;

    // 0x14243ba1c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7543;

    // 0x14243ba4c: cmp dword ptr [rbp - 0x90], 0
    *(bytes<0>*)<sym> = t480;

    // 0x14243baaf: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
    *(uint64_t*)0x7fff001fef60 = v7713;

    // 0x14243badb: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t488;
    *(uint8_t*)0x7fff001fef96 = t489;
    *(uint8_t*)0x7fff001fef95 = t490;
    *(uint8_t*)0x7fff001fef94 = t491;
    *(uint8_t*)0x7fff001fef93 = t492;
    *(uint8_t*)0x7fff001fef92 = t493;
    *(uint8_t*)0x7fff001fef91 = t494;
    *(uint64_t*)0x7fff001fef90 = v7766;

    // 0x14243bb2e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v7867;

    // 0x14243bb40: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7886;

    // 0x14243bbbc: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t502;
    *(uint8_t*)0x7fff001fefe6 = t503;
    *(uint8_t*)0x7fff001fefe5 = t504;
    *(uint8_t*)0x7fff001fefe4 = t505;
    *(uint8_t*)0x7fff001fefe3 = t506;
    *(uint8_t*)0x7fff001fefe2 = t507;
    *(uint8_t*)0x7fff001fefe1 = t508;
    *(uint64_t*)0x7fff001fefe0 = v7999;

    // 0x1403c3e0b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x1403c3e10;

    // 0x1403c3e18: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x1403c3e1c;

    // 0x14000f24c: push r14
    *(uint8_t*)0x7fff001feff7 = t509;
    *(uint8_t*)0x7fff001feff6 = t510;
    *(uint8_t*)0x7fff001feff5 = t511;
    *(uint8_t*)0x7fff001feff4 = t512;
    *(uint8_t*)0x7fff001feff3 = t513;
    *(uint8_t*)0x7fff001feff2 = t514;
    *(uint8_t*)0x7fff001feff1 = t515;
    *(uint64_t*)0x7fff001feff0 = v8152;

    // 0x14000f24e: push rsi
    *(uint8_t*)0x7fff001fefef = t516;
    *(uint8_t*)0x7fff001fefee = t517;
    *(uint8_t*)0x7fff001fefed = t518;
    *(uint8_t*)0x7fff001fefec = t519;
    *(uint8_t*)0x7fff001fefeb = t520;
    *(uint8_t*)0x7fff001fefea = t521;
    *(uint8_t*)0x7fff001fefe9 = t522;
    *(uint64_t*)0x7fff001fefe8 = v8160;

    // 0x14000f24f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t523;
    *(uint8_t*)0x7fff001fefe6 = t524;
    *(uint8_t*)0x7fff001fefe5 = t525;
    *(uint8_t*)0x7fff001fefe4 = t526;
    *(uint8_t*)0x7fff001fefe3 = t527;
    *(uint8_t*)0x7fff001fefe2 = t528;
    *(uint8_t*)0x7fff001fefe1 = t529;
    *(uint64_t*)0x7fff001fefe0 = v8192;

    // 0x14000f250: push rbx
    *(uint8_t*)0x7fff001fefdf = t530;
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint8_t*)0x7fff001fefdc = t533;
    *(uint8_t*)0x7fff001fefdb = t534;
    *(uint8_t*)0x7fff001fefda = t535;
    *(uint8_t*)0x7fff001fefd9 = t536;
    *(uint64_t*)0x7fff001fefd8 = v8190;

    // 0x14000f28e: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff067 = t537;
    *(uint8_t*)0x7fff001ff066 = t538;
    *(uint8_t*)0x7fff001ff065 = t539;
    *(uint8_t*)0x7fff001ff064 = t540;
    *(uint8_t*)0x7fff001ff063 = t541;
    *(uint8_t*)0x7fff001ff062 = t542;
    *(uint8_t*)0x7fff001ff061 = t543;
    *(uint64_t*)0x7fff001ff060 = v8196;

    // 0x14000f2c9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x14000f2cb;

    // 0xc347ae30403ed43e: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t544;
    *(uint8_t*)0xc347ae30403ed43e = t544;

    // 0xc347ae30403ed440: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t545;
    *(uint8_t*)0xc347ae30403ed43e = t545;

    // 0xc347ae30403ed442: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t546;
    *(uint8_t*)0xc347ae30403ed43e = t546;

    // 0xc347ae30403ed444: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t547;
    *(uint8_t*)0xc347ae30403ed43e = t547;

    // 0xc347ae30403ed446: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t548;
    *(uint8_t*)0xc347ae30403ed43e = t548;

    // 0xc347ae30403ed448: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t549;
    *(uint8_t*)0xc347ae30403ed43e = t549;

    // 0xc347ae30403ed44a: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t550;
    *(uint8_t*)0xc347ae30403ed43e = t550;

    // 0xc347ae30403ed44c: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t551;
    *(uint8_t*)0xc347ae30403ed43e = t551;

    // 0xc347ae30403ed44e: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t552;
    *(uint8_t*)0xc347ae30403ed43e = t552;

    // 0xc347ae30403ed450: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t553;
    *(uint8_t*)0xc347ae30403ed43e = t553;

    // 0xc347ae30403ed452: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t554;
    *(uint8_t*)0xc347ae30403ed43e = t554;

    // 0xc347ae30403ed454: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t555;
    *(uint8_t*)0xc347ae30403ed43e = t555;

    // 0xc347ae30403ed456: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t556;
    *(uint8_t*)0xc347ae30403ed43e = t556;

    // 0xc347ae30403ed458: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t557;
    *(uint8_t*)0xc347ae30403ed43e = t557;

    // 0xc347ae30403ed45a: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t558;
    *(uint8_t*)0xc347ae30403ed43e = t558;

    // 0xc347ae30403ed45c: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t559;
    *(uint8_t*)0xc347ae30403ed43e = t559;

    // 0xc347ae30403ed45e: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t560;
    *(uint8_t*)0xc347ae30403ed43e = t560;

    // 0xc347ae30403ed460: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t561;
    *(uint8_t*)0xc347ae30403ed43e = t561;

    // 0xc347ae30403ed462: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t562;
    *(uint8_t*)0xc347ae30403ed43e = t562;

    // 0xc347ae30403ed464: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t563;
    *(uint8_t*)0xc347ae30403ed43e = t563;

    // 0xc347ae30403ed466: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t564;
    *(uint8_t*)0xc347ae30403ed43e = t564;

    // 0xc347ae30403ed468: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t565;
    *(uint8_t*)0xc347ae30403ed43e = t565;

    // 0xc347ae30403ed46a: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t566;
    *(uint8_t*)0xc347ae30403ed43e = t566;

    // 0xc347ae30403ed46c: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t567;
    *(uint8_t*)0xc347ae30403ed43e = t567;

    // 0xc347ae30403ed46e: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t568;
    *(uint8_t*)0xc347ae30403ed43e = t568;

    // 0xc347ae30403ed470: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t569;
    *(uint8_t*)0xc347ae30403ed43e = t569;

    // 0xc347ae30403ed472: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t570;
    *(uint8_t*)0xc347ae30403ed43e = t570;

    // 0xc347ae30403ed474: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t571;
    *(uint8_t*)0xc347ae30403ed43e = t571;

    // 0xc347ae30403ed476: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t572;
    *(uint8_t*)0xc347ae30403ed43e = t572;

    // 0xc347ae30403ed478: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t573;
    *(uint8_t*)0xc347ae30403ed43e = t573;

    // 0xc347ae30403ed47a: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t574;
    *(uint8_t*)0xc347ae30403ed43e = t574;

    // 0xc347ae30403ed47c: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t575;
    *(uint8_t*)0xc347ae30403ed43e = t575;

    // 0xc347ae30403ed47e: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t576;
    *(uint8_t*)0xc347ae30403ed43e = t576;

    // 0xc347ae30403ed480: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t577;
    *(uint8_t*)0xc347ae30403ed43e = t577;

    // 0xc347ae30403ed482: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t578;
    *(uint8_t*)0xc347ae30403ed43e = t578;

    // 0xc347ae30403ed484: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t579;
    *(uint8_t*)0xc347ae30403ed43e = t579;

    // 0xc347ae30403ed486: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t580;
    *(uint8_t*)0xc347ae30403ed43e = t580;

    // 0xc347ae30403ed488: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t581;
    *(uint8_t*)0xc347ae30403ed43e = t581;

    // 0xc347ae30403ed48a: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t582;
    *(uint8_t*)0xc347ae30403ed43e = t582;

    // 0xc347ae30403ed48c: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t583;
    *(uint8_t*)0xc347ae30403ed43e = t583;

    // 0xc347ae30403ed48e: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t584;
    *(uint8_t*)0xc347ae30403ed43e = t584;

    // 0xc347ae30403ed490: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t585;
    *(uint8_t*)0xc347ae30403ed43e = t585;

    // 0xc347ae30403ed492: add byte ptr [rax], al
    *(uint8_t*)0xc347ae30403ed43e = t586;
    *(uint8_t*)0xc347ae30403ed43e = t586;
```
