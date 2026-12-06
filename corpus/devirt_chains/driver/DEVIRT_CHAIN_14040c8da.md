# Devirtualized pseudocode — chain driver_14040c8da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040c8da` |
| seed | `0x87c55f3e3e15f1bb` |
| insns_emulated | `3582` |
| expected_insns | `895` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a4a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 888 |
| raw mem_writes | 6288 |
| stmts after lifting | 2084 |
| constant-only writes before fold | 1182 |
| constant-only writes after fold  | 1182 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 565 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a4c
```

## CSE common sub-expressions

```
    t1 = (v4588 ^ v4584)
    t2 = (v4590 * v4584)
    t3 = (v4601 >> 0x3c)
    t4 = (v4629 >> 0x1c)
    t5 = zext<?>(v4640)
    t6 = (v4633 >> (zext<64>(extract<7:0>(v4603)) & 0x3f))
    t7 = (v4643 ^ v4597)
    t8 = (v4659 ^ v4657)
    t9 = (v4663 * v4657)
   t10 = (v4674 >> 0x3c)
   t11 = (v4683 >> 0x1c)
   t12 = zext<?>(v4694)
   t13 = (v4687 >> (zext<64>(extract<7:0>(v4676)) & 0x3f))
   t14 = (v4650 * v4584)
   t15 = (v4697 ^ v4670)
   t16 = (v4708 * v4657)
   t17 = (v4715 ^ v4704)
   t18 = (v4728 ^ v4726)
   t19 = (v4730 * v4726)
   t20 = (v4741 >> 0x3c)
   t21 = (v4750 >> 0x1c)
   t22 = zext<?>(v4761)
   t23 = (v4754 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
   t24 = (v4771 + v4719)
   t25 = (v4764 ^ v4737)
   t26 = (v4781 * v4726)
   t27 = (v4788 ^ v4704)
   t28 = (v4801 ^ v4799)
   t29 = (v4803 * v4799)
   t30 = (v4814 >> 0x3c)
   t31 = (v4823 >> 0x1c)
   t32 = zext<?>(v4834)
   t33 = (v4827 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
   t34 = (v4844 ^ v4792)
   t35 = (v4837 ^ v4810)
   t36 = (v4853 * v4799)
   t37 = (v4860 ^ v4704)
   t38 = (v4871 ^ v4864)
   t39 = (v4873 | v4846)
   t40 = concat(0x0, ((v4892 == 1) ? 0x1 : 0x0))
   t41 = (v4898 ^ v4896)
   t42 = (v4900 * v4896)
   t43 = (v4911 >> 0x3c)
   t44 = (v4920 >> 0x1c)
   t45 = zext<?>(v4931)
   t46 = (v4924 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
   t47 = (v4934 ^ v4907)
   t48 = (v4941 * v4896)
   t49 = (v4948 ^ v4704)
   t50 = concat(0x0, ((v4974 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v5026)
   t52 = (v5027 * v4773)
   t53 = (v5422 - v5034)
   t54 = (v5424 + 0x8927a)
   t55 = (v5440 + v5034)
   t56 = (v5415 - v5444)
   t57 = (v5464 ^ v5460)
   t58 = (v5466 * v5460)
   t59 = (v5477 >> 0x3c)
   t60 = (v5486 >> 0x34)
   t61 = zext<?>(v5499)
   t62 = (v5492 >> (zext<64>(extract<7:0>(v5479)) & 0x3f))
   t63 = (v5509 + v5452)
   t64 = (v5502 ^ v5473)
   t65 = (v5519 * v5460)
   t66 = (v5532 ^ v5530)
   t67 = (v5534 * v5530)
   t68 = (v5545 >> 0x3c)
   t69 = (v5554 >> 0x34)
   t70 = zext<?>(v5565)
   t71 = (v5558 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
   t72 = (v5568 ^ v5541)
   t73 = (v5575 * v5530)
   t74 = (v5582 ^ v5526)
   t75 = (v5593 ^ v5586)
   t76 = (v5604 ^ v5602)
   t77 = (v5606 * v5602)
   t78 = (v5617 >> 0x3c)
   t79 = (v5626 >> 0x34)
   t80 = zext<?>(v5639)
   t81 = (v5632 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
   t82 = (v5642 ^ v5613)
   t83 = (v5649 * v5602)
   t84 = (v5656 ^ v5526)
   t85 = (v5667 ^ v5660)
   t86 = (v5444 + v5676)
   t87 = (v5704 - v5702)
   t88 = (v5669 | v5595)
   t89 = concat(extract<63:8>(v5595), ((v5723 == 1) ? 0x1 : 0x0))
   t90 = (v5729 ^ v5727)
   t91 = (v5731 * v5727)
   t92 = (v5742 >> 0x3c)
   t93 = (v5751 >> 0x34)
   t94 = zext<?>(v5762)
   t95 = (v5755 >> (zext<64>(extract<7:0>(v5744)) & 0x3f))
   t96 = (v5765 ^ v5738)
   t97 = (v5772 * v5727)
   t98 = (v5779 ^ v5526)
   t99 = concat(0x0, ((v5812 == 1) ? 0x1 : 0x0))
  t100 = (v5462 ^ v5818)
  t101 = (v5820 * v5818)
  t102 = (v5831 >> 0x3c)
  t103 = (v5840 >> 0x34)
  t104 = zext<?>(v5851)
  t105 = (v5844 >> (zext<64>(extract<7:0>(v5833)) & 0x3f))
  t106 = (v5854 ^ v5827)
  t107 = (v5872 * v5818)
  t108 = (v5879 ^ v5526)
  t109 = (v5883 - v5444)
  t110 = (v5890 - v5676)
  t111 = (v5914 + v5906)
  t112 = (v5924 + v5702)
  t113 = (v5942 + v5934)
  t114 = (v5992 & v5988)
  t115 = (v5994 + v5994)
  t116 = (v5988 + v5990)
  t117 = (v6009 - v6001)
  t118 = (v6029 & v6027)
  t119 = (v6017 & v6027)
  t120 = (v6045 >> 0x23)
  t121 = (v5990 >> 0x22)
  t122 = zext<?>(v6061)
  t123 = (v6019 & v6027)
  t124 = concat(0x0, (((~(v6085) & ~(v6089)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v6093)
  t126 = zext<?>(v6109)
  t127 = zext<?>(v6135)
  t128 = zext<?>(v6144)
  t129 = (v6145 << 0x23)
  t130 = (v6069 - v6160)
  t131 = (v6162 + v6153)
  t132 = (v6180 + v6160)
  t133 = (v6233 - v6184)
  t134 = (v6235 + v6224)
  t135 = -(v6184)
  t136 = (v6243 - v6261)
  t137 = (v6273 + v6265)
  t138 = (v6261 + v6184)
  t139 = (v6343 - v6345)
  t140 = (v6347 + v6336)
  t141 = (v6363 + v6355)
  t142 = (v6396 - v6345)
  t143 = (v6345 + v6392)
  t144 = (v6414 - v6406)
  t145 = (v6398 - v6424)
  t146 = (v6428 - v6392)
  t147 = (v6424 + v6406)
  t148 = -(v6580)
  t149 = (v6594 & v6027)
  t150 = (v6566 & v6027)
  t151 = (v6555 >> 0x23)
  t152 = zext<?>(v6626)
  t153 = zext<?>(v6642)
  t154 = zext<?>(v6666)
  t155 = (v6667 << 0x23)
  t156 = (v6691 - v6580)
  t157 = (v6590 + v6580)
  t158 = (v6693 - v6590)
  t159 = (v6711 - v6701)
  t160 = (v6701 + v6723)
  t161 = (v6703 - v6723)
  t162 = (v6893 - v6919)
  t163 = (v6923 - v6889)
  t164 = (v6970 - v6689)
  t165 = (v7012 - v7014)
  t166 = (v7016 + v7005)
  t167 = (v7032 + v7024)
  t168 = (v6384 - v7014)
  t169 = (v7014 + v7042)
  t170 = -(v7054)
  t171 = (v7046 - v7064)
  t172 = (v7068 - v7042)
  t173 = (v7064 + v7054)
  t174 = (v7223 + v5967)
  t175 = (v7405 * v7403)
  t176 = (v7411 >> 0x20)
  t177 = (v7420 >> 0x3c)
  t178 = (v7413 >> (zext<64>(extract<7:0>(v7422)) & 0x3f))
  t179 = (v7429 ^ v7407)
  t180 = (v7438 * v7403)
  t181 = (v7445 ^ v7399)
  t182 = (v7401 << 0x30)
  t183 = (v7456 | v7295)
  t184 = (v7470 * v7449)
  t185 = -(v7472)
  t186 = (v7488 * v7449)
  t187 = (v7494 ^ v7399)
  t188 = (v7496 ^ v7490)
  t189 = (v7510 * v7449)
  t190 = (v7516 - v7512)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2050)
  t199 = extract<55:48>(v2050)
  t200 = extract<47:40>(v2050)
  t201 = extract<39:32>(v2050)
  t202 = extract<31:24>(v2050)
  t203 = extract<23:16>(v2050)
  t204 = extract<15:8>(v2050)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2058)
  t213 = extract<55:48>(v2058)
  t214 = extract<47:40>(v2058)
  t215 = extract<39:32>(v2058)
  t216 = extract<31:24>(v2058)
  t217 = extract<23:16>(v2058)
  t218 = extract<15:8>(v2058)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2051)
  t227 = extract<55:48>(v2051)
  t228 = extract<47:40>(v2051)
  t229 = extract<39:32>(v2051)
  t230 = extract<31:24>(v2051)
  t231 = extract<23:16>(v2051)
  t232 = extract<15:8>(v2051)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = extract<63:56>(v2403)
  t255 = extract<55:48>(v2403)
  t256 = extract<47:40>(v2403)
  t257 = extract<39:32>(v2403)
  t258 = extract<31:24>(v2403)
  t259 = extract<23:16>(v2403)
  t260 = extract<15:8>(v2403)
  t261 = extract<63:56>(v2059)
  t262 = extract<55:48>(v2059)
  t263 = extract<47:40>(v2059)
  t264 = extract<39:32>(v2059)
  t265 = extract<31:24>(v2059)
  t266 = extract<23:16>(v2059)
  t267 = extract<15:8>(v2059)
  t268 = extract<63:56>(v2049)
  t269 = extract<55:48>(v2049)
  t270 = extract<47:40>(v2049)
  t271 = extract<39:32>(v2049)
  t272 = extract<31:24>(v2049)
  t273 = extract<23:16>(v2049)
  t274 = extract<15:8>(v2049)
  t275 = extract<63:56>(v3399)
  t276 = extract<55:48>(v3399)
  t277 = extract<47:40>(v3399)
  t278 = extract<39:32>(v3399)
  t279 = extract<31:24>(v3399)
  t280 = extract<23:16>(v3399)
  t281 = extract<15:8>(v3399)
  t282 = extract<63:56>(v3412)
  t283 = extract<55:48>(v3412)
  t284 = extract<47:40>(v3412)
  t285 = extract<39:32>(v3412)
  t286 = extract<31:24>(v3412)
  t287 = extract<23:16>(v3412)
  t288 = extract<15:8>(v3412)
  t289 = extract<63:56>(v3425)
  t290 = extract<55:48>(v3425)
  t291 = extract<47:40>(v3425)
  t292 = extract<39:32>(v3425)
  t293 = extract<31:24>(v3425)
  t294 = extract<23:16>(v3425)
  t295 = extract<15:8>(v3425)
  t296 = extract<63:56>(v3438)
  t297 = extract<55:48>(v3438)
  t298 = extract<47:40>(v3438)
  t299 = extract<39:32>(v3438)
  t300 = extract<31:24>(v3438)
  t301 = extract<23:16>(v3438)
  t302 = extract<15:8>(v3438)
  t303 = extract<63:56>(v3453)
  t304 = extract<55:48>(v3453)
  t305 = extract<47:40>(v3453)
  t306 = extract<39:32>(v3453)
  t307 = extract<31:24>(v3453)
  t308 = extract<23:16>(v3453)
  t309 = extract<15:8>(v3453)
  t310 = extract<63:56>(v3466)
  t311 = extract<55:48>(v3466)
  t312 = extract<47:40>(v3466)
  t313 = extract<39:32>(v3466)
  t314 = extract<31:24>(v3466)
  t315 = extract<23:16>(v3466)
  t316 = extract<15:8>(v3466)
  t317 = extract<63:56>(v3479)
  t318 = extract<55:48>(v3479)
  t319 = extract<47:40>(v3479)
  t320 = extract<39:32>(v3479)
  t321 = extract<31:24>(v3479)
  t322 = extract<23:16>(v3479)
  t323 = extract<15:8>(v3479)
  t324 = extract<63:56>(v3492)
  t325 = extract<55:48>(v3492)
  t326 = extract<47:40>(v3492)
  t327 = extract<39:32>(v3492)
  t328 = extract<31:24>(v3492)
  t329 = extract<23:16>(v3492)
  t330 = extract<15:8>(v3492)
  t331 = extract<63:56>(v3505)
  t332 = extract<55:48>(v3505)
  t333 = extract<47:40>(v3505)
  t334 = extract<39:32>(v3505)
  t335 = extract<31:24>(v3505)
  t336 = extract<23:16>(v3505)
  t337 = extract<15:8>(v3505)
  t338 = extract<31:0>(v4603)
  t339 = extract<31:0>(v4676)
  t340 = extract<31:0>(v4743)
  t341 = extract<31:0>(v4816)
  t342 = extract<31:0>(v4913)
  t343 = (v4952 - v4959)
  t344 = (extract<31:0>(v4976) & extract<31:0>(v4894))
  t345 = extract<31:0>(v5479)
  t346 = extract<31:0>(v5547)
  t347 = extract<31:0>(v5619)
  t348 = extract<31:0>(v5744)
  t349 = (v5790 - v5797)
  t350 = extract<31:0>(v5833)
  t351 = extract<63:56>(v5967)
  t352 = extract<55:48>(v5967)
  t353 = extract<47:40>(v5967)
  t354 = extract<39:32>(v5967)
  t355 = extract<31:24>(v5967)
  t356 = extract<23:16>(v5967)
  t357 = extract<15:8>(v5967)
  t358 = (extract<31:0>(v6054) & 0x4c54cf0)
  t359 = (v6069 - v6038)
  t360 = (extract<31:0>(v6091) | v6061)
  t361 = (v6038 - v6031)
  t362 = (extract<31:0>(v6047) + zext<?>(v6103))
  t363 = (v6109 - v6093)
  t364 = (v6135 + 0x262a678)
  t365 = extract<63:56>(v5975)
  t366 = extract<55:48>(v5975)
  t367 = extract<47:40>(v5975)
  t368 = extract<39:32>(v5975)
  t369 = extract<31:24>(v5975)
  t370 = extract<23:16>(v5975)
  t371 = extract<15:8>(v5975)
  t372 = extract<63:56>(v6302)
  t373 = extract<55:48>(v6302)
  t374 = extract<47:40>(v6302)
  t375 = extract<39:32>(v6302)
  t376 = extract<31:24>(v6302)
  t377 = extract<23:16>(v6302)
  t378 = extract<15:8>(v6302)
  t379 = extract<63:56>(v6456)
  t380 = extract<55:48>(v6456)
  t381 = extract<47:40>(v6456)
  t382 = extract<39:32>(v6456)
  t383 = extract<31:24>(v6456)
  t384 = extract<23:16>(v6456)
  t385 = extract<15:8>(v6456)
  t386 = extract<31:0>(v6610)
  t387 = (v6603 - v6596)
  t388 = (extract<31:0>(v6610) + zext<?>(v6636))
  t389 = (v6642 - (v6626 + zext<?>(v6660)))
  t390 = extract<63:56>(v6747)
  t391 = extract<55:48>(v6747)
  t392 = extract<47:40>(v6747)
  t393 = extract<39:32>(v6747)
  t394 = extract<31:24>(v6747)
  t395 = extract<23:16>(v6747)
  t396 = extract<15:8>(v6747)
  t397 = extract<63:56>(v6951)
  t398 = extract<55:48>(v6951)
  t399 = extract<47:40>(v6951)
  t400 = extract<39:32>(v6951)
  t401 = extract<31:24>(v6951)
  t402 = extract<23:16>(v6951)
  t403 = extract<15:8>(v6951)
  t404 = extract<63:56>(v6984)
  t405 = extract<55:48>(v6984)
  t406 = extract<47:40>(v6984)
  t407 = extract<39:32>(v6984)
  t408 = extract<31:24>(v6984)
  t409 = extract<23:16>(v6984)
  t410 = extract<15:8>(v6984)
  t411 = extract<63:56>(v7096)
  t412 = extract<55:48>(v7096)
  t413 = extract<47:40>(v7096)
  t414 = extract<39:32>(v7096)
  t415 = extract<31:24>(v7096)
  t416 = extract<23:16>(v7096)
  t417 = extract<15:8>(v7096)
  t418 = extract<63:56>(v7277)
  t419 = extract<55:48>(v7277)
  t420 = extract<47:40>(v7277)
  t421 = extract<39:32>(v7277)
  t422 = extract<31:24>(v7277)
  t423 = extract<23:16>(v7277)
  t424 = extract<15:8>(v7277)
  t425 = extract<63:56>(v7317)
  t426 = extract<55:48>(v7317)
  t427 = extract<47:40>(v7317)
  t428 = extract<39:32>(v7317)
  t429 = extract<31:24>(v7317)
  t430 = extract<23:16>(v7317)
  t431 = extract<15:8>(v7317)
  t432 = extract<63:56>(v7315)
  t433 = extract<55:48>(v7315)
  t434 = extract<47:40>(v7315)
  t435 = extract<39:32>(v7315)
  t436 = extract<31:24>(v7315)
  t437 = extract<23:16>(v7315)
  t438 = extract<15:8>(v7315)
  t439 = extract<7:0>(v7463)
  t440 = (0x2 * extract<7:0>(v7463))
  t441 = (0x3 * extract<7:0>(v7463))
  t442 = (0x4 * extract<7:0>(v7463))
  t443 = (0x5 * extract<7:0>(v7463))
  t444 = (0x6 * extract<7:0>(v7463))
  t445 = (0x7 * extract<7:0>(v7463))
  t446 = (0x8 * extract<7:0>(v7463))
  t447 = (0x9 * extract<7:0>(v7463))
  t448 = (0xa * extract<7:0>(v7463))
  t449 = (0xb * extract<7:0>(v7463))
  t450 = (0xc * extract<7:0>(v7463))
  t451 = (0xd * extract<7:0>(v7463))
  t452 = (0xe * extract<7:0>(v7463))
  t453 = (0xf * extract<7:0>(v7463))
  t454 = (0x10 * extract<7:0>(v7463))
  t455 = (0x11 * extract<7:0>(v7463))
  t456 = (0x12 * extract<7:0>(v7463))
  t457 = (0x13 * extract<7:0>(v7463))
  t458 = (0x14 * extract<7:0>(v7463))
  t459 = (0x15 * extract<7:0>(v7463))
  t460 = (0x16 * extract<7:0>(v7463))
  t461 = (0x17 * extract<7:0>(v7463))
  t462 = (0x18 * extract<7:0>(v7463))
  t463 = (0x19 * extract<7:0>(v7463))
  t464 = (0x1a * extract<7:0>(v7463))
  t465 = (0x1b * extract<7:0>(v7463))
  t466 = (0x1c * extract<7:0>(v7463))
  t467 = (0x1d * extract<7:0>(v7463))
  t468 = (0x1e * extract<7:0>(v7463))
  t469 = (0x1f * extract<7:0>(v7463))
  t470 = (0x20 * extract<7:0>(v7463))
  t471 = (0x21 * extract<7:0>(v7463))
  t472 = (0x22 * extract<7:0>(v7463))
  t473 = (0x23 * extract<7:0>(v7463))
  t474 = (0x24 * extract<7:0>(v7463))
  t475 = (0x25 * extract<7:0>(v7463))
  t476 = (0x26 * extract<7:0>(v7463))
  t477 = (0x27 * extract<7:0>(v7463))
  t478 = (0x28 * extract<7:0>(v7463))
  t479 = (0x29 * extract<7:0>(v7463))
  t480 = (0x2a * extract<7:0>(v7463))
  t481 = (0x2b * extract<7:0>(v7463))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400dfb43: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cdce7b: mov rbp, rsp
    rbp = v2783;

    // 0x140cdce85: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140cdce91: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140cdce99: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x140cdcecf: mov r8, r14
    r8 = v2818;

    // 0x140cdced2: xor r8, rbx
    r8 = v2851;

    // 0x140cdced9: mov rdx, r8
    rdx = v2862;

    // 0x140cdceeb: mov rax, r8
    rax = v2862;

    // 0x140cdcf06: mov r10, r14
    r10 = v2818;

    // 0x140cdcf09: xor r10, r9
    r10 = v2920;

    // 0x140cdcf10: mov rdx, r10
    rdx = v2931;

    // 0x140cdcf17: mov r11, r10
    r11 = v2931;

    // 0x140cdcf36: mov rbx, rax
    rbx = v2971;

    // 0x140cdcf5d: mov r9, r14
    r9 = v2818;

    // 0x140cdcf60: xor r9, rax
    r9 = v3024;

    // 0x140cdcf67: mov rdx, r9
    rdx = v3046;

    // 0x140cdcf6e: mov r10, r9
    r10 = v3046;

    // 0x140cdcfa9: or rcx, r8
    rcx = v3004;

    // 0x140cdcfb9: xor r14, r8
    r14 = v3157;

    // 0x140cdcfc0: mov rdx, r14
    rdx = v3166;

    // 0x140cdcfc7: mov r10, r14
    r10 = v3166;

    // 0x140cdd005: imul rdi, r11
    rdi = v2912;

    // 0x140cdd042: mov r14, r15
    r14 = v2820;

    // 0x140cdd053: mov rax, rdx
    rax = v3343;

    // 0x140cdd056: mov r15, rdx
    r15 = v3343;

    // 0x140cdd05c: mov rdx, rax
    rdx = v3349;

    // 0x140cdd065: or rcx, r13
    rcx = v3279;

    // 0x140cdd06c: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x140cdd074: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140cdd080: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140cdd08c: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x140cdd098: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140cdd0a7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140cdd0af: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140cdd0bb: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x140cdd0ca: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x140cdd0d9: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x140cdd0e5: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140cdd0f4: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x140cdd11b: mov rdi, r10
    rdi = v3451;

    // 0x140cdd135: imul rdx, r11
    rdx = v3584;

    // 0x140cdd15b: mov rdi, r10
    rdi = v3451;

    // 0x140cdd15e: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2805;

    // 0x140cdd185: imul rdx, r11
    rdx = v3677;

    // 0x140cdd18d: mov r8, r15
    r8 = v3347;

    // 0x140cdd1d0: add rax, r10
    rax = v3779;

    // 0x140cdd1e8: imul rsi, r11
    rsi = v3814;

    // 0x140cdd1f9: add rdi, r9
    rdi = v3846;

    // 0x140cdd20a: mov rax, rbx
    rax = v3640;

    // 0x140cdd20d: mov r11, r15
    r11 = v3347;

    // 0x140cdd277: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3968;

    // 0x140cdd2cd: mov r11, qword ptr [rbp - 0x48]
    r11 = v2818;

    // 0x140cdd2d1: mov rsi, r11
    rsi = v4094;

    // 0x140cdd2d7: mov rcx, r11
    rcx = v4094;

    // 0x140cdd2e8: mov rdx, rbx
    rdx = v4121;

    // 0x140cdd2fd: add rdx, r12
    rdx = v4145;

    // 0x140cdd307: mov r15, rdi
    r15 = v4157;

    // 0x140cdd30e: add r15, rdx
    r15 = v4149;

    // 0x140cdd31e: add rax, rax
    rax = v4180;

    // 0x140cdd32b: add r8, r15
    r8 = v4195;

    // 0x140cdd32e: mov r10, r8
    r10 = v4197;

    // 0x140cdd331: sub r8, rax
    r8 = v4197;

    // 0x140cdd35b: mov rax, qword ptr [rbp - 0x40]
    rax = v4026;

    // 0x140cdd36e: imul r14, qword ptr [rbp - 0x18]
    r14 = v4084;

    // 0x140cdd383: mov rsi, r15
    rsi = v4170;

    // 0x140cdd396: mov r11, rax
    r11 = v4321;

    // 0x140cdd3e1: mov rax, r11
    rax = v4479;

    // 0x140cdd3e7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3451;

    // 0x140cdd415: add rax, rcx
    rax = v4553;

    // 0x140cdd429: mov r8, qword ptr [rbp - 0x78]
    r8 = v3453;

    // 0x140cdd42d: mov rdi, r8
    rdi = v4586;

    // 0x140cdd430: xor rdi, rax
    rdi = t1;

    // 0x140cdd433: imul rdi, rax
    rdi = t2;

    // 0x140cdd437: mov rsi, rdi
    rsi = v4597;

    // 0x140cdd43a: shr rsi, 0x3c
    rsi = t3;

    // 0x140cdd43e: mov r13, qword ptr [rbp - 0x30]
    r13 = v3328;

    // 0x140cdd44b: mov rdx, rdi
    rdx = v4597;

    // 0x140cdd450: shr rdx, cl
    rdx = t4;

    // 0x140cdd453: mov ecx, esi
    rcx = t5;

    // 0x140cdd455: shr rdx, cl
    rdx = t6;

    // 0x140cdd458: xor rdx, rdi
    rdx = t7;

    // 0x140cdd465: mov r9, r8
    r9 = v4586;

    // 0x140cdd468: mov r11, r8
    r11 = v4586;

    // 0x140cdd46b: xor r9, rdi
    r9 = t8;

    // 0x140cdd46e: imul r9, rdi
    r9 = t9;

    // 0x140cdd472: mov rsi, r9
    rsi = v4670;

    // 0x140cdd475: shr rsi, 0x3c
    rsi = t10;

    // 0x140cdd479: mov r8, r9
    r8 = v4670;

    // 0x140cdd47e: shr r8, cl
    r8 = t11;

    // 0x140cdd481: mov ecx, esi
    rcx = t12;

    // 0x140cdd483: shr r8, cl
    r8 = t13;

    // 0x140cdd486: imul rdx, rax
    rdx = t14;

    // 0x140cdd48a: xor r8, r9
    r8 = t15;

    // 0x140cdd48d: imul r8, rdi
    r8 = t16;

    // 0x140cdd491: xor r8, rdx
    r8 = t17;

    // 0x140cdd49e: mov r10, r11
    r10 = v4661;

    // 0x140cdd4a1: xor r10, r9
    r10 = t18;

    // 0x140cdd4a4: imul r10, r9
    r10 = t19;

    // 0x140cdd4a8: mov rsi, r10
    rsi = v4737;

    // 0x140cdd4ab: shr rsi, 0x3c
    rsi = t20;

    // 0x140cdd4af: mov rdi, r10
    rdi = v4737;

    // 0x140cdd4b4: shr rdi, cl
    rdi = t21;

    // 0x140cdd4b7: mov ecx, esi
    rcx = t22;

    // 0x140cdd4b9: shr rdi, cl
    rdi = t23;

    // 0x140cdd4c6: add rax, r8
    rax = t24;

    // 0x140cdd4c9: xor rdi, r10
    rdi = t25;

    // 0x140cdd4cc: imul rdi, r9
    rdi = t26;

    // 0x140cdd4d0: xor rdi, rdx
    rdi = t27;

    // 0x140cdd4dd: mov r9, r11
    r9 = v4661;

    // 0x140cdd4e0: xor r9, r8
    r9 = t28;

    // 0x140cdd4e3: imul r9, r8
    r9 = t29;

    // 0x140cdd4e7: mov rsi, r9
    rsi = v4810;

    // 0x140cdd4ea: shr rsi, 0x3c
    rsi = t30;

    // 0x140cdd4ee: mov r10, r9
    r10 = v4810;

    // 0x140cdd4f3: shr r10, cl
    r10 = t31;

    // 0x140cdd4f6: mov ecx, esi
    rcx = t32;

    // 0x140cdd4f8: shr r10, cl
    r10 = t33;

    // 0x140cdd505: xor rcx, rdi
    rcx = t34;

    // 0x140cdd508: xor r10, r9
    r10 = t35;

    // 0x140cdd50b: imul r10, r8
    r10 = t36;

    // 0x140cdd50f: xor r10, rdx
    r10 = t37;

    // 0x140cdd51c: xor rsi, r10
    rsi = t38;

    // 0x140cdd522: or rsi, rcx
    rsi = t39;

    // 0x140cdd525: sete r10b
    r10 = t40;

    // 0x140cdd533: mov r8, r11
    r8 = v4661;

    // 0x140cdd536: xor r8, rdi
    r8 = t41;

    // 0x140cdd539: imul r8, rdi
    r8 = t42;

    // 0x140cdd53d: mov rsi, r8
    rsi = v4907;

    // 0x140cdd540: shr rsi, 0x3c
    rsi = t43;

    // 0x140cdd544: mov r9, r8
    r9 = v4907;

    // 0x140cdd549: shr r9, cl
    r9 = t44;

    // 0x140cdd54c: mov ecx, esi
    rcx = t45;

    // 0x140cdd54e: shr r9, cl
    r9 = t46;

    // 0x140cdd551: xor r9, r8
    r9 = t47;

    // 0x140cdd554: imul r9, rdi
    r9 = t48;

    // 0x140cdd558: xor r9, rdx
    r9 = t49;

    // 0x140cdd56a: sete dil
    rdi = t50;

    // 0x140cdd578: mov r11, qword ptr [rbp - 0x70]
    r11 = v3801;

    // 0x140cdd57c: mov r9, r11
    r9 = v4980;

    // 0x140cdd57f: xor r9, r8
    r9 = v4978;

    // 0x140cdd586: mov rsi, r9
    rsi = v4991;

    // 0x140cdd58d: mov rdx, r9
    rdx = v4991;

    // 0x140cdd59d: and edi, r10d
    rdi = t51;

    // 0x140cdd5a0: imul rdi, rax
    rdi = t52;

    // 0x140cdd5b5: mov r8, r11
    r8 = v4980;

    // 0x140cdd5b8: xor r8, rax
    r8 = v5049;

    // 0x140cdd5bf: mov rsi, r8
    rsi = v5060;

    // 0x140cdd5c6: mov r9, r8
    r9 = v5060;

    // 0x140cdd5f4: mov r9, r11
    r9 = v4980;

    // 0x140cdd5f7: xor r9, r8
    r9 = v5120;

    // 0x140cdd5fe: mov rsi, r9
    rsi = v5131;

    // 0x140cdd605: mov r10, r9
    r10 = v5131;

    // 0x140cdd62c: mov r10, rcx
    r10 = v5191;

    // 0x140cdd640: mov r8, r11
    r8 = v4980;

    // 0x140cdd643: xor r8, rax
    r8 = v5211;

    // 0x140cdd64a: mov rsi, r8
    rsi = v5222;

    // 0x140cdd651: mov r9, r8
    r9 = v5222;

    // 0x140cdd689: mov rax, qword ptr [rbp - 0x10]
    rax = v3298;

    // 0x140cdd68f: mov r8, rcx
    r8 = v5320;

    // 0x140cdd699: mov r15, qword ptr [rbp - 0x18]
    r15 = v3251;

    // 0x140cdd6ae: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2818;

    // 0x140cdd6b2: xor rdx, rax
    rdx = v5360;

    // 0x140cdd6b9: mov rsi, rdx
    rsi = v5371;

    // 0x140cdd6c0: mov r10, rdx
    r10 = v5371;

    // 0x140cdd6ca: shr r10, cl
    r10 = v5388;

    // 0x140cdd6e2: sub rsi, rdi
    rsi = t53;

    // 0x140cdd6e5: add rsi, 0x8927a
    rsi = t54;

    // 0x140cdd6ec: imul rsi, r8
    rsi = v5432;

    // 0x140cdd6f0: add rsi, rdi
    rsi = t55;

    // 0x140cdd6f3: sub r10, rsi
    r10 = t56;

    // 0x140cdd700: mov r12, qword ptr [rbp - 0x38]
    r12 = v3492;

    // 0x140cdd704: mov r8, r12
    r8 = v5462;

    // 0x140cdd707: xor r8, rdi
    r8 = t57;

    // 0x140cdd70a: imul r8, rdi
    r8 = t58;

    // 0x140cdd70e: mov rax, r8
    rax = v5473;

    // 0x140cdd711: shr rax, 0x3c
    rax = t59;

    // 0x140cdd715: mov rdx, r8
    rdx = v5473;

    // 0x140cdd71d: shr rdx, cl
    rdx = t60;

    // 0x140cdd720: mov ecx, eax
    rcx = t61;

    // 0x140cdd722: shr rdx, cl
    rdx = t62;

    // 0x140cdd72f: add r9, r10
    r9 = t63;

    // 0x140cdd732: xor rdx, r8
    rdx = t64;

    // 0x140cdd735: imul rdx, rdi
    rdx = t65;

    // 0x140cdd743: mov r8, r12
    r8 = v5462;

    // 0x140cdd746: xor r8, rdi
    r8 = t66;

    // 0x140cdd749: imul r8, rdi
    r8 = t67;

    // 0x140cdd74d: mov rax, r8
    rax = v5541;

    // 0x140cdd750: shr rax, 0x3c
    rax = t68;

    // 0x140cdd754: mov r11, r8
    r11 = v5541;

    // 0x140cdd759: shr r11, cl
    r11 = t69;

    // 0x140cdd75c: mov ecx, eax
    rcx = t70;

    // 0x140cdd75e: shr r11, cl
    r11 = t71;

    // 0x140cdd761: xor r11, r8
    r11 = t72;

    // 0x140cdd764: imul r11, rdi
    r11 = t73;

    // 0x140cdd768: xor r11, rdx
    r11 = t74;

    // 0x140cdd775: xor r10, r11
    r10 = t75;

    // 0x140cdd782: mov r8, r12
    r8 = v5462;

    // 0x140cdd785: xor r8, r14
    r8 = t76;

    // 0x140cdd788: imul r8, r14
    r8 = t77;

    // 0x140cdd78c: mov rax, r8
    rax = v5613;

    // 0x140cdd78f: shr rax, 0x3c
    rax = t78;

    // 0x140cdd793: mov r11, r8
    r11 = v5613;

    // 0x140cdd79a: shr r11, cl
    r11 = t79;

    // 0x140cdd79d: mov ecx, eax
    rcx = t80;

    // 0x140cdd79f: shr r11, cl
    r11 = t81;

    // 0x140cdd7a2: xor r11, r8
    r11 = t82;

    // 0x140cdd7a5: imul r11, r14
    r11 = t83;

    // 0x140cdd7a9: xor r11, rdx
    r11 = t84;

    // 0x140cdd7b6: xor rax, r11
    rax = t85;

    // 0x140cdd7b9: imul r9, r15
    r9 = v5511;

    // 0x140cdd7c0: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3279;

    // 0x140cdd7cd: lea r15, [rsi + r9]
    r15 = t86;

    // 0x140cdd7db: sub r8, r15
    r8 = t87;

    // 0x140cdd7e2: or rax, r10
    rax = t88;

    // 0x140cdd7e5: sete r10b
    r10 = t89;

    // 0x140cdd7f3: mov r14, r12
    r14 = v5462;

    // 0x140cdd7f6: xor r14, r11
    r14 = t90;

    // 0x140cdd7f9: imul r14, r11
    r14 = t91;

    // 0x140cdd7fd: mov rax, r14
    rax = v5738;

    // 0x140cdd800: shr rax, 0x3c
    rax = t92;

    // 0x140cdd804: mov r13, r14
    r13 = v5738;

    // 0x140cdd809: shr r13, cl
    r13 = t93;

    // 0x140cdd80c: mov ecx, eax
    rcx = t94;

    // 0x140cdd80e: shr r13, cl
    r13 = t95;

    // 0x140cdd811: xor r13, r14
    r13 = t96;

    // 0x140cdd814: imul r13, r11
    r13 = t97;

    // 0x140cdd81b: xor r13, rdx
    r13 = t98;

    // 0x140cdd82d: sete cl
    rcx = t99;

    // 0x140cdd830: mov r10, rcx
    r10 = v5814;

    // 0x140cdd83d: xor r12, r11
    r12 = t100;

    // 0x140cdd840: imul r12, r11
    r12 = t101;

    // 0x140cdd844: mov rax, r12
    rax = v5827;

    // 0x140cdd847: shr rax, 0x3c
    rax = t102;

    // 0x140cdd84b: mov r13, r12
    r13 = v5827;

    // 0x140cdd850: shr r13, cl
    r13 = t103;

    // 0x140cdd853: mov ecx, eax
    rcx = t104;

    // 0x140cdd855: shr r13, cl
    r13 = t105;

    // 0x140cdd85e: mov rbx, r10
    rbx = v5863;

    // 0x140cdd861: xor r13, r12
    r13 = t106;

    // 0x140cdd864: imul r13, r11
    r13 = t107;

    // 0x140cdd868: xor r13, rdx
    r13 = t108;

    // 0x140cdd86b: sub r13, rsi
    r13 = t109;

    // 0x140cdd86e: sub r13, r9
    r13 = t110;

    // 0x140cdd871: sub r13, r8
    r13 = v5898;

    // 0x140cdd87e: add rcx, r13
    rcx = t111;

    // 0x140cdd881: mov rax, qword ptr [rbp - 0x28]
    rax = v3386;

    // 0x140cdd885: add rax, r15
    rax = t112;

    // 0x140cdd888: add rax, r8
    rax = v5926;

    // 0x140cdd895: add rdx, rax
    rdx = t113;

    // 0x140cdd8a0: add rdx, rcx
    rdx = v5944;

    // 0x140cdd8a3: mov r10, rdx
    r10 = v5967;

    // 0x140cdd8b4: mov rax, qword ptr [rbp - 0xc8]
    rax = v3425;

    // 0x140cdd8bb: mov rcx, rax
    rcx = v5990;

    // 0x140cdd8be: and rcx, rdx
    rcx = t114;

    // 0x140cdd8c1: add rcx, rcx
    rcx = t115;

    // 0x140cdd8c4: add rdx, rax
    rdx = t116;

    // 0x140cdd8c7: mov rdi, rdx
    rdi = v6009;

    // 0x140cdd8ca: sub rdx, rcx
    rdx = t117;

    // 0x140cdd8d7: mov r8, rax
    r8 = v5990;

    // 0x140cdd8da: and r8, rsi
    r8 = t118;

    // 0x140cdd8dd: and rdi, rsi
    rdi = t119;

    // 0x140cdd8e0: mov rcx, rax
    rcx = v5990;

    // 0x140cdd8e3: shr rcx, 0x23
    rcx = t120;

    // 0x140cdd8e7: shr rax, 0x22
    rax = t121;

    // 0x140cdd8eb: and eax, 0x4c54cf0
    rax = t122;

    // 0x140cdd8f0: and rdx, rsi
    rdx = t123;

    // 0x140cdd8f9: seta r9b
    r9 = t124;

    // 0x140cdd8fd: or r9d, eax
    r9 = t125;

    // 0x140cdd903: adc ecx, 0
    rcx = t126;

    // 0x140cdd906: mov rax, qword ptr [rbp - 0xb0]
    rax = v3997;

    // 0x140cdd90d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4282;

    // 0x140cdd911: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4565;

    // 0x140cdd91c: sub ecx, r9d
    rcx = t127;

    // 0x140cdd91f: add ecx, 0x262a678
    rcx = t128;

    // 0x140cdd925: shl rcx, 0x23
    rcx = t129;

    // 0x140cdd929: mov rax, qword ptr [rbp - 0xd8]
    rax = v3399;

    // 0x140cdd930: sub rdx, rax
    rdx = t130;

    // 0x140cdd933: add rdx, rcx
    rdx = t131;

    // 0x140cdd936: mov r15, qword ptr [rbp - 0x88]
    r15 = v5320;

    // 0x140cdd93d: imul rdx, r15
    rdx = v6170;

    // 0x140cdd941: add rdx, rax
    rdx = t132;

    // 0x140cdd944: mov rax, qword ptr [rbp - 0x30]
    rax = v3328;

    // 0x140cdd950: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3616;

    // 0x140cdd957: mov rdi, r11
    rdi = v6211;

    // 0x140cdd96a: mov r14, rax
    r14 = v6192;

    // 0x140cdd96d: mov r8, qword ptr [rbp - 0x50]
    r8 = v3451;

    // 0x140cdd971: sub r8, rdx
    r8 = t133;

    // 0x140cdd974: add r8, rcx
    r8 = t134;

    // 0x140cdd977: sub rdi, rdx
    rdi = t135;

    // 0x140cdd97a: mov rax, qword ptr [rbp - 0x18]
    rax = v5342;

    // 0x140cdd97e: imul rdi, rax
    rdi = v6251;

    // 0x140cdd982: sub r8, rdi
    r8 = t136;

    // 0x140cdd98f: add r9, r8
    r9 = t137;

    // 0x140cdd992: add rdi, rdx
    rdi = t138;

    // 0x140cdd995: or rbx, qword ptr [rbp - 0x10]
    rbx = v5684;

    // 0x140cdd99d: add rdi, r9
    rdi = v6283;

    // 0x140cdd9a0: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x140cdd9bd: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2805;

    // 0x140cdd9c1: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3412;

    // 0x140cdd9c8: sub rdi, r8
    rdi = t139;

    // 0x140cdd9cb: add rdi, rdx
    rdi = t140;

    // 0x140cdd9d8: add rdx, rdi
    rdx = t141;

    // 0x140cdd9f5: imul rdx, r15
    rdx = v6365;

    // 0x140cdd9f9: mov rdi, r9
    rdi = v6384;

    // 0x140cdd9fc: sub rdi, r8
    rdi = t142;

    // 0x140cdd9ff: add r8, rdx
    r8 = t143;

    // 0x140cdda02: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3479;

    // 0x140cdda09: sub r10, r8
    r10 = t144;

    // 0x140cdda0c: imul r10, rax
    r10 = v6416;

    // 0x140cdda10: sub rdi, r10
    rdi = t145;

    // 0x140cdda13: sub rdi, rdx
    rdi = t146;

    // 0x140cdda16: add r10, r8
    r10 = t147;

    // 0x140cdda1d: add r10, rdi
    r10 = v6444;

    // 0x140cdda25: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3011;

    // 0x140cdda29: or rcx, qword ptr [rbp - 0x80]
    rcx = v3330;

    // 0x140cdda2d: or rcx, qword ptr [rbp - 0x108]
    rcx = v3128;

    // 0x140cdda34: or rcx, qword ptr [rbp - 0x100]
    rcx = v3234;

    // 0x140cdda3b: mov rax, qword ptr [rbp - 0xf8]
    rax = v3438;

    // 0x140cdda42: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3531;

    // 0x140cdda49: sub rax, rdi
    rax = v6498;

    // 0x140cdda4c: or rcx, rbx
    rcx = v6291;

    // 0x140cdda57: add rax, rdi
    rax = v6500;

    // 0x140cdda62: mov r8, r11
    r8 = v6211;

    // 0x140cdda65: mov rdx, r11
    rdx = v6211;

    // 0x140cdda68: mov r14, qword ptr [rbp - 0x38]
    r14 = v3492;

    // 0x140cdda6c: or rdx, r14
    rdx = v6555;

    // 0x140cdda6f: lea rdi, [r11 + r14]
    rdi = v6555;

    // 0x140cdda73: mov rax, rdi
    rax = v6564;

    // 0x140cdda79: mov r10, qword ptr [rbp - 0x48]
    r10 = v2818;

    // 0x140cdda7d: mov rdx, r10
    rdx = v6576;

    // 0x140cdda80: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3453;

    // 0x140cdda84: sub rdx, rcx
    rdx = t148;

    // 0x140cdda87: imul rdx, r15
    rdx = v6582;

    // 0x140cdda8b: mov r11, r14
    r11 = v6555;

    // 0x140cdda8e: and r11, rsi
    r11 = t149;

    // 0x140cdda91: and rax, rsi
    rax = t150;

    // 0x140cdda94: shr r14, 0x23
    r14 = t151;

    // 0x140cdda9f: or r13d, r14d
    r13 = t152;

    // 0x140cddaa5: adc r8d, r14d
    r8 = t153;

    // 0x140cddaae: sbb r8d, r13d
    r8 = t154;

    // 0x140cddab1: shl r8, 0x23
    r8 = t155;

    // 0x140cddab5: or r8, rdi
    r8 = v6675;

    // 0x140cddab8: mov r14, r8
    r14 = v6682;

    // 0x140cddabb: mov rsi, r9
    rsi = v6384;

    // 0x140cddabe: sub rsi, rcx
    rsi = t156;

    // 0x140cddac1: lea rdi, [rdx + rcx]
    rdi = t157;

    // 0x140cddac5: sub rsi, rdx
    rsi = t158;

    // 0x140cddac8: mov rdx, r8
    rdx = v6682;

    // 0x140cddacb: sub rdx, rdi
    rdx = t159;

    // 0x140cddace: mov r8, qword ptr [rbp - 0x18]
    r8 = v5342;

    // 0x140cddad2: imul rdx, r8
    rdx = v6713;

    // 0x140cddad6: add rdi, rdx
    rdi = t160;

    // 0x140cddad9: sub rsi, rdx
    rsi = t161;

    // 0x140cddae0: add rsi, rdi
    rsi = v6727;

    // 0x140cddaeb: mov rdx, r10
    rdx = v6576;

    // 0x140cddaee: mov rax, qword ptr [rbp - 0x70]
    rax = v3801;

    // 0x140cddaf2: sub rdx, rax
    rdx = v6766;

    // 0x140cddb03: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5289;

    // 0x140cddb0c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3330;

    // 0x140cddb10: or rsi, r8
    rsi = v6721;

    // 0x140cddb13: or rsi, rcx
    rsi = v6806;

    // 0x140cddb1a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4479;

    // 0x140cddb21: sub rcx, rax
    rcx = v6824;

    // 0x140cddb24: sub rcx, rsi
    rcx = v6826;

    // 0x140cddb27: add rsi, rax
    rsi = v6768;

    // 0x140cddb2e: add rcx, rsi
    rcx = v6842;

    // 0x140cddb39: mov rdx, r10
    rdx = v6576;

    // 0x140cddb3c: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3518;

    // 0x140cddb46: imul rdx, r15
    rdx = v6877;

    // 0x140cddb4a: mov rdi, rdx
    rdi = v6885;

    // 0x140cddb4d: mov rdx, r9
    rdx = v6384;

    // 0x140cddb56: mov r11, qword ptr [rbp - 0x118]
    r11 = v3466;

    // 0x140cddb5d: sub r11, rsi
    r11 = v6909;

    // 0x140cddb60: imul r11, r8
    r11 = v6911;

    // 0x140cddb64: sub rdx, r11
    rdx = t162;

    // 0x140cddb67: sub rdx, rdi
    rdx = t163;

    // 0x140cddb6a: add r11, rsi
    r11 = v6919;

    // 0x140cddb71: add r11, rdx
    r11 = v6939;

    // 0x140cddb7c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3492;

    // 0x140cddb80: sub rdx, r14
    rdx = t164;

    // 0x140cddb88: add rdx, r14
    rdx = v6689;

    // 0x140cddba1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2805;

    // 0x140cddba5: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3505;

    // 0x140cddbac: sub rsi, rdi
    rsi = t165;

    // 0x140cddbaf: add rsi, rdx
    rsi = t166;

    // 0x140cddbbc: add rdx, rsi
    rdx = t167;

    // 0x140cddbbf: imul rdx, r15
    rdx = v7034;

    // 0x140cddbc3: sub r9, rdi
    r9 = t168;

    // 0x140cddbc6: lea rsi, [rdi + rdx]
    rsi = t169;

    // 0x140cddbca: sub rax, rsi
    rax = t170;

    // 0x140cddbcd: imul rax, r8
    rax = v7056;

    // 0x140cddbd1: sub r9, rax
    r9 = t171;

    // 0x140cddbd4: sub r9, rdx
    r9 = t172;

    // 0x140cddbdb: add rax, rsi
    rax = t173;

    // 0x140cddbde: add rax, r9
    rax = v7088;

    // 0x140cddbf3: mov rdi, r15
    rdi = v6178;

    // 0x140cddbf6: imul rcx, r15
    rcx = v7115;

    // 0x140cddc04: imul rdi, rax
    rdi = v7123;

    // 0x140cddc15: imul rdx, r8
    rdx = v7131;

    // 0x140cddc2e: sub rdi, rsi
    rdi = v7143;

    // 0x140cddc31: mov rax, rdi
    rax = v7165;

    // 0x140cddc4d: add rcx, rsi
    rcx = v7197;

    // 0x140cddc50: add rcx, rdi
    rcx = v7205;

    // 0x140cddc60: add rdx, qword ptr [rbp - 0x28]
    rdx = t174;

    // 0x140cddc6b: pop rbp
    rbp = v2057;

    // 0x14041fc71: mov rsp, r12
    rsp = v6310;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6302;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6456;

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
    rsi = v6532;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6747;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6854;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6951;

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
    rdi = v6984;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7096;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7271;

    // 0x14014ff7b: mov rax, rcx
    rax = v7265;

    // 0x14014ff88: mov r10, rsi
    r10 = v7399;

    // 0x14014ff8b: imul r10, r8
    r10 = t175;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7407;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t176;

    // 0x14014ff96: mov rcx, r10
    rcx = v7407;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t177;

    // 0x14014ff9d: shr rbx, cl
    rbx = t178;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7321;

    // 0x14014ffa3: xor rbx, r10
    rbx = t179;

    // 0x14014ffa6: imul rbx, r8
    rbx = t180;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t181;

    // 0x14014ffad: shl rax, 0x30
    rax = t182;

    // 0x14014ffb1: or rax, r9
    rax = t183;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t184;

    // 0x14014ffc9: neg rcx
    rcx = t185;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t186;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t187;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t188;

    // 0x14014fff8: imul rdx, rbx
    rdx = t189;

    // 0x140150003: sub r9, rdx
    r9 = t190;

    // 0x140150006: mov rdx, rax
    rdx = v7463;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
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
    *(uint8_t*)0x7fff001fee77 = t198;
    *(uint8_t*)0x7fff001fee76 = t199;
    *(uint8_t*)0x7fff001fee75 = t200;
    *(uint8_t*)0x7fff001fee74 = t201;
    *(uint8_t*)0x7fff001fee73 = t202;
    *(uint8_t*)0x7fff001fee72 = t203;
    *(uint8_t*)0x7fff001fee71 = t204;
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
    *(uint8_t*)0x7fff001fee97 = t205;
    *(uint8_t*)0x7fff001fee96 = t206;
    *(uint8_t*)0x7fff001fee95 = t207;
    *(uint8_t*)0x7fff001fee94 = t208;
    *(uint8_t*)0x7fff001fee93 = t209;
    *(uint8_t*)0x7fff001fee92 = t210;
    *(uint8_t*)0x7fff001fee91 = t211;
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
    *(uint8_t*)0x7fff001feecf = t212;
    *(uint8_t*)0x7fff001feece = t213;
    *(uint8_t*)0x7fff001feecd = t214;
    *(uint8_t*)0x7fff001feecc = t215;
    *(uint8_t*)0x7fff001feecb = t216;
    *(uint8_t*)0x7fff001feeca = t217;
    *(uint8_t*)0x7fff001feec9 = t218;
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
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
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
    *(uint8_t*)0x7fff001fef2f = t226;
    *(uint8_t*)0x7fff001fef2e = t227;
    *(uint8_t*)0x7fff001fef2d = t228;
    *(uint8_t*)0x7fff001fef2c = t229;
    *(uint8_t*)0x7fff001fef2b = t230;
    *(uint8_t*)0x7fff001fef2a = t231;
    *(uint8_t*)0x7fff001fef29 = t232;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t233;
    *(uint8_t*)0x7fff001fef3e = t234;
    *(uint8_t*)0x7fff001fef3d = t235;
    *(uint8_t*)0x7fff001fef3c = t236;
    *(uint8_t*)0x7fff001fef3b = t237;
    *(uint8_t*)0x7fff001fef3a = t238;
    *(uint8_t*)0x7fff001fef39 = t239;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t240;
    *(uint8_t*)0x7fff001fef46 = t241;
    *(uint8_t*)0x7fff001fef45 = t242;
    *(uint8_t*)0x7fff001fef44 = t243;
    *(uint8_t*)0x7fff001fef43 = t244;
    *(uint8_t*)0x7fff001fef42 = t245;
    *(uint8_t*)0x7fff001fef41 = t246;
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
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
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
    *(uint8_t*)0x7fff001fef97 = t254;
    *(uint8_t*)0x7fff001fef96 = t255;
    *(uint8_t*)0x7fff001fef95 = t256;
    *(uint8_t*)0x7fff001fef94 = t257;
    *(uint8_t*)0x7fff001fef93 = t258;
    *(uint8_t*)0x7fff001fef92 = t259;
    *(uint8_t*)0x7fff001fef91 = t260;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t261;
    *(uint8_t*)0x7fff001fef9e = t262;
    *(uint8_t*)0x7fff001fef9d = t263;
    *(uint8_t*)0x7fff001fef9c = t264;
    *(uint8_t*)0x7fff001fef9b = t265;
    *(uint8_t*)0x7fff001fef9a = t266;
    *(uint8_t*)0x7fff001fef99 = t267;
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
    *(uint8_t*)0x7fff001fefb7 = t268;
    *(uint8_t*)0x7fff001fefb6 = t269;
    *(uint8_t*)0x7fff001fefb5 = t270;
    *(uint8_t*)0x7fff001fefb4 = t271;
    *(uint8_t*)0x7fff001fefb3 = t272;
    *(uint8_t*)0x7fff001fefb2 = t273;
    *(uint8_t*)0x7fff001fefb1 = t274;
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

    // 0x14040c8f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400dfb54: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400dfb62: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400dfb77: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140cdce7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cdce8d: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x140cdcf4b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3011;

    // 0x140cdcf59: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x140cdcf71: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x140cdcf87: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2993;

    // 0x140cdcfa0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3128;

    // 0x140cdcfeb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cdcff1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3234;

    // 0x140cdd016: cmp r15, rax
    *(bytes<0>*)<sym> = 0xde50590ac29d1c06;

    // 0x140cdd029: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb04246f3c2a7fe0;

    // 0x140cdd02f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3298;

    // 0x140cdd03f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb04246f3c2a7fdf;

    // 0x140cdd048: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3330;

    // 0x140cdd070: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3386;

    // 0x140cdd079: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t275;
    *(uint8_t*)0x7fff001fed5e = t276;
    *(uint8_t*)0x7fff001fed5d = t277;
    *(uint8_t*)0x7fff001fed5c = t278;
    *(uint8_t*)0x7fff001fed5b = t279;
    *(uint8_t*)0x7fff001fed5a = t280;
    *(uint8_t*)0x7fff001fed59 = t281;
    *(uint64_t*)0x7fff001fed58 = v3399;

    // 0x140cdd085: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t282;
    *(uint8_t*)0x7fff001fed56 = t283;
    *(uint8_t*)0x7fff001fed55 = t284;
    *(uint8_t*)0x7fff001fed54 = t285;
    *(uint8_t*)0x7fff001fed53 = t286;
    *(uint8_t*)0x7fff001fed52 = t287;
    *(uint8_t*)0x7fff001fed51 = t288;
    *(uint64_t*)0x7fff001fed50 = v3412;

    // 0x140cdd091: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t289;
    *(uint8_t*)0x7fff001fed6e = t290;
    *(uint8_t*)0x7fff001fed6d = t291;
    *(uint8_t*)0x7fff001fed6c = t292;
    *(uint8_t*)0x7fff001fed6b = t293;
    *(uint8_t*)0x7fff001fed6a = t294;
    *(uint8_t*)0x7fff001fed69 = t295;
    *(uint64_t*)0x7fff001fed68 = v3425;

    // 0x140cdd0a0: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t296;
    *(uint8_t*)0x7fff001fed3e = t297;
    *(uint8_t*)0x7fff001fed3d = t298;
    *(uint8_t*)0x7fff001fed3c = t299;
    *(uint8_t*)0x7fff001fed3b = t300;
    *(uint8_t*)0x7fff001fed3a = t301;
    *(uint8_t*)0x7fff001fed39 = t302;
    *(uint64_t*)0x7fff001fed38 = v3438;

    // 0x140cdd0b7: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t303;
    *(uint8_t*)0x7fff001fedbe = t304;
    *(uint8_t*)0x7fff001fedbd = t305;
    *(uint8_t*)0x7fff001fedbc = t306;
    *(uint8_t*)0x7fff001fedbb = t307;
    *(uint8_t*)0x7fff001fedba = t308;
    *(uint8_t*)0x7fff001fedb9 = t309;
    *(uint64_t*)0x7fff001fedb8 = v3453;

    // 0x140cdd0c3: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t310;
    *(uint8_t*)0x7fff001fed1e = t311;
    *(uint8_t*)0x7fff001fed1d = t312;
    *(uint8_t*)0x7fff001fed1c = t313;
    *(uint8_t*)0x7fff001fed1b = t314;
    *(uint8_t*)0x7fff001fed1a = t315;
    *(uint8_t*)0x7fff001fed19 = t316;
    *(uint64_t*)0x7fff001fed18 = v3466;

    // 0x140cdd0d2: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t317;
    *(uint8_t*)0x7fff001fed4e = t318;
    *(uint8_t*)0x7fff001fed4d = t319;
    *(uint8_t*)0x7fff001fed4c = t320;
    *(uint8_t*)0x7fff001fed4b = t321;
    *(uint8_t*)0x7fff001fed4a = t322;
    *(uint8_t*)0x7fff001fed49 = t323;
    *(uint64_t*)0x7fff001fed48 = v3479;

    // 0x140cdd0e1: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t324;
    *(uint8_t*)0x7fff001fedfe = t325;
    *(uint8_t*)0x7fff001fedfd = t326;
    *(uint8_t*)0x7fff001fedfc = t327;
    *(uint8_t*)0x7fff001fedfb = t328;
    *(uint8_t*)0x7fff001fedfa = t329;
    *(uint8_t*)0x7fff001fedf9 = t330;
    *(uint64_t*)0x7fff001fedf8 = v3492;

    // 0x140cdd0ed: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t331;
    *(uint8_t*)0x7fff001fed16 = t332;
    *(uint8_t*)0x7fff001fed15 = t333;
    *(uint8_t*)0x7fff001fed14 = t334;
    *(uint8_t*)0x7fff001fed13 = t335;
    *(uint8_t*)0x7fff001fed12 = t336;
    *(uint8_t*)0x7fff001fed11 = t337;
    *(uint64_t*)0x7fff001fed10 = v3505;

    // 0x140cdd0fc: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xf;
    *(uint8_t*)0x7fff001fed26 = 0xfb;
    *(uint8_t*)0x7fff001fed25 = 0xcd;
    *(uint8_t*)0x7fff001fed24 = 0x16;
    *(uint8_t*)0x7fff001fed23 = 0x5c;
    *(uint8_t*)0x7fff001fed22 = 0xcd;
    *(uint8_t*)0x7fff001fed21 = 0x44;
    *(uint64_t*)0x7fff001fed20 = v3518;

    // 0x140cdd107: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3531;

    // 0x140cdd11e: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v3451;

    // 0x140cdd147: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3616;

    // 0x140cdd189: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3251;

    // 0x140cdd1e1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3801;

    // 0x140cdd206: mov qword ptr [rax + rdi], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3801;

    // 0x140cdd243: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x24;
    *(uint8_t*)0x7fff001fedce = 0xb3;
    *(uint8_t*)0x7fff001fedcd = 0x7b;
    *(uint8_t*)0x7fff001fedcc = 0x34;
    *(uint32_t*)0x7fff001fedcc = 0x24b37b34;

    // 0x140cdd246: mov dword ptr [rdx + r15], ecx
    *(uint8_t*)0x7fff001fed03 = 0x24;
    *(uint8_t*)0x7fff001fed02 = 0xb3;
    *(uint8_t*)0x7fff001fed01 = 0x7b;
    *(uint8_t*)0x7fff001fed00 = 0x34;
    *(uint32_t*)0x7fff001fed00 = 0x24b37b34;

    // 0x140cdd27f: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3997;

    // 0x140cdd296: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4026;

    // 0x140cdd2a4: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x73;
    *(uint8_t*)0x7fff001fee06 = 0xdf;
    *(uint8_t*)0x7fff001fee05 = 0x9c;
    *(uint8_t*)0x7fff001fee04 = 0x6c;
    *(uint8_t*)0x7fff001fee03 = 0xe1;
    *(uint8_t*)0x7fff001fee02 = 0x15;
    *(uint8_t*)0x7fff001fee01 = 0xa9;
    *(uint64_t*)0x7fff001fee00 = v3328;

    // 0x140cdd2ef: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x140cdd363: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4282;

    // 0x140cdd367: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3279;

    // 0x140cdd39f: cmp r12, rdx
    *(bytes<0>*)<sym> = v4145;

    // 0x140cdd3a5: cmp rax, rdx
    *(bytes<0>*)<sym> = v4321;

    // 0x140cdd3bd: cmp r10, rsi
    *(bytes<0>*)<sym> = v4339;

    // 0x140cdd3c6: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cdd3da: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x3e;
    *(uint8_t*)0x7fff001fed76 = 0x74;
    *(uint8_t*)0x7fff001fed75 = 0x9b;
    *(uint8_t*)0x7fff001fed74 = 0xe7;
    *(uint8_t*)0x7fff001fed73 = 0x87;
    *(uint8_t*)0x7fff001fed72 = 0x8d;
    *(uint8_t*)0x7fff001fed71 = 0xcd;
    *(uint64_t*)0x7fff001fed70 = v4479;

    // 0x140cdd418: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x14;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v4565;

    // 0x140cdd453: mov ecx, esi
    *(bytes<0>*)<sym> = t338;

    // 0x140cdd481: mov ecx, esi
    *(bytes<0>*)<sym> = t339;

    // 0x140cdd4b7: mov ecx, esi
    *(bytes<0>*)<sym> = t340;

    // 0x140cdd4f6: mov ecx, esi
    *(bytes<0>*)<sym> = t341;

    // 0x140cdd54c: mov ecx, esi
    *(bytes<0>*)<sym> = t342;

    // 0x140cdd567: cmp r9, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x140cdd59d: and edi, r10d
    *(bytes<0>*)<sym> = t344;

    // 0x140cdd62f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xcb;
    *(uint8_t*)0x7fff001fed9d = 0xa7;
    *(uint8_t*)0x7fff001fed9c = 0x4e;
    *(uint8_t*)0x7fff001fed9b = 0xc3;
    *(uint8_t*)0x7fff001fed9a = 0x1a;
    *(uint8_t*)0x7fff001fed99 = 0xf3;
    *(uint64_t*)0x7fff001fed98 = v5191;

    // 0x140cdd67a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5289;

    // 0x140cdd692: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5320;

    // 0x140cdd6a0: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5342;

    // 0x140cdd720: mov ecx, eax
    *(bytes<0>*)<sym> = t345;

    // 0x140cdd75c: mov ecx, eax
    *(bytes<0>*)<sym> = t346;

    // 0x140cdd79d: mov ecx, eax
    *(bytes<0>*)<sym> = t347;

    // 0x140cdd7c9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5684;

    // 0x140cdd80c: mov ecx, eax
    *(bytes<0>*)<sym> = t348;

    // 0x140cdd82a: cmp r13, rax
    *(bytes<0>*)<sym> = t349;

    // 0x140cdd853: mov ecx, eax
    *(bytes<0>*)<sym> = t350;

    // 0x140cdd89c: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5863;

    // 0x140cdd8a6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t351;
    *(uint8_t*)0x7fff001fee0e = t352;
    *(uint8_t*)0x7fff001fee0d = t353;
    *(uint8_t*)0x7fff001fee0c = t354;
    *(uint8_t*)0x7fff001fee0b = t355;
    *(uint8_t*)0x7fff001fee0a = t356;
    *(uint8_t*)0x7fff001fee09 = t357;
    *(uint64_t*)0x7fff001fee08 = v5967;

    // 0x140cdd8eb: and eax, 0x4c54cf0
    *(bytes<0>*)<sym> = t358;

    // 0x140cdd8f6: cmp rdx, rdi
    *(bytes<0>*)<sym> = t359;

    // 0x140cdd8fd: or r9d, eax
    *(bytes<0>*)<sym> = t360;

    // 0x140cdd900: cmp rdi, r8
    *(bytes<0>*)<sym> = t361;

    // 0x140cdd903: adc ecx, 0
    *(bytes<0>*)<sym> = t362;

    // 0x140cdd918: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6122;

    // 0x140cdd91c: sub ecx, r9d
    *(bytes<0>*)<sym> = t363;

    // 0x140cdd91f: add ecx, 0x262a678
    *(bytes<0>*)<sym> = t364;

    // 0x140cdd9a7: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t365;
    *(uint8_t*)0x7fff001fee46 = t366;
    *(uint8_t*)0x7fff001fee45 = t367;
    *(uint8_t*)0x7fff001fee44 = t368;
    *(uint8_t*)0x7fff001fee43 = t369;
    *(uint8_t*)0x7fff001fee42 = t370;
    *(uint8_t*)0x7fff001fee41 = t371;
    *(uint64_t*)0x7fff001fee40 = v5975;

    // 0x140cdd9ab: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
    *(uint64_t*)0x7fff001fee48 = v6302;

    // 0x140cdda20: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t379;
    *(uint8_t*)0x7fff001fee76 = t380;
    *(uint8_t*)0x7fff001fee75 = t381;
    *(uint8_t*)0x7fff001fee74 = t382;
    *(uint8_t*)0x7fff001fee73 = t383;
    *(uint8_t*)0x7fff001fee72 = t384;
    *(uint8_t*)0x7fff001fee71 = t385;
    *(uint64_t*)0x7fff001fee70 = v6456;

    // 0x140cdda4f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6510;

    // 0x140cdda5a: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6532;

    // 0x140cdda9f: or r13d, r14d
    *(bytes<0>*)<sym> = t386;

    // 0x140cddaa2: cmp rax, r11
    *(bytes<0>*)<sym> = t387;

    // 0x140cddaa5: adc r8d, r14d
    *(bytes<0>*)<sym> = t388;

    // 0x140cddaab: cmp rax, rdi
    *(bytes<0>*)<sym> = v6603;

    // 0x140cddaae: sbb r8d, r13d
    *(bytes<0>*)<sym> = t389;

    // 0x140cddae3: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v6747;

    // 0x140cddaf7: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v5191;

    // 0x140cddb31: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6854;

    // 0x140cddb74: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t397;
    *(uint8_t*)0x7fff001fef46 = t398;
    *(uint8_t*)0x7fff001fef45 = t399;
    *(uint8_t*)0x7fff001fef44 = t400;
    *(uint8_t*)0x7fff001fef43 = t401;
    *(uint8_t*)0x7fff001fef42 = t402;
    *(uint8_t*)0x7fff001fef41 = t403;
    *(uint64_t*)0x7fff001fef40 = v6951;

    // 0x140cddb8b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t404;
    *(uint8_t*)0x7fff001fef9e = t405;
    *(uint8_t*)0x7fff001fef9d = t406;
    *(uint8_t*)0x7fff001fef9c = t407;
    *(uint8_t*)0x7fff001fef9b = t408;
    *(uint8_t*)0x7fff001fef9a = t409;
    *(uint8_t*)0x7fff001fef99 = t410;
    *(uint64_t*)0x7fff001fef98 = v6984;

    // 0x140cddbe1: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
    *(uint64_t*)0x7fff001fefb0 = v7096;

    // 0x14041fc74: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xfc;
    *(uint64_t*)0x7fff001fee38 = 0x14041fc79;

    // 0x14041fc81: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xfc;
    *(uint64_t*)0x7fff001feff8 = 0x14041fc85;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t418;
    *(uint8_t*)0x7fff001feff6 = t419;
    *(uint8_t*)0x7fff001feff5 = t420;
    *(uint8_t*)0x7fff001feff4 = t421;
    *(uint8_t*)0x7fff001feff3 = t422;
    *(uint8_t*)0x7fff001feff2 = t423;
    *(uint8_t*)0x7fff001feff1 = t424;
    *(uint64_t*)0x7fff001feff0 = v7277;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v7285;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t425;
    *(uint8_t*)0x7fff001fefe6 = t426;
    *(uint8_t*)0x7fff001fefe5 = t427;
    *(uint8_t*)0x7fff001fefe4 = t428;
    *(uint8_t*)0x7fff001fefe3 = t429;
    *(uint8_t*)0x7fff001fefe2 = t430;
    *(uint8_t*)0x7fff001fefe1 = t431;
    *(uint64_t*)0x7fff001fefe0 = v7317;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t432;
    *(uint8_t*)0x7fff001fefde = t433;
    *(uint8_t*)0x7fff001fefdd = t434;
    *(uint8_t*)0x7fff001fefdc = t435;
    *(uint8_t*)0x7fff001fefdb = t436;
    *(uint8_t*)0x7fff001fefda = t437;
    *(uint8_t*)0x7fff001fefd9 = t438;
    *(uint64_t*)0x7fff001fefd8 = v7315;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;
```
