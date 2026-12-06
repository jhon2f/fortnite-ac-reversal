# Devirtualized pseudocode — chain driver_1404495b1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404495b1` |
| seed | `0x39b601372df1c9d` |
| insns_emulated | `3971` |
| expected_insns | `1319` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe019e6ad669d4938` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1212 |
| raw mem_writes | 6708 |
| stmts after lifting | 2824 |
| constant-only writes before fold | 1426 |
| constant-only writes after fold  | 1426 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 733 |
| CSE duplicate RHS avoided | 126 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0xe019e6ad669d34fc
   rcx = 0x180
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe019e6ad669d493a
```

## CSE common sub-expressions

```
    t1 = (v4310 - v4312)
    t2 = (v4303 + v4314)
    t3 = (v4330 + v4322)
    t4 = (v4344 + v4314)
    t5 = (v4361 ^ v4359)
    t6 = (v4363 * v4359)
    t7 = (v4374 >> 0x3c)
    t8 = (v4383 >> 0x20)
    t9 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t10 = (v4399 + v4351)
   t11 = (v4392 ^ v4370)
   t12 = (v4411 * v4359)
   t13 = (v4424 ^ v4422)
   t14 = (v4426 * v4422)
   t15 = (v4437 >> 0x3c)
   t16 = (v4446 >> 0x20)
   t17 = (v4448 >> (zext<64>(extract<7:0>(v4439)) & 0x3f))
   t18 = (v4455 ^ v4433)
   t19 = (v4471 ^ v4469)
   t20 = (v4473 * v4469)
   t21 = (v4484 >> 0x3c)
   t22 = (v4493 >> 0x20)
   t23 = (v4495 >> (zext<64>(extract<7:0>(v4486)) & 0x3f))
   t24 = (v4462 * v4422)
   t25 = (v4502 ^ v4480)
   t26 = (v4513 * v4469)
   t27 = (v4509 ^ v4418)
   t28 = (v4614 + v4596)
   t29 = (v4520 ^ v4418)
   t30 = (v4631 ^ v4624)
   t31 = concat(0x0, ((v4645 == 0) ? 0x1 : 0x0))
   t32 = (v4662 ^ v4660)
   t33 = (v4664 * v4660)
   t34 = (v4675 >> 0x3c)
   t35 = (v4684 >> 0x20)
   t36 = (v4686 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
   t37 = (v4693 ^ v4671)
   t38 = (v4700 * v4660)
   t39 = (v4707 ^ v4418)
   t40 = (v4718 ^ v4711)
   t41 = concat(0x0, ((v4732 == 0) ? 0x1 : 0x0))
   t42 = (v4727 | v4640)
   t43 = concat(0x0, ((v4759 == 1) ? 0x1 : 0x0))
   t44 = (v4765 ^ v4763)
   t45 = (v4767 * v4763)
   t46 = (v4778 >> 0x3c)
   t47 = (v4787 >> 0x20)
   t48 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t49 = (v4796 ^ v4774)
   t50 = (v4803 * v4763)
   t51 = (v4810 ^ v4418)
   t52 = concat(0x0, ((v4843 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v4843 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4904)
   t55 = (v4616 * v4905)
   t56 = (v5000 - v4985)
   t57 = (v5290 ^ v5288)
   t58 = (v5292 * v5288)
   t59 = (v5303 >> 0x3c)
   t60 = (v5312 >> 0x20)
   t61 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
   t62 = (v5321 ^ v5299)
   t63 = (v5328 * v5288)
   t64 = (v5341 ^ v5339)
   t65 = (v5343 * v5339)
   t66 = (v5354 >> 0x3c)
   t67 = (v5363 >> 0x20)
   t68 = (v5365 >> (zext<64>(extract<7:0>(v5356)) & 0x3f))
   t69 = (v5372 ^ v5350)
   t70 = (v5379 * v5339)
   t71 = (v5335 ^ v5386)
   t72 = (v5397 ^ v5390)
   t73 = concat(0x0, ((v5411 == 0) ? 0x1 : 0x0))
   t74 = zext<?>(v5426)
   t75 = (v5438 ^ v5436)
   t76 = (v5451 * v5436)
   t77 = (v5462 >> 0x3c)
   t78 = (v5471 >> 0x20)
   t79 = (v5473 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
   t80 = (v5480 ^ v5458)
   t81 = (v5487 * v5436)
   t82 = (v5494 ^ v5386)
   t83 = concat(0x0, ((v5527 == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, ((v5527 == 0) ? 0x1 : 0x0))
   t85 = (v3296 ^ v5551)
   t86 = (v5553 * v5551)
   t87 = (v5564 >> 0x3c)
   t88 = (v5573 >> 0x20)
   t89 = (v5575 >> (zext<64>(extract<7:0>(v5566)) & 0x3f))
   t90 = (v5582 ^ v5560)
   t91 = (v5589 * v5551)
   t92 = (v5596 ^ v5386)
   t93 = zext<?>(v5607)
   t94 = zext<?>(v5610)
   t95 = (v5618 ^ v5600)
   t96 = concat(0x0, ((v5625 == 0) ? 0x1 : 0x0))
   t97 = zext<?>(v5649)
   t98 = (v5755 - v5747)
   t99 = (v5765 + v5757)
  t100 = (v5801 ^ v5797)
  t101 = (v5803 * v5797)
  t102 = (v5814 >> 0x3c)
  t103 = (v5823 >> 0x20)
  t104 = (v5825 >> (zext<64>(extract<7:0>(v5816)) & 0x3f))
  t105 = (v5832 ^ v5810)
  t106 = (v5847 * v5797)
  t107 = (v5860 ^ v5858)
  t108 = (v5864 * v5858)
  t109 = (v5875 >> 0x3c)
  t110 = (v5884 >> 0x20)
  t111 = (v5886 >> (zext<64>(extract<7:0>(v5877)) & 0x3f))
  t112 = (v5893 ^ v5871)
  t113 = (v5900 * v5858)
  t114 = (v5924 - v5839)
  t115 = (v5907 ^ v5854)
  t116 = concat(0x0, ((v5973 == 1) ? 0x1 : 0x0))
  t117 = (v5986 ^ v5984)
  t118 = (v5988 * v5984)
  t119 = (v5999 >> 0x3c)
  t120 = (v6008 >> 0x20)
  t121 = (v6010 >> (zext<64>(extract<7:0>(v6001)) & 0x3f))
  t122 = (v6017 ^ v5995)
  t123 = (v6024 * v5984)
  t124 = (v6031 ^ v5854)
  t125 = concat(0x0, ((v6057 == 1) ? 0x1 : 0x0))
  t126 = (v6070 ^ v6068)
  t127 = (v6072 * v6068)
  t128 = (v6083 >> 0x3c)
  t129 = (v6092 >> 0x20)
  t130 = (v6094 >> (zext<64>(extract<7:0>(v6085)) & 0x3f))
  t131 = (v6101 ^ v6079)
  t132 = (v6108 * v6068)
  t133 = (v6115 ^ v5854)
  t134 = concat(0x0, ((v6141 == 1) ? 0x1 : 0x0))
  t135 = (v6154 ^ v6152)
  t136 = (v6156 * v6152)
  t137 = (v6167 >> 0x3c)
  t138 = (v6176 >> 0x20)
  t139 = (v6178 >> (zext<64>(extract<7:0>(v6169)) & 0x3f))
  t140 = (v6185 ^ v6163)
  t141 = (v6192 * v6152)
  t142 = (v6199 ^ v5854)
  t143 = (v6221 - v5839)
  t144 = (v6250 + v6231)
  t145 = (v6264 ^ v6260)
  t146 = (v6266 * v6260)
  t147 = (v6277 >> 0x3c)
  t148 = (v6286 >> 0x20)
  t149 = (v6288 >> (zext<64>(extract<7:0>(v6279)) & 0x3f))
  t150 = (v6295 ^ v6273)
  t151 = (v6311 ^ v6309)
  t152 = (v6313 * v6309)
  t153 = (v6324 >> 0x3c)
  t154 = (v6333 >> 0x20)
  t155 = (v6335 >> (zext<64>(extract<7:0>(v6326)) & 0x3f))
  t156 = (v6302 * v6260)
  t157 = (v6342 ^ v6320)
  t158 = (v6353 * v6309)
  t159 = zext<?>(v6364)
  t160 = concat(extract<63:8>(v6365), (((v6057 == 1) ? 0x1 : 0x0) & v5981))
  t161 = zext<?>(v6374)
  t162 = zext<?>(v6385)
  t163 = (v6438 - v6430)
  t164 = (v6360 ^ v6349)
  t165 = concat(0x0, ((v6487 == 1) ? 0x1 : 0x0))
  t166 = (v6500 ^ v6498)
  t167 = (v6502 * v6498)
  t168 = (v6513 >> 0x3c)
  t169 = (v6522 >> 0x20)
  t170 = (v6524 >> (zext<64>(extract<7:0>(v6515)) & 0x3f))
  t171 = (v6531 ^ v6509)
  t172 = (v6538 * v6498)
  t173 = (v6545 ^ v6349)
  t174 = concat(0x0, ((v6578 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v6582)
  t176 = (v6594 ^ v6592)
  t177 = (v6596 * v6592)
  t178 = (v6607 >> 0x3c)
  t179 = (v6616 >> 0x20)
  t180 = (v6618 >> (zext<64>(extract<7:0>(v6609)) & 0x3f))
  t181 = (v6625 ^ v6603)
  t182 = (v6649 * v6592)
  t183 = (v6656 ^ v6349)
  t184 = concat(0x0, ((v6675 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6690)
  t186 = (v6262 ^ v6707)
  t187 = (v6709 * v6707)
  t188 = (v6720 >> 0x3c)
  t189 = (v6729 >> 0x20)
  t190 = (v6731 >> (zext<64>(extract<7:0>(v6722)) & 0x3f))
  t191 = (v6738 ^ v6716)
  t192 = (v6745 * v6707)
  t193 = (v6752 ^ v6349)
  t194 = (v6774 - v5839)
  t195 = (v6808 + v6800)
  t196 = (v6430 + v6818)
  t197 = (v6836 + v6828)
  t198 = (v6880 * v6882)
  t199 = (v6873 + v3094)
  t200 = (v6898 - v6888)
  t201 = (v6884 + v6900)
  t202 = (v6908 * v6916)
  t203 = (v6922 - v6888)
  t204 = (v6924 - v6918)
  t205 = (v6932 + v6896)
  t206 = (v6948 * v6882)
  t207 = (v6950 + v6900)
  t208 = (v6954 - v6918)
  t209 = (v6918 + v6888)
  t210 = (v7074 + v7066)
  t211 = (v7127 * v7129)
  t212 = (v7145 * v6916)
  t213 = (v7153 - v7161)
  t214 = (v7161 + v7120)
  t215 = (v7181 + v7173)
  t216 = (v7279 * v7286)
  t217 = (v7299 | v5406)
  t218 = concat(0x0, ((v7306 == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v7322)
  t220 = (v7332 | v7323)
  t221 = (v7348 | v7339)
  t222 = (v7364 | v7355)
  t223 = (v7371 * v7286)
  t224 = (v7395 * v7393)
  t225 = (v7397 + v7288)
  t226 = (v7453 * v7286)
  t227 = (v7497 + v4596)
  t228 = zext<?>(v7542)
  t229 = zext<?>(v7547)
  t230 = concat(extract<63:8>(v7545), (((v5625 == 0) ? 0x1 : 0x0) | ((v5527 == 0) ? 0x1 : 0x0)))
  t231 = zext<?>(v7559)
  t232 = concat(extract<63:8>(v7557), (((v5527 == 0) ? 0x1 : 0x0) | ((v5411 == 0) ? 0x1 : 0x0)))
  t233 = concat(extract<63:8>(v7557), ((((v5527 == 0) ? 0x1 : 0x0) | ((v5411 == 0) ? 0x1 : 0x0)) | ((v5625 == 0) ? 0x1 : 0x0)))
  t234 = zext<?>(v7576)
  t235 = concat(extract<63:8>(v7545), ((((v5625 == 0) ? 0x1 : 0x0) | ((v5527 == 0) ? 0x1 : 0x0)) | ((v5411 == 0) ? 0x1 : 0x0)))
  t236 = zext<?>(v7593)
  t237 = concat(0x7ec218, (0x2e - extract<7:0>(v7505)))
  t238 = concat(0x0, extract<7:0>(v7505))
  t239 = concat(0x84ca33, (0x93 - extract<7:0>(v7505)))
  t240 = concat(0x84ca33, ((0x93 - extract<7:0>(v7505)) + 0x49))
  t241 = (v7815 + v6203)
  t242 = (v7833 + v6756)
  t243 = zext<?>(v7849)
  t244 = concat(extract<63:8>(v7850), 0x0)
  t245 = concat(extract<63:8>(v7859), 0x0)
  t246 = concat(0x84ca00, extract<7:0>(v7505))
  t247 = zext<?>(v7876)
  t248 = concat(extract<63:8>(v7877), (extract<7:0>(v7823) - extract<7:0>(v7505)))
  t249 = concat(extract<63:16>(v7877), 0x0)
  t250 = zext<?>(v7891)
  t251 = concat(extract<63:8>(v7892), (extract<7:0>(v7841) - extract<7:0>(v7505)))
  t252 = zext<?>(v7902)
  t253 = zext<?>(v7913)
  t254 = concat(extract<63:8>(v7914), (((v6578 == 1) ? 0x1 : 0x0) & v6495))
  t255 = zext<?>(v7923)
  t256 = concat(extract<63:8>(v7924), 0x0)
  t257 = concat(extract<63:8>(v7914), 0xa5)
  t258 = concat(extract<63:8>(v7914), (0xa5 - extract<7:0>((v7868 + v7887))))
  t259 = concat(extract<63:16>(v7914), 0x0)
  t260 = zext<?>(v7979)
  t261 = concat(extract<63:16>(v7980), 0x0)
  t262 = (v8048 + v7455)
  t263 = (v8062 * v8060)
  t264 = (v8052 + v8064)
  t265 = (v7393 * v3296)
  t266 = (v8076 + v8064)
  t267 = (v8247 * v8255)
  t268 = (v8257 + v8245)
  t269 = -(v8261)
  t270 = (v8283 - v8261)
  t271 = (v8360 | v4734)
  t272 = (v8369 | v8362)
  t273 = (v8401 * v8399)
  t274 = (v8407 + v8403)
  t275 = (v8409 * v3081)
  t276 = (v8443 - v8176)
  t277 = (v8445 - v8436)
  t278 = (v8463 + v8461)
  t279 = (v8483 + v8491)
  t280 = (v8516 - v8514)
  t281 = (v8526 + v8514)
  t282 = (v8549 * v8551)
  t283 = (v8553 - v8557)
  t284 = (v8559 * v8255)
  t285 = (v8551 - v8557)
  t286 = (v8557 + v8567)
  t287 = (v8571 - v8567)
  t288 = concat(extract<63:8>(v7903), extract<7:0>((v7868 + v7887)))
  t289 = zext<?>(v8640)
  t290 = zext<?>(v8643)
  t291 = zext<?>(v8662)
  t292 = (v8514 + v8685)
  t293 = (v8689 & v8687)
  t294 = zext<?>(v8698)
  t295 = zext<?>(v8741)
  t296 = concat(extract<63:8>(v8742), (((v5973 == 1) ? 0x1 : 0x0) & v6149))
  t297 = concat(extract<63:8>(v8742), ((((v5973 == 1) ? 0x1 : 0x0) & v6149) & v6065))
  t298 = zext<?>(v8759)
  t299 = zext<?>(v8769)
  t300 = zext<?>(v8772)
  t301 = zext<?>(v8780)
  t302 = zext<?>(v8795)
  t303 = zext<?>(v8812)
  t304 = zext<?>(v8815)
  t305 = zext<?>(v8823)
  t306 = zext<?>(v8848)
  t307 = (v8638 >> 0x20)
  t308 = zext<?>(v8910)
  t309 = zext<?>(v8932)
  t310 = (v8940 >> 0x18)
  t311 = (v8514 >> 0x27)
  t312 = zext<?>(v8968)
  t313 = zext<?>(v8979)
  t314 = zext<?>(v8990)
  t315 = zext<?>(v8998)
  t316 = zext<?>(v9007)
  t317 = zext<?>(v9020)
  t318 = zext<?>(v9023)
  t319 = zext<?>(v9031)
  t320 = (v7823 >> 0x20)
  t321 = zext<?>(v9063)
  t322 = zext<?>(v9076)
  t323 = zext<?>(v9079)
  t324 = zext<?>(v9087)
  t325 = zext<?>(v9110)
  t326 = zext<?>(v9127)
  t327 = (v7841 >> 0x20)
  t328 = zext<?>(v9147)
  t329 = zext<?>(v9207)
  t330 = concat(0x0, (0x41 - extract<7:0>(v9207)))
  t331 = concat(extract<63:8>(v9048), 0x0)
  t332 = concat(extract<63:16>(v9048), 0x0)
  t333 = concat(extract<63:8>(v9227), extract<7:0>(v9207))
  t334 = (v9389 * v9391)
  t335 = (v9397 * v9391)
  t336 = (v9403 + v9399)
  t337 = (v9425 + v9417)
  t338 = (v9447 + v9439)
  t339 = (v9469 + v9461)
  t340 = (v9491 + v9483)
  t341 = (v9513 + v9505)
  t342 = (v9393 + v9239)
  t343 = (v9583 + v9575)
  t344 = (v9585 + v6850)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2050)
  t353 = extract<55:48>(v2050)
  t354 = extract<47:40>(v2050)
  t355 = extract<39:32>(v2050)
  t356 = extract<31:24>(v2050)
  t357 = extract<23:16>(v2050)
  t358 = extract<15:8>(v2050)
  t359 = extract<63:56>(v2054)
  t360 = extract<55:48>(v2054)
  t361 = extract<47:40>(v2054)
  t362 = extract<39:32>(v2054)
  t363 = extract<31:24>(v2054)
  t364 = extract<23:16>(v2054)
  t365 = extract<15:8>(v2054)
  t366 = extract<63:56>(v2058)
  t367 = extract<55:48>(v2058)
  t368 = extract<47:40>(v2058)
  t369 = extract<39:32>(v2058)
  t370 = extract<31:24>(v2058)
  t371 = extract<23:16>(v2058)
  t372 = extract<15:8>(v2058)
  t373 = extract<63:56>(v2056)
  t374 = extract<55:48>(v2056)
  t375 = extract<47:40>(v2056)
  t376 = extract<39:32>(v2056)
  t377 = extract<31:24>(v2056)
  t378 = extract<23:16>(v2056)
  t379 = extract<15:8>(v2056)
  t380 = extract<63:56>(v2051)
  t381 = extract<55:48>(v2051)
  t382 = extract<47:40>(v2051)
  t383 = extract<39:32>(v2051)
  t384 = extract<31:24>(v2051)
  t385 = extract<23:16>(v2051)
  t386 = extract<15:8>(v2051)
  t387 = extract<63:56>(v2053)
  t388 = extract<55:48>(v2053)
  t389 = extract<47:40>(v2053)
  t390 = extract<39:32>(v2053)
  t391 = extract<31:24>(v2053)
  t392 = extract<23:16>(v2053)
  t393 = extract<15:8>(v2053)
  t394 = extract<63:56>(v2055)
  t395 = extract<55:48>(v2055)
  t396 = extract<47:40>(v2055)
  t397 = extract<39:32>(v2055)
  t398 = extract<31:24>(v2055)
  t399 = extract<23:16>(v2055)
  t400 = extract<15:8>(v2055)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v2403)
  t409 = extract<55:48>(v2403)
  t410 = extract<47:40>(v2403)
  t411 = extract<39:32>(v2403)
  t412 = extract<31:24>(v2403)
  t413 = extract<23:16>(v2403)
  t414 = extract<15:8>(v2403)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2049)
  t423 = extract<55:48>(v2049)
  t424 = extract<47:40>(v2049)
  t425 = extract<39:32>(v2049)
  t426 = extract<31:24>(v2049)
  t427 = extract<23:16>(v2049)
  t428 = extract<15:8>(v2049)
  t429 = extract<63:56>(v2831)
  t430 = extract<55:48>(v2831)
  t431 = extract<47:40>(v2831)
  t432 = extract<39:32>(v2831)
  t433 = extract<31:24>(v2831)
  t434 = extract<23:16>(v2831)
  t435 = extract<15:8>(v2831)
  t436 = extract<63:56>(v3021)
  t437 = extract<55:48>(v3021)
  t438 = extract<47:40>(v3021)
  t439 = extract<39:32>(v3021)
  t440 = extract<31:24>(v3021)
  t441 = extract<23:16>(v3021)
  t442 = extract<15:8>(v3021)
  t443 = extract<63:56>(v3040)
  t444 = extract<55:48>(v3040)
  t445 = extract<47:40>(v3040)
  t446 = extract<39:32>(v3040)
  t447 = extract<31:24>(v3040)
  t448 = extract<23:16>(v3040)
  t449 = extract<15:8>(v3040)
  t450 = extract<63:56>(v3081)
  t451 = extract<55:48>(v3081)
  t452 = extract<47:40>(v3081)
  t453 = extract<39:32>(v3081)
  t454 = extract<31:24>(v3081)
  t455 = extract<23:16>(v3081)
  t456 = extract<15:8>(v3081)
  t457 = extract<63:56>(v3094)
  t458 = extract<55:48>(v3094)
  t459 = extract<47:40>(v3094)
  t460 = extract<39:32>(v3094)
  t461 = extract<31:24>(v3094)
  t462 = extract<23:16>(v3094)
  t463 = extract<15:8>(v3094)
  t464 = extract<63:56>(v3107)
  t465 = extract<55:48>(v3107)
  t466 = extract<47:40>(v3107)
  t467 = extract<39:32>(v3107)
  t468 = extract<31:24>(v3107)
  t469 = extract<23:16>(v3107)
  t470 = extract<15:8>(v3107)
  t471 = extract<63:56>(v3120)
  t472 = extract<55:48>(v3120)
  t473 = extract<47:40>(v3120)
  t474 = extract<39:32>(v3120)
  t475 = extract<31:24>(v3120)
  t476 = extract<23:16>(v3120)
  t477 = extract<15:8>(v3120)
  t478 = extract<63:56>(v3133)
  t479 = extract<55:48>(v3133)
  t480 = extract<47:40>(v3133)
  t481 = extract<39:32>(v3133)
  t482 = extract<31:24>(v3133)
  t483 = extract<23:16>(v3133)
  t484 = extract<15:8>(v3133)
  t485 = extract<63:56>(v3038)
  t486 = extract<55:48>(v3038)
  t487 = extract<47:40>(v3038)
  t488 = extract<39:32>(v3038)
  t489 = extract<31:24>(v3038)
  t490 = extract<23:16>(v3038)
  t491 = extract<15:8>(v3038)
  t492 = extract<63:56>(v3079)
  t493 = extract<55:48>(v3079)
  t494 = extract<47:40>(v3079)
  t495 = extract<39:32>(v3079)
  t496 = extract<31:24>(v3079)
  t497 = extract<23:16>(v3079)
  t498 = extract<15:8>(v3079)
  t499 = extract<63:56>(v3475)
  t500 = extract<55:48>(v3475)
  t501 = extract<47:40>(v3475)
  t502 = extract<39:32>(v3475)
  t503 = extract<31:24>(v3475)
  t504 = extract<23:16>(v3475)
  t505 = extract<15:8>(v3475)
  t506 = extract<63:56>(v3603)
  t507 = extract<55:48>(v3603)
  t508 = extract<47:40>(v3603)
  t509 = extract<39:32>(v3603)
  t510 = extract<31:24>(v3603)
  t511 = extract<23:16>(v3603)
  t512 = extract<15:8>(v3603)
  t513 = extract<63:56>(v4596)
  t514 = extract<55:48>(v4596)
  t515 = extract<47:40>(v4596)
  t516 = extract<39:32>(v4596)
  t517 = extract<31:24>(v4596)
  t518 = extract<23:16>(v4596)
  t519 = extract<15:8>(v4596)
  t520 = (v4814 - v4821)
  t521 = (extract<31:0>(v4860) & extract<31:0>(v4761))
  t522 = extract<63:56>(v4905)
  t523 = extract<55:48>(v4905)
  t524 = extract<47:40>(v4905)
  t525 = extract<39:32>(v4905)
  t526 = extract<31:24>(v4904)
  t527 = extract<23:16>(v4904)
  t528 = extract<15:8>(v4904)
  t529 = extract<63:56>(v5406)
  t530 = extract<55:48>(v5406)
  t531 = extract<47:40>(v5406)
  t532 = extract<39:32>(v5406)
  t533 = extract<31:24>(v5406)
  t534 = extract<23:16>(v5406)
  t535 = extract<15:8>(v5406)
  t536 = extract<31:0>(v5424)
  t537 = ((v5411 == 0) ? 0x1 : 0x0)
  t538 = extract<63:56>(v3296)
  t539 = extract<55:48>(v3296)
  t540 = extract<47:40>(v3296)
  t541 = extract<39:32>(v3296)
  t542 = extract<31:24>(v3296)
  t543 = extract<23:16>(v3296)
  t544 = extract<15:8>(v3296)
  t545 = (v5498 - v5505)
  t546 = ((v5527 == 0) ? 0x1 : 0x0)
  t547 = extract<31:0>(v5542)
  t548 = (v5607 | v5426)
  t549 = extract<63:56>(v5620)
  t550 = extract<55:48>(v5620)
  t551 = extract<47:40>(v5620)
  t552 = extract<39:32>(v5620)
  t553 = extract<31:24>(v5620)
  t554 = extract<23:16>(v5620)
  t555 = extract<15:8>(v5620)
  t556 = ((v5625 == 0) ? 0x1 : 0x0)
  t557 = extract<31:0>(v5640)
  t558 = (v5610 | extract<31:0>(v5640))
  t559 = (v5951 - v5958)
  t560 = extract<31:0>(v5975)
  t561 = (v6035 - v6042)
  t562 = extract<31:0>(v6059)
  t563 = (v6119 - v6126)
  t564 = ((v6141 == 1) ? 0x1 : 0x0)
  t565 = extract<31:0>(v6143)
  t566 = extract<63:56>(v6203)
  t567 = extract<55:48>(v6203)
  t568 = extract<47:40>(v6203)
  t569 = extract<39:32>(v6203)
  t570 = extract<31:24>(v6203)
  t571 = extract<23:16>(v6203)
  t572 = extract<15:8>(v6203)
  t573 = (((v6057 == 1) ? 0x1 : 0x0) & v5981)
  t574 = zext<?>(v6384)
  t575 = extract<31:24>(v6385)
  t576 = extract<23:16>(v6385)
  t577 = extract<15:8>(v6385)
  t578 = (v6465 - v6472)
  t579 = ((v6487 == 1) ? 0x1 : 0x0)
  t580 = extract<31:0>(v6489)
  t581 = (v6556 - v6563)
  t582 = extract<31:0>(v6580)
  t583 = ((v6578 == 1) ? 0x1 : 0x0)
  t584 = (v6660 - v6667)
  t585 = ((v6675 == 1) ? 0x1 : 0x0)
  t586 = extract<31:0>(v6679)
  t587 = (v6582 & extract<31:0>(v6679))
  t588 = extract<63:56>(v6756)
  t589 = extract<55:48>(v6756)
  t590 = extract<47:40>(v6756)
  t591 = extract<39:32>(v6756)
  t592 = extract<31:24>(v6756)
  t593 = extract<23:16>(v6756)
  t594 = extract<15:8>(v6756)
  t595 = extract<63:56>(v6850)
  t596 = extract<55:48>(v6850)
  t597 = extract<47:40>(v6850)
  t598 = extract<39:32>(v6850)
  t599 = extract<31:24>(v6850)
  t600 = extract<23:16>(v6850)
  t601 = extract<15:8>(v6850)
  t602 = extract<63:56>(v7099)
  t603 = extract<55:48>(v7099)
  t604 = extract<47:40>(v7099)
  t605 = extract<39:32>(v7099)
  t606 = extract<31:24>(v7099)
  t607 = extract<23:16>(v7099)
  t608 = extract<15:8>(v7099)
  t609 = extract<63:56>(v7258)
  t610 = extract<55:48>(v7258)
  t611 = extract<47:40>(v7258)
  t612 = extract<39:32>(v7258)
  t613 = extract<31:24>(v7258)
  t614 = extract<23:16>(v7258)
  t615 = extract<15:8>(v7258)
  t616 = (extract<31:0>(v7320) & extract<31:0>(v7318))
  t617 = extract<63:56>(v7378)
  t618 = extract<55:48>(v7378)
  t619 = extract<47:40>(v7378)
  t620 = extract<39:32>(v7378)
  t621 = extract<31:24>(v7378)
  t622 = extract<23:16>(v7378)
  t623 = extract<15:8>(v7378)
  t624 = extract<63:56>(v7401)
  t625 = extract<55:48>(v7401)
  t626 = extract<47:40>(v7401)
  t627 = extract<39:32>(v7401)
  t628 = extract<31:24>(v7401)
  t629 = extract<23:16>(v7401)
  t630 = extract<15:8>(v7401)
  t631 = extract<63:56>(v7455)
  t632 = extract<55:48>(v7455)
  t633 = extract<47:40>(v7455)
  t634 = extract<39:32>(v7455)
  t635 = extract<31:24>(v7455)
  t636 = extract<23:16>(v7455)
  t637 = extract<15:8>(v7455)
  t638 = (v7542 | v7547)
  t639 = (v7576 | v7559)
  t640 = extract<63:56>(v7505)
  t641 = extract<55:48>(v7505)
  t642 = extract<47:40>(v7505)
  t643 = extract<39:32>(v7505)
  t644 = extract<31:24>(v7505)
  t645 = extract<23:16>(v7505)
  t646 = extract<15:8>(v7505)
  t647 = extract<31:0>(v7823)
  t648 = extract<31:0>(v7841)
  t649 = extract<31:0>((v7868 + v7887))
  t650 = extract<31:0>(v7971)
  t651 = extract<63:56>(v7990)
  t652 = extract<55:48>(v7990)
  t653 = extract<47:40>(v7990)
  t654 = extract<39:32>(v7990)
  t655 = extract<31:24>(v7990)
  t656 = extract<23:16>(v7990)
  t657 = extract<15:8>(v7990)
  t658 = extract<63:56>(v8005)
  t659 = extract<55:48>(v8005)
  t660 = extract<47:40>(v8005)
  t661 = extract<39:32>(v8005)
  t662 = extract<31:24>(v8005)
  t663 = extract<23:16>(v8005)
  t664 = extract<15:8>(v8005)
  t665 = extract<63:56>(v8018)
  t666 = extract<55:48>(v8018)
  t667 = extract<47:40>(v8018)
  t668 = extract<39:32>(v8018)
  t669 = extract<31:24>(v8018)
  t670 = extract<23:16>(v8018)
  t671 = extract<15:8>(v8018)
  t672 = extract<63:56>(v8118)
  t673 = extract<55:48>(v8118)
  t674 = extract<47:40>(v8118)
  t675 = extract<39:32>(v8118)
  t676 = extract<31:24>(v8118)
  t677 = extract<23:16>(v8118)
  t678 = extract<15:8>(v8118)
  t679 = extract<63:56>(v8341)
  t680 = extract<55:48>(v8341)
  t681 = extract<47:40>(v8341)
  t682 = extract<39:32>(v8341)
  t683 = extract<31:24>(v8341)
  t684 = extract<23:16>(v8341)
  t685 = extract<15:8>(v8341)
  t686 = extract<63:56>(v8417)
  t687 = extract<55:48>(v8417)
  t688 = extract<47:40>(v8417)
  t689 = extract<39:32>(v8417)
  t690 = extract<31:24>(v8417)
  t691 = extract<23:16>(v8417)
  t692 = extract<15:8>(v8417)
  t693 = extract<63:56>(v8495)
  t694 = extract<55:48>(v8495)
  t695 = extract<47:40>(v8495)
  t696 = extract<39:32>(v8495)
  t697 = extract<31:24>(v8495)
  t698 = extract<23:16>(v8495)
  t699 = extract<15:8>(v8495)
  t700 = extract<63:56>(v8530)
  t701 = extract<55:48>(v8530)
  t702 = extract<47:40>(v8530)
  t703 = extract<39:32>(v8530)
  t704 = extract<31:24>(v8530)
  t705 = extract<23:16>(v8530)
  t706 = extract<15:8>(v8530)
  t707 = extract<63:56>(v8599)
  t708 = extract<55:48>(v8599)
  t709 = extract<47:40>(v8599)
  t710 = extract<39:32>(v8599)
  t711 = extract<31:24>(v8599)
  t712 = extract<23:16>(v8599)
  t713 = extract<15:8>(v8599)
  t714 = extract<31:0>(v8638)
  t715 = (v8640 >> 0x8)
  t716 = (0x7ec218 - v8643)
  t717 = (extract<31:0>(v8687) - v8643)
  t718 = ((((v5973 == 1) ? 0x1 : 0x0) & v6149) & v6065)
  t719 = zext<?>(v8758)
  t720 = (v8769 >> 0x8)
  t721 = (v8772 - v8643)
  t722 = -(v8643)
  t723 = (v8812 >> 0x8)
  t724 = (v8815 - v8643)
  t725 = (v8795 + 0xffb852d0)
  t726 = (0x97ec9120 - extract<31:0>(v8896))
  t727 = extract<15:8>(v8643)
  t728 = extract<7:0>(v8643)
  t729 = extract<15:0>(v8643)
  t730 = (v8643 >> 0x10)
  t731 = (v8691 - v8685)
  t732 = extract<7:0>(v8932)
  t733 = (extract<31:0>(v8949) + zext<?>(v8958))
  t734 = extract<31:0>(v8896)
  t735 = (v8968 << 0xf)
  t736 = (extract<31:0>(v8942) - v8979)
  t737 = (v8998 + v8990)
  t738 = (v9020 & extract<31:0>(v6143))
  t739 = (extract<31:0>(v9056) - v8979)
  t740 = (v9076 & extract<31:0>(v6489))
  t741 = -(v8979)
  t742 = (v9110 + 0xb7fb35fc)
  t743 = (extract<31:0>(v9140) - v8979)
  t744 = extract<31:24>(v8896)
  t745 = extract<23:16>(v8896)
  t746 = extract<15:8>(v8896)
  t747 = extract<7:0>(v8896)
  t748 = (v8968 >> 0x11)
  t749 = extract<7:0>(v9659)
  t750 = (0x2 * extract<7:0>(v9659))
  t751 = (0x3 * extract<7:0>(v9659))
  t752 = (0x4 * extract<7:0>(v9659))
  t753 = (0x5 * extract<7:0>(v9659))
  t754 = (0x6 * extract<7:0>(v9659))
  t755 = (0x7 * extract<7:0>(v9659))
  t756 = (0x8 * extract<7:0>(v9659))
  t757 = (0x9 * extract<7:0>(v9659))
  t758 = (0xa * extract<7:0>(v9659))
  t759 = (0xb * extract<7:0>(v9659))
  t760 = (0xc * extract<7:0>(v9659))
  t761 = (0xd * extract<7:0>(v9659))
  t762 = (0xe * extract<7:0>(v9659))
  t763 = (0xf * extract<7:0>(v9659))
  t764 = (0x10 * extract<7:0>(v9659))
  t765 = (0x11 * extract<7:0>(v9659))
  t766 = (0x12 * extract<7:0>(v9659))
  t767 = (0x13 * extract<7:0>(v9659))
  t768 = (0x14 * extract<7:0>(v9659))
  t769 = (0x15 * extract<7:0>(v9659))
  t770 = (0x16 * extract<7:0>(v9659))
  t771 = (0x17 * extract<7:0>(v9659))
  t772 = (0x18 * extract<7:0>(v9659))
  t773 = (0x19 * extract<7:0>(v9659))
  t774 = (0x1a * extract<7:0>(v9659))
  t775 = (0x1b * extract<7:0>(v9659))
  t776 = (0x1c * extract<7:0>(v9659))
  t777 = (0x1d * extract<7:0>(v9659))
  t778 = (0x1e * extract<7:0>(v9659))
  t779 = (0x1f * extract<7:0>(v9659))
  t780 = (0x20 * extract<7:0>(v9659))
  t781 = (0x21 * extract<7:0>(v9659))
  t782 = (0x22 * extract<7:0>(v9659))
  t783 = (0x23 * extract<7:0>(v9659))
  t784 = (0x24 * extract<7:0>(v9659))
  t785 = (0x25 * extract<7:0>(v9659))
  t786 = (0x26 * extract<7:0>(v9659))
  t787 = (0x27 * extract<7:0>(v9659))
  t788 = (0x28 * extract<7:0>(v9659))
  t789 = (0x29 * extract<7:0>(v9659))
  t790 = (0x2a * extract<7:0>(v9659))
  t791 = (0x2b * extract<7:0>(v9659))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140132dd3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c92aa2: mov rbp, rsp
    rbp = v2796;

    // 0x141c92aac: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c92ab7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c92ac3: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141c92acb: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2757;

    // 0x141c92af2: mov r8, rcx
    r8 = v2874;

    // 0x141c92b21: mov rdi, rcx
    rdi = v2936;

    // 0x141c92b35: mov rcx, rax
    rcx = v2953;

    // 0x141c92b48: mov rcx, rdi
    rcx = v2938;

    // 0x141c92b4b: or rcx, r8
    rcx = v2981;

    // 0x141c92b4e: imul rdx, rcx
    rdx = v2973;

    // 0x141c92b5f: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141c92b79: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141c92b7e: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141c92b8a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141c92b99: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c92ba8: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x141c92bb0: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141c92bbf: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x141c92bce: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141c92bda: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141c92be9: mov r13, qword ptr [r12 + 0x170]
    r13 = v2049;

    // 0x141c92bf8: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2742;

    // 0x141c92c1f: mov r11, rax
    r11 = v2953;

    // 0x141c92c32: imul rbx, rcx
    rbx = v3193;

    // 0x141c92c57: mov r11, rax
    r11 = v2953;

    // 0x141c92c6a: imul rbx, rcx
    rbx = v3255;

    // 0x141c92c82: mov r12, rdi
    r12 = v3038;

    // 0x141c92c92: mov r11, rax
    r11 = v2953;

    // 0x141c92ca5: imul rbx, rcx
    rbx = v3319;

    // 0x141c92cca: mov r10, rax
    r10 = v2953;

    // 0x141c92cdd: imul r11, rcx
    r11 = v3381;

    // 0x141c92d02: mov r9, rax
    r9 = v2953;

    // 0x141c92d15: imul r10, rcx
    r10 = v3443;

    // 0x141c92d1c: mov rdx, rsi
    rdx = v2844;

    // 0x141c92d2c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3040;

    // 0x141c92d41: mov rdi, rax
    rdi = v2953;

    // 0x141c92d54: imul r9, rcx
    r9 = v3509;

    // 0x141c92d79: mov rdi, rax
    rdi = v2953;

    // 0x141c92d8c: imul r9, rcx
    r9 = v3571;

    // 0x141c92d93: mov r10, rdx
    r10 = v3463;

    // 0x141c92da3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3107;

    // 0x141c92db8: mov rsi, rax
    rsi = v2953;

    // 0x141c92dcb: imul rdi, rcx
    rdi = v3637;

    // 0x141c92df0: mov rsi, rax
    rsi = v2953;

    // 0x141c92e03: imul rdi, rcx
    rdi = v3707;

    // 0x141c92e0a: mov r9, r10
    r9 = v3591;

    // 0x141c92e2b: mov rsi, rax
    rsi = v2953;

    // 0x141c92e3e: imul r10, rcx
    r10 = v3771;

    // 0x141c92ea4: mov rsi, rdx
    rsi = v3876;

    // 0x141c92ec8: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3053;

    // 0x141c92edc: mov rax, rcx
    rax = v3901;

    // 0x141c92ee6: sub rdx, rax
    rdx = v3953;

    // 0x141c92ef6: sub rcx, rax
    rcx = v3901;

    // 0x141c92efc: add rdi, rax
    rdi = v3987;

    // 0x141c92eff: mov r8, qword ptr [rbp - 0x50]
    r8 = v2906;

    // 0x141c92f07: sub rcx, rsi
    rcx = v3979;

    // 0x141c92f0a: add rdi, rsi
    rdi = v3995;

    // 0x141c92f0d: mov r13, qword ptr [rbp - 0x48]
    r13 = v2874;

    // 0x141c92f15: add rdi, rcx
    rdi = v4017;

    // 0x141c92f1c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3066;

    // 0x141c92f23: mov rcx, rdi
    rcx = v4050;

    // 0x141c92f34: mov rax, rcx
    rax = v4054;

    // 0x141c92f3a: mov rsi, rax
    rsi = v4065;

    // 0x141c92f5c: add rax, rsi
    rax = v4070;

    // 0x141c92f6b: lea rcx, [rax + rsi]
    rcx = v4116;

    // 0x141c92f72: add rsi, rsi
    rsi = v4120;

    // 0x141c92f75: mov rdi, rcx
    rdi = v4118;

    // 0x141c92f78: sub rcx, rsi
    rcx = v4118;

    // 0x141c92f7b: mov rsi, rax
    rsi = v4100;

    // 0x141c92f91: mov rsi, rax
    rsi = v4100;

    // 0x141c92fc9: mov rdi, rdx
    rdi = v4281;

    // 0x141c92fdd: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3094;

    // 0x141c92feb: sub rcx, rdx
    rcx = t1;

    // 0x141c92fee: add rax, rcx
    rax = t2;

    // 0x141c92ffb: add rdx, rax
    rdx = t3;

    // 0x141c92ffe: mov r9, rdx
    r9 = v4332;

    // 0x141c9300e: add rax, rcx
    rax = t4;

    // 0x141c9301b: mov r10, r12
    r10 = v3296;

    // 0x141c9301e: xor r10, rsi
    r10 = t5;

    // 0x141c93021: imul r10, rsi
    r10 = t6;

    // 0x141c93025: mov rcx, r10
    rcx = v4370;

    // 0x141c93028: shr rcx, 0x3c
    rcx = t7;

    // 0x141c9302c: mov rdx, r10
    rdx = v4370;

    // 0x141c9302f: shr rdx, 0x20
    rdx = t8;

    // 0x141c93033: shr rdx, cl
    rdx = t9;

    // 0x141c93040: add rcx, rax
    rcx = t10;

    // 0x141c93043: mov r14, rcx
    r14 = v4401;

    // 0x141c93046: xor rdx, r10
    rdx = t11;

    // 0x141c93049: imul rdx, rsi
    rdx = t12;

    // 0x141c93057: mov r10, r12
    r10 = v3296;

    // 0x141c9305a: xor r10, rax
    r10 = t13;

    // 0x141c9305d: imul r10, rax
    r10 = t14;

    // 0x141c93061: mov rcx, r10
    rcx = v4433;

    // 0x141c93064: shr rcx, 0x3c
    rcx = t15;

    // 0x141c93068: mov rsi, r10
    rsi = v4433;

    // 0x141c9306b: shr rsi, 0x20
    rsi = t16;

    // 0x141c9306f: shr rsi, cl
    rsi = t17;

    // 0x141c93072: xor rsi, r10
    rsi = t18;

    // 0x141c9307f: mov r11, r12
    r11 = v3296;

    // 0x141c93082: xor r11, r10
    r11 = t19;

    // 0x141c93085: imul r11, r10
    r11 = t20;

    // 0x141c93089: mov rcx, r11
    rcx = v4480;

    // 0x141c9308c: shr rcx, 0x3c
    rcx = t21;

    // 0x141c93090: mov rbx, r11
    rbx = v4480;

    // 0x141c93093: shr rbx, 0x20
    rbx = t22;

    // 0x141c93097: shr rbx, cl
    rbx = t23;

    // 0x141c9309a: imul rsi, rax
    rsi = t24;

    // 0x141c9309e: xor rbx, r11
    rbx = t25;

    // 0x141c930a1: imul rbx, r10
    rbx = t26;

    // 0x141c930b3: add r15, rdi
    r15 = v4288;

    // 0x141c930d0: xor rsi, rdx
    rsi = t27;

    // 0x141c930e4: add r10, rsi
    r10 = t28;

    // 0x141c930e7: xor rbx, rdx
    rbx = t29;

    // 0x141c930f6: xor r11, rbx
    r11 = t30;

    // 0x141c930f9: setne al
    rax = t31;

    // 0x141c9310d: mov rbx, r12
    rbx = v3296;

    // 0x141c93110: xor rbx, rax
    rbx = t32;

    // 0x141c93113: imul rbx, rax
    rbx = t33;

    // 0x141c93117: mov rcx, rbx
    rcx = v4671;

    // 0x141c9311a: shr rcx, 0x3c
    rcx = t34;

    // 0x141c9311e: mov r14, rbx
    r14 = v4671;

    // 0x141c93121: shr r14, 0x20
    r14 = t35;

    // 0x141c93125: shr r14, cl
    r14 = t36;

    // 0x141c93128: xor r14, rbx
    r14 = t37;

    // 0x141c9312b: imul r14, rax
    r14 = t38;

    // 0x141c9312f: xor r14, rdx
    r14 = t39;

    // 0x141c9313e: xor rcx, r14
    rcx = t40;

    // 0x141c93141: setne al
    rax = t41;

    // 0x141c9314d: or rcx, r11
    rcx = t42;

    // 0x141c93150: sete al
    rax = t43;

    // 0x141c9315d: mov rbx, r12
    rbx = v3296;

    // 0x141c93160: xor rbx, r11
    rbx = t44;

    // 0x141c93163: imul rbx, r11
    rbx = t45;

    // 0x141c93167: mov rcx, rbx
    rcx = v4774;

    // 0x141c9316a: shr rcx, 0x3c
    rcx = t46;

    // 0x141c9316e: mov r14, rbx
    r14 = v4774;

    // 0x141c93171: shr r14, 0x20
    r14 = t47;

    // 0x141c93175: shr r14, cl
    r14 = t48;

    // 0x141c93178: xor r14, rbx
    r14 = t49;

    // 0x141c9317b: imul r14, r11
    r14 = t50;

    // 0x141c9317f: xor r14, rdx
    r14 = t51;

    // 0x141c93193: setne sil
    rsi = t52;

    // 0x141c9319e: sete dl
    rdx = t53;

    // 0x141c931a1: mov rsi, rdx
    rsi = v4858;

    // 0x141c931ae: mov r9, qword ptr [rbp - 0x40]
    r9 = v3146;

    // 0x141c931b2: mov r11, r9
    r11 = v4864;

    // 0x141c931bc: mov rcx, r11
    rcx = v4875;

    // 0x141c931c3: mov r14, r11
    r14 = v4875;

    // 0x141c931cd: and esi, eax
    rsi = t54;

    // 0x141c931e7: mov rdx, r9
    rdx = v4864;

    // 0x141c931f1: mov rcx, rdx
    rcx = v4945;

    // 0x141c931f8: mov rbx, rdx
    rbx = v4945;

    // 0x141c93209: imul r10, rsi
    r10 = t55;

    // 0x141c9320d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3876;

    // 0x141c93221: sub r11, r10
    r11 = t56;

    // 0x141c93260: mov rdx, r9
    rdx = v4864;

    // 0x141c9326a: mov rcx, rdx
    rcx = v5091;

    // 0x141c93271: mov r15, rdx
    r15 = v5091;

    // 0x141c932ad: mov rdx, r9
    rdx = v4864;

    // 0x141c932b7: mov rcx, rdx
    rcx = v5195;

    // 0x141c932be: mov r15, rdx
    r15 = v5195;

    // 0x141c932fa: mov r15, r12
    r15 = v3296;

    // 0x141c932fd: xor r15, rax
    r15 = t57;

    // 0x141c93300: imul r15, rax
    r15 = t58;

    // 0x141c93304: mov rcx, r15
    rcx = v5299;

    // 0x141c93307: shr rcx, 0x3c
    rcx = t59;

    // 0x141c9330b: mov rdx, r15
    rdx = v5299;

    // 0x141c9330e: shr rdx, 0x20
    rdx = t60;

    // 0x141c93312: shr rdx, cl
    rdx = t61;

    // 0x141c93315: xor rdx, r15
    rdx = t62;

    // 0x141c93318: imul rdx, rax
    rdx = t63;

    // 0x141c93326: mov r13, r12
    r13 = v3296;

    // 0x141c93329: xor r13, r15
    r13 = t64;

    // 0x141c9332c: imul r13, r15
    r13 = t65;

    // 0x141c93330: mov rcx, r13
    rcx = v5350;

    // 0x141c93333: shr rcx, 0x3c
    rcx = t66;

    // 0x141c93337: mov rax, r13
    rax = v5350;

    // 0x141c9333a: shr rax, 0x20
    rax = t67;

    // 0x141c9333e: shr rax, cl
    rax = t68;

    // 0x141c93341: xor rax, r13
    rax = t69;

    // 0x141c93344: imul rax, r15
    rax = t70;

    // 0x141c93348: xor rdx, rax
    rdx = t71;

    // 0x141c93357: xor rdi, rdx
    rdi = t72;

    // 0x141c93361: setne cl
    rcx = t73;

    // 0x141c93364: mov edi, ecx
    rdi = t74;

    // 0x141c93373: mov r15, r12
    r15 = v3296;

    // 0x141c9337d: xor r15, rdx
    r15 = t75;

    // 0x141c93380: imul r15, rdx
    r15 = t76;

    // 0x141c93384: mov rcx, r15
    rcx = v5458;

    // 0x141c93387: shr rcx, 0x3c
    rcx = t77;

    // 0x141c9338b: mov r13, r15
    r13 = v5458;

    // 0x141c9338e: shr r13, 0x20
    r13 = t78;

    // 0x141c93392: shr r13, cl
    r13 = t79;

    // 0x141c93395: xor r13, r15
    r13 = t80;

    // 0x141c93398: imul r13, rdx
    r13 = t81;

    // 0x141c9339c: xor r13, rax
    r13 = t82;

    // 0x141c933b0: sete sil
    rsi = t83;

    // 0x141c933bb: setne dl
    rdx = t84;

    // 0x141c933ce: xor r12, rsi
    r12 = t85;

    // 0x141c933d1: imul r12, rsi
    r12 = t86;

    // 0x141c933d5: mov rcx, r12
    rcx = v5560;

    // 0x141c933d8: shr rcx, 0x3c
    rcx = t87;

    // 0x141c933dc: mov r13, r12
    r13 = v5560;

    // 0x141c933df: shr r13, 0x20
    r13 = t88;

    // 0x141c933e3: shr r13, cl
    r13 = t89;

    // 0x141c933e6: xor r13, r12
    r13 = t90;

    // 0x141c933e9: imul r13, rsi
    r13 = t91;

    // 0x141c933ed: xor r13, rax
    r13 = t92;

    // 0x141c933f0: mov eax, edx
    rax = t93;

    // 0x141c933f2: or eax, edi
    rax = t94;

    // 0x141c933fe: xor rcx, r13
    rcx = t95;

    // 0x141c9340d: setne cl
    rcx = t96;

    // 0x141c93416: or eax, ecx
    rax = t97;

    // 0x141c9342f: mov rcx, r9
    rcx = v5675;

    // 0x141c93436: mov r8, r9
    r8 = v5675;

    // 0x141c93456: add r11, r10
    r11 = v4985;

    // 0x141c93459: mov rax, r8
    rax = v5729;

    // 0x141c9345c: sub rax, r11
    rax = t98;

    // 0x141c93469: add r9, rax
    r9 = t99;

    // 0x141c93483: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2831;

    // 0x141c9348a: mov rdx, r13
    rdx = v5799;

    // 0x141c9348d: xor rdx, rax
    rdx = t100;

    // 0x141c93490: imul rdx, rax
    rdx = t101;

    // 0x141c93494: mov rcx, rdx
    rcx = v5810;

    // 0x141c93497: shr rcx, 0x3c
    rcx = t102;

    // 0x141c9349b: mov r14, rdx
    r14 = v5810;

    // 0x141c9349e: shr r14, 0x20
    r14 = t103;

    // 0x141c934a2: shr r14, cl
    r14 = t104;

    // 0x141c934a5: add r9, r11
    r9 = v5747;

    // 0x141c934a8: xor r14, rdx
    r14 = t105;

    // 0x141c934ab: imul r14, rax
    r14 = t106;

    // 0x141c934b9: mov rdx, r13
    rdx = v5799;

    // 0x141c934bc: mov rsi, r13
    rsi = v5799;

    // 0x141c934bf: xor rdx, rax
    rdx = t107;

    // 0x141c934c2: imul rdx, rax
    rdx = t108;

    // 0x141c934c6: mov rcx, rdx
    rcx = v5871;

    // 0x141c934c9: shr rcx, 0x3c
    rcx = t109;

    // 0x141c934cd: mov r11, rdx
    r11 = v5871;

    // 0x141c934d0: shr r11, 0x20
    r11 = t110;

    // 0x141c934d4: shr r11, cl
    r11 = t111;

    // 0x141c934d7: xor r11, rdx
    r11 = t112;

    // 0x141c934da: imul r11, rax
    r11 = t113;

    // 0x141c934de: mov r12, qword ptr [rbp - 0x50]
    r12 = v2906;

    // 0x141c934e5: mov r13, qword ptr [rbp - 0x28]
    r13 = v2846;

    // 0x141c934f6: sub r8, r9
    r8 = t114;

    // 0x141c93507: xor r11, r14
    r11 = t115;

    // 0x141c93519: sete cl
    rcx = t116;

    // 0x141c93529: mov rdx, rsi
    rdx = v5862;

    // 0x141c9352c: xor rdx, rax
    rdx = t117;

    // 0x141c9352f: imul rdx, rax
    rdx = t118;

    // 0x141c93533: mov rcx, rdx
    rcx = v5995;

    // 0x141c93536: shr rcx, 0x3c
    rcx = t119;

    // 0x141c9353a: mov r11, rdx
    r11 = v5995;

    // 0x141c9353d: shr r11, 0x20
    r11 = t120;

    // 0x141c93541: shr r11, cl
    r11 = t121;

    // 0x141c93544: xor r11, rdx
    r11 = t122;

    // 0x141c93547: imul r11, rax
    r11 = t123;

    // 0x141c9354b: xor r11, r14
    r11 = t124;

    // 0x141c9355d: sete cl
    rcx = t125;

    // 0x141c9356d: mov rdx, rsi
    rdx = v5862;

    // 0x141c93570: xor rdx, rax
    rdx = t126;

    // 0x141c93573: imul rdx, rax
    rdx = t127;

    // 0x141c93577: mov rcx, rdx
    rcx = v6079;

    // 0x141c9357a: shr rcx, 0x3c
    rcx = t128;

    // 0x141c9357e: mov r11, rdx
    r11 = v6079;

    // 0x141c93581: shr r11, 0x20
    r11 = t129;

    // 0x141c93585: shr r11, cl
    r11 = t130;

    // 0x141c93588: xor r11, rdx
    r11 = t131;

    // 0x141c9358b: imul r11, rax
    r11 = t132;

    // 0x141c9358f: xor r11, r14
    r11 = t133;

    // 0x141c935a1: sete bl
    rbx = t134;

    // 0x141c935b1: mov rdx, rsi
    rdx = v5862;

    // 0x141c935b4: xor rdx, rax
    rdx = t135;

    // 0x141c935b7: imul rdx, rax
    rdx = t136;

    // 0x141c935bb: mov rcx, rdx
    rcx = v6163;

    // 0x141c935be: shr rcx, 0x3c
    rcx = t137;

    // 0x141c935c2: mov rsi, rdx
    rsi = v6163;

    // 0x141c935c5: shr rsi, 0x20
    rsi = t138;

    // 0x141c935c9: shr rsi, cl
    rsi = t139;

    // 0x141c935cc: xor rsi, rdx
    rsi = t140;

    // 0x141c935cf: imul rsi, rax
    rsi = t141;

    // 0x141c935d3: xor rsi, r14
    rsi = t142;

    // 0x141c935dd: mov rax, rsi
    rax = v6203;

    // 0x141c935e0: sub rax, r9
    rax = t143;

    // 0x141c935e3: sub rax, r8
    rax = v6223;

    // 0x141c935f4: add r11, rax
    r11 = t144;

    // 0x141c93601: mov r10, qword ptr [rbp - 0x108]
    r10 = v3120;

    // 0x141c93608: mov rax, r10
    rax = v6262;

    // 0x141c9360b: xor rax, rsi
    rax = t145;

    // 0x141c9360e: imul rax, rsi
    rax = t146;

    // 0x141c93612: mov rcx, rax
    rcx = v6273;

    // 0x141c93615: shr rcx, 0x3c
    rcx = t147;

    // 0x141c93619: mov r14, rax
    r14 = v6273;

    // 0x141c9361c: shr r14, 0x20
    r14 = t148;

    // 0x141c93620: shr r14, cl
    r14 = t149;

    // 0x141c93623: xor r14, rax
    r14 = t150;

    // 0x141c93630: mov rdx, r10
    rdx = v6262;

    // 0x141c93633: xor rdx, r15
    rdx = t151;

    // 0x141c93636: imul rdx, r15
    rdx = t152;

    // 0x141c9363a: mov rcx, rdx
    rcx = v6320;

    // 0x141c9363d: shr rcx, 0x3c
    rcx = t153;

    // 0x141c93641: mov rax, rdx
    rax = v6320;

    // 0x141c93644: shr rax, 0x20
    rax = t154;

    // 0x141c93648: shr rax, cl
    rax = t155;

    // 0x141c9364b: imul r14, rsi
    r14 = t156;

    // 0x141c9364f: xor rax, rdx
    rax = t157;

    // 0x141c93652: imul rax, r15
    rax = t158;

    // 0x141c93656: mov ecx, dword ptr [rbp - 0x40]
    rcx = t159;

    // 0x141c93659: and cl, byte ptr [rbp - 0x38]
    rcx = t160;

    // 0x141c9365c: mov edx, ebx
    rdx = t161;

    // 0x141c93661: movzx ecx, cl
    rcx = t162;

    // 0x141c9367a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2874;

    // 0x141c93684: add r15, r9
    r15 = v5839;

    // 0x141c93691: sub r8, r15
    r8 = t163;

    // 0x141c936a2: xor rax, r14
    rax = t164;

    // 0x141c936b4: sete dl
    rdx = t165;

    // 0x141c936c4: mov rax, r10
    rax = v6262;

    // 0x141c936c7: xor rax, rdi
    rax = t166;

    // 0x141c936ca: imul rax, rdi
    rax = t167;

    // 0x141c936ce: mov rcx, rax
    rcx = v6509;

    // 0x141c936d1: shr rcx, 0x3c
    rcx = t168;

    // 0x141c936d5: mov rsi, rax
    rsi = v6509;

    // 0x141c936d8: shr rsi, 0x20
    rsi = t169;

    // 0x141c936dc: shr rsi, cl
    rsi = t170;

    // 0x141c936df: xor rsi, rax
    rsi = t171;

    // 0x141c936e2: imul rsi, rdi
    rsi = t172;

    // 0x141c936e8: xor rsi, r14
    rsi = t173;

    // 0x141c936fa: sete al
    rax = t174;

    // 0x141c936fd: mov ebx, eax
    rbx = t175;

    // 0x141c9370c: mov rax, r10
    rax = v6262;

    // 0x141c9370f: xor rax, rsi
    rax = t176;

    // 0x141c93712: imul rax, rsi
    rax = t177;

    // 0x141c93716: mov rcx, rax
    rcx = v6603;

    // 0x141c93719: shr rcx, 0x3c
    rcx = t178;

    // 0x141c9371d: mov rdi, rax
    rdi = v6603;

    // 0x141c93720: shr rdi, 0x20
    rdi = t179;

    // 0x141c93724: shr rdi, cl
    rdi = t180;

    // 0x141c93731: mov r12, qword ptr [rbp - 0x30]
    r12 = v4031;

    // 0x141c93735: mov r13, qword ptr [rbp - 0x68]
    r13 = v4547;

    // 0x141c9373d: xor rdi, rax
    rdi = t181;

    // 0x141c93740: imul rdi, rsi
    rdi = t182;

    // 0x141c93744: xor rdi, r14
    rdi = t183;

    // 0x141c93759: sete cl
    rcx = t184;

    // 0x141c9375f: mov eax, ebx
    rax = t175;

    // 0x141c93761: and eax, ecx
    rax = t185;

    // 0x141c93765: mov r12, rax
    r12 = v6698;

    // 0x141c93772: xor r10, rax
    r10 = t186;

    // 0x141c93775: imul r10, rax
    r10 = t187;

    // 0x141c93779: mov rcx, r10
    rcx = v6716;

    // 0x141c9377c: shr rcx, 0x3c
    rcx = t188;

    // 0x141c93780: mov rsi, r10
    rsi = v6716;

    // 0x141c93783: shr rsi, 0x20
    rsi = t189;

    // 0x141c93787: shr rsi, cl
    rsi = t190;

    // 0x141c9378a: xor rsi, r10
    rsi = t191;

    // 0x141c9378d: imul rsi, rax
    rsi = t192;

    // 0x141c93791: xor rsi, r14
    rsi = t193;

    // 0x141c9379b: mov rax, rsi
    rax = v6756;

    // 0x141c9379e: sub rax, r9
    rax = t194;

    // 0x141c937a1: sub rax, qword ptr [rbp - 0x70]
    rax = v6776;

    // 0x141c937a5: sub rax, r11
    rax = v6784;

    // 0x141c937a8: sub rax, r8
    rax = v6792;

    // 0x141c937b5: add rcx, rax
    rcx = t195;

    // 0x141c937b8: mov r11, qword ptr [rbp - 0x110]
    r11 = v2818;

    // 0x141c937bf: add r15, r11
    r15 = t196;

    // 0x141c937c2: add r15, r8
    r15 = v6820;

    // 0x141c937cf: add rax, r15
    rax = t197;

    // 0x141c937d6: add rax, rcx
    rax = v6838;

    // 0x141c937e7: mov r14, qword ptr [rbp - 0x28]
    r14 = v2846;

    // 0x141c937f8: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2831;

    // 0x141c937ff: imul rax, r9
    rax = t198;

    // 0x141c93803: add rcx, qword ptr [rbp - 0xe0]
    rcx = t199;

    // 0x141c93814: mov rsi, rdx
    rsi = v6896;

    // 0x141c93817: sub rsi, rcx
    rsi = t200;

    // 0x141c9381a: add rax, rsi
    rax = t201;

    // 0x141c9381d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4905;

    // 0x141c93824: imul rax, r10
    rax = t202;

    // 0x141c93828: mov r8, r9
    r8 = v6882;

    // 0x141c9382b: sub r8, rcx
    r8 = t203;

    // 0x141c9382e: sub r8, rax
    r8 = t204;

    // 0x141c93831: add r8, rdx
    r8 = t205;

    // 0x141c9383e: imul rdx, r9
    rdx = t206;

    // 0x141c93842: add rdx, rsi
    rdx = t207;

    // 0x141c93845: sub rdx, rax
    rdx = t208;

    // 0x141c93848: add rax, rcx
    rax = t209;

    // 0x141c9384b: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5934;

    // 0x141c93852: mov rcx, r9
    rcx = v6978;

    // 0x141c93855: or rcx, qword ptr [rbp - 0x118]
    rcx = v5010;

    // 0x141c9385c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6395;

    // 0x141c93863: mov rsi, rdi
    rsi = v6989;

    // 0x141c93866: or rsi, rcx
    rsi = v6982;

    // 0x141c93869: mov r13, rcx
    r13 = v6982;

    // 0x141c9386c: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5775;

    // 0x141c93873: or rsi, rbx
    rsi = v7002;

    // 0x141c9387a: mov rcx, rsi
    rcx = v7004;

    // 0x141c93881: sub rdx, rcx
    rdx = v6962;

    // 0x141c93884: sub r8, rcx
    r8 = v6940;

    // 0x141c93887: add rax, rcx
    rax = v6970;

    // 0x141c9388a: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6448;

    // 0x141c93895: sub r8, rdx
    r8 = v7036;

    // 0x141c93898: add rax, rdx
    rax = v7044;

    // 0x141c938a5: add rcx, rax
    rcx = t210;

    // 0x141c938b0: add rcx, r8
    rcx = v7076;

    // 0x141c938d1: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3021;

    // 0x141c938d8: imul rdx, r8
    rdx = t211;

    // 0x141c938e9: add rdx, rax
    rdx = v7131;

    // 0x141c938ec: add rax, r8
    rax = v7129;

    // 0x141c938ef: imul rdx, r10
    rdx = t212;

    // 0x141c938f3: sub rax, rdx
    rax = t213;

    // 0x141c938f6: add rdx, rcx
    rdx = t214;

    // 0x141c93903: add r10, rdx
    r10 = t215;

    // 0x141c93906: or r13, r15
    r13 = v7052;

    // 0x141c93910: mov rcx, r12
    rcx = v6705;

    // 0x141c93913: or rcx, rdi
    rcx = v6989;

    // 0x141c9391d: or rcx, r13
    rcx = v7191;

    // 0x141c93920: or rcx, rbx
    rcx = v7002;

    // 0x141c9392e: add r10, rax
    r10 = v7183;

    // 0x141c93945: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3296;

    // 0x141c9394c: imul rax, rbx
    rax = t216;

    // 0x141c93952: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5620;

    // 0x141c93959: or rcx, qword ptr [rbp - 0x160]
    rcx = t217;

    // 0x141c93967: mov r10, qword ptr [rbp - 0x90]
    r10 = v4566;

    // 0x141c9396e: mov r15, qword ptr [r10 + rcx]
    r15 = v3812;

    // 0x141c93972: mov r10, qword ptr [rbp - 0x88]
    r10 = v4581;

    // 0x141c9397e: sete dl
    rdx = t218;

    // 0x141c93981: mov r10, qword ptr [rbp - 0x148]
    r10 = v5529;

    // 0x141c93988: and r10d, edx
    r10 = t219;

    // 0x141c9398b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3846;

    // 0x141c93992: or rdx, r9
    rdx = v7330;

    // 0x141c93995: or rdx, r10
    rdx = t220;

    // 0x141c93998: mov r9, qword ptr [rbp - 0x80]
    r9 = v5162;

    // 0x141c9399c: or r9, rdi
    r9 = v7346;

    // 0x141c9399f: or r9, rdx
    r9 = t221;

    // 0x141c939a2: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5058;

    // 0x141c939ad: or r8, r9
    r8 = t222;

    // 0x141c939b0: imul r8, rbx
    r8 = t223;

    // 0x141c939c5: mov r9, r8
    r9 = v7378;

    // 0x141c939c8: imul r9, r10
    r9 = t224;

    // 0x141c939cc: add r9, rax
    r9 = t225;

    // 0x141c939f6: imul rax, rbx
    rax = t226;

    // 0x141c93a16: mov r9, r11
    r9 = v6818;

    // 0x141c93a1c: add r12, qword ptr [rbp - 0x98]
    r12 = t227;

    // 0x141c93a3e: mov ebx, dword ptr [rbp - 0xe8]
    rbx = t228;

    // 0x141c93a44: mov eax, ebx
    rax = t228;

    // 0x141c93a46: mov edx, dword ptr [rbp - 0xec]
    rdx = t229;

    // 0x141c93a4c: or al, dl
    rax = t230;

    // 0x141c93a4e: mov ecx, edx
    rcx = t229;

    // 0x141c93a50: mov r8d, dword ptr [rbp - 0xc]
    r8 = t231;

    // 0x141c93a54: or cl, r8b
    rcx = t232;

    // 0x141c93a57: or cl, bl
    rcx = t233;

    // 0x141c93a59: or ebx, edx
    rbx = t234;

    // 0x141c93a5b: mov edx, r8d
    rdx = t231;

    // 0x141c93a5e: or al, dl
    rax = t235;

    // 0x141c93a60: or ebx, r8d
    rbx = t236;

    // 0x141c93a63: mov r13d, ebx
    r13 = t236;

    // 0x141c93a66: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3876;

    // 0x141c93aa8: sub cl, r12b
    rcx = t237;

    // 0x141c93aaf: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2846;

    // 0x141c93abc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2906;

    // 0x141c93ac5: mov r8, rdx
    r8 = v7746;

    // 0x141c93aca: add bl, r12b
    rbx = t238;

    // 0x141c93acd: sub al, bl
    rax = t239;

    // 0x141c93acf: add al, 0x49
    rax = t240;

    // 0x141c93adf: mov rax, r9
    rax = v7495;

    // 0x141c93ae5: add rdx, qword ptr [rbp - 0x178]
    rdx = t241;

    // 0x141c93af9: add r9, qword ptr [rbp - 0x130]
    r9 = t242;

    // 0x141c93b00: mov eax, dword ptr [rbp - 0x14]
    rax = t243;

    // 0x141c93b03: and al, dil
    rax = t244;

    // 0x141c93b06: mov ecx, dword ptr [rbp - 0xe4]
    rcx = t162;

    // 0x141c93b0c: and cl, al
    rcx = t245;

    // 0x141c93b0e: add sil, bl
    rsi = t246;

    // 0x141c93b11: mov eax, edx
    rax = t247;

    // 0x141c93b13: sub al, sil
    rax = t248;

    // 0x141c93b16: mul cl
    rax = t249;

    // 0x141c93b18: mov edi, r9d
    rdi = t250;

    // 0x141c93b1b: sub dil, sil
    rdi = t251;

    // 0x141c93b1e: lea ebx, [rsi + rax]
    rbx = t252;

    // 0x141c93b21: sub dil, al
    rdi = t251;

    // 0x141c93b24: mov eax, dword ptr [rbp - 0x58]
    rax = t253;

    // 0x141c93b27: and al, byte ptr [rbp - 0x5c]
    rax = t254;

    // 0x141c93b2a: mov ecx, dword ptr [rbp - 0x54]
    rcx = t255;

    // 0x141c93b2d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2874;

    // 0x141c93b31: and cl, sil
    rcx = t256;

    // 0x141c93b34: and cl, al
    rcx = t256;

    // 0x141c93b3d: mov al, 0xa5
    rax = t257;

    // 0x141c93b3f: sub al, bl
    rax = t258;

    // 0x141c93b41: mul r14b
    rax = t259;

    // 0x141c93b47: sub dil, al
    rdi = t251;

    // 0x141c93b4a: mov eax, edi
    rax = t260;

    // 0x141c93b4c: mul cl
    rax = t261;

    // 0x141c93b51: mov rax, qword ptr [rbp - 0x68]
    rax = v6850;

    // 0x141c93b55: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v2673;

    // 0x141c93b60: mov rax, qword ptr [rbp - 0x158]
    rax = v7099;

    // 0x141c93b6c: mov rax, qword ptr [rbp - 0x140]
    rax = v7258;

    // 0x141c93b8e: add rcx, qword ptr [rbp - 0x88]
    rcx = t262;

    // 0x141c93b9f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7378;

    // 0x141c93ba6: imul rsi, rax
    rsi = t263;

    // 0x141c93baa: add rcx, rsi
    rcx = t264;

    // 0x141c93bad: imul r10, qword ptr [rbp - 0xb0]
    r10 = t265;

    // 0x141c93bb5: add r10, rsi
    r10 = t266;

    // 0x141c93bb8: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6448;

    // 0x141c93bc3: mov rax, qword ptr [rbp - 0xa0]
    rax = v7401;

    // 0x141c93bca: add rax, rcx
    rax = v8094;

    // 0x141c93bcd: sub r10, rcx
    r10 = v8080;

    // 0x141c93bd0: mov r13, qword ptr [rbp - 0x30]
    r13 = v6705;

    // 0x141c93bd8: add r10, rax
    r10 = v8096;

    // 0x141c93beb: or rdi, qword ptr [rbp - 0x1b8]
    rdi = v2936;

    // 0x141c93c0c: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3727;

    // 0x141c93c23: or rdi, rsi
    rdi = v8150;

    // 0x141c93c26: mov rax, rsi
    rax = v8088;

    // 0x141c93c29: mov r8, qword ptr [rbp - 0x150]
    r8 = v7211;

    // 0x141c93c30: or rdi, r8
    rdi = v8196;

    // 0x141c93c33: imul r10, rdi
    r10 = v8168;

    // 0x141c93c4c: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3066;

    // 0x141c93c57: mov r10, qword ptr [rbp - 0x190]
    r10 = v4288;

    // 0x141c93c61: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4905;

    // 0x141c93c68: imul rcx, r11
    rcx = t267;

    // 0x141c93c6c: add rcx, r10
    rcx = t268;

    // 0x141c93c6f: sub rsi, rcx
    rsi = t269;

    // 0x141c93c72: mov r10, qword ptr [rbp - 0x70]
    r10 = v7004;

    // 0x141c93c7a: mov r15, qword ptr [rbp - 0x90]
    r15 = v7312;

    // 0x141c93c81: sub r15, rcx
    r15 = t270;

    // 0x141c93c84: add rcx, r10
    rcx = v8261;

    // 0x141c93c87: sub r15, r10
    r15 = v8285;

    // 0x141c93c8a: sub rsi, r10
    rsi = v8269;

    // 0x141c93c91: add rcx, r15
    rcx = v8293;

    // 0x141c93c94: sub rsi, r15
    rsi = v8309;

    // 0x141c93c9b: add rsi, rcx
    rsi = v8321;

    // 0x141c93ca6: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4845;

    // 0x141c93cad: or rsi, qword ptr [rbp - 0x188]
    rsi = t271;

    // 0x141c93cb4: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4647;

    // 0x141c93cbb: or rcx, rsi
    rcx = t272;

    // 0x141c93cbe: or rcx, qword ptr [rbp - 0x168]
    rcx = v8371;

    // 0x141c93cc5: or rcx, r8
    rcx = v8378;

    // 0x141c93cc8: or rcx, qword ptr [rbp - 0xd0]
    rcx = v8385;

    // 0x141c93ccf: mov rsi, rcx
    rsi = v8392;

    // 0x141c93cdc: imul rcx, rsi
    rcx = t273;

    // 0x141c93cea: add r10, rcx
    r10 = t274;

    // 0x141c93ced: imul r10, qword ptr [rbp - 0x1c0]
    r10 = t275;

    // 0x141c93d07: mov r8, qword ptr [rbp - 0x28]
    r8 = v2846;

    // 0x141c93d0e: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3094;

    // 0x141c93d15: sub r10, r14
    r10 = t276;

    // 0x141c93d18: sub r10, rcx
    r10 = t277;

    // 0x141c93d1b: mov r15, r10
    r15 = v8453;

    // 0x141c93d28: add r10, r15
    r10 = t278;

    // 0x141c93d3b: imul r10, rdi
    r10 = v8465;

    // 0x141c93d3f: add r15, r10
    r15 = t279;

    // 0x141c93d4a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2831;

    // 0x141c93d51: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3120;

    // 0x141c93d58: sub rcx, rsi
    rcx = t280;

    // 0x141c93d5b: imul rcx, rdi
    rcx = v8518;

    // 0x141c93d5f: add rcx, rsi
    rcx = t281;

    // 0x141c93d74: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v3133;

    // 0x141c93d7b: imul rcx, r10
    rcx = t282;

    // 0x141c93d7f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3296;

    // 0x141c93d86: sub rcx, rdi
    rcx = t283;

    // 0x141c93d89: imul rcx, r11
    rcx = t284;

    // 0x141c93d8d: sub r10, rdi
    r10 = t285;

    // 0x141c93d90: add rdi, rcx
    rdi = t286;

    // 0x141c93d93: sub r10, rcx
    r10 = t287;

    // 0x141c93d9e: add r10, rdi
    r10 = v8579;

    // 0x141c93da9: add bl, byte ptr [rbp - 0x10]
    rbx = t288;

    // 0x141c93dac: add bl, byte ptr [rbp - 0xc]
    rbx = t288;

    // 0x141c93db7: mov r13, qword ptr [rbp - 0x78]
    r13 = v7505;

    // 0x141c93dbb: mov eax, r13d
    rax = t289;

    // 0x141c93dbe: shr eax, 8
    rax = t290;

    // 0x141c93dc1: mov r14, qword ptr [rbp - 0x98]
    r14 = v7523;

    // 0x141c93dce: sub ecx, eax
    rcx = t291;

    // 0x141c93dd6: add edi, eax
    rdi = t290;

    // 0x141c93ddd: lea rax, [rsi + rcx]
    rax = t292;

    // 0x141c93deb: and rbx, rax
    rbx = t293;

    // 0x141c93dee: sub eax, edi
    rax = t294;

    // 0x141c93df0: mov r10d, edi
    r10 = t290;

    // 0x141c93dfa: mov r15, qword ptr [rbp - 0x50]
    r15 = v2906;

    // 0x141c93e07: add eax, r10d
    rax = t290;

    // 0x141c93e0a: mov r8d, dword ptr [rbp - 0x38]
    r8 = t295;

    // 0x141c93e0e: and r8b, byte ptr [rbp - 0x14]
    r8 = t296;

    // 0x141c93e12: and r8b, byte ptr [rbp - 0x40]
    r8 = t297;

    // 0x141c93e16: movzx r10d, r8b
    r10 = t298;

    // 0x141c93e1d: mov r8d, edx
    r8 = t299;

    // 0x141c93e20: shr r8d, 8
    r8 = t300;

    // 0x141c93e24: sub r8d, eax
    r8 = t301;

    // 0x141c93e2b: mov r10d, eax
    r10 = t290;

    // 0x141c93e2e: neg r10d
    r10 = t302;

    // 0x141c93e31: sub r10d, r8d
    r10 = t302;

    // 0x141c93e34: mov r15d, r9d
    r15 = t303;

    // 0x141c93e37: shr r15d, 8
    r15 = t304;

    // 0x141c93e3b: sub r15d, eax
    r15 = t305;

    // 0x141c93e3e: sub r15d, r8d
    r15 = t305;

    // 0x141c93e41: add r8d, eax
    r8 = t290;

    // 0x141c93e44: add r10d, 0xffb852d0
    r10 = t306;

    // 0x141c93e53: sub r15d, r10d
    r15 = t305;

    // 0x141c93e56: add r8d, r10d
    r8 = t290;

    // 0x141c93e5e: add r8d, r15d
    r8 = t290;

    // 0x141c93e61: shr r13, 0x20
    r13 = t307;

    // 0x141c93e69: sub r14d, r13d
    r14 = t308;

    // 0x141c93e6c: mov r15, r14
    r15 = v8911;

    // 0x141c93e6f: mov r14, qword ptr [rbp - 0x20]
    r14 = v7694;

    // 0x141c93e80: shr r8d, 0x10
    r8 = t309;

    // 0x141c93e84: mov rax, rbx
    rax = v8691;

    // 0x141c93e87: shr rax, 0x18
    rax = t310;

    // 0x141c93e8b: shr rsi, 0x27
    rsi = t311;

    // 0x141c93e9a: adc esi, 0
    rsi = t312;

    // 0x141c93e9d: mov r8, r14
    r8 = v8923;

    // 0x141c93ea0: add r8d, r13d
    r8 = t313;

    // 0x141c93ea3: mov ecx, esi
    rcx = t312;

    // 0x141c93ea5: shl ecx, 0xf
    rcx = t314;

    // 0x141c93ea8: sub eax, r8d
    rax = t315;

    // 0x141c93eab: add eax, ecx
    rax = t316;

    // 0x141c93eb0: mov edi, dword ptr [rbp - 0x40]
    rdi = t317;

    // 0x141c93eb3: and edi, dword ptr [rbp - 0x14]
    rdi = t318;

    // 0x141c93eb6: mov ecx, dword ptr [rbp - 0x38]
    rcx = t319;

    // 0x141c93ebe: add eax, r8d
    rax = t313;

    // 0x141c93ec1: shr rdx, 0x20
    rdx = t320;

    // 0x141c93ec5: sub edx, eax
    rdx = t321;

    // 0x141c93eca: mov ecx, dword ptr [rbp - 0x58]
    rcx = t322;

    // 0x141c93ecd: and ecx, dword ptr [rbp - 0x5c]
    rcx = t323;

    // 0x141c93ed0: mov edi, dword ptr [rbp - 0x54]
    rdi = t324;

    // 0x141c93ed3: mov r8, qword ptr [rbp - 0x48]
    r8 = v2874;

    // 0x141c93ede: mov ecx, eax
    rcx = t313;

    // 0x141c93ee0: neg ecx
    rcx = t325;

    // 0x141c93ee2: sub ecx, edx
    rcx = t325;

    // 0x141c93ee4: add ecx, 0xb7fb35fc
    rcx = t326;

    // 0x141c93eee: shr r9, 0x20
    r9 = t327;

    // 0x141c93ef2: sub r9d, eax
    r9 = t328;

    // 0x141c93ef5: sub r9d, edx
    r9 = t328;

    // 0x141c93ef8: sub r9d, ecx
    r9 = t328;

    // 0x141c93eff: add edx, eax
    rdx = t313;

    // 0x141c93f01: add edx, ecx
    rdx = t313;

    // 0x141c93f03: add edx, r9d
    rdx = t313;

    // 0x141c93f0e: shr esi, 0x11
    rsi = t329;

    // 0x141c93f13: sub cl, sil
    rcx = t330;

    // 0x141c93f16: mov al, byte ptr [rbp - 8]
    rax = t331;

    // 0x141c93f19: mul cl
    rax = t332;

    // 0x141c93f1b: add al, sil
    rax = t333;

    // 0x141c93f1e: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3053;

    // 0x141c93f25: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2818;

    // 0x141c93f65: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2846;

    // 0x141c93f81: add rax, rcx
    rax = v9312;

    // 0x141c93fcb: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4905;

    // 0x141c93fd2: imul rax, rcx
    rax = t334;

    // 0x141c93fe0: imul rdx, rcx
    rdx = t335;

    // 0x141c93fee: add rcx, rdx
    rcx = t336;

    // 0x141c93ff9: sub rdx, rcx
    rdx = v9399;

    // 0x141c94006: add rsi, rdx
    rsi = t337;

    // 0x141c94011: sub rdx, rsi
    rdx = v9417;

    // 0x141c9401e: add rdi, rdx
    rdi = t338;

    // 0x141c94029: sub rdx, rdi
    rdx = v9439;

    // 0x141c94036: add r8, rdx
    r8 = t339;

    // 0x141c94041: sub rdx, r8
    rdx = v9461;

    // 0x141c9404e: add r9, rdx
    r9 = t340;

    // 0x141c94059: sub rdx, r9
    rdx = v9483;

    // 0x141c94066: add r10, rdx
    r10 = t341;

    // 0x141c9406e: add rax, rbx
    rax = t342;

    // 0x141c94071: add rax, rcx
    rax = v9527;

    // 0x141c94074: add rax, rsi
    rax = v9535;

    // 0x141c94077: add rax, rdi
    rax = v9543;

    // 0x141c9407a: add rax, r8
    rax = v9551;

    // 0x141c9407d: add rax, r9
    rax = v9559;

    // 0x141c94080: add rax, r10
    rax = v9567;

    // 0x141c9408d: add rcx, rax
    rcx = t343;

    // 0x141c94090: add rcx, qword ptr [rbp - 0x68]
    rcx = t344;

    // 0x141c9409b: pop rbp
    rbp = v2057;

    // 0x140395dd0: mov rsp, r12
    rsp = v7992;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8005;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8018;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8118;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8341;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8417;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8495;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8530;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8599;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140395de0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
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
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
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
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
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
    *(uint8_t*)0x7fff001feecf = t366;
    *(uint8_t*)0x7fff001feece = t367;
    *(uint8_t*)0x7fff001feecd = t368;
    *(uint8_t*)0x7fff001feecc = t369;
    *(uint8_t*)0x7fff001feecb = t370;
    *(uint8_t*)0x7fff001feeca = t371;
    *(uint8_t*)0x7fff001feec9 = t372;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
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
    *(uint8_t*)0x7fff001fef2f = t380;
    *(uint8_t*)0x7fff001fef2e = t381;
    *(uint8_t*)0x7fff001fef2d = t382;
    *(uint8_t*)0x7fff001fef2c = t383;
    *(uint8_t*)0x7fff001fef2b = t384;
    *(uint8_t*)0x7fff001fef2a = t385;
    *(uint8_t*)0x7fff001fef29 = t386;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t387;
    *(uint8_t*)0x7fff001fef3e = t388;
    *(uint8_t*)0x7fff001fef3d = t389;
    *(uint8_t*)0x7fff001fef3c = t390;
    *(uint8_t*)0x7fff001fef3b = t391;
    *(uint8_t*)0x7fff001fef3a = t392;
    *(uint8_t*)0x7fff001fef39 = t393;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t394;
    *(uint8_t*)0x7fff001fef46 = t395;
    *(uint8_t*)0x7fff001fef45 = t396;
    *(uint8_t*)0x7fff001fef44 = t397;
    *(uint8_t*)0x7fff001fef43 = t398;
    *(uint8_t*)0x7fff001fef42 = t399;
    *(uint8_t*)0x7fff001fef41 = t400;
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
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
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
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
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
    *(uint8_t*)0x7fff001fefb7 = t422;
    *(uint8_t*)0x7fff001fefb6 = t423;
    *(uint8_t*)0x7fff001fefb5 = t424;
    *(uint8_t*)0x7fff001fefb4 = t425;
    *(uint8_t*)0x7fff001fefb3 = t426;
    *(uint8_t*)0x7fff001fefb2 = t427;
    *(uint8_t*)0x7fff001fefb1 = t428;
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

    // 0x1404495c8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140132de4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140132df2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140132e04: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140132e19: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141c92aa1: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c92ab0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xf3;
    *(uint8_t*)0x7fff001fed26 = 0x58;
    *(uint8_t*)0x7fff001fed25 = 0xd0;
    *(uint8_t*)0x7fff001fed24 = 0x4e;
    *(uint8_t*)0x7fff001fed23 = 0x7d;
    *(uint8_t*)0x7fff001fed22 = 0xfb;
    *(uint8_t*)0x7fff001fed21 = 0x2d;
    *(uint64_t*)0x7fff001fed20 = v2818;

    // 0x141c92abc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t429;
    *(uint8_t*)0x7fff001fed5e = t430;
    *(uint8_t*)0x7fff001fed5d = t431;
    *(uint8_t*)0x7fff001fed5c = t432;
    *(uint8_t*)0x7fff001fed5b = t433;
    *(uint8_t*)0x7fff001fed5a = t434;
    *(uint8_t*)0x7fff001fed59 = t435;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x141c92aec: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd106569e5d59e734;

    // 0x141c92af5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2874;

    // 0x141c92b05: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe26c9f43af398eba;

    // 0x141c92b0b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2906;

    // 0x141c92b1b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe26c9f43af398eb9;

    // 0x141c92b24: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2936;

    // 0x141c92b58: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x141c92b64: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t436;
    *(uint8_t*)0x7fff001fed8e = t437;
    *(uint8_t*)0x7fff001fed8d = t438;
    *(uint8_t*)0x7fff001fed8c = t439;
    *(uint8_t*)0x7fff001fed8b = t440;
    *(uint8_t*)0x7fff001fed8a = t441;
    *(uint8_t*)0x7fff001fed89 = t442;
    *(uint64_t*)0x7fff001fed88 = v3021;

    // 0x141c92b86: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t443;
    *(uint8_t*)0x7fff001fedfe = t444;
    *(uint8_t*)0x7fff001fedfd = t445;
    *(uint8_t*)0x7fff001fedfc = t446;
    *(uint8_t*)0x7fff001fedfb = t447;
    *(uint8_t*)0x7fff001fedfa = t448;
    *(uint8_t*)0x7fff001fedf9 = t449;
    *(uint64_t*)0x7fff001fedf8 = v3040;

    // 0x141c92b92: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3053;

    // 0x141c92ba1: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3066;

    // 0x141c92bb8: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t450;
    *(uint8_t*)0x7fff001fec76 = t451;
    *(uint8_t*)0x7fff001fec75 = t452;
    *(uint8_t*)0x7fff001fec74 = t453;
    *(uint8_t*)0x7fff001fec73 = t454;
    *(uint8_t*)0x7fff001fec72 = t455;
    *(uint8_t*)0x7fff001fec71 = t456;
    *(uint64_t*)0x7fff001fec70 = v3081;

    // 0x141c92bc7: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t457;
    *(uint8_t*)0x7fff001fed56 = t458;
    *(uint8_t*)0x7fff001fed55 = t459;
    *(uint8_t*)0x7fff001fed54 = t460;
    *(uint8_t*)0x7fff001fed53 = t461;
    *(uint8_t*)0x7fff001fed52 = t462;
    *(uint8_t*)0x7fff001fed51 = t463;
    *(uint64_t*)0x7fff001fed50 = v3094;

    // 0x141c92bd6: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t464;
    *(uint8_t*)0x7fff001fee16 = t465;
    *(uint8_t*)0x7fff001fee15 = t466;
    *(uint8_t*)0x7fff001fee14 = t467;
    *(uint8_t*)0x7fff001fee13 = t468;
    *(uint8_t*)0x7fff001fee12 = t469;
    *(uint8_t*)0x7fff001fee11 = t470;
    *(uint64_t*)0x7fff001fee10 = v3107;

    // 0x141c92be2: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t471;
    *(uint8_t*)0x7fff001fed2e = t472;
    *(uint8_t*)0x7fff001fed2d = t473;
    *(uint8_t*)0x7fff001fed2c = t474;
    *(uint8_t*)0x7fff001fed2b = t475;
    *(uint8_t*)0x7fff001fed2a = t476;
    *(uint8_t*)0x7fff001fed29 = t477;
    *(uint64_t*)0x7fff001fed28 = v3120;

    // 0x141c92bf1: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = t478;
    *(uint8_t*)0x7fff001fec86 = t479;
    *(uint8_t*)0x7fff001fec85 = t480;
    *(uint8_t*)0x7fff001fec84 = t481;
    *(uint8_t*)0x7fff001fec83 = t482;
    *(uint8_t*)0x7fff001fec82 = t483;
    *(uint8_t*)0x7fff001fec81 = t484;
    *(uint64_t*)0x7fff001fec80 = v3133;

    // 0x141c92c00: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x8d;
    *(uint8_t*)0x7fff001fedf6 = 0xa8;
    *(uint8_t*)0x7fff001fedf5 = 0xad;
    *(uint8_t*)0x7fff001fedf4 = 0xf4;
    *(uint64_t*)0x7fff001fedf0 = v3146;

    // 0x141c92c0e: mov qword ptr [r11 + r10], rbx
    *(uint8_t*)0x7fff001fec67 = t457;
    *(uint8_t*)0x7fff001fec66 = t458;
    *(uint8_t*)0x7fff001fec65 = t459;
    *(uint8_t*)0x7fff001fec64 = t460;
    *(uint8_t*)0x7fff001fec63 = t461;
    *(uint8_t*)0x7fff001fec62 = t462;
    *(uint8_t*)0x7fff001fec61 = t463;
    *(uint64_t*)0x7fff001fec60 = v3094;

    // 0x141c92c46: mov qword ptr [r11 + r10], rdx
    *(uint8_t*)0x7fff001fec67 = t450;
    *(uint8_t*)0x7fff001fec66 = t451;
    *(uint8_t*)0x7fff001fec65 = t452;
    *(uint8_t*)0x7fff001fec64 = t453;
    *(uint8_t*)0x7fff001fec63 = t454;
    *(uint8_t*)0x7fff001fec62 = t455;
    *(uint8_t*)0x7fff001fec61 = t456;
    *(uint64_t*)0x7fff001fec60 = v3081;

    // 0x141c92c7e: mov qword ptr [r11 + r10], rdi
    *(uint8_t*)0x7fff001fec67 = t485;
    *(uint8_t*)0x7fff001fec66 = t486;
    *(uint8_t*)0x7fff001fec65 = t487;
    *(uint8_t*)0x7fff001fec64 = t488;
    *(uint8_t*)0x7fff001fec63 = t489;
    *(uint8_t*)0x7fff001fec62 = t490;
    *(uint8_t*)0x7fff001fec61 = t491;
    *(uint64_t*)0x7fff001fec60 = v3038;

    // 0x141c92cb9: mov qword ptr [r11 + r10], r9
    *(uint8_t*)0x7fff001fec67 = t492;
    *(uint8_t*)0x7fff001fec66 = t493;
    *(uint8_t*)0x7fff001fec65 = t494;
    *(uint8_t*)0x7fff001fec64 = t495;
    *(uint8_t*)0x7fff001fec63 = t496;
    *(uint8_t*)0x7fff001fec62 = t497;
    *(uint8_t*)0x7fff001fec61 = t498;
    *(uint64_t*)0x7fff001fec60 = v3079;

    // 0x141c92cf1: mov qword ptr [r10 + r9], r15
    *(uint64_t*)0x7fff001fec60 = v3036;

    // 0x141c92d30: mov qword ptr [r9 + rdi], rsi
    *(uint8_t*)0x7fff001fec67 = t499;
    *(uint8_t*)0x7fff001fec66 = t500;
    *(uint8_t*)0x7fff001fec65 = t501;
    *(uint8_t*)0x7fff001fec64 = t502;
    *(uint8_t*)0x7fff001fec63 = t503;
    *(uint8_t*)0x7fff001fec62 = t504;
    *(uint8_t*)0x7fff001fec61 = t505;
    *(uint64_t*)0x7fff001fec60 = v3475;

    // 0x141c92d68: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fec67 = t471;
    *(uint8_t*)0x7fff001fec66 = t472;
    *(uint8_t*)0x7fff001fec65 = t473;
    *(uint8_t*)0x7fff001fec64 = t474;
    *(uint8_t*)0x7fff001fec63 = t475;
    *(uint8_t*)0x7fff001fec62 = t476;
    *(uint8_t*)0x7fff001fec61 = t477;
    *(uint64_t*)0x7fff001fec60 = v3120;

    // 0x141c92da7: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001fec67 = t506;
    *(uint8_t*)0x7fff001fec66 = t507;
    *(uint8_t*)0x7fff001fec65 = t508;
    *(uint8_t*)0x7fff001fec64 = t509;
    *(uint8_t*)0x7fff001fec63 = t510;
    *(uint8_t*)0x7fff001fec62 = t511;
    *(uint8_t*)0x7fff001fec61 = t512;
    *(uint64_t*)0x7fff001fec60 = v3603;

    // 0x141c92ddf: movups xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x141c92e1a: mov qword ptr [rsi + rdx], r13
    *(uint8_t*)0x7fff001fec67 = t478;
    *(uint8_t*)0x7fff001fec66 = t479;
    *(uint8_t*)0x7fff001fec65 = t480;
    *(uint8_t*)0x7fff001fec64 = t481;
    *(uint8_t*)0x7fff001fec63 = t482;
    *(uint8_t*)0x7fff001fec62 = t483;
    *(uint8_t*)0x7fff001fec61 = t484;
    *(uint64_t*)0x7fff001fec60 = v3133;

    // 0x141c92e85: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfab958c38b1bce49;

    // 0x141c92e8b: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3846;

    // 0x141c92e9e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfab958c38b1bce4a;

    // 0x141c92ea7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3876;

    // 0x141c92ecf: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xf0;
    *(uint64_t*)0x7fff001fec88 = v3727;

    // 0x141c92f18: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4031;

    // 0x141c92fa8: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c92fb0: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4179;

    // 0x141c92fb6: mov qword ptr [r10 + r15], r11
    *(uint8_t*)0x7fff001fec67 = 0xd9;
    *(uint8_t*)0x7fff001fec66 = 0xd0;
    *(uint8_t*)0x7fff001fec65 = 0x73;
    *(uint8_t*)0x7fff001fec64 = 0x1a;
    *(uint8_t*)0x7fff001fec63 = 0x84;
    *(uint8_t*)0x7fff001fec62 = 0x99;
    *(uint8_t*)0x7fff001fec61 = 0x38;
    *(uint64_t*)0x7fff001fec60 = v3812;

    // 0x141c92fd6: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x16;
    *(uint8_t*)0x7fff001fee0e = 0xe4;
    *(uint8_t*)0x7fff001fee0d = 0xdc;
    *(uint8_t*)0x7fff001fee0c = 0x49;
    *(uint8_t*)0x7fff001fee0b = 0x84;
    *(uint8_t*)0x7fff001fee0a = 0xca;
    *(uint8_t*)0x7fff001fee09 = 0x33;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x141c930a5: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0xe0;
    *(uint8_t*)0x7fff001feca6 = 0x19;
    *(uint8_t*)0x7fff001feca5 = 0xe6;
    *(uint8_t*)0x7fff001feca4 = 0xad;
    *(uint8_t*)0x7fff001feca3 = 0x66;
    *(uint8_t*)0x7fff001feca2 = 0x9d;
    *(uint8_t*)0x7fff001feca1 = 0x34;
    *(uint64_t*)0x7fff001feca0 = v4288;

    // 0x141c930b6: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v4547;

    // 0x141c930be: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4566;

    // 0x141c930c9: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4581;

    // 0x141c930d3: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t513;
    *(uint8_t*)0x7fff001fed9e = t514;
    *(uint8_t*)0x7fff001fed9d = t515;
    *(uint8_t*)0x7fff001fed9c = t516;
    *(uint8_t*)0x7fff001fed9b = t517;
    *(uint8_t*)0x7fff001fed9a = t518;
    *(uint8_t*)0x7fff001fed99 = t519;
    *(uint64_t*)0x7fff001fed98 = v4596;

    // 0x141c930fc: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4647;

    // 0x141c93144: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4734;

    // 0x141c93190: cmp r14, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x141c93197: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4845;

    // 0x141c931cd: and esi, eax
    *(bytes<0>*)<sym> = t521;

    // 0x141c931cf: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t522;
    *(uint8_t*)0x7fff001fed76 = t523;
    *(uint8_t*)0x7fff001fed75 = t524;
    *(uint8_t*)0x7fff001fed74 = t525;
    *(uint8_t*)0x7fff001fed73 = t526;
    *(uint8_t*)0x7fff001fed72 = t527;
    *(uint8_t*)0x7fff001fed71 = t528;
    *(uint64_t*)0x7fff001fed70 = v4905;

    // 0x141c93227: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5010;

    // 0x141c93243: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x96b2261072b130d6;

    // 0x141c93249: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5058;

    // 0x141c93253: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141c93293: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6a34840536bdb33;

    // 0x141c93299: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5162;

    // 0x141c932e0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x78e8e47ada70839c;

    // 0x141c932e6: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5266;

    // 0x141c932ed: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141c9335a: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t529;
    *(uint8_t*)0x7fff001fecd6 = t530;
    *(uint8_t*)0x7fff001fecd5 = t531;
    *(uint8_t*)0x7fff001fecd4 = t532;
    *(uint8_t*)0x7fff001fecd3 = t533;
    *(uint8_t*)0x7fff001fecd2 = t534;
    *(uint8_t*)0x7fff001fecd1 = t535;
    *(uint64_t*)0x7fff001fecd0 = v5406;

    // 0x141c93364: mov edi, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x141c93366: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t537;
    *(uint32_t*)0x7fff001fee24 = t536;

    // 0x141c93376: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t538;
    *(uint8_t*)0x7fff001fed86 = t539;
    *(uint8_t*)0x7fff001fed85 = t540;
    *(uint8_t*)0x7fff001fed84 = t541;
    *(uint8_t*)0x7fff001fed83 = t542;
    *(uint8_t*)0x7fff001fed82 = t543;
    *(uint8_t*)0x7fff001fed81 = t544;
    *(uint64_t*)0x7fff001fed80 = v3296;

    // 0x141c933ad: cmp r13, rcx
    *(bytes<0>*)<sym> = t545;

    // 0x141c933b4: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5529;

    // 0x141c933be: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = t546;
    *(uint32_t*)0x7fff001fed44 = t547;

    // 0x141c933f0: mov eax, edx
    *(bytes<0>*)<sym> = t547;

    // 0x141c933f2: or eax, edi
    *(bytes<0>*)<sym> = t548;

    // 0x141c93401: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t549;
    *(uint8_t*)0x7fff001fecfe = t550;
    *(uint8_t*)0x7fff001fecfd = t551;
    *(uint8_t*)0x7fff001fecfc = t552;
    *(uint8_t*)0x7fff001fecfb = t553;
    *(uint8_t*)0x7fff001fecfa = t554;
    *(uint8_t*)0x7fff001fecf9 = t555;
    *(uint64_t*)0x7fff001fecf8 = v5620;

    // 0x141c93410: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t556;
    *(uint32_t*)0x7fff001fed48 = t557;

    // 0x141c93416: or eax, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x141c9344f: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x36;
    *(uint8_t*)0x7fff001fecc6 = 0xfe;
    *(uint8_t*)0x7fff001fecc5 = 0x61;
    *(uint8_t*)0x7fff001fecc4 = 0x87;
    *(uint8_t*)0x7fff001fecc3 = 0xf3;
    *(uint8_t*)0x7fff001fecc2 = 0xa5;
    *(uint8_t*)0x7fff001fecc1 = 0xb0;
    *(uint64_t*)0x7fff001fecc0 = v5729;

    // 0x141c9346e: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5775;

    // 0x141c934fc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5934;

    // 0x141c93516: cmp r11, rax
    *(bytes<0>*)<sym> = t559;

    // 0x141c9351c: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t560;

    // 0x141c9355a: cmp r11, rax
    *(bytes<0>*)<sym> = t561;

    // 0x141c93560: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t562;

    // 0x141c9359e: cmp r11, rax
    *(bytes<0>*)<sym> = t563;

    // 0x141c935a4: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = t564;
    *(uint32_t*)0x7fff001fee1c = t565;

    // 0x141c935d6: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t566;
    *(uint8_t*)0x7fff001fecbe = t567;
    *(uint8_t*)0x7fff001fecbd = t568;
    *(uint8_t*)0x7fff001fecbc = t569;
    *(uint8_t*)0x7fff001fecbb = t570;
    *(uint8_t*)0x7fff001fecba = t571;
    *(uint8_t*)0x7fff001fecb9 = t572;
    *(uint64_t*)0x7fff001fecb8 = v6203;

    // 0x141c935e6: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5947;

    // 0x141c93656: mov ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t562;

    // 0x141c9365c: mov edx, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x141c93661: movzx ecx, cl
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x141c93664: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = t575;
    *(uint8_t*)0x7fff001fed4e = t576;
    *(uint8_t*)0x7fff001fed4d = t577;
    *(uint8_t*)0x7fff001fed4c = v6384;
    *(uint32_t*)0x7fff001fed4c = v6385;

    // 0x141c9366c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6395;

    // 0x141c93697: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6448;

    // 0x141c936b1: cmp rax, rcx
    *(bytes<0>*)<sym> = t578;

    // 0x141c936b7: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t579;
    *(uint32_t*)0x7fff001fedd4 = t580;

    // 0x141c936f7: cmp rsi, rcx
    *(bytes<0>*)<sym> = t581;

    // 0x141c936fd: mov ebx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x141c936ff: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = t583;
    *(uint32_t*)0x7fff001fedd8 = t582;

    // 0x141c93739: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001ff00f = 0xe0;
    *(uint8_t*)0x7fff001ff00e = 0x19;
    *(uint8_t*)0x7fff001ff00d = 0xe6;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x34;
    *(uint64_t*)0x7fff001ff008 = v6636;

    // 0x141c93751: cmp rdi, rax
    *(bytes<0>*)<sym> = t584;

    // 0x141c9375c: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t585;
    *(uint32_t*)0x7fff001feddc = t586;

    // 0x141c93761: and eax, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x141c93794: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t588;
    *(uint8_t*)0x7fff001fed06 = t589;
    *(uint8_t*)0x7fff001fed05 = t590;
    *(uint8_t*)0x7fff001fed04 = t591;
    *(uint8_t*)0x7fff001fed03 = t592;
    *(uint8_t*)0x7fff001fed02 = t593;
    *(uint8_t*)0x7fff001fed01 = t594;
    *(uint64_t*)0x7fff001fed00 = v6756;

    // 0x141c937d9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t595;
    *(uint8_t*)0x7fff001fedce = t596;
    *(uint8_t*)0x7fff001fedcd = t597;
    *(uint8_t*)0x7fff001fedcc = t598;
    *(uint8_t*)0x7fff001fedcb = t599;
    *(uint8_t*)0x7fff001fedca = t600;
    *(uint8_t*)0x7fff001fedc9 = t601;
    *(uint64_t*)0x7fff001fedc8 = v6850;

    // 0x141c93876: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7004;

    // 0x141c938a8: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6705;

    // 0x141c938b3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t602;
    *(uint8_t*)0x7fff001fecde = t603;
    *(uint8_t*)0x7fff001fecdd = t604;
    *(uint8_t*)0x7fff001fecdc = t605;
    *(uint8_t*)0x7fff001fecdb = t606;
    *(uint8_t*)0x7fff001fecda = t607;
    *(uint8_t*)0x7fff001fecd9 = t608;
    *(uint64_t*)0x7fff001fecd8 = v7099;

    // 0x141c93909: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7191;

    // 0x141c93916: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7211;

    // 0x141c93923: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7236;

    // 0x141c93931: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t609;
    *(uint8_t*)0x7fff001fecf6 = t610;
    *(uint8_t*)0x7fff001fecf5 = t611;
    *(uint8_t*)0x7fff001fecf4 = t612;
    *(uint8_t*)0x7fff001fecf3 = t613;
    *(uint8_t*)0x7fff001fecf2 = t614;
    *(uint8_t*)0x7fff001fecf1 = t615;
    *(uint64_t*)0x7fff001fecf0 = v7258;

    // 0x141c93988: and r10d, edx
    *(bytes<0>*)<sym> = t616;

    // 0x141c939b4: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t617;
    *(uint8_t*)0x7fff001fed6e = t618;
    *(uint8_t*)0x7fff001fed6d = t619;
    *(uint8_t*)0x7fff001fed6c = t620;
    *(uint8_t*)0x7fff001fed6b = t621;
    *(uint8_t*)0x7fff001fed6a = t622;
    *(uint8_t*)0x7fff001fed69 = t623;
    *(uint64_t*)0x7fff001fed68 = v7378;

    // 0x141c939cf: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t624;
    *(uint8_t*)0x7fff001fed96 = t625;
    *(uint8_t*)0x7fff001fed95 = t626;
    *(uint8_t*)0x7fff001fed94 = t627;
    *(uint8_t*)0x7fff001fed93 = t628;
    *(uint8_t*)0x7fff001fed92 = t629;
    *(uint8_t*)0x7fff001fed91 = t630;
    *(uint64_t*)0x7fff001fed90 = v7401;

    // 0x141c939d6: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xd9;
    *(uint8_t*)0x7fff001feda6 = 0xd0;
    *(uint8_t*)0x7fff001feda5 = 0x73;
    *(uint8_t*)0x7fff001feda4 = 0x1a;
    *(uint8_t*)0x7fff001feda3 = 0x84;
    *(uint8_t*)0x7fff001feda2 = 0x99;
    *(uint8_t*)0x7fff001feda1 = 0x38;
    *(uint64_t*)0x7fff001feda0 = v7312;

    // 0x141c939ee: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x2;
    *(uint8_t*)0x7fff001fedb3 = 0x84;
    *(uint8_t*)0x7fff001fedb2 = 0x99;
    *(uint8_t*)0x7fff001fedb1 = 0x70;
    *(uint64_t*)0x7fff001fedb0 = v7435;

    // 0x141c939fa: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t631;
    *(uint8_t*)0x7fff001fedae = t632;
    *(uint8_t*)0x7fff001fedad = t633;
    *(uint8_t*)0x7fff001fedac = t634;
    *(uint8_t*)0x7fff001fedab = t635;
    *(uint8_t*)0x7fff001fedaa = t636;
    *(uint8_t*)0x7fff001feda9 = t637;
    *(uint64_t*)0x7fff001feda8 = v7455;

    // 0x141c93a05: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x28499384c;

    // 0x141c93a37: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x97;
    *(uint8_t*)0x7fff001fed9e = 0xec;
    *(uint8_t*)0x7fff001fed9d = 0x91;
    *(uint8_t*)0x7fff001fed9c = 0x20;
    *(uint8_t*)0x7fff001fed9b = 0x7e;
    *(uint8_t*)0x7fff001fed9a = 0xc2;
    *(uint8_t*)0x7fff001fed99 = 0x18;
    *(uint64_t*)0x7fff001fed98 = v7523;

    // 0x141c93a3e: mov ebx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t557;

    // 0x141c93a46: mov edx, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t547;

    // 0x141c93a50: mov r8d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t536;

    // 0x141c93a59: or ebx, edx
    *(bytes<0>*)<sym> = t638;

    // 0x141c93a60: or ebx, r8d
    *(bytes<0>*)<sym> = t639;

    // 0x141c93a97: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x141c93a9c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7694;

    // 0x141c93aa4: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t640;
    *(uint8_t*)0x7fff001fedbe = t641;
    *(uint8_t*)0x7fff001fedbd = t642;
    *(uint8_t*)0x7fff001fedbc = t643;
    *(uint8_t*)0x7fff001fedbb = t644;
    *(uint8_t*)0x7fff001fedba = t645;
    *(uint8_t*)0x7fff001fedb9 = t646;
    *(uint64_t*)0x7fff001fedb8 = v7505;

    // 0x141c93b00: mov eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t565;

    // 0x141c93b11: mov eax, edx
    *(bytes<0>*)<sym> = t647;

    // 0x141c93b18: mov edi, r9d
    *(bytes<0>*)<sym> = t648;

    // 0x141c93b1e: lea ebx, [rsi + rax]
    *(bytes<0>*)<sym> = t649;

    // 0x141c93b24: mov eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t582;

    // 0x141c93b2a: mov ecx, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t586;

    // 0x141c93b4a: mov eax, edi
    *(bytes<0>*)<sym> = t650;

    // 0x141c93b4e: mov byte ptr [rbp - 0xc], al
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x141c93b5c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t651;
    *(uint8_t*)0x7fff001fee46 = t652;
    *(uint8_t*)0x7fff001fee45 = t653;
    *(uint8_t*)0x7fff001fee44 = t654;
    *(uint8_t*)0x7fff001fee43 = t655;
    *(uint8_t*)0x7fff001fee42 = t656;
    *(uint8_t*)0x7fff001fee41 = t657;
    *(uint64_t*)0x7fff001fee40 = v7990;

    // 0x141c93b67: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t658;
    *(uint8_t*)0x7fff001fee4e = t659;
    *(uint8_t*)0x7fff001fee4d = t660;
    *(uint8_t*)0x7fff001fee4c = t661;
    *(uint8_t*)0x7fff001fee4b = t662;
    *(uint8_t*)0x7fff001fee4a = t663;
    *(uint8_t*)0x7fff001fee49 = t664;
    *(uint64_t*)0x7fff001fee48 = v8005;

    // 0x141c93b73: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t665;
    *(uint8_t*)0x7fff001fee76 = t666;
    *(uint8_t*)0x7fff001fee75 = t667;
    *(uint8_t*)0x7fff001fee74 = t668;
    *(uint8_t*)0x7fff001fee73 = t669;
    *(uint8_t*)0x7fff001fee72 = t670;
    *(uint8_t*)0x7fff001fee71 = t671;
    *(uint64_t*)0x7fff001fee70 = v8018;

    // 0x141c93bdb: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t672;
    *(uint8_t*)0x7fff001fee96 = t673;
    *(uint8_t*)0x7fff001fee95 = t674;
    *(uint8_t*)0x7fff001fee94 = t675;
    *(uint8_t*)0x7fff001fee93 = t676;
    *(uint8_t*)0x7fff001fee92 = t677;
    *(uint8_t*)0x7fff001fee91 = t678;
    *(uint64_t*)0x7fff001fee90 = v8118;

    // 0x141c93c3a: mov qword ptr [r12 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8218;

    // 0x141c93c9e: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t679;
    *(uint8_t*)0x7fff001fef36 = t680;
    *(uint8_t*)0x7fff001fef35 = t681;
    *(uint8_t*)0x7fff001fef34 = t682;
    *(uint8_t*)0x7fff001fef33 = t683;
    *(uint8_t*)0x7fff001fef32 = t684;
    *(uint8_t*)0x7fff001fef31 = t685;
    *(uint64_t*)0x7fff001fef30 = v8341;

    // 0x141c93cf5: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t686;
    *(uint8_t*)0x7fff001fef46 = t687;
    *(uint8_t*)0x7fff001fef45 = t688;
    *(uint8_t*)0x7fff001fef44 = t689;
    *(uint8_t*)0x7fff001fef43 = t690;
    *(uint8_t*)0x7fff001fef42 = t691;
    *(uint8_t*)0x7fff001fef41 = t692;
    *(uint64_t*)0x7fff001fef40 = v8417;

    // 0x141c93d42: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t693;
    *(uint8_t*)0x7fff001fef66 = t694;
    *(uint8_t*)0x7fff001fef65 = t695;
    *(uint8_t*)0x7fff001fef64 = t696;
    *(uint8_t*)0x7fff001fef63 = t697;
    *(uint8_t*)0x7fff001fef62 = t698;
    *(uint8_t*)0x7fff001fef61 = t699;
    *(uint64_t*)0x7fff001fef60 = v8495;

    // 0x141c93d62: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t700;
    *(uint8_t*)0x7fff001fef9e = t701;
    *(uint8_t*)0x7fff001fef9d = t702;
    *(uint8_t*)0x7fff001fef9c = t703;
    *(uint8_t*)0x7fff001fef9b = t704;
    *(uint8_t*)0x7fff001fef9a = t705;
    *(uint8_t*)0x7fff001fef99 = t706;
    *(uint64_t*)0x7fff001fef98 = v8530;

    // 0x141c93da1: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t707;
    *(uint8_t*)0x7fff001fefb6 = t708;
    *(uint8_t*)0x7fff001fefb5 = t709;
    *(uint8_t*)0x7fff001fefb4 = t710;
    *(uint8_t*)0x7fff001fefb3 = t711;
    *(uint8_t*)0x7fff001fefb2 = t712;
    *(uint8_t*)0x7fff001fefb1 = t713;
    *(uint64_t*)0x7fff001fefb0 = v8599;

    // 0x141c93dbb: mov eax, r13d
    *(bytes<0>*)<sym> = t714;

    // 0x141c93dbe: shr eax, 8
    *(bytes<0>*)<sym> = t715;

    // 0x141c93dce: sub ecx, eax
    *(bytes<0>*)<sym> = t716;

    // 0x141c93dee: sub eax, edi
    *(bytes<0>*)<sym> = t717;

    // 0x141c93e0a: mov r8d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t560;

    // 0x141c93e16: movzx r10d, r8b
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x141c93e1d: mov r8d, edx
    *(bytes<0>*)<sym> = t647;

    // 0x141c93e20: shr r8d, 8
    *(bytes<0>*)<sym> = t720;

    // 0x141c93e24: sub r8d, eax
    *(bytes<0>*)<sym> = t721;

    // 0x141c93e2e: neg r10d
    *(bytes<0>*)<sym> = t722;

    // 0x141c93e34: mov r15d, r9d
    *(bytes<0>*)<sym> = t648;

    // 0x141c93e37: shr r15d, 8
    *(bytes<0>*)<sym> = t723;

    // 0x141c93e3b: sub r15d, eax
    *(bytes<0>*)<sym> = t724;

    // 0x141c93e44: add r10d, 0xffb852d0
    *(bytes<0>*)<sym> = t725;

    // 0x141c93e69: sub r14d, r13d
    *(bytes<0>*)<sym> = t726;

    // 0x141c93e77: mov word ptr [r12 + 0x199], r8w
    *(uint8_t*)0x7fff001fefda = t727;
    *(uint8_t*)0x7fff001fefd9 = t728;
    *(uint16_t*)0x7fff001fefd9 = t729;

    // 0x141c93e80: shr r8d, 0x10
    *(bytes<0>*)<sym> = t730;

    // 0x141c93e8f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t731;

    // 0x141c93e92: mov byte ptr [r12 + 0x19b], r8b
    *(uint8_t*)0x7fff001fefdb = t732;
    *(uint8_t*)0x7fff001fefdb = t732;

    // 0x141c93e9a: adc esi, 0
    *(bytes<0>*)<sym> = t733;

    // 0x141c93ea0: add r8d, r13d
    *(bytes<0>*)<sym> = t734;

    // 0x141c93ea5: shl ecx, 0xf
    *(bytes<0>*)<sym> = t735;

    // 0x141c93ea8: sub eax, r8d
    *(bytes<0>*)<sym> = t736;

    // 0x141c93eab: add eax, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x141c93eb0: mov edi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t562;

    // 0x141c93eb3: and edi, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t738;

    // 0x141c93eb6: mov ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t560;

    // 0x141c93ec5: sub edx, eax
    *(bytes<0>*)<sym> = t739;

    // 0x141c93eca: mov ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t582;

    // 0x141c93ecd: and ecx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t740;

    // 0x141c93ed0: mov edi, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t586;

    // 0x141c93ee0: neg ecx
    *(bytes<0>*)<sym> = t741;

    // 0x141c93ee4: add ecx, 0xb7fb35fc
    *(bytes<0>*)<sym> = t742;

    // 0x141c93ef2: sub r9d, eax
    *(bytes<0>*)<sym> = t743;

    // 0x141c93f06: mov dword ptr [r12 + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t744;
    *(uint8_t*)0x7fff001fefde = t745;
    *(uint8_t*)0x7fff001fefdd = t746;
    *(uint8_t*)0x7fff001fefdc = t747;
    *(uint32_t*)0x7fff001fefdc = v8979;

    // 0x141c93f0e: shr esi, 0x11
    *(bytes<0>*)<sym> = t748;

    // 0x141c93f51: mov word ptr [r12 + 0x1a1], dx
    *(uint8_t*)0x7fff001fefe2 = 0xa0;
    *(uint8_t*)0x7fff001fefe1 = 0xa7;
    *(uint16_t*)0x7fff001fefe1 = 0xa0a7;

    // 0x141c93f5d: mov byte ptr [r12 + 0x1a3], dl
    *(uint8_t*)0x7fff001fefe3 = 0x45;

    // 0x141c93f84: mov dword ptr [r12 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x40;
    *(uint32_t*)0x7fff001fefe4 = 0x140;

    // 0x141c93f98: mov byte ptr [r12 + 0x1ab], 0x18
    *(uint8_t*)0x7fff001fefeb = 0x18;

    // 0x141c93fa1: mov word ptr [r12 + 0x1a9], 0x8e00
    *(uint8_t*)0x7fff001fefea = 0x8e;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint16_t*)0x7fff001fefe9 = 0x8e00;

    // 0x141c93fb9: mov qword ptr [r12 + 0x1ac], rax
    *(uint8_t*)0x7fff001feff3 = 0xd8;
    *(uint8_t*)0x7fff001feff2 = 0xc;
    *(uint8_t*)0x7fff001feff1 = 0xfe;
    *(uint8_t*)0x7fff001feff0 = 0x95;
    *(uint8_t*)0x7fff001fefef = 0x10;
    *(uint8_t*)0x7fff001fefee = 0x4d;
    *(uint8_t*)0x7fff001fefed = 0xc7;
    *(uint64_t*)0x7fff001fefec = v9370;

    // 0x140395dd3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x140395dd8;

    // 0x140395de0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x140395de4;

    // 0xe019e6ad669d34fc: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t749;
    *(uint8_t*)0xe019e6ad669d34fc = t749;

    // 0xe019e6ad669d34fe: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t750;
    *(uint8_t*)0xe019e6ad669d34fc = t750;

    // 0xe019e6ad669d3500: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t751;
    *(uint8_t*)0xe019e6ad669d34fc = t751;

    // 0xe019e6ad669d3502: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t752;
    *(uint8_t*)0xe019e6ad669d34fc = t752;

    // 0xe019e6ad669d3504: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t753;
    *(uint8_t*)0xe019e6ad669d34fc = t753;

    // 0xe019e6ad669d3506: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t754;
    *(uint8_t*)0xe019e6ad669d34fc = t754;

    // 0xe019e6ad669d3508: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t755;
    *(uint8_t*)0xe019e6ad669d34fc = t755;

    // 0xe019e6ad669d350a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t756;
    *(uint8_t*)0xe019e6ad669d34fc = t756;

    // 0xe019e6ad669d350c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t757;
    *(uint8_t*)0xe019e6ad669d34fc = t757;

    // 0xe019e6ad669d350e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t758;
    *(uint8_t*)0xe019e6ad669d34fc = t758;

    // 0xe019e6ad669d3510: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t759;
    *(uint8_t*)0xe019e6ad669d34fc = t759;

    // 0xe019e6ad669d3512: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t760;
    *(uint8_t*)0xe019e6ad669d34fc = t760;

    // 0xe019e6ad669d3514: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t761;
    *(uint8_t*)0xe019e6ad669d34fc = t761;

    // 0xe019e6ad669d3516: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t762;
    *(uint8_t*)0xe019e6ad669d34fc = t762;

    // 0xe019e6ad669d3518: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t763;
    *(uint8_t*)0xe019e6ad669d34fc = t763;

    // 0xe019e6ad669d351a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t764;
    *(uint8_t*)0xe019e6ad669d34fc = t764;

    // 0xe019e6ad669d351c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t765;
    *(uint8_t*)0xe019e6ad669d34fc = t765;

    // 0xe019e6ad669d351e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t766;
    *(uint8_t*)0xe019e6ad669d34fc = t766;

    // 0xe019e6ad669d3520: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t767;
    *(uint8_t*)0xe019e6ad669d34fc = t767;

    // 0xe019e6ad669d3522: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t768;
    *(uint8_t*)0xe019e6ad669d34fc = t768;

    // 0xe019e6ad669d3524: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t769;
    *(uint8_t*)0xe019e6ad669d34fc = t769;

    // 0xe019e6ad669d3526: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t770;
    *(uint8_t*)0xe019e6ad669d34fc = t770;

    // 0xe019e6ad669d3528: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t771;
    *(uint8_t*)0xe019e6ad669d34fc = t771;

    // 0xe019e6ad669d352a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t772;
    *(uint8_t*)0xe019e6ad669d34fc = t772;

    // 0xe019e6ad669d352c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t773;
    *(uint8_t*)0xe019e6ad669d34fc = t773;

    // 0xe019e6ad669d352e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t774;
    *(uint8_t*)0xe019e6ad669d34fc = t774;

    // 0xe019e6ad669d3530: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t775;
    *(uint8_t*)0xe019e6ad669d34fc = t775;

    // 0xe019e6ad669d3532: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t776;
    *(uint8_t*)0xe019e6ad669d34fc = t776;

    // 0xe019e6ad669d3534: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t777;
    *(uint8_t*)0xe019e6ad669d34fc = t777;

    // 0xe019e6ad669d3536: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t778;
    *(uint8_t*)0xe019e6ad669d34fc = t778;

    // 0xe019e6ad669d3538: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t779;
    *(uint8_t*)0xe019e6ad669d34fc = t779;

    // 0xe019e6ad669d353a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t780;
    *(uint8_t*)0xe019e6ad669d34fc = t780;

    // 0xe019e6ad669d353c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t781;
    *(uint8_t*)0xe019e6ad669d34fc = t781;

    // 0xe019e6ad669d353e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t782;
    *(uint8_t*)0xe019e6ad669d34fc = t782;

    // 0xe019e6ad669d3540: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t783;
    *(uint8_t*)0xe019e6ad669d34fc = t783;

    // 0xe019e6ad669d3542: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t784;
    *(uint8_t*)0xe019e6ad669d34fc = t784;

    // 0xe019e6ad669d3544: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t785;
    *(uint8_t*)0xe019e6ad669d34fc = t785;

    // 0xe019e6ad669d3546: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t786;
    *(uint8_t*)0xe019e6ad669d34fc = t786;

    // 0xe019e6ad669d3548: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t787;
    *(uint8_t*)0xe019e6ad669d34fc = t787;

    // 0xe019e6ad669d354a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t788;
    *(uint8_t*)0xe019e6ad669d34fc = t788;

    // 0xe019e6ad669d354c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t789;
    *(uint8_t*)0xe019e6ad669d34fc = t789;

    // 0xe019e6ad669d354e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t790;
    *(uint8_t*)0xe019e6ad669d34fc = t790;

    // 0xe019e6ad669d3550: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t791;
    *(uint8_t*)0xe019e6ad669d34fc = t791;
```
