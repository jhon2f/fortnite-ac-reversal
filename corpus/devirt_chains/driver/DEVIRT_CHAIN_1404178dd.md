# Devirtualized pseudocode — chain driver_1404178dd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404178dd` |
| seed | `0xb3629137a8b7b4e0` |
| insns_emulated | `4000` |
| expected_insns | `802` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590ce50` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 762 |
| raw mem_writes | 7310 |
| stmts after lifting | 8072 |
| constant-only writes before fold | 7251 |
| constant-only writes after fold  | 7251 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6744 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590ce52
```

## CSE common sub-expressions

```
    t1 = (v3856 + v3837)
    t2 = (v3976 ^ v3974)
    t3 = (v3978 * v3974)
    t4 = (v3989 >> 0x3c)
    t5 = (v3998 >> 0x20)
    t6 = (v4000 >> (zext<64>(extract<7:0>(v3991)) & 0x3f))
    t7 = (v4007 ^ v3985)
    t8 = (v4034 * v3974)
    t9 = (v4047 ^ v4045)
   t10 = (v4049 * v4045)
   t11 = (v4060 >> 0x3c)
   t12 = (v4069 >> 0x20)
   t13 = (v4071 >> (zext<64>(extract<7:0>(v4062)) & 0x3f))
   t14 = (v4078 ^ v4056)
   t15 = (v4085 * v4045)
   t16 = (v4041 ^ v4092)
   t17 = (v4105 ^ v4103)
   t18 = (v4107 * v4103)
   t19 = (v4118 >> 0x3c)
   t20 = (v4127 >> 0x20)
   t21 = (v4129 >> (zext<64>(extract<7:0>(v4120)) & 0x3f))
   t22 = (v4143 ^ v4096)
   t23 = (v4136 ^ v4114)
   t24 = (v4152 * v4103)
   t25 = (v4159 ^ v4092)
   t26 = (v4170 ^ v4163)
   t27 = (v4172 | v4145)
   t28 = concat(extract<63:8>(v4223), ((v4228 == 1) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v4223), (((v4228 == 1) ? 0x1 : 0x0) & 0x1))
   t30 = (v4254 ^ v4239)
   t31 = (v4256 * v4239)
   t32 = (v4267 >> 0x3c)
   t33 = (v4276 >> 0x20)
   t34 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
   t35 = (v4285 ^ v4263)
   t36 = (v4292 * v4239)
   t37 = (v4299 ^ v4092)
   t38 = concat(0x0, ((v4325 == 1) ? 0x1 : 0x0))
   t39 = (v4333 ^ v4331)
   t40 = (v4335 * v4331)
   t41 = (v4346 >> 0x3c)
   t42 = (v4355 >> 0x20)
   t43 = (v4357 >> (zext<64>(extract<7:0>(v4348)) & 0x3f))
   t44 = zext<?>(v4372)
   t45 = zext<?>(v4375)
   t46 = (v4364 ^ v4342)
   t47 = (v4394 * v4331)
   t48 = (v4401 ^ v4092)
   t49 = (v4431 - v4423)
   t50 = (v4441 + v4433)
   t51 = (v4443 * v4376)
   t52 = (v4482 ^ v4480)
   t53 = (v4484 * v4480)
   t54 = (v4495 >> 0x3c)
   t55 = (v4504 >> 0x20)
   t56 = (v4506 >> (zext<64>(extract<7:0>(v4497)) & 0x3f))
   t57 = (v4451 + v4423)
   t58 = (v4513 ^ v4491)
   t59 = (v4528 * v4480)
   t60 = (v4541 ^ v4539)
   t61 = (v4543 * v4539)
   t62 = (v4554 >> 0x3c)
   t63 = (v4563 >> 0x20)
   t64 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t65 = (v4572 ^ v4550)
   t66 = (v4579 * v4539)
   t67 = (v4535 ^ v4586)
   t68 = (v4597 ^ v4590)
   t69 = (v4608 ^ v4606)
   t70 = (v4610 * v4606)
   t71 = (v4621 >> 0x3c)
   t72 = (v4630 >> 0x20)
   t73 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
   t74 = (v4639 ^ v4617)
   t75 = (v4646 * v4606)
   t76 = (v4653 ^ v4586)
   t77 = (v4666 ^ v4664)
   t78 = (v4668 * v4664)
   t79 = (v4679 >> 0x3c)
   t80 = (v4688 >> 0x20)
   t81 = (v4690 >> (zext<64>(extract<7:0>(v4681)) & 0x3f))
   t82 = (v4704 ^ v4657)
   t83 = (v4706 | v4599)
   t84 = (v4697 ^ v4675)
   t85 = (v4720 * v4664)
   t86 = (v4727 ^ v4586)
   t87 = (v4738 ^ v4731)
   t88 = (v4756 - v4520)
   t89 = (v4740 | v4713)
   t90 = concat(0x0, ((v4795 == 1) ? 0x1 : 0x0))
   t91 = (v4801 ^ v4799)
   t92 = (v4803 * v4799)
   t93 = (v4814 >> 0x3c)
   t94 = (v4823 >> 0x20)
   t95 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
   t96 = zext<?>(v4936)
   t97 = (v4832 ^ v4810)
   t98 = (v4955 * v4799)
   t99 = (v4962 ^ v4586)
  t100 = (v4984 - v4520)
  t101 = (v4986 - v4779)
  t102 = (v5042 + v4994)
  t103 = (v5044 * v4937)
  t104 = (v4779 + v5282)
  t105 = (v5297 + v4520)
  t106 = (v5307 - v5299)
  t107 = (v5428 - v4520)
  t108 = (v5430 - v4779)
  t109 = (v5438 - v5282)
  t110 = (v5446 - v5330)
  t111 = (v5462 + v5454)
  t112 = (v5299 + v5472)
  t113 = (v5474 + v5330)
  t114 = (v5490 + v5482)
  t115 = zext<?>(v5525)
  t116 = zext<?>(v5528)
  t117 = zext<?>(v5536)
  t118 = zext<?>(v5545)
  t119 = zext<?>(v5550)
  t120 = zext<?>(v5558)
  t121 = zext<?>(v5567)
  t122 = zext<?>(v5576)
  t123 = zext<?>(v5585)
  t124 = (v5593 >> 0x1d)
  t125 = (v5602 >> 0x1c)
  t126 = zext<?>(v5611)
  t127 = concat(0x0, ((v5628 == 1) ? 0x1 : 0x0))
  t128 = concat(0x0, (((~(v5645) & ~(v5649)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5653)
  t130 = zext<?>(v5664)
  t131 = zext<?>(v5669)
  t132 = zext<?>(v5677)
  t133 = zext<?>(v5686)
  t134 = zext<?>(v5695)
  t135 = (v5687 << 0x1d)
  t136 = (v5586 | v5703)
  t137 = (v5717 >> 0x3a)
  t138 = (v4478 >> 0x39)
  t139 = concat(extract<63:8>(v5654), ((v5738 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((v5628 == 1) ? 0x1 : 0x0) & ((v5738 == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v5654), ((v5751 == 1) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v5654), (((v5751 == 1) ? 0x1 : 0x0) | (((v5628 == 1) ? 0x1 : 0x0) & ((v5738 == 1) ? 0x1 : 0x0))))
  t143 = zext<?>(v5766)
  t144 = zext<?>(v5774)
  t145 = concat(extract<63:8>(v5775), ((v5788 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v5645) & ~(v5649)) == 1) ? 0x1 : 0x0) & ((v5788 == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v5696), (((~(v5801) & ~(v5805)) == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v5696), ((((~(v5801) & ~(v5805)) == 1) ? 0x1 : 0x0) | ((((~(v5645) & ~(v5649)) == 1) ? 0x1 : 0x0) & ((v5788 == 1) ? 0x1 : 0x0))))
  t149 = concat(extract<63:8>(v5696), (((((~(v5801) & ~(v5805)) == 1) ? 0x1 : 0x0) | ((((~(v5645) & ~(v5649)) == 1) ? 0x1 : 0x0) & ((v5788 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5726)))
  t150 = concat(extract<63:8>(v5654), ((((v5751 == 1) ? 0x1 : 0x0) | (((v5628 == 1) ? 0x1 : 0x0) & ((v5738 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5719)))
  t151 = (v5832 & v5710)
  t152 = concat(extract<63:8>(v5696), ~((((((~(v5801) & ~(v5805)) == 1) ? 0x1 : 0x0) | ((((~(v5645) & ~(v5649)) == 1) ? 0x1 : 0x0) & ((v5788 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5726))))
  t153 = concat(extract<63:8>(v5696), (~((((((~(v5801) & ~(v5805)) == 1) ? 0x1 : 0x0) | ((((~(v5645) & ~(v5649)) == 1) ? 0x1 : 0x0) & ((v5788 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5726))) + ((((v5751 == 1) ? 0x1 : 0x0) | (((v5628 == 1) ? 0x1 : 0x0) & ((v5738 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5719))))
  t154 = zext<?>(v5852)
  t155 = (v5853 << 0x3a)
  t156 = (v5834 | v5855)
  t157 = (v5908 | v5915)
  t158 = (v5917 | v5924)
  t159 = (v5933 - v5869)
  t160 = (v5935 * v5926)
  t161 = (v6016 + v4966)
  t162 = (v6024 * v5915)
  t163 = (v6032 - v6042)
  t164 = (v6065 + v6057)
  t165 = (v6075 + v4405)
  t166 = (v6077 * v5924)
  t167 = (v5924 | v5886)
  t168 = (v6119 * v6128)
  t169 = -(v6136)
  t170 = (v6159 + v6151)
  t171 = (v6151 - v6169)
  t172 = (v6173 + v6181)
  t173 = (v6183 * v6040)
  t174 = (v6173 - v6185)
  t175 = (v6208 + v6200)
  t176 = (v6200 - v6220)
  t177 = (v6224 + v6181)
  t178 = (v6313 - v6315)
  t179 = (v6315 + v6325)
  t180 = (v6317 - v6325)
  t181 = (v6343 + v6327)
  t182 = (v6383 - v6381)
  t183 = (v6385 - v6242)
  t184 = (v6401 + v6393)
  t185 = (v6411 | v4937)
  t186 = (v6413 | v6306)
  t187 = (v6097 | v6420)
  t188 = (v6403 * v6427)
  t189 = (v6444 + v6452)
  t190 = (v6495 * v6427)
  t191 = (v6503 + v6507)
  t192 = (v6534 - v6536)
  t193 = (v6538 * v6427)
  t194 = (v6546 + v6536)
  t195 = (v6610 * v6427)
  t196 = (v6641 - v6251)
  t197 = (v6643 * v6427)
  t198 = (v6651 + v6507)
  t199 = (v6674 + v6042)
  t200 = (v6690 + v6682)
  t201 = (v6733 + v6104)
  t202 = (v6760 + v6136)
  t203 = (v6768 + v6169)
  t204 = (v6776 + v6185)
  t205 = (v6784 + v6220)
  t206 = (v6808 + v6800)
  t207 = (v6810 + v5504)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2403)
  t272 = extract<55:48>(v2403)
  t273 = extract<47:40>(v2403)
  t274 = extract<39:32>(v2403)
  t275 = extract<31:24>(v2403)
  t276 = extract<23:16>(v2403)
  t277 = extract<15:8>(v2403)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2049)
  t286 = extract<55:48>(v2049)
  t287 = extract<47:40>(v2049)
  t288 = extract<39:32>(v2049)
  t289 = extract<31:24>(v2049)
  t290 = extract<23:16>(v2049)
  t291 = extract<15:8>(v2049)
  t292 = extract<63:56>(v3858)
  t293 = extract<55:48>(v3858)
  t294 = extract<47:40>(v3858)
  t295 = extract<39:32>(v3858)
  t296 = extract<31:24>(v3858)
  t297 = extract<23:16>(v3858)
  t298 = extract<15:8>(v3858)
  t299 = extract<63:56>(v3972)
  t300 = extract<55:48>(v3972)
  t301 = extract<47:40>(v3972)
  t302 = extract<39:32>(v3972)
  t303 = extract<31:24>(v3972)
  t304 = extract<23:16>(v3972)
  t305 = extract<15:8>(v3972)
  t306 = (v4303 - v4310)
  t307 = (((v4228 == 1) ? 0x1 : 0x0) & 0x1)
  t308 = zext<?>(v4371)
  t309 = (extract<31:0>(v4329) & v4372)
  t310 = extract<63:56>(v4376)
  t311 = extract<55:48>(v4376)
  t312 = extract<47:40>(v4376)
  t313 = extract<39:32>(v4376)
  t314 = extract<31:24>(v4375)
  t315 = extract<23:16>(v4375)
  t316 = extract<15:8>(v4375)
  t317 = extract<63:56>(v4405)
  t318 = extract<55:48>(v4405)
  t319 = extract<47:40>(v4405)
  t320 = extract<39:32>(v4405)
  t321 = extract<31:24>(v4405)
  t322 = extract<23:16>(v4405)
  t323 = extract<15:8>(v4405)
  t324 = extract<63:56>(v4854)
  t325 = extract<55:48>(v4854)
  t326 = extract<47:40>(v4854)
  t327 = extract<39:32>(v4854)
  t328 = extract<31:24>(v4854)
  t329 = extract<23:16>(v4854)
  t330 = extract<15:8>(v4854)
  t331 = extract<63:56>(v4867)
  t332 = extract<55:48>(v4867)
  t333 = extract<47:40>(v4867)
  t334 = extract<39:32>(v4867)
  t335 = extract<31:24>(v4867)
  t336 = extract<23:16>(v4867)
  t337 = extract<15:8>(v4867)
  t338 = extract<63:56>(v4882)
  t339 = extract<55:48>(v4882)
  t340 = extract<47:40>(v4882)
  t341 = extract<39:32>(v4882)
  t342 = extract<31:24>(v4882)
  t343 = extract<23:16>(v4882)
  t344 = extract<15:8>(v4882)
  t345 = extract<63:56>(v4895)
  t346 = extract<55:48>(v4895)
  t347 = extract<47:40>(v4895)
  t348 = extract<39:32>(v4895)
  t349 = extract<31:24>(v4895)
  t350 = extract<23:16>(v4895)
  t351 = extract<15:8>(v4895)
  t352 = extract<63:56>(v4908)
  t353 = extract<55:48>(v4908)
  t354 = extract<47:40>(v4908)
  t355 = extract<39:32>(v4908)
  t356 = extract<31:24>(v4908)
  t357 = extract<23:16>(v4908)
  t358 = extract<15:8>(v4908)
  t359 = (0x1 & extract<31:0>(v4797))
  t360 = extract<63:56>(v4937)
  t361 = extract<55:48>(v4937)
  t362 = extract<47:40>(v4937)
  t363 = extract<39:32>(v4937)
  t364 = extract<31:24>(v4936)
  t365 = extract<23:16>(v4936)
  t366 = extract<15:8>(v4936)
  t367 = extract<63:56>(v4966)
  t368 = extract<55:48>(v4966)
  t369 = extract<47:40>(v4966)
  t370 = extract<39:32>(v4966)
  t371 = extract<31:24>(v4966)
  t372 = extract<23:16>(v4966)
  t373 = extract<15:8>(v4966)
  t374 = extract<63:56>(v5504)
  t375 = extract<55:48>(v5504)
  t376 = extract<47:40>(v5504)
  t377 = extract<39:32>(v5504)
  t378 = extract<31:24>(v5504)
  t379 = extract<23:16>(v5504)
  t380 = extract<15:8>(v5504)
  t381 = extract<31:0>(v4478)
  t382 = (v5525 & 0x58feba3)
  t383 = (v5528 + v5528)
  t384 = extract<31:0>((v4478 + v5523))
  t385 = (v5545 & 0x1fffffff)
  t386 = -(v5536)
  t387 = (v5558 + extract<31:0>(v4478))
  t388 = (v5567 + 0x58feba3)
  t389 = (v5576 & 0x1fffffff)
  t390 = (extract<31:0>(v5604) & 0x1c35c874)
  t391 = (v5550 - 0x58feba3)
  t392 = (v5585 - v5550)
  t393 = (extract<31:0>(v5595) + extract<31:0>(v5634))
  t394 = extract<31:0>((v5654 + v5662))
  t395 = (v5664 & 0x1fffffff)
  t396 = (v5664 - v5611)
  t397 = (v5677 - extract<31:0>(v5651))
  t398 = (0x1fffffff & v5686)
  t399 = (v5653 & 0x1fffffff)
  t400 = (v5669 - 0x1e1ae43a)
  t401 = (v5611 | extract<31:0>(v5651))
  t402 = -(v5766)
  t403 = (v5774 & 0x1fffffff)
  t404 = (v5695 - v5669)
  t405 = (~((((((~(v5801) & ~(v5805)) == 1) ? 0x1 : 0x0) | ((((~(v5645) & ~(v5649)) == 1) ? 0x1 : 0x0) & ((v5788 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5726))) + ((((v5751 == 1) ? 0x1 : 0x0) | (((v5628 == 1) ? 0x1 : 0x0) & ((v5738 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5719)))
  t406 = zext<?>(v5851)
  t407 = extract<63:56>(v5862)
  t408 = extract<55:48>(v5862)
  t409 = extract<47:40>(v5862)
  t410 = extract<39:32>(v5862)
  t411 = extract<31:24>(v5862)
  t412 = extract<23:16>(v5862)
  t413 = extract<15:8>(v5862)
  t414 = extract<63:56>(v5943)
  t415 = extract<55:48>(v5943)
  t416 = extract<47:40>(v5943)
  t417 = extract<39:32>(v5943)
  t418 = extract<31:24>(v5943)
  t419 = extract<23:16>(v5943)
  t420 = extract<15:8>(v5943)
  t421 = extract<63:56>(v6042)
  t422 = extract<55:48>(v6042)
  t423 = extract<47:40>(v6042)
  t424 = extract<39:32>(v6042)
  t425 = extract<31:24>(v6042)
  t426 = extract<23:16>(v6042)
  t427 = extract<15:8>(v6042)
  t428 = extract<63:56>(v6104)
  t429 = extract<55:48>(v6104)
  t430 = extract<47:40>(v6104)
  t431 = extract<39:32>(v6104)
  t432 = extract<31:24>(v6104)
  t433 = extract<23:16>(v6104)
  t434 = extract<15:8>(v6104)
  t435 = extract<63:56>(v6136)
  t436 = extract<55:48>(v6136)
  t437 = extract<47:40>(v6136)
  t438 = extract<39:32>(v6136)
  t439 = extract<31:24>(v6136)
  t440 = extract<23:16>(v6136)
  t441 = extract<15:8>(v6136)
  t442 = extract<63:56>(v6185)
  t443 = extract<55:48>(v6185)
  t444 = extract<47:40>(v6185)
  t445 = extract<39:32>(v6185)
  t446 = extract<31:24>(v6185)
  t447 = extract<23:16>(v6185)
  t448 = extract<15:8>(v6185)
  t449 = extract<63:56>(v6357)
  t450 = extract<55:48>(v6357)
  t451 = extract<47:40>(v6357)
  t452 = extract<39:32>(v6357)
  t453 = extract<31:24>(v6357)
  t454 = extract<23:16>(v6357)
  t455 = extract<15:8>(v6357)
  t456 = extract<63:56>(v6347)
  t457 = extract<55:48>(v6347)
  t458 = extract<47:40>(v6347)
  t459 = extract<39:32>(v6347)
  t460 = extract<31:24>(v6347)
  t461 = extract<23:16>(v6347)
  t462 = extract<15:8>(v6347)
  t463 = extract<63:56>(v6456)
  t464 = extract<55:48>(v6456)
  t465 = extract<47:40>(v6456)
  t466 = extract<39:32>(v6456)
  t467 = extract<31:24>(v6456)
  t468 = extract<23:16>(v6456)
  t469 = extract<15:8>(v6456)
  t470 = extract<63:56>(v6515)
  t471 = extract<55:48>(v6515)
  t472 = extract<47:40>(v6515)
  t473 = extract<39:32>(v6515)
  t474 = extract<31:24>(v6515)
  t475 = extract<23:16>(v6515)
  t476 = extract<15:8>(v6515)
  t477 = extract<63:56>(v6550)
  t478 = extract<55:48>(v6550)
  t479 = extract<47:40>(v6550)
  t480 = extract<39:32>(v6550)
  t481 = extract<31:24>(v6550)
  t482 = extract<23:16>(v6550)
  t483 = extract<15:8>(v6550)
  t484 = extract<63:56>(v6622)
  t485 = extract<55:48>(v6622)
  t486 = extract<47:40>(v6622)
  t487 = extract<39:32>(v6622)
  t488 = extract<31:24>(v6622)
  t489 = extract<23:16>(v6622)
  t490 = extract<15:8>(v6622)
  t491 = extract<63:56>(v6655)
  t492 = extract<55:48>(v6655)
  t493 = extract<47:40>(v6655)
  t494 = extract<39:32>(v6655)
  t495 = extract<31:24>(v6655)
  t496 = extract<23:16>(v6655)
  t497 = extract<15:8>(v6655)
  t498 = extract<63:56>(v6700)
  t499 = extract<55:48>(v6700)
  t500 = extract<47:40>(v6700)
  t501 = extract<39:32>(v6700)
  t502 = extract<31:24>(v6700)
  t503 = extract<23:16>(v6700)
  t504 = extract<15:8>(v6700)
  t505 = extract<63:56>(v6741)
  t506 = extract<55:48>(v6741)
  t507 = extract<47:40>(v6741)
  t508 = extract<39:32>(v6741)
  t509 = extract<31:24>(v6741)
  t510 = extract<23:16>(v6741)
  t511 = extract<15:8>(v6741)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a5ce16: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d921c0: mov rbp, rsp
    rbp = v2770;

    // 0x141d921ca: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141d921d2: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141d921fa: mov rdi, rsi
    rdi = v2822;

    // 0x141d9220b: mov rsi, rdx
    rsi = v2792;

    // 0x141d92222: imul rax, rdi
    rax = v2870;

    // 0x141d92249: mov r9, rdx
    r9 = v2913;

    // 0x141d92250: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141d92265: mov r10, r8
    r10 = v2794;

    // 0x141d9227f: imul rdx, r9
    rdx = v2970;

    // 0x141d92296: mov rcx, rdi
    rcx = v2928;

    // 0x141d922ae: mov rax, rcx
    rax = v3028;

    // 0x141d922b4: mov rdi, rax
    rdi = v3039;

    // 0x141d922c7: mov rax, rsi
    rax = v3021;

    // 0x141d922cd: mov r11, rax
    r11 = v3060;

    // 0x141d922e0: add r11, rdi
    r11 = v3044;

    // 0x141d92314: mov rcx, r11
    rcx = v3084;

    // 0x141d9231b: mov r9, r11
    r9 = v3084;

    // 0x141d92361: mov r12, r11
    r12 = v3084;

    // 0x141d923b2: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x141d923b6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141d923eb: mov rax, rcx
    rax = v3499;

    // 0x141d9240b: mov r9, qword ptr [rbp - 0x60]
    r9 = v2928;

    // 0x141d9240f: mov rdx, r9
    rdx = v3555;

    // 0x141d92412: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3537;

    // 0x141d92428: xor rdx, rdi
    rdx = v3582;

    // 0x141d9242f: mov rcx, rdx
    rcx = v3591;

    // 0x141d92436: mov rsi, rdx
    rsi = v3591;

    // 0x141d92440: mov r8, r9
    r8 = v3555;

    // 0x141d92443: mov r11, r9
    r11 = v3555;

    // 0x141d92450: xor r8, r9
    r8 = v3624;

    // 0x141d92457: mov rcx, r8
    rcx = v3633;

    // 0x141d9245e: mov r10, r8
    r10 = v3633;

    // 0x141d92486: mov rdi, r11
    rdi = v3622;

    // 0x141d92493: xor rdi, r8
    rdi = v3703;

    // 0x141d9249a: mov rcx, rdi
    rcx = v3712;

    // 0x141d924a1: mov r10, rdi
    r10 = v3712;

    // 0x141d924c2: mov rdi, r11
    rdi = v3622;

    // 0x141d924cf: xor rdi, r8
    rdi = v3770;

    // 0x141d924d6: mov rcx, rdi
    rcx = v3779;

    // 0x141d924dd: mov r10, rdi
    r10 = v3779;

    // 0x141d92513: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141d9251b: add rdi, r8
    rdi = t1;

    // 0x141d9252e: mov r8, r11
    r8 = v3622;

    // 0x141d9253b: xor r8, r9
    r8 = v3895;

    // 0x141d92542: mov rcx, r8
    rcx = v3904;

    // 0x141d92549: mov r10, r8
    r10 = v3904;

    // 0x141d92550: shr r10, cl
    r10 = v3919;

    // 0x141d92570: mov r10, rsi
    r10 = v3968;

    // 0x141d92573: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x141d92585: mov r8, r11
    r8 = v3972;

    // 0x141d92588: xor r8, rsi
    r8 = t2;

    // 0x141d9258b: imul r8, rsi
    r8 = t3;

    // 0x141d9258f: mov rcx, r8
    rcx = v3985;

    // 0x141d92592: shr rcx, 0x3c
    rcx = t4;

    // 0x141d92596: mov r9, r8
    r9 = v3985;

    // 0x141d92599: shr r9, 0x20
    r9 = t5;

    // 0x141d9259d: shr r9, cl
    r9 = t6;

    // 0x141d925a3: mov rax, r10
    rax = v4014;

    // 0x141d925aa: xor r9, r8
    r9 = t7;

    // 0x141d925ad: imul r9, rsi
    r9 = t8;

    // 0x141d925bb: mov r8, r11
    r8 = v3972;

    // 0x141d925be: xor r8, rdi
    r8 = t9;

    // 0x141d925c1: imul r8, rdi
    r8 = t10;

    // 0x141d925c5: mov rcx, r8
    rcx = v4056;

    // 0x141d925c8: shr rcx, 0x3c
    rcx = t11;

    // 0x141d925cc: mov rsi, r8
    rsi = v4056;

    // 0x141d925cf: shr rsi, 0x20
    rsi = t12;

    // 0x141d925d3: shr rsi, cl
    rsi = t13;

    // 0x141d925d6: xor rsi, r8
    rsi = t14;

    // 0x141d925d9: imul rsi, rdi
    rsi = t15;

    // 0x141d925dd: xor r9, rsi
    r9 = t16;

    // 0x141d925ea: mov r8, r11
    r8 = v3972;

    // 0x141d925ed: xor r8, rdi
    r8 = t17;

    // 0x141d925f0: imul r8, rdi
    r8 = t18;

    // 0x141d925f4: mov rcx, r8
    rcx = v4114;

    // 0x141d925f7: shr rcx, 0x3c
    rcx = t19;

    // 0x141d925fb: mov r10, r8
    r10 = v4114;

    // 0x141d925fe: shr r10, 0x20
    r10 = t20;

    // 0x141d92602: shr r10, cl
    r10 = t21;

    // 0x141d9260f: xor rcx, r9
    rcx = t22;

    // 0x141d92612: xor r10, r8
    r10 = t23;

    // 0x141d92615: imul r10, rdi
    r10 = t24;

    // 0x141d92619: xor r10, rsi
    r10 = t25;

    // 0x141d92626: xor rdi, r10
    rdi = t26;

    // 0x141d9262d: mov r8, qword ptr [rbp - 0x20]
    r8 = v2822;

    // 0x141d92634: mov r15, qword ptr [rbp - 0x18]
    r15 = v2794;

    // 0x141d92645: sub r9, rdx
    r9 = v4196;

    // 0x141d92652: imul r9, rax
    r9 = v4198;

    // 0x141d92656: or rdi, rcx
    rdi = t27;

    // 0x141d92659: sete dil
    rdi = t28;

    // 0x141d9265d: and dil, r8b
    rdi = t29;

    // 0x141d9266a: mov rbx, r11
    rbx = v3972;

    // 0x141d92674: mov r10, r11
    r10 = v3972;

    // 0x141d92677: xor r10, r8
    r10 = t30;

    // 0x141d9267a: imul r10, r8
    r10 = t31;

    // 0x141d9267e: mov rcx, r10
    rcx = v4263;

    // 0x141d92681: shr rcx, 0x3c
    rcx = t32;

    // 0x141d92685: mov r11, r10
    r11 = v4263;

    // 0x141d92688: shr r11, 0x20
    r11 = t33;

    // 0x141d9268c: shr r11, cl
    r11 = t34;

    // 0x141d9268f: xor r11, r10
    r11 = t35;

    // 0x141d92692: imul r11, r8
    r11 = t36;

    // 0x141d92696: xor r11, rsi
    r11 = t37;

    // 0x141d926a9: sete r8b
    r8 = t38;

    // 0x141d926ad: mov r11, r8
    r11 = v4327;

    // 0x141d926ba: mov r10, rbx
    r10 = v4241;

    // 0x141d926bd: xor r10, r8
    r10 = t39;

    // 0x141d926c0: imul r10, r8
    r10 = t40;

    // 0x141d926c4: mov rcx, r10
    rcx = v4342;

    // 0x141d926c7: shr rcx, 0x3c
    rcx = t41;

    // 0x141d926cb: mov rax, r10
    rax = v4342;

    // 0x141d926ce: shr rax, 0x20
    rax = t42;

    // 0x141d926d2: shr rax, cl
    rax = t43;

    // 0x141d926d5: movzx ecx, dil
    rcx = t44;

    // 0x141d926d9: and r11d, ecx
    r11 = t45;

    // 0x141d926e0: xor rax, r10
    rax = t46;

    // 0x141d926e3: imul rax, r8
    rax = t47;

    // 0x141d926e7: xor rax, rsi
    rax = t48;

    // 0x141d926ee: add r9, rdx
    r9 = v4219;

    // 0x141d926f1: mov rcx, rax
    rcx = v4405;

    // 0x141d926f4: sub rcx, r9
    rcx = t49;

    // 0x141d92701: add rbx, rcx
    rbx = t50;

    // 0x141d92704: imul rbx, r11
    rbx = t51;

    // 0x141d92717: mov rax, r15
    rax = v4187;

    // 0x141d9271d: mov r13, rdx
    r13 = v4474;

    // 0x141d92720: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x141d9272f: mov rsi, r10
    rsi = v4478;

    // 0x141d92732: xor rsi, rdx
    rsi = t52;

    // 0x141d92735: imul rsi, rdx
    rsi = t53;

    // 0x141d92739: mov rcx, rsi
    rcx = v4491;

    // 0x141d9273c: shr rcx, 0x3c
    rcx = t54;

    // 0x141d92740: mov r8, rsi
    r8 = v4491;

    // 0x141d92743: shr r8, 0x20
    r8 = t55;

    // 0x141d92747: shr r8, cl
    r8 = t56;

    // 0x141d9274a: add rbx, r9
    rbx = t57;

    // 0x141d9274d: xor r8, rsi
    r8 = t58;

    // 0x141d92750: imul r8, rdx
    r8 = t59;

    // 0x141d9275e: mov r9, r10
    r9 = v4478;

    // 0x141d92761: xor r9, rsi
    r9 = t60;

    // 0x141d92764: imul r9, rsi
    r9 = t61;

    // 0x141d92768: mov rcx, r9
    rcx = v4550;

    // 0x141d9276b: shr rcx, 0x3c
    rcx = t62;

    // 0x141d9276f: mov rdx, r9
    rdx = v4550;

    // 0x141d92772: shr rdx, 0x20
    rdx = t63;

    // 0x141d92776: shr rdx, cl
    rdx = t64;

    // 0x141d92779: xor rdx, r9
    rdx = t65;

    // 0x141d9277c: imul rdx, rsi
    rdx = t66;

    // 0x141d92780: xor r8, rdx
    r8 = t67;

    // 0x141d9278d: xor rsi, r8
    rsi = t68;

    // 0x141d9279a: mov r11, r10
    r11 = v4478;

    // 0x141d9279d: xor r11, r9
    r11 = t69;

    // 0x141d927a0: imul r11, r9
    r11 = t70;

    // 0x141d927a4: mov rcx, r11
    rcx = v4617;

    // 0x141d927a7: shr rcx, 0x3c
    rcx = t71;

    // 0x141d927ab: mov r8, r11
    r8 = v4617;

    // 0x141d927ae: shr r8, 0x20
    r8 = t72;

    // 0x141d927b2: shr r8, cl
    r8 = t73;

    // 0x141d927b5: xor r8, r11
    r8 = t74;

    // 0x141d927b8: imul r8, r9
    r8 = t75;

    // 0x141d927bc: xor r8, rdx
    r8 = t76;

    // 0x141d927c9: mov r11, r10
    r11 = v4478;

    // 0x141d927cc: xor r11, r9
    r11 = t77;

    // 0x141d927cf: imul r11, r9
    r11 = t78;

    // 0x141d927d3: mov rcx, r11
    rcx = v4675;

    // 0x141d927d6: shr rcx, 0x3c
    rcx = t79;

    // 0x141d927da: mov r15, r11
    r15 = v4675;

    // 0x141d927dd: shr r15, 0x20
    r15 = t80;

    // 0x141d927e1: shr r15, cl
    r15 = t81;

    // 0x141d927ee: xor rcx, r8
    rcx = t82;

    // 0x141d927f1: or rcx, rsi
    rcx = t83;

    // 0x141d927f4: xor r15, r11
    r15 = t84;

    // 0x141d927f7: imul r15, r9
    r15 = t85;

    // 0x141d927fb: xor r15, rdx
    r15 = t86;

    // 0x141d92808: xor r8, r15
    r8 = t87;

    // 0x141d9281a: sub r11, rbx
    r11 = t88;

    // 0x141d92828: imul r11, rax
    r11 = v4758;

    // 0x141d9282e: or r8, rcx
    r8 = t89;

    // 0x141d92831: sete sil
    rsi = t90;

    // 0x141d9283f: mov r15, r10
    r15 = v4478;

    // 0x141d92842: xor r15, r9
    r15 = t91;

    // 0x141d92845: imul r15, r9
    r15 = t92;

    // 0x141d92849: mov rcx, r15
    rcx = v4810;

    // 0x141d9284c: shr rcx, 0x3c
    rcx = t93;

    // 0x141d92850: mov r8, r15
    r8 = v4810;

    // 0x141d92853: shr r8, 0x20
    r8 = t94;

    // 0x141d92857: shr r8, cl
    r8 = t95;

    // 0x141d9285a: mov rcx, r12
    rcx = v3452;

    // 0x141d9285d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d92865: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d9286e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d9287f: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141d9288e: mov r12, qword ptr [r12 + 0x120]
    r12 = v2057;

    // 0x141d9289d: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x141d928b5: mov rax, qword ptr [rbp - 0x28]
    rax = v3563;

    // 0x141d928bd: and r13d, esi
    r13 = t96;

    // 0x141d928c4: xor r8, r15
    r8 = t97;

    // 0x141d928c7: imul r8, r9
    r8 = t98;

    // 0x141d928cb: xor r8, rdx
    r8 = t99;

    // 0x141d928d2: mov rdx, r8
    rdx = v4966;

    // 0x141d928d5: sub rdx, rbx
    rdx = t100;

    // 0x141d928d8: sub rdx, r11
    rdx = t101;

    // 0x141d928e5: mov r14, rdi
    r14 = v4880;

    // 0x141d928ef: mov rcx, r14
    rcx = v5013;

    // 0x141d928f6: mov r9, r14
    r9 = v5013;

    // 0x141d9290a: add r8, rdx
    r8 = t102;

    // 0x141d9291e: mov r14, rdi
    r14 = v4880;

    // 0x141d92928: mov rcx, r14
    rcx = v5074;

    // 0x141d9292f: mov rdx, r14
    rdx = v5074;

    // 0x141d9294d: mov r14, rdi
    r14 = v4880;

    // 0x141d92957: mov rcx, r14
    rcx = v5132;

    // 0x141d9295e: mov r15, r14
    r15 = v5132;

    // 0x141d92999: mov rsi, rdi
    rsi = v4880;

    // 0x141d929aa: mov rcx, rsi
    rcx = v5226;

    // 0x141d929b1: mov r15, rsi
    r15 = v5226;

    // 0x141d929d2: imul r8, r13
    r8 = t103;

    // 0x141d929d6: mov r12, qword ptr [rbp - 0x10]
    r12 = v2913;

    // 0x141d929e1: lea rdx, [r11 + r8]
    rdx = t104;

    // 0x141d929e5: add rdx, rbx
    rdx = t105;

    // 0x141d929f2: sub rsi, rdx
    rsi = t106;

    // 0x141d92a00: imul rsi, rax
    rsi = v5309;

    // 0x141d92a16: mov r15, rdi
    r15 = v4880;

    // 0x141d92a20: mov rcx, r15
    rcx = v5361;

    // 0x141d92a27: mov r13, r15
    r13 = v5361;

    // 0x141d92a34: mov rdi, rax
    rdi = v5390;

    // 0x141d92a48: mov rcx, r13
    rcx = v5421;

    // 0x141d92a4b: sub rcx, rbx
    rcx = t107;

    // 0x141d92a4e: sub rcx, r11
    rcx = t108;

    // 0x141d92a51: sub rcx, r8
    rcx = t109;

    // 0x141d92a54: sub rcx, rsi
    rcx = t110;

    // 0x141d92a61: add rax, rcx
    rax = t111;

    // 0x141d92a64: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4841;

    // 0x141d92a68: add rdx, rbx
    rdx = t112;

    // 0x141d92a6b: add rdx, rsi
    rdx = t113;

    // 0x141d92a78: add rcx, rdx
    rcx = t114;

    // 0x141d92a7f: add rcx, rax
    rcx = v5492;

    // 0x141d92a8b: mov eax, r10d
    rax = t115;

    // 0x141d92a8e: and eax, esi
    rax = t116;

    // 0x141d92a90: add eax, eax
    rax = t117;

    // 0x141d92a92: lea r11d, [r10 + rsi]
    r11 = t118;

    // 0x141d92a9b: and r11d, ecx
    r11 = t119;

    // 0x141d92a9e: neg eax
    rax = t120;

    // 0x141d92aa0: add eax, r10d
    rax = t121;

    // 0x141d92aa3: add eax, 0x58feba3
    rax = t122;

    // 0x141d92aa8: and eax, ecx
    rax = t123;

    // 0x141d92aaa: mov r9, r10
    r9 = v4478;

    // 0x141d92aad: shr r9, 0x1d
    r9 = t124;

    // 0x141d92ab1: mov rdx, r10
    rdx = v4478;

    // 0x141d92ab4: shr rdx, 0x1c
    rdx = t125;

    // 0x141d92ab8: and edx, 0x1c35c874
    rdx = t126;

    // 0x141d92ac3: setb dil
    rdi = t127;

    // 0x141d92acc: seta sil
    rsi = t128;

    // 0x141d92ad0: add r9d, edi
    r9 = t129;

    // 0x141d92ad9: lea r14d, [r9 + r15]
    r14 = t130;

    // 0x141d92add: mov r11d, r14d
    r11 = t130;

    // 0x141d92ae0: and r11d, ecx
    r11 = t131;

    // 0x141d92ae3: sub r14d, edx
    r14 = t132;

    // 0x141d92ae6: sub r14d, esi
    r14 = t133;

    // 0x141d92ae9: and ecx, r14d
    rcx = t134;

    // 0x141d92aec: shl r14, 0x1d
    r14 = t135;

    // 0x141d92af0: or rax, r14
    rax = t136;

    // 0x141d92af3: mov r14, r10
    r14 = v4478;

    // 0x141d92af6: shr r14, 0x3a
    r14 = t137;

    // 0x141d92afa: shr r10, 0x39
    r10 = t138;

    // 0x141d92b05: sete r9b
    r9 = t139;

    // 0x141d92b09: and dil, r9b
    rdi = t140;

    // 0x141d92b0f: setb r9b
    r9 = t141;

    // 0x141d92b13: or r9b, dil
    r9 = t142;

    // 0x141d92b16: or edx, esi
    rdx = t143;

    // 0x141d92b18: neg edx
    rdx = t144;

    // 0x141d92b20: sete dl
    rdx = t145;

    // 0x141d92b23: and sil, dl
    rsi = t146;

    // 0x141d92b29: seta cl
    rcx = t147;

    // 0x141d92b2c: or cl, sil
    rcx = t148;

    // 0x141d92b2f: add cl, r10b
    rcx = t149;

    // 0x141d92b32: add r9b, r14b
    r9 = t150;

    // 0x141d92b3f: and rdx, rax
    rdx = t151;

    // 0x141d92b42: not cl
    rcx = t152;

    // 0x141d92b44: add cl, r9b
    rcx = t153;

    // 0x141d92b47: movzx eax, cl
    rax = t154;

    // 0x141d92b4a: shl rax, 0x3a
    rax = t155;

    // 0x141d92b4e: or rdx, rax
    rdx = t156;

    // 0x141d92b51: mov r9, rdx
    r9 = v5862;

    // 0x141d92b58: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4766;

    // 0x141d92b5f: mov rax, rsi
    rax = v5882;

    // 0x141d92b62: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4206;

    // 0x141d92b70: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4014;

    // 0x141d92b74: or rax, rdi
    rax = v5888;

    // 0x141d92b77: mov r8, qword ptr [rbp - 0x28]
    r8 = v4937;

    // 0x141d92b7b: or rax, r8
    rax = t157;

    // 0x141d92b7e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4376;

    // 0x141d92b82: or rax, rcx
    rax = t158;

    // 0x141d92b85: mov r10, qword ptr [rbp - 0x48]
    r10 = v4854;

    // 0x141d92b89: sub r10, r9
    r10 = t159;

    // 0x141d92b8c: imul r10, rax
    r10 = t160;

    // 0x141d92b9e: mov r10, qword ptr [rbp - 0x18]
    r10 = v2794;

    // 0x141d92ba9: mov rax, rbx
    rax = v5472;

    // 0x141d92bbc: imul r14, rsi
    r14 = v5992;

    // 0x141d92bc0: mov r11, rsi
    r11 = v5882;

    // 0x141d92bd3: add rbx, qword ptr [rbp - 0x30]
    rbx = t161;

    // 0x141d92bda: mov rsi, r8
    rsi = v5915;

    // 0x141d92bdd: imul rbx, r8
    rbx = t162;

    // 0x141d92be5: sub rax, rbx
    rax = t163;

    // 0x141d92bf2: add r9, rax
    r9 = t164;

    // 0x141d92bff: add rax, qword ptr [rbp - 0x40]
    rax = t165;

    // 0x141d92c1f: or rdi, rcx
    rdi = v5924;

    // 0x141d92c22: imul rax, rcx
    rax = t166;

    // 0x141d92c2a: or rcx, rdx
    rcx = t167;

    // 0x141d92c37: add rax, rbx
    rax = v6126;

    // 0x141d92c3a: imul rcx, rax
    rcx = t168;

    // 0x141d92c42: sub rbx, rcx
    rbx = t169;

    // 0x141d92c4f: add r15, rbx
    r15 = t170;

    // 0x141d92c52: imul r15, r11
    r15 = v6161;

    // 0x141d92c56: sub rbx, r15
    rbx = t171;

    // 0x141d92c63: lea rcx, [rbx + rax]
    rcx = t172;

    // 0x141d92c67: imul rcx, rsi
    rcx = t173;

    // 0x141d92c6f: sub rbx, rcx
    rbx = t174;

    // 0x141d92c7c: add r13, rbx
    r13 = t175;

    // 0x141d92c7f: mov r12, qword ptr [rbp - 0x98]
    r12 = v5317;

    // 0x141d92c86: imul r13, r12
    r13 = v6210;

    // 0x141d92c8a: sub rbx, r13
    rbx = t176;

    // 0x141d92c8d: add rbx, rax
    rbx = t177;

    // 0x141d92cb8: mov rax, qword ptr [rbp - 0x90]
    rax = v5390;

    // 0x141d92cbf: or rsi, rax
    rsi = v6278;

    // 0x141d92cce: or rax, r12
    rax = v6218;

    // 0x141d92cd1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4882;

    // 0x141d92cd8: mov r9, qword ptr [rbp - 0x78]
    r9 = v5862;

    // 0x141d92cdc: sub rcx, r9
    rcx = t178;

    // 0x141d92cdf: mov r10, qword ptr [rbp - 0x48]
    r10 = v5943;

    // 0x141d92ce3: add r9, r10
    r9 = t179;

    // 0x141d92ce6: sub rcx, r10
    rcx = t180;

    // 0x141d92ce9: imul rcx, rax
    rcx = v6335;

    // 0x141d92ced: add rcx, r9
    rcx = t181;

    // 0x141d92cf0: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x141d92cf4: mov r9, qword ptr [rbp - 0x10]
    r9 = v5504;

    // 0x141d92d01: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2792;

    // 0x141d92d05: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4867;

    // 0x141d92d0c: sub r10, rcx
    r10 = t182;

    // 0x141d92d0f: sub r10, rdx
    r10 = t183;

    // 0x141d92d1c: add r9, r10
    r9 = t184;

    // 0x141d92d1f: mov r10, qword ptr [rbp - 0x80]
    r10 = v5888;

    // 0x141d92d23: or r10, qword ptr [rbp - 0x28]
    r10 = t185;

    // 0x141d92d27: or r10, rax
    r10 = t186;

    // 0x141d92d2a: or rdi, r10
    rdi = t187;

    // 0x141d92d3d: imul r9, rdi
    r9 = t188;

    // 0x141d92d41: add rax, r9
    rax = t189;

    // 0x141d92d49: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3837;

    // 0x141d92d67: imul rdx, rdi
    rdx = t190;

    // 0x141d92d6e: add rdx, rax
    rdx = t191;

    // 0x141d92d76: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3972;

    // 0x141d92d7d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4908;

    // 0x141d92d84: sub rcx, rdx
    rcx = t192;

    // 0x141d92d87: imul rcx, rdi
    rcx = t193;

    // 0x141d92d8b: add rcx, rdx
    rcx = t194;

    // 0x141d92d96: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2928;

    // 0x141d92d9a: mov rdx, rcx
    rdx = v6569;

    // 0x141d92d9d: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3499;

    // 0x141d92dab: add rdx, r9
    rdx = v6573;

    // 0x141d92db8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4895;

    // 0x141d92dbf: sub rdx, rcx
    rdx = v6608;

    // 0x141d92dc2: imul rdx, rdi
    rdx = t195;

    // 0x141d92dc6: add rdx, rcx
    rdx = v6618;

    // 0x141d92dd1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3858;

    // 0x141d92dd8: sub rcx, r11
    rcx = t196;

    // 0x141d92ddb: imul rcx, rdi
    rcx = t197;

    // 0x141d92ddf: add rcx, rax
    rcx = t198;

    // 0x141d92dee: add r14, qword ptr [rbp - 0x30]
    r14 = t199;

    // 0x141d92dfc: add rax, r14
    rax = t200;

    // 0x141d92dff: add rax, qword ptr [rbp - 0x18]
    rax = v6692;

    // 0x141d92e0b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3454;

    // 0x141d92e12: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4841;

    // 0x141d92e26: add rax, qword ptr [rbp - 0x40]
    rax = t201;

    // 0x141d92e32: add r8, rcx
    r8 = v6719;

    // 0x141d92e35: add r8, qword ptr [rbp - 0x20]
    r8 = t202;

    // 0x141d92e39: add r8, r15
    r8 = t203;

    // 0x141d92e3c: add r8, qword ptr [rbp - 0x38]
    r8 = t204;

    // 0x141d92e40: add r8, r13
    r8 = t205;

    // 0x141d92e43: add r8, rbx
    r8 = v6792;

    // 0x141d92e50: add rax, r8
    rax = t206;

    // 0x141d92e53: add rax, qword ptr [rbp - 0x10]
    rax = t207;

    // 0x141d92e5e: pop rbp
    rbp = v2057;

    // 0x14040636c: mov rsp, r12
    rsp = v6355;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6347;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6456;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6515;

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
    r9 = v6550;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6587;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6622;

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
    rdx = v6655;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040637c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee77 = t215;
    *(uint8_t*)0x7fff001fee76 = t216;
    *(uint8_t*)0x7fff001fee75 = t217;
    *(uint8_t*)0x7fff001fee74 = t218;
    *(uint8_t*)0x7fff001fee73 = t219;
    *(uint8_t*)0x7fff001fee72 = t220;
    *(uint8_t*)0x7fff001fee71 = t221;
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
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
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
    *(uint8_t*)0x7fff001feecf = t229;
    *(uint8_t*)0x7fff001feece = t230;
    *(uint8_t*)0x7fff001feecd = t231;
    *(uint8_t*)0x7fff001feecc = t232;
    *(uint8_t*)0x7fff001feecb = t233;
    *(uint8_t*)0x7fff001feeca = t234;
    *(uint8_t*)0x7fff001feec9 = t235;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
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
    *(uint8_t*)0x7fff001fef2f = t243;
    *(uint8_t*)0x7fff001fef2e = t244;
    *(uint8_t*)0x7fff001fef2d = t245;
    *(uint8_t*)0x7fff001fef2c = t246;
    *(uint8_t*)0x7fff001fef2b = t247;
    *(uint8_t*)0x7fff001fef2a = t248;
    *(uint8_t*)0x7fff001fef29 = t249;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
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
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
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
    *(uint8_t*)0x7fff001fef97 = t271;
    *(uint8_t*)0x7fff001fef96 = t272;
    *(uint8_t*)0x7fff001fef95 = t273;
    *(uint8_t*)0x7fff001fef94 = t274;
    *(uint8_t*)0x7fff001fef93 = t275;
    *(uint8_t*)0x7fff001fef92 = t276;
    *(uint8_t*)0x7fff001fef91 = t277;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t278;
    *(uint8_t*)0x7fff001fef9e = t279;
    *(uint8_t*)0x7fff001fef9d = t280;
    *(uint8_t*)0x7fff001fef9c = t281;
    *(uint8_t*)0x7fff001fef9b = t282;
    *(uint8_t*)0x7fff001fef9a = t283;
    *(uint8_t*)0x7fff001fef99 = t284;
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
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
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

    // 0x1404178f4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a5ce27: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a5ce38: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d921bf: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d921f3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb85f0e6f9ab7ff58;

    // 0x141d921fd: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x141d9220e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141d92230: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3700522e7ce72a1;

    // 0x141d92233: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141d92243: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3700522e7ce72a2;

    // 0x141d9224c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2913;

    // 0x141d92268: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x141d92299: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2928;

    // 0x141d922f6: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x141d9232c: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d92335: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d92378: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d92386: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d92396: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d923a4: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d923be: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3454;

    // 0x141d923e1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xd7;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xbe;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0x15;
    *(uint8_t*)0x7fff001fed4a = 0x90;
    *(uint8_t*)0x7fff001fed49 = 0xb5;
    *(uint64_t*)0x7fff001fed48 = v3499;

    // 0x141d9241a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3563;

    // 0x141d9250c: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x20;
    *(uint8_t*)0x7fff001fed5e = 0xf4;
    *(uint8_t*)0x7fff001fed5d = 0xa;
    *(uint8_t*)0x7fff001fed5c = 0x85;
    *(uint8_t*)0x7fff001fed5b = 0x3b;
    *(uint8_t*)0x7fff001fed5a = 0xf2;
    *(uint8_t*)0x7fff001fed59 = 0x23;
    *(uint64_t*)0x7fff001fed58 = v3837;

    // 0x141d9251e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t292;
    *(uint8_t*)0x7fff001fed56 = t293;
    *(uint8_t*)0x7fff001fed55 = t294;
    *(uint8_t*)0x7fff001fed54 = t295;
    *(uint8_t*)0x7fff001fed53 = t296;
    *(uint8_t*)0x7fff001fed52 = t297;
    *(uint8_t*)0x7fff001fed51 = t298;
    *(uint64_t*)0x7fff001fed50 = v3858;

    // 0x141d92569: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8f8040b9738b5b47;

    // 0x141d925a6: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4014;

    // 0x141d9264b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4206;

    // 0x141d9266d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t299;
    *(uint8_t*)0x7fff001fed66 = t300;
    *(uint8_t*)0x7fff001fed65 = t301;
    *(uint8_t*)0x7fff001fed64 = t302;
    *(uint8_t*)0x7fff001fed63 = t303;
    *(uint8_t*)0x7fff001fed62 = t304;
    *(uint8_t*)0x7fff001fed61 = t305;
    *(uint64_t*)0x7fff001fed60 = v3972;

    // 0x141d926a6: cmp r11, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x141d926d5: movzx ecx, dil
    *(bytes<0>*)<sym> = t307;
    *(bytes<0>*)<sym> = t308;

    // 0x141d926d9: and r11d, ecx
    *(bytes<0>*)<sym> = t309;

    // 0x141d926dc: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t310;
    *(uint8_t*)0x7fff001fee16 = t311;
    *(uint8_t*)0x7fff001fee15 = t312;
    *(uint8_t*)0x7fff001fee14 = t313;
    *(uint8_t*)0x7fff001fee13 = t314;
    *(uint8_t*)0x7fff001fee12 = t315;
    *(uint8_t*)0x7fff001fee11 = t316;
    *(uint64_t*)0x7fff001fee10 = v4376;

    // 0x141d926ea: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t317;
    *(uint8_t*)0x7fff001fedf6 = t318;
    *(uint8_t*)0x7fff001fedf5 = t319;
    *(uint8_t*)0x7fff001fedf4 = t320;
    *(uint8_t*)0x7fff001fedf3 = t321;
    *(uint8_t*)0x7fff001fedf2 = t322;
    *(uint8_t*)0x7fff001fedf1 = t323;
    *(uint64_t*)0x7fff001fedf0 = v4405;

    // 0x141d92714: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6871641efc4e0148;

    // 0x141d92821: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4766;

    // 0x141d92861: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xe;
    *(uint8_t*)0x7fff001fede6 = 0x66;
    *(uint8_t*)0x7fff001fede5 = 0xdd;
    *(uint8_t*)0x7fff001fede4 = 0xa1;
    *(uint8_t*)0x7fff001fede3 = 0x52;
    *(uint8_t*)0x7fff001fede2 = 0x53;
    *(uint8_t*)0x7fff001fede1 = 0xbd;
    *(uint64_t*)0x7fff001fede0 = v4841;

    // 0x141d9286a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t324;
    *(uint8_t*)0x7fff001fedee = t325;
    *(uint8_t*)0x7fff001feded = t326;
    *(uint8_t*)0x7fff001fedec = t327;
    *(uint8_t*)0x7fff001fedeb = t328;
    *(uint8_t*)0x7fff001fedea = t329;
    *(uint8_t*)0x7fff001fede9 = t330;
    *(uint64_t*)0x7fff001fede8 = v4854;

    // 0x141d92873: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t331;
    *(uint8_t*)0x7fff001fed7e = t332;
    *(uint8_t*)0x7fff001fed7d = t333;
    *(uint8_t*)0x7fff001fed7c = t334;
    *(uint8_t*)0x7fff001fed7b = t335;
    *(uint8_t*)0x7fff001fed7a = t336;
    *(uint8_t*)0x7fff001fed79 = t337;
    *(uint64_t*)0x7fff001fed78 = v4867;

    // 0x141d92887: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t338;
    *(uint8_t*)0x7fff001fed86 = t339;
    *(uint8_t*)0x7fff001fed85 = t340;
    *(uint8_t*)0x7fff001fed84 = t341;
    *(uint8_t*)0x7fff001fed83 = t342;
    *(uint8_t*)0x7fff001fed82 = t343;
    *(uint8_t*)0x7fff001fed81 = t344;
    *(uint64_t*)0x7fff001fed80 = v4882;

    // 0x141d92896: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t345;
    *(uint8_t*)0x7fff001fed6e = t346;
    *(uint8_t*)0x7fff001fed6d = t347;
    *(uint8_t*)0x7fff001fed6c = t348;
    *(uint8_t*)0x7fff001fed6b = t349;
    *(uint8_t*)0x7fff001fed6a = t350;
    *(uint8_t*)0x7fff001fed69 = t351;
    *(uint64_t*)0x7fff001fed68 = v4895;

    // 0x141d928a4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t352;
    *(uint8_t*)0x7fff001fed76 = t353;
    *(uint8_t*)0x7fff001fed75 = t354;
    *(uint8_t*)0x7fff001fed74 = t355;
    *(uint8_t*)0x7fff001fed73 = t356;
    *(uint8_t*)0x7fff001fed72 = t357;
    *(uint8_t*)0x7fff001fed71 = t358;
    *(uint64_t*)0x7fff001fed70 = v4908;

    // 0x141d928b9: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v4923;

    // 0x141d928bd: and r13d, esi
    *(bytes<0>*)<sym> = t359;

    // 0x141d928c0: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t360;
    *(uint8_t*)0x7fff001fee0e = t361;
    *(uint8_t*)0x7fff001fee0d = t362;
    *(uint8_t*)0x7fff001fee0c = t363;
    *(uint8_t*)0x7fff001fee0b = t364;
    *(uint8_t*)0x7fff001fee0a = t365;
    *(uint8_t*)0x7fff001fee09 = t366;
    *(uint64_t*)0x7fff001fee08 = v4937;

    // 0x141d928ce: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t367;
    *(uint8_t*)0x7fff001fee06 = t368;
    *(uint8_t*)0x7fff001fee05 = t369;
    *(uint8_t*)0x7fff001fee04 = t370;
    *(uint8_t*)0x7fff001fee03 = t371;
    *(uint8_t*)0x7fff001fee02 = t372;
    *(uint8_t*)0x7fff001fee01 = t373;
    *(uint64_t*)0x7fff001fee00 = v4966;

    // 0x141d9299c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4880;

    // 0x141d929f9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5317;

    // 0x141d92a37: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5390;

    // 0x141d92a82: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
    *(uint64_t*)0x7fff001fee20 = v5504;

    // 0x141d92a8b: mov eax, r10d
    *(bytes<0>*)<sym> = t381;

    // 0x141d92a8e: and eax, esi
    *(bytes<0>*)<sym> = t382;

    // 0x141d92a90: add eax, eax
    *(bytes<0>*)<sym> = t383;

    // 0x141d92a92: lea r11d, [r10 + rsi]
    *(bytes<0>*)<sym> = t384;

    // 0x141d92a9b: and r11d, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x141d92a9e: neg eax
    *(bytes<0>*)<sym> = t386;

    // 0x141d92aa0: add eax, r10d
    *(bytes<0>*)<sym> = t387;

    // 0x141d92aa3: add eax, 0x58feba3
    *(bytes<0>*)<sym> = t388;

    // 0x141d92aa8: and eax, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x141d92ab8: and edx, 0x1c35c874
    *(bytes<0>*)<sym> = t390;

    // 0x141d92ac0: cmp r11d, esi
    *(bytes<0>*)<sym> = t391;

    // 0x141d92ac9: cmp eax, r11d
    *(bytes<0>*)<sym> = t392;

    // 0x141d92ad0: add r9d, edi
    *(bytes<0>*)<sym> = t393;

    // 0x141d92ad9: lea r14d, [r9 + r15]
    *(bytes<0>*)<sym> = t394;

    // 0x141d92ae0: and r11d, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x141d92ae3: sub r14d, edx
    *(bytes<0>*)<sym> = t396;

    // 0x141d92ae6: sub r14d, esi
    *(bytes<0>*)<sym> = t397;

    // 0x141d92ae9: and ecx, r14d
    *(bytes<0>*)<sym> = t398;

    // 0x141d92afe: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t399;

    // 0x141d92b0c: cmp r11d, r15d
    *(bytes<0>*)<sym> = t400;

    // 0x141d92b16: or edx, esi
    *(bytes<0>*)<sym> = t401;

    // 0x141d92b18: neg edx
    *(bytes<0>*)<sym> = t402;

    // 0x141d92b1a: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t403;

    // 0x141d92b26: cmp ecx, r11d
    *(bytes<0>*)<sym> = t404;

    // 0x141d92b47: movzx eax, cl
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x141d92b54: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t407;
    *(uint8_t*)0x7fff001fedbe = t408;
    *(uint8_t*)0x7fff001fedbd = t409;
    *(uint8_t*)0x7fff001fedbc = t410;
    *(uint8_t*)0x7fff001fedbb = t411;
    *(uint8_t*)0x7fff001fedba = t412;
    *(uint8_t*)0x7fff001fedb9 = t413;
    *(uint64_t*)0x7fff001fedb8 = v5862;

    // 0x141d92b6c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5888;

    // 0x141d92b90: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t414;
    *(uint8_t*)0x7fff001fedee = t415;
    *(uint8_t*)0x7fff001feded = t416;
    *(uint8_t*)0x7fff001fedec = t417;
    *(uint8_t*)0x7fff001fedeb = t418;
    *(uint8_t*)0x7fff001fedea = t419;
    *(uint8_t*)0x7fff001fede9 = t420;
    *(uint64_t*)0x7fff001fede8 = v5943;

    // 0x141d92ba5: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xc;
    *(uint8_t*)0x7fff001fedc6 = 0x9f;
    *(uint8_t*)0x7fff001fedc5 = 0x6;
    *(uint8_t*)0x7fff001fedc4 = 0x1d;
    *(uint8_t*)0x7fff001fedc3 = 0x7b;
    *(uint8_t*)0x7fff001fedc2 = 0x30;
    *(uint8_t*)0x7fff001fedc1 = 0xd2;
    *(uint64_t*)0x7fff001fedc0 = v5962;

    // 0x141d92be1: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t421;
    *(uint8_t*)0x7fff001fee06 = t422;
    *(uint8_t*)0x7fff001fee05 = t423;
    *(uint8_t*)0x7fff001fee04 = t424;
    *(uint8_t*)0x7fff001fee03 = t425;
    *(uint8_t*)0x7fff001fee02 = t426;
    *(uint8_t*)0x7fff001fee01 = t427;
    *(uint64_t*)0x7fff001fee00 = v6042;

    // 0x141d92c26: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t428;
    *(uint8_t*)0x7fff001fedf6 = t429;
    *(uint8_t*)0x7fff001fedf5 = t430;
    *(uint8_t*)0x7fff001fedf4 = t431;
    *(uint8_t*)0x7fff001fedf3 = t432;
    *(uint8_t*)0x7fff001fedf2 = t433;
    *(uint8_t*)0x7fff001fedf1 = t434;
    *(uint64_t*)0x7fff001fedf0 = v6104;

    // 0x141d92c3e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t435;
    *(uint8_t*)0x7fff001fee16 = t436;
    *(uint8_t*)0x7fff001fee15 = t437;
    *(uint8_t*)0x7fff001fee14 = t438;
    *(uint8_t*)0x7fff001fee13 = t439;
    *(uint8_t*)0x7fff001fee12 = t440;
    *(uint8_t*)0x7fff001fee11 = t441;
    *(uint64_t*)0x7fff001fee10 = v6136;

    // 0x141d92c6b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t442;
    *(uint8_t*)0x7fff001fedfe = t443;
    *(uint8_t*)0x7fff001fedfd = t444;
    *(uint8_t*)0x7fff001fedfc = t445;
    *(uint8_t*)0x7fff001fedfb = t446;
    *(uint8_t*)0x7fff001fedfa = t447;
    *(uint8_t*)0x7fff001fedf9 = t448;
    *(uint64_t*)0x7fff001fedf8 = v6185;

    // 0x141d92cc6: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6287;

    // 0x141d92cf8: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t449;
    *(uint8_t*)0x7fff001fee46 = t450;
    *(uint8_t*)0x7fff001fee45 = t451;
    *(uint8_t*)0x7fff001fee44 = t452;
    *(uint8_t*)0x7fff001fee43 = t453;
    *(uint8_t*)0x7fff001fee42 = t454;
    *(uint8_t*)0x7fff001fee41 = t455;
    *(uint64_t*)0x7fff001fee40 = v6357;

    // 0x141d92cfc: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t456;
    *(uint8_t*)0x7fff001fee4e = t457;
    *(uint8_t*)0x7fff001fee4d = t458;
    *(uint8_t*)0x7fff001fee4c = t459;
    *(uint8_t*)0x7fff001fee4b = t460;
    *(uint8_t*)0x7fff001fee4a = t461;
    *(uint8_t*)0x7fff001fee49 = t462;
    *(uint64_t*)0x7fff001fee48 = v6347;

    // 0x141d92d44: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t463;
    *(uint8_t*)0x7fff001fee76 = t464;
    *(uint8_t*)0x7fff001fee75 = t465;
    *(uint8_t*)0x7fff001fee74 = t466;
    *(uint8_t*)0x7fff001fee73 = t467;
    *(uint8_t*)0x7fff001fee72 = t468;
    *(uint8_t*)0x7fff001fee71 = t469;
    *(uint64_t*)0x7fff001fee70 = v6456;

    // 0x141d92d71: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t470;
    *(uint8_t*)0x7fff001fee8e = t471;
    *(uint8_t*)0x7fff001fee8d = t472;
    *(uint8_t*)0x7fff001fee8c = t473;
    *(uint8_t*)0x7fff001fee8b = t474;
    *(uint8_t*)0x7fff001fee8a = t475;
    *(uint8_t*)0x7fff001fee89 = t476;
    *(uint64_t*)0x7fff001fee88 = v6515;

    // 0x141d92d8e: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t477;
    *(uint8_t*)0x7fff001fef2e = t478;
    *(uint8_t*)0x7fff001fef2d = t479;
    *(uint8_t*)0x7fff001fef2c = t480;
    *(uint8_t*)0x7fff001fef2b = t481;
    *(uint8_t*)0x7fff001fef2a = t482;
    *(uint8_t*)0x7fff001fef29 = t483;
    *(uint64_t*)0x7fff001fef28 = v6550;

    // 0x141d92dae: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xd7;
    *(uint8_t*)0x7fff001fef36 = 0xff;
    *(uint8_t*)0x7fff001fef35 = 0xbe;
    *(uint8_t*)0x7fff001fef34 = 0x32;
    *(uint8_t*)0x7fff001fef33 = 0x15;
    *(uint8_t*)0x7fff001fef32 = 0x90;
    *(uint8_t*)0x7fff001fef31 = 0xb5;
    *(uint64_t*)0x7fff001fef30 = v6587;

    // 0x141d92dc9: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t484;
    *(uint8_t*)0x7fff001fef66 = t485;
    *(uint8_t*)0x7fff001fef65 = t486;
    *(uint8_t*)0x7fff001fef64 = t487;
    *(uint8_t*)0x7fff001fef63 = t488;
    *(uint8_t*)0x7fff001fef62 = t489;
    *(uint8_t*)0x7fff001fef61 = t490;
    *(uint64_t*)0x7fff001fef60 = v6622;

    // 0x141d92de2: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t491;
    *(uint8_t*)0x7fff001fefb6 = t492;
    *(uint8_t*)0x7fff001fefb5 = t493;
    *(uint8_t*)0x7fff001fefb4 = t494;
    *(uint8_t*)0x7fff001fefb3 = t495;
    *(uint8_t*)0x7fff001fefb2 = t496;
    *(uint8_t*)0x7fff001fefb1 = t497;
    *(uint64_t*)0x7fff001fefb0 = v6655;

    // 0x141d92e03: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t498;
    *(uint8_t*)0x7fff001fefde = t499;
    *(uint8_t*)0x7fff001fefdd = t500;
    *(uint8_t*)0x7fff001fefdc = t501;
    *(uint8_t*)0x7fff001fefdb = t502;
    *(uint8_t*)0x7fff001fefda = t503;
    *(uint8_t*)0x7fff001fefd9 = t504;
    *(uint64_t*)0x7fff001fefd8 = v6700;

    // 0x141d92e2a: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t505;
    *(uint8_t*)0x7fff001fefe6 = t506;
    *(uint8_t*)0x7fff001fefe5 = t507;
    *(uint8_t*)0x7fff001fefe4 = t508;
    *(uint8_t*)0x7fff001fefe3 = t509;
    *(uint8_t*)0x7fff001fefe2 = t510;
    *(uint8_t*)0x7fff001fefe1 = t511;
    *(uint64_t*)0x7fff001fefe0 = v6741;

    // 0x14040636f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x140406374;

    // 0x14040637c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = 0x140406380;

    // 0xd7ffbe321590ce50: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = 0xd0;
```
