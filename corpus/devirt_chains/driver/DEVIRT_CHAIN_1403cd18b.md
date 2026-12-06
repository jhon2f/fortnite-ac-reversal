# Devirtualized pseudocode — chain driver_1403cd18b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cd18b` |
| seed | `0xf24258a70c98ddbd` |
| insns_emulated | `3537` |
| expected_insns | `1020` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13ec388355df34f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 963 |
| raw mem_writes | 6081 |
| stmts after lifting | 2218 |
| constant-only writes before fold | 973 |
| constant-only writes after fold  | 973 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 474 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.01 |

## Final register state (meta.final_regs)

```
   rax = 0x13ec388355de021
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13ec388355df351
```

## CSE common sub-expressions

```
    t1 = (v2889 + v2055)
    t2 = (v4079 ^ v4075)
    t3 = (v4081 * v4075)
    t4 = (v4092 >> 0x3c)
    t5 = (v4101 >> 0x20)
    t6 = (v4103 >> (zext<64>(extract<7:0>(v4094)) & 0x3f))
    t7 = (v4110 ^ v4088)
    t8 = (v4128 ^ v4126)
    t9 = (v4132 * v4126)
   t10 = (v4143 >> 0x3c)
   t11 = (v4152 >> 0x20)
   t12 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t13 = (v4124 * v4075)
   t14 = (v4161 ^ v4139)
   t15 = (v4172 * v4126)
   t16 = (v4185 ^ v4183)
   t17 = (v4187 * v4183)
   t18 = (v4198 >> 0x3c)
   t19 = (v4207 >> 0x20)
   t20 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t21 = (v4216 ^ v4194)
   t22 = (v4223 * v4183)
   t23 = (v4230 ^ v4179)
   t24 = (v4241 ^ v4234)
   t25 = (v4252 ^ v4250)
   t26 = (v4254 * v4250)
   t27 = (v4265 >> 0x3c)
   t28 = (v4274 >> 0x20)
   t29 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
   t30 = (v4283 ^ v4261)
   t31 = (v4290 * v4250)
   t32 = (v4297 ^ v4179)
   t33 = (v4308 ^ v4301)
   t34 = (v4168 ^ v4179)
   t35 = (v4335 + v4317)
   t36 = (v4310 | v4243)
   t37 = concat(0x0, ((v4357 == 1) ? 0x1 : 0x0))
   t38 = (v4363 ^ v4361)
   t39 = (v4365 * v4361)
   t40 = (v4376 >> 0x3c)
   t41 = (v4385 >> 0x20)
   t42 = (v4387 >> (zext<64>(extract<7:0>(v4378)) & 0x3f))
   t43 = (v4394 ^ v4372)
   t44 = (v4401 * v4361)
   t45 = (v4408 ^ v4179)
   t46 = concat(0x0, ((v4427 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4433)
   t48 = (v4456 ^ v4454)
   t49 = (v4458 * v4454)
   t50 = (v4469 >> 0x3c)
   t51 = (v4478 >> 0x20)
   t52 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
   t53 = (v4487 ^ v4465)
   t54 = (v4503 ^ v4501)
   t55 = (v4505 * v4501)
   t56 = (v4516 >> 0x3c)
   t57 = (v4525 >> 0x20)
   t58 = (v4527 >> (zext<64>(extract<7:0>(v4518)) & 0x3f))
   t59 = (v4494 * v4454)
   t60 = (v4534 ^ v4512)
   t61 = (v4545 * v4501)
   t62 = (v4541 ^ v4552)
   t63 = (v4565 ^ v4563)
   t64 = (v4567 * v4563)
   t65 = (v4578 >> 0x3c)
   t66 = (v4587 >> 0x20)
   t67 = (v4589 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
   t68 = (v4603 ^ v4556)
   t69 = (v4596 ^ v4574)
   t70 = (v4612 * v4563)
   t71 = (v4619 ^ v4552)
   t72 = (v4630 ^ v4623)
   t73 = (v4632 | v4605)
   t74 = (v4648 ^ v4646)
   t75 = (v4650 * v4646)
   t76 = (v4661 >> 0x3c)
   t77 = (v4670 >> 0x20)
   t78 = (v4672 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
   t79 = (v4679 ^ v4657)
   t80 = (v4686 * v4646)
   t81 = (v4693 ^ v4552)
   t82 = (v4704 ^ v4697)
   t83 = (v4337 * v4441)
   t84 = (v4739 - v4713)
   t85 = (v4706 | v4639)
   t86 = concat(0x0, ((v4758 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4764)
   t88 = (v4787 ^ v4785)
   t89 = (v4789 * v4785)
   t90 = (v4800 >> 0x3c)
   t91 = (v4809 >> 0x20)
   t92 = (v4811 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
   t93 = (v4818 ^ v4796)
   t94 = (v4825 * v4785)
   t95 = (v4832 ^ v4552)
   t96 = (v4749 + v4713)
   t97 = (v4836 - v4843)
   t98 = (v4859 + v4851)
   t99 = (v4861 * v4772)
  t100 = (v4869 + v4843)
  t101 = (v4883 ^ v4881)
  t102 = (v4885 * v4881)
  t103 = (v4896 >> 0x3c)
  t104 = (v4905 >> 0x20)
  t105 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
  t106 = (v4923 ^ v4921)
  t107 = (v4925 * v4921)
  t108 = (v4936 >> 0x3c)
  t109 = (v4945 >> 0x20)
  t110 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
  t111 = (v4914 ^ v4892)
  t112 = (v4961 * v4881)
  t113 = (v4954 ^ v4932)
  t114 = (v4972 * v4921)
  t115 = (v4979 ^ v4968)
  t116 = (v4990 ^ v4983)
  t117 = (v5001 ^ v4999)
  t118 = (v5003 * v4999)
  t119 = (v5014 >> 0x3c)
  t120 = (v5023 >> 0x20)
  t121 = (v5025 >> (zext<64>(extract<7:0>(v5016)) & 0x3f))
  t122 = (v5032 ^ v5010)
  t123 = (v5039 * v4999)
  t124 = (v5046 ^ v4968)
  t125 = (v5057 ^ v5050)
  t126 = (v5068 ^ v5066)
  t127 = (v5070 * v5066)
  t128 = (v5081 >> 0x3c)
  t129 = (v5090 >> 0x20)
  t130 = (v5092 >> (zext<64>(extract<7:0>(v5083)) & 0x3f))
  t131 = (v5059 | v4992)
  t132 = (v5099 ^ v5077)
  t133 = (v5113 * v5066)
  t134 = (v5120 ^ v4968)
  t135 = (v5131 ^ v5124)
  t136 = (v5149 - v4873)
  t137 = (v5133 | v5106)
  t138 = concat(0x0, ((v5181 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5187)
  t140 = (v5197 ^ v5195)
  t141 = (v5199 * v5195)
  t142 = (v5210 >> 0x3c)
  t143 = (v5219 >> 0x20)
  t144 = (v5221 >> (zext<64>(extract<7:0>(v5212)) & 0x3f))
  t145 = (v5228 ^ v5206)
  t146 = (v5235 * v5195)
  t147 = (v5242 ^ v4968)
  t148 = (v5264 - v4873)
  t149 = (v5266 - v5172)
  t150 = (v5282 + v5274)
  t151 = (v5294 * v3129)
  t152 = (v5302 ^ v5300)
  t153 = (v5304 * v5300)
  t154 = (v5315 >> 0x3c)
  t155 = (v5324 >> 0x20)
  t156 = (v5326 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
  t157 = (v5333 ^ v5311)
  t158 = (v5349 ^ v5347)
  t159 = (v5351 * v5347)
  t160 = (v5362 >> 0x3c)
  t161 = (v5371 >> 0x20)
  t162 = (v5373 >> (zext<64>(extract<7:0>(v5364)) & 0x3f))
  t163 = (v5340 * v5300)
  t164 = (v5380 ^ v5358)
  t165 = (v5391 * v5347)
  t166 = (v5398 ^ v5387)
  t167 = (v5411 ^ v5409)
  t168 = (v5413 * v5409)
  t169 = (v5424 >> 0x3c)
  t170 = (v5433 >> 0x20)
  t171 = (v5435 >> (zext<64>(extract<7:0>(v5426)) & 0x3f))
  t172 = (v5449 ^ v5402)
  t173 = (v5442 ^ v5420)
  t174 = (v5458 * v5409)
  t175 = (v5465 ^ v5387)
  t176 = (v5476 ^ v5469)
  t177 = (v5284 * v5188)
  t178 = (v5172 + v5485)
  t179 = (v5511 + v4873)
  t180 = (v5521 - v5513)
  t181 = (v5478 | v5451)
  t182 = concat(0x58824a, ((v5553 == 1) ? 0x1 : 0x0))
  t183 = (v5566 ^ v5564)
  t184 = (v5568 * v5564)
  t185 = (v5579 >> 0x3c)
  t186 = (v5588 >> 0x20)
  t187 = (v5590 >> (zext<64>(extract<7:0>(v5581)) & 0x3f))
  t188 = (v5597 ^ v5575)
  t189 = (v5604 * v5564)
  t190 = (v5611 ^ v5387)
  t191 = concat(0x0, ((v5630 == 1) ? 0x1 : 0x0))
  t192 = (v5296 ^ v5647)
  t193 = (v5649 * v5647)
  t194 = (v5660 >> 0x3c)
  t195 = (v5669 >> 0x20)
  t196 = (v5671 >> (zext<64>(extract<7:0>(v5662)) & 0x3f))
  t197 = (v5678 ^ v5656)
  t198 = (v5685 * v5647)
  t199 = (v5692 ^ v5387)
  t200 = (v5714 - v4873)
  t201 = (v5716 - v5172)
  t202 = (v5724 - v5485)
  t203 = (v5748 + v5740)
  t204 = (v5513 + v3023)
  t205 = (v5774 + v5766)
  t206 = (v5829 - v5831)
  t207 = (v5833 + v5822)
  t208 = (v5849 + v5841)
  t209 = (v5859 | v4721)
  t210 = (v5851 * v5861)
  t211 = (v5831 + v5879)
  t212 = (v5891 - v5883)
  t213 = (v5879 + v5927)
  t214 = -(v5883)
  t215 = (v5939 - v5927)
  t216 = (v5927 + v5883)
  t217 = -(v5931)
  t218 = (v5971 * v5188)
  t219 = (v5947 - v5973)
  t220 = (v5963 - v5973)
  t221 = (v5955 + v5973)
  t222 = zext<?>(v6046)
  t223 = zext<?>(v6051)
  t224 = zext<?>(v6059)
  t225 = zext<?>(v6068)
  t226 = zext<?>(v6075)
  t227 = (v6084 >> 0x1a)
  t228 = (v6093 >> 0x1a)
  t229 = zext<?>(v6102)
  t230 = zext<?>(v6112)
  t231 = zext<?>(v6115)
  t232 = zext<?>(v6123)
  t233 = zext<?>(v6131)
  t234 = (v6139 >> 0x1b)
  t235 = (v6148 >> 0x1b)
  t236 = zext<?>(v6157)
  t237 = zext<?>(v6160)
  t238 = concat(0x0, (((~(v6177) & ~(v6181)) == 1) ? 0x1 : 0x0))
  t239 = concat(0x0, (((~(v6194) & ~(v6198)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v6202)
  t241 = zext<?>(v6213)
  t242 = zext<?>(v6222)
  t243 = (v6223 << 0x1b)
  t244 = (v6132 | v6233)
  t245 = (v6071 >> 0x35)
  t246 = (v6256 >> 0x35)
  t247 = zext<?>(v6265)
  t248 = zext<?>(v6273)
  t249 = zext<?>(v6281)
  t250 = (v6289 >> 0x36)
  t251 = (v6298 >> 0x36)
  t252 = concat(0x0, (((~(v6316) & ~(v6320)) == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v6324)
  t254 = concat(0x0, ((v6345 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v6349)
  t256 = zext<?>(v6357)
  t257 = concat(0x0, (((~(v6374) & ~(v6378)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v6382)
  t259 = zext<?>(v6391)
  t260 = concat(0x0, ((v6412 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v6416)
  t262 = zext<?>(v6424)
  t263 = zext<?>(v6432)
  t264 = zext<?>(v6441)
  t265 = zext<?>(v6450)
  t266 = zext<?>(v6459)
  t267 = (v6460 << 0x36)
  t268 = (v6240 & v6475)
  t269 = (v6477 | v6468)
  t270 = (v6504 ^ v3103)
  t271 = (v6519 * v6512)
  t272 = (v6525 * v6512)
  t273 = (v6527 + v3062)
  t274 = (v6539 | v5159)
  t275 = (v6548 | v5861)
  t276 = (v6555 | v5188)
  t277 = (v6531 * v6571)
  t278 = (v6589 + v6521)
  t279 = (v6639 - v6484)
  t280 = (v6649 + v6484)
  t281 = (v6049 - v6484)
  t282 = (v6680 + v6484)
  t283 = zext<?>(v6709)
  t284 = zext<?>(v6717)
  t285 = zext<?>(v6730)
  t286 = zext<?>(v6733)
  t287 = zext<?>(v6741)
  t288 = (v6765 >> 0x1b)
  t289 = zext<?>(v6774)
  t290 = zext<?>(v6777)
  t291 = zext<?>(v6785)
  t292 = zext<?>(v6788)
  t293 = concat(0x0, (((~(v6822) & ~(v6826)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v6840)
  t295 = zext<?>(v6856)
  t296 = zext<?>(v6865)
  t297 = (v6857 << 0x1b)
  t298 = (v6707 >> 0x36)
  t299 = zext<?>(v6914)
  t300 = concat(0x0, (((~(v7003) & ~(v7007)) == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v7076)
  t302 = zext<?>(v7085)
  t303 = concat(0x0, ((v7106 == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v7110)
  t305 = zext<?>(v7118)
  t306 = zext<?>(v7126)
  t307 = zext<?>(v7137)
  t308 = zext<?>(v7154)
  t309 = (v6880 & v7163)
  t310 = (v7155 << 0x36)
  t311 = (v7165 | v7172)
  t312 = (v7186 - v7179)
  t313 = (v7196 + v7179)
  t314 = (v7282 * v5861)
  t315 = (v7296 - v7294)
  t316 = (v7306 + v7298)
  t317 = (v7318 * v7229)
  t318 = (v7326 + v7322)
  t319 = (v7322 - v7336)
  t320 = (v7359 + v7351)
  t321 = (v7361 * v4765)
  t322 = (v7390 * v7320)
  t323 = (v7398 + v7388)
  t324 = (v7410 - v7402)
  t325 = (v7412 * v7420)
  t326 = (v7316 * v7420)
  t327 = (v7351 - v7373)
  t328 = (v7451 + v7443)
  t329 = (v7443 - v7463)
  t330 = (v7475 + v7467)
  t331 = (v7477 * v7420)
  t332 = (v7420 | v7461)
  t333 = (v7496 - v7290)
  t334 = (v7504 * v7489)
  t335 = -(v7516)
  t336 = (v7516 * v7547)
  t337 = (v7422 + v7402)
  t338 = (v7569 - v7294)
  t339 = (v7571 - v7430)
  t340 = (v7587 + v7579)
  t341 = (v7603 - v7561)
  t342 = (v7467 - v7485)
  t343 = (v7629 + v7621)
  t344 = (v7645 + v7653)
  t345 = -(v7290)
  t346 = (v7688 + v7512)
  t347 = (v7696 - v7512)
  t348 = (v7745 + v2893)
  t349 = (v7747 * v7773)
  t350 = (v7765 + v7775)
  t351 = (v7807 - v7800)
  t352 = (v7817 + v7809)
  t353 = (v7819 * v7773)
  t354 = (v7833 + v7827)
  t355 = (v7879 + v7561)
  t356 = (v7908 + v3023)
  t357 = (v7910 + v7426)
  t358 = (v7928 + v7926)
  t359 = (v7957 * v7959)
  t360 = (v7961 + v7757)
  t361 = (v7965 + v7336)
  t362 = (v7973 + v7369)
  t363 = (v7981 + v7463)
  t364 = (v7989 + v7485)
  t365 = (v8021 + v8013)
  t366 = (v8023 + v5799)
  t367 = extract<63:56>(v2048)
  t368 = extract<55:48>(v2048)
  t369 = extract<47:40>(v2048)
  t370 = extract<39:32>(v2048)
  t371 = extract<31:24>(v2048)
  t372 = extract<23:16>(v2048)
  t373 = extract<15:8>(v2048)
  t374 = extract<63:56>(v2050)
  t375 = extract<55:48>(v2050)
  t376 = extract<47:40>(v2050)
  t377 = extract<39:32>(v2050)
  t378 = extract<31:24>(v2050)
  t379 = extract<23:16>(v2050)
  t380 = extract<15:8>(v2050)
  t381 = extract<63:56>(v2054)
  t382 = extract<55:48>(v2054)
  t383 = extract<47:40>(v2054)
  t384 = extract<39:32>(v2054)
  t385 = extract<31:24>(v2054)
  t386 = extract<23:16>(v2054)
  t387 = extract<15:8>(v2054)
  t388 = extract<63:56>(v2058)
  t389 = extract<55:48>(v2058)
  t390 = extract<47:40>(v2058)
  t391 = extract<39:32>(v2058)
  t392 = extract<31:24>(v2058)
  t393 = extract<23:16>(v2058)
  t394 = extract<15:8>(v2058)
  t395 = extract<63:56>(v2056)
  t396 = extract<55:48>(v2056)
  t397 = extract<47:40>(v2056)
  t398 = extract<39:32>(v2056)
  t399 = extract<31:24>(v2056)
  t400 = extract<23:16>(v2056)
  t401 = extract<15:8>(v2056)
  t402 = extract<63:56>(v2051)
  t403 = extract<55:48>(v2051)
  t404 = extract<47:40>(v2051)
  t405 = extract<39:32>(v2051)
  t406 = extract<31:24>(v2051)
  t407 = extract<23:16>(v2051)
  t408 = extract<15:8>(v2051)
  t409 = extract<63:56>(v2053)
  t410 = extract<55:48>(v2053)
  t411 = extract<47:40>(v2053)
  t412 = extract<39:32>(v2053)
  t413 = extract<31:24>(v2053)
  t414 = extract<23:16>(v2053)
  t415 = extract<15:8>(v2053)
  t416 = extract<63:56>(v2055)
  t417 = extract<55:48>(v2055)
  t418 = extract<47:40>(v2055)
  t419 = extract<39:32>(v2055)
  t420 = extract<31:24>(v2055)
  t421 = extract<23:16>(v2055)
  t422 = extract<15:8>(v2055)
  t423 = extract<63:56>(v2057)
  t424 = extract<55:48>(v2057)
  t425 = extract<47:40>(v2057)
  t426 = extract<39:32>(v2057)
  t427 = extract<31:24>(v2057)
  t428 = extract<23:16>(v2057)
  t429 = extract<15:8>(v2057)
  t430 = extract<63:56>(v2403)
  t431 = extract<55:48>(v2403)
  t432 = extract<47:40>(v2403)
  t433 = extract<39:32>(v2403)
  t434 = extract<31:24>(v2403)
  t435 = extract<23:16>(v2403)
  t436 = extract<15:8>(v2403)
  t437 = extract<63:56>(v2059)
  t438 = extract<55:48>(v2059)
  t439 = extract<47:40>(v2059)
  t440 = extract<39:32>(v2059)
  t441 = extract<31:24>(v2059)
  t442 = extract<23:16>(v2059)
  t443 = extract<15:8>(v2059)
  t444 = extract<63:56>(v2049)
  t445 = extract<55:48>(v2049)
  t446 = extract<47:40>(v2049)
  t447 = extract<39:32>(v2049)
  t448 = extract<31:24>(v2049)
  t449 = extract<23:16>(v2049)
  t450 = extract<15:8>(v2049)
  t451 = extract<63:56>(v2893)
  t452 = extract<55:48>(v2893)
  t453 = extract<47:40>(v2893)
  t454 = extract<39:32>(v2893)
  t455 = extract<31:24>(v2893)
  t456 = extract<23:16>(v2893)
  t457 = extract<15:8>(v2893)
  t458 = extract<63:56>(v3036)
  t459 = extract<55:48>(v3036)
  t460 = extract<47:40>(v3036)
  t461 = extract<39:32>(v3036)
  t462 = extract<31:24>(v3036)
  t463 = extract<23:16>(v3036)
  t464 = extract<15:8>(v3036)
  t465 = extract<63:56>(v3049)
  t466 = extract<55:48>(v3049)
  t467 = extract<47:40>(v3049)
  t468 = extract<39:32>(v3049)
  t469 = extract<31:24>(v3049)
  t470 = extract<23:16>(v3049)
  t471 = extract<15:8>(v3049)
  t472 = extract<63:56>(v3062)
  t473 = extract<55:48>(v3062)
  t474 = extract<47:40>(v3062)
  t475 = extract<39:32>(v3062)
  t476 = extract<31:24>(v3062)
  t477 = extract<23:16>(v3062)
  t478 = extract<15:8>(v3062)
  t479 = extract<63:56>(v3075)
  t480 = extract<55:48>(v3075)
  t481 = extract<47:40>(v3075)
  t482 = extract<39:32>(v3075)
  t483 = extract<31:24>(v3075)
  t484 = extract<23:16>(v3075)
  t485 = extract<15:8>(v3075)
  t486 = extract<63:56>(v3088)
  t487 = extract<55:48>(v3088)
  t488 = extract<47:40>(v3088)
  t489 = extract<39:32>(v3088)
  t490 = extract<31:24>(v3088)
  t491 = extract<23:16>(v3088)
  t492 = extract<15:8>(v3088)
  t493 = extract<63:56>(v3103)
  t494 = extract<55:48>(v3103)
  t495 = extract<47:40>(v3103)
  t496 = extract<39:32>(v3103)
  t497 = extract<31:24>(v3103)
  t498 = extract<23:16>(v3103)
  t499 = extract<15:8>(v3103)
  t500 = extract<63:56>(v3116)
  t501 = extract<55:48>(v3116)
  t502 = extract<47:40>(v3116)
  t503 = extract<39:32>(v3116)
  t504 = extract<31:24>(v3116)
  t505 = extract<23:16>(v3116)
  t506 = extract<15:8>(v3116)
  t507 = extract<63:56>(v3129)
  t508 = extract<55:48>(v3129)
  t509 = extract<47:40>(v3129)
  t510 = extract<39:32>(v3129)
  t511 = extract<31:24>(v3129)
  t512 = extract<23:16>(v3129)
  t513 = extract<15:8>(v3129)
  t514 = extract<63:56>(v4317)
  t515 = extract<55:48>(v4317)
  t516 = extract<47:40>(v4317)
  t517 = extract<39:32>(v4317)
  t518 = extract<31:24>(v4317)
  t519 = extract<23:16>(v4317)
  t520 = extract<15:8>(v4317)
  t521 = (v4412 - v4419)
  t522 = (extract<31:0>(v4431) & extract<31:0>(v4359))
  t523 = extract<63:56>(v4434)
  t524 = extract<55:48>(v4434)
  t525 = extract<47:40>(v4434)
  t526 = extract<39:32>(v4434)
  t527 = extract<31:24>(v4433)
  t528 = extract<23:16>(v4433)
  t529 = extract<15:8>(v4433)
  t530 = (extract<31:0>(v4762) & 0x1)
  t531 = extract<63:56>(v4765)
  t532 = extract<55:48>(v4765)
  t533 = extract<47:40>(v4765)
  t534 = extract<39:32>(v4765)
  t535 = extract<31:24>(v4764)
  t536 = extract<23:16>(v4764)
  t537 = extract<15:8>(v4764)
  t538 = (extract<31:0>(v5185) & 0x1)
  t539 = extract<63:56>(v5246)
  t540 = extract<55:48>(v5246)
  t541 = extract<47:40>(v5246)
  t542 = extract<39:32>(v5246)
  t543 = extract<31:24>(v5246)
  t544 = extract<23:16>(v5246)
  t545 = extract<15:8>(v5246)
  t546 = extract<63:56>(v5188)
  t547 = extract<55:48>(v5188)
  t548 = extract<47:40>(v5188)
  t549 = extract<39:32>(v5188)
  t550 = extract<31:24>(v5187)
  t551 = extract<23:16>(v5187)
  t552 = extract<15:8>(v5187)
  t553 = (v5615 - v5622)
  t554 = extract<63:56>(v5696)
  t555 = extract<55:48>(v5696)
  t556 = extract<47:40>(v5696)
  t557 = extract<39:32>(v5696)
  t558 = extract<31:24>(v5696)
  t559 = extract<23:16>(v5696)
  t560 = extract<15:8>(v5696)
  t561 = extract<63:56>(v5799)
  t562 = extract<55:48>(v5799)
  t563 = extract<47:40>(v5799)
  t564 = extract<39:32>(v5799)
  t565 = extract<31:24>(v5799)
  t566 = extract<23:16>(v5799)
  t567 = extract<15:8>(v5799)
  t568 = extract<63:56>(v5861)
  t569 = extract<55:48>(v5861)
  t570 = extract<47:40>(v5861)
  t571 = extract<39:32>(v5861)
  t572 = extract<31:24>(v5861)
  t573 = extract<23:16>(v5861)
  t574 = extract<15:8>(v5861)
  t575 = extract<63:56>(v6025)
  t576 = extract<55:48>(v6025)
  t577 = extract<47:40>(v6025)
  t578 = extract<39:32>(v6025)
  t579 = extract<31:24>(v6025)
  t580 = extract<23:16>(v6025)
  t581 = extract<15:8>(v6025)
  t582 = extract<31:0>(v6044)
  t583 = (v6046 & extract<31:0>(v6049))
  t584 = (v6051 + v6051)
  t585 = extract<31:0>((v6044 + v6049))
  t586 = (v6068 - v6059)
  t587 = (extract<31:0>(v6086) & extract<31:0>(v6095))
  t588 = extract<31:0>(v6049)
  t589 = (v6112 & 0x7ffffff)
  t590 = (v6068 & 0x7ffffff)
  t591 = (v6075 & 0x7ffffff)
  t592 = extract<31:0>((v6141 + v6150))
  t593 = (extract<31:0>(v6150) & 0x7ffffff)
  t594 = (v6115 - v6123)
  t595 = (v6131 - v6123)
  t596 = (v6157 + extract<31:0>(v6183))
  t597 = (v6202 - v6102)
  t598 = (v6213 - extract<31:0>(v6200))
  t599 = (extract<31:0>(v6249) & extract<31:0>(v6258))
  t600 = (v6202 & 0x7ffffff)
  t601 = (v6222 & 0x7ffffff)
  t602 = (v6160 - v6273)
  t603 = (extract<31:0>(v6141) + extract<31:0>(v6183))
  t604 = (v6324 & 0x7ffffff)
  t605 = (extract<31:0>(v6347) & extract<31:0>(v6183))
  t606 = (v6349 | extract<31:0>(v6322))
  t607 = (v6281 - v6273)
  t608 = (v6102 + extract<31:0>(v6200))
  t609 = -(v6382)
  t610 = (v6391 & 0x7ffffff)
  t611 = (extract<31:0>(v6414) & extract<31:0>(v6200))
  t612 = (v6416 | extract<31:0>(v6380))
  t613 = (v6424 + v6265)
  t614 = (extract<31:0>(v6300) + extract<31:0>(v6291))
  t615 = (v6441 + v6357)
  t616 = (v6450 - v6432)
  t617 = extract<63:56>(v6571)
  t618 = extract<55:48>(v6571)
  t619 = extract<47:40>(v6571)
  t620 = extract<39:32>(v6571)
  t621 = extract<31:24>(v6571)
  t622 = extract<23:16>(v6571)
  t623 = extract<15:8>(v6571)
  t624 = extract<63:56>(v6653)
  t625 = extract<55:48>(v6653)
  t626 = extract<47:40>(v6653)
  t627 = extract<39:32>(v6653)
  t628 = extract<31:24>(v6653)
  t629 = extract<23:16>(v6653)
  t630 = extract<15:8>(v6653)
  t631 = extract<63:56>(v6684)
  t632 = extract<55:48>(v6684)
  t633 = extract<47:40>(v6684)
  t634 = extract<39:32>(v6684)
  t635 = extract<31:24>(v6684)
  t636 = extract<23:16>(v6684)
  t637 = extract<15:8>(v6684)
  t638 = extract<31:0>(v6707)
  t639 = (v6730 & 0x7ffffff)
  t640 = (v6717 & 0x7ffffff)
  t641 = extract<31:0>(v6767)
  t642 = (v6774 & 0x7ffffff)
  t643 = -(v6741)
  t644 = (v6785 & 0x7ffffff)
  t645 = -(extract<31:0>(v6828))
  t646 = (0x7ffffff & v6856)
  t647 = extract<31:0>(v6905)
  t648 = (v6865 - v6840)
  t649 = extract<63:56>(v7011)
  t650 = extract<55:48>(v7011)
  t651 = extract<47:40>(v7011)
  t652 = extract<39:32>(v7011)
  t653 = extract<31:24>(v7011)
  t654 = extract<23:16>(v7011)
  t655 = extract<15:8>(v7011)
  t656 = extract<63:56>(v7024)
  t657 = extract<55:48>(v7024)
  t658 = extract<47:40>(v7024)
  t659 = extract<39:32>(v7024)
  t660 = extract<31:24>(v7024)
  t661 = extract<23:16>(v7024)
  t662 = extract<15:8>(v7024)
  t663 = extract<63:56>(v7037)
  t664 = extract<55:48>(v7037)
  t665 = extract<47:40>(v7037)
  t666 = extract<39:32>(v7037)
  t667 = extract<31:24>(v7037)
  t668 = extract<23:16>(v7037)
  t669 = extract<15:8>(v7037)
  t670 = extract<63:56>(v6593)
  t671 = extract<55:48>(v6593)
  t672 = extract<47:40>(v6593)
  t673 = extract<39:32>(v6593)
  t674 = extract<31:24>(v6593)
  t675 = extract<23:16>(v6593)
  t676 = extract<15:8>(v6593)
  t677 = extract<63:56>(v7061)
  t678 = extract<55:48>(v7061)
  t679 = extract<47:40>(v7061)
  t680 = extract<39:32>(v7061)
  t681 = extract<31:24>(v7061)
  t682 = extract<23:16>(v7061)
  t683 = extract<15:8>(v7061)
  t684 = (v6788 + extract<31:0>(v6828))
  t685 = -(v7076)
  t686 = (v7085 & 0x7ffffff)
  t687 = (extract<31:0>(v7108) & extract<31:0>(v6828))
  t688 = (v7110 | extract<31:0>(v7074))
  t689 = (v7118 + v6914)
  t690 = (v7137 - v7126)
  t691 = extract<63:56>(v7200)
  t692 = extract<55:48>(v7200)
  t693 = extract<47:40>(v7200)
  t694 = extract<39:32>(v7200)
  t695 = extract<31:24>(v7200)
  t696 = extract<23:16>(v7200)
  t697 = extract<15:8>(v7200)
  t698 = extract<63:56>(v7336)
  t699 = extract<55:48>(v7336)
  t700 = extract<47:40>(v7336)
  t701 = extract<39:32>(v7336)
  t702 = extract<31:24>(v7336)
  t703 = extract<23:16>(v7336)
  t704 = extract<15:8>(v7336)
  t705 = extract<63:56>(v7369)
  t706 = extract<55:48>(v7369)
  t707 = extract<47:40>(v7369)
  t708 = extract<39:32>(v7369)
  t709 = extract<31:24>(v7369)
  t710 = extract<23:16>(v7369)
  t711 = extract<15:8>(v7369)
  t712 = extract<63:56>(v7426)
  t713 = extract<55:48>(v7426)
  t714 = extract<47:40>(v7426)
  t715 = extract<39:32>(v7426)
  t716 = extract<31:24>(v7426)
  t717 = extract<23:16>(v7426)
  t718 = extract<15:8>(v7426)
  t719 = extract<63:56>(v7534)
  t720 = extract<55:48>(v7534)
  t721 = extract<47:40>(v7534)
  t722 = extract<39:32>(v7534)
  t723 = extract<31:24>(v7534)
  t724 = extract<23:16>(v7534)
  t725 = extract<15:8>(v7534)
  t726 = extract<63:56>(v7724)
  t727 = extract<55:48>(v7724)
  t728 = extract<47:40>(v7724)
  t729 = extract<39:32>(v7724)
  t730 = extract<31:24>(v7724)
  t731 = extract<23:16>(v7724)
  t732 = extract<15:8>(v7724)
  t733 = extract<63:56>(v7779)
  t734 = extract<55:48>(v7779)
  t735 = extract<47:40>(v7779)
  t736 = extract<39:32>(v7779)
  t737 = extract<31:24>(v7779)
  t738 = extract<23:16>(v7779)
  t739 = extract<15:8>(v7779)
  t740 = extract<63:56>(v7841)
  t741 = extract<55:48>(v7841)
  t742 = extract<47:40>(v7841)
  t743 = extract<39:32>(v7841)
  t744 = extract<31:24>(v7841)
  t745 = extract<23:16>(v7841)
  t746 = extract<15:8>(v7841)
  t747 = extract<63:56>(v7860)
  t748 = extract<55:48>(v7860)
  t749 = extract<47:40>(v7860)
  t750 = extract<39:32>(v7860)
  t751 = extract<31:24>(v7860)
  t752 = extract<23:16>(v7860)
  t753 = extract<15:8>(v7860)
  t754 = extract<63:56>(v7889)
  t755 = extract<55:48>(v7889)
  t756 = extract<47:40>(v7889)
  t757 = extract<39:32>(v7889)
  t758 = extract<31:24>(v7889)
  t759 = extract<23:16>(v7889)
  t760 = extract<15:8>(v7889)
  t761 = extract<63:56>(v7938)
  t762 = extract<55:48>(v7938)
  t763 = extract<47:40>(v7938)
  t764 = extract<39:32>(v7938)
  t765 = extract<31:24>(v7938)
  t766 = extract<23:16>(v7938)
  t767 = extract<15:8>(v7938)
  t768 = extract<7:0>(v8099)
  t769 = (0x2 * extract<7:0>(v8099))
  t770 = (0x3 * extract<7:0>(v8099))
  t771 = (0x4 * extract<7:0>(v8099))
  t772 = (0x5 * extract<7:0>(v8099))
  t773 = (0x6 * extract<7:0>(v8099))
  t774 = (0x7 * extract<7:0>(v8099))
  t775 = (0x8 * extract<7:0>(v8099))
  t776 = (0x9 * extract<7:0>(v8099))
  t777 = (0xa * extract<7:0>(v8099))
  t778 = (0xb * extract<7:0>(v8099))
  t779 = (0xc * extract<7:0>(v8099))
  t780 = (0xd * extract<7:0>(v8099))
  t781 = (0xe * extract<7:0>(v8099))
  t782 = (0xf * extract<7:0>(v8099))
  t783 = (0x10 * extract<7:0>(v8099))
  t784 = (0x11 * extract<7:0>(v8099))
  t785 = (0x12 * extract<7:0>(v8099))
  t786 = (0x13 * extract<7:0>(v8099))
  t787 = (0x14 * extract<7:0>(v8099))
  t788 = (0x15 * extract<7:0>(v8099))
  t789 = (0x16 * extract<7:0>(v8099))
  t790 = (0x17 * extract<7:0>(v8099))
  t791 = (0x18 * extract<7:0>(v8099))
  t792 = (0x19 * extract<7:0>(v8099))
  t793 = (0x1a * extract<7:0>(v8099))
  t794 = (0x1b * extract<7:0>(v8099))
  t795 = (0x1c * extract<7:0>(v8099))
  t796 = (0x1d * extract<7:0>(v8099))
  t797 = (0x1e * extract<7:0>(v8099))
  t798 = (0x1f * extract<7:0>(v8099))
  t799 = (0x20 * extract<7:0>(v8099))
  t800 = (0x21 * extract<7:0>(v8099))
  t801 = (0x22 * extract<7:0>(v8099))
  t802 = (0x23 * extract<7:0>(v8099))
  t803 = (0x24 * extract<7:0>(v8099))
  t804 = (0x25 * extract<7:0>(v8099))
  t805 = (0x26 * extract<7:0>(v8099))
  t806 = (0x27 * extract<7:0>(v8099))
  t807 = (0x28 * extract<7:0>(v8099))
  t808 = (0x29 * extract<7:0>(v8099))
  t809 = (0x2a * extract<7:0>(v8099))
  t810 = (0x2b * extract<7:0>(v8099))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401744ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408e74b6: mov rbp, rsp
    rbp = v2770;

    // 0x1408e74c0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1408e74c8: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1408e74d4: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1408e7500: mov r9, rsi
    r9 = v2840;

    // 0x1408e750a: mov rdx, rdi
    rdx = v2794;

    // 0x1408e753f: add rsi, qword ptr [r12 + 0x100]
    rsi = t1;

    // 0x1408e756f: mov r11, r9
    r11 = v2842;

    // 0x1408e7589: mov rbx, rdi
    rbx = v2973;

    // 0x1408e75b0: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1408e75b8: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1408e75c1: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1408e75ca: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1408e75d3: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1408e75df: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1408e75ee: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1408e75f6: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1408e7602: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1408e7611: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1408e7633: imul rsi, rbx
    rsi = v3015;

    // 0x1408e764c: mov rdi, rdx
    rdi = v3197;

    // 0x1408e7687: imul rdx, rdi
    rdx = v3250;

    // 0x1408e76a5: mov rsi, rax
    rsi = v3308;

    // 0x1408e76ad: mov rbx, r9
    rbx = v3101;

    // 0x1408e76b4: mov rdx, r9
    rdx = v3101;

    // 0x1408e76c8: mov rax, rcx
    rax = v3356;

    // 0x1408e76d6: mov rdi, r8
    rdi = v3369;

    // 0x1408e76e4: add rdi, r13
    rdi = v3382;

    // 0x1408e76e7: mov r14, rdi
    r14 = v3386;

    // 0x1408e76ea: add rdi, rax
    rdi = v3362;

    // 0x1408e76fa: add r10, r10
    r10 = v3406;

    // 0x1408e7707: add rax, rdi
    rax = v3421;

    // 0x1408e770a: mov r9, rax
    r9 = v3423;

    // 0x1408e770d: sub rax, r10
    rax = v3423;

    // 0x1408e772f: mov r12, rdi
    r12 = v3396;

    // 0x1408e7745: mov r11, rdi
    r11 = v3478;

    // 0x1408e7757: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3101;

    // 0x1408e77d7: mov r8, qword ptr [rbp - 0x50]
    r8 = v3101;

    // 0x1408e77db: mov rcx, r8
    rcx = v3738;

    // 0x1408e77ec: mov rax, rcx
    rax = v3742;

    // 0x1408e77f2: mov rsi, rax
    rsi = v3753;

    // 0x1408e77f5: mov rdi, rdx
    rdi = v3754;

    // 0x1408e781c: add rax, rsi
    rax = v3758;

    // 0x1408e782e: add rsi, rsi
    rsi = v3816;

    // 0x1408e783b: lea rcx, [rax + rdi]
    rcx = v3831;

    // 0x1408e783f: mov r8, rcx
    r8 = v3833;

    // 0x1408e7842: sub rcx, rsi
    rcx = v3833;

    // 0x1408e784b: mov rsi, rax
    rsi = v3798;

    // 0x1408e788c: mov rax, rsi
    rax = v3952;

    // 0x1408e7899: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3197;

    // 0x1408e789d: imul rax, rbx
    rax = v3983;

    // 0x1408e78ab: mov r12, qword ptr [rbp - 0x48]
    r12 = v2807;

    // 0x1408e78cc: mov r15, qword ptr [rbp - 0x30]
    r15 = v2842;

    // 0x1408e78d4: add rdx, rax
    rdx = v4042;

    // 0x1408e78e8: mov r8, qword ptr [rbp - 0x18]
    r8 = v3062;

    // 0x1408e78ec: mov rdx, r8
    rdx = v4077;

    // 0x1408e78ef: xor rdx, rax
    rdx = t2;

    // 0x1408e78f2: imul rdx, rax
    rdx = t3;

    // 0x1408e78f6: mov rcx, rdx
    rcx = v4088;

    // 0x1408e78f9: shr rcx, 0x3c
    rcx = t4;

    // 0x1408e78fd: mov rsi, rdx
    rsi = v4088;

    // 0x1408e7900: shr rsi, 0x20
    rsi = t5;

    // 0x1408e7904: shr rsi, cl
    rsi = t6;

    // 0x1408e7907: xor rsi, rdx
    rsi = t7;

    // 0x1408e790a: mov r9, rsi
    r9 = v4117;

    // 0x1408e7917: mov rdi, r8
    rdi = v4077;

    // 0x1408e791a: mov r11, r8
    r11 = v4077;

    // 0x1408e791d: xor rdi, rsi
    rdi = t8;

    // 0x1408e7920: imul rdi, rsi
    rdi = t9;

    // 0x1408e7924: mov rcx, rdi
    rcx = v4139;

    // 0x1408e7927: shr rcx, 0x3c
    rcx = t10;

    // 0x1408e792b: mov rdx, rdi
    rdx = v4139;

    // 0x1408e792e: shr rdx, 0x20
    rdx = t11;

    // 0x1408e7932: shr rdx, cl
    rdx = t12;

    // 0x1408e7935: imul r9, rax
    r9 = t13;

    // 0x1408e7939: xor rdx, rdi
    rdx = t14;

    // 0x1408e793c: imul rdx, rsi
    rdx = t15;

    // 0x1408e794a: mov rsi, r8
    rsi = v4077;

    // 0x1408e794d: xor rsi, rax
    rsi = t16;

    // 0x1408e7950: imul rsi, rax
    rsi = t17;

    // 0x1408e7954: mov rcx, rsi
    rcx = v4194;

    // 0x1408e7957: shr rcx, 0x3c
    rcx = t18;

    // 0x1408e795b: mov r8, rsi
    r8 = v4194;

    // 0x1408e795e: shr r8, 0x20
    r8 = t19;

    // 0x1408e7962: shr r8, cl
    r8 = t20;

    // 0x1408e7965: xor r8, rsi
    r8 = t21;

    // 0x1408e7968: imul r8, rax
    r8 = t22;

    // 0x1408e796c: xor r8, rdx
    r8 = t23;

    // 0x1408e7979: xor rdi, r8
    rdi = t24;

    // 0x1408e7986: mov rsi, r11
    rsi = v4130;

    // 0x1408e7989: xor rsi, rax
    rsi = t25;

    // 0x1408e798c: imul rsi, rax
    rsi = t26;

    // 0x1408e7990: mov rcx, rsi
    rcx = v4261;

    // 0x1408e7993: shr rcx, 0x3c
    rcx = t27;

    // 0x1408e7997: mov r8, rsi
    r8 = v4261;

    // 0x1408e799a: shr r8, 0x20
    r8 = t28;

    // 0x1408e799e: shr r8, cl
    r8 = t29;

    // 0x1408e79a1: xor r8, rsi
    r8 = t30;

    // 0x1408e79a4: imul r8, rax
    r8 = t31;

    // 0x1408e79a8: xor r8, rdx
    r8 = t32;

    // 0x1408e79b5: xor rcx, r8
    rcx = t33;

    // 0x1408e79b8: xor r9, rdx
    r9 = t34;

    // 0x1408e79cc: add rax, r9
    rax = t35;

    // 0x1408e79d1: or rcx, rdi
    rcx = t36;

    // 0x1408e79d4: sete sil
    rsi = t37;

    // 0x1408e79e2: mov r8, r11
    r8 = v4130;

    // 0x1408e79e5: xor r8, rdi
    r8 = t38;

    // 0x1408e79e8: imul r8, rdi
    r8 = t39;

    // 0x1408e79ec: mov rcx, r8
    rcx = v4372;

    // 0x1408e79ef: shr rcx, 0x3c
    rcx = t40;

    // 0x1408e79f3: mov r9, r8
    r9 = v4372;

    // 0x1408e79f6: shr r9, 0x20
    r9 = t41;

    // 0x1408e79fa: shr r9, cl
    r9 = t42;

    // 0x1408e79fd: xor r9, r8
    r9 = t43;

    // 0x1408e7a00: imul r9, rdi
    r9 = t44;

    // 0x1408e7a04: xor r9, rdx
    r9 = t45;

    // 0x1408e7a19: sete cl
    rcx = t46;

    // 0x1408e7a1c: and ecx, esi
    rcx = t47;

    // 0x1408e7a1e: mov r10, rcx
    r10 = v4434;

    // 0x1408e7a2f: mov rdx, r11
    rdx = v4130;

    // 0x1408e7a32: xor rdx, rdi
    rdx = t48;

    // 0x1408e7a35: imul rdx, rdi
    rdx = t49;

    // 0x1408e7a39: mov rcx, rdx
    rcx = v4465;

    // 0x1408e7a3c: shr rcx, 0x3c
    rcx = t50;

    // 0x1408e7a40: mov rsi, rdx
    rsi = v4465;

    // 0x1408e7a43: shr rsi, 0x20
    rsi = t51;

    // 0x1408e7a47: shr rsi, cl
    rsi = t52;

    // 0x1408e7a4a: xor rsi, rdx
    rsi = t53;

    // 0x1408e7a57: mov r9, r11
    r9 = v4130;

    // 0x1408e7a5a: xor r9, r8
    r9 = t54;

    // 0x1408e7a5d: imul r9, r8
    r9 = t55;

    // 0x1408e7a61: mov rcx, r9
    rcx = v4512;

    // 0x1408e7a64: shr rcx, 0x3c
    rcx = t56;

    // 0x1408e7a68: mov rdx, r9
    rdx = v4512;

    // 0x1408e7a6b: shr rdx, 0x20
    rdx = t57;

    // 0x1408e7a6f: shr rdx, cl
    rdx = t58;

    // 0x1408e7a72: imul rsi, rdi
    rsi = t59;

    // 0x1408e7a76: xor rdx, r9
    rdx = t60;

    // 0x1408e7a79: imul rdx, r8
    rdx = t61;

    // 0x1408e7a7d: xor rsi, rdx
    rsi = t62;

    // 0x1408e7a8a: mov r8, r11
    r8 = v4130;

    // 0x1408e7a8d: xor r8, rdi
    r8 = t63;

    // 0x1408e7a90: imul r8, rdi
    r8 = t64;

    // 0x1408e7a94: mov rcx, r8
    rcx = v4574;

    // 0x1408e7a97: shr rcx, 0x3c
    rcx = t65;

    // 0x1408e7a9b: mov r9, r8
    r9 = v4574;

    // 0x1408e7a9e: shr r9, 0x20
    r9 = t66;

    // 0x1408e7aa2: shr r9, cl
    r9 = t67;

    // 0x1408e7aaf: xor rcx, rsi
    rcx = t68;

    // 0x1408e7ab2: xor r9, r8
    r9 = t69;

    // 0x1408e7ab5: imul r9, rdi
    r9 = t70;

    // 0x1408e7ab9: xor r9, rdx
    r9 = t71;

    // 0x1408e7ac6: xor rdi, r9
    rdi = t72;

    // 0x1408e7ac9: or rdi, rcx
    rdi = t73;

    // 0x1408e7ad6: mov r8, r11
    r8 = v4130;

    // 0x1408e7ad9: xor r8, rsi
    r8 = t74;

    // 0x1408e7adc: imul r8, rsi
    r8 = t75;

    // 0x1408e7ae0: mov rcx, r8
    rcx = v4657;

    // 0x1408e7ae3: shr rcx, 0x3c
    rcx = t76;

    // 0x1408e7ae7: mov r9, r8
    r9 = v4657;

    // 0x1408e7aea: shr r9, 0x20
    r9 = t77;

    // 0x1408e7aee: shr r9, cl
    r9 = t78;

    // 0x1408e7af1: xor r9, r8
    r9 = t79;

    // 0x1408e7af4: imul r9, rsi
    r9 = t80;

    // 0x1408e7af8: xor r9, rdx
    r9 = t81;

    // 0x1408e7b05: xor rcx, r9
    rcx = t82;

    // 0x1408e7b08: imul rax, r10
    rax = t83;

    // 0x1408e7b0f: mov r9, qword ptr [rbp - 8]
    r9 = v2973;

    // 0x1408e7b24: sub rsi, rax
    rsi = t84;

    // 0x1408e7b27: imul rsi, r8
    rsi = v4741;

    // 0x1408e7b2b: or rcx, rdi
    rcx = t85;

    // 0x1408e7b33: sete cl
    rcx = t86;

    // 0x1408e7b36: and ecx, r9d
    rcx = t87;

    // 0x1408e7b39: mov r10, rcx
    r10 = v4765;

    // 0x1408e7b4d: mov r8, r11
    r8 = v4130;

    // 0x1408e7b50: xor r8, rdi
    r8 = t88;

    // 0x1408e7b53: imul r8, rdi
    r8 = t89;

    // 0x1408e7b57: mov rcx, r8
    rcx = v4796;

    // 0x1408e7b5a: shr rcx, 0x3c
    rcx = t90;

    // 0x1408e7b5e: mov r9, r8
    r9 = v4796;

    // 0x1408e7b61: shr r9, 0x20
    r9 = t91;

    // 0x1408e7b65: shr r9, cl
    r9 = t92;

    // 0x1408e7b68: xor r9, r8
    r9 = t93;

    // 0x1408e7b6b: imul r9, rdi
    r9 = t94;

    // 0x1408e7b6f: xor r9, rdx
    r9 = t95;

    // 0x1408e7b72: add rsi, rax
    rsi = t96;

    // 0x1408e7b75: sub r9, rsi
    r9 = t97;

    // 0x1408e7b82: add r14, r9
    r14 = t98;

    // 0x1408e7b85: imul r14, r10
    r14 = t99;

    // 0x1408e7b89: add r14, rsi
    r14 = t100;

    // 0x1408e7b96: mov rsi, r11
    rsi = v4130;

    // 0x1408e7b99: xor rsi, rax
    rsi = t101;

    // 0x1408e7b9c: imul rsi, rax
    rsi = t102;

    // 0x1408e7ba0: mov rcx, rsi
    rcx = v4892;

    // 0x1408e7ba3: shr rcx, 0x3c
    rcx = t103;

    // 0x1408e7ba7: mov rdx, rsi
    rdx = v4892;

    // 0x1408e7baa: shr rdx, 0x20
    rdx = t104;

    // 0x1408e7bae: shr rdx, cl
    rdx = t105;

    // 0x1408e7bbb: mov r8, r11
    r8 = v4130;

    // 0x1408e7bbe: xor r8, rdi
    r8 = t106;

    // 0x1408e7bc1: imul r8, rdi
    r8 = t107;

    // 0x1408e7bc5: mov rcx, r8
    rcx = v4932;

    // 0x1408e7bc8: shr rcx, 0x3c
    rcx = t108;

    // 0x1408e7bcc: mov r9, r8
    r9 = v4932;

    // 0x1408e7bcf: shr r9, 0x20
    r9 = t109;

    // 0x1408e7bd3: shr r9, cl
    r9 = t110;

    // 0x1408e7bd6: xor rdx, rsi
    rdx = t111;

    // 0x1408e7bd9: imul rdx, rax
    rdx = t112;

    // 0x1408e7bdd: xor r9, r8
    r9 = t113;

    // 0x1408e7be0: imul r9, rdi
    r9 = t114;

    // 0x1408e7be4: xor r9, rdx
    r9 = t115;

    // 0x1408e7bf1: xor rax, r9
    rax = t116;

    // 0x1408e7bfe: mov rdi, r11
    rdi = v4130;

    // 0x1408e7c01: xor rdi, rsi
    rdi = t117;

    // 0x1408e7c04: imul rdi, rsi
    rdi = t118;

    // 0x1408e7c08: mov rcx, rdi
    rcx = v5010;

    // 0x1408e7c0b: shr rcx, 0x3c
    rcx = t119;

    // 0x1408e7c0f: mov r8, rdi
    r8 = v5010;

    // 0x1408e7c12: shr r8, 0x20
    r8 = t120;

    // 0x1408e7c16: shr r8, cl
    r8 = t121;

    // 0x1408e7c19: xor r8, rdi
    r8 = t122;

    // 0x1408e7c1c: imul r8, rsi
    r8 = t123;

    // 0x1408e7c20: xor r8, rdx
    r8 = t124;

    // 0x1408e7c2d: xor rsi, r8
    rsi = t125;

    // 0x1408e7c3a: mov r8, r11
    r8 = v4130;

    // 0x1408e7c3d: xor r8, rdi
    r8 = t126;

    // 0x1408e7c40: imul r8, rdi
    r8 = t127;

    // 0x1408e7c44: mov rcx, r8
    rcx = v5077;

    // 0x1408e7c47: shr rcx, 0x3c
    rcx = t128;

    // 0x1408e7c4b: mov r9, r8
    r9 = v5077;

    // 0x1408e7c4e: shr r9, 0x20
    r9 = t129;

    // 0x1408e7c52: shr r9, cl
    r9 = t130;

    // 0x1408e7c55: or rsi, rax
    rsi = t131;

    // 0x1408e7c58: xor r9, r8
    r9 = t132;

    // 0x1408e7c5b: imul r9, rdi
    r9 = t133;

    // 0x1408e7c5f: xor r9, rdx
    r9 = t134;

    // 0x1408e7c6c: xor rcx, r9
    rcx = t135;

    // 0x1408e7c6f: mov r8, rbx
    r8 = v3991;

    // 0x1408e7c7f: sub rax, r14
    rax = t136;

    // 0x1408e7c89: imul rax, rdi
    rax = v5151;

    // 0x1408e7c8d: or rcx, rsi
    rcx = t137;

    // 0x1408e7c96: sete r13b
    r13 = t138;

    // 0x1408e7c9a: and r13d, r8d
    r13 = t139;

    // 0x1408e7ca7: mov rdi, r11
    rdi = v4130;

    // 0x1408e7caa: xor rdi, rsi
    rdi = t140;

    // 0x1408e7cad: imul rdi, rsi
    rdi = t141;

    // 0x1408e7cb1: mov rcx, rdi
    rcx = v5206;

    // 0x1408e7cb4: shr rcx, 0x3c
    rcx = t142;

    // 0x1408e7cb8: mov r8, rdi
    r8 = v5206;

    // 0x1408e7cbb: shr r8, 0x20
    r8 = t143;

    // 0x1408e7cbf: shr r8, cl
    r8 = t144;

    // 0x1408e7cc2: xor r8, rdi
    r8 = t145;

    // 0x1408e7cc5: imul r8, rsi
    r8 = t146;

    // 0x1408e7cc9: xor r8, rdx
    r8 = t147;

    // 0x1408e7cd3: mov rcx, r8
    rcx = v5246;

    // 0x1408e7cd6: sub rcx, r14
    rcx = t148;

    // 0x1408e7cd9: sub rcx, rax
    rcx = t149;

    // 0x1408e7ce6: add rdx, rcx
    rdx = t150;

    // 0x1408e7cf7: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t151;

    // 0x1408e7d09: mov r8, rsi
    r8 = v5296;

    // 0x1408e7d0c: xor r8, rdi
    r8 = t152;

    // 0x1408e7d0f: imul r8, rdi
    r8 = t153;

    // 0x1408e7d13: mov rcx, r8
    rcx = v5311;

    // 0x1408e7d16: shr rcx, 0x3c
    rcx = t154;

    // 0x1408e7d1a: mov r9, r8
    r9 = v5311;

    // 0x1408e7d1d: shr r9, 0x20
    r9 = t155;

    // 0x1408e7d21: shr r9, cl
    r9 = t156;

    // 0x1408e7d24: xor r9, r8
    r9 = t157;

    // 0x1408e7d31: mov r11, rsi
    r11 = v5296;

    // 0x1408e7d34: xor r11, r10
    r11 = t158;

    // 0x1408e7d37: imul r11, r10
    r11 = t159;

    // 0x1408e7d3b: mov rcx, r11
    rcx = v5358;

    // 0x1408e7d3e: shr rcx, 0x3c
    rcx = t160;

    // 0x1408e7d42: mov r8, r11
    r8 = v5358;

    // 0x1408e7d45: shr r8, 0x20
    r8 = t161;

    // 0x1408e7d49: shr r8, cl
    r8 = t162;

    // 0x1408e7d4c: imul r9, rdi
    r9 = t163;

    // 0x1408e7d50: xor r8, r11
    r8 = t164;

    // 0x1408e7d53: imul r8, r10
    r8 = t165;

    // 0x1408e7d57: xor r8, r9
    r8 = t166;

    // 0x1408e7d64: mov r10, rsi
    r10 = v5296;

    // 0x1408e7d67: xor r10, rdi
    r10 = t167;

    // 0x1408e7d6a: imul r10, rdi
    r10 = t168;

    // 0x1408e7d6e: mov rcx, r10
    rcx = v5420;

    // 0x1408e7d71: shr rcx, 0x3c
    rcx = t169;

    // 0x1408e7d75: mov r11, r10
    r11 = v5420;

    // 0x1408e7d78: shr r11, 0x20
    r11 = t170;

    // 0x1408e7d7c: shr r11, cl
    r11 = t171;

    // 0x1408e7d89: xor rcx, r8
    rcx = t172;

    // 0x1408e7d8c: xor r11, r10
    r11 = t173;

    // 0x1408e7d8f: imul r11, rdi
    r11 = t174;

    // 0x1408e7d93: xor r11, r9
    r11 = t175;

    // 0x1408e7da0: xor rdi, r11
    rdi = t176;

    // 0x1408e7da3: imul rdx, r13
    rdx = t177;

    // 0x1408e7db1: mov r10, r15
    r10 = v4050;

    // 0x1408e7db7: lea r8, [rax + rdx]
    r8 = t178;

    // 0x1408e7dbb: add r8, r14
    r8 = t179;

    // 0x1408e7dc8: sub r11, r8
    r11 = t180;

    // 0x1408e7dda: or rdi, rcx
    rdi = t181;

    // 0x1408e7ddd: sete bl
    rbx = t182;

    // 0x1408e7ded: mov r10, rsi
    r10 = v5296;

    // 0x1408e7df0: xor r10, rdi
    r10 = t183;

    // 0x1408e7df3: imul r10, rdi
    r10 = t184;

    // 0x1408e7df7: mov rcx, r10
    rcx = v5575;

    // 0x1408e7dfa: shr rcx, 0x3c
    rcx = t185;

    // 0x1408e7dfe: mov r15, r10
    r15 = v5575;

    // 0x1408e7e01: shr r15, 0x20
    r15 = t186;

    // 0x1408e7e05: shr r15, cl
    r15 = t187;

    // 0x1408e7e08: xor r15, r10
    r15 = t188;

    // 0x1408e7e0b: imul r15, rdi
    r15 = t189;

    // 0x1408e7e0f: xor r15, r9
    r15 = t190;

    // 0x1408e7e24: sete dil
    rdi = t191;

    // 0x1408e7e2d: mov rbx, rdi
    rbx = v5638;

    // 0x1408e7e3a: xor rsi, rdi
    rsi = t192;

    // 0x1408e7e3d: imul rsi, rdi
    rsi = t193;

    // 0x1408e7e41: mov rcx, rsi
    rcx = v5656;

    // 0x1408e7e44: shr rcx, 0x3c
    rcx = t194;

    // 0x1408e7e48: mov r10, rsi
    r10 = v5656;

    // 0x1408e7e4b: shr r10, 0x20
    r10 = t195;

    // 0x1408e7e4f: shr r10, cl
    r10 = t196;

    // 0x1408e7e52: xor r10, rsi
    r10 = t197;

    // 0x1408e7e55: imul r10, rdi
    r10 = t198;

    // 0x1408e7e59: xor r10, r9
    r10 = t199;

    // 0x1408e7e63: mov rcx, r10
    rcx = v5696;

    // 0x1408e7e66: sub rcx, r14
    rcx = t200;

    // 0x1408e7e69: sub rcx, rax
    rcx = t201;

    // 0x1408e7e6c: sub rcx, rdx
    rcx = t202;

    // 0x1408e7e6f: sub rcx, r11
    rcx = v5732;

    // 0x1408e7e7c: add rax, rcx
    rax = t203;

    // 0x1408e7e7f: add r8, qword ptr [rbp - 0x80]
    r8 = t204;

    // 0x1408e7e83: add r8, r11
    r8 = v5758;

    // 0x1408e7e90: add rcx, r8
    rcx = t205;

    // 0x1408e7e9e: add rcx, rax
    rcx = v5776;

    // 0x1408e7eaf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2807;

    // 0x1408e7eb6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x1408e7eba: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3036;

    // 0x1408e7ebe: sub rcx, rsi
    rcx = t206;

    // 0x1408e7ec1: add rcx, rax
    rcx = t207;

    // 0x1408e7ece: add rax, rcx
    rax = t208;

    // 0x1408e7ed1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4765;

    // 0x1408e7ed8: or rcx, qword ptr [rbp - 0x40]
    rcx = t209;

    // 0x1408e7ee0: imul rax, rcx
    rax = t210;

    // 0x1408e7ee4: add rsi, rax
    rsi = t211;

    // 0x1408e7ee7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3062;

    // 0x1408e7eeb: sub rdi, rsi
    rdi = t212;

    // 0x1408e7ef6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3142;

    // 0x1408e7efd: imul rdi, qword ptr [rbp - 8]
    rdi = v5893;

    // 0x1408e7f02: add rax, rdi
    rax = t213;

    // 0x1408e7f05: sub rdx, rsi
    rdx = t214;

    // 0x1408e7f08: sub rdx, rdi
    rdx = t215;

    // 0x1408e7f0b: add rdi, rsi
    rdi = t216;

    // 0x1408e7f0e: neg rax
    rax = t217;

    // 0x1408e7f11: mov rcx, rax
    rcx = v5963;

    // 0x1408e7f14: imul rcx, r13
    rcx = t218;

    // 0x1408e7f18: sub rdx, rcx
    rdx = t219;

    // 0x1408e7f1b: sub rax, rcx
    rax = t220;

    // 0x1408e7f1e: add rdi, rcx
    rdi = t221;

    // 0x1408e7f25: sub rax, rdx
    rax = v5985;

    // 0x1408e7f28: add rdi, rdx
    rdi = v5993;

    // 0x1408e7f2f: add rdi, rax
    rdi = v6013;

    // 0x1408e7f36: mov rax, qword ptr [rbp - 0x78]
    rax = v3103;

    // 0x1408e7f3a: mov ecx, eax
    rcx = t222;

    // 0x1408e7f3c: mov r15, qword ptr [rbp - 0x20]
    r15 = v3075;

    // 0x1408e7f40: and ecx, r15d
    rcx = t223;

    // 0x1408e7f43: add ecx, ecx
    rcx = t224;

    // 0x1408e7f45: lea r9d, [rax + r15]
    r9 = t225;

    // 0x1408e7f49: mov rdx, rax
    rdx = v6044;

    // 0x1408e7f4c: mov eax, r9d
    rax = t225;

    // 0x1408e7f4f: sub r9d, ecx
    r9 = t226;

    // 0x1408e7f52: mov rcx, rdx
    rcx = v6071;

    // 0x1408e7f55: shr rcx, 0x1a
    rcx = t227;

    // 0x1408e7f59: mov rsi, r15
    rsi = v6049;

    // 0x1408e7f5c: shr rsi, 0x1a
    rsi = t228;

    // 0x1408e7f60: and ecx, esi
    rcx = t229;

    // 0x1408e7f68: mov esi, r15d
    rsi = t230;

    // 0x1408e7f6b: and esi, r10d
    rsi = t231;

    // 0x1408e7f6e: and eax, r10d
    rax = t232;

    // 0x1408e7f71: and r9d, r10d
    r9 = t233;

    // 0x1408e7f74: mov r8, rdx
    r8 = v6071;

    // 0x1408e7f77: shr r8, 0x1b
    r8 = t234;

    // 0x1408e7f7b: mov r13, r15
    r13 = v6049;

    // 0x1408e7f7e: shr r13, 0x1b
    r13 = t235;

    // 0x1408e7f82: lea edi, [r8 + r13]
    rdi = t236;

    // 0x1408e7f86: and r13d, r10d
    r13 = t237;

    // 0x1408e7f8d: seta bl
    rbx = t238;

    // 0x1408e7f95: seta sil
    rsi = t239;

    // 0x1408e7f99: add edi, ebx
    rdi = t240;

    // 0x1408e7f9b: mov r11d, edi
    r11 = t240;

    // 0x1408e7f9e: sub edi, ecx
    rdi = t241;

    // 0x1408e7fa0: sub edi, esi
    rdi = t242;

    // 0x1408e7fa2: mov r14d, edi
    r14 = t242;

    // 0x1408e7fa5: shl rdi, 0x1b
    rdi = t243;

    // 0x1408e7fa9: or r9, rdi
    r9 = t244;

    // 0x1408e7fac: mov rax, rdx
    rax = v6071;

    // 0x1408e7faf: shr rdx, 0x35
    rdx = t245;

    // 0x1408e7fb3: mov rdi, r15
    rdi = v6049;

    // 0x1408e7fb6: shr rdi, 0x35
    rdi = t246;

    // 0x1408e7fba: and edx, edi
    rdx = t247;

    // 0x1408e7fbc: and r11d, r10d
    r11 = t248;

    // 0x1408e7fbf: and r14d, r10d
    r14 = t249;

    // 0x1408e7fc2: mov rdi, rax
    rdi = v6247;

    // 0x1408e7fc5: shr rdi, 0x36
    rdi = t250;

    // 0x1408e7fc9: mov r12, r15
    r12 = v6049;

    // 0x1408e7fcc: shr r12, 0x36
    r12 = t251;

    // 0x1408e7fd5: seta al
    rax = t252;

    // 0x1408e7fd8: add r8d, ebx
    r8 = t253;

    // 0x1408e7fe5: sete r13b
    r13 = t254;

    // 0x1408e7fe9: and r13d, ebx
    r13 = t255;

    // 0x1408e7fec: or r13d, eax
    r13 = t256;

    // 0x1408e7ff4: seta al
    rax = t257;

    // 0x1408e7ff7: add ecx, esi
    rcx = t258;

    // 0x1408e7ff9: neg ecx
    rcx = t259;

    // 0x1408e8003: sete bl
    rbx = t260;

    // 0x1408e8006: and ebx, esi
    rbx = t261;

    // 0x1408e8008: or ebx, eax
    rbx = t262;

    // 0x1408e800a: add ebx, edx
    rbx = t263;

    // 0x1408e800c: add r12d, edi
    r12 = t264;

    // 0x1408e800f: add r12d, r13d
    r12 = t265;

    // 0x1408e8012: sub r12d, ebx
    r12 = t266;

    // 0x1408e8015: shl r12, 0x36
    r12 = t267;

    // 0x1408e8023: and r9, rax
    r9 = t268;

    // 0x1408e8026: or r9, r12
    r9 = t269;

    // 0x1408e8033: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2807;

    // 0x1408e8047: xor rdx, qword ptr [rbp - 0x78]
    rdx = t270;

    // 0x1408e8055: imul rax, rdx
    rax = t271;

    // 0x1408e8063: imul rcx, rdx
    rcx = t272;

    // 0x1408e8067: add rcx, qword ptr [rbp - 0x18]
    rcx = t273;

    // 0x1408e806b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4434;

    // 0x1408e806f: or rdi, qword ptr [rbp - 8]
    rdi = t274;

    // 0x1408e8073: or rdi, qword ptr [rbp - 0x98]
    rdi = v6541;

    // 0x1408e807a: or rdi, qword ptr [rbp - 0x30]
    rdi = t275;

    // 0x1408e807e: or rdi, qword ptr [rbp - 0x90]
    rdi = t276;

    // 0x1408e8085: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5645;

    // 0x1408e808c: or rdi, rdx
    rdi = v6562;

    // 0x1408e8093: imul rcx, rdi
    rcx = t277;

    // 0x1408e8097: add rcx, rax
    rcx = t278;

    // 0x1408e80a7: or rsi, rdx
    rsi = v6614;

    // 0x1408e80ae: mov rax, qword ptr [rbp - 0x28]
    rax = v3049;

    // 0x1408e80b2: sub rax, r9
    rax = t279;

    // 0x1408e80b5: imul rax, rsi
    rax = v6641;

    // 0x1408e80b9: add rax, r9
    rax = t280;

    // 0x1408e80c0: sub r15, r9
    r15 = t281;

    // 0x1408e80c3: imul r15, rsi
    r15 = v6672;

    // 0x1408e80c7: add r15, r9
    r15 = t282;

    // 0x1408e80ce: mov r14, qword ptr [rbp - 0x10]
    r14 = v3142;

    // 0x1408e80d5: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3116;

    // 0x1408e80dc: or edx, r12d
    rdx = t283;

    // 0x1408e80df: lea eax, [r14 + r12]
    rax = t284;

    // 0x1408e80e3: mov edi, eax
    rdi = t284;

    // 0x1408e80e7: mov r8d, r12d
    r8 = t285;

    // 0x1408e80ea: and r8d, r10d
    r8 = t286;

    // 0x1408e80ed: and edi, r10d
    rdi = t287;

    // 0x1408e80f3: mov r11, r14
    r11 = v6703;

    // 0x1408e80fa: mov rsi, r12
    rsi = v6707;

    // 0x1408e80fd: shr rsi, 0x1b
    rsi = t288;

    // 0x1408e8101: mov ebx, esi
    rbx = t289;

    // 0x1408e8103: and ebx, r10d
    rbx = t290;

    // 0x1408e8106: lea r9d, [r11 + rsi]
    r9 = t291;

    // 0x1408e810a: or esi, r11d
    rsi = t292;

    // 0x1408e811a: seta r8b
    r8 = t293;

    // 0x1408e811e: add r9d, edx
    r9 = t291;

    // 0x1408e8121: mov r13d, r9d
    r13 = t291;

    // 0x1408e8124: and r13d, r10d
    r13 = t294;

    // 0x1408e812a: sub r9d, r8d
    r9 = t295;

    // 0x1408e812d: and r10d, r9d
    r10 = t296;

    // 0x1408e8130: shl r9, 0x1b
    r9 = t297;

    // 0x1408e8134: or rax, r9
    rax = v6873;

    // 0x1408e813f: shr r12, 0x36
    r12 = t298;

    // 0x1408e8146: or edi, r12d
    rdi = t299;

    // 0x1408e8153: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3279;

    // 0x1408e815a: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3441;

    // 0x1408e8161: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4056;

    // 0x1408e8185: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2673;

    // 0x1408e818c: mov r10, qword ptr [rbp - 0x38]
    r10 = v5799;

    // 0x1408e8193: mov r10, qword ptr [rbp - 0x58]
    r10 = v6025;

    // 0x1408e819b: mov r10, qword ptr [rbp - 0x28]
    r10 = v6653;

    // 0x1408e81a7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6684;

    // 0x1408e81b2: seta dl
    rdx = t300;

    // 0x1408e81b5: add esi, r8d
    rsi = t301;

    // 0x1408e81b8: neg esi
    rsi = t302;

    // 0x1408e81c2: sete cl
    rcx = t303;

    // 0x1408e81c5: and ecx, r8d
    rcx = t304;

    // 0x1408e81c8: or ecx, edx
    rcx = t305;

    // 0x1408e81ca: add ecx, edi
    rcx = t306;

    // 0x1408e81cc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6887;

    // 0x1408e81d0: add edx, r12d
    rdx = t307;

    // 0x1408e81d3: add edx, ebx
    rdx = t307;

    // 0x1408e81d5: sub edx, ecx
    rdx = t308;

    // 0x1408e81e1: and rax, rcx
    rax = t309;

    // 0x1408e81e4: shl rdx, 0x36
    rdx = t310;

    // 0x1408e81e8: or rax, rdx
    rax = t311;

    // 0x1408e81eb: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3088;

    // 0x1408e81f2: sub rcx, rax
    rcx = t312;

    // 0x1408e81f5: imul rcx, qword ptr [rbp - 0x60]
    rcx = v7188;

    // 0x1408e81fa: add rcx, rax
    rcx = t313;

    // 0x1408e8212: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3101;

    // 0x1408e821a: mov r8, qword ptr [rbp - 0x70]
    r8 = v4434;

    // 0x1408e821e: mov rsi, r8
    rsi = v7229;

    // 0x1408e8237: add r12, rcx
    r12 = v7225;

    // 0x1408e8246: add r10, rsi
    r10 = v7253;

    // 0x1408e8249: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3731;

    // 0x1408e8250: add r11, r10
    r11 = v7280;

    // 0x1408e8253: imul r11, qword ptr [rbp - 0x30]
    r11 = t314;

    // 0x1408e8258: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4317;

    // 0x1408e825f: mov rax, qword ptr [rbp - 0xc8]
    rax = v5246;

    // 0x1408e8266: sub rax, rsi
    rax = t315;

    // 0x1408e8273: add rcx, rax
    rcx = t316;

    // 0x1408e8276: mov r9, rcx
    r9 = v7308;

    // 0x1408e8283: mov rdx, r8
    rdx = v7229;

    // 0x1408e8286: imul rdi, r8
    rdi = t317;

    // 0x1408e8294: add rax, rdi
    rax = t318;

    // 0x1408e8297: imul rax, qword ptr [rbp - 0x40]
    rax = v7328;

    // 0x1408e82a0: sub rdi, rax
    rdi = t319;

    // 0x1408e82ad: add rax, rdi
    rax = t320;

    // 0x1408e82b0: imul rax, qword ptr [rbp - 0xa0]
    rax = t321;

    // 0x1408e82b8: mov r8, rax
    r8 = v7369;

    // 0x1408e82c9: mov rax, qword ptr [rbp - 0x80]
    rax = v3023;

    // 0x1408e82d0: imul rcx, rdx
    rcx = t322;

    // 0x1408e82d4: add rcx, rax
    rcx = t323;

    // 0x1408e82e1: sub rdx, rcx
    rdx = t324;

    // 0x1408e82e4: mov r15, qword ptr [rbp - 0x90]
    r15 = v5188;

    // 0x1408e82eb: imul rdx, r15
    rdx = t325;

    // 0x1408e82ef: imul r9, r15
    r9 = t326;

    // 0x1408e82f3: mov r13, r9
    r13 = v7426;

    // 0x1408e82fa: sub rdi, r8
    rdi = t327;

    // 0x1408e8307: add r14, rdi
    r14 = t328;

    // 0x1408e830a: mov rax, qword ptr [rbp - 8]
    rax = v5159;

    // 0x1408e830e: imul r14, rax
    r14 = v7453;

    // 0x1408e8312: sub rdi, r14
    rdi = t329;

    // 0x1408e831f: add rbx, rdi
    rbx = t330;

    // 0x1408e8322: imul rbx, r15
    rbx = t331;

    // 0x1408e8326: or r15, rax
    r15 = t332;

    // 0x1408e8329: add r10, qword ptr [rbp - 0xf8]
    r10 = v3952;

    // 0x1408e8330: sub r10, r11
    r10 = t333;

    // 0x1408e8333: imul r10, r15
    r10 = t334;

    // 0x1408e8337: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3129;

    // 0x1408e833e: mov rax, qword ptr [rbp - 0x108]
    rax = v3155;

    // 0x1408e8345: sub rax, r8
    rax = t335;

    // 0x1408e8348: mov r9, qword ptr [rbp - 0x98]
    r9 = v5531;

    // 0x1408e8353: lea r15, [rax + r8]
    r15 = v7516;

    // 0x1408e8365: imul r8, r15
    r8 = t336;

    // 0x1408e8369: sub r8, rax
    r8 = v7549;

    // 0x1408e836c: add rdx, rcx
    rdx = t337;

    // 0x1408e836f: mov rax, qword ptr [rbp - 0xc0]
    rax = v5696;

    // 0x1408e8376: sub rax, rsi
    rax = t338;

    // 0x1408e8379: sub rax, r13
    rax = t339;

    // 0x1408e8386: add r13, rax
    r13 = t340;

    // 0x1408e8389: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5645;

    // 0x1408e839e: sub rsi, rdx
    rsi = t341;

    // 0x1408e83a9: sub rdi, rbx
    rdi = t342;

    // 0x1408e83b6: add r15, rdi
    r15 = t343;

    // 0x1408e83b9: mov rax, r9
    rax = v7528;

    // 0x1408e83c0: sub rdi, r15
    rdi = v7621;

    // 0x1408e83cd: add rdi, r9
    rdi = t344;

    // 0x1408e83d4: or rcx, rax
    rcx = v7639;

    // 0x1408e83e6: add rax, qword ptr [rbp - 0x10]
    rax = v7253;

    // 0x1408e83ea: add r12, r11
    r12 = v7290;

    // 0x1408e83ed: sub rax, r11
    rax = t345;

    // 0x1408e83f0: add r12, r10
    r12 = t346;

    // 0x1408e83f3: sub rax, r10
    rax = t347;

    // 0x1408e83fa: add rax, r12
    rax = v7704;

    // 0x1408e83fd: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x1408e8415: add rax, qword ptr [rbp - 0x110]
    rax = t348;

    // 0x1408e8426: mov r12, qword ptr [rbp - 0x68]
    r12 = v2794;

    // 0x1408e843b: mov r10, qword ptr [rbp - 0x18]
    r10 = v6571;

    // 0x1408e843f: imul rax, r10
    rax = t349;

    // 0x1408e8443: add r9, rax
    r9 = t350;

    // 0x1408e845b: mov r9, qword ptr [rbp - 0x78]
    r9 = v3103;

    // 0x1408e845f: sub r9, rax
    r9 = t351;

    // 0x1408e846c: add rcx, r9
    rcx = t352;

    // 0x1408e846f: imul rcx, r10
    rcx = t353;

    // 0x1408e8480: add r9, rcx
    r9 = t354;

    // 0x1408e848a: add r8, qword ptr [rbp - 8]
    r8 = v7534;

    // 0x1408e849f: add rax, rdx
    rax = t355;

    // 0x1408e84a2: add rax, rsi
    rax = v7881;

    // 0x1408e84ac: mov rax, qword ptr [rbp - 0xa8]
    rax = v4317;

    // 0x1408e84b3: add rax, qword ptr [rbp - 0x80]
    rax = t356;

    // 0x1408e84b7: add rax, qword ptr [rbp - 0x40]
    rax = t357;

    // 0x1408e84bb: mov rcx, rax
    rcx = v7918;

    // 0x1408e84c8: add rax, rcx
    rax = t358;

    // 0x1408e84cb: add rax, r13
    rax = v7930;

    // 0x1408e84d5: mov rax, qword ptr [rbp - 0x70]
    rax = v4434;

    // 0x1408e84e3: imul rax, rcx
    rax = t359;

    // 0x1408e84e7: add rax, r12
    rax = t360;

    // 0x1408e84ea: add rax, qword ptr [rbp - 0x28]
    rax = t361;

    // 0x1408e84ee: add rax, qword ptr [rbp - 0x20]
    rax = t362;

    // 0x1408e84f2: add rax, r14
    rax = t363;

    // 0x1408e84f5: add rax, rbx
    rax = t364;

    // 0x1408e84f8: add rax, r15
    rax = v7997;

    // 0x1408e84fb: add rax, rdi
    rax = v8005;

    // 0x1408e8508: add rcx, rax
    rcx = t365;

    // 0x1408e850b: add rcx, qword ptr [rbp - 0x38]
    rcx = t366;

    // 0x1408e850f: mov r12, r11
    r12 = v7732;

    // 0x1408e8519: pop rbp
    rbp = v2057;

    // 0x1403b2a26: mov rsp, r12
    rsp = v8039;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7024;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7037;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6593;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7061;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7200;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7724;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7779;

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
    rbx = v7841;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7860;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b2a36: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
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
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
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
    *(uint8_t*)0x7fff001fee97 = t381;
    *(uint8_t*)0x7fff001fee96 = t382;
    *(uint8_t*)0x7fff001fee95 = t383;
    *(uint8_t*)0x7fff001fee94 = t384;
    *(uint8_t*)0x7fff001fee93 = t385;
    *(uint8_t*)0x7fff001fee92 = t386;
    *(uint8_t*)0x7fff001fee91 = t387;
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
    *(uint8_t*)0x7fff001feecf = t388;
    *(uint8_t*)0x7fff001feece = t389;
    *(uint8_t*)0x7fff001feecd = t390;
    *(uint8_t*)0x7fff001feecc = t391;
    *(uint8_t*)0x7fff001feecb = t392;
    *(uint8_t*)0x7fff001feeca = t393;
    *(uint8_t*)0x7fff001feec9 = t394;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t395;
    *(uint8_t*)0x7fff001fee26 = t396;
    *(uint8_t*)0x7fff001fee25 = t397;
    *(uint8_t*)0x7fff001fee24 = t398;
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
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
    *(uint8_t*)0x7fff001fef2f = t402;
    *(uint8_t*)0x7fff001fef2e = t403;
    *(uint8_t*)0x7fff001fef2d = t404;
    *(uint8_t*)0x7fff001fef2c = t405;
    *(uint8_t*)0x7fff001fef2b = t406;
    *(uint8_t*)0x7fff001fef2a = t407;
    *(uint8_t*)0x7fff001fef29 = t408;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t409;
    *(uint8_t*)0x7fff001fef3e = t410;
    *(uint8_t*)0x7fff001fef3d = t411;
    *(uint8_t*)0x7fff001fef3c = t412;
    *(uint8_t*)0x7fff001fef3b = t413;
    *(uint8_t*)0x7fff001fef3a = t414;
    *(uint8_t*)0x7fff001fef39 = t415;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t416;
    *(uint8_t*)0x7fff001fef46 = t417;
    *(uint8_t*)0x7fff001fef45 = t418;
    *(uint8_t*)0x7fff001fef44 = t419;
    *(uint8_t*)0x7fff001fef43 = t420;
    *(uint8_t*)0x7fff001fef42 = t421;
    *(uint8_t*)0x7fff001fef41 = t422;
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
    *(uint8_t*)0x7fff001fef67 = t423;
    *(uint8_t*)0x7fff001fef66 = t424;
    *(uint8_t*)0x7fff001fef65 = t425;
    *(uint8_t*)0x7fff001fef64 = t426;
    *(uint8_t*)0x7fff001fef63 = t427;
    *(uint8_t*)0x7fff001fef62 = t428;
    *(uint8_t*)0x7fff001fef61 = t429;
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
    *(uint8_t*)0x7fff001fef97 = t430;
    *(uint8_t*)0x7fff001fef96 = t431;
    *(uint8_t*)0x7fff001fef95 = t432;
    *(uint8_t*)0x7fff001fef94 = t433;
    *(uint8_t*)0x7fff001fef93 = t434;
    *(uint8_t*)0x7fff001fef92 = t435;
    *(uint8_t*)0x7fff001fef91 = t436;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t437;
    *(uint8_t*)0x7fff001fef9e = t438;
    *(uint8_t*)0x7fff001fef9d = t439;
    *(uint8_t*)0x7fff001fef9c = t440;
    *(uint8_t*)0x7fff001fef9b = t441;
    *(uint8_t*)0x7fff001fef9a = t442;
    *(uint8_t*)0x7fff001fef99 = t443;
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
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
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

    // 0x1403cd1a2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140174500: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140174511: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408e74b5: push rbp
    *(uint8_t*)0x7fff001fee37 = t423;
    *(uint8_t*)0x7fff001fee36 = t424;
    *(uint8_t*)0x7fff001fee35 = t425;
    *(uint8_t*)0x7fff001fee34 = t426;
    *(uint8_t*)0x7fff001fee33 = t427;
    *(uint8_t*)0x7fff001fee32 = t428;
    *(uint8_t*)0x7fff001fee31 = t429;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408e74d0: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1408e74e6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf501d3cc6a2eaf9f;

    // 0x1408e74f9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf501d3cc6a2eafa0;

    // 0x1408e7547: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t451;
    *(uint8_t*)0x7fff001fed26 = t452;
    *(uint8_t*)0x7fff001fed25 = t453;
    *(uint8_t*)0x7fff001fed24 = t454;
    *(uint8_t*)0x7fff001fed23 = t455;
    *(uint8_t*)0x7fff001fed22 = t456;
    *(uint8_t*)0x7fff001fed21 = t457;
    *(uint64_t*)0x7fff001fed20 = v2893;

    // 0x1408e7572: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2842;

    // 0x1408e7582: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x45d8608b3c14bcda;

    // 0x1408e758c: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2973;

    // 0x1408e75b4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x3e;
    *(uint8_t*)0x7fff001fedb6 = 0xad;
    *(uint8_t*)0x7fff001fedb5 = 0x38;
    *(uint8_t*)0x7fff001fedb4 = 0x7f;
    *(uint8_t*)0x7fff001fedb3 = 0xc7;
    *(uint8_t*)0x7fff001fedb2 = 0x3c;
    *(uint8_t*)0x7fff001fedb1 = 0x7a;
    *(uint64_t*)0x7fff001fedb0 = v3023;

    // 0x1408e75bd: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t458;
    *(uint8_t*)0x7fff001fedde = t459;
    *(uint8_t*)0x7fff001feddd = t460;
    *(uint8_t*)0x7fff001feddc = t461;
    *(uint8_t*)0x7fff001feddb = t462;
    *(uint8_t*)0x7fff001fedda = t463;
    *(uint8_t*)0x7fff001fedd9 = t464;
    *(uint64_t*)0x7fff001fedd8 = v3036;

    // 0x1408e75c6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t465;
    *(uint8_t*)0x7fff001fee0e = t466;
    *(uint8_t*)0x7fff001fee0d = t467;
    *(uint8_t*)0x7fff001fee0c = t468;
    *(uint8_t*)0x7fff001fee0b = t469;
    *(uint8_t*)0x7fff001fee0a = t470;
    *(uint8_t*)0x7fff001fee09 = t471;
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x1408e75cf: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t472;
    *(uint8_t*)0x7fff001fee1e = t473;
    *(uint8_t*)0x7fff001fee1d = t474;
    *(uint8_t*)0x7fff001fee1c = t475;
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint64_t*)0x7fff001fee18 = v3062;

    // 0x1408e75db: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t479;
    *(uint8_t*)0x7fff001fee16 = t480;
    *(uint8_t*)0x7fff001fee15 = t481;
    *(uint8_t*)0x7fff001fee14 = t482;
    *(uint8_t*)0x7fff001fee13 = t483;
    *(uint8_t*)0x7fff001fee12 = t484;
    *(uint8_t*)0x7fff001fee11 = t485;
    *(uint64_t*)0x7fff001fee10 = v3075;

    // 0x1408e75e7: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t486;
    *(uint8_t*)0x7fff001fed36 = t487;
    *(uint8_t*)0x7fff001fed35 = t488;
    *(uint8_t*)0x7fff001fed34 = t489;
    *(uint8_t*)0x7fff001fed33 = t490;
    *(uint8_t*)0x7fff001fed32 = t491;
    *(uint8_t*)0x7fff001fed31 = t492;
    *(uint64_t*)0x7fff001fed30 = v3088;

    // 0x1408e75fe: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t493;
    *(uint8_t*)0x7fff001fedbe = t494;
    *(uint8_t*)0x7fff001fedbd = t495;
    *(uint8_t*)0x7fff001fedbc = t496;
    *(uint8_t*)0x7fff001fedbb = t497;
    *(uint8_t*)0x7fff001fedba = t498;
    *(uint8_t*)0x7fff001fedb9 = t499;
    *(uint64_t*)0x7fff001fedb8 = v3103;

    // 0x1408e760a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t500;
    *(uint8_t*)0x7fff001fed4e = t501;
    *(uint8_t*)0x7fff001fed4d = t502;
    *(uint8_t*)0x7fff001fed4c = t503;
    *(uint8_t*)0x7fff001fed4b = t504;
    *(uint8_t*)0x7fff001fed4a = t505;
    *(uint8_t*)0x7fff001fed49 = t506;
    *(uint64_t*)0x7fff001fed48 = v3116;

    // 0x1408e7619: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t507;
    *(uint8_t*)0x7fff001fed7e = t508;
    *(uint8_t*)0x7fff001fed7d = t509;
    *(uint8_t*)0x7fff001fed7c = t510;
    *(uint8_t*)0x7fff001fed7b = t511;
    *(uint8_t*)0x7fff001fed7a = t512;
    *(uint8_t*)0x7fff001fed79 = t513;
    *(uint64_t*)0x7fff001fed78 = v3129;

    // 0x1408e7624: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3142;

    // 0x1408e762c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3155;

    // 0x1408e7646: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x15398576df6509a;

    // 0x1408e764f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3197;

    // 0x1408e7663: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xb1;
    *(uint8_t*)0x7fff001fedee = 0x39;
    *(uint8_t*)0x7fff001feded = 0xa6;
    *(uint8_t*)0x7fff001fedec = 0xd8;
    *(uint8_t*)0x7fff001fedeb = 0x58;
    *(uint8_t*)0x7fff001fedea = 0x82;
    *(uint8_t*)0x7fff001fede9 = 0x4a;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1408e768e: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3279;

    // 0x1408e76b0: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3101;

    // 0x1408e7714: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3441;

    // 0x1408e7728: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1408e7777: cmp r13, r14
    *(bytes<0>*)<sym> = v3382;

    // 0x1408e7797: cmp rdi, r14
    *(bytes<0>*)<sym> = v3478;

    // 0x1408e77b0: cmp r9, r12
    *(bytes<0>*)<sym> = v3494;

    // 0x1408e77c3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e786a: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e7873: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e7885: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x1;
    *(uint8_t*)0x7fff001fed3e = 0x3e;
    *(uint8_t*)0x7fff001fed3d = 0xc3;
    *(uint8_t*)0x7fff001fed3c = 0x88;
    *(uint8_t*)0x7fff001fed3b = 0x35;
    *(uint8_t*)0x7fff001fed3a = 0x5d;
    *(uint8_t*)0x7fff001fed39 = 0xe0;
    *(uint64_t*)0x7fff001fed38 = v3952;

    // 0x1408e788f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xfe;
    *(uint8_t*)0x7fff001fed5e = 0x35;
    *(uint8_t*)0x7fff001fed5d = 0x73;
    *(uint8_t*)0x7fff001fed5c = 0x3f;
    *(uint8_t*)0x7fff001fed5b = 0x51;
    *(uint8_t*)0x7fff001fed5a = 0xdf;
    *(uint8_t*)0x7fff001fed59 = 0x71;
    *(uint64_t*)0x7fff001fed58 = v3731;

    // 0x1408e78d7: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x1;
    *(uint8_t*)0x7fff001fed66 = 0x3e;
    *(uint8_t*)0x7fff001fed65 = 0xc3;
    *(uint8_t*)0x7fff001fed64 = 0x88;
    *(uint8_t*)0x7fff001fed63 = 0x35;
    *(uint8_t*)0x7fff001fed62 = 0x5d;
    *(uint8_t*)0x7fff001fed61 = 0xe0;
    *(uint64_t*)0x7fff001fed60 = v4056;

    // 0x1408e79bb: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t514;
    *(uint8_t*)0x7fff001fed8e = t515;
    *(uint8_t*)0x7fff001fed8d = t516;
    *(uint8_t*)0x7fff001fed8c = t517;
    *(uint8_t*)0x7fff001fed8b = t518;
    *(uint8_t*)0x7fff001fed8a = t519;
    *(uint8_t*)0x7fff001fed89 = t520;
    *(uint64_t*)0x7fff001fed88 = v4317;

    // 0x1408e7a11: cmp r9, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x1408e7a1c: and ecx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x1408e7a21: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t523;
    *(uint8_t*)0x7fff001fedc6 = t524;
    *(uint8_t*)0x7fff001fedc5 = t525;
    *(uint8_t*)0x7fff001fedc4 = t526;
    *(uint8_t*)0x7fff001fedc3 = t527;
    *(uint8_t*)0x7fff001fedc2 = t528;
    *(uint8_t*)0x7fff001fedc1 = t529;
    *(uint64_t*)0x7fff001fedc0 = v4434;

    // 0x1408e7b16: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4721;

    // 0x1408e7b36: and ecx, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x1408e7b3c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t531;
    *(uint8_t*)0x7fff001fed96 = t532;
    *(uint8_t*)0x7fff001fed95 = t533;
    *(uint8_t*)0x7fff001fed94 = t534;
    *(uint8_t*)0x7fff001fed93 = t535;
    *(uint8_t*)0x7fff001fed92 = t536;
    *(uint8_t*)0x7fff001fed91 = t537;
    *(uint64_t*)0x7fff001fed90 = v4765;

    // 0x1408e7c85: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5159;

    // 0x1408e7c9a: and r13d, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x1408e7ccc: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t539;
    *(uint8_t*)0x7fff001fed6e = t540;
    *(uint8_t*)0x7fff001fed6d = t541;
    *(uint8_t*)0x7fff001fed6c = t542;
    *(uint8_t*)0x7fff001fed6b = t543;
    *(uint8_t*)0x7fff001fed6a = t544;
    *(uint8_t*)0x7fff001fed69 = t545;
    *(uint64_t*)0x7fff001fed68 = v5246;

    // 0x1408e7da7: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t546;
    *(uint8_t*)0x7fff001feda6 = t547;
    *(uint8_t*)0x7fff001feda5 = t548;
    *(uint8_t*)0x7fff001feda4 = t549;
    *(uint8_t*)0x7fff001feda3 = t550;
    *(uint8_t*)0x7fff001feda2 = t551;
    *(uint8_t*)0x7fff001feda1 = t552;
    *(uint64_t*)0x7fff001feda0 = v5188;

    // 0x1408e7dd3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5531;

    // 0x1408e7e1c: cmp r15, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x1408e7e5c: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t554;
    *(uint8_t*)0x7fff001fed76 = t555;
    *(uint8_t*)0x7fff001fed75 = t556;
    *(uint8_t*)0x7fff001fed74 = t557;
    *(uint8_t*)0x7fff001fed73 = t558;
    *(uint8_t*)0x7fff001fed72 = t559;
    *(uint8_t*)0x7fff001fed71 = t560;
    *(uint64_t*)0x7fff001fed70 = v5696;

    // 0x1408e7e97: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5645;

    // 0x1408e7ea1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t561;
    *(uint8_t*)0x7fff001fedfe = t562;
    *(uint8_t*)0x7fff001fedfd = t563;
    *(uint8_t*)0x7fff001fedfc = t564;
    *(uint8_t*)0x7fff001fedfb = t565;
    *(uint8_t*)0x7fff001fedfa = t566;
    *(uint8_t*)0x7fff001fedf9 = t567;
    *(uint64_t*)0x7fff001fedf8 = v5799;

    // 0x1408e7edc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t568;
    *(uint8_t*)0x7fff001fee06 = t569;
    *(uint8_t*)0x7fff001fee05 = t570;
    *(uint8_t*)0x7fff001fee04 = t571;
    *(uint8_t*)0x7fff001fee03 = t572;
    *(uint8_t*)0x7fff001fee02 = t573;
    *(uint8_t*)0x7fff001fee01 = t574;
    *(uint64_t*)0x7fff001fee00 = v5861;

    // 0x1408e7f32: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t575;
    *(uint8_t*)0x7fff001fedde = t576;
    *(uint8_t*)0x7fff001feddd = t577;
    *(uint8_t*)0x7fff001feddc = t578;
    *(uint8_t*)0x7fff001feddb = t579;
    *(uint8_t*)0x7fff001fedda = t580;
    *(uint8_t*)0x7fff001fedd9 = t581;
    *(uint64_t*)0x7fff001fedd8 = v6025;

    // 0x1408e7f3a: mov ecx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1408e7f40: and ecx, r15d
    *(bytes<0>*)<sym> = t583;

    // 0x1408e7f43: add ecx, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x1408e7f45: lea r9d, [rax + r15]
    *(bytes<0>*)<sym> = t585;

    // 0x1408e7f4f: sub r9d, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x1408e7f60: and ecx, esi
    *(bytes<0>*)<sym> = t587;

    // 0x1408e7f68: mov esi, r15d
    *(bytes<0>*)<sym> = t588;

    // 0x1408e7f6b: and esi, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x1408e7f6e: and eax, r10d
    *(bytes<0>*)<sym> = t590;

    // 0x1408e7f71: and r9d, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x1408e7f82: lea edi, [r8 + r13]
    *(bytes<0>*)<sym> = t592;

    // 0x1408e7f86: and r13d, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x1408e7f8b: cmp esi, eax
    *(bytes<0>*)<sym> = t594;

    // 0x1408e7f92: cmp r9d, eax
    *(bytes<0>*)<sym> = t595;

    // 0x1408e7f99: add edi, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x1408e7f9e: sub edi, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x1408e7fa0: sub edi, esi
    *(bytes<0>*)<sym> = t598;

    // 0x1408e7fba: and edx, edi
    *(bytes<0>*)<sym> = t599;

    // 0x1408e7fbc: and r11d, r10d
    *(bytes<0>*)<sym> = t600;

    // 0x1408e7fbf: and r14d, r10d
    *(bytes<0>*)<sym> = t601;

    // 0x1408e7fd2: cmp r13d, r11d
    *(bytes<0>*)<sym> = t602;

    // 0x1408e7fd8: add r8d, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x1408e7fde: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t604;

    // 0x1408e7fe9: and r13d, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x1408e7fec: or r13d, eax
    *(bytes<0>*)<sym> = t606;

    // 0x1408e7ff1: cmp r14d, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x1408e7ff7: add ecx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x1408e7ff9: neg ecx
    *(bytes<0>*)<sym> = t609;

    // 0x1408e7ffd: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t610;

    // 0x1408e8006: and ebx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x1408e8008: or ebx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x1408e800a: add ebx, edx
    *(bytes<0>*)<sym> = t613;

    // 0x1408e800c: add r12d, edi
    *(bytes<0>*)<sym> = t614;

    // 0x1408e800f: add r12d, r13d
    *(bytes<0>*)<sym> = t615;

    // 0x1408e8012: sub r12d, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x1408e808f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t617;
    *(uint8_t*)0x7fff001fee1e = t618;
    *(uint8_t*)0x7fff001fee1d = t619;
    *(uint8_t*)0x7fff001fee1c = t620;
    *(uint8_t*)0x7fff001fee1b = t621;
    *(uint8_t*)0x7fff001fee1a = t622;
    *(uint8_t*)0x7fff001fee19 = t623;
    *(uint64_t*)0x7fff001fee18 = v6571;

    // 0x1408e80aa: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6621;

    // 0x1408e80bc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t624;
    *(uint8_t*)0x7fff001fee0e = t625;
    *(uint8_t*)0x7fff001fee0d = t626;
    *(uint8_t*)0x7fff001fee0c = t627;
    *(uint8_t*)0x7fff001fee0b = t628;
    *(uint8_t*)0x7fff001fee0a = t629;
    *(uint8_t*)0x7fff001fee09 = t630;
    *(uint64_t*)0x7fff001fee08 = v6653;

    // 0x1408e80ca: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t631;
    *(uint8_t*)0x7fff001fee16 = t632;
    *(uint8_t*)0x7fff001fee15 = t633;
    *(uint8_t*)0x7fff001fee14 = t634;
    *(uint8_t*)0x7fff001fee13 = t635;
    *(uint8_t*)0x7fff001fee12 = t636;
    *(uint8_t*)0x7fff001fee11 = t637;
    *(uint64_t*)0x7fff001fee10 = v6684;

    // 0x1408e80dc: or edx, r12d
    *(bytes<0>*)<sym> = t638;

    // 0x1408e80df: lea eax, [r14 + r12]
    *(bytes<0>*)<sym> = t638;

    // 0x1408e80e7: mov r8d, r12d
    *(bytes<0>*)<sym> = t638;

    // 0x1408e80ea: and r8d, r10d
    *(bytes<0>*)<sym> = t639;

    // 0x1408e80ed: and edi, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x1408e8101: mov ebx, esi
    *(bytes<0>*)<sym> = t641;

    // 0x1408e8103: and ebx, r10d
    *(bytes<0>*)<sym> = t642;

    // 0x1408e8106: lea r9d, [r11 + rsi]
    *(bytes<0>*)<sym> = t641;

    // 0x1408e810a: or esi, r11d
    *(bytes<0>*)<sym> = t641;

    // 0x1408e810f: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e8118: cmp eax, edi
    *(bytes<0>*)<sym> = t643;

    // 0x1408e8124: and r13d, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x1408e812a: sub r9d, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x1408e812d: and r10d, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x1408e813b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6887;

    // 0x1408e8146: or edi, r12d
    *(bytes<0>*)<sym> = t647;

    // 0x1408e814c: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e8168: mov qword ptr [r15 + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0xc3;
    *(uint8_t*)0x7fff001ff00c = 0x88;
    *(uint8_t*)0x7fff001ff00b = 0x35;
    *(uint8_t*)0x7fff001ff00a = 0x5d;
    *(uint8_t*)0x7fff001ff009 = 0xe0;
    *(uint64_t*)0x7fff001ff008 = v6943;

    // 0x1408e8171: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e8182: cmp r10d, r13d
    *(bytes<0>*)<sym> = t648;

    // 0x1408e8190: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = t649;
    *(uint8_t*)0x7fff001fee46 = t650;
    *(uint8_t*)0x7fff001fee45 = t651;
    *(uint8_t*)0x7fff001fee44 = t652;
    *(uint8_t*)0x7fff001fee43 = t653;
    *(uint8_t*)0x7fff001fee42 = t654;
    *(uint8_t*)0x7fff001fee41 = t655;
    *(uint64_t*)0x7fff001fee40 = v7011;

    // 0x1408e8197: mov qword ptr [r9 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t656;
    *(uint8_t*)0x7fff001fee4e = t657;
    *(uint8_t*)0x7fff001fee4d = t658;
    *(uint8_t*)0x7fff001fee4c = t659;
    *(uint8_t*)0x7fff001fee4b = t660;
    *(uint8_t*)0x7fff001fee4a = t661;
    *(uint8_t*)0x7fff001fee49 = t662;
    *(uint64_t*)0x7fff001fee48 = v7024;

    // 0x1408e819f: mov qword ptr [r9 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t663;
    *(uint8_t*)0x7fff001fee76 = t664;
    *(uint8_t*)0x7fff001fee75 = t665;
    *(uint8_t*)0x7fff001fee74 = t666;
    *(uint8_t*)0x7fff001fee73 = t667;
    *(uint8_t*)0x7fff001fee72 = t668;
    *(uint8_t*)0x7fff001fee71 = t669;
    *(uint64_t*)0x7fff001fee70 = v7037;

    // 0x1408e81a3: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t670;
    *(uint8_t*)0x7fff001fee96 = t671;
    *(uint8_t*)0x7fff001fee95 = t672;
    *(uint8_t*)0x7fff001fee94 = t673;
    *(uint8_t*)0x7fff001fee93 = t674;
    *(uint8_t*)0x7fff001fee92 = t675;
    *(uint8_t*)0x7fff001fee91 = t676;
    *(uint64_t*)0x7fff001fee90 = v6593;

    // 0x1408e81ab: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t677;
    *(uint8_t*)0x7fff001feece = t678;
    *(uint8_t*)0x7fff001feecd = t679;
    *(uint8_t*)0x7fff001feecc = t680;
    *(uint8_t*)0x7fff001feecb = t681;
    *(uint8_t*)0x7fff001feeca = t682;
    *(uint8_t*)0x7fff001feec9 = t683;
    *(uint64_t*)0x7fff001feec8 = v7061;

    // 0x1408e81b5: add esi, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x1408e81b8: neg esi
    *(bytes<0>*)<sym> = t685;

    // 0x1408e81bc: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t686;

    // 0x1408e81c5: and ecx, r8d
    *(bytes<0>*)<sym> = t687;

    // 0x1408e81c8: or ecx, edx
    *(bytes<0>*)<sym> = t688;

    // 0x1408e81ca: add ecx, edi
    *(bytes<0>*)<sym> = t689;

    // 0x1408e81d0: add edx, r12d
    *(bytes<0>*)<sym> = t647;

    // 0x1408e81d5: sub edx, ecx
    *(bytes<0>*)<sym> = t690;

    // 0x1408e81fd: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t691;
    *(uint8_t*)0x7fff001fef2e = t692;
    *(uint8_t*)0x7fff001fef2d = t693;
    *(uint8_t*)0x7fff001fef2c = t694;
    *(uint8_t*)0x7fff001fef2b = t695;
    *(uint8_t*)0x7fff001fef2a = t696;
    *(uint8_t*)0x7fff001fef29 = t697;
    *(uint64_t*)0x7fff001fef28 = v7200;

    // 0x1408e823e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7253;

    // 0x1408e829c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t698;
    *(uint8_t*)0x7fff001fee0e = t699;
    *(uint8_t*)0x7fff001fee0d = t700;
    *(uint8_t*)0x7fff001fee0c = t701;
    *(uint8_t*)0x7fff001fee0b = t702;
    *(uint8_t*)0x7fff001fee0a = t703;
    *(uint8_t*)0x7fff001fee09 = t704;
    *(uint64_t*)0x7fff001fee08 = v7336;

    // 0x1408e82bb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t705;
    *(uint8_t*)0x7fff001fee16 = t706;
    *(uint8_t*)0x7fff001fee15 = t707;
    *(uint8_t*)0x7fff001fee14 = t708;
    *(uint8_t*)0x7fff001fee13 = t709;
    *(uint8_t*)0x7fff001fee12 = t710;
    *(uint8_t*)0x7fff001fee11 = t711;
    *(uint64_t*)0x7fff001fee10 = v7369;

    // 0x1408e82f6: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t712;
    *(uint8_t*)0x7fff001fedf6 = t713;
    *(uint8_t*)0x7fff001fedf5 = t714;
    *(uint8_t*)0x7fff001fedf4 = t715;
    *(uint8_t*)0x7fff001fedf3 = t716;
    *(uint8_t*)0x7fff001fedf2 = t717;
    *(uint8_t*)0x7fff001fedf1 = t718;
    *(uint64_t*)0x7fff001fedf0 = v7426;

    // 0x1408e8357: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t719;
    *(uint8_t*)0x7fff001fee2e = t720;
    *(uint8_t*)0x7fff001fee2d = t721;
    *(uint8_t*)0x7fff001fee2c = t722;
    *(uint8_t*)0x7fff001fee2b = t723;
    *(uint8_t*)0x7fff001fee2a = t724;
    *(uint8_t*)0x7fff001fee29 = t725;
    *(uint64_t*)0x7fff001fee28 = v7534;

    // 0x1408e8404: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t726;
    *(uint8_t*)0x7fff001fef36 = t727;
    *(uint8_t*)0x7fff001fef35 = t728;
    *(uint8_t*)0x7fff001fef34 = t729;
    *(uint8_t*)0x7fff001fef33 = t730;
    *(uint8_t*)0x7fff001fef32 = t731;
    *(uint8_t*)0x7fff001fef31 = t732;
    *(uint64_t*)0x7fff001fef30 = v7724;

    // 0x1408e8446: mov qword ptr [r11 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t733;
    *(uint8_t*)0x7fff001fef46 = t734;
    *(uint8_t*)0x7fff001fef45 = t735;
    *(uint8_t*)0x7fff001fef44 = t736;
    *(uint8_t*)0x7fff001fef43 = t737;
    *(uint8_t*)0x7fff001fef42 = t738;
    *(uint8_t*)0x7fff001fef41 = t739;
    *(uint64_t*)0x7fff001fef40 = v7779;

    // 0x1408e8483: mov qword ptr [r11 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t740;
    *(uint8_t*)0x7fff001fef96 = t741;
    *(uint8_t*)0x7fff001fef95 = t742;
    *(uint8_t*)0x7fff001fef94 = t743;
    *(uint8_t*)0x7fff001fef93 = t744;
    *(uint8_t*)0x7fff001fef92 = t745;
    *(uint8_t*)0x7fff001fef91 = t746;
    *(uint64_t*)0x7fff001fef90 = v7841;

    // 0x1408e848e: mov qword ptr [r11 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t747;
    *(uint8_t*)0x7fff001fefb6 = t748;
    *(uint8_t*)0x7fff001fefb5 = t749;
    *(uint8_t*)0x7fff001fefb4 = t750;
    *(uint8_t*)0x7fff001fefb3 = t751;
    *(uint8_t*)0x7fff001fefb2 = t752;
    *(uint8_t*)0x7fff001fefb1 = t753;
    *(uint64_t*)0x7fff001fefb0 = v7860;

    // 0x1408e84a5: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t754;
    *(uint8_t*)0x7fff001fefde = t755;
    *(uint8_t*)0x7fff001fefdd = t756;
    *(uint8_t*)0x7fff001fefdc = t757;
    *(uint8_t*)0x7fff001fefdb = t758;
    *(uint8_t*)0x7fff001fefda = t759;
    *(uint8_t*)0x7fff001fefd9 = t760;
    *(uint64_t*)0x7fff001fefd8 = v7889;

    // 0x1408e84ce: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t761;
    *(uint8_t*)0x7fff001fefe6 = t762;
    *(uint8_t*)0x7fff001fefe5 = t763;
    *(uint8_t*)0x7fff001fefe4 = t764;
    *(uint8_t*)0x7fff001fefe3 = t765;
    *(uint8_t*)0x7fff001fefe2 = t766;
    *(uint8_t*)0x7fff001fefe1 = t767;
    *(uint64_t*)0x7fff001fefe0 = v7938;

    // 0x1403b2a29: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x1403b2a2e;

    // 0x1403b2a36: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x1403b2a3a;

    // 0x13ec388355de021: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t768;
    *(uint8_t*)0x13ec388355de021 = t768;

    // 0x13ec388355de023: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t769;
    *(uint8_t*)0x13ec388355de021 = t769;

    // 0x13ec388355de025: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t770;
    *(uint8_t*)0x13ec388355de021 = t770;

    // 0x13ec388355de027: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t771;
    *(uint8_t*)0x13ec388355de021 = t771;

    // 0x13ec388355de029: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t772;
    *(uint8_t*)0x13ec388355de021 = t772;

    // 0x13ec388355de02b: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t773;
    *(uint8_t*)0x13ec388355de021 = t773;

    // 0x13ec388355de02d: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t774;
    *(uint8_t*)0x13ec388355de021 = t774;

    // 0x13ec388355de02f: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t775;
    *(uint8_t*)0x13ec388355de021 = t775;

    // 0x13ec388355de031: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t776;
    *(uint8_t*)0x13ec388355de021 = t776;

    // 0x13ec388355de033: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t777;
    *(uint8_t*)0x13ec388355de021 = t777;

    // 0x13ec388355de035: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t778;
    *(uint8_t*)0x13ec388355de021 = t778;

    // 0x13ec388355de037: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t779;
    *(uint8_t*)0x13ec388355de021 = t779;

    // 0x13ec388355de039: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t780;
    *(uint8_t*)0x13ec388355de021 = t780;

    // 0x13ec388355de03b: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t781;
    *(uint8_t*)0x13ec388355de021 = t781;

    // 0x13ec388355de03d: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t782;
    *(uint8_t*)0x13ec388355de021 = t782;

    // 0x13ec388355de03f: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t783;
    *(uint8_t*)0x13ec388355de021 = t783;

    // 0x13ec388355de041: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t784;
    *(uint8_t*)0x13ec388355de021 = t784;

    // 0x13ec388355de043: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t785;
    *(uint8_t*)0x13ec388355de021 = t785;

    // 0x13ec388355de045: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t786;
    *(uint8_t*)0x13ec388355de021 = t786;

    // 0x13ec388355de047: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t787;
    *(uint8_t*)0x13ec388355de021 = t787;

    // 0x13ec388355de049: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t788;
    *(uint8_t*)0x13ec388355de021 = t788;

    // 0x13ec388355de04b: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t789;
    *(uint8_t*)0x13ec388355de021 = t789;

    // 0x13ec388355de04d: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t790;
    *(uint8_t*)0x13ec388355de021 = t790;

    // 0x13ec388355de04f: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t791;
    *(uint8_t*)0x13ec388355de021 = t791;

    // 0x13ec388355de051: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t792;
    *(uint8_t*)0x13ec388355de021 = t792;

    // 0x13ec388355de053: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t793;
    *(uint8_t*)0x13ec388355de021 = t793;

    // 0x13ec388355de055: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t794;
    *(uint8_t*)0x13ec388355de021 = t794;

    // 0x13ec388355de057: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t795;
    *(uint8_t*)0x13ec388355de021 = t795;

    // 0x13ec388355de059: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t796;
    *(uint8_t*)0x13ec388355de021 = t796;

    // 0x13ec388355de05b: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t797;
    *(uint8_t*)0x13ec388355de021 = t797;

    // 0x13ec388355de05d: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t798;
    *(uint8_t*)0x13ec388355de021 = t798;

    // 0x13ec388355de05f: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t799;
    *(uint8_t*)0x13ec388355de021 = t799;

    // 0x13ec388355de061: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t800;
    *(uint8_t*)0x13ec388355de021 = t800;

    // 0x13ec388355de063: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t801;
    *(uint8_t*)0x13ec388355de021 = t801;

    // 0x13ec388355de065: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t802;
    *(uint8_t*)0x13ec388355de021 = t802;

    // 0x13ec388355de067: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t803;
    *(uint8_t*)0x13ec388355de021 = t803;

    // 0x13ec388355de069: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t804;
    *(uint8_t*)0x13ec388355de021 = t804;

    // 0x13ec388355de06b: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t805;
    *(uint8_t*)0x13ec388355de021 = t805;

    // 0x13ec388355de06d: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t806;
    *(uint8_t*)0x13ec388355de021 = t806;

    // 0x13ec388355de06f: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t807;
    *(uint8_t*)0x13ec388355de021 = t807;

    // 0x13ec388355de071: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t808;
    *(uint8_t*)0x13ec388355de021 = t808;

    // 0x13ec388355de073: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t809;
    *(uint8_t*)0x13ec388355de021 = t809;

    // 0x13ec388355de075: add byte ptr [rax], al
    *(uint8_t*)0x13ec388355de021 = t810;
    *(uint8_t*)0x13ec388355de021 = t810;
```
