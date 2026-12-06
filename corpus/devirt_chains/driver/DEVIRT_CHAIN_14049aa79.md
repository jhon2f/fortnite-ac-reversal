# Devirtualized pseudocode — chain driver_14049aa79

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049aa79` |
| seed | `0xdac001f436445124` |
| insns_emulated | `4000` |
| expected_insns | `959` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1746` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 894 |
| raw mem_writes | 7223 |
| stmts after lifting | 8117 |
| constant-only writes before fold | 7176 |
| constant-only writes after fold  | 7176 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6553 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1748
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3165)
    t2 = (v3779 - v2917)
    t3 = (v3771 - v3791)
    t4 = (v3803 + v3795)
    t5 = (v3791 + v2917)
    t6 = (v3989 ^ v3987)
    t7 = (v3991 * v3987)
    t8 = (v4002 >> 0x3c)
    t9 = (v4028 >> 0x1a)
   t10 = zext<?>(v4039)
   t11 = (v4032 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t12 = (v4061 ^ v4059)
   t13 = (v4063 * v4059)
   t14 = (v4074 >> 0x3c)
   t15 = (v4083 >> 0x1a)
   t16 = zext<?>(v4094)
   t17 = (v4087 >> (zext<64>(extract<7:0>(v4076)) & 0x3f))
   t18 = (v4042 ^ v3998)
   t19 = (v4104 * v3987)
   t20 = (v4097 ^ v4070)
   t21 = (v4115 * v4059)
   t22 = (v4122 ^ v4111)
   t23 = (v4135 ^ v4133)
   t24 = (v4137 * v4133)
   t25 = (v4148 >> 0x3c)
   t26 = (v4157 >> 0x1a)
   t27 = zext<?>(v4168)
   t28 = (v4161 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
   t29 = (v4178 + v4126)
   t30 = (v4171 ^ v4144)
   t31 = (v4188 * v4133)
   t32 = (v4195 ^ v4111)
   t33 = (v4208 ^ v4206)
   t34 = (v4210 * v4206)
   t35 = (v4221 >> 0x3c)
   t36 = (v4230 >> 0x1a)
   t37 = zext<?>(v4241)
   t38 = (v4234 >> (zext<64>(extract<7:0>(v4223)) & 0x3f))
   t39 = (v4251 ^ v4199)
   t40 = (v4244 ^ v4217)
   t41 = (v4260 * v4206)
   t42 = (v4267 ^ v4111)
   t43 = (v4278 ^ v4271)
   t44 = (v4280 | v4253)
   t45 = concat(0x0, ((v4350 == 1) ? 0x1 : 0x0))
   t46 = (v4356 ^ v4354)
   t47 = (v4358 * v4354)
   t48 = (v4369 >> 0x3c)
   t49 = (v4378 >> 0x1a)
   t50 = zext<?>(v4389)
   t51 = (v4382 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t52 = (v4392 ^ v4365)
   t53 = (v4399 * v4354)
   t54 = (v4406 ^ v4111)
   t55 = concat(0x0, ((v4425 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4431)
   t57 = (v4454 ^ v4452)
   t58 = (v4456 * v4452)
   t59 = (v4467 >> 0x3c)
   t60 = (v4493 >> 0x8)
   t61 = zext<?>(v4504)
   t62 = (v4497 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t63 = (v4507 ^ v4463)
   t64 = (v4514 * v4452)
   t65 = (v4527 ^ v4525)
   t66 = (v4529 * v4525)
   t67 = (v4540 >> 0x3c)
   t68 = (v4549 >> 0x8)
   t69 = zext<?>(v4560)
   t70 = (v4553 >> (zext<64>(extract<7:0>(v4542)) & 0x3f))
   t71 = (v4563 ^ v4536)
   t72 = (v4570 * v4525)
   t73 = (v4180 * v4439)
   t74 = (v4609 - v4581)
   t75 = (v4577 ^ v4521)
   t76 = (v4630 ^ v4623)
   t77 = (v4645 ^ v4643)
   t78 = (v4647 * v4643)
   t79 = (v4658 >> 0x3c)
   t80 = (v4667 >> 0x8)
   t81 = zext<?>(v4678)
   t82 = (v4671 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t83 = (v4681 ^ v4654)
   t84 = (v4688 * v4643)
   t85 = (v4695 ^ v4521)
   t86 = (v4706 ^ v4699)
   t87 = (v4708 | v4632)
   t88 = concat(0xae6ee6dc93bbb6, ((v4724 == 1) ? 0x1 : 0x0))
   t89 = (v4730 ^ v4728)
   t90 = (v4732 * v4728)
   t91 = (v4743 >> 0x3c)
   t92 = (v4752 >> 0x8)
   t93 = zext<?>(v4763)
   t94 = (v4756 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
   t95 = (v4766 ^ v4739)
   t96 = (v4788 * v4728)
   t97 = concat(0x0, (0x1 & ((v4724 == 1) ? 0x1 : 0x0)))
   t98 = (v4795 ^ v4521)
   t99 = concat(0x0, ((v4823 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v4830)
  t101 = zext<?>(v4837)
  t102 = (v3220 ^ v4858)
  t103 = (v4860 * v4858)
  t104 = (v4871 >> 0x3c)
  t105 = (v4880 >> 0x8)
  t106 = zext<?>(v4891)
  t107 = (v4884 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
  t108 = (v4894 ^ v4867)
  t109 = (v4901 * v4858)
  t110 = (v4908 ^ v4521)
  t111 = (v4619 + v4581)
  t112 = (v4938 - v4930)
  t113 = (v4948 + v4940)
  t114 = (v4950 * v4845)
  t115 = (v4958 + v4930)
  t116 = (v5199 - v4970)
  t117 = (v5404 - v4970)
  t118 = (v5424 - v5226)
  t119 = (v5455 ^ v5451)
  t120 = (v5457 * v5451)
  t121 = (v5468 >> 0x3c)
  t122 = (v5494 >> 0x20)
  t123 = zext<?>(v5505)
  t124 = (v5498 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
  t125 = (v5515 + v5432)
  t126 = (v5508 ^ v5464)
  t127 = (v5525 * v5451)
  t128 = (v5538 ^ v5536)
  t129 = (v5540 * v5536)
  t130 = (v5551 >> 0x3c)
  t131 = (v5560 >> 0x20)
  t132 = zext<?>(v5571)
  t133 = (v5564 >> (zext<64>(extract<7:0>(v5553)) & 0x3f))
  t134 = (v5574 ^ v5547)
  t135 = (v5581 * v5536)
  t136 = (v5620 + v5411)
  t137 = (v5630 - v5622)
  t138 = (v5532 ^ v5588)
  t139 = concat(0x0, ((v5679 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5683)
  t141 = (v5695 ^ v5693)
  t142 = (v5697 * v5693)
  t143 = (v5708 >> 0x3c)
  t144 = (v5717 >> 0x20)
  t145 = zext<?>(v5728)
  t146 = (v5721 >> (zext<64>(extract<7:0>(v5710)) & 0x3f))
  t147 = (v5731 ^ v5704)
  t148 = (v5738 * v5693)
  t149 = (v5745 ^ v5588)
  t150 = concat(0x0, ((v5780 == 1) ? 0x1 : 0x0))
  t151 = (v5786 ^ v5784)
  t152 = (v5788 * v5784)
  t153 = (v5799 >> 0x3c)
  t154 = (v5808 >> 0x20)
  t155 = zext<?>(v5819)
  t156 = (v5812 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
  t157 = (v5822 ^ v5795)
  t158 = (v5829 * v5784)
  t159 = (v5836 ^ v5588)
  t160 = concat(0x0, ((v5855 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v5868)
  t162 = zext<?>(v5871)
  t163 = (v5453 ^ v5888)
  t164 = (v5890 * v5888)
  t165 = (v5901 >> 0x3c)
  t166 = (v5910 >> 0x20)
  t167 = zext<?>(v5921)
  t168 = (v5914 >> (zext<64>(extract<7:0>(v5903)) & 0x3f))
  t169 = (v5924 ^ v5897)
  t170 = (v5931 * v5888)
  t171 = (v5938 ^ v5588)
  t172 = (v5942 - v4970)
  t173 = (v5949 - v5226)
  t174 = (v5981 + v5973)
  t175 = (v5622 + v3033)
  t176 = (v6007 + v5999)
  t177 = (v6055 - v6053)
  t178 = (v6091 >> 0x30)
  t179 = (v6093 - v6053)
  t180 = (v6106 - v6102)
  t181 = (v6053 + v6128)
  t182 = -(v6128)
  t183 = (v6188 * v6190)
  t184 = (v6196 * v6192)
  t185 = (v6202 * v6192)
  t186 = (v6198 + v6190)
  t187 = (v6216 - v6190)
  t188 = (v6044 + v6218)
  t189 = (v6218 + v6234)
  t190 = (v6226 - v6244)
  t191 = (v6267 + v6259)
  t192 = (v6208 + v6244)
  t193 = (v6204 - v6244)
  t194 = concat(0x0, (((v5780 == 1) ? 0x1 : 0x0) & v5690))
  t195 = (v6572 | v6574)
  t196 = (v6574 + v6089)
  t197 = (v6583 - v6576)
  t198 = (v6597 - v6595)
  t199 = (v6613 & v6611)
  t200 = (v6585 & v6611)
  t201 = (v6574 >> 0x21)
  t202 = (v6089 >> 0x21)
  t203 = zext<?>(v6643)
  t204 = zext<?>(v6646)
  t205 = zext<?>(v6662)
  t206 = (v6587 & v6611)
  t207 = zext<?>(v6686)
  t208 = (v6687 << 0x21)
  t209 = (v6671 - v6595)
  t210 = (v6702 + v6695)
  t211 = (v6710 - v6607)
  t212 = (v6595 + v6732)
  t213 = -(v6732)
  t214 = (v6779 * v4432)
  t215 = (v6785 + v6781)
  t216 = (v6781 - v6795)
  t217 = (v6807 + v6799)
  t218 = (v6809 * v6817)
  t219 = (v6799 - v6819)
  t220 = (v6831 + v6823)
  t221 = concat(0x0, (0x1 | ((v4637 == 0) ? 0x1 : 0x0)))
  t222 = concat(0x0, ((v4823 == 0) ? 0x1 : 0x0))
  t223 = concat(0x0, (((v4823 == 0) ? 0x1 : 0x0) | ((v4713 == 0) ? 0x1 : 0x0)))
  t224 = concat(0x0, ((((v4823 == 0) ? 0x1 : 0x0) | ((v4713 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4637 == 0) ? 0x1 : 0x0))))
  t225 = zext<?>(v6897)
  t226 = zext<?>(v6911)
  t227 = (v7032 | v6817)
  t228 = (v7055 * v7048)
  t229 = (v7061 + v7057)
  t230 = (v7063 * v3181)
  t231 = (v7107 * v7100)
  t232 = (v7113 + v7109)
  t233 = (v7140 - v2792)
  t234 = (v7142 - v3498)
  t235 = (v7158 + v7150)
  t236 = (v7168 + v3537)
  t237 = (v7209 - v7205)
  t238 = (v7219 + v7211)
  t239 = (v7221 * v7039)
  t240 = (v7229 * v7235)
  t241 = (v7241 * v7237)
  t242 = (v7247 * v7237)
  t243 = (v7243 + v7235)
  t244 = (v7261 - v7235)
  t245 = (v7138 + v7263)
  t246 = (v7253 + v7279)
  t247 = (v7283 - v7279)
  t248 = (v7249 - v7279)
  t249 = (v7372 + v7231)
  t250 = (v7420 * v4432)
  t251 = (v6823 - v6843)
  t252 = (v7434 + v7426)
  t253 = (v7456 + v7448)
  t254 = (v7478 + v7470)
  t255 = (v7422 + v3111)
  t256 = (v7492 + v6795)
  t257 = (v7500 + v6819)
  t258 = (v7508 + v6843)
  t259 = (v7548 + v7540)
  t260 = (v7550 + v6021)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v3046)
  t346 = extract<55:48>(v3046)
  t347 = extract<47:40>(v3046)
  t348 = extract<39:32>(v3046)
  t349 = extract<31:24>(v3046)
  t350 = extract<23:16>(v3046)
  t351 = extract<15:8>(v3046)
  t352 = extract<63:56>(v3059)
  t353 = extract<55:48>(v3059)
  t354 = extract<47:40>(v3059)
  t355 = extract<39:32>(v3059)
  t356 = extract<31:24>(v3059)
  t357 = extract<23:16>(v3059)
  t358 = extract<15:8>(v3059)
  t359 = extract<63:56>(v3085)
  t360 = extract<55:48>(v3085)
  t361 = extract<47:40>(v3085)
  t362 = extract<39:32>(v3085)
  t363 = extract<31:24>(v3085)
  t364 = extract<23:16>(v3085)
  t365 = extract<15:8>(v3085)
  t366 = extract<63:56>(v3098)
  t367 = extract<55:48>(v3098)
  t368 = extract<47:40>(v3098)
  t369 = extract<39:32>(v3098)
  t370 = extract<31:24>(v3098)
  t371 = extract<23:16>(v3098)
  t372 = extract<15:8>(v3098)
  t373 = extract<63:56>(v3139)
  t374 = extract<55:48>(v3139)
  t375 = extract<47:40>(v3139)
  t376 = extract<39:32>(v3139)
  t377 = extract<31:24>(v3139)
  t378 = extract<23:16>(v3139)
  t379 = extract<15:8>(v3139)
  t380 = extract<31:0>(v2053)
  t381 = extract<63:56>(v3168)
  t382 = extract<55:48>(v3168)
  t383 = extract<47:40>(v3168)
  t384 = extract<39:32>(v3168)
  t385 = extract<31:24>(v3168)
  t386 = extract<23:16>(v3168)
  t387 = extract<15:8>(v3168)
  t388 = extract<63:56>(v3181)
  t389 = extract<55:48>(v3181)
  t390 = extract<47:40>(v3181)
  t391 = extract<39:32>(v3181)
  t392 = extract<31:24>(v3181)
  t393 = extract<23:16>(v3181)
  t394 = extract<15:8>(v3181)
  t395 = extract<63:56>(v3207)
  t396 = extract<55:48>(v3207)
  t397 = extract<47:40>(v3207)
  t398 = extract<39:32>(v3207)
  t399 = extract<31:24>(v3207)
  t400 = extract<23:16>(v3207)
  t401 = extract<15:8>(v3207)
  t402 = extract<63:56>(v3222)
  t403 = extract<55:48>(v3222)
  t404 = extract<47:40>(v3222)
  t405 = extract<39:32>(v3222)
  t406 = extract<31:24>(v3222)
  t407 = extract<23:16>(v3222)
  t408 = extract<15:8>(v3222)
  t409 = extract<63:56>(v3166)
  t410 = extract<55:48>(v3166)
  t411 = extract<47:40>(v3166)
  t412 = extract<39:32>(v3166)
  t413 = extract<63:56>(v3817)
  t414 = extract<55:48>(v3817)
  t415 = extract<47:40>(v3817)
  t416 = extract<39:32>(v3817)
  t417 = extract<31:0>(v4004)
  t418 = extract<31:0>(v4076)
  t419 = extract<31:0>(v4150)
  t420 = extract<31:0>(v4223)
  t421 = extract<31:0>(v4371)
  t422 = (v4410 - v4417)
  t423 = (extract<31:0>(v4429) & extract<31:0>(v4352))
  t424 = extract<63:56>(v4432)
  t425 = extract<55:48>(v4432)
  t426 = extract<47:40>(v4432)
  t427 = extract<39:32>(v4432)
  t428 = extract<31:24>(v4431)
  t429 = extract<23:16>(v4431)
  t430 = extract<15:8>(v4431)
  t431 = extract<31:0>(v4469)
  t432 = extract<31:0>(v4542)
  t433 = ((v4637 == 0) ? 0x1 : 0x0)
  t434 = extract<31:0>(v4660)
  t435 = ((v4713 == 0) ? 0x1 : 0x0)
  t436 = extract<31:0>(v4745)
  t437 = (v4808 - v4815)
  t438 = (0x1 & ((v4724 == 1) ? 0x1 : 0x0))
  t439 = zext<?>(v4829)
  t440 = ((v4823 == 0) ? 0x1 : 0x0)
  t441 = (extract<31:0>(v4827) & v4830)
  t442 = extract<63:56>(v4838)
  t443 = extract<55:48>(v4838)
  t444 = extract<47:40>(v4838)
  t445 = extract<39:32>(v4838)
  t446 = extract<31:24>(v4837)
  t447 = extract<23:16>(v4837)
  t448 = extract<15:8>(v4837)
  t449 = extract<31:0>(v4873)
  t450 = extract<63:56>(v4912)
  t451 = extract<55:48>(v4912)
  t452 = extract<47:40>(v4912)
  t453 = extract<39:32>(v4912)
  t454 = extract<31:24>(v4912)
  t455 = extract<23:16>(v4912)
  t456 = extract<15:8>(v4912)
  t457 = extract<63:56>(v4970)
  t458 = extract<55:48>(v4970)
  t459 = extract<47:40>(v4970)
  t460 = extract<39:32>(v4970)
  t461 = extract<31:24>(v4970)
  t462 = extract<23:16>(v4970)
  t463 = extract<15:8>(v4970)
  t464 = extract<63:56>(v5226)
  t465 = extract<55:48>(v5226)
  t466 = extract<47:40>(v5226)
  t467 = extract<39:32>(v5226)
  t468 = extract<31:24>(v5226)
  t469 = extract<23:16>(v5226)
  t470 = extract<15:8>(v5226)
  t471 = extract<31:0>(v5470)
  t472 = extract<31:0>(v5553)
  t473 = (v5657 - v5664)
  t474 = extract<31:0>(v5681)
  t475 = ((v5679 == 1) ? 0x1 : 0x0)
  t476 = extract<31:0>(v5710)
  t477 = (v5758 - v5765)
  t478 = extract<31:0>(v5801)
  t479 = (v5840 - v5847)
  t480 = ((v5855 == 1) ? 0x1 : 0x0)
  t481 = extract<31:0>(v5859)
  t482 = extract<31:0>(v5782)
  t483 = (v5868 & extract<31:0>(v5859))
  t484 = extract<31:0>(v5903)
  t485 = extract<63:56>(v6021)
  t486 = extract<55:48>(v6021)
  t487 = extract<47:40>(v6021)
  t488 = extract<39:32>(v6021)
  t489 = extract<31:24>(v6021)
  t490 = extract<23:16>(v6021)
  t491 = extract<15:8>(v6021)
  t492 = extract<63:56>(v6029)
  t493 = extract<55:48>(v6029)
  t494 = extract<47:40>(v6029)
  t495 = extract<39:32>(v6029)
  t496 = extract<31:24>(v6029)
  t497 = extract<23:16>(v6029)
  t498 = extract<15:8>(v6029)
  t499 = extract<63:56>(v6156)
  t500 = extract<55:48>(v6156)
  t501 = extract<47:40>(v6156)
  t502 = extract<39:32>(v6156)
  t503 = extract<31:24>(v6156)
  t504 = extract<23:16>(v6156)
  t505 = extract<15:8>(v6156)
  t506 = extract<63:56>(v6319)
  t507 = extract<55:48>(v6319)
  t508 = extract<47:40>(v6319)
  t509 = extract<39:32>(v6319)
  t510 = extract<31:24>(v6319)
  t511 = extract<23:16>(v6319)
  t512 = extract<15:8>(v6319)
  t513 = extract<31:0>(v6636)
  t514 = (v6643 | extract<31:0>(v6629))
  t515 = (v6622 - v6615)
  t516 = ((extract<31:0>(v6636) + extract<31:0>(v6629)) + zext<?>(v6656))
  t517 = (v6622 - v6671)
  t518 = (v6662 - (v6646 + zext<?>(v6680)))
  t519 = extract<63:56>(v6760)
  t520 = extract<55:48>(v6760)
  t521 = extract<47:40>(v6760)
  t522 = extract<39:32>(v6760)
  t523 = extract<31:24>(v6760)
  t524 = extract<23:16>(v6760)
  t525 = extract<15:8>(v6760)
  t526 = extract<31:0>(v6890)
  t527 = ((((v4823 == 0) ? 0x1 : 0x0) | ((v4713 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4637 == 0) ? 0x1 : 0x0)))
  t528 = zext<?>(v6910)
  t529 = extract<63:56>(v7071)
  t530 = extract<55:48>(v7071)
  t531 = extract<47:40>(v7071)
  t532 = extract<39:32>(v7071)
  t533 = extract<31:24>(v7071)
  t534 = extract<23:16>(v7071)
  t535 = extract<15:8>(v7071)
  t536 = extract<63:56>(v7172)
  t537 = extract<55:48>(v7172)
  t538 = extract<47:40>(v7172)
  t539 = extract<39:32>(v7172)
  t540 = extract<31:24>(v7172)
  t541 = extract<23:16>(v7172)
  t542 = extract<15:8>(v7172)
  t543 = extract<63:56>(v7343)
  t544 = extract<55:48>(v7343)
  t545 = extract<47:40>(v7343)
  t546 = extract<39:32>(v7343)
  t547 = extract<31:24>(v7343)
  t548 = extract<23:16>(v7343)
  t549 = extract<15:8>(v7343)
  t550 = extract<63:56>(v7380)
  t551 = extract<55:48>(v7380)
  t552 = extract<47:40>(v7380)
  t553 = extract<39:32>(v7380)
  t554 = extract<31:24>(v7380)
  t555 = extract<23:16>(v7380)
  t556 = extract<15:8>(v7380)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f4a63b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140668bb5: mov rbp, rsp
    rbp = v2770;

    // 0x140668bbf: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140668bc7: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140668c20: mov r10, rcx
    r10 = v2883;

    // 0x140668c42: mov rax, rsi
    rax = v2792;

    // 0x140668cac: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140668cb7: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140668cc3: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140668cd8: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140668ce4: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x140668cf0: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140668d16: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140668d25: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140668d34: mov r9d, dword ptr [r12 + 0xf8]
    r9 = t1;

    // 0x140668d3c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140668d48: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140668d66: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140668d75: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x140668d7d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140668dd4: imul rcx, r10
    rcx = v3323;

    // 0x140668e90: mov rcx, rdx
    rcx = v3537;

    // 0x140668f08: mov rcx, rdi
    rcx = v3111;

    // 0x140668f3b: mov rcx, r15
    rcx = v3098;

    // 0x140668f3e: sub rcx, rbx
    rcx = t2;

    // 0x140668f41: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2883;

    // 0x140668f45: imul rcx, rsi
    rcx = v3781;

    // 0x140668f49: sub rdx, rcx
    rdx = t3;

    // 0x140668f56: add r10, rdx
    r10 = t4;

    // 0x140668f5d: mov rdx, qword ptr [r8 + rbx]
    rdx = v3166;

    // 0x140668f68: add rcx, rbx
    rcx = t5;

    // 0x140668fab: imul rax, rsi
    rax = v3902;

    // 0x140668fda: sub r12, r8
    r12 = v3971;

    // 0x140668fe7: mov r15, r13
    r15 = v3220;

    // 0x140668fea: xor r15, r9
    r15 = t6;

    // 0x140668fed: imul r15, r9
    r15 = t7;

    // 0x140668ff1: mov rdx, r15
    rdx = v3998;

    // 0x140668ff4: shr rdx, 0x3c
    rdx = t8;

    // 0x140668fff: mov r8, r15
    r8 = v3998;

    // 0x140669004: shr r8, cl
    r8 = t9;

    // 0x140669007: mov ecx, edx
    rcx = t10;

    // 0x140669009: shr r8, cl
    r8 = t11;

    // 0x140669023: mov rdx, r13
    rdx = v3220;

    // 0x140669026: xor rdx, r10
    rdx = t12;

    // 0x140669029: imul rdx, r10
    rdx = t13;

    // 0x14066902d: mov rdi, rdx
    rdi = v4070;

    // 0x140669030: shr rdi, 0x3c
    rdi = t14;

    // 0x140669034: mov r12, rdx
    r12 = v4070;

    // 0x140669039: shr r12, cl
    r12 = t15;

    // 0x14066903c: mov ecx, edi
    rcx = t16;

    // 0x14066903e: shr r12, cl
    r12 = t17;

    // 0x140669041: xor r8, r15
    r8 = t18;

    // 0x140669044: imul r8, r9
    r8 = t19;

    // 0x140669048: xor r12, rdx
    r12 = t20;

    // 0x14066904b: imul r12, r10
    r12 = t21;

    // 0x14066904f: xor r12, r8
    r12 = t22;

    // 0x14066905c: mov r9, r13
    r9 = v3220;

    // 0x14066905f: xor r9, rdi
    r9 = t23;

    // 0x140669062: imul r9, rdi
    r9 = t24;

    // 0x140669066: mov rdx, r9
    rdx = v4144;

    // 0x140669069: shr rdx, 0x3c
    rdx = t25;

    // 0x14066906d: mov r10, r9
    r10 = v4144;

    // 0x140669072: shr r10, cl
    r10 = t26;

    // 0x140669075: mov ecx, edx
    rcx = t27;

    // 0x140669077: shr r10, cl
    r10 = t28;

    // 0x140669084: add r15, r12
    r15 = t29;

    // 0x140669087: xor r10, r9
    r10 = t30;

    // 0x14066908a: imul r10, rdi
    r10 = t31;

    // 0x14066908e: xor r10, r8
    r10 = t32;

    // 0x14066909b: mov r9, r13
    r9 = v3220;

    // 0x14066909e: xor r9, rdi
    r9 = t33;

    // 0x1406690a1: imul r9, rdi
    r9 = t34;

    // 0x1406690a5: mov rdx, r9
    rdx = v4217;

    // 0x1406690a8: shr rdx, 0x3c
    rdx = t35;

    // 0x1406690ac: mov r12, r9
    r12 = v4217;

    // 0x1406690b1: shr r12, cl
    r12 = t36;

    // 0x1406690b4: mov ecx, edx
    rcx = t37;

    // 0x1406690b6: shr r12, cl
    r12 = t38;

    // 0x1406690c3: xor rcx, r10
    rcx = t39;

    // 0x1406690c6: xor r12, r9
    r12 = t40;

    // 0x1406690c9: imul r12, rdi
    r12 = t41;

    // 0x1406690cd: xor r12, r8
    r12 = t42;

    // 0x1406690da: xor rdx, r12
    rdx = t43;

    // 0x1406690e1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3932;

    // 0x1406690f1: add rsi, qword ptr [rbp - 0x48]
    rsi = v3842;

    // 0x1406690fc: or rdx, rcx
    rdx = t44;

    // 0x1406690ff: sete r10b
    r10 = t45;

    // 0x14066910d: mov r9, r13
    r9 = v3220;

    // 0x140669110: xor r9, rdi
    r9 = t46;

    // 0x140669113: imul r9, rdi
    r9 = t47;

    // 0x140669117: mov rdx, r9
    rdx = v4365;

    // 0x14066911a: shr rdx, 0x3c
    rdx = t48;

    // 0x14066911e: mov r12, r9
    r12 = v4365;

    // 0x140669123: shr r12, cl
    r12 = t49;

    // 0x140669126: mov ecx, edx
    rcx = t50;

    // 0x140669128: shr r12, cl
    r12 = t51;

    // 0x14066912b: xor r12, r9
    r12 = t52;

    // 0x14066912e: imul r12, rdi
    r12 = t53;

    // 0x140669132: xor r12, r8
    r12 = t54;

    // 0x140669147: sete al
    rax = t55;

    // 0x14066914a: and eax, r10d
    rax = t56;

    // 0x14066914d: mov rsi, rax
    rsi = v4432;

    // 0x14066915e: mov r9, r13
    r9 = v3220;

    // 0x140669161: xor r9, rdi
    r9 = t57;

    // 0x140669164: imul r9, rdi
    r9 = t58;

    // 0x140669168: mov rdx, r9
    rdx = v4463;

    // 0x14066916b: shr rdx, 0x3c
    rdx = t59;

    // 0x140669176: mov r8, r9
    r8 = v4463;

    // 0x14066917b: shr r8, cl
    r8 = t60;

    // 0x14066917e: mov ecx, edx
    rcx = t61;

    // 0x140669180: shr r8, cl
    r8 = t62;

    // 0x140669183: xor r8, r9
    r8 = t63;

    // 0x140669186: imul r8, rdi
    r8 = t64;

    // 0x140669194: mov r10, r13
    r10 = v3220;

    // 0x140669197: xor r10, rdi
    r10 = t65;

    // 0x14066919a: imul r10, rdi
    r10 = t66;

    // 0x14066919e: mov rdx, r10
    rdx = v4536;

    // 0x1406691a1: shr rdx, 0x3c
    rdx = t67;

    // 0x1406691a5: mov r9, r10
    r9 = v4536;

    // 0x1406691aa: shr r9, cl
    r9 = t68;

    // 0x1406691ad: mov ecx, edx
    rcx = t69;

    // 0x1406691af: shr r9, cl
    r9 = t70;

    // 0x1406691b2: xor r9, r10
    r9 = t71;

    // 0x1406691b5: imul r9, rdi
    r9 = t72;

    // 0x1406691b9: imul r15, rsi
    r15 = t73;

    // 0x1406691d8: sub r10, r15
    r10 = t74;

    // 0x1406691db: imul r10, rcx
    r10 = v4611;

    // 0x1406691df: xor r9, r8
    r9 = t75;

    // 0x1406691ec: xor r12, r9
    r12 = t76;

    // 0x1406691fd: mov rdx, r13
    rdx = v3220;

    // 0x140669200: xor rdx, rsi
    rdx = t77;

    // 0x140669203: imul rdx, rsi
    rdx = t78;

    // 0x140669207: mov rdi, rdx
    rdi = v4654;

    // 0x14066920a: shr rdi, 0x3c
    rdi = t79;

    // 0x14066920e: mov r9, rdx
    r9 = v4654;

    // 0x140669213: shr r9, cl
    r9 = t80;

    // 0x140669216: mov ecx, edi
    rcx = t81;

    // 0x140669218: shr r9, cl
    r9 = t82;

    // 0x14066921b: xor r9, rdx
    r9 = t83;

    // 0x14066921e: imul r9, rsi
    r9 = t84;

    // 0x140669222: xor r9, r8
    r9 = t85;

    // 0x14066922f: xor rcx, r9
    rcx = t86;

    // 0x140669236: or rcx, r12
    rcx = t87;

    // 0x140669239: sete sil
    rsi = t88;

    // 0x140669247: mov r9, r13
    r9 = v3220;

    // 0x14066924a: xor r9, rdi
    r9 = t89;

    // 0x14066924d: imul r9, rdi
    r9 = t90;

    // 0x140669251: mov rdx, r9
    rdx = v4739;

    // 0x140669254: shr rdx, 0x3c
    rdx = t91;

    // 0x140669258: mov r12, r9
    r12 = v4739;

    // 0x14066925d: shr r12, cl
    r12 = t92;

    // 0x140669260: mov ecx, edx
    rcx = t93;

    // 0x140669262: shr r12, cl
    r12 = t94;

    // 0x140669265: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4300;

    // 0x140669269: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4319;

    // 0x140669271: xor r12, r9
    r12 = t95;

    // 0x140669274: imul r12, rdi
    r12 = t96;

    // 0x14066927b: and dil, sil
    rdi = t97;

    // 0x14066927e: xor r12, r8
    r12 = t98;

    // 0x140669293: sete dl
    rdx = t99;

    // 0x140669296: movzx ecx, dil
    rcx = t100;

    // 0x14066929e: and edx, ecx
    rdx = t101;

    // 0x1406692a0: mov r9, rdx
    r9 = v4838;

    // 0x1406692b1: xor r13, rsi
    r13 = t102;

    // 0x1406692b4: imul r13, rsi
    r13 = t103;

    // 0x1406692b8: mov rdx, r13
    rdx = v4867;

    // 0x1406692bb: shr rdx, 0x3c
    rdx = t104;

    // 0x1406692bf: mov rdi, r13
    rdi = v4867;

    // 0x1406692c4: shr rdi, cl
    rdi = t105;

    // 0x1406692c7: mov ecx, edx
    rcx = t106;

    // 0x1406692c9: shr rdi, cl
    rdi = t107;

    // 0x1406692cc: xor rdi, r13
    rdi = t108;

    // 0x1406692cf: imul rdi, rsi
    rdi = t109;

    // 0x1406692d3: xor rdi, r8
    rdi = t110;

    // 0x1406692dd: add r10, r15
    r10 = t111;

    // 0x1406692e0: mov rax, rdi
    rax = v4912;

    // 0x1406692e3: sub rax, r10
    rax = t112;

    // 0x1406692f0: add rcx, rax
    rcx = t113;

    // 0x1406692f3: imul rcx, r9
    rcx = t114;

    // 0x1406692f7: add rcx, r10
    rcx = t115;

    // 0x1406692fa: mov r15, rcx
    r15 = v4962;

    // 0x140669307: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3842;

    // 0x14066930b: mov r9, rsi
    r9 = v4974;

    // 0x14066930e: xor r9, rdi
    r9 = v4972;

    // 0x140669315: mov rdx, r9
    rdx = v4985;

    // 0x140669323: mov r8, r9
    r8 = v4985;

    // 0x14066932d: shr r8, cl
    r8 = v5019;

    // 0x140669341: mov r10, rsi
    r10 = v4974;

    // 0x140669344: xor r10, r9
    r10 = v5046;

    // 0x14066934b: mov rdx, r10
    rdx = v5057;

    // 0x140669352: mov rdi, r10
    rdi = v5057;

    // 0x140669380: mov r9, rsi
    r9 = v4974;

    // 0x140669383: xor r9, r8
    r9 = v5117;

    // 0x14066938a: mov rdx, r9
    rdx = v5128;

    // 0x140669391: mov rbx, r9
    rbx = v5128;

    // 0x1406693b8: mov r11, qword ptr [rbp - 0x18]
    r11 = v2883;

    // 0x1406693c9: sub r8, r15
    r8 = t116;

    // 0x1406693d3: imul r8, rdx
    r8 = v5201;

    // 0x1406693d7: mov r12, r8
    r12 = v5222;

    // 0x1406693eb: mov r9, rsi
    r9 = v4974;

    // 0x1406693ee: xor r9, r8
    r9 = v5237;

    // 0x1406693f5: mov rdx, r9
    rdx = v5248;

    // 0x1406693fc: mov rbx, r9
    rbx = v5248;

    // 0x140669428: mov r11, rdx
    r11 = v5323;

    // 0x140669435: mov rbx, rsi
    rbx = v4974;

    // 0x140669438: xor rbx, r9
    rbx = v5327;

    // 0x14066943f: mov rdx, rbx
    rdx = v5338;

    // 0x140669446: mov r8, rbx
    r8 = v5338;

    // 0x14066945a: mov rsi, r11
    rsi = v5373;

    // 0x14066946b: mov rbx, r15
    rbx = v4970;

    // 0x140669475: sub r8, r15
    r8 = t117;

    // 0x140669478: sub r8, r12
    r8 = t118;

    // 0x14066948c: mov r11, qword ptr [rbp - 0x30]
    r11 = v3098;

    // 0x140669490: mov r10, r11
    r10 = v5453;

    // 0x140669493: xor r10, r9
    r10 = t119;

    // 0x140669496: imul r10, r9
    r10 = t120;

    // 0x14066949a: mov rdx, r10
    rdx = v5464;

    // 0x14066949d: shr rdx, 0x3c
    rdx = t121;

    // 0x1406694a8: mov rdi, r10
    rdi = v5464;

    // 0x1406694ad: shr rdi, cl
    rdi = t122;

    // 0x1406694b0: mov ecx, edx
    rcx = t123;

    // 0x1406694b2: shr rdi, cl
    rdi = t124;

    // 0x1406694bf: add r15, r8
    r15 = t125;

    // 0x1406694c2: xor rdi, r10
    rdi = t126;

    // 0x1406694c5: imul rdi, r9
    rdi = t127;

    // 0x1406694d3: mov r10, r11
    r10 = v5453;

    // 0x1406694d6: xor r10, r8
    r10 = t128;

    // 0x1406694d9: imul r10, r8
    r10 = t129;

    // 0x1406694dd: mov rdx, r10
    rdx = v5547;

    // 0x1406694e0: shr rdx, 0x3c
    rdx = t130;

    // 0x1406694e4: mov r9, r10
    r9 = v5547;

    // 0x1406694e9: shr r9, cl
    r9 = t131;

    // 0x1406694ec: mov ecx, edx
    rcx = t132;

    // 0x1406694ee: shr r9, cl
    r9 = t133;

    // 0x1406694f1: xor r9, r10
    r9 = t134;

    // 0x1406694f4: imul r9, r8
    r9 = t135;

    // 0x140669508: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2915;

    // 0x14066950f: lea r8, [r12 + r15]
    r8 = v5226;

    // 0x140669513: add r8, rbx
    r8 = t136;

    // 0x140669520: sub r10, r8
    r10 = t137;

    // 0x14066952e: xor rdi, r9
    rdi = t138;

    // 0x140669540: sete dl
    rdx = t139;

    // 0x140669543: mov r13d, edx
    r13 = t140;

    // 0x140669553: mov rbx, r11
    rbx = v5453;

    // 0x140669556: xor rbx, rdi
    rbx = t141;

    // 0x140669559: imul rbx, rdi
    rbx = t142;

    // 0x14066955d: mov rdx, rbx
    rdx = v5704;

    // 0x140669560: shr rdx, 0x3c
    rdx = t143;

    // 0x140669564: mov r12, rbx
    r12 = v5704;

    // 0x140669569: shr r12, cl
    r12 = t144;

    // 0x14066956c: mov ecx, edx
    rcx = t145;

    // 0x14066956e: shr r12, cl
    r12 = t146;

    // 0x140669571: xor r12, rbx
    r12 = t147;

    // 0x140669574: imul r12, rdi
    r12 = t148;

    // 0x14066957d: xor r12, r9
    r12 = t149;

    // 0x14066958f: sete dil
    rdi = t150;

    // 0x14066959d: mov rdx, r11
    rdx = v5453;

    // 0x1406695a0: xor rdx, rsi
    rdx = t151;

    // 0x1406695a3: imul rdx, rsi
    rdx = t152;

    // 0x1406695a7: mov r12, rdx
    r12 = v5795;

    // 0x1406695aa: shr r12, 0x3c
    r12 = t153;

    // 0x1406695ae: mov r13, rdx
    r13 = v5795;

    // 0x1406695b3: shr r13, cl
    r13 = t154;

    // 0x1406695b6: mov ecx, r12d
    rcx = t155;

    // 0x1406695b9: shr r13, cl
    r13 = t156;

    // 0x1406695bc: xor r13, rdx
    r13 = t157;

    // 0x1406695bf: imul r13, rsi
    r13 = t158;

    // 0x1406695c3: xor r13, r9
    r13 = t159;

    // 0x1406695d8: sete dl
    rdx = t160;

    // 0x1406695de: mov ecx, edi
    rcx = t161;

    // 0x1406695e0: and ecx, edx
    rcx = t162;

    // 0x1406695e4: mov r12, rcx
    r12 = v5879;

    // 0x1406695f1: xor r11, rsi
    r11 = t163;

    // 0x1406695f4: imul r11, rsi
    r11 = t164;

    // 0x1406695f8: mov rdx, r11
    rdx = v5897;

    // 0x1406695fb: shr rdx, 0x3c
    rdx = t165;

    // 0x1406695ff: mov rbx, r11
    rbx = v5897;

    // 0x140669604: shr rbx, cl
    rbx = t166;

    // 0x140669607: mov ecx, edx
    rcx = t167;

    // 0x140669609: shr rbx, cl
    rbx = t168;

    // 0x14066960c: xor rbx, r11
    rbx = t169;

    // 0x14066960f: imul rbx, rsi
    rbx = t170;

    // 0x140669613: xor rbx, r9
    rbx = t171;

    // 0x140669616: sub rbx, qword ptr [rbp - 0x90]
    rbx = t172;

    // 0x14066961d: sub rbx, qword ptr [rbp - 0x98]
    rbx = t173;

    // 0x140669624: sub rbx, r15
    rbx = v5957;

    // 0x140669627: sub rbx, r10
    rbx = v5965;

    // 0x140669634: add rcx, rbx
    rcx = t174;

    // 0x140669637: add r8, qword ptr [rbp - 0x88]
    r8 = t175;

    // 0x14066963e: add r8, r10
    r8 = v5991;

    // 0x14066964b: add rax, r8
    rax = t176;

    // 0x140669652: add rax, rcx
    rax = v6009;

    // 0x140669655: mov r9, rax
    r9 = v6021;

    // 0x14066966c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3046;

    // 0x140669673: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3168;

    // 0x140669677: sub rdx, rax
    rdx = t177;

    // 0x14066967a: mov r15, qword ptr [rbp - 0x18]
    r15 = v5373;

    // 0x14066967e: or r15, qword ptr [rbp - 0x20]
    r15 = v5209;

    // 0x140669688: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3817;

    // 0x14066968f: mov rsi, r13
    rsi = v6089;

    // 0x140669692: shr rsi, cl
    rsi = t178;

    // 0x140669695: mov rcx, rdx
    rcx = v6057;

    // 0x140669698: imul rcx, r15
    rcx = v6100;

    // 0x14066969c: sub rsi, rax
    rsi = t179;

    // 0x14066969f: sub rsi, rcx
    rsi = t180;

    // 0x1406696a2: mov r11, qword ptr [rbp - 0x10]
    r11 = v5640;

    // 0x1406696aa: add rsi, rcx
    rsi = v6102;

    // 0x1406696ad: add rax, rsi
    rax = t181;

    // 0x1406696b0: neg rsi
    rsi = t182;

    // 0x1406696b7: add rsi, rax
    rsi = v6136;

    // 0x1406696ba: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2673;

    // 0x1406696c5: mov r9, qword ptr [rbp - 0x28]
    r9 = v4838;

    // 0x1406696c9: mov rax, qword ptr [rbp - 0xd0]
    rax = v3059;

    // 0x1406696d0: imul r9, rax
    r9 = t183;

    // 0x1406696de: imul rcx, r9
    rcx = t184;

    // 0x1406696ec: imul rsi, r9
    rsi = t185;

    // 0x1406696f0: add rcx, rax
    rcx = t186;

    // 0x1406696f3: mov r9, rsi
    r9 = v6204;

    // 0x1406696f6: sub r9, rax
    r9 = t187;

    // 0x1406696f9: add r8, r9
    r8 = t188;

    // 0x1406696fc: mov rax, qword ptr [rbp - 0x40]
    rax = v3072;

    // 0x140669700: add r9, rax
    r9 = t189;

    // 0x140669703: imul r9, r15
    r9 = v6236;

    // 0x14066970b: sub r8, r9
    r8 = t190;

    // 0x140669718: add r10, r8
    r10 = t191;

    // 0x14066971b: add rcx, r9
    rcx = t192;

    // 0x14066971e: sub rsi, r9
    rsi = t193;

    // 0x140669725: add rcx, r10
    rcx = v6277;

    // 0x140669728: sub rsi, r10
    rsi = v6285;

    // 0x14066972b: mov r14, r12
    r14 = v5886;

    // 0x140669732: add rsi, rcx
    rsi = v6297;

    // 0x14066975d: mov rcx, r12
    rcx = v6368;

    // 0x140669760: mov rax, qword ptr [rbp - 0xf0]
    rax = v2827;

    // 0x140669767: or rcx, rax
    rcx = v6377;

    // 0x14066976a: or rcx, r14
    rcx = v6379;

    // 0x140669775: imul r9, rcx
    r9 = v6356;

    // 0x140669784: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3126;

    // 0x14066979c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3113;

    // 0x1406697b9: and dil, byte ptr [rbp - 0x50]
    rdi = t194;

    // 0x1406697d0: or rdi, r8
    rdi = v6510;

    // 0x1406697d3: imul rcx, rdi
    rcx = v6470;

    // 0x1406697d7: imul rdi, r9
    rdi = v6462;

    // 0x1406697e9: mov rsi, rbx
    rsi = v6164;

    // 0x1406697fa: mov r8, r13
    r8 = v6089;

    // 0x1406697fd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3085;

    // 0x140669804: or r8, rcx
    r8 = t195;

    // 0x140669807: lea rdi, [rcx + r13]
    rdi = t196;

    // 0x14066980b: mov r9, rdi
    r9 = v6583;

    // 0x14066980e: sub rdi, r8
    rdi = t197;

    // 0x140669811: mov rax, qword ptr [rbp - 0x110]
    rax = v3139;

    // 0x140669818: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3866;

    // 0x14066981f: sub r11, rax
    r11 = t198;

    // 0x140669822: imul r11, r15
    r11 = v6599;

    // 0x140669830: mov r10, r13
    r10 = v6089;

    // 0x140669833: and r10, r8
    r10 = t199;

    // 0x140669836: and r9, r8
    r9 = t200;

    // 0x140669839: shr rcx, 0x21
    rcx = t201;

    // 0x14066983d: shr r13, 0x21
    r13 = t202;

    // 0x140669841: mov ebx, r13d
    rbx = t203;

    // 0x140669844: or ebx, ecx
    rbx = t204;

    // 0x140669849: adc r13d, ecx
    r13 = t205;

    // 0x14066984c: and rdi, r8
    rdi = t206;

    // 0x140669852: sbb r13d, ebx
    r13 = t207;

    // 0x140669855: shl r13, 0x21
    r13 = t208;

    // 0x140669859: sub rdi, rax
    rdi = t209;

    // 0x14066985c: add rdi, r13
    rdi = t210;

    // 0x14066985f: sub rdi, r11
    rdi = t211;

    // 0x140669862: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5640;

    // 0x14066986a: add rdi, r11
    rdi = v6607;

    // 0x14066986d: add rax, rdi
    rax = t212;

    // 0x140669870: neg rdi
    rdi = t213;

    // 0x140669877: add rdi, rax
    rdi = v6740;

    // 0x14066988b: imul r9, qword ptr [rbp - 0x78]
    r9 = t214;

    // 0x14066989a: add rdi, r9
    rdi = t215;

    // 0x14066989d: imul rdi, qword ptr [rbp - 0x70]
    rdi = v6787;

    // 0x1406698a2: sub r9, rdi
    r9 = t216;

    // 0x1406698af: add r11, r9
    r11 = t217;

    // 0x1406698b2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4838;

    // 0x1406698b6: imul r11, rsi
    r11 = t218;

    // 0x1406698ba: sub r9, r11
    r9 = t219;

    // 0x1406698c7: add r8, r9
    r8 = t220;

    // 0x1406698ca: mov rax, qword ptr [rbp - 0x20]
    rax = v5209;

    // 0x1406698ce: imul r8, rax
    r8 = v6833;

    // 0x1406698d7: or r12, rcx
    r12 = v6726;

    // 0x1406698de: or r12, r10
    r12 = v6863;

    // 0x1406698e4: or bl, byte ptr [rbp - 4]
    rbx = t221;

    // 0x1406698e7: mov al, byte ptr [rbp - 2]
    rax = t222;

    // 0x1406698ea: or al, byte ptr [rbp - 3]
    rax = t223;

    // 0x1406698ed: or al, bl
    rax = t224;

    // 0x1406698ef: mov ecx, eax
    rcx = t225;

    // 0x1406698ff: mov rax, qword ptr [rbp - 0x138]
    rax = v3152;

    // 0x14066990a: movzx r10d, cl
    r10 = t226;

    // 0x14066990e: mov r15, r10
    r15 = v6912;

    // 0x140669911: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5373;

    // 0x140669915: or r15, rdx
    r15 = v6914;

    // 0x140669926: mov rcx, r15
    rcx = v6925;

    // 0x14066992d: add rcx, r14
    rcx = v6906;

    // 0x140669938: add r14, qword ptr [rbp - 0x118]
    r14 = v3166;

    // 0x140669947: add r14, r15
    r14 = v6951;

    // 0x14066994a: add rax, r15
    rax = v6959;

    // 0x14066994d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5640;

    // 0x140669955: add rcx, r14
    rcx = v6985;

    // 0x140669958: sub rax, r14
    rax = v6975;

    // 0x14066995b: mov r13, qword ptr [rbp - 0x58]
    r13 = v6313;

    // 0x140669963: add rax, rcx
    rax = v6989;

    // 0x140669966: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x140669971: or r12, r13
    r12 = v6865;

    // 0x140669974: mov rbx, rsi
    rbx = v6817;

    // 0x140669977: or r12, rsi
    r12 = t227;

    // 0x14066997a: or r12, rdx
    r12 = v7041;

    // 0x140669987: imul rax, r12
    rax = t228;

    // 0x140669995: add rsi, rax
    rsi = t229;

    // 0x140669998: imul rsi, qword ptr [rbp - 0x140]
    rsi = t230;

    // 0x1406699a7: or r10, r15
    r10 = v6912;

    // 0x1406699aa: or r10, r13
    r10 = v7086;

    // 0x1406699ad: or r10, rdx
    r10 = v7093;

    // 0x1406699ba: imul rax, r10
    rax = t231;

    // 0x1406699c8: add rsi, rax
    rsi = t232;

    // 0x1406699da: mov r15, qword ptr [rbp - 0x150]
    r15 = v3207;

    // 0x1406699e1: mov rax, r15
    rax = v7138;

    // 0x1406699e4: sub rax, qword ptr [rbp - 0x80]
    rax = t233;

    // 0x1406699e8: sub rax, qword ptr [rbp - 0x128]
    rax = t234;

    // 0x1406699f9: add rsi, rax
    rsi = t235;

    // 0x1406699fc: imul rsi, qword ptr [rbp - 0x40]
    rsi = v7160;

    // 0x140669a01: add rsi, qword ptr [rbp - 0x130]
    rsi = t236;

    // 0x140669a0f: mov r12, r14
    r12 = v7019;

    // 0x140669a1c: mov r14, qword ptr [rbp - 0x88]
    r14 = v3033;

    // 0x140669a26: imul rcx, qword ptr [rbp - 0x70]
    rcx = v7197;

    // 0x140669a2b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4912;

    // 0x140669a32: sub rdx, rcx
    rdx = t237;

    // 0x140669a3f: add rax, rdx
    rax = t238;

    // 0x140669a42: mov rsi, rbx
    rsi = v7039;

    // 0x140669a45: imul rax, rbx
    rax = t239;

    // 0x140669a49: mov r13, qword ptr [rbp - 0x158]
    r13 = v3222;

    // 0x140669a50: imul rsi, r13
    rsi = t240;

    // 0x140669a5e: imul r10, rsi
    r10 = t241;

    // 0x140669a6c: imul rbx, rsi
    rbx = t242;

    // 0x140669a70: add r10, r13
    r10 = t243;

    // 0x140669a73: mov rsi, rbx
    rsi = v7249;

    // 0x140669a76: sub rsi, r13
    rsi = t244;

    // 0x140669a79: add r15, rsi
    r15 = t245;

    // 0x140669a7c: imul r15, qword ptr [rbp - 0x38]
    r15 = v7271;

    // 0x140669a81: add rsi, qword ptr [rbp - 0x48]
    rsi = v7263;

    // 0x140669a85: add r10, r15
    r10 = t246;

    // 0x140669a88: sub rsi, r15
    rsi = t247;

    // 0x140669a8b: sub rbx, r15
    rbx = t248;

    // 0x140669a8e: mov r13, qword ptr [rbp - 0x10]
    r13 = v5640;

    // 0x140669a96: add r10, rsi
    r10 = v7291;

    // 0x140669a99: sub rbx, rsi
    rbx = v7307;

    // 0x140669a9c: mov r15, qword ptr [rbp - 0x58]
    r15 = v6313;

    // 0x140669aa4: add rbx, r10
    rbx = v7321;

    // 0x140669abf: add rdx, rax
    rdx = t249;

    // 0x140669ae9: imul rcx, qword ptr [rbp - 0x78]
    rcx = t250;

    // 0x140669aee: sub r9, r8
    r9 = t251;

    // 0x140669afb: add rax, r9
    rax = t252;

    // 0x140669b03: sub r9, rax
    r9 = v7426;

    // 0x140669b10: add rdx, r9
    rdx = t253;

    // 0x140669b17: sub r9, rdx
    r9 = v7448;

    // 0x140669b24: add rsi, r9
    rsi = t254;

    // 0x140669b2b: add rcx, qword ptr [rbp - 0x120]
    rcx = t255;

    // 0x140669b32: add rcx, rdi
    rcx = t256;

    // 0x140669b35: add rcx, r11
    rcx = t257;

    // 0x140669b38: add rcx, r8
    rcx = t258;

    // 0x140669b3b: add rcx, rax
    rcx = v7516;

    // 0x140669b3e: add rcx, rdx
    rcx = v7524;

    // 0x140669b41: add rcx, rsi
    rcx = v7532;

    // 0x140669b4e: add rax, rcx
    rax = t259;

    // 0x140669b51: add rax, qword ptr [rbp - 0x30]
    rax = t260;

    // 0x140669b5c: pop rbp
    rbp = v2057;

    // 0x140441177: mov rsp, r12
    rsp = v7191;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6156;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6319;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6419;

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
    r9 = v6760;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7011;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7071;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7123;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7172;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7343;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140441187: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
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
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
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
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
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
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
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
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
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
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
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

    // 0x14049aa90: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f4a64c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f4a65d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140668bb4: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140668bd9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1d442aa021b3e02b;

    // 0x140668bdc: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140668bec: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdfd2a4d85121980b;

    // 0x140668bf2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2827;

    // 0x140668c05: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1d442aa021b3e02c;

    // 0x140668c0b: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x140668c1a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4f0aabb634b4bb4;

    // 0x140668c23: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2883;

    // 0x140668c34: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdfd2a4d85121980c;

    // 0x140668c76: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xc3;
    *(uint8_t*)0x7fff001fed4e = 0xc8;
    *(uint8_t*)0x7fff001fed4d = 0x8;
    *(uint8_t*)0x7fff001fed4c = 0x26;
    *(uint8_t*)0x7fff001fed4b = 0xed;
    *(uint8_t*)0x7fff001fed4a = 0xf;
    *(uint8_t*)0x7fff001fed49 = 0x9;
    *(uint64_t*)0x7fff001fed48 = v2962;

    // 0x140668c8c: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x31;
    *(uint8_t*)0x7fff001fed3e = 0x7c;
    *(uint8_t*)0x7fff001fed3d = 0x1b;
    *(uint8_t*)0x7fff001fed3c = 0x17;
    *(uint8_t*)0x7fff001fed3b = 0x37;
    *(uint8_t*)0x7fff001fed3a = 0xe6;
    *(uint8_t*)0x7fff001fed39 = 0xbf;
    *(uint64_t*)0x7fff001fed38 = v2989;

    // 0x140668c97: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3008;

    // 0x140668cb0: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x24;
    *(uint8_t*)0x7fff001fedae = 0x49;
    *(uint8_t*)0x7fff001fedad = 0x4f;
    *(uint8_t*)0x7fff001fedac = 0xf6;
    *(uint8_t*)0x7fff001fedab = 0x51;
    *(uint8_t*)0x7fff001fedaa = 0xaa;
    *(uint8_t*)0x7fff001feda9 = 0x90;
    *(uint64_t*)0x7fff001feda8 = v3033;

    // 0x140668cbc: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t345;
    *(uint8_t*)0x7fff001fed6e = t346;
    *(uint8_t*)0x7fff001fed6d = t347;
    *(uint8_t*)0x7fff001fed6c = t348;
    *(uint8_t*)0x7fff001fed6b = t349;
    *(uint8_t*)0x7fff001fed6a = t350;
    *(uint8_t*)0x7fff001fed69 = t351;
    *(uint64_t*)0x7fff001fed68 = v3046;

    // 0x140668cc8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t352;
    *(uint8_t*)0x7fff001fed66 = t353;
    *(uint8_t*)0x7fff001fed65 = t354;
    *(uint8_t*)0x7fff001fed64 = t355;
    *(uint8_t*)0x7fff001fed63 = t356;
    *(uint8_t*)0x7fff001fed62 = t357;
    *(uint8_t*)0x7fff001fed61 = t358;
    *(uint64_t*)0x7fff001fed60 = v3059;

    // 0x140668cd4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3072;

    // 0x140668cdd: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t359;
    *(uint8_t*)0x7fff001fed2e = t360;
    *(uint8_t*)0x7fff001fed2d = t361;
    *(uint8_t*)0x7fff001fed2c = t362;
    *(uint8_t*)0x7fff001fed2b = t363;
    *(uint8_t*)0x7fff001fed2a = t364;
    *(uint8_t*)0x7fff001fed29 = t365;
    *(uint64_t*)0x7fff001fed28 = v3085;

    // 0x140668cec: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t366;
    *(uint8_t*)0x7fff001fee06 = t367;
    *(uint8_t*)0x7fff001fee05 = t368;
    *(uint8_t*)0x7fff001fee04 = t369;
    *(uint8_t*)0x7fff001fee03 = t370;
    *(uint8_t*)0x7fff001fee02 = t371;
    *(uint8_t*)0x7fff001fee01 = t372;
    *(uint64_t*)0x7fff001fee00 = v3098;

    // 0x140668d00: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3113;

    // 0x140668d0f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3126;

    // 0x140668d1e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t373;
    *(uint8_t*)0x7fff001fed26 = t374;
    *(uint8_t*)0x7fff001fed25 = t375;
    *(uint8_t*)0x7fff001fed24 = t376;
    *(uint8_t*)0x7fff001fed23 = t377;
    *(uint8_t*)0x7fff001fed22 = t378;
    *(uint8_t*)0x7fff001fed21 = t379;
    *(uint64_t*)0x7fff001fed20 = v3139;

    // 0x140668d2d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3152;

    // 0x140668d34: mov r9d, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t380;

    // 0x140668d44: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t381;
    *(uint8_t*)0x7fff001fedfe = t382;
    *(uint8_t*)0x7fff001fedfd = t383;
    *(uint8_t*)0x7fff001fedfc = t384;
    *(uint8_t*)0x7fff001fedfb = t385;
    *(uint8_t*)0x7fff001fedfa = t386;
    *(uint8_t*)0x7fff001fedf9 = t387;
    *(uint64_t*)0x7fff001fedf8 = v3168;

    // 0x140668d50: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t388;
    *(uint8_t*)0x7fff001fecf6 = t389;
    *(uint8_t*)0x7fff001fecf5 = t390;
    *(uint8_t*)0x7fff001fecf4 = t391;
    *(uint8_t*)0x7fff001fecf3 = t392;
    *(uint8_t*)0x7fff001fecf2 = t393;
    *(uint8_t*)0x7fff001fecf1 = t394;
    *(uint64_t*)0x7fff001fecf0 = v3181;

    // 0x140668d5f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3194;

    // 0x140668d6e: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t395;
    *(uint8_t*)0x7fff001fece6 = t396;
    *(uint8_t*)0x7fff001fece5 = t397;
    *(uint8_t*)0x7fff001fece4 = t398;
    *(uint8_t*)0x7fff001fece3 = t399;
    *(uint8_t*)0x7fff001fece2 = t400;
    *(uint8_t*)0x7fff001fece1 = t401;
    *(uint64_t*)0x7fff001fece0 = v3207;

    // 0x140668d85: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t402;
    *(uint8_t*)0x7fff001fecde = t403;
    *(uint8_t*)0x7fff001fecdd = t404;
    *(uint8_t*)0x7fff001fecdc = t405;
    *(uint8_t*)0x7fff001fecdb = t406;
    *(uint8_t*)0x7fff001fecda = t407;
    *(uint8_t*)0x7fff001fecd9 = t408;
    *(uint64_t*)0x7fff001fecd8 = v3222;

    // 0x140668e29: mov dword ptr [r8 + rcx], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x13;
    *(uint32_t*)0x7fff001ff020 = 0x13;

    // 0x140668e5d: mov word ptr [rdx + rbx], cx
    *(uint16_t*)0x7fff001fecc0 = 0x4080;

    // 0x140668e6e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x55;
    *(uint8_t*)0x7fff001fed0e = 0x31;
    *(uint8_t*)0x7fff001fed0d = 0xc5;
    *(uint8_t*)0x7fff001fed0c = 0x4c;
    *(uint8_t*)0x7fff001fed0b = 0xb9;
    *(uint8_t*)0x7fff001fed0a = 0x13;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v3498;

    // 0x140668e7f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x140668e89: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x50;
    *(uint8_t*)0x7fff001fed06 = 0x80;
    *(uint8_t*)0x7fff001fed05 = 0x24;
    *(uint8_t*)0x7fff001fed04 = 0xe5;
    *(uint8_t*)0x7fff001fed03 = 0xd7;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0x32;
    *(uint64_t*)0x7fff001fed00 = v3537;

    // 0x140668e9a: movdqu xmmword ptr [rcx + rbx], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x317c1b1737e6bf80;

    // 0x140668ec0: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t409;
    *(uint8_t*)0x7fff001fed1e = t410;
    *(uint8_t*)0x7fff001fed1d = t411;
    *(uint8_t*)0x7fff001fed1c = t412;
    *(uint8_t*)0x7fff001fed1b = t307;
    *(uint8_t*)0x7fff001fed1a = t308;
    *(uint8_t*)0x7fff001fed19 = t309;
    *(uint64_t*)0x7fff001fed18 = v3166;

    // 0x140668ec7: mov qword ptr [rdx + rbx], r9
    *(uint8_t*)0x7fff001fecc7 = t409;
    *(uint8_t*)0x7fff001fecc6 = t410;
    *(uint8_t*)0x7fff001fecc5 = t411;
    *(uint8_t*)0x7fff001fecc4 = t412;
    *(uint8_t*)0x7fff001fecc3 = t307;
    *(uint8_t*)0x7fff001fecc2 = t308;
    *(uint8_t*)0x7fff001fecc1 = t309;
    *(uint64_t*)0x7fff001fecc0 = v3166;

    // 0x140668ed8: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x73;
    *(uint8_t*)0x7fff001fed86 = 0xc4;
    *(uint8_t*)0x7fff001fed85 = 0x91;
    *(uint8_t*)0x7fff001fed84 = 0xdb;
    *(uint8_t*)0x7fff001fed83 = 0x31;
    *(uint8_t*)0x7fff001fed82 = 0xe0;
    *(uint8_t*)0x7fff001fed81 = 0x75;
    *(uint64_t*)0x7fff001fed80 = v3644;

    // 0x140668eef: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x51;
    *(uint8_t*)0x7fff001fed7e = 0x7d;
    *(uint8_t*)0x7fff001fed7d = 0x9c;
    *(uint8_t*)0x7fff001fed7c = 0xe7;
    *(uint8_t*)0x7fff001fed7b = 0xc8;
    *(uint8_t*)0x7fff001fed7a = 0x39;
    *(uint8_t*)0x7fff001fed79 = 0x30;
    *(uint64_t*)0x7fff001fed78 = v3672;

    // 0x140668efd: mov qword ptr [rcx + rbx], r9
    *(uint8_t*)0x7fff001fecc7 = t409;
    *(uint8_t*)0x7fff001fecc6 = t410;
    *(uint8_t*)0x7fff001fecc5 = t411;
    *(uint8_t*)0x7fff001fecc4 = t412;
    *(uint8_t*)0x7fff001fecc3 = t307;
    *(uint8_t*)0x7fff001fecc2 = t308;
    *(uint8_t*)0x7fff001fecc1 = t309;
    *(uint64_t*)0x7fff001fecc0 = v3166;

    // 0x140668f01: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3111;

    // 0x140668f61: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t413;
    *(uint8_t*)0x7fff001fed96 = t414;
    *(uint8_t*)0x7fff001fed95 = t415;
    *(uint8_t*)0x7fff001fed94 = t416;
    *(uint8_t*)0x7fff001fed93 = t307;
    *(uint8_t*)0x7fff001fed92 = t308;
    *(uint8_t*)0x7fff001fed91 = t309;
    *(uint64_t*)0x7fff001fed90 = v3817;

    // 0x140668f73: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3842;

    // 0x140668f91: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3866;

    // 0x140668fc2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3932;

    // 0x140668fc6: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x140669007: mov ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x14066903c: mov ecx, edi
    *(bytes<0>*)<sym> = t418;

    // 0x140669075: mov ecx, edx
    *(bytes<0>*)<sym> = t419;

    // 0x1406690b4: mov ecx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x1406690dd: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2915;

    // 0x1406690e9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4300;

    // 0x1406690f5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4319;

    // 0x140669126: mov ecx, edx
    *(bytes<0>*)<sym> = t421;

    // 0x14066913f: cmp r12, rax
    *(bytes<0>*)<sym> = t422;

    // 0x14066914a: and eax, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x140669150: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t424;
    *(uint8_t*)0x7fff001fedbe = t425;
    *(uint8_t*)0x7fff001fedbd = t426;
    *(uint8_t*)0x7fff001fedbc = t427;
    *(uint8_t*)0x7fff001fedbb = t428;
    *(uint8_t*)0x7fff001fedba = t429;
    *(uint8_t*)0x7fff001fedb9 = t430;
    *(uint64_t*)0x7fff001fedb8 = v4432;

    // 0x14066917e: mov ecx, edx
    *(bytes<0>*)<sym> = t431;

    // 0x1406691ad: mov ecx, edx
    *(bytes<0>*)<sym> = t432;

    // 0x1406691ca: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4596;

    // 0x1406691ef: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t433;
    *(uint8_t*)0x7fff001fee2c = t433;

    // 0x140669216: mov ecx, edi
    *(bytes<0>*)<sym> = t434;

    // 0x140669232: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t435;
    *(uint8_t*)0x7fff001fee2d = t435;

    // 0x140669260: mov ecx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x14066926d: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4775;

    // 0x14066928b: cmp r12, rcx
    *(bytes<0>*)<sym> = t437;

    // 0x140669296: movzx ecx, dil
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x14066929a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t440;
    *(uint8_t*)0x7fff001fee2e = t440;

    // 0x14066929e: and edx, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x1406692a3: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t442;
    *(uint8_t*)0x7fff001fee0e = t443;
    *(uint8_t*)0x7fff001fee0d = t444;
    *(uint8_t*)0x7fff001fee0c = t445;
    *(uint8_t*)0x7fff001fee0b = t446;
    *(uint8_t*)0x7fff001fee0a = t447;
    *(uint8_t*)0x7fff001fee09 = t448;
    *(uint64_t*)0x7fff001fee08 = v4838;

    // 0x1406692c7: mov ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x1406692d6: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t450;
    *(uint8_t*)0x7fff001fed8e = t451;
    *(uint8_t*)0x7fff001fed8d = t452;
    *(uint8_t*)0x7fff001fed8c = t453;
    *(uint8_t*)0x7fff001fed8b = t454;
    *(uint8_t*)0x7fff001fed8a = t455;
    *(uint8_t*)0x7fff001fed89 = t456;
    *(uint64_t*)0x7fff001fed88 = v4912;

    // 0x1406693cf: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5209;

    // 0x140669422: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x440132a87d28de31;

    // 0x14066945d: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5373;

    // 0x14066946e: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t457;
    *(uint8_t*)0x7fff001feda6 = t458;
    *(uint8_t*)0x7fff001feda5 = t459;
    *(uint8_t*)0x7fff001feda4 = t460;
    *(uint8_t*)0x7fff001feda3 = t461;
    *(uint8_t*)0x7fff001feda2 = t462;
    *(uint8_t*)0x7fff001feda1 = t463;
    *(uint64_t*)0x7fff001feda0 = v4970;

    // 0x14066947b: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t464;
    *(uint8_t*)0x7fff001fed9e = t465;
    *(uint8_t*)0x7fff001fed9d = t466;
    *(uint8_t*)0x7fff001fed9c = t467;
    *(uint8_t*)0x7fff001fed9b = t468;
    *(uint8_t*)0x7fff001fed9a = t469;
    *(uint8_t*)0x7fff001fed99 = t470;
    *(uint64_t*)0x7fff001fed98 = v5226;

    // 0x1406694b0: mov ecx, edx
    *(bytes<0>*)<sym> = t471;

    // 0x1406694ec: mov ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x140669502: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xc;

    // 0x140669526: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5640;

    // 0x14066953d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x140669543: mov r13d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x140669546: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = t475;
    *(uint32_t*)0x7fff001fede0 = t474;

    // 0x14066956c: mov ecx, edx
    *(bytes<0>*)<sym> = t476;

    // 0x14066958c: cmp r12, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x1406695b6: mov ecx, r12d
    *(bytes<0>*)<sym> = t478;

    // 0x1406695d0: cmp r13, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x1406695db: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = t480;
    *(uint32_t*)0x7fff001fede4 = t481;

    // 0x1406695de: mov ecx, edi
    *(bytes<0>*)<sym> = t482;

    // 0x1406695e0: and ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x140669607: mov ecx, edx
    *(bytes<0>*)<sym> = t484;

    // 0x140669658: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t485;
    *(uint8_t*)0x7fff001fee06 = t486;
    *(uint8_t*)0x7fff001fee05 = t487;
    *(uint8_t*)0x7fff001fee04 = t488;
    *(uint8_t*)0x7fff001fee03 = t489;
    *(uint8_t*)0x7fff001fee02 = t490;
    *(uint8_t*)0x7fff001fee01 = t491;
    *(uint64_t*)0x7fff001fee00 = v6021;

    // 0x1406696be: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fee47 = t492;
    *(uint8_t*)0x7fff001fee46 = t493;
    *(uint8_t*)0x7fff001fee45 = t494;
    *(uint8_t*)0x7fff001fee44 = t495;
    *(uint8_t*)0x7fff001fee43 = t496;
    *(uint8_t*)0x7fff001fee42 = t497;
    *(uint8_t*)0x7fff001fee41 = t498;
    *(uint64_t*)0x7fff001fee40 = v6029;

    // 0x1406696c1: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t499;
    *(uint8_t*)0x7fff001fee4e = t500;
    *(uint8_t*)0x7fff001fee4d = t501;
    *(uint8_t*)0x7fff001fee4c = t502;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
    *(uint64_t*)0x7fff001fee48 = v6156;

    // 0x140669707: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6067;

    // 0x140669735: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t506;
    *(uint8_t*)0x7fff001fee76 = t507;
    *(uint8_t*)0x7fff001fee75 = t508;
    *(uint8_t*)0x7fff001fee74 = t509;
    *(uint8_t*)0x7fff001fee73 = t510;
    *(uint8_t*)0x7fff001fee72 = t511;
    *(uint8_t*)0x7fff001fee71 = t512;
    *(uint64_t*)0x7fff001fee70 = v6319;

    // 0x14066976d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6386;

    // 0x140669771: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6313;

    // 0x140669780: mov qword ptr [rbx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6419;

    // 0x1406697ec: mov qword ptr [rbx + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6540;

    // 0x1406697f3: mov qword ptr [rbx + 0xd8], rdi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6532;

    // 0x140669841: mov ebx, r13d
    *(bytes<0>*)<sym> = t513;

    // 0x140669844: or ebx, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x140669846: cmp r9, r10
    *(bytes<0>*)<sym> = t515;

    // 0x140669849: adc r13d, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x14066984f: cmp r9, rdi
    *(bytes<0>*)<sym> = t517;

    // 0x140669852: sbb r13d, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x14066987a: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t519;
    *(uint8_t*)0x7fff001fef2e = t520;
    *(uint8_t*)0x7fff001fef2d = t521;
    *(uint8_t*)0x7fff001fef2c = t522;
    *(uint8_t*)0x7fff001fef2b = t523;
    *(uint8_t*)0x7fff001fef2a = t524;
    *(uint8_t*)0x7fff001fef29 = t525;
    *(uint64_t*)0x7fff001fef28 = v6760;

    // 0x1406698ef: mov ecx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x14066990a: movzx r10d, cl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x14066996a: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7011;

    // 0x1406699a0: mov qword ptr [r14 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t529;
    *(uint8_t*)0x7fff001fef66 = t530;
    *(uint8_t*)0x7fff001fef65 = t531;
    *(uint8_t*)0x7fff001fef64 = t532;
    *(uint8_t*)0x7fff001fef63 = t533;
    *(uint8_t*)0x7fff001fef62 = t534;
    *(uint8_t*)0x7fff001fef61 = t535;
    *(uint64_t*)0x7fff001fef60 = v7071;

    // 0x1406699d3: mov qword ptr [r14 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7123;

    // 0x140669a08: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t536;
    *(uint8_t*)0x7fff001fef96 = t537;
    *(uint8_t*)0x7fff001fef95 = t538;
    *(uint8_t*)0x7fff001fef94 = t539;
    *(uint8_t*)0x7fff001fef93 = t540;
    *(uint8_t*)0x7fff001fef92 = t541;
    *(uint8_t*)0x7fff001fef91 = t542;
    *(uint64_t*)0x7fff001fef90 = v7172;

    // 0x140669aa7: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t543;
    *(uint8_t*)0x7fff001fefb6 = t544;
    *(uint8_t*)0x7fff001fefb5 = t545;
    *(uint8_t*)0x7fff001fefb4 = t546;
    *(uint8_t*)0x7fff001fefb3 = t547;
    *(uint8_t*)0x7fff001fefb2 = t548;
    *(uint8_t*)0x7fff001fefb1 = t549;
    *(uint64_t*)0x7fff001fefb0 = v7343;

    // 0x140669ac2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t550;
    *(uint8_t*)0x7fff001fefde = t551;
    *(uint8_t*)0x7fff001fefdd = t552;
    *(uint8_t*)0x7fff001fefdc = t553;
    *(uint8_t*)0x7fff001fefdb = t554;
    *(uint8_t*)0x7fff001fefda = t555;
    *(uint8_t*)0x7fff001fefd9 = t556;
    *(uint64_t*)0x7fff001fefd8 = v7380;

    // 0x140669ad7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x73;
    *(uint8_t*)0x7fff001fefe6 = 0x28;
    *(uint8_t*)0x7fff001fefe5 = 0x5a;
    *(uint8_t*)0x7fff001fefe4 = 0x92;
    *(uint8_t*)0x7fff001fefe3 = 0x7c;
    *(uint8_t*)0x7fff001fefe2 = 0xe7;
    *(uint8_t*)0x7fff001fefe1 = 0x4e;
    *(uint64_t*)0x7fff001fefe0 = v7401;

    // 0x14044117a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x14044117f;

    // 0x140441187: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x14044118b;

    // 0x1746: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
