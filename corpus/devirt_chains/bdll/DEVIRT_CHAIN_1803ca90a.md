# Devirtualized pseudocode — chain bdll_1803ca90a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ca90a` |
| seed | `0x73ad260ad1f4c5d` |
| insns_emulated | `3732` |
| expected_insns | `977` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d8e31ec8afb6851` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 986 |
| raw mem_writes | 6545 |
| stmts after lifting | 2395 |
| constant-only writes before fold | 1217 |
| constant-only writes after fold  | 1217 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 671 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x8d8e31ec8afb53ed
   rcx = 0x79e1764fafb2a7ee
   rdx = 0x1b90de177cd6177
   r12 = 0x79e1764fafb2a7ee
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0x8d8e31ec8afb6853
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v4075 ^ v4071)
    t4 = (v4077 * v4071)
    t5 = (v4088 >> 0x3c)
    t6 = (v4097 >> 0x20)
    t7 = (v4099 >> (zext<64>(extract<7:0>(v4090)) & 0x3f))
    t8 = (v4106 ^ v4084)
    t9 = (v4122 ^ v4120)
   t10 = (v4126 * v4120)
   t11 = (v4137 >> 0x3c)
   t12 = (v4146 >> 0x20)
   t13 = (v4148 >> (zext<64>(extract<7:0>(v4139)) & 0x3f))
   t14 = (v4113 * v4071)
   t15 = (v4155 ^ v4133)
   t16 = (v4166 * v4120)
   t17 = (v4173 ^ v4162)
   t18 = (v4186 ^ v4184)
   t19 = (v4188 * v4184)
   t20 = (v4199 >> 0x3c)
   t21 = (v4208 >> 0x20)
   t22 = (v4210 >> (zext<64>(extract<7:0>(v4201)) & 0x3f))
   t23 = (v4224 + v4177)
   t24 = (v4217 ^ v4195)
   t25 = (v4234 * v4184)
   t26 = (v4241 ^ v4162)
   t27 = (v4252 ^ v4245)
   t28 = (v4263 ^ v4261)
   t29 = (v4267 * v4261)
   t30 = (v4278 >> 0x3c)
   t31 = (v4287 >> 0x20)
   t32 = (v4289 >> (zext<64>(extract<7:0>(v4280)) & 0x3f))
   t33 = (v4296 ^ v4274)
   t34 = (v4303 * v4261)
   t35 = (v4310 ^ v4162)
   t36 = (v4321 ^ v4314)
   t37 = (v4323 | v4254)
   t38 = concat(0x0, ((v4376 == 1) ? 0x1 : 0x0))
   t39 = (v4382 ^ v4380)
   t40 = (v4384 * v4380)
   t41 = (v4395 >> 0x3c)
   t42 = (v4404 >> 0x20)
   t43 = (v4406 >> (zext<64>(extract<7:0>(v4397)) & 0x3f))
   t44 = (v4413 ^ v4391)
   t45 = (v4431 * v4380)
   t46 = (v4438 ^ v4162)
   t47 = concat(0x0, ((v4464 == 1) ? 0x1 : 0x0))
   t48 = (v4474 ^ v4470)
   t49 = (v4476 * v4470)
   t50 = (v4487 >> 0x3c)
   t51 = (v4496 >> 0x20)
   t52 = (v4498 >> (zext<64>(extract<7:0>(v4489)) & 0x3f))
   t53 = zext<?>(v4512)
   t54 = (v4505 ^ v4483)
   t55 = (v4533 * v4470)
   t56 = (v4546 ^ v4544)
   t57 = (v4550 * v4544)
   t58 = (v4561 >> 0x3c)
   t59 = (v4570 >> 0x20)
   t60 = (v4572 >> (zext<64>(extract<7:0>(v4563)) & 0x3f))
   t61 = (v4579 ^ v4557)
   t62 = (v4586 * v4544)
   t63 = (v4593 ^ v4540)
   t64 = (v4604 ^ v4597)
   t65 = (v4617 ^ v4613)
   t66 = (v4619 * v4613)
   t67 = (v4630 >> 0x3c)
   t68 = (v4639 >> 0x20)
   t69 = (v4641 >> (zext<64>(extract<7:0>(v4632)) & 0x3f))
   t70 = (v4648 ^ v4626)
   t71 = (v4655 * v4613)
   t72 = (v4662 ^ v4540)
   t73 = (v4675 ^ v4673)
   t74 = (v4679 * v4673)
   t75 = (v4690 >> 0x3c)
   t76 = (v4699 >> 0x20)
   t77 = (v4701 >> (zext<64>(extract<7:0>(v4692)) & 0x3f))
   t78 = (v4715 ^ v4666)
   t79 = (v4717 | v4606)
   t80 = (v4708 ^ v4686)
   t81 = (v4731 * v4673)
   t82 = (v4738 ^ v4540)
   t83 = (v4749 ^ v4742)
   t84 = (v4226 * v4520)
   t85 = (v4799 - v4758)
   t86 = (v4751 | v4724)
   t87 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
   t88 = (v4835 ^ v4833)
   t89 = (v4837 * v4833)
   t90 = (v4848 >> 0x3c)
   t91 = (v4857 >> 0x20)
   t92 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t93 = zext<?>(v4873)
   t94 = (v4866 ^ v4844)
   t95 = (v4881 * v4833)
   t96 = (v4888 ^ v4540)
   t97 = (v4809 + v4758)
   t98 = (v4918 - v4910)
   t99 = (v4928 + v4920)
  t100 = (v4930 * v4874)
  t101 = (v4938 + v4910)
  t102 = -(v5185)
  t103 = (v5195 - v4953)
  t104 = (v5428 - v5222)
  t105 = (v5453 + v5443)
  t106 = (v5187 - v5430)
  t107 = (v5531 + v5481)
  t108 = (v5869 | v4781)
  t109 = (v5908 + v5900)
  t110 = (v5923 * v5910)
  t111 = (v5940 - v5925)
  t112 = (v5942 + v4356)
  t113 = (v6065 - v4953)
  t114 = (v6067 - v6075)
  t115 = (v6077 - v5721)
  t116 = (v6101 + v6093)
  t117 = (v4953 + v2792)
  t118 = (v6111 + v6075)
  t119 = (v6127 + v5721)
  t120 = (v6143 + v6135)
  t121 = (v6180 - v6182)
  t122 = (v6184 * v5871)
  t123 = (v6192 + v6182)
  t124 = (v6209 - v6207)
  t125 = (v6207 + v6219)
  t126 = (v6219 + v6192)
  t127 = -(v6244)
  t128 = (v6284 + v6236)
  t129 = zext<?>(v6309)
  t130 = zext<?>(v6312)
  t131 = zext<?>(v6320)
  t132 = zext<?>(v6323)
  t133 = (v6331 >> 0x1d)
  t134 = zext<?>(v6340)
  t135 = zext<?>(v6343)
  t136 = zext<?>(v6359)
  t137 = zext<?>(v6368)
  t138 = (v6360 << 0x1d)
  t139 = (v6324 | v6376)
  t140 = (v6390 >> 0x3a)
  t141 = concat(extract<63:8>(v6392), (extract<7:0>(v6392) + zext<?>(v6401)))
  t142 = (v6417 & v6383)
  t143 = zext<?>(v6427)
  t144 = (v6428 << 0x3a)
  t145 = (v6419 | v6430)
  t146 = (v6444 - v6437)
  t147 = concat(extract<63:8>(v6392), 0x0)
  t148 = concat(extract<63:8>(v6392), 0xa4)
  t149 = (v6495 - v6502)
  t150 = (v6512 + v6504)
  t151 = (v6514 * v6196)
  t152 = (v6522 + v6502)
  t153 = (v6545 - v6537)
  t154 = (v6561 - v6537)
  t155 = (v6537 + v6557)
  t156 = (v6563 - v6557)
  t157 = (v6547 - v6557)
  t158 = (v6571 + v6595)
  t159 = (v6587 - v6595)
  t160 = zext<?>(v6640)
  t161 = zext<?>(v6643)
  t162 = (v6178 >> 0x1f)
  t163 = concat(0x0, ((v6669 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6677)
  t165 = (v6686 << 0x1f)
  t166 = (v6644 | v6688)
  t167 = (v6651 >> 0x3e)
  t168 = concat(extract<63:8>(v6688), ((v6714 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, (((v6669 == 1) ? 0x1 : 0x0) & ((v6714 == 1) ? 0x1 : 0x0)))
  t170 = concat(0x0, ((((v6669 == 1) ? 0x1 : 0x0) & ((v6714 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6702)))
  t171 = (v6733 & v6695)
  t172 = zext<?>(v6743)
  t173 = (v6744 << 0x3e)
  t174 = (v6735 | v6746)
  t175 = (v5900 + v6753)
  t176 = (v6760 * v6196)
  t177 = (v6772 + v6768)
  t178 = (v6776 - v6774)
  t179 = (v6778 + v6786)
  t180 = (v6796 - v6774)
  t181 = (v6798 + v6808)
  t182 = (v6815 - v6827)
  t183 = (v6839 + v6831)
  t184 = (v6788 - v6827)
  t185 = (v6768 + v6851)
  t186 = (v6867 + v6827)
  t187 = (v6859 - v6883)
  t188 = (v6875 + v6883)
  t189 = (v6915 - v6917)
  t190 = (v6851 + v6917)
  t191 = (v6919 - v6937)
  t192 = (v6927 + v6937)
  t193 = (v6949 + v6959)
  t194 = (v6982 - v6984)
  t195 = concat(extract<63:8>(v7027), 0x1)
  t196 = concat(extract<63:8>(v7027), 0x0)
  t197 = (v7109 + v6984)
  t198 = (v6753 - v7167)
  t199 = (v7169 * v7177)
  t200 = (v7167 + v7179)
  t201 = (v7191 - v7183)
  t202 = (v7183 + v7203)
  t203 = (v7203 + v7179)
  t204 = -(v7215)
  t205 = (v7231 + v7207)
  t206 = (v7258 * v7177)
  t207 = zext<?>(v7270)
  t208 = (v7273 - v7266)
  t209 = (v7289 + v7266)
  t210 = -(v7293)
  t211 = (v7317 + v7301)
  t212 = (v7420 + v7346)
  t213 = (v7413 - v7422)
  t214 = (v7440 + v7430)
  t215 = (v7450 + v7438)
  t216 = (v7452 + v7460)
  t217 = (v7536 * v7538)
  t218 = (v7544 * v7538)
  t219 = (v7550 + v7546)
  t220 = (v7546 - v7560)
  t221 = (v7572 + v7564)
  t222 = (v7574 * v4874)
  t223 = (v7564 - v7582)
  t224 = (v7594 + v7586)
  t225 = (v7586 - v7604)
  t226 = (v7616 + v7608)
  t227 = (v7608 - v7626)
  t228 = (v7638 + v7630)
  t229 = (v7540 + v7497)
  t230 = (v7652 + v7560)
  t231 = (v7660 + v7582)
  t232 = (v7668 + v7604)
  t233 = (v7676 + v7626)
  t234 = (v7700 + v7692)
  t235 = (v7702 + v6159)
  t236 = (v7934 * v7932)
  t237 = (v7940 >> 0x20)
  t238 = (v7949 >> 0x3c)
  t239 = (v7942 >> (zext<64>(extract<7:0>(v7951)) & 0x3f))
  t240 = (v7958 ^ v7936)
  t241 = (v7967 * v7932)
  t242 = (v7974 ^ v7930)
  t243 = -(v7985)
  t244 = concat(extract<63:8>(v7762), 0x30)
  t245 = (v7999 + 0x1)
  t246 = (v8020 + 0x8)
  t247 = (0xfffffffffffffff9 + (v8051 + v8001))
  t248 = (v8108 * v7978)
  t249 = (v8114 ^ v8110)
  t250 = (v8134 * v7978)
  t251 = (v8140 ^ v8136)
  t252 = (v8142 + v8106)
  t253 = (v8157 * v7978)
  t254 = (v8163 ^ v8159)
  t255 = zext<?>(v8172)
  t256 = (v8149 >> (zext<64>(extract<7:0>(v8165)) & 0x3f))
  t257 = (v8182 * v7978)
  t258 = (v7930 ^ v8188)
  t259 = (v8190 ^ v8184)
  t260 = (v8132 * v7978)
  t261 = (v8208 - v8204)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2050)
  t270 = extract<55:48>(v2050)
  t271 = extract<47:40>(v2050)
  t272 = extract<39:32>(v2050)
  t273 = extract<31:24>(v2050)
  t274 = extract<23:16>(v2050)
  t275 = extract<15:8>(v2050)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2051)
  t312 = extract<55:48>(v2051)
  t313 = extract<47:40>(v2051)
  t314 = extract<39:32>(v2051)
  t315 = extract<31:24>(v2051)
  t316 = extract<23:16>(v2051)
  t317 = extract<15:8>(v2051)
  t318 = extract<63:56>(v2247)
  t319 = extract<55:48>(v2247)
  t320 = extract<47:40>(v2247)
  t321 = extract<39:32>(v2247)
  t322 = extract<31:24>(v2247)
  t323 = extract<23:16>(v2247)
  t324 = extract<15:8>(v2247)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v2805)
  t347 = extract<55:48>(v2805)
  t348 = extract<47:40>(v2805)
  t349 = extract<39:32>(v2805)
  t350 = extract<31:24>(v2805)
  t351 = extract<23:16>(v2805)
  t352 = extract<15:8>(v2805)
  t353 = extract<63:56>(v2978)
  t354 = extract<55:48>(v2978)
  t355 = extract<47:40>(v2978)
  t356 = extract<39:32>(v2978)
  t357 = extract<31:24>(v2978)
  t358 = extract<23:16>(v2978)
  t359 = extract<15:8>(v2978)
  t360 = extract<63:56>(v3004)
  t361 = extract<55:48>(v3004)
  t362 = extract<47:40>(v3004)
  t363 = extract<39:32>(v3004)
  t364 = extract<31:24>(v3004)
  t365 = extract<23:16>(v3004)
  t366 = extract<15:8>(v3004)
  t367 = extract<63:56>(v3017)
  t368 = extract<55:48>(v3017)
  t369 = extract<47:40>(v3017)
  t370 = extract<39:32>(v3017)
  t371 = extract<31:24>(v3017)
  t372 = extract<23:16>(v3017)
  t373 = extract<15:8>(v3017)
  t374 = extract<63:56>(v3030)
  t375 = extract<55:48>(v3030)
  t376 = extract<47:40>(v3030)
  t377 = extract<39:32>(v3030)
  t378 = extract<31:24>(v3030)
  t379 = extract<23:16>(v3030)
  t380 = extract<15:8>(v3030)
  t381 = extract<63:56>(v3043)
  t382 = extract<55:48>(v3043)
  t383 = extract<47:40>(v3043)
  t384 = extract<39:32>(v3043)
  t385 = extract<31:24>(v3043)
  t386 = extract<23:16>(v3043)
  t387 = extract<15:8>(v3043)
  t388 = extract<63:56>(v3056)
  t389 = extract<55:48>(v3056)
  t390 = extract<47:40>(v3056)
  t391 = extract<39:32>(v3056)
  t392 = extract<31:24>(v3056)
  t393 = extract<23:16>(v3056)
  t394 = extract<15:8>(v3056)
  t395 = extract<63:56>(v3082)
  t396 = extract<55:48>(v3082)
  t397 = extract<47:40>(v3082)
  t398 = extract<39:32>(v3082)
  t399 = extract<31:24>(v3082)
  t400 = extract<23:16>(v3082)
  t401 = extract<15:8>(v3082)
  t402 = (v4442 - v4449)
  t403 = (extract<31:0>(v4468) & extract<31:0>(v4378))
  t404 = extract<63:56>(v4513)
  t405 = extract<55:48>(v4513)
  t406 = extract<47:40>(v4513)
  t407 = extract<39:32>(v4513)
  t408 = extract<31:24>(v4512)
  t409 = extract<23:16>(v4512)
  t410 = extract<15:8>(v4512)
  t411 = (extract<31:0>(v4831) & 0x1)
  t412 = extract<63:56>(v4892)
  t413 = extract<55:48>(v4892)
  t414 = extract<47:40>(v4892)
  t415 = extract<39:32>(v4892)
  t416 = extract<31:24>(v4892)
  t417 = extract<23:16>(v4892)
  t418 = extract<15:8>(v4892)
  t419 = extract<63:56>(v4874)
  t420 = extract<55:48>(v4874)
  t421 = extract<47:40>(v4874)
  t422 = extract<39:32>(v4874)
  t423 = extract<31:24>(v4873)
  t424 = extract<23:16>(v4873)
  t425 = extract<15:8>(v4873)
  t426 = extract<63:56>(v5222)
  t427 = extract<55:48>(v5222)
  t428 = extract<47:40>(v5222)
  t429 = extract<39:32>(v5222)
  t430 = extract<31:24>(v5222)
  t431 = extract<23:16>(v5222)
  t432 = extract<15:8>(v5222)
  t433 = extract<63:56>(v5910)
  t434 = extract<55:48>(v5910)
  t435 = extract<47:40>(v5910)
  t436 = extract<39:32>(v5910)
  t437 = extract<31:24>(v5910)
  t438 = extract<23:16>(v5910)
  t439 = extract<15:8>(v5910)
  t440 = extract<63:56>(v5925)
  t441 = extract<55:48>(v5925)
  t442 = extract<47:40>(v5925)
  t443 = extract<39:32>(v5925)
  t444 = extract<31:24>(v5925)
  t445 = extract<23:16>(v5925)
  t446 = extract<15:8>(v5925)
  t447 = extract<63:56>(v5954)
  t448 = extract<55:48>(v5954)
  t449 = extract<47:40>(v5954)
  t450 = extract<39:32>(v5954)
  t451 = extract<31:24>(v5954)
  t452 = extract<23:16>(v5954)
  t453 = extract<15:8>(v5954)
  t454 = extract<63:56>(v6159)
  t455 = extract<55:48>(v6159)
  t456 = extract<47:40>(v6159)
  t457 = extract<39:32>(v6159)
  t458 = extract<31:24>(v6159)
  t459 = extract<23:16>(v6159)
  t460 = extract<15:8>(v6159)
  t461 = extract<63:56>(v6288)
  t462 = extract<55:48>(v6288)
  t463 = extract<47:40>(v6288)
  t464 = extract<39:32>(v6288)
  t465 = extract<31:24>(v6288)
  t466 = extract<23:16>(v6288)
  t467 = extract<15:8>(v6288)
  t468 = extract<31:0>(v6182)
  t469 = (v6309 & 0x1fffffff)
  t470 = extract<31:0>((0x8c0 + v6182))
  t471 = (v6320 & 0x1fffffff)
  t472 = extract<31:0>(v6333)
  t473 = (v6340 & 0x1fffffff)
  t474 = (v6323 - v6312)
  t475 = (extract<31:0>(v6333) + zext<?>(v6353))
  t476 = (0x1fffffff & v6359)
  t477 = (v6368 - v6343)
  t478 = (extract<7:0>(v6392) + zext<?>(v6401))
  t479 = zext<?>(v6426)
  t480 = extract<63:56>(v6196)
  t481 = extract<55:48>(v6196)
  t482 = extract<47:40>(v6196)
  t483 = extract<39:32>(v6196)
  t484 = extract<31:24>(v6196)
  t485 = extract<23:16>(v6196)
  t486 = extract<15:8>(v6196)
  t487 = extract<31:0>((v6178 + v6638))
  t488 = (v6640 & 0x7fffffff)
  t489 = (v6643 - 0x998)
  t490 = (extract<31:0>(v6653) + extract<31:0>(v6675))
  t491 = (v6677 & 0x7fffffff)
  t492 = ((((v6669 == 1) ? 0x1 : 0x0) & ((v6714 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6702))
  t493 = zext<?>(v6742)
  t494 = extract<63:56>(v7014)
  t495 = extract<55:48>(v7014)
  t496 = extract<47:40>(v7014)
  t497 = extract<39:32>(v7014)
  t498 = extract<31:24>(v7014)
  t499 = extract<23:16>(v7014)
  t500 = extract<15:8>(v7014)
  t501 = extract<63:56>(v7027)
  t502 = extract<55:48>(v7027)
  t503 = extract<47:40>(v7027)
  t504 = extract<39:32>(v7027)
  t505 = extract<31:24>(v7027)
  t506 = extract<23:16>(v7027)
  t507 = extract<15:8>(v7027)
  t508 = extract<63:56>(v6483)
  t509 = extract<55:48>(v6483)
  t510 = extract<47:40>(v6483)
  t511 = extract<39:32>(v6483)
  t512 = extract<31:24>(v6483)
  t513 = extract<23:16>(v6483)
  t514 = extract<15:8>(v6483)
  t515 = extract<63:56>(v6630)
  t516 = extract<55:48>(v6630)
  t517 = extract<47:40>(v6630)
  t518 = extract<39:32>(v6630)
  t519 = extract<31:24>(v6630)
  t520 = extract<23:16>(v6630)
  t521 = extract<15:8>(v6630)
  t522 = extract<63:56>(v6907)
  t523 = extract<55:48>(v6907)
  t524 = extract<47:40>(v6907)
  t525 = extract<39:32>(v6907)
  t526 = extract<31:24>(v6907)
  t527 = extract<23:16>(v6907)
  t528 = extract<15:8>(v6907)
  t529 = extract<63:56>(v6963)
  t530 = extract<55:48>(v6963)
  t531 = extract<47:40>(v6963)
  t532 = extract<39:32>(v6963)
  t533 = extract<31:24>(v6963)
  t534 = extract<23:16>(v6963)
  t535 = extract<15:8>(v6963)
  t536 = extract<63:56>(v7113)
  t537 = extract<55:48>(v7113)
  t538 = extract<47:40>(v7113)
  t539 = extract<39:32>(v7113)
  t540 = extract<31:24>(v7113)
  t541 = extract<23:16>(v7113)
  t542 = extract<15:8>(v7113)
  t543 = extract<63:56>(v7235)
  t544 = extract<55:48>(v7235)
  t545 = extract<47:40>(v7235)
  t546 = extract<39:32>(v7235)
  t547 = extract<31:24>(v7235)
  t548 = extract<23:16>(v7235)
  t549 = extract<15:8>(v7235)
  t550 = extract<31:0>(v6980)
  t551 = extract<63:56>(v7321)
  t552 = extract<55:48>(v7321)
  t553 = extract<47:40>(v7321)
  t554 = extract<39:32>(v7321)
  t555 = extract<31:24>(v7321)
  t556 = extract<23:16>(v7321)
  t557 = extract<15:8>(v7321)
  t558 = extract<63:56>(v7464)
  t559 = extract<55:48>(v7464)
  t560 = extract<47:40>(v7464)
  t561 = extract<39:32>(v7464)
  t562 = extract<31:24>(v7464)
  t563 = extract<23:16>(v7464)
  t564 = extract<15:8>(v7464)
  t565 = extract<63:56>(v7768)
  t566 = extract<55:48>(v7768)
  t567 = extract<47:40>(v7768)
  t568 = extract<39:32>(v7768)
  t569 = extract<31:24>(v7768)
  t570 = extract<23:16>(v7768)
  t571 = extract<15:8>(v7768)
  t572 = extract<63:56>(v7772)
  t573 = extract<55:48>(v7772)
  t574 = extract<47:40>(v7772)
  t575 = extract<39:32>(v7772)
  t576 = extract<31:24>(v7772)
  t577 = extract<23:16>(v7772)
  t578 = extract<15:8>(v7772)
  t579 = extract<63:56>(v7792)
  t580 = extract<55:48>(v7792)
  t581 = extract<47:40>(v7792)
  t582 = extract<39:32>(v7792)
  t583 = extract<31:24>(v7792)
  t584 = extract<23:16>(v7792)
  t585 = extract<15:8>(v7792)
  t586 = extract<63:56>(v7788)
  t587 = extract<55:48>(v7788)
  t588 = extract<47:40>(v7788)
  t589 = extract<39:32>(v7788)
  t590 = extract<31:24>(v7788)
  t591 = extract<23:16>(v7788)
  t592 = extract<15:8>(v7788)
  t593 = extract<63:56>(v7746)
  t594 = extract<55:48>(v7746)
  t595 = extract<47:40>(v7746)
  t596 = extract<39:32>(v7746)
  t597 = extract<31:24>(v7746)
  t598 = extract<23:16>(v7746)
  t599 = extract<15:8>(v7746)
  t600 = extract<63:56>(v7802)
  t601 = extract<55:48>(v7802)
  t602 = extract<47:40>(v7802)
  t603 = extract<39:32>(v7802)
  t604 = extract<31:24>(v7802)
  t605 = extract<23:16>(v7802)
  t606 = extract<15:8>(v7802)
  t607 = extract<63:56>(v7780)
  t608 = extract<55:48>(v7780)
  t609 = extract<47:40>(v7780)
  t610 = extract<39:32>(v7780)
  t611 = extract<31:24>(v7780)
  t612 = extract<23:16>(v7780)
  t613 = extract<15:8>(v7780)
  t614 = (v7999 & 0x7)
  t615 = (extract<7:0>(v8020) & 0x7)
  t616 = (v8106 - v8116)
  t617 = extract<31:0>(v8165)
  t618 = extract<7:0>(v8210)
  t619 = (0x2 * extract<7:0>(v8210))
  t620 = (0x3 * extract<7:0>(v8210))
  t621 = (0x4 * extract<7:0>(v8210))
  t622 = (0x5 * extract<7:0>(v8210))
  t623 = (0x6 * extract<7:0>(v8210))
  t624 = (0x7 * extract<7:0>(v8210))
  t625 = (0x8 * extract<7:0>(v8210))
  t626 = (0x9 * extract<7:0>(v8210))
  t627 = (0xa * extract<7:0>(v8210))
  t628 = (0xb * extract<7:0>(v8210))
  t629 = (0xc * extract<7:0>(v8210))
  t630 = (0xd * extract<7:0>(v8210))
  t631 = (0xe * extract<7:0>(v8210))
  t632 = (0xf * extract<7:0>(v8210))
  t633 = (0x10 * extract<7:0>(v8210))
  t634 = (0x11 * extract<7:0>(v8210))
  t635 = (0x12 * extract<7:0>(v8210))
  t636 = (0x13 * extract<7:0>(v8210))
  t637 = (0x14 * extract<7:0>(v8210))
  t638 = (0x15 * extract<7:0>(v8210))
  t639 = (0x16 * extract<7:0>(v8210))
  t640 = (0x17 * extract<7:0>(v8210))
  t641 = (0x18 * extract<7:0>(v8210))
  t642 = (0x19 * extract<7:0>(v8210))
  t643 = (0x1a * extract<7:0>(v8210))
  t644 = (0x1b * extract<7:0>(v8210))
  t645 = (0x1c * extract<7:0>(v8210))
  t646 = (0x1d * extract<7:0>(v8210))
  t647 = (0x1e * extract<7:0>(v8210))
  t648 = (0x1f * extract<7:0>(v8210))
  t649 = (0x20 * extract<7:0>(v8210))
  t650 = (0x21 * extract<7:0>(v8210))
  t651 = (0x22 * extract<7:0>(v8210))
  t652 = (0x23 * extract<7:0>(v8210))
  t653 = (0x24 * extract<7:0>(v8210))
  t654 = (0x25 * extract<7:0>(v8210))
  t655 = (0x26 * extract<7:0>(v8210))
  t656 = (0x27 * extract<7:0>(v8210))
  t657 = (0x28 * extract<7:0>(v8210))
  t658 = (0x29 * extract<7:0>(v8210))
  t659 = (0x2a * extract<7:0>(v8210))
  t660 = (0x2b * extract<7:0>(v8210))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811d98e3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812909ba: mov rbp, rsp
    rbp = v2770;

    // 0x1812909c4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812909cf: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x1812909d8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x181290a10: mov rax, rcx
    rax = v2860;

    // 0x181290a17: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x181290a43: setb bl
    rbx = t1;

    // 0x181290a46: or bl, al
    rbx = t2;

    // 0x181290a52: mov rdi, r9
    rdi = v2928;

    // 0x181290a68: imul r10, rdi
    r10 = v2948;

    // 0x181290a72: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181290a7e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x181290a8a: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181290a96: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181290aa2: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x181290ab1: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181290ac0: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2247;

    // 0x181290ade: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x181290aed: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x181290b14: mov r10, r9
    r10 = v2928;

    // 0x181290b27: imul r11, rdi
    r11 = v3142;

    // 0x181290b4c: mov r10, r9
    r10 = v2928;

    // 0x181290b5f: imul r11, rdi
    r11 = v3204;

    // 0x181290b84: mov r10, r9
    r10 = v2928;

    // 0x181290b97: imul r11, rdi
    r11 = v3266;

    // 0x181290bbc: mov r10, r9
    r10 = v2928;

    // 0x181290bcf: imul r11, rdi
    r11 = v3328;

    // 0x181290bf4: mov r10, r9
    r10 = v2928;

    // 0x181290c07: imul r11, rdi
    r11 = v3390;

    // 0x181290c1f: mov r11, rsi
    r11 = v2991;

    // 0x181290c2c: mov rbx, rcx
    rbx = v2875;

    // 0x181290c3f: mov rsi, r9
    rsi = v2928;

    // 0x181290c52: imul r10, rdi
    r10 = v3474;

    // 0x181290c9d: imul r14, qword ptr [rbp - 0x18]
    r14 = v3524;

    // 0x181290cb2: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3563;

    // 0x181290d30: mov rdi, r9
    rdi = v2928;

    // 0x181290d4e: imul r10, rdi
    r10 = v3734;

    // 0x181290d65: mov r10, r9
    r10 = v2928;

    // 0x181290d78: imul r11, rdi
    r11 = v3794;

    // 0x181290d93: mov r11, r9
    r11 = v2928;

    // 0x181290da6: imul r14, rdi
    r14 = v3854;

    // 0x181290dc1: mov r11, r9
    r11 = v2928;

    // 0x181290dd4: imul r15, rdi
    r15 = v3914;

    // 0x181290def: mov r11, r9
    r11 = v2928;

    // 0x181290e02: imul r15, rdi
    r15 = v3974;

    // 0x181290e2d: imul r11, rdi
    r11 = v4032;

    // 0x181290e45: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2805;

    // 0x181290e49: mov r11, rdx
    r11 = v4073;

    // 0x181290e4c: xor r11, r9
    r11 = t3;

    // 0x181290e4f: imul r11, r9
    r11 = t4;

    // 0x181290e53: mov rcx, r11
    rcx = v4084;

    // 0x181290e56: shr rcx, 0x3c
    rcx = t5;

    // 0x181290e5a: mov rdi, r11
    rdi = v4084;

    // 0x181290e5d: shr rdi, 0x20
    rdi = t6;

    // 0x181290e61: shr rdi, cl
    rdi = t7;

    // 0x181290e64: xor rdi, r11
    rdi = t8;

    // 0x181290e71: mov rax, rdx
    rax = v4073;

    // 0x181290e74: mov r8, rdx
    r8 = v4073;

    // 0x181290e77: xor rax, r15
    rax = t9;

    // 0x181290e7a: imul rax, r15
    rax = t10;

    // 0x181290e7e: mov rcx, rax
    rcx = v4133;

    // 0x181290e81: shr rcx, 0x3c
    rcx = t11;

    // 0x181290e85: mov r11, rax
    r11 = v4133;

    // 0x181290e88: shr r11, 0x20
    r11 = t12;

    // 0x181290e8c: shr r11, cl
    r11 = t13;

    // 0x181290e8f: imul rdi, r9
    rdi = t14;

    // 0x181290e93: xor r11, rax
    r11 = t15;

    // 0x181290e96: imul r11, r15
    r11 = t16;

    // 0x181290e9a: xor r11, rdi
    r11 = t17;

    // 0x181290ea7: mov rax, r8
    rax = v4124;

    // 0x181290eaa: xor rax, rdx
    rax = t18;

    // 0x181290ead: imul rax, rdx
    rax = t19;

    // 0x181290eb1: mov rcx, rax
    rcx = v4195;

    // 0x181290eb4: shr rcx, 0x3c
    rcx = t20;

    // 0x181290eb8: mov r15, rax
    r15 = v4195;

    // 0x181290ebb: shr r15, 0x20
    r15 = t21;

    // 0x181290ebf: shr r15, cl
    r15 = t22;

    // 0x181290ecc: add r9, r11
    r9 = t23;

    // 0x181290ecf: xor r15, rax
    r15 = t24;

    // 0x181290ed2: imul r15, rdx
    r15 = t25;

    // 0x181290ed6: xor r15, rdi
    r15 = t26;

    // 0x181290ee3: xor rax, r15
    rax = t27;

    // 0x181290ef0: mov r11, r8
    r11 = v4124;

    // 0x181290ef3: mov r10, r8
    r10 = v4124;

    // 0x181290ef6: xor r11, rdx
    r11 = t28;

    // 0x181290ef9: imul r11, rdx
    r11 = t29;

    // 0x181290efd: mov rcx, r11
    rcx = v4274;

    // 0x181290f00: shr rcx, 0x3c
    rcx = t30;

    // 0x181290f04: mov r15, r11
    r15 = v4274;

    // 0x181290f07: shr r15, 0x20
    r15 = t31;

    // 0x181290f0b: shr r15, cl
    r15 = t32;

    // 0x181290f0e: xor r15, r11
    r15 = t33;

    // 0x181290f11: imul r15, rdx
    r15 = t34;

    // 0x181290f15: xor r15, rdi
    r15 = t35;

    // 0x181290f22: xor rcx, r15
    rcx = t36;

    // 0x181290f33: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4340;

    // 0x181290f38: imul rbx, qword ptr [rbp - 0x10]
    rbx = v3694;

    // 0x181290f47: or rcx, rax
    rcx = t37;

    // 0x181290f4a: sete r11b
    r11 = t38;

    // 0x181290f58: mov rax, r10
    rax = v4265;

    // 0x181290f5b: xor rax, rdx
    rax = t39;

    // 0x181290f5e: imul rax, rdx
    rax = t40;

    // 0x181290f62: mov rcx, rax
    rcx = v4391;

    // 0x181290f65: shr rcx, 0x3c
    rcx = t41;

    // 0x181290f69: mov r15, rax
    r15 = v4391;

    // 0x181290f6c: shr r15, 0x20
    r15 = t42;

    // 0x181290f70: shr r15, cl
    r15 = t43;

    // 0x181290f77: xor r15, rax
    r15 = t44;

    // 0x181290f7a: imul r15, rdx
    r15 = t45;

    // 0x181290f7e: xor r15, rdi
    r15 = t46;

    // 0x181290f90: sete cl
    rcx = t47;

    // 0x181290f93: mov r8, rcx
    r8 = v4466;

    // 0x181290fa0: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3017;

    // 0x181290fa4: mov rdx, rdi
    rdx = v4472;

    // 0x181290fa7: xor rdx, rax
    rdx = t48;

    // 0x181290faa: imul rdx, rax
    rdx = t49;

    // 0x181290fae: mov rcx, rdx
    rcx = v4483;

    // 0x181290fb1: shr rcx, 0x3c
    rcx = t50;

    // 0x181290fb5: mov rsi, rdx
    rsi = v4483;

    // 0x181290fb8: shr rsi, 0x20
    rsi = t51;

    // 0x181290fbc: shr rsi, cl
    rsi = t52;

    // 0x181290fbf: and r8d, r11d
    r8 = t53;

    // 0x181290fc2: mov r10, r8
    r10 = v4513;

    // 0x181290fcc: xor rsi, rdx
    rsi = t54;

    // 0x181290fcf: imul rsi, rax
    rsi = t55;

    // 0x181290fdd: mov rdx, rdi
    rdx = v4472;

    // 0x181290fe0: mov r11, rdi
    r11 = v4472;

    // 0x181290fe3: xor rdx, rax
    rdx = t56;

    // 0x181290fe6: imul rdx, rax
    rdx = t57;

    // 0x181290fea: mov rcx, rdx
    rcx = v4557;

    // 0x181290fed: shr rcx, 0x3c
    rcx = t58;

    // 0x181290ff1: mov r8, rdx
    r8 = v4557;

    // 0x181290ff4: shr r8, 0x20
    r8 = t59;

    // 0x181290ff8: shr r8, cl
    r8 = t60;

    // 0x181290ffb: xor r8, rdx
    r8 = t61;

    // 0x181290ffe: imul r8, rax
    r8 = t62;

    // 0x181291002: xor r8, rsi
    r8 = t63;

    // 0x18129100f: xor rdi, r8
    rdi = t64;

    // 0x18129101c: mov r8, r11
    r8 = v4548;

    // 0x18129101f: mov rdx, r11
    rdx = v4548;

    // 0x181291022: xor rdx, rax
    rdx = t65;

    // 0x181291025: imul rdx, rax
    rdx = t66;

    // 0x181291029: mov rcx, rdx
    rcx = v4626;

    // 0x18129102c: shr rcx, 0x3c
    rcx = t67;

    // 0x181291030: mov r11, rdx
    r11 = v4626;

    // 0x181291033: shr r11, 0x20
    r11 = t68;

    // 0x181291037: shr r11, cl
    r11 = t69;

    // 0x18129103a: xor r11, rdx
    r11 = t70;

    // 0x18129103d: imul r11, rax
    r11 = t71;

    // 0x181291041: xor r11, rsi
    r11 = t72;

    // 0x18129104e: mov rdx, r8
    rdx = v4615;

    // 0x181291051: mov r15, r8
    r15 = v4615;

    // 0x181291054: xor rdx, rax
    rdx = t73;

    // 0x181291057: imul rdx, rax
    rdx = t74;

    // 0x18129105b: mov rcx, rdx
    rcx = v4686;

    // 0x18129105e: shr rcx, 0x3c
    rcx = t75;

    // 0x181291062: mov r8, rdx
    r8 = v4686;

    // 0x181291065: shr r8, 0x20
    r8 = t76;

    // 0x181291069: shr r8, cl
    r8 = t77;

    // 0x181291076: xor rcx, r11
    rcx = t78;

    // 0x181291079: or rcx, rdi
    rcx = t79;

    // 0x18129107c: xor r8, rdx
    r8 = t80;

    // 0x18129107f: imul r8, rax
    r8 = t81;

    // 0x181291083: xor r8, rsi
    r8 = t82;

    // 0x181291090: xor rax, r8
    rax = t83;

    // 0x181291093: imul r9, r10
    r9 = t84;

    // 0x1812910a3: mov r10, r13
    r10 = v2818;

    // 0x1812910a6: mov r8, qword ptr [rbp - 0x18]
    r8 = v2894;

    // 0x1812910bb: sub rdi, r9
    rdi = t85;

    // 0x1812910be: imul rdi, rdx
    rdi = v4801;

    // 0x1812910c5: or rax, rcx
    rax = t86;

    // 0x1812910d2: mov rbx, qword ptr [rax + r12]
    rbx = v4356;

    // 0x1812910d6: sete r13b
    r13 = t87;

    // 0x1812910e4: mov rdx, r15
    rdx = v4677;

    // 0x1812910e7: xor rdx, rax
    rdx = t88;

    // 0x1812910ea: imul rdx, rax
    rdx = t89;

    // 0x1812910ee: mov rcx, rdx
    rcx = v4844;

    // 0x1812910f1: shr rcx, 0x3c
    rcx = t90;

    // 0x1812910f5: mov r11, rdx
    r11 = v4844;

    // 0x1812910f8: shr r11, 0x20
    r11 = t91;

    // 0x1812910fc: shr r11, cl
    r11 = t92;

    // 0x1812910ff: and r13d, r8d
    r13 = t93;

    // 0x181291102: xor r11, rdx
    r11 = t94;

    // 0x181291105: imul r11, rax
    r11 = t95;

    // 0x181291109: xor r11, rsi
    r11 = t96;

    // 0x181291113: add rdi, r9
    rdi = t97;

    // 0x181291116: mov rax, r11
    rax = v4892;

    // 0x181291119: sub rax, rdi
    rax = t98;

    // 0x181291126: add r8, rax
    r8 = t99;

    // 0x181291129: imul r8, r13
    r8 = t100;

    // 0x181291134: add r8, rdi
    r8 = t101;

    // 0x181291141: mov rax, rbx
    rax = v4829;

    // 0x18129114b: mov rcx, rax
    rcx = v4972;

    // 0x181291152: mov rsi, rax
    rsi = v4972;

    // 0x181291169: mov r9, rbx
    r9 = v4829;

    // 0x181291173: mov rcx, r9
    rcx = v5019;

    // 0x18129117a: mov rax, r9
    rax = v5019;

    // 0x18129119c: mov rdi, rbx
    rdi = v4829;

    // 0x1812911a6: mov rcx, rdi
    rcx = v5081;

    // 0x1812911ad: mov r9, rdi
    r9 = v5081;

    // 0x1812911c4: mov r15, rcx
    r15 = v5112;

    // 0x1812911e5: mov rdx, rcx
    rdx = v5152;

    // 0x1812911f2: mov r12, r10
    r12 = v4777;

    // 0x1812911f5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2860;

    // 0x1812911fc: mov rsi, r8
    rsi = v4953;

    // 0x1812911ff: neg rsi
    rsi = t102;

    // 0x18129120c: sub r9, r8
    r9 = t103;

    // 0x181291216: imul r9, rcx
    r9 = v5197;

    // 0x18129121a: mov r11, r9
    r11 = v5218;

    // 0x18129121d: mov rcx, r15
    rcx = v5119;

    // 0x181291233: mov r9, rbx
    r9 = v4829;

    // 0x181291236: mov r10, rbx
    r10 = v4829;

    // 0x181291247: mov rcx, r9
    rcx = v5266;

    // 0x18129124e: mov rbx, r9
    rbx = v5266;

    // 0x181291284: mov r9, rdi
    r9 = v5339;

    // 0x181291295: mov rdi, r10
    rdi = v5246;

    // 0x18129129f: mov rcx, rdi
    rcx = v5370;

    // 0x1812912a6: mov r10, rdi
    r10 = v5370;

    // 0x1812912c1: mov rax, rsi
    rax = v5187;

    // 0x1812912c4: mov rcx, r11
    rcx = v5222;

    // 0x1812912ce: sub rax, r11
    rax = t104;

    // 0x1812912de: add r11, rax
    r11 = t105;

    // 0x1812912e5: sub rsi, rcx
    rsi = t106;

    // 0x1812912e8: sub rsi, r11
    rsi = v5473;

    // 0x1812912f5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3095;

    // 0x1812912f9: mov rbx, rdx
    rbx = v5491;

    // 0x1812912fc: xor rbx, r9
    rbx = v5489;

    // 0x181291303: mov rcx, rbx
    rcx = v5502;

    // 0x18129130a: mov rax, rbx
    rax = v5502;

    // 0x18129131e: add r14, rsi
    r14 = t107;

    // 0x181291332: mov r9, rdx
    r9 = v5491;

    // 0x181291335: xor r9, rsi
    r9 = v5552;

    // 0x18129133c: mov rcx, r9
    rcx = v5563;

    // 0x181291343: mov rbx, r9
    rbx = v5563;

    // 0x18129134a: shr rbx, cl
    rbx = v5578;

    // 0x18129136e: mov rbx, rdx
    rbx = v5491;

    // 0x181291371: xor rbx, r9
    rbx = v5619;

    // 0x181291378: mov rcx, rbx
    rcx = v5630;

    // 0x18129137f: mov r15, rbx
    r15 = v5630;

    // 0x1812913a0: mov r9, qword ptr [rbp - 0x20]
    r9 = v3643;

    // 0x1812913b5: imul r14, rdi
    r14 = v5533;

    // 0x1812913cd: mov r9, rdx
    r9 = v5491;

    // 0x1812913d0: xor r9, rsi
    r9 = v5741;

    // 0x1812913d7: mov rcx, r9
    rcx = v5752;

    // 0x1812913de: mov rbx, r9
    rbx = v5752;

    // 0x18129140c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3814;

    // 0x181291410: mov rcx, qword ptr [rcx + rsi]
    rcx = v4356;

    // 0x181291422: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3874;

    // 0x181291426: mov rcx, qword ptr [rcx + rsi]
    rcx = v4356;

    // 0x181291438: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3934;

    // 0x18129143c: mov rcx, qword ptr [rcx + rsi]
    rcx = v4356;

    // 0x181291448: mov rdi, r13
    rdi = v4874;

    // 0x18129144b: or rdi, qword ptr [rbp - 0x60]
    rdi = t108;

    // 0x181291470: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3043;

    // 0x181291477: lea r10, [rcx + r13]
    r10 = t109;

    // 0x181291482: mov rcx, rdi
    rcx = v5871;

    // 0x181291485: imul rcx, r10
    rcx = t110;

    // 0x181291490: mov r10, r13
    r10 = v5900;

    // 0x181291493: sub r10, rcx
    r10 = t111;

    // 0x1812914a0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3994;

    // 0x1812914a4: add r10, qword ptr [rcx + rsi]
    r10 = t112;

    // 0x1812914c0: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4052;

    // 0x1812914d0: mov rsi, r9
    rsi = v5867;

    // 0x1812914df: xor rdx, r12
    rdx = v6009;

    // 0x1812914e6: mov rcx, rdx
    rcx = v6018;

    // 0x1812914ed: mov rbx, rdx
    rbx = v6018;

    // 0x1812914f4: shr rbx, cl
    rbx = v6033;

    // 0x181291501: mov rax, rbx
    rax = v6058;

    // 0x181291504: sub rax, r8
    rax = t113;

    // 0x181291507: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5222;

    // 0x18129150e: sub rax, rdx
    rax = t114;

    // 0x181291511: sub rax, r14
    rax = t115;

    // 0x181291514: sub rax, r11
    rax = v6085;

    // 0x181291521: add rcx, rax
    rcx = t116;

    // 0x181291524: add r8, qword ptr [rbp - 0xa0]
    r8 = t117;

    // 0x18129152b: add r8, rdx
    r8 = t118;

    // 0x18129152e: add r8, r11
    r8 = v6119;

    // 0x181291531: add r8, r14
    r8 = t119;

    // 0x18129153e: add rax, r8
    rax = t120;

    // 0x181291545: mov rdx, rsi
    rdx = v6002;

    // 0x181291548: add rax, rcx
    rax = v6145;

    // 0x18129154f: mov r15, qword ptr [rbp - 0x120]
    r15 = v3004;

    // 0x181291556: mov rax, r15
    rax = v6178;

    // 0x181291559: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2805;

    // 0x18129155d: sub rax, rsi
    rax = t121;

    // 0x181291560: imul rax, rdi
    rax = t122;

    // 0x181291564: mov r14, rdi
    r14 = v5871;

    // 0x181291567: mov r12, qword ptr [rbp - 0x18]
    r12 = v5205;

    // 0x18129156b: or r12, qword ptr [rbp - 0x78]
    r12 = v6198;

    // 0x18129156f: lea rcx, [rax + rsi]
    rcx = t123;

    // 0x181291573: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5820;

    // 0x181291577: sub rdi, rcx
    rdi = t124;

    // 0x18129157a: imul rdi, r12
    rdi = v6211;

    // 0x18129157e: mov r9, r12
    r9 = v6200;

    // 0x181291585: add rcx, rdi
    rcx = t125;

    // 0x181291588: add rdi, rax
    rdi = t126;

    // 0x18129158b: mov rax, rdx
    rax = v6157;

    // 0x18129158e: mov r12, rdx
    r12 = v6157;

    // 0x181291591: mov r8, qword ptr [rbp - 0x58]
    r8 = v5708;

    // 0x181291595: or rax, r8
    rax = v6256;

    // 0x18129159c: neg rdi
    rdi = t127;

    // 0x18129159f: imul rdi, rax
    rdi = v6276;

    // 0x1812915a3: add rdi, rcx
    rdi = t128;

    // 0x1812915af: mov edx, esi
    rdx = t129;

    // 0x1812915b1: and edx, ecx
    rdx = t130;

    // 0x1812915b3: lea eax, [rsi + 0x8c0]
    rax = t131;

    // 0x1812915b9: and eax, ecx
    rax = t132;

    // 0x1812915bb: mov rdi, rsi
    rdi = v6182;

    // 0x1812915be: shr rdi, 0x1d
    rdi = t133;

    // 0x1812915c2: mov r11d, edi
    r11 = t134;

    // 0x1812915c5: and r11d, ecx
    r11 = t135;

    // 0x1812915ca: adc edi, 0
    rdi = t136;

    // 0x1812915cd: and ecx, edi
    rcx = t137;

    // 0x1812915cf: shl rdi, 0x1d
    rdi = t138;

    // 0x1812915d3: or rax, rdi
    rax = t139;

    // 0x1812915d6: mov rdx, rsi
    rdx = v6182;

    // 0x1812915d9: shr rdx, 0x3a
    rdx = t140;

    // 0x1812915e0: adc dl, 0
    rdx = t141;

    // 0x1812915e3: mov rcx, rdx
    rcx = v6407;

    // 0x1812915f0: and rdx, rax
    rdx = t142;

    // 0x1812915f3: movzx eax, cl
    rax = t143;

    // 0x1812915f6: shl rax, 0x3a
    rax = t144;

    // 0x1812915fa: or rdx, rax
    rdx = t145;

    // 0x1812915fd: mov rax, qword ptr [rbp - 0x130]
    rax = v2978;

    // 0x181291604: sub rax, rdx
    rax = t146;

    // 0x181291607: mov cl, byte ptr [rbp - 3]
    rcx = t147;

    // 0x18129160a: or cl, byte ptr [rbp - 1]
    rcx = t148;

    // 0x181291615: or r10, r12
    r10 = v6254;

    // 0x18129161c: add r10, rdx
    r10 = v6437;

    // 0x181291629: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5174;

    // 0x181291630: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3030;

    // 0x181291637: sub rax, rcx
    rax = t149;

    // 0x181291644: add rdi, rax
    rdi = t150;

    // 0x181291647: imul rdi, r14
    rdi = t151;

    // 0x181291652: add rdi, rcx
    rdi = t152;

    // 0x181291655: mov rsi, r15
    rsi = v6178;

    // 0x181291658: sub rsi, rdi
    rsi = t153;

    // 0x18129165b: mov rax, r9
    rax = v6223;

    // 0x18129165e: imul rax, rsi
    rax = v6547;

    // 0x181291662: mov r11, qword ptr [rbp - 0x90]
    r11 = v3043;

    // 0x181291669: sub r11, rdi
    r11 = t154;

    // 0x18129166c: add rdi, rax
    rdi = t155;

    // 0x18129166f: sub r11, rax
    r11 = t156;

    // 0x181291672: sub rsi, rax
    rsi = t157;

    // 0x181291675: imul r11, r8
    r11 = v6579;

    // 0x181291679: add rdi, r11
    rdi = t158;

    // 0x18129167c: sub rsi, r11
    rsi = t159;

    // 0x18129168a: add rsi, rdi
    rsi = v6599;

    // 0x181291692: lea r11d, [r15 + rdi]
    r11 = t160;

    // 0x181291696: and r11d, 0x7fffffff
    r11 = t161;

    // 0x18129169d: mov rcx, r15
    rcx = v6178;

    // 0x1812916a0: shr r15, 0x1f
    r15 = t162;

    // 0x1812916a9: setb al
    rax = t163;

    // 0x1812916ac: add r15d, eax
    r15 = t164;

    // 0x1812916af: mov rdi, r15
    rdi = v6678;

    // 0x1812916b2: shl rdi, 0x1f
    rdi = t165;

    // 0x1812916b6: or r11, rdi
    r11 = t166;

    // 0x1812916b9: shr rcx, 0x3e
    rcx = t167;

    // 0x1812916c4: sete dil
    rdi = t168;

    // 0x1812916c8: and al, dil
    rax = t169;

    // 0x1812916cb: add al, cl
    rax = t170;

    // 0x1812916d7: and rdi, r11
    rdi = t171;

    // 0x1812916da: movzx eax, al
    rax = t172;

    // 0x1812916dd: shl rax, 0x3e
    rax = t173;

    // 0x1812916e1: or rdi, rax
    rdi = t174;

    // 0x1812916e4: add r13, rdi
    r13 = t175;

    // 0x1812916e7: imul r13, r14
    r13 = t176;

    // 0x1812916eb: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5880;

    // 0x1812916f2: lea rax, [r14 + r13]
    rax = t177;

    // 0x1812916f6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3017;

    // 0x1812916fa: sub rcx, rax
    rcx = t178;

    // 0x181291707: add rcx, r9
    rcx = t179;

    // 0x18129170a: mov r11, qword ptr [rbp - 0x88]
    r11 = v2991;

    // 0x181291711: sub r11, rax
    r11 = t180;

    // 0x181291721: add r11, rax
    r11 = t181;

    // 0x181291724: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6200;

    // 0x181291728: mov rax, rdx
    rax = v6823;

    // 0x18129172b: imul rax, rcx
    rax = v6788;

    // 0x18129172f: sub r11, rax
    r11 = t182;

    // 0x18129173c: add r15, r11
    r15 = t183;

    // 0x18129174c: sub rcx, rax
    rcx = t184;

    // 0x18129174f: add r13, r11
    r13 = t185;

    // 0x181291752: add r13, rax
    r13 = t186;

    // 0x181291755: imul r15, r8
    r15 = v6841;

    // 0x181291759: sub rcx, r15
    rcx = t187;

    // 0x18129175c: add r13, r15
    r13 = t188;

    // 0x181291763: add r13, rcx
    r13 = v6895;

    // 0x181291766: mov rax, qword ptr [rbp - 0xd8]
    rax = v5910;

    // 0x18129176d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5925;

    // 0x181291774: sub rax, rcx
    rax = t189;

    // 0x181291777: add r11, rcx
    r11 = t190;

    // 0x18129177a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5954;

    // 0x18129177e: imul rcx, rdx
    rcx = v6935;

    // 0x181291782: sub rax, rcx
    rax = t191;

    // 0x181291785: add r11, rcx
    r11 = t192;

    // 0x181291788: mov r9, qword ptr [rbp - 0x40]
    r9 = v6258;

    // 0x18129178c: imul rax, r9
    rax = v6941;

    // 0x181291790: add r11, rax
    r11 = t193;

    // 0x181291793: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5315;

    // 0x1812917a1: mov r12, qword ptr [rbp - 0x140]
    r12 = v3056;

    // 0x1812917a8: mov rax, r12
    rax = v6980;

    // 0x1812917ab: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4829;

    // 0x1812917b2: sub rax, r8
    rax = t194;

    // 0x1812917c6: mov r15, qword ptr [rbp - 0x128]
    r15 = v2673;

    // 0x1812917cd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6159;

    // 0x1812917d4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6288;

    // 0x1812917f2: setne cl
    rcx = t195;

    // 0x1812917f5: or cl, r14b
    rcx = t195;

    // 0x1812917f8: and cl, dl
    rcx = t196;

    // 0x1812917fd: or rcx, r9
    rcx = v6957;

    // 0x181291800: imul rax, rcx
    rax = v6986;

    // 0x181291804: add rax, r8
    rax = t197;

    // 0x18129180e: mov rax, qword ptr [rbp - 0x150]
    rax = v3069;

    // 0x181291815: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5854;

    // 0x18129181c: imul rax, rcx
    rax = v7136;

    // 0x18129182a: mov rax, qword ptr [rbp - 0x148]
    rax = v3082;

    // 0x181291831: sub rdi, rax
    rdi = t198;

    // 0x181291834: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6196;

    // 0x18129183b: imul rdi, rsi
    rdi = t199;

    // 0x18129183f: add rax, rdi
    rax = t200;

    // 0x181291842: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5837;

    // 0x181291846: sub rcx, rax
    rcx = t201;

    // 0x181291849: mov r8, qword ptr [rbp - 0x18]
    r8 = v6200;

    // 0x18129184d: imul rcx, r8
    rcx = v7193;

    // 0x181291851: add rax, rcx
    rax = t202;

    // 0x181291854: add rcx, rdi
    rcx = t203;

    // 0x181291857: neg rcx
    rcx = t204;

    // 0x18129185a: imul rcx, r9
    rcx = v7223;

    // 0x18129185e: add rcx, rax
    rcx = t205;

    // 0x181291868: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3095;

    // 0x18129186c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3593;

    // 0x181291873: sub rdx, rcx
    rdx = v7256;

    // 0x181291876: imul rdx, rsi
    rdx = t206;

    // 0x18129187a: mov eax, r12d
    rax = t207;

    // 0x18129187d: sub rax, rcx
    rax = v7271;

    // 0x181291880: sub rax, rdx
    rax = t208;

    // 0x181291883: imul rax, r8
    rax = v7281;

    // 0x181291887: add rax, rdx
    rax = t209;

    // 0x18129188a: add rcx, rax
    rcx = v7293;

    // 0x18129188d: neg rax
    rax = t210;

    // 0x181291890: imul rax, r9
    rax = v7309;

    // 0x181291894: add rax, rcx
    rax = t211;

    // 0x18129189e: mov rax, qword ptr [rbp - 0x48]
    rax = v5979;

    // 0x1812918a2: imul rax, r8
    rax = v7340;

    // 0x1812918a6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2792;

    // 0x1812918b3: mov rsi, rax
    rsi = v7342;

    // 0x1812918d0: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v6254;

    // 0x1812918db: add rcx, rax
    rcx = v7378;

    // 0x1812918f3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4892;

    // 0x1812918fa: add rcx, rdx
    rcx = t212;

    // 0x1812918fd: sub rax, rcx
    rax = t213;

    // 0x181291900: mov rsi, rcx
    rsi = v7422;

    // 0x18129190d: add rcx, rax
    rcx = t214;

    // 0x18129191a: add rax, rsi
    rax = t215;

    // 0x18129191d: imul rcx, r8
    rcx = v7442;

    // 0x181291921: add rax, rcx
    rax = t216;

    // 0x181291941: mov r10, qword ptr [rbp - 0x88]
    r10 = v2991;

    // 0x181291958: add rcx, rax
    rcx = v7509;

    // 0x18129196c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4513;

    // 0x181291973: imul rax, rcx
    rax = t217;

    // 0x181291981: imul rsi, rcx
    rsi = t218;

    // 0x18129198f: add rdx, rsi
    rdx = t219;

    // 0x181291992: imul rdx, qword ptr [rbp - 0x60]
    rdx = v7552;

    // 0x181291997: sub rsi, rdx
    rsi = t220;

    // 0x1812919a4: add rdi, rsi
    rdi = t221;

    // 0x1812919a7: imul rdi, qword ptr [rbp - 0xe0]
    rdi = t222;

    // 0x1812919af: sub rsi, rdi
    rsi = t223;

    // 0x1812919bc: add rcx, rsi
    rcx = t224;

    // 0x1812919bf: imul rcx, r8
    rcx = v7596;

    // 0x1812919c3: sub rsi, rcx
    rsi = t225;

    // 0x1812919d0: add r8, rsi
    r8 = t226;

    // 0x1812919d3: imul r8, qword ptr [rbp - 0x58]
    r8 = v7618;

    // 0x1812919d8: sub rsi, r8
    rsi = t227;

    // 0x1812919e5: add r9, rsi
    r9 = t228;

    // 0x1812919ec: add rax, r10
    rax = t229;

    // 0x1812919ef: add rax, rdx
    rax = t230;

    // 0x1812919f2: add rax, rdi
    rax = t231;

    // 0x1812919f5: add rax, rcx
    rax = t232;

    // 0x1812919f8: add rax, r8
    rax = t233;

    // 0x1812919fb: add rax, r9
    rax = v7684;

    // 0x181291a08: add rcx, rax
    rcx = t234;

    // 0x181291a0b: add rcx, qword ptr [rbp - 0x20]
    rcx = t235;

    // 0x181291a0f: mov r12, r15
    r12 = v7012;

    // 0x181291a19: pop rbp
    rbp = v2057;

    // 0x18040955b: mov rsp, r12
    rsp = v7718;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7027;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6483;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6630;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6907;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6963;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7113;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7148;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7235;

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
    rax = v7321;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800febd9: mov rsi, r8
    rsi = v7752;

    // 0x1800febdc: mov r12, rcx
    r12 = v7760;

    // 0x1800febe9: mov r8, rcx
    r8 = v7760;

    // 0x1800febec: imul r8, rax
    r8 = t236;

    // 0x1800febf0: mov r13, r8
    r13 = v7936;

    // 0x1800febf3: shr r13, 0x20
    r13 = t237;

    // 0x1800febf7: mov rcx, r8
    rcx = v7936;

    // 0x1800febfa: shr rcx, 0x3c
    rcx = t238;

    // 0x1800febfe: shr r13, cl
    r13 = t239;

    // 0x1800fec01: mov rdi, rdx
    rdi = v7762;

    // 0x1800fec04: xor r13, r8
    r13 = t240;

    // 0x1800fec07: imul r13, rax
    r13 = t241;

    // 0x1800fec0b: xor r13, r12
    r13 = t242;

    // 0x1800fec0e: mov rcx, rdx
    rcx = v7762;

    // 0x180292970: mov rax, rcx
    rax = v7985;

    // 0x180292973: neg rcx
    rcx = t243;

    // 0x180292980: mov dl, byte ptr [rax]
    rdx = t244;

    // 0x180292982: inc rax
    rax = t245;

    // 0x180292997: movabs r11, 0x8101010101010100
    r11 = 0x8101010101010100;

    // 0x1802929a4: mov r9, r8
    r9 = v8043;

    // 0x1802929a7: add rax, 8
    rax = t246;

    // 0x1802929ab: add r9, rdx
    r9 = 0xb4316f626471ff31;

    // 0x180292a0c: lea rax, [rax + rcx - 7]
    rax = t247;

    // 0x1800fec16: mov rbx, rax
    rbx = v8102;

    // 0x1800fec23: imul rax, r13
    rax = t248;

    // 0x1800fec31: xor rcx, rax
    rcx = t249;

    // 0x1800fec5e: imul rax, r13
    rax = t250;

    // 0x1800fec6c: xor rdx, rax
    rdx = t251;

    // 0x1800fec6f: add rdx, rbx
    rdx = t252;

    // 0x1800fec7c: imul rax, r13
    rax = t253;

    // 0x1800fec8a: xor r14, rax
    r14 = t254;

    // 0x1800fec8d: mov ecx, r14d
    rcx = t255;

    // 0x1800fec90: shr rdx, cl
    rdx = t256;

    // 0x1800fec9d: imul rax, r13
    rax = t257;

    // 0x1800fecab: xor r12, rcx
    r12 = t258;

    // 0x1800fecae: xor r12, rax
    r12 = t259;

    // 0x1800fecb1: imul r15, r13
    r15 = t260;

    // 0x1800fecbc: sub rax, r15
    rax = t261;

    // 0x1800fecbf: mov rcx, r12
    rcx = v8197;

    // 0x1800fecc2: mov r8, rsi
    r8 = v7928;

    // 0x1800fecc5: call rax
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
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
    *(uint8_t*)0x7fff001fee7f = t269;
    *(uint8_t*)0x7fff001fee7e = t270;
    *(uint8_t*)0x7fff001fee7d = t271;
    *(uint8_t*)0x7fff001fee7c = t272;
    *(uint8_t*)0x7fff001fee7b = t273;
    *(uint8_t*)0x7fff001fee7a = t274;
    *(uint8_t*)0x7fff001fee79 = t275;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001feebf = t283;
    *(uint8_t*)0x7fff001feebe = t284;
    *(uint8_t*)0x7fff001feebd = t285;
    *(uint8_t*)0x7fff001feebc = t286;
    *(uint8_t*)0x7fff001feebb = t287;
    *(uint8_t*)0x7fff001feeba = t288;
    *(uint8_t*)0x7fff001feeb9 = t289;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t290;
    *(uint8_t*)0x7fff001feec6 = t291;
    *(uint8_t*)0x7fff001feec5 = t292;
    *(uint8_t*)0x7fff001feec4 = t293;
    *(uint8_t*)0x7fff001feec3 = t294;
    *(uint8_t*)0x7fff001feec2 = t295;
    *(uint8_t*)0x7fff001feec1 = t296;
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
    *(uint8_t*)0x7fff001feee7 = t297;
    *(uint8_t*)0x7fff001feee6 = t298;
    *(uint8_t*)0x7fff001feee5 = t299;
    *(uint8_t*)0x7fff001feee4 = t300;
    *(uint8_t*)0x7fff001feee3 = t301;
    *(uint8_t*)0x7fff001feee2 = t302;
    *(uint8_t*)0x7fff001feee1 = t303;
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
    *(uint8_t*)0x7fff001feeff = t304;
    *(uint8_t*)0x7fff001feefe = t305;
    *(uint8_t*)0x7fff001feefd = t306;
    *(uint8_t*)0x7fff001feefc = t307;
    *(uint8_t*)0x7fff001feefb = t308;
    *(uint8_t*)0x7fff001feefa = t309;
    *(uint8_t*)0x7fff001feef9 = t310;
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
    *(uint8_t*)0x7fff001fef0f = t311;
    *(uint8_t*)0x7fff001fef0e = t312;
    *(uint8_t*)0x7fff001fef0d = t313;
    *(uint8_t*)0x7fff001fef0c = t314;
    *(uint8_t*)0x7fff001fef0b = t315;
    *(uint8_t*)0x7fff001fef0a = t316;
    *(uint8_t*)0x7fff001fef09 = t317;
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
    *(uint8_t*)0x7fff001fef37 = t318;
    *(uint8_t*)0x7fff001fef36 = t319;
    *(uint8_t*)0x7fff001fef35 = t320;
    *(uint8_t*)0x7fff001fef34 = t321;
    *(uint8_t*)0x7fff001fef33 = t322;
    *(uint8_t*)0x7fff001fef32 = t323;
    *(uint8_t*)0x7fff001fef31 = t324;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef7f = t332;
    *(uint8_t*)0x7fff001fef7e = t333;
    *(uint8_t*)0x7fff001fef7d = t334;
    *(uint8_t*)0x7fff001fef7c = t335;
    *(uint8_t*)0x7fff001fef7b = t336;
    *(uint8_t*)0x7fff001fef7a = t337;
    *(uint8_t*)0x7fff001fef79 = t338;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t339;
    *(uint8_t*)0x7fff001fefbe = t340;
    *(uint8_t*)0x7fff001fefbd = t341;
    *(uint8_t*)0x7fff001fefbc = t342;
    *(uint8_t*)0x7fff001fefbb = t343;
    *(uint8_t*)0x7fff001fefba = t344;
    *(uint8_t*)0x7fff001fefb9 = t345;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ca921: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811d98f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811d9905: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812909b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812909c8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xf4;
    *(uint8_t*)0x7fff001fed96 = 0x4f;
    *(uint8_t*)0x7fff001fed95 = 0xb7;
    *(uint8_t*)0x7fff001fed94 = 0x78;
    *(uint8_t*)0x7fff001fed93 = 0x85;
    *(uint8_t*)0x7fff001fed92 = 0x3c;
    *(uint8_t*)0x7fff001fed91 = 0x93;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1812909d4: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t346;
    *(uint8_t*)0x7fff001fedce = t347;
    *(uint8_t*)0x7fff001fedcd = t348;
    *(uint8_t*)0x7fff001fedcc = t349;
    *(uint8_t*)0x7fff001fedcb = t350;
    *(uint8_t*)0x7fff001fedca = t351;
    *(uint8_t*)0x7fff001fedc9 = t352;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1812909f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x99b66d7035497f53;

    // 0x1812909fa: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181290a0a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x99b66d7035497f54;

    // 0x181290a13: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2860;

    // 0x181290a2b: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xddc54c6698a54702;

    // 0x181290a32: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2894;

    // 0x181290a40: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xddc54c6698a54701;

    // 0x181290a77: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t353;
    *(uint8_t*)0x7fff001fed06 = t354;
    *(uint8_t*)0x7fff001fed05 = t355;
    *(uint8_t*)0x7fff001fed04 = t356;
    *(uint8_t*)0x7fff001fed03 = t357;
    *(uint8_t*)0x7fff001fed02 = t358;
    *(uint8_t*)0x7fff001fed01 = t359;
    *(uint64_t*)0x7fff001fed00 = v2978;

    // 0x181290a83: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v2991;

    // 0x181290a8f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t360;
    *(uint8_t*)0x7fff001fed16 = t361;
    *(uint8_t*)0x7fff001fed15 = t362;
    *(uint8_t*)0x7fff001fed14 = t363;
    *(uint8_t*)0x7fff001fed13 = t364;
    *(uint8_t*)0x7fff001fed12 = t365;
    *(uint8_t*)0x7fff001fed11 = t366;
    *(uint64_t*)0x7fff001fed10 = v3004;

    // 0x181290a9e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t367;
    *(uint8_t*)0x7fff001fedc6 = t368;
    *(uint8_t*)0x7fff001fedc5 = t369;
    *(uint8_t*)0x7fff001fedc4 = t370;
    *(uint8_t*)0x7fff001fedc3 = t371;
    *(uint8_t*)0x7fff001fedc2 = t372;
    *(uint8_t*)0x7fff001fedc1 = t373;
    *(uint64_t*)0x7fff001fedc0 = v3017;

    // 0x181290aaa: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t374;
    *(uint8_t*)0x7fff001fecfe = t375;
    *(uint8_t*)0x7fff001fecfd = t376;
    *(uint8_t*)0x7fff001fecfc = t377;
    *(uint8_t*)0x7fff001fecfb = t378;
    *(uint8_t*)0x7fff001fecfa = t379;
    *(uint8_t*)0x7fff001fecf9 = t380;
    *(uint64_t*)0x7fff001fecf8 = v3030;

    // 0x181290ab9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t381;
    *(uint8_t*)0x7fff001feda6 = t382;
    *(uint8_t*)0x7fff001feda5 = t383;
    *(uint8_t*)0x7fff001feda4 = t384;
    *(uint8_t*)0x7fff001feda3 = t385;
    *(uint8_t*)0x7fff001feda2 = t386;
    *(uint8_t*)0x7fff001feda1 = t387;
    *(uint64_t*)0x7fff001feda0 = v3043;

    // 0x181290ac8: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t388;
    *(uint8_t*)0x7fff001fecf6 = t389;
    *(uint8_t*)0x7fff001fecf5 = t390;
    *(uint8_t*)0x7fff001fecf4 = t391;
    *(uint8_t*)0x7fff001fecf3 = t392;
    *(uint8_t*)0x7fff001fecf2 = t393;
    *(uint8_t*)0x7fff001fecf1 = t394;
    *(uint64_t*)0x7fff001fecf0 = v3056;

    // 0x181290ad7: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3069;

    // 0x181290ae6: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t395;
    *(uint8_t*)0x7fff001fecee = t396;
    *(uint8_t*)0x7fff001feced = t397;
    *(uint8_t*)0x7fff001fecec = t398;
    *(uint8_t*)0x7fff001feceb = t399;
    *(uint8_t*)0x7fff001fecea = t400;
    *(uint8_t*)0x7fff001fece9 = t401;
    *(uint64_t*)0x7fff001fece8 = v3082;

    // 0x181290af5: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3095;

    // 0x181290b03: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001fed8f = t374;
    *(uint8_t*)0x7fff001fed8e = t375;
    *(uint8_t*)0x7fff001fed8d = t376;
    *(uint8_t*)0x7fff001fed8c = t377;
    *(uint8_t*)0x7fff001fed8b = t378;
    *(uint8_t*)0x7fff001fed8a = t379;
    *(uint8_t*)0x7fff001fed89 = t380;
    *(uint64_t*)0x7fff001fed88 = v3030;

    // 0x181290b3b: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001fed8f = t381;
    *(uint8_t*)0x7fff001fed8e = t382;
    *(uint8_t*)0x7fff001fed8d = t383;
    *(uint8_t*)0x7fff001fed8c = t384;
    *(uint8_t*)0x7fff001fed8b = t385;
    *(uint8_t*)0x7fff001fed8a = t386;
    *(uint8_t*)0x7fff001fed89 = t387;
    *(uint64_t*)0x7fff001fed88 = v3043;

    // 0x181290b73: mov qword ptr [r10 + r8], rbx
    *(uint64_t*)0x7fff001fed88 = v3069;

    // 0x181290bab: mov qword ptr [r10 + r8], rdx
    *(uint8_t*)0x7fff001fed8f = t395;
    *(uint8_t*)0x7fff001fed8e = t396;
    *(uint8_t*)0x7fff001fed8d = t397;
    *(uint8_t*)0x7fff001fed8c = t398;
    *(uint8_t*)0x7fff001fed8b = t399;
    *(uint8_t*)0x7fff001fed8a = t400;
    *(uint8_t*)0x7fff001fed89 = t401;
    *(uint64_t*)0x7fff001fed88 = v3082;

    // 0x181290be3: mov qword ptr [r10 + r8], r15
    *(uint8_t*)0x7fff001fed8f = t346;
    *(uint8_t*)0x7fff001fed8e = t347;
    *(uint8_t*)0x7fff001fed8d = t348;
    *(uint8_t*)0x7fff001fed8c = t349;
    *(uint8_t*)0x7fff001fed8b = t350;
    *(uint8_t*)0x7fff001fed8a = t351;
    *(uint8_t*)0x7fff001fed89 = t352;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x181290c1b: mov qword ptr [r10 + r8], r14
    *(uint8_t*)0x7fff001fed8f = t388;
    *(uint8_t*)0x7fff001fed8e = t389;
    *(uint8_t*)0x7fff001fed8d = t390;
    *(uint8_t*)0x7fff001fed8c = t391;
    *(uint8_t*)0x7fff001fed8b = t392;
    *(uint8_t*)0x7fff001fed8a = t393;
    *(uint8_t*)0x7fff001fed89 = t394;
    *(uint64_t*)0x7fff001fed88 = v3056;

    // 0x181290cca: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x48;
    *(uint8_t*)0x7fff001fed9e = 0xfe;
    *(uint8_t*)0x7fff001fed9d = 0xaa;
    *(uint8_t*)0x7fff001fed9c = 0xee;
    *(uint8_t*)0x7fff001fed9b = 0xe5;
    *(uint8_t*)0x7fff001fed9a = 0xf0;
    *(uint8_t*)0x7fff001fed99 = 0xa2;
    *(uint64_t*)0x7fff001fed98 = v3593;

    // 0x181290cdb: cmp r13, r11
    *(bytes<0>*)<sym> = 0xefbba3378781d55;

    // 0x181290cde: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x181290cee: cmp r13, r11
    *(bytes<0>*)<sym> = 0xefbba3378781d56;

    // 0x181290cf4: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3643;

    // 0x181290cf8: mov qword ptr [r10 + rax], rdi
    *(uint64_t*)0x7fff001fed88 = v3497;

    // 0x181290d1c: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x181290d82: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3814;

    // 0x181290db0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3874;

    // 0x181290dde: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3934;

    // 0x181290e0c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3994;

    // 0x181290e37: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4052;

    // 0x181290f73: mov qword ptr [rsi + r8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x4b;
    *(uint8_t*)0x7fff001fed8e = 0xa0;
    *(uint8_t*)0x7fff001fed8d = 0xda;
    *(uint8_t*)0x7fff001fed8c = 0xa;
    *(uint8_t*)0x7fff001fed8b = 0xa2;
    *(uint8_t*)0x7fff001fed8a = 0x8b;
    *(uint8_t*)0x7fff001fed89 = 0x58;
    *(uint64_t*)0x7fff001fed88 = v4356;

    // 0x181290f8d: cmp r15, rax
    *(bytes<0>*)<sym> = t402;

    // 0x181290fbf: and r8d, r11d
    *(bytes<0>*)<sym> = t403;

    // 0x181290fc5: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t404;
    *(uint8_t*)0x7fff001fed1e = t405;
    *(uint8_t*)0x7fff001fed1d = t406;
    *(uint8_t*)0x7fff001fed1c = t407;
    *(uint8_t*)0x7fff001fed1b = t408;
    *(uint8_t*)0x7fff001fed1a = t409;
    *(uint8_t*)0x7fff001fed19 = t410;
    *(uint64_t*)0x7fff001fed18 = v4513;

    // 0x18129109d: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xa4;

    // 0x1812910ad: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4781;

    // 0x1812910ff: and r13d, r8d
    *(bytes<0>*)<sym> = t411;

    // 0x18129110c: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t412;
    *(uint8_t*)0x7fff001fed26 = t413;
    *(uint8_t*)0x7fff001fed25 = t414;
    *(uint8_t*)0x7fff001fed24 = t415;
    *(uint8_t*)0x7fff001fed23 = t416;
    *(uint8_t*)0x7fff001fed22 = t417;
    *(uint8_t*)0x7fff001fed21 = t418;
    *(uint64_t*)0x7fff001fed20 = v4892;

    // 0x18129112d: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t419;
    *(uint8_t*)0x7fff001fed56 = t420;
    *(uint8_t*)0x7fff001fed55 = t421;
    *(uint8_t*)0x7fff001fed54 = t422;
    *(uint8_t*)0x7fff001fed53 = t423;
    *(uint8_t*)0x7fff001fed52 = t424;
    *(uint8_t*)0x7fff001fed51 = t425;
    *(uint64_t*)0x7fff001fed50 = v4874;

    // 0x1812911c7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x3d;
    *(uint8_t*)0x7fff001fed36 = 0x66;
    *(uint8_t*)0x7fff001fed35 = 0xc1;
    *(uint8_t*)0x7fff001fed34 = 0x25;
    *(uint8_t*)0x7fff001fed33 = 0x78;
    *(uint8_t*)0x7fff001fed32 = 0x12;
    *(uint8_t*)0x7fff001fed31 = 0xba;
    *(uint64_t*)0x7fff001fed30 = v5112;

    // 0x1812911e8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xd;
    *(uint8_t*)0x7fff001fed3e = 0x65;
    *(uint8_t*)0x7fff001fed3d = 0xaa;
    *(uint8_t*)0x7fff001fed3c = 0x56;
    *(uint8_t*)0x7fff001fed3b = 0x8a;
    *(uint8_t*)0x7fff001fed3a = 0x82;
    *(uint8_t*)0x7fff001fed39 = 0x5;
    *(uint64_t*)0x7fff001fed38 = v5152;

    // 0x181291212: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5205;

    // 0x181291239: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x4b;
    *(uint8_t*)0x7fff001fed4e = 0xa0;
    *(uint8_t*)0x7fff001fed4d = 0xda;
    *(uint8_t*)0x7fff001fed4c = 0xa;
    *(uint8_t*)0x7fff001fed4b = 0xa2;
    *(uint8_t*)0x7fff001fed4a = 0x8b;
    *(uint8_t*)0x7fff001fed49 = 0x58;
    *(uint64_t*)0x7fff001fed48 = v4829;

    // 0x18129126f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xd8;
    *(uint8_t*)0x7fff001fed46 = 0x8e;
    *(uint8_t*)0x7fff001fed45 = 0x65;
    *(uint8_t*)0x7fff001fed44 = 0x56;
    *(uint8_t*)0x7fff001fed43 = 0x73;
    *(uint8_t*)0x7fff001fed42 = 0x99;
    *(uint8_t*)0x7fff001fed41 = 0x5a;
    *(uint64_t*)0x7fff001fed40 = v5315;

    // 0x181291287: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5339;

    // 0x1812912ba: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x6b;
    *(uint8_t*)0x7fff001fed2e = 0x57;
    *(uint8_t*)0x7fff001fed2d = 0x12;
    *(uint8_t*)0x7fff001fed2c = 0xf;
    *(uint8_t*)0x7fff001fed2b = 0x9d;
    *(uint8_t*)0x7fff001fed2a = 0xd0;
    *(uint8_t*)0x7fff001fed29 = 0xf;
    *(uint64_t*)0x7fff001fed28 = v5410;

    // 0x1812912c7: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t426;
    *(uint8_t*)0x7fff001fed76 = t427;
    *(uint8_t*)0x7fff001fed75 = t428;
    *(uint8_t*)0x7fff001fed74 = t429;
    *(uint8_t*)0x7fff001fed73 = t430;
    *(uint8_t*)0x7fff001fed72 = t431;
    *(uint8_t*)0x7fff001fed71 = t432;
    *(uint64_t*)0x7fff001fed70 = v5222;

    // 0x1812913a7: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0xfd;
    *(uint8_t*)0x7fff001fede6 = 0x14;
    *(uint8_t*)0x7fff001fede5 = 0xc9;
    *(uint8_t*)0x7fff001fede4 = 0xca;
    *(uint8_t*)0x7fff001fede3 = 0x84;
    *(uint8_t*)0x7fff001fede2 = 0xa1;
    *(uint8_t*)0x7fff001fede1 = 0x8f;
    *(uint64_t*)0x7fff001fede0 = v5174;

    // 0x1812913b1: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5708;

    // 0x1812913ff: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6323c8389d3cde5b;

    // 0x181291414: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5820;

    // 0x18129142a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x4b;
    *(uint8_t*)0x7fff001fedfe = 0xa0;
    *(uint8_t*)0x7fff001fedfd = 0xda;
    *(uint8_t*)0x7fff001fedfc = 0xa;
    *(uint8_t*)0x7fff001fedfb = 0xa2;
    *(uint8_t*)0x7fff001fedfa = 0x8b;
    *(uint8_t*)0x7fff001fedf9 = 0x58;
    *(uint64_t*)0x7fff001fedf8 = v5837;

    // 0x181291440: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x4b;
    *(uint8_t*)0x7fff001fee06 = 0xa0;
    *(uint8_t*)0x7fff001fee05 = 0xda;
    *(uint8_t*)0x7fff001fee04 = 0xa;
    *(uint8_t*)0x7fff001fee03 = 0xa2;
    *(uint8_t*)0x7fff001fee02 = 0x8b;
    *(uint8_t*)0x7fff001fee01 = 0x58;
    *(uint64_t*)0x7fff001fee00 = v5854;

    // 0x18129145c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xae;
    *(uint8_t*)0x7fff001fed6e = 0xa0;
    *(uint8_t*)0x7fff001fed6d = 0x56;
    *(uint8_t*)0x7fff001fed6c = 0x9a;
    *(uint8_t*)0x7fff001fed6b = 0x7d;
    *(uint8_t*)0x7fff001fed6a = 0x5;
    *(uint8_t*)0x7fff001fed69 = 0x2f;
    *(uint64_t*)0x7fff001fed68 = v5880;

    // 0x18129147b: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t433;
    *(uint8_t*)0x7fff001fed5e = t434;
    *(uint8_t*)0x7fff001fed5d = t435;
    *(uint8_t*)0x7fff001fed5c = t436;
    *(uint8_t*)0x7fff001fed5b = t437;
    *(uint8_t*)0x7fff001fed5a = t438;
    *(uint8_t*)0x7fff001fed59 = t439;
    *(uint64_t*)0x7fff001fed58 = v5910;

    // 0x181291489: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t440;
    *(uint8_t*)0x7fff001fed66 = t441;
    *(uint8_t*)0x7fff001fed65 = t442;
    *(uint8_t*)0x7fff001fed64 = t443;
    *(uint8_t*)0x7fff001fed63 = t444;
    *(uint8_t*)0x7fff001fed62 = t445;
    *(uint8_t*)0x7fff001fed61 = t446;
    *(uint64_t*)0x7fff001fed60 = v5925;

    // 0x1812914a8: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t447;
    *(uint8_t*)0x7fff001fee0e = t448;
    *(uint8_t*)0x7fff001fee0d = t449;
    *(uint8_t*)0x7fff001fee0c = t450;
    *(uint8_t*)0x7fff001fee0b = t451;
    *(uint8_t*)0x7fff001fee0a = t452;
    *(uint8_t*)0x7fff001fee09 = t453;
    *(uint64_t*)0x7fff001fee08 = v5954;

    // 0x1812914c8: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xe4;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0x69;
    *(uint8_t*)0x7fff001fedeb = 0x64;
    *(uint8_t*)0x7fff001fedea = 0xab;
    *(uint8_t*)0x7fff001fede9 = 0x6f;
    *(uint64_t*)0x7fff001fede8 = v5979;

    // 0x18129154b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t454;
    *(uint8_t*)0x7fff001fee16 = t455;
    *(uint8_t*)0x7fff001fee15 = t456;
    *(uint8_t*)0x7fff001fee14 = t457;
    *(uint8_t*)0x7fff001fee13 = t458;
    *(uint8_t*)0x7fff001fee12 = t459;
    *(uint8_t*)0x7fff001fee11 = t460;
    *(uint64_t*)0x7fff001fee10 = v6159;

    // 0x181291581: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6200;

    // 0x181291598: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6258;

    // 0x1812915a6: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
    *(uint64_t*)0x7fff001fee20 = v6288;

    // 0x1812915af: mov edx, esi
    *(bytes<0>*)<sym> = t468;

    // 0x1812915b1: and edx, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x1812915b3: lea eax, [rsi + 0x8c0]
    *(bytes<0>*)<sym> = t470;

    // 0x1812915b9: and eax, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x1812915c2: mov r11d, edi
    *(bytes<0>*)<sym> = t472;

    // 0x1812915c5: and r11d, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x1812915c8: cmp eax, edx
    *(bytes<0>*)<sym> = t474;

    // 0x1812915ca: adc edi, 0
    *(bytes<0>*)<sym> = t475;

    // 0x1812915cd: and ecx, edi
    *(bytes<0>*)<sym> = t476;

    // 0x1812915dd: cmp ecx, r11d
    *(bytes<0>*)<sym> = t477;

    // 0x1812915f3: movzx eax, cl
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x18129164b: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t480;
    *(uint8_t*)0x7fff001fed86 = t481;
    *(uint8_t*)0x7fff001fed85 = t482;
    *(uint8_t*)0x7fff001fed84 = t483;
    *(uint8_t*)0x7fff001fed83 = t484;
    *(uint8_t*)0x7fff001fed82 = t485;
    *(uint8_t*)0x7fff001fed81 = t486;
    *(uint64_t*)0x7fff001fed80 = v6196;

    // 0x181291683: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6254;

    // 0x181291692: lea r11d, [r15 + rdi]
    *(bytes<0>*)<sym> = t487;

    // 0x181291696: and r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t488;

    // 0x1812916a6: cmp r11d, edi
    *(bytes<0>*)<sym> = t489;

    // 0x1812916ac: add r15d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x1812916bd: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = t491;

    // 0x1812916da: movzx eax, al
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x1812917d1: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t494;
    *(uint8_t*)0x7fff001fee46 = t495;
    *(uint8_t*)0x7fff001fee45 = t496;
    *(uint8_t*)0x7fff001fee44 = t497;
    *(uint8_t*)0x7fff001fee43 = t498;
    *(uint8_t*)0x7fff001fee42 = t499;
    *(uint8_t*)0x7fff001fee41 = t500;
    *(uint64_t*)0x7fff001fee40 = v7014;

    // 0x1812917d8: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
    *(uint64_t*)0x7fff001fee48 = v7027;

    // 0x1812917dc: mov qword ptr [r15 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t508;
    *(uint8_t*)0x7fff001fee7e = t509;
    *(uint8_t*)0x7fff001fee7d = t510;
    *(uint8_t*)0x7fff001fee7c = t511;
    *(uint8_t*)0x7fff001fee7b = t512;
    *(uint8_t*)0x7fff001fee7a = t513;
    *(uint8_t*)0x7fff001fee79 = t514;
    *(uint64_t*)0x7fff001fee78 = v6483;

    // 0x1812917e0: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t515;
    *(uint8_t*)0x7fff001feebe = t516;
    *(uint8_t*)0x7fff001feebd = t517;
    *(uint8_t*)0x7fff001feebc = t518;
    *(uint8_t*)0x7fff001feebb = t519;
    *(uint8_t*)0x7fff001feeba = t520;
    *(uint8_t*)0x7fff001feeb9 = t521;
    *(uint64_t*)0x7fff001feeb8 = v6630;

    // 0x1812917e4: mov qword ptr [r15 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t522;
    *(uint8_t*)0x7fff001feec6 = t523;
    *(uint8_t*)0x7fff001feec5 = t524;
    *(uint8_t*)0x7fff001feec4 = t525;
    *(uint8_t*)0x7fff001feec3 = t526;
    *(uint8_t*)0x7fff001feec2 = t527;
    *(uint8_t*)0x7fff001feec1 = t528;
    *(uint64_t*)0x7fff001feec0 = v6907;

    // 0x1812917eb: mov qword ptr [r15 + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t529;
    *(uint8_t*)0x7fff001feefe = t530;
    *(uint8_t*)0x7fff001feefd = t531;
    *(uint8_t*)0x7fff001feefc = t532;
    *(uint8_t*)0x7fff001feefb = t533;
    *(uint8_t*)0x7fff001feefa = t534;
    *(uint8_t*)0x7fff001feef9 = t535;
    *(uint64_t*)0x7fff001feef8 = v6963;

    // 0x181291807: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t536;
    *(uint8_t*)0x7fff001fef36 = t537;
    *(uint8_t*)0x7fff001fef35 = t538;
    *(uint8_t*)0x7fff001fef34 = t539;
    *(uint8_t*)0x7fff001fef33 = t540;
    *(uint8_t*)0x7fff001fef32 = t541;
    *(uint8_t*)0x7fff001fef31 = t542;
    *(uint64_t*)0x7fff001fef30 = v7113;

    // 0x181291823: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7148;

    // 0x181291861: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t543;
    *(uint8_t*)0x7fff001fef66 = t544;
    *(uint8_t*)0x7fff001fef65 = t545;
    *(uint8_t*)0x7fff001fef64 = t546;
    *(uint8_t*)0x7fff001fef63 = t547;
    *(uint8_t*)0x7fff001fef62 = t548;
    *(uint8_t*)0x7fff001fef61 = t549;
    *(uint64_t*)0x7fff001fef60 = v7235;

    // 0x18129187a: mov eax, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x181291897: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t551;
    *(uint8_t*)0x7fff001fefb6 = t552;
    *(uint8_t*)0x7fff001fefb5 = t553;
    *(uint8_t*)0x7fff001fefb4 = t554;
    *(uint8_t*)0x7fff001fefb3 = t555;
    *(uint8_t*)0x7fff001fefb2 = t556;
    *(uint8_t*)0x7fff001fefb1 = t557;
    *(uint64_t*)0x7fff001fefb0 = v7321;

    // 0x1812918de: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7392;

    // 0x181291924: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t558;
    *(uint8_t*)0x7fff001fefe6 = t559;
    *(uint8_t*)0x7fff001fefe5 = t560;
    *(uint8_t*)0x7fff001fefe4 = t561;
    *(uint8_t*)0x7fff001fefe3 = t562;
    *(uint8_t*)0x7fff001fefe2 = t563;
    *(uint8_t*)0x7fff001fefe1 = t564;
    *(uint64_t*)0x7fff001fefe0 = v7464;

    // 0x18129195b: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7517;

    // 0x18040955e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x95;
    *(uint64_t*)0x7fff001fee38 = 0x180409563;

    // 0x18040956b: call 0x1800febc9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x180409570;

    // 0x1800febc9: push r15
    *(uint8_t*)0x7fff001feff7 = t565;
    *(uint8_t*)0x7fff001feff6 = t566;
    *(uint8_t*)0x7fff001feff5 = t567;
    *(uint8_t*)0x7fff001feff4 = t568;
    *(uint8_t*)0x7fff001feff3 = t569;
    *(uint8_t*)0x7fff001feff2 = t570;
    *(uint8_t*)0x7fff001feff1 = t571;
    *(uint64_t*)0x7fff001feff0 = v7768;

    // 0x1800febcb: push r14
    *(uint8_t*)0x7fff001fefef = t572;
    *(uint8_t*)0x7fff001fefee = t573;
    *(uint8_t*)0x7fff001fefed = t574;
    *(uint8_t*)0x7fff001fefec = t575;
    *(uint8_t*)0x7fff001fefeb = t576;
    *(uint8_t*)0x7fff001fefea = t577;
    *(uint8_t*)0x7fff001fefe9 = t578;
    *(uint64_t*)0x7fff001fefe8 = v7772;

    // 0x1800febcd: push r13
    *(uint8_t*)0x7fff001fefe7 = t579;
    *(uint8_t*)0x7fff001fefe6 = t580;
    *(uint8_t*)0x7fff001fefe5 = t581;
    *(uint8_t*)0x7fff001fefe4 = t582;
    *(uint8_t*)0x7fff001fefe3 = t583;
    *(uint8_t*)0x7fff001fefe2 = t584;
    *(uint8_t*)0x7fff001fefe1 = t585;
    *(uint64_t*)0x7fff001fefe0 = v7792;

    // 0x1800febcf: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7782;

    // 0x1800febd1: push rsi
    *(uint8_t*)0x7fff001fefd7 = t586;
    *(uint8_t*)0x7fff001fefd6 = t587;
    *(uint8_t*)0x7fff001fefd5 = t588;
    *(uint8_t*)0x7fff001fefd4 = t589;
    *(uint8_t*)0x7fff001fefd3 = t590;
    *(uint8_t*)0x7fff001fefd2 = t591;
    *(uint8_t*)0x7fff001fefd1 = t592;
    *(uint64_t*)0x7fff001fefd0 = v7788;

    // 0x1800febd2: push rdi
    *(uint8_t*)0x7fff001fefcf = t593;
    *(uint8_t*)0x7fff001fefce = t594;
    *(uint8_t*)0x7fff001fefcd = t595;
    *(uint8_t*)0x7fff001fefcc = t596;
    *(uint8_t*)0x7fff001fefcb = t597;
    *(uint8_t*)0x7fff001fefca = t598;
    *(uint8_t*)0x7fff001fefc9 = t599;
    *(uint64_t*)0x7fff001fefc8 = v7746;

    // 0x1800febd3: push rbp
    *(uint8_t*)0x7fff001fefc7 = t600;
    *(uint8_t*)0x7fff001fefc6 = t601;
    *(uint8_t*)0x7fff001fefc5 = t602;
    *(uint8_t*)0x7fff001fefc4 = t603;
    *(uint8_t*)0x7fff001fefc3 = t604;
    *(uint8_t*)0x7fff001fefc2 = t605;
    *(uint8_t*)0x7fff001fefc1 = t606;
    *(uint64_t*)0x7fff001fefc0 = v7802;

    // 0x1800febd4: push rbx
    *(uint8_t*)0x7fff001fefbf = t607;
    *(uint8_t*)0x7fff001fefbe = t608;
    *(uint8_t*)0x7fff001fefbd = t609;
    *(uint8_t*)0x7fff001fefbc = t610;
    *(uint8_t*)0x7fff001fefbb = t611;
    *(uint8_t*)0x7fff001fefba = t612;
    *(uint8_t*)0x7fff001fefb9 = t613;
    *(uint64_t*)0x7fff001fefb8 = v7780;

    // 0x180292976: test rax, 7
    *(bytes<0>*)<sym> = t614;

    // 0x180292985: test dl, dl
    *(bytes<0>*)<sym> = 0x30;

    // 0x180292989: test al, 7
    *(bytes<0>*)<sym> = t615;

    // 0x1802929bd: test dl, dl
    *(bytes<0>*)<sym> = 0x32;

    // 0x1802929c1: test dh, dh
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800fec34: cmp rbx, rcx
    *(bytes<0>*)<sym> = t616;

    // 0x1800fec8d: mov ecx, r14d
    *(bytes<0>*)<sym> = t617;

    // 0x1800fecc5: call rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0xf;
    *(uint8_t*)0x7fff001fef49 = 0xec;
    *(uint64_t*)0x7fff001fef48 = 0x1800fecc7;

    // 0x8d8e31ec8afb53ed: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t618;
    *(uint8_t*)0x8d8e31ec8afb53ed = t618;

    // 0x8d8e31ec8afb53ef: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t619;
    *(uint8_t*)0x8d8e31ec8afb53ed = t619;

    // 0x8d8e31ec8afb53f1: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t620;
    *(uint8_t*)0x8d8e31ec8afb53ed = t620;

    // 0x8d8e31ec8afb53f3: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t621;
    *(uint8_t*)0x8d8e31ec8afb53ed = t621;

    // 0x8d8e31ec8afb53f5: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t622;
    *(uint8_t*)0x8d8e31ec8afb53ed = t622;

    // 0x8d8e31ec8afb53f7: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t623;
    *(uint8_t*)0x8d8e31ec8afb53ed = t623;

    // 0x8d8e31ec8afb53f9: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t624;
    *(uint8_t*)0x8d8e31ec8afb53ed = t624;

    // 0x8d8e31ec8afb53fb: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t625;
    *(uint8_t*)0x8d8e31ec8afb53ed = t625;

    // 0x8d8e31ec8afb53fd: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t626;
    *(uint8_t*)0x8d8e31ec8afb53ed = t626;

    // 0x8d8e31ec8afb53ff: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t627;
    *(uint8_t*)0x8d8e31ec8afb53ed = t627;

    // 0x8d8e31ec8afb5401: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t628;
    *(uint8_t*)0x8d8e31ec8afb53ed = t628;

    // 0x8d8e31ec8afb5403: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t629;
    *(uint8_t*)0x8d8e31ec8afb53ed = t629;

    // 0x8d8e31ec8afb5405: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t630;
    *(uint8_t*)0x8d8e31ec8afb53ed = t630;

    // 0x8d8e31ec8afb5407: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t631;
    *(uint8_t*)0x8d8e31ec8afb53ed = t631;

    // 0x8d8e31ec8afb5409: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t632;
    *(uint8_t*)0x8d8e31ec8afb53ed = t632;

    // 0x8d8e31ec8afb540b: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t633;
    *(uint8_t*)0x8d8e31ec8afb53ed = t633;

    // 0x8d8e31ec8afb540d: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t634;
    *(uint8_t*)0x8d8e31ec8afb53ed = t634;

    // 0x8d8e31ec8afb540f: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t635;
    *(uint8_t*)0x8d8e31ec8afb53ed = t635;

    // 0x8d8e31ec8afb5411: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t636;
    *(uint8_t*)0x8d8e31ec8afb53ed = t636;

    // 0x8d8e31ec8afb5413: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t637;
    *(uint8_t*)0x8d8e31ec8afb53ed = t637;

    // 0x8d8e31ec8afb5415: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t638;
    *(uint8_t*)0x8d8e31ec8afb53ed = t638;

    // 0x8d8e31ec8afb5417: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t639;
    *(uint8_t*)0x8d8e31ec8afb53ed = t639;

    // 0x8d8e31ec8afb5419: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t640;
    *(uint8_t*)0x8d8e31ec8afb53ed = t640;

    // 0x8d8e31ec8afb541b: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t641;
    *(uint8_t*)0x8d8e31ec8afb53ed = t641;

    // 0x8d8e31ec8afb541d: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t642;
    *(uint8_t*)0x8d8e31ec8afb53ed = t642;

    // 0x8d8e31ec8afb541f: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t643;
    *(uint8_t*)0x8d8e31ec8afb53ed = t643;

    // 0x8d8e31ec8afb5421: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t644;
    *(uint8_t*)0x8d8e31ec8afb53ed = t644;

    // 0x8d8e31ec8afb5423: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t645;
    *(uint8_t*)0x8d8e31ec8afb53ed = t645;

    // 0x8d8e31ec8afb5425: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t646;
    *(uint8_t*)0x8d8e31ec8afb53ed = t646;

    // 0x8d8e31ec8afb5427: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t647;
    *(uint8_t*)0x8d8e31ec8afb53ed = t647;

    // 0x8d8e31ec8afb5429: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t648;
    *(uint8_t*)0x8d8e31ec8afb53ed = t648;

    // 0x8d8e31ec8afb542b: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t649;
    *(uint8_t*)0x8d8e31ec8afb53ed = t649;

    // 0x8d8e31ec8afb542d: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t650;
    *(uint8_t*)0x8d8e31ec8afb53ed = t650;

    // 0x8d8e31ec8afb542f: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t651;
    *(uint8_t*)0x8d8e31ec8afb53ed = t651;

    // 0x8d8e31ec8afb5431: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t652;
    *(uint8_t*)0x8d8e31ec8afb53ed = t652;

    // 0x8d8e31ec8afb5433: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t653;
    *(uint8_t*)0x8d8e31ec8afb53ed = t653;

    // 0x8d8e31ec8afb5435: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t654;
    *(uint8_t*)0x8d8e31ec8afb53ed = t654;

    // 0x8d8e31ec8afb5437: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t655;
    *(uint8_t*)0x8d8e31ec8afb53ed = t655;

    // 0x8d8e31ec8afb5439: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t656;
    *(uint8_t*)0x8d8e31ec8afb53ed = t656;

    // 0x8d8e31ec8afb543b: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t657;
    *(uint8_t*)0x8d8e31ec8afb53ed = t657;

    // 0x8d8e31ec8afb543d: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t658;
    *(uint8_t*)0x8d8e31ec8afb53ed = t658;

    // 0x8d8e31ec8afb543f: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t659;
    *(uint8_t*)0x8d8e31ec8afb53ed = t659;

    // 0x8d8e31ec8afb5441: add byte ptr [rax], al
    *(uint8_t*)0x8d8e31ec8afb53ed = t660;
    *(uint8_t*)0x8d8e31ec8afb53ed = t660;
```
